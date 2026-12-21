"""Unusual moves: F&O stocks suddenly moving far beyond their normal range on heavy volume.

    unusual  every 5 minutes, 09:35-15:25 Mon-Fri -> momentum/unusual/<date>.jsonl, Telegram alert

Catches news-driven buying or selling even before the news reaches us (a media report, a broker
note, a government decision). A stock is flagged when, over the last ~30 minutes:
    - it moved at least 1.5x its usual whole-day move (median absolute daily move, from
      config/news_history.json; ATR / 1.5 when missing), and at least 1.5%, and
    - its volume in that window ran at least 3x its own pace earlier in the day.
Each stock is alerted once per direction per day. Any exchange filing for it in the last 3 hours
is attached. Read-only: GET quotes from Upstox only.
"""
import json
from datetime import datetime, time as dtime, timedelta

from forecast import store
from forecast.config import CONFIG_DIR, now_ist

from . import api, calc

D = "momentum/"
TRAIL = "cache/unusual_trail.json"
WINDOW_MIN = 30
MOVE_X, MOVE_MIN, VOL_X = 1.5, 1.5, 3.0
OPEN = dtime(9, 15)


def usual_moves(feats):
    try:
        hist = json.loads((CONFIG_DIR / "news_history.json").read_text()).get("stocks") or {}
    except Exception:
        hist = {}
    out = {}
    for sym, f in feats.items():
        u = (hist.get(sym) or {}).get("usual_move")
        if not u and f.get("atr_pct"):
            u = f["atr_pct"] / 1.5
        if u:
            out[sym] = u
    return out


def detect(trail, now, usual):
    """trail: {iso time: {sym: [last, cum_volume]}} -> list of flagged moves (pure, for tests)."""
    times = sorted(trail)
    if len(times) < 2:
        return []
    cur_t = datetime.fromisoformat(times[-1])
    # the oldest point within ~30 minutes (at least 20 minutes back)
    base_t = None
    for t in times[:-1]:
        age = (cur_t - datetime.fromisoformat(t)).total_seconds() / 60
        if 20 <= age <= WINDOW_MIN + 10:
            base_t = t
            break
    if not base_t:
        return []
    mins = (cur_t - datetime.fromisoformat(base_t)).total_seconds() / 60
    since_open = (cur_t - cur_t.replace(hour=OPEN.hour, minute=OPEN.minute, second=0)).total_seconds() / 60
    out = []
    for sym, (last, vol) in trail[times[-1]].items():
        b = trail[base_t].get(sym)
        u = usual.get(sym)
        if not b or not u or not last or not b[0] or vol is None or b[1] is None or since_open < 45:
            continue
        move = calc.pct(last, b[0])
        if abs(move) < max(MOVE_X * u, MOVE_MIN):
            continue
        before = since_open - mins
        pace_before = b[1] / before if before > 0 else 0       # shares a minute before the window
        pace_win = (vol - b[1]) / mins if mins else 0
        vx = pace_win / pace_before if pace_before else 0
        if vx < VOL_X:
            continue
        out.append({"symbol": sym, "move": calc.r2(move), "minutes": round(mins), "usual_move": calc.r2(u),
                    "move_x_usual": calc.r2(abs(move) / u, 1), "vol_pace_x": calc.r2(vx, 1),
                    "direction": "UP" if move > 0 else "DOWN"})
    return sorted(out, key=lambda r: -abs(r["move"]))


def cmd_unusual(args, telegram):
    now = now_ist()
    if not args.force and not (dtime(9, 30) <= now.time() <= dtime(15, 27) and now.weekday() < 5):
        return 0
    today = now.date().isoformat()
    universe = api.load_universe()["stocks"]
    feats = (store.read_json(D + "latest.json") or {}).get("stocks") or {}
    q = api.quotes([s["eq"] for s in universe.values()])
    point = {}
    chg = {}
    for sym, s in universe.items():
        e = q.get(s["eq"]) or {}
        if e.get("last") and e.get("volume") is not None:
            point[sym] = [e["last"], e["volume"]]
            if e.get("prev"):
                chg[sym] = calc.r2(calc.pct(e["last"], e["prev"]))
    trail = store.read_json(TRAIL, {}) or {}
    trail = {t: v for t, v in trail.items() if t[:10] == today and
             (now - datetime.fromisoformat(t)).total_seconds() <= 60 * (WINDOW_MIN + 15)}
    trail[now.isoformat(timespec="seconds")] = point
    store.write_json(TRAIL, trail)
    flagged = detect(trail, now, usual_moves(feats))
    done = store.load(D + "unusual/%s.jsonl" % today)
    seen = {(r["symbol"], r["direction"]) for r in done}
    new = [r for r in flagged if (r["symbol"], r["direction"]) not in seen]
    if new:
        lo = (now - timedelta(hours=3)).isoformat()
        fil = [r for r in store.load(D + "filings/%s.jsonl" % today) if (r.get("published") or "") >= lo[:19]]
        for r in new:
            r.update({"date": today, "time": now.strftime("%H:%M"), "day_chg": chg.get(r["symbol"]),
                      "price": point[r["symbol"]][0]})
            f = [x for x in fil if x.get("symbol") == r["symbol"]]
            r["filing"] = ({"published": f[-1].get("published"), "category": f[-1].get("category"),
                            "headline": (f[-1].get("headline") or "")[:160]} if f else None)
        store.append(new, D + "unusual/%s.jsonl" % today)
        if not getattr(args, "no_telegram", False):
            telegram.send(message(new), args.dry_run)
    store.set_status("momentum_unusual", True, [{"name": "scan", "ok": True,
                                                 "detail": "%d quoted, %d flagged, %d new" % (len(point), len(flagged), len(new))}])
    return 0


def message(rows):
    lines = ["\u26a1 <b>PRICE MOVE ALERT</b> (the move has already started; last ~30 min)",
             "<i>This fires because the price moved, so it always comes after the start of the move. "
             "Filing alerts (\U0001f4f0) are the ones that come before it.</i>"]
    for r in rows[:8]:
        why = ("filing %s: %s" % ((r["filing"]["published"] or "")[11:16], r["filing"]["headline"][:100])) if r.get("filing") \
            else "no exchange filing found yet: news may be in the media, or no news (moves without news often fade)"
        lines.append("<b>%s</b> %+.1f%% in %d min (%.1fx its usual day's move), volume %.1fx today's pace, day %+.1f%%\n%s"
                     % (r["symbol"], r["move"], r["minutes"], r["move_x_usual"], r["vol_pace_x"], r.get("day_chg") or 0,
                        esc(why)))
    lines.append("<i>Price and volume only. The next hourly news check looks for the cause.</i>")
    return "\n".join(lines)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

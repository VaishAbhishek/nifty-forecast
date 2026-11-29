"""Stock dossiers: a measured fact sheet for every stock with fresh news, so the news reports
reason over numbers instead of hunting for them.

    dossier  09:31, then hourly 10:31-14:31 (Mon-Fri), and 20:40 (Sun-Thu)
             -> momentum/dossier/<date>_<HHMM>.json

Stocks covered (at most 40): material filings since the last session's close, symbols named in the
evening prep file (momentum/expect/<date>.json), and the biggest movers in the latest snapshot.
Per stock: the 08:10 data-file numbers, plus trend vs the 200-day average, run-ups into the news,
recent support and resistance, buying vs selling volume, futures open interest over five sessions,
the move the options market is pricing right now, this stock's past news-day behaviour, and its
latest filings. Read-only: GET requests to Upstox only.
"""
import json
import time
from datetime import datetime, time as dtime, timedelta

from forecast import store
from forecast.config import CONFIG_DIR, git_sha, now_ist

from . import api, calc

D = "momentum/"
OI_HIST = "cache/oi_hist.json"
MAX_STOCKS = 40
KEEP = ("close", "chg1", "chg5", "chg20", "trend", "sma20", "sma50", "sma50_rising", "from_52w_high", "from_52w_low",
        "hi20", "lo20", "rs20", "mom_pct", "mom6", "mom12", "atr_pct", "rv20", "beta", "vol_ratio", "streak",
        "oi_chg", "oi_class", "industry", "industry_rank", "peers", "breakout", "setup_up", "setup_down")


def _label(now):
    t = now.time()
    if t >= dtime(18, 0):
        return "2040"
    mins = t.hour * 60 + t.minute
    return min(("0930", "1030", "1130", "1230", "1330", "1430"), key=lambda s: abs(int(s[:2]) * 60 + int(s[2:]) - mins))


def save_oi(today, eod_stocks):
    """Called by eod: keep 30 sessions of futures open interest per stock for the 5-session view."""
    h = store.read_json(OI_HIST, {}) or {}
    h[today] = {s: [r.get("oi"), r.get("close")] for s, r in eod_stocks.items() if r.get("oi")}
    for d in sorted(h)[:-30]:
        del h[d]
    store.write_json(OI_HIST, h)


def oi_view(sym, n=5):
    """Open interest and price over the last n sessions -> a positioning label."""
    h = store.read_json(OI_HIST, {}) or {}
    days = sorted(d for d in h if sym in h[d])[-(n + 1):]
    if len(days) < 3:
        return None
    (oi0, p0), (oi1, p1) = h[days[0]][sym], h[days[-1]][sym]
    if not (oi0 and oi1 and p0 and p1):
        return None
    d_oi, d_p = calc.pct(oi1, oi0), calc.pct(p1, p0)
    label = ("long build-up" if d_p > 0 else "short build-up") if d_oi > 0 else ("short covering" if d_p > 0 else "long unwinding")
    return {"sessions": len(days) - 1, "oi_chg": calc.r2(d_oi, 1), "price_chg": calc.r2(d_p), "label": label}


def from_daily(days):
    """Extra measures from ~1 year of completed daily bars (oldest first)."""
    c = [d["c"] for d in days]
    if len(c) < 60:
        return {}
    out = {}
    sma = lambda n: sum(c[-n:]) / n if len(c) >= n else None
    s200 = sma(200)
    out["vs_sma200"] = calc.r2(calc.pct(c[-1], s200)) if s200 else None
    out["ret60"] = calc.r2(calc.pct(c[-1], c[-61]))
    out["ret_into_news_10d"] = calc.r2(calc.pct(c[-1], c[-11]))
    v = [d.get("v") or 0 for d in days]
    v5, v50 = sum(v[-5:]) / 5, (sum(v[-50:]) / 50 if len(v) >= 50 else None)
    out["vol_5d_vs_50d"] = calc.r2(v5 / v50) if v50 else None
    up = sum(v[i] for i in range(len(days) - 20, len(days)) if c[i] > c[i - 1])
    dn = sum(v[i] for i in range(len(days) - 20, len(days)) if c[i] < c[i - 1])
    out["updown_vol_20d"] = calc.r2(up / dn) if dn else None
    hi = [d["h"] for d in days]
    lo = [d["l"] for d in days]
    out["levels"] = {"res_10d": max(hi[-10:]), "sup_10d": min(lo[-10:]), "res_60d": max(hi[-60:]), "sup_60d": min(lo[-60:]),
                     "high_52w": max(hi[-250:]), "low_52w": min(lo[-250:])}
    # the largest one-day drops and jumps of the last 60 sessions (heavy-volume days show where sellers or buyers acted)
    big = sorted(range(len(days) - 60, len(days)), key=lambda i: -(v[i] or 0))[:3]
    out["heaviest_days_60d"] = [{"date": days[i]["date"], "chg": calc.r2(calc.pct(c[i], c[i - 1])),
                                 "vol_x": calc.r2(v[i] / v50, 1) if v50 else None} for i in sorted(big)]
    return out


def candidates(today, prev, snap):
    syms, why = [], {}

    def add(s, reason):
        if s and s not in why:
            syms.append(s)
            why[s] = []
        if s and reason not in why[s]:
            why[s].append(reason)
    lo = "%sT15:30" % prev
    for day in sorted({prev, today}):
        for r in store.load(D + "filings/%s.jsonl" % day):
            if r.get("material") and (r.get("published") or "")[:16] >= lo:
                add(r["symbol"], "filing:" + r.get("category", ""))
    ex = store.read_json(D + "expect/%s.json" % today) or {}
    for key in ("evening", "official", "expectations"):
        for r in ex.get(key) or []:
            if isinstance(r, dict) and r.get("symbol"):
                add(str(r["symbol"]).upper(), "expect:" + key)
    if snap:
        movers = sorted(snap.get("stocks", {}).items(), key=lambda kv: -abs(kv[1].get("move_atr") or 0))[:15]
        for s, _ in movers:
            add(s, "mover")
    return syms[:MAX_STOCKS], why


def cmd_dossier(args):
    now = now_ist()
    t = now.time()
    if not args.force and not (dtime(9, 28) <= t <= dtime(14, 50) or dtime(20, 0) <= t <= dtime(21, 30)):
        return 0
    today = now.date().isoformat()
    label = _label(now)
    latest = store.read_json(D + "latest.json") or {}
    feats = latest.get("stocks") or {}
    prev = latest.get("session") or (now.date() - timedelta(days=1)).isoformat()
    if label == "2040":
        prev = today            # evening: news since today's close, for tomorrow
    snap = None
    if label != "2040":
        snap = store.read_json(D + "snap/%s_%s.json" % (today, label))
    universe = api.load_universe()["stocks"]
    syms, why = candidates(today, prev, snap)
    syms = [s for s in syms if s in universe]
    try:
        hist = json.loads((CONFIG_DIR / "news_history.json").read_text()).get("stocks") or {}
    except Exception:
        hist = {}
    filings = []
    for day in sorted({prev, today}):
        filings += store.load(D + "filings/%s.jsonl" % day)
    out, errors = {}, []
    frm = (now.date() - timedelta(days=380)).isoformat()
    for sym in syms:
        u = universe[sym]
        f = feats.get(sym) or {}
        rec = {k: f.get(k) for k in KEEP if f.get(k) is not None}
        rec["why"] = why.get(sym)
        try:
            days = [d for d in api.daily(u["eq"], frm, today) if d["date"] < today or label == "2040"]
            rec.update(from_daily(days))
        except Exception as e:
            errors.append("%s daily: %s" % (sym, str(e)[:80]))
        time.sleep(api.PACE_S)
        spot = ((snap or {}).get("stocks", {}).get(sym) or {}).get("last") or f.get("close")
        if spot:
            try:
                opt = api.option_move(u["eq"], spot)
                if opt:
                    rv = f.get("rv20")
                    opt["iv_vs_rv"] = calc.r2(opt["atm_iv"] / rv) if opt.get("atm_iv") and rv else None
                    rec["options"] = opt
            except Exception as e:
                errors.append("%s options: %s" % (sym, str(e)[:80]))
            time.sleep(api.PACE_S)
        rec["oi_5d"] = oi_view(sym)
        rec["news_history"] = hist.get(sym)
        rec["recent_filings"] = [{"published": r.get("published"), "category": r.get("category"),
                                  "headline": (r.get("headline") or "")[:160], "amount_cr": r.get("amount_cr")}
                                 for r in sorted((r for r in filings if r.get("symbol") == sym),
                                                 key=lambda r: r.get("published") or "")[-5:]]
        if snap and sym in snap.get("stocks", {}):
            rec["now"] = snap["stocks"][sym]
        out[sym] = rec
    doc = {"date": today, "label": label, "time": now.strftime("%H:%M:%S"), "code": git_sha(),
           "about": "Measured facts for stocks with fresh news or big moves. options.day_move_pct = the one-day move the "
                    "at-the-money straddle prices; straddle_pct = the move priced to that expiry; iv_vs_rv = implied vs "
                    "20-day realised volatility. oi_5d = futures open interest and price over the last 5 sessions. "
                    "news_history = this stock's past news-like days (2 years). levels: recent resistance and support.",
           "stocks": out, "errors": errors[:20]}
    p = store._path(D + "dossier/%s_%s.json" % (today, label))
    p.write_text(json.dumps(doc, separators=(",", ":"), sort_keys=True, default=str))
    store.set_status("momentum_dossier", not errors or len(errors) < len(syms),
                     [{"name": "stocks", "ok": True, "detail": "%s: %d stocks, %d errors" % (label, len(out), len(errors))}])
    store.log("momentum dossier %s: %d stocks, %d errors" % (label, len(out), len(errors)))
    return 0

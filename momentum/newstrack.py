"""News track: the 09:30 news report's live inputs, mid-day checks and scoring.

    snap       09:30:30 and 09:45  every F&O stock, Nifty, VIX and sector indices -> momentum/snap/<date>_<HHMM>.json
    newscheck  10:30 and 12:00     each news pick against its reference price -> Telegram
    (eod)      16:05               score_news() is called by the eod job: day-1 result, then day 3 and day 5

The 09:30 Claude task (outside this VM) reads the snapshot from GitHub, researches the news,
and writes momentum/newspicks/<date>.json. This module never reads or writes the older
momentum picks, so the existing jobs are unaffected. Advisory and read-only: no orders.
"""
import json
import time
from datetime import datetime, time as dtime

from forecast import store, telegram
from forecast.config import CONFIG_DIR, git_sha, now_ist, redact

from . import api, calc

D = "momentum/"
RULES = "news-1"
SNAPVOL = "cache/news_snapvol.json"
SIZE_MIN = {"small": 1.0, "medium": 2.0, "large": 4.0}     # % move that counts as "expected size reached"
GROUPS = ("news_type", "surprise", "expected_move", "priced_in", "agreement", "horizon", "conviction")


def _write(name, obj):
    p = store._path(name)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(redact(json.dumps(obj, separators=(",", ":"), sort_keys=True, default=str)))
    tmp.replace(p)


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _sign(direction):
    return {"UP": 1, "DOWN": -1}.get(direction, 0)


# ------------------------------------------------------------------ picks file

def _norm_dir(x):
    d = str(x or "").upper().strip()
    return {"LONG": "UP", "BUY": "UP", "BULLISH": "UP", "SHORT": "DOWN", "SELL": "DOWN", "BEARISH": "DOWN"}.get(d, d)


def _hm(x):
    """'09:52', '0952', '09:52:10' or an ISO time -> datetime.time, else None."""
    s = str(x or "").strip()
    if "T" in s:
        s = s.split("T", 1)[1]
    s = s.replace(":", "")[:4]
    try:
        return dtime(int(s[:2]), int(s[2:4]))
    except (ValueError, IndexError):
        return None


def load_runs(today):
    """Every news report of the day: <date>.json (the 09:30 run) and <date>_<HHMM>.json (midday runs).
    -> [(run, published time, picks, seen)] in time order."""
    out = []
    folder = store._path(D + "newspicks")
    for p in sorted(folder.glob("%s*.json" % today)) if folder.exists() else []:
        stem = p.stem
        run = stem[len(today) + 1:] if len(stem) > len(today) else "0930"
        if not (stem == today or (stem.startswith(today + "_") and run.isdigit())):
            continue
        pub, picks, seen = load_newspicks(today, run)
        if pub is not None:
            out.append((run, pub, picks, seen))
    return sorted(out, key=lambda x: x[1])


def load_newspicks(today, run="0930"):
    """One news report file -> (published time, picks, seen). Tolerant of loose input."""
    name = "newspicks/%s.json" % today if run == "0930" else "newspicks/%s_%s.json" % (today, run)
    raw = store.read_json(D + name) or {}
    if not isinstance(raw, dict) or not raw:
        return None, [], []
    pub = _hm(raw.get("generated")) or (dtime(9, 50) if run == "0930" else dtime(int(run[:2]), int(run[2:])))

    def clean(p, picked):
        if not isinstance(p, dict):
            return None
        sym = str(p.get("symbol") or "").upper().strip().replace("NSE:", "")
        if not sym:
            return None
        d = _norm_dir(p.get("direction"))
        d = d if d in ("UP", "DOWN") else "NONE"
        if picked and d == "NONE":
            return None
        row = {"symbol": sym, "direction": d, "picked": picked,
               "headline": str(p.get("headline") or p.get("news") or "")[:240],
               "source": str(p.get("source") or "")[:200],
               "ref_price": _f(p.get("ref_price")), "stop": _f(p.get("stop")), "target": _f(p.get("target")),
               "reason_skipped": str(p.get("reason_skipped") or "")[:200],
               "news_time": str(p.get("news_time") or "")[:25] or None, "run": run,
               "edge": str(p.get("edge") or "")[:240] or None, "context": str(p.get("context") or "")[:240] or None}
        for g in GROUPS:
            row[g] = str(p.get(g) or "unknown").lower().strip()[:20]
        return row
    picks = [r for r in (clean(p, True) for p in raw.get("picks") or []) if r]
    seen = [r for r in (clean(p, False) for p in raw.get("seen") or []) if r]
    picked_syms = {r["symbol"] for r in picks}
    seen = [r for r in seen if r["symbol"] not in picked_syms]
    return pub, picks, seen


# ------------------------------------------------------------------ snapshots (09:30, 09:45, then hourly 10:30-14:30)

SNAP_TIMES = ("0930", "0945", "1030", "1130", "1230", "1330", "1430")


def snap_label(t):
    """The scheduled snapshot nearest to time t (the timers fire 30 seconds after each)."""
    mins = t.hour * 60 + t.minute
    return min(SNAP_TIMES, key=lambda s: abs(int(s[:2]) * 60 + int(s[2:]) - mins))


def _index_keys():
    keys = {"Nifty 50": api.NIFTY, "India VIX": api.VIX}
    try:
        for s in json.loads((CONFIG_DIR / "sectors.json").read_text()).get("sectors") or []:
            if s.get("key"):
                keys[s["name"]] = s["key"]
    except Exception:
        pass
    return keys


def cmd_snap(args, stage):
    now = now_ist()
    today = now.date().isoformat()
    gate = stage("snap", args, now)
    if gate is not None:
        return gate
    label = snap_label(now.time())
    universe = api.load_universe()["stocks"]
    feats = (store.read_json(D + "latest.json") or {}).get("stocks") or {}
    idx_keys = _index_keys()
    q = api.quotes([s["eq"] for s in universe.values()] + [s["fut"] for s in universe.values() if s.get("fut")]
                   + list(idx_keys.values()))
    hist = store.read_json(SNAPVOL, {}) or {}
    h = hist.setdefault(label, {})
    stocks, vols = {}, {}
    for sym, s in universe.items():
        e = q.get(s["eq"]) or {}
        last, prev, o, hi, lo = (e.get(k) for k in ("last", "prev", "open", "high", "low"))
        if not (last and prev and o and hi and lo):
            continue
        f = q.get(s.get("fut")) or {}
        vol = e.get("volume")
        if vol:
            vols[sym] = vol
        base = calc.median([h[d].get(sym) for d in h if d < today])
        n_base = sum(1 for d in h if d < today and h[d].get(sym))
        ft = feats.get(sym) or {}
        atr = ft.get("atr_pct")
        chg = calc.pct(last, prev)
        stocks[sym] = {
            "prev": prev, "open": o, "last": last, "high": hi, "low": lo, "vwap": e.get("vwap"),
            "gap": calc.r2(calc.pct(o, prev)), "chg": calc.r2(chg), "from_open": calc.r2(calc.pct(last, o)),
            "range_pos": calc.r2((last - lo) / (hi - lo)) if hi > lo else None,
            "vs_vwap": calc.r2(calc.pct(last, e["vwap"])) if e.get("vwap") else None,
            "volume": vol, "relvol": calc.r2(vol / base, 1) if (base and vol and n_base >= 5) else None,
            "move_atr": calc.r2(chg / atr) if atr else None, "atr_pct": atr,
            "fut_oi_chg": calc.r2(calc.pct(f.get("oi"), f.get("prev_oi")), 1) if f.get("oi") and f.get("prev_oi") else None,
            "industry": ft.get("industry"), "beta": ft.get("beta")}
    if len(stocks) < 0.5 * len(universe):
        raise RuntimeError("quotes for only %d of %d stocks" % (len(stocks), len(universe)))
    if not args.force:
        h[today] = vols
        for day in sorted(h)[:-20]:
            del h[day]
        _write(SNAPVOL, hist)
    inds = {}
    for sym, r in stocks.items():
        if r.get("industry"):
            inds.setdefault(r["industry"], []).append(r)
    industries = {k: {"n": len(v), "chg": calc.r2(calc.mean([x["chg"] for x in v])),
                      "from_open": calc.r2(calc.mean([x["from_open"] for x in v]))} for k, v in inds.items() if len(v) >= 2}
    indices = {}
    for name, k in idx_keys.items():
        r = q.get(k) or {}
        if r.get("last") and r.get("prev"):
            indices[name] = {"last": r["last"], "chg": calc.r2(calc.pct(r["last"], r["prev"])),
                             "from_open": calc.r2(calc.pct(r["last"], r["open"])) if r.get("open") else None}
    ranked = sorted(stocks.items(), key=lambda kv: -abs(kv[1]["chg"] or 0))
    out = {"date": today, "label": label, "time": now.strftime("%H:%M:%S"), "code": git_sha(),
           "relvol_note": None if any(r["relvol"] for r in stocks.values()) else
           "relvol needs 5 days of this snapshot's history; until then it is empty",
           "indices": indices, "industries": industries, "stocks": stocks,
           "movers": [s for s, _ in ranked[:25]]}
    _write(D + "snap/%s_%s.json" % (today, label), out)
    store.set_status("momentum_snap", True, [{"name": "quotes", "ok": True, "detail": "%s: %d stocks, %d indices"
                                              % (label, len(stocks), len(indices))}])
    store.log("momentum snap %s: %d stocks" % (label, len(stocks)))
    return 0


# ------------------------------------------------------------------ mid-day checks

def _bars_after(key, today, after):
    return [b for b in api.intraday(key, 1) if b["date"] == today and b["ts"].time() >= after]


def _path_status(p, bars, ref):
    """Where a pick stands: stop or target touched first, else the move from its reference price."""
    s = _sign(p["direction"])
    for b in bars:
        if p.get("stop") and ((b["l"] <= p["stop"]) if s > 0 else (b["h"] >= p["stop"])):
            return "stopped"
        if p.get("target") and ((b["h"] >= p["target"]) if s > 0 else (b["l"] <= p["target"])):
            return "target"
    return "open"


def cmd_newscheck(args, stage):
    now = now_ist()
    today = now.date().isoformat()
    gate = stage("newscheck", args, now)
    if gate is not None:
        return gate
    runs = [(run, pub, picks) for run, pub, picks, _ in load_runs(today) if picks and pub <= now.time()]
    if not runs:
        store.set_status("momentum_newscheck", True, [], {"skipped": "no news picks today"})
        store.log("momentum newscheck: no news picks")
        return 0
    universe = api.load_universe()["stocks"]
    rows = []
    for run, pub, p in [(run, pub, p) for run, pub, picks in runs for p in picks]:
        s = universe.get(p["symbol"])
        if not s:
            rows.append(dict(p, status="not in F&O list"))
            continue
        try:
            bars = _bars_after(s["eq"], today, pub)
            ref = p["ref_price"] or (bars[0]["o"] if bars else None)
            last = bars[-1]["c"] if bars else None
            move = calc.r2(calc.pct(last, ref) * _sign(p["direction"])) if (ref and last) else None
            rows.append(dict(p, ref=ref, last=last, move=move, status=_path_status(p, bars, ref)))
        except Exception as e:
            rows.append(dict(p, status="error", error=redact(str(e))[:100]))
        time.sleep(api.PACE_S)
    out = {"date": today, "time": now.strftime("%H:%M"), "picks": rows}
    _write(D + "newschecks/%s_%s.json" % (today, now.strftime("%H%M")), out)
    telegram.send(check_message(out), args.dry_run)
    store.set_status("momentum_newscheck", True, [{"name": "picks", "ok": True, "detail": "%d checked" % len(rows)}])
    return 0


def check_message(out):
    lines = ["<b>News picks at %s</b>" % out["time"]]
    for r in out["picks"]:
        st = {"stopped": "STOPPED", "target": "TARGET HIT"}.get(r.get("status"), "")
        mv = r.get("move")
        lines.append("%s %s (%s) %s %s" % (telegram.esc(r["symbol"]), r["direction"], r.get("run", "0930"),
                                      ("%+.2f%% since the report" % mv) if mv is not None else "-", st))
    lines.append("<i>Paper only. Moves are in the pick's direction, from its reference price.</i>")
    return "\n".join(lines)


# ------------------------------------------------------------------ scoring

def score_news(today, universe):
    """Score today's news picks and seen items, then fill day-3 and day-5 results. Returns check dicts."""
    checks = []
    rows = store.load(D + "news_scores.jsonl")
    have = {(r["date"], r["symbol"], r.get("run", "0930")) for r in rows}
    eod = (store.read_json(D + "eod_latest.json") or {})
    eod_stocks = eod.get("stocks") or {} if eod.get("date") == today else {}
    feats = (store.read_json(D + "latest.json") or {}).get("stocks") or {}
    ind_chg = {}
    for sym, r in eod_stocks.items():
        ind = (feats.get(sym) or {}).get("industry")
        if ind and r.get("chg") is not None:
            ind_chg.setdefault(ind, []).append(r["chg"])
    new, errors = [], 0
    todo = [(pub, p) for run, pub, picks, seen in load_runs(today) for p in picks + seen
            if (today, p["symbol"], run) not in have and p["symbol"] in universe]
    nifty_all = [b for b in api.intraday(api.NIFTY, 1) if b["date"] == today] if todo else []
    if todo:
        for pub, p in todo:
            nifty = [b for b in nifty_all if b["ts"].time() >= pub]
            try:
                day_bars = [b for b in api.intraday(universe[p["symbol"]]["eq"], 1) if b["date"] == today]
                bars = [b for b in day_bars if b["ts"].time() >= pub]
                if len(bars) < 10:
                    raise RuntimeError("only %d bars after %s" % (len(bars), pub))
                entry, close = bars[0]["o"], bars[-1]["c"]
                s = _sign(p["direction"])
                row = dict(p, date=today, published=pub.strftime("%H:%M"), entry=entry, close=close,
                           rules=RULES, code=git_sha(), ref_gap=calc.r2(calc.pct(entry, p["ref_price"])) if p["ref_price"] else None)
                if nifty:
                    row["nifty_entry"] = nifty[0]["o"]
                    nret = calc.pct(nifty[-1]["c"], nifty[0]["o"])
                else:
                    nret = None
                if s:
                    row["ret_1d"] = calc.r2(calc.pct(close, entry) * s)
                    row["alpha_1d"] = calc.r2(row["ret_1d"] - nret * s) if nret is not None else None
                    row["mfe"] = calc.r2(max((b["h"] - entry) * s if s > 0 else (entry - b["l"]) for b in bars) / entry * 100)
                    row["mae"] = calc.r2(max((entry - b["l"]) if s > 0 else (b["h"] - entry) for b in bars) / entry * 100)
                    row["size_hit"] = (row["mfe"] >= SIZE_MIN[p["expected_move"]]) if p["expected_move"] in SIZE_MIN else None
                    row["trade"] = calc.walk(bars, p["direction"], entry, p["stop"], p["target"]) if p.get("stop") else {"status": "no_stop"}
                    row["trade"].pop("entry_i", None)
                    row["trade"].pop("exit_i", None)
                else:
                    row["abs_move"] = calc.r2(abs(calc.pct(close, entry)))
                st = eod_stocks.get(p["symbol"]) or {}
                prev = st["close"] / (1 + st["chg"] / 100) if st.get("close") and st.get("chg") is not None else None
                nt = _news_dt(p.get("news_time"), today)
                if s and prev and day_bars:
                    if nt is None or nt.date().isoformat() < today or nt.time() < dtime(9, 15):
                        p_news = prev
                    else:
                        p_news = next((b["o"] for b in day_bars if b["ts"].time() >= nt.time()), None)
                    if p_news:
                        row["move_before_report"] = calc.r2(calc.pct(entry, p_news) * s)
                        if nt is not None:
                            row["report_lag_min"] = round((datetime.combine(datetime.fromisoformat(today).date(), pub, tzinfo=nt.tzinfo)
                                                                       - nt).total_seconds() / 60, 1)
                ind = (feats.get(p["symbol"]) or {}).get("industry")
                peers = [c for c in ind_chg.get(ind, [])]
                if s and st.get("chg") is not None and len(peers) >= 3:
                    row["industry_alpha_cc"] = calc.r2((st["chg"] - calc.mean(peers)) * s)
                new.append(row)
            except Exception as e:
                errors += 1
                store.log("momentum news: could not score %s: %s" % (p["symbol"], e))
            time.sleep(api.PACE_S)
        rows += new
    checks.append({"name": "news_picks", "ok": errors == 0,
                   "detail": "%d scored (%d picks), %d failed" % (len(new), sum(1 for r in new if r["picked"]), errors)})
    try:
        n = fill_days(rows, universe, today)
        checks.append({"name": "news_followup", "ok": True, "detail": "%d filled" % n})
    except Exception as e:
        checks.append({"name": "news_followup", "ok": False, "detail": redact(str(e))[:120]})
    store.rewrite(rows, D + "news_scores.jsonl")
    sc = scorecard(rows)
    store.write_json(D + "news_scorecard.json", {"updated": now_ist().isoformat(timespec="seconds"), "rules": RULES, **sc})
    p = store._path(D + "news_scorecard.md")
    p.write_text(render_scorecard(sc))
    return checks, [r for r in new if r["picked"]], sc


def _news_dt(s, today):
    """The pick's news time: ISO, 'YYYY-MM-DD HH:MM', or 'HH:MM' (today) -> aware datetime, else None."""
    s = str(s or "").strip().replace("T", " ")
    if not s:
        return None
    try:
        if len(s) <= 5:
            return datetime.fromisoformat("%s %s" % (today, s)).replace(tzinfo=now_ist().tzinfo)
        dt = datetime.fromisoformat(s[:19])
        return dt if dt.tzinfo else dt.replace(tzinfo=now_ist().tzinfo)
    except ValueError:
        return None


def fill_days(rows, universe, today):
    """Day-3 and day-5 results (the report day counts as day 1), from daily closes."""
    todo = [r for r in rows if _sign(r.get("direction")) and r["date"] < today and r["symbol"] in universe
            and (r.get("ret_3d") is None or r.get("ret_5d") is None)]
    if not todo:
        return 0
    start = min(r["date"] for r in todo)
    nifty = [d for d in api.daily(api.NIFTY, start, today) if d["date"] <= today]
    done = 0
    for r in todo:
        try:
            days = [d for d in api.daily(universe[r["symbol"]]["eq"], r["date"], today) if r["date"] <= d["date"] <= today]
            nd = {d["date"]: d for d in nifty}
            s = _sign(r["direction"])
            for n in (3, 5):
                key = "ret_%dd" % n
                if r.get(key) is not None or len(days) < n:
                    continue
                end = days[n - 1]
                r[key] = calc.r2(calc.pct(end["c"], r["entry"]) * s)
                ni = nd.get(end["date"])
                if ni and r.get("nifty_entry"):
                    r["alpha_%dd" % n] = calc.r2(r[key] - calc.pct(ni["c"], r["nifty_entry"]) * s)
                done += 1
        except Exception:
            pass
        time.sleep(api.PACE_S)
    return done


def _stats(rows):
    d = [r for r in rows if r.get("ret_1d") is not None]
    if not d:
        return {"n": 0}
    k = sum(1 for r in d if r["ret_1d"] > 0)
    lo, hi = calc.wilson(k, len(d))
    out = {"n": len(d), "hit_1d": calc.r2(k / len(d) * 100, 0), "hit_lo": calc.r2(lo * 100, 0), "hit_hi": calc.r2(hi * 100, 0),
           "ret_1d": calc.r2(calc.mean([r["ret_1d"] for r in d])),
           "alpha_1d": calc.r2(calc.mean([r["alpha_1d"] for r in d if r.get("alpha_1d") is not None]))}
    for n in (3, 5):
        xs = [r["ret_%dd" % n] for r in d if r.get("ret_%dd" % n) is not None]
        out["ret_%dd" % n] = calc.r2(calc.mean(xs)) if xs else None
        out["n_%dd" % n] = len(xs)
    sz = [r["size_hit"] for r in d if r.get("size_hit") is not None]
    out["size_hit"] = calc.r2(sum(sz) / len(sz) * 100, 0) if sz else None
    tr = [r["trade"]["r"] for r in d if isinstance(r.get("trade"), dict) and r["trade"].get("r") is not None]
    out["trade_r"] = calc.r2(calc.mean(tr)) if tr else None
    return out


def scorecard(rows):
    picks = [r for r in rows if r.get("picked")]
    seen = [r for r in rows if not r.get("picked") and _sign(r.get("direction"))]
    sc = {"sessions": len({r["date"] for r in rows}), "picks": _stats(picks), "seen": _stats(seen), "by": {}}
    mb = [r["move_before_report"] for r in picks if r.get("move_before_report") is not None]
    lag = [r["report_lag_min"] for r in picks if r.get("report_lag_min") is not None]
    sc["speed_picks"] = {"n": len(mb), "move_before_report": calc.r2(calc.mean(mb)) if mb else None,
                         "move_after_report": calc.r2(calc.mean([r["ret_1d"] for r in picks if r.get("move_before_report") is not None
                                                                 and r.get("ret_1d") is not None])) if mb else None,
                         "median_report_lag_min": calc.median(lag) if lag else None}
    from . import filings
    sc["speed_filings"] = filings.speed_summary(store.load(D + "latency.jsonl"))
    sc["by"]["run"] = {v: _stats([r for r in picks if r.get("run", "0930") == v]) for v in sorted({r.get("run", "0930") for r in picks})}
    for g in GROUPS:
        vals = sorted({r.get(g, "unknown") for r in picks})
        sc["by"][g] = {v: _stats([r for r in picks if r.get(g, "unknown") == v]) for v in vals}
    return sc


def _line(name, s):
    if not s.get("n"):
        return "| %s | 0 | | | | | | |" % name
    f = lambda x, fmt="%+.2f%%": (fmt % x) if x is not None else "-"
    return "| %s | %d | %s%% (%s-%s) | %s | %s | %s | %s | %s |" % (
        name, s["n"], int(s["hit_1d"]), int(s["hit_lo"]), int(s["hit_hi"]), f(s["ret_1d"]), f(s["alpha_1d"]),
        f(s.get("ret_3d")), f(s.get("ret_5d")), f(s.get("size_hit"), "%.0f%%"))


def render_scorecard(sc):
    head = "| Group | n | Right on day 1 (90% range) | Day 1 | Day 1 vs Nifty | Day 3 | Day 5 | Size reached |\n|---|---|---|---|---|---|---|---|"
    out = ["# News picks scorecard (%s)" % RULES, "",
           "Sessions: %d. Moves are measured in the pick's direction from the minute the report was published. "
           "Seen-not-picked items with a direction are the control group: if they do as well as the picks, "
           "the judgement adds nothing. Do not judge a group before about 30 entries." % sc["sessions"], "",
           head, _line("Picks", sc["picks"]), _line("Seen, not picked", sc["seen"]), ""]
    sp, sf = sc.get("speed_picks") or {}, sc.get("speed_filings") or {}
    f = lambda x, fmt: (fmt % x) if x is not None else "-"
    out += ["## Speed", "",
            "News picks with a news time: %d. Average move in the pick's direction from the news to the report: %s; "
            "from the report to the close: %s. Median minutes from news to report: %s."
            % (sp.get("n", 0), f(sp.get("move_before_report"), "%+.2f%%"), f(sp.get("move_after_report"), "%+.2f%%"),
               f(sp.get("median_report_lag_min"), "%.0f")),
            "Material filings measured: %d (%d in market hours). Median minutes from filing to our capture (market hours): %s. "
            "Median share of the day's move already done when we saw it: %s. The move kept going after we saw it: %s of the time."
            % (sf.get("n", 0), sf.get("market_hours_n", 0), f(sf.get("median_lag_min"), "%.0f"),
               f(sf.get("median_share_gone"), "%.2f"), f(sf.get("continued_pct"), "%.0f%%")), ""]
    for g, vals in sc["by"].items():
        out += ["## By %s" % g.replace("_", " "), "", head] + [_line(v, s) for v, s in vals.items()] + [""]
    return "\n".join(out)


def eod_message(todays, sc):
    if not todays:
        return None
    lines = ["<b>News picks, end of day</b>"]
    for r in todays:
        lines.append("%s %s: %+.2f%% (vs Nifty %s), %s" % (
            telegram.esc(r["symbol"]), r["direction"], r.get("ret_1d") or 0,
            ("%+.2f%%" % r["alpha_1d"]) if r.get("alpha_1d") is not None else "-",
            (r.get("trade") or {}).get("status", "")))
    p = sc["picks"]
    if p.get("n"):
        lines.append("All news picks so far: %d, right on day 1 %d%%, average %+.2f%%. Seen-not-picked: %s."
                     % (p["n"], p["hit_1d"], p["ret_1d"],
                        ("%d, %+.2f%%" % (sc["seen"]["n"], sc["seen"]["ret_1d"])) if sc["seen"].get("n") else "none yet"))
    return "\n".join(lines)

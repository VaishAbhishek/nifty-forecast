"""Exchange filings for F&O stocks, from every source the VM can reach, with categories and amounts.

Sources, tried in this order (whichever answer are merged):
    nse_rss   NSE's announcements RSS feed (nsearchives.nseindia.com)
    nse_api   NSE's corporate-announcements JSON (needs the site's cookies first)
    bse_api   BSE's announcements API (refused the Oracle VM with HTTP 403 in Nov 2026)

    python3 -m momentum.run filings        # one pass: new F&O filings -> momentum/filings/<date>.jsonl,
                                           # Telegram alert for material ones during market hours
    python3 -m momentum.run filingsprobe   # prints which sources answer from this machine

Advisory and read-only: GET requests only, nothing is posted anywhere but Telegram.
"""
import gzip
import hashlib
import http.cookiejar
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, time as dtime, timedelta

from forecast import net, store
from forecast.config import IST

from . import api, calc

NSE_RSS = "https://nsearchives.nseindia.com/content/RSS/Online_announcements.xml"
NSE_HOME = "https://www.nseindia.com/companies-listing/corporate-filings-announcements"
NSE_API = "https://www.nseindia.com/api/corporate-announcements?index=equities"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}
SEEN = "cache/filings_seen.json"

# (category, words in the headline or exchange category). First match wins, so order matters.
RULES = [
    ("noise", ("newspaper", "trading window", "loss of share certificate", "duplicate share", "investor meet",
               "analyst meet", "analysts/institutional investor meet", "audio recording", "transcript",
               "change in rta", "certificate under regulation 74", "reg. 74(5)", "74(5)", "closure of trading",
               "esop", "esos", "allotment of equity shares under esop", "compliance certificate", "postal ballot")),
    ("results", ("financial result", "financial results", "quarterly result", "unaudited", "audited result",
                 "outcome of board meeting", "q1 result", "q2 result", "q3 result", "q4 result")),
    ("board_meeting", ("board meeting intimation", "intimation of board meeting", "prior intimation", "board meeting to consider")),
    ("rating", ("credit rating", "rating agency", "crisil", "icra", "care ratings", "india ratings", "brickwork", "acuite")),
    ("regulatory", ("sebi", "show cause", "penalty", "order passed", "court", "nclt", "tribunal", "income tax", "gst demand",
                    "warning letter", "usfda", "us fda", "form 483", "import alert", "eir", "establishment inspection",
                    "raid", "search and seizure", "litigation", "arbitration", "cci")),
    ("order", ("order", "contract", "letter of award", "loa", "letter of intent", "loi", "tender", "work order", "bagged", "secures", "wins")),
    ("deal", ("acquisition", "acquire", "merger", "amalgamation", "demerger", "scheme of arrangement", "stake", "joint venture",
              "divest", "sale of", "slump sale", "block deal", "bulk deal", "open offer", "buyback", "buy-back", "takeover")),
    ("fundraise", ("qip", "qualified institutions placement", "rights issue", "preferential issue", "fund raising", "ncd",
                   "debentures", "commercial paper", "warrants")),
    ("insider", ("sast", "regulation 29", "regulation 31", "pledge", "encumbrance", "insider trading", "pit", "promoter")),
    ("management", ("resignation", "resigns", "appointment", "chief executive", "ceo", "cfo", "managing director",
                    "whole-time director", "key managerial", "auditor")),
    ("operations", ("plant", "shutdown", "fire", "accident", "strike", "production", "capacity", "commissioning",
                    "launch", "approval", "anda", "license", "licence", "monthly sales", "business update")),
    ("dividend", ("dividend", "record date", "bonus", "split", "sub-division")),
]
MATERIAL = {"results", "rating", "regulatory", "order", "deal", "fundraise", "insider", "management", "operations"}
AMOUNT = re.compile(r"(?:rs\.?|inr|₹)\s*([\d,]+(?:\.\d+)?)\s*(crores?|cr\.?|lakhs?|lacs?|millions?|mn|billions?|bn)\b", re.I)
AMOUNT2 = re.compile(r"([\d,]+(?:\.\d+)?)\s*(crores?|cr\.?)\b", re.I)


# Legal boilerplate in almost every filing ("disclosure under Regulation 30 of SEBI (LODR) ...").
# It contains "sebi", so without this nearly every routine filing was classed as regulatory.
BOILERPLATE = re.compile(
    r"sebi\s*\((?:listing obligations\s*(?:and|&)\s*disclosure requirements?|lodr|prohibition of insider trading|"
    r"substantial acquisition of shares and takeovers|sast|depositories and participants)\)\s*(?:regulations?)?,?\s*(?:20\d\d)?"
    r"|(?:under\s+)?regulations?\s*\d+[a-z]?(?:\s*\(\d+\))*(?:\s*(?:and|&|,)\s*\d+[a-z]?(?:\s*\(\d+\))*)*\s*(?:of\s+)?", re.I)


def classify(headline, category=""):
    text = BOILERPLATE.sub(" ", "%s %s" % (str(headline or "").lower(), str(category or "").lower()))
    for cat, words in RULES:
        for w in words:
            if re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(w), text):
                return cat
    return "other"


def amount_crore(text):
    """The largest rupee amount mentioned, in crore, or None."""
    best = None
    for rx in (AMOUNT, AMOUNT2):
        for m in rx.finditer(str(text or "")):
            try:
                v = float(m.group(1).replace(",", ""))
            except ValueError:
                continue
            u = m.group(2).lower()
            v = v if u.startswith("cr") else v / 100 if u.startswith(("lakh", "lac")) else \
                v / 10 if u.startswith(("million", "mn")) else v * 100
            best = v if best is None else max(best, v)
        if best is not None:
            return round(best, 1)
    return None


def parse_time(s):
    """Exchange time strings -> aware IST datetime, or None."""
    s = str(s or "").strip()
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s)
        return dt.astimezone(IST) if dt.tzinfo else dt.replace(tzinfo=IST)
    except ValueError:
        pass
    for fmt in ("%d-%b-%Y %H:%M:%S", "%d-%b-%Y %H:%M", "%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S",
                "%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z", "%d %b %Y %H:%M:%S"):
        try:
            dt = datetime.strptime(s, fmt)
        except ValueError:
            continue
        return dt.astimezone(IST) if dt.tzinfo else dt.replace(tzinfo=IST)
    return None


def _open(url, headers, opener, timeout=20):
    req = urllib.request.Request(url, headers=dict(UA, **(headers or {})))
    with opener.open(req, timeout=timeout) as r:
        body = r.read()
    return gzip.decompress(body) if body[:2] == b"\x1f\x8b" else body


def nse_rss():
    status, body = net.request(NSE_RSS, headers=dict(UA, Accept="application/rss+xml, text/xml"), timeout=20, retries=1)
    root = ET.fromstring(body)
    out = []
    for it in root.iter("item"):
        g = lambda k: (it.findtext(k) or "").strip()
        title, desc = g("title"), g("description")
        out.append({"source": "nse_rss", "company": title.split(" - ")[0].strip(), "symbol_hint": title.split(" - ")[0].strip().upper(),
                    "headline": (desc or title)[:400], "category": "", "time": g("pubDate"), "url": g("link")})
    return out


def nse_api(day=None):
    """The whole day's filings when NSE accepts a date range (from_date/to_date, dd-mm-yyyy);
    otherwise its default list, which holds only the latest ~20."""
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    _open(NSE_HOME, {"Accept": "text/html"}, opener)
    rows = []
    if day:
        d = "%s-%s-%s" % (day[8:10], day[5:7], day[:4])
        try:
            js = json.loads(_open(NSE_API + "&from_date=%s&to_date=%s" % (d, d),
                                  {"Accept": "application/json", "Referer": NSE_HOME}, opener, timeout=30))
            rows = js if isinstance(js, list) else (js or {}).get("data") or []
        except Exception:
            rows = []
    if not rows:
        js = json.loads(_open(NSE_API, {"Accept": "application/json", "Referer": NSE_HOME}, opener))
        rows = js if isinstance(js, list) else (js or {}).get("data") or []
    return [{"source": "nse_api", "company": r.get("sm_name") or "", "symbol_hint": str(r.get("symbol") or "").upper(),
             "headline": (r.get("attchmntText") or r.get("desc") or "")[:400], "category": r.get("desc") or "",
             "time": r.get("an_dt") or r.get("sort_date"), "url": r.get("attchmntFile")} for r in rows]


def bse_api(day):
    return [dict(r, source="bse_api", symbol_hint="") for r in api.bse_announcements(day, day, max_pages=3)]


def fetch_all(now):
    """Every reachable source, merged. Returns (items, health {source: {"ok", "n", "error"}})."""
    day = now.date().isoformat()
    health, items = {}, []
    for name, fn in (("nse_rss", nse_rss), ("nse_api", lambda: nse_api(day)), ("bse_api", lambda: bse_api(day))):
        try:
            got = fn()
            items += got
            health[name] = {"ok": True, "n": len(got)}
        except Exception as e:
            health[name] = {"ok": False, "n": 0, "error": str(e)[:160]}
    return items, health


def match(items, universe):
    """Attach the F&O symbol (by exchange symbol first, then company name), category, amount and an id."""
    by_name = {}
    for sym, u in universe.items():
        for n in (u.get("name"), sym):
            k = calc.norm_name(n)
            if k:
                by_name.setdefault(k, sym)
    out = []
    for it in items:
        sym = it.get("symbol_hint") if it.get("symbol_hint") in universe else by_name.get(calc.norm_name(it.get("company")))
        if not sym:
            continue
        t = parse_time(it.get("time"))
        cat = classify(it.get("headline"), it.get("category"))
        amt = amount_crore(it.get("headline"))
        key = "%s|%s|%s" % (sym, (t.isoformat() if t else ""), re.sub(r"\W+", "", str(it.get("headline") or "").lower())[:80])
        out.append({"id": hashlib.sha1(key.encode()).hexdigest()[:12], "symbol": sym, "source": it.get("source"),
                    "company": it.get("company"), "headline": it.get("headline"), "exch_category": it.get("category"),
                    "category": cat, "amount_cr": amt, "material": cat in MATERIAL,
                    "published": t.isoformat(timespec="seconds") if t else None, "url": it.get("url")})
    # the same filing from two sources: keep one (same symbol, headline start, within 10 minutes)
    out.sort(key=lambda r: (r["symbol"], r["published"] or ""))
    keep = []
    for r in out:
        p = keep[-1] if keep else None
        if p and p["symbol"] == r["symbol"] and p["headline"][:60].lower() == r["headline"][:60].lower():
            continue
        keep.append(r)
    return keep


def market_hours(now):
    return dtime(9, 15) <= now.time() <= dtime(15, 30)


def alert_text(rows, quotes, before_open=False):
    lines = (["\U0001f4f0 <b>NEWS BEFORE THE OPEN (F&O filings)</b>",
              "<i>Filed after the close: the market has not traded this yet. It will show up in the 09:15 gap.</i>"]
             if before_open else ["\U0001f4f0 <b>NEW FILING, market open</b> (seen about 2 min after filing)"])
    for r in rows[:10]:
        q = quotes.get(r["symbol"]) or {}
        px = ((" | closed %+.1f%% today" if before_open else " | now %+.1f%% on the day") % q["chg"]) if q.get("chg") is not None else ""
        if q.get("from_open") is not None and not before_open:
            px += ", %+.1f%% since the open" % q["from_open"]
        ctx = []
        if q.get("usual_move"):
            ctx.append("usual day %.1f%%" % q["usual_move"])
        if q.get("news_day_move"):
            ctx.append("typical news day %.1f%%" % q["news_day_move"])
        if q.get("continued_pct") is not None:
            ctx.append("continued next day %d%% of the time" % q["continued_pct"])
        px += ("\n<i>%s</i>" % "; ".join(ctx)) if ctx else ""
        amt = (" | Rs %s cr" % ("{:,.0f}".format(r["amount_cr"]))) if r.get("amount_cr") else ""
        pub = (r.get("published") or "")[11:16]
        lines.append("<b>%s</b> %s%s%s\n%s" % (r["symbol"], r["category"], amt, px, esc(r["headline"][:180]))
                     + (" <i>(filed %s)</i>" % pub if pub else ""))
    if len(rows) > 10:
        lines.append("... and %d more in momentum/filings" % (len(rows) - 10))
    lines.append("<i>Unfiltered exchange filings, matched by category only. Not a trade signal on its own.</i>")
    return "\n".join(lines)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ jobs

WINDOW = (dtime(7, 0), dtime(22, 0))
ALERT_MAX_AGE = timedelta(minutes=60)     # do not alert on old filings caught late (e.g. the first run of the day)
# Outside market hours: alert the filings most likely to gap the stock, as soon as they are seen
# (evenings until 22:00 and from 07:00), so they arrive before the 09:15 open, not after it.
OFF_HOURS_ALWAYS = {"results", "regulatory"}
RATING_MOVE = re.compile(r"upgrad|downgrad|negative|watch|outlook revised|revised", re.I)   # plain "Credit Rating" filings are mostly reaffirmations
OFF_HOURS_SIZED = {"order", "deal", "fundraise"}     # only when the filing names Rs 500 crore or more
OFF_HOURS_MIN_CR = 500.0


def alert_off_hours(r):
    """Worth a ping in the evening or early morning; everything else waits for the 08:50 digest."""
    c = r.get("category")
    if c == "rating":
        return bool(RATING_MOVE.search(r.get("headline") or ""))
    return c in OFF_HOURS_ALWAYS or c in OFF_HOURS_SIZED and (r.get("amount_cr") or 0) >= OFF_HOURS_MIN_CR
OFF_HOURS_MAX_AGE = timedelta(hours=12)   # the 07:00 run picks up what was filed overnight
DIGEST_AT = (dtime(8, 45), dtime(9, 5))   # one overnight digest before the pre-open auction (09:00-09:08)
DIGEST_SENT = "cache/filings_digest.json"
_PRIORITY = ["results", "deal", "order", "regulatory", "rating", "fundraise", "insider", "management", "operations"]


def last_close(now):
    """15:30 of the previous weekday (holidays are ignored: a slightly longer window does no harm)."""
    d = now.date() - timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return datetime.combine(d, dtime(15, 30), now.tzinfo)


def overnight(now):
    """Material F&O filings published since the last close, one line per filing, highest-impact first."""
    lo = last_close(now)
    rows, ids = [], set()
    for k in range(6):
        for r in store.load("momentum/filings/%s.jsonl" % (now.date() - timedelta(days=k)).isoformat()):
            pub = parse_time(r.get("published"))
            if r.get("material") and pub and lo <= pub <= now and r["id"] not in ids:
                ids.add(r["id"])
                rows.append(r)
    rank = {c: i for i, c in enumerate(_PRIORITY)}
    rows.sort(key=lambda r: (rank.get(r["category"], 99), -(r.get("amount_cr") or 0), r["symbol"]))
    return rows


def digest_text(rows, now):
    lines = ["\U0001f305 <b>OVERNIGHT NEWS DIGEST</b> %s" % now.strftime("%d %b"),
             "Material F&O filings since yesterday's 15:30 close, before the 09:00 pre-open. Biggest kinds first."]
    if not rows:
        lines.append("No material filings overnight.")
    by = {}
    for r in rows:
        by.setdefault(r["symbol"], []).append(r)
    for sym, rs in list(by.items())[:15]:
        bits = []
        for r in rs[:3]:
            amt = (" Rs %s cr" % "{:,.0f}".format(r["amount_cr"])) if r.get("amount_cr") else ""
            bits.append("%s%s (%s): %s" % (r["category"], amt, (r.get("published") or "")[11:16], esc(r["headline"][:120])))
        lines.append("<b>%s</b> - %s" % (sym, "\n   ".join(bits)))
    if len(by) > 15:
        lines.append("... and %d more stocks in momentum/filings" % (len(by) - 15))
    lines.append("<i>Overnight news moves the 09:15 gap. In Dec 2026 many big overnight gaps reversed after the open: "
                 "wait for the 09:20 trade calls before acting.</i>")
    return "\n".join(lines)


def cmd_filings(args, now_fn, telegram):
    """One pass. Runs every day (filings also come out in the evening and at weekends)."""
    now = now_fn()
    if not (WINDOW[0] <= now.time() <= WINDOW[1]) and not args.force:
        return 0
    today = now.date().isoformat()
    universe = api.load_universe()["stocks"]
    items, health = fetch_all(now)
    rows = match(items, universe)
    seen = store.read_json(SEEN, {}) or {}
    new = [r for r in rows if r["id"] not in seen]
    for r in new:
        r["seen"] = now.isoformat(timespec="seconds")
        seen[r["id"]] = today
    cutoff = (now - timedelta(days=10)).date().isoformat()
    seen = {k: v for k, v in seen.items() if v >= cutoff}
    alert = []
    before_open = not market_hours(now)
    for r in new:
        pub = parse_time(r.get("published"))
        if not (r["material"] and pub):
            continue
        if not before_open and now - pub <= ALERT_MAX_AGE:
            alert.append(r)
        elif before_open:
            if alert_off_hours(r) and now - pub <= OFF_HOURS_MAX_AGE and pub >= last_close(now) - timedelta(minutes=30):
                alert.append(r)
    quotes = {}
    if alert:
        try:
            q = api.quotes([universe[r["symbol"]]["eq"] for r in alert])
            try:
                from forecast.config import CONFIG_DIR
                hist = json.loads((CONFIG_DIR / "news_history.json").read_text()).get("stocks") or {}
            except Exception:
                hist = {}
            for r in alert:
                e = q.get(universe[r["symbol"]]["eq"]) or {}
                if e.get("last") and e.get("prev"):
                    h = hist.get(r["symbol"]) or {}
                    quotes[r["symbol"]] = {"last": e["last"], "chg": calc.r2(calc.pct(e["last"], e["prev"])), "volume": e.get("volume"),
                                           "from_open": calc.r2(calc.pct(e["last"], e["open"])) if e.get("open") else None,
                                           "usual_move": h.get("usual_move"), "news_day_move": h.get("median_move"),
                                           "continued_pct": h.get("next_day_continued_pct")}
                    r["price_at_seen"] = quotes[r["symbol"]]
        except Exception as ex:
            store.log("momentum filings: quotes for alerts failed: %s" % ex)
    if new:
        p = store._path("momentum/filings/%s.jsonl" % today)
        with open(p, "a") as f:
            for r in new:
                f.write(json.dumps(r, sort_keys=True) + "\n")
    store.write_json(SEEN, seen)
    if alert and not getattr(args, "no_telegram", False):
        telegram.send(alert_text(alert, quotes, before_open=before_open), args.dry_run)
    if not before_open:
        try:
            pend = store.read_json(PENDING, {}) or {}
            for r in alert:
                q = quotes.get(r["symbol"]) or {}
                if q.get("last") and r["symbol"] not in {v["symbol"] for v in pend.values() if v.get("date") == today}:
                    pend[r["id"]] = {"date": today, "symbol": r["symbol"], "category": r["category"], "headline": r["headline"][:200],
                                     "published": r.get("published"), "seen": r["seen"], "px": q["last"], "vol": q.get("volume"),
                                     "usual_move": q.get("usual_move")}
            store.write_json(PENDING, pend)
            confirm_pass(now, universe, pend, args, telegram)
        except Exception as ex:
            store.log("momentum filings: confirmation pass failed: %s" % ex)
    # one digest of everything material since the last close, just before the pre-open auction
    if now.weekday() < 5 and DIGEST_AT[0] <= now.time() <= DIGEST_AT[1] and not getattr(args, "no_telegram", False):
        sent = store.read_json(DIGEST_SENT, {}) or {}
        if sent.get("date") != today:
            try:
                telegram.send(digest_text(overnight(now), now), args.dry_run)
                store.write_json(DIGEST_SENT, {"date": today, "at": now.isoformat(timespec="seconds")})
            except Exception as ex:
                store.log("momentum filings: digest failed: %s" % ex)
    ok = any(h["ok"] for h in health.values())
    store.set_status("momentum_filings", ok, [{"name": k, "ok": v["ok"], "detail": ("%d items" % v["n"]) if v["ok"] else v.get("error", "")}
                                              for k, v in health.items()],
                     {"matched": len(rows), "new": len(new), "alerted": len(alert)})
    store.log("momentum filings: %s; %d F&O matched, %d new, %d alerted"
              % (", ".join("%s %s" % (k, "ok %d" % v["n"] if v["ok"] else "FAILED") for k, v in health.items()),
                 len(rows), len(new), len(alert)))
    return 0


# ------------------------------------------------------------------ news + move confirmation
#
# A filing on its own is not a trade: of 100 market-hours filings in Dec 2026 only 7 moved 2%+
# by the close, and the category did not say which. The ones that did (ZYDUSLIFE, APARINDS,
# JUBLFOOD) started moving on heavy volume within minutes. So after each filing alert the stock is
# watched for up to an hour; when price runs away from the filing price on 2x+ volume, a
# NEWS + MOVE alert goes out with entry, stop at the filing price and a 2R target. Every alert is
# logged to momentum/newsmove/<date>.jsonl and scored at the end of the day (score_newsmove).

PENDING = "cache/filings_pending.json"
CONFIRM_WINDOW = timedelta(minutes=60)
CONFIRM_MIN_MIN = 4             # give the market a few minutes
CONFIRM_MOVE = 0.8              # % from the filing price, at least
CONFIRM_MOVE_X_USUAL = 0.4      # ... and at least 0.4x the stock's usual whole-day move
CONFIRM_PACE = 2.0              # volume since the filing vs the day's pace before it
CONFIRM_LAST_ENTRY = dtime(14, 30)
MIN_RISK_PCT = 0.5


def confirm_check(p, q, now):
    """None, or a signal dict when the stock has moved away from its filing price on heavy volume."""
    seen = parse_time(p["seen"])
    mins = (now - seen).total_seconds() / 60
    if mins < CONFIRM_MIN_MIN or not q.get("last") or not p.get("px"):
        return None
    move = calc.pct(q["last"], p["px"])
    need = max(CONFIRM_MOVE, CONFIRM_MOVE_X_USUAL * (p.get("usual_move") or 0))
    if abs(move) < need:
        return None
    open_dt = datetime.combine(seen.date(), dtime(9, 15), seen.tzinfo)
    before_min = max(5.0, (seen - open_dt).total_seconds() / 60)
    pace = None
    if p.get("vol") and q.get("volume"):
        rate_before = p["vol"] / before_min
        rate_after = (q["volume"] - p["vol"]) / max(1.0, mins)
        pace = rate_after / rate_before if rate_before > 0 else None
    if pace is None or pace < CONFIRM_PACE:
        return None
    up = move > 0
    entry = q["last"]
    stop = p["px"]
    if abs(entry - stop) / entry * 100 < MIN_RISK_PCT:
        stop = entry * (1 - MIN_RISK_PCT / 100) if up else entry * (1 + MIN_RISK_PCT / 100)
    risk = abs(entry - stop)
    return {"symbol": p["symbol"], "direction": "UP" if up else "DOWN", "entry": calc.r2(entry), "stop": calc.r2(stop),
            "target": calc.r2(entry + 2 * risk if up else entry - 2 * risk), "risk": calc.r2(risk),
            "move": calc.r2(move), "minutes": round(mins), "pace": calc.r2(pace, 1), "need": calc.r2(need)}


def confirm_pass(now, universe, pend, args, telegram):
    if not market_hours(now):
        return
    today = now.date().isoformat()
    live = {k: v for k, v in pend.items() if v.get("date") == today and not v.get("done")
            and now - parse_time(v["seen"]) <= CONFIRM_WINDOW and v["symbol"] in universe}
    if not live:
        return
    q = api.quotes([universe[v["symbol"]]["eq"] for v in live.values()])
    sigs = []
    for k, p in live.items():
        e = q.get(universe[p["symbol"]]["eq"]) or {}
        s = confirm_check(p, e, now)
        if s and now.time() <= CONFIRM_LAST_ENTRY:
            s.update(filing=p, time=now.strftime("%H:%M"), date=today)
            pend[k]["done"] = True
            sigs.append(s)
    if not sigs:
        store.write_json(PENDING, pend)
        return
    try:
        from . import run as _run
        feats = (store.read_json("momentum/latest.json") or {}).get("stocks") or {}
        for s in sigs:
            try:
                s["option"] = _run.plan_option({"symbol": s["symbol"], "direction": s["direction"], "confirm": s["entry"],
                                                "cancel": s["stop"]}, universe, feats)
            except Exception as ex:
                s["option"] = None
                store.log("momentum filings: option for %s failed: %s" % (s["symbol"], ex))
    except Exception as ex:
        store.log("momentum filings: option planning unavailable: %s" % ex)
    store.write_json(PENDING, pend)
    path = store._path("momentum/newsmove/%s.jsonl" % today)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as fh:
        for s in sigs:
            fh.write(json.dumps(s, sort_keys=True, default=str) + "\n")
    if not getattr(args, "no_telegram", False):
        telegram.send(newsmove_text(sigs), args.dry_run)


def newsmove_text(sigs):
    from . import brief
    lines = ["\U0001f680\U0001f680 <b>NEWS + MOVE CONFIRMED</b> \U0001f680\U0001f680"]
    for s in sigs:
        icon = "\U0001f7e2" if s["direction"] == "UP" else "\U0001f534"
        word = "BUY" if s["direction"] == "UP" else "SELL"
        f = s["filing"]
        lines.append("\n%s <b>%s %s</b>: %+.1f%% in %d min since the filing, volume %.1fx the day's pace"
                     % (icon, s["symbol"], s["direction"], s["move"], s["minutes"], s["pace"] or 0))
        lines.append("<i>%s (%s, filed %s)</i>" % (esc(f["headline"][:150]), f["category"], (f.get("published") or "")[11:16]))
        lines.append("%s near %.2f, stop %.2f (the price when the filing came out), target %.2f (2R), out by 15:00."
                     % (word, s["entry"], s["stop"], s["target"]))
        if s.get("option"):
            lines.append(esc(brief.option_line(s["symbol"], s["option"])))
    lines.append("<i>New alert type (Dec 2026), scored every evening; not yet proven. Advisory only.</i>")
    return "\n".join(lines)


def score_newsmove(today, universe, sleep=0.0):
    """End of day: walk each NEWS + MOVE alert through the 1-minute bars: stop, 2R target or 15:00 exit."""
    import time as _t
    path = "momentum/newsmove/%s.jsonl" % today
    rows = store.load(path)
    out = []
    for s in rows:
        if s.get("result"):
            out.append(s)
            continue
        try:
            bars = [b for b in api.intraday(universe[s["symbol"]]["eq"], 1) if b["date"] == today]
            h, m = (int(x) for x in s["time"].split(":"))
            after = [b for b in bars if (b["ts"].hour, b["ts"].minute) > (h, m)]
            up = s["direction"] == "UP"
            res, px = "15:00 exit", None
            for b in after:
                if (b["ts"].hour, b["ts"].minute) >= (15, 0):
                    px = b["o"]
                    break
                if (b["l"] <= s["stop"]) if up else (b["h"] >= s["stop"]):
                    res, px = "stop", s["stop"]
                    break
                if (b["h"] >= s["target"]) if up else (b["l"] <= s["target"]):
                    res, px = "target", s["target"]
                    break
            if px is None and after:
                px = after[-1]["c"]
            if px is not None:
                s["result"], s["exit"] = res, calc.r2(px)
                s["r"] = calc.r2((px - s["entry"]) / s["risk"] * (1 if up else -1)) if s.get("risk") else None
        except Exception as ex:
            store.log("momentum newsmove score %s failed: %s" % (s.get("symbol"), ex))
        out.append(s)
        if sleep:
            _t.sleep(sleep)
    if rows:
        store.rewrite(out, path)
    return out


def cmd_probe(args, now_fn):
    now = now_fn()
    items, health = fetch_all(now)
    print("Filings sources from this machine (%s):" % now.strftime("%Y-%m-%d %H:%M IST"))
    for k, v in health.items():
        print("  %-8s %s" % (k, ("OK, %d items" % v["n"]) if v["ok"] else "FAILED: %s" % v.get("error", "")))
    try:
        rows = match(items, api.load_universe()["stocks"])
        print("Matched to F&O stocks: %d. Latest material ones:" % len(rows))
        for r in sorted([r for r in rows if r["material"]], key=lambda r: r["published"] or "", reverse=True)[:8]:
            print("  %s %-12s %-11s %s" % ((r["published"] or "")[:16], r["symbol"], r["category"], r["headline"][:80]))
    except Exception as e:
        print("Matching failed: %s" % e)
    return 0 if any(v["ok"] for v in health.values()) else 1


# ------------------------------------------------------------------ speed (run inside eod)

def _px_at(bars, t):
    """Open of the first bar at or after time t (datetime.time), else the last close."""
    for b in bars:
        if b["ts"].time() >= t:
            return b["o"]
    return bars[-1]["c"] if bars else None


def speed(today, prev_session, universe, eod_stocks, sleep=0.0):
    """For material filings published between the last session's close and today's close:
    how much of the move had happened before we saw it, and what came after."""
    import time as _t
    lo = "%sT15:30" % prev_session
    hi = "%sT15:30" % today
    rows = []
    for day in sorted({prev_session, today}):
        rows += store.load("momentum/filings/%s.jsonl" % day)
    rows = [r for r in rows if r.get("material") and r.get("published") and lo <= r["published"][:16] <= hi and r.get("seen")]
    done = {(x["date"], x["id"]) for x in store.load("momentum/latency.jsonl")}
    out = []
    for r in rows:
        if (today, r["id"]) in done or r["symbol"] not in universe:
            continue
        try:
            bars = [b for b in api.intraday(universe[r["symbol"]]["eq"], 1) if b["date"] == today]
            if len(bars) < 30:
                continue
            st = eod_stocks.get(r["symbol"]) or {}
            prev = st["close"] / (1 + st["chg"] / 100) if st.get("close") and st.get("chg") is not None else None
            pub, seen = parse_time(r["published"]), parse_time(r["seen"])
            open_t = dtime(9, 15)
            p_pub = prev if pub.date().isoformat() < today or pub.time() < open_t else _px_at(bars, pub.time())
            p_seen = bars[0]["o"] if seen.date().isoformat() < today or seen.time() < open_t else _px_at(bars, seen.time())
            close = bars[-1]["c"]
            if not (p_pub and p_seen and close):
                continue
            before, after = calc.pct(p_seen, p_pub), calc.pct(close, p_seen)
            tot = abs(before) + abs(after)
            out.append({"date": today, "id": r["id"], "symbol": r["symbol"], "category": r["category"],
                        "published": r["published"], "seen": r["seen"],
                        "lag_min": round((seen - pub).total_seconds() / 60, 1),
                        "pre_market": pub.time() < open_t or pub.date().isoformat() < today,
                        "move_before": calc.r2(before), "move_after": calc.r2(after),
                        "share_gone": calc.r2(abs(before) / tot) if tot >= 0.3 else None,
                        "continued": (before * after > 0) if abs(before) >= 0.3 else None})
        except Exception as e:
            store.log("momentum speed: %s failed: %s" % (r["symbol"], e))
        if sleep:
            _t.sleep(sleep)
    if out:
        store.append(out, "momentum/latency.jsonl")
    return len(out)


def speed_summary(rows):
    if not rows:
        return {"n": 0}
    lag = [r["lag_min"] for r in rows if r.get("lag_min") is not None and not r.get("pre_market")]
    gone = [r["share_gone"] for r in rows if r.get("share_gone") is not None]
    cont = [r["continued"] for r in rows if r.get("continued") is not None]
    return {"n": len(rows), "market_hours_n": len(lag),
            "median_lag_min": calc.median(lag) if lag else None,
            "median_share_gone": calc.r2(calc.median(gone)) if gone else None,
            "continued_pct": calc.r2(sum(cont) / len(cont) * 100, 0) if cont else None}

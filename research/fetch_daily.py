"""Download daily candles for every NSE equity (instrument type EQ) plus Nifty 50, for the swing study.

Read-only (GET requests to Upstox only). Not a scheduled job: run once by hand with
    bash research/run_fetch.sh daily
Writes to ~/nifty-research-data/daily, never to the forecast or momentum data folders.

Output:
    daily/all.csv.gz          columns sym,date,o,h,l,c,v   (one row per stock per day)
    daily/manifest.json       counts, failures
Per-stock pieces are kept in daily/raw/ (not pushed) so a re-run resumes.
"""
import argparse
import csv
import gzip
import json
import os
import sys
import time
from datetime import date, datetime, timedelta

from forecast import net
from forecast.config import IST
from momentum import api
from research.fetch_minutes import OUT, PACE_S, log

NIFTY = ("NIFTY50", "NSE_INDEX|Nifty 50")


def equity_keys():
    """{trading symbol: instrument key} for every NSE equity of type EQ in today's instruments file."""
    _, raw = net.request(api.NSE_FILE, timeout=90, retries=2)
    out = {}
    for r in api.iter_objects(raw):
        if r.get("segment") == "NSE_EQ" and r.get("instrument_type") == "EQ" and r.get("instrument_key"):
            sym = str(r.get("trading_symbol") or "").upper()
            if sym:
                out[sym] = r["instrument_key"]
    return out


def fetch(key, frm, to):
    """Whole range in one call if Upstox allows it, else one year at a time."""
    try:
        return api.daily(key, frm.isoformat(), to.isoformat())
    except Exception:
        bars, y = [], frm.year
        while y <= to.year:
            a, b = max(frm, date(y, 1, 1)), min(to, date(y, 12, 31))
            for attempt in range(3):
                try:
                    bars.extend(api.daily(key, a.isoformat(), b.isoformat()))
                    break
                except Exception:
                    if attempt == 2:
                        raise
                    time.sleep(2.0 * (attempt + 1))
            time.sleep(PACE_S)
            y += 1
        return bars


def run(start, end, limit=None):
    log("reading the instruments file")
    keys = equity_keys()
    items = sorted(keys.items())
    if limit:
        items = items[:limit]
    items.append(NIFTY)
    raw_dir = OUT / "daily" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    log("%d equities + Nifty, %s to %s" % (len(items) - 1, start, end))
    failed, empty, done = [], [], 0
    stamp = end.isoformat()
    for n, (sym, key) in enumerate(items, 1):
        part = raw_dir / ("%s.csv.gz" % sym.replace("/", "_").replace("&", "and"))
        marker = part.with_suffix(".to")
        if part.exists() and marker.exists() and marker.read_text().strip() == stamp:
            done += 1
            continue
        try:
            bars = fetch(key, start, end)
        except Exception as e:
            failed.append("%s: %s" % (sym, str(e)[:120]))
            time.sleep(PACE_S)
            continue
        if not bars:
            empty.append(sym)
        else:
            with gzip.open(part, "wt") as f:
                w = csv.writer(f)
                for b in bars:
                    w.writerow([sym, b["date"], b["o"], b["h"], b["l"], b["c"], int(b["v"])])
            marker.write_text(stamp)
            done += 1
        if n % 100 == 0:
            log("%d/%d done, %d failed, %d empty" % (n, len(items), len(failed), len(empty)))
        time.sleep(PACE_S)

    log("combining")
    dest = OUT / "daily" / "all.csv.gz"
    tmp = dest.parent / ("all.%d.tmp" % os.getpid())     # own name per run, so two runs cannot collide
    rows = 0
    with gzip.open(tmp, "wt", compresslevel=6) as out:
        w = csv.writer(out)
        w.writerow(["sym", "date", "o", "h", "l", "c", "v"])
        for part in sorted(raw_dir.glob("*.csv.gz")):
            with gzip.open(part, "rt") as f:
                for row in csv.reader(f):
                    w.writerow(row)
                    rows += 1
    tmp.replace(dest)
    man = {"created": datetime.now(IST).isoformat(timespec="seconds"), "from": start.isoformat(),
           "to": end.isoformat(), "symbols_ok": done, "rows": rows, "failed": failed, "empty": empty}
    (OUT / "daily" / "manifest.json").write_text(json.dumps(man, indent=1))
    log("done: %d symbols, %d rows, %d failed, %d empty" % (done, rows, len(failed), len(empty)))
    if failed:
        log("first failures: %s" % "; ".join(failed[:5]))
    return 0 if done > 0.9 * len(items) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--from", dest="frm", default="2019-01-01")
    ap.add_argument("--to", dest="to", default=None, help="last day (default: yesterday)")
    ap.add_argument("--limit", type=int, default=None, help="only the first N symbols, for a quick test")
    a = ap.parse_args(argv)
    start = date.fromisoformat(a.frm)
    end = date.fromisoformat(a.to) if a.to else (datetime.now(IST).date() - timedelta(days=1))
    return run(start, end, a.limit)


if __name__ == "__main__":
    sys.exit(main())

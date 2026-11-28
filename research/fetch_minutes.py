"""Download 1-minute candles for the momentum study: 24 stocks, sector indices, Nifty and VIX.

Read-only (GET requests to Upstox only). Not a scheduled job: run it once by hand
with research/run_fetch.sh. It writes to ~/nifty-research-data, never to the
forecast or momentum data folders, and does not touch the EMA bot.

Output, one file per instrument:
    minutes/<NAME>.csv.gz   columns ts,o,h,l,c,v   (ts in IST, oldest first)
    manifest.json           what was fetched, the first and last day, gaps and errors

Months already downloaded are kept in raw/ and skipped on a re-run, so it can be
stopped and started again.
"""
import argparse
import csv
import gzip
import io
import json
import os
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

from forecast import net
from forecast.config import IST
from momentum import api

# Picked once, by sector, from large and liquid F&O stocks. Do not change this list
# after looking at results: that would bias the study towards winners.
STOCKS = {
    "private_banks": ["HDFCBANK", "ICICIBANK", "AXISBANK", "KOTAKBANK"],
    "psu_banks_lenders": ["SBIN", "BANKBARODA", "BAJFINANCE", "SHRIRAMFIN"],
    "it": ["TCS", "INFY", "HCLTECH", "WIPRO"],
    "auto": ["MARUTI", "M&M", "BAJAJ-AUTO", "EICHERMOT"],
    "metals_energy": ["TATASTEEL", "HINDALCO", "RELIANCE", "ONGC"],
    "defence_capgoods": ["LT", "BEL", "HAL", "BHARTIARTL"],
}

# Index name -> other spellings seen in the Upstox instruments file
INDICES = {
    "Nifty 50": [],
    "Nifty Bank": [],
    "Nifty IT": [],
    "Nifty Auto": [],
    "Nifty Metal": [],
    "Nifty PSU Bank": [],
    "Nifty Pvt Bank": ["Nifty Private Bank"],
    "Nifty Fin Service": ["Nifty Financial Services"],
    "Nifty Energy": [],
    "Nifty India Defence": ["Nifty Ind Defence", "NIFTY INDIA DEFENCE"],
    "India VIX": [],
}

OUT = Path(os.environ.get("NR_DATA_DIR") or (Path.home() / "nifty-research-data"))
PACE_S = 0.4       # pause between calls; far below Upstox's documented limits
TIMEOUT_S = 40
TRIES = 4


def log(msg):
    print("%s %s" % (datetime.now(IST).strftime("%H:%M:%S"), msg), flush=True)


def safe_name(name):
    return name.replace(" ", "_").replace("&", "and").replace("/", "_")


def month_ranges(start, end):
    """[(first_day, last_day)] covering start..end, one calendar month each (Upstox caps 1-minute calls at a month)."""
    out = []
    d = date(start.year, start.month, 1)
    while d <= end:
        nxt = date(d.year + (d.month == 12), d.month % 12 + 1, 1)
        out.append((max(d, start), min(nxt - timedelta(days=1), end)))
        d = nxt
    return out


def norm(s):
    return " ".join(str(s or "").upper().replace("-", " ").split())


def resolve_keys(symbols, indices):
    """Stream the NSE instruments file once: equity keys by trading symbol, index keys by name."""
    want_eq = set(symbols)
    alias = {}
    for name, others in indices.items():
        for a in [name] + others:
            alias[norm(a)] = name
    eq, idx = {}, {}
    _, raw = net.request(api.NSE_FILE, timeout=90, retries=2)
    for r in api.iter_objects(raw):
        seg = r.get("segment")
        if seg == "NSE_EQ" and r.get("instrument_type") == "EQ":
            sym = str(r.get("trading_symbol") or "").upper()
            if sym in want_eq and r.get("instrument_key"):
                eq[sym] = r["instrument_key"]
        elif seg == "NSE_INDEX" and r.get("instrument_key"):
            for field in ("name", "trading_symbol"):
                hit = alias.get(norm(r.get(field)))
                if hit and hit not in idx:
                    idx[hit] = r["instrument_key"]
    # Fall back to the usual key form for anything the file did not list
    for name in indices:
        idx.setdefault(name, "NSE_INDEX|" + name)
    return eq, idx


def fetch_month(key, frm, to):
    path = "/v3/historical-candle/%s/minutes/1/%s/%s" % (api._enc(key), to.isoformat(), frm.isoformat())
    last = None
    for attempt in range(TRIES):
        try:
            return api._candles(api._get(path, timeout=TIMEOUT_S))
        except Exception as e:  # network, 429, API error
            last = e
            time.sleep(2.0 * (attempt + 1))
    raise last


def write_csv_gz(path, bars):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["ts", "o", "h", "l", "c", "v"])
    for b in bars:
        w.writerow([b["ts"].strftime("%Y-%m-%d %H:%M"), b["o"], b["h"], b["l"], b["c"], int(b["v"])])
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with gzip.open(tmp, "wt", compresslevel=6) as f:
        f.write(buf.getvalue())
    tmp.replace(path)


def merge_parts(parts, dest):
    """Stream the monthly files, oldest first, into one file. Holds one row at a time,
    so memory stays flat however long the history is (the VM is small and shared with the EMA bot).
    Returns (rows written, sorted list of trading days)."""
    nrows, days, last_ts = 0, [], ""
    if not parts:
        return 0, []
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    with gzip.open(tmp, "wt", compresslevel=6) as out:
        w = csv.writer(out)
        w.writerow(["ts", "o", "h", "l", "c", "v"])
        for part in parts:                      # file names are YYYY-MM, so sorted = oldest first
            with gzip.open(part, "rt") as f:
                rd = csv.reader(f)
                next(rd, None)
                for row in rd:
                    if not row or row[0] <= last_ts:   # duplicates or out of order: skip
                        continue
                    last_ts = row[0]
                    if not days or days[-1] != row[0][:10]:
                        days.append(row[0][:10])
                    w.writerow(row)
                    nrows += 1
    if nrows:
        tmp.replace(dest)
    else:
        tmp.unlink()
    return nrows, days


def run(start, end, only=None):
    symbols = [s for group in STOCKS.values() for s in group]
    log("resolving instrument keys")
    eq, idx = resolve_keys(symbols, INDICES)
    missing = [s for s in symbols if s not in eq]
    if missing:
        log("not found in the instruments file, skipped: %s" % ", ".join(missing))
    targets = [(s, eq[s], "stock") for s in symbols if s in eq] + [(n, k, "index") for n, k in idx.items()]
    if only:
        targets = [t for t in targets if t[0] in only]
    months = month_ranges(start, end)
    log("%d instruments x %d months, %s to %s" % (len(targets), len(months), start, end))

    manifest = {"created": datetime.now(IST).isoformat(timespec="seconds"), "from": start.isoformat(),
                "to": end.isoformat(), "groups": STOCKS, "instruments": {}}
    for n, (name, key, kind) in enumerate(targets, 1):
        raw_dir = OUT / "raw" / safe_name(name)
        errors, empty = [], []
        for frm, to in months:
            part = raw_dir / ("%s.csv.gz" % frm.strftime("%Y-%m"))
            current = to >= end - timedelta(days=3)
            if part.exists() and not current:
                continue
            try:
                bars = fetch_month(key, frm, to)
            except Exception as e:
                errors.append("%s: %s" % (frm.strftime("%Y-%m"), str(e)[:160]))
                time.sleep(PACE_S)
                continue
            if bars:
                write_csv_gz(part, bars)
            else:
                empty.append(frm.strftime("%Y-%m"))
            time.sleep(PACE_S)
        dest = OUT / "minutes" / ("%s.csv.gz" % safe_name(name))
        nrows, days = merge_parts(sorted(raw_dir.glob("*.csv.gz")), dest)
        manifest["instruments"][name] = {
            "key": key, "kind": kind, "file": "minutes/%s.csv.gz" % safe_name(name) if nrows else None,
            "rows": nrows, "days": len(days), "first": days[0] if days else None,
            "last": days[-1] if days else None, "empty_months": empty, "errors": errors}
        merged = nrows
        (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))   # progress survives a crash
        log("[%d/%d] %-20s %7d rows, %3d days, %s to %s%s" % (
            n, len(targets), name, merged, len(days), days[0] if days else "-", days[-1] if days else "-",
            ("  ERRORS %d" % len(errors)) if errors else ""))
    manifest["missing_symbols"] = missing
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
    bad = [k for k, v in manifest["instruments"].items() if not v["rows"]]
    log("done. %d instruments with data, %d without: %s" % (
        len(manifest["instruments"]) - len(bad), len(bad), ", ".join(bad) or "none"))
    return 0 if len(bad) < len(targets) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--from", dest="frm", default="2022-01-01", help="first day (YYYY-MM-DD); Upstox may start later")
    ap.add_argument("--to", dest="to", default=None, help="last day (default: yesterday)")
    ap.add_argument("--only", nargs="*", help="limit to these names, for a quick test")
    a = ap.parse_args(argv)
    start = date.fromisoformat(a.frm)
    end = date.fromisoformat(a.to) if a.to else (datetime.now(IST).date() - timedelta(days=1))
    if end < start:
        sys.exit("--to is before --from")
    return run(start, end, set(a.only) if a.only else None)


if __name__ == "__main__":
    sys.exit(main())

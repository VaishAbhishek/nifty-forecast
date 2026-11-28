"""The one-off 1-minute downloader, on fake data. Run: python3 -m unittest discover -s tests -v"""
import gzip
import csv
import json
import shutil
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

import test_offline  # noqa: F401  sets the fake environment
from forecast.config import IST
from research import fetch_minutes as fm


class MonthRanges(unittest.TestCase):
    def test_cover_and_clip(self):
        r = fm.month_ranges(date(2025, 11, 15), date(2026, 2, 3))
        self.assertEqual(r[0], (date(2025, 11, 15), date(2025, 11, 30)))
        self.assertEqual(r[1], (date(2025, 12, 1), date(2025, 12, 31)))
        self.assertEqual(r[2], (date(2026, 1, 1), date(2026, 1, 31)))
        self.assertEqual(r[-1], (date(2026, 2, 1), date(2026, 2, 3)))


class Run(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.old_out, self.old_resolve, self.old_fetch, self.old_pace = fm.OUT, fm.resolve_keys, fm.fetch_month, fm.PACE_S
        fm.OUT, fm.PACE_S = self.tmp, 0
        fm.resolve_keys = lambda syms, idx: ({s: "NSE_EQ|" + s for s in syms if s != "BEL"},
                                             {n: "NSE_INDEX|" + n for n in idx})
        self.calls = []

        def fetch(key, frm, to):
            self.calls.append((key, frm))
            if key == "NSE_INDEX|India VIX":
                raise RuntimeError("HTTP 400")
            out, d = [], frm
            while d <= to:
                if d.weekday() < 5:
                    for m in (0, 1):
                        ts = datetime(d.year, d.month, d.day, 9, 15 + m, tzinfo=IST)
                        out.append({"ts": ts, "o": 1, "h": 2, "l": 0.5, "c": 1.5, "v": 10})
                d += timedelta(days=1)
            return out
        fm.fetch_month = fetch

    def tearDown(self):
        fm.OUT, fm.resolve_keys, fm.fetch_month, fm.PACE_S = self.old_out, self.old_resolve, self.old_fetch, self.old_pace
        shutil.rmtree(self.tmp)

    def test_files_manifest_and_resume(self):
        fm.run(date(2026, 9, 1), date(2026, 10, 31))
        man = json.loads((self.tmp / "manifest.json").read_text())
        self.assertEqual(man["missing_symbols"], ["BEL"])
        tcs = man["instruments"]["TCS"]
        self.assertEqual(tcs["first"], "2026-09-01")
        self.assertEqual(tcs["last"], "2026-10-30")
        with gzip.open(self.tmp / tcs["file"], "rt") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]["ts"], "2026-09-01 09:15")
        self.assertEqual(len(rows), tcs["rows"])
        self.assertTrue((self.tmp / "minutes" / "MandM.csv.gz").exists())
        vix = man["instruments"]["India VIX"]
        self.assertEqual(vix["rows"], 0)
        self.assertEqual(len(vix["errors"]), 2)
        # a re-run fetches only the last (current) month again
        self.calls.clear()
        fm.run(date(2026, 9, 1), date(2026, 10, 31), only={"TCS"})
        self.assertEqual(self.calls, [("NSE_EQ|TCS", date(2026, 10, 1))])


if __name__ == "__main__":
    unittest.main()


class Daily(unittest.TestCase):
    def test_download_combine_resume(self):
        from research import fetch_daily as fd
        tmp = Path(tempfile.mkdtemp())
        old = (fd.OUT, fd.equity_keys, fd.api.daily, fd.PACE_S)
        calls = []

        def daily(key, frm, to):
            calls.append((key, frm, to))
            if key == "NSE_EQ|BAD":
                raise RuntimeError("HTTP 400")
            d0 = date.fromisoformat(frm)
            return [{"date": (d0 + timedelta(days=i)).isoformat(), "o": 1, "h": 2, "l": 0.5, "c": 1.5, "v": 9}
                    for i in range(3)]
        try:
            fd.OUT, fd.PACE_S = tmp, 0
            fd.equity_keys = lambda: {"AAA": "NSE_EQ|AAA", "BAD": "NSE_EQ|BAD", "M&M": "NSE_EQ|MM"}
            fd.api.daily = daily
            fd.run(date(2025, 1, 1), date(2025, 1, 10))
            man = json.loads((tmp / "daily" / "manifest.json").read_text())
            self.assertEqual(man["symbols_ok"], 3)          # AAA, M&M, Nifty
            self.assertEqual(len(man["failed"]), 1)
            with gzip.open(tmp / "daily" / "all.csv.gz", "rt") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual({r["sym"] for r in rows}, {"AAA", "M&M", "NIFTY50"})
            calls.clear()
            fd.run(date(2025, 1, 1), date(2025, 1, 10))   # resume: only the failed one is asked again
            self.assertTrue(all(c[0] == "NSE_EQ|BAD" for c in calls))
        finally:
            fd.OUT, fd.equity_keys, fd.api.daily, fd.PACE_S = old
            shutil.rmtree(tmp)

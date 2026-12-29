"""Momentum jobs on a fake internet: data -> pre-open -> checks -> end of day, plus the pure calculations.

Run:  python3 -m unittest discover -s tests -v
"""
import gzip
import json
import os
import random
import shutil
import types
import tempfile
import unittest
from datetime import datetime, timedelta, time as dtime
from pathlib import Path
from urllib.parse import unquote_plus as unquote

import test_offline  # noqa: F401  sets the fake environment the forecast modules are imported under
import fake_net
from forecast import net, store, upstox as ux
from momentum import api, brief, calc, run

IST = fake_net.IST
N = 60
SYMS = ["STOCK%02d" % i for i in range(N)]
EQ = {s: "NSE_EQ|INE%04dA01" % i for i, s in enumerate(SYMS)}
FUT = {s: "NSE_FO|%d" % (50000 + i) for i, s in enumerate(SYMS)}
BY_KEY = dict([(v, k) for k, v in EQ.items()] + [(v, k) for k, v in FUT.items()])
NIFTY_FUT = "NSE_FO|49999"


def scale(sym):
    return 0.01 + 0.002 * SYMS.index(sym)


def vol(sym, day):
    r = random.Random(sym + day)
    return int(1e6 * (0.6 + r.random()) * (4 if r.random() < 0.05 else 1))


def stock_days(sym):
    s = scale(sym)
    return [{"date": d["date"], "o": d["o"] * s, "h": d["h"] * s, "l": d["l"] * s, "c": d["c"] * s, "v": vol(sym, d["date"])}
            for d in fake_net.DAYS]


def stock_bars(sym, day):
    s = scale(sym)
    return [[b[0], b[1] * s, b[2] * s, b[3] * s, b[4] * s, 1000 + (i % 7) * 100, 0] for i, b in enumerate(fake_net.minute_bars(day))]


def instruments_file():
    ms = lambda d: int(datetime.fromisoformat(d).replace(hour=15, tzinfo=IST).timestamp() * 1000)  # noqa: E731
    rows = [{"segment": "NSE_INDEX", "instrument_type": "INDEX", "instrument_key": "NSE_INDEX|Nifty 50", "name": "Nifty 50"}]
    for s in SYMS:
        rows.append({"segment": "NSE_EQ", "instrument_type": "EQ", "instrument_key": EQ[s], "trading_symbol": s, "name": s + " LTD"})
        for exp, key in (("2026-12-29", FUT[s] + "9"), ("2026-11-24", FUT[s]), ("2026-10-27", FUT[s] + "8")):
            rows.append({"segment": "NSE_FO", "instrument_type": "FUT", "instrument_key": key, "expiry": ms(exp), "lot_size": 500,
                         "underlying_key": EQ[s], "underlying_symbol": s, "underlying_type": "EQUITY", "name": s + " LTD"})
        rows.append({"segment": "NSE_FO", "instrument_type": "CE", "instrument_key": FUT[s] + "7", "expiry": ms("2026-11-24"),
                     "underlying_key": EQ[s], "underlying_symbol": s, "underlying_type": "EQUITY", "strike_price": 100.0})
    rows.append({"segment": "NSE_FO", "instrument_type": "FUT", "instrument_key": NIFTY_FUT, "expiry": ms("2026-11-24"),
                 "underlying_key": "NSE_INDEX|Nifty 50", "underlying_symbol": "NIFTY", "underlying_type": "INDEX"})
    return gzip.compress(json.dumps(rows).encode())


def quote_row(key, now):
    today = now.date().isoformat()
    sym = BY_KEY.get(key)
    s = scale(sym) if sym else 1.0
    past = [d for d in fake_net.DAYS if d["date"] < today]
    prev = past[-1]["c"] * s
    row = {"instrument_token": key, "symbol": sym or "NIFTY", "last_price": prev, "prev_close_price": prev, "volume": 0,
           "ohlc": {"open": past[-1]["o"] * s, "high": past[-1]["h"] * s, "low": past[-1]["l"] * s, "close": prev,
                    "ts": int(datetime.fromisoformat(past[-1]["date"]).replace(tzinfo=IST).timestamp() * 1000)},
           "last_trade_time": str(int(datetime.fromisoformat(past[-1]["date"]).replace(hour=15, tzinfo=IST).timestamp() * 1000)),
           "indicative_equilibrium_price": 0}
    if today in fake_net.BY_DATE and dtime(9, 0) <= now.time() < dtime(9, 15):
        row["indicative_equilibrium_price"] = fake_net.BY_DATE[today]["o"] * s
        row.update(total_buy_quantity=6000 if sym == "STOCK07" else 1000, total_sell_quantity=2000 if sym == "STOCK07" else 1000)
    if today in fake_net.BY_DATE and now.time() >= dtime(9, 15):
        bars = [b for b in fake_net.minute_bars(today) if datetime.fromisoformat(b[0]) < now.replace(second=0, microsecond=0)] \
            or fake_net.minute_bars(today)[:1]
        row.update(last_price=bars[-1][4] * s, volume=sum(1000 + (i % 7) * 100 for i in range(len(bars))) * (5 if sym == "STOCK07" else 1),
                   last_trade_time=str(int(now.timestamp() * 1000)),
                   ohlc={"open": bars[0][1] * s, "high": max(b[2] for b in bars) * s, "low": min(b[3] for b in bars) * s,
                         "close": bars[-1][4] * s, "ts": int(now.replace(hour=0, minute=0).timestamp() * 1000)},
                   average_price=sum(b[4] for b in bars) / len(bars) * s)
    if key.startswith("NSE_FO|"):
        i = SYMS.index(sym) if sym else 0
        row.update(oi=100000 + i * 900, previous_oi=100000)
    return row


def request(url, method="GET", headers=None, data=None, timeout=12, retries=1):
    """Answers the momentum-specific URLs, and hands everything else to the forecast agent's fake internet."""
    u = unquote(url)
    now = fake_net.now()
    today = now.date().isoformat()

    def ok(payload):
        return 200, json.dumps({"status": "success", "data": payload}).encode()

    if "api.bseindia.com" in url:
        assert method == "GET"
        page = int(u.split("pageno=")[1].split("&")[0])
        rows = [] if page > 1 else [
            {"SLONGNAME": "Stock07 Limited", "HEADLINE": "Order win worth Rs 900 crore", "CATEGORYNAME": "Company Update",
             "SUBCATNAME": "Award of Order", "DissemDT": today + "T07:45:00", "ATTACHMENTNAME": "x.pdf"},
            {"SLONGNAME": "Unlisted Widgets Ltd", "HEADLINE": "Board meeting", "DissemDT": today + "T07:50:00"}]
        return 200, json.dumps({"Table": rows}).encode()
    if url.endswith("/NSE.json.gz"):
        return 200, instruments_file()
    if "ind_nifty500list.csv" in url:
        inds = ["Financial Services", "Information Technology", "Automobile and Auto Components", "Healthcare"]
        lines = ["Company Name,Industry,Symbol,Series,ISIN Code"]
        lines += ["%s Ltd.,%s,%s,EQ,INE%04dA01" % (sy, inds[i % 4], sy, i) for i, sy in enumerate(SYMS)]
        lines += ["Other %d Ltd.,Chemicals,OTHER%d,EQ,INE9%03dZ01" % (i, i, i) for i in range(300)]
        return 200, ("\ufeff" + "\n".join(lines)).encode()
    if "api.upstox.com" in url:
        assert method == "GET", "momentum must only ever GET from Upstox"
        assert (headers or {}).get("Authorization", "").startswith("Bearer ")
        if "/market-quote/quotes" in u:
            keys = u.split("instrument_key=")[1].split(",")
            assert len(keys) <= api.QUOTE_CHUNK
            return ok({k.replace("|", ":"): quote_row(k, now) for k in keys})
        if "/v2/market/fii" in u or "/v2/market/dii" in u:
            ts = int(now.timestamp() * 1000) - 86400000
            rec = {"time_stamp": ts, "buy_amount": 9000.5, "sell_amount": 11000.0, "total_long_contracts": 300, "total_short_contracts": 700}
            segs = [p.split("=")[1] for p in u.split("?")[1].split("&") if p.startswith("data_type=")]
            return ok({seg: [rec, dict(rec, time_stamp=ts - 86400000, buy_amount=1.0)] for seg in segs})
        if ("/v2/option/contract" in u or "/v2/option/chain" in u) and BY_KEY.get(u.split("instrument_key=")[1].split("&")[0]):
            sym = BY_KEY[u.split("instrument_key=")[1].split("&")[0]]
            if "/v2/option/contract" in u:
                return ok([{"expiry": "2026-11-24", "strike_price": 1}, {"expiry": "2026-12-29", "strike_price": 1}])
            spot = [d["c"] for d in stock_days(sym) if d["date"] < today][-1]
            step = round(spot * 0.01, 2)
            rows = []
            for k in range(-5, 6):
                strike = round(spot + k * step, 2)
                d_ce = max(0.05, min(0.95, 0.5 - k * 0.09))
                ce, pe = round(max(0.5, spot - strike) + spot * 0.02, 2), round(max(0.5, strike - spot) + spot * 0.02, 2)
                rows.append({"strike_price": strike,
                             "call_options": {"instrument_key": "NSE_FO|OPT-%s-CE-%d" % (sym, k),
                                              "market_data": {"ltp": ce, "bid_price": ce * 0.995, "ask_price": ce * 1.005, "oi": 5000, "volume": 900},
                                              "option_greeks": {"delta": d_ce, "iv": 30.0, "theta": -0.4}},
                             "put_options": {"instrument_key": "NSE_FO|OPT-%s-PE-%d" % (sym, k),
                                             "market_data": {"ltp": pe, "bid_price": pe * 0.995, "ask_price": pe * 1.005, "oi": 5000, "volume": 900},
                                             "option_greeks": {"delta": d_ce - 1, "iv": 30.0, "theta": -0.4}}})
            return ok(rows)
        if "/historical-candle/intraday/NSE_FO|OPT-" in u:
            name = u.split("/historical-candle/intraday/")[1].split("/")[0]
            parts = name.split("-")
            sym, side = parts[1], parts[2]
            sgn = 1 if side == "CE" else -1
            bars = stock_bars(sym, today)
            base = bars[0][1] * 0.03
            cutoff = now.replace(second=0, microsecond=0)
            rows = [[b[0]] + [round(base + sgn * 0.55 * (x - bars[0][1]), 2) for x in b[1:5]] + [100, 0] for b in bars]
            return ok({"candles": [b for b in reversed(rows) if datetime.fromisoformat(b[0]) < cutoff]})
        if "/historical-candle/" in u:
            intr = "/historical-candle/intraday/" in u
            path = u.split("/historical-candle/intraday/" if intr else "/v3/historical-candle/")[1].split("/")
            sym = BY_KEY.get(path[0])
            if sym and intr:
                bars = stock_bars(sym, today)
                cutoff = now.replace(second=0, microsecond=0)
                return ok({"candles": [b for b in reversed(bars) if datetime.fromisoformat(b[0]) < cutoff]})
            if sym and path[1] == "days":
                to, frm = path[3], path[4]
                closed = now.time() >= dtime(15, 30)
                rows = [[d["date"] + "T00:00:00+05:30", d["o"], d["h"], d["l"], d["c"], d["v"], 0] for d in stock_days(sym)
                        if frm <= d["date"] <= to and (d["date"] < today or (d["date"] == today and closed))]
                return ok({"candles": rows[::-1]})
            if sym and path[1] == "minutes":
                to, frm = path[3], path[4]
                rows = []
                for d in fake_net.DAYS:
                    if frm <= d["date"] <= to and d["date"] < today:
                        bars = stock_bars(sym, d["date"])
                        for j in range(0, 375, 5):
                            c = bars[j:j + 5]
                            rows.append([c[0][0], c[0][1], max(b[2] for b in c), min(b[3] for b in c), c[-1][4], sum(b[5] for b in c), 0])
                return ok({"candles": rows[::-1]})
    status, body = fake_net.request(url, method=method, headers=headers, data=data, timeout=timeout, retries=retries)
    if "/v3/market-quote/ltp" in u and "SGX NIFTY" in u:
        js = json.loads(body)  # put GIFT Nifty on the index's own scale, 0.4% above the last close
        prev = [d for d in fake_net.DAYS if d["date"] < today][-1]["c"]
        js["data"]["GLOBAL_INDEX:SGX NIFTY"].update(last_price=prev * 1.004, cp=prev)
        body = json.dumps(js).encode()
    return status, body


def at(ts):
    os.environ["NF_FAKE_NOW"] = ts


class Calculations(unittest.TestCase):
    def bars(self, *closes):
        out, prev = [], closes[0]
        for c in closes:
            out.append({"o": prev, "h": max(prev, c), "l": min(prev, c), "c": c})
            prev = c
        return out

    def test_walk(self):
        real = calc.walk

        def walk(*a, **k):
            r = real(*a, **k)
            r.pop("entry_i", None)
            r.pop("exit_i", None)
            return r
        calc_walk, calc.walk = calc.walk, walk
        try:
            self._walk_cases()
        finally:
            calc.walk = calc_walk
        r = calc.walk(self.bars(100, 101, 103, 106, 104), "UP", 102, 99.5, 105)
        self.assertEqual((r["entry_i"], r["exit_i"]), (2, 3))

    def _walk_cases(self):
        b = self.bars(100, 101, 103, 106, 104)
        self.assertEqual(calc.walk(b, "UP", 102, 99.5, 105), {"status": "target", "entry": 102.0, "r": 1.2})
        self.assertEqual(calc.walk(b, "UP", 102, 99.5), {"status": "closed", "entry": 102.0, "r": 0.8})
        self.assertEqual(calc.walk(self.bars(100, 103, 100, 99), "UP", 102, 99.5), {"status": "stopped", "entry": 102.0, "r": -1.0})
        self.assertEqual(calc.walk(self.bars(100, 99, 103), "UP", 102, 99.5)["status"], "cancelled")
        self.assertEqual(calc.walk(self.bars(100, 100.5, 101), "UP", 102, 99)["status"], "no_trigger")
        self.assertEqual(calc.walk(b, "UP", 100, 102)["status"], "bad_levels")
        self.assertEqual(calc.walk(b, "UP", None, 99)["status"], "no_levels")
        self.assertEqual(calc.walk([], "UP", 102, 99)["status"], "no_bars")
        d = self.bars(100, 99, 97, 96)
        self.assertEqual(calc.walk(d, "DOWN", 98, 100.5, 96.5), {"status": "target", "entry": 98.0, "r": 0.6})
        self.assertEqual(calc.walk(d, "DOWN", 98, 99.5)["status"], "cancelled")
        # a gap through the confirm level is filled at the open, not at the level
        g = [{"o": 105, "h": 106, "l": 104.5, "c": 106}, {"o": 106, "h": 108, "l": 106, "c": 108}]
        r = calc.walk(g, "UP", 102, 100)
        self.assertEqual(r["entry"], 105.0)
        self.assertAlmostEqual(r["r"], 3 / 5, places=2)

    def test_small_helpers(self):
        self.assertEqual(calc.gap_verdict("DOWN", -2.4, 2.5), "mostly priced in")
        self.assertEqual(calc.gap_verdict("DOWN", -1.0, 2.5), "partly priced in")
        self.assertEqual(calc.gap_verdict("UP", -1.0, 2.5), "gapping against")
        self.assertEqual(calc.gap_verdict("UP", 0.2, 2.5), "valid")
        self.assertEqual(calc.gap_verdict("UP", None, 2.5), "unknown")
        self.assertEqual(calc.oi_class(1.2, 6.0), "long build-up")
        self.assertEqual(calc.oi_class(-1.2, 6.0), "short build-up")
        self.assertEqual(calc.oi_class(1.2, -6.0), "short covering")
        self.assertEqual(calc.oi_class(-1.2, -6.0), "long unwinding")
        self.assertIsNone(calc.oi_class(1.2, 1.0))
        self.assertEqual(calc.needed_for_95(25), 18)
        self.assertEqual(calc.needed_for_95(10), 9)
        self.assertIsNone(calc.needed_for_95(4))
        self.assertEqual(calc.bucket_of(1.5), "1-2")
        self.assertEqual(calc.bucket_of(7), "4+")
        self.assertIsNone(calc.bucket_of(0.2))

    def test_features_and_gaps(self):
        days = [{"date": "2026-01-%02d" % (i + 1), "o": 100 + i, "h": 102 + i, "l": 99 + i, "c": 101 + i, "v": 1000} for i in range(30)]
        days[-1].update(c=140, h=141, v=5000)
        f = calc.features(days)
        self.assertEqual(f["breakout"], "up")
        self.assertEqual(f["vol_ratio"], 5.0)
        self.assertGreater(f["move_atr"], 2.5)
        self.assertIsNone(calc.features(days[:10]))
        ev = calc.gap_events([{"o": 100, "h": 101, "l": 99, "c": 100}, {"o": 102, "h": 104, "l": 101.5, "c": 103.5},
                              {"o": 101, "h": 103.6, "l": 100, "c": 100.5}])
        self.assertEqual([(e[0], e[3]) for e in ev], [("up", False), ("down", True)])
        t = calc.gap_table(ev)
        self.assertEqual(t["up 2-4"]["cont"], 1.0)
        self.assertEqual(t["down 2-4"]["fill"], 1.0)

    def test_stream_parser(self):
        rows = [{"a": i, "t": "x{y}" * (i % 3), "n": {"k": [1, 2, {"z": i}]}} for i in range(200)]
        raw = json.dumps(rows).encode()
        for payload in (gzip.compress(raw), raw):
            for chunk in (7, 64, 100000):
                self.assertEqual(list(api.iter_objects(payload, chunk)), rows)

    def test_option_plan(self):
        chain = [{"strike": 95 + i * 5, "CE": {"key": "C%d" % i, "ltp": 8 - i * 2, "bid": 7.95 - i * 2, "ask": 8.05 - i * 2,
                                            "delta": 0.8 - i * 0.2, "iv": 30, "theta": -0.2, "oi": 100},
                  "PE": {"key": "P%d" % i, "ltp": 2 + i * 2, "bid": 1.9 + i * 2, "ask": 2.1 + i * 2,
                         "delta": -0.2 - i * 0.2, "iv": 30, "theta": -0.2, "oi": 100}} for i in range(4)]
        p = calc.option_plan(chain, "UP", 500, 2.0, rv20=25)
        self.assertEqual((p["strike"], p["side"]), (100, "CE"))          # delta 0.6, nearest 0.55
        self.assertEqual(p["cost_per_lot"], 3000)
        self.assertAlmostEqual(p["premium_stop"], 6 - 0.6 * 2 * 1.15, places=2)
        self.assertAlmostEqual(p["premium_target"], 6 + 0.6 * 4, places=2)
        self.assertEqual(p["risk_per_lot"], round(0.6 * 2 * 1.15 * 500))
        self.assertEqual(p["grade"], "ok")
        q = calc.option_plan(chain, "DOWN", 500, 2.0, rv20=10)
        self.assertEqual(q["side"], "PE")
        self.assertIn("expensive", " ".join(q["flags"]))
        chain[1]["CE"].update(bid=5.0, ask=7.0)
        self.assertIn("wide spread", " ".join(calc.option_plan(chain, "UP", 500, 2.0)["flags"]))
        self.assertIsNone(calc.option_plan([], "UP", 500, 2.0))

    def test_option_leg(self):
        und = [{"ts": i, "o": 100 + i, "h": 100 + i, "l": 100 + i, "c": 100 + i} for i in range(10)]
        opt = [{"ts": i, "c": 5 + i * 0.5} for i in range(0, 10, 2)]   # option prints every other minute
        leg = calc.option_leg({"entry_i": 2, "exit_i": 7}, opt, und)
        self.assertEqual(leg, {"premium_in": 6.0, "premium_out": 8.0, "premium_ret": 33.33})
        self.assertIsNone(calc.option_leg({"status": "no_trigger"}, opt, und))

    def test_swing_setup(self):
        days = []
        price = 100.0
        for i in range(300):
            price *= 1.003 if i < 280 else 1.0005       # steady uptrend, then a quiet sideways base
            days.append({"date": "d%03d" % i, "o": price, "h": price * 1.01, "l": price * 0.99, "c": price,
                         "v": 1000 if i < 290 else 600})
        f = calc.features(days)
        self.assertGreater(f["mom6"], 1)
        su = f["setup_up"]
        self.assertEqual(su["kind"], "tight base")
        self.assertTrue(su["quiet_volume"])
        self.assertGreater(su["trigger"], f["close"])
        self.assertLess(su["stop"], f["close"])
        self.assertAlmostEqual(su["target"] - su["trigger"], 2 * (su["trigger"] - su["stop"]), places=1)
        self.assertIsNone(f["setup_down"])
        fall = [dict(d, o=1e4 / d["o"], h=1e4 / d["l"], l=1e4 / d["h"], c=1e4 / d["c"]) for d in days]
        g = calc.features(fall)
        self.assertIsNone(g["setup_up"])
        self.assertEqual(g["setup_down"]["kind"], "tight base")

    def test_panic_state(self):
        up = [{"c": 100 + i} for i in range(80)]
        calm = [{"c": 12.0} for _ in range(80)]
        self.assertFalse(calc.panic_state(up, calm)["panic"])
        crash = up[:70] + [{"c": 170 - i * 2.5} for i in range(10)]
        scared = calm[:75] + [{"c": 18.0} for _ in range(5)]
        st = calc.panic_state(crash, scared)
        self.assertTrue(st["panic"], st)

    def test_industries_and_peers(self):
        m = api.parse_industries("\ufeffCompany Name,Industry,Symbol,Series,ISIN Code\nA Ltd.,Power,aaa,EQ,X\nB Ltd.,\"Oil, Gas\",BBB,EQ,Y\n")
        self.assertEqual(m, {"AAA": "Power", "BBB": "Oil, Gas"})
        self.assertEqual(api.parse_industries("x,y\n1,2"), {})
        import random as rnd
        r = rnd.Random(1)
        dates = ["d%02d" % i for i in range(60)]
        idx = {d: r.gauss(0, 1) for d in dates}
        drv = {d: r.gauss(0, 1) for d in dates}
        rets = {"A": {d: idx[d] + drv[d] + r.gauss(0, 0.3) for d in dates},
                "B": {d: idx[d] + drv[d] + r.gauss(0, 0.3) for d in dates},
                "C": {d: idx[d] + r.gauss(0, 1) for d in dates}}
        peers = calc.peer_map(rets, idx)
        self.assertEqual(peers["A"][0][0], "B")
        self.assertNotIn("C", [x[0] for x in peers.get("A", [])])
        st = {"A": {"chg1": 1, "chg5": 2, "rs20": 5}, "B": {"chg1": 1, "chg5": 2, "rs20": 3}, "C": {"chg1": -1, "chg5": -2, "rs20": -4},
              "D": {"chg1": 0, "chg5": 1, "rs20": 1}, "E": {"chg1": 0, "chg5": -1, "rs20": -2}, "F": {"chg1": 0, "chg5": 0, "rs20": 0}}
        t = calc.sector_table(st, {"A": "X", "B": "X", "D": "X", "C": "Y", "E": "Y", "F": "Y"})
        self.assertEqual([(x["industry"], x["rank"], x["rs20"]) for x in t], [("X", 1, 3), ("Y", 2, -2)])

    def test_learn(self):
        import random as rnd
        r = rnd.Random(7)
        rows = []
        for i in range(160):
            cat = i % 2 == 0
            rows.append({"evidence": ["catalyst", "volume"] if cat else ["volume"], "horizon": "intraday", "direction": "UP",
                         "regime": "trend_up", "right": r.random() < (0.7 if cat else 0.35), "surprise_pct": 12 if cat else None})
        L = calc.learn(rows)
        self.assertEqual(L["n"], 160)
        w = {x["feature"]: x["weight"] for x in L["model"]["weights"]}
        self.assertGreater(w["tag:catalyst"], 0.3)
        t = {x["feature"]: x for x in L["table"]}
        self.assertLess(t["tag:catalyst"]["lo90"], t["tag:catalyst"]["hit"])
        self.assertIn("surprise:beat 10%+", t)
        few = calc.learn(rows[:40])
        self.assertIsNone(few["model"])
        self.assertIn("40 so far", few["note"])
        self.assertIn("Model weights", brief.render_learned(L))
        self.assertEqual(calc.surprise_bucket(-12), "miss 10%+")
        self.assertEqual(calc.wilson(0, 0), (None, None))

    def test_watch_events(self):
        from datetime import datetime as dt
        p = {"symbol": "ABC", "direction": "UP", "horizon": "intraday", "confirm": 100, "cancel": 98, "target": 104}
        st = {}
        t = dt(2026, 11, 23, 9, 30, tzinfo=IST)
        self.assertEqual(run.watch_events(p, 99.5, st, t), [])
        self.assertTrue(run.watch_events(p, 100.2, st, t)[0].startswith("ENTRY ABC UP"))
        self.assertEqual(run.watch_events(p, 101, st, t), [])          # no repeat
        self.assertTrue(run.watch_events(p, 104.1, st, t)[0].startswith("TARGET"))
        self.assertEqual(run.watch_events(p, 90, st, t), [])           # done
        st = {}
        self.assertTrue(run.watch_events(p, 97.9, st, t)[0].startswith("CANCELLED"))
        st = {}
        self.assertEqual(run.watch_events(p, 100.5, {}, dt(2026, 11, 23, 9, 17, tzinfo=IST)), [])   # opening range not done
        late = dt(2026, 11, 23, 10, 20, tzinfo=IST)
        self.assertTrue(run.watch_events(p, 100.5, st, late)[0].startswith("LATE"))
        st = {"stage": "entered"}
        self.assertTrue(run.watch_events(p, 101, st, dt(2026, 11, 23, 15, 1, tzinfo=IST))[0].startswith("15:00 EXIT"))
        self.assertEqual(run.watch_events(p, 101, st, dt(2026, 11, 23, 15, 2, tzinfo=IST)), [])
        d = dict(p, direction="DOWN", confirm=100, cancel=102, target=96)
        st = {}
        self.assertTrue(run.watch_events(d, 99.8, st, t)[0].startswith("ENTRY ABC DOWN"))
        self.assertTrue(run.watch_events(d, 102.1, st, t)[0].startswith("STOP"))
        sw = dict(p, horizon="swing")
        st = {}
        self.assertEqual(run.watch_events(sw, 101, st, t), [])
        self.assertTrue(run.watch_events(sw, 101, st, dt(2026, 11, 23, 15, 6, tzinfo=IST))[0].startswith("SWING"))
        o = {"symbol": "ABC", "strike": 100, "side": "CE", "premium_stop": 4.0, "premium_target": 9.0}
        ost = {}
        self.assertEqual(run.option_events(o, 5, ost), [])
        self.assertTrue(run.option_events(o, 9.5, ost)[0].startswith("OPTION TARGET"))
        self.assertEqual(run.option_events(o, 3, ost), [])

    def test_trade_gates_and_steps(self):
        from datetime import time as t_
        q = {"open": 100, "high": 101, "low": 99.8, "last": 100.9, "prev": 99}
        nifty = {"open": 20000, "last": 20020}
        ok = {"grade": "ok", "flags": []}
        g = calc.trade_gates("ABC", q, 2.0, 4.2, 1, nifty, {"direction": "UP", "fresh": True}, ok)
        self.assertTrue(g["pass"], g["gates"])
        self.assertEqual((g["direction"], g["entry"], g["stop"], g["half"]), ("UP", 101, 99.8, 103.4))
        self.assertFalse(calc.trade_gates("ABC", q, 2.0, 4.2, 1, nifty, {"direction": "DOWN"}, ok)["pass"])   # news disagrees
        self.assertFalse(calc.trade_gates("ABC", q, 2.0, 4.2, 1, {"open": 20000, "last": 19950}, None, ok)["pass"])  # market against
        self.assertFalse(calc.trade_gates("ABC", dict(q, high=104), 2.0, 4.2, 1, nifty, None, ok)["pass"])   # range too wide
        self.assertFalse(calc.trade_gates("ABC", dict(q, prev=95), 2.0, 4.2, 1, nifty, None, ok)["pass"])    # gap used the move
        self.assertFalse(calc.trade_gates("ABC", q, 2.0, 4.2, 1, nifty, None, {"grade": "caution", "flags": ["wide spread"]})["pass"])
        self.assertFalse(calc.trade_gates("ABC", dict(q, prev=101.5), 2.0, 4.2, 1, nifty, None, ok)["pass"])  # gap down, moving up
        t = dict(g, symbol="ABC")
        st = {}
        self.assertEqual(calc.trade_step(t, 101.2, None, t_(9, 18), st), [])            # before 09:20: nothing
        self.assertTrue(calc.trade_step(t, 101.2, None, t_(9, 21), st)[0].startswith("ENTRY"))
        self.assertTrue(calc.trade_step(t, 103.5, 102, t_(9, 40), st)[0].startswith("BOOK HALF"))
        self.assertEqual(calc.trade_step(t, 103.0, 102.5, t_(10, 0), st), [])
        self.assertTrue(calc.trade_step(t, 102.4, 102.5, t_(11, 0), st)[0].startswith("TRAIL EXIT"))
        self.assertAlmostEqual(st["r"], 0.5 * 2 + 0.5 * (102.4 - 101) / 1.2, places=2)
        st = {}
        calc.trade_step(t, 101.1, None, t_(9, 25), st)
        self.assertIn("-1R", calc.trade_step(t, 99.7, None, t_(9, 30), st)[0])
        self.assertEqual(st["r"], -1.0)
        st = {}
        self.assertTrue(calc.trade_step(t, 99.7, None, t_(9, 25), st)[0].startswith("CANCELLED"))
        st = {}
        self.assertTrue(calc.trade_step(t, 100.5, None, t_(10, 16), st)[0].startswith("EXPIRED"))
        self.assertEqual(calc.size_lots(7000, 20000, 15000), {"lots": 2, "budget": 20000, "risk_total": 14000, "cost_total": 30000})
        self.assertEqual(calc.size_lots(25000, 20000)["lots"], 0)
        self.assertIsNone(calc.size_lots(None, 20000))
        self.assertEqual(calc.day_r({"a": {"r": -1.0}, "b": {"r": -1.0}, "c": {}}), -2.0)
        rows = calc.rank_trades([{"symbol": "A", "relvol": 9, "direction": "UP"}, {"symbol": "B", "relvol": 4, "fresh": True, "news": True, "direction": "UP"},
                                 {"symbol": "C", "relvol": 5, "direction": "UP"}])
        self.assertEqual([r["symbol"] for r in rows], ["B", "A", "C"])
        keep, drop = calc.one_per_theme(rows, {"A": "Banks", "B": "Pharma", "C": "Banks"}.get)
        self.assertEqual(([r["symbol"] for r in keep], [r["symbol"] for r in drop]), (["B", "A"], ["C"]))
        m = calc.match_filings([{"company": "Tata Steel Ltd."}, {"company": "Unknown Co"}],
                               {"TATASTEEL": {"name": "TATA STEEL LIMITED"}})
        self.assertEqual([x["symbol"] for x in m], ["TATASTEEL"])

    def test_shadow_filters(self):
        from datetime import time as t_
        up = {"symbol": "A", "direction": "UP", "gap": 1.2}
        self.assertEqual(calc.shadow_flags(up, 0.05), ["gap", "market"])
        self.assertEqual(calc.shadow_flags(dict(up, fresh=True), 0.3), [])
        self.assertEqual(calc.shadow_flags({"direction": "DOWN", "gap": -0.2}, -0.2), [])
        self.assertEqual(calc.shadow_flags({"direction": "DOWN", "gap": -0.9}, 0.0), ["gap", "market"])
        self.assertEqual(calc.shadow_flags({"direction": "UP", "gap": 0.1}, None), ["market"])
        self.assertTrue(calc.shadow_timing_fails("09:21"))
        self.assertFalse(calc.shadow_timing_fails("09:22"))
        self.assertFalse(calc.shadow_timing_fails(None))
        t = {"symbol": "ABC", "direction": "UP", "entry": 101, "stop": 99.8, "risk": 1.2, "half": 103.4, "shadow": ["gap"]}
        st = {}
        msg = calc.trade_step(t, 101.2, None, t_(9, 21), st)[0]
        self.assertIn("SHADOW WARNING: fails gap, timing", msg)
        self.assertEqual(st["shadow"], ["gap", "timing"])
        st = {}
        self.assertIn("Passes all three", calc.trade_step(dict(t, shadow=[]), 101.2, None, t_(9, 30), st)[0])
        s = calc.shadow_summary([{"r": 1.5, "shadow": []}, {"r": -1.0, "shadow": ["gap", "timing"]}, {"r": None, "shadow": []}])
        self.assertEqual(s["all"], {"n": 2, "won": 1, "r": 0.5})
        self.assertEqual(s["pass all"]["r"], 1.5)
        self.assertEqual(s["fail timing"]["n"], 1)
        m = brief.alert_message("09:21", [msg, "STOP ABC UP: 99.7 hit the stop 99.80. Exit (-1R)."])
        self.assertTrue(m.startswith("\U0001f6a8 <b>TRADE ALERT</b>"))
        self.assertIn("<b>SHADOW WARNING</b>", m)
        self.assertIn("\U0001f6d1 <b>STOP ABC UP</b>", m)
        e = {"date": "2026-12-21", "rules_version": 3, "nifty_from_open": 0.05, "risk_per_trade": 20000, "rejected": [],
             "trades": [dict(t, gap=1.2, relvol=5, or_atr=0.5, option=None)]}
        em = brief.engine_message(e)
        self.assertIn("09:20 TRADE CALLS: 1 TRADE", em)
        self.assertIn("SHADOW WARNING: fails GAP filter", em)
        self.assertIn("NO TRADE", brief.engine_message(dict(e, trades=[])))

    def test_minute_bars_and_paper(self):
        from datetime import datetime as dt_
        tz = run.now_ist().tzinfo
        bar = lambda hh, mm, o, h, l, c: {"ts": dt_(2026, 12, 29, hh, mm, tzinfo=tz), "o": o, "h": h, "l": l, "c": c}
        self.assertEqual(calc.bar_path(bar(9, 30, 21.0, 21.05, 20.82, 20.9), [20.85]), [21.0, 21.05, 20.85, 20.82, 20.85, 20.9])
        t = {"symbol": "YESBANK", "direction": "DOWN", "entry": 20.85, "stop": 21.25, "half": 20.05, "risk": 0.4, "shadow": []}
        st = {}
        a = calc.trade_step_bar(t, bar(10, 5, 20.95, 20.96, 20.82, 20.93), None, st)   # a brief dip between price checks
        self.assertTrue(a[0].startswith("ENTRY"))
        self.assertEqual(st["entry_px"], 20.85)
        st2 = {}
        calc.trade_step_bar(t, bar(10, 20, 20.95, 20.96, 20.82, 20.93), None, st2)    # after 10:15: expired
        self.assertEqual(st2["result"], "expired")
        st3 = {}
        a = calc.trade_step_bar(t, bar(9, 25, 21.0, 21.3, 20.9, 21.2), None, st3)     # green bar: low first (not far enough), then the stop
        self.assertEqual(st3["result"], "cancelled")
        opt = {"key": "K", "lot": 1000, "size": {"lots": 2}, "strike": 22, "side": "PE", "expiry": "2027-01-25"}
        tt = dict(t, option=opt)
        sti = {"stage": "entered", "entry_px": 20.85}
        run.paper_marks(tt, sti, {"K": {"last": 1.70}})
        sti.update(stage="half", trail=20.85)
        run.paper_marks(tt, sti, {"K": {"last": 2.20}})
        sti.update(stage="done", result="trail", r=1.4)
        run.paper_marks(tt, sti, {"K": {"last": 2.00}})
        res = run.paper_result(tt, sti)
        self.assertEqual((res["opt_in"], res["opt_half"], res["opt_out"]), (1.70, 2.20, 2.00))
        self.assertEqual(res["gross"], round((0.5 * 2.2 + 0.5 * 2.0 - 1.7) * 2000))
        day = run.paper_day("2026-12-30", {"trades": [tt]}, {"YESBANK": sti})
        msg = run.paper_message([day, {"date": "2026-12-29", "trades": [], "net": 0, "entered": 0}][::-1])
        self.assertIn("PAPER TRADE: day 1 of 15", msg)
        self.assertIn("running total", msg)

    def test_scorecard(self):
        rows = [{"tier": "best", "conviction": "high", "horizon": "intraday", "direction": "UP", "evidence": ["catalyst", "volume"],
                 "right": True, "ret": 1.0, "alpha": 0.5, "trade": {"status": "target", "r": 2.0}},
                {"tier": "list", "conviction": "low", "horizon": "swing", "direction": "DOWN", "evidence": ["volume"],
                 "right": False, "ret": -0.5, "alpha": -0.2, "trade": {"status": "no_trigger"}, "ret_5d": 3.0}]
        sc = calc.scorecard(rows)
        self.assertEqual(sc["all"]["all"]["n"], 2)
        self.assertEqual(sc["all"]["all"]["trades"], 1)
        self.assertEqual(sc["evidence"]["volume"]["n"], 2)
        self.assertEqual(sc["tier"]["best"]["hit"], 1.0)
        self.assertEqual(sc["horizon"]["swing"]["n_5d"], 1)
        self.assertIn("By evidence", brief.render_scorecard(sc, None, 1))

    def test_render_engine(self):
        self.assertIn("No engine trades yet", brief.render_engine([]))
        md = brief.render_engine([{"date": "2026-11-25", "symbol": "BAJAJFINSV", "direction": "UP", "entry": 1911.6,
                                   "stop": 1879.1, "result": "trail", "r": 1.65},
                                  {"date": "2026-11-26", "symbol": "X", "direction": "DOWN", "result": "not watched", "r": None}])
        self.assertIn("2 trades, 1 with a result, 1 won, total +1.6 R", md)
        self.assertIn("| BAJAJFINSV | UP |", md)


class Pipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="nf_mom_")
        cls.saved = (net.request, store.DATA_DIR, ux.DATA_DIR, api.DATA_DIR, os.environ.get("NF_FAKE_NOW"))
        net.request = request
        for mod in (store, ux, api):
            mod.DATA_DIR = Path(cls.tmp)
        fake_net.sent_messages.clear()

    @classmethod
    def tearDownClass(cls):
        net.request, store.DATA_DIR, ux.DATA_DIR, api.DATA_DIR, fake_now = cls.saved
        if fake_now:
            os.environ["NF_FAKE_NOW"] = fake_now
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def read(self, name):
        return json.loads((Path(self.tmp) / "momentum" / name).read_text())

    def day(self, day, first):
        sent = fake_net.sent_messages
        at(day + "T08:10:05+05:30")
        self.assertEqual(run.main(["data"]), 0)
        d = self.read("latest.json")
        self.assertEqual(d["date"], day)
        self.assertEqual(len(d["stocks"]), N)
        self.assertEqual(d["failed"], [])
        self.assertTrue(d["gap_table"])
        self.assertEqual(d["market"]["index_gap"]["nifty_fut"] > 0, True)
        self.assertEqual(d["oi_source"].startswith("pre-market" if first else "end-of-day"), True)
        text = (Path(self.tmp) / "momentum" / "brief" / ("%s.md" % day)).read_text()
        for needle in ("## Market", "Focus list", "What past gaps did next", "Regime"):
            self.assertIn(needle, text)
        self.assertIn("swing_up", d["lists"])
        self.assertIn("panic", d["market"])
        self.assertIn("Swing candidates", text)
        nw = self.read("news/%s.json" % day)
        self.assertEqual([x["symbol"] for x in nw["items"]], ["STOCK07"])
        self.assertTrue(nw["items"][0]["fresh"])
        self.assertEqual(d["market"]["industries"]["source"], "NSE Nifty 500 list")
        self.assertEqual(d["market"]["industries"]["count"], 4)
        self.assertIn("Industry strength among F&O stocks", text)
        self.assertEqual(d["stocks"]["STOCK06"]["industry"], "Automobile and Auto Components")
        some = d["stocks"]["STOCK07"]
        for k in ("chg1", "vol_ratio", "atr_pct", "move_atr", "beta", "est_gap", "oi_chg", "from_52w_high"):
            self.assertIsNotNone(some.get(k), k)

        # the morning report logs its picks; levels sit just beyond the open so both paths get exercised
        o = fake_net.BY_DATE[day]["o"]
        picks = {"date": day, "picks": [
            {"symbol": "stock07", "direction": "UP", "horizon": "intraday", "tier": "best", "conviction": "High",
             "evidence": ["catalyst", "volume"], "confirm": round(o * scale("STOCK07") * 1.001, 2), "cancel": round(o * scale("STOCK07") * 0.995, 2)},
            {"symbol": "STOCK11", "direction": "SHORT", "horizon": "swing", "tier": "list", "conviction": "Medium", "evidence": "oi"},
            {"symbol": "NOTREAL", "direction": "UP"}, {"symbol": "STOCK12", "direction": "sideways"}]}
        (Path(self.tmp) / "momentum" / "picks").mkdir(parents=True, exist_ok=True)
        (Path(self.tmp) / "momentum" / "picks" / ("%s.json" % day)).write_text(json.dumps(picks))

        n = len(sent)
        at(day + "T09:07:20+05:30")
        self.assertEqual(run.main(["preopen"]), 0)
        self.assertEqual(len(sent), n + 1)
        self.assertIn("Pre-open gaps", sent[-1])
        self.assertIn("indicative prices", sent[-1])
        self.assertIn("STOCK07", sent[-1])
        g = self.read("gaps/%s.json" % day)
        self.assertEqual(len(g["all"]), N)
        want = calc.pct(fake_net.BY_DATE[day]["o"], [x for x in fake_net.DAYS if x["date"] < day][-1]["c"])
        self.assertAlmostEqual(g["all"]["STOCK07"]["gap"], want, places=1)
        self.assertAlmostEqual(g["index_gap"], want, places=1)

        self.assertIn("imbalance", g["auction"])
        self.assertEqual(g["auction"]["imbalance"]["STOCK07"], 0.5)

        for label, clock in (("5", "09:20:15"), ("30", "09:47:00")):
            at(day + "T%s+05:30" % clock)
            self.assertEqual(run.main(["check" + label]), 0)
            self.assertIn("%s-minute check" % label, sent[-1])
            c = self.read("checks/%s_%s.json" % (day, label))
            self.assertEqual([p["symbol"] for p in c["picks"]], ["STOCK07", "STOCK11"])
            self.assertEqual(c["picks"][1]["direction"], "DOWN")
            self.assertEqual([r["symbol"] for r in c["in_play"]], ["STOCK07"])  # the one stock given five times its volume
            o = c["picks"][0]["option"]
            self.assertEqual(o["side"], "CE")
            self.assertTrue(o["key"].startswith("NSE_FO|OPT-STOCK07-CE"))
            self.assertIn(o["expiry"], ("2026-11-24", "2026-12-29"))
            self.assertGreaterEqual(o["sessions_left"], 5)
            self.assertIn("premium_stop", o)
            self.assertEqual(o["size"]["budget"], 20000)
            self.assertIn("SIZE", sent[-1])
            self.assertNotIn("option", c["picks"][1])          # swing pick: no option plan
            if label == "30":
                self.assertIn("now", o)
            self.assertIn("Options for intraday picks", sent[-1])
            if label == "5":
                self.assertIn("09:20 TRADE CALLS", sent[-2])
                e = self.read("trades/%s.json" % day)
                self.assertEqual(len(e["trades"]) + len(e["rejected"]), len(c["in_play"]))
                for t in e["trades"] + e["rejected"]:
                    self.assertEqual([x["gate"] for x in t["gates"][:5]], ["in play", "direction", "market", "room", "tradeable"])

        # the 09:30 news report: two snapshots, then the picks file the Claude task would write
        for clock, label in (("09:30:30", "0930"), ("09:45:00", "0945")):
            at(day + "T%s+05:30" % clock)
            self.assertEqual(run.main(["snap"]), 0)
            sn = self.read("snap/%s_%s.json" % (day, label))
            self.assertEqual(len(sn["stocks"]), N)
            self.assertIn("Nifty 50", sn["indices"])
            self.assertIn("Bank", sn["indices"])
            self.assertTrue(sn["industries"])
            r7 = sn["stocks"]["STOCK07"]
            for k in ("gap", "chg", "from_open", "range_pos", "vs_vwap", "fut_oi_chg", "industry", "atr_pct"):
                self.assertIsNotNone(r7.get(k), k)
        # the dossier for news stocks: one named by last evening's prep, plus the biggest movers
        ex = Path(self.tmp) / "momentum" / "expect"
        ex.mkdir(parents=True, exist_ok=True)
        (ex / ("%s.json" % day)).write_text(json.dumps({"date": day, "evening": [{"symbol": "STOCK05", "headline": "x"}]}))
        at(day + "T09:31:00+05:30")
        self.assertEqual(run.main(["dossier"]), 0)
        dz = self.read("dossier/%s_0930.json" % day)
        self.assertIn("STOCK05", dz["stocks"])
        d5 = dz["stocks"]["STOCK05"]
        self.assertIn("expect:evening", d5["why"])
        for k in ("levels", "ret60", "vs_sma200", "updown_vol_20d", "heaviest_days_60d", "trend", "now"):
            self.assertIn(k, d5, k)
        self.assertIn("day_move_pct", d5.get("options") or {}, dz["errors"])
        self.assertGreaterEqual(len(dz["stocks"]), 10)
        ref = sn["stocks"]["STOCK07"]["last"]
        news = {"date": day, "generated": "09:52", "picks": [
            {"symbol": "STOCK07", "direction": "BUY", "news_type": "order", "surprise": "high", "expected_move": "medium",
             "priced_in": "no", "agreement": "with", "horizon": "days", "conviction": "high", "headline": "Order win Rs 900 cr",
             "ref_price": ref, "stop": round(ref * 0.98, 2), "target": round(ref * 1.04, 2)},
            {"symbol": "STOCK08", "direction": "sideways"}],
            "seen": [{"symbol": "STOCK09", "direction": "DOWN", "news_type": "analyst", "reason_skipped": "already priced in"},
                     {"symbol": "STOCK10", "direction": "", "news_type": "other"},
                     {"symbol": "STOCK07", "direction": "UP"}]}
        (Path(self.tmp) / "momentum" / "newspicks").mkdir(parents=True, exist_ok=True)
        (Path(self.tmp) / "momentum" / "newspicks" / ("%s.json" % day)).write_text(json.dumps(news))
        # a midday run at 11:30 with its own snapshot and picks file
        at(day + "T11:30:30+05:30")
        self.assertEqual(run.main(["snap"]), 0)
        sn2 = self.read("snap/%s_1130.json" % day)
        mid = {"date": day, "generated": "11:36", "picks": [
            {"symbol": "STOCK12", "direction": "DOWN", "news_type": "regulatory", "surprise": "high", "expected_move": "small",
             "news_time": day + " 10:05", "ref_price": sn2["stocks"]["STOCK12"]["last"]}], "seen": []}
        (Path(self.tmp) / "momentum" / "newspicks" / ("%s_1130.json" % day)).write_text(json.dumps(mid))
        # a material filing caught by the watcher during the session, for the speed measurement
        fl = Path(self.tmp) / "momentum" / "filings"
        fl.mkdir(parents=True, exist_ok=True)
        with open(fl / ("%s.jsonl" % day), "a") as fh:
            fh.write(json.dumps({"id": "f-" + day, "symbol": "STOCK13", "category": "order", "material": True,
                                 "headline": "Order win", "published": day + "T10:05:00+05:30", "seen": day + "T10:07:30+05:30"}) + "\n")
        at(day + "T10:30:00+05:30")
        self.assertEqual(run.main(["newscheck"]), 0)
        self.assertIn("News picks at 10:30", sent[-1])
        nc = self.read("newschecks/%s_1030.json" % day)
        self.assertEqual([r["symbol"] for r in nc["picks"]], ["STOCK07"])
        at(day + "T12:00:00+05:30")
        self.assertEqual(run.main(["newscheck"]), 0)
        nc2 = self.read("newschecks/%s_1200.json" % day)
        self.assertEqual([(r["symbol"], r["run"]) for r in nc2["picks"]], [("STOCK07", "0930"), ("STOCK12", "1130")])
        self.assertIn(nc["picks"][0]["status"], ("open", "stopped", "target"))

        for clock in ("09:55:05", "15:06:05"):
            at(day + "T%s+05:30" % clock)
            self.assertEqual(run.main(["watch"]), 0)
        self.assertTrue((Path(self.tmp) / "momentum" / "watch" / ("%s.json" % day)).exists())
        at(day + "T08:00:05+05:30")
        self.assertEqual(run.main(["watch"]), 0)                    # outside the window: nothing happens

        at(day + "T16:05:00+05:30")
        self.assertEqual(run.main(["eod"]), 0)
        self.assertIn("Momentum picks: results", sent[-2])       # then the news picks' own message
        self.assertIn("News picks, end of day", sent[-1])
        rows = [r for r in store.load("momentum/scores.jsonl") if r["date"] == day]
        self.assertEqual(sorted(r["symbol"] for r in rows), ["STOCK07", "STOCK11"])
        a = next(r for r in rows if r["symbol"] == "STOCK07")
        self.assertIn(a["trade"]["status"], ("target", "stopped", "closed", "cancelled", "no_trigger"))
        self.assertEqual(a["right"], fake_net.BY_DATE[day]["c"] > fake_net.BY_DATE[day]["o"])
        self.assertAlmostEqual(a["alpha"], 0.0, places=1)  # the fake stocks are scaled copies of the index
        self.assertEqual(next(r for r in rows if r["symbol"] == "STOCK11")["trade"]["status"], "not_intraday")
        if a["trade"].get("entry_i") is not None:
            self.assertIn("premium_ret", a["option"])
        self.assertEqual(run.main(["eod"]), 0)  # a second run must not score twice
        self.assertEqual(len([r for r in store.load("momentum/scores.jsonl") if r["date"] == day]), 2)
        self.assertEqual(self.read("eod_latest.json")["date"], day)
        nrows = [r for r in store.load("momentum/news_scores.jsonl") if r["date"] == day]
        self.assertEqual(sorted((r["symbol"], r["picked"], r["run"]) for r in nrows),
                         [("STOCK07", True, "0930"), ("STOCK09", False, "0930"), ("STOCK10", False, "0930"), ("STOCK12", True, "1130")])
        n12 = next(r for r in nrows if r["symbol"] == "STOCK12")
        self.assertEqual(n12["published"], "11:36")
        self.assertIsNotNone(n12["move_before_report"])
        self.assertEqual(n12["report_lag_min"], 91.0)
        lat = [r for r in store.load("momentum/latency.jsonl") if r["date"] == day]
        self.assertEqual([(r["symbol"], r["lag_min"], r["pre_market"]) for r in lat], [("STOCK13", 2.5, False)])
        bars13 = [b for b in fake_net.minute_bars(day)]
        want_before = calc.pct(next(b[1] for b in bars13 if b[0][11:16] >= "10:07"), next(b[1] for b in bars13 if b[0][11:16] >= "10:05"))
        self.assertAlmostEqual(lat[0]["move_before"], want_before, places=1)
        n7 = next(r for r in nrows if r["symbol"] == "STOCK07")
        bars = [b for b in fake_net.minute_bars(day) if b[0][11:16] >= "09:52"]
        want = calc.pct(bars[-1][4], bars[0][1])
        self.assertAlmostEqual(n7["ret_1d"], want, places=1)
        self.assertAlmostEqual(n7["alpha_1d"], 0.0, places=1)   # fake stocks are scaled copies of the index
        self.assertIn(n7["trade"]["status"], ("target", "stopped", "closed"))
        self.assertIsNotNone(n7["size_hit"])
        self.assertIsNone(next(r for r in nrows if r["symbol"] == "STOCK10").get("ret_1d"))
        self.assertIsNotNone(next(r for r in nrows if r["symbol"] == "STOCK10").get("abs_move"))
        self.assertTrue(any("News picks, end of day" in m for m in sent[-3:]))
        self.assertIn("News picks scorecard", (Path(self.tmp) / "momentum" / "news_scorecard.md").read_text())
        ip = [r for r in store.load("momentum/inplay.jsonl") if r["date"] == day]
        self.assertEqual(len(ip), 1)
        self.assertIsNotNone(ip[0]["trade"])

    def test_1_days(self):
        days = ["2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19"]
        for i, day in enumerate(days):
            self.day(day, first=(i == 0))
        rows = store.load("momentum/scores.jsonl")
        swing = [r for r in rows if r["symbol"] == "STOCK11"]
        self.assertEqual([r.get("ret_5d") is not None for r in swing], [True, True, True, False, False, False, False])
        sc = self.read("scorecard.json")
        self.assertEqual(sc["picks"]["all"]["all"]["n"], 14)
        self.assertEqual(sc["sessions"], 7)
        self.assertEqual(sc["picks"]["evidence"]["catalyst"]["n"], 7)
        self.assertEqual(sc["in_play"]["n"], 7)
        self.assertIn("In-play", (Path(self.tmp) / "momentum" / "scorecard.md").read_text())
        self.assertIn("What the record says", (Path(self.tmp) / "momentum" / "scorecard.md").read_text())
        self.assertEqual(sc["learned"]["n"], 10)   # 7 intraday + the 3 swing picks whose 5-day window closed
        nrows = store.load("momentum/news_scores.jsonl")
        n7 = [r for r in nrows if r["symbol"] == "STOCK07"]
        self.assertEqual([r.get("ret_3d") is not None for r in n7], [True] * 5 + [False] * 2)
        self.assertEqual([r.get("ret_5d") is not None for r in n7], [True] * 3 + [False] * 4)
        from momentum import dossier as dsr
        ov = dsr.oi_view("STOCK05")
        self.assertEqual(ov["sessions"], 5)
        self.assertIn(ov["label"], ("long build-up", "short build-up", "short covering", "long unwinding"))
        nsc = self.read("news_scorecard.json")
        self.assertEqual(nsc["picks"]["n"], 14)
        self.assertEqual(nsc["by"]["run"]["1130"]["n"], 7)
        self.assertEqual(nsc["speed_filings"]["n"], 7)
        self.assertEqual(nsc["speed_picks"]["n"], 14)    # picks without a news time are measured from the previous close
        self.assertIn("## Speed", (Path(self.tmp) / "momentum" / "news_scorecard.md").read_text())
        self.assertEqual(nsc["seen"]["n"], 7)              # STOCK09 has a direction; STOCK10 does not
        self.assertEqual(nsc["by"]["news_type"]["order"]["n"], 7)
        self.assertEqual(nsc["sessions"], 7)

    def test_2_skips_and_windows(self):
        n = len(fake_net.sent_messages)
        at("2026-11-14T08:10:05+05:30")  # Saturday
        self.assertEqual(run.main(["data"]), 0)
        at("2026-11-10T09:07:20+05:30")  # holiday
        self.assertEqual(run.main(["preopen"]), 0)
        at("2026-11-12T12:00:00+05:30")  # outside every window
        for cmd in ("data", "preopen", "check5", "check30", "eod"):
            self.assertEqual(run.main([cmd]), 0)
        self.assertEqual(len(fake_net.sent_messages), n)
        self.assertEqual(store.read_json("status.json")["momentum_preopen"]["skipped"], "NSE holiday (Upstox)")

    def test_3_no_secrets_and_selftest(self):
        at("2026-11-12T08:20:00+05:30")
        self.assertEqual(run.main(["selftest"]), 0)
        st = store.read_json("status.json")["momentum_selftest"]
        self.assertTrue(st["ok"], st)
        for p in Path(self.tmp).rglob("*"):
            if p.is_file():
                body = p.read_text(errors="replace")
                for secret in ("tok-SECRET-123456", "999:SECRET-BOT-TOKEN", "sk-SECRET-KEY-abcdef"):
                    self.assertNotIn(secret, body, p)
        for m in fake_net.sent_messages:
            self.assertNotIn("SECRET", m)

    def test_4_failure_is_reported(self):
        at("2026-11-12T09:07:20+05:30")
        n = len(fake_net.sent_messages)
        real = api.quotes
        api.quotes = lambda keys: (_ for _ in ()).throw(api.UpstoxError("HTTP 500 for quotes"))
        try:
            self.assertEqual(run.main(["preopen"]), 1)
        finally:
            api.quotes = real
        self.assertIn("preopen run failed", fake_net.sent_messages[-1])
        self.assertEqual(len(fake_net.sent_messages), n + 1)
        self.assertFalse(store.read_json("status.json")["momentum_preopen"]["ok"])


class Flows(unittest.TestCase):
    def test_single_day_from_walks_back(self):
        # The live API answers with only the day named in 'from'; the newest day with data is 2 weekdays back.
        days = list(api._flow_days())
        have = days[2]
        calls = []

        def fake_get(path, params=None, timeout=15):
            frm = dict(params)["from"]
            calls.append((path, frm))
            if frm != have:
                return {}
            ts = int(datetime.fromisoformat(have + "T00:00:00+05:30").timestamp() * 1000)
            rec = {"time_stamp": ts, "buy_amount": 10.0, "sell_amount": 4.0,
                   "total_long_contracts": 1, "total_short_contracts": 3}
            return {seg: [rec] for k, seg in params if k == "data_type"}

        old = api._get
        api._get = fake_get
        try:
            f = api.flows()
        finally:
            api._get = old
        for name in ("fii_cash", "fii_index_fut", "fii_stock_fut", "dii_cash"):
            self.assertEqual(f[name]["date"], have)
            self.assertEqual(f[name]["net"], 6.0)
        self.assertEqual(f["fii_index_fut"]["long_share"], 0.25)
        self.assertEqual(len(calls), 6)


class AuctionReread(unittest.TestCase):
    def test_rereads_until_most_quotes_carry_todays_auction_trade(self):
        import types
        tmp = tempfile.mkdtemp(prefix="nf_auc_")
        saved = (api.quotes, run.time.sleep, store.DATA_DIR)
        store.DATA_DIR = Path(tmp)
        by_key = {"K%d" % i: "S%d" % i for i in range(10)}
        reads = []

        def quotes(keys):
            n = 4 if not reads else 10      # first read: only 4 of 10 updated
            reads.append(n)
            return {k: {"volume": 100.0, "traded_on": "2026-11-26" if i < n else "2026-11-25"}
                    for i, k in enumerate(sorted(by_key))}
        api.quotes, run.time.sleep = quotes, lambda s: None
        try:
            now = datetime(2026, 11, 26, 9, 10, tzinfo=run.now_ist().tzinfo)
            out = run.auction_read(by_key, list(by_key), "2026-11-26", now, {}, {},
                                   types.SimpleNamespace(dry_run=False, force=False))
        finally:
            api.quotes, run.time.sleep, store.DATA_DIR = saved
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(reads, [4, 10])
        self.assertEqual(out["stocks_with_volume"], 10)


if __name__ == "__main__":
    unittest.main()


class Filings(unittest.TestCase):
    def test_classify_amounts_times(self):
        from momentum import filings as f
        self.assertEqual(f.classify("Outcome of Board Meeting - Financial Results"), "results")
        self.assertEqual(f.classify("Receipt of Letter of Award worth Rs 1,250 crore"), "order")
        self.assertEqual(f.classify("Loan agreement signed"), "other")          # 'loa' must not match inside 'loan'
        self.assertEqual(f.classify("Newspaper Publication"), "noise")
        self.assertEqual(f.classify("USFDA issues Form 483"), "regulatory")
        self.assertEqual(f.amount_crore("order of Rs 1,250 crore"), 1250.0)
        self.assertEqual(f.amount_crore("INR 450 million"), 45.0)
        self.assertEqual(f.amount_crore("₹ 82.5 Cr"), 82.5)
        self.assertIsNone(f.amount_crore("no money here"))
        self.assertEqual(f.parse_time("29-Nov-2026 17:30:12").isoformat(), "2026-11-29T17:30:12+05:30")

    def test_job_writes_dedupes_and_alerts(self):
        from momentum import filings as f
        tmp = tempfile.mkdtemp(prefix="nf_fil_")
        saved = (store.DATA_DIR, f.fetch_all, api.load_universe, api.quotes, os.environ.get("NF_FAKE_NOW"))
        sent = []
        tg = types.SimpleNamespace(send=lambda text, dry: sent.append(text))
        uni = {"stocks": {"ABC": {"eq": "NSE_EQ|ABC", "name": "Abc Industries Limited"},
                          "XYZ": {"eq": "NSE_EQ|XYZ", "name": "Xyz Limited"}}}
        try:
            store.DATA_DIR = Path(tmp)
            (Path(tmp) / "momentum" / "filings").mkdir(parents=True)
            (Path(tmp) / "cache").mkdir()
            api.load_universe = lambda: uni
            api.quotes = lambda keys: {"NSE_EQ|ABC": {"last": 102.0, "prev": 100.0}}
            items = [
                {"source": "nse_api", "symbol_hint": "ABC", "company": "Abc Industries Limited", "category": "Award of Order",
                 "headline": "Order worth Rs 500 crore from NHAI", "time": "30-Nov-2026 10:01:00", "url": "u1"},
                {"source": "bse_api", "symbol_hint": "", "company": "ABC INDUSTRIES LTD", "category": "Company Update",
                 "headline": "Order worth Rs 500 crore from NHAI", "time": "30-Nov-2026 10:01:30", "url": "u2"},  # same filing, other source
                {"source": "nse_rss", "symbol_hint": "XYZ", "company": "Xyz", "headline": "Newspaper Publication", "time": "30-Nov-2026 09:50:00"},
                {"source": "nse_rss", "symbol_hint": "NOTFO", "company": "Other", "headline": "Results", "time": "30-Nov-2026 09:55:00"},
                {"source": "nse_api", "symbol_hint": "XYZ", "company": "Xyz Limited", "headline": "Resignation of CFO",
                 "time": "30-Nov-2026 07:10:00"}]   # material but too old to alert at 10:05
            f.fetch_all = lambda now: (items, {"nse_rss": {"ok": False, "n": 0, "error": "HTTP 403"},
                                               "nse_api": {"ok": True, "n": 3}, "bse_api": {"ok": True, "n": 1}})
            now = lambda: datetime(2026, 11, 30, 10, 5, tzinfo=run.now_ist().tzinfo)
            args = types.SimpleNamespace(force=False, dry_run=True, no_telegram=False)
            self.assertEqual(f.cmd_filings(args, now, tg), 0)
            rows = store.load("momentum/filings/2026-11-30.jsonl")
            self.assertEqual(sorted((r["symbol"], r["category"]) for r in rows),
                             [("ABC", "order"), ("XYZ", "management"), ("XYZ", "noise")])
            abc = next(r for r in rows if r["symbol"] == "ABC")
            self.assertEqual(abc["amount_cr"], 500.0)
            self.assertEqual(abc["price_at_seen"]["chg"], 2.0)
            self.assertEqual(len(sent), 1)
            self.assertIn("ABC", sent[0])
            self.assertNotIn("Resignation", sent[0])
            st = store.read_json("status.json")["momentum_filings"]
            self.assertTrue(st["ok"])
            self.assertEqual(st["new"], 3)
            # second pass: nothing new, no alert
            self.assertEqual(f.cmd_filings(args, now, tg), 0)
            self.assertEqual(len(store.load("momentum/filings/2026-11-30.jsonl")), 3)
            self.assertEqual(len(sent), 1)
            # evening: a results filing is alerted as news before the open; a CFO exit is not
            eve = lambda: datetime(2026, 11, 30, 18, 10, tzinfo=run.now_ist().tzinfo)
            items += [{"source": "nse_api", "symbol_hint": "ABC", "company": "Abc Industries Limited", "category": "Financial Results",
                       "headline": "Unaudited financial results for the quarter", "time": "30-Nov-2026 18:02:00", "url": "u3"},
                      {"source": "nse_api", "symbol_hint": "XYZ", "company": "Xyz Limited", "headline": "Resignation of Company Secretary",
                       "time": "30-Nov-2026 18:03:00"}]
            self.assertEqual(f.cmd_filings(args, eve, tg), 0)
            self.assertEqual(len(sent), 2)
            self.assertIn("NEWS BEFORE THE OPEN", sent[1])
            self.assertIn("Unaudited", sent[1])
            self.assertNotIn("Company Secretary", sent[1])
            # next morning 08:50: one digest with everything material since the 15:30 close, sent once
            dig = lambda: datetime(2026, 12, 1, 8, 50, tzinfo=run.now_ist().tzinfo)
            self.assertEqual(f.cmd_filings(args, dig, tg), 0)
            self.assertIn("OVERNIGHT NEWS DIGEST", sent[-1])
            self.assertIn("Unaudited", sent[-1])
            self.assertIn("Company Secretary", sent[-1])
            self.assertNotIn("NHAI", sent[-1])   # filed during market hours, already traded
            n = len(sent)
            self.assertEqual(f.cmd_filings(args, dig, tg), 0)
            self.assertEqual(len(sent), n)
            # outside 07:00-22:00 nothing runs
            late = lambda: datetime(2026, 11, 30, 23, 0, tzinfo=run.now_ist().tzinfo)
            items.append({"source": "nse_api", "symbol_hint": "ABC", "headline": "Results", "time": "30-Nov-2026 22:50:00"})
            self.assertEqual(f.cmd_filings(args, late, tg), 0)
            self.assertEqual(len(store.load("momentum/filings/2026-11-30.jsonl")), 5)
        finally:
            store.DATA_DIR, f.fetch_all, api.load_universe, api.quotes, fake_now = saved
            shutil.rmtree(tmp, ignore_errors=True)

    def test_news_move_confirmation(self):
        from momentum import filings as f
        tz = run.now_ist().tzinfo
        p = {"symbol": "ZYD", "category": "regulatory", "headline": "USFDA approval", "published": "2026-12-17T10:56:00+05:30",
             "seen": "2026-12-17T10:58:00+05:30", "px": 1000.0, "vol": 100000, "usual_move": 1.5}
        at = lambda h, m: datetime(2026, 12, 17, h, m, tzinfo=tz)
        self.assertIsNone(f.confirm_check(p, {"last": 1010, "volume": 200000}, at(11, 0)))       # too soon
        self.assertIsNone(f.confirm_check(p, {"last": 1005, "volume": 300000}, at(11, 10)))      # moved too little
        self.assertIsNone(f.confirm_check(p, {"last": 1012, "volume": 102000}, at(11, 10)))      # no volume
        s = f.confirm_check(p, {"last": 1012, "volume": 140000}, at(11, 10))   # 40k in 12 min vs 100k in 103 min
        self.assertEqual((s["direction"], s["stop"], s["target"]), ("UP", 1000.0, 1036.0))
        s2 = f.confirm_check(dict(p, px=1000.0), {"last": 990, "volume": 140000}, at(11, 10))
        self.assertEqual((s2["direction"], s2["stop"]), ("DOWN", 1000.0))
        txt = f.newsmove_text([dict(s, filing=p, option=None)])
        self.assertIn("NEWS + MOVE CONFIRMED", txt)
        self.assertIn("BUY near 1012.00", txt)

    def test_snap_labels(self):
        from momentum import newstrack as nt
        self.assertEqual([nt.snap_label(dtime(*t)) for t in ((9, 30), (9, 45), (11, 30), (13, 30), (9, 52))],
                         ["0930", "0945", "1130", "1330", "0945"])


class Unusual(unittest.TestCase):
    def test_detect(self):
        from momentum import unusual as u
        day = "2026-11-30"
        t = lambda hm: "%sT%s:00+05:30" % (day, hm)
        trail = {
            t("10:00"): {"JUMP": [100.0, 100000], "SLOW": [100.0, 100000], "QUIET": [100.0, 100000], "DROP": [200.0, 50000]},
            t("10:15"): {"JUMP": [101.0, 130000], "SLOW": [100.5, 110000], "QUIET": [100.2, 101000], "DROP": [196.0, 80000]},
            t("10:30"): {"JUMP": [103.5, 300000], "SLOW": [103.5, 115000], "QUIET": [100.4, 102000], "DROP": [192.0, 160000]},
        }
        usual = {"JUMP": 1.2, "SLOW": 1.2, "QUIET": 1.2, "DROP": 1.5}
        now = datetime.fromisoformat(t("10:30"))
        got = {r["symbol"]: r for r in u.detect(trail, now, usual)}
        # JUMP: +3.5% in 30 min (2.9x its usual day); 200k shares in 30 min vs 100k in the 45 min before: 3.0x -> flagged
        # DROP: -4% (2.7x usual); 110k in 30 min vs 50k in the 45 min before: 3.3x -> flagged
        # SLOW: +3.5% but only 15k shares in 30 min (0.2x) -> not flagged; QUIET: +0.4% -> not flagged
        self.assertEqual(sorted(got), ["DROP", "JUMP"])
        self.assertEqual(got["JUMP"]["vol_pace_x"], 3.0)
        self.assertEqual(got["DROP"]["direction"], "DOWN")
        self.assertEqual(got["DROP"]["move"], -4.0)
        self.assertEqual(got["DROP"]["minutes"], 30)
        self.assertGreaterEqual(got["DROP"]["vol_pace_x"], 3.0)
        # SLOW moved a lot but on little volume; QUIET did not move
        # too early in the session: nothing (needs 45 minutes of trading for a volume pace)
        early = {k.replace("10:", "09:").replace("09:00", "09:20").replace("09:15", "09:35").replace("09:30", "09:50"): v
                 for k, v in trail.items()}
        self.assertEqual(u.detect(early, datetime.fromisoformat(t("09:50")), usual), [])
        # one point only: nothing
        self.assertEqual(u.detect({t("10:30"): trail[t("10:30")]}, now, usual), [])

    def test_job_alerts_once_with_filing(self):
        from momentum import unusual as u
        tmp = tempfile.mkdtemp(prefix="nf_unu_")
        saved = (store.DATA_DIR, api.load_universe, api.quotes, u.now_ist)
        sent = []
        tg = types.SimpleNamespace(send=lambda text, dry: sent.append(text))
        uni = {"stocks": {"DROP": {"eq": "NSE_EQ|DROP"}, "FLAT": {"eq": "NSE_EQ|FLAT"}}}
        prices = {"10:00": (200.0, 50000), "10:15": (196.0, 80000), "10:30": (192.0, 160000), "10:35": (191.0, 170000)}
        clock = {"t": "10:00"}
        try:
            store.DATA_DIR = Path(tmp)
            for d in ("momentum/unusual", "momentum/filings", "cache"):
                (Path(tmp) / d).mkdir(parents=True)
            store.write_json("momentum/latest.json", {"stocks": {"DROP": {"atr_pct": 2.25}, "FLAT": {"atr_pct": 2.0}}})
            with open(Path(tmp) / "momentum/filings/2026-11-30.jsonl", "w") as fh:
                fh.write(json.dumps({"symbol": "DROP", "category": "regulatory", "headline": "SEBI order",
                                     "published": "2026-11-30T10:02:00+05:30"}) + "\n")
            api.load_universe = lambda: uni
            api.quotes = lambda keys: {"NSE_EQ|DROP": {"last": prices[clock["t"]][0], "volume": prices[clock["t"]][1], "prev": 200.0},
                                       "NSE_EQ|FLAT": {"last": 100.0, "volume": 1000, "prev": 100.0}}
            u.now_ist = lambda: datetime.fromisoformat("2026-11-30T%s:00+05:30" % clock["t"])
            args = types.SimpleNamespace(force=False, dry_run=True)
            for hm in ("10:00", "10:15", "10:30", "10:35"):
                clock["t"] = hm
                self.assertEqual(u.cmd_unusual(args, tg), 0)
            rows = store.load("momentum/unusual/2026-11-30.jsonl")
            self.assertEqual([(r["symbol"], r["time"]) for r in rows], [("DROP", "10:30")])   # alerted once
            self.assertEqual(rows[0]["filing"]["category"], "regulatory")
            self.assertEqual(len(sent), 1)
            self.assertIn("DROP", sent[0])
            self.assertIn("SEBI order", sent[0])
        finally:
            store.DATA_DIR, api.load_universe, api.quotes, u.now_ist = saved
            shutil.rmtree(tmp, ignore_errors=True)

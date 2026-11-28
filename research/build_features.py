"""Build the stock-day table for the momentum study (see research/STUDY_PLAN.md).

Runs on a workstation, not on the VM: needs pandas and numpy (the scheduled jobs stay
standard-library only). Input: the research-data branch checked out in a folder.

    python3 research/build_features.py <data_dir> <out.pkl|out.csv.gz>

One row per stock per day. Every feature uses only what is known at 09:45 (bars up to
and including 09:44) or earlier days. Outcomes are measured from the 09:45 bar's open.
Raw outcomes are stored unsigned (long view) and per side for the trade simulation,
so any direction rule can be applied later.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GROUPS = {
    "private_banks": ["HDFCBANK", "ICICIBANK", "AXISBANK", "KOTAKBANK"],
    "psu_banks_lenders": ["SBIN", "BANKBARODA", "BAJFINANCE", "SHRIRAMFIN"],
    "it": ["TCS", "INFY", "HCLTECH", "WIPRO"],
    "auto": ["MARUTI", "M&M", "BAJAJ-AUTO", "EICHERMOT"],
    "metals_energy": ["TATASTEEL", "HINDALCO", "RELIANCE", "ONGC"],
    "defence_capgoods": ["LT", "BEL", "HAL", "BHARTIARTL"],
}
SECTOR = {
    **{s: "Nifty Pvt Bank" for s in GROUPS["private_banks"]},
    "SBIN": "Nifty PSU Bank", "BANKBARODA": "Nifty PSU Bank",
    "BAJFINANCE": "Nifty Fin Service", "SHRIRAMFIN": "Nifty Fin Service",
    **{s: "Nifty IT" for s in GROUPS["it"]},
    **{s: "Nifty Auto" for s in GROUPS["auto"]},
    "TATASTEEL": "Nifty Metal", "HINDALCO": "Nifty Metal",
    "RELIANCE": "Nifty Energy", "ONGC": "Nifty Energy",
    "BEL": "Nifty India Defence", "HAL": "Nifty India Defence",
}
STOPS = (0.35, 0.5, 0.75)        # in ATR; 0.5 is the main one, the others are robustness only
COST = 0.0006                    # round trip, fraction of price
EXPIRY_SWITCH = pd.Timestamp("2025-09-01")   # Nifty weekly expiry Thursday -> Tuesday


def fname(name):
    return name.replace(" ", "_").replace("&", "and").replace("/", "_") + ".csv.gz"


def load(data_dir, name):
    d = pd.read_csv(Path(data_dir) / "minutes" / fname(name))
    d["ts"] = pd.to_datetime(d["ts"])
    d["date"] = d["ts"].dt.normalize()
    d["hm"] = d["ts"].dt.hour * 100 + d["ts"].dt.minute
    d = d[(d["hm"] >= 915) & (d["hm"] <= 1529)]
    n = d.groupby("date")["ts"].transform("size")
    return d[n >= 300].reset_index(drop=True)


def daily_and_open(d):
    """Daily bars, ATR (prior 14 days only) and the first-30-minute summary for one instrument."""
    g = d.groupby("date")
    day = pd.DataFrame({"o": g["o"].first(), "h": g["h"].max(), "l": g["l"].min(), "c": g["c"].last(),
                        "v": g["v"].sum()})
    pc = day["c"].shift()
    tr = pd.concat([day["h"] - day["l"], (day["h"] - pc).abs(), (day["l"] - pc).abs()], axis=1).max(axis=1)
    day["atr"] = tr.rolling(14).mean().shift()          # known before today's open
    day["pc"] = pc
    day["ph"], day["pl"] = day["h"].shift(), day["l"].shift()
    day["h20"] = day["h"].rolling(20).max().shift()
    day["l20"] = day["l"].rolling(20).min().shift()
    day["ret1"] = (day["c"].shift() - day["c"].shift(2))          # yesterday's move
    day["ret20"] = (day["c"].shift() - day["c"].shift(21))        # 20 days to yesterday
    day["dret"] = day["c"].pct_change()

    first = d[d["hm"] < 945]
    f = first.groupby("date")
    tp = (first["h"] + first["l"] + first["c"]) / 3
    pv = (tp * first["v"]).groupby(first["date"]).sum()
    vol = f["v"].sum()
    day["o30"], day["h30"], day["l30"], day["c30"] = f["o"].first(), f["h"].max(), f["l"].min(), f["c"].last()
    day["v30"] = vol
    day["vwap30"] = (pv / vol).where(vol > 0)
    day["v30_med20"] = day["v30"].rolling(20).median().shift()
    at945 = d[d["hm"] == 945].set_index("date")["o"]
    day["entry"] = at945
    return day


def paths(d, day):
    """Per day: closes at 12:44 and 15:14, and the trade simulation for both sides and every stop."""
    out = {}
    for dt, x in d[d["hm"] >= 945].groupby("date"):
        atr, entry = day.at[dt, "atr"], day.at[dt, "entry"]
        if not np.isfinite(atr) or not np.isfinite(entry) or atr <= 0:
            continue
        hm = x["hm"].to_numpy()
        o, h, l, c = (x[k].to_numpy() for k in ("o", "h", "l", "c"))
        i3 = np.searchsorted(hm, 1245)        # bars 09:45..12:44
        ie = np.searchsorted(hm, 1515)        # bars 09:45..15:14
        if i3 == 0 or ie == 0 or hm[i3 - 1] != 1244 or hm[ie - 1] != 1514:
            continue
        rec = {"c1244": c[i3 - 1], "c1514": c[ie - 1]}
        for side in (1, -1):
            tag = "L" if side == 1 else "S"
            fav = (h - entry) if side == 1 else (entry - l)          # favourable excursion per bar
            adv = (entry - l) if side == 1 else (h - entry)          # adverse excursion per bar
            for s in STOPS:
                stop_d = s * atr
                for end, etag in ((i3, "3"), (ie, "e")):
                    hit = np.nonzero(adv[:end] >= stop_d)[0]
                    if hit.size:
                        k = hit[0]
                        gap_through = (entry - o[k]) if side == 1 else (o[k] - entry)
                        res = -max(stop_d, gap_through)      # filled at the stop, or worse if the bar opens beyond it
                    else:
                        k = end
                        res = side * (c[end - 1] - entry)
                    rec["R%s_%s_%s" % (tag, s, etag)] = res / stop_d
                    if s == 0.5:
                        tgt = np.nonzero(fav[:end] >= atr)[0]
                        # a bar touching both is counted as stopped first (conservative)
                        rec["clean%s_%s" % (tag, etag)] = bool(tgt.size and (not hit.size or tgt[0] < hit[0]))
            rec["mfe%s_3" % tag] = fav[:i3].max() / atr
            rec["mae%s_3" % tag] = adv[:i3].max() / atr
        out[dt] = rec
    return pd.DataFrame.from_dict(out, orient="index")


def first_trend_start(d, day):
    """Description only: earliest 5-minute bar from which price moves >= 1 ATR within 3 hours (36 bars)."""
    x = d.set_index("ts")[["o", "h", "l", "c"]].groupby(d["date"].values)
    res = {}
    for dt, g in x:
        atr = day.at[dt, "atr"]
        if not np.isfinite(atr):
            continue
        b = g.resample("5min", label="left").agg({"o": "first", "h": "max", "l": "min", "c": "last"}).dropna()
        if len(b) < 40:
            continue
        o, h, l = b["o"].to_numpy(), b["h"].to_numpy(), b["l"].to_numpy()
        n, w = len(b), 36
        best = None
        for i in range(n):
            j = min(n, i + w)
            up, dn = h[i:j].max() - o[i], o[i] - l[i:j].min()
            if max(up, dn) >= atr:
                best = (b.index[i].hour * 100 + b.index[i].minute, 1 if up >= dn else -1)
                break
        res[dt] = {"trend1_start": best[0] if best else np.nan, "trend1_dir": best[1] if best else 0}
    return pd.DataFrame.from_dict(res, orient="index")


def main(data_dir, out):
    names = [s for g in GROUPS.values() for s in g]
    idx_names = sorted(set(SECTOR.values()) | {"Nifty 50", "India VIX"})
    idx = {}
    for n in idx_names:
        dd = load(data_dir, n)
        idx[n] = daily_and_open(dd)
        print("index", n, len(idx[n]), flush=True)
    nifty, vix = idx["Nifty 50"], idx["India VIX"]
    nifty_m30 = (nifty["c30"] - nifty["o30"]) / nifty["atr"]
    nifty_r30 = nifty["c30"] / nifty["o30"] - 1
    nifty_rng30 = (nifty["h30"] - nifty["l30"]) / nifty["atr"]

    rows = []
    for sym in names:
        d = load(data_dir, sym)
        day = daily_and_open(d)
        p = paths(d, day)
        t = first_trend_start(d, day)
        day = day.join(p).join(t)
        beta = (day["dret"].rolling(60).cov(nifty["dret"].reindex(day.index))
                / nifty["dret"].reindex(day.index).rolling(60).var()).shift()
        f = pd.DataFrame(index=day.index)
        f["sym"] = sym
        f["group"] = next(g for g, v in GROUPS.items() if sym in v)
        f["atr"], f["entry"], f["open"] = day["atr"], day["entry"], day["o30"]
        f["atr_pct"] = day["atr"] / day["pc"] * 100
        f["D"] = np.sign(day["entry"] - day["o30"])
        f["move30_signed"] = (day["entry"] - day["o30"]) / day["atr"]             # used with D
        f["or_move"] = f["move30_signed"].abs()                                     # 1
        f["gap"] = (day["o30"] - day["pc"]) / day["atr"]                            # 2 (raw, sign later)
        f["rvol"] = day["v30"] / day["v30_med20"]                                   # 3
        rng = (day["h30"] - day["l30"])
        f["drive_up"] = ((day["entry"] - day["l30"]) / rng).where(rng > 0)          # 4: 1 = at the high
        f["vwap_dist"] = (day["entry"] - day["vwap30"]) / day["atr"]                # 5 (raw)
        f["nifty30"] = nifty_m30.reindex(day.index)                                 # 6 (raw)
        sec = SECTOR.get(sym)
        if sec:
            si = idx[sec]
            f["sector30"] = ((si["c30"] - si["o30"]) / si["atr"]).reindex(day.index)  # 7 (raw)
        else:
            f["sector30"] = np.nan
        f["beta60"] = beta
        f["rs30"] = ((day["entry"] / day["o30"] - 1) - beta * nifty_r30.reindex(day.index)) * day["entry"] / day["atr"]  # 8 (raw)
        f["above_ph"] = day["entry"] > day["ph"]                                    # 9
        f["below_pl"] = day["entry"] < day["pl"]
        f["above_h20"] = day["entry"] > day["h20"]
        f["below_l20"] = day["entry"] < day["l20"]
        f["ret1"] = day["ret1"] / day["atr"]                                        # 10 (raw)
        f["ret20"] = day["ret20"] / day["atr"]                                      # 11 (raw)
        f["vix_prev"] = vix["pc"].reindex(day.index)                                # 12
        f["vix_chg"] = (vix["c30"] - vix["pc"]).reindex(day.index)
        f["nifty_rng30"] = nifty_rng30.reindex(day.index)                           # 13
        wd = pd.Series(day.index.weekday, index=day.index)
        f["expiry_day"] = np.where(day.index < EXPIRY_SWITCH, wd == 3, wd == 1)     # 14
        # outcomes, long view, in ATR
        f["y3_long"] = (day["c1244"] - day["entry"]) / day["atr"]
        f["yeod_long"] = (day["c1514"] - day["entry"]) / day["atr"]
        f["cost_atr"] = COST * day["entry"] / day["atr"]
        for col in p.columns:
            if col.startswith(("R", "clean", "mfe", "mae")):
                f[col] = day[col]
        f["trend1_start"], f["trend1_dir"] = day["trend1_start"], day["trend1_dir"]
        rows.append(f)
        print(sym, len(f), flush=True)
    tab = pd.concat(rows).rename_axis("date").reset_index()
    tab = tab[tab["atr"].notna() & tab["entry"].notna() & tab["y3_long"].notna()]
    if out.endswith(".pkl"):
        tab.to_pickle(out)
    else:
        tab.to_csv(out, index=False)
    print("rows", len(tab), "days", tab["date"].nunique())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

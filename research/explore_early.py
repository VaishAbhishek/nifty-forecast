"""Exploratory, development years only (2022-2024), written after the main test found no feature.
Labelled exploratory in the results; anything promising here becomes a new pre-registered hypothesis.

A. Is a large-cap 3-hour trend mostly the market? B. Do earlier entries behave differently from 09:45?
"""
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, "nifty-forecast/research")
from build_features import GROUPS, load, daily_and_open, COST

DATA = sys.argv[1]
DEV_END = pd.Timestamp("2024-12-31")
VARIANTS = {  # name: (entry bar, signal reference bar or 'gap', exit bar = entry + 3h - 1 minute)
    "B1 09:16 follow the gap": (916, "gap", 1215),
    "B2 09:20 follow first 5 min": (920, 915, 1219),
    "B3 09:30 follow first 15 min": (930, 915, 1229),
    "B4 09:45 follow first 30 min (main test)": (945, 915, 1244),
}

nifty = load(DATA, "Nifty 50"); nd = daily_and_open(nifty)
nm = nifty.set_index(["date", "hm"])["c"]
out, trend_rows = [], []
for sym in [s for g in GROUPS.values() for s in g]:
    d = load(DATA, sym); day = daily_and_open(d)
    d = d[d["date"] <= DEV_END]
    by = d.set_index(["date", "hm"])
    for dt, x in d.groupby("date"):
        atr = day.at[dt, "atr"]; pc = day.at[dt, "pc"]
        if not np.isfinite(atr) or not np.isfinite(pc):
            continue
        x = x.set_index("hm")
        o915 = x["o"].iloc[0]
        for name, (ent, ref, ex) in VARIANTS.items():
            if ent not in x.index or ex not in x.index:
                continue
            e = x.at[ent, "o"]
            sig = (o915 - pc) if ref == "gap" else (e - x.at[ref, "o"])
            D = np.sign(sig)
            if D == 0:
                continue
            seg = x.loc[ent:ex]
            adv = (e - seg["l"]) if D > 0 else (seg["h"] - e)
            hit = np.nonzero(adv.to_numpy() >= 0.5 * atr)[0]
            if hit.size:
                k = hit[0]; ob = seg["o"].iloc[k]
                res = -max(0.5 * atr, (e - ob) if D > 0 else (ob - e))
            else:
                res = D * (seg["c"].iloc[-1] - e)
            out.append({"v": name, "date": dt, "sym": sym, "y": D * (seg["c"].iloc[-1] - e) / atr,
                        "R": res / (0.5 * atr) - COST * e / atr / 0.5})
        # A: stock 09:15->12:44 move vs Nifty's over the same window, in each one's ATR
        if 1244 in x.index and (dt, 1244) in nm.index and (dt, 915) in nm.index and np.isfinite(nd.at[dt, "atr"]):
            s_mv = (x.at[1244, "c"] - o915) / atr
            n_mv = (nm[(dt, 1244)] - nifty[(nifty.date == dt) & (nifty.hm == 915)]["o"].iloc[0]) / nd.at[dt, "atr"]
            trend_rows.append({"sym": sym, "date": dt, "s": s_mv, "n": n_mv})
    print(sym, flush=True)

r = pd.DataFrame(out); r["year"] = r["date"].dt.year
print("\n== B. Entry time (development years; Y = 3-hour result in ATR; R after costs, 0.5-ATR stop)")
for v, g in r.groupby("v", sort=False):
    yr = g.groupby("year")["y"].mean().round(3).to_dict()
    print("%-42s n %5d  Y %+.3f  R %+.3f  win %.1f%%  by year %s" % (v, len(g), g["y"].mean(), g["R"].mean(),
                                                                       100 * (g["R"] > 0).mean(), yr))
a = pd.DataFrame(trend_rows)
big = a[a["s"].abs() >= 1]
same = np.sign(big["s"]) == np.sign(big["n"])
print("\n== A. Stock-days that moved >= 1 ATR from 09:15 to 12:44: %d (%.1f%% of %d)" % (len(big), 100 * len(big) / len(a), len(a)))
print("   Nifty moved the same way: %.1f%%;  Nifty moved >= 0.5 of its ATR the same way: %.1f%%"
      % (100 * same.mean(), 100 * (same & (big["n"].abs() >= 0.5)).mean()))
print("   Correlation of stock move with Nifty move, all stock-days: %.2f" % a["s"].corr(a["n"]))

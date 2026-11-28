"""Momentum study analysis (see research/STUDY_PLAN.md). Needs pandas and numpy.

    python3 research/analyze.py dev  <features.pkl>      # development years only
    python3 research/analyze.py hold <features.pkl> <rule.json>   # the one holdout run

Main direction D = sign(entry - open). Y3 = D x (12:44 close - entry) / ATR.
Trade R = 0.5-ATR stop, exit 12:45, minus costs (in R).
"""
import json
import sys

import numpy as np
import pandas as pd

DEV_END = pd.Timestamp("2024-12-31")
HOLD_START = pd.Timestamp("2025-01-01")
RNG = np.random.default_rng(7)
NBOOT = 2000

# feature -> (column built below, kind) ; kind "q" = quintiles, "b" = binary
FEATURES = {
    "1 opening move size": ("or_move", "q"),
    "2 gap with D": ("gap_D", "q"),
    "3 relative volume": ("rvol", "q"),
    "4 opening drive": ("drive_D", "q"),
    "5 VWAP with D": ("vwap_D", "q"),
    "6 market agreement": ("nifty_D", "q"),
    "7 sector agreement": ("sector_D", "q"),
    "8 strength vs Nifty": ("rs_D", "q"),
    "9a yesterday high/low break": ("brk1", "b"),
    "9b 20-day high/low break": ("brk20", "b"),
    "10 yesterday's move with D": ("ret1_D", "q"),
    "11 20-day trend with D": ("ret20_D", "q"),
    "12a VIX level": ("vix_prev", "q"),
    "12b VIX change": ("vix_chg", "q"),
    "13 market opening range": ("nifty_rng30", "q"),
    "14 expiry day": ("expiry_day", "b"),
}


def prepare(t):
    t = t[t["D"] != 0].copy()
    D = t["D"]
    t["y3"] = D * t["y3_long"]
    t["yeod"] = D * t["yeod_long"]
    for s in ("0.35", "0.5", "0.75"):
        for e in ("3", "e"):
            raw = np.where(D > 0, t["RL_%s_%s" % (s, e)], t["RS_%s_%s" % (s, e)])
            t["R_%s_%s" % (s, e)] = raw - t["cost_atr"] / float(s)
    t["R"] = t["R_0.5_3"]
    t["win"] = t["R"] > 0
    t["clean"] = np.where(D > 0, t["cleanL_3"], t["cleanS_3"]).astype(bool)
    t["gap_D"] = D * t["gap"]
    t["drive_D"] = np.where(D > 0, t["drive_up"], 1 - t["drive_up"])
    t["vwap_D"] = D * t["vwap_dist"]
    t["nifty_D"] = D * t["nifty30"]
    t["sector_D"] = D * t["sector30"]
    t["rs_D"] = D * t["rs30"]
    t["brk1"] = np.where(D > 0, t["above_ph"], t["below_pl"]).astype(bool)
    t["brk20"] = np.where(D > 0, t["above_h20"], t["below_l20"]).astype(bool)
    t["ret1_D"] = D * t["ret1"]
    t["ret20_D"] = D * t["ret20"]
    t["year"] = t["date"].dt.year
    return t


def cuts_from(dev, col):
    return list(np.nanquantile(dev[col], [0.2, 0.4, 0.6, 0.8]))


def bucket(t, col, kind, cuts):
    if kind == "b":
        return t[col].astype(float).where(t[col].notna())
    return pd.Series(np.digitize(t[col], cuts), index=t.index).where(t[col].notna()).astype(float)


def boot_diff(t, b, top, bot, col="y3"):
    """90% CI of mean(col | b==top) - mean(col | b==bot), resampling whole days."""
    x = pd.DataFrame({"d": t["date"], "b": b, "y": t[col]}).dropna()
    g = x.groupby(["d", "b"])["y"].agg(["sum", "count"]).unstack("b").fillna(0)
    days = g.index.to_numpy()
    s_top, n_top = g[("sum", top)].to_numpy(), g[("count", top)].to_numpy()
    s_bot, n_bot = g[("sum", bot)].to_numpy(), g[("count", bot)].to_numpy()
    k = len(days)
    idx = RNG.integers(0, k, size=(NBOOT, k))
    d = s_top[idx].sum(1) / n_top[idx].sum(1) - s_bot[idx].sum(1) / n_bot[idx].sum(1)
    return np.quantile(d, [0.05, 0.95])


def boot_mean(t, col="R"):
    x = t.groupby("date")[col].agg(["sum", "count"])
    s, n = x["sum"].to_numpy(), x["count"].to_numpy()
    idx = RNG.integers(0, len(s), size=(NBOOT, len(s)))
    m = s[idx].sum(1) / n[idx].sum(1)
    return np.quantile(m, [0.05, 0.95])


def spearman(a, b):
    return pd.Series(a).rank().corr(pd.Series(b).rank())


def base_rates(t, label):
    lo, hi = boot_mean(t, "R")
    print("\n== Base rates, %s: %d stock-days, %d days" % (label, len(t), t["date"].nunique()))
    print("Follow the first 30 minutes, no filter: Y3 %.3f ATR | Yeod %.3f | trade R after costs %.3f (90%% CI %.3f..%.3f)"
          " | win %.1f%% | clean 1-ATR trend %.1f%%"
          % (t["y3"].mean(), t["yeod"].mean(), t["R"].mean(), lo, hi, 100 * t["win"].mean(), 100 * t["clean"].mean()))
    for y, g in t.groupby("year"):
        print("   %d: Y3 %.3f  R %.3f  win %.1f%%  n %d" % (y, g["y3"].mean(), g["R"].mean(), 100 * g["win"].mean(), len(g)))


def feature_table(dev):
    res, cuts_all = [], {}
    for name, (col, kind) in FEATURES.items():
        cuts = cuts_from(dev, col) if kind == "q" else None
        cuts_all[col] = cuts
        b = bucket(dev, col, kind, cuts)
        levels = sorted(b.dropna().unique())
        top, bot = levels[-1], levels[0]
        m = dev.groupby(b)[["y3", "R", "win", "clean"]].mean()
        n = dev.groupby(b).size()
        diff = m.loc[top, "y3"] - m.loc[bot, "y3"]
        lo, hi = boot_diff(dev, b, top, bot)
        rho = spearman(m.index, m["y3"]) if kind == "q" else np.sign(diff)
        yearly = [dev[dev["year"] == y].groupby(b[dev["year"] == y])["y3"].mean() for y in (2022, 2023, 2024)]
        ysign = [np.sign(s.get(top, np.nan) - s.get(bot, np.nan)) for s in yearly]
        sides = [dev[dev["D"] == s].groupby(b[dev["D"] == s])["y3"].mean() for s in (1, -1)]
        ssign = [np.sign(s.get(top, np.nan) - s.get(bot, np.nan)) for s in sides]
        ok = (abs(diff) >= 0.10 and (lo > 0 or hi < 0) and abs(rho) >= 0.8
              and len(set(ysign)) == 1 and len(set(ssign)) == 1 and ysign[0] == np.sign(diff) == ssign[0])
        res.append({"feature": name, "col": col, "diff": diff, "lo": lo, "hi": hi, "rho": rho,
                    "years": ysign, "sides": ssign, "pass": ok})
        print("\n-- %s  (%s)%s" % (name, col, "   PASS" if ok else ""))
        print("   bucket: " + " | ".join("%s: Y3 %+.3f R %+.3f win %.0f%% clean %.0f%% n %d"
                                         % (int(k), m.loc[k, "y3"], m.loc[k, "R"], 100 * m.loc[k, "win"],
                                            100 * m.loc[k, "clean"], n.loc[k]) for k in m.index))
        if kind == "q":
            print("   cut-offs: %s" % ", ".join("%.3f" % c for c in cuts))
        print("   top-bottom Y3 %+.3f (90%% CI %+.3f..%+.3f), rank corr %+.2f, by year %s, long/short %s"
              % (diff, lo, hi, rho, ysign, ssign))
    return pd.DataFrame(res), cuts_all


def describe_when(dev):
    s = dev["trend1_start"].dropna()
    print("\n== When do 1-ATR, 3-hour moves start? (development years)")
    print("Stock-days with such a move: %.1f%%" % (100 * dev["trend1_start"].notna().mean()))
    bins = [900, 930, 1000, 1030, 1100, 1200, 1300, 1600]
    lab = ["09:15-09:29", "09:30-09:59", "10:00-10:29", "10:30-10:59", "11:00-11:59", "12:00-12:59", "13:00+"]
    print((pd.cut(s, bins, labels=lab, right=False).value_counts(normalize=True).sort_index() * 100).round(1).to_string())
    same = dev.loc[dev["trend1_start"].notna()]
    print("Share where the move went the same way as the first 30 minutes: %.1f%%"
          % (100 * (same["trend1_dir"] == same["D"]).mean()))


def main():
    mode, path = sys.argv[1], sys.argv[2]
    t = prepare(pd.read_pickle(path))
    dev = t[t["date"] <= DEV_END]
    if mode == "dev":
        base_rates(dev, "development 2022-2024")
        describe_when(dev)
        res, cuts = feature_table(dev)
        print("\n== Summary")
        print(res[["feature", "diff", "lo", "hi", "rho", "years", "sides", "pass"]].round(3).to_string(index=False))
        json.dump({"cuts": cuts}, open("dev_cuts.json", "w"))
    else:
        raise SystemExit("holdout mode is added only after the rule is committed")


if __name__ == "__main__":
    main()

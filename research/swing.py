"""Swing momentum study (see research/STUDY_PLAN_SWING.md). Needs pandas and numpy.

    python3 research/swing.py dev  <daily/all.csv.gz>
    python3 research/swing.py hold <daily/all.csv.gz> <rule.json>     # once, after rule.json is committed
"""
import json
import sys

import numpy as np
import pandas as pd

DEV = (pd.Timestamp("2020-01-01"), pd.Timestamp("2024-12-31"))
HOLD = (pd.Timestamp("2025-01-01"), pd.Timestamp("2026-11-27"))
COST = 0.0020
N_UNIV, MIN_PRICE, MIN_HIST = 200, 50.0, 260
STEP = 10
HORIZONS = (2, 5, 10)
RNG = np.random.default_rng(11)
NBOOT = 4000
SIGNALS = {
    "S1 12-1 month momentum": "s1", "S2 6-1 month momentum": "s2", "S3 near 52-week high": "s3",
    "S4 20-day breakout in uptrend": "s4", "S5 short-term reversal": "s5", "S6 low volatility": "s6",
}


def load(path):
    d = pd.read_csv(path, parse_dates=["date"])
    d = d.drop_duplicates(["sym", "date"])
    nifty = d[d["sym"] == "NIFTY50"].set_index("date").sort_index()
    d = d[d["sym"] != "NIFTY50"]
    wide = {k: d.pivot(index="date", columns="sym", values=k).sort_index() for k in ("o", "c", "v")}
    return wide, nifty


def build(wide, nifty):
    o, c, v = wide["o"], wide["c"], wide["v"]
    dates = c.index
    r1 = c.pct_change(fill_method=None)
    # A daily move beyond +-40% in a large stock is almost always an unadjusted split or bad print:
    # blank that stock for the next 260 days so no signal or return spans it.
    bad = (r1.abs() > 0.40)
    taint = bad.astype(float).rolling(260, min_periods=1).max().astype(bool)
    tv = (c * v).rolling(60, min_periods=40).median()
    hist = c.notna().rolling(MIN_HIST, min_periods=1).sum()
    ok = (hist >= MIN_HIST) & (c >= MIN_PRICE) & ~taint
    rank_tv = tv.where(ok).rank(axis=1, ascending=False)
    univ = rank_tv <= N_UNIV
    sig = {
        "s1": c.shift(21) / c.shift(252) - 1,
        "s2": c.shift(21) / c.shift(126) - 1,
        "s3": c / c.rolling(252, min_periods=240).max(),
        "s4": ((c >= c.rolling(20).max()) & (c > c.rolling(200, min_periods=190).mean())).astype(float).where(c.notna()),
        "s5": -(c / c.shift(5) - 1),
        "s6": -r1.rolling(60, min_periods=50).std(),
    }
    fwd = {}
    for h in HORIZONS:
        fwd[h] = c.shift(-h) / o.shift(-1) - 1
        fwd[h] = fwd[h].where(~taint.shift(-h).fillna(False).astype(bool))
    nc, no = nifty["c"].reindex(dates), nifty["o"].reindex(dates)
    nfwd = {h: nc.shift(-h) / no.shift(-1) - 1 for h in HORIZONS}
    regime = nc > nc.rolling(200, min_periods=190).mean()
    return univ, sig, fwd, nfwd, regime, dates


def formation_dates(dates, period):
    d = dates[(dates >= period[0]) & (dates <= period[1] - pd.Timedelta(days=16))]
    return d[::STEP]


def panel(univ, sig, fwd, nfwd, regime, fdates):
    """Long table: one row per formation date x universe stock, with signals and forward returns."""
    rows = []
    for t in fdates:
        u = univ.loc[t]
        syms = u.index[u.fillna(False).to_numpy()]
        if len(syms) < 100:
            continue
        x = pd.DataFrame({k: s.loc[t, syms] for k, s in sig.items()})
        for h in HORIZONS:
            x["r%d" % h] = fwd[h].loc[t, syms]
            x["n%d" % h] = nfwd[h].loc[t]
        x = x[x["r10"].notna()]
        for h in HORIZONS:
            x["x%d" % h] = x["r%d" % h] - x["r%d" % h].mean()      # excess vs equal-weight universe
        x["date"], x["regime"] = t, bool(regime.loc[t])
        rows.append(x.rename_axis("sym").reset_index())
    p = pd.concat(rows, ignore_index=True)
    p["year"] = p["date"].dt.year
    return p


def deciles(p, col):
    if col == "s4":
        return p[col]                                   # 1 = breakout, 0 = not
    return p.groupby("date")[col].transform(lambda s: pd.qcut(s.rank(method="first"), 10, labels=False)
                                           if s.notna().sum() >= 50 else s * np.nan)


def boot(series_by_date):
    a = series_by_date.dropna().to_numpy()
    idx = RNG.integers(0, len(a), size=(NBOOT, len(a)))
    return np.quantile(a[idx].mean(1), [0.05, 0.95])


def judge(p, name, col):
    b = deciles(p, col)
    p = p.assign(b=b).dropna(subset=["b"])
    top = p["b"].max()
    per_date = p.groupby(["date", "b"])[["x10", "r10", "n10", "x5", "x2"]].mean().reset_index()
    dec = per_date.groupby("b")[["x10", "x5", "x2"]].mean()
    t = per_date[per_date["b"] == top].set_index("date")
    net_x = t["x10"] - COST
    lo, hi = boot(net_x)
    rho = pd.Series(dec.index).rank().corr(dec["x10"].rank().reset_index(drop=True)) if col != "s4" else 1.0
    yearly = net_x.groupby(net_x.index.year).mean()
    vs_nifty = (t["r10"] - COST - t["n10"]).mean()
    reg = per_date[per_date["b"] == top].merge(p[["date", "regime"]].drop_duplicates(), on="date")
    reg_m = (reg.groupby("regime")["x10"].mean() - COST).to_dict()
    ok = (net_x.mean() >= 0.004 and lo > 0 and rho >= 0.8 and (yearly > 0).sum() >= 4 and vs_nifty > 0)
    print("\n-- %s%s" % (name, "   PASS" if ok else ""))
    print("   excess vs universe per 10 days, by decile (before costs): "
          + " ".join("%+.2f%%" % (100 * v) for v in dec["x10"]))
    print("   top: after costs %+.2f%% per 10 days (90%% CI %+.2f..%+.2f), vs Nifty %+.2f%%, rank corr %+.2f"
          % (100 * net_x.mean(), 100 * lo, 100 * hi, 100 * vs_nifty, rho))
    print("   top by year: " + ", ".join("%d %+.2f%%" % (y, 100 * m) for y, m in yearly.items())
          + " | 2-day %+.2f%%, 5-day %+.2f%% (before costs)" % (100 * dec["x2"].iloc[-1], 100 * dec["x5"].iloc[-1]))
    print("   top when Nifty above / below its 200-day average: above %+.2f%%, below %+.2f%%"
          % (100 * reg_m.get(True, np.nan), 100 * reg_m.get(False, np.nan)))
    return {"signal": name, "col": col, "net": net_x.mean(), "lo": lo, "hi": hi, "rho": rho,
            "years_pos": int((yearly > 0).sum()), "vs_nifty": vs_nifty, "pass": ok,
            "above": reg_m.get(True), "below": reg_m.get(False)}


def strategy(p, cols, use_regime, label):
    """Top 10 by average rank of the chosen signals, equal weight, 10-day hold, after costs."""
    q = p.copy()
    q["score"] = sum(q.groupby("date")[c].rank(pct=True) for c in cols) / len(cols)
    picks = q.sort_values("score", ascending=False).groupby("date").head(10)
    per = picks.groupby("date").agg(r=("r10", "mean"), x=("x10", "mean"), n=("n10", "first"), regime=("regime", "first"))
    per["net"] = per["r"] - COST
    if use_regime:
        per.loc[~per["regime"], ["net", "x"]] = [0.0, 0.0]     # stay in cash below the 200-day average
        per.loc[~per["regime"], "r"] = 0.0
    xs = per["x"] - np.where(per.get("regime", True) | (not use_regime), COST, 0.0)
    lo, hi = boot(xs)
    eq = (1 + per["net"]).cumprod()
    dd = (eq / eq.cummax() - 1).min()
    print("\n== %s: %d periods" % (label, len(per)))
    print("   per 10 days after costs: return %+.2f%%, excess vs universe %+.2f%% (90%% CI %+.2f..%+.2f), vs Nifty %+.2f%%"
          % (100 * per["net"].mean(), 100 * xs.mean(), 100 * lo, 100 * hi, 100 * (per["net"] - per["n"]).mean()))
    inv = per["regime"] if use_regime else pd.Series(True, index=per.index)
    print("   invested %d of %d periods; hit rate when invested (beat universe) %.0f%%, worst period %+.1f%%,"
          " max drawdown %.1f%%, growth of 1: %.2f"
          % (inv.sum(), len(per), 100 * (xs[inv] > 0).mean(), 100 * per["net"].min(), 100 * dd, eq.iloc[-1]))
    for y, g in xs.groupby(xs.index.year):
        print("   %d: excess %+.2f%% per 10 days, return %+.2f%%, Nifty %+.2f%%"
              % (y, 100 * g.mean(), 100 * per.loc[g.index, "net"].mean(), 100 * per.loc[g.index, "n"].mean()))
    return xs, lo


def main():
    mode, path = sys.argv[1], sys.argv[2]
    wide, nifty = load(path)
    univ, sig, fwd, nfwd, regime, dates = build(wide, nifty)
    print("stocks %d, days %d, %s to %s" % (wide["c"].shape[1], len(dates), dates[0].date(), dates[-1].date()))
    if mode == "dev":
        p = panel(univ, sig, fwd, nfwd, regime, formation_dates(dates, DEV))
        print("development: %d formation dates, %.0f stocks each on average"
              % (p["date"].nunique(), p.groupby("date").size().mean()))
        print("universe equal-weight per 10 days %+.2f%%, Nifty %+.2f%%"
              % (100 * p.groupby("date")["r10"].mean().mean(), 100 * p.groupby("date")["n10"].first().mean()))
        res = pd.DataFrame([judge(p, n, c) for n, c in SIGNALS.items()])
        print("\n== Summary")
        print(res.round(4).to_string(index=False))
        passing = res[res["pass"]].sort_values("net", ascending=False)
        if len(passing):
            cols = list(passing["col"])[:3]
            strategy(p, cols, False, "Development, combined %s, no regime filter (in-sample)" % cols)
    elif mode == "hold":
        rule = json.load(open(sys.argv[3]))
        p = panel(univ, sig, fwd, nfwd, regime, formation_dates(dates, HOLD))
        strategy(p, rule["signals"], rule["regime_filter"], "HOLDOUT 2025-2026, rule %s" % rule)


if __name__ == "__main__":
    main()

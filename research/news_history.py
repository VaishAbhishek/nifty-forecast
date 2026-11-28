"""Per F&O stock: how it has behaved on its news-like days, for sizing the 09:30 news report's calls.

Runs on a workstation (pandas). Input: the research-data branch's daily/all.csv.gz and the current
F&O list (momentum/latest.json from the data branch). Output: config/news_history.json.

    python3 research/news_history.py <daily/all.csv.gz> <latest.json> config/news_history.json

A "news-like day" is a day with volume at least 3x the median of the previous 60 days AND a
close-to-close move at least 2x the stock's median absolute daily move over those 60 days.
Almost every such day has a news cause. Last 2 years only. Descriptive, not a trading rule.
"""
import json
import sys

import numpy as np
import pandas as pd


def main(daily_path, latest_path, out_path):
    fo = sorted((json.load(open(latest_path)).get("stocks") or {}).keys())
    d = pd.read_csv(daily_path, parse_dates=["date"])
    d = d[d["sym"].isin(fo)].sort_values(["sym", "date"])
    end = d["date"].max()
    start = end - pd.DateOffset(years=2)
    out = {}
    for sym, x in d.groupby("sym"):
        x = x.set_index("date")
        r = x["c"].pct_change(fill_method=None) * 100
        gap = (x["o"] / x["c"].shift() - 1) * 100
        vmed = x["v"].rolling(60, min_periods=40).median().shift()
        amed = r.abs().rolling(60, min_periods=40).median().shift()
        nxt1 = r.shift(-1)
        nxt3 = (x["c"].shift(-3) / x["c"] - 1) * 100
        ev = (x["v"] >= 3 * vmed) & (r.abs() >= 2 * amed) & (x.index >= start) & (r.abs() < 40)
        e = pd.DataFrame({"r": r, "gap": gap, "n1": nxt1, "n3": nxt3})[ev]
        s = np.sign(e["r"])
        usual = r[x.index >= start].abs().median()
        rec = {"usual_move": round(float(usual), 2) if np.isfinite(usual) else None, "n": int(len(e))}
        if len(e):
            rec.update({
                "median_move": round(float(e["r"].abs().median()), 2),
                "big_move_90pct": round(float(e["r"].abs().quantile(0.9)), 2),
                "median_gap": round(float(e["gap"].abs().median()), 2),
                "next_day_continued_pct": round(float((np.sign(e["n1"]) == s)[e["n1"].notna()].mean() * 100), 0)
                if e["n1"].notna().any() else None,
                "next_day_avg": round(float((e["n1"] * s).mean()), 2) if e["n1"].notna().any() else None,
                "next_3d_avg": round(float((e["n3"] * s).mean()), 2) if e["n3"].notna().any() else None,
                "last": e.index[-1].date().isoformat(),
            })
        out[sym] = rec
    meta = {"_about": ("Per F&O stock, last 2 years to %s: usual_move = median absolute daily move %%; on news-like days "
                       "(volume >= 3x the 60-day median and move >= 2x the usual move): n, median_move, big_move_90pct, "
                       "median_gap, next_day_continued_pct (share where the next day went the same way), next_day_avg and "
                       "next_3d_avg (average %% in the direction of the news-day move). Descriptive context only." % end.date()),
            "built": pd.Timestamp.now().date().isoformat(), "to": end.date().isoformat()}
    json.dump({"meta": meta, "stocks": out}, open(out_path, "w"), indent=0, sort_keys=True)
    allev = [v for v in out.values() if v.get("n")]
    print("stocks %d, with news-like days %d, events %d" % (len(out), len(allev), sum(v["n"] for v in allev)))
    nd = [v["next_day_avg"] for v in allev if v.get("next_day_avg") is not None]
    n3 = [v["next_3d_avg"] for v in allev if v.get("next_3d_avg") is not None]
    print("median of stock averages: next day %+.2f%%, next 3 days %+.2f%%" % (np.median(nd), np.median(n3)))


if __name__ == "__main__":
    main(*sys.argv[1:4])

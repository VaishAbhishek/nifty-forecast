# Momentum study: results (28 Nov 2026)

Plan: `STUDY_PLAN.md` (commit e496bc5, made before any outcome was computed). Code: `build_features.py`,
`analyze.py`, `explore_early.py`. Data: `research-data` branch, 24 stocks, Jan 2022 - Nov 2026, 28,679 stock-days.

## Headline

**No feature passed. Under the plan's rules there is no rule to test, so the holdout (2025-26) was not used and
stays clean for the next hypothesis.** In these 24 liquid large caps, nothing visible in price and volume by
09:45 predicts the next three hours well enough to beat costs.

## Base rate (development 2022-2024, 17,230 stock-days)

Follow the direction of the first 30 minutes, enter 09:45, hold 3 hours:

| | Value |
|---|---|
| 3-hour result | +0.005 ATR (2022 +0.002, 2023 +0.004, 2024 +0.008) |
| Trade, 0.5-ATR stop, after costs | -0.048 R (90% CI -0.060 to -0.036) |
| Win rate | 45.5% |
| Reaches +1 ATR before the stop | 2.4% |

Costs are about 0.056 R per trade, so before costs it is about zero: a coin flip.

## The 14 features (top minus bottom bucket, 3-hour result in ATR; pass needs at least 0.10)

| Feature | Difference | 90% CI | Same sign all 3 years | Pass |
|---|---|---|---|---|
| 1 Opening move size | +0.027 | +0.001..+0.058 | yes | no (too small, not monotonic) |
| 2 Gap with direction | -0.002 | -0.032..+0.027 | no | no |
| 3 Relative volume | -0.004 | -0.029..+0.026 | no | no |
| 4 Opening drive | +0.005 | -0.015..+0.025 | no | no |
| 5 VWAP | +0.012 | -0.014..+0.039 | no | no |
| 6 Market agreement | -0.002 | -0.044..+0.045 | no | no |
| 7 Sector agreement | +0.028 | -0.006..+0.063 | yes | no |
| 8 Strength vs Nifty | +0.018 | -0.004..+0.039 | yes | no |
| 9a Yesterday's high/low break | +0.009 | -0.011..+0.030 | no | no |
| 9b 20-day high/low break | -0.008 | -0.037..+0.021 | no | no |
| 10 Yesterday's move | +0.003 | -0.031..+0.035 | no | no |
| 11 20-day trend | -0.034 | -0.060..-0.008 | yes (against the trend is better) | no (too small) |
| 12a VIX level | +0.022 | -0.005..+0.054 | n/a | no |
| 12b VIX change | -0.007 | -0.036..+0.025 | no | no |
| 13 Market opening range | -0.011 | -0.041..+0.020 | no | no |
| 14 Expiry day | -0.023 | -0.040..-0.006 | no | no |

The largest effects are about a quarter of the 0.10 ATR bar. Full bucket tables: `analyze.py dev` output.

## When do 1-ATR moves happen? (development years)

- 20.3% of stock-days have a move of at least 1 ATR within some 3-hour window.
- 67% of those start between 09:15 and 09:29; only 7% start 09:30-09:59. **Most of the move is done by 09:45.**
- 74% of them go the same way as the first 30 minutes, which is why the move looks predictable on a chart
  afterwards, but entering after the first 30 minutes catches mostly the tail.

## Exploratory checks (after the main result, development years only; not tests)

| Entry | 3-hour result | R after costs | Win |
|---|---|---|---|
| 09:16, follow the overnight gap | -0.010 ATR | -0.078 | 43.6% |
| 09:20, follow the first 5 minutes | +0.006 | -0.039 | 46.1% |
| 09:30, follow the first 15 minutes | +0.009 | -0.043 | 45.8% |
| 09:45, follow the first 30 minutes | +0.005 | -0.048 | 45.5% |

- Stock-days that moved at least 1 ATR from 09:15 to 12:44 (6.5%): Nifty moved the same way 77.5% of the time.
  Stock vs Nifty correlation over that window: 0.45. **Large-cap trends are mostly market trends.**

## Checks on the work

- Rows checked by hand against raw minutes (entry, ATR from prior days only, outcome, volume, drive, stop result).
- Base rate recomputed by separate code straight from the raw files for 6 stocks: +0.0112 vs +0.0115 in the table.
- Disclosure: a sanity printout showed the overall, unconditional outcome averages for all years (about zero)
  before the study ran. No conditional result for 2025-26 has been computed.

## What this means

1. For liquid large caps, a direction call made from the opening price action does not beat costs, at any entry
   time from 09:16 to 09:45. This agrees with the live paper results (in-play opening-range trades -1.3 R over 32).
2. The big move is mostly made in the first 15 minutes and mostly follows the market. An edge, if there is one,
   has to come from information before the open (news, results, events), from less efficient stocks (mid-caps),
   or from a longer holding period.

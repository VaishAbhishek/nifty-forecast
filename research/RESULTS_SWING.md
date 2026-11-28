# Swing study: development results (28 Nov 2026)

Plan: `STUDY_PLAN_SWING.md` (committed before the data existed). Code: `swing.py`. Full output: `swing_dev_output.txt`.
Data: daily candles for 2,797 NSE equities and Nifty 50, 2019 to 27 Nov 2026. Development 2020-2024:
122 non-overlapping 10-day periods, 200 stocks each. Universe average +0.66% per 10 days, Nifty +0.45%.

## Headline

**No signal passed all four tests, so under the plan there is no rule and the 2025-26 holdout was not run.**
Two signals came close: 12-1 and 6-1 month momentum. Buying 20-day breakouts was clearly harmful.

| Signal | Top decile vs universe, per 10 days after 0.20% costs | 90% CI | Rank order | Years positive (of 5) | vs Nifty | Pass |
|---|---|---|---|---|---|---|
| S1 12-1 month momentum | **+0.36%** | -0.01..+0.71 | 0.59 | 4 | +0.58% | no: just under 0.40%, CI touches 0, effect only in the top decile |
| S2 6-1 month momentum | **+0.34%** | -0.03..+0.70 | 0.70 | 5 | +0.56% | no: same reasons |
| S3 Near 52-week high | +0.00% | -0.30..+0.32 | 0.60 | 2 | +0.22% | no |
| S4 20-day breakout in uptrend | **-0.69%** | -1.05..-0.34 | n/a | 1 | -0.47% | no: reliably **worse** than the universe |
| S5 Short-term reversal (5-day losers) | -0.33% | -0.64..-0.02 | -0.13 | 1 | -0.12% | no |
| S6 Low volatility | -0.44% | -0.77..-0.10 | -0.49 | 1 | -0.22% | no |

Before costs, by decile (bottom to top), per 10 days:
- S1: +0.00 -0.13 -0.19 -0.14 -0.08 +0.02 -0.04 +0.06 -0.07 **+0.56**
- S2: -0.18 -0.11 -0.05 -0.14 +0.04 +0.03 -0.41 +0.07 +0.21 **+0.54**
- S4 (breakout no / yes): +0.01 / **-0.49**

## Notes

- Momentum's edge is concentrated in the top tenth; deciles 1-9 are noise. That is why the rank-order test fails.
- Momentum top decile when Nifty is above its 200-day average: S1 +0.42%, S2 +0.36%; below: +0.09%, +0.25%.
  The gap is below the plan's 0.40% bar for adding a filter.
- Survivorship: stocks delisted or merged before today are missing; this slightly flatters long signals,
  so the momentum numbers are, if anything, a little optimistic.
- Demergers and similar one-day moves beyond 40% (TMPV, Siemens, Vedanta, Raymond, NMDC, YES Bank 2020)
  remove that stock for 260 days, as the plan specified.
- The holdout (2025-26) has not been looked at.

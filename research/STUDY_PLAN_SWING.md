# Swing momentum study (2-10 day holds): plan, fixed before the data is downloaded

Committed on 28 Nov 2026, before any daily data for this study exists. Follows the intraday study
(`RESULTS.md`), which found no edge in large caps from 09:16-09:45 price action.

## Question

Do stocks with certain measurable traits at today's close outperform over the next 2-10 trading days,
by enough to beat costs, consistently? Only signals with published evidence and a stated reason are tested.

## Data and universe

- Daily candles from Upstox for every NSE equity (instrument type EQ) listed today, from Jan 2019, plus Nifty 50.
- **Universe on each day:** the 200 stocks with the highest median daily traded value (close x volume) over the
  previous 60 days, price at least Rs 50, at least 260 days of history. Chosen from past data only, so stocks
  enter the universe when they became large, not because they are large today.
- **Known bias:** stocks delisted or merged before today (for example HDFC Ltd in 2023) are missing. This
  favours long positions a little. It is reported, and the long side is also judged against Nifty.

## Periods

- **Development:** 2020-01-01 to 2024-12-31 (2019 is used only for look-back).
- **Holdout:** 2025-01-01 to 2026-11-27, run once after the rule is fixed and committed.

## Timing, returns and costs

- Signals use the close of day t. Entry at the open of day t+1. Exit at the close of day t+h, h = 2, 5 and 10.
  **h = 10 is primary**; 2 and 5 are reported, not used to choose.
- Return measured against the equal-weight average of the universe ("excess"), and also raw and against Nifty.
- Costs: 0.20% per round trip (stock futures or delivery with discount brokerage, including slippage).
- Portfolios are formed every 10 trading days (no overlap) for the confidence intervals.

## Signals (each a cross-sectional rank within the day's universe)

| # | Signal | Measure at close t | Reason / evidence |
|---|---|---|---|
| S1 | 12-1 month momentum | return from t-252 to t-21 | the best-documented anomaly, also in India; slow diffusion of information |
| S2 | 6-1 month momentum | return from t-126 to t-21 | same, shorter memory |
| S3 | Nearness to 52-week high | close / highest close of the last 252 days | anchoring: traders sell too early near highs (George and Hwang 2004) |
| S4 | 20-day breakout in an uptrend | close at a 20-day high and above the 200-day average (yes/no) | trend following; stops and breakout orders |
| S5 | Short-term reversal | minus the 5-day return | over a few days, liquidity-driven moves tend to reverse |
| S6 | Low volatility | minus the 60-day standard deviation of daily returns | low-volatility anomaly; included as a control |

Also checked, as a condition rather than a signal: **market regime**, Nifty above its 200-day average at close t
(momentum strategies are known to crash after bear markets).

## How a signal is judged (development period, h = 10)

Deciles each formation day (for S4: yes vs no). A signal **passes** only if all hold:
1. Top decile's excess return after costs is at least **+0.40% per 10 days** (about 10% a year), with a 90%
   bootstrap confidence interval (resampling formation dates) above zero.
2. Decile averages rise in order (rank correlation of decile vs return at least 0.8).
3. Top decile beats the universe in at least 4 of the 5 development years.
4. Top decile also beats Nifty after costs on average.

## Final rule

- Passing signals are combined by averaging their ranks (equal weights). At most 3 signals.
- Hold the top 10 stocks of the combined rank, equal weight, for 10 days; re-form every 10 days.
- The market regime filter is used only if, in development, the passing signals' top decile is clearly worse
  when Nifty is below its 200-day average (difference at least 0.40% per 10 days, CI excluding zero).
- Committed before the holdout runs.

## Holdout test (once)

Report for 2025, 2026 and both: average return per 10 days after costs, against the universe and against Nifty,
90% CI, hit rate, worst 10-day period, and the max drawdown of the strategy.
**It counts as working** only if the excess return after costs is above zero with its confidence interval above
zero and both years are positive. Otherwise it is reported as not working.

## Not in this test

Results-day drift (needs results dates) and news tagging come next, as separate pre-registered tests.

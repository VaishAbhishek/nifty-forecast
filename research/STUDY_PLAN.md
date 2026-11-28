# Momentum study: plan, fixed before any outcome is computed

Committed on 28 Nov 2026 before any return after 09:45 was calculated. Anything decided after
seeing results is labelled as such in the results file. The aim is to find out **when and why
liquid large-cap F&O stocks trend for 2-3 hours after the open**, using few rules, each with a
reason, and to test the final rule once on data that played no part in choosing it.

## Data

- 1-minute candles from Upstox, Jan 2022 to 27 Nov 2026 (`research-data` branch).
- 24 stocks, 4 per group, fixed before the study:
  private banks HDFCBANK ICICIBANK AXISBANK KOTAKBANK; PSU banks and lenders SBIN BANKBARODA BAJFINANCE SHRIRAMFIN;
  IT TCS INFY HCLTECH WIPRO; auto MARUTI M&M BAJAJ-AUTO EICHERMOT; metals and energy TATASTEEL HINDALCO RELIANCE ONGC;
  defence and capital goods LT BEL HAL BHARTIARTL.
- Nifty 50, India VIX and 9 sector indices. Sector used for each stock: private banks -> Nifty Pvt Bank;
  SBIN BANKBARODA -> Nifty PSU Bank; BAJFINANCE SHRIRAMFIN -> Nifty Fin Service; IT -> Nifty IT; auto -> Nifty Auto;
  TATASTEEL HINDALCO -> Nifty Metal; RELIANCE ONGC -> Nifty Energy; BEL HAL -> Nifty India Defence (from Nov 2024 only);
  LT BHARTIARTL -> none.
- Days with fewer than 300 bars (Muhurat sessions, broken days) are dropped. Index bars before 09:15 are ignored.

## Periods

- **Development:** 2022-01-01 to 2024-12-31. All exploring and all choices are made here.
- **Holdout:** 2025-01-01 to 2026-11-27. Not looked at until the final rule is fixed and committed; then run once.
  Caveat: a few ideas (sector agreement, opening drive) were prompted by days in Nov 2026, which sit inside the
  holdout. That is about 20 of ~470 holdout days.

## Decision time, direction and outcomes

- Decision at **09:45**: everything up to the close of the 09:44 bar is known. Entry = open of the 09:45 bar.
- ATR = 14-day average true range from daily bars built from the minute data, using only days before today.
- Main direction **D = sign(entry - today's open)**: follow the first 30 minutes. Each feature is measured as
  "in the direction of D" where it has a direction.
- Outcomes, in ATR units and signed by D:
  - **Y3** = close of the 12:44 bar minus entry (3-hour hold). Primary.
  - **Yeod** = close of the 15:14 bar minus entry.
  - **Trade R**: stop 0.5 ATR against entry, exit at 12:45. R = result / 0.5 ATR; a stop hit is -1R
    (filled at the stop, or at the bar's open if it gaps through). "Win" = R > 0 after costs.
  - **Clean trend**: price reaches +1 ATR in direction D before the 0.5 ATR stop, by 12:45.
- Costs: 0.06% of price per round trip (large-cap futures: charges plus slippage), converted to ATR units per trade.
- Robustness only (not for choosing): stop 0.35 and 0.75 ATR; hold to 15:15.

## Features (all known at 09:45), each with the reason it might matter

| # | Feature | Measure | Reason |
|---|---|---|---|
| 1 | Opening move size | abs(entry - open) / ATR | big early move = new information or a large order |
| 2 | Gap with or against D | D x (open - prev close) / ATR | news overnight; gaps against the first move often fill |
| 3 | Relative volume | 09:15-09:44 volume / median of the same window, prior 20 days | stock "in play": institutions active |
| 4 | Opening drive | where entry sits in the 30-minute range, in direction D (1 = at the extreme) | one-sided order flow |
| 5 | VWAP | D x (entry - VWAP 09:15-09:44) / ATR | buyers or sellers in control on average |
| 6 | Market agreement | D x Nifty 30-minute move / Nifty ATR | market flow carries large caps |
| 7 | Sector agreement | D x sector index 30-minute move / sector ATR | sector rotation, fund flows |
| 8 | Strength against Nifty | D x (stock 30-min return - beta x Nifty 30-min return) / ATR; beta from prior 60 days | stock-specific demand |
| 9 | Level break | entry beyond yesterday's high (D up) or low (D down); also 20-day high/low | stops and breakout orders cluster there |
| 10 | Yesterday's move | D x yesterday's return / ATR | do yesterday's movers continue or reverse? |
| 11 | 20-day trend | D x 20-day return / ATR | trend persistence |
| 12 | VIX | VIX level (prior close) and change from prior close to 09:44 | stress makes trends and reversals larger |
| 13 | Market day type | Nifty 30-minute range / Nifty ATR (no direction) | wide opening range = trend day more likely |
| 14 | Expiry day | Nifty weekly expiry weekday (Thursday; Tuesday from Sep 2025) | expiry pinning can cause chop |

Continuous features are cut into quintiles on the development period; those cut-offs are then frozen.

## How a feature is judged (development period only)

A feature **passes** only if all of these hold for Y3:
1. Best minus worst bucket mean is at least **0.10 ATR**, and its 90% confidence interval (bootstrap that
   resamples whole days, because stocks on the same day move together) excludes zero.
2. The bucket means rise or fall in order (Spearman rank correlation of bucket number vs mean at least 0.8 in
   absolute value). Two-bucket features skip this.
3. The difference has the same sign in each of 2022, 2023 and 2024 separately.
4. The difference has the same sign for long (D up) and short (D down) cases.

## The final rule

- From the passing features, keep at most **5**, preferring different reasons (no two from the same row idea).
- Each kept feature gets a "good side" fixed from development: its best two quintiles, or the aligned side.
- **Score = number of kept features on their good side.** Equal weights, nothing fitted.
- Trade when score >= k. k is the only number chosen on results: the smallest k whose development trades have
  mean R after costs above zero with a confidence interval above zero, and at least 1 trade a day on average
  across the 24 stocks.
- The rule (features, good sides, quintile cut-offs, k) is committed before the holdout is run.

## Holdout test (run once)

Report for the holdout, and separately for 2025 and 2026: number of trades, win rate, average R after costs with a
90% confidence interval, long vs short, by stock group, and the robustness variants.

**The rule counts as working** only if average R after costs is above zero with its confidence interval above
zero, and both 2025 and 2026 are positive. Otherwise the conclusion is that it does not work, and it will be
reported that way.

## Also reported (description, development period)

- How often each stock has a 3-hour move of at least 1 ATR in one direction, and at what time such moves start.
- Base rates of every outcome with no conditions, so each feature is compared against doing nothing clever.

## Next phase, not part of this test

Scheduled events (results days, RBI, Budget, US data, index rebalances) and company news, tagged with
timestamps so only news public before the move counts, with an equal sample of quiet days for comparison.

# F&O momentum data for 2026-12-22

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-21).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25562.5, last day -0.65%, 5 days -1.42%. Regime: **drift** (10-day efficiency 0.36, against 20/50-day averages: mixed).
- India VIX: 13.62.
- Momentum crash risk: **normal** (Nifty -2.2% from its 20-day high, above its 50-day average; VIX 0.89 times its 60-day median).
- Expected index gap: +0.14% (GIFT Nifty 25640.0 against the Nifty futures close 25605.0; GIFT's own change -0.83%). An estimate, not the open.
- Overnight: brent -1.85%, nasdaq +0.65%, spx +0.56%, usdinr +0.07%.
- Flows (units as Upstox reports them): FII cash net -9430 (2026-12-21); DII cash net +7655 (2026-12-21); FII index futures 24% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -1.6% / -2.3%, Financials -0.9% / -1.9%, IT +0.1% / -3.5%, Auto -0.5% / -1.5%, Pharma -1.5% / +2.0%, Metal -1.6% / -1.9%, FMCG -1.1% / -0.5%, Energy -0.7% / -0.9%, Realty -0.1% / -3.3%.

## What past gaps did next (all F&O stocks, about one year, 20965 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5150 | 50% | 64% | +0.03% |
| down 1-2% | 2687 | 52% | 41% | +0.18% |
| down 2-4% | 938 | 43% | 28% | -0.29% |
| down 4+% | 194 | 35% | 13% | -0.65% |
| up 0.5-1% | 7243 | 46% | 70% | -0.04% |
| up 1-2% | 3395 | 50% | 46% | +0.06% |
| up 2-4% | 1031 | 53% | 24% | +0.22% |
| up 4+% | 327 | 40% | 9% | -0.49% |

Futures open interest source: end-of-day snapshot of 2026-12-21.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | UP | 100 | tight base | no | 2690.6 | 2854.0 | 2656.3 | 3249.4 | 2.5 | -5% | -3.0% | 0.74 | 2026-12-29 |
| DIVISLAB | UP | 99 | tight base | yes | 12600.0 | 13067.8 | 12333.0 | 14537.2 | 2.6 | -3% | -2.3% | 0.97 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 985.0 | 1015.9 | 965.0 | 1117.9 | 2.0 | -3% | +0.5% | 0.90 | 2026-12-29 |
| NAVINFLUOR | UP | 98 | tight base | yes | 11736.0 | 12122.4 | 11058.0 | 14251.3 | 3.3 | -3% | +0.1% | 1.06 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4356.1 | 4406.8 | 4145.6 | 4929.2 | 2.2 | -1% | +1.7% | 1.95 | 2026-12-29 |
| MCX | UP | 96 | tight base | no | 4054.2 | 4191.9 | 3915.0 | 4745.8 | 2.1 | -3% | -1.8% | 0.82 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1939.2 | 1982.5 | 1855.4 | 2236.7 | 2.8 | -2% | +2.1% | 0.87 | 2026-12-29 |
| BOSCHLTD | UP | 95 | tight base | no | 56600.0 | 59490.1 | 56035.0 | 66400.3 | 2.5 | -5% | -1.9% | 0.85 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | yes | 383.6 | 388.0 | 362.7 | 438.7 | 2.5 | -1% | +3.7% | 0.89 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | yes | 684.4 | 736.8 | 660.5 | 889.4 | 2.7 | -7% | -0.7% | 1.00 | 2026-12-29 |
| KOTAKBANK | UP | 93 | tight base | yes | 522.0 | 528.6 | 504.5 | 576.7 | 2.2 | -3% | -0.1% | 0.79 | 2026-12-29 |
| COFORGE | UP | 92 | tight base | yes | 2309.0 | 2336.2 | 2203.1 | 2602.4 | 2.1 | -1% | +1.0% | 0.70 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | no | 48.4 | 47.9 | 52.6 | 38.6 | 2.6 | -63% | -1.4% | 2.08 | 2026-12-29 |
| NBCC | DOWN | 2 | tight base | yes | 71.9 | 71.4 | 77.0 | 60.1 | 3.2 | -43% | -3.0% | 1.79 | 2026-12-29 |
| RVNL | DOWN | 4 | tight base | yes | 181.9 | 178.1 | 193.5 | 147.4 | 3.1 | -55% | -1.9% | 1.59 | 2026-12-29 |
| TMPV | DOWN | 6 | tight base | no | 251.2 | 249.4 | 269.9 | 208.3 | 3.1 | -38% | -4.4% | 1.00 | 2026-12-29 |
| TATAPOWER | DOWN | 7 | tight base | yes | 324.4 | 320.7 | 330.8 | 300.6 | 1.9 | -30% | -1.2% | 1.01 | 2026-12-29 |
| NMDC | DOWN | 8 | tight base | yes | 65.8 | 65.4 | 68.1 | 59.9 | 2.6 | -33% | -0.6% | 1.32 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | -0.7% | +1.6% | +9.2% | 76% |
| 2 | Chemicals | 7 | -0.7% | +0.1% | +4.4% | 57% |
| 3 | Information Technology | 13 | +0.4% | -0.7% | +3.0% | 38% |
| 4 | Capital Goods | 27 | +0.2% | +0.2% | +2.4% | 56% |
| 5 | Consumer Services | 9 | -0.3% | +2.2% | +2.4% | 67% |
| 6 | Fast Moving Consumer Goods | 14 | -1.6% | -0.8% | -0.5% | 36% |
| 7 | Realty | 6 | -0.6% | -4.3% | -1.2% | 0% |
| 8 | Automobile and Auto Components | 16 | -0.5% | -1.8% | -1.3% | 31% |
| 9 | Oil Gas & Consumable Fuels | 9 | -0.7% | -1.4% | -1.7% | 11% |
| 10 | Financial Services | 55 | -1.2% | -2.0% | -2.4% | 13% |
| 11 | Consumer Durables | 10 | -1.8% | -1.9% | -2.9% | 20% |
| 12 | Metals & Mining | 10 | -1.8% | -0.6% | -3.1% | 20% |
| 13 | Construction | 3 | -0.8% | -1.9% | -3.8% | 33% |
| 14 | Power | 8 | -1.4% | -1.6% | -4.0% | 12% |
| 15 | Services | 5 | -0.7% | -0.7% | -4.3% | 20% |
| 16 | Telecommunication | 3 | +0.7% | -1.5% | -5.8% | 33% |
| 17 | Construction Materials | 4 | -3.4% | -4.8% | -9.5% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| HAL | Capital Goods (4) | BDL 0.64, ABB 0.59, SOLARINDS 0.57, MAZDOCK 0.49, GODFRYPHLP 0.48 | BDL +2.3%, ABB +0.4%, SOLARINDS -0.4%, MAZDOCK +2.9%, GODFRYPHLP -1.6% |
| AMBUJACEM | Construction Materials (17) | SHREECEM 0.56, ULTRACEMCO 0.53 | SHREECEM -4.1%, ULTRACEMCO -2.7% |
| ADANIENT | Metals & Mining (12) | ADANIPORTS 0.71, ADANIENSOL 0.65, ADANIPOWER 0.55, ADANIGREEN 0.52, DELHIVERY 0.50 | ADANIPORTS -0.5%, ADANIENSOL -3.4%, ADANIPOWER -1.7%, ADANIGREEN -2.5%, DELHIVERY -1.6% |
| WAAREEENER | Capital Goods (4) | PREMIERENE 0.69 | PREMIERENE -5.0% |
| CROMPTON | Consumer Durables (11) | - | - |
| CUB | Financial Services (10) | BANKINDIA 0.52, INDIANB 0.51, KARURVYSYA 0.49, UNIONBANK 0.46 | BANKINDIA -6.5%, INDIANB -5.8%, KARURVYSYA -5.0%, UNIONBANK -5.5% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.46 | COCHINSHIP -0.5% |
| BOSCHLTD | Automobile and Auto Components (8) | MOTHERSON 0.53, LICI 0.51, SYRMA 0.50, TIINDIA 0.47 | MOTHERSON -0.8%, LICI -1.8%, SYRMA -2.7%, TIINDIA -2.1% |
| SUZLON | Capital Goods (4) | INOXWIND 0.70, RVNL 0.66, IRFC 0.61, BHEL 0.59, UPL 0.56 | INOXWIND -1.3%, RVNL -2.0%, IRFC -0.4%, BHEL -0.5%, UPL -0.7% |
| DRREDDY | Healthcare (1) | JSWSTEEL 0.50 | JSWSTEEL -1.9% |
| PREMIERENE | Capital Goods (4) | WAAREEENER 0.69 | WAAREEENER -5.6% |
| MAZDOCK | Capital Goods (4) | BDL 0.75, KEI 0.51, RVNL 0.50, HAL 0.49, COCHINSHIP 0.48 | BDL +2.3%, KEI +1.5%, RVNL -2.0%, HAL +3.6%, COCHINSHIP -0.5% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.50, MANKIND 0.47 | SONACOMS +0.1%, MANKIND -1.3% |
| VOLTAS | Consumer Durables (11) | BLUESTARCO 0.62, AMBER 0.51, PGEL 0.50, HAVELLS 0.49, CHOLAFIN 0.49 | BLUESTARCO -5.1%, AMBER -1.4%, PGEL -4.3%, HAVELLS -2.0%, CHOLAFIN -1.0% |
| DATAPATTNS | Capital Goods (4) | JINDALSTEL 0.55, GODREJPROP 0.54, NMDC 0.53, BHARATFORG 0.53, SOLARINDS 0.51 | JINDALSTEL -0.6%, GODREJPROP -1.6%, NMDC -1.7%, BHARATFORG -1.8%, SOLARINDS -0.4% |
| PATANJALI | Fast Moving Consumer Goods (6) | - | - |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.53 | DIVISLAB -0.4% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.53, MANKIND 0.47, AUROPHARMA 0.47 | LAURUSLABS -1.1%, MANKIND -1.3%, AUROPHARMA +0.5% |
| SONACOMS | Automobile and Auto Components (8) | MOTHERSON 0.52, PGEL 0.51, ACUTAAS 0.50, AUROPHARMA 0.47, GVT&D 0.46 | MOTHERSON -0.8%, PGEL -4.3%, ACUTAAS +2.4%, AUROPHARMA +0.5%, GVT&D +0.2% |
| NAVINFLUOR | Chemicals (2) | FORCEMOT 0.48 | FORCEMOT +2.6% |
| MCX | Financial Services (10) | ANGELONE 0.46, BSE 0.45 | ANGELONE -1.3%, BSE -0.7% |
| AUROPHARMA | Healthcare (1) | SONACOMS 0.47, DIVISLAB 0.47 | SONACOMS +0.1%, DIVISLAB -0.4% |
| NYKAA | Consumer Services (5) | - | - |
| KALYANKJIL | Consumer Durables (11) | HINDZINC 0.48 | HINDZINC -1.9% |
| KOTAKBANK | Financial Services (10) | - | - |
| COFORGE | Information Technology (3) | PERSISTENT 0.71, MPHASIS 0.48 | PERSISTENT -1.5%, MPHASIS +1.0% |
| INOXWIND | Capital Goods (4) | SUZLON 0.70, NBCC 0.68, JIOFIN 0.67, COCHINSHIP 0.66, RVNL 0.66 | SUZLON -4.4%, NBCC -0.6%, JIOFIN -2.7%, COCHINSHIP -0.5%, RVNL -2.0% |
| NBCC | Construction (13) | INOXWIND 0.68, RVNL 0.65, DELHIVERY 0.62, DIXON 0.61, JIOFIN 0.60 | INOXWIND -1.3%, RVNL -2.0%, DELHIVERY -1.6%, DIXON -1.6%, JIOFIN -2.7% |
| RVNL | Construction (13) | IRFC 0.75, SUZLON 0.66, INOXWIND 0.66, NBCC 0.65, HINDZINC 0.65 | IRFC -0.4%, SUZLON -4.4%, INOXWIND -1.3%, NBCC -0.6%, HINDZINC -1.9% |
| TMPV | Automobile and Auto Components (8) | RVNL 0.45 | RVNL -2.0% |
| TATAPOWER | Power (14) | NBCC 0.54, JSWENERGY 0.53, RVNL 0.47, IRFC 0.46 | NBCC -0.6%, JSWENERGY -1.8%, RVNL -2.0%, IRFC -0.4% |
| NMDC | Metals & Mining (12) | JINDALSTEL 0.57, DATAPATTNS 0.53, HINDALCO 0.53, SAIL 0.51, CONCOR 0.48 | JINDALSTEL -0.6%, DATAPATTNS +1.9%, HINDALCO -0.6%, SAIL -2.1%, CONCOR -0.5% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| AMBUJACEM | 324.2 | -4.9% | -1.8 | 2.0x | 0.00 | -11.1% | -18.9% | 3.0% | -1% | +0.2% | 7.0% | -43% | down 20d-down |
| ADANIENT | 2265.8 | -5.0% | -1.7 | 44.9x | 0.69 | -8.1% | -16.4% | 3.0% | +35% short build-up | +0.1% | 1.8% | -30% | down 20d-down |
| WAAREEENER | 2000.0 | -5.6% | -1.6 | 5.0x | 0.07 | -15.8% | -18.7% | 3.8% | +7% short build-up | +0.1% | 2.6% | -44% | down 20d-down |
| CROMPTON | 226.5 | +4.2% | +1.0 | 3.0x | 0.83 | +9.0% | +1.4% | 4.1% | +4% long build-up | +0.1% | 2.6% | -27% | mixed 20d-up |
| CUB | 193.0 | -7.7% | -1.5 | 3.6x | 0.29 | -6.6% | -22.4% | 5.5% | +13% short build-up | +0.1% | 2.8% | -24% | down |
| GLENMARK | 3290.0 | +1.3% | +0.4 | 2.0x | 0.67 | +11.4% | +24.2% | 3.2% | +2% | +0.1% | 2.1% | -1% | up |
| BOSCHLTD | 56600.0 | -4.2% | -1.8 | 1.6x | 0.14 | -1.9% | +14.7% | 2.5% | +9% short build-up | +0.1% | 1.9% | -5% | up |
| SUZLON | 32.0 | -4.4% | -1.6 | 1.9x | 0.01 | -4.9% | -13.5% | 2.9% | +1% | +0.2% | 2.1% | -47% | down 20d-down |
| DRREDDY | 1327.0 | -4.2% | -1.6 | 3.3x | 0.27 | -3.3% | -4.5% | 2.8% | +2% | +0.1% | 1.7% | -9% | mixed 20d-down |
| PREMIERENE | 693.2 | -5.0% | -1.3 | 1.6x | 0.04 | -13.0% | -16.9% | 4.1% | +2% | +0.1% | 2.2% | -39% | down 20d-down |
| MAZDOCK | 1904.0 | +2.9% | +0.9 | 2.1x | 0.60 | +0.1% | +3.4% | 3.0% | -3% | +0.1% | 1.9% | -32% | up |
| ACUTAAS | 4356.1 | +2.4% | +0.8 | 1.8x | 0.84 | +1.7% | +13.6% | 2.8% | +0% | +0.0% | 2.8% | -1% | up |
| VOLTAS | 1176.3 | -2.1% | -0.7 | 2.0x | 0.49 | -4.8% | -4.8% | 2.9% | +11% short build-up | +0.1% | 1.7% | -26% | mixed |
| DATAPATTNS | 5190.7 | +1.9% | +0.4 | 1.3x | 0.47 | +11.4% | +23.1% | 4.3% | +1% | -0.0% | 2.8% | -2% | up 20d-up |
| PATANJALI | 306.0 | -1.7% | -0.3 | 2.6x | 0.70 | -13.6% | -24.3% | 6.6% | +3% short build-up | +0.1% | 2.7% | -47% | down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| CROMPTON | 226.5 | +4.2% | +1.0 | 3.0x | 0.83 | +9.0% | +1.4% | 4.1% | +4% long build-up | +0.1% | 2.6% | -27% | mixed 20d-up |
| MAZDOCK | 1904.0 | +2.9% | +0.9 | 2.1x | 0.60 | +0.1% | +3.4% | 3.0% | -3% | +0.1% | 1.9% | -32% | up |
| ACUTAAS | 4356.1 | +2.4% | +0.8 | 1.8x | 0.84 | +1.7% | +13.6% | 2.8% | +0% | +0.0% | 2.8% | -1% | up |
| CUMMINSIND | 4331.1 | +1.9% | +0.8 | 0.4x | 0.76 | +2.1% | +5.6% | 2.3% | -0% | -0.0% | - | -29% | mixed NR7 |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LUPIN | 2168.7 | -5.1% | -2.1 | 1.3x | 0.09 | +2.5% | +7.7% | 2.5% | +1% | +0.1% | - | -14% | up |
| INDIANB | 874.0 | -5.8% | -2.1 | 1.1x | 0.01 | -4.3% | -8.0% | 2.9% | +1% | +0.1% | - | -13% | mixed 20d-down |
| BOSCHLTD | 56600.0 | -4.2% | -1.8 | 1.6x | 0.14 | -1.9% | +14.7% | 2.5% | +9% short build-up | +0.1% | 1.9% | -5% | up |
| AMBUJACEM | 324.2 | -4.9% | -1.8 | 2.0x | 0.00 | -11.1% | -18.9% | 3.0% | -1% | +0.2% | 7.0% | -43% | down 20d-down |
| ADANIENT | 2265.8 | -5.0% | -1.7 | 44.9x | 0.69 | -8.1% | -16.4% | 3.0% | +35% short build-up | +0.1% | 1.8% | -30% | down 20d-down |
| BLUESTARCO | 1689.6 | -5.1% | -1.7 | 1.0x | 0.18 | -3.1% | -5.7% | 3.1% | -1% | +0.1% | - | -17% | mixed 20d-down |
| CIPLA | 1525.6 | -4.0% | -1.7 | 0.7x | 0.00 | +1.1% | +7.8% | 2.4% | +0% | +0.1% | - | -4% | up |
| SHREECEM | 22445.0 | -4.1% | -1.7 | 1.2x | 0.08 | -6.0% | -11.9% | 2.5% | +4% short build-up | +0.1% | - | -20% | mixed 20d-down |
| PNB | 141.2 | -5.0% | -1.6 | 0.8x | 0.11 | -2.5% | -9.1% | 3.2% | +3% short build-up | +0.1% | - | -10% | mixed 20d-down |
| SUZLON | 32.0 | -4.4% | -1.6 | 1.9x | 0.01 | -4.9% | -13.5% | 2.9% | +1% | +0.2% | 2.1% | -47% | down 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIENT | 2265.8 | -5.0% | -1.7 | 44.9x | 0.69 | -8.1% | -16.4% | 3.0% | +35% short build-up | +0.1% | 1.8% | -30% | down 20d-down |
| WAAREEENER | 2000.0 | -5.6% | -1.6 | 5.0x | 0.07 | -15.8% | -18.7% | 3.8% | +7% short build-up | +0.1% | 2.6% | -44% | down 20d-down |
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| CUB | 193.0 | -7.7% | -1.5 | 3.6x | 0.29 | -6.6% | -22.4% | 5.5% | +13% short build-up | +0.1% | 2.8% | -24% | down |
| DRREDDY | 1327.0 | -4.2% | -1.6 | 3.3x | 0.27 | -3.3% | -4.5% | 2.8% | +2% | +0.1% | 1.7% | -9% | mixed 20d-down |
| CROMPTON | 226.5 | +4.2% | +1.0 | 3.0x | 0.83 | +9.0% | +1.4% | 4.1% | +4% long build-up | +0.1% | 2.6% | -27% | mixed 20d-up |
| PATANJALI | 306.0 | -1.7% | -0.3 | 2.6x | 0.70 | -13.6% | -24.3% | 6.6% | +3% short build-up | +0.1% | 2.7% | -47% | down |
| SOLARINDS | 19910.0 | -0.4% | -0.1 | 2.3x | 0.16 | +0.2% | +6.4% | 2.9% | +4% short build-up | +0.0% | - | -12% | up |
| MAZDOCK | 1904.0 | +2.9% | +0.9 | 2.1x | 0.60 | +0.1% | +3.4% | 3.0% | -3% | +0.1% | 1.9% | -32% | up |
| VOLTAS | 1176.3 | -2.1% | -0.7 | 2.0x | 0.49 | -4.8% | -4.8% | 2.9% | +11% short build-up | +0.1% | 1.7% | -26% | mixed |
| GLENMARK | 3290.0 | +1.3% | +0.4 | 2.0x | 0.67 | +11.4% | +24.2% | 3.2% | +2% | +0.1% | 2.1% | -1% | up |
| AMBUJACEM | 324.2 | -4.9% | -1.8 | 2.0x | 0.00 | -11.1% | -18.9% | 3.0% | -1% | +0.2% | 7.0% | -43% | down 20d-down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| CROMPTON | 226.5 | +4.2% | +1.0 | 3.0x | 0.83 | +9.0% | +1.4% | 4.1% | +4% long build-up | +0.1% | 2.6% | -27% | mixed 20d-up |
| DATAPATTNS | 5190.7 | +1.9% | +0.4 | 1.3x | 0.47 | +11.4% | +23.1% | 4.3% | +1% | -0.0% | 2.8% | -2% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIENT | 2265.8 | -5.0% | -1.7 | 44.9x | 0.69 | -8.1% | -16.4% | 3.0% | +35% short build-up | +0.1% | 1.8% | -30% | down 20d-down |
| WAAREEENER | 2000.0 | -5.6% | -1.6 | 5.0x | 0.07 | -15.8% | -18.7% | 3.8% | +7% short build-up | +0.1% | 2.6% | -44% | down 20d-down |
| DRREDDY | 1327.0 | -4.2% | -1.6 | 3.3x | 0.27 | -3.3% | -4.5% | 2.8% | +2% | +0.1% | 1.7% | -9% | mixed 20d-down |
| AMBUJACEM | 324.2 | -4.9% | -1.8 | 2.0x | 0.00 | -11.1% | -18.9% | 3.0% | -1% | +0.2% | 7.0% | -43% | down 20d-down |
| SUZLON | 32.0 | -4.4% | -1.6 | 1.9x | 0.01 | -4.9% | -13.5% | 2.9% | +1% | +0.2% | 2.1% | -47% | down 20d-down |
| MAHABANK | 87.8 | -6.5% | -1.4 | 1.8x | 0.11 | -15.5% | -11.7% | 5.2% | -5% long unwinding | +0.1% | - | -18% | mixed 20d-down |
| PREMIERENE | 693.2 | -5.0% | -1.3 | 1.6x | 0.04 | -13.0% | -16.9% | 4.1% | +2% | +0.1% | 2.2% | -39% | down 20d-down |
| JIOFIN | 204.5 | -2.7% | -1.4 | 1.5x | 0.00 | -3.8% | -9.1% | 1.9% | +3% short build-up | +0.2% | - | -33% | down 20d-down |
| ASTRAL | 1202.4 | -1.6% | -0.8 | 1.4x | 0.38 | -2.2% | -4.0% | 1.9% | +0% | +0.0% | - | -32% | down 20d-down |
| ASHOKLEY | 144.1 | -1.7% | -0.7 | 1.3x | 0.05 | -4.6% | -11.8% | 2.4% | -1% | +0.2% | - | -33% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MFSL | 1426.0 | +0.8% | +0.2 | 0.5x | 0.63 | +1.0% | -0.6% | 2.9% | +14% long build-up | +0.1% | - | -25% | up |
| 360ONE | 1267.9 | +0.2% | +0.1 | 1.1x | 0.70 | -1.3% | +5.0% | 2.7% | +9% long build-up | +0.1% | - | -2% | up |
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| CROMPTON | 226.5 | +4.2% | +1.0 | 3.0x | 0.83 | +9.0% | +1.4% | 4.1% | +4% long build-up | +0.1% | 2.6% | -27% | mixed 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIENT | 2265.8 | -5.0% | -1.7 | 44.9x | 0.69 | -8.1% | -16.4% | 3.0% | +35% short build-up | +0.1% | 1.8% | -30% | down 20d-down |
| CUB | 193.0 | -7.7% | -1.5 | 3.6x | 0.29 | -6.6% | -22.4% | 5.5% | +13% short build-up | +0.1% | 2.8% | -24% | down |
| VOLTAS | 1176.3 | -2.1% | -0.7 | 2.0x | 0.49 | -4.8% | -4.8% | 2.9% | +11% short build-up | +0.1% | 1.7% | -26% | mixed |
| BANKINDIA | 160.8 | -6.5% | -1.6 | 0.9x | 0.02 | -7.1% | -2.4% | 4.3% | +11% short build-up | +0.1% | - | -13% | mixed |
| BOSCHLTD | 56600.0 | -4.2% | -1.8 | 1.6x | 0.14 | -1.9% | +14.7% | 2.5% | +9% short build-up | +0.1% | 1.9% | -5% | up |
| OIL | 425.5 | -1.4% | -0.7 | 0.5x | 0.32 | -0.1% | -1.5% | 2.1% | +9% short build-up | +0.0% | - | -20% | down |
| AUBANK | 953.9 | -0.5% | -0.2 | 1.8x | 0.91 | -1.6% | -3.1% | 2.5% | +8% short build-up | +0.1% | - | -17% | mixed |
| WAAREEENER | 2000.0 | -5.6% | -1.6 | 5.0x | 0.07 | -15.8% | -18.7% | 3.8% | +7% short build-up | +0.1% | 2.6% | -44% | down 20d-down |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 25970.0 | +2.6% | +0.7 | 1.0x | 0.80 | +1.2% | +28.0% | 3.9% | -0% | +0.1% | - | -2% | up |
| GLENMARK | 3290.0 | +1.3% | +0.4 | 2.0x | 0.67 | +11.4% | +24.2% | 3.2% | +2% | +0.1% | 2.1% | -1% | up |
| DATAPATTNS | 5190.7 | +1.9% | +0.4 | 1.3x | 0.47 | +11.4% | +23.1% | 4.3% | +1% | -0.0% | 2.8% | -2% | up 20d-up |
| POLICYBZR | 1243.5 | +0.6% | +0.2 | 1.0x | 0.42 | +0.6% | +21.6% | 3.7% | +2% | +0.2% | - | -36% | up |
| HAL | 5762.5 | +3.6% | +1.4 | 3.9x | 0.21 | +5.0% | +19.8% | 2.6% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| SWIGGY | 213.0 | -0.0% | -0.0 | 0.7x | 0.59 | +4.3% | +19.5% | 6.1% | +3% | +0.2% | - | -49% | mixed NR7 |
| BIOCON | 434.8 | -0.1% | -0.0 | 1.6x | 0.91 | +5.8% | +19.3% | 2.6% | +3% | +0.1% | - | -3% | up NR7 |
| ENRIN | 3461.7 | +0.9% | +0.3 | 0.5x | 0.34 | +2.1% | +17.6% | 3.0% | -0% | +0.0% | - | -13% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 306.0 | -1.7% | -0.3 | 2.6x | 0.70 | -13.6% | -24.3% | 6.6% | +3% short build-up | +0.1% | 2.7% | -47% | down |
| ADANIGREEN | 1094.7 | -2.5% | -0.9 | 0.5x | 0.21 | -4.4% | -23.7% | 2.9% | -0% | +0.1% | - | -33% | down 20d-down |
| APLAPOLLO | 1639.5 | -0.7% | -0.2 | 0.2x | 0.32 | +2.1% | -22.7% | 2.9% | +1% | +0.1% | - | -29% | mixed |
| CUB | 193.0 | -7.7% | -1.5 | 3.6x | 0.29 | -6.6% | -22.4% | 5.5% | +13% short build-up | +0.1% | 2.8% | -24% | down |
| AMBUJACEM | 324.2 | -4.9% | -1.8 | 2.0x | 0.00 | -11.1% | -18.9% | 3.0% | -1% | +0.2% | 7.0% | -43% | down 20d-down |
| WAAREEENER | 2000.0 | -5.6% | -1.6 | 5.0x | 0.07 | -15.8% | -18.7% | 3.8% | +7% short build-up | +0.1% | 2.6% | -44% | down 20d-down |
| PIIND | 1321.9 | -0.4% | -0.1 | 0.4x | 0.47 | -1.5% | -17.2% | 4.7% | -1% | -0.0% | - | -61% | down |
| PREMIERENE | 693.2 | -5.0% | -1.3 | 1.6x | 0.04 | -13.0% | -16.9% | 4.1% | +2% | +0.1% | 2.2% | -39% | down 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NYKAA | 383.6 | -0.3% | -0.1 | 0.9x | 0.88 | +3.7% | +5.4% | 2.7% | +3% | +0.1% | 1.6% | -1% | up |
| ACUTAAS | 4356.1 | +2.4% | +0.8 | 1.8x | 0.84 | +1.7% | +13.6% | 2.8% | +0% | +0.0% | 2.8% | -1% | up |
| COFORGE | 2309.0 | -0.9% | -0.3 | 0.3x | 0.82 | +1.0% | +10.7% | 2.7% | +0% | +0.1% | 1.7% | -1% | up |
| SUNPHARMA | 2160.0 | -0.5% | -0.2 | 1.2x | 0.31 | +8.5% | +14.6% | 2.1% | +4% short build-up | +0.1% | - | -1% | up |
| GLENMARK | 3290.0 | +1.3% | +0.4 | 2.0x | 0.67 | +11.4% | +24.2% | 3.2% | +2% | +0.1% | 2.1% | -1% | up |
| APOLLOHOSP | 9596.0 | -0.3% | -0.2 | 1.2x | 0.48 | +1.6% | +4.3% | 1.8% | +0% | +0.1% | - | -1% | up |
| MOTILALOFS | 1309.0 | -0.6% | -0.2 | 0.6x | 0.68 | -0.0% | +8.6% | 3.3% | -0% | +0.1% | - | -2% | up NR7 |
| FORCEMOT | 25970.0 | +2.6% | +0.7 | 1.0x | 0.80 | +1.2% | +28.0% | 3.9% | -0% | +0.1% | - | -2% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

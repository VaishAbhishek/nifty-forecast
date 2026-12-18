# F&O momentum data for 2026-12-18

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-17).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25660.2, last day -0.03%, 5 days -0.23%. Regime: **chop** (10-day efficiency 0.01, against 20/50-day averages: mixed).
- India VIX: 14.16.
- Momentum crash risk: **normal** (Nifty -1.9% from its 20-day high, above its 50-day average; VIX 0.93 times its 60-day median).
- Expected index gap: +0.28% (GIFT Nifty 25799.5 against the Nifty futures close 25728.0; GIFT's own change +0.45%). An estimate, not the open.
- Overnight: brent +3.20%, nasdaq +3.89%, spx +2.94%, usdinr +0.21%.
- Flows (units as Upstox reports them): FII cash net +1473 (2026-12-17); DII cash net +1350 (2026-12-17); FII index futures 24% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank +0.5% / -0.5%, Financials -0.1% / +0.1%, IT -2.1% / -6.5%, Auto -0.4% / +0.7%, Pharma +1.4% / +3.2%, Metal -0.5% / -1.3%, FMCG +0.3% / -0.3%, Energy +0.8% / -0.8%, Realty -0.3% / +1.2%.

## What past gaps did next (all F&O stocks, about one year, 20902 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5175 | 50% | 64% | +0.02% |
| down 1-2% | 2678 | 52% | 41% | +0.17% |
| down 2-4% | 933 | 43% | 28% | -0.29% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7183 | 46% | 70% | -0.04% |
| up 1-2% | 3385 | 50% | 46% | +0.06% |
| up 2-4% | 1029 | 53% | 24% | +0.22% |
| up 4+% | 326 | 40% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-17.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | yes | 12734.0 | 13072.0 | 12333.0 | 14550.1 | 2.2 | -2% | +0.0% | 0.97 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | no | 1005.0 | 1016.1 | 950.1 | 1148.2 | 2.4 | -1% | +3.2% | 0.96 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4208.0 | 4393.5 | 4130.7 | 4919.1 | 2.3 | -4% | -1.6% | 1.55 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | yes | 1916.1 | 1961.1 | 1855.4 | 2172.4 | 2.3 | -2% | +2.7% | 0.88 | 2026-12-29 |
| MCX | UP | 95 | tight base | no | 4053.0 | 4192.2 | 3915.0 | 4746.5 | 2.1 | -3% | -1.1% | 0.79 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | yes | 379.1 | 385.6 | 354.5 | 447.8 | 3.0 | -1% | +2.4% | 0.86 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | yes | 707.0 | 728.4 | 660.5 | 864.1 | 2.5 | -3% | -0.5% | 1.01 | 2026-12-29 |
| KOTAKBANK | UP | 93 | tight base | yes | 518.9 | 538.2 | 504.5 | 605.7 | 2.8 | -3% | +1.8% | 0.73 | 2026-12-29 |
| MARICO | UP | 92 | tight base | yes | 957.4 | 962.7 | 923.2 | 1041.7 | 2.2 | -0% | +2.0% | 0.82 | 2026-12-29 |
| TORNTPHARM | UP | 92 | tight base | no | 5176.5 | 5268.8 | 4905.0 | 5996.4 | 3.2 | -2% | +4.3% | 0.85 | 2026-12-29 |
| MOTILALOFS | UP | 91 | tight base | no | 1286.7 | 1334.5 | 1200.7 | 1602.0 | 3.0 | -3% | +0.3% | 1.24 | 2026-12-29 |
| APOLLOHOSP | UP | 90 | tight base | yes | 9575.5 | 9685.7 | 9224.5 | 10608.1 | 2.8 | -1% | +3.2% | 0.99 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | no | 49.4 | 48.4 | 53.0 | 39.3 | 2.7 | -62% | -2.5% | 2.15 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 33.9 | 33.4 | 35.7 | 28.7 | 2.8 | -44% | -1.4% | 1.63 | 2026-12-29 |
| NBCC | DOWN | 1 | tight base | no | 72.8 | 71.5 | 77.0 | 60.5 | 3.1 | -42% | -1.6% | 1.49 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | yes | 185.2 | 178.2 | 193.5 | 147.5 | 3.2 | -54% | -1.6% | 1.46 | 2026-12-29 |
| TMPV | DOWN | 5 | tight base | no | 254.0 | 252.0 | 269.9 | 216.1 | 2.5 | -38% | -1.6% | 0.93 | 2026-12-29 |
| TATAPOWER | DOWN | 6 | tight base | yes | 327.0 | 320.7 | 330.8 | 300.4 | 1.8 | -30% | +0.4% | 1.07 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +1.1% | +2.8% | +9.2% | 88% |
| 2 | Chemicals | 7 | +1.5% | -0.8% | +5.3% | 43% |
| 3 | Automobile and Auto Components | 16 | -0.3% | +1.1% | +3.7% | 69% |
| 4 | Information Technology | 13 | -1.4% | -3.9% | +1.8% | 8% |
| 5 | Realty | 6 | -0.7% | +2.0% | +1.3% | 67% |
| 6 | Consumer Durables | 10 | -0.1% | -0.5% | +1.0% | 40% |
| 7 | Capital Goods | 27 | +0.4% | +0.3% | +0.6% | 52% |
| 8 | Consumer Services | 9 | +0.8% | -0.5% | +0.3% | 44% |
| 9 | Fast Moving Consumer Goods | 14 | -0.7% | -0.6% | -0.1% | 43% |
| 10 | Financial Services | 55 | +0.1% | -0.9% | -1.8% | 38% |
| 11 | Oil Gas & Consumable Fuels | 9 | +0.3% | -2.4% | -3.3% | 22% |
| 12 | Construction | 3 | +0.2% | -1.6% | -3.7% | 33% |
| 13 | Power | 8 | +0.0% | +0.7% | -5.0% | 62% |
| 14 | Services | 5 | -0.3% | +0.4% | -5.4% | 60% |
| 15 | Metals & Mining | 10 | -0.1% | -1.5% | -5.6% | 10% |
| 16 | Telecommunication | 3 | -0.3% | +0.5% | -6.1% | 67% |
| 17 | Construction Materials | 4 | -0.6% | -2.1% | -6.2% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| GLENMARK | Healthcare (1) | COCHINSHIP 0.46 | COCHINSHIP +0.1% |
| PATANJALI | Fast Moving Consumer Goods (9) | - | - |
| ANANDRATHI | Financial Services (10) | - | - |
| ZYDUSLIFE | Healthcare (1) | - | - |
| ATHERENERG | Automobile and Auto Components (3) | POLYCAB 0.54, ENRIN 0.47, GVT&D 0.45, ABB 0.45 | POLYCAB +0.3%, ENRIN +1.1%, GVT&D +2.2%, ABB +1.2% |
| VMM | Consumer Services (8) | MCX 0.45 | MCX +2.5% |
| BIOCON | Healthcare (1) | CHOLAFIN 0.47 | CHOLAFIN -0.2% |
| SUPREMEIND | Capital Goods (7) | ASTRAL 0.71, TIINDIA 0.51, GODFRYPHLP 0.50, HAL 0.49, SOLARINDS 0.49 | ASTRAL +0.8%, TIINDIA +0.7%, GODFRYPHLP +1.0%, HAL -1.1%, SOLARINDS -0.4% |
| INOXWIND | Capital Goods (7) | SUZLON 0.72, JIOFIN 0.67, COCHINSHIP 0.67, RVNL 0.65, NBCC 0.63 | SUZLON +0.5%, JIOFIN +0.3%, COCHINSHIP +0.1%, RVNL +2.1%, NBCC +0.2% |
| APLAPOLLO | Capital Goods (7) | TATASTEEL 0.58 | TATASTEEL -0.1% |
| APARINDS | Capital Goods (7) | ASTRAL 0.57, CGPOWER 0.52, ENRIN 0.48, GVT&D 0.46 | ASTRAL +0.8%, CGPOWER +2.8%, ENRIN +1.1%, GVT&D +2.2% |
| VBL | Fast Moving Consumer Goods (9) | RADICO 0.60 | RADICO +0.6% |
| LUPIN | Healthcare (1) | - | - |
| ICICILIFE | Financial Services (10) | HDFCLIFE 0.60 | HDFCLIFE -1.4% |
| NAVINFLUOR | Chemicals (2) | FORCEMOT 0.54 | FORCEMOT -1.8% |
| CROMPTON | Consumer Durables (6) | HAVELLS 0.48 | HAVELLS -0.4% |
| ADANIGREEN | Power (13) | ADANIENSOL 0.70, ADANIPOWER 0.55, ADANIENT 0.52, MANAPPURAM 0.49, NBCC 0.48 | ADANIENSOL -1.1%, ADANIPOWER -0.0%, ADANIENT -0.9%, MANAPPURAM -1.8%, NBCC +0.2% |
| SIEMENS | Capital Goods (7) | ABB 0.79, BHEL 0.65, CGPOWER 0.63, ENRIN 0.63, CUMMINSIND 0.57 | ABB +1.2%, BHEL +1.9%, CGPOWER +2.8%, ENRIN +1.1%, CUMMINSIND -0.6% |
| CUB | Financial Services (10) | KARURVYSYA 0.46 | KARURVYSYA +1.4% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.53, AUROPHARMA 0.48, MANKIND 0.45 | LAURUSLABS +3.1%, AUROPHARMA +1.8%, MANKIND +0.2% |
| SONACOMS | Automobile and Auto Components (3) | MOTHERSON 0.51, PGEL 0.51, NMDC 0.49, AUROPHARMA 0.48, BOSCHLTD 0.46 | MOTHERSON +0.4%, PGEL +0.1%, NMDC -0.1%, AUROPHARMA +1.8%, BOSCHLTD -0.3% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.45 | SONACOMS +2.5% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, SONACOMS 0.48, LAURUSLABS 0.46 | DIVISLAB +1.1%, SONACOMS +2.5%, LAURUSLABS +3.1% |
| MCX | Financial Services (10) | BSE 0.48, VMM 0.45, ANGELONE 0.45 | BSE -2.1%, VMM +6.1%, ANGELONE +1.3% |
| NYKAA | Consumer Services (8) | POLYCAB 0.46 | POLYCAB +0.3% |
| KALYANKJIL | Consumer Durables (6) | KEI 0.48, MUTHOOTFIN 0.47, HINDZINC 0.46 | KEI -0.5%, MUTHOOTFIN -1.4%, HINDZINC +1.0% |
| KOTAKBANK | Financial Services (10) | - | - |
| MARICO | Fast Moving Consumer Goods (9) | BRITANNIA 0.52 | BRITANNIA -1.1% |
| TORNTPHARM | Healthcare (1) | - | - |
| MOTILALOFS | Financial Services (10) | CAMS 0.62, 360ONE 0.61, NAM-INDIA 0.61, ANGELONE 0.51, DELHIVERY 0.47 | CAMS +0.8%, 360ONE +1.6%, NAM-INDIA -1.5%, ANGELONE +1.3%, DELHIVERY +0.7% |
| APOLLOHOSP | Healthcare (1) | MAXHEALTH 0.60, FORTIS 0.45 | MAXHEALTH +1.9%, FORTIS +0.7% |
| SUZLON | Capital Goods (7) | INOXWIND 0.72, RVNL 0.66, IRFC 0.62, BHEL 0.59, UPL 0.57 | INOXWIND +0.1%, RVNL +2.1%, IRFC +0.6%, BHEL +1.9%, UPL -0.1% |
| NBCC | Construction (12) | RVNL 0.64, DELHIVERY 0.63, INOXWIND 0.63, DIXON 0.62, GVT&D 0.61 | RVNL +2.1%, DELHIVERY +0.7%, INOXWIND +0.1%, DIXON +1.4%, GVT&D +2.2% |
| RVNL | Construction (12) | IRFC 0.75, SUZLON 0.66, INOXWIND 0.65, HINDZINC 0.65, NBCC 0.64 | IRFC +0.6%, SUZLON +0.5%, INOXWIND +0.1%, HINDZINC +1.0%, NBCC +0.2% |
| TMPV | Automobile and Auto Components (3) | - | - |
| TATAPOWER | Power (13) | JSWENERGY 0.55, NBCC 0.54, RVNL 0.49, SUPREMEIND 0.48, IRFC 0.46 | JSWENERGY +0.4%, NBCC +0.2%, RVNL +2.1%, SUPREMEIND -1.3%, IRFC +0.6% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| ANANDRATHI | 2505.0 | +4.0% | +2.6 | 2.5x | 0.92 | +2.8% | +5.5% | 1.5% | -4% short covering | +0.1% | 1.4% | -0% | up 20d-up |
| ZYDUSLIFE | 1333.5 | +6.4% | +2.3 | 4.6x | 0.80 | +6.8% | +10.9% | 2.6% | +1% | +0.1% | 1.9% | -2% | up 20d-up |
| ATHERENERG | 2175.0 | +6.1% | +1.8 | 2.4x | 1.00 | +6.9% | +14.4% | 3.3% | -1% | +0.1% | 2.9% | +0% | up 20d-up |
| VMM | 83.3 | +6.1% | +1.4 | 7.8x | 0.81 | -1.1% | -7.7% | 4.2% | +8% long build-up | +0.3% | 2.5% | -40% | down |
| BIOCON | 430.0 | +1.8% | +0.7 | 1.4x | 0.80 | +7.2% | +18.8% | 2.7% | +5% long build-up | +0.2% | 1.6% | -4% | up 20d-up |
| SUPREMEIND | 2940.8 | -1.3% | -0.5 | 4.8x | 0.54 | -3.9% | -6.7% | 2.7% | +5% short build-up | +0.2% | 1.9% | -28% | down 20d-down |
| INOXWIND | 49.4 | +0.1% | +0.0 | 2.7x | 0.35 | -2.5% | -14.1% | 3.4% | +6% long build-up | +0.3% | 3.2% | -62% | down |
| APLAPOLLO | 1670.0 | +5.0% | +1.5 | 1.6x | 0.95 | +3.5% | -22.7% | 3.2% | +1% | +0.2% | 1.8% | -28% | mixed |
| APARINDS | 15492.0 | +5.6% | +1.3 | 3.1x | 0.80 | +1.4% | +10.7% | 4.1% | +5% long build-up | -0.1% | 2.5% | -20% | mixed |
| VBL | 433.0 | +3.9% | +1.3 | 3.0x | 0.74 | +2.7% | +2.0% | 3.0% | -0% | +0.3% | 1.8% | -22% | up |
| LUPIN | 2202.1 | +2.4% | +1.0 | 1.9x | 0.93 | +5.0% | +11.7% | 2.3% | +10% long build-up | +0.1% | 1.4% | -13% | up 20d-up |
| ICICILIFE | 455.2 | -2.6% | -0.9 | 1.5x | 0.45 | +0.1% | +2.4% | 3.0% | +5% short build-up | +0.2% | 1.7% | -36% | mixed |
| NAVINFLUOR | 11959.0 | +2.3% | +0.8 | 0.7x | 1.00 | +4.5% | +16.4% | 2.7% | +1% | -0.0% | 2.2% | +0% | up 20d-up |
| CROMPTON | 210.0 | +2.6% | +0.7 | 3.1x | 0.84 | +8.7% | +1.3% | 4.0% | +5% long build-up | +0.3% | 2.2% | -32% | up |
| ADANIGREEN | 1112.8 | -1.6% | -0.5 | 0.5x | 0.11 | -6.1% | -20.8% | 3.3% | +2% | +0.2% | 2.4% | -32% | down 20d-down |
| SIEMENS | 3807.0 | +1.1% | +0.4 | 13.2x | 0.07 | +3.7% | +8.2% | 2.6% | +8% long build-up | +0.1% | 1.9% | -8% | up |
| CUB | 194.3 | -0.5% | -0.1 | 0.6x | 0.09 | -7.5% | -16.3% | 4.8% | +3% | +0.2% | 2.6% | -24% | down 20d-down NR7 |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANANDRATHI | 2505.0 | +4.0% | +2.6 | 2.5x | 0.92 | +2.8% | +5.5% | 1.5% | -4% short covering | +0.1% | 1.4% | -0% | up 20d-up |
| ZYDUSLIFE | 1333.5 | +6.4% | +2.3 | 4.6x | 0.80 | +6.8% | +10.9% | 2.6% | +1% | +0.1% | 1.9% | -2% | up 20d-up |
| ATHERENERG | 2175.0 | +6.1% | +1.8 | 2.4x | 1.00 | +6.9% | +14.4% | 3.3% | -1% | +0.1% | 2.9% | +0% | up 20d-up |
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| APLAPOLLO | 1670.0 | +5.0% | +1.5 | 1.6x | 0.95 | +3.5% | -22.7% | 3.2% | +1% | +0.2% | 1.8% | -28% | mixed |
| VMM | 83.3 | +6.1% | +1.4 | 7.8x | 0.81 | -1.1% | -7.7% | 4.2% | +8% long build-up | +0.3% | 2.5% | -40% | down |
| SYRMA | 1680.0 | +5.3% | +1.3 | 1.3x | 0.95 | +2.7% | +13.9% | 3.8% | -8% short covering | +0.1% | - | -8% | up |
| APARINDS | 15492.0 | +5.6% | +1.3 | 3.1x | 0.80 | +1.4% | +10.7% | 4.1% | +5% long build-up | -0.1% | 2.5% | -20% | mixed |
| VBL | 433.0 | +3.9% | +1.3 | 3.0x | 0.74 | +2.7% | +2.0% | 3.0% | -0% | +0.3% | 1.8% | -22% | up |
| CGPOWER | 814.0 | +2.8% | +1.1 | 2.4x | 0.42 | +1.3% | +2.9% | 2.5% | -0% | -0.0% | - | -17% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LTM | 4195.0 | -3.0% | -0.9 | 1.7x | 0.00 | -6.4% | +2.9% | 3.3% | +1% | +0.2% | - | -35% | mixed |
| INFY | 1095.2 | -2.9% | -0.9 | 0.8x | 0.07 | -10.8% | -1.2% | 3.2% | +2% | +0.2% | - | -37% | mixed |
| AMBER | 6528.0 | -2.6% | -0.9 | 1.2x | 0.51 | -3.7% | +4.7% | 3.0% | +1% | +0.2% | - | -27% | mixed |
| ICICILIFE | 455.2 | -2.6% | -0.9 | 1.5x | 0.45 | +0.1% | +2.4% | 3.0% | +5% short build-up | +0.2% | 1.7% | -36% | mixed |
| TCS | 2495.0 | -2.6% | -0.9 | 1.0x | 0.17 | -6.6% | +4.8% | 3.1% | +4% short build-up | +0.2% | - | -26% | mixed |
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| DABUR | 394.4 | -1.9% | -0.8 | 0.3x | 0.26 | -0.8% | +4.0% | 2.3% | +2% | +0.2% | - | -26% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SIEMENS | 3807.0 | +1.1% | +0.4 | 13.2x | 0.07 | +3.7% | +8.2% | 2.6% | +8% long build-up | +0.1% | 1.9% | -8% | up |
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| VMM | 83.3 | +6.1% | +1.4 | 7.8x | 0.81 | -1.1% | -7.7% | 4.2% | +8% long build-up | +0.3% | 2.5% | -40% | down |
| SUPREMEIND | 2940.8 | -1.3% | -0.5 | 4.8x | 0.54 | -3.9% | -6.7% | 2.7% | +5% short build-up | +0.2% | 1.9% | -28% | down 20d-down |
| ZYDUSLIFE | 1333.5 | +6.4% | +2.3 | 4.6x | 0.80 | +6.8% | +10.9% | 2.6% | +1% | +0.1% | 1.9% | -2% | up 20d-up |
| APARINDS | 15492.0 | +5.6% | +1.3 | 3.1x | 0.80 | +1.4% | +10.7% | 4.1% | +5% long build-up | -0.1% | 2.5% | -20% | mixed |
| CROMPTON | 210.0 | +2.6% | +0.7 | 3.1x | 0.84 | +8.7% | +1.3% | 4.0% | +5% long build-up | +0.3% | 2.2% | -32% | up |
| VBL | 433.0 | +3.9% | +1.3 | 3.0x | 0.74 | +2.7% | +2.0% | 3.0% | -0% | +0.3% | 1.8% | -22% | up |
| INOXWIND | 49.4 | +0.1% | +0.0 | 2.7x | 0.35 | -2.5% | -14.1% | 3.4% | +6% long build-up | +0.3% | 3.2% | -62% | down |
| ABB | 7540.0 | +1.2% | +0.5 | 2.7x | 0.26 | +1.6% | +10.1% | 2.5% | +4% long build-up | +0.1% | - | -5% | up |
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| ANANDRATHI | 2505.0 | +4.0% | +2.6 | 2.5x | 0.92 | +2.8% | +5.5% | 1.5% | -4% short covering | +0.1% | 1.4% | -0% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZYDUSLIFE | 1333.5 | +6.4% | +2.3 | 4.6x | 0.80 | +6.8% | +10.9% | 2.6% | +1% | +0.1% | 1.9% | -2% | up 20d-up |
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| ANANDRATHI | 2505.0 | +4.0% | +2.6 | 2.5x | 0.92 | +2.8% | +5.5% | 1.5% | -4% short covering | +0.1% | 1.4% | -0% | up 20d-up |
| ATHERENERG | 2175.0 | +6.1% | +1.8 | 2.4x | 1.00 | +6.9% | +14.4% | 3.3% | -1% | +0.1% | 2.9% | +0% | up 20d-up |
| LUPIN | 2202.1 | +2.4% | +1.0 | 1.9x | 0.93 | +5.0% | +11.7% | 2.3% | +10% long build-up | +0.1% | 1.4% | -13% | up 20d-up |
| BHEL | 455.7 | +1.9% | +0.7 | 1.4x | 0.80 | +6.2% | +8.1% | 2.7% | +0% | +0.1% | - | -2% | up 20d-up NR7 |
| BIOCON | 430.0 | +1.8% | +0.7 | 1.4x | 0.80 | +7.2% | +18.8% | 2.7% | +5% long build-up | +0.2% | 1.6% | -4% | up 20d-up |
| NAVINFLUOR | 11959.0 | +2.3% | +0.8 | 0.7x | 1.00 | +4.5% | +16.4% | 2.7% | +1% | -0.0% | 2.2% | +0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| SUPREMEIND | 2940.8 | -1.3% | -0.5 | 4.8x | 0.54 | -3.9% | -6.7% | 2.7% | +5% short build-up | +0.2% | 1.9% | -28% | down 20d-down |
| RECLTD | 280.9 | -0.4% | -0.2 | 1.1x | 0.68 | -3.4% | -3.4% | 2.1% | -0% | +0.3% | - | -28% | down 20d-down |
| SHRIRAMFIN | 871.6 | -1.8% | -0.7 | 0.9x | 0.26 | -3.2% | -10.1% | 2.7% | +4% short build-up | +0.3% | - | -24% | mixed 20d-down NR7 |
| PFC | 311.3 | -0.6% | -0.3 | 0.9x | 0.55 | -2.4% | -3.8% | 2.1% | +0% | +0.2% | - | -36% | down 20d-down |
| AMBUJACEM | 344.9 | -1.8% | -0.7 | 0.9x | 0.19 | -5.2% | -10.4% | 2.6% | -0% | +0.3% | - | -40% | mixed 20d-down |
| WAAREEENER | 2310.2 | -0.4% | -0.1 | 0.8x | 0.22 | -3.1% | -3.4% | 2.5% | +2% | +0.3% | - | -35% | down 20d-down |
| ADANIENT | 2401.7 | -0.9% | -0.4 | 0.8x | 0.33 | -4.4% | -10.5% | 2.5% | +0% | +0.3% | - | -26% | down 20d-down NR7 |
| CUB | 194.3 | -0.5% | -0.1 | 0.6x | 0.09 | -7.5% | -16.3% | 4.8% | +3% | +0.2% | 2.6% | -24% | down 20d-down NR7 |
| ADANIGREEN | 1112.8 | -1.6% | -0.5 | 0.5x | 0.11 | -6.1% | -20.8% | 3.3% | +2% | +0.2% | 2.4% | -32% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LUPIN | 2202.1 | +2.4% | +1.0 | 1.9x | 0.93 | +5.0% | +11.7% | 2.3% | +10% long build-up | +0.1% | 1.4% | -13% | up 20d-up |
| SIEMENS | 3807.0 | +1.1% | +0.4 | 13.2x | 0.07 | +3.7% | +8.2% | 2.6% | +8% long build-up | +0.1% | 1.9% | -8% | up |
| VMM | 83.3 | +6.1% | +1.4 | 7.8x | 0.81 | -1.1% | -7.7% | 4.2% | +8% long build-up | +0.3% | 2.5% | -40% | down |
| INOXWIND | 49.4 | +0.1% | +0.0 | 2.7x | 0.35 | -2.5% | -14.1% | 3.4% | +6% long build-up | +0.3% | 3.2% | -62% | down |
| RADICO | 4422.4 | +0.6% | +0.2 | 1.0x | 0.72 | -5.5% | -5.2% | 3.1% | +6% long build-up | +0.3% | - | -8% | mixed |
| BIOCON | 430.0 | +1.8% | +0.7 | 1.4x | 0.80 | +7.2% | +18.8% | 2.7% | +5% long build-up | +0.2% | 1.6% | -4% | up 20d-up |
| ACUTAAS | 4208.0 | +0.1% | +0.0 | 0.5x | 0.52 | -1.6% | +5.4% | 2.7% | +5% long build-up | +0.1% | 2.7% | -4% | up NR7 |
| CROMPTON | 210.0 | +2.6% | +0.7 | 3.1x | 0.84 | +8.7% | +1.3% | 4.0% | +5% long build-up | +0.3% | 2.2% | -32% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 209.0 | -4.7% | -0.7 | 1.7x | 0.28 | +8.4% | +15.8% | 6.6% | +15% short build-up | +0.3% | - | -50% | mixed |
| NAM-INDIA | 1008.4 | -1.5% | -0.5 | 1.6x | 0.08 | +0.6% | -4.2% | 3.4% | +9% short build-up | +0.3% | - | -21% | down |
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| INDHOTEL | 892.3 | -1.6% | -0.7 | 1.7x | 0.27 | -1.3% | +2.0% | 2.4% | +6% short build-up | +0.2% | - | -4% | mixed |
| ICICILIFE | 455.2 | -2.6% | -0.9 | 1.5x | 0.45 | +0.1% | +2.4% | 3.0% | +5% short build-up | +0.2% | 1.7% | -36% | mixed |
| SUPREMEIND | 2940.8 | -1.3% | -0.5 | 4.8x | 0.54 | -3.9% | -6.7% | 2.7% | +5% short build-up | +0.2% | 1.9% | -28% | down 20d-down |
| TECHM | 931.5 | -1.4% | -0.4 | 0.8x | 0.40 | -1.7% | +6.5% | 3.4% | +5% short build-up | +0.2% | - | -5% | up |
| GODREJPROP | 1860.0 | -2.7% | -0.8 | 1.1x | 0.14 | +2.0% | -0.9% | 3.5% | +4% short build-up | +0.3% | - | -15% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 25190.0 | -1.8% | -0.4 | 1.2x | 0.23 | +4.0% | +25.4% | 4.2% | -1% | +0.2% | - | -5% | up |
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| DATAPATTNS | 5068.0 | +0.4% | +0.1 | 1.9x | 0.47 | +10.5% | +23.3% | 4.3% | +4% long build-up | -0.0% | - | -2% | up |
| BIOCON | 430.0 | +1.8% | +0.7 | 1.4x | 0.80 | +7.2% | +18.8% | 2.7% | +5% long build-up | +0.2% | 1.6% | -4% | up 20d-up |
| LAURUSLABS | 2745.0 | +3.1% | +0.9 | 0.9x | 0.96 | +0.2% | +18.2% | 3.3% | +0% | +0.1% | - | -4% | up |
| BOSCHLTD | 57950.0 | -0.3% | -0.1 | 0.9x | 0.75 | +2.0% | +17.9% | 2.5% | +4% short build-up | +0.2% | - | -2% | up |
| ANGELONE | 398.6 | +1.3% | +0.3 | 0.5x | 0.78 | +3.1% | +17.8% | 3.6% | +1% | +0.3% | - | -3% | up |
| POLICYBZR | 1206.0 | -2.1% | -0.6 | 1.1x | 0.13 | -1.7% | +16.5% | 3.8% | +2% | +0.3% | - | -38% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1670.0 | +5.0% | +1.5 | 1.6x | 0.95 | +3.5% | -22.7% | 3.2% | +1% | +0.2% | 1.8% | -28% | mixed |
| PATANJALI | 313.0 | -5.2% | -0.8 | 8.4x | 0.34 | -20.7% | -21.9% | 6.6% | +9% short build-up | +0.2% | 3.2% | -46% | mixed 20d-down |
| ADANIGREEN | 1112.8 | -1.6% | -0.5 | 0.5x | 0.11 | -6.1% | -20.8% | 3.3% | +2% | +0.2% | 2.4% | -32% | down 20d-down |
| PIIND | 1335.0 | +1.8% | +0.3 | 0.6x | 0.62 | -16.1% | -17.8% | 4.9% | -1% | -0.1% | - | -61% | down |
| CUB | 194.3 | -0.5% | -0.1 | 0.6x | 0.09 | -7.5% | -16.3% | 4.8% | +3% | +0.2% | 2.6% | -24% | down 20d-down NR7 |
| KARURVYSYA | 327.1 | +1.4% | +0.3 | 0.5x | 0.84 | -2.7% | -15.5% | 4.6% | +2% | +0.1% | - | -18% | down NR7 |
| UJJIVANSFB | 52.1 | +1.8% | +0.5 | 0.7x | 0.89 | -0.2% | -15.0% | 4.0% | +4% long build-up | +0.2% | - | -30% | down |
| INOXWIND | 49.4 | +0.1% | +0.0 | 2.7x | 0.35 | -2.5% | -14.1% | 3.4% | +6% long build-up | +0.3% | 3.2% | -62% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | 2175.0 | +6.1% | +1.8 | 2.4x | 1.00 | +6.9% | +14.4% | 3.3% | -1% | +0.1% | 2.9% | +0% | up 20d-up |
| NAVINFLUOR | 11959.0 | +2.3% | +0.8 | 0.7x | 1.00 | +4.5% | +16.4% | 2.7% | +1% | -0.0% | 2.2% | +0% | up 20d-up |
| ANANDRATHI | 2505.0 | +4.0% | +2.6 | 2.5x | 0.92 | +2.8% | +5.5% | 1.5% | -4% short covering | +0.1% | 1.4% | -0% | up 20d-up |
| MARICO | 957.4 | +0.8% | +0.4 | 0.4x | 0.82 | +2.0% | +5.7% | 1.9% | -0% | +0.2% | 1.1% | -0% | up |
| ETERNAL | 412.4 | +1.3% | +0.5 | 0.9x | 0.91 | +1.4% | +12.7% | 2.5% | +1% | +0.3% | - | -0% | up |
| GLENMARK | 3291.0 | +5.3% | +1.5 | 2.6x | 0.91 | +10.1% | +24.4% | 3.3% | +3% long build-up | +0.1% | 2.2% | -1% | up 20d-up |
| SONACOMS | 1005.0 | +2.5% | +0.9 | 0.7x | 1.00 | +3.2% | +13.1% | 2.7% | -0% | +0.1% | 1.6% | -1% | up |
| SUNPHARMA | 2075.0 | -0.5% | -0.2 | 1.3x | 0.18 | +8.2% | +10.9% | 2.2% | +1% | +0.2% | - | -1% | up NR7 |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

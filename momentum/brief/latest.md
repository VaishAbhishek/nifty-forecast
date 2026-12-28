# F&O momentum data for 2026-12-28

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-24).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25280.4, last day -0.96%, 5 days -1.48%. Regime: **drift** (10-day efficiency 0.39, against 20/50-day averages: mixed).
- India VIX: 12.66.
- Momentum crash risk: **normal** (Nifty -3.3% from its 20-day high, above its 50-day average; VIX 0.83 times its 60-day median).
- Expected index gap: +0.53% (GIFT Nifty 25412.0 against the Nifty futures close 25277.0; GIFT's own change +0.15%). An estimate, not the open.
- Overnight: brent -0.59%, nasdaq +0.00%, spx -0.03%, usdinr +0.11%.
- Flows (units as Upstox reports them): FII cash net -1855 (2026-12-24); DII cash net +2211 (2026-12-24); FII index futures 23% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -0.0% / -0.9%, Financials -0.4% / -1.0%, IT -2.4% / -2.1%, Auto -1.6% / -1.8%, Pharma -0.6% / +0.8%, Metal -0.2% / -1.6%, FMCG -2.1% / -2.7%, Energy -0.4% / -1.1%, Realty -1.9% / -3.3%.

## What past gaps did next (all F&O stocks, about one year, 20981 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5207 | 50% | 64% | +0.03% |
| down 1-2% | 2693 | 52% | 41% | +0.18% |
| down 2-4% | 937 | 43% | 28% | -0.29% |
| down 4+% | 197 | 35% | 14% | -0.63% |
| up 0.5-1% | 7203 | 46% | 70% | -0.04% |
| up 1-2% | 3390 | 50% | 46% | +0.06% |
| up 2-4% | 1028 | 53% | 24% | +0.22% |
| up 4+% | 326 | 40% | 9% | -0.47% |

Futures open interest source: end-of-day snapshot of 2026-12-24.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | UP | 100 | tight base | no | 2916.0 | 2940.2 | 2656.3 | 3507.8 | 3.2 | -1% | +6.2% | 0.37 | 2026-12-29 |
| DIVISLAB | UP | 100 | tight base | yes | 12929.0 | 13067.9 | 12333.0 | 14537.6 | 2.6 | -1% | +1.5% | 0.70 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 974.0 | 1015.9 | 961.4 | 1124.8 | 2.2 | -4% | -3.1% | 0.64 | 2026-12-29 |
| NAVINFLUOR | UP | 98 | tight base | yes | 12005.0 | 12123.2 | 11307.0 | 13755.7 | 2.5 | -1% | +0.4% | 0.60 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | no | 4540.0 | 4581.1 | 4145.6 | 5452.1 | 3.3 | -1% | +7.9% | 1.43 | 2026-12-29 |
| ETERNAL | UP | 96 | tight base | no | 407.1 | 415.0 | 394.5 | 456.0 | 2.1 | -2% | -1.3% | 0.51 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1928.5 | 1982.3 | 1861.2 | 2224.4 | 2.8 | -2% | +0.7% | 0.43 | 2026-12-29 |
| MCX | UP | 95 | tight base | yes | 3940.0 | 4187.7 | 3915.0 | 4733.0 | 2.2 | -6% | -2.8% | 0.72 | 2026-12-29 |
| KALYANKJIL | UP | 95 | tight base | no | 717.3 | 736.7 | 660.5 | 889.0 | 2.9 | -2% | +1.5% | 0.57 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | no | 375.8 | 388.0 | 364.9 | 434.2 | 2.3 | -3% | -0.9% | 0.62 | 2026-12-29 |
| FORCEMOT | UP | 93 | tight base | no | 26525.0 | 27199.6 | 23810.0 | 33978.8 | 3.4 | -2% | +5.3% | 0.72 | 2026-12-29 |
| MOTILALOFS | UP | 92 | tight base | yes | 1289.4 | 1334.2 | 1236.9 | 1528.6 | 2.3 | -3% | +0.2% | 1.00 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | no | 52.8 | 47.5 | 53.6 | 35.1 | 3.0 | -60% | +7.0% | 1.81 | 2026-12-29 |
| VMM | DOWN | 3 | tight base | no | 82.7 | 75.8 | 87.0 | 53.4 | 3.3 | -41% | -0.7% | 0.57 | 2026-12-29 |
| RVNL | DOWN | 6 | tight base | no | 183.5 | 176.3 | 189.6 | 149.6 | 2.7 | -54% | -0.9% | 1.59 | 2026-12-29 |
| TATAPOWER | DOWN | 6 | tight base | yes | 316.9 | 314.1 | 330.8 | 280.7 | 3.2 | -32% | -3.1% | 0.92 | 2026-12-29 |
| COCHINSHIP | DOWN | 8 | tight base | yes | 1065.0 | 1055.8 | 1140.6 | 886.3 | 3.2 | -42% | -2.7% | 1.06 | 2026-12-29 |
| NMDC | DOWN | 10 | tight base | yes | 65.1 | 64.4 | 67.0 | 59.1 | 2.7 | -33% | -1.1% | 0.57 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | -1.1% | +0.1% | +8.8% | 53% |
| 2 | Capital Goods | 27 | -1.1% | -2.7% | +3.5% | 26% |
| 3 | Chemicals | 7 | -0.7% | -2.3% | +0.8% | 14% |
| 4 | Consumer Services | 9 | -0.8% | -1.4% | +0.8% | 0% |
| 5 | Construction | 3 | -0.3% | -0.9% | +0.4% | 0% |
| 6 | Power | 8 | -0.4% | -1.8% | +0.3% | 25% |
| 7 | Oil Gas & Consumable Fuels | 9 | -0.5% | -1.1% | -0.2% | 44% |
| 8 | Automobile and Auto Components | 16 | -0.9% | -1.9% | -0.3% | 12% |
| 9 | Metals & Mining | 10 | -0.2% | -1.1% | -0.5% | 10% |
| 10 | Financial Services | 55 | -0.2% | -1.4% | -1.4% | 31% |
| 11 | Consumer Durables | 10 | -1.4% | -3.2% | -1.6% | 30% |
| 12 | Information Technology | 13 | -2.6% | -2.6% | -2.8% | 8% |
| 13 | Services | 5 | -0.4% | -1.9% | -3.5% | 0% |
| 14 | Telecommunication | 3 | -2.4% | -3.7% | -4.3% | 0% |
| 15 | Realty | 6 | -1.6% | -3.7% | -4.4% | 0% |
| 16 | Fast Moving Consumer Goods | 14 | -1.4% | -3.5% | -6.3% | 0% |
| 17 | Construction Materials | 4 | -0.9% | -3.5% | -8.0% | 25% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| BOSCHLTD | Automobile and Auto Components (8) | - | - |
| YESBANK | Financial Services (10) | CANBK 0.49, NESTLEIND 0.48 | CANBK -0.2%, NESTLEIND -1.0% |
| SAGILITY | Information Technology (12) | - | - |
| ASTRAL | Capital Goods (2) | SUPREMEIND 0.69, TIINDIA 0.57, APARINDS 0.57, CGPOWER 0.51, LICI 0.49 | SUPREMEIND -2.1%, TIINDIA -1.4%, APARINDS -1.6%, CGPOWER -1.5%, LICI -0.7% |
| UNITDSPR | Fast Moving Consumer Goods (16) | - | - |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.55, AUROPHARMA 0.46 | DIVISLAB +0.3%, AUROPHARMA -0.5% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.48 | COCHINSHIP -1.4% |
| LICHSGFIN | Financial Services (10) | PNBHOUSING 0.49 | PNBHOUSING -0.3% |
| PAYTM | Financial Services (10) | - | - |
| INOXWIND | Capital Goods (2) | NBCC 0.66, JIOFIN 0.66, SUZLON 0.66, RVNL 0.65, COCHINSHIP 0.62 | NBCC -0.3%, JIOFIN -0.7%, SUZLON -1.0%, RVNL -0.3%, COCHINSHIP -1.4% |
| INDIGO | Services (13) | ASIANPAINT 0.47 | ASIANPAINT -1.8% |
| TIINDIA | Automobile and Auto Components (8) | CGPOWER 0.74, ASTRAL 0.57, SUPREMEIND 0.54, GVT&D 0.54, NBCC 0.53 | CGPOWER -1.5%, ASTRAL -3.1%, SUPREMEIND -2.1%, GVT&D -1.6%, NBCC -0.3% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.55, AUROPHARMA 0.48, MANKIND 0.45 | LAURUSLABS +1.2%, AUROPHARMA -0.5%, MANKIND -1.1% |
| SONACOMS | Automobile and Auto Components (8) | MOTHERSON 0.52, PGEL 0.50, ACUTAAS 0.48, MANKIND 0.48, ATHERENERG 0.45 | MOTHERSON -1.0%, PGEL -1.0%, ACUTAAS +0.3%, MANKIND -1.1%, ATHERENERG +0.0% |
| NAVINFLUOR | Chemicals (3) | FORCEMOT 0.46 | FORCEMOT -0.7% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.48, MANKIND 0.47 | SONACOMS -0.5%, MANKIND -1.1% |
| ETERNAL | Consumer Services (4) | - | - |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, LAURUSLABS 0.46, SONACOMS 0.45 | DIVISLAB +0.3%, LAURUSLABS +1.2%, SONACOMS -0.5% |
| MCX | Financial Services (10) | BSE 0.47, ANGELONE 0.47 | BSE -1.4%, ANGELONE -0.9% |
| KALYANKJIL | Consumer Durables (11) | HINDZINC 0.46 | HINDZINC +0.3% |
| NYKAA | Consumer Services (4) | POLYCAB 0.45 | POLYCAB -0.8% |
| FORCEMOT | Automobile and Auto Components (8) | NAVINFLUOR 0.46, ABB 0.46 | NAVINFLUOR +1.9%, ABB -0.0% |
| MOTILALOFS | Financial Services (10) | NAM-INDIA 0.60, 360ONE 0.60, CAMS 0.59, ANGELONE 0.50, DELHIVERY 0.47 | NAM-INDIA -1.1%, 360ONE -2.2%, CAMS -1.8%, ANGELONE -0.9%, DELHIVERY -0.4% |
| VMM | Consumer Services (4) | - | - |
| RVNL | Construction (5) | IRFC 0.75, NBCC 0.66, INOXWIND 0.65, SUZLON 0.65, HINDZINC 0.65 | IRFC +0.4%, NBCC -0.3%, INOXWIND +3.9%, SUZLON -1.0%, HINDZINC +0.3% |
| TATAPOWER | Power (6) | JSWENERGY 0.53, NBCC 0.52, IRFC 0.46 | JSWENERGY -2.0%, NBCC -0.3%, IRFC +0.4% |
| COCHINSHIP | Capital Goods (2) | INOXWIND 0.62, BDL 0.55, MUTHOOTFIN 0.49, MANAPPURAM 0.48, GLENMARK 0.48 | INOXWIND +3.9%, BDL -0.4%, MUTHOOTFIN +0.9%, MANAPPURAM +0.9%, GLENMARK -1.1% |
| NMDC | Metals & Mining (9) | JINDALSTEL 0.56, SAIL 0.54, HINDALCO 0.52, DATAPATTNS 0.51, INOXWIND 0.49 | JINDALSTEL -0.7%, SAIL -0.2%, HINDALCO +0.2%, DATAPATTNS +0.1%, INOXWIND +3.9% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 2900.0 | -11.3% | -2.7 | 4.0x | 0.04 | +0.0% | +18.9% | 4.7% | -34% long unwinding | +0.6% | 2.7% | -11% | up |
| YESBANK | 19.7 | +6.6% | +2.0 | 5.0x | 0.70 | +11.1% | +11.4% | 3.1% | -5% short covering | +0.2% | 3.5% | -24% | up 20d-up |
| SAGILITY | 40.7 | -4.7% | -1.5 | 3.5x | 0.18 | -6.6% | -12.7% | 3.2% | +2% | +0.2% | 2.6% | -25% | down 20d-down |
| ASTRAL | 1132.0 | -3.1% | -1.4 | 2.9x | 0.23 | -8.2% | -10.0% | 2.3% | -16% long unwinding | +0.1% | 2.2% | -36% | down 20d-down |
| UNITDSPR | 1335.8 | -4.0% | -1.4 | 5.1x | 0.71 | -4.9% | -10.3% | 3.0% | +5% short build-up | +0.5% | 2.0% | -15% | mixed 20d-down |
| LAURUSLABS | 2916.0 | +1.2% | +0.4 | 0.8x | 0.74 | +6.2% | +16.4% | 3.0% | +1% | +0.2% | 1.3% | -1% | up 20d-up |
| GLENMARK | 3292.8 | -1.1% | -0.4 | 0.3x | 0.22 | +0.1% | +20.2% | 3.1% | +13% short build-up | +0.2% | 1.2% | -2% | up |
| LICHSGFIN | 572.0 | +5.8% | +1.8 | 2.1x | 0.97 | +2.6% | -4.1% | 3.1% | +2% | +0.2% | 1.7% | -9% | mixed |
| PAYTM | 1611.0 | -3.9% | -1.4 | 2.0x | 0.53 | -3.0% | -8.9% | 3.0% | +0% | +0.5% | 1.9% | -18% | down |
| INOXWIND | 52.8 | +3.9% | +0.9 | 3.4x | 0.73 | +7.0% | -0.3% | 3.9% | -12% short covering | +0.5% | 4.1% | -60% | mixed |
| INDIGO | 5300.0 | -2.1% | -0.8 | 1.7x | 0.10 | -7.2% | -5.8% | 2.6% | +9% short build-up | +0.6% | 1.7% | -9% | mixed 20d-down |
| TIINDIA | 1985.7 | -1.4% | -0.5 | 1.2x | 0.14 | -5.8% | -10.2% | 2.7% | +17% short build-up | +0.5% | 2.0% | -40% | down 20d-down |
| DIVISLAB | 12929.0 | +0.3% | +0.1 | 0.7x | 0.71 | +1.5% | +11.2% | 2.2% | +11% long build-up | +0.3% | 1.6% | -1% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 19.7 | +6.6% | +2.0 | 5.0x | 0.70 | +11.1% | +11.4% | 3.1% | -5% short covering | +0.2% | 3.5% | -24% | up 20d-up |
| LICHSGFIN | 572.0 | +5.8% | +1.8 | 2.1x | 0.97 | +2.6% | -4.1% | 3.1% | +2% | +0.2% | 1.7% | -9% | mixed |
| UJJIVANSFB | 53.2 | +4.2% | +1.1 | 1.1x | 0.88 | +2.2% | -6.4% | 3.7% | -5% short covering | +0.2% | - | -28% | down |
| INOXWIND | 52.8 | +3.9% | +0.9 | 3.4x | 0.73 | +7.0% | -0.3% | 3.9% | -12% short covering | +0.5% | 4.1% | -60% | mixed |
| LTF | 262.1 | +2.4% | +0.8 | 0.6x | 0.89 | -0.5% | -7.4% | 2.8% | -25% short covering | +0.5% | - | -23% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 2900.0 | -11.3% | -2.7 | 4.0x | 0.04 | +0.0% | +18.9% | 4.7% | -34% long unwinding | +0.6% | 2.7% | -11% | up |
| COFORGE | 2180.0 | -4.7% | -1.6 | 0.5x | 0.01 | -3.5% | +9.0% | 3.2% | -13% long unwinding | +0.2% | - | -7% | mixed |
| OFSS | 9350.0 | -3.7% | -1.5 | 0.7x | 0.07 | +0.9% | +0.6% | 2.5% | -18% long unwinding | +0.3% | - | -25% | down |
| SAGILITY | 40.7 | -4.7% | -1.5 | 3.5x | 0.18 | -6.6% | -12.7% | 3.2% | +2% | +0.2% | 2.6% | -25% | down 20d-down |
| VOLTAS | 1125.5 | -4.4% | -1.5 | 0.5x | 0.00 | -7.1% | -7.4% | 3.1% | -11% long unwinding | +0.5% | - | -29% | mixed 20d-down |
| HINDUNILVR | 2125.0 | -2.9% | -1.5 | 0.6x | 0.15 | -1.9% | -0.3% | 2.1% | -5% long unwinding | +0.6% | - | -14% | mixed |
| LODHA | 1187.0 | -4.9% | -1.4 | 0.6x | 0.03 | -3.9% | -5.9% | 3.6% | -32% long unwinding | +0.6% | - | -12% | mixed |
| ASTRAL | 1132.0 | -3.1% | -1.4 | 2.9x | 0.23 | -8.2% | -10.0% | 2.3% | -16% long unwinding | +0.1% | 2.2% | -36% | down 20d-down |
| PAYTM | 1611.0 | -3.9% | -1.4 | 2.0x | 0.53 | -3.0% | -8.9% | 3.0% | +0% | +0.5% | 1.9% | -18% | down |
| UNITDSPR | 1335.8 | -4.0% | -1.4 | 5.1x | 0.71 | -4.9% | -10.3% | 3.0% | +5% short build-up | +0.5% | 2.0% | -15% | mixed 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNITDSPR | 1335.8 | -4.0% | -1.4 | 5.1x | 0.71 | -4.9% | -10.3% | 3.0% | +5% short build-up | +0.5% | 2.0% | -15% | mixed 20d-down |
| YESBANK | 19.7 | +6.6% | +2.0 | 5.0x | 0.70 | +11.1% | +11.4% | 3.1% | -5% short covering | +0.2% | 3.5% | -24% | up 20d-up |
| BOSCHLTD | 2900.0 | -11.3% | -2.7 | 4.0x | 0.04 | +0.0% | +18.9% | 4.7% | -34% long unwinding | +0.6% | 2.7% | -11% | up |
| SAGILITY | 40.7 | -4.7% | -1.5 | 3.5x | 0.18 | -6.6% | -12.7% | 3.2% | +2% | +0.2% | 2.6% | -25% | down 20d-down |
| INOXWIND | 52.8 | +3.9% | +0.9 | 3.4x | 0.73 | +7.0% | -0.3% | 3.9% | -12% short covering | +0.5% | 4.1% | -60% | mixed |
| ASTRAL | 1132.0 | -3.1% | -1.4 | 2.9x | 0.23 | -8.2% | -10.0% | 2.3% | -16% long unwinding | +0.1% | 2.2% | -36% | down 20d-down |
| LICHSGFIN | 572.0 | +5.8% | +1.8 | 2.1x | 0.97 | +2.6% | -4.1% | 3.1% | +2% | +0.2% | 1.7% | -9% | mixed |
| PAYTM | 1611.0 | -3.9% | -1.4 | 2.0x | 0.53 | -3.0% | -8.9% | 3.0% | +0% | +0.5% | 1.9% | -18% | down |
| SHREECEM | 21995.0 | -1.3% | -0.6 | 1.9x | 0.24 | -5.7% | -13.2% | 2.3% | +0% | +0.6% | - | -22% | down |
| COROMANDEL | 2072.2 | -0.2% | -0.1 | 1.9x | 0.02 | -1.1% | +6.7% | 3.5% | -30% long unwinding | +0.5% | - | -17% | up |
| ADANIENSOL | 1258.0 | +2.2% | +0.6 | 1.9x | 0.53 | -4.2% | -9.0% | 3.9% | +3% long build-up | +0.2% | - | -30% | down |
| INDIGO | 5300.0 | -2.1% | -0.8 | 1.7x | 0.10 | -7.2% | -5.8% | 2.6% | +9% short build-up | +0.6% | 1.7% | -9% | mixed 20d-down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 19.7 | +6.6% | +2.0 | 5.0x | 0.70 | +11.1% | +11.4% | 3.1% | -5% short covering | +0.2% | 3.5% | -24% | up 20d-up |
| LAURUSLABS | 2916.0 | +1.2% | +0.4 | 0.8x | 0.74 | +6.2% | +16.4% | 3.0% | +1% | +0.2% | 1.3% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNITDSPR | 1335.8 | -4.0% | -1.4 | 5.1x | 0.71 | -4.9% | -10.3% | 3.0% | +5% short build-up | +0.5% | 2.0% | -15% | mixed 20d-down |
| SAGILITY | 40.7 | -4.7% | -1.5 | 3.5x | 0.18 | -6.6% | -12.7% | 3.2% | +2% | +0.2% | 2.6% | -25% | down 20d-down |
| ASTRAL | 1132.0 | -3.1% | -1.4 | 2.9x | 0.23 | -8.2% | -10.0% | 2.3% | -16% long unwinding | +0.1% | 2.2% | -36% | down 20d-down |
| INDIGO | 5300.0 | -2.1% | -0.8 | 1.7x | 0.10 | -7.2% | -5.8% | 2.6% | +9% short build-up | +0.6% | 1.7% | -9% | mixed 20d-down |
| COLPAL | 1598.2 | -1.0% | -0.4 | 1.5x | 0.11 | -5.9% | -11.2% | 2.4% | -19% long unwinding | +0.6% | - | -31% | mixed 20d-down NR7 |
| TIINDIA | 1985.7 | -1.4% | -0.5 | 1.2x | 0.14 | -5.8% | -10.2% | 2.7% | +17% short build-up | +0.5% | 2.0% | -40% | down 20d-down |
| BHARTIARTL | 1940.0 | -2.5% | -1.2 | 1.1x | 0.17 | -4.8% | -7.7% | 2.1% | +3% short build-up | +0.5% | - | -11% | mixed 20d-down |
| LTM | 4108.0 | -1.4% | -0.4 | 1.0x | 0.25 | -2.1% | -6.8% | 3.2% | +2% | +0.5% | - | -36% | mixed 20d-down NR7 |
| BLUESTARCO | 1615.0 | -1.4% | -0.4 | 0.8x | 0.29 | -8.0% | -9.3% | 3.4% | -3% long unwinding | +0.4% | - | -20% | mixed 20d-down |
| SRF | 2430.9 | -2.3% | -0.8 | 0.8x | 0.06 | -8.9% | -3.4% | 3.1% | -1% | +0.3% | - | -23% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MFSL | 1420.0 | +0.6% | +0.2 | 0.4x | 0.59 | -0.1% | -2.3% | 2.9% | +15% long build-up | +0.3% | - | -25% | up |
| DIVISLAB | 12929.0 | +0.3% | +0.1 | 0.7x | 0.71 | +1.5% | +11.2% | 2.2% | +11% long build-up | +0.3% | 1.6% | -1% | up |
| GRASIM | 3123.4 | +0.7% | +0.3 | 1.2x | 0.86 | +0.5% | -1.8% | 2.2% | +9% long build-up | +0.6% | - | -8% | up |
| IOC | 146.7 | +0.4% | +0.2 | 0.8x | 0.86 | +3.0% | +1.6% | 2.0% | +8% long build-up | +0.5% | - | -22% | up NR7 |
| COALINDIA | 383.0 | +0.2% | +0.1 | 0.5x | 0.65 | -1.1% | -1.5% | 1.4% | +6% long build-up | +0.2% | - | -22% | down NR7 |
| POLICYBZR | 1226.6 | +1.6% | +0.4 | 0.7x | 0.80 | +1.7% | +4.8% | 3.6% | +6% long build-up | +0.0% | - | -37% | up |
| ADANIPOWER | 191.0 | +0.9% | +0.3 | 0.5x | 0.35 | -0.3% | -8.3% | 2.7% | +4% long build-up | +0.4% | - | -25% | down |
| FORTIS | 907.6 | +0.2% | +0.1 | 1.1x | 0.14 | +1.4% | +9.9% | 2.7% | +4% long build-up | +0.3% | - | -10% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LUPIN | 2122.8 | -1.4% | -0.6 | 1.1x | 0.29 | -3.6% | +5.9% | 2.6% | +28% short build-up | +0.3% | - | -16% | mixed |
| AXISBANK | 1393.3 | -0.6% | -0.3 | 0.7x | 0.27 | -2.5% | -1.0% | 1.8% | +18% short build-up | +0.6% | - | -6% | mixed NR7 |
| GODREJPROP | 1780.0 | -1.9% | -0.6 | 0.2x | 0.00 | -4.3% | -11.2% | 3.4% | +18% short build-up | +0.6% | - | -18% | mixed |
| TIINDIA | 1985.7 | -1.4% | -0.5 | 1.2x | 0.14 | -5.8% | -10.2% | 2.7% | +17% short build-up | +0.5% | 2.0% | -40% | down 20d-down |
| VBL | 418.2 | -1.2% | -0.4 | 1.0x | 0.00 | -3.4% | -2.4% | 2.9% | +16% short build-up | +0.6% | - | -25% | mixed |
| SBILIFE | 1739.5 | -0.2% | -0.1 | 0.5x | 0.41 | -4.0% | -5.6% | 2.3% | +15% short build-up | +0.4% | - | -18% | mixed |
| RELIANCE | 1228.8 | -0.5% | -0.3 | 0.6x | 0.46 | -1.2% | -12.0% | 1.9% | +14% short build-up | +0.6% | - | -24% | mixed |
| GLENMARK | 3292.8 | -1.1% | -0.4 | 0.3x | 0.22 | +0.1% | +20.2% | 3.1% | +13% short build-up | +0.2% | 1.2% | -2% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 26525.0 | -0.7% | -0.2 | 0.7x | 0.14 | +5.3% | +30.3% | 3.8% | -9% long unwinding | +0.4% | 2.2% | -2% | up NR7 |
| DATAPATTNS | 5225.6 | +0.1% | +0.0 | 0.9x | 0.13 | +3.1% | +25.8% | 4.4% | -17% short covering | -0.2% | - | -3% | up |
| GLENMARK | 3292.8 | -1.1% | -0.4 | 0.3x | 0.22 | +0.1% | +20.2% | 3.1% | +13% short build-up | +0.2% | 1.2% | -2% | up |
| BOSCHLTD | 2900.0 | -11.3% | -2.7 | 4.0x | 0.04 | +0.0% | +18.9% | 4.7% | -34% long unwinding | +0.6% | 2.7% | -11% | up |
| NAVINFLUOR | 12005.0 | +1.9% | +0.7 | 0.6x | 0.86 | +0.4% | +16.9% | 2.8% | -40% short covering | -0.1% | 1.4% | -1% | up |
| LAURUSLABS | 2916.0 | +1.2% | +0.4 | 0.8x | 0.74 | +6.2% | +16.4% | 3.0% | +1% | +0.2% | 1.3% | -1% | up 20d-up |
| HAL | 5678.0 | -0.9% | -0.3 | 0.5x | 0.19 | +4.6% | +15.7% | 2.7% | +9% short build-up | +0.2% | - | -5% | up |
| BIOCON | 418.9 | -2.0% | -0.8 | 0.8x | 0.05 | -2.6% | +14.8% | 2.6% | +2% | +0.3% | - | -6% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 297.4 | +0.2% | +0.0 | 0.5x | 0.29 | -5.0% | -26.6% | 6.6% | -22% short covering | +0.3% | - | -49% | down |
| ADANIGREEN | 1072.2 | +1.7% | +0.5 | 1.2x | 0.54 | -3.6% | -20.5% | 3.3% | -24% short covering | +0.4% | - | -34% | down |
| PIIND | 1278.0 | -1.2% | -0.3 | 0.2x | 0.07 | -4.3% | -19.7% | 4.8% | -13% long unwinding | -0.1% | - | -62% | down NR7 |
| WAAREEENER | 1924.0 | -0.3% | -0.1 | 1.3x | 0.47 | -16.7% | -19.3% | 4.3% | -43% long unwinding | +0.6% | - | -46% | down |
| CUB | 196.8 | -0.6% | -0.1 | 0.4x | 0.15 | +1.3% | -17.6% | 4.8% | -18% long unwinding | +0.3% | - | -22% | down |
| KARURVYSYA | 308.4 | -0.6% | -0.1 | 0.4x | 0.23 | -5.7% | -16.6% | 4.4% | -18% long unwinding | +0.1% | - | -22% | down |
| AMBUJACEM | 327.9 | -0.6% | -0.2 | 1.6x | 0.47 | -4.9% | -16.1% | 2.9% | -2% | +0.7% | - | -43% | down |
| SUZLON | 31.0 | -1.0% | -0.3 | 0.9x | 0.00 | -8.6% | -14.6% | 2.9% | -17% long unwinding | +0.6% | - | -49% | down NR7 |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2916.0 | +1.2% | +0.4 | 0.8x | 0.74 | +6.2% | +16.4% | 3.0% | +1% | +0.2% | 1.3% | -1% | up 20d-up |
| ACUTAAS | 4540.0 | +0.3% | +0.1 | 0.8x | 0.87 | +7.9% | +11.3% | 2.9% | -4% short covering | +0.1% | 2.6% | -1% | up |
| NAVINFLUOR | 12005.0 | +1.9% | +0.7 | 0.6x | 0.86 | +0.4% | +16.9% | 2.8% | -40% short covering | -0.1% | 1.4% | -1% | up |
| DIVISLAB | 12929.0 | +0.3% | +0.1 | 0.7x | 0.71 | +1.5% | +11.2% | 2.2% | +11% long build-up | +0.3% | 1.6% | -1% | up |
| ETERNAL | 407.1 | -0.8% | -0.3 | 0.5x | 0.52 | -1.3% | +10.7% | 2.5% | +11% short build-up | +0.6% | 1.5% | -2% | up NR7 |
| GLENMARK | 3292.8 | -1.1% | -0.4 | 0.3x | 0.22 | +0.1% | +20.2% | 3.1% | +13% short build-up | +0.2% | 1.2% | -2% | up |
| MANKIND | 2810.0 | -1.1% | -0.6 | 0.4x | 0.00 | -0.0% | +4.7% | 1.9% | +1% | +0.2% | - | -2% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

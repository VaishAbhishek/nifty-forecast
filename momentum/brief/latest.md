# F&O momentum data for 2026-11-30

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-11-27).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25607.2, last day -1.07%, 5 days +0.36%. Regime: **chop** (10-day efficiency 0.13, against 20/50-day averages: up).
- India VIX: 16.55.
- Momentum crash risk: **normal** (Nifty -1.1% from its 20-day high, above its 50-day average; VIX 1.12 times its 60-day median).
- Expected index gap: +0.80% (GIFT Nifty 25905.5 against the Nifty futures close 25699.3; GIFT's own change -0.35%). An estimate, not the open.
- Overnight: brent -1.48%, nasdaq +2.30%, spx +1.68%, usdinr +0.59%.
- Flows (units as Upstox reports them): FII cash net +1634 (2026-11-27); DII cash net -556 (2026-11-27); FII index futures 22% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank -0.8% / -0.0%, Financials -1.3% / +0.1%, IT -1.9% / +6.0%, Auto -1.5% / -1.4%, Pharma -0.4% / +2.1%, Metal +1.4% / -3.4%, FMCG -0.9% / +1.3%, Energy +0.1% / -1.3%, Realty -1.4% / +3.9%.

## What past gaps did next (all F&O stocks, about one year, 20476 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5026 | 50% | 64% | +0.02% |
| down 1-2% | 2606 | 52% | 41% | +0.17% |
| down 2-4% | 920 | 43% | 29% | -0.31% |
| down 4+% | 193 | 35% | 13% | -0.64% |
| up 0.5-1% | 7088 | 46% | 70% | -0.04% |
| up 1-2% | 3301 | 50% | 46% | +0.06% |
| up 2-4% | 1020 | 53% | 24% | +0.22% |
| up 4+% | 322 | 39% | 9% | -0.49% |

Futures open interest source: end-of-day snapshot of 2026-11-27.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | no | 11560.0 | 11820.7 | 10954.0 | 13554.2 | 2.3 | -2% | +3.4% | 0.75 | 2026-12-29 |
| ATHERENERG | UP | 99 | tight base | yes | 1888.4 | 2027.7 | 1861.0 | 2361.2 | 2.7 | -7% | -1.9% | 1.06 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2412.2 | 2448.1 | 2344.3 | 2655.6 | 3.4 | -1% | +1.8% | 1.21 | 2026-12-29 |
| ACUTAAS | UP | 98 | tight base | yes | 4075.0 | 4149.1 | 3720.2 | 5007.0 | 2.8 | -1% | +2.5% | 1.53 | 2026-12-29 |
| NAVINFLUOR | UP | 97 | tight base | no | 10456.5 | 10541.2 | 9756.0 | 12111.7 | 2.4 | -0% | +2.5% | 0.93 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1791.8 | 1855.9 | 1778.0 | 2011.7 | 2.0 | -4% | -0.8% | 0.94 | 2026-12-29 |
| FEDERALBNK | UP | 96 | tight base | no | 360.0 | 377.1 | 353.6 | 424.2 | 2.5 | -4% | -1.2% | 0.88 | 2026-12-29 |
| KALYANKJIL | UP | 95 | tight base | no | 659.5 | 732.9 | 617.0 | 964.8 | 3.2 | -10% | -0.2% | 0.72 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | yes | 350.6 | 369.2 | 350.6 | 406.2 | 2.1 | -5% | -2.0% | 1.35 | 2026-12-29 |
| BOSCHLTD | UP | 94 | tight base | yes | 49170.0 | 50597.9 | 48370.0 | 55053.8 | 2.3 | -6% | -0.5% | 0.86 | 2026-12-29 |
| TVSMOTOR | UP | 93 | tight base | no | 4526.5 | 4646.3 | 4360.0 | 5219.0 | 2.6 | -2% | -1.6% | 0.93 | 2026-12-29 |
| INDHOTEL | UP | 91 | tight base | yes | 884.8 | 928.0 | 874.0 | 1036.1 | 2.4 | -4% | -0.6% | 0.98 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 36.4 | 35.6 | 38.9 | 29.0 | 3.3 | -40% | -1.5% | 0.85 | 2026-12-29 |
| SWIGGY | DOWN | 2 | tight base | yes | 180.0 | 175.5 | 194.4 | 137.9 | 2.8 | -57% | -1.8% | 0.98 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | no | 190.7 | 183.2 | 205.4 | 138.8 | 2.8 | -52% | -2.2% | 0.95 | 2026-12-29 |
| TIINDIA | DOWN | 4 | tight base | no | 2243.2 | 2175.0 | 2320.2 | 1884.7 | 2.4 | -33% | -0.2% | 0.98 | 2026-12-29 |
| MAZDOCK | DOWN | 5 | tight base | no | 1890.0 | 1786.6 | 1919.0 | 1521.7 | 2.9 | -33% | +2.2% | 1.21 | 2026-12-29 |
| COCHINSHIP | DOWN | 5 | tight base | no | 1126.0 | 1067.4 | 1195.0 | 812.1 | 3.4 | -39% | -1.1% | 0.77 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | -1.4% | +4.2% | +6.2% | 83% |
| 2 | Services | 5 | -0.4% | -1.9% | +2.1% | 40% |
| 3 | Financial Services | 55 | -0.6% | -0.1% | +0.7% | 49% |
| 4 | Oil Gas & Consumable Fuels | 9 | -0.0% | -1.0% | -1.1% | 22% |
| 5 | Fast Moving Consumer Goods | 14 | -0.8% | +1.0% | -1.4% | 71% |
| 6 | Consumer Durables | 10 | -0.6% | -1.4% | -2.3% | 20% |
| 7 | Construction Materials | 4 | -1.4% | +0.2% | -2.9% | 75% |
| 8 | Chemicals | 7 | +0.9% | +0.9% | -3.1% | 57% |
| 9 | Healthcare | 17 | -0.6% | +2.3% | -3.7% | 65% |
| 10 | Consumer Services | 9 | -0.5% | +0.4% | -4.2% | 56% |
| 11 | Automobile and Auto Components | 16 | -1.3% | -1.6% | -6.6% | 19% |
| 12 | Construction | 3 | +0.0% | -2.4% | -6.7% | 0% |
| 13 | Metals & Mining | 10 | +1.6% | -0.3% | -8.7% | 40% |
| 14 | Information Technology | 13 | -2.0% | +4.4% | -9.7% | 85% |
| 15 | Power | 8 | -0.7% | -4.2% | -11.9% | 12% |
| 16 | Capital Goods | 27 | +1.4% | -1.1% | -11.9% | 37% |
| 17 | Telecommunication | 3 | -0.4% | -3.5% | -13.3% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| ANGELONE | Financial Services (3) | BSE 0.55, MOTILALOFS 0.53, CDSL 0.53, CAMS 0.49, NAM-INDIA 0.45 | BSE -1.1%, MOTILALOFS +0.6%, CDSL +0.8%, CAMS -0.8%, NAM-INDIA -0.3% |
| DATAPATTNS | Capital Goods (16) | SOLARINDS 0.64, GVT&D 0.64, BHARATFORG 0.59, CGPOWER 0.57, BEL 0.57 | SOLARINDS +6.6%, GVT&D +2.5%, BHARATFORG +1.6%, CGPOWER +1.4%, BEL +1.7% |
| HYUNDAI | Automobile and Auto Components (11) | - | - |
| GLENMARK | Healthcare (9) | MANKIND 0.48 | MANKIND +0.2% |
| SBICARD | Financial Services (3) | LTF 0.61, SHRIRAMFIN 0.56, UNOMINDA 0.55, CHOLAFIN 0.55, LICI 0.47 | LTF -2.3%, SHRIRAMFIN -4.0%, UNOMINDA -2.6%, CHOLAFIN -2.2%, LICI -1.1% |
| SHRIRAMFIN | Financial Services (3) | UJJIVANSFB 0.63, CHOLAFIN 0.57, AUBANK 0.57, SBICARD 0.56, ASHOKLEY 0.50 | UJJIVANSFB +0.9%, CHOLAFIN -2.2%, AUBANK +0.3%, SBICARD -3.5%, ASHOKLEY -3.0% |
| NAVINFLUOR | Chemicals (8) | SONACOMS 0.52, FORCEMOT 0.52, LODHA 0.48, CDSL 0.47, ATHERENERG 0.46 | SONACOMS -0.3%, FORCEMOT -0.9%, LODHA -0.8%, CDSL +0.8%, ATHERENERG -0.9% |
| SOLARINDS | Chemicals (8) | DATAPATTNS 0.64, HAL 0.57, BEL 0.55, GVT&D 0.55, CGPOWER 0.51 | DATAPATTNS +4.4%, HAL +3.4%, BEL +1.7%, GVT&D +2.5%, CGPOWER +1.4% |
| MAZDOCK | Capital Goods (16) | BDL 0.75, RVNL 0.58, HINDZINC 0.55, WAAREEENER 0.54, GODFRYPHLP 0.49 | BDL +4.1%, RVNL +1.9%, HINDZINC +3.5%, WAAREEENER -0.3%, GODFRYPHLP +1.8% |
| ZYDUSLIFE | Healthcare (9) | CIPLA 0.45 | CIPLA -0.7% |
| HAL | Capital Goods (16) | BDL 0.61, ABB 0.57, SOLARINDS 0.57, BEL 0.56, DATAPATTNS 0.56 | BDL +4.1%, ABB +1.4%, SOLARINDS +6.6%, BEL +1.7%, DATAPATTNS +4.4% |
| BDL | Capital Goods (16) | MAZDOCK 0.75, RVNL 0.71, HINDZINC 0.62, HAL 0.61, MUTHOOTFIN 0.56 | MAZDOCK +4.0%, RVNL +1.9%, HINDZINC +3.5%, HAL +3.4%, MUTHOOTFIN +2.0% |
| HINDZINC | Metals & Mining (13) | VEDL 0.75, RVNL 0.70, MUTHOOTFIN 0.66, BDL 0.62, NATIONALUM 0.59 | VEDL +3.1%, RVNL +1.9%, MUTHOOTFIN +2.0%, BDL +4.1%, NATIONALUM +3.2% |
| 360ONE | Financial Services (3) | MOTILALOFS 0.61, CAMS 0.55, NAM-INDIA 0.54, HDFCAMC 0.48, CHOLAFIN 0.46 | MOTILALOFS +0.6%, CAMS -0.8%, NAM-INDIA -0.3%, HDFCAMC -0.7%, CHOLAFIN -2.2% |
| KALYANKJIL | Consumer Durables (6) | MUTHOOTFIN 0.46 | MUTHOOTFIN +2.0% |
| MCX | Financial Services (3) | - | - |
| POLICYBZR | Financial Services (3) | MFSL 0.57, LTF 0.48 | MFSL -2.0%, LTF -2.3% |
| MOTILALOFS | Financial Services (3) | NAM-INDIA 0.62, 360ONE 0.61, CAMS 0.58, ANGELONE 0.53, KFINTECH 0.48 | NAM-INDIA -0.3%, 360ONE +1.6%, CAMS -0.8%, ANGELONE +5.0%, KFINTECH -0.6% |
| MANKIND | Healthcare (9) | TORNTPHARM 0.53, LUPIN 0.53, GLENMARK 0.48, DIVISLAB 0.46 | TORNTPHARM +0.3%, LUPIN +0.6%, GLENMARK +3.5%, DIVISLAB -0.6% |
| APARINDS | Capital Goods (16) | ENRIN 0.62, ASTRAL 0.60, CGPOWER 0.56, BEL 0.54, GVT&D 0.52 | ENRIN +1.4%, ASTRAL +0.3%, CGPOWER +1.4%, BEL +1.7%, GVT&D +2.5% |
| DIVISLAB | Healthcare (9) | LAURUSLABS 0.58, SUNPHARMA 0.50, AUROPHARMA 0.48, MANKIND 0.46 | LAURUSLABS -0.0%, SUNPHARMA -0.8%, AUROPHARMA -1.1%, MANKIND +0.2% |
| ATHERENERG | Automobile and Auto Components (11) | ACUTAAS 0.49, NAVINFLUOR 0.46, ADANIGREEN 0.45, POLYCAB 0.45 | ACUTAAS -0.1%, NAVINFLUOR +1.8%, ADANIGREEN -1.6%, POLYCAB +1.1% |
| ANANDRATHI | Financial Services (3) | - | - |
| ACUTAAS | Healthcare (9) | ATHERENERG 0.49, SONACOMS 0.46, CONCOR 0.45 | ATHERENERG -0.9%, SONACOMS -0.3%, CONCOR -0.1% |
| AUROPHARMA | Healthcare (9) | LAURUSLABS 0.50, DIVISLAB 0.48 | LAURUSLABS -0.0%, DIVISLAB -0.6% |
| FEDERALBNK | Financial Services (3) | PNB 0.55, BANKBARODA 0.51, CANBK 0.48 | PNB -0.7%, BANKBARODA +0.1%, CANBK -1.0% |
| NYKAA | Consumer Services (10) | POLYCAB 0.50, GVT&D 0.47 | POLYCAB +1.1%, GVT&D +2.5% |
| BOSCHLTD | Automobile and Auto Components (11) | MOTHERSON 0.60, TVSMOTOR 0.48, TIINDIA 0.47, LICI 0.47, SUZLON 0.46 | MOTHERSON -1.9%, TVSMOTOR -0.5%, TIINDIA +1.4%, LICI -1.1%, SUZLON +0.2% |
| TVSMOTOR | Automobile and Auto Components (11) | MOTHERSON 0.60, MARUTI 0.58, EICHERMOT 0.52, SUZLON 0.50, UPL 0.49 | MOTHERSON -1.9%, MARUTI -1.8%, EICHERMOT -2.2%, SUZLON +0.2%, UPL -0.1% |
| INDHOTEL | Consumer Services (10) | - | - |
| SUZLON | Capital Goods (16) | INOXWIND 0.70, RVNL 0.61, IRFC 0.60, BHEL 0.59, UPL 0.55 | INOXWIND +0.7%, RVNL +1.9%, IRFC -0.1%, BHEL +0.7%, UPL -0.1% |
| SWIGGY | Consumer Services (10) | - | - |
| RVNL | Construction (12) | IRFC 0.77, BDL 0.71, HINDZINC 0.70, INOXWIND 0.64, SUZLON 0.61 | IRFC -0.1%, BDL +4.1%, HINDZINC +3.5%, INOXWIND +0.7%, SUZLON +0.2% |
| TIINDIA | Automobile and Auto Components (11) | CGPOWER 0.68, BHEL 0.56, ASTRAL 0.55, MOTHERSON 0.54, NBCC 0.53 | CGPOWER +1.4%, BHEL +0.7%, ASTRAL +0.3%, MOTHERSON -1.9%, NBCC +0.0% |
| COCHINSHIP | Capital Goods (16) | INOXWIND 0.58, HINDZINC 0.55, BDL 0.54, MAZDOCK 0.48, MUTHOOTFIN 0.48 | INOXWIND +0.7%, HINDZINC +3.5%, BDL +4.1%, MAZDOCK +4.0%, MUTHOOTFIN +2.0% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANGELONE | 376.0 | +5.0% | +1.1 | 3.2x | 0.70 | +11.8% | +28.0% | 4.2% | +6% long build-up | +0.9% | 2.6% | -2% | up |
| DATAPATTNS | 4336.9 | +4.4% | +1.0 | 2.6x | 0.65 | +5.4% | +7.8% | 4.0% | +28% long build-up | +0.2% | 3.0% | -13% | mixed 20d-up |
| HYUNDAI | 2006.0 | -4.7% | -1.6 | 2.4x | 0.04 | -9.6% | +4.4% | 3.1% | +16% short build-up | +1.0% | 2.1% | -17% | mixed |
| GLENMARK | 2834.9 | +3.5% | +1.4 | 1.0x | 0.88 | +8.7% | +21.2% | 2.3% | +2% | +0.6% | 1.9% | -0% | up 20d-up |
| SBICARD | 565.8 | -3.5% | -1.4 | 2.8x | 0.03 | -1.2% | +4.8% | 2.6% | +21% short build-up | +1.0% | 2.0% | -38% | down |
| SHRIRAMFIN | 923.5 | -4.0% | -1.4 | 3.5x | 0.12 | -5.1% | +9.8% | 3.0% | +22% short build-up | +1.1% | 2.2% | -20% | mixed |
| NAVINFLUOR | 10456.5 | +1.8% | +0.6 | 0.9x | 0.83 | +2.5% | +26.6% | 3.2% | +3% long build-up | +0.1% | 2.3% | -0% | up 20d-up |
| SOLARINDS | 19450.0 | +6.6% | +2.5 | 2.8x | 0.94 | +3.2% | +0.1% | 2.4% | -2% | +0.2% | 2.1% | -14% | mixed |
| MAZDOCK | 1890.0 | +4.0% | +1.6 | 3.3x | 0.74 | +2.2% | +7.2% | 2.4% | +1% | +0.8% | 2.1% | -33% | mixed |
| ZYDUSLIFE | 1156.9 | -3.1% | -1.4 | 1.6x | 0.11 | -3.8% | -2.3% | 2.4% | +10% short build-up | +0.4% | 1.8% | -9% | mixed 20d-down |
| HAL | 5074.0 | +3.4% | +1.3 | 3.1x | 0.70 | +6.6% | +4.2% | 2.5% | +4% long build-up | +0.5% | 1.7% | -1% | up |
| BDL | 1077.5 | +4.1% | +1.2 | 2.7x | 0.73 | +4.4% | +6.6% | 3.2% | -1% | +0.7% | 2.2% | -32% | mixed |
| HINDZINC | 545.0 | +3.5% | +1.1 | 2.4x | 0.68 | +3.0% | +5.5% | 2.9% | +2% | +0.6% | 2.0% | -26% | mixed |
| 360ONE | 1230.0 | +1.6% | +0.6 | 0.8x | 0.82 | +2.7% | +20.3% | 2.8% | +4% long build-up | +0.8% | 1.9% | -0% | up 20d-up |
| KALYANKJIL | 659.5 | +3.1% | +0.6 | 0.7x | 0.68 | -0.2% | +28.1% | 5.4% | +9% long build-up | +0.6% | 2.7% | -10% | up |
| MCX | 3900.0 | +1.7% | +0.5 | 1.1x | 0.62 | +7.0% | +20.7% | 3.4% | +3% long build-up | +0.5% | 2.3% | -1% | up 20d-up NR7 |
| POLICYBZR | 1186.5 | +1.4% | +0.3 | 1.4x | 0.39 | +16.9% | +16.5% | 4.7% | +7% long build-up | +1.3% | 2.9% | -40% | mixed 20d-up |
| MOTILALOFS | 1222.2 | +0.6% | +0.1 | 1.0x | 0.13 | +1.0% | +23.9% | 4.0% | +9% long build-up | +1.0% | 2.5% | -4% | up |
| MANKIND | 2689.4 | +0.2% | +0.1 | 0.8x | 0.40 | +2.3% | +8.9% | 2.1% | +7% long build-up | +0.2% | 1.6% | -1% | up |
| APARINDS | 14160.0 | -0.3% | -0.1 | 0.5x | 0.11 | -1.9% | -10.6% | 3.6% | +34% short build-up | -0.0% | 3.3% | -26% | down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SOLARINDS | 19450.0 | +6.6% | +2.5 | 2.8x | 0.94 | +3.2% | +0.1% | 2.4% | -2% | +0.2% | 2.1% | -14% | mixed |
| MAZDOCK | 1890.0 | +4.0% | +1.6 | 3.3x | 0.74 | +2.2% | +7.2% | 2.4% | +1% | +0.8% | 2.1% | -33% | mixed |
| GLENMARK | 2834.9 | +3.5% | +1.4 | 1.0x | 0.88 | +8.7% | +21.2% | 2.3% | +2% | +0.6% | 1.9% | -0% | up 20d-up |
| HAL | 5074.0 | +3.4% | +1.3 | 3.1x | 0.70 | +6.6% | +4.2% | 2.5% | +4% long build-up | +0.5% | 1.7% | -1% | up |
| BDL | 1077.5 | +4.1% | +1.2 | 2.7x | 0.73 | +4.4% | +6.6% | 3.2% | -1% | +0.7% | 2.2% | -32% | mixed |
| HINDZINC | 545.0 | +3.5% | +1.1 | 2.4x | 0.68 | +3.0% | +5.5% | 2.9% | +2% | +0.6% | 2.0% | -26% | mixed |
| ANGELONE | 376.0 | +5.0% | +1.1 | 3.2x | 0.70 | +11.8% | +28.0% | 4.2% | +6% long build-up | +0.9% | 2.6% | -2% | up |
| VEDL | 245.3 | +3.1% | +1.1 | 1.2x | 0.63 | +0.7% | +4.6% | 2.7% | +0% | +0.6% | - | -69% | down |
| DATAPATTNS | 4336.9 | +4.4% | +1.0 | 2.6x | 0.65 | +5.4% | +7.8% | 4.0% | +28% long build-up | +0.2% | 3.0% | -13% | mixed 20d-up |
| DIXON | 13138.0 | +3.3% | +1.0 | 1.1x | 0.75 | +0.6% | +14.4% | 3.2% | -1% | +0.6% | - | -14% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BAJAJ-AUTO | 10485.0 | -3.4% | -1.6 | 1.3x | 0.05 | -3.1% | +1.0% | 2.2% | +4% short build-up | +0.8% | - | -16% | mixed |
| HYUNDAI | 2006.0 | -4.7% | -1.6 | 2.4x | 0.04 | -9.6% | +4.4% | 3.1% | +16% short build-up | +1.0% | 2.1% | -17% | mixed |
| SBICARD | 565.8 | -3.5% | -1.4 | 2.8x | 0.03 | -1.2% | +4.8% | 2.6% | +21% short build-up | +1.0% | 2.0% | -38% | down |
| SHRIRAMFIN | 923.5 | -4.0% | -1.4 | 3.5x | 0.12 | -5.1% | +9.8% | 3.0% | +22% short build-up | +1.1% | 2.2% | -20% | mixed |
| ZYDUSLIFE | 1156.9 | -3.1% | -1.4 | 1.6x | 0.11 | -3.8% | -2.3% | 2.4% | +10% short build-up | +0.4% | 1.8% | -9% | mixed 20d-down |
| HAVELLS | 1142.4 | -3.3% | -1.2 | 0.8x | 0.14 | -4.9% | +12.0% | 2.8% | +5% short build-up | +0.9% | - | -25% | up |
| GODREJCP | 918.9 | -3.0% | -1.2 | 1.0x | 0.04 | -1.1% | +9.8% | 2.6% | +3% | +0.6% | - | -28% | up |
| HCLTECH | 1424.1 | -3.0% | -1.2 | 1.2x | 0.09 | +6.8% | +1.4% | 2.6% | +2% | +0.5% | - | -20% | up |
| INFY | 1151.3 | -2.7% | -1.1 | 1.0x | 0.00 | +5.4% | +0.4% | 2.6% | -0% | +0.5% | - | -33% | up |
| BRITANNIA | 5065.0 | -2.3% | -1.0 | 1.1x | 0.14 | +4.0% | +8.8% | 2.3% | +7% short build-up | +0.6% | - | -19% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHRIRAMFIN | 923.5 | -4.0% | -1.4 | 3.5x | 0.12 | -5.1% | +9.8% | 3.0% | +22% short build-up | +1.1% | 2.2% | -20% | mixed |
| MAZDOCK | 1890.0 | +4.0% | +1.6 | 3.3x | 0.74 | +2.2% | +7.2% | 2.4% | +1% | +0.8% | 2.1% | -33% | mixed |
| ANGELONE | 376.0 | +5.0% | +1.1 | 3.2x | 0.70 | +11.8% | +28.0% | 4.2% | +6% long build-up | +0.9% | 2.6% | -2% | up |
| HAL | 5074.0 | +3.4% | +1.3 | 3.1x | 0.70 | +6.6% | +4.2% | 2.5% | +4% long build-up | +0.5% | 1.7% | -1% | up |
| SBICARD | 565.8 | -3.5% | -1.4 | 2.8x | 0.03 | -1.2% | +4.8% | 2.6% | +21% short build-up | +1.0% | 2.0% | -38% | down |
| SOLARINDS | 19450.0 | +6.6% | +2.5 | 2.8x | 0.94 | +3.2% | +0.1% | 2.4% | -2% | +0.2% | 2.1% | -14% | mixed |
| PREMIERENE | 811.5 | +1.0% | +0.3 | 2.7x | 0.75 | -2.2% | -6.2% | 3.3% | -1% | +0.3% | - | -28% | down |
| BDL | 1077.5 | +4.1% | +1.2 | 2.7x | 0.73 | +4.4% | +6.6% | 3.2% | -1% | +0.7% | 2.2% | -32% | mixed |
| DATAPATTNS | 4336.9 | +4.4% | +1.0 | 2.6x | 0.65 | +5.4% | +7.8% | 4.0% | +28% long build-up | +0.2% | 3.0% | -13% | mixed 20d-up |
| ADANIPORTS | 1880.0 | -1.6% | -0.8 | 2.4x | 0.03 | -1.9% | +0.4% | 2.1% | +1% | +0.5% | - | -5% | mixed |
| HYUNDAI | 2006.0 | -4.7% | -1.6 | 2.4x | 0.04 | -9.6% | +4.4% | 3.1% | +16% short build-up | +1.0% | 2.1% | -17% | mixed |
| HINDZINC | 545.0 | +3.5% | +1.1 | 2.4x | 0.68 | +3.0% | +5.5% | 2.9% | +2% | +0.6% | 2.0% | -26% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 4336.9 | +4.4% | +1.0 | 2.6x | 0.65 | +5.4% | +7.8% | 4.0% | +28% long build-up | +0.2% | 3.0% | -13% | mixed 20d-up |
| SRF | 2559.5 | +1.7% | +0.9 | 1.9x | 0.79 | +1.8% | +8.5% | 2.0% | +3% long build-up | +0.3% | - | -19% | up 20d-up |
| TORNTPHARM | 5034.0 | +0.3% | +0.2 | 1.8x | 0.58 | +9.2% | +9.9% | 1.8% | +5% long build-up | +0.4% | - | -4% | up 20d-up NR7 |
| BEL | 411.4 | +1.7% | +0.9 | 1.6x | 0.75 | +1.8% | +11.2% | 1.8% | +2% | +0.6% | - | -13% | up 20d-up |
| POLICYBZR | 1186.5 | +1.4% | +0.3 | 1.4x | 0.39 | +16.9% | +16.5% | 4.7% | +7% long build-up | +1.3% | 2.9% | -40% | mixed 20d-up |
| MCX | 3900.0 | +1.7% | +0.5 | 1.1x | 0.62 | +7.0% | +20.7% | 3.4% | +3% long build-up | +0.5% | 2.3% | -1% | up 20d-up NR7 |
| GLENMARK | 2834.9 | +3.5% | +1.4 | 1.0x | 0.88 | +8.7% | +21.2% | 2.3% | +2% | +0.6% | 1.9% | -0% | up 20d-up |
| NAVINFLUOR | 10456.5 | +1.8% | +0.6 | 0.9x | 0.83 | +2.5% | +26.6% | 3.2% | +3% long build-up | +0.1% | 2.3% | -0% | up 20d-up |
| 360ONE | 1230.0 | +1.6% | +0.6 | 0.8x | 0.82 | +2.7% | +20.3% | 2.8% | +4% long build-up | +0.8% | 1.9% | -0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZYDUSLIFE | 1156.9 | -3.1% | -1.4 | 1.6x | 0.11 | -3.8% | -2.3% | 2.4% | +10% short build-up | +0.4% | 1.8% | -9% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 4336.9 | +4.4% | +1.0 | 2.6x | 0.65 | +5.4% | +7.8% | 4.0% | +28% long build-up | +0.2% | 3.0% | -13% | mixed 20d-up |
| KALYANKJIL | 659.5 | +3.1% | +0.6 | 0.7x | 0.68 | -0.2% | +28.1% | 5.4% | +9% long build-up | +0.6% | 2.7% | -10% | up |
| MOTILALOFS | 1222.2 | +0.6% | +0.1 | 1.0x | 0.13 | +1.0% | +23.9% | 4.0% | +9% long build-up | +1.0% | 2.5% | -4% | up |
| BANKINDIA | 162.5 | +1.4% | +0.4 | 2.3x | 0.28 | +0.4% | +19.8% | 3.4% | +8% long build-up | +0.6% | - | -9% | up |
| POLICYBZR | 1186.5 | +1.4% | +0.3 | 1.4x | 0.39 | +16.9% | +16.5% | 4.7% | +7% long build-up | +1.3% | 2.9% | -40% | mixed 20d-up |
| MANKIND | 2689.4 | +0.2% | +0.1 | 0.8x | 0.40 | +2.3% | +8.9% | 2.1% | +7% long build-up | +0.2% | 1.6% | -1% | up |
| GVT&D | 4263.0 | +2.5% | +0.7 | 0.8x | 0.78 | -2.0% | +4.2% | 3.5% | +6% long build-up | -0.2% | - | -25% | up |
| ANGELONE | 376.0 | +5.0% | +1.1 | 3.2x | 0.70 | +11.8% | +28.0% | 4.2% | +6% long build-up | +0.9% | 2.6% | -2% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACUTAAS | 4075.0 | -0.1% | -0.0 | 0.8x | 0.50 | +2.5% | +2.5% | 3.7% | +40% short build-up | +0.4% | 3.0% | -1% | up |
| APARINDS | 14160.0 | -0.3% | -0.1 | 0.5x | 0.11 | -1.9% | -10.6% | 3.6% | +34% short build-up | -0.0% | 3.3% | -26% | down |
| SHRIRAMFIN | 923.5 | -4.0% | -1.4 | 3.5x | 0.12 | -5.1% | +9.8% | 3.0% | +22% short build-up | +1.1% | 2.2% | -20% | mixed |
| SBICARD | 565.8 | -3.5% | -1.4 | 2.8x | 0.03 | -1.2% | +4.8% | 2.6% | +21% short build-up | +1.0% | 2.0% | -38% | down |
| HYUNDAI | 2006.0 | -4.7% | -1.6 | 2.4x | 0.04 | -9.6% | +4.4% | 3.1% | +16% short build-up | +1.0% | 2.1% | -17% | mixed |
| ASHOKLEY | 151.4 | -3.0% | -0.8 | 1.5x | 0.30 | -8.9% | +4.4% | 3.8% | +15% short build-up | +1.2% | - | -30% | mixed |
| MPHASIS | 2441.2 | -2.7% | -0.9 | 1.0x | 0.08 | +3.6% | -4.7% | 3.2% | +14% short build-up | +0.3% | - | -18% | mixed |
| CUB | 233.1 | -2.5% | -0.7 | 1.4x | 0.15 | -0.5% | +2.7% | 3.8% | +14% short build-up | +0.6% | - | -8% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KALYANKJIL | 659.5 | +3.1% | +0.6 | 0.7x | 0.68 | -0.2% | +28.1% | 5.4% | +9% long build-up | +0.6% | 2.7% | -10% | up |
| ANGELONE | 376.0 | +5.0% | +1.1 | 3.2x | 0.70 | +11.8% | +28.0% | 4.2% | +6% long build-up | +0.9% | 2.6% | -2% | up |
| NAVINFLUOR | 10456.5 | +1.8% | +0.6 | 0.9x | 0.83 | +2.5% | +26.6% | 3.2% | +3% long build-up | +0.1% | 2.3% | -0% | up 20d-up |
| MAXHEALTH | 1071.3 | -0.9% | -0.3 | 0.5x | 0.12 | +3.0% | +25.9% | 2.8% | +1% | +0.5% | - | -10% | up |
| HDFCBANK | 857.2 | -0.6% | -0.2 | 0.8x | 0.18 | +4.3% | +25.5% | 2.4% | +5% short build-up | +1.0% | - | -16% | up NR7 |
| PRESTIGE | 1796.7 | -1.9% | -0.6 | 1.6x | 0.24 | +8.6% | +24.9% | 3.4% | +7% short build-up | +0.9% | - | -3% | up |
| UNOMINDA | 1354.0 | -2.6% | -0.9 | 0.5x | 0.02 | -2.2% | +24.5% | 3.1% | +3% short build-up | +1.2% | - | -4% | up |
| MOTILALOFS | 1222.2 | +0.6% | +0.1 | 1.0x | 0.13 | +1.0% | +23.9% | 4.0% | +9% long build-up | +1.0% | 2.5% | -4% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1509.5 | +1.9% | +0.3 | 2.4x | 0.33 | -29.7% | -31.2% | 7.0% | -1% | +0.7% | - | -35% | down |
| PIIND | 1606.0 | +0.9% | +0.4 | 0.4x | 0.33 | -1.5% | -23.9% | 2.5% | -0% | -0.2% | - | -54% | down |
| KAYNES | 2725.0 | +0.8% | +0.1 | 0.5x | 0.25 | -5.7% | -14.5% | 5.2% | -1% | +0.4% | - | -55% | down |
| APARINDS | 14160.0 | -0.3% | -0.1 | 0.5x | 0.11 | -1.9% | -10.6% | 3.6% | +34% short build-up | -0.0% | 3.3% | -26% | down |
| SYRMA | 1502.0 | +1.6% | +0.4 | 0.7x | 0.31 | -1.0% | -10.0% | 3.6% | -3% | -0.1% | - | -18% | mixed NR7 |
| INOXWIND | 53.4 | +0.7% | +0.1 | 0.4x | 0.32 | -6.3% | -9.8% | 4.8% | +2% | +0.9% | - | -62% | down NR7 |
| PAGEIND | 30870.0 | +0.0% | +0.0 | 0.5x | 0.58 | -0.6% | -9.6% | 3.7% | +1% | +0.6% | - | -30% | down |
| MANAPPURAM | 278.4 | +3.1% | +0.8 | 1.0x | 0.79 | -1.6% | -7.8% | 4.0% | -1% | +0.9% | - | -27% | down NR7 |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLENMARK | 2834.9 | +3.5% | +1.4 | 1.0x | 0.88 | +8.7% | +21.2% | 2.3% | +2% | +0.6% | 1.9% | -0% | up 20d-up |
| NAVINFLUOR | 10456.5 | +1.8% | +0.6 | 0.9x | 0.83 | +2.5% | +26.6% | 3.2% | +3% long build-up | +0.1% | 2.3% | -0% | up 20d-up |
| 360ONE | 1230.0 | +1.6% | +0.6 | 0.8x | 0.82 | +2.7% | +20.3% | 2.8% | +4% long build-up | +0.8% | 1.9% | -0% | up 20d-up |
| MANKIND | 2689.4 | +0.2% | +0.1 | 0.8x | 0.40 | +2.3% | +8.9% | 2.1% | +7% long build-up | +0.2% | 1.6% | -1% | up |
| MCX | 3900.0 | +1.7% | +0.5 | 1.1x | 0.62 | +7.0% | +20.7% | 3.4% | +3% long build-up | +0.5% | 2.3% | -1% | up 20d-up NR7 |
| LAURUSLABS | 2504.4 | -0.0% | -0.0 | 0.7x | 0.24 | +8.6% | +11.6% | 3.3% | -0% | +0.2% | - | -1% | up |
| DLF | 805.5 | -0.3% | -0.1 | 1.0x | 0.49 | +4.9% | +16.0% | 2.3% | +1% | +0.8% | - | -1% | up |
| ANANDRATHI | 2412.2 | +0.1% | +0.1 | 0.8x | 0.12 | +1.8% | +6.3% | 1.3% | -2% | +0.1% | 2.8% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

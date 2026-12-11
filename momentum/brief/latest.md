# F&O momentum data for 2026-12-11

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-10).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25719.5, last day -0.94%, 5 days +0.28%. Regime: **chop** (10-day efficiency 0.09, against 20/50-day averages: up).
- India VIX: 14.52.
- Momentum crash risk: **normal** (Nifty -1.6% from its 20-day high, above its 50-day average; VIX 0.95 times its 60-day median).
- Expected index gap: -0.49% (GIFT Nifty 25696.0 against the Nifty futures close 25823.5; GIFT's own change -1.19%). An estimate, not the open.
- Overnight: brent -0.32%, nasdaq -2.30%, spx -2.16%, usdinr +0.25%.
- Flows (units as Upstox reports them): FII cash net +4986 (2026-12-10); DII cash net +3944 (2026-12-10); FII index futures 26% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank -0.7% / +0.9%, Financials -0.9% / -0.3%, IT -1.9% / +6.8%, Auto -0.1% / +0.4%, Pharma -0.4% / +1.2%, Metal -1.6% / -0.7%, FMCG -0.5% / +0.5%, Energy -0.6% / -1.4%, Realty -0.6% / -1.9%.

## What past gaps did next (all F&O stocks, about one year, 20723 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5100 | 50% | 64% | +0.03% |
| down 1-2% | 2642 | 52% | 41% | +0.17% |
| down 2-4% | 925 | 43% | 29% | -0.31% |
| down 4+% | 194 | 35% | 13% | -0.64% |
| up 0.5-1% | 7148 | 47% | 69% | -0.02% |
| up 1-2% | 3362 | 51% | 46% | +0.06% |
| up 2-4% | 1027 | 53% | 24% | +0.24% |
| up 4+% | 325 | 39% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-10.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2035.0 | 2070.1 | 1881.0 | 2448.4 | 2.9 | -1% | +2.9% | 1.11 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2437.0 | 2481.7 | 2407.5 | 2630.1 | 2.3 | -2% | +0.5% | 1.48 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4277.0 | 4395.8 | 4003.1 | 5181.3 | 2.9 | -2% | +2.1% | 1.73 | 2026-12-29 |
| MCX | UP | 97 | tight base | no | 4100.0 | 4193.4 | 3836.2 | 4907.6 | 2.5 | -2% | +0.7% | 0.87 | 2026-12-29 |
| KALYANKJIL | UP | 96 | tight base | yes | 710.6 | 728.6 | 646.9 | 892.1 | 2.8 | -3% | +3.0% | 0.85 | 2026-12-29 |
| PNB | UP | 93 | tight base | no | 151.2 | 155.4 | 144.7 | 176.7 | 2.4 | -3% | +3.8% | 1.04 | 2026-12-29 |
| INDHOTEL | UP | 92 | tight base | yes | 903.9 | 936.2 | 877.9 | 1052.8 | 2.8 | -3% | +0.2% | 1.00 | 2026-12-29 |
| KOTAKBANK | UP | 92 | tight base | yes | 510.0 | 538.3 | 499.8 | 615.3 | 3.1 | -5% | -1.4% | 0.87 | 2026-12-29 |
| MOTILALOFS | UP | 91 | tight base | no | 1283.0 | 1294.8 | 1200.7 | 1483.0 | 2.4 | -1% | +2.8% | 1.34 | 2026-12-29 |
| RADICO | UP | 91 | tight base | no | 4680.0 | 4820.2 | 4532.0 | 5396.5 | 2.5 | -3% | +2.1% | 1.08 | 2026-12-29 |
| ICICIBANK | UP | 90 | tight base | yes | 1660.0 | 1689.2 | 1584.9 | 1897.8 | 2.6 | -1% | +1.0% | 0.56 | 2026-12-29 |
| COFORGE | UP | 89 | tight base | yes | 2235.0 | 2291.1 | 1982.0 | 2909.4 | 3.4 | -2% | +8.2% | 0.91 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1591.0 | 1580.8 | 1695.0 | 1352.3 | 2.5 | -54% | -3.4% | 1.25 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | no | 50.7 | 50.4 | 54.4 | 42.5 | 2.3 | -61% | -3.5% | 1.61 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 34.4 | 34.1 | 37.1 | 28.0 | 3.4 | -43% | -3.6% | 1.65 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | yes | 258.0 | 255.2 | 273.8 | 217.9 | 2.9 | -37% | -0.8% | 0.74 | 2026-12-29 |
| SWIGGY | DOWN | 3 | tight base | no | 192.8 | 168.1 | 196.4 | 111.5 | 3.1 | -54% | +6.1% | 0.85 | 2026-12-29 |
| RVNL | DOWN | 4 | tight base | yes | 188.2 | 183.5 | 194.7 | 161.0 | 2.2 | -53% | +0.7% | 1.26 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Information Technology | 13 | -2.0% | +6.6% | +3.7% | 100% |
| 2 | Realty | 6 | -1.0% | -1.6% | +3.3% | 17% |
| 3 | Healthcare | 17 | -0.9% | +0.5% | +3.2% | 59% |
| 4 | Automobile and Auto Components | 16 | -0.3% | +0.5% | +0.2% | 62% |
| 5 | Consumer Services | 9 | -1.3% | +0.2% | +0.2% | 56% |
| 6 | Chemicals | 7 | -0.4% | +0.7% | +0.0% | 57% |
| 7 | Fast Moving Consumer Goods | 14 | -0.8% | -0.6% | -0.3% | 36% |
| 8 | Financial Services | 55 | -0.8% | +0.5% | -0.3% | 56% |
| 9 | Capital Goods | 27 | -0.4% | -1.2% | -2.5% | 30% |
| 10 | Consumer Durables | 10 | -0.8% | -0.3% | -2.7% | 40% |
| 11 | Services | 5 | -0.6% | -0.5% | -3.1% | 40% |
| 12 | Construction Materials | 4 | -0.1% | -1.5% | -5.2% | 25% |
| 13 | Oil Gas & Consumable Fuels | 9 | -0.8% | +1.8% | -5.7% | 56% |
| 14 | Telecommunication | 3 | -0.6% | -0.9% | -7.8% | 0% |
| 15 | Power | 8 | -0.2% | -3.0% | -8.9% | 0% |
| 16 | Metals & Mining | 10 | -2.1% | -0.7% | -9.0% | 10% |
| 17 | Construction | 3 | -0.1% | -0.4% | -10.1% | 33% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| SAGILITY | Information Technology (1) | - | - |
| RELIANCE | Oil Gas & Consumable Fuels (13) | DIXON 0.45 | DIXON -2.7% |
| SWIGGY | Consumer Services (5) | KALYANKJIL 0.48 | KALYANKJIL +0.2% |
| PIDILITIND | Chemicals (6) | - | - |
| APARINDS | Capital Goods (9) | ASTRAL 0.59, ENRIN 0.55, CGPOWER 0.54, BHEL 0.51, GVT&D 0.50 | ASTRAL -1.6%, ENRIN +1.2%, CGPOWER -0.8%, BHEL +0.1%, GVT&D -0.2% |
| VMM | Consumer Services (5) | - | - |
| COROMANDEL | Chemicals (6) | TATAPOWER 0.47 | TATAPOWER +0.3% |
| SAIL | Metals & Mining (16) | JINDALSTEL 0.60, JSWSTEEL 0.55, HINDALCO 0.52, NMDC 0.49, KAYNES 0.48 | JINDALSTEL -2.3%, JSWSTEEL -3.2%, HINDALCO -1.9%, NMDC -1.2%, KAYNES +0.2% |
| MPHASIS | Information Technology (1) | TCS 0.63, INFY 0.57, HCLTECH 0.54, TECHM 0.52, WIPRO 0.47 | TCS -0.8%, INFY -2.0%, HCLTECH -3.0%, TECHM -1.5%, WIPRO -2.1% |
| BIOCON | Healthcare (3) | CHOLAFIN 0.47 | CHOLAFIN -0.1% |
| ZYDUSLIFE | Healthcare (3) | - | - |
| ETERNAL | Consumer Services (5) | - | - |
| INOXWIND | Capital Goods (9) | SUZLON 0.71, COCHINSHIP 0.67, RVNL 0.65, JIOFIN 0.64, NBCC 0.63 | SUZLON -0.4%, COCHINSHIP -1.1%, RVNL -0.1%, JIOFIN -1.4%, NBCC +0.2% |
| UJJIVANSFB | - | SHRIRAMFIN 0.59, AUBANK 0.52, BANDHANBNK 0.49, DELHIVERY 0.47 | SHRIRAMFIN -1.6%, AUBANK -1.8%, BANDHANBNK -2.2%, DELHIVERY -0.6% |
| BDL | Capital Goods (9) | MAZDOCK 0.76, RVNL 0.69, HAL 0.66, COCHINSHIP 0.62, HINDZINC 0.60 | MAZDOCK -1.5%, RVNL -0.1%, HAL +0.7%, COCHINSHIP -1.1%, HINDZINC -2.7% |
| MAHABANK | Financial Services (8) | BANKINDIA 0.59, CANBK 0.53, PNB 0.50, CONCOR 0.46 | BANKINDIA -1.7%, CANBK -0.1%, PNB -1.5%, CONCOR -0.4% |
| ATHERENERG | Automobile and Auto Components (4) | POLYCAB 0.54, ENRIN 0.50, GVT&D 0.47, ABB 0.46, ADANIGREEN 0.45 | POLYCAB -1.2%, ENRIN +1.2%, GVT&D -0.2%, ABB +1.8%, ADANIGREEN -0.1% |
| ANANDRATHI | Financial Services (8) | - | - |
| ACUTAAS | Healthcare (3) | SONACOMS 0.46 | SONACOMS -1.0% |
| MCX | Financial Services (8) | BSE 0.50, ANGELONE 0.46 | BSE -1.8%, ANGELONE -0.6% |
| KALYANKJIL | Consumer Durables (10) | SWIGGY 0.48, KEI 0.47 | SWIGGY +5.8%, KEI -2.0% |
| PNB | Financial Services (8) | CANBK 0.79, BANKINDIA 0.76, UNIONBANK 0.72, BANKBARODA 0.70, INDIANB 0.63 | CANBK -0.1%, BANKINDIA -1.7%, UNIONBANK +1.4%, BANKBARODA +0.1%, INDIANB -0.2% |
| INDHOTEL | Consumer Services (5) | - | - |
| KOTAKBANK | Financial Services (8) | - | - |
| MOTILALOFS | Financial Services (8) | NAM-INDIA 0.65, 360ONE 0.62, CAMS 0.61, ANGELONE 0.53, CHOLAFIN 0.50 | NAM-INDIA -0.5%, 360ONE -1.6%, CAMS -0.3%, ANGELONE -0.6%, CHOLAFIN -0.1% |
| RADICO | Fast Moving Consumer Goods (7) | VBL 0.58 | VBL -2.6% |
| ICICIBANK | Financial Services (8) | - | - |
| COFORGE | Information Technology (1) | PERSISTENT 0.66 | PERSISTENT -2.1% |
| PIIND | Chemicals (6) | CUMMINSIND 0.69, BHARATFORG 0.64, SUPREMEIND 0.47 | CUMMINSIND -1.6%, BHARATFORG +0.3%, SUPREMEIND -2.1% |
| SUZLON | Capital Goods (9) | INOXWIND 0.71, RVNL 0.64, IRFC 0.62, UPL 0.59, BHEL 0.59 | INOXWIND -1.3%, RVNL -0.1%, IRFC -0.1%, UPL -0.4%, BHEL +0.1% |
| TMPV | Automobile and Auto Components (4) | - | - |
| RVNL | Construction (17) | IRFC 0.77, BDL 0.69, HINDZINC 0.68, INOXWIND 0.65, SUZLON 0.64 | IRFC -0.1%, BDL +0.6%, HINDZINC -2.7%, INOXWIND -1.3%, SUZLON -0.4% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAGILITY | 44.6 | -4.9% | -1.7 | 1.3x | 0.10 | +1.4% | +1.6% | 3.1% | +19% short build-up | -0.2% | 2.1% | -18% | mixed |
| RELIANCE | 1278.8 | -3.5% | -1.5 | 1.2x | 0.08 | -4.3% | -4.2% | 2.4% | +2% | -0.6% | 1.6% | -21% | mixed 20d-down |
| SWIGGY | 192.8 | +5.8% | +1.1 | 3.5x | 0.75 | +6.1% | +2.0% | 4.8% | +3% long build-up | -0.5% | 2.9% | -54% | mixed |
| PIDILITIND | 1599.8 | +2.5% | +1.1 | 2.1x | 0.67 | +0.7% | +1.6% | 2.4% | +2% | -0.5% | 1.6% | -6% | up |
| APARINDS | 15272.0 | -3.5% | -0.9 | 0.9x | 0.10 | -2.7% | +7.5% | 3.7% | +13% short build-up | +0.1% | 3.0% | -21% | mixed |
| VMM | 84.2 | -3.1% | -0.9 | 1.5x | 0.06 | -7.3% | -13.0% | 3.4% | +4% short build-up | -0.5% | 10.3% | -40% | down 20d-down |
| COROMANDEL | 2028.3 | +2.1% | +0.9 | 1.1x | 1.00 | +3.5% | +1.9% | 2.5% | +4% long build-up | -0.4% | 5.9% | -19% | up |
| SAIL | 158.7 | -2.2% | -0.8 | 10.3x | 0.90 | -0.8% | -9.5% | 2.7% | +44% short build-up | -0.5% | 2.0% | -24% | down |
| MPHASIS | 2459.0 | -2.6% | -0.7 | 3.8x | 0.56 | +3.3% | +2.9% | 3.7% | +20% short build-up | -0.2% | 2.1% | -17% | up NR7 |
| BIOCON | 401.3 | +1.7% | +0.7 | 2.7x | 0.60 | +5.9% | +9.0% | 2.5% | +1% | -0.4% | 1.7% | -10% | up 20d-up |
| ZYDUSLIFE | 1249.0 | +1.5% | +0.6 | 1.4x | 0.80 | +3.6% | +4.1% | 2.5% | +2% | -0.2% | 1.7% | -1% | up 20d-up |
| ETERNAL | 406.6 | +1.1% | +0.4 | 1.5x | 0.58 | +8.2% | +12.6% | 2.7% | +2% | -0.6% | 1.9% | -1% | up 20d-up |
| INOXWIND | 50.7 | -1.3% | -0.4 | 0.9x | 0.03 | -3.5% | -23.1% | 3.3% | +0% | -0.6% | 3.3% | -61% | down 20d-down |
| UJJIVANSFB | 52.2 | -1.0% | -0.2 | 1.4x | 0.10 | -4.4% | -14.2% | 3.9% | +4% short build-up | -0.3% | 2.8% | -29% | down 20d-down |
| BDL | 1133.9 | +0.6% | +0.2 | 2.6x | 0.11 | +0.1% | +3.1% | 2.8% | +6% long build-up | -0.4% | 2.4% | -29% | up |
| MAHABANK | 105.4 | -0.2% | -0.1 | 0.9x | 0.41 | +8.0% | +16.9% | 3.6% | +8% short build-up | -0.5% | 2.5% | -2% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 192.8 | +5.8% | +1.1 | 3.5x | 0.75 | +6.1% | +2.0% | 4.8% | +3% long build-up | -0.5% | 2.9% | -54% | mixed |
| PIDILITIND | 1599.8 | +2.5% | +1.1 | 2.1x | 0.67 | +0.7% | +1.6% | 2.4% | +2% | -0.5% | 1.6% | -6% | up |
| COROMANDEL | 2028.3 | +2.1% | +0.9 | 1.1x | 1.00 | +3.5% | +1.9% | 2.5% | +4% long build-up | -0.4% | 5.9% | -19% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAGILITY | 44.6 | -4.9% | -1.7 | 1.3x | 0.10 | +1.4% | +1.6% | 3.1% | +19% short build-up | -0.2% | 2.1% | -18% | mixed |
| RELIANCE | 1278.8 | -3.5% | -1.5 | 1.2x | 0.08 | -4.3% | -4.2% | 2.4% | +2% | -0.6% | 1.6% | -21% | mixed 20d-down |
| JSWSTEEL | 1315.0 | -3.2% | -1.5 | 0.6x | 0.08 | -0.2% | -2.8% | 2.2% | +1% | -0.5% | - | -4% | mixed |
| NYKAA | 370.1 | -3.0% | -1.1 | 0.8x | 0.00 | +1.4% | +3.7% | 2.7% | +2% | -0.4% | - | -4% | up |
| HINDZINC | 541.0 | -2.7% | -1.0 | 0.7x | 0.03 | -1.0% | -6.6% | 2.7% | +5% short build-up | -0.3% | - | -26% | mixed |
| AMBER | 6780.0 | -2.7% | -1.0 | 0.3x | 0.00 | +0.1% | +9.4% | 2.9% | +6% short build-up | -0.4% | - | -24% | up |
| VBL | 421.7 | -2.6% | -1.0 | 0.9x | 0.15 | -1.3% | -2.8% | 2.8% | +2% | -0.5% | - | -24% | mixed |
| APARINDS | 15272.0 | -3.5% | -0.9 | 0.9x | 0.10 | -2.7% | +7.5% | 3.7% | +13% short build-up | +0.1% | 3.0% | -21% | mixed |
| VMM | 84.2 | -3.1% | -0.9 | 1.5x | 0.06 | -7.3% | -13.0% | 3.4% | +4% short build-up | -0.5% | 10.3% | -40% | down 20d-down |
| HCLTECH | 1556.5 | -3.0% | -0.9 | 1.0x | 0.00 | +12.9% | +11.6% | 3.4% | +4% short build-up | -0.3% | - | -13% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAIL | 158.7 | -2.2% | -0.8 | 10.3x | 0.90 | -0.8% | -9.5% | 2.7% | +44% short build-up | -0.5% | 2.0% | -24% | down |
| JSWENERGY | 478.3 | -1.4% | -0.5 | 7.3x | 0.08 | -4.5% | -7.9% | 3.1% | +5% short build-up | -0.2% | - | -23% | mixed |
| MPHASIS | 2459.0 | -2.6% | -0.7 | 3.8x | 0.56 | +3.3% | +2.9% | 3.7% | +20% short build-up | -0.2% | 2.1% | -17% | up NR7 |
| SWIGGY | 192.8 | +5.8% | +1.1 | 3.5x | 0.75 | +6.1% | +2.0% | 4.8% | +3% long build-up | -0.5% | 2.9% | -54% | mixed |
| UNITDSPR | 1440.0 | -0.7% | -0.3 | 3.0x | 0.10 | -0.7% | +2.1% | 2.2% | +3% | -0.4% | - | -8% | mixed |
| ADANIPORTS | 1882.8 | -1.4% | -0.6 | 2.7x | 0.02 | -2.0% | -1.3% | 2.2% | +0% | -0.3% | - | -5% | mixed |
| BIOCON | 401.3 | +1.7% | +0.7 | 2.7x | 0.60 | +5.9% | +9.0% | 2.5% | +1% | -0.4% | 1.7% | -10% | up 20d-up |
| BDL | 1133.9 | +0.6% | +0.2 | 2.6x | 0.11 | +0.1% | +3.1% | 2.8% | +6% long build-up | -0.4% | 2.4% | -29% | up |
| SBICARD | 556.9 | -2.3% | -0.8 | 2.6x | 0.11 | -0.9% | -4.8% | 2.8% | +3% short build-up | -0.6% | - | -39% | mixed |
| MOTHERSON | 165.0 | -2.8% | -0.8 | 2.4x | 0.02 | -1.3% | -2.8% | 3.5% | +6% short build-up | -0.6% | - | -5% | mixed |
| RBLBANK | 412.4 | -0.8% | -0.3 | 2.4x | 0.16 | +5.8% | +6.3% | 3.2% | -0% | -0.3% | - | -4% | up |
| PIDILITIND | 1599.8 | +2.5% | +1.1 | 2.1x | 0.67 | +0.7% | +1.6% | 2.4% | +2% | -0.5% | 1.6% | -6% | up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BIOCON | 401.3 | +1.7% | +0.7 | 2.7x | 0.60 | +5.9% | +9.0% | 2.5% | +1% | -0.4% | 1.7% | -10% | up 20d-up |
| ETERNAL | 406.6 | +1.1% | +0.4 | 1.5x | 0.58 | +8.2% | +12.6% | 2.7% | +2% | -0.6% | 1.9% | -1% | up 20d-up |
| ZYDUSLIFE | 1249.0 | +1.5% | +0.6 | 1.4x | 0.80 | +3.6% | +4.1% | 2.5% | +2% | -0.2% | 1.7% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VMM | 84.2 | -3.1% | -0.9 | 1.5x | 0.06 | -7.3% | -13.0% | 3.4% | +4% short build-up | -0.5% | 10.3% | -40% | down 20d-down |
| SUPREMEIND | 3060.0 | -2.1% | -0.9 | 1.4x | 0.18 | -5.2% | -7.8% | 2.5% | +3% | -0.3% | - | -25% | down 20d-down |
| UJJIVANSFB | 52.2 | -1.0% | -0.2 | 1.4x | 0.10 | -4.4% | -14.2% | 3.9% | +4% short build-up | -0.3% | 2.8% | -29% | down 20d-down |
| BHARTIARTL | 2000.0 | -1.5% | -0.7 | 1.2x | 0.24 | -2.6% | -5.2% | 2.4% | -0% | -0.5% | - | -8% | mixed 20d-down |
| RELIANCE | 1278.8 | -3.5% | -1.5 | 1.2x | 0.08 | -4.3% | -4.2% | 2.4% | +2% | -0.6% | 1.6% | -21% | mixed 20d-down |
| DIXON | 12550.0 | -2.7% | -0.7 | 1.2x | 0.00 | -4.9% | -2.7% | 4.1% | +6% short build-up | -0.3% | - | -16% | mixed 20d-down |
| INOXWIND | 50.7 | -1.3% | -0.4 | 0.9x | 0.03 | -3.5% | -23.1% | 3.3% | +0% | -0.6% | 3.3% | -61% | down 20d-down |
| SUZLON | 34.4 | -0.4% | -0.1 | 0.8x | 0.25 | -3.6% | -11.6% | 2.6% | +1% | -0.6% | 2.2% | -43% | down 20d-down |
| JIOFIN | 212.7 | -1.4% | -0.7 | 0.7x | 0.00 | -2.5% | -7.8% | 2.2% | +1% | -0.6% | - | -31% | mixed 20d-down |
| CUB | 210.1 | -3.0% | -0.6 | 0.6x | 0.07 | -6.8% | -8.9% | 5.3% | +4% short build-up | -0.3% | - | -17% | mixed 20d-down NR7 |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RADICO | 4680.0 | +1.2% | +0.5 | 1.0x | 0.52 | +2.1% | +5.4% | 2.5% | +8% long build-up | -0.5% | 2.0% | -3% | up |
| ADANIPOWER | 189.5 | +2.0% | +0.6 | 1.0x | 0.42 | -5.2% | -8.9% | 3.5% | +6% long build-up | -0.5% | - | -25% | mixed |
| BDL | 1133.9 | +0.6% | +0.2 | 2.6x | 0.11 | +0.1% | +3.1% | 2.8% | +6% long build-up | -0.4% | 2.4% | -29% | up |
| BHARATFORG | 1894.5 | +0.3% | +0.1 | 0.5x | 0.19 | +3.5% | +8.3% | 3.4% | +6% long build-up | -0.4% | - | -17% | mixed NR7 |
| MARUTI | 13659.0 | +1.2% | +0.5 | 0.6x | 0.53 | +0.5% | +3.6% | 2.2% | +5% long build-up | -0.5% | - | -21% | up |
| ABB | 7419.0 | +1.8% | +0.8 | 0.8x | 0.51 | -0.3% | +6.5% | 2.2% | +4% long build-up | -0.3% | - | -6% | up |
| CIPLA | 1492.0 | +0.3% | +0.2 | 0.8x | 0.39 | +1.9% | +5.1% | 2.1% | +4% long build-up | -0.2% | - | -3% | up NR7 |
| COROMANDEL | 2028.3 | +2.1% | +0.9 | 1.1x | 1.00 | +3.5% | +1.9% | 2.5% | +4% long build-up | -0.4% | 5.9% | -19% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAIL | 158.7 | -2.2% | -0.8 | 10.3x | 0.90 | -0.8% | -9.5% | 2.7% | +44% short build-up | -0.5% | 2.0% | -24% | down |
| MPHASIS | 2459.0 | -2.6% | -0.7 | 3.8x | 0.56 | +3.3% | +2.9% | 3.7% | +20% short build-up | -0.2% | 2.1% | -17% | up NR7 |
| SAGILITY | 44.6 | -4.9% | -1.7 | 1.3x | 0.10 | +1.4% | +1.6% | 3.1% | +19% short build-up | -0.2% | 2.1% | -18% | mixed |
| ACUTAAS | 4277.0 | -1.7% | -0.5 | 0.7x | 0.23 | +2.1% | +9.2% | 3.2% | +14% short build-up | -0.2% | 3.0% | -2% | up |
| APARINDS | 15272.0 | -3.5% | -0.9 | 0.9x | 0.10 | -2.7% | +7.5% | 3.7% | +13% short build-up | +0.1% | 3.0% | -21% | mixed |
| TATAELXSI | 4034.2 | -3.5% | -0.9 | 1.6x | 0.21 | +7.8% | +4.4% | 4.0% | +9% short build-up | -0.4% | - | -32% | up |
| MAHABANK | 105.4 | -0.2% | -0.1 | 0.9x | 0.41 | +8.0% | +16.9% | 3.6% | +8% short build-up | -0.5% | 2.5% | -2% | up |
| COFORGE | 2235.0 | -1.9% | -0.5 | 0.5x | 0.40 | +8.2% | +10.8% | 4.1% | +7% short build-up | -0.2% | 2.1% | -2% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POLICYBZR | 1226.5 | -0.3% | -0.1 | 0.7x | 0.27 | +1.8% | +25.7% | 4.2% | +3% | -0.7% | - | -38% | up |
| FORCEMOT | 24215.0 | +0.6% | +0.2 | 1.0x | 0.37 | +5.7% | +21.9% | 3.6% | +2% | -0.4% | - | -8% | up |
| NAVINFLUOR | 11450.0 | -0.5% | -0.2 | 0.5x | 0.31 | +6.2% | +18.5% | 2.9% | -2% | +0.0% | - | -3% | up |
| BANKINDIA | 178.4 | -1.7% | -0.5 | 0.6x | 0.00 | +10.8% | +18.5% | 3.6% | +3% | -0.3% | - | -3% | up |
| MAHABANK | 105.4 | -0.2% | -0.1 | 0.9x | 0.41 | +8.0% | +16.9% | 3.6% | +8% short build-up | -0.5% | 2.5% | -2% | up |
| ENRIN | 3414.0 | +1.2% | +0.3 | 0.6x | 0.70 | -0.1% | +15.2% | 3.9% | +1% | -0.1% | - | -14% | up |
| MAXHEALTH | 1064.0 | -1.4% | -0.5 | 0.2x | 0.34 | -4.1% | +14.6% | 3.0% | +0% | -0.3% | - | -9% | up NR7 |
| ANGELONE | 386.5 | -0.6% | -0.2 | 0.3x | 0.50 | -1.8% | +14.2% | 4.0% | +1% | -0.6% | - | -4% | up NR7 |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1613.0 | -0.1% | -0.0 | 0.2x | 0.27 | +2.4% | -26.6% | 6.8% | +0% | -0.5% | - | -30% | down |
| INOXWIND | 50.7 | -1.3% | -0.4 | 0.9x | 0.03 | -3.5% | -23.1% | 3.3% | +0% | -0.6% | 3.3% | -61% | down 20d-down |
| KAYNES | 2720.0 | +0.2% | +0.1 | 0.2x | 0.42 | -7.5% | -19.6% | 3.6% | -0% | -0.2% | - | -49% | down NR7 |
| MANAPPURAM | 265.5 | -2.1% | -0.6 | 0.6x | 0.41 | +0.2% | -17.0% | 3.8% | -0% | -0.4% | - | -30% | down |
| ADANIGREEN | 1185.0 | -0.1% | -0.0 | 0.7x | 0.47 | -3.2% | -15.5% | 3.7% | +4% short build-up | -0.5% | - | -27% | mixed |
| ASHOKLEY | 148.8 | -0.7% | -0.3 | 0.6x | 0.03 | -1.0% | -14.4% | 2.8% | +1% | -0.7% | - | -31% | mixed |
| TATASTEEL | 162.2 | -1.0% | -0.3 | 0.6x | 0.30 | +0.7% | -14.3% | 2.9% | +1% | -0.5% | - | -28% | down |
| UJJIVANSFB | 52.2 | -1.0% | -0.2 | 1.4x | 0.10 | -4.4% | -14.2% | 3.9% | +4% short build-up | -0.3% | 2.8% | -29% | down 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MOTILALOFS | 1283.0 | +0.3% | +0.1 | 0.7x | 0.95 | +2.8% | +10.9% | 3.0% | +3% long build-up | -0.5% | 2.5% | -1% | up |
| GAIL | 201.4 | +1.4% | +0.6 | 1.6x | 0.76 | +6.0% | +6.0% | 2.3% | +0% | -0.3% | - | -1% | up NR7 |
| ETERNAL | 406.6 | +1.1% | +0.4 | 1.5x | 0.58 | +8.2% | +12.6% | 2.7% | +2% | -0.6% | 1.9% | -1% | up 20d-up |
| MARICO | 938.5 | +1.1% | +0.6 | 1.4x | 0.92 | -0.1% | +1.5% | 1.9% | +2% | -0.3% | - | -1% | up NR7 |
| EICHERMOT | 8252.0 | +0.3% | +0.1 | 0.3x | 0.78 | +1.0% | +8.7% | 2.0% | +2% | -0.4% | - | -1% | up NR7 |
| LAURUSLABS | 2740.0 | +0.9% | +0.3 | 0.6x | 0.59 | +7.3% | +12.8% | 2.9% | -0% | -0.2% | - | -1% | up NR7 |
| ATHERENERG | 2035.0 | +1.4% | +0.4 | 0.7x | 0.68 | +2.9% | +8.9% | 3.2% | +1% | -0.3% | 2.8% | -1% | up |
| ZYDUSLIFE | 1249.0 | +1.5% | +0.6 | 1.4x | 0.80 | +3.6% | +4.1% | 2.5% | +2% | -0.2% | 1.7% | -1% | up 20d-up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

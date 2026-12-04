# F&O momentum data for 2026-12-04

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-03).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25648.5, last day -0.08%, 5 days -0.91%. Regime: **chop** (10-day efficiency 0.15, against 20/50-day averages: up).
- India VIX: 15.31.
- Momentum crash risk: **normal** (Nifty -1.9% from its 20-day high, above its 50-day average; VIX 1.00 times its 60-day median).
- Expected index gap: -0.12% (GIFT Nifty 25750.5 against the Nifty futures close 25781.1; GIFT's own change -0.66%). An estimate, not the open.
- Overnight: brent -3.04%, nasdaq -0.26%, spx -0.39%, usdinr -0.10%.
- Flows (units as Upstox reports them): FII cash net -1096 (2026-12-03); DII cash net +18 (2026-12-03); FII index futures 22% long; FII stock futures 58% long.
- Sector indices, last session and 5 sessions: Bank -0.8% / -0.4%, Financials -0.1% / -0.4%, IT -0.8% / -3.3%, Auto -0.2% / -1.7%, Pharma +0.9% / +2.8%, Metal -0.6% / +0.9%, FMCG -0.2% / -1.8%, Energy +0.3% / +1.0%, Realty -0.5% / -1.9%.

## What past gaps did next (all F&O stocks, about one year, 20679 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5079 | 50% | 64% | +0.03% |
| down 1-2% | 2633 | 52% | 41% | +0.17% |
| down 2-4% | 923 | 43% | 29% | -0.30% |
| down 4+% | 192 | 35% | 14% | -0.63% |
| up 0.5-1% | 7151 | 46% | 70% | -0.04% |
| up 1-2% | 3355 | 50% | 46% | +0.06% |
| up 2-4% | 1023 | 53% | 24% | +0.24% |
| up 4+% | 323 | 39% | 9% | -0.52% |

Futures open interest source: end-of-day snapshot of 2026-12-03.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 1978.0 | 2009.4 | 1861.0 | 2306.3 | 2.2 | -2% | +3.8% | 1.02 | 2026-12-29 |
| NAVINFLUOR | UP | 98 | tight base | no | 10785.0 | 10942.9 | 9813.0 | 13202.6 | 3.4 | -1% | +5.0% | 1.12 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1878.4 | 1884.2 | 1778.0 | 2096.5 | 2.5 | -0% | +3.7% | 0.85 | 2026-12-29 |
| KALYANKJIL | UP | 95 | tight base | no | 690.0 | 725.6 | 617.0 | 942.9 | 3.4 | -5% | +7.8% | 0.70 | 2026-12-29 |
| KOTAKBANK | UP | 94 | tight base | yes | 517.4 | 526.3 | 492.0 | 595.0 | 3.0 | -1% | +1.4% | 0.92 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | no | 365.0 | 369.7 | 349.3 | 410.6 | 2.3 | -1% | +3.4% | 1.14 | 2026-12-29 |
| PAYTM | UP | 94 | tight base | no | 1762.0 | 1856.7 | 1664.3 | 2241.5 | 2.7 | -10% | -0.4% | 0.73 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 901.9 | 928.0 | 875.0 | 1033.8 | 2.4 | -3% | +1.7% | 0.94 | 2026-12-29 |
| ICICIBANK | UP | 92 | tight base | no | 1643.0 | 1689.1 | 1584.9 | 1897.4 | 2.6 | -2% | +2.0% | 0.48 | 2026-12-29 |
| ETERNAL | UP | 92 | tight base | no | 375.9 | 383.0 | 356.5 | 436.1 | 2.6 | -2% | +2.2% | 0.92 | 2026-12-29 |
| MAHABANK | UP | 91 | tight base | no | 97.7 | 101.8 | 93.8 | 117.6 | 2.4 | -4% | +3.7% | 0.97 | 2026-12-29 |
| RADICO | UP | 90 | tight base | no | 4585.0 | 4820.0 | 4500.1 | 5459.9 | 2.8 | -5% | -1.8% | 1.05 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1646.4 | 1564.0 | 1695.0 | 1302.0 | 3.0 | -52% | +3.5% | 0.45 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | yes | 52.5 | 52.0 | 58.6 | 38.9 | 2.9 | -62% | -0.9% | 1.23 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 35.7 | 34.8 | 37.4 | 29.6 | 2.5 | -41% | -1.7% | 1.41 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 260.1 | 250.6 | 273.8 | 204.1 | 2.5 | -36% | -0.7% | 0.64 | 2026-12-29 |
| SWIGGY | DOWN | 2 | tight base | no | 181.8 | 175.4 | 196.0 | 134.2 | 2.6 | -57% | -0.6% | 0.83 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | no | 186.9 | 183.4 | 195.9 | 158.2 | 2.0 | -53% | -0.1% | 1.12 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | -0.8% | -1.8% | +4.1% | 17% |
| 2 | Healthcare | 17 | +1.3% | +1.9% | +2.1% | 94% |
| 3 | Financial Services | 55 | -0.5% | -1.5% | +0.0% | 24% |
| 4 | Chemicals | 7 | +1.2% | +3.5% | -0.4% | 86% |
| 5 | Consumer Durables | 10 | +0.4% | -0.2% | -0.6% | 40% |
| 6 | Services | 5 | +0.5% | -0.4% | -1.0% | 40% |
| 7 | Automobile and Auto Components | 16 | +0.2% | +0.7% | -2.2% | 50% |
| 8 | Fast Moving Consumer Goods | 14 | -0.0% | -2.4% | -3.0% | 14% |
| 9 | Consumer Services | 9 | -0.1% | +1.1% | -4.4% | 56% |
| 10 | Construction Materials | 4 | -1.2% | -4.1% | -5.9% | 0% |
| 11 | Oil Gas & Consumable Fuels | 9 | +0.3% | +0.2% | -7.1% | 56% |
| 12 | Information Technology | 13 | -1.1% | -3.0% | -7.2% | 15% |
| 13 | Power | 8 | +0.4% | +0.2% | -8.5% | 50% |
| 14 | Capital Goods | 27 | +0.4% | +5.8% | -8.9% | 85% |
| 15 | Construction | 3 | -0.1% | -0.1% | -9.3% | 0% |
| 16 | Telecommunication | 3 | +0.2% | -0.4% | -9.5% | 33% |
| 17 | Metals & Mining | 10 | -0.5% | +0.6% | -10.6% | 60% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| CROMPTON | Consumer Durables (5) | HAVELLS 0.53 | HAVELLS +0.8% |
| KARURVYSYA | Financial Services (3) | CONCOR 0.49, MAHABANK 0.49 | CONCOR -1.6%, MAHABANK -1.9% |
| UNOMINDA | Automobile and Auto Components (7) | GMRAIRPORT 0.53, VEDL 0.51, CONCOR 0.50, SBICARD 0.50, HINDZINC 0.49 | GMRAIRPORT +1.9%, VEDL +0.1%, CONCOR -1.6%, SBICARD -2.8%, HINDZINC +0.4% |
| FORTIS | Healthcare (2) | MAXHEALTH 0.64, APOLLOHOSP 0.47 | MAXHEALTH +5.9%, APOLLOHOSP +3.0% |
| KAYNES | Capital Goods (14) | SAIL 0.48, PREMIERENE 0.46 | SAIL -1.0%, PREMIERENE +0.4% |
| BIOCON | Healthcare (2) | - | - |
| AUROPHARMA | Healthcare (2) | DIVISLAB 0.50, SONACOMS 0.49, UNOMINDA 0.47, LAURUSLABS 0.46 | DIVISLAB +1.9%, SONACOMS +3.2%, UNOMINDA +3.6%, LAURUSLABS -0.7% |
| SONACOMS | Automobile and Auto Components (7) | AUROPHARMA 0.49, NHPC 0.47, MOTHERSON 0.47, DIVISLAB 0.47, NAVINFLUOR 0.45 | AUROPHARMA +2.6%, NHPC +0.8%, MOTHERSON -0.2%, DIVISLAB +1.9%, NAVINFLUOR -1.1% |
| CUB | Financial Services (3) | BANKINDIA 0.52 | BANKINDIA -2.4% |
| DRREDDY | Healthcare (2) | - | - |
| APOLLOHOSP | Healthcare (2) | MAXHEALTH 0.60, FORTIS 0.47 | MAXHEALTH +5.9%, FORTIS +8.3% |
| APARINDS | Capital Goods (14) | ASTRAL 0.57, BEL 0.56, ENRIN 0.55, CGPOWER 0.53, BHEL 0.50 | ASTRAL +0.6%, BEL +1.6%, ENRIN +3.0%, CGPOWER +1.3%, BHEL -0.2% |
| UJJIVANSFB | - | SHRIRAMFIN 0.60, AUBANK 0.50, BANDHANBNK 0.49 | SHRIRAMFIN -0.5%, AUBANK -1.4%, BANDHANBNK -2.4% |
| CIPLA | Healthcare (2) | - | - |
| MCX | Financial Services (3) | BSE 0.47 | BSE +2.7% |
| ENRIN | Capital Goods (14) | GVT&D 0.72, CGPOWER 0.69, SIEMENS 0.68, POWERINDIA 0.67, BHEL 0.60 | GVT&D +1.3%, CGPOWER +1.3%, SIEMENS +0.4%, POWERINDIA +1.3%, BHEL -0.2% |
| ANGELONE | Financial Services (3) | CDSL 0.53, MOTILALOFS 0.53, BSE 0.53, 360ONE 0.49, CAMS 0.48 | CDSL +0.4%, MOTILALOFS +2.4%, BSE +2.7%, 360ONE -0.7%, CAMS +0.0% |
| CONCOR | Services (6) | RVNL 0.53, GODFRYPHLP 0.51, UNOMINDA 0.50, IRFC 0.49, KARURVYSYA 0.49 | RVNL -0.3%, GODFRYPHLP -1.5%, UNOMINDA +3.6%, IRFC -0.9%, KARURVYSYA -5.9% |
| ACUTAAS | Healthcare (2) | ATHERENERG 0.47 | ATHERENERG +1.4% |
| NAVINFLUOR | Chemicals (4) | FORCEMOT 0.51, LODHA 0.46, TRENT 0.46, SONACOMS 0.45 | FORCEMOT +0.9%, LODHA -0.3%, TRENT -0.1%, SONACOMS +3.2% |
| SRF | Chemicals (4) | ABB 0.48, DIXON 0.47, NBCC 0.47 | ABB -0.1%, DIXON +0.1%, NBCC -0.1% |
| FORCEMOT | Automobile and Auto Components (7) | NAVINFLUOR 0.51 | NAVINFLUOR -1.1% |
| ATHERENERG | Automobile and Auto Components (7) | POLYCAB 0.49, ACUTAAS 0.47, ENRIN 0.46 | POLYCAB -0.4%, ACUTAAS +1.3%, ENRIN +3.0% |
| KALYANKJIL | Consumer Durables (5) | SWIGGY 0.48, KEI 0.47 | SWIGGY -5.8%, KEI -0.6% |
| KOTAKBANK | Financial Services (3) | - | - |
| NYKAA | Consumer Services (9) | POLYCAB 0.49, GVT&D 0.47, PREMIERENE 0.45 | POLYCAB -0.4%, GVT&D +1.3%, PREMIERENE +0.4% |
| PAYTM | Financial Services (3) | - | - |
| INDHOTEL | Consumer Services (9) | - | - |
| ICICIBANK | Financial Services (3) | - | - |
| ETERNAL | Consumer Services (9) | - | - |
| MAHABANK | Financial Services (3) | BANKINDIA 0.61, CANBK 0.53, PNB 0.51, UNIONBANK 0.50, KARURVYSYA 0.49 | BANKINDIA -2.4%, CANBK -1.9%, PNB -2.8%, UNIONBANK -2.2%, KARURVYSYA -5.9% |
| RADICO | Fast Moving Consumer Goods (8) | VBL 0.56, LODHA 0.47, GODFRYPHLP 0.47, SUPREMEIND 0.45 | VBL +0.4%, LODHA -0.3%, GODFRYPHLP -1.5%, SUPREMEIND -0.5% |
| PIIND | Chemicals (4) | CUMMINSIND 0.70, BHARATFORG 0.64, SUPREMEIND 0.46 | CUMMINSIND +1.3%, BHARATFORG +2.1%, SUPREMEIND -0.5% |
| INOXWIND | Capital Goods (14) | SUZLON 0.72, RVNL 0.63, JIOFIN 0.62, HINDZINC 0.59, NBCC 0.59 | SUZLON +0.1%, RVNL -0.3%, JIOFIN -0.6%, HINDZINC +0.4%, NBCC -0.1% |
| SUZLON | Capital Goods (14) | INOXWIND 0.72, RVNL 0.63, IRFC 0.62, UPL 0.57, BHEL 0.57 | INOXWIND -1.5%, RVNL -0.3%, IRFC -0.9%, UPL +1.4%, BHEL -0.2% |
| TMPV | Automobile and Auto Components (7) | - | - |
| SWIGGY | Consumer Services (9) | KALYANKJIL 0.48 | KALYANKJIL -3.0% |
| RVNL | Construction (15) | IRFC 0.77, HINDZINC 0.70, BDL 0.68, INOXWIND 0.63, SUZLON 0.63 | IRFC -0.9%, HINDZINC +0.4%, BDL +0.5%, INOXWIND -1.5%, SUZLON +0.1% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CROMPTON | 193.6 | -8.6% | -2.5 | 7.4x | 0.05 | -10.2% | -5.0% | 3.7% | +14% short build-up | -0.1% | 2.4% | -38% | mixed 20d-down |
| KARURVYSYA | 332.0 | -5.9% | -1.5 | 2.6x | 0.12 | -10.3% | -3.5% | 4.2% | +18% short build-up | -0.0% | 2.5% | -17% | mixed 20d-down |
| UNOMINDA | 1430.0 | +3.6% | +1.2 | 2.4x | 0.73 | +2.9% | +19.5% | 2.8% | +10% long build-up | -0.2% | 2.1% | -1% | up 20d-up |
| FORTIS | 872.8 | +8.3% | +2.6 | 5.3x | 0.89 | +5.7% | +10.4% | 3.0% | +2% | -0.1% | 2.0% | -14% | up 20d-up |
| KAYNES | 2940.0 | +8.7% | +1.6 | 3.2x | 0.89 | +8.8% | -11.7% | 4.9% | -3% short covering | -0.1% | 3.0% | -50% | down |
| BIOCON | 378.8 | +3.7% | +1.5 | 1.9x | 0.88 | +3.8% | +10.0% | 2.4% | -0% | -0.1% | 1.8% | -15% | up 20d-up |
| AUROPHARMA | 1878.4 | +2.6% | +1.2 | 1.3x | 0.97 | +3.7% | +10.2% | 2.2% | +2% | -0.1% | 1.6% | -0% | up 20d-up |
| SONACOMS | 969.0 | +3.2% | +1.1 | 1.1x | 1.00 | +9.9% | +8.4% | 2.7% | +2% | -0.1% | 1.9% | +0% | up 20d-up |
| CUB | 225.4 | -4.8% | -1.1 | 2.2x | 0.24 | -5.7% | +5.6% | 4.4% | +18% short build-up | -0.1% | 2.9% | -11% | mixed |
| DRREDDY | 1405.0 | +2.9% | +1.5 | 1.6x | 1.00 | +0.9% | +2.3% | 1.9% | -1% | -0.0% | 1.4% | -1% | up |
| APOLLOHOSP | 9384.0 | +3.0% | +1.3 | 0.7x | 1.00 | +1.8% | +9.1% | 2.2% | +2% | -0.1% | 1.6% | -0% | up |
| APARINDS | 15701.0 | +4.6% | +1.3 | 1.7x | 0.96 | +10.6% | -1.9% | 3.4% | +30% long build-up | +0.0% | 2.9% | -18% | mixed |
| UJJIVANSFB | 54.6 | -4.5% | -1.2 | 1.3x | 0.04 | -4.0% | -3.7% | 3.9% | +1% | -0.1% | 2.7% | -26% | down 20d-down |
| CIPLA | 1464.0 | +2.1% | +1.0 | 2.8x | 0.83 | +1.0% | +4.4% | 2.0% | +6% long build-up | -0.1% | 1.4% | -5% | up |
| MCX | 4070.0 | +3.6% | +0.9 | 0.9x | 0.86 | +6.1% | +22.8% | 3.8% | +6% long build-up | -0.1% | 2.3% | -1% | up |
| ENRIN | 3418.0 | +3.0% | +0.7 | 1.8x | 0.57 | +11.8% | +15.4% | 3.9% | +6% long build-up | -0.0% | 2.7% | -14% | up 20d-up |
| ANGELONE | 393.5 | +3.1% | +0.7 | 0.8x | 0.96 | +9.9% | +26.1% | 4.5% | +5% long build-up | -0.1% | 2.6% | -1% | up |
| CONCOR | 407.5 | -1.6% | -0.7 | 1.9x | 0.22 | -3.2% | -4.1% | 2.4% | +5% short build-up | -0.1% | 3.5% | -25% | down 20d-down |
| ACUTAAS | 4190.0 | +1.3% | +0.4 | 1.3x | 0.60 | +2.7% | +10.9% | 3.2% | +12% long build-up | -0.1% | 3.0% | -1% | up 20d-up |
| NAVINFLUOR | 10785.0 | -1.1% | -0.4 | 1.0x | 0.57 | +5.0% | +22.8% | 3.0% | +9% short build-up | +0.0% | 2.4% | -1% | up |
| SRF | 2630.0 | +0.7% | +0.3 | 2.0x | 0.76 | +4.5% | +7.0% | 2.0% | +3% | -0.1% | 1.5% | -16% | up 20d-up |
| FORCEMOT | 22920.0 | +0.9% | +0.3 | 1.8x | 0.60 | +12.6% | +26.3% | 3.3% | +1% | -0.1% | 2.4% | -13% | up 20d-up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORTIS | 872.8 | +8.3% | +2.6 | 5.3x | 0.89 | +5.7% | +10.4% | 3.0% | +2% | -0.1% | 2.0% | -14% | up 20d-up |
| MAXHEALTH | 1110.0 | +5.9% | +1.8 | 1.1x | 1.00 | +2.7% | +19.7% | 3.1% | +3% | -0.1% | - | -5% | up 20d-up |
| KAYNES | 2940.0 | +8.7% | +1.6 | 3.2x | 0.89 | +8.8% | -11.7% | 4.9% | -3% short covering | -0.1% | 3.0% | -50% | down |
| BIOCON | 378.8 | +3.7% | +1.5 | 1.9x | 0.88 | +3.8% | +10.0% | 2.4% | -0% | -0.1% | 1.8% | -15% | up 20d-up |
| DRREDDY | 1405.0 | +2.9% | +1.5 | 1.6x | 1.00 | +0.9% | +2.3% | 1.9% | -1% | -0.0% | 1.4% | -1% | up |
| APOLLOHOSP | 9384.0 | +3.0% | +1.3 | 0.7x | 1.00 | +1.8% | +9.1% | 2.2% | +2% | -0.1% | 1.6% | -0% | up |
| APARINDS | 15701.0 | +4.6% | +1.3 | 1.7x | 0.96 | +10.6% | -1.9% | 3.4% | +30% long build-up | +0.0% | 2.9% | -18% | mixed |
| UNOMINDA | 1430.0 | +3.6% | +1.2 | 2.4x | 0.73 | +2.9% | +19.5% | 2.8% | +10% long build-up | -0.2% | 2.1% | -1% | up 20d-up |
| AUROPHARMA | 1878.4 | +2.6% | +1.2 | 1.3x | 0.97 | +3.7% | +10.2% | 2.2% | +2% | -0.1% | 1.6% | -0% | up 20d-up |
| SONACOMS | 969.0 | +3.2% | +1.1 | 1.1x | 1.00 | +9.9% | +8.4% | 2.7% | +2% | -0.1% | 1.9% | +0% | up 20d-up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CROMPTON | 193.6 | -8.6% | -2.5 | 7.4x | 0.05 | -10.2% | -5.0% | 3.7% | +14% short build-up | -0.1% | 2.4% | -38% | mixed 20d-down |
| KARURVYSYA | 332.0 | -5.9% | -1.5 | 2.6x | 0.12 | -10.3% | -3.5% | 4.2% | +18% short build-up | -0.0% | 2.5% | -17% | mixed 20d-down |
| SWIGGY | 181.8 | -5.8% | -1.4 | 1.5x | 0.10 | -0.6% | +1.6% | 4.4% | +4% short build-up | -0.1% | 2.7% | -57% | down |
| UJJIVANSFB | 54.6 | -4.5% | -1.2 | 1.3x | 0.04 | -4.0% | -3.7% | 3.9% | +1% | -0.1% | 2.7% | -26% | down 20d-down |
| CUB | 225.4 | -4.8% | -1.1 | 2.2x | 0.24 | -5.7% | +5.6% | 4.4% | +18% short build-up | -0.1% | 2.9% | -11% | mixed |
| SBICARD | 562.0 | -2.8% | -1.0 | 1.5x | 0.22 | -4.1% | +1.6% | 2.8% | -0% | -0.1% | - | -38% | mixed |
| GRASIM | 3037.8 | -2.4% | -0.9 | 0.9x | 0.00 | -4.4% | -3.2% | 2.6% | +2% | -0.1% | - | -11% | mixed |
| IDFCFIRSTB | 85.4 | -2.5% | -0.9 | 0.8x | 0.18 | -1.5% | +14.3% | 2.8% | +2% | -0.1% | - | -5% | up |
| INDHOTEL | 901.9 | -2.1% | -0.9 | 0.9x | 0.32 | +1.7% | +6.2% | 2.5% | +5% short build-up | -0.1% | 1.6% | -3% | up |
| OBEROIRLTY | 1908.0 | -2.4% | -0.9 | 1.0x | 0.14 | +0.1% | +11.5% | 2.9% | -0% | -0.1% | - | -5% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CROMPTON | 193.6 | -8.6% | -2.5 | 7.4x | 0.05 | -10.2% | -5.0% | 3.7% | +14% short build-up | -0.1% | 2.4% | -38% | mixed 20d-down |
| FORTIS | 872.8 | +8.3% | +2.6 | 5.3x | 0.89 | +5.7% | +10.4% | 3.0% | +2% | -0.1% | 2.0% | -14% | up 20d-up |
| KAYNES | 2940.0 | +8.7% | +1.6 | 3.2x | 0.89 | +8.8% | -11.7% | 4.9% | -3% short covering | -0.1% | 3.0% | -50% | down |
| ICICIGI | 1700.0 | +0.6% | +0.2 | 2.8x | 0.54 | -2.3% | +6.5% | 2.5% | +3% long build-up | -0.1% | - | -16% | up |
| CIPLA | 1464.0 | +2.1% | +1.0 | 2.8x | 0.83 | +1.0% | +4.4% | 2.0% | +6% long build-up | -0.1% | 1.4% | -5% | up |
| KARURVYSYA | 332.0 | -5.9% | -1.5 | 2.6x | 0.12 | -10.3% | -3.5% | 4.2% | +18% short build-up | -0.0% | 2.5% | -17% | mixed 20d-down |
| UNOMINDA | 1430.0 | +3.6% | +1.2 | 2.4x | 0.73 | +2.9% | +19.5% | 2.8% | +10% long build-up | -0.2% | 2.1% | -1% | up 20d-up |
| CUB | 225.4 | -4.8% | -1.1 | 2.2x | 0.24 | -5.7% | +5.6% | 4.4% | +18% short build-up | -0.1% | 2.9% | -11% | mixed |
| SRF | 2630.0 | +0.7% | +0.3 | 2.0x | 0.76 | +4.5% | +7.0% | 2.0% | +3% | -0.1% | 1.5% | -16% | up 20d-up |
| MAZDOCK | 1946.0 | +2.0% | +0.8 | 2.0x | 0.56 | +7.1% | +6.5% | 2.6% | +2% | -0.1% | - | -31% | mixed |
| BIOCON | 378.8 | +3.7% | +1.5 | 1.9x | 0.88 | +3.8% | +10.0% | 2.4% | -0% | -0.1% | 1.8% | -15% | up 20d-up |
| CONCOR | 407.5 | -1.6% | -0.7 | 1.9x | 0.22 | -3.2% | -4.1% | 2.4% | +5% short build-up | -0.1% | 3.5% | -25% | down 20d-down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORTIS | 872.8 | +8.3% | +2.6 | 5.3x | 0.89 | +5.7% | +10.4% | 3.0% | +2% | -0.1% | 2.0% | -14% | up 20d-up |
| UNOMINDA | 1430.0 | +3.6% | +1.2 | 2.4x | 0.73 | +2.9% | +19.5% | 2.8% | +10% long build-up | -0.2% | 2.1% | -1% | up 20d-up |
| SRF | 2630.0 | +0.7% | +0.3 | 2.0x | 0.76 | +4.5% | +7.0% | 2.0% | +3% | -0.1% | 1.5% | -16% | up 20d-up |
| BIOCON | 378.8 | +3.7% | +1.5 | 1.9x | 0.88 | +3.8% | +10.0% | 2.4% | -0% | -0.1% | 1.8% | -15% | up 20d-up |
| FORCEMOT | 22920.0 | +0.9% | +0.3 | 1.8x | 0.60 | +12.6% | +26.3% | 3.3% | +1% | -0.1% | 2.4% | -13% | up 20d-up |
| ENRIN | 3418.0 | +3.0% | +0.7 | 1.8x | 0.57 | +11.8% | +15.4% | 3.9% | +6% long build-up | -0.0% | 2.7% | -14% | up 20d-up |
| BEL | 424.2 | +1.6% | +0.8 | 1.6x | 0.40 | +4.9% | +6.6% | 2.0% | +4% long build-up | -0.1% | - | -10% | up 20d-up |
| AUROPHARMA | 1878.4 | +2.6% | +1.2 | 1.3x | 0.97 | +3.7% | +10.2% | 2.2% | +2% | -0.1% | 1.6% | -0% | up 20d-up |
| ACUTAAS | 4190.0 | +1.3% | +0.4 | 1.3x | 0.60 | +2.7% | +10.9% | 3.2% | +12% long build-up | -0.1% | 3.0% | -1% | up 20d-up |
| SONACOMS | 969.0 | +3.2% | +1.1 | 1.1x | 1.00 | +9.9% | +8.4% | 2.7% | +2% | -0.1% | 1.9% | +0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CROMPTON | 193.6 | -8.6% | -2.5 | 7.4x | 0.05 | -10.2% | -5.0% | 3.7% | +14% short build-up | -0.1% | 2.4% | -38% | mixed 20d-down |
| KARURVYSYA | 332.0 | -5.9% | -1.5 | 2.6x | 0.12 | -10.3% | -3.5% | 4.2% | +18% short build-up | -0.0% | 2.5% | -17% | mixed 20d-down |
| CONCOR | 407.5 | -1.6% | -0.7 | 1.9x | 0.22 | -3.2% | -4.1% | 2.4% | +5% short build-up | -0.1% | 3.5% | -25% | down 20d-down |
| UJJIVANSFB | 54.6 | -4.5% | -1.2 | 1.3x | 0.04 | -4.0% | -3.7% | 3.9% | +1% | -0.1% | 2.7% | -26% | down 20d-down |
| KPITTECH | 510.0 | -1.1% | -0.4 | 0.6x | 0.10 | -2.3% | -1.9% | 3.0% | +2% | -0.1% | - | -60% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | 15701.0 | +4.6% | +1.3 | 1.7x | 0.96 | +10.6% | -1.9% | 3.4% | +30% long build-up | +0.0% | 2.9% | -18% | mixed |
| ACUTAAS | 4190.0 | +1.3% | +0.4 | 1.3x | 0.60 | +2.7% | +10.9% | 3.2% | +12% long build-up | -0.1% | 3.0% | -1% | up 20d-up |
| UNOMINDA | 1430.0 | +3.6% | +1.2 | 2.4x | 0.73 | +2.9% | +19.5% | 2.8% | +10% long build-up | -0.2% | 2.1% | -1% | up 20d-up |
| CIPLA | 1464.0 | +2.1% | +1.0 | 2.8x | 0.83 | +1.0% | +4.4% | 2.0% | +6% long build-up | -0.1% | 1.4% | -5% | up |
| MCX | 4070.0 | +3.6% | +0.9 | 0.9x | 0.86 | +6.1% | +22.8% | 3.8% | +6% long build-up | -0.1% | 2.3% | -1% | up |
| ENRIN | 3418.0 | +3.0% | +0.7 | 1.8x | 0.57 | +11.8% | +15.4% | 3.9% | +6% long build-up | -0.0% | 2.7% | -14% | up 20d-up |
| ANGELONE | 393.5 | +3.1% | +0.7 | 0.8x | 0.96 | +9.9% | +26.1% | 4.5% | +5% long build-up | -0.1% | 2.6% | -1% | up |
| HEROMOTOCO | 5360.0 | +0.1% | +0.1 | 0.9x | 0.46 | -7.4% | -0.7% | 2.9% | +4% long build-up | -0.1% | - | -16% | mixed |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUB | 225.4 | -4.8% | -1.1 | 2.2x | 0.24 | -5.7% | +5.6% | 4.4% | +18% short build-up | -0.1% | 2.9% | -11% | mixed |
| KARURVYSYA | 332.0 | -5.9% | -1.5 | 2.6x | 0.12 | -10.3% | -3.5% | 4.2% | +18% short build-up | -0.0% | 2.5% | -17% | mixed 20d-down |
| MPHASIS | 2380.0 | -1.8% | -0.6 | 0.9x | 0.22 | -5.2% | -3.6% | 3.2% | +17% short build-up | -0.0% | - | -20% | mixed |
| CROMPTON | 193.6 | -8.6% | -2.5 | 7.4x | 0.05 | -10.2% | -5.0% | 3.7% | +14% short build-up | -0.1% | 2.4% | -38% | mixed 20d-down |
| NAVINFLUOR | 10785.0 | -1.1% | -0.4 | 1.0x | 0.57 | +5.0% | +22.8% | 3.0% | +9% short build-up | +0.0% | 2.4% | -1% | up |
| MAHABANK | 97.7 | -1.9% | -0.6 | 1.3x | 0.17 | +3.7% | +22.7% | 3.4% | +8% short build-up | -0.1% | 2.4% | -4% | up |
| PERSISTENT | 6148.0 | -0.6% | -0.2 | 0.4x | 0.30 | -0.8% | +1.4% | 3.0% | +6% short build-up | -0.0% | - | -7% | up |
| BANKINDIA | 161.0 | -2.4% | -0.7 | 0.8x | 0.24 | +0.4% | +20.2% | 3.4% | +5% short build-up | -0.1% | - | -10% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KALYANKJIL | 690.0 | -3.0% | -0.7 | 0.6x | 0.16 | +7.8% | +30.4% | 4.7% | +0% | -0.1% | 2.8% | -5% | up |
| DIVISLAB | 12681.0 | +1.9% | +0.7 | 1.0x | 1.00 | +9.0% | +26.3% | 2.5% | +4% long build-up | -0.1% | - | +0% | up 20d-up |
| FORCEMOT | 22920.0 | +0.9% | +0.3 | 1.8x | 0.60 | +12.6% | +26.3% | 3.3% | +1% | -0.1% | 2.4% | -13% | up 20d-up |
| ANGELONE | 393.5 | +3.1% | +0.7 | 0.8x | 0.96 | +9.9% | +26.1% | 4.5% | +5% long build-up | -0.1% | 2.6% | -1% | up |
| POLICYBZR | 1205.0 | +0.4% | +0.1 | 0.6x | 0.93 | +3.0% | +24.9% | 4.8% | +4% long build-up | -0.2% | - | -39% | mixed |
| MOTILALOFS | 1248.0 | +2.4% | +0.7 | 0.7x | 0.86 | +2.7% | +23.2% | 3.3% | -0% | -0.1% | - | -2% | up |
| MCX | 4070.0 | +3.6% | +0.9 | 0.9x | 0.86 | +6.1% | +22.8% | 3.8% | +6% long build-up | -0.1% | 2.3% | -1% | up |
| NAVINFLUOR | 10785.0 | -1.1% | -0.4 | 1.0x | 0.57 | +5.0% | +22.8% | 3.0% | +9% short build-up | +0.0% | 2.4% | -1% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1575.0 | -2.8% | -0.4 | 0.6x | 0.00 | +6.3% | -28.4% | 7.3% | -0% | -0.1% | - | -32% | down |
| PIIND | 1646.4 | +1.6% | +0.6 | 0.6x | 0.75 | +3.5% | -24.7% | 2.7% | +1% | +0.0% | 2.0% | -52% | down |
| INOXWIND | 52.5 | -1.5% | -0.3 | 0.6x | 0.00 | -0.9% | -17.3% | 4.3% | +0% | -0.1% | 3.0% | -62% | down |
| MANAPPURAM | 265.0 | +1.8% | +0.4 | 1.2x | 0.38 | -1.9% | -15.7% | 4.2% | -1% | -0.1% | - | -31% | down |
| ADANIGREEN | 1224.5 | +0.4% | +0.1 | 0.5x | 0.65 | -9.2% | -11.8% | 3.7% | -0% | -0.1% | - | -25% | mixed NR7 |
| KAYNES | 2940.0 | +8.7% | +1.6 | 3.2x | 0.89 | +8.8% | -11.7% | 4.9% | -3% short covering | -0.1% | 3.0% | -50% | down |
| ASTRAL | 1262.0 | +0.6% | +0.3 | 0.5x | 0.38 | +0.3% | -11.4% | 1.8% | -1% | -0.0% | - | -29% | down |
| PAGEIND | 31800.0 | +0.1% | +0.0 | 0.3x | 0.60 | +3.0% | -11.1% | 2.4% | +0% | -0.1% | - | -27% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | 12681.0 | +1.9% | +0.7 | 1.0x | 1.00 | +9.0% | +26.3% | 2.5% | +4% long build-up | -0.1% | - | +0% | up 20d-up |
| SONACOMS | 969.0 | +3.2% | +1.1 | 1.1x | 1.00 | +9.9% | +8.4% | 2.7% | +2% | -0.1% | 1.9% | +0% | up 20d-up |
| AUROPHARMA | 1878.4 | +2.6% | +1.2 | 1.3x | 0.97 | +3.7% | +10.2% | 2.2% | +2% | -0.1% | 1.6% | -0% | up 20d-up |
| APOLLOHOSP | 9384.0 | +3.0% | +1.3 | 0.7x | 1.00 | +1.8% | +9.1% | 2.2% | +2% | -0.1% | 1.6% | -0% | up |
| MARICO | 939.3 | +1.6% | +0.8 | 0.9x | 1.00 | +0.0% | +5.5% | 1.8% | +0% | -0.1% | - | -0% | up |
| TRENT | 3445.0 | -0.1% | -0.1 | 1.1x | 0.80 | +5.6% | +12.6% | 2.5% | +3% | -0.1% | - | -1% | up |
| DRREDDY | 1405.0 | +2.9% | +1.5 | 1.6x | 1.00 | +0.9% | +2.3% | 1.9% | -1% | -0.0% | 1.4% | -1% | up |
| HAL | 5470.0 | +0.2% | +0.1 | 0.7x | 0.55 | +11.4% | +7.7% | 2.2% | -0% | -0.1% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

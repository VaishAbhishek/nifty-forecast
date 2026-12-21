# F&O momentum data for 2026-12-21

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-18).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25728.5, last day +0.27%, 5 days -0.75%. Regime: **chop** (10-day efficiency 0.03, against 20/50-day averages: mixed).
- India VIX: 13.39.
- Momentum crash risk: **normal** (Nifty -1.6% from its 20-day high, above its 50-day average; VIX 0.88 times its 60-day median).
- Expected index gap: +0.20% (GIFT Nifty 25854.0 against the Nifty futures close 25802.0; GIFT's own change +0.21%). An estimate, not the open.
- Overnight: brent +1.04%, nasdaq +1.55%, spx +1.48%, usdinr +0.01%.
- Flows (units as Upstox reports them): FII cash net +4126 (2026-12-18); DII cash net -151 (2026-12-18); FII index futures 25% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank +0.5% / -1.0%, Financials +0.5% / -0.7%, IT +1.4% / -4.4%, Auto -0.1% / -1.1%, Pharma +1.5% / +4.9%, Metal +0.4% / -0.0%, FMCG +0.5% / -0.1%, Energy +0.3% / -0.4%, Realty -1.8% / -1.8%.

## What past gaps did next (all F&O stocks, about one year, 20924 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5152 | 50% | 64% | +0.02% |
| down 1-2% | 2674 | 52% | 41% | +0.18% |
| down 2-4% | 935 | 43% | 28% | -0.29% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7222 | 46% | 70% | -0.03% |
| up 1-2% | 3391 | 50% | 46% | +0.06% |
| up 2-4% | 1030 | 53% | 24% | +0.22% |
| up 4+% | 327 | 40% | 9% | -0.49% |

Futures open interest source: end-of-day snapshot of 2026-12-18.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | UP | 100 | tight base | no | 2719.7 | 2854.6 | 2583.0 | 3397.8 | 3.2 | -4% | -0.2% | 0.67 | 2026-12-29 |
| DIVISLAB | UP | 99 | tight base | yes | 12655.0 | 13068.3 | 12333.0 | 14539.0 | 2.5 | -3% | -0.5% | 0.91 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | no | 984.2 | 1016.0 | 950.6 | 1146.9 | 2.5 | -3% | +0.2% | 0.86 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4253.6 | 4393.2 | 4167.0 | 4845.6 | 2.1 | -3% | +0.1% | 1.66 | 2026-12-29 |
| MCX | UP | 96 | tight base | no | 4140.5 | 4192.1 | 3915.0 | 4746.4 | 2.1 | -1% | +0.8% | 0.77 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | yes | 1929.4 | 1960.9 | 1855.4 | 2171.9 | 2.3 | -1% | +1.5% | 0.80 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | yes | 725.8 | 736.8 | 660.5 | 889.5 | 2.7 | -1% | +5.3% | 0.95 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | yes | 385.0 | 388.0 | 357.4 | 449.2 | 3.0 | -1% | +2.3% | 0.80 | 2026-12-29 |
| MOTILALOFS | UP | 92 | tight base | no | 1316.7 | 1334.4 | 1200.7 | 1601.9 | 3.0 | -1% | +1.6% | 1.16 | 2026-12-29 |
| KOTAKBANK | UP | 91 | tight base | yes | 520.9 | 530.1 | 504.5 | 581.4 | 2.3 | -3% | +0.1% | 0.71 | 2026-12-29 |
| PNB | UP | 90 | tight base | yes | 148.7 | 155.4 | 141.6 | 182.9 | 3.2 | -5% | -1.5% | 1.02 | 2026-12-29 |
| APOLLOHOSP | UP | 90 | tight base | yes | 9628.0 | 9737.0 | 9224.5 | 10762.0 | 3.0 | -1% | +2.9% | 0.90 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | no | 49.0 | 47.9 | 52.6 | 38.6 | 2.6 | -63% | -2.8% | 2.15 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 33.5 | 33.1 | 35.3 | 28.6 | 2.6 | -45% | -1.6% | 1.86 | 2026-12-29 |
| NBCC | DOWN | 2 | tight base | no | 72.3 | 71.5 | 77.0 | 60.5 | 3.1 | -43% | -2.2% | 1.72 | 2026-12-29 |
| RVNL | DOWN | 4 | tight base | yes | 185.6 | 178.1 | 193.5 | 147.4 | 3.1 | -54% | -0.9% | 1.47 | 2026-12-29 |
| TMPV | DOWN | 5 | tight base | yes | 257.1 | 251.4 | 269.9 | 214.4 | 2.6 | -37% | -3.6% | 0.94 | 2026-12-29 |
| TATAPOWER | DOWN | 6 | tight base | yes | 322.9 | 320.7 | 330.8 | 300.4 | 1.8 | -31% | -1.6% | 0.92 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +1.1% | +5.3% | +11.2% | 88% |
| 2 | Chemicals | 7 | +0.1% | -0.5% | +5.2% | 29% |
| 3 | Information Technology | 13 | +0.9% | -3.6% | +1.1% | 31% |
| 4 | Consumer Services | 9 | +0.6% | -0.5% | +1.1% | 44% |
| 5 | Realty | 6 | -1.3% | -1.6% | +0.1% | 17% |
| 6 | Fast Moving Consumer Goods | 14 | +0.4% | -0.7% | -0.1% | 36% |
| 7 | Automobile and Auto Components | 16 | +0.3% | -1.1% | -1.2% | 38% |
| 8 | Capital Goods | 27 | -0.8% | +0.0% | -2.2% | 52% |
| 9 | Oil Gas & Consumable Fuels | 9 | +0.7% | -1.3% | -2.3% | 11% |
| 10 | Metals & Mining | 10 | +1.5% | +0.7% | -2.4% | 70% |
| 11 | Financial Services | 55 | +1.0% | -0.6% | -2.5% | 44% |
| 12 | Consumer Durables | 10 | +0.3% | -0.5% | -2.5% | 50% |
| 13 | Power | 8 | -0.1% | -0.2% | -5.3% | 50% |
| 14 | Services | 5 | -0.6% | -2.5% | -5.6% | 20% |
| 15 | Construction | 3 | +0.2% | -0.9% | -5.7% | 33% |
| 16 | Construction Materials | 4 | +0.4% | -1.8% | -6.0% | 0% |
| 17 | Telecommunication | 3 | -1.8% | -1.7% | -7.4% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| SUNPHARMA | Healthcare (1) | TORNTPHARM 0.47 | TORNTPHARM +1.7% |
| WAAREEENER | Capital Goods (8) | PREMIERENE 0.67, PHOENIXLTD 0.49, MAZDOCK 0.47 | PREMIERENE -7.2%, PHOENIXLTD -4.5%, MAZDOCK -0.8% |
| BSE | Financial Services (11) | MCX 0.45 | MCX +2.2% |
| PREMIERENE | Capital Goods (8) | WAAREEENER 0.67, ABB 0.47 | WAAREEENER -8.3%, ABB -0.4% |
| BOSCHLTD | Automobile and Auto Components (7) | MOTHERSON 0.54, SYRMA 0.49, LICI 0.49, HAL 0.48, TIINDIA 0.47 | MOTHERSON -1.7%, SYRMA +1.7%, LICI +0.2%, HAL +2.5%, TIINDIA +0.0% |
| CIPLA | Healthcare (1) | - | - |
| LUPIN | Healthcare (1) | - | - |
| RADICO | Fast Moving Consumer Goods (6) | VBL 0.58, OBEROIRLTY 0.50 | VBL +0.7%, OBEROIRLTY -0.6% |
| BIOCON | Healthcare (1) | CHOLAFIN 0.48 | CHOLAFIN +1.1% |
| ALKEM | Healthcare (1) | - | - |
| INDUSTOWER | Telecommunication (17) | - | - |
| INDIGO | Services (14) | ASIANPAINT 0.50, HINDPETRO 0.46 | ASIANPAINT -0.9%, HINDPETRO +0.6% |
| ANANDRATHI | Financial Services (11) | - | - |
| BHARTIARTL | Telecommunication (17) | - | - |
| SHRIRAMFIN | Financial Services (11) | UJJIVANSFB 0.57, CHOLAFIN 0.57, AUBANK 0.55, SBICARD 0.54 | UJJIVANSFB -0.3%, CHOLAFIN +1.1%, AUBANK +0.1%, SBICARD -0.4% |
| HYUNDAI | Automobile and Auto Components (7) | - | - |
| AMBUJACEM | Construction Materials (16) | SHREECEM 0.50, ULTRACEMCO 0.50 | SHREECEM +0.3%, ULTRACEMCO +0.6% |
| COROMANDEL | Chemicals (2) | TIINDIA 0.47 | TIINDIA +0.0% |
| TRENT | Consumer Services (4) | PGEL 0.47 | PGEL +0.8% |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.53, AUROPHARMA 0.45 | DIVISLAB -0.6%, AUROPHARMA +0.7% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.53, AUROPHARMA 0.48, SONACOMS 0.46, MANKIND 0.46 | LAURUSLABS -0.9%, AUROPHARMA +0.7%, SONACOMS -2.1%, MANKIND +0.8% |
| SONACOMS | Automobile and Auto Components (7) | MOTHERSON 0.52, PGEL 0.52, ACUTAAS 0.50, AUROPHARMA 0.48, GVT&D 0.46 | MOTHERSON -1.7%, PGEL +0.8%, ACUTAAS +1.1%, AUROPHARMA +0.7%, GVT&D -0.7% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.50, MANKIND 0.48 | SONACOMS -2.1%, MANKIND +0.8% |
| MCX | Financial Services (11) | ANGELONE 0.45, BSE 0.45 | ANGELONE +1.0%, BSE +9.2% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, SONACOMS 0.48, LAURUSLABS 0.45 | DIVISLAB -0.6%, SONACOMS -2.1%, LAURUSLABS -0.9% |
| KALYANKJIL | Consumer Durables (12) | KEI 0.47, HINDZINC 0.47, MUTHOOTFIN 0.47 | KEI -1.7%, HINDZINC +1.7%, MUTHOOTFIN +0.0% |
| NYKAA | Consumer Services (4) | POLYCAB 0.45 | POLYCAB -1.3% |
| MOTILALOFS | Financial Services (11) | CAMS 0.61, 360ONE 0.61, NAM-INDIA 0.60, ANGELONE 0.51, DELHIVERY 0.47 | CAMS -0.1%, 360ONE +0.2%, NAM-INDIA -1.1%, ANGELONE +1.0%, DELHIVERY -0.6% |
| KOTAKBANK | Financial Services (11) | - | - |
| PNB | Financial Services (11) | CANBK 0.81, BANKINDIA 0.77, UNIONBANK 0.74, BANKBARODA 0.71, INDIANB 0.67 | CANBK +3.3%, BANKINDIA +4.3%, UNIONBANK +3.8%, BANKBARODA +4.1%, INDIANB +3.5% |
| APOLLOHOSP | Healthcare (1) | MAXHEALTH 0.60, FORTIS 0.45 | MAXHEALTH +1.4%, FORTIS +1.7% |
| INOXWIND | Capital Goods (8) | SUZLON 0.72, JIOFIN 0.67, COCHINSHIP 0.66, RVNL 0.65, NBCC 0.63 | SUZLON -1.4%, JIOFIN -0.5%, COCHINSHIP -0.1%, RVNL +0.2%, NBCC -0.7% |
| SUZLON | Capital Goods (8) | INOXWIND 0.72, RVNL 0.66, IRFC 0.62, BHEL 0.60, UPL 0.57 | INOXWIND -0.8%, RVNL +0.2%, IRFC -0.9%, BHEL -0.2%, UPL -1.1% |
| NBCC | Construction (15) | RVNL 0.65, INOXWIND 0.63, DELHIVERY 0.63, JIOFIN 0.62, DIXON 0.61 | RVNL +0.2%, INOXWIND -0.8%, DELHIVERY -0.6%, JIOFIN -0.5%, DIXON +2.1% |
| RVNL | Construction (15) | IRFC 0.75, SUZLON 0.66, NBCC 0.65, INOXWIND 0.65, HINDZINC 0.65 | IRFC -0.9%, SUZLON -1.4%, NBCC -0.7%, INOXWIND -0.8%, HINDZINC +1.7% |
| TMPV | Automobile and Auto Components (7) | - | - |
| TATAPOWER | Power (13) | NBCC 0.54, JSWENERGY 0.54, RVNL 0.48, IRFC 0.46, SUPREMEIND 0.46 | NBCC -0.7%, JSWENERGY -0.0%, RVNL +0.2%, IRFC -0.9%, SUPREMEIND +2.3% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| WAAREEENER | 2119.0 | -8.3% | -2.7 | 13.2x | 0.14 | -10.9% | -12.9% | 3.3% | +15% short build-up | +0.2% | 2.5% | -40% | down 20d-down |
| BSE | 4317.1 | +9.2% | +2.7 | 4.7x | 0.96 | +5.7% | +14.7% | 3.1% | +7% long build-up | +0.2% | 2.1% | -3% | up 20d-up |
| PREMIERENE | 730.0 | -7.2% | -2.3 | 21.0x | 0.42 | -10.5% | -12.0% | 3.4% | +19% short build-up | +0.1% | 2.3% | -36% | down 20d-down |
| BOSCHLTD | 59100.0 | +2.0% | +0.9 | 1.4x | 1.00 | +3.9% | +19.6% | 2.2% | +11% long build-up | +0.2% | 1.9% | +0% | up 20d-up |
| CIPLA | 1589.5 | +4.5% | +2.0 | 2.4x | 0.93 | +6.2% | +12.1% | 2.1% | +6% long build-up | +0.1% | 1.4% | -0% | up 20d-up |
| LUPIN | 2285.0 | +3.8% | +1.7 | 2.1x | 1.00 | +9.9% | +14.3% | 2.1% | +8% long build-up | +0.1% | 1.3% | -10% | up 20d-up |
| RADICO | 4270.0 | -3.5% | -1.1 | 3.4x | 0.24 | -8.2% | -8.4% | 3.3% | +11% short build-up | +0.2% | 2.8% | -11% | mixed |
| BIOCON | 435.0 | +1.2% | +0.4 | 2.9x | 0.86 | +6.9% | +19.6% | 2.7% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| ALKEM | 5392.5 | +3.3% | +1.7 | 2.8x | 0.80 | +5.3% | +4.8% | 1.9% | +1% | +0.1% | 1.3% | -9% | mixed 20d-up |
| INDUSTOWER | 368.7 | -1.9% | -1.0 | 1.5x | 0.06 | -1.7% | -4.9% | 2.0% | +1% | +0.1% | 1.6% | -23% | down 20d-down |
| INDIGO | 5582.0 | -2.2% | -1.0 | 2.4x | 0.84 | -4.1% | +1.9% | 2.3% | +8% short build-up | +0.2% | 1.5% | -4% | mixed |
| ANANDRATHI | 2540.0 | +1.4% | +0.9 | 2.9x | 0.47 | +4.1% | +7.2% | 1.6% | -0% | +0.0% | 1.4% | -2% | up 20d-up |
| BHARTIARTL | 2002.4 | -1.8% | -0.8 | 2.8x | 0.35 | -1.1% | -6.6% | 2.1% | +2% | +0.2% | 1.1% | -8% | mixed |
| SHRIRAMFIN | 889.0 | +2.0% | +0.7 | 7.3x | 0.93 | -1.9% | -8.7% | 2.7% | +16% long build-up | +0.2% | 1.9% | -23% | down |
| HYUNDAI | 1876.0 | -1.3% | -0.5 | 0.8x | 0.05 | -3.4% | -15.5% | 2.4% | +2% | +0.2% | 1.9% | -21% | down 20d-down |
| AMBUJACEM | 341.0 | -1.1% | -0.4 | 1.7x | 0.23 | -6.9% | -14.1% | 2.6% | -0% | +0.2% | 7.4% | -40% | mixed 20d-down |
| COROMANDEL | 2120.0 | +1.2% | +0.3 | 3.0x | 1.00 | +6.3% | +7.5% | 3.3% | +9% long build-up | +0.2% | 2.3% | -15% | up |
| TRENT | 3195.9 | -0.8% | -0.3 | 12.0x | 0.35 | -0.9% | -0.9% | 3.0% | +12% short build-up | +0.2% | 1.8% | -8% | mixed |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BSE | 4317.1 | +9.2% | +2.7 | 4.7x | 0.96 | +5.7% | +14.7% | 3.1% | +7% long build-up | +0.2% | 2.1% | -3% | up 20d-up |
| CIPLA | 1589.5 | +4.5% | +2.0 | 2.4x | 0.93 | +6.2% | +12.1% | 2.1% | +6% long build-up | +0.1% | 1.4% | -0% | up 20d-up |
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| YESBANK | 18.6 | +4.8% | +2.0 | 2.8x | 0.81 | +2.9% | +4.2% | 2.3% | +0% | +0.1% | - | -28% | up |
| LUPIN | 2285.0 | +3.8% | +1.7 | 2.1x | 1.00 | +9.9% | +14.3% | 2.1% | +8% long build-up | +0.1% | 1.3% | -10% | up 20d-up |
| ALKEM | 5392.5 | +3.3% | +1.7 | 2.8x | 0.80 | +5.3% | +4.8% | 1.9% | +1% | +0.1% | 1.3% | -9% | mixed 20d-up |
| CUB | 209.0 | +7.6% | +1.5 | 1.4x | 1.00 | +1.9% | -10.7% | 4.7% | +2% | +0.1% | - | -18% | down |
| BANKBARODA | 303.0 | +4.1% | +1.4 | 1.3x | 1.00 | +0.8% | +6.0% | 2.7% | +1% | +0.2% | - | -7% | up 20d-up |
| PERSISTENT | 6429.0 | +3.8% | +1.3 | 1.0x | 1.00 | +1.1% | +9.3% | 2.7% | +3% long build-up | +0.1% | - | -3% | up |
| INDIANB | 927.4 | +3.5% | +1.3 | 1.1x | 1.00 | -0.1% | -2.1% | 2.6% | +1% | +0.2% | - | -7% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WAAREEENER | 2119.0 | -8.3% | -2.7 | 13.2x | 0.14 | -10.9% | -12.9% | 3.3% | +15% short build-up | +0.2% | 2.5% | -40% | down 20d-down |
| PREMIERENE | 730.0 | -7.2% | -2.3 | 21.0x | 0.42 | -10.5% | -12.0% | 3.4% | +19% short build-up | +0.1% | 2.3% | -36% | down 20d-down |
| PHOENIXLTD | 2201.4 | -4.5% | -1.2 | 2.2x | 0.00 | -4.1% | -1.6% | 3.9% | +5% short build-up | +0.2% | - | -14% | mixed |
| RADICO | 4270.0 | -3.5% | -1.1 | 3.4x | 0.24 | -8.2% | -8.4% | 3.3% | +11% short build-up | +0.2% | 2.8% | -11% | mixed |
| INDUSTOWER | 368.7 | -1.9% | -1.0 | 1.5x | 0.06 | -1.7% | -4.9% | 2.0% | +1% | +0.1% | 1.6% | -23% | down 20d-down |
| INDIGO | 5582.0 | -2.2% | -1.0 | 2.4x | 0.84 | -4.1% | +1.9% | 2.3% | +8% short build-up | +0.2% | 1.5% | -4% | mixed |
| UNOMINDA | 1377.0 | -2.6% | -0.9 | 1.5x | 0.18 | -4.1% | -0.6% | 3.1% | +4% short build-up | +0.3% | - | -7% | mixed |
| BHARTIARTL | 2002.4 | -1.8% | -0.8 | 2.8x | 0.35 | -1.1% | -6.6% | 2.1% | +2% | +0.2% | 1.1% | -8% | mixed |
| AXISBANK | 1405.4 | -1.7% | -0.8 | 1.0x | 0.00 | -4.2% | +1.8% | 2.1% | +1% | +0.2% | - | -5% | mixed |
| PNBHOUSING | 1105.0 | -2.2% | -0.8 | 1.8x | 0.26 | -2.3% | -4.3% | 2.8% | +1% | +0.1% | - | -10% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PREMIERENE | 730.0 | -7.2% | -2.3 | 21.0x | 0.42 | -10.5% | -12.0% | 3.4% | +19% short build-up | +0.1% | 2.3% | -36% | down 20d-down |
| WAAREEENER | 2119.0 | -8.3% | -2.7 | 13.2x | 0.14 | -10.9% | -12.9% | 3.3% | +15% short build-up | +0.2% | 2.5% | -40% | down 20d-down |
| TRENT | 3195.9 | -0.8% | -0.3 | 12.0x | 0.35 | -0.9% | -0.9% | 3.0% | +12% short build-up | +0.2% | 1.8% | -8% | mixed |
| SHRIRAMFIN | 889.0 | +2.0% | +0.7 | 7.3x | 0.93 | -1.9% | -8.7% | 2.7% | +16% long build-up | +0.2% | 1.9% | -23% | down |
| BSE | 4317.1 | +9.2% | +2.7 | 4.7x | 0.96 | +5.7% | +14.7% | 3.1% | +7% long build-up | +0.2% | 2.1% | -3% | up 20d-up |
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| RADICO | 4270.0 | -3.5% | -1.1 | 3.4x | 0.24 | -8.2% | -8.4% | 3.3% | +11% short build-up | +0.2% | 2.8% | -11% | mixed |
| VMM | 82.6 | -0.8% | -0.2 | 3.1x | 0.41 | -0.5% | -10.2% | 4.1% | +6% short build-up | +0.2% | - | -41% | down |
| COROMANDEL | 2120.0 | +1.2% | +0.3 | 3.0x | 1.00 | +6.3% | +7.5% | 3.3% | +9% long build-up | +0.2% | 2.3% | -15% | up |
| BIOCON | 435.0 | +1.2% | +0.4 | 2.9x | 0.86 | +6.9% | +19.6% | 2.7% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| ANANDRATHI | 2540.0 | +1.4% | +0.9 | 2.9x | 0.47 | +4.1% | +7.2% | 1.6% | -0% | +0.0% | 1.4% | -2% | up 20d-up |
| BHARTIARTL | 2002.4 | -1.8% | -0.8 | 2.8x | 0.35 | -1.1% | -6.6% | 2.1% | +2% | +0.2% | 1.1% | -8% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BSE | 4317.1 | +9.2% | +2.7 | 4.7x | 0.96 | +5.7% | +14.7% | 3.1% | +7% long build-up | +0.2% | 2.1% | -3% | up 20d-up |
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| BIOCON | 435.0 | +1.2% | +0.4 | 2.9x | 0.86 | +6.9% | +19.6% | 2.7% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| ANANDRATHI | 2540.0 | +1.4% | +0.9 | 2.9x | 0.47 | +4.1% | +7.2% | 1.6% | -0% | +0.0% | 1.4% | -2% | up 20d-up |
| ALKEM | 5392.5 | +3.3% | +1.7 | 2.8x | 0.80 | +5.3% | +4.8% | 1.9% | +1% | +0.1% | 1.3% | -9% | mixed 20d-up |
| CIPLA | 1589.5 | +4.5% | +2.0 | 2.4x | 0.93 | +6.2% | +12.1% | 2.1% | +6% long build-up | +0.1% | 1.4% | -0% | up 20d-up |
| LUPIN | 2285.0 | +3.8% | +1.7 | 2.1x | 1.00 | +9.9% | +14.3% | 2.1% | +8% long build-up | +0.1% | 1.3% | -10% | up 20d-up |
| ATHERENERG | 2200.1 | +1.1% | +0.3 | 1.8x | 0.53 | +8.8% | +14.3% | 3.2% | +3% | +0.1% | - | -2% | up 20d-up |
| INDUSINDBK | 1015.5 | +3.0% | +1.1 | 1.6x | 1.00 | +4.2% | +9.9% | 2.7% | +2% | +0.2% | - | -6% | up 20d-up |
| BOSCHLTD | 59100.0 | +2.0% | +0.9 | 1.4x | 1.00 | +3.9% | +19.6% | 2.2% | +11% long build-up | +0.2% | 1.9% | +0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PREMIERENE | 730.0 | -7.2% | -2.3 | 21.0x | 0.42 | -10.5% | -12.0% | 3.4% | +19% short build-up | +0.1% | 2.3% | -36% | down 20d-down |
| WAAREEENER | 2119.0 | -8.3% | -2.7 | 13.2x | 0.14 | -10.9% | -12.9% | 3.3% | +15% short build-up | +0.2% | 2.5% | -40% | down 20d-down |
| AMBUJACEM | 341.0 | -1.1% | -0.4 | 1.7x | 0.23 | -6.9% | -14.1% | 2.6% | -0% | +0.2% | 7.4% | -40% | mixed 20d-down |
| UPL | 502.1 | -1.1% | -0.4 | 1.6x | 0.00 | -7.6% | -11.9% | 3.1% | +2% | +0.1% | - | -38% | mixed 20d-down |
| INDUSTOWER | 368.7 | -1.9% | -1.0 | 1.5x | 0.06 | -1.7% | -4.9% | 2.0% | +1% | +0.1% | 1.6% | -23% | down 20d-down |
| ADANIENT | 2385.8 | -0.7% | -0.3 | 1.1x | 0.00 | -3.6% | -11.7% | 2.5% | +1% | +0.2% | - | -26% | down 20d-down |
| IDEA | 11.1 | -1.0% | -0.3 | 1.0x | 0.33 | -5.8% | -8.8% | 3.4% | +0% | +0.2% | - | -30% | down 20d-down |
| SAGILITY | 43.0 | -1.1% | -0.4 | 0.8x | 0.51 | -3.6% | -4.0% | 2.9% | +1% | +0.1% | - | -21% | mixed 20d-down |
| HYUNDAI | 1876.0 | -1.3% | -0.5 | 0.8x | 0.05 | -3.4% | -15.5% | 2.4% | +2% | +0.2% | 1.9% | -21% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHRIRAMFIN | 889.0 | +2.0% | +0.7 | 7.3x | 0.93 | -1.9% | -8.7% | 2.7% | +16% long build-up | +0.2% | 1.9% | -23% | down |
| ACUTAAS | 4253.6 | +1.1% | +0.4 | 1.1x | 0.37 | +0.1% | +7.0% | 2.6% | +14% long build-up | +0.1% | 2.9% | -3% | up |
| BOSCHLTD | 59100.0 | +2.0% | +0.9 | 1.4x | 1.00 | +3.9% | +19.6% | 2.2% | +11% long build-up | +0.2% | 1.9% | +0% | up 20d-up |
| OIL | 431.5 | +1.9% | +0.9 | 1.2x | 1.00 | +1.1% | -1.5% | 2.1% | +10% long build-up | +0.1% | - | -19% | mixed |
| COROMANDEL | 2120.0 | +1.2% | +0.3 | 3.0x | 1.00 | +6.3% | +7.5% | 3.3% | +9% long build-up | +0.2% | 2.3% | -15% | up |
| LUPIN | 2285.0 | +3.8% | +1.7 | 2.1x | 1.00 | +9.9% | +14.3% | 2.1% | +8% long build-up | +0.1% | 1.3% | -10% | up 20d-up |
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| BSE | 4317.1 | +9.2% | +2.7 | 4.7x | 0.96 | +5.7% | +14.7% | 3.1% | +7% long build-up | +0.2% | 2.1% | -3% | up 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PREMIERENE | 730.0 | -7.2% | -2.3 | 21.0x | 0.42 | -10.5% | -12.0% | 3.4% | +19% short build-up | +0.1% | 2.3% | -36% | down 20d-down |
| WAAREEENER | 2119.0 | -8.3% | -2.7 | 13.2x | 0.14 | -10.9% | -12.9% | 3.3% | +15% short build-up | +0.2% | 2.5% | -40% | down 20d-down |
| TRENT | 3195.9 | -0.8% | -0.3 | 12.0x | 0.35 | -0.9% | -0.9% | 3.0% | +12% short build-up | +0.2% | 1.8% | -8% | mixed |
| RADICO | 4270.0 | -3.5% | -1.1 | 3.4x | 0.24 | -8.2% | -8.4% | 3.3% | +11% short build-up | +0.2% | 2.8% | -11% | mixed |
| MPHASIS | 2394.6 | -0.8% | -0.2 | 1.8x | 0.00 | -0.3% | +1.6% | 3.5% | +9% short build-up | +0.1% | - | -20% | down |
| INDIGO | 5582.0 | -2.2% | -1.0 | 2.4x | 0.84 | -4.1% | +1.9% | 2.3% | +8% short build-up | +0.2% | 1.5% | -4% | mixed |
| DRREDDY | 1385.7 | -0.7% | -0.3 | 0.9x | 0.64 | +1.3% | -1.1% | 2.5% | +8% short build-up | +0.1% | - | -5% | mixed NR7 |
| OBEROIRLTY | 1840.3 | -0.6% | -0.2 | 1.2x | 0.48 | -2.5% | +1.7% | 2.9% | +6% short build-up | +0.2% | - | -8% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLENMARK | 3246.5 | -1.4% | -0.4 | 1.8x | 0.33 | +7.5% | +24.5% | 3.4% | -0% | +0.1% | - | -2% | up NR7 |
| DATAPATTNS | 5095.0 | +0.5% | +0.1 | 0.7x | 0.80 | +8.6% | +23.9% | 4.3% | +1% | -0.0% | - | -1% | up |
| FORCEMOT | 25305.0 | +0.5% | +0.1 | 0.8x | 0.53 | +2.8% | +23.8% | 3.9% | +4% long build-up | +0.2% | - | -4% | up NR7 |
| POLICYBZR | 1236.0 | +2.5% | +0.6 | 1.9x | 0.93 | +0.3% | +21.8% | 3.8% | +7% long build-up | +0.2% | - | -37% | up |
| ANGELONE | 402.7 | +1.0% | +0.3 | 0.5x | 0.90 | +3.9% | +19.7% | 3.4% | +3% long build-up | +0.2% | - | -2% | up |
| BOSCHLTD | 59100.0 | +2.0% | +0.9 | 1.4x | 1.00 | +3.9% | +19.6% | 2.2% | +11% long build-up | +0.2% | 1.9% | +0% | up 20d-up |
| BIOCON | 435.0 | +1.2% | +0.4 | 2.9x | 0.86 | +6.9% | +19.6% | 2.7% | +4% long build-up | +0.1% | 1.5% | -3% | up 20d-up |
| NAVINFLUOR | 12090.0 | +1.1% | +0.4 | 0.7x | 1.00 | +6.0% | +18.5% | 2.7% | +4% long build-up | -0.0% | - | +0% | up 20d-up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1650.7 | -1.2% | -0.4 | 0.4x | 0.53 | +3.4% | -23.1% | 3.0% | +1% | +0.2% | - | -29% | mixed |
| PATANJALI | 311.4 | -0.5% | -0.1 | 1.5x | 0.43 | -6.6% | -22.5% | 6.4% | +3% short build-up | +0.1% | - | -47% | down NR7 |
| ADANIGREEN | 1122.9 | +0.9% | +0.3 | 0.7x | 0.28 | -3.0% | -21.2% | 3.1% | -0% | +0.2% | - | -31% | down |
| PIIND | 1327.8 | -0.5% | -0.1 | 0.4x | 0.16 | -1.5% | -18.5% | 4.8% | +1% | -0.1% | - | -61% | down |
| HYUNDAI | 1876.0 | -1.3% | -0.5 | 0.8x | 0.05 | -3.4% | -15.5% | 2.4% | +2% | +0.2% | 1.9% | -21% | down 20d-down |
| UJJIVANSFB | 51.9 | -0.3% | -0.1 | 0.4x | 0.41 | -0.9% | -14.3% | 3.8% | -2% | +0.1% | - | -30% | down NR7 |
| AMBUJACEM | 341.0 | -1.1% | -0.4 | 1.7x | 0.23 | -6.9% | -14.1% | 2.6% | -0% | +0.2% | 7.4% | -40% | mixed 20d-down |
| INOXWIND | 49.0 | -0.8% | -0.2 | 1.0x | 0.41 | -2.8% | -14.0% | 3.6% | -0% | +0.2% | 3.2% | -63% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 59100.0 | +2.0% | +0.9 | 1.4x | 1.00 | +3.9% | +19.6% | 2.2% | +11% long build-up | +0.2% | 1.9% | +0% | up 20d-up |
| COFORGE | 2330.0 | +3.2% | +1.2 | 0.3x | 1.00 | +2.7% | +14.2% | 2.6% | +7% long build-up | +0.1% | - | +0% | up 20d-up |
| MARICO | 972.0 | +1.5% | +0.8 | 1.3x | 1.00 | +2.0% | +5.8% | 2.0% | +2% | +0.1% | - | +0% | up 20d-up |
| NAVINFLUOR | 12090.0 | +1.1% | +0.4 | 0.7x | 1.00 | +6.0% | +18.5% | 2.7% | +4% long build-up | -0.0% | - | +0% | up 20d-up |
| SUNPHARMA | 2170.8 | +4.6% | +2.0 | 3.5x | 0.95 | +12.7% | +14.2% | 2.2% | +8% long build-up | +0.1% | 1.3% | -0% | up 20d-up |
| CIPLA | 1589.5 | +4.5% | +2.0 | 2.4x | 0.93 | +6.2% | +12.1% | 2.1% | +6% long build-up | +0.1% | 1.4% | -0% | up 20d-up |
| NYKAA | 385.0 | +1.6% | +0.6 | 1.3x | 0.79 | +2.3% | +7.6% | 2.6% | +7% long build-up | +0.2% | 1.6% | -1% | up 20d-up |
| ETERNAL | 410.2 | -0.5% | -0.2 | 1.3x | 0.48 | +0.6% | +11.8% | 2.3% | +0% | +0.2% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

# F&O momentum data for 2026-12-17

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-16).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25666.7, last day -0.90%, 5 days -1.14%. Regime: **chop** (10-day efficiency 0.00, against 20/50-day averages: mixed).
- India VIX: 14.58.
- Momentum crash risk: **normal** (Nifty -1.9% from its 20-day high, above its 50-day average; VIX 0.96 times its 60-day median).
- Expected index gap: -0.22% (GIFT Nifty 25684.5 against the Nifty futures close 25740.0; GIFT's own change -0.86%). An estimate, not the open.
- Overnight: brent +4.27%, nasdaq +0.90%, spx +0.64%, usdinr +0.12%.
- Flows (units as Upstox reports them): FII cash net +1984 (2026-12-16); DII cash net -426 (2026-12-16); FII index futures 24% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -1.3% / -1.6%, Financials -1.0% / -0.7%, IT -2.7% / -6.2%, Auto -1.3% / +1.0%, Pharma -0.6% / +1.4%, Metal +0.1% / -2.4%, FMCG +0.3% / -1.1%, Energy -0.5% / -2.1%, Realty -0.5% / +0.8%.

## What past gaps did next (all F&O stocks, about one year, 20911 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5160 | 50% | 64% | +0.02% |
| down 1-2% | 2671 | 52% | 41% | +0.17% |
| down 2-4% | 931 | 43% | 28% | -0.29% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7220 | 46% | 70% | -0.03% |
| up 1-2% | 3382 | 50% | 46% | +0.07% |
| up 2-4% | 1028 | 53% | 24% | +0.23% |
| up 4+% | 326 | 40% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-16.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | yes | 12602.0 | 13071.5 | 12333.0 | 14548.5 | 2.3 | -3% | -0.2% | 1.05 | 2026-12-29 |
| ATHERENERG | UP | 99 | tight base | yes | 2050.1 | 2098.3 | 1916.5 | 2462.0 | 2.9 | -2% | +2.2% | 1.13 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2408.0 | 2478.1 | 2379.7 | 2675.0 | 3.1 | -3% | -1.7% | 1.83 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 981.0 | 1016.1 | 938.0 | 1172.4 | 2.9 | -3% | -0.3% | 1.07 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4205.0 | 4393.8 | 4125.8 | 4929.9 | 2.3 | -4% | -3.3% | 1.64 | 2026-12-29 |
| GLENMARK | UP | 97 | tight base | no | 3125.2 | 3152.5 | 2885.6 | 3686.2 | 2.6 | -1% | +2.2% | 1.05 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | yes | 1882.0 | 1961.0 | 1825.0 | 2232.8 | 3.0 | -4% | -0.9% | 0.93 | 2026-12-29 |
| NYKAA | UP | 95 | tight base | yes | 376.1 | 385.5 | 354.5 | 447.6 | 3.1 | -2% | -1.4% | 0.89 | 2026-12-29 |
| MCX | UP | 94 | tight base | no | 3955.0 | 4192.1 | 3915.0 | 4746.4 | 2.1 | -5% | -4.6% | 0.83 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | yes | 702.9 | 728.4 | 660.5 | 864.3 | 2.5 | -4% | -0.9% | 0.97 | 2026-12-29 |
| TORNTPHARM | UP | 93 | tight base | no | 5184.5 | 5268.3 | 4905.0 | 5995.0 | 3.4 | -1% | +3.1% | 0.88 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 907.0 | 936.2 | 890.0 | 1028.5 | 2.2 | -3% | -1.5% | 1.01 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 33.8 | 33.3 | 36.1 | 27.9 | 3.2 | -44% | -2.2% | 1.59 | 2026-12-29 |
| TMPV | DOWN | 3 | tight base | no | 257.4 | 253.2 | 269.9 | 219.6 | 2.4 | -37% | -1.3% | 0.90 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | yes | 181.4 | 180.5 | 193.5 | 154.6 | 2.8 | -55% | -3.7% | 1.44 | 2026-12-29 |
| TATAPOWER | DOWN | 6 | tight base | yes | 325.1 | 320.7 | 330.9 | 300.1 | 1.7 | -30% | +0.1% | 1.06 | 2026-12-29 |
| PAGEIND | DOWN | 6 | tight base | yes | 30540.0 | 30308.7 | 32390.0 | 26146.1 | 3.1 | -30% | -3.7% | 1.04 | 2026-12-29 |
| COCHINSHIP | DOWN | 7 | tight base | yes | 1094.0 | 1090.3 | 1179.5 | 911.8 | 3.3 | -41% | -4.8% | 1.60 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +0.3% | +1.7% | +8.7% | 71% |
| 2 | Chemicals | 7 | -1.2% | -1.1% | +4.9% | 43% |
| 3 | Automobile and Auto Components | 16 | -1.2% | +0.8% | +2.1% | 56% |
| 4 | Realty | 6 | -0.3% | +1.4% | +1.7% | 67% |
| 5 | Consumer Services | 9 | -0.5% | -1.4% | +0.9% | 33% |
| 6 | Fast Moving Consumer Goods | 14 | +0.3% | -0.5% | +0.4% | 29% |
| 7 | Information Technology | 13 | -2.6% | -5.4% | -0.2% | 0% |
| 8 | Consumer Durables | 10 | -1.1% | -0.8% | -0.4% | 30% |
| 9 | Capital Goods | 27 | -0.5% | -2.1% | -2.2% | 37% |
| 10 | Financial Services | 55 | -1.0% | -2.2% | -2.3% | 25% |
| 11 | Oil Gas & Consumable Fuels | 9 | -1.3% | -3.8% | -3.5% | 11% |
| 12 | Services | 5 | -0.0% | -1.0% | -5.3% | 40% |
| 13 | Construction Materials | 4 | -1.2% | -2.0% | -5.3% | 0% |
| 14 | Power | 8 | -0.3% | +0.2% | -6.0% | 62% |
| 15 | Telecommunication | 3 | -1.1% | -0.5% | -6.6% | 33% |
| 16 | Metals & Mining | 10 | -0.5% | -3.9% | -8.0% | 0% |
| 17 | Construction | 3 | -1.4% | -1.6% | -8.3% | 33% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| DATAPATTNS | Capital Goods (9) | GODREJPROP 0.55, BHARATFORG 0.53, JINDALSTEL 0.51, NMDC 0.50, BHEL 0.48 | GODREJPROP +0.2%, BHARATFORG -2.2%, JINDALSTEL +1.0%, NMDC -0.3%, BHEL +3.0% |
| SUNPHARMA | Healthcare (1) | TORNTPHARM 0.47 | TORNTPHARM +1.5% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.47 | COCHINSHIP -1.8% |
| MAHABANK | Financial Services (10) | BANKINDIA 0.66, CANBK 0.57, UNIONBANK 0.55, PNB 0.50, BANKBARODA 0.46 | BANKINDIA -6.4%, CANBK -2.9%, UNIONBANK -4.8%, PNB -1.4%, BANKBARODA -3.1% |
| BOSCHLTD | Automobile and Auto Components (3) | MOTHERSON 0.55, SYRMA 0.51, LICI 0.48, TIINDIA 0.47, HAL 0.46 | MOTHERSON -0.4%, SYRMA -0.9%, LICI -0.5%, TIINDIA -2.6%, HAL -0.4% |
| SBIN | Financial Services (10) | CANBK 0.60, PNB 0.60, BANKBARODA 0.58, INDIANB 0.56, BANKINDIA 0.49 | CANBK -2.9%, PNB -1.4%, BANKBARODA -3.1%, INDIANB -2.4%, BANKINDIA -6.4% |
| BANKINDIA | Financial Services (10) | PNB 0.76, CANBK 0.73, BANKBARODA 0.69, MAHABANK 0.66, UNIONBANK 0.64 | PNB -1.4%, CANBK -2.9%, BANKBARODA -3.1%, MAHABANK -9.0%, UNIONBANK -4.8% |
| UNIONBANK | Financial Services (10) | PNB 0.73, CANBK 0.69, BANKINDIA 0.64, BANKBARODA 0.59, INDIANB 0.56 | PNB -1.4%, CANBK -2.9%, BANKINDIA -6.4%, BANKBARODA -3.1%, INDIANB -2.4% |
| LUPIN | Healthcare (1) | - | - |
| PIIND | Chemicals (2) | CUMMINSIND 0.57, BHARATFORG 0.55, SOLARINDS 0.47 | CUMMINSIND -0.3%, BHARATFORG -2.2%, SOLARINDS -0.6% |
| SIEMENS | Capital Goods (9) | ABB 0.79, BHEL 0.65, ENRIN 0.63, CGPOWER 0.61, CUMMINSIND 0.58 | ABB +0.2%, BHEL +3.0%, ENRIN -0.1%, CGPOWER +0.2%, CUMMINSIND -0.3% |
| UJJIVANSFB | - | SHRIRAMFIN 0.60, AUBANK 0.50, BANDHANBNK 0.48, DELHIVERY 0.48 | SHRIRAMFIN -1.0%, AUBANK -0.0%, BANDHANBNK -2.3%, DELHIVERY -1.0% |
| LT | Construction (17) | - | - |
| SWIGGY | Consumer Services (5) | - | - |
| LTF | Financial Services (10) | CHOLAFIN 0.63, BAJAJFINSV 0.60, SBICARD 0.58, GODREJPROP 0.54, BAJFINANCE 0.54 | CHOLAFIN -0.6%, BAJAJFINSV -1.4%, SBICARD -1.4%, GODREJPROP +0.2%, BAJFINANCE -1.4% |
| MOTHERSON | Automobile and Auto Components (3) | BOSCHLTD 0.55, TVSMOTOR 0.54, SONACOMS 0.51, ASTRAL 0.50, TIINDIA 0.50 | BOSCHLTD +0.2%, TVSMOTOR -3.0%, SONACOMS -1.8%, ASTRAL -0.4%, TIINDIA -2.6% |
| RADICO | Fast Moving Consumer Goods (6) | VBL 0.61, OBEROIRLTY 0.47 | VBL +0.8%, OBEROIRLTY -0.5% |
| PATANJALI | Fast Moving Consumer Goods (6) | - | - |
| APLAPOLLO | Capital Goods (9) | TATASTEEL 0.59 | TATASTEEL +1.4% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.52, AUROPHARMA 0.48 | LAURUSLABS -5.8%, AUROPHARMA -1.8% |
| ATHERENERG | Automobile and Auto Components (3) | POLYCAB 0.54, ENRIN 0.47 | POLYCAB -0.7%, ENRIN -0.1% |
| ANANDRATHI | Financial Services (10) | - | - |
| SONACOMS | Automobile and Auto Components (3) | MOTHERSON 0.51, PGEL 0.50, AUROPHARMA 0.48, NMDC 0.46, BOSCHLTD 0.46 | MOTHERSON -0.4%, PGEL -1.6%, AUROPHARMA -1.8%, NMDC -0.3%, BOSCHLTD +0.2% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.46 | SONACOMS -1.8% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, SONACOMS 0.48 | DIVISLAB -2.5%, SONACOMS -1.8% |
| NYKAA | Consumer Services (5) | POLYCAB 0.46 | POLYCAB -0.7% |
| MCX | Financial Services (10) | BSE 0.52, ANGELONE 0.45, VMM 0.45 | BSE -0.5%, ANGELONE -2.1%, VMM -0.9% |
| KALYANKJIL | Consumer Durables (8) | KEI 0.48, MUTHOOTFIN 0.47, HINDZINC 0.46 | KEI -0.7%, MUTHOOTFIN +0.2%, HINDZINC -0.8% |
| TORNTPHARM | Healthcare (1) | SUNPHARMA 0.47 | SUNPHARMA +2.0% |
| INDHOTEL | Consumer Services (5) | - | - |
| SUZLON | Capital Goods (9) | INOXWIND 0.72, RVNL 0.64, IRFC 0.60, BHEL 0.58, UPL 0.55 | INOXWIND -1.5%, RVNL -1.4%, IRFC -1.4%, BHEL +3.0%, UPL -1.2% |
| TMPV | Automobile and Auto Components (3) | RVNL 0.47 | RVNL -1.4% |
| RVNL | Construction (17) | IRFC 0.76, BDL 0.66, HINDZINC 0.64, SUZLON 0.64, INOXWIND 0.64 | IRFC -1.4%, BDL -0.6%, HINDZINC -0.8%, SUZLON -0.4%, INOXWIND -1.5% |
| TATAPOWER | Power (14) | JSWENERGY 0.55, NBCC 0.52, SUPREMEIND 0.51, RVNL 0.49, IRFC 0.47 | JSWENERGY -0.5%, NBCC -1.6%, SUPREMEIND -0.5%, RVNL -1.4%, IRFC -1.4% |
| PAGEIND | Textiles (-) | ONGC 0.53 | ONGC -1.6% |
| COCHINSHIP | Capital Goods (9) | INOXWIND 0.66, MANAPPURAM 0.58, BDL 0.56, MUTHOOTFIN 0.50, MAZDOCK 0.49 | INOXWIND -1.5%, MANAPPURAM +0.7%, BDL -0.6%, MUTHOOTFIN +0.2%, MAZDOCK -1.5% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |
| GLENMARK | 3125.2 | +1.4% | +0.4 | 2.3x | 0.79 | +2.2% | +19.5% | 3.3% | +1% | -0.1% | 2.2% | -1% | up 20d-up |
| MAHABANK | 94.8 | -9.0% | -2.1 | 7.5x | 0.31 | -10.3% | -1.2% | 4.7% | +38% short build-up | -0.2% | 2.8% | -12% | mixed |
| BOSCHLTD | 58100.0 | +0.2% | +0.1 | 0.9x | 0.58 | +2.1% | +18.4% | 2.5% | +5% long build-up | -0.2% | 1.8% | -1% | up |
| SBIN | 1074.0 | -4.1% | -1.9 | 1.7x | 0.02 | -5.2% | -3.1% | 2.2% | +6% short build-up | -0.2% | 1.5% | -13% | mixed 20d-down |
| BANKINDIA | 163.3 | -6.4% | -1.7 | 1.1x | 0.05 | -10.1% | +2.5% | 4.0% | +7% short build-up | -0.2% | 2.4% | -11% | mixed |
| UNIONBANK | 195.7 | -4.8% | -1.4 | 1.5x | 0.11 | -7.3% | -5.9% | 3.6% | +2% | -0.1% | 2.1% | -11% | mixed 20d-down |
| LUPIN | 2151.0 | +2.4% | +1.1 | 1.5x | 0.86 | +1.3% | +10.3% | 2.2% | +6% long build-up | -0.1% | 1.5% | -15% | up |
| PIIND | 1312.0 | -3.8% | -0.8 | 1.7x | 0.20 | -18.2% | -21.5% | 4.9% | +0% | +0.1% | 2.5% | -62% | down 20d-down |
| SIEMENS | 3765.0 | +1.7% | +0.8 | 3.3x | 0.51 | +2.3% | +5.7% | 2.2% | +6% long build-up | -0.1% | 1.9% | -9% | up |
| UJJIVANSFB | 51.2 | -2.1% | -0.5 | 2.8x | 0.90 | -3.0% | -16.4% | 4.0% | +4% short build-up | -0.1% | 2.7% | -31% | down |
| LT | 4290.0 | +0.7% | +0.4 | 2.3x | 0.27 | +3.7% | +3.2% | 1.6% | +2% | -0.2% | 1.1% | -3% | up 20d-up |
| SWIGGY | 219.3 | +1.5% | +0.2 | 1.7x | 0.66 | +20.3% | +16.3% | 6.0% | +8% long build-up | -0.2% | 3.2% | -48% | mixed |
| LTF | 265.6 | -0.6% | -0.2 | 2.1x | 0.90 | -1.3% | -5.2% | 2.8% | +10% short build-up | -0.3% | 2.0% | -22% | mixed |
| MOTHERSON | 168.4 | -0.4% | -0.1 | 2.8x | 0.26 | -0.8% | +2.4% | 3.6% | +10% short build-up | -0.3% | 2.1% | -4% | up |
| RADICO | 4395.0 | -0.1% | -0.0 | 2.5x | 0.87 | -5.0% | -5.8% | 3.1% | +9% short build-up | -0.2% | 2.0% | -9% | mixed |
| PATANJALI | 330.0 | +0.1% | +0.0 | 3.7x | 0.22 | -16.9% | -18.5% | 5.6% | -3% | -0.1% | 3.6% | -43% | mixed |
| APLAPOLLO | 1589.7 | -0.1% | -0.0 | 1.1x | 0.53 | -1.6% | -27.4% | 3.2% | +11% short build-up | -0.2% | 1.6% | -31% | down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| NESTLEIND | 1315.0 | +2.0% | +1.1 | 1.5x | 0.80 | +1.4% | +1.6% | 1.8% | +1% | -0.2% | - | -15% | up |
| BHEL | 447.1 | +3.0% | +1.1 | 1.8x | 0.89 | +4.3% | +3.8% | 2.7% | -1% | -0.1% | - | -4% | up |
| LUPIN | 2151.0 | +2.4% | +1.1 | 1.5x | 0.86 | +1.3% | +10.3% | 2.2% | +6% long build-up | -0.1% | 1.5% | -15% | up |
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |
| MFSL | 1447.7 | +2.5% | +0.8 | 1.1x | 0.87 | +3.9% | +1.2% | 2.9% | +1% | -0.2% | - | -24% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAHABANK | 94.8 | -9.0% | -2.1 | 7.5x | 0.31 | -10.3% | -1.2% | 4.7% | +38% short build-up | -0.2% | 2.8% | -12% | mixed |
| LAURUSLABS | 2662.0 | -5.8% | -1.9 | 1.3x | 0.03 | -2.0% | +13.9% | 3.3% | +2% | -0.1% | - | -6% | up |
| SBIN | 1074.0 | -4.1% | -1.9 | 1.7x | 0.02 | -5.2% | -3.1% | 2.2% | +6% short build-up | -0.2% | 1.5% | -13% | mixed 20d-down |
| BANKINDIA | 163.3 | -6.4% | -1.7 | 1.1x | 0.05 | -10.1% | +2.5% | 4.0% | +7% short build-up | -0.2% | 2.4% | -11% | mixed |
| UNIONBANK | 195.7 | -4.8% | -1.4 | 1.5x | 0.11 | -7.3% | -5.9% | 3.6% | +2% | -0.1% | 2.1% | -11% | mixed 20d-down |
| HCLTECH | 1462.0 | -4.4% | -1.3 | 1.0x | 0.04 | -8.9% | +7.8% | 3.6% | +3% | -0.2% | - | -18% | up |
| BANKBARODA | 287.2 | -3.1% | -1.2 | 0.8x | 0.17 | -2.5% | +4.5% | 2.7% | +1% | -0.2% | - | -12% | up |
| RELIANCE | 1240.0 | -2.4% | -1.2 | 0.7x | 0.06 | -6.4% | -9.3% | 2.1% | +1% | -0.3% | - | -23% | mixed 20d-down |
| MOTILALOFS | 1257.1 | -3.7% | -1.1 | 0.6x | 0.10 | -1.8% | +1.4% | 3.3% | +3% | -0.2% | - | -5% | up |
| LTM | 4324.8 | -3.4% | -1.1 | 0.9x | 0.29 | -5.4% | +5.0% | 3.1% | +4% short build-up | -0.2% | - | -33% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAHABANK | 94.8 | -9.0% | -2.1 | 7.5x | 0.31 | -10.3% | -1.2% | 4.7% | +38% short build-up | -0.2% | 2.8% | -12% | mixed |
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| PATANJALI | 330.0 | +0.1% | +0.0 | 3.7x | 0.22 | -16.9% | -18.5% | 5.6% | -3% | -0.1% | 3.6% | -43% | mixed |
| CONCOR | 403.1 | +1.0% | +0.5 | 3.4x | 0.39 | -1.0% | -8.8% | 2.1% | +1% | -0.2% | - | -26% | down |
| SIEMENS | 3765.0 | +1.7% | +0.8 | 3.3x | 0.51 | +2.3% | +5.7% | 2.2% | +6% long build-up | -0.1% | 1.9% | -9% | up |
| MOTHERSON | 168.4 | -0.4% | -0.1 | 2.8x | 0.26 | -0.8% | +2.4% | 3.6% | +10% short build-up | -0.3% | 2.1% | -4% | up |
| UJJIVANSFB | 51.2 | -2.1% | -0.5 | 2.8x | 0.90 | -3.0% | -16.4% | 4.0% | +4% short build-up | -0.1% | 2.7% | -31% | down |
| RADICO | 4395.0 | -0.1% | -0.0 | 2.5x | 0.87 | -5.0% | -5.8% | 3.1% | +9% short build-up | -0.2% | 2.0% | -9% | mixed |
| LT | 4290.0 | +0.7% | +0.4 | 2.3x | 0.27 | +3.7% | +3.2% | 1.6% | +2% | -0.2% | 1.1% | -3% | up 20d-up |
| GLENMARK | 3125.2 | +1.4% | +0.4 | 2.3x | 0.79 | +2.2% | +19.5% | 3.3% | +1% | -0.1% | 2.2% | -1% | up 20d-up |
| LTF | 265.6 | -0.6% | -0.2 | 2.1x | 0.90 | -1.3% | -5.2% | 2.8% | +10% short build-up | -0.3% | 2.0% | -22% | mixed |
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| LT | 4290.0 | +0.7% | +0.4 | 2.3x | 0.27 | +3.7% | +3.2% | 1.6% | +2% | -0.2% | 1.1% | -3% | up 20d-up |
| GLENMARK | 3125.2 | +1.4% | +0.4 | 2.3x | 0.79 | +2.2% | +19.5% | 3.3% | +1% | -0.1% | 2.2% | -1% | up 20d-up |
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |
| TORNTPHARM | 5184.5 | +1.5% | +0.7 | 1.3x | 0.52 | +3.1% | +11.1% | 2.1% | +1% | -0.1% | 1.4% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BANDHANBNK | 151.1 | -2.3% | -0.7 | 1.9x | 0.24 | -5.7% | -13.5% | 3.3% | -0% | -0.3% | - | -32% | mixed 20d-down |
| PIIND | 1312.0 | -3.8% | -0.8 | 1.7x | 0.20 | -18.2% | -21.5% | 4.9% | +0% | +0.1% | 2.5% | -62% | down 20d-down |
| SBIN | 1074.0 | -4.1% | -1.9 | 1.7x | 0.02 | -5.2% | -3.1% | 2.2% | +6% short build-up | -0.2% | 1.5% | -13% | mixed 20d-down |
| VEDL | 226.8 | -1.6% | -0.6 | 1.6x | 0.15 | -6.7% | -11.1% | 2.7% | +1% | -0.1% | - | -71% | down 20d-down |
| AMBUJACEM | 351.0 | -2.1% | -0.8 | 1.6x | 0.31 | -4.3% | -10.1% | 2.6% | -0% | -0.3% | - | -39% | mixed 20d-down |
| PREMIERENE | 775.1 | -1.7% | -0.7 | 1.5x | 0.00 | -7.1% | -7.0% | 2.7% | +1% | -0.1% | - | -32% | down 20d-down |
| UNIONBANK | 195.7 | -4.8% | -1.4 | 1.5x | 0.11 | -7.3% | -5.9% | 3.6% | +2% | -0.1% | 2.1% | -11% | mixed 20d-down |
| INDIANB | 896.2 | -2.4% | -0.9 | 1.3x | 0.27 | -3.5% | -4.2% | 2.8% | +2% | -0.2% | - | -10% | mixed 20d-down |
| SUPREMEIND | 2978.9 | -0.5% | -0.2 | 1.1x | 0.32 | -4.7% | -7.8% | 2.5% | +1% | -0.1% | - | -27% | down 20d-down |
| CANBK | 126.0 | -2.9% | -1.0 | 1.0x | 0.19 | -7.3% | -6.0% | 3.1% | +1% | -0.2% | - | -23% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |
| SWIGGY | 219.3 | +1.5% | +0.2 | 1.7x | 0.66 | +20.3% | +16.3% | 6.0% | +8% long build-up | -0.2% | 3.2% | -48% | mixed |
| LODHA | 1249.0 | +0.1% | +0.0 | 0.6x | 0.34 | +5.2% | +3.8% | 4.0% | +7% long build-up | -0.2% | - | -7% | up |
| SIEMENS | 3765.0 | +1.7% | +0.8 | 3.3x | 0.51 | +2.3% | +5.7% | 2.2% | +6% long build-up | -0.1% | 1.9% | -9% | up |
| LUPIN | 2151.0 | +2.4% | +1.1 | 1.5x | 0.86 | +1.3% | +10.3% | 2.2% | +6% long build-up | -0.1% | 1.5% | -15% | up |
| BOSCHLTD | 58100.0 | +0.2% | +0.1 | 0.9x | 0.58 | +2.1% | +18.4% | 2.5% | +5% long build-up | -0.2% | 1.8% | -1% | up |
| MAXHEALTH | 1106.5 | +0.9% | +0.3 | 0.8x | 0.40 | +2.5% | +7.3% | 2.9% | +5% long build-up | -0.1% | - | -5% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAHABANK | 94.8 | -9.0% | -2.1 | 7.5x | 0.31 | -10.3% | -1.2% | 4.7% | +38% short build-up | -0.2% | 2.8% | -12% | mixed |
| AUBANK | 956.5 | -0.0% | -0.0 | 1.9x | 0.68 | -1.2% | -3.7% | 3.0% | +12% short build-up | -0.2% | - | -16% | mixed |
| APLAPOLLO | 1589.7 | -0.1% | -0.0 | 1.1x | 0.53 | -1.6% | -27.4% | 3.2% | +11% short build-up | -0.2% | 1.6% | -31% | down |
| COROMANDEL | 2055.9 | -2.5% | -0.9 | 1.4x | 0.35 | +3.5% | +4.2% | 3.0% | +10% short build-up | -0.2% | - | -18% | up |
| MOTHERSON | 168.4 | -0.4% | -0.1 | 2.8x | 0.26 | -0.8% | +2.4% | 3.6% | +10% short build-up | -0.3% | 2.1% | -4% | up |
| LTF | 265.6 | -0.6% | -0.2 | 2.1x | 0.90 | -1.3% | -5.2% | 2.8% | +10% short build-up | -0.3% | 2.0% | -22% | mixed |
| RADICO | 4395.0 | -0.1% | -0.0 | 2.5x | 0.87 | -5.0% | -5.8% | 3.1% | +9% short build-up | -0.2% | 2.0% | -9% | mixed |
| BANKINDIA | 163.3 | -6.4% | -1.7 | 1.1x | 0.05 | -10.1% | +2.5% | 4.0% | +7% short build-up | -0.2% | 2.4% | -11% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 25640.0 | -0.4% | -0.1 | 1.2x | 0.44 | +6.5% | +28.6% | 4.0% | -2% | -0.2% | - | -3% | up |
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| GLENMARK | 3125.2 | +1.4% | +0.4 | 2.3x | 0.79 | +2.2% | +19.5% | 3.3% | +1% | -0.1% | 2.2% | -1% | up 20d-up |
| NAVINFLUOR | 11689.0 | -0.7% | -0.3 | 0.8x | 0.44 | +1.6% | +19.1% | 2.7% | -1% | +0.0% | - | -2% | up |
| BOSCHLTD | 58100.0 | +0.2% | +0.1 | 0.9x | 0.58 | +2.1% | +18.4% | 2.5% | +5% long build-up | -0.2% | 1.8% | -1% | up |
| BIOCON | 422.2 | +0.3% | +0.1 | 1.2x | 0.45 | +7.0% | +17.5% | 2.7% | +0% | -0.2% | - | -6% | up |
| POLICYBZR | 1232.5 | +2.2% | +0.6 | 0.9x | 0.73 | +0.2% | +17.1% | 3.7% | -0% | -0.3% | - | -37% | up |
| SWIGGY | 219.3 | +1.5% | +0.2 | 1.7x | 0.66 | +20.3% | +16.3% | 6.0% | +8% long build-up | -0.2% | 3.2% | -48% | mixed |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1589.7 | -0.1% | -0.0 | 1.1x | 0.53 | -1.6% | -27.4% | 3.2% | +11% short build-up | -0.2% | 1.6% | -31% | down |
| PIIND | 1312.0 | -3.8% | -0.8 | 1.7x | 0.20 | -18.2% | -21.5% | 4.9% | +0% | +0.1% | 2.5% | -62% | down 20d-down |
| ADANIGREEN | 1131.5 | -1.4% | -0.4 | 0.4x | 0.26 | -4.6% | -20.9% | 3.4% | -0% | -0.2% | - | -31% | down 20d-down |
| PATANJALI | 330.0 | +0.1% | +0.0 | 3.7x | 0.22 | -16.9% | -18.5% | 5.6% | -3% | -0.1% | 3.6% | -43% | mixed |
| KARURVYSYA | 322.6 | +0.4% | +0.1 | 0.8x | 0.61 | -5.3% | -18.0% | 4.7% | +4% long build-up | -0.1% | - | -19% | down |
| INOXWIND | 49.4 | -1.5% | -0.5 | 0.6x | 0.07 | -3.8% | -17.3% | 3.3% | -1% | -0.2% | - | -62% | down |
| UJJIVANSFB | 51.2 | -2.1% | -0.5 | 2.8x | 0.90 | -3.0% | -16.4% | 4.0% | +4% short build-up | -0.1% | 2.7% | -31% | down |
| CUB | 195.2 | -3.4% | -0.7 | 0.9x | 0.08 | -9.8% | -16.0% | 4.9% | +2% | -0.1% | - | -23% | mixed 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SUNPHARMA | 2084.3 | +2.0% | +0.9 | 2.1x | 1.00 | +7.6% | +11.5% | 2.2% | +11% long build-up | -0.1% | 1.2% | +0% | up 20d-up |
| INDIGO | 5800.0 | +0.1% | +0.1 | 0.6x | 0.80 | +2.6% | +3.4% | 2.0% | -1% | -0.2% | - | -0% | up |
| GLENMARK | 3125.2 | +1.4% | +0.4 | 2.3x | 0.79 | +2.2% | +19.5% | 3.3% | +1% | -0.1% | 2.2% | -1% | up 20d-up |
| DATAPATTNS | 5049.0 | +8.7% | +1.8 | 4.5x | 0.94 | +9.5% | +19.8% | 4.5% | +17% long build-up | +0.0% | 3.2% | -1% | up 20d-up |
| APOLLOHOSP | 9566.0 | -0.1% | -0.1 | 0.8x | 0.44 | +2.2% | +9.8% | 1.8% | +3% | -0.1% | - | -1% | up |
| EICHERMOT | 8430.0 | -0.3% | -0.2 | 0.6x | 0.42 | +2.4% | +7.7% | 2.0% | -1% | -0.2% | - | -1% | up |
| MARICO | 950.1 | -0.5% | -0.3 | 0.4x | 0.28 | +2.4% | +2.8% | 1.9% | +1% | -0.1% | - | -1% | up NR7 |
| BOSCHLTD | 58100.0 | +0.2% | +0.1 | 0.9x | 0.58 | +2.1% | +18.4% | 2.5% | +5% long build-up | -0.2% | 1.8% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

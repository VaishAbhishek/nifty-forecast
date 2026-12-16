# F&O momentum data for 2026-12-16

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-15).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25900.6, last day -0.12%, 5 days -0.13%. Regime: **chop** (10-day efficiency 0.01, against 20/50-day averages: up).
- India VIX: 14.25.
- Momentum crash risk: **normal** (Nifty -1.0% from its 20-day high, above its 50-day average; VIX 0.93 times its 60-day median).
- Expected index gap: -0.41% (GIFT Nifty 25908.5 against the Nifty futures close 26016.2; GIFT's own change -0.51%). An estimate, not the open.
- Overnight: brent -1.99%, nasdaq -0.95%, spx -1.28%, usdinr -0.22%.
- Flows (units as Upstox reports them): FII cash net +1068 (2026-12-15); DII cash net -2476 (2026-12-15); FII index futures 26% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -0.5% / -0.1%, Financials -0.4% / +0.3%, IT -0.2% / -2.3%, Auto +0.8% / +1.8%, Pharma +1.2% / +2.3%, Metal -0.3% / -3.0%, FMCG -0.5% / -2.2%, Energy -0.8% / -2.2%, Realty -0.6% / +0.0%.

## What past gaps did next (all F&O stocks, about one year, 20869 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5106 | 50% | 64% | +0.02% |
| down 1-2% | 2662 | 52% | 41% | +0.17% |
| down 2-4% | 931 | 43% | 29% | -0.31% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7241 | 47% | 70% | -0.02% |
| up 1-2% | 3382 | 50% | 46% | +0.07% |
| up 2-4% | 1028 | 53% | 24% | +0.23% |
| up 4+% | 326 | 40% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-15.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | yes | 12920.0 | 13020.0 | 12076.0 | 14908.1 | 3.1 | -1% | +1.7% | 1.12 | 2026-12-29 |
| ATHERENERG | UP | 99 | tight base | yes | 2061.0 | 2069.8 | 1910.6 | 2388.1 | 2.6 | -0% | +1.4% | 1.14 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2414.4 | 2478.2 | 2397.2 | 2640.2 | 2.5 | -3% | -1.2% | 1.18 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 999.0 | 1016.3 | 930.0 | 1188.8 | 3.0 | -1% | +2.2% | 1.06 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4189.7 | 4394.2 | 4045.2 | 5092.2 | 2.9 | -4% | -2.5% | 1.78 | 2026-12-29 |
| AUROPHARMA | UP | 97 | tight base | no | 1917.1 | 1960.9 | 1824.0 | 2234.7 | 3.0 | -2% | +1.4% | 1.00 | 2026-12-29 |
| GLENMARK | UP | 96 | tight base | no | 3083.1 | 3112.9 | 2885.6 | 3567.6 | 2.3 | -1% | +3.3% | 1.02 | 2026-12-29 |
| NYKAA | UP | 95 | tight base | no | 376.8 | 385.6 | 354.5 | 447.7 | 3.1 | -2% | +1.7% | 0.92 | 2026-12-29 |
| MCX | UP | 94 | tight base | no | 3963.0 | 4193.6 | 3907.0 | 4766.9 | 1.9 | -5% | -3.7% | 0.88 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | yes | 706.5 | 728.5 | 660.5 | 864.4 | 2.5 | -3% | +0.1% | 0.95 | 2026-12-29 |
| MAHABANK | UP | 93 | tight base | no | 104.3 | 108.0 | 97.0 | 129.8 | 2.8 | -3% | +4.1% | 1.06 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 911.4 | 936.2 | 890.0 | 1028.7 | 2.1 | -2% | +0.8% | 0.96 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 261.6 | 253.2 | 270.3 | 218.9 | 2.5 | -36% | -0.2% | 0.92 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | yes | 183.9 | 181.6 | 193.5 | 157.7 | 2.6 | -54% | -2.1% | 1.50 | 2026-12-29 |
| TATAPOWER | DOWN | 5 | tight base | yes | 324.8 | 320.7 | 332.8 | 296.4 | 2.1 | -30% | -0.9% | 1.13 | 2026-12-29 |
| MUTHOOTFIN | DOWN | 6 | tight base | no | 2494.9 | 2443.0 | 2649.0 | 2031.0 | 2.7 | -40% | -4.8% | 1.06 | 2026-12-29 |
| NMDC | DOWN | 6 | tight base | yes | 66.0 | 65.6 | 69.2 | 58.5 | 3.2 | -32% | -2.5% | 1.54 | 2026-12-29 |
| PAGEIND | DOWN | 7 | tight base | yes | 31200.0 | 30852.2 | 32390.0 | 27776.5 | 2.4 | -29% | -2.2% | 1.03 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +0.8% | +1.7% | +6.4% | 76% |
| 2 | Chemicals | 7 | +1.1% | -0.7% | +4.4% | 43% |
| 3 | Automobile and Auto Components | 16 | +1.0% | +1.8% | +3.5% | 81% |
| 4 | Realty | 6 | -0.8% | +1.1% | +2.5% | 67% |
| 5 | Information Technology | 13 | +0.5% | -1.4% | +1.4% | 15% |
| 6 | Consumer Services | 9 | +1.3% | +1.7% | +0.5% | 67% |
| 7 | Fast Moving Consumer Goods | 14 | -0.3% | -1.9% | -1.5% | 14% |
| 8 | Consumer Durables | 10 | +0.2% | -1.4% | -1.8% | 30% |
| 9 | Financial Services | 55 | -0.4% | -0.5% | -2.1% | 42% |
| 10 | Oil Gas & Consumable Fuels | 9 | -0.8% | -2.6% | -3.8% | 22% |
| 11 | Capital Goods | 27 | +0.0% | -2.5% | -4.8% | 30% |
| 12 | Services | 5 | +0.9% | -2.2% | -5.3% | 40% |
| 13 | Construction Materials | 4 | -0.8% | -1.4% | -5.3% | 25% |
| 14 | Power | 8 | +0.1% | -0.6% | -7.1% | 38% |
| 15 | Metals & Mining | 10 | -0.3% | -3.6% | -7.8% | 0% |
| 16 | Construction | 3 | -0.4% | -1.1% | -7.8% | 33% |
| 17 | Telecommunication | 3 | +1.0% | -0.6% | -8.6% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| RADICO | Fast Moving Consumer Goods (7) | VBL 0.61, OBEROIRLTY 0.49, SUPREMEIND 0.48 | VBL -1.9%, OBEROIRLTY -2.1%, SUPREMEIND -1.2% |
| PATANJALI | Fast Moving Consumer Goods (7) | - | - |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.47 | COCHINSHIP -0.1% |
| VMM | Consumer Services (6) | - | - |
| COROMANDEL | Chemicals (2) | LICI 0.50 | LICI +1.0% |
| GAIL | Oil Gas & Consumable Fuels (10) | PETRONET 0.48 | PETRONET -4.9% |
| MPHASIS | Information Technology (5) | TCS 0.58, HCLTECH 0.50, COFORGE 0.49, TECHM 0.47, INFY 0.47 | TCS +0.6%, HCLTECH +0.5%, COFORGE +0.0%, TECHM +1.0%, INFY -2.1% |
| SUNPHARMA | Healthcare (1) | - | - |
| SWIGGY | Consumer Services (6) | - | - |
| BIOCON | Healthcare (1) | - | - |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.50 | DIVISLAB +0.2% |
| JUBLFOOD | Consumer Services (6) | UNOMINDA 0.45 | UNOMINDA +2.4% |
| LT | Construction (16) | - | - |
| MCX | Financial Services (9) | BSE 0.52, ANGELONE 0.45 | BSE -1.4%, ANGELONE -1.0% |
| UPL | Chemicals (2) | IRFC 0.58, RVNL 0.56, SUZLON 0.56, BHEL 0.49, GODFRYPHLP 0.48 | IRFC -0.6%, RVNL -0.8%, SUZLON +0.8%, BHEL +1.1%, GODFRYPHLP +0.2% |
| SUPREMEIND | Capital Goods (11) | ASTRAL 0.70, GODFRYPHLP 0.58, TATAPOWER 0.52, WAAREEENER 0.50, RVNL 0.48 | ASTRAL -0.2%, GODFRYPHLP +0.2%, TATAPOWER -1.1%, WAAREEENER -1.2%, RVNL -0.8% |
| MANKIND | Healthcare (1) | TORNTPHARM 0.45 | TORNTPHARM +0.3% |
| MOTHERSON | Automobile and Auto Components (3) | TVSMOTOR 0.56, BOSCHLTD 0.55, SONACOMS 0.51, TIINDIA 0.51, ASTRAL 0.50 | TVSMOTOR +1.9%, BOSCHLTD +0.5%, SONACOMS +1.9%, TIINDIA +0.4%, ASTRAL -0.2% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.50, AUROPHARMA 0.46 | LAURUSLABS +1.9%, AUROPHARMA +0.9% |
| ATHERENERG | Automobile and Auto Components (3) | POLYCAB 0.56, ENRIN 0.49, ADANIGREEN 0.46, ABB 0.46 | POLYCAB +0.4%, ENRIN +0.6%, ADANIGREEN +0.1%, ABB +0.2% |
| ANANDRATHI | Financial Services (9) | - | - |
| SONACOMS | Automobile and Auto Components (3) | MOTHERSON 0.51, AUROPHARMA 0.50, ACUTAAS 0.48, PGEL 0.48, JSWENERGY 0.48 | MOTHERSON +0.8%, AUROPHARMA +0.9%, ACUTAAS -2.2%, PGEL +4.4%, JSWENERGY +0.2% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.48 | SONACOMS +1.9% |
| AUROPHARMA | Healthcare (1) | SONACOMS 0.50, UNOMINDA 0.48, DIVISLAB 0.46 | SONACOMS +1.9%, UNOMINDA +2.4%, DIVISLAB +0.2% |
| NYKAA | Consumer Services (6) | POLYCAB 0.48, APARINDS 0.47 | POLYCAB +0.4%, APARINDS +1.4% |
| KALYANKJIL | Consumer Durables (8) | KEI 0.48, MUTHOOTFIN 0.46 | KEI -0.6%, MUTHOOTFIN +0.7% |
| MAHABANK | Financial Services (9) | BANKINDIA 0.60, CANBK 0.56, PNB 0.52, UNIONBANK 0.47 | BANKINDIA +0.7%, CANBK -1.1%, PNB +0.2%, UNIONBANK +1.5% |
| INDHOTEL | Consumer Services (6) | - | - |
| TMPV | Automobile and Auto Components (3) | - | - |
| RVNL | Construction (16) | IRFC 0.76, BDL 0.68, HINDZINC 0.68, INOXWIND 0.65, SUZLON 0.63 | IRFC -0.6%, BDL -0.2%, HINDZINC +1.1%, INOXWIND +2.2%, SUZLON +0.8% |
| TATAPOWER | Power (14) | JSWENERGY 0.57, SUPREMEIND 0.52, NBCC 0.52, RVNL 0.51, IRFC 0.49 | JSWENERGY +0.2%, SUPREMEIND -1.2%, NBCC -0.4%, RVNL -0.8%, IRFC -0.6% |
| MUTHOOTFIN | Financial Services (9) | HINDZINC 0.72, MANAPPURAM 0.69, INOXWIND 0.61, RVNL 0.56, VEDL 0.55 | HINDZINC +1.1%, MANAPPURAM -1.8%, INOXWIND +2.2%, RVNL -0.8%, VEDL -1.5% |
| NMDC | Metals & Mining (15) | JINDALSTEL 0.62, HINDALCO 0.51, NBCC 0.49, SAIL 0.48, NATIONALUM 0.48 | JINDALSTEL -1.0%, HINDALCO -0.1%, NBCC -0.4%, SAIL +0.0%, NATIONALUM +0.2% |
| PAGEIND | Textiles (-) | ONGC 0.52, BDL 0.45 | ONGC -0.9%, BDL -0.2% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RADICO | 4400.0 | -4.5% | -1.5 | 2.3x | 0.16 | -6.7% | -5.7% | 3.0% | +8% short build-up | -0.4% | 2.0% | -8% | mixed 20d-down |
| PATANJALI | 329.5 | -6.9% | -1.4 | 7.2x | 0.29 | -17.4% | -17.8% | 5.4% | +23% short build-up | -0.2% | 3.4% | -43% | mixed |
| GLENMARK | 3083.1 | +4.4% | +1.3 | 1.7x | 0.87 | +3.3% | +17.1% | 3.2% | +2% | -0.2% | 2.1% | -1% | up 20d-up |
| VMM | 79.2 | -4.7% | -1.3 | 4.1x | 0.08 | -9.9% | -16.5% | 3.8% | +3% | -0.5% | 2.3% | -43% | down 20d-down |
| COROMANDEL | 2109.5 | +2.9% | +1.1 | 3.4x | 0.86 | +5.5% | +7.2% | 2.6% | +12% long build-up | -0.3% | 2.3% | -16% | up 20d-up |
| GAIL | 186.7 | -7.1% | -2.6 | 2.4x | 0.00 | -7.1% | -0.2% | 2.9% | +10% short build-up | -0.3% | 1.6% | -8% | mixed |
| MPHASIS | 2524.8 | +4.3% | +1.2 | 3.7x | 0.92 | +2.7% | +3.8% | 3.5% | +13% long build-up | -0.2% | 1.9% | -15% | mixed |
| SUNPHARMA | 2042.6 | +2.6% | +1.1 | 1.8x | 0.92 | +6.4% | +9.4% | 2.2% | +4% long build-up | -0.3% | 1.2% | -0% | up 20d-up |
| SWIGGY | 216.0 | +5.8% | +0.9 | 3.0x | 0.84 | +23.6% | +13.3% | 6.0% | +16% long build-up | -0.5% | 3.1% | -49% | mixed |
| BIOCON | 421.0 | +2.4% | +0.9 | 2.5x | 0.67 | +8.0% | +16.2% | 2.6% | +2% | -0.3% | 1.6% | -6% | up 20d-up |
| LAURUSLABS | 2826.5 | +1.9% | +0.7 | 0.8x | 0.88 | +2.8% | +27.3% | 2.8% | -0% | -0.1% | 1.8% | -0% | up 20d-up |
| JUBLFOOD | 429.3 | +4.8% | +1.7 | 5.0x | 0.77 | +4.1% | -0.4% | 2.7% | -5% short covering | -0.4% | 2.0% | -29% | mixed |
| LT | 4261.0 | +2.0% | +1.4 | 2.1x | 0.92 | +2.4% | +2.9% | 1.5% | +2% | -0.4% | 1.2% | -4% | up 20d-up |
| MCX | 3963.0 | -4.0% | -1.1 | 1.2x | 0.01 | -3.7% | +6.3% | 3.7% | +8% short build-up | -0.3% | 2.4% | -5% | up |
| UPL | 514.5 | -3.0% | -0.9 | 0.8x | 0.14 | -8.9% | -8.7% | 3.3% | -1% | -0.2% | 2.0% | -37% | mixed 20d-down |
| SUPREMEIND | 2995.0 | -1.2% | -0.5 | 2.5x | 0.00 | -5.0% | -8.3% | 2.5% | +1% | -0.2% | 1.9% | -26% | down 20d-down |
| MANKIND | 2822.1 | +0.6% | +0.3 | 1.0x | 0.62 | +1.7% | +7.4% | 1.7% | +2% | -0.1% | 3.6% | -1% | up 20d-up |
| MOTHERSON | 169.0 | +0.8% | +0.2 | 2.8x | 0.06 | +2.4% | +3.7% | 3.5% | +5% long build-up | -0.5% | 2.2% | -3% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JUBLFOOD | 429.3 | +4.8% | +1.7 | 5.0x | 0.77 | +4.1% | -0.4% | 2.7% | -5% short covering | -0.4% | 2.0% | -29% | mixed |
| LT | 4261.0 | +2.0% | +1.4 | 2.1x | 0.92 | +2.4% | +2.9% | 1.5% | +2% | -0.4% | 1.2% | -4% | up 20d-up |
| GLENMARK | 3083.1 | +4.4% | +1.3 | 1.7x | 0.87 | +3.3% | +17.1% | 3.2% | +2% | -0.2% | 2.1% | -1% | up 20d-up |
| PGEL | 570.0 | +4.4% | +1.2 | 1.7x | 0.80 | -1.5% | +7.1% | 3.5% | +2% | -0.3% | - | -12% | up |
| MPHASIS | 2524.8 | +4.3% | +1.2 | 3.7x | 0.92 | +2.7% | +3.8% | 3.5% | +13% long build-up | -0.2% | 1.9% | -15% | mixed |
| SUNPHARMA | 2042.6 | +2.6% | +1.1 | 1.8x | 0.92 | +6.4% | +9.4% | 2.2% | +4% long build-up | -0.3% | 1.2% | -0% | up 20d-up |
| COROMANDEL | 2109.5 | +2.9% | +1.1 | 3.4x | 0.86 | +5.5% | +7.2% | 2.6% | +12% long build-up | -0.3% | 2.3% | -16% | up 20d-up |
| SBILIFE | 1813.0 | +2.2% | +1.0 | 0.7x | 0.83 | -0.4% | -0.8% | 2.2% | -1% | -0.3% | - | -15% | mixed |
| BHARATFORG | 1975.0 | +3.1% | +1.0 | 1.2x | 0.86 | +0.4% | +15.2% | 3.2% | +1% | -0.3% | - | -14% | up |
| SWIGGY | 216.0 | +5.8% | +0.9 | 3.0x | 0.84 | +23.6% | +13.3% | 6.0% | +16% long build-up | -0.5% | 3.1% | -49% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GAIL | 186.7 | -7.1% | -2.6 | 2.4x | 0.00 | -7.1% | -0.2% | 2.9% | +10% short build-up | -0.3% | 1.6% | -8% | mixed |
| PETRONET | 330.9 | -4.9% | -1.9 | 1.8x | 0.10 | -2.6% | +1.5% | 2.7% | +1% | -0.3% | - | -6% | mixed |
| RADICO | 4400.0 | -4.5% | -1.5 | 2.3x | 0.16 | -6.7% | -5.7% | 3.0% | +8% short build-up | -0.4% | 2.0% | -8% | mixed 20d-down |
| PATANJALI | 329.5 | -6.9% | -1.4 | 7.2x | 0.29 | -17.4% | -17.8% | 5.4% | +23% short build-up | -0.2% | 3.4% | -43% | mixed |
| VMM | 79.2 | -4.7% | -1.3 | 4.1x | 0.08 | -9.9% | -16.5% | 3.8% | +3% | -0.5% | 2.3% | -43% | down 20d-down |
| MCX | 3963.0 | -4.0% | -1.1 | 1.2x | 0.01 | -3.7% | +6.3% | 3.7% | +8% short build-up | -0.3% | 2.4% | -5% | up |
| KFINTECH | 984.1 | -3.1% | -1.0 | 1.1x | 0.07 | +0.5% | +4.9% | 3.3% | +6% short build-up | -0.3% | - | -12% | up |
| UPL | 514.5 | -3.0% | -0.9 | 0.8x | 0.14 | -8.9% | -8.7% | 3.3% | -1% | -0.2% | 2.0% | -37% | mixed 20d-down |
| SYRMA | 1608.8 | -3.1% | -0.8 | 0.8x | 0.08 | -3.5% | +10.6% | 3.8% | +3% short build-up | -0.1% | - | -12% | mixed |
| INDUSINDBK | 963.7 | -2.3% | -0.8 | 0.8x | 0.00 | +2.8% | +5.4% | 2.8% | +2% | -0.5% | - | -11% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 329.5 | -6.9% | -1.4 | 7.2x | 0.29 | -17.4% | -17.8% | 5.4% | +23% short build-up | -0.2% | 3.4% | -43% | mixed |
| JUBLFOOD | 429.3 | +4.8% | +1.7 | 5.0x | 0.77 | +4.1% | -0.4% | 2.7% | -5% short covering | -0.4% | 2.0% | -29% | mixed |
| VMM | 79.2 | -4.7% | -1.3 | 4.1x | 0.08 | -9.9% | -16.5% | 3.8% | +3% | -0.5% | 2.3% | -43% | down 20d-down |
| MPHASIS | 2524.8 | +4.3% | +1.2 | 3.7x | 0.92 | +2.7% | +3.8% | 3.5% | +13% long build-up | -0.2% | 1.9% | -15% | mixed |
| COROMANDEL | 2109.5 | +2.9% | +1.1 | 3.4x | 0.86 | +5.5% | +7.2% | 2.6% | +12% long build-up | -0.3% | 2.3% | -16% | up 20d-up |
| SWIGGY | 216.0 | +5.8% | +0.9 | 3.0x | 0.84 | +23.6% | +13.3% | 6.0% | +16% long build-up | -0.5% | 3.1% | -49% | mixed |
| MOTHERSON | 169.0 | +0.8% | +0.2 | 2.8x | 0.06 | +2.4% | +3.7% | 3.5% | +5% long build-up | -0.5% | 2.2% | -3% | up |
| SUPREMEIND | 2995.0 | -1.2% | -0.5 | 2.5x | 0.00 | -5.0% | -8.3% | 2.5% | +1% | -0.2% | 1.9% | -26% | down 20d-down |
| BIOCON | 421.0 | +2.4% | +0.9 | 2.5x | 0.67 | +8.0% | +16.2% | 2.6% | +2% | -0.3% | 1.6% | -6% | up 20d-up |
| GAIL | 186.7 | -7.1% | -2.6 | 2.4x | 0.00 | -7.1% | -0.2% | 2.9% | +10% short build-up | -0.3% | 1.6% | -8% | mixed |
| ANANDRATHI | 2414.4 | -1.1% | -0.8 | 2.3x | 0.40 | -1.2% | +1.1% | 1.3% | +4% short build-up | -0.1% | 0.7% | -3% | up |
| RADICO | 4400.0 | -4.5% | -1.5 | 2.3x | 0.16 | -6.7% | -5.7% | 3.0% | +8% short build-up | -0.4% | 2.0% | -8% | mixed 20d-down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COROMANDEL | 2109.5 | +2.9% | +1.1 | 3.4x | 0.86 | +5.5% | +7.2% | 2.6% | +12% long build-up | -0.3% | 2.3% | -16% | up 20d-up |
| BIOCON | 421.0 | +2.4% | +0.9 | 2.5x | 0.67 | +8.0% | +16.2% | 2.6% | +2% | -0.3% | 1.6% | -6% | up 20d-up |
| LT | 4261.0 | +2.0% | +1.4 | 2.1x | 0.92 | +2.4% | +2.9% | 1.5% | +2% | -0.4% | 1.2% | -4% | up 20d-up |
| SUNPHARMA | 2042.6 | +2.6% | +1.1 | 1.8x | 0.92 | +6.4% | +9.4% | 2.2% | +4% long build-up | -0.3% | 1.2% | -0% | up 20d-up |
| GLENMARK | 3083.1 | +4.4% | +1.3 | 1.7x | 0.87 | +3.3% | +17.1% | 3.2% | +2% | -0.2% | 2.1% | -1% | up 20d-up |
| APOLLOHOSP | 9576.5 | +1.4% | +0.8 | 1.1x | 0.66 | +2.4% | +9.2% | 1.7% | +0% | -0.2% | - | -1% | up 20d-up |
| MANKIND | 2822.1 | +0.6% | +0.3 | 1.0x | 0.62 | +1.7% | +7.4% | 1.7% | +2% | -0.1% | 3.6% | -1% | up 20d-up |
| EICHERMOT | 8460.0 | +1.6% | +0.8 | 0.8x | 0.72 | +2.6% | +11.3% | 2.0% | +3% | -0.3% | - | -1% | up 20d-up |
| LAURUSLABS | 2826.5 | +1.9% | +0.7 | 0.8x | 0.88 | +2.8% | +27.3% | 2.8% | -0% | -0.1% | 1.8% | -0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VMM | 79.2 | -4.7% | -1.3 | 4.1x | 0.08 | -9.9% | -16.5% | 3.8% | +3% | -0.5% | 2.3% | -43% | down 20d-down |
| SUPREMEIND | 2995.0 | -1.2% | -0.5 | 2.5x | 0.00 | -5.0% | -8.3% | 2.5% | +1% | -0.2% | 1.9% | -26% | down 20d-down |
| RADICO | 4400.0 | -4.5% | -1.5 | 2.3x | 0.16 | -6.7% | -5.7% | 3.0% | +8% short build-up | -0.4% | 2.0% | -8% | mixed 20d-down |
| PREMIERENE | 788.6 | -1.1% | -0.4 | 1.5x | 0.27 | -6.3% | -4.1% | 2.7% | +2% | -0.1% | - | -30% | down 20d-down |
| CONCOR | 399.2 | -0.7% | -0.3 | 1.4x | 0.10 | -2.2% | -9.7% | 2.2% | +2% | -0.3% | - | -27% | down 20d-down |
| CUB | 202.1 | -2.2% | -0.5 | 0.9x | 0.06 | -5.9% | -13.3% | 4.9% | +0% | -0.2% | - | -20% | mixed 20d-down |
| AMBUJACEM | 358.5 | -1.8% | -0.8 | 0.8x | 0.10 | -4.0% | -6.2% | 2.4% | -0% | -0.5% | - | -37% | mixed 20d-down |
| ADANIENT | 2444.7 | -0.9% | -0.3 | 0.8x | 0.04 | -4.8% | -8.1% | 2.6% | +1% | -0.4% | - | -25% | down 20d-down |
| ADANIPORTS | 1837.9 | -1.3% | -0.6 | 0.8x | 0.09 | -3.6% | -2.9% | 2.3% | +1% | -0.2% | - | -7% | mixed 20d-down |
| UPL | 514.5 | -3.0% | -0.9 | 0.8x | 0.14 | -8.9% | -8.7% | 3.3% | -1% | -0.2% | 2.0% | -37% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 216.0 | +5.8% | +0.9 | 3.0x | 0.84 | +23.6% | +13.3% | 6.0% | +16% long build-up | -0.5% | 3.1% | -49% | mixed |
| MPHASIS | 2524.8 | +4.3% | +1.2 | 3.7x | 0.92 | +2.7% | +3.8% | 3.5% | +13% long build-up | -0.2% | 1.9% | -15% | mixed |
| COROMANDEL | 2109.5 | +2.9% | +1.1 | 3.4x | 0.86 | +5.5% | +7.2% | 2.6% | +12% long build-up | -0.3% | 2.3% | -16% | up 20d-up |
| APARINDS | 15055.0 | +1.4% | +0.4 | 0.8x | 0.55 | -3.9% | +1.5% | 3.7% | +9% long build-up | +0.2% | - | -22% | mixed |
| SONACOMS | 999.0 | +1.9% | +0.7 | 1.9x | 0.52 | +2.2% | +11.1% | 2.9% | +5% long build-up | -0.2% | 1.7% | -1% | up |
| MOTHERSON | 169.0 | +0.8% | +0.2 | 2.8x | 0.06 | +2.4% | +3.7% | 3.5% | +5% long build-up | -0.5% | 2.2% | -3% | up |
| TRENT | 3204.2 | +1.3% | +0.5 | 0.9x | 0.98 | -3.0% | +0.0% | 2.6% | +4% long build-up | -0.3% | - | -8% | mixed |
| BAJAJ-AUTO | 10763.0 | +1.2% | +0.4 | 1.3x | 0.57 | +5.0% | +0.3% | 2.8% | +4% long build-up | -0.4% | - | -14% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 329.5 | -6.9% | -1.4 | 7.2x | 0.29 | -17.4% | -17.8% | 5.4% | +23% short build-up | -0.2% | 3.4% | -43% | mixed |
| NAM-INDIA | 1048.4 | -1.2% | -0.4 | 1.6x | 0.39 | +6.8% | -2.7% | 3.2% | +11% short build-up | -0.5% | - | -17% | mixed |
| ICICILIFE | 463.5 | -0.1% | -0.0 | 1.0x | 0.49 | -0.8% | +0.5% | 2.8% | +10% short build-up | -0.3% | - | -34% | mixed |
| GAIL | 186.7 | -7.1% | -2.6 | 2.4x | 0.00 | -7.1% | -0.2% | 2.9% | +10% short build-up | -0.3% | 1.6% | -8% | mixed |
| RADICO | 4400.0 | -4.5% | -1.5 | 2.3x | 0.16 | -6.7% | -5.7% | 3.0% | +8% short build-up | -0.4% | 2.0% | -8% | mixed 20d-down |
| MCX | 3963.0 | -4.0% | -1.1 | 1.2x | 0.01 | -3.7% | +6.3% | 3.7% | +8% short build-up | -0.3% | 2.4% | -5% | up |
| ACUTAAS | 4189.7 | -2.2% | -0.8 | 0.8x | 0.10 | -2.5% | +6.1% | 2.8% | +7% short build-up | -0.2% | 3.0% | -4% | up |
| JINDALSTEL | 1089.7 | -1.0% | -0.4 | 0.6x | 0.24 | -5.4% | -4.3% | 2.4% | +7% short build-up | -0.3% | - | -17% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 25745.0 | +0.4% | +0.1 | 0.7x | 0.68 | +6.4% | +32.8% | 3.8% | -1% | -0.3% | - | -3% | up |
| LAURUSLABS | 2826.5 | +1.9% | +0.7 | 0.8x | 0.88 | +2.8% | +27.3% | 2.8% | -0% | -0.1% | 1.8% | -0% | up 20d-up |
| NAVINFLUOR | 11776.0 | +0.4% | +0.1 | 0.8x | 0.58 | +3.2% | +19.1% | 2.8% | +1% | +0.1% | - | -1% | up |
| BOSCHLTD | 58000.0 | +0.5% | +0.2 | 1.1x | 0.39 | +2.7% | +18.9% | 2.5% | +3% | -0.3% | - | -2% | up NR7 |
| GLENMARK | 3083.1 | +4.4% | +1.3 | 1.7x | 0.87 | +3.3% | +17.1% | 3.2% | +2% | -0.2% | 2.1% | -1% | up 20d-up |
| DIVISLAB | 12920.0 | +0.2% | +0.1 | 0.7x | 0.80 | +1.7% | +16.6% | 2.3% | +4% long build-up | -0.2% | 1.9% | -1% | up NR7 |
| BIOCON | 421.0 | +2.4% | +0.9 | 2.5x | 0.67 | +8.0% | +16.2% | 2.6% | +2% | -0.3% | 1.6% | -6% | up 20d-up |
| ANGELONE | 402.0 | -1.0% | -0.3 | 0.6x | 0.38 | +3.5% | +15.5% | 3.8% | +1% | -0.4% | - | -2% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1590.5 | -1.0% | -0.3 | 0.3x | 0.00 | +1.4% | -29.3% | 3.2% | -0% | -0.4% | - | -31% | down |
| PIIND | 1363.6 | +1.6% | +0.3 | 0.6x | 0.86 | -17.6% | -18.8% | 4.6% | -0% | +0.2% | - | -60% | down |
| ADANIGREEN | 1147.2 | +0.1% | +0.0 | 0.3x | 0.58 | -5.2% | -18.4% | 3.4% | -0% | -0.4% | - | -30% | down NR7 |
| PATANJALI | 329.5 | -6.9% | -1.4 | 7.2x | 0.29 | -17.4% | -17.8% | 5.4% | +23% short build-up | -0.2% | 3.4% | -43% | mixed |
| KARURVYSYA | 321.4 | +1.6% | +0.3 | 1.1x | 0.30 | -4.9% | -17.6% | 4.8% | -1% | -0.1% | - | -19% | mixed |
| VMM | 79.2 | -4.7% | -1.3 | 4.1x | 0.08 | -9.9% | -16.5% | 3.8% | +3% | -0.5% | 2.3% | -43% | down 20d-down |
| MANAPPURAM | 255.2 | -1.8% | -0.5 | 0.6x | 0.09 | -7.5% | -16.0% | 3.5% | -0% | -0.3% | - | -33% | down 20d-down |
| INOXWIND | 50.1 | +2.2% | +0.7 | 0.7x | 0.87 | -2.4% | -15.8% | 3.3% | -1% | -0.5% | - | -62% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | 2061.0 | +1.5% | +0.5 | 0.6x | 1.00 | +1.4% | +6.3% | 3.0% | +1% | -0.2% | 2.8% | -0% | up |
| SUNPHARMA | 2042.6 | +2.6% | +1.1 | 1.8x | 0.92 | +6.4% | +9.4% | 2.2% | +4% long build-up | -0.3% | 1.2% | -0% | up 20d-up |
| LAURUSLABS | 2826.5 | +1.9% | +0.7 | 0.8x | 0.88 | +2.8% | +27.3% | 2.8% | -0% | -0.1% | 1.8% | -0% | up 20d-up |
| INDIGO | 5793.0 | +0.9% | +0.4 | 1.0x | 0.75 | +2.1% | +4.5% | 2.0% | +0% | -0.4% | - | -0% | up |
| DIVISLAB | 12920.0 | +0.2% | +0.1 | 0.7x | 0.80 | +1.7% | +16.6% | 2.3% | +4% long build-up | -0.2% | 1.9% | -1% | up NR7 |
| MARICO | 955.0 | +1.6% | +0.8 | 0.9x | 1.00 | +1.3% | +4.5% | 1.9% | +2% | -0.3% | - | -1% | up |
| MANKIND | 2822.1 | +0.6% | +0.3 | 1.0x | 0.62 | +1.7% | +7.4% | 1.7% | +2% | -0.1% | 3.6% | -1% | up 20d-up |
| GLENMARK | 3083.1 | +4.4% | +1.3 | 1.7x | 0.87 | +3.3% | +17.1% | 3.2% | +2% | -0.2% | 2.1% | -1% | up 20d-up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

# F&O momentum data for 2027-01-01

Built 08:10 on the VM from Upstox. 224 stocks, 0 failed. Prices are the last completed session (2026-12-31).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25309.9, last day +0.92%, 5 days -0.85%. Regime: **drift** (10-day efficiency 0.27, against 20/50-day averages: mixed).
- India VIX: 13.37.
- Momentum crash risk: **normal** (Nifty -2.5% from its 20-day high, above its 50-day average; VIX 0.88 times its 60-day median).
- Expected index gap: -0.65% (GIFT Nifty 25205.5 against the Nifty futures close 25371.0; GIFT's own change -0.13%). An estimate, not the open.
- Overnight: brent +5.87%, nasdaq -0.87%, spx -0.89%, usdinr -0.10%.
- Flows (units as Upstox reports them): FII cash net +1493 (2026-12-31); DII cash net +1282 (2026-12-31); FII index futures 21% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank +0.5% / -0.1%, Financials +1.3% / -0.6%, IT +1.1% / -0.8%, Auto +1.5% / -0.9%, Pharma -1.1% / -1.1%, Metal +2.1% / -1.2%, FMCG +1.1% / -2.9%, Energy +1.2% / -0.4%, Realty +2.0% / +0.1%.

## What past gaps did next (all F&O stocks, about one year, 21667 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5355 | 50% | 64% | +0.04% |
| down 1-2% | 2801 | 52% | 41% | +0.18% |
| down 2-4% | 972 | 43% | 29% | -0.33% |
| down 4+% | 210 | 35% | 14% | -0.73% |
| up 0.5-1% | 7409 | 47% | 70% | -0.03% |
| up 1-2% | 3506 | 51% | 46% | +0.07% |
| up 2-4% | 1067 | 52% | 25% | +0.20% |
| up 4+% | 347 | 41% | 8% | -0.40% |

Futures open interest source: end-of-day snapshot of 2026-12-31.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | no | 13080.0 | 13329.7 | 12519.0 | 14951.2 | 2.6 | -2% | +1.5% | 1.49 | 2027-01-25 |
| LAURUSLABS | UP | 100 | tight base | no | 2687.0 | 2941.4 | 2596.0 | 3632.2 | 3.4 | -8% | -6.7% | 0.88 | 2027-01-25 |
| ATHERENERG | UP | 99 | tight base | yes | 2097.7 | 2261.5 | 2015.0 | 2754.6 | 3.2 | -7% | -2.9% | 1.50 | 2027-01-25 |
| GLENMARK | UP | 98 | tight base | no | 3361.3 | 3423.0 | 3105.1 | 4058.7 | 3.0 | -2% | +1.0% | 0.97 | 2027-01-25 |
| ACUTAAS | UP | 97 | tight base | yes | 4255.0 | 4582.7 | 4145.6 | 5456.9 | 3.0 | -7% | -6.0% | 1.39 | 2027-01-25 |
| AUROPHARMA | UP | 96 | tight base | no | 1922.6 | 1981.9 | 1870.7 | 2204.4 | 2.8 | -3% | -0.8% | 1.21 | 2027-01-25 |
| LENSKART | UP | 96 | tight base | no | 721.0 | 746.8 | 696.0 | 848.3 | 2.9 | -5% | +0.6% | 1.33 | 2027-01-25 |
| COFORGE | UP | 95 | tight base | yes | 2290.0 | 2359.4 | 2168.4 | 2741.4 | 3.0 | -3% | +0.1% | 1.01 | 2027-01-25 |
| KALYANKJIL | UP | 94 | tight base | yes | 694.8 | 736.7 | 658.4 | 893.4 | 2.9 | -5% | -3.0% | 1.37 | 2027-01-25 |
| NYKAA | UP | 94 | tight base | no | 385.6 | 387.9 | 369.6 | 424.6 | 2.0 | -0% | +2.1% | 1.08 | 2027-01-25 |
| MCX | UP | 93 | tight base | yes | 3908.5 | 4187.3 | 3780.0 | 5001.9 | 3.3 | -6% | -2.2% | 1.22 | 2027-01-25 |
| KOTAKBANK | UP | 92 | tight base | yes | 521.7 | 528.6 | 506.3 | 573.2 | 2.0 | -3% | +2.2% | 1.10 | 2027-01-25 |
| PIIND | DOWN | 0 | tight base | yes | 1259.9 | 1223.7 | 1368.9 | 933.3 | 2.6 | -63% | -2.6% | 0.56 | 2027-01-25 |
| NBCC | DOWN | 1 | tight base | yes | 69.5 | 67.5 | 73.3 | 55.7 | 3.2 | -45% | -4.1% | 1.68 | 2027-01-25 |
| AMBUJACEM | DOWN | 2 | tight base | no | 320.0 | 314.4 | 352.6 | 237.9 | 3.4 | -44% | -3.0% | 1.33 | 2027-01-25 |
| PAGEIND | DOWN | 3 | tight base | yes | 29000.0 | 28632.2 | 30715.0 | 24466.6 | 3.1 | -34% | -2.0% | 1.56 | 2027-01-25 |
| RVNL | DOWN | 3 | tight base | no | 173.9 | 169.8 | 188.1 | 133.1 | 3.3 | -57% | -5.5% | 1.92 | 2027-01-25 |
| TMPV | DOWN | 4 | tight base | yes | 246.4 | 240.3 | 259.8 | 201.2 | 2.9 | -40% | -2.6% | 1.54 | 2027-01-25 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 18 | -0.6% | -0.6% | +6.5% | 44% |
| 2 | Automobile and Auto Components | 16 | +1.0% | -0.7% | +3.2% | 44% |
| 3 | Chemicals | 7 | +0.8% | -2.6% | +1.1% | 14% |
| 4 | Consumer Services | 10 | +0.7% | +0.5% | +0.4% | 60% |
| 5 | Oil Gas & Consumable Fuels | 9 | +0.5% | +0.5% | +0.1% | 56% |
| 6 | Power | 8 | +1.6% | +0.6% | -1.0% | 75% |
| 7 | Services | 5 | +0.6% | -0.2% | -1.0% | 40% |
| 8 | Financial Services | 56 | +0.8% | -0.2% | -1.3% | 41% |
| 9 | Information Technology | 13 | +0.7% | -1.5% | -1.7% | 23% |
| 10 | Realty | 6 | +2.0% | -0.3% | -2.0% | 33% |
| 11 | Capital Goods | 28 | +0.8% | -2.7% | -2.1% | 18% |
| 12 | Metals & Mining | 11 | +2.0% | -1.0% | -2.2% | 9% |
| 13 | Telecommunication | 3 | +0.3% | -3.5% | -3.9% | 0% |
| 14 | Fast Moving Consumer Goods | 15 | +1.2% | -3.1% | -4.3% | 7% |
| 15 | Construction | 3 | +0.7% | -4.1% | -5.6% | 0% |
| 16 | Consumer Durables | 10 | -0.2% | -3.6% | -6.8% | 10% |
| 17 | Construction Materials | 4 | -1.0% | -2.1% | -7.9% | 25% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| CUPID | Fast Moving Consumer Goods (14) | - | - |
| ICICIGI | Financial Services (8) | - | - |
| YESBANK | Financial Services (8) | NESTLEIND 0.50, CANBK 0.47 | NESTLEIND -0.5%, CANBK -0.8% |
| POLYCAB | Capital Goods (11) | KEI 0.78, CGPOWER 0.58, BHARATFORG 0.55, BHEL 0.55, GVT&D 0.52 | KEI +7.6%, CGPOWER +3.7%, BHARATFORG +3.4%, BHEL +4.0%, GVT&D +2.1% |
| KEI | Capital Goods (11) | POLYCAB 0.78, MUTHOOTFIN 0.48, NBCC 0.46, BHEL 0.45 | POLYCAB +8.2%, MUTHOOTFIN +1.0%, NBCC +1.8%, BHEL +4.0% |
| ULTRACEMCO | Construction Materials (17) | GRASIM 0.50, SHREECEM 0.46 | GRASIM -1.8%, SHREECEM +0.0% |
| FORCEMOT | Automobile and Auto Components (2) | ABB 0.48 | ABB +2.4% |
| ETERNAL | Consumer Services (4) | - | - |
| VEDL | Metals & Mining (12) | HINDZINC 0.68, NATIONALUM 0.54, MUTHOOTFIN 0.52, RVNL 0.51, SAIL 0.50 | HINDZINC +1.1%, NATIONALUM +4.5%, MUTHOOTFIN +1.0%, RVNL +0.7%, SAIL +3.8% |
| BIOCON | Healthcare (1) | LENSKART 0.49, SONACOMS 0.47 | LENSKART -3.2%, SONACOMS +0.0% |
| NAVINFLUOR | Chemicals (3) | - | - |
| SUNPHARMA | Healthcare (1) | - | - |
| LENSKART | Consumer Services (4) | BIOCON 0.49 | BIOCON -3.9% |
| HBLENGINE | Capital Goods (11) | - | - |
| VOLTAS | Consumer Durables (16) | BLUESTARCO 0.64, PGEL 0.51, AMBER 0.46, CHOLAFIN 0.46, HYUNDAI 0.45 | BLUESTARCO -1.9%, PGEL -0.6%, AMBER +0.2%, CHOLAFIN +1.2%, HYUNDAI +0.4% |
| PATANJALI | Fast Moving Consumer Goods (14) | LLOYDSME 0.49 | LLOYDSME +3.1% |
| ASTRAL | Capital Goods (11) | SUPREMEIND 0.68, TIINDIA 0.59, APARINDS 0.52, LICI 0.51, MOTHERSON 0.51 | SUPREMEIND +0.3%, TIINDIA +0.0%, APARINDS +3.6%, LICI +0.5%, MOTHERSON -0.5% |
| WAAREEENER | Capital Goods (11) | PREMIERENE 0.66, SUZLON 0.45 | PREMIERENE +0.2%, SUZLON +1.1% |
| TDPOWERSYS | Capital Goods (11) | APARINDS 0.63, CGPOWER 0.60, ENRIN 0.59, GVT&D 0.58, SYRMA 0.51 | APARINDS +3.6%, CGPOWER +3.7%, ENRIN +0.3%, GVT&D +2.1%, SYRMA -3.4% |
| DIVISLAB | Healthcare (1) | AUROPHARMA 0.51, LAURUSLABS 0.48 | AUROPHARMA -1.3%, LAURUSLABS +2.1% |
| LAURUSLABS | Healthcare (1) | ACUTAAS 0.49, DIVISLAB 0.48 | ACUTAAS +1.3%, DIVISLAB -1.6% |
| ATHERENERG | Automobile and Auto Components (2) | ENRIN 0.52, MANKIND 0.50, GVT&D 0.48, POLYCAB 0.47 | ENRIN +0.3%, MANKIND +2.6%, GVT&D +2.1%, POLYCAB +8.2% |
| GLENMARK | Healthcare (1) | - | - |
| ACUTAAS | Healthcare (1) | LAURUSLABS 0.49, MANKIND 0.47 | LAURUSLABS +2.1%, MANKIND +2.6% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.51, SONACOMS 0.48 | DIVISLAB -1.6%, SONACOMS +0.0% |
| COFORGE | Information Technology (9) | PERSISTENT 0.72 | PERSISTENT -0.1% |
| KALYANKJIL | Consumer Durables (16) | - | - |
| NYKAA | Consumer Services (4) | SOLARINDS 0.54 | SOLARINDS -0.7% |
| MCX | Financial Services (8) | BSE 0.55, ANGELONE 0.50, CDSL 0.47 | BSE +4.6%, ANGELONE +3.9%, CDSL +2.7% |
| KOTAKBANK | Financial Services (8) | - | - |
| PIIND | Chemicals (3) | CUMMINSIND 0.61, BHARATFORG 0.53, OIL 0.48, CGPOWER 0.45 | CUMMINSIND +2.8%, BHARATFORG +3.4%, OIL +0.0%, CGPOWER +3.7% |
| NBCC | Construction (15) | DELHIVERY 0.68, RVNL 0.66, DIXON 0.65, IRFC 0.65, JIOFIN 0.60 | DELHIVERY +0.5%, RVNL +0.7%, DIXON +2.6%, IRFC +0.1%, JIOFIN +1.3% |
| AMBUJACEM | Construction Materials (17) | SHREECEM 0.50 | SHREECEM +0.0% |
| PAGEIND | Textiles (-) | ONGC 0.62 | ONGC -1.0% |
| RVNL | Construction (15) | IRFC 0.82, NBCC 0.66, SUZLON 0.65, HINDZINC 0.62, CGPOWER 0.60 | IRFC +0.1%, NBCC +1.8%, SUZLON +1.1%, HINDZINC +1.1%, CGPOWER +3.7% |
| TMPV | Automobile and Auto Components (2) | - | - |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | 198.2 | -32.1% | -2.6 | 0.8x | 0.00 | -51.5% | -54.0% | 18.0% | +13% short build-up | -0.4% | 15.3% | -58% | mixed 20d-down |
| ICICIGI | 1733.3 | +3.0% | +1.4 | 2.3x | 0.83 | +4.1% | +2.6% | 2.1% | +6% long build-up | -0.3% | 1.8% | -14% | up 20d-up |
| YESBANK | 21.0 | -4.5% | -1.1 | 2.9x | 0.44 | +13.8% | +19.3% | 4.1% | +10% short build-up | -0.1% | 2.4% | -18% | up |
| POLYCAB | 7300.0 | +8.2% | +2.8 | 9.2x | 0.46 | +2.2% | -3.2% | 2.7% | +5% long build-up | -0.4% | 1.9% | -28% | down |
| KEI | 3718.0 | +7.6% | +2.1 | 4.6x | 0.77 | +4.2% | -1.2% | 3.3% | +11% long build-up | -0.3% | 2.4% | -37% | mixed |
| ULTRACEMCO | 11590.0 | -3.4% | -1.5 | 1.7x | 0.44 | -2.9% | -6.5% | 2.4% | +6% short build-up | -0.7% | 1.4% | -12% | down 20d-down |
| FORCEMOT | 27200.0 | +2.4% | +0.7 | 0.6x | 0.98 | +1.8% | +19.7% | 3.3% | +2% | -0.5% | 2.7% | -0% | up 20d-up |
| ETERNAL | 417.0 | +0.8% | +0.4 | 0.6x | 1.00 | +1.6% | +11.6% | 2.1% | +1% | -0.7% | 2.0% | +0% | up 20d-up |
| VEDL | 229.0 | +5.3% | +1.9 | 3.1x | 0.77 | +2.8% | -4.1% | 2.7% | -3% | -0.5% | 2.0% | -71% | down |
| BIOCON | 431.1 | -3.9% | -1.4 | 1.1x | 0.34 | +0.8% | +18.0% | 2.9% | +0% | -0.3% | 1.7% | -4% | up |
| NAVINFLUOR | 11193.0 | -4.0% | -1.4 | 2.3x | 0.40 | -5.0% | +2.6% | 3.0% | +5% short build-up | +0.2% | 1.7% | -7% | mixed |
| SUNPHARMA | 2136.0 | -3.2% | -1.4 | 0.9x | 0.41 | -0.8% | +12.7% | 2.4% | -0% | -0.4% | 1.3% | -3% | up |
| LENSKART | 721.0 | -3.2% | -1.4 | 0.9x | 0.17 | +0.6% | +0.1% | 2.4% | +52% short build-up | -0.5% | 2.0% | -5% | up |
| HBLENGINE | 738.4 | -3.0% | -1.1 | 0.7x | 0.19 | +3.7% | +0.1% | 2.8% | +17% short build-up | +0.0% | 3.5% | -25% | mixed |
| VOLTAS | 1074.4 | -3.2% | -1.0 | 1.3x | 0.57 | -8.7% | -9.5% | 3.4% | +3% short build-up | -0.6% | 2.1% | -32% | mixed 20d-down |
| PATANJALI | 254.0 | +11.2% | +1.0 | 2.7x | 0.88 | -14.4% | -36.2% | 10.5% | -2% | -0.6% | 4.7% | -56% | down |
| ASTRAL | 1105.0 | -1.8% | -0.7 | 3.2x | 0.44 | -5.4% | -12.0% | 2.5% | +3% | -0.1% | 1.8% | -38% | down 20d-down |
| WAAREEENER | 1826.0 | -2.0% | -0.5 | 0.9x | 0.25 | -5.3% | -22.3% | 4.4% | -0% | -0.7% | 2.3% | -49% | down 20d-down |
| TDPOWERSYS | 575.1 | -0.8% | -0.2 | 1.3x | 0.25 | -9.4% | -11.9% | 4.5% | +41% short build-up | +0.3% | 2.9% | -33% | down 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POLYCAB | 7300.0 | +8.2% | +2.8 | 9.2x | 0.46 | +2.2% | -3.2% | 2.7% | +5% long build-up | -0.4% | 1.9% | -28% | down |
| KEI | 3718.0 | +7.6% | +2.1 | 4.6x | 0.77 | +4.2% | -1.2% | 3.3% | +11% long build-up | -0.3% | 2.4% | -37% | mixed |
| VEDL | 229.0 | +5.3% | +1.9 | 3.1x | 0.77 | +2.8% | -4.1% | 2.7% | -3% | -0.5% | 2.0% | -71% | down |
| BAJAJ-AUTO | 10840.0 | +4.2% | +1.8 | 1.6x | 1.00 | +4.7% | +5.3% | 2.2% | -1% | -0.6% | - | -13% | mixed |
| HINDALCO | 909.0 | +3.9% | +1.7 | 1.5x | 0.61 | -1.0% | -1.4% | 2.2% | -2% | -0.6% | - | -23% | down |
| POWERINDIA | 30400.0 | +5.2% | +1.4 | 1.2x | 0.93 | -1.4% | -5.8% | 3.4% | +2% | +0.2% | - | -22% | mixed |
| ICICIGI | 1733.3 | +3.0% | +1.4 | 2.3x | 0.83 | +4.1% | +2.6% | 2.1% | +6% long build-up | -0.3% | 1.8% | -14% | up 20d-up |
| ABCAPITAL | 408.2 | +3.3% | +1.4 | 1.0x | 1.00 | +1.6% | -1.1% | 2.3% | -0% | -0.8% | - | -5% | mixed |
| KOTAKBANK | 521.7 | +3.0% | +1.4 | 1.1x | 1.00 | +2.2% | +0.5% | 2.1% | +1% | -0.6% | 1.5% | -3% | up |
| TCS | 2518.9 | +3.6% | +1.4 | 0.6x | 0.98 | +0.8% | -0.1% | 2.5% | -1% | -0.6% | - | -25% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | 198.2 | -32.1% | -2.6 | 0.8x | 0.00 | -51.5% | -54.0% | 18.0% | +13% short build-up | -0.4% | 15.3% | -58% | mixed 20d-down |
| ULTRACEMCO | 11590.0 | -3.4% | -1.5 | 1.7x | 0.44 | -2.9% | -6.5% | 2.4% | +6% short build-up | -0.7% | 1.4% | -12% | down 20d-down |
| BIOCON | 431.1 | -3.9% | -1.4 | 1.1x | 0.34 | +0.8% | +18.0% | 2.9% | +0% | -0.3% | 1.7% | -4% | up |
| NAVINFLUOR | 11193.0 | -4.0% | -1.4 | 2.3x | 0.40 | -5.0% | +2.6% | 3.0% | +5% short build-up | +0.2% | 1.7% | -7% | mixed |
| SUNPHARMA | 2136.0 | -3.2% | -1.4 | 0.9x | 0.41 | -0.8% | +12.7% | 2.4% | -0% | -0.4% | 1.3% | -3% | up |
| LENSKART | 721.0 | -3.2% | -1.4 | 0.9x | 0.17 | +0.6% | +0.1% | 2.4% | +52% short build-up | -0.5% | 2.0% | -5% | up |
| YESBANK | 21.0 | -4.5% | -1.1 | 2.9x | 0.44 | +13.8% | +19.3% | 4.1% | +10% short build-up | -0.1% | 2.4% | -18% | up |
| HBLENGINE | 738.4 | -3.0% | -1.1 | 0.7x | 0.19 | +3.7% | +0.1% | 2.8% | +17% short build-up | +0.0% | 3.5% | -25% | mixed |
| VOLTAS | 1074.4 | -3.2% | -1.0 | 1.3x | 0.57 | -8.7% | -9.5% | 3.4% | +3% short build-up | -0.6% | 2.1% | -32% | mixed 20d-down |
| TATAPOWER | 321.0 | -1.5% | -0.9 | 0.8x | 0.68 | +0.7% | -1.7% | 1.8% | +0% | -0.2% | - | -31% | down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POLYCAB | 7300.0 | +8.2% | +2.8 | 9.2x | 0.46 | +2.2% | -3.2% | 2.7% | +5% long build-up | -0.4% | 1.9% | -28% | down |
| KEI | 3718.0 | +7.6% | +2.1 | 4.6x | 0.77 | +4.2% | -1.2% | 3.3% | +11% long build-up | -0.3% | 2.4% | -37% | mixed |
| ASTRAL | 1105.0 | -1.8% | -0.7 | 3.2x | 0.44 | -5.4% | -12.0% | 2.5% | +3% | -0.1% | 1.8% | -38% | down 20d-down |
| VEDL | 229.0 | +5.3% | +1.9 | 3.1x | 0.77 | +2.8% | -4.1% | 2.7% | -3% | -0.5% | 2.0% | -71% | down |
| YESBANK | 21.0 | -4.5% | -1.1 | 2.9x | 0.44 | +13.8% | +19.3% | 4.1% | +10% short build-up | -0.1% | 2.4% | -18% | up |
| PATANJALI | 254.0 | +11.2% | +1.0 | 2.7x | 0.88 | -14.4% | -36.2% | 10.5% | -2% | -0.6% | 4.7% | -56% | down |
| NATIONALUM | 283.6 | +4.5% | +1.3 | 2.5x | 0.41 | -3.0% | -6.9% | 3.3% | +2% | -0.5% | - | -36% | down |
| ICICIGI | 1733.3 | +3.0% | +1.4 | 2.3x | 0.83 | +4.1% | +2.6% | 2.1% | +6% long build-up | -0.3% | 1.8% | -14% | up 20d-up |
| NAVINFLUOR | 11193.0 | -4.0% | -1.4 | 2.3x | 0.40 | -5.0% | +2.6% | 3.0% | +5% short build-up | +0.2% | 1.7% | -7% | mixed |
| AUBANK | 965.5 | -1.4% | -0.6 | 1.9x | 0.88 | +1.2% | -0.8% | 2.3% | +10% short build-up | -0.5% | - | -16% | up |
| ASHOKLEY | 133.4 | +1.9% | +0.7 | 1.7x | 0.65 | -6.0% | -12.1% | 2.7% | +2% | -0.9% | - | -38% | down |
| ULTRACEMCO | 11590.0 | -3.4% | -1.5 | 1.7x | 0.44 | -2.9% | -6.5% | 2.4% | +6% short build-up | -0.7% | 1.4% | -12% | down 20d-down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ICICIGI | 1733.3 | +3.0% | +1.4 | 2.3x | 0.83 | +4.1% | +2.6% | 2.1% | +6% long build-up | -0.3% | 1.8% | -14% | up 20d-up |
| FORCEMOT | 27200.0 | +2.4% | +0.7 | 0.6x | 0.98 | +1.8% | +19.7% | 3.3% | +2% | -0.5% | 2.7% | -0% | up 20d-up |
| ETERNAL | 417.0 | +0.8% | +0.4 | 0.6x | 1.00 | +1.6% | +11.6% | 2.1% | +1% | -0.7% | 2.0% | +0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASTRAL | 1105.0 | -1.8% | -0.7 | 3.2x | 0.44 | -5.4% | -12.0% | 2.5% | +3% | -0.1% | 1.8% | -38% | down 20d-down |
| ULTRACEMCO | 11590.0 | -3.4% | -1.5 | 1.7x | 0.44 | -2.9% | -6.5% | 2.4% | +6% short build-up | -0.7% | 1.4% | -12% | down 20d-down |
| BLUESTARCO | 1567.0 | -1.9% | -0.5 | 1.4x | 0.69 | -4.3% | -9.8% | 3.7% | +4% short build-up | -0.5% | - | -23% | mixed 20d-down |
| PGEL | 518.0 | -0.6% | -0.2 | 1.3x | 0.79 | -5.0% | -9.8% | 3.9% | +2% | -0.4% | - | -20% | mixed 20d-down |
| VOLTAS | 1074.4 | -3.2% | -1.0 | 1.3x | 0.57 | -8.7% | -9.5% | 3.4% | +3% short build-up | -0.6% | 2.1% | -32% | mixed 20d-down |
| TDPOWERSYS | 575.1 | -0.8% | -0.2 | 1.3x | 0.25 | -9.4% | -11.9% | 4.5% | +41% short build-up | +0.3% | 2.9% | -33% | down 20d-down |
| WAAREEENER | 1826.0 | -2.0% | -0.5 | 0.9x | 0.25 | -5.3% | -22.3% | 4.4% | -0% | -0.7% | 2.3% | -49% | down 20d-down |
| CUPID | 198.2 | -32.1% | -2.6 | 0.8x | 0.00 | -51.5% | -54.0% | 18.0% | +13% short build-up | -0.4% | 15.3% | -58% | mixed 20d-down |
| ICICILIFE | 435.0 | -0.2% | -0.1 | 0.2x | 0.57 | -2.5% | -11.0% | 2.5% | +1% | -0.4% | - | -38% | mixed 20d-down NR7 |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LLOYDSME | 1490.6 | +3.1% | +0.8 | 1.6x | 1.00 | -6.3% | -1.9% | 3.9% | +25% long build-up | -0.1% | - | -30% | down |
| JUBLFOOD | 404.6 | +0.6% | +0.2 | 1.2x | 0.61 | -3.1% | -3.7% | 3.2% | +18% long build-up | -0.6% | - | -30% | down |
| KEI | 3718.0 | +7.6% | +2.1 | 4.6x | 0.77 | +4.2% | -1.2% | 3.3% | +11% long build-up | -0.3% | 2.4% | -37% | mixed |
| SBICARD | 522.0 | +0.2% | +0.1 | 0.4x | 0.73 | -2.8% | -9.7% | 2.1% | +7% long build-up | -0.7% | - | -42% | down NR7 |
| ICICIGI | 1733.3 | +3.0% | +1.4 | 2.3x | 0.83 | +4.1% | +2.6% | 2.1% | +6% long build-up | -0.3% | 1.8% | -14% | up 20d-up |
| MARICO | 937.0 | +1.2% | +0.5 | 0.8x | 0.68 | -2.5% | +1.3% | 2.1% | +6% long build-up | -0.5% | - | -4% | mixed |
| APARINDS | 14449.0 | +3.6% | +0.8 | 0.7x | 0.72 | -5.0% | -3.7% | 4.3% | +5% long build-up | +0.2% | - | -25% | mixed |
| POLYCAB | 7300.0 | +8.2% | +2.8 | 9.2x | 0.46 | +2.2% | -3.2% | 2.7% | +5% long build-up | -0.4% | 1.9% | -28% | down |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LENSKART | 721.0 | -3.2% | -1.4 | 0.9x | 0.17 | +0.6% | +0.1% | 2.4% | +52% short build-up | -0.5% | 2.0% | -5% | up |
| GROWW | 249.0 | -1.9% | -0.7 | 0.7x | 0.86 | +2.6% | +10.1% | 3.0% | +45% short build-up | -0.6% | - | -2% | up |
| TDPOWERSYS | 575.1 | -0.8% | -0.2 | 1.3x | 0.25 | -9.4% | -11.9% | 4.5% | +41% short build-up | +0.3% | 2.9% | -33% | down 20d-down |
| WOCKPHARMA | 2244.0 | -3.0% | -0.8 | 1.2x | 0.56 | -1.5% | -5.9% | 3.9% | +38% short build-up | -0.4% | - | -14% | mixed |
| HBLENGINE | 738.4 | -3.0% | -1.1 | 0.7x | 0.19 | +3.7% | +0.1% | 2.8% | +17% short build-up | +0.0% | 3.5% | -25% | mixed |
| CUPID | 198.2 | -32.1% | -2.6 | 0.8x | 0.00 | -51.5% | -54.0% | 18.0% | +13% short build-up | -0.4% | 15.3% | -58% | mixed 20d-down |
| KALYANKJIL | 694.8 | -2.8% | -0.8 | 1.5x | 0.54 | -3.0% | -2.3% | 3.9% | +11% short build-up | -0.2% | 3.2% | -5% | mixed |
| YESBANK | 21.0 | -4.5% | -1.1 | 2.9x | 0.44 | +13.8% | +19.3% | 4.1% | +10% short build-up | -0.1% | 2.4% | -18% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 27200.0 | +2.4% | +0.7 | 0.6x | 0.98 | +1.8% | +19.7% | 3.3% | +2% | -0.5% | 2.7% | -0% | up 20d-up |
| YESBANK | 21.0 | -4.5% | -1.1 | 2.9x | 0.44 | +13.8% | +19.3% | 4.1% | +10% short build-up | -0.1% | 2.4% | -18% | up |
| BIOCON | 431.1 | -3.9% | -1.4 | 1.1x | 0.34 | +0.8% | +18.0% | 2.9% | +0% | -0.3% | 1.7% | -4% | up |
| DATAPATTNS | 5075.0 | +0.6% | +0.2 | 0.5x | 1.00 | -2.7% | +16.1% | 3.9% | +3% | +0.2% | - | -6% | up |
| GLENMARK | 3361.3 | -1.5% | -0.5 | 0.5x | 0.82 | +1.0% | +15.4% | 3.1% | +1% | -0.2% | 2.1% | -2% | up |
| FORTIS | 910.2 | +0.2% | +0.1 | 0.2x | 1.00 | +0.5% | +12.9% | 2.7% | +1% | -0.3% | - | -10% | up |
| SUNPHARMA | 2136.0 | -3.2% | -1.4 | 0.9x | 0.41 | -0.8% | +12.7% | 2.4% | -0% | -0.4% | 1.3% | -3% | up |
| ETERNAL | 417.0 | +0.8% | +0.4 | 0.6x | 1.00 | +1.6% | +11.6% | 2.1% | +1% | -0.7% | 2.0% | +0% | up 20d-up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | 198.2 | -32.1% | -2.6 | 0.8x | 0.00 | -51.5% | -54.0% | 18.0% | +13% short build-up | -0.4% | 15.3% | -58% | mixed 20d-down |
| PATANJALI | 254.0 | +11.2% | +1.0 | 2.7x | 0.88 | -14.4% | -36.2% | 10.5% | -2% | -0.6% | 4.7% | -56% | down |
| WAAREEENER | 1826.0 | -2.0% | -0.5 | 0.9x | 0.25 | -5.3% | -22.3% | 4.4% | -0% | -0.7% | 2.3% | -49% | down 20d-down |
| PIIND | 1259.9 | +0.8% | +0.2 | 0.2x | 1.00 | -2.6% | -22.2% | 4.5% | +1% | +0.2% | 2.1% | -63% | down |
| CUB | 192.1 | +0.8% | +0.2 | 0.8x | 1.00 | -3.0% | -18.8% | 4.7% | +3% long build-up | -0.5% | - | -24% | down NR7 |
| AMBUJACEM | 320.0 | -0.2% | -0.1 | 0.7x | 0.66 | -3.0% | -15.5% | 3.5% | +2% | -0.8% | 2.1% | -44% | down NR7 |
| PREMIERENE | 694.0 | +0.2% | +0.1 | 0.6x | 0.83 | -1.0% | -15.5% | 4.2% | +1% | -0.3% | - | -39% | down |
| UPL | 473.2 | +2.3% | +0.8 | 0.5x | 1.00 | -2.7% | -15.4% | 2.8% | +0% | -0.4% | - | -42% | down NR7 |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ETERNAL | 417.0 | +0.8% | +0.4 | 0.6x | 1.00 | +1.6% | +11.6% | 2.1% | +1% | -0.7% | 2.0% | +0% | up 20d-up |
| SONACOMS | 1034.0 | +0.0% | +0.0 | 0.9x | 1.00 | +5.6% | +10.1% | 2.6% | +0% | -0.2% | - | +0% | up |
| FORCEMOT | 27200.0 | +2.4% | +0.7 | 0.6x | 0.98 | +1.8% | +19.7% | 3.3% | +2% | -0.5% | 2.7% | -0% | up 20d-up |
| NYKAA | 385.6 | +0.5% | +0.2 | 0.6x | 0.96 | +2.1% | +7.0% | 2.4% | +2% | -0.5% | 1.9% | -0% | up |
| MOTILALOFS | 1352.0 | +2.0% | +0.7 | 0.8x | 0.92 | +3.5% | +10.9% | 3.0% | +2% | -0.7% | - | -1% | up |
| EICHERMOT | 8485.5 | +1.5% | +0.8 | 1.1x | 0.87 | +1.0% | +4.8% | 1.9% | +0% | -0.5% | - | -1% | up |
| MANKIND | 2846.5 | +2.6% | +1.1 | 1.1x | 0.96 | +0.2% | +4.5% | 2.2% | +1% | -0.3% | - | -1% | up |
| INDHOTEL | 925.3 | +2.0% | +0.7 | 1.1x | 1.00 | +4.5% | +0.5% | 2.8% | +0% | -0.5% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

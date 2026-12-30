# F&O momentum data for 2026-12-30

Built 08:10 on the VM from Upstox. 224 stocks, 0 failed. Prices are the last completed session (2026-12-29).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25274.8, last day -0.46%, 5 days -1.13%. Regime: **drift** (10-day efficiency 0.58, against 20/50-day averages: mixed).
- India VIX: 13.10.
- Momentum crash risk: **normal** (Nifty -2.6% from its 20-day high, above its 50-day average; VIX 0.86 times its 60-day median).
- Expected index gap: +0.26% (GIFT Nifty 25492.5 against the Nifty futures close 25427.2; GIFT's own change +0.19%). An estimate, not the open.
- Overnight: brent -1.43%, nasdaq -0.63%, spx -0.37%, usdinr +0.09%.
- Flows (units as Upstox reports them): FII cash net +4731 (2026-12-29); DII cash net -2094 (2026-12-29); FII index futures 22% long; FII stock futures 55% long.
- Sector indices, last session and 5 sessions: Bank -0.9% / -0.1%, Financials -0.4% / -0.6%, IT -0.4% / -3.0%, Auto -0.1% / -1.0%, Pharma +0.5% / +1.5%, Metal -0.6% / -1.2%, FMCG -0.3% / -2.1%, Energy -0.4% / -0.7%, Realty -0.9% / -1.4%.

## What past gaps did next (all F&O stocks, about one year, 21572 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5333 | 50% | 64% | +0.03% |
| down 1-2% | 2771 | 52% | 41% | +0.18% |
| down 2-4% | 966 | 43% | 29% | -0.32% |
| down 4+% | 209 | 35% | 14% | -0.71% |
| up 0.5-1% | 7392 | 46% | 70% | -0.03% |
| up 1-2% | 3492 | 50% | 46% | +0.07% |
| up 2-4% | 1064 | 52% | 25% | +0.20% |
| up 4+% | 345 | 41% | 8% | -0.42% |

Futures open interest source: end-of-day snapshot of 2026-12-29.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | yes | 13253.0 | 13308.7 | 12505.0 | 14916.1 | 2.8 | -0% | +5.2% | 1.41 | 2027-01-25 |
| LAURUSLABS | UP | 100 | tight base | no | 2871.7 | 2939.6 | 2656.3 | 3506.2 | 3.4 | -2% | +6.7% | 0.87 | 2027-01-25 |
| ATHERENERG | UP | 99 | tight base | yes | 2160.0 | 2261.1 | 2004.4 | 2774.4 | 3.5 | -4% | -2.0% | 1.34 | 2027-01-25 |
| SONACOMS | UP | 98 | tight base | yes | 1010.0 | 1018.9 | 961.4 | 1133.9 | 2.3 | -1% | +2.5% | 1.09 | 2027-01-25 |
| ANANDRATHI | UP | 98 | pullback | yes | 2485.0 | 2522.1 | 2435.7 | 2695.0 | 1.8 | -4% | -1.0% | 1.03 | 2027-01-25 |
| NAVINFLUOR | UP | 97 | tight base | yes | 11730.0 | 12122.2 | 11460.0 | 13446.5 | 2.1 | -3% | -0.1% | 1.09 | 2027-01-25 |
| ACUTAAS | UP | 96 | tight base | no | 4468.3 | 4580.8 | 4145.6 | 5451.2 | 3.4 | -2% | +2.6% | 1.79 | 2027-01-25 |
| ETERNAL | UP | 96 | tight base | yes | 412.4 | 415.0 | 394.5 | 456.0 | 2.1 | -0% | +2.7% | 1.07 | 2027-01-25 |
| LENSKART | UP | 96 | tight base | yes | 715.5 | 737.7 | 696.0 | 821.2 | 2.7 | -6% | +0.3% | - | 2027-01-25 |
| KALYANKJIL | UP | 95 | tight base | yes | 726.0 | 736.4 | 680.0 | 849.2 | 2.3 | -1% | +6.1% | 1.14 | 2027-01-25 |
| AUROPHARMA | UP | 95 | tight base | no | 1950.1 | 1982.0 | 1870.7 | 2204.6 | 2.8 | -1% | +0.6% | 1.21 | 2027-01-25 |
| MCX | UP | 94 | tight base | yes | 3869.0 | 4187.6 | 3801.3 | 4960.1 | 3.1 | -7% | -4.6% | 1.23 | 2027-01-25 |
| NBCC | DOWN | 1 | tight base | no | 70.7 | 70.0 | 74.5 | 60.9 | 2.7 | -44% | -1.6% | 2.25 | 2027-01-25 |
| PATANJALI | DOWN | 1 | tight base | no | 297.0 | 289.2 | 356.7 | 154.1 | 3.5 | -49% | -2.9% | 0.69 | 2027-01-25 |
| RVNL | DOWN | 3 | tight base | no | 179.8 | 176.3 | 188.1 | 152.6 | 2.3 | -55% | -1.1% | 2.05 | 2027-01-25 |
| VMM | DOWN | 4 | tight base | no | 85.5 | 75.7 | 87.0 | 53.3 | 3.1 | -38% | +0.3% | 0.79 | 2027-01-25 |
| TMPV | DOWN | 4 | tight base | yes | 247.3 | 243.8 | 265.4 | 200.7 | 3.4 | -39% | -1.5% | 1.29 | 2027-01-25 |
| TATAPOWER | DOWN | 7 | tight base | yes | 316.1 | 313.0 | 330.6 | 277.8 | 3.5 | -32% | -2.5% | 1.39 | 2027-01-25 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 18 | +0.1% | +0.5% | +8.1% | 61% |
| 2 | Chemicals | 7 | -1.2% | -0.4% | +2.3% | 0% |
| 3 | Automobile and Auto Components | 16 | +0.2% | -0.9% | +2.2% | 44% |
| 4 | Consumer Services | 10 | -0.5% | -1.1% | +1.4% | 50% |
| 5 | Oil Gas & Consumable Fuels | 9 | -0.5% | -0.4% | +0.0% | 33% |
| 6 | Financial Services | 56 | -0.4% | -0.7% | -0.6% | 41% |
| 7 | Consumer Durables | 10 | -0.3% | -2.3% | -0.7% | 30% |
| 8 | Capital Goods | 28 | -0.9% | -3.1% | -0.9% | 18% |
| 9 | Metals & Mining | 11 | -0.3% | -1.4% | -1.4% | 18% |
| 10 | Power | 8 | -0.6% | -0.7% | -1.6% | 25% |
| 11 | Information Technology | 13 | -0.3% | -3.5% | -2.0% | 0% |
| 12 | Construction | 3 | -0.8% | -1.6% | -2.2% | 0% |
| 13 | Services | 5 | -0.3% | -1.1% | -2.8% | 20% |
| 14 | Fast Moving Consumer Goods | 15 | -0.9% | -2.5% | -4.1% | 0% |
| 15 | Realty | 6 | -1.3% | -2.7% | -5.0% | 33% |
| 16 | Telecommunication | 3 | -0.6% | -3.4% | -5.6% | 0% |
| 17 | Construction Materials | 4 | -0.7% | -0.2% | -8.3% | 25% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| TATACONSUM | Fast Moving Consumer Goods (14) | - | - |
| BANDHANBNK | Financial Services (6) | UJJIVANSFB 0.50, CAMS 0.46, SHRIRAMFIN 0.45 | UJJIVANSFB +0.8%, CAMS -0.7%, SHRIRAMFIN -1.1% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.54, MANKIND 0.49, AUROPHARMA 0.49 | LAURUSLABS +1.1%, MANKIND -0.5%, AUROPHARMA +1.0% |
| BEL | Capital Goods (8) | BDL 0.52, HAL 0.50, ADANIPOWER 0.49, MAZDOCK 0.45 | BDL -2.7%, HAL -3.4%, ADANIPOWER -0.7%, MAZDOCK -0.8% |
| ASHOKLEY | Capital Goods (8) | - | - |
| HBLENGINE | Capital Goods (8) | - | - |
| UPL | Chemicals (2) | IRFC 0.59, SUZLON 0.57, RVNL 0.47, BHEL 0.45 | IRFC -1.8%, SUZLON -0.6%, RVNL -1.6%, BHEL +0.1% |
| AMBUJACEM | Construction Materials (17) | SHREECEM 0.50, ULTRACEMCO 0.49 | SHREECEM +0.2%, ULTRACEMCO -0.9% |
| SUNPHARMA | Healthcare (1) | - | - |
| COLPAL | Fast Moving Consumer Goods (14) | BRITANNIA 0.61, DABUR 0.59, HINDUNILVR 0.50, RECLTD 0.49, BLUESTARCO 0.49 | BRITANNIA +1.6%, DABUR -0.9%, HINDUNILVR +0.0%, RECLTD -0.5%, BLUESTARCO +0.0% |
| YESBANK | Financial Services (6) | NESTLEIND 0.49, CANBK 0.46 | NESTLEIND -0.3%, CANBK -2.5% |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.54, AUROPHARMA 0.46 | DIVISLAB +2.3%, AUROPHARMA +1.0% |
| ATHERENERG | Automobile and Auto Components (3) | POLYCAB 0.56, ENRIN 0.49, MANKIND 0.48, GVT&D 0.47, SONACOMS 0.45 | POLYCAB +0.2%, ENRIN +0.4%, MANKIND -0.5%, GVT&D -0.1%, SONACOMS +0.5% |
| SONACOMS | Automobile and Auto Components (3) | MOTHERSON 0.53, PGEL 0.52, MANKIND 0.50, TIINDIA 0.47, ACUTAAS 0.47 | MOTHERSON +0.2%, PGEL -0.8%, MANKIND -0.5%, TIINDIA -0.2%, ACUTAAS -0.5% |
| ANANDRATHI | Financial Services (6) | - | - |
| NAVINFLUOR | Chemicals (2) | - | - |
| ACUTAAS | Healthcare (1) | SONACOMS 0.47 | SONACOMS +0.5% |
| ETERNAL | Consumer Services (4) | - | - |
| LENSKART | Consumer Services (4) | GMRAIRPORT 0.46 | GMRAIRPORT -0.3% |
| KALYANKJIL | Consumer Durables (7) | HINDZINC 0.48, MUTHOOTFIN 0.45 | HINDZINC -1.2%, MUTHOOTFIN +1.5% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.49, LAURUSLABS 0.46, SONACOMS 0.46 | DIVISLAB +2.3%, LAURUSLABS +1.1%, SONACOMS +0.5% |
| MCX | Financial Services (6) | BSE 0.54, ANGELONE 0.46, CDSL 0.46 | BSE +0.2%, ANGELONE +2.1%, CDSL +0.1% |
| NBCC | Construction (12) | DELHIVERY 0.70, IRFC 0.66, RVNL 0.65, DIXON 0.62, JIOFIN 0.59 | DELHIVERY +0.6%, IRFC -1.8%, RVNL -1.6%, DIXON -1.7%, JIOFIN -1.1% |
| PATANJALI | Fast Moving Consumer Goods (14) | - | - |
| RVNL | Construction (12) | IRFC 0.84, NBCC 0.65, HINDZINC 0.65, SUZLON 0.63, BDL 0.59 | IRFC -1.8%, NBCC -0.5%, HINDZINC -1.2%, SUZLON -0.6%, BDL -2.7% |
| VMM | Consumer Services (4) | SIEMENS 0.46, GVT&D 0.45, CGPOWER 0.45 | SIEMENS +0.2%, GVT&D -0.1%, CGPOWER -0.6% |
| TMPV | Automobile and Auto Components (3) | RVNL 0.46 | RVNL -1.6% |
| TATAPOWER | Power (10) | JSWENERGY 0.54, NBCC 0.51, IRFC 0.48 | JSWENERGY +0.2%, NBCC -0.5%, IRFC -1.8% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATACONSUM | 1095.8 | -2.6% | -1.0 | 3.7x | 0.78 | -5.1% | -1.5% | 2.7% | +3% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| BANDHANBNK | 145.1 | -3.6% | -1.1 | 4.7x | 0.27 | -5.1% | -14.3% | 3.3% | -28% long unwinding | +0.3% | 3.9% | -34% | down 20d-down |
| DIVISLAB | 13253.0 | +2.3% | +1.0 | 1.5x | 0.93 | +5.2% | +9.0% | 2.2% | -28% short covering | +0.1% | 1.9% | -0% | up 20d-up |
| BEL | 400.0 | -3.3% | -1.5 | 1.3x | 0.14 | -6.1% | -2.6% | 2.3% | -15% long unwinding | +0.1% | 1.6% | -16% | mixed 20d-down |
| ASHOKLEY | 134.2 | -3.4% | -1.5 | 1.3x | 0.00 | -6.8% | -11.8% | 2.4% | -33% long unwinding | +0.3% | 2.1% | -38% | down 20d-down |
| HBLENGINE | 740.2 | +3.4% | +1.2 | 1.8x | 0.93 | +2.7% | +0.3% | 2.8% | - | +0.0% | - | -25% | mixed |
| UPL | 477.7 | -2.5% | -0.9 | 0.6x | 0.00 | -4.2% | -16.1% | 3.0% | -26% long unwinding | +0.1% | 1.8% | -41% | down 20d-down |
| AMBUJACEM | 327.1 | -1.4% | -0.5 | 4.4x | 0.24 | +0.9% | -16.8% | 3.2% | -21% long unwinding | +0.3% | 6.5% | -43% | down NR7 |
| SUNPHARMA | 2167.5 | +0.9% | +0.4 | 1.0x | 0.66 | +0.3% | +10.0% | 2.0% | +7% long build-up | +0.2% | 1.3% | -1% | up |
| COLPAL | 1593.8 | -0.6% | -0.2 | 1.7x | 0.61 | -5.4% | -12.4% | 2.4% | -50% long unwinding | +0.3% | 1.5% | -31% | down 20d-down |
| YESBANK | 21.2 | +0.1% | +0.0 | 1.9x | 0.70 | +14.8% | +18.4% | 3.5% | -47% short covering | +0.1% | 3.0% | -18% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBLENGINE | 740.2 | +3.4% | +1.2 | 1.8x | 0.93 | +2.7% | +0.3% | 2.8% | - | +0.0% | - | -25% | mixed |
| ICICIGI | 1705.0 | +2.4% | +1.1 | 0.7x | 1.00 | +4.1% | -2.2% | 2.0% | -28% short covering | +0.1% | - | -16% | up |
| DIVISLAB | 13253.0 | +2.3% | +1.0 | 1.5x | 0.93 | +5.2% | +9.0% | 2.2% | -28% short covering | +0.1% | 1.9% | -0% | up 20d-up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KAYNES | 2584.9 | -5.1% | -1.9 | 1.3x | 0.05 | -1.8% | -5.5% | 2.8% | -57% long unwinding | +0.1% | - | -43% | down |
| BEL | 400.0 | -3.3% | -1.5 | 1.3x | 0.14 | -6.1% | -2.6% | 2.3% | -15% long unwinding | +0.1% | 1.6% | -16% | mixed 20d-down |
| ASHOKLEY | 134.2 | -3.4% | -1.5 | 1.3x | 0.00 | -6.8% | -11.8% | 2.4% | -33% long unwinding | +0.3% | 2.1% | -38% | down 20d-down |
| HAL | 5452.0 | -3.4% | -1.2 | 1.4x | 0.32 | -5.4% | +3.4% | 2.9% | -19% long unwinding | +0.1% | - | -9% | mixed |
| BANDHANBNK | 145.1 | -3.6% | -1.1 | 4.7x | 0.27 | -5.1% | -14.3% | 3.3% | -28% long unwinding | +0.3% | 3.9% | -34% | down 20d-down |
| TATACONSUM | 1095.8 | -2.6% | -1.0 | 3.7x | 0.78 | -5.1% | -1.5% | 2.7% | +3% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| BDL | 1073.8 | -2.7% | -1.0 | 0.8x | 0.11 | -5.8% | -4.1% | 2.9% | -28% long unwinding | +0.2% | - | -33% | mixed 20d-down |
| HINDALCO | 901.7 | -1.8% | -1.0 | 0.9x | 0.10 | -2.0% | -2.8% | 1.8% | -36% long unwinding | +0.2% | - | -23% | mixed |
| FEDERALBNK | 335.3 | -2.0% | -0.9 | 0.5x | 0.13 | -0.5% | -11.2% | 2.2% | -29% long unwinding | +0.2% | - | -11% | down |
| UPL | 477.7 | -2.5% | -0.9 | 0.6x | 0.00 | -4.2% | -16.1% | 3.0% | -26% long unwinding | +0.1% | 1.8% | -41% | down 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BANDHANBNK | 145.1 | -3.6% | -1.1 | 4.7x | 0.27 | -5.1% | -14.3% | 3.3% | -28% long unwinding | +0.3% | 3.9% | -34% | down 20d-down |
| AMBUJACEM | 327.1 | -1.4% | -0.5 | 4.4x | 0.24 | +0.9% | -16.8% | 3.2% | -21% long unwinding | +0.3% | 6.5% | -43% | down NR7 |
| TATACONSUM | 1095.8 | -2.6% | -1.0 | 3.7x | 0.78 | -5.1% | -1.5% | 2.7% | +3% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| IOC | 147.0 | +0.0% | +0.0 | 2.3x | 0.49 | +2.1% | +2.9% | 1.8% | -17% short covering | +0.2% | - | -22% | up |
| MANAPPURAM | 250.2 | -2.2% | -0.6 | 2.2x | 0.44 | +1.4% | -5.6% | 3.9% | -25% long unwinding | +0.2% | - | -34% | down |
| INDUSTOWER | 359.2 | -0.6% | -0.3 | 2.1x | 0.61 | -3.4% | -5.3% | 2.0% | -46% long unwinding | +0.2% | - | -25% | down |
| CUPID | 379.3 | +1.5% | +0.2 | 2.1x | 0.13 | -12.1% | -9.7% | 6.6% | - | +0.2% | - | -20% | mixed |
| YESBANK | 21.2 | +0.1% | +0.0 | 1.9x | 0.70 | +14.8% | +18.4% | 3.5% | -47% short covering | +0.1% | 3.0% | -18% | up |
| HBLENGINE | 740.2 | +3.4% | +1.2 | 1.8x | 0.93 | +2.7% | +0.3% | 2.8% | - | +0.0% | - | -25% | mixed |
| ALKEM | 5305.0 | -0.3% | -0.1 | 1.8x | 0.47 | +0.7% | -0.1% | 1.9% | -21% long unwinding | +0.2% | - | -11% | up |
| COLPAL | 1593.8 | -0.6% | -0.2 | 1.7x | 0.61 | -5.4% | -12.4% | 2.4% | -50% long unwinding | +0.3% | 1.5% | -31% | down 20d-down |
| DABUR | 375.7 | -0.9% | -0.4 | 1.6x | 0.21 | -3.0% | -7.4% | 2.4% | -32% long unwinding | +0.2% | - | -30% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | 13253.0 | +2.3% | +1.0 | 1.5x | 0.93 | +5.2% | +9.0% | 2.2% | -28% short covering | +0.1% | 1.9% | -0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BANDHANBNK | 145.1 | -3.6% | -1.1 | 4.7x | 0.27 | -5.1% | -14.3% | 3.3% | -28% long unwinding | +0.3% | 3.9% | -34% | down 20d-down |
| TATACONSUM | 1095.8 | -2.6% | -1.0 | 3.7x | 0.78 | -5.1% | -1.5% | 2.7% | +3% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| COLPAL | 1593.8 | -0.6% | -0.2 | 1.7x | 0.61 | -5.4% | -12.4% | 2.4% | -50% long unwinding | +0.3% | 1.5% | -31% | down 20d-down |
| INDIANB | 847.9 | -2.3% | -0.8 | 1.6x | 0.26 | -3.0% | -11.8% | 2.8% | -62% long unwinding | +0.3% | - | -15% | mixed 20d-down |
| BEL | 400.0 | -3.3% | -1.5 | 1.3x | 0.14 | -6.1% | -2.6% | 2.3% | -15% long unwinding | +0.1% | 1.6% | -16% | mixed 20d-down |
| ASHOKLEY | 134.2 | -3.4% | -1.5 | 1.3x | 0.00 | -6.8% | -11.8% | 2.4% | -33% long unwinding | +0.3% | 2.1% | -38% | down 20d-down |
| MARUTI | 12963.0 | -1.4% | -0.7 | 1.2x | 0.21 | -5.0% | -6.6% | 2.1% | -41% long unwinding | +0.3% | - | -25% | mixed 20d-down |
| NAUKRI | 1133.4 | -1.4% | -0.4 | 1.1x | 0.21 | -8.4% | -6.4% | 3.4% | -52% long unwinding | +0.2% | - | -19% | mixed 20d-down |
| COCHINSHIP | 1051.5 | -1.4% | -0.6 | 0.9x | 0.35 | -3.5% | -7.8% | 2.5% | -57% long unwinding | +0.2% | - | -43% | down 20d-down |
| IDEA | 10.5 | -1.9% | -0.6 | 0.9x | 0.21 | -3.9% | -9.4% | 3.1% | -60% long unwinding | +0.2% | - | -33% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BRITANNIA | 4713.8 | +1.6% | +0.8 | 1.1x | 0.98 | -2.5% | -5.6% | 2.0% | +11% long build-up | +0.2% | - | -25% | mixed |
| VOLTAS | 1146.7 | +0.8% | +0.3 | 0.3x | 0.94 | -2.5% | -1.5% | 2.9% | +7% long build-up | +0.2% | - | -28% | mixed NR7 |
| SUNPHARMA | 2167.5 | +0.9% | +0.4 | 1.0x | 0.66 | +0.3% | +10.0% | 2.0% | +7% long build-up | +0.2% | 1.3% | -1% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CIPLA | 1513.0 | -1.7% | -0.7 | 1.1x | 0.16 | -0.8% | +4.0% | 2.5% | +20% short build-up | +0.1% | - | -5% | up |
| RADICO | 4185.2 | -1.1% | -0.4 | 0.4x | 0.00 | -1.7% | -13.0% | 3.0% | +11% short build-up | +0.2% | - | -13% | down 20d-down NR7 |
| CHOLAFIN | 1747.4 | -0.3% | -0.2 | 0.6x | 0.38 | +0.2% | -3.1% | 2.1% | +10% short build-up | +0.3% | - | -10% | mixed |
| NESTLEIND | 1288.9 | -0.3% | -0.2 | 0.8x | 0.70 | -1.6% | -2.6% | 1.8% | +3% short build-up | +0.2% | - | -17% | mixed |
| SBILIFE | 1724.5 | -0.6% | -0.3 | 0.5x | 0.38 | -3.7% | -8.6% | 2.2% | +3% short build-up | +0.2% | - | -19% | mixed |
| TATACONSUM | 1095.8 | -2.6% | -1.0 | 3.7x | 0.78 | -5.1% | -1.5% | 2.7% | +3% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 26920.0 | +1.1% | +0.3 | 0.4x | 0.71 | +3.7% | +27.4% | 3.3% | -46% short covering | +0.2% | - | -1% | up |
| GLENMARK | 3312.9 | +1.3% | +0.4 | 0.5x | 0.68 | +0.7% | +19.2% | 3.1% | -30% short covering | +0.1% | - | -1% | up |
| YESBANK | 21.2 | +0.1% | +0.0 | 1.9x | 0.70 | +14.8% | +18.4% | 3.5% | -47% short covering | +0.1% | 3.0% | -18% | up |
| BIOCON | 432.0 | +0.5% | +0.2 | 0.6x | 0.67 | -0.6% | +18.3% | 2.5% | -24% short covering | +0.2% | - | -3% | up NR7 |
| DATAPATTNS | 5074.4 | -2.3% | -0.6 | 0.4x | 0.16 | -2.2% | +18.1% | 4.0% | -27% long unwinding | -0.1% | - | -6% | up |
| SWIGGY | 207.6 | -1.6% | -0.3 | 0.3x | 0.08 | -2.5% | +16.3% | 6.0% | -47% long unwinding | +0.3% | - | -50% | up |
| NAVINFLUOR | 11730.0 | -1.5% | -0.6 | 0.6x | 0.38 | -0.1% | +12.9% | 2.7% | -12% long unwinding | -0.1% | 1.9% | -3% | up |
| LAURUSLABS | 2871.7 | +1.1% | +0.4 | 0.5x | 0.97 | +6.7% | +11.6% | 2.9% | -47% short covering | +0.1% | 2.4% | -2% | up NR7 |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 297.0 | +0.7% | +0.1 | 0.8x | 0.96 | -2.9% | -24.5% | 6.5% | -43% short covering | +0.1% | 2.9% | -49% | down |
| PIIND | 1270.0 | -1.6% | -0.4 | 0.1x | 0.00 | -3.9% | -22.0% | 4.5% | -10% long unwinding | -0.1% | - | -63% | down |
| WAAREEENER | 1915.5 | -2.2% | -0.6 | 0.7x | 0.20 | -4.2% | -21.2% | 4.1% | -44% long unwinding | +0.3% | - | -46% | down |
| GODFRYPHLP | 1590.0 | -1.5% | -0.6 | 0.5x | 0.10 | -2.5% | -17.6% | 2.7% | -59% long unwinding | +0.4% | - | -45% | down 20d-down |
| AMBUJACEM | 327.1 | -1.4% | -0.5 | 4.4x | 0.24 | +0.9% | -16.8% | 3.2% | -21% long unwinding | +0.3% | 6.5% | -43% | down NR7 |
| PREMIERENE | 697.9 | -1.7% | -0.4 | 0.3x | 0.02 | +0.7% | -16.5% | 4.0% | -64% long unwinding | +0.1% | - | -38% | down NR7 |
| ADANIGREEN | 1066.0 | +0.1% | +0.0 | 0.5x | 0.95 | -2.6% | -16.4% | 3.3% | -45% short covering | +0.2% | - | -35% | down NR7 |
| UPL | 477.7 | -2.5% | -0.9 | 0.6x | 0.00 | -4.2% | -16.1% | 3.0% | -26% long unwinding | +0.1% | 1.8% | -41% | down 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 360ONE | 1295.0 | +2.0% | +0.7 | 1.2x | 1.00 | +2.1% | +3.6% | 2.8% | -14% short covering | +0.2% | - | -0% | up |
| DIVISLAB | 13253.0 | +2.3% | +1.0 | 1.5x | 0.93 | +5.2% | +9.0% | 2.2% | -28% short covering | +0.1% | 1.9% | -0% | up 20d-up |
| MOTILALOFS | 1325.0 | +2.3% | +0.7 | 1.1x | 0.95 | +1.2% | +8.7% | 3.1% | -29% short covering | +0.3% | - | -0% | up |
| ETERNAL | 412.4 | +0.1% | +0.0 | 0.8x | 0.79 | +2.7% | +8.0% | 2.4% | -15% short covering | +0.3% | 2.0% | -0% | up |
| SONACOMS | 1010.0 | +0.5% | +0.2 | 1.1x | 0.72 | +2.5% | +9.9% | 2.4% | -20% short covering | +0.1% | 1.8% | -1% | up |
| FORCEMOT | 26920.0 | +1.1% | +0.3 | 0.4x | 0.71 | +3.7% | +27.4% | 3.3% | -46% short covering | +0.2% | - | -1% | up |
| SUNPHARMA | 2167.5 | +0.9% | +0.4 | 1.0x | 0.66 | +0.3% | +10.0% | 2.0% | +7% long build-up | +0.2% | 1.3% | -1% | up |
| GROWW | 245.3 | +2.1% | +0.7 | 0.8x | 0.75 | +1.8% | +9.3% | 2.9% | - | +0.3% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

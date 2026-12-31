# F&O momentum data for 2026-12-31

Built 08:10 on the VM from Upstox. 224 stocks, 0 failed. Prices are the last completed session (2026-12-30).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25078.7, last day -0.78%, 5 days -1.52%. Regime: **drift** (10-day efficiency 0.63, against 20/50-day averages: mixed).
- India VIX: 13.39.
- Momentum crash risk: **normal** (Nifty -3.4% from its 20-day high, above its 50-day average; VIX 0.88 times its 60-day median).
- Expected index gap: +0.03% (GIFT Nifty 25237.5 against the Nifty futures close 25230.0; GIFT's own change -1.00%). An estimate, not the open.
- Overnight: brent -2.12%, nasdaq -1.05%, spx -0.99%, usdinr +0.12%.
- Flows (units as Upstox reports them): FII cash net -369 (2026-12-30); DII cash net +2479 (2026-12-30); FII index futures 22% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -0.3% / -0.1%, Financials -1.5% / -1.4%, IT -0.0% / -3.1%, Auto -0.8% / -1.4%, Pharma -0.2% / +0.5%, Metal -2.2% / -3.1%, FMCG -1.8% / -3.3%, Energy -1.1% / -1.3%, Realty +0.0% / -0.9%.

## What past gaps did next (all F&O stocks, about one year, 21578 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5339 | 50% | 64% | +0.04% |
| down 1-2% | 2776 | 52% | 41% | +0.18% |
| down 2-4% | 966 | 43% | 29% | -0.32% |
| down 4+% | 210 | 35% | 14% | -0.73% |
| up 0.5-1% | 7388 | 46% | 70% | -0.03% |
| up 1-2% | 3490 | 50% | 46% | +0.07% |
| up 2-4% | 1064 | 52% | 25% | +0.20% |
| up 4+% | 345 | 41% | 8% | -0.42% |

Futures open interest source: end-of-day snapshot of 2026-12-30.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | no | 13290.0 | 13327.9 | 12505.0 | 14973.7 | 2.8 | -0% | +2.8% | 1.47 | 2027-01-25 |
| ATHERENERG | UP | 99 | tight base | yes | 2100.0 | 2261.0 | 2027.2 | 2728.7 | 3.2 | -7% | -2.8% | 1.43 | 2027-01-25 |
| NAVINFLUOR | UP | 97 | tight base | yes | 11665.0 | 12120.4 | 11457.0 | 13447.3 | 2.2 | -4% | +0.2% | 1.13 | 2027-01-25 |
| LENSKART | UP | 96 | tight base | no | 745.0 | 746.7 | 696.0 | 848.0 | 3.1 | -2% | +4.6% | 1.59 | 2027-01-25 |
| ACUTAAS | UP | 96 | tight base | no | 4200.0 | 4582.7 | 4145.6 | 5457.0 | 3.0 | -8% | -5.5% | 1.47 | 2027-01-25 |
| ETERNAL | UP | 96 | tight base | yes | 413.5 | 416.3 | 394.5 | 460.0 | 2.6 | -0% | +3.9% | 1.17 | 2027-01-25 |
| AUROPHARMA | UP | 95 | tight base | no | 1948.0 | 1982.0 | 1870.7 | 2204.6 | 2.8 | -2% | -0.7% | 1.23 | 2027-01-25 |
| KALYANKJIL | UP | 94 | tight base | yes | 715.0 | 736.4 | 680.0 | 849.1 | 2.4 | -3% | +2.0% | 1.33 | 2027-01-25 |
| MCX | UP | 94 | tight base | yes | 3809.8 | 4187.4 | 3780.0 | 5002.1 | 3.3 | -9% | -4.8% | 1.27 | 2027-01-25 |
| NYKAA | UP | 93 | tight base | no | 383.8 | 388.0 | 369.6 | 424.7 | 1.9 | -1% | +0.5% | 1.12 | 2027-01-25 |
| KOTAKBANK | UP | 92 | tight base | yes | 506.3 | 528.6 | 506.3 | 573.1 | 2.1 | -6% | -1.6% | 1.33 | 2027-01-25 |
| COFORGE | UP | 92 | tight base | yes | 2291.0 | 2359.6 | 2168.4 | 2741.8 | 2.9 | -3% | -0.8% | 1.02 | 2027-01-25 |
| PIIND | DOWN | 0 | tight base | yes | 1250.0 | 1230.6 | 1368.9 | 953.9 | 2.5 | -63% | -1.6% | 0.59 | 2027-01-25 |
| RVNL | DOWN | 3 | tight base | no | 172.8 | 171.3 | 188.1 | 137.7 | 2.9 | -57% | -4.9% | 1.75 | 2027-01-25 |
| VMM | DOWN | 3 | tight base | no | 84.1 | 75.7 | 87.0 | 53.3 | 3.1 | -39% | +2.2% | 0.78 | 2027-01-25 |
| TMPV | DOWN | 4 | tight base | yes | 249.4 | 240.3 | 262.4 | 196.0 | 3.3 | -39% | -0.5% | 1.49 | 2027-01-25 |
| IRFC | DOWN | 7 | tight base | no | 74.6 | 73.6 | 79.2 | 62.5 | 2.5 | -46% | -2.3% | 2.69 | 2027-01-25 |
| RECLTD | DOWN | 10 | tight base | yes | 275.0 | 270.7 | 289.6 | 233.0 | 3.0 | -29% | -1.2% | 1.66 | 2027-01-25 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 18 | -0.1% | +0.1% | +7.4% | 56% |
| 2 | Automobile and Auto Components | 16 | -0.9% | -0.2% | +2.6% | 44% |
| 3 | Consumer Services | 10 | +0.3% | +1.9% | +2.3% | 70% |
| 4 | Chemicals | 7 | -1.2% | -1.6% | +1.7% | 29% |
| 5 | Oil Gas & Consumable Fuels | 9 | +0.1% | -0.0% | +1.0% | 44% |
| 6 | Financial Services | 56 | -1.2% | -0.7% | -1.7% | 41% |
| 7 | Services | 5 | +0.4% | +0.5% | -1.8% | 60% |
| 8 | Power | 8 | -1.2% | -1.3% | -1.9% | 38% |
| 9 | Information Technology | 13 | -0.1% | -3.3% | -2.6% | 0% |
| 10 | Metals & Mining | 11 | -2.5% | -2.8% | -2.8% | 0% |
| 11 | Realty | 6 | +0.2% | -1.7% | -3.2% | 17% |
| 12 | Capital Goods | 28 | -2.6% | -4.1% | -3.2% | 11% |
| 13 | Telecommunication | 3 | -0.5% | -2.0% | -4.4% | 0% |
| 14 | Consumer Durables | 10 | -2.9% | -4.0% | -4.4% | 10% |
| 15 | Construction Materials | 4 | +0.3% | +0.2% | -6.1% | 50% |
| 16 | Fast Moving Consumer Goods | 15 | -1.9% | -3.4% | -6.6% | 7% |
| 17 | Construction | 3 | -3.5% | -4.4% | -7.3% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| CUPID | Fast Moving Consumer Goods (16) | PATANJALI 0.49, SAIL 0.47 | PATANJALI -23.1%, SAIL -6.7% |
| KAYNES | Capital Goods (12) | SAIL 0.53, IDEA 0.52, NMDC 0.46, LLOYDSME 0.46 | SAIL -6.7%, IDEA -5.4%, NMDC -3.5%, LLOYDSME -6.5% |
| PATANJALI | Fast Moving Consumer Goods (16) | CUPID 0.49 | CUPID -23.0% |
| NATIONALUM | Metals & Mining (10) | HINDALCO 0.61, RVNL 0.56, JINDALSTEL 0.52, KPITTECH 0.52, HINDZINC 0.52 | HINDALCO -3.0%, RVNL -3.9%, JINDALSTEL -1.4%, KPITTECH -1.4%, HINDZINC -0.1% |
| BIOCON | Healthcare (1) | SONACOMS 0.48 | SONACOMS +2.4% |
| POLYCAB | Capital Goods (12) | KEI 0.73, ATHERENERG 0.57, CGPOWER 0.55, BHEL 0.54, ENRIN 0.53 | KEI -2.7%, ATHERENERG -2.8%, CGPOWER -5.3%, BHEL -6.2%, ENRIN -1.3% |
| GROWW | Financial Services (6) | MOTILALOFS 0.47 | MOTILALOFS +0.0% |
| NYKAA | Consumer Services (3) | SOLARINDS 0.53 | SOLARINDS +2.6% |
| GLENMARK | Healthcare (1) | - | - |
| SUNPHARMA | Healthcare (1) | - | - |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.50, MANKIND 0.49, AUROPHARMA 0.49 | LAURUSLABS -8.4%, MANKIND -1.9%, AUROPHARMA -0.1% |
| LENSKART | Consumer Services (3) | - | - |
| DIXON | Consumer Durables (14) | NBCC 0.64, NATIONALUM 0.52, DELHIVERY 0.51, UJJIVANSFB 0.49, RVNL 0.48 | NBCC -3.5%, NATIONALUM -5.8%, DELHIVERY +0.4%, UJJIVANSFB -2.8%, RVNL -3.9% |
| LLOYDSME | Metals & Mining (10) | IDEA 0.48, MANAPPURAM 0.47, KAYNES 0.46 | IDEA -5.4%, MANAPPURAM -6.0%, KAYNES -9.9% |
| SYRMA | Capital Goods (12) | TDPOWERSYS 0.51, GODFRYPHLP 0.45 | TDPOWERSYS -4.5%, GODFRYPHLP -1.2% |
| YESBANK | Financial Services (6) | NESTLEIND 0.49, CANBK 0.46 | NESTLEIND +0.1%, CANBK +0.4% |
| SONACOMS | Automobile and Auto Components (2) | MOTHERSON 0.51, MANKIND 0.51, AUROPHARMA 0.48, BIOCON 0.48, PGEL 0.47 | MOTHERSON -0.8%, MANKIND -1.9%, AUROPHARMA -0.1%, BIOCON +3.8%, PGEL -4.4% |
| PHOENIXLTD | Realty (11) | DLF 0.58, PRESTIGE 0.52, OBEROIRLTY 0.50, GODREJPROP 0.47 | DLF -0.9%, PRESTIGE -0.8%, OBEROIRLTY -0.7%, GODREJPROP +1.1% |
| ATHERENERG | Automobile and Auto Components (2) | POLYCAB 0.57, ENRIN 0.52, MANKIND 0.50, GVT&D 0.49 | POLYCAB -5.1%, ENRIN -1.3%, MANKIND -1.9%, GVT&D -6.3% |
| NAVINFLUOR | Chemicals (4) | - | - |
| ACUTAAS | Healthcare (1) | LAURUSLABS 0.50, MANKIND 0.48 | LAURUSLABS -8.4%, MANKIND -1.9% |
| ETERNAL | Consumer Services (3) | - | - |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.49, SONACOMS 0.48 | DIVISLAB +0.3%, SONACOMS +2.4% |
| KALYANKJIL | Consumer Durables (14) | HINDZINC 0.47, KEI 0.46, MUTHOOTFIN 0.46 | HINDZINC -0.1%, KEI -2.7%, MUTHOOTFIN -2.8% |
| MCX | Financial Services (6) | BSE 0.52, ANGELONE 0.48, CDSL 0.46 | BSE -6.3%, ANGELONE -3.5%, CDSL -2.6% |
| KOTAKBANK | Financial Services (6) | - | - |
| COFORGE | Information Technology (9) | PERSISTENT 0.72 | PERSISTENT +0.5% |
| PIIND | Chemicals (4) | CUMMINSIND 0.61, BHARATFORG 0.52, OIL 0.49, SOLARINDS 0.45 | CUMMINSIND -5.3%, BHARATFORG -3.9%, OIL +0.9%, SOLARINDS +2.6% |
| RVNL | Construction (17) | IRFC 0.82, NBCC 0.66, SUZLON 0.65, HINDZINC 0.62, CGPOWER 0.61 | IRFC -1.1%, NBCC -3.5%, SUZLON -4.8%, HINDZINC -0.1%, CGPOWER -5.3% |
| VMM | Consumer Services (3) | SIEMENS 0.47 | SIEMENS -1.2% |
| TMPV | Automobile and Auto Components (2) | - | - |
| IRFC | Financial Services (6) | RVNL 0.82, NBCC 0.66, SUZLON 0.58, UPL 0.57, CONCOR 0.54 | RVNL -3.9%, NBCC -3.5%, SUZLON -4.8%, UPL -3.1%, CONCOR -2.2% |
| RECLTD | Financial Services (6) | PFC 0.72, RVNL 0.53, COLPAL 0.50, IRFC 0.48 | PFC -0.9%, RVNL -3.9%, COLPAL -1.0%, IRFC -1.1% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | 292.1 | -23.0% | -2.9 | 5.2x | 0.18 | -27.5% | -32.3% | 10.4% | - | +0.0% | 8.4% | -39% | mixed 20d-down |
| KAYNES | 2328.0 | -9.9% | -2.9 | 4.5x | 0.10 | -10.1% | -14.4% | 3.9% | +21% short build-up | +0.0% | 9.3% | -49% | down 20d-down |
| PATANJALI | 228.4 | -23.1% | -2.8 | 6.6x | 0.12 | -24.1% | -42.9% | 10.8% | -1% | +0.0% | 5.8% | -61% | down 20d-down |
| NATIONALUM | 271.4 | -5.8% | -2.0 | 6.6x | 0.16 | -8.6% | -11.5% | 3.1% | +22% short build-up | +0.0% | 2.2% | -39% | down 20d-down |
| BIOCON | 448.4 | +3.8% | +1.4 | 1.8x | 1.00 | +3.8% | +20.5% | 2.6% | +6% long build-up | +0.0% | 1.8% | +0% | up 20d-up |
| POLYCAB | 6749.5 | -5.1% | -2.4 | 3.8x | 0.00 | -7.0% | -10.9% | 2.3% | +17% short build-up | +0.0% | 4.7% | -33% | down 20d-down |
| GROWW | 253.9 | +3.5% | +1.1 | 1.5x | 1.00 | +7.9% | +12.5% | 2.9% | - | +0.0% | 2.7% | +0% | up 20d-up |
| NYKAA | 383.8 | +2.6% | +1.0 | 4.6x | 0.90 | +0.5% | +6.9% | 2.5% | +11% long build-up | +0.0% | 1.9% | -1% | up |
| GLENMARK | 3412.5 | +3.0% | +1.0 | 1.9x | 1.00 | +2.5% | +17.1% | 3.0% | +4% long build-up | +0.0% | 2.6% | +0% | up 20d-up |
| SUNPHARMA | 2206.2 | +1.8% | +0.8 | 1.6x | 1.00 | +2.6% | +15.3% | 2.1% | +5% long build-up | +0.0% | 1.3% | +0% | up 20d-up |
| DIVISLAB | 13290.0 | +0.3% | +0.1 | 4.3x | 0.98 | +2.8% | +9.5% | 2.2% | -0% | +0.0% | 1.9% | -0% | up 20d-up |
| LENSKART | 745.0 | +4.1% | +1.8 | 4.5x | 1.00 | +4.6% | +2.3% | 2.2% | - | +0.0% | 2.6% | -2% | up |
| DIXON | 11400.0 | -5.9% | -1.7 | 11.8x | 0.71 | -9.6% | -14.3% | 3.7% | +8% short build-up | +0.0% | 2.3% | -24% | mixed 20d-down |
| LLOYDSME | 1445.9 | -6.5% | -1.7 | 9.7x | 0.04 | -4.7% | -4.0% | 4.2% | - | +0.0% | 3.4% | -32% | down 20d-down |
| SYRMA | 1709.0 | +5.4% | +1.2 | 2.3x | 1.00 | +1.1% | +5.8% | 4.1% | +22% long build-up | +0.0% | 3.1% | -6% | up |
| YESBANK | 22.0 | +3.8% | +1.1 | 2.0x | 1.00 | +20.2% | +24.2% | 3.5% | +8% long build-up | +0.0% | 2.8% | -15% | up 20d-up |
| SONACOMS | 1034.0 | +2.4% | +0.9 | 3.0x | 1.00 | +7.0% | +9.7% | 2.5% | +2% | +0.0% | 1.9% | +0% | up 20d-up |
| PHOENIXLTD | 2402.3 | +1.7% | +0.5 | 5.7x | 0.40 | +7.9% | +6.9% | 3.1% | +33% long build-up | +0.0% | 2.1% | -6% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATAPOWER | 326.0 | +3.1% | +1.8 | 1.1x | 1.00 | +1.1% | -1.2% | 1.7% | +1% | +0.0% | - | -30% | mixed |
| LENSKART | 745.0 | +4.1% | +1.8 | 4.5x | 1.00 | +4.6% | +2.3% | 2.2% | - | +0.0% | 2.6% | -2% | up |
| PAYTM | 1700.0 | +4.6% | +1.6 | 2.0x | 1.00 | +4.2% | -6.4% | 2.8% | +2% | +0.0% | - | -13% | mixed |
| DMART | 3520.0 | +3.2% | +1.5 | 1.9x | 1.00 | +1.8% | -1.8% | 2.1% | +2% | +0.0% | - | -24% | up |
| BIOCON | 448.4 | +3.8% | +1.4 | 1.8x | 1.00 | +3.8% | +20.5% | 2.6% | +6% long build-up | +0.0% | 1.8% | +0% | up 20d-up |
| NHPC | 78.5 | +2.6% | +1.4 | 1.3x | 1.00 | +1.9% | -1.9% | 1.8% | -0% | +0.0% | - | -10% | up |
| POWERGRID | 273.7 | +2.6% | +1.4 | 1.5x | 1.00 | +2.0% | +0.8% | 1.9% | +1% | +0.0% | - | -16% | up |
| RADICO | 4350.0 | +3.9% | +1.3 | 3.4x | 0.96 | +2.6% | -5.4% | 2.9% | +2% | +0.0% | - | -10% | down |
| FEDERALBNK | 345.0 | +2.9% | +1.3 | 1.7x | 1.00 | +2.1% | -5.0% | 2.2% | +2% | +0.0% | - | -9% | down |
| SYRMA | 1709.0 | +5.4% | +1.2 | 2.3x | 1.00 | +1.1% | +5.8% | 4.1% | +22% long build-up | +0.0% | 3.1% | -6% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | 292.1 | -23.0% | -2.9 | 5.2x | 0.18 | -27.5% | -32.3% | 10.4% | - | +0.0% | 8.4% | -39% | mixed 20d-down |
| KAYNES | 2328.0 | -9.9% | -2.9 | 4.5x | 0.10 | -10.1% | -14.4% | 3.9% | +21% short build-up | +0.0% | 9.3% | -49% | down 20d-down |
| PATANJALI | 228.4 | -23.1% | -2.8 | 6.6x | 0.12 | -24.1% | -42.9% | 10.8% | -1% | +0.0% | 5.8% | -61% | down 20d-down |
| LAURUSLABS | 2631.3 | -8.4% | -2.5 | 3.6x | 0.14 | -8.0% | +4.5% | 3.7% | +1% | +0.0% | - | -10% | mixed |
| POLYCAB | 6749.5 | -5.1% | -2.4 | 3.8x | 0.00 | -7.0% | -10.9% | 2.3% | +17% short build-up | +0.0% | 4.7% | -33% | down 20d-down |
| SAIL | 140.5 | -6.7% | -2.3 | 2.3x | 0.00 | -8.4% | -12.5% | 3.2% | -1% | +0.0% | - | -33% | down 20d-down |
| BHEL | 426.0 | -6.2% | -2.2 | 2.5x | 0.00 | -4.8% | -4.6% | 3.0% | +7% short build-up | +0.0% | - | -8% | mixed |
| NATIONALUM | 271.4 | -5.8% | -2.0 | 6.6x | 0.16 | -8.6% | -11.5% | 3.1% | +22% short build-up | +0.0% | 2.2% | -39% | down 20d-down |
| LICI | 388.5 | -3.7% | -2.0 | 0.9x | 0.11 | -5.4% | -5.5% | 2.0% | +2% | +0.0% | - | -14% | mixed 20d-down |
| BSE | 3966.0 | -6.3% | -1.9 | 1.7x | 0.00 | -7.5% | -2.8% | 3.5% | +12% short build-up | +0.0% | - | -11% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIXON | 11400.0 | -5.9% | -1.7 | 11.8x | 0.71 | -9.6% | -14.3% | 3.7% | +8% short build-up | +0.0% | 2.3% | -24% | mixed 20d-down |
| LLOYDSME | 1445.9 | -6.5% | -1.7 | 9.7x | 0.04 | -4.7% | -4.0% | 4.2% | - | +0.0% | 3.4% | -32% | down 20d-down |
| NATIONALUM | 271.4 | -5.8% | -2.0 | 6.6x | 0.16 | -8.6% | -11.5% | 3.1% | +22% short build-up | +0.0% | 2.2% | -39% | down 20d-down |
| PATANJALI | 228.4 | -23.1% | -2.8 | 6.6x | 0.12 | -24.1% | -42.9% | 10.8% | -1% | +0.0% | 5.8% | -61% | down 20d-down |
| ANANDRATHI | 2465.0 | -0.8% | -0.4 | 6.0x | 0.00 | -0.9% | +0.9% | 2.2% | +13% short build-up | +0.0% | - | -5% | up |
| PHOENIXLTD | 2402.3 | +1.7% | +0.5 | 5.7x | 0.40 | +7.9% | +6.9% | 3.1% | +33% long build-up | +0.0% | 2.1% | -6% | up |
| INDHOTEL | 907.0 | -0.4% | -0.1 | 5.3x | 0.00 | +2.0% | -1.2% | 2.9% | +7% short build-up | +0.0% | - | -3% | up |
| CUPID | 292.1 | -23.0% | -2.9 | 5.2x | 0.18 | -27.5% | -32.3% | 10.4% | - | +0.0% | 8.4% | -39% | mixed 20d-down |
| NYKAA | 383.8 | +2.6% | +1.0 | 4.6x | 0.90 | +0.5% | +6.9% | 2.5% | +11% long build-up | +0.0% | 1.9% | -1% | up |
| KAYNES | 2328.0 | -9.9% | -2.9 | 4.5x | 0.10 | -10.1% | -14.4% | 3.9% | +21% short build-up | +0.0% | 9.3% | -49% | down 20d-down |
| LENSKART | 745.0 | +4.1% | +1.8 | 4.5x | 1.00 | +4.6% | +2.3% | 2.2% | - | +0.0% | 2.6% | -2% | up |
| DIVISLAB | 13290.0 | +0.3% | +0.1 | 4.3x | 0.98 | +2.8% | +9.5% | 2.2% | -0% | +0.0% | 1.9% | -0% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | 13290.0 | +0.3% | +0.1 | 4.3x | 0.98 | +2.8% | +9.5% | 2.2% | -0% | +0.0% | 1.9% | -0% | up 20d-up |
| SONACOMS | 1034.0 | +2.4% | +0.9 | 3.0x | 1.00 | +7.0% | +9.7% | 2.5% | +2% | +0.0% | 1.9% | +0% | up 20d-up |
| BAJFINANCE | 1115.4 | +2.3% | +0.9 | 2.3x | 1.00 | +4.5% | +2.7% | 2.4% | +6% long build-up | +0.0% | - | -5% | up 20d-up |
| YESBANK | 22.0 | +3.8% | +1.1 | 2.0x | 1.00 | +20.2% | +24.2% | 3.5% | +8% long build-up | +0.0% | 2.8% | -15% | up 20d-up |
| GLENMARK | 3412.5 | +3.0% | +1.0 | 1.9x | 1.00 | +2.5% | +17.1% | 3.0% | +4% long build-up | +0.0% | 2.6% | +0% | up 20d-up |
| BIOCON | 448.4 | +3.8% | +1.4 | 1.8x | 1.00 | +3.8% | +20.5% | 2.6% | +6% long build-up | +0.0% | 1.8% | +0% | up 20d-up |
| SUNPHARMA | 2206.2 | +1.8% | +0.8 | 1.6x | 1.00 | +2.6% | +15.3% | 2.1% | +5% long build-up | +0.0% | 1.3% | +0% | up 20d-up |
| GROWW | 253.9 | +3.5% | +1.1 | 1.5x | 1.00 | +7.9% | +12.5% | 2.9% | - | +0.0% | 2.7% | +0% | up 20d-up |
| POLICYBZR | 1272.0 | +0.6% | +0.2 | 1.2x | 0.80 | +4.0% | +6.9% | 3.4% | +4% long build-up | -0.0% | - | -34% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIXON | 11400.0 | -5.9% | -1.7 | 11.8x | 0.71 | -9.6% | -14.3% | 3.7% | +8% short build-up | +0.0% | 2.3% | -24% | mixed 20d-down |
| LLOYDSME | 1445.9 | -6.5% | -1.7 | 9.7x | 0.04 | -4.7% | -4.0% | 4.2% | - | +0.0% | 3.4% | -32% | down 20d-down |
| NATIONALUM | 271.4 | -5.8% | -2.0 | 6.6x | 0.16 | -8.6% | -11.5% | 3.1% | +22% short build-up | +0.0% | 2.2% | -39% | down 20d-down |
| PATANJALI | 228.4 | -23.1% | -2.8 | 6.6x | 0.12 | -24.1% | -42.9% | 10.8% | -1% | +0.0% | 5.8% | -61% | down 20d-down |
| CUPID | 292.1 | -23.0% | -2.9 | 5.2x | 0.18 | -27.5% | -32.3% | 10.4% | - | +0.0% | 8.4% | -39% | mixed 20d-down |
| KAYNES | 2328.0 | -9.9% | -2.9 | 4.5x | 0.10 | -10.1% | -14.4% | 3.9% | +21% short build-up | +0.0% | 9.3% | -49% | down 20d-down |
| CUMMINSIND | 4100.0 | -5.3% | -1.9 | 4.1x | 0.00 | -3.7% | -4.3% | 2.9% | +6% short build-up | -0.0% | - | -33% | down 20d-down |
| NMDC | 62.6 | -3.5% | -1.9 | 4.0x | 0.22 | -3.8% | -8.5% | 1.9% | +1% | +0.0% | - | -36% | down 20d-down |
| POLYCAB | 6749.5 | -5.1% | -2.4 | 3.8x | 0.00 | -7.0% | -10.9% | 2.3% | +17% short build-up | +0.0% | 4.7% | -33% | down 20d-down |
| IDEA | 10.0 | -5.4% | -1.5 | 3.3x | 0.26 | -7.9% | -15.7% | 3.7% | +1% | +0.0% | - | -37% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHOENIXLTD | 2402.3 | +1.7% | +0.5 | 5.7x | 0.40 | +7.9% | +6.9% | 3.1% | +33% long build-up | +0.0% | 2.1% | -6% | up |
| SYRMA | 1709.0 | +5.4% | +1.2 | 2.3x | 1.00 | +1.1% | +5.8% | 4.1% | +22% long build-up | +0.0% | 3.1% | -6% | up |
| NYKAA | 383.8 | +2.6% | +1.0 | 4.6x | 0.90 | +0.5% | +6.9% | 2.5% | +11% long build-up | +0.0% | 1.9% | -1% | up |
| MFSL | 1417.2 | +0.8% | +0.3 | 2.8x | 0.19 | +1.4% | +0.4% | 2.9% | +11% long build-up | +0.0% | - | -25% | up |
| KFINTECH | 1000.2 | +0.9% | +0.3 | 2.0x | 0.74 | +2.4% | +2.7% | 2.9% | +11% long build-up | +0.0% | - | -10% | up |
| LODHA | 1220.1 | +1.7% | +0.5 | 2.3x | 0.32 | -3.5% | -4.0% | 3.6% | +10% long build-up | +0.0% | - | -9% | mixed |
| BANDHANBNK | 149.0 | +2.7% | +0.8 | 3.1x | 0.51 | -0.3% | -10.1% | 3.3% | +10% long build-up | +0.0% | - | -33% | down |
| AUBANK | 978.8 | +1.9% | +0.9 | 3.2x | 1.00 | +3.7% | -0.3% | 2.2% | +9% long build-up | +0.0% | - | -14% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACUTAAS | 4200.0 | -6.0% | -1.8 | 2.2x | 0.10 | -5.5% | +2.1% | 3.5% | +26% short build-up | +0.0% | 3.0% | -8% | mixed |
| POWERINDIA | 28910.0 | -5.5% | -1.7 | 3.1x | 0.00 | -6.7% | -12.8% | 3.5% | +24% short build-up | -0.0% | - | -25% | mixed 20d-down |
| NATIONALUM | 271.4 | -5.8% | -2.0 | 6.6x | 0.16 | -8.6% | -11.5% | 3.1% | +22% short build-up | +0.0% | 2.2% | -39% | down 20d-down |
| APARINDS | 13947.0 | -5.3% | -1.2 | 1.4x | 0.01 | -8.2% | -4.3% | 4.5% | +21% short build-up | -0.0% | - | -28% | mixed |
| KAYNES | 2328.0 | -9.9% | -2.9 | 4.5x | 0.10 | -10.1% | -14.4% | 3.9% | +21% short build-up | +0.0% | 9.3% | -49% | down 20d-down |
| POLYCAB | 6749.5 | -5.1% | -2.4 | 3.8x | 0.00 | -7.0% | -10.9% | 2.3% | +17% short build-up | +0.0% | 4.7% | -33% | down 20d-down |
| MOTILALOFS | 1325.0 | +0.0% | +0.0 | 1.9x | 0.16 | +1.9% | +8.2% | 2.9% | +15% short build-up | +0.0% | - | -2% | up |
| GVT&D | 3854.7 | -6.3% | -1.8 | 3.3x | 0.00 | -7.0% | -13.5% | 3.7% | +14% short build-up | -0.0% | - | -32% | mixed 20d-down |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 22.0 | +3.8% | +1.1 | 2.0x | 1.00 | +20.2% | +24.2% | 3.5% | +8% long build-up | +0.0% | 2.8% | -15% | up 20d-up |
| FORCEMOT | 26570.0 | -1.3% | -0.4 | 0.4x | 0.14 | +0.9% | +23.0% | 3.2% | -0% | +0.0% | - | -2% | up NR7 |
| BIOCON | 448.4 | +3.8% | +1.4 | 1.8x | 1.00 | +3.8% | +20.5% | 2.6% | +6% long build-up | +0.0% | 1.8% | +0% | up 20d-up |
| GLENMARK | 3412.5 | +3.0% | +1.0 | 1.9x | 1.00 | +2.5% | +17.1% | 3.0% | +4% long build-up | +0.0% | 2.6% | +0% | up 20d-up |
| SUNPHARMA | 2206.2 | +1.8% | +0.8 | 1.6x | 1.00 | +2.6% | +15.3% | 2.1% | +5% long build-up | +0.0% | 1.3% | +0% | up 20d-up |
| DATAPATTNS | 5043.4 | -0.6% | -0.2 | 0.5x | 0.59 | -4.3% | +14.1% | 3.9% | +7% short build-up | -0.0% | - | -6% | up |
| GROWW | 253.9 | +3.5% | +1.1 | 1.5x | 1.00 | +7.9% | +12.5% | 2.9% | - | +0.0% | 2.7% | +0% | up 20d-up |
| ETERNAL | 413.5 | +0.3% | +0.1 | 1.4x | 0.62 | +3.9% | +10.7% | 2.0% | +4% long build-up | +0.0% | 2.1% | -0% | up NR7 |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 228.4 | -23.1% | -2.8 | 6.6x | 0.12 | -24.1% | -42.9% | 10.8% | -1% | +0.0% | 5.8% | -61% | down 20d-down |
| CUPID | 292.1 | -23.0% | -2.9 | 5.2x | 0.18 | -27.5% | -32.3% | 10.4% | - | +0.0% | 8.4% | -39% | mixed 20d-down |
| PIIND | 1250.0 | -1.6% | -0.4 | 0.3x | 0.28 | -1.6% | -25.1% | 4.5% | +1% | -0.0% | 2.2% | -63% | down 20d-down |
| WAAREEENER | 1862.9 | -2.8% | -0.7 | 1.1x | 0.29 | -3.1% | -22.1% | 4.3% | +3% | +0.0% | - | -48% | down 20d-down |
| UPL | 462.8 | -3.1% | -1.1 | 0.8x | 0.00 | -5.4% | -18.4% | 2.9% | +1% | +0.0% | - | -43% | down 20d-down |
| CUB | 190.6 | -1.4% | -0.3 | 1.0x | 0.34 | -1.7% | -17.1% | 4.8% | +2% | +0.0% | - | -25% | down |
| AMBUJACEM | 320.7 | -2.0% | -0.6 | 2.5x | 0.19 | -0.9% | -17.1% | 3.5% | +3% short build-up | +0.0% | - | -44% | down |
| PREMIERENE | 692.4 | -0.8% | -0.2 | 0.9x | 0.37 | -0.7% | -16.7% | 4.2% | +1% | +0.0% | - | -39% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BIOCON | 448.4 | +3.8% | +1.4 | 1.8x | 1.00 | +3.8% | +20.5% | 2.6% | +6% long build-up | +0.0% | 1.8% | +0% | up 20d-up |
| GLENMARK | 3412.5 | +3.0% | +1.0 | 1.9x | 1.00 | +2.5% | +17.1% | 3.0% | +4% long build-up | +0.0% | 2.6% | +0% | up 20d-up |
| GROWW | 253.9 | +3.5% | +1.1 | 1.5x | 1.00 | +7.9% | +12.5% | 2.9% | - | +0.0% | 2.7% | +0% | up 20d-up |
| SONACOMS | 1034.0 | +2.4% | +0.9 | 3.0x | 1.00 | +7.0% | +9.7% | 2.5% | +2% | +0.0% | 1.9% | +0% | up 20d-up |
| SUNPHARMA | 2206.2 | +1.8% | +0.8 | 1.6x | 1.00 | +2.6% | +15.3% | 2.1% | +5% long build-up | +0.0% | 1.3% | +0% | up 20d-up |
| DIVISLAB | 13290.0 | +0.3% | +0.1 | 4.3x | 0.98 | +2.8% | +9.5% | 2.2% | -0% | +0.0% | 1.9% | -0% | up 20d-up |
| ETERNAL | 413.5 | +0.3% | +0.1 | 1.4x | 0.62 | +3.9% | +10.7% | 2.0% | +4% long build-up | +0.0% | 2.1% | -0% | up NR7 |
| NYKAA | 383.8 | +2.6% | +1.0 | 4.6x | 0.90 | +0.5% | +6.9% | 2.5% | +11% long build-up | +0.0% | 1.9% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

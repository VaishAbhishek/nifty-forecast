# F&O momentum data for 2026-12-15

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-14).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25931.5, last day +0.04%, 5 days +0.04%. Regime: **chop** (10-day efficiency 0.17, against 20/50-day averages: up).
- India VIX: 14.97.
- Momentum crash risk: **normal** (Nifty -0.8% from its 20-day high, above its 50-day average; VIX 0.98 times its 60-day median).
- Expected index gap: +0.36% (GIFT Nifty 26041.5 against the Nifty futures close 25948.0; GIFT's own change -0.10%). An estimate, not the open.
- Overnight: brent -0.31%, nasdaq -0.60%, spx -1.05%, usdinr -0.15%.
- Flows (units as Upstox reports them): FII cash net +1742 (2026-12-14); DII cash net +812 (2026-12-14); FII index futures 26% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -0.2% / +0.2%, Financials +0.2% / +0.6%, IT -0.7% / -1.5%, Auto -0.1% / +2.0%, Pharma +1.3% / +0.9%, Metal +0.3% / -2.5%, FMCG -0.7% / -1.7%, Energy -0.1% / -1.3%, Realty +1.5% / +2.7%.

## What past gaps did next (all F&O stocks, about one year, 20837 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5119 | 50% | 64% | +0.02% |
| down 1-2% | 2661 | 52% | 41% | +0.17% |
| down 2-4% | 930 | 43% | 29% | -0.31% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7210 | 47% | 69% | -0.02% |
| up 1-2% | 3372 | 50% | 46% | +0.06% |
| up 2-4% | 1026 | 53% | 24% | +0.23% |
| up 4+% | 326 | 40% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-14.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2030.0 | 2070.3 | 1910.6 | 2389.7 | 2.4 | -2% | +4.8% | 1.16 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2440.0 | 2481.5 | 2407.5 | 2629.5 | 2.4 | -2% | +0.0% | 1.43 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4282.0 | 4394.5 | 4045.2 | 5093.0 | 2.9 | -2% | -1.3% | 1.76 | 2026-12-29 |
| MCX | UP | 96 | tight base | yes | 4127.0 | 4193.3 | 3907.0 | 4765.9 | 2.0 | -1% | +1.4% | 0.90 | 2026-12-29 |
| AUROPHARMA | UP | 95 | tight base | no | 1900.0 | 1961.1 | 1805.8 | 2271.7 | 3.3 | -3% | -0.8% | 0.97 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 689.0 | 728.6 | 660.5 | 864.7 | 2.4 | -6% | +0.0% | 1.06 | 2026-12-29 |
| GLENMARK | UP | 94 | tight base | no | 2953.9 | 3091.9 | 2789.0 | 3697.7 | 3.2 | -4% | -0.8% | 1.13 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | no | 369.9 | 385.6 | 354.5 | 447.7 | 3.0 | -4% | +1.9% | 0.92 | 2026-12-29 |
| MAHABANK | UP | 93 | tight base | no | 104.0 | 108.0 | 97.0 | 129.8 | 2.8 | -3% | +5.1% | 1.12 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 918.7 | 936.3 | 890.0 | 1028.9 | 2.1 | -2% | +1.3% | 1.07 | 2026-12-29 |
| PHOENIXLTD | UP | 92 | pullback | yes | 2321.2 | 2346.6 | 2192.3 | 2655.1 | 1.8 | -9% | +5.5% | 1.27 | 2026-12-29 |
| MOTILALOFS | UP | 92 | tight base | no | 1309.5 | 1321.5 | 1200.7 | 1563.0 | 3.0 | -1% | +7.0% | 1.67 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | no | 49.0 | 48.5 | 54.4 | 36.9 | 3.5 | -63% | -4.2% | 1.74 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 262.8 | 253.2 | 273.8 | 211.9 | 3.0 | -36% | +0.8% | 0.72 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | yes | 185.3 | 183.5 | 194.7 | 161.1 | 2.4 | -54% | -0.4% | 1.39 | 2026-12-29 |
| NMDC | DOWN | 5 | tight base | yes | 66.2 | 65.6 | 69.3 | 58.2 | 3.2 | -32% | -2.4% | 1.62 | 2026-12-29 |
| TATAPOWER | DOWN | 6 | tight base | yes | 328.5 | 320.6 | 332.8 | 296.3 | 1.9 | -29% | -0.1% | 1.22 | 2026-12-29 |
| COCHINSHIP | DOWN | 7 | tight base | yes | 1114.9 | 1105.2 | 1179.5 | 956.6 | 2.7 | -40% | -1.8% | 1.75 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +1.1% | +1.0% | +5.2% | 76% |
| 2 | Chemicals | 7 | -0.5% | +0.5% | +1.7% | 71% |
| 3 | Realty | 6 | +1.6% | +3.7% | +1.2% | 83% |
| 4 | Information Technology | 13 | -0.8% | -1.9% | +1.1% | 15% |
| 5 | Automobile and Auto Components | 16 | +0.1% | +1.3% | +0.1% | 81% |
| 6 | Fast Moving Consumer Goods | 14 | -0.5% | -1.9% | -0.8% | 7% |
| 7 | Consumer Services | 9 | -0.7% | +1.3% | -0.8% | 67% |
| 8 | Financial Services | 55 | -0.1% | -0.1% | -1.8% | 45% |
| 9 | Oil Gas & Consumable Fuels | 9 | -0.4% | +0.7% | -3.6% | 56% |
| 10 | Construction Materials | 4 | -0.7% | +0.4% | -4.2% | 50% |
| 11 | Consumer Durables | 10 | -0.2% | -0.4% | -4.5% | 40% |
| 12 | Services | 5 | -0.6% | -2.2% | -5.3% | 40% |
| 13 | Capital Goods | 27 | -0.1% | -0.2% | -6.1% | 44% |
| 14 | Telecommunication | 3 | -0.4% | -1.9% | -7.8% | 0% |
| 15 | Power | 8 | +0.2% | -1.5% | -7.9% | 25% |
| 16 | Construction | 3 | +0.2% | +0.4% | -9.3% | 67% |
| 17 | Metals & Mining | 10 | -0.3% | -2.7% | -9.9% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| ANGELONE | Financial Services (8) | CAMS 0.54, CDSL 0.54, MOTILALOFS 0.51, BSE 0.50, 360ONE 0.48 | CAMS +4.7%, CDSL +2.6%, MOTILALOFS +1.1%, BSE +0.8%, 360ONE +2.0% |
| SUNPHARMA | Healthcare (1) | TORNTPHARM 0.45 | TORNTPHARM +2.1% |
| GMRAIRPORT | Services (12) | UNOMINDA 0.54, SHREECEM 0.51 | UNOMINDA -1.3%, SHREECEM -1.0% |
| PATANJALI | Fast Moving Consumer Goods (6) | MUTHOOTFIN 0.45 | MUTHOOTFIN -0.6% |
| MANKIND | Healthcare (1) | TORNTPHARM 0.46 | TORNTPHARM +2.1% |
| COROMANDEL | Chemicals (2) | LICI 0.48, KFINTECH 0.46, PETRONET 0.45 | LICI +1.3%, KFINTECH +3.0%, PETRONET +0.9% |
| FORCEMOT | Automobile and Auto Components (5) | NAVINFLUOR 0.52, ABB 0.46 | NAVINFLUOR +2.8%, ABB +1.1% |
| PIIND | Chemicals (2) | CUMMINSIND 0.58, BHARATFORG 0.56 | CUMMINSIND -0.2%, BHARATFORG +0.7% |
| CAMS | Financial Services (8) | KFINTECH 0.68, 360ONE 0.63, MOTILALOFS 0.61, HDFCAMC 0.60, GODREJPROP 0.59 | KFINTECH +3.0%, 360ONE +2.0%, MOTILALOFS +1.1%, HDFCAMC +2.8%, GODREJPROP +3.3% |
| NAM-INDIA | Financial Services (8) | HDFCAMC 0.71, MOTILALOFS 0.62, KFINTECH 0.61, GODREJPROP 0.60, CAMS 0.58 | HDFCAMC +2.8%, MOTILALOFS +1.1%, KFINTECH +3.0%, GODREJPROP +3.3%, CAMS +4.7% |
| PNB | Financial Services (8) | CANBK 0.81, BANKINDIA 0.78, UNIONBANK 0.74, BANKBARODA 0.70, INDIANB 0.65 | CANBK -3.6%, BANKINDIA -3.3%, UNIONBANK -5.0%, BANKBARODA -2.1%, INDIANB -1.6% |
| HEROMOTOCO | Automobile and Auto Components (5) | TVSMOTOR 0.46 | TVSMOTOR -2.0% |
| SWIGGY | Consumer Services (7) | - | - |
| IDEA | Telecommunication (14) | MANAPPURAM 0.51 | MANAPPURAM -2.0% |
| KFINTECH | Financial Services (8) | CAMS 0.68, GODREJPROP 0.64, LODHA 0.63, NAM-INDIA 0.61, CDSL 0.54 | CAMS +4.7%, GODREJPROP +3.3%, LODHA +4.4%, NAM-INDIA +4.5%, CDSL +2.6% |
| INOXWIND | Capital Goods (13) | SUZLON 0.72, COCHINSHIP 0.68, RVNL 0.65, JIOFIN 0.64, NBCC 0.62 | SUZLON -1.1%, COCHINSHIP -0.8%, RVNL -1.0%, JIOFIN -0.3%, NBCC +0.2% |
| KARURVYSYA | Financial Services (8) | CUB 0.47 | CUB +0.7% |
| BOSCHLTD | Automobile and Auto Components (5) | MOTHERSON 0.54, TIINDIA 0.46, HAL 0.46 | MOTHERSON -0.9%, TIINDIA -0.1%, HAL +0.1% |
| KAYNES | Capital Goods (13) | PREMIERENE 0.48, SAIL 0.48 | PREMIERENE -2.3%, SAIL -0.6% |
| MOTILALOFS | Financial Services (8) | NAM-INDIA 0.62, CAMS 0.61, 360ONE 0.60, ANGELONE 0.51, CHOLAFIN 0.48 | NAM-INDIA +4.5%, CAMS +4.7%, 360ONE +2.0%, ANGELONE +4.7%, CHOLAFIN -0.2% |
| MPHASIS | Information Technology (4) | TCS 0.60, INFY 0.53, COFORGE 0.52, HCLTECH 0.51, TECHM 0.47 | TCS -1.2%, INFY -1.2%, COFORGE +0.8%, HCLTECH -1.0%, TECHM -0.7% |
| ATHERENERG | Automobile and Auto Components (5) | POLYCAB 0.55, ENRIN 0.47, ADANIGREEN 0.46 | POLYCAB -0.0%, ENRIN -0.6%, ADANIGREEN -1.1% |
| ANANDRATHI | Financial Services (8) | - | - |
| ACUTAAS | Healthcare (1) | SONACOMS 0.49 | SONACOMS -0.3% |
| MCX | Financial Services (8) | BSE 0.51 | BSE +0.8% |
| AUROPHARMA | Healthcare (1) | SONACOMS 0.49, UNOMINDA 0.48, DIVISLAB 0.47 | SONACOMS -0.3%, UNOMINDA -1.3%, DIVISLAB +1.4% |
| KALYANKJIL | Consumer Durables (11) | KEI 0.48, MUTHOOTFIN 0.46 | KEI +0.1%, MUTHOOTFIN -0.6% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.47, ADANIPORTS 0.47 | COCHINSHIP -0.8%, ADANIPORTS -0.5% |
| NYKAA | Consumer Services (7) | POLYCAB 0.46 | POLYCAB -0.0% |
| MAHABANK | Financial Services (8) | BANKINDIA 0.60, CANBK 0.56, PNB 0.52, UNIONBANK 0.47 | BANKINDIA -3.3%, CANBK -3.6%, PNB -4.0%, UNIONBANK -5.0% |
| INDHOTEL | Consumer Services (7) | - | - |
| PHOENIXLTD | Realty (3) | DLF 0.62, OBEROIRLTY 0.59, PRESTIGE 0.54, GODREJPROP 0.51 | DLF +0.1%, OBEROIRLTY +0.9%, PRESTIGE +2.0%, GODREJPROP +3.3% |
| TMPV | Automobile and Auto Components (5) | - | - |
| RVNL | Construction (16) | IRFC 0.76, HINDZINC 0.69, BDL 0.69, INOXWIND 0.65, SUZLON 0.64 | IRFC -1.8%, HINDZINC -1.8%, BDL +0.1%, INOXWIND -2.7%, SUZLON -1.1% |
| NMDC | Metals & Mining (17) | JINDALSTEL 0.63, HINDALCO 0.52, NBCC 0.49, SAIL 0.48, NATIONALUM 0.48 | JINDALSTEL -0.8%, HINDALCO +2.1%, NBCC +0.2%, SAIL -0.6%, NATIONALUM +0.5% |
| TATAPOWER | Power (15) | JSWENERGY 0.57, RVNL 0.53, SUPREMEIND 0.52, NBCC 0.52, LICI 0.49 | JSWENERGY +0.1%, RVNL -1.0%, SUPREMEIND -0.7%, NBCC +0.2%, LICI +1.3% |
| COCHINSHIP | Capital Goods (13) | INOXWIND 0.68, BDL 0.60, MANAPPURAM 0.58, MUTHOOTFIN 0.52, MAZDOCK 0.51 | INOXWIND -2.7%, BDL +0.1%, MANAPPURAM -2.0%, MUTHOOTFIN -0.6%, MAZDOCK -0.8% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |
| SUNPHARMA | 1991.0 | +3.3% | +1.5 | 2.6x | 0.90 | +4.0% | +5.9% | 2.2% | +6% long build-up | +0.3% | 1.3% | -3% | up 20d-up |
| GMRAIRPORT | 92.9 | -3.5% | -1.2 | 22.9x | 0.19 | -5.8% | -6.1% | 3.1% | +28% short build-up | +0.5% | 2.1% | -20% | mixed 20d-down |
| PATANJALI | 353.9 | +6.1% | +1.3 | 7.0x | 0.64 | -11.7% | -15.9% | 4.5% | -1% | +0.2% | 3.0% | -39% | mixed |
| MANKIND | 2805.0 | +2.2% | +1.2 | 1.3x | 0.78 | +2.0% | +6.2% | 1.8% | +2% | +0.1% | 1.5% | -0% | up 20d-up |
| COROMANDEL | 2049.5 | +2.8% | +1.1 | 1.7x | 1.00 | +3.2% | +4.8% | 2.5% | +8% long build-up | +0.3% | 6.9% | -18% | up 20d-up |
| FORCEMOT | 25650.0 | +4.2% | +1.1 | 1.6x | 0.84 | +12.9% | +30.9% | 3.8% | -1% | +0.3% | 2.6% | -3% | up 20d-up |
| PIIND | 1341.5 | -0.5% | -0.1 | 1.8x | 0.44 | -17.3% | -21.8% | 4.6% | +5% short build-up | -0.1% | 2.8% | -61% | down 20d-down |
| CAMS | 762.4 | +4.7% | +1.6 | 3.4x | 0.61 | +4.8% | +5.0% | 2.9% | +0% | +0.3% | 2.2% | -10% | up |
| NAM-INDIA | 1061.2 | +4.5% | +1.4 | 1.4x | 0.97 | +8.6% | -3.0% | 3.1% | +6% long build-up | +0.4% | 2.1% | -16% | mixed |
| PNB | 144.9 | -4.0% | -1.4 | 0.8x | 0.24 | -4.5% | +1.5% | 3.1% | +6% short build-up | +0.2% | 2.2% | -7% | mixed |
| HEROMOTOCO | 5257.5 | -4.5% | -1.3 | 2.8x | 0.68 | -2.9% | -2.4% | 3.5% | +2% | +0.3% | 1.7% | -17% | mixed |
| SWIGGY | 204.2 | -6.0% | -1.1 | 2.6x | 0.20 | +15.4% | +9.4% | 5.9% | +2% | +0.4% | 3.0% | -52% | mixed |
| IDEA | 11.3 | -3.3% | -1.1 | 1.1x | 0.23 | -5.7% | -9.8% | 3.2% | +0% | +0.4% | 2.7% | -28% | down 20d-down |
| KFINTECH | 1016.0 | +3.0% | +0.9 | 2.4x | 0.72 | +4.5% | +6.8% | 3.1% | -2% | +0.3% | 2.2% | -9% | up 20d-up |
| INOXWIND | 49.0 | -2.7% | -0.8 | 1.1x | 0.12 | -4.2% | -23.9% | 3.4% | -0% | +0.4% | 3.5% | -63% | down 20d-down |
| KARURVYSYA | 316.5 | -2.8% | -0.6 | 1.6x | 0.16 | -9.1% | -17.1% | 4.8% | +6% short build-up | +0.1% | 2.9% | -20% | mixed |
| BOSCHLTD | 57700.0 | +1.4% | +0.6 | 1.6x | 0.37 | +2.5% | +16.8% | 2.5% | +5% long build-up | +0.3% | 1.8% | -2% | up 20d-up |
| KAYNES | 2658.0 | -1.4% | -0.4 | 0.2x | 0.02 | -2.4% | -22.5% | 3.3% | -0% | +0.1% | 3.0% | -41% | down 20d-down |
| MOTILALOFS | 1309.5 | +1.1% | +0.4 | 1.2x | 0.77 | +7.0% | +7.3% | 3.0% | +4% long build-up | +0.4% | 2.4% | -1% | up 20d-up |
| MPHASIS | 2420.0 | +0.8% | +0.2 | 3.7x | 0.43 | -2.4% | -1.4% | 3.5% | +10% long build-up | +0.2% | 2.0% | -19% | down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAMS | 762.4 | +4.7% | +1.6 | 3.4x | 0.61 | +4.8% | +5.0% | 2.9% | +0% | +0.3% | 2.2% | -10% | up |
| SUNPHARMA | 1991.0 | +3.3% | +1.5 | 2.6x | 0.90 | +4.0% | +5.9% | 2.2% | +6% long build-up | +0.3% | 1.3% | -3% | up 20d-up |
| NAM-INDIA | 1061.2 | +4.5% | +1.4 | 1.4x | 0.97 | +8.6% | -3.0% | 3.1% | +6% long build-up | +0.4% | 2.1% | -16% | mixed |
| PATANJALI | 353.9 | +6.1% | +1.3 | 7.0x | 0.64 | -11.7% | -15.9% | 4.5% | -1% | +0.2% | 3.0% | -39% | mixed |
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |
| MANKIND | 2805.0 | +2.2% | +1.2 | 1.3x | 0.78 | +2.0% | +6.2% | 1.8% | +2% | +0.1% | 1.5% | -0% | up 20d-up |
| COROMANDEL | 2049.5 | +2.8% | +1.1 | 1.7x | 1.00 | +3.2% | +4.8% | 2.5% | +8% long build-up | +0.3% | 6.9% | -18% | up 20d-up |
| HDFCAMC | 2758.0 | +2.8% | +1.1 | 1.3x | 0.94 | +4.9% | +3.6% | 2.5% | +1% | +0.3% | - | -5% | up |
| FORCEMOT | 25650.0 | +4.2% | +1.1 | 1.6x | 0.84 | +12.9% | +30.9% | 3.8% | -1% | +0.3% | 2.6% | -3% | up 20d-up |
| HINDALCO | 924.7 | +2.1% | +1.0 | 0.8x | 0.82 | -0.1% | -2.0% | 2.1% | -0% | +0.3% | - | -21% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNIONBANK | 202.6 | -5.0% | -1.6 | 1.7x | 0.25 | -4.5% | -0.2% | 3.3% | +4% short build-up | +0.2% | - | -8% | mixed |
| PNB | 144.9 | -4.0% | -1.4 | 0.8x | 0.24 | -4.5% | +1.5% | 3.1% | +6% short build-up | +0.2% | 2.2% | -7% | mixed |
| HEROMOTOCO | 5257.5 | -4.5% | -1.3 | 2.8x | 0.68 | -2.9% | -2.4% | 3.5% | +2% | +0.3% | 1.7% | -17% | mixed |
| CANBK | 131.1 | -3.6% | -1.3 | 1.0x | 0.24 | -2.1% | +0.2% | 2.9% | +0% | +0.2% | - | -20% | mixed |
| GMRAIRPORT | 92.9 | -3.5% | -1.2 | 22.9x | 0.19 | -5.8% | -6.1% | 3.1% | +28% short build-up | +0.5% | 2.1% | -20% | mixed 20d-down |
| SWIGGY | 204.2 | -6.0% | -1.1 | 2.6x | 0.20 | +15.4% | +9.4% | 5.9% | +2% | +0.4% | 3.0% | -52% | mixed |
| IDEA | 11.3 | -3.3% | -1.1 | 1.1x | 0.23 | -5.7% | -9.8% | 3.2% | +0% | +0.4% | 2.7% | -28% | down 20d-down |
| BANKINDIA | 173.1 | -3.3% | -1.0 | 0.9x | 0.20 | -1.2% | +12.3% | 3.6% | +4% short build-up | +0.2% | - | -6% | up |
| COLPAL | 1690.0 | -2.1% | -0.9 | 0.7x | 0.15 | -2.3% | -1.4% | 2.4% | +3% | +0.4% | - | -27% | mixed |
| PREMIERENE | 797.1 | -2.3% | -0.9 | 1.0x | 0.15 | -2.8% | -11.0% | 2.6% | +1% | +0.1% | - | -30% | down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | 92.9 | -3.5% | -1.2 | 22.9x | 0.19 | -5.8% | -6.1% | 3.1% | +28% short build-up | +0.5% | 2.1% | -20% | mixed 20d-down |
| PATANJALI | 353.9 | +6.1% | +1.3 | 7.0x | 0.64 | -11.7% | -15.9% | 4.5% | -1% | +0.2% | 3.0% | -39% | mixed |
| DELHIVERY | 468.2 | +0.3% | +0.1 | 4.0x | 0.19 | +0.9% | +7.3% | 2.4% | +3% long build-up | +0.4% | - | -11% | up |
| MPHASIS | 2420.0 | +0.8% | +0.2 | 3.7x | 0.43 | -2.4% | -1.4% | 3.5% | +10% long build-up | +0.2% | 2.0% | -19% | down |
| CAMS | 762.4 | +4.7% | +1.6 | 3.4x | 0.61 | +4.8% | +5.0% | 2.9% | +0% | +0.3% | 2.2% | -10% | up |
| VMM | 83.2 | +0.2% | +0.1 | 2.9x | 0.86 | -5.4% | -13.7% | 3.5% | +2% | +0.4% | - | -40% | down |
| HEROMOTOCO | 5257.5 | -4.5% | -1.3 | 2.8x | 0.68 | -2.9% | -2.4% | 3.5% | +2% | +0.3% | 1.7% | -17% | mixed |
| NBCC | 74.1 | +0.2% | +0.1 | 2.6x | 0.17 | +0.4% | -6.2% | 2.6% | +2% | +0.4% | - | -41% | mixed |
| SWIGGY | 204.2 | -6.0% | -1.1 | 2.6x | 0.20 | +15.4% | +9.4% | 5.9% | +2% | +0.4% | 3.0% | -52% | mixed |
| SUNPHARMA | 1991.0 | +3.3% | +1.5 | 2.6x | 0.90 | +4.0% | +5.9% | 2.2% | +6% long build-up | +0.3% | 1.3% | -3% | up 20d-up |
| KFINTECH | 1016.0 | +3.0% | +0.9 | 2.4x | 0.72 | +4.5% | +6.8% | 3.1% | -2% | +0.3% | 2.2% | -9% | up 20d-up |
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SUNPHARMA | 1991.0 | +3.3% | +1.5 | 2.6x | 0.90 | +4.0% | +5.9% | 2.2% | +6% long build-up | +0.3% | 1.3% | -3% | up 20d-up |
| KFINTECH | 1016.0 | +3.0% | +0.9 | 2.4x | 0.72 | +4.5% | +6.8% | 3.1% | -2% | +0.3% | 2.2% | -9% | up 20d-up |
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |
| COROMANDEL | 2049.5 | +2.8% | +1.1 | 1.7x | 1.00 | +3.2% | +4.8% | 2.5% | +8% long build-up | +0.3% | 6.9% | -18% | up 20d-up |
| BOSCHLTD | 57700.0 | +1.4% | +0.6 | 1.6x | 0.37 | +2.5% | +16.8% | 2.5% | +5% long build-up | +0.3% | 1.8% | -2% | up 20d-up |
| FORCEMOT | 25650.0 | +4.2% | +1.1 | 1.6x | 0.84 | +12.9% | +30.9% | 3.8% | -1% | +0.3% | 2.6% | -3% | up 20d-up |
| PIDILITIND | 1644.7 | +0.4% | +0.2 | 1.3x | 0.53 | +5.9% | +7.8% | 2.2% | +1% | +0.3% | - | -4% | up 20d-up NR7 |
| BIOCON | 411.0 | +1.0% | +0.4 | 1.3x | 0.53 | +8.1% | +12.9% | 2.5% | +4% long build-up | +0.3% | - | -8% | up 20d-up |
| MANKIND | 2805.0 | +2.2% | +1.2 | 1.3x | 0.78 | +2.0% | +6.2% | 1.8% | +2% | +0.1% | 1.5% | -0% | up 20d-up |
| MOTILALOFS | 1309.5 | +1.1% | +0.4 | 1.2x | 0.77 | +7.0% | +7.3% | 3.0% | +4% long build-up | +0.4% | 2.4% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | 92.9 | -3.5% | -1.2 | 22.9x | 0.19 | -5.8% | -6.1% | 3.1% | +28% short build-up | +0.5% | 2.1% | -20% | mixed 20d-down |
| PIIND | 1341.5 | -0.5% | -0.1 | 1.8x | 0.44 | -17.3% | -21.8% | 4.6% | +5% short build-up | -0.1% | 2.8% | -61% | down 20d-down |
| PAYTM | 1653.5 | -3.0% | -0.9 | 1.2x | 0.25 | -4.7% | -14.8% | 3.5% | +5% short build-up | +0.3% | - | -16% | mixed 20d-down |
| SUZLON | 33.6 | -1.1% | -0.4 | 1.2x | 0.20 | -3.5% | -12.1% | 2.5% | -0% | +0.4% | - | -44% | down 20d-down |
| INOXWIND | 49.0 | -2.7% | -0.8 | 1.1x | 0.12 | -4.2% | -23.9% | 3.4% | -0% | +0.4% | 3.5% | -63% | down 20d-down |
| IDEA | 11.3 | -3.3% | -1.1 | 1.1x | 0.23 | -5.7% | -9.8% | 3.2% | +0% | +0.4% | 2.7% | -28% | down 20d-down |
| UPL | 530.4 | -2.4% | -0.8 | 0.5x | 0.15 | -4.6% | -5.2% | 3.2% | -1% | +0.2% | - | -35% | mixed 20d-down |
| KAYNES | 2658.0 | -1.4% | -0.4 | 0.2x | 0.02 | -2.4% | -22.5% | 3.3% | -0% | +0.1% | 3.0% | -41% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |
| MPHASIS | 2420.0 | +0.8% | +0.2 | 3.7x | 0.43 | -2.4% | -1.4% | 3.5% | +10% long build-up | +0.2% | 2.0% | -19% | down |
| LODHA | 1259.2 | +4.4% | +1.0 | 1.8x | 1.00 | +4.9% | +3.2% | 4.3% | +10% long build-up | +0.4% | - | -6% | up |
| COROMANDEL | 2049.5 | +2.8% | +1.1 | 1.7x | 1.00 | +3.2% | +4.8% | 2.5% | +8% long build-up | +0.3% | 6.9% | -18% | up 20d-up |
| SUNPHARMA | 1991.0 | +3.3% | +1.5 | 2.6x | 0.90 | +4.0% | +5.9% | 2.2% | +6% long build-up | +0.3% | 1.3% | -3% | up 20d-up |
| NAM-INDIA | 1061.2 | +4.5% | +1.4 | 1.4x | 0.97 | +8.6% | -3.0% | 3.1% | +6% long build-up | +0.4% | 2.1% | -16% | mixed |
| DRREDDY | 1372.6 | +0.3% | +0.1 | 1.4x | 0.28 | -4.5% | -0.5% | 2.5% | +6% long build-up | +0.1% | - | -5% | mixed |
| MCX | 4127.0 | +0.5% | +0.1 | 0.8x | 0.92 | +1.4% | +10.9% | 3.5% | +6% long build-up | +0.2% | 2.3% | -1% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | 92.9 | -3.5% | -1.2 | 22.9x | 0.19 | -5.8% | -6.1% | 3.1% | +28% short build-up | +0.5% | 2.1% | -20% | mixed 20d-down |
| INFY | 1189.2 | -1.2% | -0.4 | 1.2x | 0.37 | -2.7% | +4.2% | 3.1% | +8% short build-up | +0.3% | - | -31% | up |
| GVT&D | 4108.0 | -1.1% | -0.3 | 0.8x | 0.33 | -0.9% | -7.1% | 3.9% | +7% short build-up | -0.1% | - | -27% | mixed |
| MAHABANK | 104.0 | -3.0% | -0.8 | 1.2x | 0.32 | +5.1% | +13.4% | 3.8% | +7% short build-up | +0.3% | 2.6% | -3% | up |
| KARURVYSYA | 316.5 | -2.8% | -0.6 | 1.6x | 0.16 | -9.1% | -17.1% | 4.8% | +6% short build-up | +0.1% | 2.9% | -20% | mixed |
| PNB | 144.9 | -4.0% | -1.4 | 0.8x | 0.24 | -4.5% | +1.5% | 3.1% | +6% short build-up | +0.2% | 2.2% | -7% | mixed |
| PIIND | 1341.5 | -0.5% | -0.1 | 1.8x | 0.44 | -17.3% | -21.8% | 4.6% | +5% short build-up | -0.1% | 2.8% | -61% | down 20d-down |
| RADICO | 4605.0 | -1.0% | -0.4 | 0.6x | 0.30 | -1.0% | +0.0% | 2.6% | +5% short build-up | +0.3% | - | -4% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 25650.0 | +4.2% | +1.1 | 1.6x | 0.84 | +12.9% | +30.9% | 3.8% | -1% | +0.3% | 2.6% | -3% | up 20d-up |
| NAVINFLUOR | 11726.0 | +2.8% | +1.0 | 0.9x | 0.94 | +6.1% | +17.2% | 2.9% | +2% | -0.1% | - | -1% | up |
| FORTIS | 892.8 | +2.8% | +1.0 | 1.2x | 1.00 | +2.5% | +16.9% | 2.8% | -1% | +0.2% | - | -12% | up |
| BOSCHLTD | 57700.0 | +1.4% | +0.6 | 1.6x | 0.37 | +2.5% | +16.8% | 2.5% | +5% long build-up | +0.3% | 1.8% | -2% | up 20d-up |
| ANGELONE | 406.0 | +4.7% | +1.2 | 2.0x | 0.80 | +5.6% | +16.3% | 3.8% | +11% long build-up | +0.4% | 2.6% | -1% | up 20d-up |
| MAXHEALTH | 1094.3 | +1.1% | +0.4 | 0.5x | 0.59 | +0.5% | +15.5% | 2.9% | +2% | +0.2% | - | -6% | up |
| LAURUSLABS | 2775.0 | +1.9% | +0.7 | 0.7x | 0.95 | +0.8% | +14.5% | 2.8% | +1% | +0.1% | - | -0% | up |
| HAL | 5490.5 | +0.1% | +0.0 | 0.4x | 0.53 | +0.8% | +14.2% | 2.6% | -0% | +0.2% | - | -4% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1605.9 | +0.6% | +0.1 | 0.2x | 0.62 | +2.9% | -28.7% | 4.5% | -0% | +0.3% | - | -31% | down NR7 |
| INOXWIND | 49.0 | -2.7% | -0.8 | 1.1x | 0.12 | -4.2% | -23.9% | 3.4% | -0% | +0.4% | 3.5% | -63% | down 20d-down |
| KAYNES | 2658.0 | -1.4% | -0.4 | 0.2x | 0.02 | -2.4% | -22.5% | 3.3% | -0% | +0.1% | 3.0% | -41% | down 20d-down |
| PIIND | 1341.5 | -0.5% | -0.1 | 1.8x | 0.44 | -17.3% | -21.8% | 4.6% | +5% short build-up | -0.1% | 2.8% | -61% | down 20d-down |
| ADANIGREEN | 1145.6 | -1.1% | -0.3 | 0.4x | 0.30 | -4.9% | -18.4% | 3.7% | +0% | +0.3% | - | -30% | down |
| KARURVYSYA | 316.5 | -2.8% | -0.6 | 1.6x | 0.16 | -9.1% | -17.1% | 4.8% | +6% short build-up | +0.1% | 2.9% | -20% | mixed |
| PATANJALI | 353.9 | +6.1% | +1.3 | 7.0x | 0.64 | -11.7% | -15.9% | 4.5% | -1% | +0.2% | 3.0% | -39% | mixed |
| MANAPPURAM | 260.0 | -2.0% | -0.6 | 0.4x | 0.37 | -3.3% | -15.6% | 3.5% | -0% | +0.3% | - | -32% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2775.0 | +1.9% | +0.7 | 0.7x | 0.95 | +0.8% | +14.5% | 2.8% | +1% | +0.1% | - | -0% | up |
| COFORGE | 2286.5 | +0.8% | +0.2 | 0.4x | 0.81 | +1.5% | +12.8% | 3.6% | +2% | +0.1% | - | -0% | up 20d-up |
| ICICIBANK | 1678.4 | +0.3% | +0.1 | 0.5x | 0.77 | +1.6% | +6.0% | 2.2% | +0% | +0.4% | - | -0% | up NR7 |
| MANKIND | 2805.0 | +2.2% | +1.2 | 1.3x | 0.78 | +2.0% | +6.2% | 1.8% | +2% | +0.1% | 1.5% | -0% | up 20d-up |
| MOTILALOFS | 1309.5 | +1.1% | +0.4 | 1.2x | 0.77 | +7.0% | +7.3% | 3.0% | +4% long build-up | +0.4% | 2.4% | -1% | up 20d-up |
| 360ONE | 1285.0 | +2.0% | +0.7 | 0.7x | 0.76 | +4.6% | +9.2% | 2.6% | +2% | +0.3% | - | -1% | up |
| DIVISLAB | 12895.0 | +1.4% | +0.5 | 0.6x | 0.76 | +0.2% | +12.7% | 2.5% | +1% | +0.2% | - | -1% | up |
| EICHERMOT | 8328.0 | +0.3% | +0.2 | 0.3x | 0.86 | +2.7% | +8.9% | 2.0% | +1% | +0.3% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

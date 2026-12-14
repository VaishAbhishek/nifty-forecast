# F&O momentum data for 2026-12-14

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-11).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25921.8, last day +0.79%, 5 days +0.87%. Regime: **chop** (10-day efficiency 0.17, against 20/50-day averages: up).
- India VIX: 14.85.
- Momentum crash risk: **normal** (Nifty -0.9% from its 20-day high, above its 50-day average; VIX 0.97 times its 60-day median).
- Expected index gap: +0.21% (GIFT Nifty 26068.0 against the Nifty futures close 26014.0; GIFT's own change +1.45%). An estimate, not the open.
- Overnight: brent -5.14%, nasdaq +1.14%, spx +0.57%, usdinr -0.37%.
- Flows (units as Upstox reports them): FII cash net -444 (2026-12-11); DII cash net +1272 (2026-12-11); FII index futures 27% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank +1.1% / +0.7%, Financials +1.4% / +0.7%, IT -0.9% / +3.9%, Auto +1.6% / +2.7%, Pharma -0.1% / +1.3%, Metal -0.9% / -1.4%, FMCG +0.2% / -0.1%, Energy -0.1% / -0.9%, Realty +1.1% / -0.9%.

## What past gaps did next (all F&O stocks, about one year, 20808 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5168 | 49% | 64% | +0.01% |
| down 1-2% | 2666 | 52% | 41% | +0.16% |
| down 2-4% | 929 | 43% | 29% | -0.31% |
| down 4+% | 193 | 35% | 13% | -0.66% |
| up 0.5-1% | 7139 | 47% | 69% | -0.02% |
| up 1-2% | 3361 | 51% | 46% | +0.07% |
| up 2-4% | 1027 | 53% | 24% | +0.24% |
| up 4+% | 325 | 39% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-11.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2022.0 | 2070.0 | 1895.0 | 2420.0 | 2.7 | -2% | +3.9% | 1.09 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2440.0 | 2481.6 | 2407.5 | 2629.9 | 2.3 | -2% | +0.2% | 1.43 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4250.0 | 4395.2 | 4003.1 | 5179.4 | 3.0 | -3% | +1.7% | 1.77 | 2026-12-29 |
| MCX | UP | 97 | tight base | yes | 4106.5 | 4193.2 | 3907.0 | 4765.7 | 2.0 | -2% | -0.1% | 0.84 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 689.4 | 728.7 | 656.9 | 872.4 | 2.4 | -5% | +1.8% | 1.04 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 920.2 | 936.2 | 881.2 | 1046.3 | 2.6 | -1% | +1.6% | 0.98 | 2026-12-29 |
| PNB | UP | 92 | tight base | no | 150.9 | 155.4 | 144.7 | 176.7 | 2.4 | -4% | +1.2% | 1.06 | 2026-12-29 |
| KOTAKBANK | UP | 92 | tight base | yes | 520.5 | 538.3 | 504.3 | 606.3 | 2.7 | -3% | -1.8% | 0.81 | 2026-12-29 |
| MOTILALOFS | UP | 91 | tight base | no | 1295.4 | 1305.1 | 1200.7 | 1513.8 | 2.6 | -0% | +4.4% | 1.61 | 2026-12-29 |
| RADICO | UP | 90 | tight base | yes | 4650.4 | 4820.3 | 4532.0 | 5397.0 | 2.5 | -3% | +1.1% | 1.26 | 2026-12-29 |
| PHOENIXLTD | UP | 90 | pullback | yes | 2295.8 | 2304.8 | 2176.3 | 2561.9 | 1.5 | -10% | +1.9% | 0.97 | 2026-12-29 |
| ICICIBANK | UP | 89 | tight base | yes | 1674.0 | 1689.1 | 1610.3 | 1846.7 | 2.0 | -1% | +0.7% | 0.56 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | no | 50.4 | 49.6 | 54.4 | 40.2 | 2.8 | -61% | -2.9% | 1.67 | 2026-12-29 |
| TMPV | DOWN | 3 | tight base | no | 266.6 | 253.1 | 273.8 | 211.8 | 2.9 | -35% | +3.0% | 0.67 | 2026-12-29 |
| RVNL | DOWN | 4 | tight base | yes | 187.2 | 183.5 | 194.7 | 161.0 | 2.2 | -53% | +0.7% | 1.32 | 2026-12-29 |
| TATAPOWER | DOWN | 5 | tight base | yes | 328.3 | 319.3 | 332.8 | 292.3 | 1.9 | -29% | +1.6% | 1.11 | 2026-12-29 |
| NMDC | DOWN | 6 | tight base | yes | 66.8 | 65.8 | 69.6 | 58.3 | 3.1 | -32% | -0.6% | 1.51 | 2026-12-29 |
| COCHINSHIP | DOWN | 6 | tight base | yes | 1124.5 | 1113.1 | 1179.5 | 980.2 | 2.3 | -39% | -0.7% | 1.73 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +0.4% | +0.1% | +3.8% | 53% |
| 2 | Consumer Services | 9 | +0.3% | +1.6% | +1.9% | 67% |
| 3 | Chemicals | 7 | -0.4% | +2.1% | +1.2% | 57% |
| 4 | Automobile and Auto Components | 16 | +1.3% | +2.7% | +0.8% | 94% |
| 5 | Information Technology | 13 | -1.1% | +3.3% | +0.6% | 85% |
| 6 | Fast Moving Consumer Goods | 14 | +0.5% | -0.8% | -0.2% | 36% |
| 7 | Realty | 6 | +1.4% | -1.2% | -0.5% | 33% |
| 8 | Financial Services | 55 | +0.4% | +0.4% | -3.5% | 58% |
| 9 | Capital Goods | 27 | -0.3% | -0.7% | -3.6% | 44% |
| 10 | Oil Gas & Consumable Fuels | 9 | +0.5% | +0.5% | -4.5% | 67% |
| 11 | Consumer Durables | 10 | +0.3% | +1.2% | -5.1% | 60% |
| 12 | Construction Materials | 4 | +0.3% | +1.5% | -5.2% | 75% |
| 13 | Services | 5 | -0.2% | -2.2% | -5.4% | 40% |
| 14 | Telecommunication | 3 | +0.3% | -1.2% | -5.9% | 0% |
| 15 | Power | 8 | +0.1% | -1.4% | -8.8% | 38% |
| 16 | Metals & Mining | 10 | -0.9% | -0.5% | -10.3% | 30% |
| 17 | Construction | 3 | -0.1% | +0.7% | -10.4% | 67% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| PATANJALI | Fast Moving Consumer Goods (6) | MUTHOOTFIN 0.48 | MUTHOOTFIN -3.0% |
| PIIND | Chemicals (3) | CUMMINSIND 0.58, BHARATFORG 0.56 | CUMMINSIND +0.6%, BHARATFORG +0.4% |
| SWIGGY | Consumer Services (2) | - | - |
| INDIGO | Services (13) | ASIANPAINT 0.50, HINDPETRO 0.47 | ASIANPAINT +1.7%, HINDPETRO +2.3% |
| AXISBANK | Financial Services (8) | - | - |
| CDSL | Financial Services (8) | CAMS 0.56, KFINTECH 0.52, ANGELONE 0.52, SYRMA 0.50, GODFRYPHLP 0.50 | CAMS -0.9%, KFINTECH +0.7%, ANGELONE +0.3%, SYRMA +0.1%, GODFRYPHLP +0.1% |
| MAHABANK | Financial Services (8) | BANKINDIA 0.59, CANBK 0.54, PNB 0.49 | BANKINDIA +0.4%, CANBK +0.1%, PNB -0.1% |
| CROMPTON | Consumer Durables (11) | HAVELLS 0.50 | HAVELLS +0.9% |
| BPCL | Oil Gas & Consumable Fuels (10) | HINDPETRO 0.61, IOC 0.56, ADANIGREEN 0.47, JUBLFOOD 0.45 | HINDPETRO +2.3%, IOC +0.7%, ADANIGREEN -2.3%, JUBLFOOD +2.5% |
| HINDPETRO | Oil Gas & Consumable Fuels (10) | BPCL 0.61, IOC 0.52, INDIGO 0.47 | BPCL +3.1%, IOC +0.7%, INDIGO +2.8% |
| PIDILITIND | Chemicals (3) | - | - |
| MUTHOOTFIN | Financial Services (8) | HINDZINC 0.72, MANAPPURAM 0.70, INOXWIND 0.61, VEDL 0.55, NBCC 0.54 | HINDZINC -0.0%, MANAPPURAM -0.1%, INOXWIND -0.5%, VEDL -1.4%, NBCC -0.1% |
| JSWENERGY | Power (15) | ADANIENSOL 0.68, TATAPOWER 0.57, BHEL 0.54, ADANIENT 0.51, ADANIPOWER 0.49 | ADANIENSOL -0.3%, TATAPOWER +0.8%, BHEL +1.0%, ADANIENT -1.5%, ADANIPOWER -0.5% |
| APARINDS | Capital Goods (9) | ASTRAL 0.58, ENRIN 0.52, CGPOWER 0.51, KEI 0.48, BHEL 0.48 | ASTRAL -0.6%, ENRIN -0.1%, CGPOWER -2.3%, KEI +0.4%, BHEL +1.0% |
| MARICO | Fast Moving Consumer Goods (6) | BRITANNIA 0.53, HINDUNILVR 0.45 | BRITANNIA +1.3%, HINDUNILVR -0.9% |
| KARURVYSYA | Financial Services (8) | CUB 0.48 | CUB -2.3% |
| FORCEMOT | Automobile and Auto Components (4) | NAVINFLUOR 0.51, ABB 0.46 | NAVINFLUOR -0.4%, ABB -1.0% |
| GMRAIRPORT | Services (13) | UNOMINDA 0.53, SHREECEM 0.50 | UNOMINDA +1.7%, SHREECEM +1.2% |
| MOTILALOFS | Financial Services (8) | NAM-INDIA 0.64, CAMS 0.64, 360ONE 0.61, ANGELONE 0.52, CHOLAFIN 0.49 | NAM-INDIA +1.3%, CAMS -0.9%, 360ONE -0.3%, ANGELONE +0.3%, CHOLAFIN +0.9% |
| INOXWIND | Capital Goods (9) | SUZLON 0.71, COCHINSHIP 0.68, RVNL 0.65, JIOFIN 0.64, NBCC 0.63 | SUZLON -1.1%, COCHINSHIP -1.0%, RVNL -0.5%, JIOFIN +0.2%, NBCC -0.1% |
| ATHERENERG | Automobile and Auto Components (4) | POLYCAB 0.55, ENRIN 0.48, ADANIGREEN 0.46 | POLYCAB -0.3%, ENRIN -0.1%, ADANIGREEN -2.3% |
| ANANDRATHI | Financial Services (8) | - | - |
| ACUTAAS | Healthcare (1) | SONACOMS 0.46 | SONACOMS +0.9% |
| MCX | Financial Services (8) | BSE 0.49, ANGELONE 0.46 | BSE +1.1%, ANGELONE +0.3% |
| KALYANKJIL | Consumer Durables (11) | KEI 0.47 | KEI +0.4% |
| INDHOTEL | Consumer Services (2) | - | - |
| PNB | Financial Services (8) | CANBK 0.79, BANKINDIA 0.76, UNIONBANK 0.72, BANKBARODA 0.68, INDIANB 0.63 | CANBK +0.1%, BANKINDIA +0.4%, UNIONBANK -0.3%, BANKBARODA +2.0%, INDIANB +0.1% |
| KOTAKBANK | Financial Services (8) | - | - |
| RADICO | Fast Moving Consumer Goods (6) | VBL 0.58, OBEROIRLTY 0.46, SUPREMEIND 0.46 | VBL -0.9%, OBEROIRLTY +1.1%, SUPREMEIND -0.2% |
| PHOENIXLTD | Realty (7) | DLF 0.62, OBEROIRLTY 0.59, PRESTIGE 0.53, GODREJPROP 0.51 | DLF +1.3%, OBEROIRLTY +1.1%, PRESTIGE -0.1%, GODREJPROP +1.5% |
| ICICIBANK | Financial Services (8) | - | - |
| TMPV | Automobile and Auto Components (4) | - | - |
| RVNL | Construction (17) | IRFC 0.76, BDL 0.69, HINDZINC 0.68, INOXWIND 0.65, SUZLON 0.64 | IRFC +0.5%, BDL +0.8%, HINDZINC -0.0%, INOXWIND -0.5%, SUZLON -1.1% |
| TATAPOWER | Power (15) | JSWENERGY 0.57, RVNL 0.53, SUPREMEIND 0.52, NBCC 0.51, IRFC 0.50 | JSWENERGY +3.2%, RVNL -0.5%, SUPREMEIND -0.2%, NBCC -0.1%, IRFC +0.5% |
| NMDC | Metals & Mining (16) | JINDALSTEL 0.63, HINDALCO 0.54, NBCC 0.49, SAIL 0.48, NATIONALUM 0.48 | JINDALSTEL -1.2%, HINDALCO -0.5%, NBCC -0.1%, SAIL -1.2%, NATIONALUM -1.6% |
| COCHINSHIP | Capital Goods (9) | INOXWIND 0.68, BDL 0.60, MANAPPURAM 0.58, MUTHOOTFIN 0.52, MAZDOCK 0.51 | INOXWIND -0.5%, BDL +0.8%, MANAPPURAM -0.1%, MUTHOOTFIN -3.0%, MAZDOCK +0.2% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| SWIGGY | 217.2 | +12.7% | +2.2 | 8.2x | 0.91 | +22.5% | +13.0% | 5.0% | +9% long build-up | +0.2% | 3.6% | -48% | mixed 20d-up |
| INDIGO | 5820.0 | +2.8% | +1.2 | 1.6x | 1.00 | +4.6% | +2.8% | 2.2% | +12% long build-up | +0.2% | 1.6% | +0% | up 20d-up |
| AXISBANK | 1467.5 | +3.0% | +1.2 | 1.1x | 0.95 | +1.7% | +9.3% | 2.5% | +3% | +0.2% | 1.3% | -0% | up 20d-up |
| CDSL | 1391.2 | -3.0% | -1.0 | 2.3x | 0.52 | -3.0% | -4.4% | 3.1% | +5% short build-up | +0.2% | 2.1% | -11% | mixed 20d-down |
| MAHABANK | 107.2 | +1.6% | +0.5 | 0.8x | 1.00 | +7.2% | +16.7% | 3.6% | +0% | +0.2% | 6.1% | +0% | up 20d-up |
| CROMPTON | 202.7 | +5.0% | +1.3 | 2.7x | 0.88 | +5.6% | -6.1% | 3.6% | +4% long build-up | +0.2% | 2.4% | -35% | mixed |
| BPCL | 305.0 | +3.1% | +1.3 | 2.1x | 0.85 | +4.3% | -2.1% | 2.3% | +1% | +0.2% | 1.8% | -22% | up |
| HINDPETRO | 393.5 | +2.3% | +1.0 | 2.2x | 0.74 | +3.6% | +0.7% | 2.1% | +2% | +0.2% | 1.8% | -23% | up |
| PIDILITIND | 1638.0 | +2.4% | +1.0 | 1.2x | 0.94 | +5.2% | +3.7% | 2.4% | +1% | +0.2% | 1.6% | -4% | up 20d-up |
| MUTHOOTFIN | 2491.0 | -3.0% | -1.0 | 1.4x | 0.56 | +0.2% | -15.1% | 3.1% | +3% short build-up | +0.2% | 2.1% | -40% | down |
| JSWENERGY | 493.8 | +3.2% | +0.9 | 4.0x | 0.92 | +1.2% | -5.0% | 3.3% | +4% long build-up | +0.1% | 1.8% | -20% | mixed |
| APARINDS | 14730.0 | -3.5% | -0.9 | 1.0x | 0.09 | -5.4% | +2.6% | 3.9% | +13% short build-up | -0.1% | 3.0% | -24% | down |
| MARICO | 952.8 | +1.5% | +0.8 | 1.1x | 1.00 | +2.5% | +5.6% | 1.9% | +2% | +0.1% | 1.2% | +0% | up 20d-up |
| KARURVYSYA | 325.8 | -3.1% | -0.7 | 3.7x | 0.60 | -0.5% | -14.4% | 4.8% | +20% short build-up | +0.1% | 3.0% | -18% | mixed |
| FORCEMOT | 24620.0 | +1.7% | +0.4 | 1.4x | 0.66 | +7.3% | +24.1% | 3.8% | +4% long build-up | +0.2% | 2.5% | -7% | up |
| GMRAIRPORT | 96.3 | -1.1% | -0.4 | 1.7x | 0.35 | -3.2% | -3.8% | 3.0% | +10% short build-up | +0.3% | 1.9% | -17% | mixed 20d-down |
| MOTILALOFS | 1295.4 | +1.0% | +0.3 | 0.8x | 0.89 | +4.4% | +6.5% | 3.1% | +2% | +0.2% | 2.4% | -0% | up 20d-up |
| INOXWIND | 50.4 | -0.5% | -0.1 | 1.2x | 0.25 | -2.9% | -23.1% | 3.4% | +1% | +0.2% | 3.5% | -61% | down 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 217.2 | +12.7% | +2.2 | 8.2x | 0.91 | +22.5% | +13.0% | 5.0% | +9% long build-up | +0.2% | 3.6% | -48% | mixed 20d-up |
| CROMPTON | 202.7 | +5.0% | +1.3 | 2.7x | 0.88 | +5.6% | -6.1% | 3.6% | +4% long build-up | +0.2% | 2.4% | -35% | mixed |
| BPCL | 305.0 | +3.1% | +1.3 | 2.1x | 0.85 | +4.3% | -2.1% | 2.3% | +1% | +0.2% | 1.8% | -22% | up |
| TVSMOTOR | 4480.0 | +3.7% | +1.3 | 1.1x | 0.94 | +2.4% | -0.4% | 2.8% | +1% | +0.2% | - | -3% | up |
| TMPV | 266.6 | +3.4% | +1.2 | 1.9x | 0.80 | +3.0% | -10.3% | 2.7% | -0% | +0.2% | 2.0% | -35% | mixed |
| INDIGO | 5820.0 | +2.8% | +1.2 | 1.6x | 1.00 | +4.6% | +2.8% | 2.2% | +12% long build-up | +0.2% | 1.6% | +0% | up 20d-up |
| AXISBANK | 1467.5 | +3.0% | +1.2 | 1.1x | 0.95 | +1.7% | +9.3% | 2.5% | +3% | +0.2% | 1.3% | -0% | up 20d-up |
| HINDPETRO | 393.5 | +2.3% | +1.0 | 2.2x | 0.74 | +3.6% | +0.7% | 2.1% | +2% | +0.2% | 1.8% | -23% | up |
| PIDILITIND | 1638.0 | +2.4% | +1.0 | 1.2x | 0.94 | +5.2% | +3.7% | 2.4% | +1% | +0.2% | 1.6% | -4% | up 20d-up |
| JSWENERGY | 493.8 | +3.2% | +0.9 | 4.0x | 0.92 | +1.2% | -5.0% | 3.3% | +4% long build-up | +0.1% | 1.8% | -20% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| DRREDDY | 1367.8 | -3.5% | -1.5 | 1.5x | 0.02 | -1.1% | -1.4% | 2.4% | +7% short build-up | +0.1% | - | -6% | mixed |
| GVT&D | 4156.0 | -4.0% | -1.1 | 1.6x | 0.60 | -2.6% | -1.1% | 3.7% | +7% short build-up | -0.0% | - | -26% | mixed |
| PREMIERENE | 815.5 | -2.5% | -1.0 | 1.2x | 0.20 | +0.1% | -8.9% | 2.6% | +2% | +0.1% | - | -28% | down |
| CDSL | 1391.2 | -3.0% | -1.0 | 2.3x | 0.52 | -3.0% | -4.4% | 3.1% | +5% short build-up | +0.2% | 2.1% | -11% | mixed 20d-down |
| POWERINDIA | 30450.0 | -3.5% | -1.0 | 0.9x | 0.47 | -5.6% | +6.7% | 3.6% | +1% | -0.1% | - | -21% | mixed |
| CGPOWER | 785.1 | -2.3% | -1.0 | 0.9x | 0.18 | -3.8% | -4.5% | 2.4% | +1% | -0.0% | - | -20% | down |
| MUTHOOTFIN | 2491.0 | -3.0% | -1.0 | 1.4x | 0.56 | +0.2% | -15.1% | 3.1% | +3% short build-up | +0.2% | 2.1% | -40% | down |
| APARINDS | 14730.0 | -3.5% | -0.9 | 1.0x | 0.09 | -5.4% | +2.6% | 3.9% | +13% short build-up | -0.1% | 3.0% | -24% | down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 217.2 | +12.7% | +2.2 | 8.2x | 0.91 | +22.5% | +13.0% | 5.0% | +9% long build-up | +0.2% | 3.6% | -48% | mixed 20d-up |
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| SAIL | 156.9 | -1.2% | -0.5 | 4.0x | 0.39 | -1.4% | -11.7% | 2.6% | -2% | +0.2% | - | -25% | down |
| JSWENERGY | 493.8 | +3.2% | +0.9 | 4.0x | 0.92 | +1.2% | -5.0% | 3.3% | +4% long build-up | +0.1% | 1.8% | -20% | mixed |
| KARURVYSYA | 325.8 | -3.1% | -0.7 | 3.7x | 0.60 | -0.5% | -14.4% | 4.8% | +20% short build-up | +0.1% | 3.0% | -18% | mixed |
| CROMPTON | 202.7 | +5.0% | +1.3 | 2.7x | 0.88 | +5.6% | -6.1% | 3.6% | +4% long build-up | +0.2% | 2.4% | -35% | mixed |
| CDSL | 1391.2 | -3.0% | -1.0 | 2.3x | 0.52 | -3.0% | -4.4% | 3.1% | +5% short build-up | +0.2% | 2.1% | -11% | mixed 20d-down |
| HINDPETRO | 393.5 | +2.3% | +1.0 | 2.2x | 0.74 | +3.6% | +0.7% | 2.1% | +2% | +0.2% | 1.8% | -23% | up |
| BPCL | 305.0 | +3.1% | +1.3 | 2.1x | 0.85 | +4.3% | -2.1% | 2.3% | +1% | +0.2% | 1.8% | -22% | up |
| SUPREMEIND | 3053.0 | -0.2% | -0.1 | 2.1x | 0.59 | -3.0% | -8.6% | 2.5% | +2% | +0.1% | - | -25% | down |
| MPHASIS | 2401.0 | -2.4% | -0.7 | 2.0x | 0.00 | +1.4% | -0.4% | 3.6% | +7% short build-up | +0.1% | - | -19% | down NR7 |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 217.2 | +12.7% | +2.2 | 8.2x | 0.91 | +22.5% | +13.0% | 5.0% | +9% long build-up | +0.2% | 3.6% | -48% | mixed 20d-up |
| INDIGO | 5820.0 | +2.8% | +1.2 | 1.6x | 1.00 | +4.6% | +2.8% | 2.2% | +12% long build-up | +0.2% | 1.6% | +0% | up 20d-up |
| PIDILITIND | 1638.0 | +2.4% | +1.0 | 1.2x | 0.94 | +5.2% | +3.7% | 2.4% | +1% | +0.2% | 1.6% | -4% | up 20d-up |
| ZYDUSLIFE | 1254.9 | +0.5% | +0.2 | 1.2x | 0.55 | +5.6% | +4.0% | 2.5% | +3% | +0.1% | - | -1% | up 20d-up NR7 |
| AXISBANK | 1467.5 | +3.0% | +1.2 | 1.1x | 0.95 | +1.7% | +9.3% | 2.5% | +3% | +0.2% | 1.3% | -0% | up 20d-up |
| MARICO | 952.8 | +1.5% | +0.8 | 1.1x | 1.00 | +2.5% | +5.6% | 1.9% | +2% | +0.1% | 1.2% | +0% | up 20d-up |
| MOTILALOFS | 1295.4 | +1.0% | +0.3 | 0.8x | 0.89 | +4.4% | +6.5% | 3.1% | +2% | +0.2% | 2.4% | -0% | up 20d-up |
| MAHABANK | 107.2 | +1.6% | +0.5 | 0.8x | 1.00 | +7.2% | +16.7% | 3.6% | +0% | +0.2% | 6.1% | +0% | up 20d-up |
| BANKBARODA | 300.8 | +2.0% | +0.8 | 0.7x | 1.00 | +4.1% | +8.9% | 2.6% | +3% | +0.2% | - | -8% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| CDSL | 1391.2 | -3.0% | -1.0 | 2.3x | 0.52 | -3.0% | -4.4% | 3.1% | +5% short build-up | +0.2% | 2.1% | -11% | mixed 20d-down |
| CUB | 205.2 | -2.3% | -0.5 | 1.9x | 0.38 | -3.4% | -13.0% | 5.0% | +6% short build-up | +0.1% | - | -19% | mixed 20d-down |
| ADANIENT | 2475.4 | -1.5% | -0.5 | 1.8x | 0.40 | -5.3% | -9.7% | 2.8% | +2% | +0.2% | - | -24% | down 20d-down |
| GMRAIRPORT | 96.3 | -1.1% | -0.4 | 1.7x | 0.35 | -3.2% | -3.8% | 3.0% | +10% short build-up | +0.3% | 1.9% | -17% | mixed 20d-down |
| VMM | 83.0 | -1.4% | -0.4 | 1.6x | 0.68 | -6.5% | -13.5% | 3.5% | +1% | +0.2% | - | -40% | down 20d-down |
| INOXWIND | 50.4 | -0.5% | -0.1 | 1.2x | 0.25 | -2.9% | -23.1% | 3.4% | +1% | +0.2% | 3.5% | -61% | down 20d-down |
| ONGC | 219.3 | -0.9% | -0.6 | 1.0x | 0.39 | -1.3% | -2.3% | 1.5% | +3% | +0.0% | - | -29% | down 20d-down |
| DIXON | 12421.0 | -1.0% | -0.2 | 1.0x | 0.61 | -2.9% | -4.4% | 4.2% | +1% | +0.1% | - | -17% | mixed 20d-down NR7 |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDIGO | 5820.0 | +2.8% | +1.2 | 1.6x | 1.00 | +4.6% | +2.8% | 2.2% | +12% long build-up | +0.2% | 1.6% | +0% | up 20d-up |
| SWIGGY | 217.2 | +12.7% | +2.2 | 8.2x | 0.91 | +22.5% | +13.0% | 5.0% | +9% long build-up | +0.2% | 3.6% | -48% | mixed 20d-up |
| CHOLAFIN | 1782.7 | +0.9% | +0.3 | 0.5x | 0.87 | +2.9% | -4.3% | 2.7% | +6% long build-up | +0.3% | - | -9% | mixed |
| SONACOMS | 982.6 | +0.9% | +0.3 | 0.8x | 0.88 | +2.5% | +6.1% | 2.6% | +5% long build-up | +0.1% | - | -1% | up |
| FORCEMOT | 24620.0 | +1.7% | +0.4 | 1.4x | 0.66 | +7.3% | +24.1% | 3.8% | +4% long build-up | +0.2% | 2.5% | -7% | up |
| MANKIND | 2744.4 | +0.4% | +0.2 | 1.4x | 0.29 | -0.2% | +4.0% | 1.9% | +4% long build-up | +0.1% | - | -2% | up |
| PAYTM | 1705.0 | +0.1% | +0.0 | 0.8x | 0.36 | -2.3% | -11.4% | 3.3% | +4% long build-up | +0.2% | - | -13% | mixed |
| AUBANK | 955.1 | +0.4% | +0.1 | 0.7x | 0.24 | -0.8% | -2.5% | 3.1% | +4% long build-up | +0.2% | - | -17% | mixed |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| KARURVYSYA | 325.8 | -3.1% | -0.7 | 3.7x | 0.60 | -0.5% | -14.4% | 4.8% | +20% short build-up | +0.1% | 3.0% | -18% | mixed |
| APARINDS | 14730.0 | -3.5% | -0.9 | 1.0x | 0.09 | -5.4% | +2.6% | 3.9% | +13% short build-up | -0.1% | 3.0% | -24% | down |
| GMRAIRPORT | 96.3 | -1.1% | -0.4 | 1.7x | 0.35 | -3.2% | -3.8% | 3.0% | +10% short build-up | +0.3% | 1.9% | -17% | mixed 20d-down |
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| ACUTAAS | 4250.0 | -0.6% | -0.2 | 0.7x | 0.44 | +1.7% | +6.3% | 3.0% | +10% short build-up | +0.1% | 3.2% | -3% | up NR7 |
| TATAELXSI | 3915.0 | -3.0% | -0.8 | 1.4x | 0.36 | +2.8% | +1.4% | 4.0% | +10% short build-up | +0.2% | - | -34% | up |
| ENRIN | 3409.0 | -0.1% | -0.0 | 0.7x | 1.00 | +1.5% | +12.2% | 3.8% | +9% short build-up | +0.0% | - | -14% | up NR7 |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 24620.0 | +1.7% | +0.4 | 1.4x | 0.66 | +7.3% | +24.1% | 3.8% | +4% long build-up | +0.2% | 2.5% | -7% | up |
| BANKINDIA | 179.1 | +0.4% | +0.1 | 0.8x | 0.77 | +6.2% | +18.3% | 3.5% | +3% | +0.1% | - | -3% | up NR7 |
| POLICYBZR | 1231.7 | +0.4% | +0.1 | 0.3x | 0.57 | +2.0% | +17.3% | 4.2% | +1% | +0.3% | - | -37% | up |
| MAHABANK | 107.2 | +1.6% | +0.5 | 0.8x | 1.00 | +7.2% | +16.7% | 3.6% | +0% | +0.2% | 6.1% | +0% | up 20d-up |
| NAVINFLUOR | 11406.0 | -0.4% | -0.1 | 1.0x | 0.34 | +6.6% | +14.4% | 2.9% | -4% long unwinding | -0.0% | - | -4% | up |
| MAXHEALTH | 1081.9 | +1.7% | +0.6 | 0.7x | 0.72 | -0.5% | +14.3% | 2.9% | +3% long build-up | +0.1% | - | -7% | up |
| FORTIS | 868.6 | -1.0% | -0.3 | 0.2x | 0.00 | +0.9% | +14.3% | 2.8% | +0% | +0.1% | - | -14% | up |
| ANGELONE | 387.7 | +0.3% | +0.1 | 0.5x | 0.84 | -0.5% | +13.7% | 3.8% | +0% | +0.2% | - | -3% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1597.1 | -1.0% | -0.1 | 0.2x | 0.19 | +0.6% | -28.2% | 6.5% | -0% | +0.2% | - | -31% | down NR7 |
| INOXWIND | 50.4 | -0.5% | -0.1 | 1.2x | 0.25 | -2.9% | -23.1% | 3.4% | +1% | +0.2% | 3.5% | -61% | down 20d-down |
| KAYNES | 2696.6 | -0.9% | -0.2 | 0.2x | 0.56 | -1.8% | -22.6% | 3.6% | -0% | +0.1% | - | -46% | down NR7 |
| PATANJALI | 333.5 | -15.5% | -4.3 | 6.8x | 0.14 | -15.1% | -22.6% | 4.3% | +10% short build-up | +0.1% | 5.2% | -43% | mixed 20d-down |
| PIIND | 1348.1 | -15.3% | -4.0 | 6.2x | 0.02 | -16.6% | -22.5% | 4.5% | +27% short build-up | -0.1% | 3.2% | -61% | down 20d-down |
| ADANIGREEN | 1158.0 | -2.3% | -0.6 | 0.7x | 0.26 | -3.5% | -18.6% | 3.9% | +2% | +0.2% | - | -29% | down 20d-down |
| MANAPPURAM | 265.2 | -0.1% | -0.0 | 0.4x | 1.00 | -0.6% | -17.1% | 3.6% | -0% | +0.2% | - | -30% | down NR7 |
| MUTHOOTFIN | 2491.0 | -3.0% | -1.0 | 1.4x | 0.56 | +0.2% | -15.1% | 3.1% | +3% short build-up | +0.2% | 2.1% | -40% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDIGO | 5820.0 | +2.8% | +1.2 | 1.6x | 1.00 | +4.6% | +2.8% | 2.2% | +12% long build-up | +0.2% | 1.6% | +0% | up 20d-up |
| MAHABANK | 107.2 | +1.6% | +0.5 | 0.8x | 1.00 | +7.2% | +16.7% | 3.6% | +0% | +0.2% | 6.1% | +0% | up 20d-up |
| MARICO | 952.8 | +1.5% | +0.8 | 1.1x | 1.00 | +2.5% | +5.6% | 1.9% | +2% | +0.1% | 1.2% | +0% | up 20d-up |
| AXISBANK | 1467.5 | +3.0% | +1.2 | 1.1x | 0.95 | +1.7% | +9.3% | 2.5% | +3% | +0.2% | 1.3% | -0% | up 20d-up |
| MOTILALOFS | 1295.4 | +1.0% | +0.3 | 0.8x | 0.89 | +4.4% | +6.5% | 3.1% | +2% | +0.2% | 2.4% | -0% | up 20d-up |
| ETERNAL | 408.0 | +0.3% | +0.1 | 0.8x | 0.98 | +9.8% | +12.0% | 2.7% | +1% | +0.2% | - | -0% | up |
| COFORGE | 2269.0 | +1.5% | +0.4 | 0.4x | 0.98 | +6.9% | +11.6% | 3.7% | +3% long build-up | +0.1% | - | -1% | up |
| GAIL | 201.7 | +0.2% | +0.1 | 1.2x | 0.75 | +4.9% | +7.3% | 2.3% | +4% long build-up | +0.1% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

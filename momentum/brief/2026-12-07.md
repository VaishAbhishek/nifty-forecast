# F&O momentum data for 2026-12-07

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-04).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25698.9, last day +0.20%, 5 days +0.36%. Regime: **chop** (10-day efficiency 0.07, against 20/50-day averages: up).
- India VIX: 15.06.
- Momentum crash risk: **normal** (Nifty -1.7% from its 20-day high, above its 50-day average; VIX 0.99 times its 60-day median).
- Expected index gap: +0.27% (GIFT Nifty 25900.5 against the Nifty futures close 25830.8; GIFT's own change +0.58%). An estimate, not the open.
- Overnight: brent -1.42%, nasdaq -2.00%, spx -1.20%, usdinr +0.09%.
- Flows (units as Upstox reports them): FII cash net -456 (2026-12-04); DII cash net +743 (2026-12-04); FII index futures 24% long; FII stock futures 58% long.
- Sector indices, last session and 5 sessions: Bank +1.3% / +1.7%, Financials +0.4% / +1.4%, IT +1.9% / +0.5%, Auto -0.6% / -0.9%, Pharma -0.2% / +3.0%, Metal -0.2% / -0.7%, FMCG +0.8% / -0.0%, Energy -0.6% / +0.2%, Realty +0.1% / -0.4%.

## What past gaps did next (all F&O stocks, about one year, 20659 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5084 | 50% | 64% | +0.02% |
| down 1-2% | 2636 | 52% | 41% | +0.17% |
| down 2-4% | 924 | 43% | 29% | -0.30% |
| down 4+% | 192 | 35% | 14% | -0.63% |
| up 0.5-1% | 7126 | 46% | 69% | -0.03% |
| up 1-2% | 3351 | 50% | 46% | +0.06% |
| up 2-4% | 1023 | 53% | 24% | +0.24% |
| up 4+% | 323 | 39% | 9% | -0.52% |

Futures open interest source: end-of-day snapshot of 2026-12-04.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 1947.0 | 2009.5 | 1861.0 | 2306.5 | 2.2 | -4% | +3.1% | 1.06 | 2026-12-29 |
| AUROPHARMA | UP | 95 | tight base | no | 1901.6 | 1906.8 | 1782.4 | 2155.6 | 3.0 | -0% | +6.1% | 0.92 | 2026-12-29 |
| KOTAKBANK | UP | 95 | tight base | no | 530.0 | 538.3 | 499.0 | 616.9 | 3.1 | -1% | +6.0% | 0.88 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 677.5 | 725.6 | 617.0 | 942.7 | 3.4 | -7% | +2.7% | 0.68 | 2026-12-29 |
| PAYTM | UP | 94 | tight base | no | 1745.0 | 1856.8 | 1695.5 | 2179.3 | 2.2 | -11% | +0.2% | 0.72 | 2026-12-29 |
| ICICIBANK | UP | 93 | tight base | no | 1663.0 | 1689.2 | 1584.9 | 1897.7 | 2.6 | -1% | +4.4% | 0.52 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 905.9 | 927.9 | 877.9 | 1028.0 | 2.3 | -2% | +2.4% | 1.01 | 2026-12-29 |
| NYKAA | UP | 92 | tight base | no | 355.1 | 369.7 | 349.3 | 410.6 | 2.3 | -4% | +1.2% | 1.12 | 2026-12-29 |
| MAHABANK | UP | 92 | tight base | no | 100.0 | 101.8 | 93.8 | 117.6 | 2.4 | -1% | +4.5% | 1.17 | 2026-12-29 |
| RADICO | UP | 91 | tight base | no | 4599.6 | 4820.1 | 4532.0 | 5396.3 | 2.5 | -4% | -1.0% | 1.06 | 2026-12-29 |
| PNB | UP | 91 | tight base | no | 149.1 | 156.8 | 144.7 | 180.9 | 2.4 | -5% | +1.8% | 0.92 | 2026-12-29 |
| ETERNAL | UP | 90 | tight base | yes | 371.4 | 383.0 | 360.4 | 428.4 | 2.2 | -3% | +2.3% | 0.99 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1616.8 | 1564.0 | 1695.0 | 1302.1 | 3.0 | -53% | +0.7% | 1.13 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | yes | 51.9 | 51.3 | 57.1 | 39.7 | 2.7 | -62% | -2.7% | 1.39 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 35.2 | 34.4 | 37.4 | 28.4 | 2.9 | -42% | -3.2% | 1.61 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 259.0 | 254.9 | 273.8 | 217.1 | 2.1 | -37% | +0.4% | 0.69 | 2026-12-29 |
| SWIGGY | DOWN | 2 | tight base | no | 177.4 | 173.3 | 196.0 | 127.9 | 2.9 | -58% | -1.5% | 0.90 | 2026-12-29 |
| TATAPOWER | DOWN | 4 | tight base | no | 323.0 | 318.4 | 343.4 | 268.4 | 3.4 | -31% | +0.9% | 1.03 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | +0.2% | +0.1% | +1.9% | 50% |
| 2 | Healthcare | 17 | -0.9% | +2.6% | +1.4% | 82% |
| 3 | Financial Services | 55 | +0.4% | -0.8% | +1.0% | 42% |
| 4 | Chemicals | 7 | -1.8% | +0.7% | +0.0% | 57% |
| 5 | Fast Moving Consumer Goods | 14 | +0.7% | -1.0% | -1.2% | 29% |
| 6 | Consumer Durables | 10 | -0.6% | -0.4% | -1.7% | 40% |
| 7 | Automobile and Auto Components | 16 | -0.8% | +0.8% | -1.8% | 62% |
| 8 | Services | 5 | -0.2% | +0.2% | -3.0% | 60% |
| 9 | Consumer Services | 9 | -1.5% | +1.1% | -3.4% | 67% |
| 10 | Capital Goods | 27 | -1.2% | +1.9% | -3.9% | 70% |
| 11 | Information Technology | 13 | +1.8% | -1.0% | -4.5% | 46% |
| 12 | Oil Gas & Consumable Fuels | 9 | +0.6% | -1.0% | -4.9% | 33% |
| 13 | Telecommunication | 3 | -0.2% | -0.4% | -6.6% | 33% |
| 14 | Construction | 3 | -0.5% | -2.0% | -8.8% | 33% |
| 15 | Construction Materials | 4 | -2.3% | -4.3% | -8.9% | 0% |
| 16 | Power | 8 | -1.3% | +0.7% | -9.7% | 62% |
| 17 | Metals & Mining | 10 | -0.7% | -1.3% | -9.9% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| KAYNES | Capital Goods (10) | SAIL 0.49, JINDALSTEL 0.47, PREMIERENE 0.46 | SAIL -0.5%, JINDALSTEL -2.3%, PREMIERENE -1.1% |
| CUB | Financial Services (3) | - | - |
| GLENMARK | Healthcare (2) | - | - |
| PETRONET | Oil Gas & Consumable Fuels (12) | COROMANDEL 0.50 | COROMANDEL -0.4% |
| RBLBANK | Financial Services (3) | VEDL 0.50 | VEDL -0.6% |
| BANKINDIA | Financial Services (3) | PNB 0.76, CANBK 0.71, BANKBARODA 0.68, MAHABANK 0.61, UNIONBANK 0.61 | PNB +2.3%, CANBK +2.4%, BANKBARODA +4.4%, MAHABANK +2.4%, UNIONBANK +0.7% |
| DIVISLAB | Healthcare (2) | LAURUSLABS 0.55, AUROPHARMA 0.50, SONACOMS 0.47 | LAURUSLABS +1.5%, AUROPHARMA +1.2%, SONACOMS -1.1% |
| MCX | Financial Services (3) | BSE 0.46 | BSE +1.1% |
| ULTRACEMCO | Construction Materials (15) | SHREECEM 0.65, AMBUJACEM 0.50 | SHREECEM -2.8%, AMBUJACEM -1.8% |
| KOTAKBANK | Financial Services (3) | - | - |
| DIXON | Consumer Durables (6) | NBCC 0.67, DELHIVERY 0.53, RELIANCE 0.51, SRF 0.48, JIOFIN 0.46 | NBCC -0.8%, DELHIVERY -0.2%, RELIANCE +0.4%, SRF -1.0%, JIOFIN -0.7% |
| HINDUNILVR | Fast Moving Consumer Goods (5) | DABUR 0.62, BRITANNIA 0.61, GODREJCP 0.59, COLPAL 0.50, MARICO 0.47 | DABUR -0.1%, BRITANNIA +1.3%, GODREJCP +1.3%, COLPAL +0.2%, MARICO -1.0% |
| VMM | Consumer Services (9) | - | - |
| AUROPHARMA | Healthcare (2) | DIVISLAB 0.50, SONACOMS 0.48, LAURUSLABS 0.46, UNOMINDA 0.46 | DIVISLAB +1.3%, SONACOMS -1.1%, LAURUSLABS +1.5%, UNOMINDA -1.5% |
| LICHSGFIN | Financial Services (3) | PNBHOUSING 0.50, DELHIVERY 0.46 | PNBHOUSING +2.8%, DELHIVERY -0.2% |
| IDFCFIRSTB | Financial Services (3) | AUBANK 0.64, PNBHOUSING 0.51, BANKINDIA 0.49 | AUBANK +0.4%, PNBHOUSING +2.8%, BANKINDIA +4.7% |
| KARURVYSYA | Financial Services (3) | CONCOR 0.47, MAHABANK 0.47 | CONCOR +1.6%, MAHABANK +2.4% |
| UNIONBANK | Financial Services (3) | PNB 0.72, CANBK 0.66, BANKINDIA 0.61, INDIANB 0.53, BANKBARODA 0.51 | PNB +2.3%, CANBK +2.4%, BANKINDIA +4.7%, INDIANB +0.9%, BANKBARODA +4.4% |
| CROMPTON | Consumer Durables (6) | HAVELLS 0.53 | HAVELLS -0.0% |
| ATHERENERG | Automobile and Auto Components (7) | POLYCAB 0.49, ACUTAAS 0.47, ENRIN 0.47 | POLYCAB -2.2%, ACUTAAS -0.2%, ENRIN -1.7% |
| KALYANKJIL | Consumer Durables (6) | SWIGGY 0.49, KEI 0.47 | SWIGGY -2.4%, KEI -1.5% |
| PAYTM | Financial Services (3) | - | - |
| ICICIBANK | Financial Services (3) | - | - |
| INDHOTEL | Consumer Services (9) | - | - |
| NYKAA | Consumer Services (9) | POLYCAB 0.50, GVT&D 0.48, PREMIERENE 0.46 | POLYCAB -2.2%, GVT&D -2.9%, PREMIERENE -1.1% |
| MAHABANK | Financial Services (3) | BANKINDIA 0.61, CANBK 0.54, PNB 0.51, UNIONBANK 0.50, KARURVYSYA 0.47 | BANKINDIA +4.7%, CANBK +2.4%, PNB +2.3%, UNIONBANK +0.7%, KARURVYSYA -1.4% |
| RADICO | Fast Moving Consumer Goods (5) | VBL 0.56, LODHA 0.47, SUPREMEIND 0.47, GODFRYPHLP 0.47 | VBL +1.3%, LODHA -0.1%, SUPREMEIND -2.5%, GODFRYPHLP +1.2% |
| PNB | Financial Services (3) | CANBK 0.79, BANKINDIA 0.76, UNIONBANK 0.72, BANKBARODA 0.71, INDIANB 0.64 | CANBK +2.4%, BANKINDIA +4.7%, UNIONBANK +0.7%, BANKBARODA +4.4%, INDIANB +0.9% |
| ETERNAL | Consumer Services (9) | - | - |
| PIIND | Chemicals (4) | CUMMINSIND 0.70, BHARATFORG 0.65, SUPREMEIND 0.49 | CUMMINSIND -0.4%, BHARATFORG -1.4%, SUPREMEIND -2.5% |
| INOXWIND | Capital Goods (10) | SUZLON 0.72, JIOFIN 0.66, RVNL 0.64, HINDZINC 0.61, NBCC 0.59 | SUZLON -1.3%, JIOFIN -0.7%, RVNL -0.5%, HINDZINC -1.6%, NBCC -0.8% |
| SUZLON | Capital Goods (10) | INOXWIND 0.72, RVNL 0.63, IRFC 0.62, BHEL 0.59, UPL 0.59 | INOXWIND -1.1%, RVNL -0.5%, IRFC +0.0%, BHEL -1.9%, UPL -1.9% |
| TMPV | Automobile and Auto Components (7) | - | - |
| SWIGGY | Consumer Services (9) | KALYANKJIL 0.49, JIOFIN 0.46 | KALYANKJIL -1.8%, JIOFIN -0.7% |
| TATAPOWER | Power (16) | JSWENERGY 0.57, RVNL 0.54, SUPREMEIND 0.51, ADANIPOWER 0.50, NBCC 0.49 | JSWENERGY -2.6%, RVNL -0.5%, SUPREMEIND -2.5%, ADANIPOWER -1.5%, NBCC -0.8% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KAYNES | 2747.0 | -6.6% | -1.3 | 2.1x | 0.05 | +0.8% | -16.6% | 5.6% | +20% short build-up | +0.1% | 2.7% | -51% | down |
| CUB | 212.5 | -5.7% | -1.2 | 3.1x | 0.13 | -8.8% | -2.8% | 5.0% | +14% short build-up | +0.1% | 2.9% | -16% | mixed 20d-down |
| GLENMARK | 3015.6 | +2.9% | +1.1 | 0.8x | 0.82 | +6.4% | +21.5% | 2.5% | +4% long build-up | +0.1% | 1.0% | -1% | up 20d-up |
| PETRONET | 345.0 | +3.4% | +1.7 | 1.3x | 1.00 | +7.0% | +8.8% | 1.9% | +1% | +0.2% | 1.5% | +0% | up 20d-up |
| RBLBANK | 408.9 | +4.8% | +1.6 | 2.9x | 0.92 | +4.8% | +9.8% | 2.9% | +2% | +0.1% | 1.8% | -5% | up 20d-up |
| BANKINDIA | 168.6 | +4.7% | +1.3 | 2.2x | 0.85 | +3.8% | +21.3% | 3.4% | +5% long build-up | +0.2% | 2.3% | -5% | up |
| DIVISLAB | 12841.0 | +1.3% | +0.5 | 0.8x | 0.69 | +11.1% | +26.6% | 2.5% | +3% long build-up | +0.2% | 1.9% | -1% | up 20d-up |
| MCX | 4112.3 | +1.0% | +0.3 | 0.8x | 0.90 | +5.4% | +22.2% | 3.5% | +4% long build-up | +0.2% | 2.2% | -0% | up 20d-up NR7 |
| ULTRACEMCO | 11869.0 | -2.9% | -1.3 | 1.4x | 0.00 | -5.6% | -3.1% | 2.4% | +3% | +0.3% | 1.4% | -9% | mixed 20d-down |
| KOTAKBANK | 530.0 | +2.4% | +1.0 | 1.2x | 0.69 | +6.0% | +13.5% | 2.4% | +2% | +0.2% | 1.3% | -1% | up 20d-up |
| DIXON | 12785.0 | -3.1% | -0.9 | 2.2x | 0.37 | -2.7% | +1.3% | 3.6% | +12% short build-up | +0.2% | 2.2% | -15% | mixed |
| HINDUNILVR | 2207.0 | +1.8% | +0.7 | 1.6x | 0.73 | +4.2% | +11.3% | 2.4% | +6% long build-up | +0.3% | 1.2% | -11% | up 20d-up |
| VMM | 88.8 | -2.2% | -0.6 | 2.8x | 0.34 | -7.6% | -5.4% | 3.5% | +2% | +0.3% | 2.1% | -36% | down 20d-down |
| AUROPHARMA | 1901.6 | +1.2% | +0.6 | 0.9x | 0.97 | +6.1% | +6.5% | 2.2% | +1% | +0.2% | 1.5% | -0% | up 20d-up |
| LICHSGFIN | 604.0 | +1.6% | +0.5 | 2.6x | 0.46 | +1.6% | +14.2% | 3.4% | +9% long build-up | +0.1% | 1.8% | -3% | up |
| IDFCFIRSTB | 86.5 | +1.2% | +0.4 | 2.5x | 0.52 | -0.3% | +11.2% | 3.0% | +7% long build-up | +0.3% | 1.9% | -3% | up |
| KARURVYSYA | 327.5 | -1.4% | -0.3 | 2.0x | 0.20 | -11.8% | -9.2% | 4.3% | +12% short build-up | +0.1% | 2.7% | -18% | mixed 20d-down |
| UNIONBANK | 209.0 | +0.7% | +0.2 | 2.5x | 0.57 | -1.0% | +11.2% | 3.2% | +8% long build-up | +0.2% | 2.0% | -5% | up |
| CROMPTON | 192.0 | -0.8% | -0.2 | 2.3x | 0.52 | -9.0% | -7.0% | 3.6% | +1% | +0.3% | 2.3% | -38% | mixed 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PETRONET | 345.0 | +3.4% | +1.7 | 1.3x | 1.00 | +7.0% | +8.8% | 1.9% | +1% | +0.2% | 1.5% | +0% | up 20d-up |
| RBLBANK | 408.9 | +4.8% | +1.6 | 2.9x | 0.92 | +4.8% | +9.8% | 2.9% | +2% | +0.1% | 1.8% | -5% | up 20d-up |
| BANKBARODA | 289.0 | +4.4% | +1.5 | 1.8x | 0.92 | +5.1% | +15.8% | 2.8% | +4% long build-up | +0.2% | - | -11% | up |
| HCLTECH | 1438.8 | +4.4% | +1.4 | 1.7x | 0.95 | +1.0% | +0.6% | 3.0% | +1% | +0.2% | - | -19% | up |
| BANKINDIA | 168.6 | +4.7% | +1.3 | 2.2x | 0.85 | +3.8% | +21.3% | 3.4% | +5% long build-up | +0.2% | 2.3% | -5% | up |
| GLENMARK | 3015.6 | +2.9% | +1.1 | 0.8x | 0.82 | +6.4% | +21.5% | 2.5% | +4% long build-up | +0.1% | 1.0% | -1% | up 20d-up |
| KOTAKBANK | 530.0 | +2.4% | +1.0 | 1.2x | 0.69 | +6.0% | +13.5% | 2.4% | +2% | +0.2% | 1.3% | -1% | up 20d-up |
| AXISBANK | 1443.0 | +2.5% | +0.9 | 1.6x | 0.69 | +4.6% | +12.7% | 2.7% | +4% long build-up | +0.3% | - | -1% | up |
| WIPRO | 195.5 | +2.6% | +0.9 | 1.2x | 1.00 | +1.8% | -1.5% | 2.8% | +0% | +0.2% | - | -28% | up |
| SAGILITY | 45.1 | +2.5% | +0.9 | 0.6x | 0.92 | -3.2% | +3.0% | 2.8% | +1% | +0.1% | - | -17% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASTRAL | 1226.0 | -2.9% | -1.5 | 1.0x | 0.09 | -2.9% | -11.7% | 2.0% | +7% short build-up | +0.1% | - | -31% | down |
| KAYNES | 2747.0 | -6.6% | -1.3 | 2.1x | 0.05 | +0.8% | -16.6% | 5.6% | +20% short build-up | +0.1% | 2.7% | -51% | down |
| ULTRACEMCO | 11869.0 | -2.9% | -1.3 | 1.4x | 0.00 | -5.6% | -3.1% | 2.4% | +3% | +0.3% | 1.4% | -9% | mixed 20d-down |
| OIL | 425.7 | -2.7% | -1.2 | 0.5x | 0.00 | -1.8% | -3.2% | 2.3% | -1% | +0.1% | - | -20% | down |
| CUB | 212.5 | -5.7% | -1.2 | 3.1x | 0.13 | -8.8% | -2.8% | 5.0% | +14% short build-up | +0.1% | 2.9% | -16% | mixed 20d-down |
| NYKAA | 355.1 | -2.7% | -1.1 | 0.6x | 0.05 | +1.2% | +1.4% | 2.5% | +1% | +0.2% | 1.8% | -4% | mixed |
| SHREECEM | 24100.0 | -2.8% | -1.1 | 0.6x | 0.16 | -4.2% | -3.2% | 2.5% | +0% | +0.3% | - | -14% | mixed 20d-down |
| BAJFINANCE | 1060.5 | -2.8% | -1.1 | 1.1x | 0.20 | -1.8% | -0.9% | 2.7% | +2% | +0.4% | - | -10% | mixed |
| SUPREMEIND | 3146.3 | -2.5% | -1.0 | 1.6x | 0.18 | -1.7% | -4.4% | 2.5% | +6% short build-up | +0.2% | - | -23% | down |
| TRENT | 3354.3 | -2.6% | -1.0 | 0.9x | 0.35 | +2.5% | +9.8% | 2.8% | -0% | +0.2% | - | -3% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUB | 212.5 | -5.7% | -1.2 | 3.1x | 0.13 | -8.8% | -2.8% | 5.0% | +14% short build-up | +0.1% | 2.9% | -16% | mixed 20d-down |
| RBLBANK | 408.9 | +4.8% | +1.6 | 2.9x | 0.92 | +4.8% | +9.8% | 2.9% | +2% | +0.1% | 1.8% | -5% | up 20d-up |
| VMM | 88.8 | -2.2% | -0.6 | 2.8x | 0.34 | -7.6% | -5.4% | 3.5% | +2% | +0.3% | 2.1% | -36% | down 20d-down |
| LICHSGFIN | 604.0 | +1.6% | +0.5 | 2.6x | 0.46 | +1.6% | +14.2% | 3.4% | +9% long build-up | +0.1% | 1.8% | -3% | up |
| IDFCFIRSTB | 86.5 | +1.2% | +0.4 | 2.5x | 0.52 | -0.3% | +11.2% | 3.0% | +7% long build-up | +0.3% | 1.9% | -3% | up |
| PNBHOUSING | 1162.8 | +2.8% | +0.8 | 2.5x | 0.59 | +0.1% | +5.7% | 3.2% | +1% | +0.1% | - | -5% | up |
| UNIONBANK | 209.0 | +0.7% | +0.2 | 2.5x | 0.57 | -1.0% | +11.2% | 3.2% | +8% long build-up | +0.2% | 2.0% | -5% | up |
| CROMPTON | 192.0 | -0.8% | -0.2 | 2.3x | 0.52 | -9.0% | -7.0% | 3.6% | +1% | +0.3% | 2.3% | -38% | mixed 20d-down |
| BANKINDIA | 168.6 | +4.7% | +1.3 | 2.2x | 0.85 | +3.8% | +21.3% | 3.4% | +5% long build-up | +0.2% | 2.3% | -5% | up |
| DIXON | 12785.0 | -3.1% | -0.9 | 2.2x | 0.37 | -2.7% | +1.3% | 3.6% | +12% short build-up | +0.2% | 2.2% | -15% | mixed |
| KAYNES | 2747.0 | -6.6% | -1.3 | 2.1x | 0.05 | +0.8% | -16.6% | 5.6% | +20% short build-up | +0.1% | 2.7% | -51% | down |
| TATAELXSI | 3810.0 | +1.8% | +0.6 | 2.1x | 0.36 | -1.7% | -2.8% | 3.2% | +1% | +0.2% | - | -36% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RBLBANK | 408.9 | +4.8% | +1.6 | 2.9x | 0.92 | +4.8% | +9.8% | 2.9% | +2% | +0.1% | 1.8% | -5% | up 20d-up |
| HINDUNILVR | 2207.0 | +1.8% | +0.7 | 1.6x | 0.73 | +4.2% | +11.3% | 2.4% | +6% long build-up | +0.3% | 1.2% | -11% | up 20d-up |
| PETRONET | 345.0 | +3.4% | +1.7 | 1.3x | 1.00 | +7.0% | +8.8% | 1.9% | +1% | +0.2% | 1.5% | +0% | up 20d-up |
| KOTAKBANK | 530.0 | +2.4% | +1.0 | 1.2x | 0.69 | +6.0% | +13.5% | 2.4% | +2% | +0.2% | 1.3% | -1% | up 20d-up |
| AUROPHARMA | 1901.6 | +1.2% | +0.6 | 0.9x | 0.97 | +6.1% | +6.5% | 2.2% | +1% | +0.2% | 1.5% | -0% | up 20d-up |
| GLENMARK | 3015.6 | +2.9% | +1.1 | 0.8x | 0.82 | +6.4% | +21.5% | 2.5% | +4% long build-up | +0.1% | 1.0% | -1% | up 20d-up |
| MCX | 4112.3 | +1.0% | +0.3 | 0.8x | 0.90 | +5.4% | +22.2% | 3.5% | +4% long build-up | +0.2% | 2.2% | -0% | up 20d-up NR7 |
| DIVISLAB | 12841.0 | +1.3% | +0.5 | 0.8x | 0.69 | +11.1% | +26.6% | 2.5% | +3% long build-up | +0.2% | 1.9% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUB | 212.5 | -5.7% | -1.2 | 3.1x | 0.13 | -8.8% | -2.8% | 5.0% | +14% short build-up | +0.1% | 2.9% | -16% | mixed 20d-down |
| VMM | 88.8 | -2.2% | -0.6 | 2.8x | 0.34 | -7.6% | -5.4% | 3.5% | +2% | +0.3% | 2.1% | -36% | down 20d-down |
| CROMPTON | 192.0 | -0.8% | -0.2 | 2.3x | 0.52 | -9.0% | -7.0% | 3.6% | +1% | +0.3% | 2.3% | -38% | mixed 20d-down |
| KARURVYSYA | 327.5 | -1.4% | -0.3 | 2.0x | 0.20 | -11.8% | -9.2% | 4.3% | +12% short build-up | +0.1% | 2.7% | -18% | mixed 20d-down |
| LTF | 263.3 | -1.4% | -0.5 | 1.6x | 0.55 | -4.7% | -5.5% | 3.0% | +7% short build-up | +0.3% | - | -22% | mixed 20d-down |
| SHRIRAMFIN | 904.0 | -1.4% | -0.5 | 1.5x | 0.56 | -2.1% | -6.2% | 3.0% | +6% short build-up | +0.4% | - | -22% | mixed 20d-down |
| ULTRACEMCO | 11869.0 | -2.9% | -1.3 | 1.4x | 0.00 | -5.6% | -3.1% | 2.4% | +3% | +0.3% | 1.4% | -9% | mixed 20d-down |
| UJJIVANSFB | 54.3 | -0.6% | -0.1 | 1.3x | 0.67 | -5.3% | -7.0% | 3.9% | -0% | +0.2% | - | -27% | down 20d-down |
| HYUNDAI | 1930.0 | -1.7% | -0.5 | 1.2x | 0.33 | -3.8% | -9.0% | 3.5% | +2% | +0.3% | - | -20% | mixed 20d-down |
| JIOFIN | 216.5 | -0.7% | -0.3 | 0.8x | 0.45 | -2.7% | -5.7% | 2.2% | +2% | +0.3% | - | -30% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAHABANK | 100.0 | +2.4% | +0.7 | 1.1x | 1.00 | +4.5% | +17.5% | 3.3% | +11% long build-up | +0.3% | 2.4% | -1% | up |
| KFINTECH | 982.0 | +2.7% | +0.8 | 0.6x | 0.86 | -0.7% | +6.0% | 3.2% | +9% long build-up | +0.2% | - | -12% | up |
| LICHSGFIN | 604.0 | +1.6% | +0.5 | 2.6x | 0.46 | +1.6% | +14.2% | 3.4% | +9% long build-up | +0.1% | 1.8% | -3% | up |
| UNIONBANK | 209.0 | +0.7% | +0.2 | 2.5x | 0.57 | -1.0% | +11.2% | 3.2% | +8% long build-up | +0.2% | 2.0% | -5% | up |
| OBEROIRLTY | 1934.0 | +1.4% | +0.5 | 1.4x | 1.00 | +2.4% | +11.1% | 3.0% | +8% long build-up | +0.3% | - | -3% | up |
| IDFCFIRSTB | 86.5 | +1.2% | +0.4 | 2.5x | 0.52 | -0.3% | +11.2% | 3.0% | +7% long build-up | +0.3% | 1.9% | -3% | up |
| HEROMOTOCO | 5413.0 | +1.0% | +0.3 | 1.3x | 1.00 | -5.0% | -1.8% | 2.9% | +6% long build-up | +0.2% | - | -15% | mixed |
| HINDUNILVR | 2207.0 | +1.8% | +0.7 | 1.6x | 0.73 | +4.2% | +11.3% | 2.4% | +6% long build-up | +0.3% | 1.2% | -11% | up 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KAYNES | 2747.0 | -6.6% | -1.3 | 2.1x | 0.05 | +0.8% | -16.6% | 5.6% | +20% short build-up | +0.1% | 2.7% | -51% | down |
| APARINDS | 15567.0 | -0.8% | -0.2 | 1.0x | 0.58 | +9.9% | -0.3% | 3.5% | +20% short build-up | -0.1% | - | -19% | mixed |
| KEI | 3685.0 | -1.5% | -0.4 | 1.6x | 0.32 | -1.8% | -9.3% | 3.6% | +15% short build-up | +0.1% | - | -38% | down |
| CUB | 212.5 | -5.7% | -1.2 | 3.1x | 0.13 | -8.8% | -2.8% | 5.0% | +14% short build-up | +0.1% | 2.9% | -16% | mixed 20d-down |
| DIXON | 12785.0 | -3.1% | -0.9 | 2.2x | 0.37 | -2.7% | +1.3% | 3.6% | +12% short build-up | +0.2% | 2.2% | -15% | mixed |
| MPHASIS | 2368.0 | -0.5% | -0.1 | 0.9x | 0.60 | -3.0% | -5.7% | 3.3% | +12% short build-up | +0.1% | - | -20% | mixed |
| KARURVYSYA | 327.5 | -1.4% | -0.3 | 2.0x | 0.20 | -11.8% | -9.2% | 4.3% | +12% short build-up | +0.1% | 2.7% | -18% | mixed 20d-down |
| LODHA | 1244.0 | -0.1% | -0.0 | 1.1x | 0.99 | -0.6% | +5.8% | 4.1% | +8% short build-up | +0.3% | - | -8% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | 12841.0 | +1.3% | +0.5 | 0.8x | 0.69 | +11.1% | +26.6% | 2.5% | +3% long build-up | +0.2% | 1.9% | -1% | up 20d-up |
| FORCEMOT | 22945.0 | +0.1% | +0.0 | 0.8x | 0.76 | +13.7% | +24.8% | 3.3% | -1% | +0.3% | - | -13% | up |
| POLICYBZR | 1206.9 | +0.2% | +0.0 | 0.5x | 0.87 | +1.7% | +24.2% | 4.5% | +1% | +0.3% | - | -39% | up |
| MCX | 4112.3 | +1.0% | +0.3 | 0.8x | 0.90 | +5.4% | +22.2% | 3.5% | +4% long build-up | +0.2% | 2.2% | -0% | up 20d-up NR7 |
| GLENMARK | 3015.6 | +2.9% | +1.1 | 0.8x | 0.82 | +6.4% | +21.5% | 2.5% | +4% long build-up | +0.1% | 1.0% | -1% | up 20d-up |
| BANKINDIA | 168.6 | +4.7% | +1.3 | 2.2x | 0.85 | +3.8% | +21.3% | 3.4% | +5% long build-up | +0.2% | 2.3% | -5% | up |
| KALYANKJIL | 677.5 | -1.8% | -0.4 | 0.3x | 0.34 | +2.7% | +21.0% | 4.7% | -1% | +0.1% | 2.6% | -7% | up |
| NAVINFLUOR | 10699.0 | -0.8% | -0.3 | 0.6x | 0.19 | +2.3% | +21.0% | 3.0% | -1% | -0.0% | - | -2% | up NR7 |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1587.7 | +0.8% | +0.1 | 0.5x | 0.61 | +5.2% | -27.6% | 7.3% | -0% | +0.3% | - | -31% | down |
| INOXWIND | 51.9 | -1.1% | -0.3 | 0.6x | 0.27 | -2.7% | -21.0% | 4.1% | +1% | +0.3% | 3.1% | -62% | down 20d-down |
| MANAPPURAM | 266.9 | +0.7% | +0.2 | 1.4x | 0.53 | -4.2% | -18.1% | 3.8% | +6% long build-up | +0.2% | - | -30% | down |
| KAYNES | 2747.0 | -6.6% | -1.3 | 2.1x | 0.05 | +0.8% | -16.6% | 5.6% | +20% short build-up | +0.1% | 2.7% | -51% | down |
| ADANIGREEN | 1200.0 | -2.0% | -0.5 | 0.6x | 0.22 | -9.6% | -15.2% | 3.8% | +2% | +0.2% | - | -26% | mixed 20d-down |
| ASHOKLEY | 148.5 | -1.2% | -0.3 | 0.7x | 0.51 | -1.9% | -12.8% | 3.8% | +2% | +0.4% | - | -31% | mixed |
| MUTHOOTFIN | 2485.2 | -1.6% | -0.5 | 1.0x | 0.21 | -4.8% | -12.5% | 3.4% | +5% short build-up | +0.3% | - | -40% | mixed |
| PAGEIND | 31200.0 | -1.9% | -0.8 | 1.0x | 0.25 | +1.1% | -12.2% | 2.3% | +2% | +0.1% | - | -29% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PETRONET | 345.0 | +3.4% | +1.7 | 1.3x | 1.00 | +7.0% | +8.8% | 1.9% | +1% | +0.2% | 1.5% | +0% | up 20d-up |
| GAIL | 192.3 | +1.2% | +0.6 | 1.0x | 1.00 | +3.9% | +3.4% | 2.1% | +3% | +0.2% | - | -0% | up |
| AUROPHARMA | 1901.6 | +1.2% | +0.6 | 0.9x | 0.97 | +6.1% | +6.5% | 2.2% | +1% | +0.2% | 1.5% | -0% | up 20d-up |
| MCX | 4112.3 | +1.0% | +0.3 | 0.8x | 0.90 | +5.4% | +22.2% | 3.5% | +4% long build-up | +0.2% | 2.2% | -0% | up 20d-up NR7 |
| LAURUSLABS | 2592.0 | +1.5% | +0.4 | 0.7x | 1.00 | +3.5% | +10.5% | 3.5% | -0% | +0.1% | - | -0% | up |
| DIVISLAB | 12841.0 | +1.3% | +0.5 | 0.8x | 0.69 | +11.1% | +26.6% | 2.5% | +3% long build-up | +0.2% | 1.9% | -1% | up 20d-up |
| BOSCHLTD | 53995.0 | +1.1% | +0.5 | 0.6x | 0.85 | +9.8% | +2.9% | 2.1% | +0% | +0.2% | - | -1% | up |
| GLENMARK | 3015.6 | +2.9% | +1.1 | 0.8x | 0.82 | +6.4% | +21.5% | 2.5% | +4% long build-up | +0.1% | 1.0% | -1% | up 20d-up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

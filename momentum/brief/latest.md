# F&O momentum data for 2026-12-02

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-01).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25893.2, last day -0.98%, 5 days +2.14%. Regime: **chop** (10-day efficiency 0.21, against 20/50-day averages: up).
- India VIX: 15.77.
- Momentum crash risk: **normal** (Nifty -1.0% from its 20-day high, above its 50-day average; VIX 1.04 times its 60-day median).
- Expected index gap: -0.73% (GIFT Nifty 25876.0 against the Nifty futures close 26066.0; GIFT's own change -0.80%). An estimate, not the open.
- Overnight: brent +4.25%, nasdaq +1.53%, spx +0.83%, usdinr +0.22%.
- Flows (units as Upstox reports them): FII cash net +604 (2026-12-01); DII cash net -119 (2026-12-01); FII index futures 24% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank -1.0% / +2.5%, Financials -0.8% / +2.4%, IT -0.5% / +4.5%, Auto -2.0% / -1.1%, Pharma -0.4% / +4.7%, Metal -0.6% / +0.8%, FMCG -0.0% / +2.7%, Energy -0.2% / +2.2%, Realty -1.7% / +2.8%.

## What past gaps did next (all F&O stocks, about one year, 20609 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5047 | 50% | 64% | +0.02% |
| down 1-2% | 2623 | 52% | 41% | +0.17% |
| down 2-4% | 921 | 43% | 29% | -0.30% |
| down 4+% | 193 | 35% | 13% | -0.64% |
| up 0.5-1% | 7129 | 46% | 70% | -0.03% |
| up 1-2% | 3351 | 50% | 46% | +0.06% |
| up 2-4% | 1023 | 53% | 24% | +0.24% |
| up 4+% | 322 | 39% | 9% | -0.51% |

Futures open interest source: end-of-day snapshot of 2026-12-01.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 1955.0 | 2009.5 | 1861.0 | 2306.6 | 2.2 | -3% | -1.2% | 1.00 | 2026-12-29 |
| NAVINFLUOR | UP | 98 | tight base | no | 10609.0 | 10683.7 | 9756.0 | 12539.0 | 2.7 | -0% | +4.5% | 1.12 | 2026-12-29 |
| KALYANKJIL | UP | 97 | tight base | no | 704.0 | 718.6 | 617.0 | 921.9 | 2.7 | -3% | +7.8% | 0.73 | 2026-12-29 |
| ACUTAAS | UP | 96 | tight base | yes | 4115.0 | 4180.0 | 3720.2 | 5099.7 | 3.2 | -1% | +6.2% | 1.65 | 2026-12-29 |
| AUROPHARMA | UP | 95 | tight base | no | 1852.1 | 1862.2 | 1778.0 | 2030.6 | 2.0 | -0% | +3.1% | 0.87 | 2026-12-29 |
| KOTAKBANK | UP | 94 | tight base | yes | 519.7 | 526.4 | 492.0 | 595.1 | 2.9 | -1% | +3.4% | 0.93 | 2026-12-29 |
| INDHOTEL | UP | 94 | tight base | yes | 918.0 | 928.0 | 874.0 | 1036.2 | 2.4 | -1% | +1.3% | 1.00 | 2026-12-29 |
| PAYTM | UP | 93 | tight base | yes | 1816.0 | 1929.7 | 1664.3 | 2460.6 | 3.4 | -7% | +4.9% | 0.74 | 2026-12-29 |
| FEDERALBNK | UP | 93 | tight base | no | 363.0 | 379.1 | 353.6 | 430.1 | 2.4 | -4% | +0.9% | 0.76 | 2026-12-29 |
| MAHABANK | UP | 92 | tight base | no | 99.7 | 101.7 | 92.0 | 121.2 | 3.1 | -2% | +2.2% | 1.03 | 2026-12-29 |
| PNB | UP | 92 | tight base | no | 150.1 | 157.0 | 143.9 | 183.2 | 2.6 | -4% | +0.3% | 0.94 | 2026-12-29 |
| ICICIBANK | UP | 91 | tight base | no | 1646.0 | 1689.2 | 1578.8 | 1910.1 | 2.7 | -2% | +3.8% | 0.49 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1670.0 | 1564.0 | 1696.0 | 1299.8 | 3.0 | -52% | +6.3% | 0.45 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 36.6 | 35.6 | 37.7 | 31.3 | 2.2 | -39% | +2.0% | 1.20 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 269.9 | 250.6 | 273.8 | 204.1 | 2.5 | -34% | +4.2% | 0.67 | 2026-12-29 |
| SWIGGY | DOWN | 3 | tight base | no | 192.4 | 175.4 | 194.5 | 137.3 | 2.4 | -54% | +8.7% | 0.91 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | no | 192.9 | 183.3 | 199.7 | 150.4 | 2.2 | -52% | +4.2% | 1.09 | 2026-12-29 |
| TATAPOWER | DOWN | 4 | tight base | no | 330.1 | 318.2 | 347.9 | 259.1 | 3.5 | -29% | +0.6% | 0.99 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | -1.5% | +2.8% | +8.5% | 83% |
| 2 | Services | 5 | -0.0% | -0.3% | +2.2% | 40% |
| 3 | Financial Services | 55 | -0.7% | +0.9% | +1.4% | 62% |
| 4 | Fast Moving Consumer Goods | 14 | -0.2% | +2.4% | +0.5% | 71% |
| 5 | Consumer Durables | 10 | +1.4% | -1.3% | -0.8% | 30% |
| 6 | Consumer Services | 9 | +0.1% | +2.8% | -1.9% | 100% |
| 7 | Healthcare | 17 | +0.0% | +4.0% | -2.7% | 76% |
| 8 | Construction Materials | 4 | -2.1% | +0.4% | -2.8% | 50% |
| 9 | Chemicals | 7 | +0.8% | +2.9% | -2.9% | 86% |
| 10 | Oil Gas & Consumable Fuels | 9 | -0.5% | +1.3% | -5.1% | 67% |
| 11 | Automobile and Auto Components | 16 | -1.6% | -0.5% | -5.3% | 50% |
| 12 | Construction | 3 | -0.3% | +0.8% | -6.8% | 67% |
| 13 | Capital Goods | 27 | +0.3% | +4.5% | -7.6% | 81% |
| 14 | Information Technology | 13 | -0.3% | +1.2% | -9.1% | 77% |
| 15 | Telecommunication | 3 | +1.6% | -0.7% | -9.6% | 33% |
| 16 | Power | 8 | +0.2% | +0.6% | -9.8% | 62% |
| 17 | Metals & Mining | 10 | -0.9% | +1.2% | -10.6% | 80% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| ADANIGREEN | Power (16) | ADANIENSOL 0.73, ADANIPOWER 0.60, ADANIENT 0.56, ADANIPORTS 0.54, BPCL 0.54 | ADANIENSOL +0.9%, ADANIPOWER -0.3%, ADANIENT -0.8%, ADANIPORTS +0.7%, BPCL -2.9% |
| GLENMARK | Healthcare (7) | - | - |
| SWIGGY | Consumer Services (6) | IDEA 0.49, KALYANKJIL 0.47, JIOFIN 0.47, JSWENERGY 0.46 | IDEA +1.6%, KALYANKJIL +6.5%, JIOFIN -0.5%, JSWENERGY +5.7% |
| FEDERALBNK | Financial Services (3) | BANKBARODA 0.51, PNB 0.51, SBIN 0.47, CANBK 0.46 | BANKBARODA -1.9%, PNB +0.4%, SBIN -2.5%, CANBK -1.5% |
| KALYANKJIL | Consumer Durables (5) | SWIGGY 0.47 | SWIGGY +7.8% |
| HAL | Capital Goods (13) | BDL 0.65, ABB 0.60, SOLARINDS 0.58, DATAPATTNS 0.55, BEL 0.54 | BDL +1.5%, ABB +0.4%, SOLARINDS +0.8%, DATAPATTNS +2.9%, BEL +2.2% |
| JSWENERGY | Power (16) | ADANIENSOL 0.75, ADANIPOWER 0.59, ADANIENT 0.58, BHEL 0.57, TATAPOWER 0.56 | ADANIENSOL +0.9%, ADANIPOWER -0.3%, ADANIENT -0.8%, BHEL +2.7%, TATAPOWER +2.2% |
| TVSMOTOR | Automobile and Auto Components (11) | MOTHERSON 0.57, BAJAJ-AUTO 0.52, MARUTI 0.51, M&M 0.49, EICHERMOT 0.49 | MOTHERSON -3.9%, BAJAJ-AUTO -3.0%, MARUTI -2.0%, M&M -2.2%, EICHERMOT +0.0% |
| MARICO | Fast Moving Consumer Goods (4) | BRITANNIA 0.57, HINDUNILVR 0.48 | BRITANNIA +0.3%, HINDUNILVR +1.4% |
| INDIANB | Financial Services (3) | CANBK 0.66, PNB 0.61, BANKINDIA 0.58, UNIONBANK 0.53, SBIN 0.52 | CANBK -1.5%, PNB +0.4%, BANKINDIA +0.9%, UNIONBANK +0.9%, SBIN -2.5% |
| APARINDS | Capital Goods (13) | ASTRAL 0.57, BEL 0.55, ENRIN 0.54, CGPOWER 0.54, BHEL 0.51 | ASTRAL -1.6%, BEL +2.2%, ENRIN -1.2%, CGPOWER +0.3%, BHEL +2.7% |
| POWERGRID | Power (16) | GODFRYPHLP 0.46 | GODFRYPHLP -3.0% |
| PAGEIND | Textiles (-) | BDL 0.46 | BDL +1.5% |
| SONACOMS | Automobile and Auto Components (11) | NAVINFLUOR 0.50, NHPC 0.48, MOTHERSON 0.48, DIVISLAB 0.47, GVT&D 0.45 | NAVINFLUOR +2.1%, NHPC +0.7%, MOTHERSON -3.9%, DIVISLAB -0.2%, GVT&D +0.5% |
| LUPIN | Healthcare (7) | MANKIND 0.47 | MANKIND +0.7% |
| BOSCHLTD | Automobile and Auto Components (11) | MOTHERSON 0.60, HAL 0.51, TIINDIA 0.50, SYRMA 0.47 | MOTHERSON -3.9%, HAL +2.6%, TIINDIA -2.3%, SYRMA +0.3% |
| LODHA | Realty (1) | OBEROIRLTY 0.69, DLF 0.67, GODREJPROP 0.64, PRESTIGE 0.60, KFINTECH 0.59 | OBEROIRLTY -1.5%, DLF -0.6%, GODREJPROP +0.1%, PRESTIGE -4.1%, KFINTECH -0.7% |
| ATHERENERG | Automobile and Auto Components (11) | POLYCAB 0.50, ACUTAAS 0.46, ENRIN 0.46 | POLYCAB -0.2%, ACUTAAS +0.7%, ENRIN -1.2% |
| NAVINFLUOR | Chemicals (9) | FORCEMOT 0.51, SONACOMS 0.50, LODHA 0.48, CDSL 0.46, KFINTECH 0.46 | FORCEMOT +2.2%, SONACOMS +2.6%, LODHA -1.6%, CDSL -1.0%, KFINTECH -0.7% |
| ACUTAAS | Healthcare (7) | ATHERENERG 0.46, CONCOR 0.46 | ATHERENERG -2.4%, CONCOR +0.6% |
| AUROPHARMA | Healthcare (7) | DIVISLAB 0.50, LAURUSLABS 0.49 | DIVISLAB -0.2%, LAURUSLABS -2.1% |
| KOTAKBANK | Financial Services (3) | - | - |
| INDHOTEL | Consumer Services (6) | - | - |
| PAYTM | Financial Services (3) | - | - |
| MAHABANK | Financial Services (3) | BANKINDIA 0.60, CANBK 0.50, UNIONBANK 0.49, KARURVYSYA 0.48, RBLBANK 0.46 | BANKINDIA +0.9%, CANBK -1.5%, UNIONBANK +0.9%, KARURVYSYA +0.7%, RBLBANK -0.0% |
| PNB | Financial Services (3) | CANBK 0.78, BANKINDIA 0.74, BANKBARODA 0.72, UNIONBANK 0.71, INDIANB 0.61 | CANBK -1.5%, BANKINDIA +0.9%, BANKBARODA -1.9%, UNIONBANK +0.9%, INDIANB -3.5% |
| ICICIBANK | Financial Services (3) | - | - |
| PIIND | Chemicals (9) | CUMMINSIND 0.70, BHARATFORG 0.60 | CUMMINSIND +0.0%, BHARATFORG -0.7% |
| SUZLON | Capital Goods (13) | INOXWIND 0.72, RVNL 0.62, IRFC 0.61, BHEL 0.58, UPL 0.57 | INOXWIND +0.4%, RVNL +1.3%, IRFC -0.8%, BHEL +2.7%, UPL -0.3% |
| TMPV | Automobile and Auto Components (11) | - | - |
| RVNL | Construction (12) | IRFC 0.77, HINDZINC 0.71, BDL 0.69, INOXWIND 0.65, SUZLON 0.62 | IRFC -0.8%, HINDZINC +0.4%, BDL +1.5%, INOXWIND +0.4%, SUZLON -0.2% |
| TATAPOWER | Power (16) | JSWENERGY 0.56, RVNL 0.55, IRFC 0.50, NBCC 0.49, ADANIPOWER 0.49 | JSWENERGY +5.7%, RVNL +1.3%, IRFC -0.8%, NBCC -0.3%, ADANIPOWER -0.3% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |
| GLENMARK | 2915.0 | +4.9% | +2.0 | 1.2x | 0.92 | +9.7% | +22.4% | 2.3% | +1% | -0.4% | 1.9% | -0% | up 20d-up |
| SWIGGY | 192.4 | +7.8% | +1.8 | 4.1x | 0.88 | +8.7% | +8.2% | 4.1% | +10% long build-up | -0.7% | 2.6% | -54% | mixed |
| FEDERALBNK | 363.0 | -3.9% | -1.4 | 2.0x | 0.14 | +0.9% | +7.6% | 2.9% | +8% short build-up | -0.4% | 1.7% | -4% | up |
| KALYANKJIL | 704.0 | +6.5% | +1.2 | 1.2x | 0.91 | +7.8% | +39.3% | 5.3% | +7% long build-up | -0.4% | 2.8% | -3% | up |
| HAL | 5410.0 | +2.6% | +1.0 | 2.4x | 0.89 | +13.2% | +11.4% | 2.6% | -0% | -0.4% | 1.7% | -0% | up 20d-up |
| JSWENERGY | 505.2 | +5.7% | +2.0 | 2.6x | 0.86 | +0.5% | -0.1% | 2.7% | -1% | -0.2% | 1.8% | -18% | mixed |
| TVSMOTOR | 4371.0 | -5.3% | -1.9 | 1.9x | 0.26 | -3.5% | +3.8% | 3.0% | +7% short build-up | -0.7% | 1.8% | -6% | mixed |
| MARICO | 942.7 | +3.0% | +1.5 | 0.7x | 1.00 | +2.5% | +18.1% | 1.9% | +0% | -0.5% | 1.2% | +0% | up 20d-up |
| INDIANB | 927.2 | -3.5% | -1.5 | 1.6x | 0.00 | -0.6% | +7.2% | 2.5% | +7% short build-up | -0.7% | 1.7% | -7% | up |
| APARINDS | 14570.0 | +4.1% | +1.1 | 1.2x | 0.94 | +2.7% | -7.3% | 3.5% | +68% long build-up | +0.1% | 3.3% | -24% | mixed |
| POWERGRID | 271.6 | -2.9% | -1.1 | 2.3x | 0.14 | +2.5% | +1.4% | 2.7% | +8% short build-up | -0.6% | 1.4% | -16% | up |
| PAGEIND | 31970.0 | +4.0% | +1.1 | 0.8x | 1.00 | +6.2% | -9.9% | 3.5% | +0% | -0.4% | 1.6% | -27% | down |
| SONACOMS | 942.5 | +2.6% | +0.9 | 1.4x | 0.90 | +6.4% | +4.0% | 2.6% | +4% long build-up | -0.3% | 1.9% | -0% | up 20d-up |
| LUPIN | 2152.3 | +2.0% | +0.9 | 1.8x | 0.73 | +8.9% | +7.8% | 2.1% | +5% long build-up | -0.4% | 1.4% | -15% | up 20d-up |
| BOSCHLTD | 53800.0 | +1.3% | +0.6 | 1.7x | 0.88 | +10.2% | +11.8% | 2.2% | +3% | -0.6% | 1.8% | -0% | up 20d-up |
| LODHA | 1270.9 | -1.6% | -0.4 | 1.3x | 0.00 | +4.3% | +26.7% | 3.8% | +8% short build-up | -0.9% | 2.4% | -6% | up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLENMARK | 2915.0 | +4.9% | +2.0 | 1.2x | 0.92 | +9.7% | +22.4% | 2.3% | +1% | -0.4% | 1.9% | -0% | up 20d-up |
| JSWENERGY | 505.2 | +5.7% | +2.0 | 2.6x | 0.86 | +0.5% | -0.1% | 2.7% | -1% | -0.2% | 1.8% | -18% | mixed |
| SWIGGY | 192.4 | +7.8% | +1.8 | 4.1x | 0.88 | +8.7% | +8.2% | 4.1% | +10% long build-up | -0.7% | 2.6% | -54% | mixed |
| MARICO | 942.7 | +3.0% | +1.5 | 0.7x | 1.00 | +2.5% | +18.1% | 1.9% | +0% | -0.5% | 1.2% | +0% | up 20d-up |
| KALYANKJIL | 704.0 | +6.5% | +1.2 | 1.2x | 0.91 | +7.8% | +39.3% | 5.3% | +7% long build-up | -0.4% | 2.8% | -3% | up |
| APARINDS | 14570.0 | +4.1% | +1.1 | 1.2x | 0.94 | +2.7% | -7.3% | 3.5% | +68% long build-up | +0.1% | 3.3% | -24% | mixed |
| PAGEIND | 31970.0 | +4.0% | +1.1 | 0.8x | 1.00 | +6.2% | -9.9% | 3.5% | +0% | -0.4% | 1.6% | -27% | down |
| DABUR | 417.5 | +2.9% | +1.1 | 0.8x | 0.88 | +4.6% | +11.7% | 2.6% | +3% long build-up | -0.4% | - | -22% | up |
| BEL | 419.6 | +2.2% | +1.1 | 1.2x | 0.75 | +6.0% | +11.4% | 2.0% | +0% | -0.5% | - | -11% | up |
| INDHOTEL | 918.0 | +2.6% | +1.0 | 1.0x | 0.88 | +1.3% | +11.6% | 2.5% | +1% | -0.6% | 1.6% | -1% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TVSMOTOR | 4371.0 | -5.3% | -1.9 | 1.9x | 0.26 | -3.5% | +3.8% | 3.0% | +7% short build-up | -0.7% | 1.8% | -6% | mixed |
| HEROMOTOCO | 5450.0 | -4.9% | -1.8 | 1.4x | 0.00 | -1.5% | +5.0% | 2.9% | +7% short build-up | -0.7% | - | -15% | mixed |
| RADICO | 4598.0 | -4.4% | -1.6 | 1.6x | 0.21 | -0.8% | +12.2% | 2.8% | +4% short build-up | -0.7% | - | -4% | up |
| INDIANB | 927.2 | -3.5% | -1.5 | 1.6x | 0.00 | -0.6% | +7.2% | 2.5% | +7% short build-up | -0.7% | 1.7% | -7% | up |
| FEDERALBNK | 363.0 | -3.9% | -1.4 | 2.0x | 0.14 | +0.9% | +7.6% | 2.9% | +8% short build-up | -0.4% | 1.7% | -4% | up |
| SHREECEM | 25460.0 | -2.8% | -1.3 | 0.4x | 0.00 | +1.2% | +7.9% | 2.1% | +2% | -0.8% | - | -9% | up |
| SUNPHARMA | 1913.4 | -2.9% | -1.3 | 1.0x | 0.20 | +2.9% | +8.1% | 2.2% | +2% | -0.5% | - | -7% | up |
| AUBANK | 981.5 | -4.0% | -1.3 | 1.0x | 0.27 | -0.2% | +10.3% | 3.1% | +5% short build-up | -0.8% | - | -14% | mixed |
| BPCL | 302.6 | -2.9% | -1.2 | 0.9x | 0.00 | -0.9% | +3.3% | 2.4% | +2% | -0.8% | - | -23% | mixed |
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 192.4 | +7.8% | +1.8 | 4.1x | 0.88 | +8.7% | +8.2% | 4.1% | +10% long build-up | -0.7% | 2.6% | -54% | mixed |
| PHOENIXLTD | 2247.3 | -3.6% | -0.9 | 3.2x | 0.01 | -1.3% | +11.4% | 4.4% | +6% short build-up | -0.9% | - | -12% | up |
| ADANIENSOL | 1340.5 | +0.9% | +0.2 | 2.9x | 0.88 | -8.8% | -2.7% | 4.0% | +3% long build-up | -0.5% | - | -25% | mixed |
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |
| DRREDDY | 1378.3 | +0.8% | +0.5 | 2.9x | 0.10 | -0.1% | +2.7% | 1.8% | +1% | -0.2% | - | -3% | mixed |
| JSWENERGY | 505.2 | +5.7% | +2.0 | 2.6x | 0.86 | +0.5% | -0.1% | 2.7% | -1% | -0.2% | 1.8% | -18% | mixed |
| HAL | 5410.0 | +2.6% | +1.0 | 2.4x | 0.89 | +13.2% | +11.4% | 2.6% | -0% | -0.4% | 1.7% | -0% | up 20d-up |
| TMPV | 269.9 | +3.5% | +1.0 | 2.4x | 0.55 | +4.2% | -0.9% | 3.4% | +2% | -0.8% | 2.0% | -34% | down |
| POWERGRID | 271.6 | -2.9% | -1.1 | 2.3x | 0.14 | +2.5% | +1.4% | 2.7% | +8% short build-up | -0.6% | 1.4% | -16% | up |
| FEDERALBNK | 363.0 | -3.9% | -1.4 | 2.0x | 0.14 | +0.9% | +7.6% | 2.9% | +8% short build-up | -0.4% | 1.7% | -4% | up |
| ADANIENT | 2618.0 | -0.8% | -0.3 | 1.9x | 0.23 | -2.2% | +0.1% | 2.8% | +1% | -0.7% | - | -19% | down |
| TVSMOTOR | 4371.0 | -5.3% | -1.9 | 1.9x | 0.26 | -3.5% | +3.8% | 3.0% | +7% short build-up | -0.7% | 1.8% | -6% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAL | 5410.0 | +2.6% | +1.0 | 2.4x | 0.89 | +13.2% | +11.4% | 2.6% | -0% | -0.4% | 1.7% | -0% | up 20d-up |
| LUPIN | 2152.3 | +2.0% | +0.9 | 1.8x | 0.73 | +8.9% | +7.8% | 2.1% | +5% long build-up | -0.4% | 1.4% | -15% | up 20d-up |
| BOSCHLTD | 53800.0 | +1.3% | +0.6 | 1.7x | 0.88 | +10.2% | +11.8% | 2.2% | +3% | -0.6% | 1.8% | -0% | up 20d-up |
| BDL | 1136.0 | +1.5% | +0.5 | 1.5x | 0.54 | +11.4% | +14.1% | 3.1% | +2% | -0.7% | - | -29% | mixed 20d-up |
| SONACOMS | 942.5 | +2.6% | +0.9 | 1.4x | 0.90 | +6.4% | +4.0% | 2.6% | +4% long build-up | -0.3% | 1.9% | -0% | up 20d-up |
| BHEL | 446.4 | +2.7% | +0.9 | 1.2x | 0.90 | +7.4% | +13.0% | 2.9% | -0% | -0.4% | - | -4% | up 20d-up |
| GLENMARK | 2915.0 | +4.9% | +2.0 | 1.2x | 0.92 | +9.7% | +22.4% | 2.3% | +1% | -0.4% | 1.9% | -0% | up 20d-up |
| BSE | 4080.0 | +0.7% | +0.2 | 1.2x | 0.43 | +8.6% | +16.9% | 3.1% | +1% | -0.7% | - | -8% | up 20d-up |
| POWERINDIA | 33150.0 | +3.5% | +0.9 | 1.1x | 0.74 | +9.6% | +18.1% | 3.8% | +4% long build-up | +0.2% | - | -15% | up 20d-up |
| ABB | 7340.0 | +0.4% | +0.1 | 0.7x | 0.65 | +6.9% | +11.2% | 2.5% | -1% | -0.5% | - | -7% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | 14570.0 | +4.1% | +1.1 | 1.2x | 0.94 | +2.7% | -7.3% | 3.5% | +68% long build-up | +0.1% | 3.3% | -24% | mixed |
| ACUTAAS | 4115.0 | +0.7% | +0.2 | 0.6x | 0.70 | +6.2% | +5.7% | 3.5% | +46% long build-up | -0.3% | 3.0% | -1% | up NR7 |
| DATAPATTNS | 4420.0 | +2.9% | +0.8 | 1.7x | 0.51 | +4.6% | +15.1% | 3.4% | +14% long build-up | -0.1% | - | -12% | mixed |
| SWIGGY | 192.4 | +7.8% | +1.8 | 4.1x | 0.88 | +8.7% | +8.2% | 4.1% | +10% long build-up | -0.7% | 2.6% | -54% | mixed |
| ADANIPORTS | 1867.6 | +0.7% | +0.3 | 1.7x | 0.56 | -2.7% | +0.7% | 2.3% | +8% long build-up | -0.4% | - | -6% | mixed |
| KALYANKJIL | 704.0 | +6.5% | +1.2 | 1.2x | 0.91 | +7.8% | +39.3% | 5.3% | +7% long build-up | -0.4% | 2.8% | -3% | up |
| KOTAKBANK | 519.7 | +1.6% | +0.7 | 1.2x | 0.63 | +3.4% | +13.4% | 2.3% | +5% long build-up | -0.6% | 1.3% | -1% | up |
| LUPIN | 2152.3 | +2.0% | +0.9 | 1.8x | 0.73 | +8.9% | +7.8% | 2.1% | +5% long build-up | -0.4% | 1.4% | -15% | up 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KFINTECH | 973.6 | -0.7% | -0.2 | 1.6x | 0.68 | +4.7% | +14.2% | 3.4% | +26% short build-up | -0.6% | - | -13% | up |
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |
| CUB | 230.0 | +0.0% | +0.0 | 0.8x | 0.47 | -6.3% | +9.3% | 4.1% | +10% short build-up | -0.4% | - | -9% | mixed |
| FEDERALBNK | 363.0 | -3.9% | -1.4 | 2.0x | 0.14 | +0.9% | +7.6% | 2.9% | +8% short build-up | -0.4% | 1.7% | -4% | up |
| LODHA | 1270.9 | -1.6% | -0.4 | 1.3x | 0.00 | +4.3% | +26.7% | 3.8% | +8% short build-up | -0.9% | 2.4% | -6% | up |
| VMM | 97.2 | -2.9% | -1.0 | 1.7x | 0.26 | +2.8% | +9.3% | 2.9% | +8% short build-up | -0.7% | - | -30% | mixed |
| POWERGRID | 271.6 | -2.9% | -1.1 | 2.3x | 0.14 | +2.5% | +1.4% | 2.7% | +8% short build-up | -0.6% | 1.4% | -16% | up |
| INDIANB | 927.2 | -3.5% | -1.5 | 1.6x | 0.00 | -0.6% | +7.2% | 2.5% | +7% short build-up | -0.7% | 1.7% | -7% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KALYANKJIL | 704.0 | +6.5% | +1.2 | 1.2x | 0.91 | +7.8% | +39.3% | 5.3% | +7% long build-up | -0.4% | 2.8% | -3% | up |
| ANGELONE | 385.1 | -0.1% | -0.0 | 0.7x | 0.24 | +14.3% | +32.8% | 4.4% | +2% | -0.8% | - | -3% | up |
| POLICYBZR | 1190.0 | +3.5% | +0.7 | 0.4x | 1.00 | +9.3% | +27.8% | 5.0% | +0% | -1.0% | - | -39% | mixed NR7 |
| MOTILALOFS | 1224.9 | +0.5% | +0.1 | 0.5x | 0.34 | -0.8% | +27.0% | 3.8% | +2% | -0.8% | - | -4% | up |
| LODHA | 1270.9 | -1.6% | -0.4 | 1.3x | 0.00 | +4.3% | +26.7% | 3.8% | +8% short build-up | -0.9% | 2.4% | -6% | up |
| MAHABANK | 99.7 | +0.8% | +0.3 | 1.4x | 0.53 | +2.2% | +26.2% | 3.2% | +4% long build-up | -0.7% | 2.4% | -2% | up |
| NAVINFLUOR | 10609.0 | +2.1% | +0.6 | 0.5x | 0.88 | +4.5% | +26.2% | 3.3% | -2% | +0.0% | 2.3% | -0% | up |
| HDFCBANK | 868.0 | -0.7% | -0.3 | 0.8x | 0.50 | +6.1% | +24.0% | 2.4% | -0% | -0.9% | - | -15% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1587.4 | -1.0% | -0.1 | 1.0x | 0.64 | -5.0% | -26.6% | 7.0% | -0% | -0.8% | - | -31% | down |
| PIIND | 1670.0 | +2.5% | +0.9 | 1.2x | 0.62 | +6.3% | -22.9% | 2.7% | +2% | +0.2% | 2.0% | -52% | down |
| KAYNES | 2721.0 | -0.6% | -0.1 | 0.4x | 0.02 | -3.1% | -15.2% | 5.1% | -0% | -0.3% | - | -54% | down |
| MANAPPURAM | 265.1 | +0.0% | +0.0 | 0.4x | 0.28 | -2.2% | -11.2% | 4.3% | -0% | -0.6% | - | -31% | down NR7 |
| PAGEIND | 31970.0 | +4.0% | +1.1 | 0.8x | 1.00 | +6.2% | -9.9% | 3.5% | +0% | -0.4% | 1.6% | -27% | down |
| INOXWIND | 54.0 | +0.4% | +0.1 | 0.7x | 0.67 | +0.5% | -9.7% | 4.5% | -1% | -0.8% | - | -61% | down |
| ADANIGREEN | 1215.0 | -4.7% | -1.2 | 2.9x | 0.21 | -12.7% | -9.1% | 4.1% | +13% short build-up | -0.7% | 2.5% | -26% | mixed 20d-down |
| TATASTEEL | 163.0 | -1.6% | -0.5 | 0.9x | 0.00 | +0.0% | -8.1% | 3.2% | +1% | -0.7% | - | -27% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MARICO | 942.7 | +3.0% | +1.5 | 0.7x | 1.00 | +2.5% | +18.1% | 1.9% | +0% | -0.5% | 1.2% | +0% | up 20d-up |
| MANKIND | 2748.9 | +0.7% | +0.4 | 0.7x | 0.98 | +5.1% | +10.8% | 1.9% | +2% | -0.2% | - | -0% | up 20d-up |
| DIVISLAB | 12134.0 | -0.2% | -0.1 | 0.7x | 0.91 | +8.3% | +22.0% | 2.7% | +1% | -0.5% | - | -0% | up |
| BOSCHLTD | 53800.0 | +1.3% | +0.6 | 1.7x | 0.88 | +10.2% | +11.8% | 2.2% | +3% | -0.6% | 1.8% | -0% | up 20d-up |
| SONACOMS | 942.5 | +2.6% | +0.9 | 1.4x | 0.90 | +6.4% | +4.0% | 2.6% | +4% long build-up | -0.3% | 1.9% | -0% | up 20d-up |
| GLENMARK | 2915.0 | +4.9% | +2.0 | 1.2x | 0.92 | +9.7% | +22.4% | 2.3% | +1% | -0.4% | 1.9% | -0% | up 20d-up |
| HAL | 5410.0 | +2.6% | +1.0 | 2.4x | 0.89 | +13.2% | +11.4% | 2.6% | -0% | -0.4% | 1.7% | -0% | up 20d-up |
| NAVINFLUOR | 10609.0 | +2.1% | +0.6 | 0.5x | 0.88 | +4.5% | +26.2% | 3.3% | -2% | +0.0% | 2.3% | -0% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

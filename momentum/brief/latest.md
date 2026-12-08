# F&O momentum data for 2026-12-08

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-07).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25921.2, last day +0.87%, 5 days -0.88%. Regime: **chop** (10-day efficiency 0.05, against 20/50-day averages: up).
- India VIX: 14.96.
- Momentum crash risk: **normal** (Nifty -0.9% from its 20-day high, above its 50-day average; VIX 0.98 times its 60-day median).
- Expected index gap: -0.08% (GIFT Nifty 25975.5 against the Nifty futures close 25995.0; GIFT's own change +0.29%). An estimate, not the open.
- Overnight: brent -2.11%, nasdaq -1.91%, spx -1.35%, usdinr -0.26%.
- Flows (units as Upstox reports them): FII cash net +684 (2026-12-07); DII cash net +3345 (2026-12-07); FII index futures 24% long; FII stock futures 58% long.
- Sector indices, last session and 5 sessions: Bank +0.2% / -0.8%, Financials +0.2% / -0.8%, IT +4.6% / +3.0%, Auto +0.6% / -2.2%, Pharma +1.7% / +2.1%, Metal +1.5% / -0.1%, FMCG +0.8% / -0.0%, Energy +0.3% / -1.0%, Realty -2.1% / -5.1%.

## What past gaps did next (all F&O stocks, about one year, 20672 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5070 | 50% | 64% | +0.03% |
| down 1-2% | 2635 | 53% | 41% | +0.18% |
| down 2-4% | 923 | 43% | 28% | -0.30% |
| down 4+% | 192 | 35% | 14% | -0.63% |
| up 0.5-1% | 7151 | 46% | 69% | -0.02% |
| up 1-2% | 3354 | 51% | 46% | +0.06% |
| up 2-4% | 1024 | 53% | 24% | +0.24% |
| up 4+% | 323 | 39% | 9% | -0.52% |

Futures open interest source: end-of-day snapshot of 2026-12-07.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 1936.7 | 2009.1 | 1861.0 | 2305.2 | 2.4 | -4% | -3.3% | 1.09 | 2026-12-29 |
| KOTAKBANK | UP | 95 | tight base | yes | 522.4 | 538.3 | 499.8 | 615.4 | 3.0 | -3% | +2.1% | 0.90 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | yes | 363.0 | 369.7 | 349.3 | 410.6 | 2.3 | -2% | +0.3% | 1.05 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 689.0 | 725.5 | 624.0 | 928.6 | 3.2 | -6% | +4.3% | 0.73 | 2026-12-29 |
| INDHOTEL | UP | 93 | tight base | yes | 906.9 | 927.9 | 877.9 | 1028.0 | 2.3 | -2% | +1.4% | 1.03 | 2026-12-29 |
| MAHABANK | UP | 93 | tight base | no | 98.9 | 101.8 | 93.8 | 117.7 | 2.3 | -2% | +0.0% | 1.15 | 2026-12-29 |
| PAYTM | UP | 92 | tight base | no | 1735.0 | 1856.5 | 1695.5 | 2178.5 | 2.3 | -11% | -5.6% | 0.74 | 2026-12-29 |
| PNB | UP | 92 | tight base | no | 151.8 | 156.8 | 144.7 | 180.9 | 2.5 | -3% | +1.5% | 0.94 | 2026-12-29 |
| ICICIBANK | UP | 91 | tight base | no | 1652.2 | 1689.2 | 1584.9 | 1897.8 | 2.6 | -2% | -1.9% | 0.56 | 2026-12-29 |
| RADICO | UP | 91 | tight base | no | 4652.0 | 4820.0 | 4532.0 | 5396.1 | 2.5 | -3% | -3.3% | 1.08 | 2026-12-29 |
| ETERNAL | UP | 90 | tight base | yes | 379.0 | 383.0 | 360.4 | 428.4 | 2.2 | -1% | -0.7% | 0.99 | 2026-12-29 |
| MARICO | UP | 90 | tight base | no | 941.8 | 946.2 | 905.1 | 1028.4 | 2.4 | -0% | +2.8% | 0.78 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1623.0 | 1564.1 | 1695.0 | 1302.3 | 3.1 | -53% | -0.4% | 1.16 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 34.9 | 34.4 | 37.4 | 28.4 | 3.1 | -42% | -4.9% | 1.63 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 260.6 | 255.1 | 273.8 | 217.6 | 2.6 | -36% | -0.1% | 0.70 | 2026-12-29 |
| SWIGGY | DOWN | 3 | tight base | no | 177.0 | 173.3 | 196.0 | 128.0 | 2.9 | -58% | -0.9% | 0.96 | 2026-12-29 |
| TATAPOWER | DOWN | 4 | tight base | no | 329.0 | 318.4 | 341.7 | 271.7 | 3.2 | -29% | +1.8% | 1.04 | 2026-12-29 |
| COCHINSHIP | DOWN | 7 | tight base | yes | 1135.5 | 1068.4 | 1158.0 | 889.1 | 3.3 | -38% | -0.4% | 0.94 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Chemicals | 7 | +0.4% | -0.4% | +3.0% | 29% |
| 2 | Healthcare | 17 | +0.7% | +2.8% | +2.8% | 76% |
| 3 | Automobile and Auto Components | 16 | +0.3% | -2.5% | +2.0% | 38% |
| 4 | Information Technology | 13 | +4.7% | +3.0% | +1.4% | 92% |
| 5 | Consumer Durables | 10 | +1.1% | +0.2% | +1.4% | 60% |
| 6 | Financial Services | 55 | +0.5% | -1.8% | +0.2% | 25% |
| 7 | Fast Moving Consumer Goods | 14 | +0.9% | -0.4% | +0.2% | 50% |
| 8 | Realty | 6 | -2.1% | -6.4% | -0.3% | 0% |
| 9 | Capital Goods | 27 | -0.1% | -1.3% | -0.4% | 33% |
| 10 | Consumer Services | 9 | -0.2% | -0.7% | -1.0% | 44% |
| 11 | Services | 5 | +0.3% | -1.1% | -3.7% | 20% |
| 12 | Oil Gas & Consumable Fuels | 9 | +0.5% | -0.1% | -5.0% | 44% |
| 13 | Telecommunication | 3 | +0.8% | +1.0% | -6.0% | 67% |
| 14 | Construction | 3 | +0.1% | -2.3% | -7.3% | 0% |
| 15 | Construction Materials | 4 | +0.7% | -6.2% | -8.1% | 0% |
| 16 | Metals & Mining | 10 | +1.8% | -0.6% | -8.3% | 40% |
| 17 | Power | 8 | +0.6% | -1.2% | -8.8% | 38% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| TATAELXSI | Information Technology (4) | KPITTECH 0.74, LTM 0.53, INFY 0.53, TCS 0.52, TECHM 0.50 | KPITTECH +7.1%, LTM +4.9%, INFY +4.3%, TCS +4.7%, TECHM +5.4% |
| DRREDDY | Healthcare (2) | - | - |
| TECHM | Information Technology (4) | TCS 0.76, INFY 0.71, WIPRO 0.69, HCLTECH 0.65, LTM 0.60 | TCS +4.7%, INFY +4.3%, WIPRO +2.8%, HCLTECH +5.1%, LTM +4.9% |
| LAURUSLABS | Healthcare (2) | DIVISLAB 0.50, PREMIERENE 0.47 | DIVISLAB +0.3%, PREMIERENE +0.6% |
| BOSCHLTD | Automobile and Auto Components (3) | MOTHERSON 0.57, TIINDIA 0.49, HAL 0.48, LICI 0.45 | MOTHERSON +2.2%, TIINDIA -0.2%, HAL -0.1%, LICI +1.0% |
| HCLTECH | Information Technology (4) | TCS 0.78, INFY 0.70, WIPRO 0.67, TECHM 0.65, LTM 0.63 | TCS +4.7%, INFY +4.3%, WIPRO +2.8%, TECHM +5.4%, LTM +4.9% |
| LTM | Information Technology (4) | TCS 0.67, WIPRO 0.66, HCLTECH 0.63, TECHM 0.60, PERSISTENT 0.53 | TCS +4.7%, WIPRO +2.8%, HCLTECH +5.1%, TECHM +5.4%, PERSISTENT +3.9% |
| ACUTAAS | Healthcare (2) | ATHERENERG 0.46 | ATHERENERG -0.5% |
| KPITTECH | Information Technology (4) | TATAELXSI 0.74, TCS 0.55, TECHM 0.49, NATIONALUM 0.47, LTM 0.47 | TATAELXSI +6.8%, TCS +4.7%, TECHM +5.4%, NATIONALUM +1.6%, LTM +4.9% |
| COFORGE | Information Technology (4) | PERSISTENT 0.66, MPHASIS 0.45 | PERSISTENT +3.9%, MPHASIS +4.7% |
| TCS | Information Technology (4) | HCLTECH 0.78, WIPRO 0.77, TECHM 0.76, INFY 0.73, LTM 0.67 | HCLTECH +5.1%, WIPRO +2.8%, TECHM +5.4%, INFY +4.3%, LTM +4.9% |
| BANKINDIA | Financial Services (6) | PNB 0.76, CANBK 0.72, BANKBARODA 0.67, UNIONBANK 0.60, INDIANB 0.58 | PNB +1.8%, CANBK +1.9%, BANKBARODA +1.2%, UNIONBANK +1.6%, INDIANB +1.5% |
| PRESTIGE | Realty (8) | OBEROIRLTY 0.62, LODHA 0.60, GODREJPROP 0.58, PHOENIXLTD 0.53, DLF 0.52 | OBEROIRLTY -1.2%, LODHA -3.5%, GODREJPROP -1.9%, PHOENIXLTD -2.4%, DLF -1.6% |
| RBLBANK | Financial Services (6) | VEDL 0.50 | VEDL +3.4% |
| INOXWIND | Capital Goods (9) | SUZLON 0.72, JIOFIN 0.65, RVNL 0.65, NBCC 0.59, HINDZINC 0.59 | SUZLON -1.0%, JIOFIN +0.4%, RVNL +0.1%, NBCC -0.3%, HINDZINC +2.7% |
| ATHERENERG | Automobile and Auto Components (3) | POLYCAB 0.51, ENRIN 0.48, ACUTAAS 0.46 | POLYCAB -0.5%, ENRIN -2.2%, ACUTAAS +3.8% |
| KOTAKBANK | Financial Services (6) | - | - |
| NYKAA | Consumer Services (10) | POLYCAB 0.47, PREMIERENE 0.46 | POLYCAB -0.5%, PREMIERENE +0.6% |
| KALYANKJIL | Consumer Durables (5) | SWIGGY 0.49, KEI 0.47 | SWIGGY -0.2%, KEI +0.9% |
| INDHOTEL | Consumer Services (10) | - | - |
| MAHABANK | Financial Services (6) | BANKINDIA 0.57, CANBK 0.52, PNB 0.50, UNIONBANK 0.49, CONCOR 0.47 | BANKINDIA +4.0%, CANBK +1.9%, PNB +1.8%, UNIONBANK +1.6%, CONCOR -0.7% |
| PAYTM | Financial Services (6) | - | - |
| PNB | Financial Services (6) | CANBK 0.79, BANKINDIA 0.76, UNIONBANK 0.73, BANKBARODA 0.71, INDIANB 0.64 | CANBK +1.9%, BANKINDIA +4.0%, UNIONBANK +1.6%, BANKBARODA +1.2%, INDIANB +1.5% |
| ICICIBANK | Financial Services (6) | - | - |
| RADICO | Fast Moving Consumer Goods (7) | VBL 0.55, SUPREMEIND 0.48, GODFRYPHLP 0.47 | VBL +0.6%, SUPREMEIND +0.4%, GODFRYPHLP -0.5% |
| ETERNAL | Consumer Services (10) | - | - |
| MARICO | Fast Moving Consumer Goods (7) | BRITANNIA 0.55, HINDUNILVR 0.45 | BRITANNIA +0.9%, HINDUNILVR +0.9% |
| PIIND | Chemicals (1) | CUMMINSIND 0.71, BHARATFORG 0.68, SUPREMEIND 0.49 | CUMMINSIND -0.0%, BHARATFORG +2.1%, SUPREMEIND +0.4% |
| SUZLON | Capital Goods (9) | INOXWIND 0.72, RVNL 0.64, IRFC 0.62, BHEL 0.60, UPL 0.59 | INOXWIND -1.3%, RVNL +0.1%, IRFC +0.5%, BHEL -0.8%, UPL +0.0% |
| TMPV | Automobile and Auto Components (3) | - | - |
| SWIGGY | Consumer Services (10) | KALYANKJIL 0.49, JIOFIN 0.46 | KALYANKJIL +1.7%, JIOFIN +0.4% |
| TATAPOWER | Power (17) | JSWENERGY 0.57, RVNL 0.53, SUPREMEIND 0.51, ADANIPOWER 0.49, IRFC 0.48 | JSWENERGY +0.4%, RVNL +0.1%, SUPREMEIND +0.4%, ADANIPOWER +0.4%, IRFC +0.5% |
| COCHINSHIP | Capital Goods (9) | INOXWIND 0.57, HINDZINC 0.55, BDL 0.54, MAZDOCK 0.48, MANAPPURAM 0.47 | INOXWIND -1.3%, HINDZINC +2.7%, BDL -0.1%, MAZDOCK +0.3%, MANAPPURAM +0.8% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATAELXSI | 4071.0 | +6.8% | +1.9 | 14.9x | 0.76 | +4.2% | +5.6% | 3.3% | +17% long build-up | -0.1% | 2.4% | -32% | up 20d-up |
| DRREDDY | 1437.0 | +3.9% | +1.8 | 3.2x | 0.90 | +5.1% | +4.7% | 2.1% | +2% | -0.0% | 1.5% | -0% | up 20d-up |
| TECHM | 963.0 | +5.4% | +1.6 | 2.7x | 0.98 | +1.3% | +5.2% | 3.1% | +4% long build-up | -0.1% | 1.8% | -0% | up 20d-up |
| LAURUSLABS | 2752.0 | +6.2% | +1.9 | 1.6x | 0.93 | +6.9% | +17.6% | 3.1% | +1% | -0.0% | 1.9% | -0% | up 20d-up |
| BOSCHLTD | 56300.0 | +4.3% | +1.8 | 2.5x | 0.85 | +6.0% | +11.1% | 2.2% | +2% | -0.1% | 1.8% | -1% | up 20d-up |
| HCLTECH | 1512.0 | +5.1% | +1.6 | 2.1x | 0.94 | +5.4% | +5.0% | 3.1% | +2% | -0.1% | 1.9% | -15% | up 20d-up |
| LTM | 4470.5 | +4.9% | +1.5 | 5.7x | 0.74 | +2.1% | +3.0% | 3.1% | +7% long build-up | -0.1% | 2.2% | -30% | up |
| ACUTAAS | 4337.0 | +3.8% | +1.2 | 1.9x | 0.85 | +6.2% | +14.5% | 3.0% | +38% long build-up | -0.0% | 2.9% | -0% | up 20d-up |
| KPITTECH | 547.9 | +7.1% | +2.2 | 9.4x | 0.89 | +3.4% | +1.4% | 3.1% | -3% short covering | -0.1% | 2.4% | -57% | up |
| COFORGE | 2252.0 | +6.1% | +1.5 | 1.0x | 1.00 | +7.2% | +8.5% | 4.0% | +2% | -0.0% | 2.1% | +0% | up 20d-up |
| TCS | 2664.6 | +4.7% | +1.4 | 1.9x | 1.00 | +2.5% | +6.7% | 3.1% | +2% | -0.1% | 1.8% | -20% | up 20d-up |
| BANKINDIA | 175.3 | +4.0% | +1.1 | 1.7x | 0.99 | +7.0% | +26.5% | 3.4% | +3% long build-up | -0.1% | 2.2% | -2% | up 20d-up |
| PRESTIGE | 1752.8 | -3.2% | -0.8 | 0.7x | 0.25 | -7.3% | +7.6% | 3.9% | +5% short build-up | -0.1% | 2.2% | -7% | up |
| RBLBANK | 416.8 | +1.9% | +0.6 | 1.9x | 0.50 | +5.8% | +10.0% | 3.0% | +3% | -0.0% | 1.7% | -3% | up 20d-up |
| INOXWIND | 51.2 | -1.3% | -0.4 | 0.7x | 0.23 | -4.7% | -21.0% | 3.5% | +1% | -0.1% | 3.1% | -62% | down 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KPITTECH | 547.9 | +7.1% | +2.2 | 9.4x | 0.89 | +3.4% | +1.4% | 3.1% | -3% short covering | -0.1% | 2.4% | -57% | up |
| TATAELXSI | 4071.0 | +6.8% | +1.9 | 14.9x | 0.76 | +4.2% | +5.6% | 3.3% | +17% long build-up | -0.1% | 2.4% | -32% | up 20d-up |
| LAURUSLABS | 2752.0 | +6.2% | +1.9 | 1.6x | 0.93 | +6.9% | +17.6% | 3.1% | +1% | -0.0% | 1.9% | -0% | up 20d-up |
| BOSCHLTD | 56300.0 | +4.3% | +1.8 | 2.5x | 0.85 | +6.0% | +11.1% | 2.2% | +2% | -0.1% | 1.8% | -1% | up 20d-up |
| DRREDDY | 1437.0 | +3.9% | +1.8 | 3.2x | 0.90 | +5.1% | +4.7% | 2.1% | +2% | -0.0% | 1.5% | -0% | up 20d-up |
| TECHM | 963.0 | +5.4% | +1.6 | 2.7x | 0.98 | +1.3% | +5.2% | 3.1% | +4% long build-up | -0.1% | 1.8% | -0% | up 20d-up |
| HCLTECH | 1512.0 | +5.1% | +1.6 | 2.1x | 0.94 | +5.4% | +5.0% | 3.1% | +2% | -0.1% | 1.9% | -15% | up 20d-up |
| LTM | 4470.5 | +4.9% | +1.5 | 5.7x | 0.74 | +2.1% | +3.0% | 3.1% | +7% long build-up | -0.1% | 2.2% | -30% | up |
| SAGILITY | 47.1 | +4.4% | +1.5 | 1.8x | 0.91 | +3.0% | +8.4% | 2.9% | +2% | -0.0% | - | -13% | up |
| COFORGE | 2252.0 | +6.1% | +1.5 | 1.0x | 1.00 | +7.2% | +8.5% | 4.0% | +2% | -0.0% | 2.1% | +0% | up 20d-up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PETRONET | 336.9 | -2.4% | -1.1 | 1.6x | 0.24 | +0.6% | +6.3% | 2.1% | +2% | -0.1% | - | -2% | up |
| POWERINDIA | 31250.0 | -3.1% | -1.0 | 0.5x | 0.16 | -2.5% | +12.4% | 3.4% | +4% short build-up | +0.0% | - | -19% | up |
| IDFCFIRSTB | 84.0 | -2.9% | -0.9 | 1.2x | 0.32 | -5.6% | +8.6% | 3.3% | +2% | -0.1% | - | -6% | mixed |
| DMART | 3512.0 | -1.9% | -0.8 | 0.7x | 0.11 | -2.8% | +2.5% | 2.3% | +2% | -0.1% | - | -24% | up |
| PRESTIGE | 1752.8 | -3.2% | -0.8 | 0.7x | 0.25 | -7.3% | +7.6% | 3.9% | +5% short build-up | -0.1% | 2.2% | -7% | up |
| LODHA | 1200.2 | -3.5% | -0.8 | 0.9x | 0.30 | -7.1% | +1.8% | 4.4% | +4% short build-up | -0.1% | - | -11% | mixed |
| GVT&D | 4145.0 | -2.9% | -0.8 | 0.8x | 0.06 | -6.5% | +3.2% | 3.6% | +4% short build-up | -0.0% | - | -27% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATAELXSI | 4071.0 | +6.8% | +1.9 | 14.9x | 0.76 | +4.2% | +5.6% | 3.3% | +17% long build-up | -0.1% | 2.4% | -32% | up 20d-up |
| KPITTECH | 547.9 | +7.1% | +2.2 | 9.4x | 0.89 | +3.4% | +1.4% | 3.1% | -3% short covering | -0.1% | 2.4% | -57% | up |
| LTM | 4470.5 | +4.9% | +1.5 | 5.7x | 0.74 | +2.1% | +3.0% | 3.1% | +7% long build-up | -0.1% | 2.2% | -30% | up |
| DRREDDY | 1437.0 | +3.9% | +1.8 | 3.2x | 0.90 | +5.1% | +4.7% | 2.1% | +2% | -0.0% | 1.5% | -0% | up 20d-up |
| TECHM | 963.0 | +5.4% | +1.6 | 2.7x | 0.98 | +1.3% | +5.2% | 3.1% | +4% long build-up | -0.1% | 1.8% | -0% | up 20d-up |
| BOSCHLTD | 56300.0 | +4.3% | +1.8 | 2.5x | 0.85 | +6.0% | +11.1% | 2.2% | +2% | -0.1% | 1.8% | -1% | up 20d-up |
| DIXON | 13477.0 | +5.4% | +1.4 | 2.2x | 0.98 | +3.3% | +6.8% | 3.7% | -4% short covering | -0.1% | - | -10% | up |
| HCLTECH | 1512.0 | +5.1% | +1.6 | 2.1x | 0.94 | +5.4% | +5.0% | 3.1% | +2% | -0.1% | 1.9% | -15% | up 20d-up |
| RBLBANK | 416.8 | +1.9% | +0.6 | 1.9x | 0.50 | +5.8% | +10.0% | 3.0% | +3% | -0.0% | 1.7% | -3% | up 20d-up |
| WIPRO | 200.9 | +2.8% | +1.0 | 1.9x | 0.84 | +3.8% | +1.5% | 2.7% | +2% | -0.1% | - | -26% | up |
| ACUTAAS | 4337.0 | +3.8% | +1.2 | 1.9x | 0.85 | +6.2% | +14.5% | 3.0% | +38% long build-up | -0.0% | 2.9% | -0% | up 20d-up |
| TCS | 2664.6 | +4.7% | +1.4 | 1.9x | 1.00 | +2.5% | +6.7% | 3.1% | +2% | -0.1% | 1.8% | -20% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATAELXSI | 4071.0 | +6.8% | +1.9 | 14.9x | 0.76 | +4.2% | +5.6% | 3.3% | +17% long build-up | -0.1% | 2.4% | -32% | up 20d-up |
| DRREDDY | 1437.0 | +3.9% | +1.8 | 3.2x | 0.90 | +5.1% | +4.7% | 2.1% | +2% | -0.0% | 1.5% | -0% | up 20d-up |
| TECHM | 963.0 | +5.4% | +1.6 | 2.7x | 0.98 | +1.3% | +5.2% | 3.1% | +4% long build-up | -0.1% | 1.8% | -0% | up 20d-up |
| BOSCHLTD | 56300.0 | +4.3% | +1.8 | 2.5x | 0.85 | +6.0% | +11.1% | 2.2% | +2% | -0.1% | 1.8% | -1% | up 20d-up |
| HCLTECH | 1512.0 | +5.1% | +1.6 | 2.1x | 0.94 | +5.4% | +5.0% | 3.1% | +2% | -0.1% | 1.9% | -15% | up 20d-up |
| RBLBANK | 416.8 | +1.9% | +0.6 | 1.9x | 0.50 | +5.8% | +10.0% | 3.0% | +3% | -0.0% | 1.7% | -3% | up 20d-up |
| ACUTAAS | 4337.0 | +3.8% | +1.2 | 1.9x | 0.85 | +6.2% | +14.5% | 3.0% | +38% long build-up | -0.0% | 2.9% | -0% | up 20d-up |
| TCS | 2664.6 | +4.7% | +1.4 | 1.9x | 1.00 | +2.5% | +6.7% | 3.1% | +2% | -0.1% | 1.8% | -20% | up 20d-up |
| GAIL | 196.4 | +2.1% | +0.9 | 1.9x | 0.68 | +3.0% | +5.7% | 2.2% | +1% | -0.1% | - | -1% | up 20d-up |
| BANKINDIA | 175.3 | +4.0% | +1.1 | 1.7x | 0.99 | +7.0% | +26.5% | 3.4% | +3% long build-up | -0.1% | 2.2% | -2% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INOXWIND | 51.2 | -1.3% | -0.4 | 0.7x | 0.23 | -4.7% | -21.0% | 3.5% | +1% | -0.1% | 3.1% | -62% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACUTAAS | 4337.0 | +3.8% | +1.2 | 1.9x | 0.85 | +6.2% | +14.5% | 3.0% | +38% long build-up | -0.0% | 2.9% | -0% | up 20d-up |
| TATAELXSI | 4071.0 | +6.8% | +1.9 | 14.9x | 0.76 | +4.2% | +5.6% | 3.3% | +17% long build-up | -0.1% | 2.4% | -32% | up 20d-up |
| KEI | 3716.6 | +0.9% | +0.2 | 1.2x | 0.93 | -1.4% | -6.8% | 3.6% | +10% long build-up | -0.0% | - | -37% | down |
| FORTIS | 871.0 | +1.2% | +0.4 | 0.9x | 0.60 | +3.8% | +13.6% | 2.8% | +8% long build-up | -0.0% | - | -14% | up |
| MUTHOOTFIN | 2548.4 | +2.5% | +0.8 | 1.5x | 0.49 | +0.5% | -11.2% | 3.3% | +8% long build-up | -0.1% | - | -39% | mixed |
| LTM | 4470.5 | +4.9% | +1.5 | 5.7x | 0.74 | +2.1% | +3.0% | 3.1% | +7% long build-up | -0.1% | 2.2% | -30% | up |
| SBILIFE | 1832.0 | +0.4% | +0.2 | 1.4x | 0.80 | -2.9% | +2.7% | 2.1% | +6% long build-up | -0.1% | - | -14% | up |
| HEROMOTOCO | 5415.0 | +0.0% | +0.0 | 1.6x | 0.28 | -5.5% | -1.8% | 3.0% | +6% long build-up | -0.1% | - | -15% | mixed |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | 15424.0 | -0.9% | -0.3 | 1.0x | 0.23 | +10.2% | +9.3% | 3.6% | +12% short build-up | +0.0% | - | -20% | mixed |
| JUBLFOOD | 410.8 | -0.7% | -0.3 | 1.6x | 0.65 | -4.0% | -10.2% | 2.6% | +9% short build-up | -0.1% | - | -33% | down |
| PIDILITIND | 1552.9 | -0.2% | -0.1 | 1.5x | 0.67 | -1.3% | -1.6% | 2.3% | +6% short build-up | -0.1% | - | -9% | mixed |
| PRESTIGE | 1752.8 | -3.2% | -0.8 | 0.7x | 0.25 | -7.3% | +7.6% | 3.9% | +5% short build-up | -0.1% | 2.2% | -7% | up |
| SHRIRAMFIN | 900.0 | -0.4% | -0.1 | 0.9x | 0.48 | -4.2% | -6.4% | 3.1% | +5% short build-up | -0.1% | - | -22% | mixed |
| GODREJCP | 925.0 | -1.2% | -0.4 | 0.7x | 0.33 | +0.9% | +8.7% | 2.8% | +4% short build-up | -0.1% | - | -27% | up NR7 |
| LTF | 262.9 | -0.2% | -0.1 | 0.8x | 0.71 | -5.2% | -5.3% | 3.0% | +4% short build-up | -0.1% | - | -22% | mixed |
| ABCAPITAL | 414.0 | -1.7% | -0.6 | 0.9x | 0.51 | -3.1% | +3.8% | 2.9% | +4% short build-up | -0.1% | - | -4% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BANKINDIA | 175.3 | +4.0% | +1.1 | 1.7x | 0.99 | +7.0% | +26.5% | 3.4% | +3% long build-up | -0.1% | 2.2% | -2% | up 20d-up |
| POLICYBZR | 1209.0 | +0.2% | +0.0 | 0.3x | 0.68 | +5.1% | +25.0% | 4.3% | +1% | -0.1% | - | -38% | up NR7 |
| DIVISLAB | 12875.0 | +0.3% | +0.1 | 0.7x | 0.96 | +5.9% | +24.8% | 2.2% | +1% | -0.1% | - | -0% | up |
| NAVINFLUOR | 11049.0 | +3.3% | +1.1 | 0.5x | 1.00 | +6.3% | +22.6% | 2.9% | +3% long build-up | +0.0% | - | +0% | up 20d-up |
| PNB | 151.8 | +1.8% | +0.6 | 0.7x | 1.00 | +1.5% | +19.9% | 3.2% | +0% | -0.1% | 2.1% | -3% | up NR7 |
| FORCEMOT | 22720.0 | -1.0% | -0.3 | 0.7x | 0.53 | +7.5% | +19.8% | 3.4% | -0% | -0.1% | - | -14% | up |
| LAURUSLABS | 2752.0 | +6.2% | +1.9 | 1.6x | 0.93 | +6.9% | +17.6% | 3.1% | +1% | -0.0% | 1.9% | -0% | up 20d-up |
| ENRIN | 3285.0 | -2.2% | -0.6 | 0.4x | 0.21 | -1.4% | +16.9% | 3.9% | +1% | -0.0% | - | -17% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1560.0 | -1.7% | -0.2 | 0.3x | 0.22 | -2.7% | -28.6% | 7.3% | -0% | -0.1% | - | -33% | down NR7 |
| INOXWIND | 51.2 | -1.3% | -0.4 | 0.7x | 0.23 | -4.7% | -21.0% | 3.5% | +1% | -0.1% | 3.1% | -62% | down 20d-down |
| MANAPPURAM | 268.9 | +0.8% | +0.2 | 1.6x | 0.21 | +1.4% | -17.4% | 3.9% | +6% long build-up | -0.1% | - | -30% | down |
| KAYNES | 2723.0 | -0.9% | -0.2 | 0.5x | 0.22 | -0.5% | -15.8% | 4.0% | -1% | -0.0% | - | -51% | down |
| ADANIGREEN | 1205.0 | +0.4% | +0.1 | 0.6x | 0.53 | -5.5% | -15.4% | 3.8% | +3% long build-up | -0.1% | - | -26% | mixed |
| TATASTEEL | 162.5 | +0.4% | +0.1 | 0.4x | 0.81 | -2.0% | -12.8% | 3.0% | -2% | -0.1% | - | -28% | down |
| ASHOKLEY | 150.2 | +1.2% | +0.3 | 1.2x | 0.81 | -1.3% | -12.7% | 3.6% | +2% | -0.1% | - | -30% | mixed |
| PAGEIND | 31895.0 | +2.2% | +0.9 | 0.5x | 1.00 | +3.8% | -11.2% | 2.3% | +4% long build-up | -0.1% | - | -27% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUROPHARMA | 1915.0 | +0.7% | +0.3 | 0.5x | 1.00 | +3.1% | +6.4% | 2.1% | +1% | -0.1% | - | +0% | up 20d-up |
| COFORGE | 2252.0 | +6.1% | +1.5 | 1.0x | 1.00 | +7.2% | +8.5% | 4.0% | +2% | -0.0% | 2.1% | +0% | up 20d-up |
| NAVINFLUOR | 11049.0 | +3.3% | +1.1 | 0.5x | 1.00 | +6.3% | +22.6% | 2.9% | +3% long build-up | +0.0% | - | +0% | up 20d-up |
| TECHM | 963.0 | +5.4% | +1.6 | 2.7x | 0.98 | +1.3% | +5.2% | 3.1% | +4% long build-up | -0.1% | 1.8% | -0% | up 20d-up |
| MARICO | 941.8 | +1.3% | +0.7 | 0.7x | 0.82 | +2.8% | +4.9% | 1.8% | +0% | -0.1% | 1.2% | -0% | up |
| DRREDDY | 1437.0 | +3.9% | +1.8 | 3.2x | 0.90 | +5.1% | +4.7% | 2.1% | +2% | -0.0% | 1.5% | -0% | up 20d-up |
| DIVISLAB | 12875.0 | +0.3% | +0.1 | 0.7x | 0.96 | +5.9% | +24.8% | 2.2% | +1% | -0.1% | - | -0% | up |
| LAURUSLABS | 2752.0 | +6.2% | +1.9 | 1.6x | 0.93 | +6.9% | +17.6% | 3.1% | +1% | -0.0% | 1.9% | -0% | up 20d-up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

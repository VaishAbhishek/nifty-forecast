# F&O momentum data for 2026-12-10

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-09).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25963.3, last day +0.11%, 5 days +1.14%. Regime: **chop** (10-day efficiency 0.08, against 20/50-day averages: up).
- India VIX: 14.45.
- Momentum crash risk: **normal** (Nifty -0.7% from its 20-day high, above its 50-day average; VIX 0.95 times its 60-day median).
- Expected index gap: -0.23% (GIFT Nifty 26006.5 against the Nifty futures close 26065.4; GIFT's own change -0.44%). An estimate, not the open.
- Overnight: brent -0.82%, nasdaq -0.32%, spx -0.50%, usdinr -0.11%.
- Flows (units as Upstox reports them): FII cash net +3412 (2026-12-09); DII cash net -654 (2026-12-09); FII index futures 25% long; FII stock futures 58% long.
- Sector indices, last session and 5 sessions: Bank +0.2% / +0.8%, Financials +0.0% / +0.5%, IT +1.4% / +8.0%, Auto -0.5% / +0.2%, Pharma +0.3% / +2.6%, Metal -0.5% / +0.3%, FMCG -0.8% / +0.7%, Energy -0.6% / -0.5%, Realty -1.2% / -1.7%.

## What past gaps did next (all F&O stocks, about one year, 20692 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5090 | 50% | 64% | +0.02% |
| down 1-2% | 2639 | 52% | 41% | +0.17% |
| down 2-4% | 925 | 43% | 29% | -0.30% |
| down 4+% | 193 | 35% | 13% | -0.63% |
| up 0.5-1% | 7139 | 47% | 69% | -0.02% |
| up 1-2% | 3355 | 51% | 46% | +0.06% |
| up 2-4% | 1026 | 53% | 24% | +0.24% |
| up 4+% | 325 | 39% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-09.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2006.0 | 2070.3 | 1868.2 | 2474.6 | 3.0 | -3% | +2.9% | 1.11 | 2026-12-29 |
| ANANDRATHI | UP | 99 | tight base | yes | 2449.5 | 2481.7 | 2380.0 | 2685.0 | 3.1 | -1% | +1.2% | 1.57 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4350.0 | 4395.6 | 3980.0 | 5226.6 | 3.1 | -1% | +5.2% | 1.82 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 709.1 | 725.8 | 633.6 | 910.1 | 3.1 | -3% | -0.3% | 0.75 | 2026-12-29 |
| MAHABANK | UP | 93 | tight base | no | 105.7 | 107.0 | 93.8 | 133.2 | 3.5 | -1% | +6.1% | 1.16 | 2026-12-29 |
| KOTAKBANK | UP | 93 | tight base | yes | 518.7 | 538.3 | 499.8 | 615.3 | 3.0 | -3% | -0.1% | 0.87 | 2026-12-29 |
| INDHOTEL | UP | 92 | tight base | yes | 920.9 | 936.2 | 877.9 | 1052.7 | 2.8 | -1% | -0.0% | 1.02 | 2026-12-29 |
| ICICIBANK | UP | 92 | tight base | no | 1665.3 | 1689.2 | 1584.9 | 1897.8 | 2.5 | -1% | +0.9% | 0.55 | 2026-12-29 |
| PNB | UP | 91 | tight base | no | 153.5 | 155.2 | 144.7 | 176.2 | 2.2 | -2% | +2.5% | 0.99 | 2026-12-29 |
| RADICO | UP | 91 | tight base | no | 4624.4 | 4820.5 | 4532.0 | 5397.6 | 2.4 | -4% | +0.8% | 1.07 | 2026-12-29 |
| PHOENIXLTD | UP | 89 | pullback | no | 2257.7 | 2298.1 | 2176.3 | 2541.6 | 1.4 | -12% | +0.1% | 0.83 | 2026-12-29 |
| MOTILALOFS | UP | 89 | tight base | no | 1279.5 | 1294.9 | 1200.7 | 1483.4 | 2.3 | -1% | +5.0% | 1.33 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1603.2 | 1566.4 | 1695.0 | 1309.2 | 2.8 | -53% | -1.1% | 1.16 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | yes | 51.3 | 50.6 | 54.4 | 43.1 | 2.2 | -62% | -3.7% | 1.61 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 34.5 | 34.4 | 37.1 | 28.9 | 2.9 | -43% | -3.1% | 1.64 | 2026-12-29 |
| TMPV | DOWN | 1 | tight base | yes | 260.8 | 255.1 | 273.8 | 217.8 | 2.7 | -36% | -0.8% | 0.70 | 2026-12-29 |
| SWIGGY | DOWN | 3 | tight base | no | 182.3 | 168.1 | 196.0 | 112.4 | 3.2 | -57% | -5.5% | 0.91 | 2026-12-29 |
| RVNL | DOWN | 4 | tight base | yes | 188.3 | 183.5 | 194.7 | 160.9 | 2.1 | -53% | +0.5% | 1.19 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Information Technology | 13 | +1.0% | +7.8% | +3.0% | 100% |
| 2 | Healthcare | 17 | +0.5% | +3.0% | +2.3% | 82% |
| 3 | Chemicals | 7 | -0.7% | -0.5% | +2.0% | 43% |
| 4 | Realty | 6 | -0.9% | -1.0% | +1.1% | 17% |
| 5 | Automobile and Auto Components | 16 | -0.4% | +1.5% | +1.0% | 62% |
| 6 | Financial Services | 55 | +0.2% | +0.6% | +0.3% | 56% |
| 7 | Consumer Services | 9 | +2.6% | -0.0% | -0.3% | 44% |
| 8 | Consumer Durables | 10 | -1.2% | -0.1% | -1.2% | 50% |
| 9 | Fast Moving Consumer Goods | 14 | -0.8% | +0.2% | -1.2% | 57% |
| 10 | Capital Goods | 27 | -0.4% | -0.1% | -2.4% | 44% |
| 11 | Oil Gas & Consumable Fuels | 9 | -0.2% | +2.1% | -3.6% | 67% |
| 12 | Services | 5 | +0.1% | +0.3% | -4.7% | 60% |
| 13 | Telecommunication | 3 | -1.1% | -0.5% | -5.7% | 33% |
| 14 | Construction Materials | 4 | -0.6% | -2.2% | -6.2% | 25% |
| 15 | Metals & Mining | 10 | -0.0% | +1.1% | -8.6% | 80% |
| 16 | Construction | 3 | -0.5% | +0.5% | -10.3% | 67% |
| 17 | Power | 8 | -1.3% | -2.3% | -12.2% | 25% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| MAHABANK | Financial Services (6) | BANKINDIA 0.59, CANBK 0.53, PNB 0.50, CONCOR 0.46 | BANKINDIA +3.1%, CANBK +2.3%, PNB +2.3%, CONCOR -0.2% |
| NAUKRI | Consumer Services (7) | TATAELXSI 0.53, KPITTECH 0.49 | TATAELXSI +6.4%, KPITTECH +5.8% |
| ETERNAL | Consumer Services (7) | - | - |
| KPITTECH | Information Technology (1) | TATAELXSI 0.73, TCS 0.53, NAUKRI 0.49, HCLTECH 0.47, TECHM 0.46 | TATAELXSI +6.4%, TCS +1.0%, NAUKRI +6.8%, HCLTECH +3.2%, TECHM +0.4% |
| TATAELXSI | Information Technology (1) | KPITTECH 0.73, NAUKRI 0.53, INFY 0.50, TCS 0.49, LTM 0.48 | KPITTECH +5.8%, NAUKRI +6.8%, INFY +1.9%, TCS +1.0%, LTM +0.5% |
| DIXON | Consumer Durables (8) | NBCC 0.63, DELHIVERY 0.48, SRF 0.48, AMBER 0.46 | NBCC -1.0%, DELHIVERY +0.4%, SRF -0.9%, AMBER -1.8% |
| MOTILALOFS | Financial Services (6) | NAM-INDIA 0.65, 360ONE 0.62, CAMS 0.60, ANGELONE 0.53, CHOLAFIN 0.49 | NAM-INDIA +2.7%, 360ONE +2.9%, CAMS +1.7%, ANGELONE +0.2%, CHOLAFIN +0.5% |
| NYKAA | Consumer Services (7) | PREMIERENE 0.46, POLYCAB 0.46 | PREMIERENE -0.9%, POLYCAB -1.4% |
| DATAPATTNS | Capital Goods (10) | BHARATFORG 0.65, SOLARINDS 0.61, GODREJPROP 0.55, GVT&D 0.54, DLF 0.52 | BHARATFORG -4.0%, SOLARINDS -0.2%, GODREJPROP -0.9%, GVT&D +1.5%, DLF -1.9% |
| YESBANK | Financial Services (6) | NESTLEIND 0.51, CANBK 0.49 | NESTLEIND -0.7%, CANBK +2.3% |
| 360ONE | Financial Services (6) | MOTILALOFS 0.62, CAMS 0.59, NAM-INDIA 0.53, CDSL 0.51, HINDZINC 0.48 | MOTILALOFS +4.5%, CAMS +1.7%, NAM-INDIA +2.7%, CDSL +1.9%, HINDZINC +1.4% |
| ADANIENSOL | Power (17) | JSWENERGY 0.73, ADANIGREEN 0.72, ADANIENT 0.64, ADANIPOWER 0.56, ADANIPORTS 0.54 | JSWENERGY -1.2%, ADANIGREEN -2.0%, ADANIENT -2.1%, ADANIPOWER -0.7%, ADANIPORTS +0.1% |
| ONGC | Oil Gas & Consumable Fuels (11) | OIL 0.55, PAGEIND 0.45 | OIL +0.1%, PAGEIND -0.6% |
| HCLTECH | Information Technology (1) | TCS 0.76, INFY 0.69, WIPRO 0.66, LTM 0.65, TECHM 0.62 | TCS +1.0%, INFY +1.9%, WIPRO +0.9%, LTM +0.5%, TECHM +0.4% |
| SWIGGY | Consumer Services (7) | KALYANKJIL 0.49, JIOFIN 0.47 | KALYANKJIL +0.5%, JIOFIN +0.7% |
| UJJIVANSFB | - | SHRIRAMFIN 0.59, AUBANK 0.52, BANDHANBNK 0.48, DELHIVERY 0.47 | SHRIRAMFIN +0.1%, AUBANK -0.3%, BANDHANBNK +1.5%, DELHIVERY +0.4% |
| POLICYBZR | Financial Services (6) | MFSL 0.56, LTF 0.48 | MFSL -0.9%, LTF +0.2% |
| NAVINFLUOR | Chemicals (3) | FORCEMOT 0.54, ATHERENERG 0.45, SONACOMS 0.45 | FORCEMOT -0.5%, ATHERENERG -1.3%, SONACOMS +0.6% |
| MCX | Financial Services (6) | BSE 0.48 | BSE +1.6% |
| ATHERENERG | Automobile and Auto Components (5) | POLYCAB 0.55, ENRIN 0.50, GVT&D 0.47, ABB 0.46, NAVINFLUOR 0.45 | POLYCAB -1.4%, ENRIN +0.6%, GVT&D +1.5%, ABB -2.9%, NAVINFLUOR +0.9% |
| ANANDRATHI | Financial Services (6) | - | - |
| ACUTAAS | Healthcare (2) | SONACOMS 0.46 | SONACOMS +0.6% |
| KALYANKJIL | Consumer Durables (8) | SWIGGY 0.49, KEI 0.48 | SWIGGY +4.4%, KEI -1.7% |
| KOTAKBANK | Financial Services (6) | - | - |
| INDHOTEL | Consumer Services (7) | - | - |
| ICICIBANK | Financial Services (6) | - | - |
| PNB | Financial Services (6) | CANBK 0.80, BANKINDIA 0.76, UNIONBANK 0.74, BANKBARODA 0.70, INDIANB 0.65 | CANBK +2.3%, BANKINDIA +3.1%, UNIONBANK -0.6%, BANKBARODA +0.7%, INDIANB +0.5% |
| RADICO | Fast Moving Consumer Goods (9) | VBL 0.58, SUPREMEIND 0.48, GODFRYPHLP 0.46, OBEROIRLTY 0.46 | VBL -3.1%, SUPREMEIND -0.9%, GODFRYPHLP -0.1%, OBEROIRLTY -1.6% |
| PHOENIXLTD | Realty (4) | DLF 0.62, OBEROIRLTY 0.59, PRESTIGE 0.54, GODREJPROP 0.48, SHRIRAMFIN 0.46 | DLF -1.9%, OBEROIRLTY -1.6%, PRESTIGE -0.8%, GODREJPROP -0.9%, SHRIRAMFIN +0.1% |
| PIIND | Chemicals (3) | CUMMINSIND 0.69, BHARATFORG 0.63, SUPREMEIND 0.49 | CUMMINSIND +0.5%, BHARATFORG -4.0%, SUPREMEIND -0.9% |
| INOXWIND | Capital Goods (10) | SUZLON 0.71, RVNL 0.65, JIOFIN 0.64, NBCC 0.63, MUTHOOTFIN 0.61 | SUZLON -1.0%, RVNL +0.3%, JIOFIN +0.7%, NBCC -1.0%, MUTHOOTFIN -0.0% |
| SUZLON | Capital Goods (10) | INOXWIND 0.71, RVNL 0.64, IRFC 0.62, UPL 0.59, BHEL 0.59 | INOXWIND -0.1%, RVNL +0.3%, IRFC -0.4%, UPL -2.3%, BHEL -1.8% |
| TMPV | Automobile and Auto Components (5) | - | - |
| RVNL | Construction (16) | IRFC 0.76, BDL 0.69, HINDZINC 0.69, INOXWIND 0.65, SUZLON 0.64 | IRFC -0.4%, BDL +0.1%, HINDZINC +1.4%, INOXWIND -0.1%, SUZLON -1.0% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAHABANK | 105.7 | +5.6% | +1.5 | 2.6x | 0.86 | +6.1% | +20.6% | 3.6% | -0% | -0.2% | 2.7% | -1% | up 20d-up |
| NAUKRI | 1300.0 | +6.8% | +2.2 | 3.4x | 0.93 | +9.3% | +8.3% | 2.9% | +4% long build-up | -0.2% | 2.1% | -7% | mixed 20d-up |
| ETERNAL | 402.4 | +6.0% | +2.1 | 3.8x | 0.86 | +7.7% | +10.7% | 2.8% | +4% long build-up | -0.3% | 1.9% | -1% | up 20d-up |
| KPITTECH | 588.0 | +5.8% | +1.6 | 6.1x | 0.76 | +14.1% | +8.4% | 3.3% | -1% | -0.2% | 2.7% | -54% | up 20d-up |
| TATAELXSI | 4180.0 | +6.4% | +1.6 | 4.6x | 0.99 | +9.0% | +7.5% | 3.7% | +0% | -0.2% | 2.5% | -30% | up 20d-up |
| DIXON | 12895.0 | -5.6% | -1.5 | 2.4x | 0.10 | -2.2% | +2.3% | 4.1% | +17% short build-up | -0.1% | 2.5% | -14% | mixed |
| MOTILALOFS | 1279.5 | +4.5% | +1.4 | 2.4x | 0.84 | +5.0% | +11.5% | 3.2% | +3% long build-up | -0.3% | 2.4% | -1% | up 20d-up |
| NYKAA | 381.4 | +3.0% | +1.2 | 2.1x | 0.88 | +5.8% | +6.0% | 2.5% | -0% | -0.2% | 1.8% | -0% | up 20d-up |
| DATAPATTNS | 4609.9 | -4.2% | -1.0 | 2.2x | 0.16 | +5.5% | +14.5% | 4.2% | +12% short build-up | -0.0% | 3.0% | -8% | up |
| YESBANK | 18.3 | +3.2% | +1.3 | 2.1x | 0.67 | +3.8% | +7.4% | 2.3% | +2% | -0.1% | 2.3% | -29% | mixed 20d-up |
| 360ONE | 1285.0 | +2.9% | +1.1 | 1.2x | 1.00 | +5.8% | +12.9% | 2.6% | +5% long build-up | -0.2% | 2.0% | +0% | up 20d-up |
| ADANIENSOL | 1290.0 | -4.0% | -1.1 | 2.7x | 0.06 | -5.1% | -10.4% | 4.0% | +4% short build-up | -0.2% | 2.4% | -28% | mixed |
| ONGC | 221.6 | -1.5% | -1.0 | 1.4x | 0.00 | +0.3% | -5.1% | 1.5% | +9% short build-up | -0.0% | 1.1% | -28% | down |
| HCLTECH | 1604.6 | +3.2% | +0.9 | 2.2x | 1.00 | +15.0% | +14.0% | 3.2% | +11% long build-up | -0.1% | 1.9% | -10% | up 20d-up |
| SWIGGY | 182.3 | +4.4% | +0.9 | 6.5x | 0.57 | -5.5% | -3.0% | 4.8% | +12% long build-up | -0.3% | 2.8% | -57% | down |
| UJJIVANSFB | 52.7 | -2.2% | -0.6 | 1.1x | 0.12 | -7.8% | -12.6% | 3.8% | +6% short build-up | -0.2% | 2.8% | -29% | down 20d-down |
| POLICYBZR | 1230.0 | +2.6% | +0.6 | 1.1x | 0.72 | +2.4% | +29.0% | 4.3% | +5% long build-up | -0.3% | 2.9% | -37% | up 20d-up |
| NAVINFLUOR | 11508.0 | +0.9% | +0.3 | 1.5x | 0.33 | +5.5% | +26.2% | 2.9% | +11% long build-up | +0.0% | 2.5% | -3% | up 20d-up |
| MCX | 4146.9 | +0.8% | +0.2 | 1.0x | 0.75 | +5.5% | +17.0% | 3.5% | +6% long build-up | -0.2% | 2.3% | -1% | up 20d-up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NAUKRI | 1300.0 | +6.8% | +2.2 | 3.4x | 0.93 | +9.3% | +8.3% | 2.9% | +4% long build-up | -0.2% | 2.1% | -7% | mixed 20d-up |
| ETERNAL | 402.4 | +6.0% | +2.1 | 3.8x | 0.86 | +7.7% | +10.7% | 2.8% | +4% long build-up | -0.3% | 1.9% | -1% | up 20d-up |
| KPITTECH | 588.0 | +5.8% | +1.6 | 6.1x | 0.76 | +14.1% | +8.4% | 3.3% | -1% | -0.2% | 2.7% | -54% | up 20d-up |
| TATAELXSI | 4180.0 | +6.4% | +1.6 | 4.6x | 0.99 | +9.0% | +7.5% | 3.7% | +0% | -0.2% | 2.5% | -30% | up 20d-up |
| MAHABANK | 105.7 | +5.6% | +1.5 | 2.6x | 0.86 | +6.1% | +20.6% | 3.6% | -0% | -0.2% | 2.7% | -1% | up 20d-up |
| MOTILALOFS | 1279.5 | +4.5% | +1.4 | 2.4x | 0.84 | +5.0% | +11.5% | 3.2% | +3% long build-up | -0.3% | 2.4% | -1% | up 20d-up |
| YESBANK | 18.3 | +3.2% | +1.3 | 2.1x | 0.67 | +3.8% | +7.4% | 2.3% | +2% | -0.1% | 2.3% | -29% | mixed 20d-up |
| INDUSINDBK | 978.0 | +4.3% | +1.3 | 0.9x | 1.00 | +4.6% | +9.3% | 3.2% | -0% | -0.3% | - | -9% | up |
| NYKAA | 381.4 | +3.0% | +1.2 | 2.1x | 0.88 | +5.8% | +6.0% | 2.5% | -0% | -0.2% | 1.8% | -0% | up 20d-up |
| 360ONE | 1285.0 | +2.9% | +1.1 | 1.2x | 1.00 | +5.8% | +12.9% | 2.6% | +5% long build-up | -0.2% | 2.0% | +0% | up 20d-up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIXON | 12895.0 | -5.6% | -1.5 | 2.4x | 0.10 | -2.2% | +2.3% | 4.1% | +17% short build-up | -0.1% | 2.5% | -14% | mixed |
| ABB | 7291.0 | -2.9% | -1.3 | 0.7x | 0.00 | -2.1% | +5.4% | 2.2% | +5% short build-up | -0.1% | - | -8% | up |
| VBL | 433.0 | -3.1% | -1.2 | 1.3x | 0.14 | +1.8% | -0.5% | 2.6% | +3% short build-up | -0.2% | - | -22% | up |
| BHARATFORG | 1888.5 | -4.0% | -1.2 | 1.4x | 0.03 | +5.4% | +9.5% | 3.5% | +7% short build-up | -0.2% | - | -18% | mixed |
| PIIND | 1603.2 | -3.1% | -1.1 | 1.4x | 0.26 | -1.1% | -6.4% | 2.9% | +3% short build-up | +0.0% | 2.2% | -53% | down |
| ADANIENSOL | 1290.0 | -4.0% | -1.1 | 2.7x | 0.06 | -5.1% | -10.4% | 4.0% | +4% short build-up | -0.2% | 2.4% | -28% | mixed |
| DATAPATTNS | 4609.9 | -4.2% | -1.0 | 2.2x | 0.16 | +5.5% | +14.5% | 4.2% | +12% short build-up | -0.0% | 3.0% | -8% | up |
| ONGC | 221.6 | -1.5% | -1.0 | 1.4x | 0.00 | +0.3% | -5.1% | 1.5% | +9% short build-up | -0.0% | 1.1% | -28% | down |
| PGEL | 557.2 | -3.7% | -1.0 | 0.8x | 0.03 | -3.0% | -1.2% | 3.8% | +4% short build-up | -0.2% | - | -14% | mixed |
| WAAREEENER | 2380.0 | -2.6% | -1.0 | 0.9x | 0.00 | +1.3% | -2.6% | 2.7% | -1% | -0.2% | - | -33% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SWIGGY | 182.3 | +4.4% | +0.9 | 6.5x | 0.57 | -5.5% | -3.0% | 4.8% | +12% long build-up | -0.3% | 2.8% | -57% | down |
| KPITTECH | 588.0 | +5.8% | +1.6 | 6.1x | 0.76 | +14.1% | +8.4% | 3.3% | -1% | -0.2% | 2.7% | -54% | up 20d-up |
| TATAELXSI | 4180.0 | +6.4% | +1.6 | 4.6x | 0.99 | +9.0% | +7.5% | 3.7% | +0% | -0.2% | 2.5% | -30% | up 20d-up |
| ETERNAL | 402.4 | +6.0% | +2.1 | 3.8x | 0.86 | +7.7% | +10.7% | 2.8% | +4% long build-up | -0.3% | 1.9% | -1% | up 20d-up |
| NAUKRI | 1300.0 | +6.8% | +2.2 | 3.4x | 0.93 | +9.3% | +8.3% | 2.9% | +4% long build-up | -0.2% | 2.1% | -7% | mixed 20d-up |
| ADANIENSOL | 1290.0 | -4.0% | -1.1 | 2.7x | 0.06 | -5.1% | -10.4% | 4.0% | +4% short build-up | -0.2% | 2.4% | -28% | mixed |
| MAHABANK | 105.7 | +5.6% | +1.5 | 2.6x | 0.86 | +6.1% | +20.6% | 3.6% | -0% | -0.2% | 2.7% | -1% | up 20d-up |
| DMART | 3585.0 | +2.6% | +1.0 | 2.6x | 0.66 | +0.8% | +3.4% | 2.6% | -1% | -0.1% | - | -23% | up |
| DIXON | 12895.0 | -5.6% | -1.5 | 2.4x | 0.10 | -2.2% | +2.3% | 4.1% | +17% short build-up | -0.1% | 2.5% | -14% | mixed |
| MOTILALOFS | 1279.5 | +4.5% | +1.4 | 2.4x | 0.84 | +5.0% | +11.5% | 3.2% | +3% long build-up | -0.3% | 2.4% | -1% | up 20d-up |
| UPL | 551.8 | -2.3% | -0.7 | 2.2x | 0.39 | -1.3% | +1.9% | 3.3% | +7% short build-up | -0.1% | - | -32% | mixed |
| DATAPATTNS | 4609.9 | -4.2% | -1.0 | 2.2x | 0.16 | +5.5% | +14.5% | 4.2% | +12% short build-up | -0.0% | 3.0% | -8% | up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KPITTECH | 588.0 | +5.8% | +1.6 | 6.1x | 0.76 | +14.1% | +8.4% | 3.3% | -1% | -0.2% | 2.7% | -54% | up 20d-up |
| TATAELXSI | 4180.0 | +6.4% | +1.6 | 4.6x | 0.99 | +9.0% | +7.5% | 3.7% | +0% | -0.2% | 2.5% | -30% | up 20d-up |
| ETERNAL | 402.4 | +6.0% | +2.1 | 3.8x | 0.86 | +7.7% | +10.7% | 2.8% | +4% long build-up | -0.3% | 1.9% | -1% | up 20d-up |
| NAUKRI | 1300.0 | +6.8% | +2.2 | 3.4x | 0.93 | +9.3% | +8.3% | 2.9% | +4% long build-up | -0.2% | 2.1% | -7% | mixed 20d-up |
| MAHABANK | 105.7 | +5.6% | +1.5 | 2.6x | 0.86 | +6.1% | +20.6% | 3.6% | -0% | -0.2% | 2.7% | -1% | up 20d-up |
| MOTILALOFS | 1279.5 | +4.5% | +1.4 | 2.4x | 0.84 | +5.0% | +11.5% | 3.2% | +3% long build-up | -0.3% | 2.4% | -1% | up 20d-up |
| HCLTECH | 1604.6 | +3.2% | +0.9 | 2.2x | 1.00 | +15.0% | +14.0% | 3.2% | +11% long build-up | -0.1% | 1.9% | -10% | up 20d-up |
| NYKAA | 381.4 | +3.0% | +1.2 | 2.1x | 0.88 | +5.8% | +6.0% | 2.5% | -0% | -0.2% | 1.8% | -0% | up 20d-up |
| YESBANK | 18.3 | +3.2% | +1.3 | 2.1x | 0.67 | +3.8% | +7.4% | 2.3% | +2% | -0.1% | 2.3% | -29% | mixed 20d-up |
| BIOCON | 394.4 | +1.2% | +0.5 | 2.0x | 0.54 | +8.0% | +7.0% | 2.4% | +2% | -0.2% | - | -12% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIENT | 2514.0 | -2.1% | -0.8 | 1.5x | 0.10 | -3.7% | -7.1% | 2.7% | +2% | -0.2% | - | -23% | down 20d-down |
| VMM | 86.9 | -1.2% | -0.4 | 1.3x | 0.18 | -6.6% | -6.2% | 3.3% | +2% | -0.2% | - | -38% | down 20d-down |
| UJJIVANSFB | 52.7 | -2.2% | -0.6 | 1.1x | 0.12 | -7.8% | -12.6% | 3.8% | +6% short build-up | -0.2% | 2.8% | -29% | down 20d-down |
| SUPREMEIND | 3125.0 | -0.9% | -0.4 | 0.8x | 0.22 | -3.7% | -5.2% | 2.4% | +2% | -0.1% | - | -23% | down 20d-down NR7 |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MPHASIS | 2523.9 | +2.7% | +0.8 | 1.4x | 0.80 | +4.1% | +2.8% | 3.5% | +17% long build-up | -0.1% | - | -15% | up |
| SWIGGY | 182.3 | +4.4% | +0.9 | 6.5x | 0.57 | -5.5% | -3.0% | 4.8% | +12% long build-up | -0.3% | 2.8% | -57% | down |
| NAVINFLUOR | 11508.0 | +0.9% | +0.3 | 1.5x | 0.33 | +5.5% | +26.2% | 2.9% | +11% long build-up | +0.0% | 2.5% | -3% | up 20d-up |
| HCLTECH | 1604.6 | +3.2% | +0.9 | 2.2x | 1.00 | +15.0% | +14.0% | 3.2% | +11% long build-up | -0.1% | 1.9% | -10% | up 20d-up |
| APARINDS | 15817.0 | +1.0% | +0.3 | 1.1x | 0.35 | +5.4% | +11.3% | 3.5% | +10% long build-up | +0.1% | - | -18% | mixed |
| CHOLAFIN | 1767.7 | +0.5% | +0.2 | 1.2x | 0.90 | -0.6% | -1.3% | 2.7% | +10% long build-up | -0.3% | - | -9% | mixed NR7 |
| MCX | 4146.9 | +0.8% | +0.2 | 1.0x | 0.75 | +5.5% | +17.0% | 3.5% | +6% long build-up | -0.2% | 2.3% | -1% | up 20d-up |
| POLICYBZR | 1230.0 | +2.6% | +0.6 | 1.1x | 0.72 | +2.4% | +29.0% | 4.3% | +5% long build-up | -0.3% | 2.9% | -37% | up 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMBER | 6970.0 | -1.8% | -0.6 | 0.9x | 0.30 | +3.6% | +11.9% | 3.1% | +18% short build-up | -0.2% | - | -22% | up |
| DIXON | 12895.0 | -5.6% | -1.5 | 2.4x | 0.10 | -2.2% | +2.3% | 4.1% | +17% short build-up | -0.1% | 2.5% | -14% | mixed |
| DATAPATTNS | 4609.9 | -4.2% | -1.0 | 2.2x | 0.16 | +5.5% | +14.5% | 4.2% | +12% short build-up | -0.0% | 3.0% | -8% | up |
| HINDUNILVR | 2233.6 | -0.9% | -0.3 | 1.2x | 0.60 | +3.9% | +12.2% | 2.6% | +10% short build-up | -0.2% | - | -10% | up |
| ONGC | 221.6 | -1.5% | -1.0 | 1.4x | 0.00 | +0.3% | -5.1% | 1.5% | +9% short build-up | -0.0% | 1.1% | -28% | down |
| PAYTM | 1718.0 | -2.5% | -0.6 | 1.3x | 0.56 | -1.7% | -3.9% | 4.2% | +9% short build-up | -0.2% | - | -12% | mixed |
| KFINTECH | 976.0 | -0.3% | -0.1 | 0.7x | 0.22 | +2.1% | +6.7% | 3.0% | +8% short build-up | -0.2% | - | -13% | up |
| RADICO | 4624.4 | -2.0% | -0.8 | 0.9x | 0.00 | +0.8% | +1.4% | 2.6% | +8% short build-up | -0.2% | 2.1% | -4% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POLICYBZR | 1230.0 | +2.6% | +0.6 | 1.1x | 0.72 | +2.4% | +29.0% | 4.3% | +5% long build-up | -0.3% | 2.9% | -37% | up 20d-up |
| FORCEMOT | 24070.0 | -0.5% | -0.1 | 1.2x | 0.72 | +5.9% | +27.8% | 3.6% | +3% short build-up | -0.2% | - | -9% | up |
| NAVINFLUOR | 11508.0 | +0.9% | +0.3 | 1.5x | 0.33 | +5.5% | +26.2% | 2.9% | +11% long build-up | +0.0% | 2.5% | -3% | up 20d-up |
| BANKINDIA | 181.6 | +3.1% | +0.8 | 1.1x | 0.68 | +10.1% | +25.2% | 3.6% | +1% | -0.2% | - | -1% | up |
| MAHABANK | 105.7 | +5.6% | +1.5 | 2.6x | 0.86 | +6.1% | +20.6% | 3.6% | -0% | -0.2% | 2.7% | -1% | up 20d-up |
| ENRIN | 3375.0 | +0.6% | +0.2 | 0.5x | 1.00 | +1.7% | +19.0% | 3.7% | +1% | -0.0% | - | -15% | up |
| MAXHEALTH | 1079.5 | +0.7% | +0.2 | 0.4x | 0.89 | +3.0% | +18.0% | 3.0% | +0% | -0.1% | - | -8% | up |
| MCX | 4146.9 | +0.8% | +0.2 | 1.0x | 0.75 | +5.5% | +17.0% | 3.5% | +6% long build-up | -0.2% | 2.3% | -1% | up 20d-up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1615.2 | +3.0% | +0.4 | 0.8x | 0.63 | -0.3% | -25.9% | 6.9% | -1% | -0.2% | - | -30% | down |
| INOXWIND | 51.3 | -0.1% | -0.0 | 0.8x | 0.17 | -3.7% | -23.1% | 3.3% | +1% | -0.3% | 3.2% | -62% | down |
| ADANIGREEN | 1186.0 | -2.0% | -0.6 | 0.7x | 0.18 | -2.8% | -18.1% | 3.7% | +5% short build-up | -0.2% | - | -27% | mixed |
| KAYNES | 2715.0 | -1.0% | -0.3 | 0.3x | 0.00 | +0.3% | -17.7% | 3.7% | -1% | -0.1% | - | -50% | down NR7 |
| MANAPPURAM | 271.3 | -1.6% | -0.5 | 0.6x | 0.30 | +4.2% | -16.2% | 3.7% | +2% | -0.2% | - | -29% | down |
| ASHOKLEY | 149.9 | -1.2% | -0.4 | 0.5x | 0.01 | -1.2% | -14.3% | 3.0% | +0% | -0.3% | - | -30% | mixed |
| PAGEIND | 31705.0 | -0.6% | -0.3 | 0.5x | 0.47 | -0.2% | -12.8% | 2.2% | +2% | -0.1% | - | -28% | mixed |
| UJJIVANSFB | 52.7 | -2.2% | -0.6 | 1.1x | 0.12 | -7.8% | -12.6% | 3.8% | +6% short build-up | -0.2% | 2.8% | -29% | down 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 360ONE | 1285.0 | +2.9% | +1.1 | 1.2x | 1.00 | +5.8% | +12.9% | 2.6% | +5% long build-up | -0.2% | 2.0% | +0% | up 20d-up |
| COFORGE | 2278.0 | +0.4% | +0.1 | 0.3x | 0.95 | +10.4% | +11.3% | 3.9% | +1% | -0.1% | - | -0% | up NR7 |
| GLENMARK | 3058.0 | +2.5% | +0.9 | 1.1x | 0.96 | +5.0% | +14.5% | 2.6% | +2% | -0.1% | - | -0% | up 20d-up |
| PETRONET | 346.6 | +2.1% | +1.0 | 0.8x | 0.88 | +4.6% | +8.2% | 2.1% | -0% | -0.2% | - | -0% | up 20d-up |
| NYKAA | 381.4 | +3.0% | +1.2 | 2.1x | 0.88 | +5.8% | +6.0% | 2.5% | -0% | -0.2% | 1.8% | -0% | up 20d-up |
| DRREDDY | 1444.0 | -0.2% | -0.1 | 1.0x | 0.73 | +5.7% | +4.3% | 2.1% | -2% | -0.1% | - | -1% | up NR7 |
| APOLLOHOSP | 9360.0 | +0.1% | +0.1 | 0.7x | 0.67 | +2.8% | +9.5% | 2.1% | +0% | -0.1% | - | -1% | up NR7 |
| ACUTAAS | 4350.0 | +1.3% | +0.4 | 0.5x | 0.68 | +5.2% | +12.0% | 3.0% | +3% long build-up | -0.1% | 3.1% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

# F&O momentum data for 2026-12-01

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-11-30).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 26150.5, last day +2.12%, 5 days +1.36%. Regime: **drift** (10-day efficiency 0.36, against 20/50-day averages: up).
- India VIX: 16.16.
- Momentum crash risk: **normal** (Nifty +0.0% from its 20-day high, above its 50-day average; VIX 1.08 times its 60-day median).
- Expected index gap: -0.28% (GIFT Nifty 26085.0 against the Nifty futures close 26159.3; GIFT's own change +0.69%). An estimate, not the open.
- Overnight: brent +0.46%, nasdaq +1.24%, spx +0.56%, usdinr -0.74%.
- Flows (units as Upstox reports them): FII cash net +6305 (2026-11-30); DII cash net -2306 (2026-11-30); FII index futures 24% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank +2.8% / +0.2%, Financials +2.5% / +0.6%, IT +2.1% / +6.8%, Auto +1.9% / -0.2%, Pharma +2.6% / +4.7%, Metal +0.9% / -2.3%, FMCG +0.8% / +2.3%, Energy +1.6% / +0.5%, Realty +2.7% / +4.9%.

## What past gaps did next (all F&O stocks, about one year, 20557 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5024 | 50% | 64% | +0.02% |
| down 1-2% | 2604 | 52% | 41% | +0.17% |
| down 2-4% | 919 | 43% | 29% | -0.30% |
| down 4+% | 193 | 35% | 13% | -0.64% |
| up 0.5-1% | 7134 | 46% | 69% | -0.03% |
| up 1-2% | 3339 | 50% | 46% | +0.06% |
| up 2-4% | 1022 | 53% | 24% | +0.24% |
| up 4+% | 322 | 39% | 9% | -0.49% |

Futures open interest source: end-of-day snapshot of 2026-11-30.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2002.8 | 2028.2 | 1861.0 | 2362.7 | 2.5 | -1% | +3.5% | 1.03 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | no | 918.9 | 927.4 | 846.8 | 1088.7 | 3.4 | -2% | +3.0% | 1.20 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | no | 4085.0 | 4180.6 | 3720.2 | 5101.3 | 3.1 | -2% | +6.6% | 1.58 | 2026-12-29 |
| NAVINFLUOR | UP | 97 | tight base | no | 10390.5 | 10647.4 | 9756.0 | 12430.3 | 2.7 | -2% | +3.1% | 1.07 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1858.0 | 1862.2 | 1778.0 | 2030.7 | 2.0 | -0% | +3.3% | 0.85 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | no | 361.9 | 369.2 | 349.3 | 409.1 | 2.2 | -2% | -0.6% | 1.22 | 2026-12-29 |
| KOTAKBANK | UP | 93 | tight base | yes | 511.6 | 522.6 | 489.6 | 588.8 | 2.9 | -2% | -0.8% | 0.93 | 2026-12-29 |
| TVSMOTOR | UP | 93 | tight base | no | 4613.9 | 4646.9 | 4360.0 | 5220.8 | 2.5 | -0% | +0.5% | 1.00 | 2026-12-29 |
| KALYANKJIL | UP | 92 | tight base | no | 660.6 | 732.9 | 617.0 | 964.7 | 3.3 | -9% | +3.4% | 0.74 | 2026-12-29 |
| INDHOTEL | UP | 89 | tight base | yes | 894.3 | 928.0 | 874.0 | 1036.1 | 2.4 | -3% | -1.9% | 1.01 | 2026-12-29 |
| MAHABANK | UP | 89 | tight base | no | 98.9 | 101.0 | 91.3 | 120.5 | 3.2 | -2% | -0.6% | 0.96 | 2026-12-29 |
| PNB | UP | 88 | tight base | no | 149.5 | 157.0 | 143.0 | 185.1 | 2.6 | -4% | -3.8% | 0.91 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1629.0 | 1564.0 | 1714.0 | 1264.2 | 3.4 | -53% | +2.0% | 0.43 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 36.6 | 35.6 | 38.3 | 30.3 | 2.7 | -39% | -0.8% | 1.12 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 260.9 | 250.6 | 272.9 | 206.0 | 2.6 | -36% | -2.1% | 0.70 | 2026-12-29 |
| SWIGGY | DOWN | 2 | tight base | yes | 178.5 | 175.5 | 192.7 | 141.1 | 2.4 | -58% | +0.2% | 1.12 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | no | 190.4 | 183.2 | 199.9 | 149.8 | 2.1 | -52% | -0.3% | 1.03 | 2026-12-29 |
| PAGEIND | DOWN | 5 | tight base | no | 30740.0 | 29716.4 | 31825.0 | 25499.1 | 1.9 | -30% | -0.9% | 0.50 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | +3.9% | +4.6% | +8.4% | 83% |
| 2 | Services | 5 | +0.6% | -1.9% | +2.3% | 40% |
| 3 | Financial Services | 55 | +1.6% | -0.2% | +0.6% | 45% |
| 4 | Construction Materials | 4 | +2.8% | +0.9% | -0.1% | 50% |
| 5 | Fast Moving Consumer Goods | 14 | +0.2% | +2.4% | -0.6% | 64% |
| 6 | Automobile and Auto Components | 16 | +2.4% | +1.9% | -2.6% | 62% |
| 7 | Chemicals | 7 | +1.4% | +2.0% | -2.6% | 57% |
| 8 | Oil Gas & Consumable Fuels | 9 | +0.5% | -0.0% | -3.6% | 44% |
| 9 | Consumer Services | 9 | +1.2% | +1.6% | -3.8% | 78% |
| 10 | Consumer Durables | 10 | -0.1% | -2.2% | -3.8% | 30% |
| 11 | Construction | 3 | +1.3% | -0.3% | -5.0% | 0% |
| 12 | Healthcare | 17 | +1.5% | +2.9% | -5.8% | 76% |
| 13 | Capital Goods | 27 | +2.3% | +2.1% | -7.9% | 70% |
| 14 | Metals & Mining | 10 | +0.5% | +0.4% | -10.6% | 50% |
| 15 | Information Technology | 13 | +1.4% | +4.2% | -10.8% | 92% |
| 16 | Power | 8 | +0.2% | -5.0% | -13.1% | 38% |
| 17 | Telecommunication | 3 | +0.8% | -2.0% | -13.2% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| ADANIGREEN | Power (16) | ADANIENSOL 0.78, JSWENERGY 0.63, ADANIPOWER 0.63, ADANIENT 0.58, ADANIPORTS 0.58 | ADANIENSOL -0.6%, JSWENERGY -1.4%, ADANIPOWER -2.0%, ADANIENT -0.1%, ADANIPORTS -1.4% |
| BOSCHLTD | Automobile and Auto Components (6) | MOTHERSON 0.64, TIINDIA 0.52, HAL 0.49, SYRMA 0.47 | MOTHERSON +7.1%, TIINDIA +4.7%, HAL +4.0%, SYRMA +7.2% |
| GODFRYPHLP | Fast Moving Consumer Goods (5) | SUPREMEIND 0.59, LICI 0.55, BDL 0.54, HAL 0.54, COLPAL 0.53 | SUPREMEIND +4.6%, LICI +1.1%, BDL +3.9%, HAL +4.0%, COLPAL +2.8% |
| MANAPPURAM | Financial Services (3) | MUTHOOTFIN 0.71, HINDZINC 0.59, NAM-INDIA 0.57, INOXWIND 0.51, ADANIGREEN 0.51 | MUTHOOTFIN -2.8%, HINDZINC -0.6%, NAM-INDIA -5.4%, INOXWIND +0.8%, ADANIGREEN -4.0% |
| PIIND | Chemicals (7) | CUMMINSIND 0.70, BHARATFORG 0.60, GODFRYPHLP 0.46, SUPREMEIND 0.45, NTPC 0.45 | CUMMINSIND +1.9%, BHARATFORG +3.5%, GODFRYPHLP +7.4%, SUPREMEIND +4.6%, NTPC +4.9% |
| ICICIBANK | Financial Services (3) | - | - |
| NTPC | Power (16) | PIIND 0.45 | PIIND +1.4% |
| LUPIN | Healthcare (12) | MANKIND 0.48 | MANKIND +1.5% |
| NHPC | Power (16) | SONACOMS 0.46 | SONACOMS +4.5% |
| ETERNAL | Consumer Services (9) | - | - |
| ENRIN | Capital Goods (13) | GVT&D 0.74, POWERINDIA 0.70, CGPOWER 0.69, SIEMENS 0.68, BHEL 0.63 | GVT&D +3.9%, POWERINDIA +2.9%, CGPOWER +2.8%, SIEMENS +3.8%, BHEL +3.0% |
| TATACONSUM | Fast Moving Consumer Goods (5) | NESTLEIND 0.46 | NESTLEIND +0.5% |
| KARURVYSYA | Financial Services (3) | CONCOR 0.49, MAHABANK 0.48 | CONCOR +0.6%, MAHABANK +3.3% |
| HDFCAMC | Financial Services (3) | NAM-INDIA 0.64, CAMS 0.56, KFINTECH 0.51 | NAM-INDIA -5.4%, CAMS -0.6%, KFINTECH -0.9% |
| NAM-INDIA | Financial Services (3) | HDFCAMC 0.64, MOTILALOFS 0.64, MANAPPURAM 0.57, KFINTECH 0.57, MUTHOOTFIN 0.55 | HDFCAMC -4.2%, MOTILALOFS -0.2%, MANAPPURAM -4.8%, KFINTECH -0.9%, MUTHOOTFIN -2.8% |
| PHOENIXLTD | Realty (1) | OBEROIRLTY 0.58, DLF 0.57, PRESTIGE 0.50, BANDHANBNK 0.47, GODREJPROP 0.47 | OBEROIRLTY +5.1%, DLF +0.6%, PRESTIGE +5.3%, BANDHANBNK +1.6%, GODREJPROP -0.7% |
| HAVELLS | Consumer Durables (10) | CROMPTON 0.56 | CROMPTON -0.9% |
| LICI | Financial Services (3) | ASTRAL 0.57, GODFRYPHLP 0.55, BDL 0.54, DATAPATTNS 0.54, NBCC 0.50 | ASTRAL +1.3%, GODFRYPHLP +7.4%, BDL +3.9%, DATAPATTNS -1.0%, NBCC +1.3% |
| COFORGE | Information Technology (15) | PERSISTENT 0.65 | PERSISTENT +1.9% |
| APARINDS | Capital Goods (13) | ASTRAL 0.60, ENRIN 0.56, CGPOWER 0.54, BEL 0.53, GVT&D 0.50 | ASTRAL +1.3%, ENRIN +7.4%, CGPOWER +2.8%, BEL -0.2%, GVT&D +3.9% |
| ADANIENSOL | Power (16) | ADANIGREEN 0.78, JSWENERGY 0.76, ADANIPOWER 0.64, ADANIENT 0.63, ADANIPORTS 0.55 | ADANIGREEN -4.0%, JSWENERGY -1.4%, ADANIPOWER -2.0%, ADANIENT -0.1%, ADANIPORTS -1.4% |
| ATHERENERG | Automobile and Auto Components (6) | POLYCAB 0.50, ACUTAAS 0.47, ENRIN 0.46 | POLYCAB +2.2%, ACUTAAS +0.2%, ENRIN +7.4% |
| SONACOMS | Automobile and Auto Components (6) | MOTHERSON 0.52, NAVINFLUOR 0.49, AUROPHARMA 0.47, GVT&D 0.47, NHPC 0.46 | MOTHERSON +7.1%, NAVINFLUOR -0.6%, AUROPHARMA +3.7%, GVT&D +3.9%, NHPC +5.0% |
| ACUTAAS | Healthcare (12) | ATHERENERG 0.47, CONCOR 0.46 | ATHERENERG +6.1%, CONCOR +0.6% |
| NAVINFLUOR | Chemicals (7) | FORCEMOT 0.50, SONACOMS 0.49, LODHA 0.47, CDSL 0.47, KFINTECH 0.46 | FORCEMOT +4.8%, SONACOMS +4.5%, LODHA +3.2%, CDSL +1.7%, KFINTECH -0.9% |
| AUROPHARMA | Healthcare (12) | LAURUSLABS 0.49, DIVISLAB 0.48, SONACOMS 0.47 | LAURUSLABS +2.8%, DIVISLAB +5.2%, SONACOMS +4.5% |
| NYKAA | Consumer Services (9) | GVT&D 0.46, POLYCAB 0.46 | GVT&D +3.9%, POLYCAB +2.2% |
| KOTAKBANK | Financial Services (3) | - | - |
| TVSMOTOR | Automobile and Auto Components (6) | MOTHERSON 0.56, EICHERMOT 0.55, UPL 0.54, MARUTI 0.53, BAJAJ-AUTO 0.50 | MOTHERSON +7.1%, EICHERMOT +0.8%, UPL +0.8%, MARUTI +0.8%, BAJAJ-AUTO +0.6% |
| KALYANKJIL | Consumer Durables (10) | - | - |
| INDHOTEL | Consumer Services (9) | - | - |
| MAHABANK | Financial Services (3) | BANKINDIA 0.60, CANBK 0.50, UNIONBANK 0.49, INDIANB 0.48, KARURVYSYA 0.48 | BANKINDIA +0.8%, CANBK +2.2%, UNIONBANK +1.3%, INDIANB +3.4%, KARURVYSYA -5.3% |
| PNB | Financial Services (3) | CANBK 0.79, BANKINDIA 0.74, BANKBARODA 0.73, UNIONBANK 0.71, INDIANB 0.64 | CANBK +2.2%, BANKINDIA +0.8%, BANKBARODA +3.0%, UNIONBANK +1.3%, INDIANB +3.4% |
| SUZLON | Capital Goods (13) | INOXWIND 0.71, RVNL 0.61, IRFC 0.60, BHEL 0.57, UPL 0.56 | INOXWIND +0.8%, RVNL -0.2%, IRFC +0.8%, BHEL +3.0%, UPL +0.8% |
| TMPV | Automobile and Auto Components (6) | MARUTI 0.48 | MARUTI +0.8% |
| SWIGGY | Consumer Services (9) | KFINTECH 0.46, JIOFIN 0.45 | KFINTECH -0.9%, JIOFIN +0.9% |
| RVNL | Construction (11) | IRFC 0.77, HINDZINC 0.71, BDL 0.67, INOXWIND 0.64, SUZLON 0.61 | IRFC +0.8%, HINDZINC -0.6%, BDL +3.9%, INOXWIND +0.8%, SUZLON +0.7% |
| PAGEIND | Textiles (-) | ONGC 0.47 | ONGC -0.4% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIGREEN | 1274.8 | -4.0% | -1.1 | 13.9x | 0.00 | -11.2% | -1.8% | 3.7% | +23% short build-up | -0.2% | 2.4% | -22% | mixed 20d-down |
| BOSCHLTD | 53100.0 | +8.0% | +3.2 | 6.9x | 0.87 | +7.6% | +12.5% | 2.3% | +10% long build-up | -0.2% | 1.7% | -1% | up 20d-up |
| GODFRYPHLP | 1930.0 | +7.4% | +2.2 | 12.9x | 0.74 | +8.1% | +14.2% | 3.1% | +3% | -0.3% | 2.5% | -35% | mixed 20d-up |
| MANAPPURAM | 265.0 | -4.8% | -1.1 | 1.4x | 0.00 | -5.5% | -8.3% | 4.4% | -0% | -0.2% | 2.9% | -31% | down 20d-down |
| PIIND | 1629.0 | +1.4% | +0.5 | 8.3x | 0.55 | +2.0% | -22.4% | 2.7% | +14% long build-up | +0.1% | 2.1% | -53% | down |
| ICICIBANK | 1685.1 | +5.8% | +2.3 | 1.2x | 1.00 | +2.8% | +20.5% | 2.4% | +6% long build-up | -0.4% | 1.3% | +0% | up 20d-up |
| NTPC | 335.4 | +4.9% | +2.2 | 2.9x | 1.00 | +4.3% | +6.0% | 2.1% | +0% | -0.2% | 1.3% | -19% | up 20d-up |
| LUPIN | 2111.0 | +4.7% | +2.1 | 3.6x | 0.85 | +4.8% | +5.0% | 2.1% | +10% long build-up | -0.2% | 1.4% | -17% | mixed 20d-up |
| NHPC | 79.5 | +5.0% | +2.1 | 2.4x | 1.00 | +3.7% | +2.2% | 2.3% | +12% long build-up | -0.2% | 2.2% | -8% | up |
| ETERNAL | 381.8 | +5.2% | +1.8 | 1.5x | 1.00 | +4.9% | +11.1% | 2.8% | +1% | -0.3% | 1.6% | +0% | up 20d-up |
| ENRIN | 3332.1 | +7.4% | +1.8 | 4.1x | 0.87 | +13.2% | +18.9% | 3.9% | +10% long build-up | -0.1% | 2.6% | -16% | mixed 20d-up |
| TATACONSUM | 1112.2 | -3.7% | -1.6 | 4.0x | 0.00 | -3.8% | +8.4% | 2.5% | +10% short build-up | -0.2% | 2.1% | -13% | up |
| KARURVYSYA | 351.5 | -5.3% | -1.4 | 2.9x | 0.00 | -6.8% | -1.3% | 3.9% | +28% short build-up | -0.1% | 2.4% | -12% | mixed |
| HDFCAMC | 2592.3 | -4.2% | -1.4 | 1.8x | 0.00 | -3.9% | +12.2% | 3.2% | +10% short build-up | -0.3% | 1.9% | -11% | mixed |
| NAM-INDIA | 990.1 | -5.4% | -1.4 | 2.3x | 0.06 | -5.7% | +9.4% | 4.2% | +19% short build-up | -0.3% | 2.3% | -22% | mixed |
| PHOENIXLTD | 2331.6 | +4.6% | +1.3 | 3.0x | 1.00 | +2.0% | +19.1% | 3.3% | +7% long build-up | -0.3% | 1.9% | +0% | up 20d-up |
| HAVELLS | 1110.1 | -2.8% | -1.0 | 4.0x | 0.00 | -8.3% | +9.5% | 3.0% | +4% short build-up | -0.3% | 1.1% | -27% | mixed |
| LICI | 410.0 | +1.1% | +0.6 | 15.6x | 0.43 | -0.2% | +7.0% | 2.0% | +39% long build-up | -0.2% | 1.4% | -10% | up NR7 |
| COFORGE | 2099.9 | +1.4% | +0.3 | 10.9x | 1.00 | +0.6% | +2.7% | 4.1% | +52% long build-up | -0.1% | 2.3% | -4% | up |
| APARINDS | 14001.0 | -1.1% | -0.3 | 0.8x | 0.00 | -2.4% | -10.7% | 3.6% | +50% short build-up | +0.0% | 2.9% | -27% | down |
| ADANIENSOL | 1328.9 | -0.6% | -0.2 | 5.6x | 0.00 | -10.9% | -1.5% | 3.9% | +4% short build-up | -0.2% | 2.2% | -26% | mixed 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 53100.0 | +8.0% | +3.2 | 6.9x | 0.87 | +7.6% | +12.5% | 2.3% | +10% long build-up | -0.2% | 1.7% | -1% | up 20d-up |
| ICICIBANK | 1685.1 | +5.8% | +2.3 | 1.2x | 1.00 | +2.8% | +20.5% | 2.4% | +6% long build-up | -0.4% | 1.3% | +0% | up 20d-up |
| GODFRYPHLP | 1930.0 | +7.4% | +2.2 | 12.9x | 0.74 | +8.1% | +14.2% | 3.1% | +3% | -0.3% | 2.5% | -35% | mixed 20d-up |
| NTPC | 335.4 | +4.9% | +2.2 | 2.9x | 1.00 | +4.3% | +6.0% | 2.1% | +0% | -0.2% | 1.3% | -19% | up 20d-up |
| LUPIN | 2111.0 | +4.7% | +2.1 | 3.6x | 0.85 | +4.8% | +5.0% | 2.1% | +10% long build-up | -0.2% | 1.4% | -17% | mixed 20d-up |
| NHPC | 79.5 | +5.0% | +2.1 | 2.4x | 1.00 | +3.7% | +2.2% | 2.3% | +12% long build-up | -0.2% | 2.2% | -8% | up |
| MOTHERSON | 172.9 | +7.1% | +2.0 | 1.4x | 1.00 | +3.8% | +10.5% | 3.4% | +2% | -0.3% | - | -0% | up 20d-up |
| SHREECEM | 26185.0 | +4.1% | +1.9 | 1.8x | 1.00 | +2.8% | +13.9% | 2.1% | +3% | -0.3% | - | -7% | up 20d-up |
| SYRMA | 1610.9 | +7.2% | +1.9 | 1.6x | 1.00 | +6.3% | -0.9% | 3.6% | +2% | -0.0% | - | -12% | mixed |
| ETERNAL | 381.8 | +5.2% | +1.8 | 1.5x | 1.00 | +4.9% | +11.1% | 2.8% | +1% | -0.3% | 1.6% | +0% | up 20d-up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TATACONSUM | 1112.2 | -3.7% | -1.6 | 4.0x | 0.00 | -3.8% | +8.4% | 2.5% | +10% short build-up | -0.2% | 2.1% | -13% | up |
| KARURVYSYA | 351.5 | -5.3% | -1.4 | 2.9x | 0.00 | -6.8% | -1.3% | 3.9% | +28% short build-up | -0.1% | 2.4% | -12% | mixed |
| HDFCAMC | 2592.3 | -4.2% | -1.4 | 1.8x | 0.00 | -3.9% | +12.2% | 3.2% | +10% short build-up | -0.3% | 1.9% | -11% | mixed |
| NAM-INDIA | 990.1 | -5.4% | -1.4 | 2.3x | 0.06 | -5.7% | +9.4% | 4.2% | +19% short build-up | -0.3% | 2.3% | -22% | mixed |
| MANAPPURAM | 265.0 | -4.8% | -1.1 | 1.4x | 0.00 | -5.5% | -8.3% | 4.4% | -0% | -0.2% | 2.9% | -31% | down 20d-down |
| ADANIGREEN | 1274.8 | -4.0% | -1.1 | 13.9x | 0.00 | -11.2% | -1.8% | 3.7% | +23% short build-up | -0.2% | 2.4% | -22% | mixed 20d-down |
| HAVELLS | 1110.1 | -2.8% | -1.0 | 4.0x | 0.00 | -8.3% | +9.5% | 3.0% | +4% short build-up | -0.3% | 1.1% | -27% | mixed |
| GLENMARK | 2779.0 | -2.0% | -0.8 | 0.8x | 0.00 | +5.0% | +20.9% | 2.4% | +2% | -0.2% | - | -2% | up |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LICI | 410.0 | +1.1% | +0.6 | 15.6x | 0.43 | -0.2% | +7.0% | 2.0% | +39% long build-up | -0.2% | 1.4% | -10% | up NR7 |
| ADANIGREEN | 1274.8 | -4.0% | -1.1 | 13.9x | 0.00 | -11.2% | -1.8% | 3.7% | +23% short build-up | -0.2% | 2.4% | -22% | mixed 20d-down |
| GODFRYPHLP | 1930.0 | +7.4% | +2.2 | 12.9x | 0.74 | +8.1% | +14.2% | 3.1% | +3% | -0.3% | 2.5% | -35% | mixed 20d-up |
| COFORGE | 2099.9 | +1.4% | +0.3 | 10.9x | 1.00 | +0.6% | +2.7% | 4.1% | +52% long build-up | -0.1% | 2.3% | -4% | up |
| PIIND | 1629.0 | +1.4% | +0.5 | 8.3x | 0.55 | +2.0% | -22.4% | 2.7% | +14% long build-up | +0.1% | 2.1% | -53% | down |
| BOSCHLTD | 53100.0 | +8.0% | +3.2 | 6.9x | 0.87 | +7.6% | +12.5% | 2.3% | +10% long build-up | -0.2% | 1.7% | -1% | up 20d-up |
| ADANIENSOL | 1328.9 | -0.6% | -0.2 | 5.6x | 0.00 | -10.9% | -1.5% | 3.9% | +4% short build-up | -0.2% | 2.2% | -26% | mixed 20d-down |
| ENRIN | 3332.1 | +7.4% | +1.8 | 4.1x | 0.87 | +13.2% | +18.9% | 3.9% | +10% long build-up | -0.1% | 2.6% | -16% | mixed 20d-up |
| HAVELLS | 1110.1 | -2.8% | -1.0 | 4.0x | 0.00 | -8.3% | +9.5% | 3.0% | +4% short build-up | -0.3% | 1.1% | -27% | mixed |
| TATACONSUM | 1112.2 | -3.7% | -1.6 | 4.0x | 0.00 | -3.8% | +8.4% | 2.5% | +10% short build-up | -0.2% | 2.1% | -13% | up |
| JSWSTEEL | 1332.4 | +0.8% | +0.4 | 4.0x | 0.87 | -0.3% | +6.9% | 2.0% | +6% long build-up | -0.2% | - | -3% | mixed |
| ICICIGI | 1743.3 | +0.3% | +0.1 | 3.8x | 0.27 | +0.4% | +10.3% | 2.2% | -0% | -0.1% | - | -14% | up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GODFRYPHLP | 1930.0 | +7.4% | +2.2 | 12.9x | 0.74 | +8.1% | +14.2% | 3.1% | +3% | -0.3% | 2.5% | -35% | mixed 20d-up |
| BOSCHLTD | 53100.0 | +8.0% | +3.2 | 6.9x | 0.87 | +7.6% | +12.5% | 2.3% | +10% long build-up | -0.2% | 1.7% | -1% | up 20d-up |
| ENRIN | 3332.1 | +7.4% | +1.8 | 4.1x | 0.87 | +13.2% | +18.9% | 3.9% | +10% long build-up | -0.1% | 2.6% | -16% | mixed 20d-up |
| LUPIN | 2111.0 | +4.7% | +2.1 | 3.6x | 0.85 | +4.8% | +5.0% | 2.1% | +10% long build-up | -0.2% | 1.4% | -17% | mixed 20d-up |
| HAL | 5274.2 | +4.0% | +1.4 | 3.5x | 0.85 | +9.7% | +8.7% | 2.6% | +5% long build-up | -0.2% | - | -1% | up 20d-up |
| MANKIND | 2730.0 | +1.5% | +0.7 | 3.1x | 0.81 | +2.4% | +9.5% | 2.1% | +9% long build-up | -0.1% | - | -0% | up 20d-up |
| OBEROIRLTY | 1985.9 | +5.1% | +1.6 | 3.1x | 1.00 | +7.8% | +20.6% | 3.0% | +5% long build-up | -0.3% | - | -0% | up 20d-up |
| PHOENIXLTD | 2331.6 | +4.6% | +1.3 | 3.0x | 1.00 | +2.0% | +19.1% | 3.3% | +7% long build-up | -0.3% | 1.9% | +0% | up 20d-up |
| NTPC | 335.4 | +4.9% | +2.2 | 2.9x | 1.00 | +4.3% | +6.0% | 2.1% | +0% | -0.2% | 1.3% | -19% | up 20d-up |
| FORCEMOT | 21137.0 | +4.8% | +1.3 | 2.8x | 0.60 | +4.2% | +21.8% | 3.4% | +6% long build-up | -0.3% | - | -20% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIGREEN | 1274.8 | -4.0% | -1.1 | 13.9x | 0.00 | -11.2% | -1.8% | 3.7% | +23% short build-up | -0.2% | 2.4% | -22% | mixed 20d-down |
| ADANIENSOL | 1328.9 | -0.6% | -0.2 | 5.6x | 0.00 | -10.9% | -1.5% | 3.9% | +4% short build-up | -0.2% | 2.2% | -26% | mixed 20d-down |
| JSWENERGY | 478.2 | -1.4% | -0.6 | 1.8x | 0.00 | -6.9% | -4.4% | 2.6% | +2% | -0.1% | - | -23% | mixed 20d-down |
| MANAPPURAM | 265.0 | -4.8% | -1.1 | 1.4x | 0.00 | -5.5% | -8.3% | 4.4% | -0% | -0.2% | 2.9% | -31% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TECHM | 950.5 | +4.8% | +1.8 | 1.2x | 1.00 | +8.9% | +6.2% | 2.5% | +100% long build-up | -0.2% | - | +0% | up 20d-up |
| COFORGE | 2099.9 | +1.4% | +0.3 | 10.9x | 1.00 | +0.6% | +2.7% | 4.1% | +52% long build-up | -0.1% | 2.3% | -4% | up |
| ACUTAAS | 4085.0 | +0.2% | +0.1 | 1.7x | 0.50 | +6.6% | +2.0% | 3.7% | +51% long build-up | -0.1% | 3.1% | -2% | up |
| LICI | 410.0 | +1.1% | +0.6 | 15.6x | 0.43 | -0.2% | +7.0% | 2.0% | +39% long build-up | -0.2% | 1.4% | -10% | up NR7 |
| POWERGRID | 279.8 | +4.3% | +1.7 | 2.6x | 1.00 | +4.0% | +5.6% | 2.4% | +18% long build-up | -0.2% | - | -14% | up 20d-up |
| PIIND | 1629.0 | +1.4% | +0.5 | 8.3x | 0.55 | +2.0% | -22.4% | 2.7% | +14% long build-up | +0.1% | 2.1% | -53% | down |
| BAJAJ-AUTO | 10550.0 | +0.6% | +0.3 | 2.1x | 0.77 | -2.0% | +1.9% | 2.4% | +12% long build-up | -0.3% | - | -15% | mixed |
| NHPC | 79.5 | +5.0% | +2.1 | 2.4x | 1.00 | +3.7% | +2.2% | 2.3% | +12% long build-up | -0.2% | 2.2% | -8% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | 14001.0 | -1.1% | -0.3 | 0.8x | 0.00 | -2.4% | -10.7% | 3.6% | +50% short build-up | +0.0% | 2.9% | -27% | down |
| KARURVYSYA | 351.5 | -5.3% | -1.4 | 2.9x | 0.00 | -6.8% | -1.3% | 3.9% | +28% short build-up | -0.1% | 2.4% | -12% | mixed |
| ADANIGREEN | 1274.8 | -4.0% | -1.1 | 13.9x | 0.00 | -11.2% | -1.8% | 3.7% | +23% short build-up | -0.2% | 2.4% | -22% | mixed 20d-down |
| NAM-INDIA | 990.1 | -5.4% | -1.4 | 2.3x | 0.06 | -5.7% | +9.4% | 4.2% | +19% short build-up | -0.3% | 2.3% | -22% | mixed |
| KFINTECH | 980.0 | -0.9% | -0.3 | 1.1x | 0.18 | +4.8% | +15.2% | 3.2% | +13% short build-up | -0.2% | - | -12% | up |
| CUB | 230.0 | -1.3% | -0.3 | 1.5x | 0.02 | -7.6% | +7.4% | 4.0% | +12% short build-up | -0.2% | - | -9% | up |
| HDFCAMC | 2592.3 | -4.2% | -1.4 | 1.8x | 0.00 | -3.9% | +12.2% | 3.2% | +10% short build-up | -0.3% | 1.9% | -11% | mixed |
| MARICO | 915.7 | -0.7% | -0.4 | 1.9x | 0.00 | -0.1% | +14.5% | 1.9% | +10% short build-up | -0.2% | - | -2% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANGELONE | 385.5 | +2.5% | +0.6 | 2.0x | 0.32 | +10.7% | +36.6% | 4.4% | +4% long build-up | -0.3% | - | -3% | up 20d-up |
| KALYANKJIL | 660.6 | +0.2% | +0.0 | 0.3x | 0.32 | +3.4% | +32.7% | 5.4% | +2% | -0.2% | 2.7% | -9% | up NR7 |
| PRESTIGE | 1891.9 | +5.3% | +1.5 | 1.2x | 1.00 | +12.6% | +30.2% | 3.4% | +2% | -0.3% | - | +0% | up 20d-up |
| MOTILALOFS | 1219.2 | -0.2% | -0.1 | 0.8x | 0.05 | +1.1% | +29.4% | 3.7% | +3% short build-up | -0.3% | - | -5% | up |
| UNOMINDA | 1392.2 | +2.8% | +0.9 | 0.5x | 1.00 | +0.9% | +28.6% | 3.1% | +3% | -0.4% | - | -1% | up |
| MCX | 4100.7 | +5.2% | +1.4 | 1.1x | 1.00 | +16.0% | +28.6% | 3.4% | +3% | -0.2% | - | +0% | up 20d-up |
| 360ONE | 1250.0 | +1.6% | +0.6 | 1.2x | 1.00 | +3.5% | +26.9% | 2.7% | +10% long build-up | -0.3% | - | +0% | up 20d-up NR7 |
| HDFCBANK | 874.3 | +2.0% | +0.8 | 1.0x | 1.00 | +3.4% | +26.2% | 2.4% | +1% | -0.3% | - | -14% | up 20d-up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1603.8 | +6.2% | +0.9 | 2.5x | 1.00 | -24.4% | -25.9% | 6.9% | -2% | -0.3% | - | -31% | down |
| PIIND | 1629.0 | +1.4% | +0.5 | 8.3x | 0.55 | +2.0% | -22.4% | 2.7% | +14% long build-up | +0.1% | 2.1% | -53% | down |
| KAYNES | 2736.5 | +0.4% | +0.1 | 0.4x | 0.45 | -6.0% | -12.6% | 5.1% | +2% | -0.1% | - | -54% | down NR7 |
| PAGEIND | 30740.0 | -0.4% | -0.1 | 0.8x | 0.00 | -0.9% | -10.9% | 3.7% | +1% | -0.2% | 1.6% | -30% | down NR7 |
| APARINDS | 14001.0 | -1.1% | -0.3 | 0.8x | 0.00 | -2.4% | -10.7% | 3.6% | +50% short build-up | +0.0% | 2.9% | -27% | down |
| MANAPPURAM | 265.0 | -4.8% | -1.1 | 1.4x | 0.00 | -5.5% | -8.3% | 4.4% | -0% | -0.2% | 2.9% | -31% | down 20d-down |
| TATAPOWER | 323.1 | +0.9% | +0.3 | 0.9x | 0.61 | -4.9% | -6.4% | 2.6% | +2% | -0.1% | - | -31% | down |
| ZYDUSLIFE | 1177.4 | +1.8% | +0.7 | 1.5x | 0.63 | -1.9% | -5.5% | 2.4% | +0% | -0.1% | - | -7% | mixed |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 360ONE | 1250.0 | +1.6% | +0.6 | 1.2x | 1.00 | +3.5% | +26.9% | 2.7% | +10% long build-up | -0.3% | - | +0% | up 20d-up NR7 |
| DIVISLAB | 12158.5 | +5.2% | +1.7 | 1.2x | 1.00 | +8.8% | +24.3% | 2.9% | +3% long build-up | -0.2% | - | +0% | up 20d-up |
| ETERNAL | 381.8 | +5.2% | +1.8 | 1.5x | 1.00 | +4.9% | +11.1% | 2.8% | +1% | -0.3% | 1.6% | +0% | up 20d-up |
| FEDERALBNK | 377.6 | +4.9% | +1.7 | 2.5x | 1.00 | +1.1% | +11.2% | 2.7% | +8% long build-up | -0.1% | - | +0% | up 20d-up |
| ICICIBANK | 1685.1 | +5.8% | +2.3 | 1.2x | 1.00 | +2.8% | +20.5% | 2.4% | +6% long build-up | -0.4% | 1.3% | +0% | up 20d-up |
| LAURUSLABS | 2573.7 | +2.8% | +0.8 | 0.9x | 1.00 | +12.2% | +7.0% | 3.4% | -0% | -0.1% | - | +0% | up 20d-up |
| MCX | 4100.7 | +5.2% | +1.4 | 1.1x | 1.00 | +16.0% | +28.6% | 3.4% | +3% | -0.2% | - | +0% | up 20d-up |
| PHOENIXLTD | 2331.6 | +4.6% | +1.3 | 3.0x | 1.00 | +2.0% | +19.1% | 3.3% | +7% long build-up | -0.3% | 1.9% | +0% | up 20d-up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

# F&O momentum data for 2026-12-23

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-22).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25465.2, last day -0.38%, 5 days -1.68%. Regime: **drift** (10-day efficiency 0.43, against 20/50-day averages: mixed).
- India VIX: 13.38.
- Momentum crash risk: **normal** (Nifty -2.6% from its 20-day high, above its 50-day average; VIX 0.88 times its 60-day median).
- Expected index gap: +0.30% (GIFT Nifty 25560.5 against the Nifty futures close 25484.7; GIFT's own change -0.31%). An estimate, not the open.
- Overnight: brent +3.14%, nasdaq -1.05%, spx -0.45%, usdinr +0.45%.
- Flows (units as Upstox reports them): FII cash net -2534 (2026-12-22); DII cash net +3331 (2026-12-22); FII index futures 23% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank -0.3% / -2.1%, Financials -0.7% / -2.1%, IT +0.1% / -3.2%, Auto -0.5% / -2.8%, Pharma +0.8% / +1.5%, Metal -0.3% / -1.9%, FMCG -0.6% / -0.6%, Energy -0.5% / -0.6%, Realty -0.5% / -3.1%.

## What past gaps did next (all F&O stocks, about one year, 20979 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5169 | 50% | 64% | +0.03% |
| down 1-2% | 2688 | 52% | 41% | +0.18% |
| down 2-4% | 939 | 43% | 28% | -0.29% |
| down 4+% | 195 | 35% | 14% | -0.66% |
| up 0.5-1% | 7234 | 46% | 70% | -0.03% |
| up 1-2% | 3399 | 50% | 46% | +0.06% |
| up 2-4% | 1029 | 53% | 24% | +0.22% |
| up 4+% | 326 | 40% | 9% | -0.47% |

Futures open interest source: end-of-day snapshot of 2026-12-22.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | UP | 100 | tight base | yes | 12924.0 | 13067.6 | 12333.0 | 14536.8 | 2.6 | -1% | +0.0% | 0.94 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 966.0 | 1016.0 | 961.4 | 1125.2 | 2.1 | -5% | -3.3% | 0.86 | 2026-12-29 |
| ACUTAAS | UP | 98 | tight base | yes | 4443.5 | 4480.7 | 4145.6 | 5150.9 | 2.6 | -1% | +6.1% | 1.67 | 2026-12-29 |
| NAVINFLUOR | UP | 97 | tight base | yes | 11636.0 | 12121.9 | 11307.0 | 13751.8 | 2.6 | -4% | -1.2% | 0.84 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1962.1 | 1982.5 | 1855.4 | 2236.6 | 2.8 | -1% | +2.4% | 0.78 | 2026-12-29 |
| MCX | UP | 96 | tight base | no | 4000.0 | 4191.9 | 3915.0 | 4745.8 | 2.1 | -4% | +0.9% | 0.72 | 2026-12-29 |
| KALYANKJIL | UP | 95 | tight base | no | 701.0 | 736.8 | 660.5 | 889.4 | 2.7 | -4% | -0.8% | 0.82 | 2026-12-29 |
| BOSCHLTD | UP | 94 | tight base | no | 2735.0 | 2977.6 | 2735.0 | 3462.7 | 3.2 | -8% | -5.7% | - | - |
| NYKAA | UP | 94 | tight base | no | 382.0 | 388.1 | 364.9 | 434.4 | 2.2 | -1% | +1.4% | 0.83 | 2026-12-29 |
| COFORGE | UP | 93 | tight base | yes | 2309.7 | 2346.2 | 2203.1 | 2632.4 | 2.3 | -1% | +1.0% | 0.64 | 2026-12-29 |
| MOTILALOFS | UP | 92 | tight base | no | 1299.7 | 1334.4 | 1220.6 | 1562.0 | 2.6 | -2% | -0.4% | 1.12 | 2026-12-29 |
| KOTAKBANK | UP | 92 | tight base | yes | 514.2 | 528.6 | 504.5 | 576.8 | 2.2 | -4% | -0.4% | 0.78 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | no | 49.6 | 47.5 | 52.6 | 37.2 | 2.7 | -62% | -1.1% | 2.10 | 2026-12-29 |
| TATAPOWER | DOWN | 7 | tight base | yes | 322.6 | 320.5 | 330.8 | 299.9 | 2.1 | -31% | -0.7% | 1.02 | 2026-12-29 |
| NMDC | DOWN | 8 | tight base | yes | 65.0 | 64.4 | 68.0 | 57.1 | 3.4 | -33% | -1.6% | 1.06 | 2026-12-29 |
| KEI | DOWN | 12 | tight base | yes | 3630.0 | 3572.9 | 3937.9 | 2843.0 | 3.0 | -38% | -3.1% | 0.81 | 2026-12-29 |
| CONCOR | DOWN | 18 | tight base | no | 405.8 | 393.0 | 411.1 | 356.8 | 2.1 | -25% | +1.6% | 1.33 | 2026-12-29 |
| KAYNES | DOWN | 19 | tight base | yes | 2588.0 | 2556.8 | 2766.8 | 2136.7 | 2.6 | -43% | -1.3% | 0.88 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | -0.2% | +1.9% | +8.4% | 71% |
| 2 | Consumer Services | 9 | -1.4% | -2.4% | +1.1% | 33% |
| 3 | Information Technology | 13 | -0.2% | -2.5% | +0.6% | 15% |
| 4 | Chemicals | 7 | -1.9% | -4.0% | -0.1% | 0% |
| 5 | Capital Goods | 27 | -1.4% | -0.4% | -0.5% | 44% |
| 6 | Automobile and Auto Components | 16 | -0.2% | -3.5% | -1.5% | 12% |
| 7 | Oil Gas & Consumable Fuels | 9 | +0.1% | -0.7% | -2.1% | 22% |
| 8 | Construction | 3 | -0.7% | -1.2% | -2.4% | 0% |
| 9 | Realty | 6 | -0.5% | -4.1% | -2.5% | 17% |
| 10 | Metals & Mining | 10 | -0.6% | -1.1% | -3.0% | 20% |
| 11 | Fast Moving Consumer Goods | 14 | -0.6% | -1.9% | -3.3% | 21% |
| 12 | Power | 8 | -0.3% | -1.6% | -3.3% | 25% |
| 13 | Financial Services | 55 | -1.0% | -2.8% | -4.4% | 11% |
| 14 | Consumer Durables | 10 | -0.3% | -2.8% | -4.8% | 20% |
| 15 | Services | 5 | -1.2% | -3.5% | -5.5% | 20% |
| 16 | Telecommunication | 3 | -1.3% | -4.3% | -7.0% | 0% |
| 17 | Construction Materials | 4 | -0.7% | -4.6% | -9.6% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.55, AUROPHARMA 0.46 | DIVISLAB +2.6%, AUROPHARMA +1.2% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.47 | COCHINSHIP -0.5% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.55, AUROPHARMA 0.48, MANKIND 0.46 | LAURUSLABS +6.3%, AUROPHARMA +1.2%, MANKIND -0.2% |
| WAAREEENER | Capital Goods (5) | PREMIERENE 0.67 | PREMIERENE +0.6% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.48, MANKIND 0.47 | SONACOMS -1.9%, MANKIND -0.2% |
| CUB | Financial Services (13) | BANKINDIA 0.52, INDIANB 0.51, KARURVYSYA 0.49, UNIONBANK 0.46, LICI 0.45 | BANKINDIA +1.2%, INDIANB +1.0%, KARURVYSYA -2.2%, UNIONBANK -0.7%, LICI +0.9% |
| SRF | Chemicals (4) | POLYCAB 0.48, GVT&D 0.48, SOLARINDS 0.46, BHARATFORG 0.45 | POLYCAB -1.2%, GVT&D -2.4%, SOLARINDS -0.7%, BHARATFORG +0.0% |
| COLPAL | Fast Moving Consumer Goods (11) | BRITANNIA 0.62, DABUR 0.61, BLUESTARCO 0.52, HINDUNILVR 0.51, RECLTD 0.48 | BRITANNIA -1.5%, DABUR -2.5%, BLUESTARCO +0.5%, HINDUNILVR -1.1%, RECLTD -0.4% |
| ADANIGREEN | Power (12) | ADANIENSOL 0.70, ADANIPOWER 0.53, MANAPPURAM 0.51, ADANIENT 0.50, NBCC 0.48 | ADANIENSOL -0.3%, ADANIPOWER -0.0%, MANAPPURAM -3.2%, ADANIENT +0.1%, NBCC -0.7% |
| LICHSGFIN | Financial Services (13) | PNBHOUSING 0.52 | PNBHOUSING -1.7% |
| SUZLON | Capital Goods (5) | INOXWIND 0.66, RVNL 0.65, IRFC 0.61, BHEL 0.59, UPL 0.57 | INOXWIND +2.5%, RVNL -0.2%, IRFC -0.0%, BHEL -1.1%, UPL -1.9% |
| JIOFIN | Financial Services (13) | INOXWIND 0.65, NBCC 0.60, DELHIVERY 0.53, RVNL 0.52, UNOMINDA 0.52 | INOXWIND +2.5%, NBCC -0.7%, DELHIVERY -1.2%, RVNL -0.2%, UNOMINDA +0.2% |
| ICICILIFE | Financial Services (13) | HDFCLIFE 0.57 | HDFCLIFE -0.5% |
| APARINDS | Capital Goods (5) | ASTRAL 0.57, CGPOWER 0.48, ENRIN 0.48, IDEA 0.47, GVT&D 0.46 | ASTRAL -2.6%, CGPOWER -1.6%, ENRIN -3.0%, IDEA -1.3%, GVT&D -2.4% |
| ASHOKLEY | Capital Goods (5) | - | - |
| FORCEMOT | Automobile and Auto Components (6) | NAVINFLUOR 0.47, ABB 0.45 | NAVINFLUOR -0.8%, ABB -0.3% |
| HAL | Capital Goods (5) | BDL 0.64, ABB 0.60, SOLARINDS 0.57, GODFRYPHLP 0.49, MAZDOCK 0.49 | BDL -0.2%, ABB -0.3%, SOLARINDS -0.7%, GODFRYPHLP -0.9%, MAZDOCK +0.7% |
| AMBUJACEM | Construction Materials (17) | SHREECEM 0.55, ULTRACEMCO 0.53 | SHREECEM -1.2%, ULTRACEMCO +0.5% |
| SONACOMS | Automobile and Auto Components (6) | MOTHERSON 0.52, PGEL 0.51, ACUTAAS 0.48, MANKIND 0.47, ATHERENERG 0.46 | MOTHERSON -0.3%, PGEL +0.2%, ACUTAAS +2.0%, MANKIND -0.2%, ATHERENERG -2.0% |
| NAVINFLUOR | Chemicals (4) | FORCEMOT 0.47 | FORCEMOT +1.4% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, LAURUSLABS 0.46, SONACOMS 0.46 | DIVISLAB +2.6%, LAURUSLABS +6.3%, SONACOMS -1.9% |
| MCX | Financial Services (13) | ANGELONE 0.48, BSE 0.47 | ANGELONE -4.8%, BSE -0.1% |
| KALYANKJIL | Consumer Durables (14) | HINDZINC 0.46 | HINDZINC -2.0% |
| BOSCHLTD | Automobile and Auto Components (6) | MOTHERSON 0.51, TIINDIA 0.48, SYRMA 0.47, LICI 0.47, SONACOMS 0.46 | MOTHERSON -0.3%, TIINDIA -2.3%, SYRMA +1.6%, LICI +0.9%, SONACOMS -1.9% |
| NYKAA | Consumer Services (2) | - | - |
| COFORGE | Information Technology (3) | PERSISTENT 0.71, MPHASIS 0.48 | PERSISTENT -0.1%, MPHASIS -1.4% |
| MOTILALOFS | Financial Services (13) | NAM-INDIA 0.60, 360ONE 0.60, CAMS 0.59, ANGELONE 0.50, DELHIVERY 0.47 | NAM-INDIA -3.0%, 360ONE -1.5%, CAMS -3.1%, ANGELONE -4.8%, DELHIVERY -1.2% |
| KOTAKBANK | Financial Services (13) | - | - |
| INOXWIND | Capital Goods (5) | NBCC 0.67, SUZLON 0.66, COCHINSHIP 0.66, RVNL 0.66, JIOFIN 0.65 | NBCC -0.7%, SUZLON -3.0%, COCHINSHIP -0.5%, RVNL -0.2%, JIOFIN -1.3% |
| TATAPOWER | Power (12) | NBCC 0.54, JSWENERGY 0.53, RVNL 0.47, IRFC 0.46 | NBCC -0.7%, JSWENERGY -0.7%, RVNL -0.2%, IRFC -0.0% |
| NMDC | Metals & Mining (10) | JINDALSTEL 0.56, DATAPATTNS 0.53, HINDALCO 0.52, SAIL 0.50, NATIONALUM 0.46 | JINDALSTEL +0.5%, DATAPATTNS +1.5%, HINDALCO +0.2%, SAIL -0.3%, NATIONALUM -1.7% |
| KEI | Capital Goods (5) | POLYCAB 0.74, MAZDOCK 0.51, MUTHOOTFIN 0.51, ENRIN 0.46, MANAPPURAM 0.46 | POLYCAB -1.2%, MAZDOCK +0.7%, MUTHOOTFIN -1.6%, ENRIN -3.0%, MANAPPURAM -3.2% |
| CONCOR | Services (15) | NBCC 0.56, RVNL 0.52, DATAPATTNS 0.50, GODFRYPHLP 0.50, IRFC 0.49 | NBCC -0.7%, RVNL -0.2%, DATAPATTNS +1.5%, GODFRYPHLP -0.9%, IRFC -0.0% |
| KAYNES | Capital Goods (5) | SAIL 0.52, JINDALSTEL 0.46 | SAIL -0.3%, JINDALSTEL +0.5% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| GLENMARK | 3330.8 | +1.2% | +0.4 | 1.5x | 0.71 | +8.0% | +25.4% | 3.3% | +10% long build-up | +0.1% | 2.1% | -1% | up 20d-up |
| DIVISLAB | 12924.0 | +2.6% | +1.1 | 1.0x | 0.91 | +0.0% | +15.4% | 2.2% | +8% long build-up | +0.2% | 1.8% | -1% | up |
| WAAREEENER | 1923.5 | -3.8% | -0.9 | 4.2x | 0.27 | -18.0% | -19.5% | 4.2% | -2% | +0.3% | 2.1% | -46% | down 20d-down |
| ACUTAAS | 4443.5 | +2.0% | +0.7 | 2.0x | 0.90 | +6.1% | +14.7% | 3.0% | +4% long build-up | +0.1% | 2.5% | -1% | up 20d-up |
| CUB | 193.8 | +0.4% | +0.1 | 2.6x | 0.37 | -4.1% | -21.1% | 5.6% | +7% long build-up | +0.2% | 2.6% | -24% | down |
| SRF | 2525.0 | -4.4% | -1.6 | 2.1x | 0.30 | -5.4% | +0.4% | 2.9% | -1% | +0.1% | 1.6% | -20% | mixed |
| COLPAL | 1624.0 | -3.6% | -1.6 | 1.4x | 0.26 | -5.4% | -7.5% | 2.4% | +0% | +0.3% | 1.4% | -29% | mixed 20d-down |
| ADANIGREEN | 1053.9 | -3.7% | -1.2 | 0.7x | 0.11 | -8.1% | -24.2% | 3.2% | -3% | +0.3% | 2.2% | -35% | down 20d-down |
| LICHSGFIN | 529.8 | -3.6% | -1.1 | 0.6x | 0.00 | -6.4% | -12.6% | 3.3% | +7% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| SUZLON | 31.0 | -3.0% | -1.0 | 2.1x | 0.34 | -8.5% | -13.5% | 3.0% | -1% | +0.3% | 2.0% | -49% | down 20d-down |
| JIOFIN | 201.8 | -1.3% | -0.7 | 2.0x | 0.29 | -5.0% | -8.2% | 1.9% | +1% | +0.3% | 1.5% | -34% | down 20d-down |
| ICICILIFE | 447.0 | -1.7% | -0.7 | 1.9x | 0.12 | -3.6% | -3.9% | 2.7% | +1% | +0.2% | 1.5% | -37% | mixed 20d-down |
| APARINDS | 15200.0 | -2.8% | -0.6 | 3.4x | 0.62 | +1.0% | +7.2% | 4.6% | +11% short build-up | -0.1% | 2.5% | -21% | mixed |
| ASHOKLEY | 142.0 | -1.4% | -0.6 | 2.0x | 0.43 | -6.5% | -10.5% | 2.4% | +1% | +0.4% | 1.6% | -34% | down 20d-down |
| FORCEMOT | 26320.0 | +1.4% | +0.3 | 1.2x | 0.67 | +2.2% | +31.0% | 3.8% | +1% | +0.2% | 1.9% | -2% | up 20d-up |
| HAL | 5750.0 | -0.2% | -0.1 | 0.8x | 0.59 | +4.4% | +20.3% | 2.6% | +7% short build-up | +0.1% | 1.4% | -4% | up |
| AMBUJACEM | 323.7 | -0.2% | -0.1 | 1.7x | 0.76 | -9.7% | -17.4% | 3.0% | -0% | +0.4% | 7.7% | -44% | down 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| DIVISLAB | 12924.0 | +2.6% | +1.1 | 1.0x | 0.91 | +0.0% | +15.4% | 2.2% | +8% long build-up | +0.2% | 1.8% | -1% | up |
| NHPC | 77.1 | +1.9% | +1.1 | 1.1x | 0.95 | +1.2% | +2.3% | 1.8% | -2% | +0.2% | - | -11% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SRF | 2525.0 | -4.4% | -1.6 | 2.1x | 0.30 | -5.4% | +0.4% | 2.9% | -1% | +0.1% | 1.6% | -20% | mixed |
| COLPAL | 1624.0 | -3.6% | -1.6 | 1.4x | 0.26 | -5.4% | -7.5% | 2.4% | +0% | +0.3% | 1.4% | -29% | mixed 20d-down |
| ANGELONE | 378.3 | -4.8% | -1.3 | 0.7x | 0.07 | -5.9% | +12.3% | 3.9% | +1% | +0.3% | - | -8% | mixed |
| ASIANPAINT | 2485.0 | -2.5% | -1.3 | 0.6x | 0.04 | -4.8% | -3.7% | 2.0% | +1% | +0.2% | - | -15% | mixed 20d-down |
| ASTRAL | 1170.8 | -2.6% | -1.3 | 0.8x | 0.27 | -4.6% | -4.4% | 2.1% | +0% | +0.1% | - | -34% | down 20d-down |
| BOSCHLTD | 2735.0 | -3.4% | -1.2 | 1.7x | 0.00 | -5.7% | +12.1% | 2.8% | +4% short build-up | +0.3% | - | -8% | mixed |
| ADANIGREEN | 1053.9 | -3.7% | -1.2 | 0.7x | 0.11 | -8.1% | -24.2% | 3.2% | -3% | +0.3% | 2.2% | -35% | down 20d-down |
| OIL | 415.5 | -2.4% | -1.1 | 1.6x | 0.22 | -1.7% | -1.7% | 2.1% | -1% | +0.1% | - | -22% | down |
| CAMS | 720.3 | -3.1% | -1.1 | 0.8x | 0.10 | -4.0% | -0.3% | 2.9% | +1% | +0.3% | - | -15% | mixed |
| LICHSGFIN | 529.8 | -3.6% | -1.1 | 0.6x | 0.00 | -6.4% | -12.6% | 3.3% | +7% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WAAREEENER | 1923.5 | -3.8% | -0.9 | 4.2x | 0.27 | -18.0% | -19.5% | 4.2% | -2% | +0.3% | 2.1% | -46% | down 20d-down |
| APARINDS | 15200.0 | -2.8% | -0.6 | 3.4x | 0.62 | +1.0% | +7.2% | 4.6% | +11% short build-up | -0.1% | 2.5% | -21% | mixed |
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| CUB | 193.8 | +0.4% | +0.1 | 2.6x | 0.37 | -4.1% | -21.1% | 5.6% | +7% long build-up | +0.2% | 2.6% | -24% | down |
| GODREJCP | 873.5 | -0.3% | -0.1 | 2.2x | 0.70 | -3.2% | -4.3% | 2.7% | +5% short build-up | +0.2% | - | -31% | mixed |
| SRF | 2525.0 | -4.4% | -1.6 | 2.1x | 0.30 | -5.4% | +0.4% | 2.9% | -1% | +0.1% | 1.6% | -20% | mixed |
| SUZLON | 31.0 | -3.0% | -1.0 | 2.1x | 0.34 | -8.5% | -13.5% | 3.0% | -1% | +0.3% | 2.0% | -49% | down 20d-down |
| JIOFIN | 201.8 | -1.3% | -0.7 | 2.0x | 0.29 | -5.0% | -8.2% | 1.9% | +1% | +0.3% | 1.5% | -34% | down 20d-down |
| ACUTAAS | 4443.5 | +2.0% | +0.7 | 2.0x | 0.90 | +6.1% | +14.7% | 3.0% | +4% long build-up | +0.1% | 2.5% | -1% | up 20d-up |
| ASHOKLEY | 142.0 | -1.4% | -0.6 | 2.0x | 0.43 | -6.5% | -10.5% | 2.4% | +1% | +0.4% | 1.6% | -34% | down 20d-down |
| ICICILIFE | 447.0 | -1.7% | -0.7 | 1.9x | 0.12 | -3.6% | -3.9% | 2.7% | +1% | +0.2% | 1.5% | -37% | mixed 20d-down |
| VMM | 82.3 | -3.5% | -0.9 | 1.8x | 0.21 | +3.8% | -12.9% | 4.0% | -2% | +0.3% | - | -41% | down |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| ACUTAAS | 4443.5 | +2.0% | +0.7 | 2.0x | 0.90 | +6.1% | +14.7% | 3.0% | +4% long build-up | +0.1% | 2.5% | -1% | up 20d-up |
| GLENMARK | 3330.8 | +1.2% | +0.4 | 1.5x | 0.71 | +8.0% | +25.4% | 3.3% | +10% long build-up | +0.1% | 2.1% | -1% | up 20d-up |
| FORCEMOT | 26320.0 | +1.4% | +0.3 | 1.2x | 0.67 | +2.2% | +31.0% | 3.8% | +1% | +0.2% | 1.9% | -2% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WAAREEENER | 1923.5 | -3.8% | -0.9 | 4.2x | 0.27 | -18.0% | -19.5% | 4.2% | -2% | +0.3% | 2.1% | -46% | down 20d-down |
| SUZLON | 31.0 | -3.0% | -1.0 | 2.1x | 0.34 | -8.5% | -13.5% | 3.0% | -1% | +0.3% | 2.0% | -49% | down 20d-down |
| JIOFIN | 201.8 | -1.3% | -0.7 | 2.0x | 0.29 | -5.0% | -8.2% | 1.9% | +1% | +0.3% | 1.5% | -34% | down 20d-down |
| ASHOKLEY | 142.0 | -1.4% | -0.6 | 2.0x | 0.43 | -6.5% | -10.5% | 2.4% | +1% | +0.4% | 1.6% | -34% | down 20d-down |
| ICICILIFE | 447.0 | -1.7% | -0.7 | 1.9x | 0.12 | -3.6% | -3.9% | 2.7% | +1% | +0.2% | 1.5% | -37% | mixed 20d-down |
| AMBUJACEM | 323.7 | -0.2% | -0.1 | 1.7x | 0.76 | -9.7% | -17.4% | 3.0% | -0% | +0.4% | 7.7% | -44% | down 20d-down |
| PFC | 302.5 | -1.9% | -1.0 | 1.6x | 0.37 | -4.3% | -6.7% | 1.9% | -0% | +0.3% | - | -38% | down 20d-down |
| BANDHANBNK | 149.5 | -2.2% | -0.7 | 1.4x | 0.56 | -3.3% | -13.3% | 3.4% | -1% | +0.4% | - | -32% | down 20d-down |
| COLPAL | 1624.0 | -3.6% | -1.6 | 1.4x | 0.26 | -5.4% | -7.5% | 2.4% | +0% | +0.3% | 1.4% | -29% | mixed 20d-down |
| SHREECEM | 22175.0 | -1.2% | -0.5 | 1.3x | 0.24 | -6.6% | -11.8% | 2.5% | -4% long unwinding | +0.3% | - | -21% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ITC | 301.9 | +0.3% | +0.2 | 0.5x | 0.77 | +0.9% | +0.3% | 1.9% | +11% long build-up | +0.3% | - | -26% | mixed |
| GLENMARK | 3330.8 | +1.2% | +0.4 | 1.5x | 0.71 | +8.0% | +25.4% | 3.3% | +10% long build-up | +0.1% | 2.1% | -1% | up 20d-up |
| VOLTAS | 1194.0 | +1.5% | +0.5 | 1.3x | 0.68 | -3.3% | -2.0% | 3.0% | +9% long build-up | +0.2% | - | -25% | mixed |
| DIVISLAB | 12924.0 | +2.6% | +1.1 | 1.0x | 0.91 | +0.0% | +15.4% | 2.2% | +8% long build-up | +0.2% | 1.8% | -1% | up |
| IDFCFIRSTB | 81.0 | +0.9% | +0.3 | 0.7x | 0.93 | -1.5% | -5.2% | 3.1% | +7% long build-up | +0.3% | - | -10% | mixed |
| CUB | 193.8 | +0.4% | +0.1 | 2.6x | 0.37 | -4.1% | -21.1% | 5.6% | +7% long build-up | +0.2% | 2.6% | -24% | down |
| BANKBARODA | 290.3 | +0.5% | +0.1 | 1.2x | 1.00 | -2.1% | +5.3% | 3.2% | +6% long build-up | +0.3% | - | -11% | up |
| TITAN | 4800.0 | +1.2% | +0.5 | 1.2x | 0.97 | +0.3% | +2.6% | 2.4% | +6% long build-up | +0.2% | - | -7% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SBICARD | 534.9 | -2.3% | -1.0 | 1.2x | 0.17 | -4.7% | -7.0% | 2.4% | +11% short build-up | +0.4% | - | -41% | mixed 20d-down |
| APARINDS | 15200.0 | -2.8% | -0.6 | 3.4x | 0.62 | +1.0% | +7.2% | 4.6% | +11% short build-up | -0.1% | 2.5% | -21% | mixed |
| BAJAJFINSV | 1817.0 | -1.0% | -0.5 | 0.5x | 0.37 | -4.3% | -3.4% | 2.2% | +11% short build-up | +0.3% | - | -14% | mixed |
| BAJFINANCE | 1067.7 | -1.6% | -0.6 | 0.5x | 0.34 | -2.5% | -2.5% | 2.6% | +10% short build-up | +0.4% | - | -9% | mixed |
| CUMMINSIND | 4258.0 | -1.7% | -0.7 | 0.6x | 0.46 | -1.3% | +5.1% | 2.4% | +8% short build-up | -0.1% | - | -30% | down |
| LICHSGFIN | 529.8 | -3.6% | -1.1 | 0.6x | 0.00 | -6.4% | -12.6% | 3.3% | +7% short build-up | +0.1% | 1.6% | -15% | mixed 20d-down |
| HAL | 5750.0 | -0.2% | -0.1 | 0.8x | 0.59 | +4.4% | +20.3% | 2.6% | +7% short build-up | +0.1% | 1.4% | -4% | up |
| SONACOMS | 966.0 | -1.9% | -0.7 | 0.7x | 0.18 | -3.3% | +9.0% | 2.7% | +7% short build-up | +0.1% | 1.5% | -5% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 26320.0 | +1.4% | +0.3 | 1.2x | 0.67 | +2.2% | +31.0% | 3.8% | +1% | +0.2% | 1.9% | -2% | up 20d-up |
| GLENMARK | 3330.8 | +1.2% | +0.4 | 1.5x | 0.71 | +8.0% | +25.4% | 3.3% | +10% long build-up | +0.1% | 2.1% | -1% | up 20d-up |
| DATAPATTNS | 5270.0 | +1.5% | +0.3 | 1.0x | 0.73 | +13.5% | +24.7% | 4.2% | -4% short covering | -0.1% | - | -1% | up |
| BIOCON | 432.2 | -0.6% | -0.2 | 1.4x | 0.44 | +2.7% | +21.2% | 2.5% | -2% | +0.2% | - | -3% | up |
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| HAL | 5750.0 | -0.2% | -0.1 | 0.8x | 0.59 | +4.4% | +20.3% | 2.6% | +7% short build-up | +0.1% | 1.4% | -4% | up |
| SWIGGY | 206.6 | -3.0% | -0.5 | 0.5x | 0.29 | -4.4% | +16.7% | 6.4% | +3% short build-up | +0.3% | - | -51% | mixed |
| SUNPHARMA | 2150.0 | -0.5% | -0.2 | 0.6x | 0.65 | +5.3% | +15.6% | 2.1% | -2% | +0.2% | - | -1% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 300.8 | -1.7% | -0.3 | 0.6x | 0.31 | -8.7% | -26.1% | 6.8% | -2% | +0.2% | - | -48% | down |
| ADANIGREEN | 1053.9 | -3.7% | -1.2 | 0.7x | 0.11 | -8.1% | -24.2% | 3.2% | -3% | +0.3% | 2.2% | -35% | down 20d-down |
| CUB | 193.8 | +0.4% | +0.1 | 2.6x | 0.37 | -4.1% | -21.1% | 5.6% | +7% long build-up | +0.2% | 2.6% | -24% | down |
| KARURVYSYA | 308.0 | -2.2% | -0.5 | 1.0x | 0.34 | -4.2% | -19.8% | 4.9% | +1% | +0.1% | - | -23% | down 20d-down |
| WAAREEENER | 1923.5 | -3.8% | -0.9 | 4.2x | 0.27 | -18.0% | -19.5% | 4.2% | -2% | +0.3% | 2.1% | -46% | down 20d-down |
| PIIND | 1270.0 | -3.9% | -0.8 | 0.5x | 0.00 | -6.9% | -19.2% | 4.8% | -1% | -0.1% | - | -63% | down 20d-down |
| AMBUJACEM | 323.7 | -0.2% | -0.1 | 1.7x | 0.76 | -9.7% | -17.4% | 3.0% | -0% | +0.4% | 7.7% | -44% | down 20d-down |
| UJJIVANSFB | 50.1 | -1.3% | -0.3 | 0.7x | 0.50 | -4.1% | -17.2% | 4.0% | -2% | +0.2% | - | -32% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | 2860.0 | +6.3% | +1.9 | 2.7x | 1.00 | +1.2% | +20.6% | 3.0% | -5% short covering | +0.1% | 1.8% | +0% | up 20d-up |
| ACUTAAS | 4443.5 | +2.0% | +0.7 | 2.0x | 0.90 | +6.1% | +14.7% | 3.0% | +4% long build-up | +0.1% | 2.5% | -1% | up 20d-up |
| GLENMARK | 3330.8 | +1.2% | +0.4 | 1.5x | 0.71 | +8.0% | +25.4% | 3.3% | +10% long build-up | +0.1% | 2.1% | -1% | up 20d-up |
| AUROPHARMA | 1962.1 | +1.2% | +0.5 | 0.7x | 0.82 | +2.4% | +9.2% | 2.3% | +1% | +0.2% | 1.2% | -1% | up |
| DIVISLAB | 12924.0 | +2.6% | +1.1 | 1.0x | 0.91 | +0.0% | +15.4% | 2.2% | +8% long build-up | +0.2% | 1.8% | -1% | up |
| DATAPATTNS | 5270.0 | +1.5% | +0.3 | 1.0x | 0.73 | +13.5% | +24.7% | 4.2% | -4% short covering | -0.1% | - | -1% | up |
| APOLLOHOSP | 9611.5 | +0.2% | +0.1 | 0.6x | 0.61 | +0.4% | +3.8% | 1.7% | +4% long build-up | +0.1% | - | -1% | up NR7 |
| COFORGE | 2309.7 | +0.0% | +0.0 | 0.3x | 0.47 | +1.0% | +7.8% | 2.7% | +3% | +0.1% | 1.4% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

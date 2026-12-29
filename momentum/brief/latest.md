# F&O momentum data for 2026-12-29

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-28).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25390.7, last day +0.44%, 5 days -1.31%. Regime: **drift** (10-day efficiency 0.52, against 20/50-day averages: mixed).
- India VIX: 12.95.
- Momentum crash risk: **normal** (Nifty -2.9% from its 20-day high, above its 50-day average; VIX 0.85 times its 60-day median).
- Expected index gap: +0.30% (GIFT Nifty 25444.5 against the Nifty futures close 25368.0; GIFT's own change +0.13%). An estimate, not the open.
- Overnight: brent +0.22%, nasdaq -0.49%, spx -0.20%, usdinr +0.59%.
- Flows (units as Upstox reports them): FII cash net +1298 (2026-12-28); DII cash net -442 (2026-12-28); FII index futures 24% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank +0.7% / -0.8%, Financials +0.4% / -1.1%, IT +0.9% / -2.5%, Auto +0.2% / -1.5%, Pharma +0.2% / -0.5%, Metal -0.2% / -2.2%, FMCG +0.3% / -2.8%, Energy +0.4% / -1.0%, Realty +0.9% / -0.6%.

## What past gaps did next (all F&O stocks, about one year, 20948 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5220 | 50% | 64% | +0.02% |
| down 1-2% | 2700 | 52% | 41% | +0.18% |
| down 2-4% | 938 | 43% | 28% | -0.29% |
| down 4+% | 197 | 35% | 14% | -0.63% |
| up 0.5-1% | 7162 | 46% | 70% | -0.04% |
| up 1-2% | 3381 | 50% | 46% | +0.06% |
| up 2-4% | 1024 | 53% | 24% | +0.22% |
| up 4+% | 326 | 40% | 9% | -0.46% |

Futures open interest source: end-of-day snapshot of 2026-12-28.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | UP | 100 | tight base | no | 2840.0 | 2939.7 | 2656.3 | 3506.4 | 3.4 | -3% | +4.4% | 0.87 | 2027-01-25 |
| DIVISLAB | UP | 100 | tight base | yes | 12954.0 | 13068.1 | 12505.0 | 14194.3 | 2.0 | -1% | +2.4% | 1.12 | 2027-01-25 |
| SONACOMS | UP | 99 | tight base | yes | 1005.0 | 1015.8 | 961.4 | 1124.6 | 2.3 | -1% | +2.1% | 1.05 | 2027-01-25 |
| ANANDRATHI | UP | 98 | pullback | yes | 2482.7 | 2549.7 | 2433.7 | 2781.7 | 2.5 | -4% | -2.3% | 1.09 | 2027-01-25 |
| NAVINFLUOR | UP | 98 | tight base | yes | 11908.0 | 12122.7 | 11460.0 | 13448.1 | 2.0 | -2% | -1.5% | 1.18 | 2027-01-25 |
| ACUTAAS | UP | 97 | tight base | no | 4490.2 | 4580.8 | 4145.6 | 5451.2 | 3.4 | -2% | +5.6% | 1.97 | 2027-01-25 |
| ETERNAL | UP | 96 | tight base | no | 412.1 | 415.0 | 394.5 | 456.0 | 2.1 | -0% | +0.5% | 0.96 | 2027-01-25 |
| KALYANKJIL | UP | 96 | tight base | yes | 713.9 | 736.5 | 680.0 | 849.5 | 2.3 | -3% | -1.6% | 1.17 | 2027-01-25 |
| AUROPHARMA | UP | 95 | tight base | no | 1931.1 | 1982.2 | 1870.7 | 2205.3 | 2.6 | -2% | +0.1% | 1.00 | 2027-01-25 |
| MCX | UP | 95 | tight base | yes | 3827.8 | 4187.8 | 3820.0 | 4923.3 | 2.9 | -8% | -7.5% | 1.04 | 2027-01-25 |
| NYKAA | UP | 94 | tight base | yes | 377.0 | 388.0 | 367.6 | 428.8 | 2.1 | -3% | -2.1% | 1.06 | 2027-01-25 |
| FORCEMOT | UP | 93 | tight base | no | 26625.0 | 27200.0 | 24720.0 | 32159.9 | 2.5 | -2% | +5.2% | 1.16 | 2027-01-25 |
| PIIND | DOWN | 0 | tight base | yes | 1291.2 | 1264.0 | 1378.0 | 1036.0 | 1.9 | -62% | -2.8% | 0.57 | 2027-01-25 |
| VMM | DOWN | 4 | tight base | no | 85.5 | 75.7 | 87.0 | 53.3 | 3.1 | -39% | +3.6% | 0.75 | 2027-01-25 |
| RVNL | DOWN | 5 | tight base | no | 182.8 | 176.3 | 189.6 | 149.6 | 2.6 | -54% | -1.5% | 2.13 | 2027-01-25 |
| COCHINSHIP | DOWN | 8 | tight base | yes | 1066.2 | 1051.7 | 1140.6 | 873.8 | 3.4 | -42% | -2.6% | 2.56 | 2027-01-25 |
| KEI | DOWN | 11 | tight base | yes | 3470.0 | 3439.3 | 3825.5 | 2666.9 | 3.3 | -41% | -4.7% | 1.42 | 2027-01-25 |
| RECLTD | DOWN | 12 | tight base | yes | 280.9 | 273.7 | 289.9 | 241.4 | 2.6 | -28% | -2.0% | 1.20 | 2027-01-25 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +0.3% | -1.1% | +8.6% | 41% |
| 2 | Automobile and Auto Components | 16 | +0.3% | -1.7% | +2.2% | 25% |
| 3 | Chemicals | 7 | +0.9% | -1.9% | +0.9% | 0% |
| 4 | Capital Goods | 27 | +0.3% | -2.7% | +0.8% | 30% |
| 5 | Power | 8 | +0.5% | -1.4% | +0.1% | 25% |
| 6 | Consumer Services | 9 | +0.3% | -0.9% | -1.0% | 33% |
| 7 | Oil Gas & Consumable Fuels | 9 | +0.3% | -0.9% | -1.2% | 33% |
| 8 | Financial Services | 55 | +0.3% | -1.9% | -1.9% | 18% |
| 9 | Information Technology | 13 | +0.6% | -2.5% | -2.5% | 0% |
| 10 | Metals & Mining | 10 | +0.1% | -3.0% | -3.1% | 0% |
| 11 | Consumer Durables | 10 | +0.5% | -2.6% | -3.1% | 10% |
| 12 | Construction | 3 | -0.4% | -1.8% | -3.3% | 0% |
| 13 | Realty | 6 | +0.7% | -1.9% | -4.5% | 33% |
| 14 | Services | 5 | -0.1% | -1.1% | -4.6% | 20% |
| 15 | Telecommunication | 3 | -0.2% | -2.8% | -5.0% | 0% |
| 16 | Fast Moving Consumer Goods | 14 | -0.2% | -3.3% | -7.3% | 0% |
| 17 | Construction Materials | 4 | +0.7% | -2.6% | -7.8% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| YESBANK | Financial Services (8) | NESTLEIND 0.48, CANBK 0.46 | NESTLEIND +0.9%, CANBK +0.3% |
| SONACOMS | Automobile and Auto Components (2) | MOTHERSON 0.54, PGEL 0.52, MANKIND 0.48, GVT&D 0.47, ACUTAAS 0.46 | MOTHERSON +1.3%, PGEL +1.9%, MANKIND +1.1%, GVT&D +1.8%, ACUTAAS -1.1% |
| NAUKRI | Consumer Services (6) | TATAELXSI 0.56, KPITTECH 0.52, MPHASIS 0.48, LTM 0.46 | TATAELXSI -0.5%, KPITTECH -1.5%, MPHASIS -0.2%, LTM +0.1% |
| SUZLON | Capital Goods (4) | INOXWIND 0.66, RVNL 0.63, IRFC 0.59, UPL 0.58, BHEL 0.57 | INOXWIND +2.0%, RVNL -0.4%, IRFC -0.3%, UPL +1.2%, BHEL +0.4% |
| BIOCON | Healthcare (1) | - | - |
| SAIL | Metals & Mining (10) | JINDALSTEL 0.57, JSWSTEEL 0.54, NMDC 0.53, KAYNES 0.49, VEDL 0.47 | JINDALSTEL +0.6%, JSWSTEEL +0.0%, NMDC +0.1%, KAYNES +0.6%, VEDL +0.2% |
| SYRMA | Capital Goods (4) | GODFRYPHLP 0.49 | GODFRYPHLP -0.5% |
| MCX | Financial Services (8) | BSE 0.50, CDSL 0.46, ANGELONE 0.45 | BSE -0.7%, CDSL -2.2%, ANGELONE +1.2% |
| OFSS | Information Technology (9) | - | - |
| SBICARD | Financial Services (8) | LTF 0.62, SHRIRAMFIN 0.57, UJJIVANSFB 0.52, CHOLAFIN 0.50, JIOFIN 0.46 | LTF +1.6%, SHRIRAMFIN -1.2%, UJJIVANSFB -0.6%, CHOLAFIN +0.6%, JIOFIN +0.3% |
| SAGILITY | Information Technology (9) | - | - |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.54, AUROPHARMA 0.46 | DIVISLAB +0.2%, AUROPHARMA +0.1% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.54, MANKIND 0.51, AUROPHARMA 0.48 | LAURUSLABS -2.6%, MANKIND +1.1%, AUROPHARMA +0.1% |
| ANANDRATHI | Financial Services (8) | - | - |
| NAVINFLUOR | Chemicals (3) | FORCEMOT 0.45 | FORCEMOT +0.4% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.46 | SONACOMS +3.2% |
| ETERNAL | Consumer Services (6) | - | - |
| KALYANKJIL | Consumer Durables (11) | HINDZINC 0.47 | HINDZINC -1.0% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, LAURUSLABS 0.46 | DIVISLAB +0.2%, LAURUSLABS -2.6% |
| NYKAA | Consumer Services (6) | POLYCAB 0.46 | POLYCAB +0.2% |
| FORCEMOT | Automobile and Auto Components (2) | NAVINFLUOR 0.45 | NAVINFLUOR -0.8% |
| PIIND | Chemicals (3) | CUMMINSIND 0.60, BHARATFORG 0.52, OIL 0.48, SOLARINDS 0.46 | CUMMINSIND +3.0%, BHARATFORG +1.2%, OIL +1.0%, SOLARINDS +1.2% |
| VMM | Consumer Services (6) | CGPOWER 0.46 | CGPOWER +0.3% |
| RVNL | Construction (12) | IRFC 0.81, INOXWIND 0.65, NBCC 0.65, HINDZINC 0.64, SUZLON 0.63 | IRFC -0.3%, INOXWIND +2.0%, NBCC -1.7%, HINDZINC -1.0%, SUZLON +3.9% |
| COCHINSHIP | Capital Goods (4) | INOXWIND 0.63, BDL 0.60, NBCC 0.51, MAZDOCK 0.51, MUTHOOTFIN 0.51 | INOXWIND +2.0%, BDL -1.4%, NBCC -1.7%, MAZDOCK -0.3%, MUTHOOTFIN -0.7% |
| KEI | Capital Goods (4) | POLYCAB 0.73, MAZDOCK 0.51, MUTHOOTFIN 0.49 | POLYCAB +0.2%, MAZDOCK -0.3%, MUTHOOTFIN -0.7% |
| RECLTD | Financial Services (8) | PFC 0.72, RVNL 0.56, IRFC 0.47, COLPAL 0.47 | PFC +1.3%, RVNL -0.4%, IRFC -0.3%, COLPAL +0.3% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 21.2 | +7.7% | +2.1 | 7.4x | 0.93 | +14.1% | +19.1% | 3.4% | +2% | +0.1% | 2.9% | -18% | up 20d-up |
| SONACOMS | 1005.0 | +3.2% | +1.3 | 2.2x | 0.92 | +2.1% | +14.3% | 2.4% | -9% short covering | +0.1% | 2.0% | -1% | up |
| NAUKRI | 1149.7 | -3.2% | -1.0 | 1.4x | 0.35 | -7.3% | -4.5% | 3.3% | +21% short build-up | +0.3% | 2.2% | -17% | mixed 20d-down |
| SUZLON | 32.2 | +3.9% | +1.2 | 3.0x | 0.60 | -3.8% | -11.5% | 3.2% | -19% short covering | +0.3% | 2.7% | -47% | down |
| BIOCON | 430.0 | +2.6% | +1.0 | 0.8x | 1.00 | -1.1% | +18.8% | 2.6% | +3% long build-up | +0.2% | 1.7% | -4% | up |
| SAIL | 149.8 | -2.2% | -0.9 | 1.3x | 0.37 | -4.7% | -8.6% | 2.5% | -4% long unwinding | +0.3% | 1.3% | -29% | down 20d-down |
| SYRMA | 1623.9 | -3.5% | -0.9 | 3.0x | 0.64 | -5.0% | +8.1% | 4.0% | -40% long unwinding | +0.1% | 2.6% | -11% | mixed |
| MCX | 3827.8 | -2.9% | -0.9 | 0.8x | 0.06 | -7.5% | -1.9% | 3.3% | -21% long unwinding | +0.2% | 2.3% | -8% | mixed 20d-down |
| OFSS | 9148.5 | -2.2% | -0.9 | 0.7x | 0.16 | -2.5% | -1.1% | 2.5% | -19% long unwinding | +0.2% | 2.2% | -27% | down 20d-down |
| SBICARD | 529.6 | -1.5% | -0.7 | 1.9x | 0.11 | -5.1% | -6.4% | 2.1% | +6% short build-up | +0.3% | 1.8% | -42% | down 20d-down |
| SAGILITY | 40.0 | -1.7% | -0.6 | 1.1x | 0.29 | -7.1% | -14.2% | 3.1% | -4% long unwinding | +0.1% | 2.2% | -26% | down 20d-down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 21.2 | +7.7% | +2.1 | 7.4x | 0.93 | +14.1% | +19.1% | 3.4% | +2% | +0.1% | 2.9% | -18% | up 20d-up |
| UNOMINDA | 1390.0 | +4.1% | +1.3 | 1.6x | 1.00 | +0.9% | +2.7% | 3.0% | +18% long build-up | +0.4% | - | -6% | mixed |
| SONACOMS | 1005.0 | +3.2% | +1.3 | 2.2x | 0.92 | +2.1% | +14.3% | 2.4% | -9% short covering | +0.1% | 2.0% | -1% | up |
| CUMMINSIND | 4347.0 | +3.0% | +1.2 | 0.6x | 1.00 | +2.2% | +3.4% | 2.4% | +12% long build-up | -0.1% | - | -29% | mixed |
| PHOENIXLTD | 2385.0 | +3.8% | +1.2 | 1.2x | 1.00 | +8.3% | +7.0% | 3.1% | -4% short covering | +0.3% | - | -7% | up |
| SUZLON | 32.2 | +3.9% | +1.2 | 3.0x | 0.60 | -3.8% | -11.5% | 3.2% | -19% short covering | +0.3% | 2.7% | -47% | down |
| 360ONE | 1270.0 | +2.9% | +1.0 | 0.5x | 1.00 | +0.4% | +3.2% | 2.9% | -28% short covering | +0.3% | - | -2% | up |
| ADANIPORTS | 1835.8 | +2.1% | +1.0 | 1.0x | 1.00 | +0.6% | -2.4% | 2.1% | +23% long build-up | +0.2% | - | -7% | mixed |
| BIOCON | 430.0 | +2.6% | +1.0 | 0.8x | 1.00 | -1.1% | +18.8% | 2.6% | +3% long build-up | +0.2% | 1.7% | -4% | up |
| PNBHOUSING | 1113.9 | +2.5% | +0.9 | 1.4x | 0.84 | +0.8% | -4.1% | 2.5% | +9% long build-up | +0.1% | - | -9% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NAUKRI | 1149.7 | -3.2% | -1.0 | 1.4x | 0.35 | -7.3% | -4.5% | 3.3% | +21% short build-up | +0.3% | 2.2% | -17% | mixed 20d-down |
| BOSCHLTD | 2765.0 | -4.7% | -1.0 | 1.6x | 0.17 | -6.4% | +12.4% | 4.9% | -16% long unwinding | +0.3% | - | -16% | mixed |
| SAIL | 149.8 | -2.2% | -0.9 | 1.3x | 0.37 | -4.7% | -8.6% | 2.5% | -4% long unwinding | +0.3% | 1.3% | -29% | down 20d-down |
| SYRMA | 1623.9 | -3.5% | -0.9 | 3.0x | 0.64 | -5.0% | +8.1% | 4.0% | -40% long unwinding | +0.1% | 2.6% | -11% | mixed |
| LAURUSLABS | 2840.0 | -2.6% | -0.9 | 0.8x | 0.38 | +4.4% | +13.4% | 3.0% | +1% | +0.1% | 2.4% | -3% | up |
| MCX | 3827.8 | -2.9% | -0.9 | 0.8x | 0.06 | -7.5% | -1.9% | 3.3% | -21% long unwinding | +0.2% | 2.3% | -8% | mixed 20d-down |
| OFSS | 9148.5 | -2.2% | -0.9 | 0.7x | 0.16 | -2.5% | -1.1% | 2.5% | -19% long unwinding | +0.2% | 2.2% | -27% | down 20d-down |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 21.2 | +7.7% | +2.1 | 7.4x | 0.93 | +14.1% | +19.1% | 3.4% | +2% | +0.1% | 2.9% | -18% | up 20d-up |
| INOXWIND | 53.9 | +2.0% | +0.5 | 6.4x | 0.35 | +10.0% | +1.0% | 4.1% | -9% short covering | +0.3% | - | -59% | mixed |
| SYRMA | 1623.9 | -3.5% | -0.9 | 3.0x | 0.64 | -5.0% | +8.1% | 4.0% | -40% long unwinding | +0.1% | 2.6% | -11% | mixed |
| SUZLON | 32.2 | +3.9% | +1.2 | 3.0x | 0.60 | -3.8% | -11.5% | 3.2% | -19% short covering | +0.3% | 2.7% | -47% | down |
| AMBUJACEM | 331.7 | +1.2% | +0.4 | 2.8x | 0.84 | -2.7% | -13.9% | 3.1% | -3% | +0.4% | - | -42% | down |
| JUBLFOOD | 411.0 | -0.3% | -0.1 | 2.5x | 0.37 | -4.3% | -2.8% | 2.9% | -16% long unwinding | +0.3% | - | -29% | down NR7 |
| DRREDDY | 1358.5 | +2.2% | +0.8 | 2.4x | 0.88 | -2.0% | -1.7% | 2.8% | -4% short covering | +0.1% | - | -6% | mixed |
| ITC | 297.2 | +0.2% | +0.1 | 2.3x | 0.77 | -2.6% | -2.5% | 2.0% | +2% | +0.3% | - | -27% | mixed |
| SONACOMS | 1005.0 | +3.2% | +1.3 | 2.2x | 0.92 | +2.1% | +14.3% | 2.4% | -9% short covering | +0.1% | 2.0% | -1% | up |
| PFC | 308.8 | +1.3% | +0.6 | 2.0x | 0.81 | -2.1% | -5.8% | 2.1% | +2% | +0.3% | - | -37% | down |
| SBICARD | 529.6 | -1.5% | -0.7 | 1.9x | 0.11 | -5.1% | -6.4% | 2.1% | +6% short build-up | +0.3% | 1.8% | -42% | down 20d-down |
| PGEL | 549.5 | +1.9% | +0.5 | 1.8x | 0.71 | -2.9% | -3.8% | 3.7% | -4% short covering | +0.2% | - | -15% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YESBANK | 21.2 | +7.7% | +2.1 | 7.4x | 0.93 | +14.1% | +19.1% | 3.4% | +2% | +0.1% | 2.9% | -18% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SBICARD | 529.6 | -1.5% | -0.7 | 1.9x | 0.11 | -5.1% | -6.4% | 2.1% | +6% short build-up | +0.3% | 1.8% | -42% | down 20d-down |
| NAUKRI | 1149.7 | -3.2% | -1.0 | 1.4x | 0.35 | -7.3% | -4.5% | 3.3% | +21% short build-up | +0.3% | 2.2% | -17% | mixed 20d-down |
| SAIL | 149.8 | -2.2% | -0.9 | 1.3x | 0.37 | -4.7% | -8.6% | 2.5% | -4% long unwinding | +0.3% | 1.3% | -29% | down 20d-down |
| SAGILITY | 40.0 | -1.7% | -0.6 | 1.1x | 0.29 | -7.1% | -14.2% | 3.1% | -4% long unwinding | +0.1% | 2.2% | -26% | down 20d-down |
| CAMS | 709.5 | -1.5% | -0.5 | 1.0x | 0.35 | -4.9% | -4.1% | 3.1% | -4% long unwinding | +0.3% | - | -16% | mixed 20d-down |
| ASHOKLEY | 138.9 | -1.1% | -0.5 | 0.9x | 0.31 | -5.2% | -8.3% | 2.1% | -9% long unwinding | +0.4% | - | -36% | down 20d-down |
| GODREJCP | 844.9 | -0.2% | -0.1 | 0.9x | 0.52 | -5.0% | -8.1% | 2.6% | +3% short build-up | +0.2% | - | -34% | mixed 20d-down NR7 |
| MCX | 3827.8 | -2.9% | -0.9 | 0.8x | 0.06 | -7.5% | -1.9% | 3.3% | -21% long unwinding | +0.2% | 2.3% | -8% | mixed 20d-down |
| OFSS | 9148.5 | -2.2% | -0.9 | 0.7x | 0.16 | -2.5% | -1.1% | 2.5% | -19% long unwinding | +0.2% | 2.2% | -27% | down 20d-down |
| BRITANNIA | 4640.0 | -1.1% | -0.5 | 0.7x | 0.37 | -5.3% | -8.4% | 2.1% | -6% long unwinding | +0.2% | - | -26% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AXISBANK | 1394.0 | +0.1% | +0.0 | 0.5x | 0.87 | -0.8% | +1.0% | 1.8% | +41% long build-up | +0.3% | - | -6% | mixed |
| TORNTPHARM | 5180.0 | +1.3% | +0.6 | 0.6x | 0.96 | -1.6% | +2.9% | 2.2% | +38% long build-up | +0.1% | - | -3% | up |
| ABCAPITAL | 405.1 | +0.8% | +0.4 | 0.5x | 0.66 | -1.0% | -1.3% | 2.0% | +34% long build-up | +0.3% | - | -6% | mixed |
| MAXHEALTH | 1120.4 | +2.3% | +0.8 | 0.6x | 1.00 | -2.0% | +4.6% | 2.6% | +34% long build-up | +0.2% | - | -4% | up |
| JSWSTEEL | 1309.9 | +0.0% | +0.0 | 0.4x | 1.00 | -1.2% | -0.9% | 1.8% | +33% long build-up | +0.2% | - | -4% | mixed NR7 |
| HDFCAMC | 2647.6 | +1.1% | +0.4 | 0.8x | 1.00 | -1.9% | -2.2% | 2.5% | +32% long build-up | +0.3% | - | -9% | mixed |
| BHARTIARTL | 1946.4 | +0.3% | +0.2 | 0.5x | 0.53 | -2.8% | -5.9% | 2.1% | +32% long build-up | +0.3% | - | -10% | down |
| CIPLA | 1538.9 | +0.1% | +0.1 | 0.5x | 0.66 | -3.2% | +6.9% | 2.4% | +29% long build-up | +0.2% | - | -4% | up NR7 |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SBILIFE | 1734.5 | -0.3% | -0.1 | 0.4x | 0.62 | -4.2% | -6.5% | 2.2% | +59% short build-up | +0.2% | - | -19% | mixed |
| MFSL | 1402.3 | -1.2% | -0.4 | 0.4x | 0.20 | -0.9% | -1.6% | 2.9% | +25% short build-up | +0.1% | - | -26% | mixed NR7 |
| HAL | 5645.0 | -0.6% | -0.2 | 0.4x | 0.59 | +1.5% | +11.2% | 2.7% | +22% short build-up | +0.1% | - | -5% | up NR7 |
| UNITDSPR | 1332.2 | -0.3% | -0.1 | 0.7x | 0.68 | -7.2% | -9.8% | 3.0% | +22% short build-up | +0.3% | - | -15% | mixed |
| NAUKRI | 1149.7 | -3.2% | -1.0 | 1.4x | 0.35 | -7.3% | -4.5% | 3.3% | +21% short build-up | +0.3% | 2.2% | -17% | mixed 20d-down |
| MPHASIS | 2263.0 | -0.2% | -0.1 | 0.3x | 0.42 | -5.5% | -7.3% | 3.5% | +20% short build-up | +0.2% | - | -24% | down NR7 |
| CROMPTON | 214.4 | -0.7% | -0.2 | 0.8x | 0.45 | -1.3% | +1.6% | 4.0% | +13% short build-up | +0.3% | - | -31% | mixed NR7 |
| LUPIN | 2110.4 | -0.6% | -0.2 | 0.6x | 0.53 | -7.6% | +4.7% | 2.7% | +12% short build-up | +0.2% | - | -17% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 26625.0 | +0.4% | +0.1 | 0.6x | 0.74 | +5.2% | +31.9% | 3.8% | -17% short covering | +0.2% | 2.5% | -2% | up |
| DATAPATTNS | 5192.0 | -0.6% | -0.1 | 0.5x | 0.31 | +1.9% | +19.7% | 4.5% | -23% long unwinding | -0.1% | - | -4% | up |
| YESBANK | 21.2 | +7.7% | +2.1 | 7.4x | 0.93 | +14.1% | +19.1% | 3.4% | +2% | +0.1% | 2.9% | -18% | up 20d-up |
| BIOCON | 430.0 | +2.6% | +1.0 | 0.8x | 1.00 | -1.1% | +18.8% | 2.6% | +3% long build-up | +0.2% | 1.7% | -4% | up |
| SWIGGY | 211.0 | +2.5% | +0.4 | 0.5x | 0.87 | -0.9% | +17.2% | 5.9% | -10% short covering | +0.3% | - | -50% | up |
| GLENMARK | 3271.3 | -0.7% | -0.2 | 0.7x | 0.56 | +0.8% | +15.4% | 3.1% | +8% short build-up | +0.1% | - | -2% | up |
| ATHERENERG | 2160.0 | -0.0% | -0.0 | 0.6x | 0.76 | -1.8% | +14.4% | 3.5% | -22% long unwinding | +0.1% | - | -4% | up |
| SONACOMS | 1005.0 | +3.2% | +1.3 | 2.2x | 0.92 | +2.1% | +14.3% | 2.4% | -9% short covering | +0.1% | 2.0% | -1% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 294.9 | -0.8% | -0.1 | 1.0x | 0.31 | -5.3% | -26.3% | 6.5% | -30% long unwinding | +0.1% | - | -49% | down |
| ADANIGREEN | 1065.0 | -0.7% | -0.2 | 0.6x | 0.75 | -5.2% | -19.8% | 3.4% | -28% long unwinding | +0.2% | - | -35% | down |
| PIIND | 1291.2 | +1.0% | +0.2 | 0.2x | 0.98 | -2.8% | -19.6% | 4.7% | -13% short covering | -0.1% | 2.2% | -62% | down NR7 |
| WAAREEENER | 1958.9 | +1.8% | +0.4 | 1.0x | 0.97 | -7.6% | -17.6% | 4.2% | -36% short covering | +0.3% | - | -45% | down NR7 |
| KARURVYSYA | 313.8 | +1.8% | +0.4 | 0.4x | 0.94 | -5.3% | -15.4% | 4.1% | -6% short covering | +0.1% | - | -21% | down |
| CUB | 198.0 | +0.6% | +0.1 | 0.7x | 0.77 | -5.3% | -15.1% | 4.7% | -17% short covering | +0.2% | - | -22% | down |
| ADANIENT | 2263.5 | -1.0% | -0.3 | 0.2x | 0.43 | -5.1% | -14.3% | 3.0% | -3% | +0.3% | - | -30% | down |
| SAGILITY | 40.0 | -1.7% | -0.6 | 1.1x | 0.29 | -7.1% | -14.2% | 3.1% | -4% long unwinding | +0.1% | 2.2% | -26% | down 20d-down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ETERNAL | 412.1 | +1.2% | +0.5 | 0.8x | 0.90 | +0.5% | +13.5% | 2.4% | +21% long build-up | +0.3% | 2.1% | -0% | up |
| DIVISLAB | 12954.0 | +0.2% | +0.1 | 0.6x | 0.92 | +2.4% | +12.1% | 2.2% | +5% long build-up | +0.2% | 1.8% | -1% | up |
| MANKIND | 2840.8 | +1.1% | +0.6 | 0.4x | 0.76 | +0.3% | +5.6% | 2.0% | +19% long build-up | +0.1% | - | -1% | up |
| SONACOMS | 1005.0 | +3.2% | +1.3 | 2.2x | 0.92 | +2.1% | +14.3% | 2.4% | -9% short covering | +0.1% | 2.0% | -1% | up |
| EICHERMOT | 8439.5 | +1.2% | +0.7 | 0.6x | 1.00 | +0.3% | +5.5% | 1.8% | +25% long build-up | +0.2% | - | -1% | up |
| MARICO | 958.4 | +0.9% | +0.4 | 0.4x | 0.96 | -1.4% | +3.9% | 2.0% | +4% long build-up | +0.2% | - | -1% | up |
| NAVINFLUOR | 11908.0 | -0.8% | -0.3 | 0.5x | 0.35 | -1.5% | +13.9% | 2.8% | -18% long unwinding | -0.1% | 2.0% | -2% | up |
| SUNPHARMA | 2149.0 | +0.9% | +0.4 | 0.6x | 0.65 | -1.0% | +13.1% | 2.1% | +6% long build-up | +0.2% | - | -2% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

# F&O momentum data for 2026-12-24

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-23).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25526.0, last day +0.24%, 5 days -0.55%. Regime: **drift** (10-day efficiency 0.39, against 20/50-day averages: mixed).
- India VIX: 13.07.
- Momentum crash risk: **normal** (Nifty -2.4% from its 20-day high, above its 50-day average; VIX 0.86 times its 60-day median).
- Expected index gap: -0.06% (GIFT Nifty 25501.0 against the Nifty futures close 25517.0; GIFT's own change -0.23%). An estimate, not the open.
- Overnight: brent -3.21%, nasdaq +1.09%, spx +0.77%, usdinr +0.06%.
- Flows (units as Upstox reports them): FII cash net +14 (2026-12-23); DII cash net +160 (2026-12-23); FII index futures 26% long; FII stock futures 56% long.
- Sector indices, last session and 5 sessions: Bank +0.4% / -0.4%, Financials +0.5% / -0.7%, IT -1.3% / -1.8%, Auto +1.0% / -0.6%, Pharma +0.6% / +2.7%, Metal +0.1% / -1.8%, FMCG +0.6% / -0.2%, Energy +0.2% / +0.1%, Realty +1.0% / -1.7%.

## What past gaps did next (all F&O stocks, about one year, 20997 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5191 | 50% | 64% | +0.03% |
| down 1-2% | 2692 | 52% | 41% | +0.18% |
| down 2-4% | 938 | 43% | 28% | -0.29% |
| down 4+% | 195 | 35% | 14% | -0.66% |
| up 0.5-1% | 7227 | 46% | 70% | -0.03% |
| up 1-2% | 3398 | 50% | 46% | +0.06% |
| up 2-4% | 1030 | 53% | 24% | +0.23% |
| up 4+% | 326 | 40% | 9% | -0.47% |

Futures open interest source: end-of-day snapshot of 2026-12-23.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAURUSLABS | UP | 100 | tight base | no | 2881.3 | 2906.9 | 2656.3 | 3408.2 | 2.8 | -1% | +8.2% | 0.59 | 2026-12-29 |
| DIVISLAB | UP | 100 | tight base | yes | 12887.0 | 13068.4 | 12333.0 | 14539.2 | 2.6 | -1% | +2.3% | 0.93 | 2026-12-29 |
| SONACOMS | UP | 98 | tight base | yes | 978.8 | 1015.9 | 961.4 | 1124.8 | 2.2 | -3% | -0.2% | 0.73 | 2026-12-29 |
| NAVINFLUOR | UP | 98 | tight base | yes | 11778.0 | 12122.3 | 11307.0 | 13753.0 | 2.5 | -3% | +0.8% | 0.83 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | no | 4525.0 | 4581.2 | 4145.6 | 5452.5 | 3.3 | -1% | +7.6% | 1.57 | 2026-12-29 |
| AUROPHARMA | UP | 96 | tight base | no | 1938.0 | 1982.4 | 1855.4 | 2236.3 | 2.9 | -2% | +3.0% | 0.78 | 2026-12-29 |
| ETERNAL | UP | 95 | tight base | no | 410.5 | 415.0 | 394.5 | 456.0 | 2.1 | -1% | +0.9% | 0.67 | 2026-12-29 |
| MCX | UP | 95 | tight base | no | 3995.0 | 4190.2 | 3915.0 | 4740.5 | 2.2 | -4% | +1.0% | 0.69 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 715.9 | 736.8 | 660.5 | 889.2 | 2.8 | -2% | +1.9% | 0.78 | 2026-12-29 |
| NYKAA | UP | 94 | tight base | no | 377.8 | 388.0 | 364.9 | 434.3 | 2.3 | -2% | +0.4% | 0.71 | 2026-12-29 |
| MOTILALOFS | UP | 93 | tight base | no | 1306.9 | 1334.3 | 1236.9 | 1529.2 | 2.3 | -2% | +4.0% | 1.07 | 2026-12-29 |
| FORCEMOT | UP | 92 | tight base | no | 26720.0 | 27199.8 | 23810.0 | 33979.5 | 3.4 | -1% | +4.2% | 0.82 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | no | 50.9 | 47.5 | 52.5 | 37.4 | 2.6 | -61% | +3.0% | 2.18 | 2026-12-29 |
| VMM | DOWN | 4 | tight base | no | 85.8 | 75.8 | 87.0 | 53.3 | 3.3 | -38% | +9.3% | 0.69 | 2026-12-29 |
| RVNL | DOWN | 5 | tight base | no | 184.1 | 176.3 | 193.5 | 141.9 | 3.4 | -54% | +1.5% | 1.66 | 2026-12-29 |
| TATAPOWER | DOWN | 7 | tight base | yes | 318.9 | 316.2 | 330.8 | 287.0 | 2.9 | -31% | -1.9% | 1.06 | 2026-12-29 |
| SBICARD | DOWN | 8 | tight base | yes | 537.0 | 530.7 | 570.1 | 451.9 | 3.4 | -41% | -3.0% | 0.95 | 2026-12-29 |
| KEI | DOWN | 9 | tight base | yes | 3568.0 | 3525.3 | 3916.9 | 2742.0 | 3.3 | -40% | -4.1% | 1.04 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Healthcare | 17 | +0.4% | +2.1% | +8.9% | 82% |
| 2 | Capital Goods | 27 | +0.0% | -0.2% | +4.7% | 44% |
| 3 | Metals & Mining | 10 | -0.3% | -0.6% | +0.7% | 10% |
| 4 | Construction | 3 | +1.4% | -0.1% | +0.6% | 33% |
| 5 | Realty | 6 | +1.4% | -1.8% | +0.6% | 17% |
| 6 | Information Technology | 13 | -1.1% | -1.9% | +0.5% | 31% |
| 7 | Power | 8 | +0.0% | -1.4% | +0.4% | 38% |
| 8 | Chemicals | 7 | +1.2% | -1.6% | +0.3% | 29% |
| 9 | Automobile and Auto Components | 16 | +0.6% | -1.2% | -0.3% | 25% |
| 10 | Oil Gas & Consumable Fuels | 9 | +0.0% | +0.1% | -0.4% | 56% |
| 11 | Consumer Services | 9 | -0.4% | -0.8% | -0.9% | 44% |
| 12 | Financial Services | 55 | +0.6% | -0.9% | -2.9% | 38% |
| 13 | Consumer Durables | 10 | -0.2% | -2.7% | -3.2% | 30% |
| 14 | Services | 5 | +0.3% | -1.8% | -4.2% | 0% |
| 15 | Telecommunication | 3 | +0.3% | -1.6% | -4.9% | 0% |
| 16 | Fast Moving Consumer Goods | 14 | +0.1% | -1.8% | -5.8% | 36% |
| 17 | Construction Materials | 4 | +1.0% | -2.9% | -8.1% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| BOSCHLTD | Automobile and Auto Components (9) | - | - |
| LAURUSLABS | Healthcare (1) | DIVISLAB 0.55, AUROPHARMA 0.46 | DIVISLAB -0.3%, AUROPHARMA -1.2% |
| GLENMARK | Healthcare (1) | COCHINSHIP 0.49, INOXWIND 0.47 | COCHINSHIP -0.4%, INOXWIND +2.6% |
| KAYNES | Capital Goods (2) | SAIL 0.51 | SAIL +0.1% |
| ETERNAL | Consumer Services (11) | - | - |
| BLUESTARCO | Consumer Durables (13) | VOLTAS 0.63, PGEL 0.57, COLPAL 0.52 | VOLTAS -1.4%, PGEL +0.4%, COLPAL -0.6% |
| COALINDIA | Oil Gas & Consumable Fuels (10) | RELIANCE 0.46 | RELIANCE +0.0% |
| PHOENIXLTD | Realty (5) | DLF 0.58, OBEROIRLTY 0.55, PRESTIGE 0.52, GODREJPROP 0.48 | DLF +0.3%, OBEROIRLTY +2.4%, PRESTIGE +1.4%, GODREJPROP +1.4% |
| AMBUJACEM | Construction Materials (17) | SHREECEM 0.55, ULTRACEMCO 0.53 | SHREECEM +0.5%, ULTRACEMCO +0.7% |
| ACUTAAS | Healthcare (1) | SONACOMS 0.49, MANKIND 0.47 | SONACOMS +1.3%, MANKIND +1.7% |
| INDIGO | Services (14) | ASIANPAINT 0.47, HINDPETRO 0.45 | ASIANPAINT +1.2%, HINDPETRO -0.4% |
| WAAREEENER | Capital Goods (2) | PREMIERENE 0.67 | PREMIERENE +0.5% |
| DIVISLAB | Healthcare (1) | LAURUSLABS 0.55, AUROPHARMA 0.48, MANKIND 0.46 | LAURUSLABS +0.7%, AUROPHARMA -1.2%, MANKIND +1.7% |
| SONACOMS | Automobile and Auto Components (9) | MOTHERSON 0.52, PGEL 0.51, ACUTAAS 0.49, MANKIND 0.48, ATHERENERG 0.46 | MOTHERSON +0.8%, PGEL +0.4%, ACUTAAS +1.8%, MANKIND +1.7%, ATHERENERG -0.0% |
| NAVINFLUOR | Chemicals (8) | FORCEMOT 0.47 | FORCEMOT +1.5% |
| AUROPHARMA | Healthcare (1) | DIVISLAB 0.48, LAURUSLABS 0.46 | DIVISLAB -0.3%, LAURUSLABS +0.7% |
| MCX | Financial Services (12) | BSE 0.47, ANGELONE 0.47 | BSE +0.6%, ANGELONE +0.2% |
| KALYANKJIL | Consumer Durables (13) | HINDZINC 0.47 | HINDZINC +1.3% |
| NYKAA | Consumer Services (11) | POLYCAB 0.46 | POLYCAB -1.6% |
| MOTILALOFS | Financial Services (12) | 360ONE 0.60, NAM-INDIA 0.60, CAMS 0.59, ANGELONE 0.50, DELHIVERY 0.47 | 360ONE +1.0%, NAM-INDIA +1.1%, CAMS +1.8%, ANGELONE +0.2%, DELHIVERY +0.3% |
| FORCEMOT | Automobile and Auto Components (9) | NAVINFLUOR 0.47, ABB 0.46 | NAVINFLUOR +1.2%, ABB +0.8% |
| INOXWIND | Capital Goods (2) | NBCC 0.67, SUZLON 0.67, RVNL 0.66, JIOFIN 0.66, COCHINSHIP 0.65 | NBCC +1.5%, SUZLON +0.9%, RVNL +1.4%, JIOFIN +1.4%, COCHINSHIP -0.4% |
| VMM | Consumer Services (11) | - | - |
| RVNL | Construction (4) | IRFC 0.75, INOXWIND 0.66, NBCC 0.66, SUZLON 0.65, HINDZINC 0.65 | IRFC +0.5%, INOXWIND +2.6%, NBCC +1.5%, SUZLON +0.9%, HINDZINC +1.3% |
| TATAPOWER | Power (7) | JSWENERGY 0.53, NBCC 0.53, IRFC 0.46, RVNL 0.45 | JSWENERGY +0.5%, NBCC +1.5%, IRFC +0.5%, RVNL +1.4% |
| SBICARD | Financial Services (12) | LTF 0.63, SHRIRAMFIN 0.55, CHOLAFIN 0.49, UJJIVANSFB 0.48, JIOFIN 0.47 | LTF -1.5%, SHRIRAMFIN +0.8%, CHOLAFIN +0.4%, UJJIVANSFB +2.0%, JIOFIN +1.4% |
| KEI | Capital Goods (2) | POLYCAB 0.74, MAZDOCK 0.51, MUTHOOTFIN 0.50, ENRIN 0.45 | POLYCAB -1.6%, MAZDOCK -1.1%, MUTHOOTFIN +1.0%, ENRIN +0.7% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| LAURUSLABS | 2881.3 | +0.7% | +0.2 | 1.1x | 0.76 | +8.2% | +17.1% | 3.1% | -20% short covering | -0.0% | 1.6% | -1% | up 20d-up |
| GLENMARK | 3329.3 | -0.1% | -0.0 | 0.9x | 0.60 | +6.5% | +22.4% | 3.2% | +14% short build-up | -0.0% | 1.8% | -1% | up NR7 |
| KAYNES | 2694.0 | +4.1% | +1.4 | 2.4x | 0.59 | +3.4% | -0.1% | 2.9% | -17% short covering | -0.0% | 2.7% | -41% | down |
| ETERNAL | 410.5 | +3.1% | +1.3 | 0.9x | 0.99 | +0.9% | +10.4% | 2.4% | +5% long build-up | -0.1% | 1.5% | -1% | up |
| BLUESTARCO | 1637.2 | -3.6% | -1.1 | 1.6x | 0.17 | -4.8% | -10.1% | 3.3% | -12% long unwinding | -0.0% | 1.6% | -19% | mixed 20d-down |
| COALINDIA | 382.4 | -1.5% | -1.1 | 1.2x | 0.30 | +0.1% | -0.7% | 1.4% | +9% short build-up | -0.0% | 0.9% | -22% | down |
| PHOENIXLTD | 2300.0 | +3.3% | +1.0 | 2.2x | 0.83 | +0.3% | +0.6% | 3.2% | -2% | -0.1% | 1.4% | -10% | up |
| AMBUJACEM | 330.0 | +1.9% | +0.7 | 3.5x | 0.64 | -6.0% | -15.8% | 2.9% | -1% | -0.1% | 12.7% | -42% | down |
| ACUTAAS | 4525.0 | +1.8% | +0.6 | 1.6x | 0.65 | +7.6% | +13.3% | 2.9% | +2% | -0.0% | 2.5% | -1% | up 20d-up |
| INDIGO | 5412.5 | -1.1% | -0.5 | 2.8x | 0.80 | -6.7% | -5.4% | 2.4% | +8% short build-up | -0.1% | 1.4% | -7% | mixed 20d-down |
| WAAREEENER | 1929.2 | +0.3% | +0.1 | 2.5x | 0.05 | -16.8% | -18.9% | 4.2% | -27% short covering | -0.1% | 2.1% | -46% | down |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| MANAPPURAM | 257.6 | +7.8% | +1.9 | 1.7x | 0.98 | +0.2% | -3.7% | 3.8% | -1% | -0.1% | - | -32% | down |
| KAYNES | 2694.0 | +4.1% | +1.4 | 2.4x | 0.59 | +3.4% | -0.1% | 2.9% | -17% short covering | -0.0% | 2.7% | -41% | down |
| CIPLA | 1564.5 | +3.4% | +1.4 | 1.2x | 1.00 | +3.7% | +9.2% | 2.4% | +6% long build-up | -0.0% | - | -2% | up |
| ETERNAL | 410.5 | +3.1% | +1.3 | 0.9x | 0.99 | +0.9% | +10.4% | 2.4% | +5% long build-up | -0.1% | 1.5% | -1% | up |
| MAHABANK | 89.9 | +6.5% | +1.2 | 1.8x | 0.99 | -5.2% | -8.9% | 5.2% | -27% short covering | -0.1% | - | -16% | mixed |
| VMM | 85.8 | +4.3% | +1.1 | 1.1x | 0.83 | +9.3% | -9.5% | 3.9% | -13% short covering | -0.1% | 2.1% | -38% | down |
| FORTIS | 906.0 | +2.8% | +1.0 | 0.9x | 0.76 | +2.0% | +9.7% | 2.7% | -5% short covering | -0.0% | - | -10% | up |
| PHOENIXLTD | 2300.0 | +3.3% | +1.0 | 2.2x | 0.83 | +0.3% | +0.6% | 3.2% | -2% | -0.1% | 1.4% | -10% | up |
| TATACONSUM | 1159.7 | +2.3% | +1.0 | 0.8x | 1.00 | +0.6% | -2.2% | 2.3% | +10% long build-up | -0.0% | - | -10% | up |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BLUESTARCO | 1637.2 | -3.6% | -1.1 | 1.6x | 0.17 | -4.8% | -10.1% | 3.3% | -12% long unwinding | -0.0% | 1.6% | -19% | mixed 20d-down |
| COALINDIA | 382.4 | -1.5% | -1.1 | 1.2x | 0.30 | +0.1% | -0.7% | 1.4% | +9% short build-up | -0.0% | 0.9% | -22% | down |
| TECHM | 924.1 | -2.8% | -0.9 | 0.7x | 0.15 | -2.2% | +2.6% | 3.1% | -6% long unwinding | -0.1% | - | -6% | mixed |
| LICI | 404.5 | -1.5% | -0.9 | 0.3x | 0.27 | -2.3% | -0.9% | 1.7% | -21% long unwinding | -0.0% | - | -11% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| NBCC | 72.5 | +1.5% | +0.6 | 3.8x | 0.41 | -0.2% | -4.6% | 2.4% | -14% short covering | -0.1% | - | -42% | down |
| AMBUJACEM | 330.0 | +1.9% | +0.7 | 3.5x | 0.64 | -6.0% | -15.8% | 2.9% | -1% | -0.1% | 12.7% | -42% | down |
| ICICILIFE | 446.3 | -0.2% | -0.1 | 3.2x | 0.35 | -4.5% | -5.8% | 2.6% | -24% long unwinding | -0.0% | - | -37% | mixed |
| OIL | 418.5 | +0.7% | +0.3 | 2.9x | 0.84 | -0.2% | -1.5% | 2.1% | +5% long build-up | -0.0% | - | -21% | down NR7 |
| INDIGO | 5412.5 | -1.1% | -0.5 | 2.8x | 0.80 | -6.7% | -5.4% | 2.4% | +8% short build-up | -0.1% | 1.4% | -7% | mixed 20d-down |
| SRF | 2488.9 | -1.4% | -0.5 | 2.6x | 0.14 | -5.3% | -1.1% | 3.1% | -10% long unwinding | -0.0% | - | -21% | mixed |
| WAAREEENER | 1929.2 | +0.3% | +0.1 | 2.5x | 0.05 | -16.8% | -18.9% | 4.2% | -27% short covering | -0.1% | 2.1% | -46% | down |
| KAYNES | 2694.0 | +4.1% | +1.4 | 2.4x | 0.59 | +3.4% | -0.1% | 2.9% | -17% short covering | -0.0% | 2.7% | -41% | down |
| INOXWIND | 50.9 | +2.6% | +0.7 | 2.2x | 0.64 | +3.0% | -2.9% | 3.9% | -7% short covering | -0.1% | 3.3% | -61% | down |
| IRFC | 76.8 | +0.5% | +0.2 | 2.2x | 0.27 | -0.3% | -5.3% | 2.6% | -29% short covering | -0.1% | - | -44% | down |
| PHOENIXLTD | 2300.0 | +3.3% | +1.0 | 2.2x | 0.83 | +0.3% | +0.6% | 3.2% | -2% | -0.1% | 1.4% | -10% | up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| ACUTAAS | 4525.0 | +1.8% | +0.6 | 1.6x | 0.65 | +7.6% | +13.3% | 2.9% | +2% | -0.0% | 2.5% | -1% | up 20d-up |
| LAURUSLABS | 2881.3 | +0.7% | +0.2 | 1.1x | 0.76 | +8.2% | +17.1% | 3.1% | -20% short covering | -0.0% | 1.6% | -1% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDIGO | 5412.5 | -1.1% | -0.5 | 2.8x | 0.80 | -6.7% | -5.4% | 2.4% | +8% short build-up | -0.1% | 1.4% | -7% | mixed 20d-down |
| BLUESTARCO | 1637.2 | -3.6% | -1.1 | 1.6x | 0.17 | -4.8% | -10.1% | 3.3% | -12% long unwinding | -0.0% | 1.6% | -19% | mixed 20d-down |
| KEI | 3568.0 | -1.7% | -0.5 | 0.9x | 0.33 | -4.1% | -2.3% | 3.3% | -1% | -0.0% | 1.9% | -40% | down 20d-down |
| POLYCAB | 7145.0 | -1.6% | -0.7 | 0.9x | 0.18 | -3.5% | -3.2% | 2.3% | +3% | -0.0% | - | -29% | down 20d-down |
| TATAPOWER | 318.9 | -1.1% | -0.7 | 0.6x | 0.30 | -1.9% | -1.3% | 1.6% | +1% | -0.0% | 1.1% | -31% | down 20d-down |
| LTF | 256.0 | -1.5% | -0.5 | 0.4x | 0.13 | -3.6% | -9.8% | 3.0% | -11% long unwinding | -0.1% | - | -24% | mixed 20d-down |
| BRITANNIA | 4745.0 | -0.4% | -0.2 | 0.2x | 0.35 | -3.9% | -6.5% | 2.0% | -5% long unwinding | -0.0% | - | -24% | mixed 20d-down NR7 |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| AXISBANK | 1401.1 | +0.4% | +0.2 | 0.8x | 0.59 | -2.7% | -1.2% | 2.1% | +23% long build-up | -0.1% | - | -5% | mixed |
| GODREJPROP | 1814.7 | +1.4% | +0.4 | 0.5x | 0.85 | -5.0% | -5.5% | 3.5% | +16% long build-up | -0.1% | - | -17% | mixed |
| BAJAJFINSV | 1825.9 | +0.5% | +0.2 | 0.4x | 0.74 | -2.5% | -5.2% | 2.2% | +15% long build-up | -0.1% | - | -14% | mixed |
| ANGELONE | 379.0 | +0.2% | +0.1 | 0.6x | 0.17 | -3.7% | +8.6% | 3.8% | +15% long build-up | -0.1% | - | -8% | mixed |
| MFSL | 1410.9 | +0.9% | +0.3 | 0.4x | 0.90 | -2.5% | -2.3% | 3.0% | +15% long build-up | -0.0% | - | -25% | up NR7 |
| ASIANPAINT | 2515.0 | +1.2% | +0.6 | 1.6x | 0.72 | -2.6% | -4.0% | 2.1% | +13% long build-up | -0.1% | - | -14% | mixed |
| BAJFINANCE | 1087.0 | +1.8% | +0.7 | 0.6x | 0.98 | +0.7% | -3.9% | 2.7% | +13% long build-up | -0.1% | - | -8% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLENMARK | 3329.3 | -0.1% | -0.0 | 0.9x | 0.60 | +6.5% | +22.4% | 3.2% | +14% short build-up | -0.0% | 1.8% | -1% | up NR7 |
| UNOMINDA | 1341.2 | -0.1% | -0.0 | 0.4x | 0.89 | -6.9% | -2.5% | 3.1% | +13% short build-up | -0.1% | - | -9% | mixed NR7 |
| SBILIFE | 1743.9 | -0.2% | -0.1 | 0.7x | 0.60 | -3.3% | -4.4% | 2.3% | +11% short build-up | -0.0% | - | -18% | mixed NR7 |
| HDFCAMC | 2670.9 | -0.0% | -0.0 | 0.6x | 0.89 | -0.8% | -0.0% | 2.5% | +9% short build-up | -0.1% | - | -8% | up NR7 |
| NAUKRI | 1205.1 | -1.2% | -0.4 | 1.0x | 0.55 | -4.6% | -1.2% | 3.1% | +9% short build-up | -0.1% | - | -13% | mixed |
| COALINDIA | 382.4 | -1.5% | -1.1 | 1.2x | 0.30 | +0.1% | -0.7% | 1.4% | +9% short build-up | -0.0% | 0.9% | -22% | down |
| APOLLOHOSP | 9484.5 | -1.3% | -0.8 | 1.2x | 0.24 | -0.8% | +2.0% | 1.7% | +8% short build-up | -0.0% | - | -2% | up |
| SAGILITY | 42.7 | -0.7% | -0.3 | 0.7x | 0.36 | -2.8% | -7.0% | 2.9% | +8% short build-up | -0.0% | - | -21% | mixed |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| FORCEMOT | 26720.0 | +1.5% | +0.4 | 1.0x | 0.61 | +4.2% | +31.0% | 3.7% | -11% short covering | -0.0% | 1.9% | -1% | up |
| DATAPATTNS | 5217.6 | -1.0% | -0.2 | 0.5x | 0.39 | +3.3% | +26.2% | 4.3% | -17% long unwinding | +0.0% | - | -2% | up |
| GLENMARK | 3329.3 | -0.1% | -0.0 | 0.9x | 0.60 | +6.5% | +22.4% | 3.2% | +14% short build-up | -0.0% | 1.8% | -1% | up NR7 |
| SYRMA | 1698.0 | +0.5% | +0.1 | 1.4x | 0.24 | +6.5% | +18.4% | 3.6% | -35% short covering | -0.0% | - | -7% | up |
| NAVINFLUOR | 11778.0 | +1.2% | +0.4 | 0.4x | 0.73 | +0.8% | +18.3% | 2.8% | -24% short covering | +0.0% | 1.5% | -3% | up |
| LAURUSLABS | 2881.3 | +0.7% | +0.2 | 1.1x | 0.76 | +8.2% | +17.1% | 3.1% | -20% short covering | -0.0% | 1.6% | -1% | up 20d-up |
| BIOCON | 427.5 | -1.1% | -0.4 | 0.5x | 0.30 | +1.2% | +17.0% | 2.5% | -1% | -0.0% | - | -4% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PATANJALI | 296.6 | -1.4% | -0.2 | 0.8x | 0.09 | -10.1% | -27.1% | 6.9% | -11% long unwinding | -0.0% | - | -49% | down |
| ADANIGREEN | 1054.5 | +0.1% | +0.0 | 0.4x | 0.39 | -6.8% | -22.7% | 3.3% | -12% short covering | -0.1% | - | -35% | down |
| CUB | 198.0 | +2.2% | +0.4 | 1.1x | 0.45 | +1.4% | -19.8% | 5.1% | -10% short covering | -0.0% | - | -22% | down |
| WAAREEENER | 1929.2 | +0.3% | +0.1 | 2.5x | 0.05 | -16.8% | -18.9% | 4.2% | -27% short covering | -0.1% | 2.1% | -46% | down |
| KARURVYSYA | 310.3 | +0.8% | +0.2 | 1.2x | 0.95 | -3.8% | -18.1% | 4.5% | -3% short covering | -0.0% | - | -22% | down |
| PIIND | 1293.7 | +1.9% | +0.4 | 0.3x | 0.60 | -1.4% | -17.9% | 4.8% | -10% short covering | +0.0% | - | -62% | down |
| UJJIVANSFB | 51.1 | +2.0% | +0.5 | 0.6x | 0.87 | -0.1% | -15.9% | 3.7% | +2% | -0.0% | - | -31% | down |
| AMBUJACEM | 330.0 | +1.9% | +0.7 | 3.5x | 0.64 | -6.0% | -15.8% | 2.9% | -1% | -0.1% | 12.7% | -42% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOSCHLTD | 3270.0 | +19.6% | +4.8 | 5.0x | 0.99 | +12.6% | +33.2% | 3.4% | +1796% long build-up | -0.1% | 357.7% | -0% | up 20d-up |
| LAURUSLABS | 2881.3 | +0.7% | +0.2 | 1.1x | 0.76 | +8.2% | +17.1% | 3.1% | -20% short covering | -0.0% | 1.6% | -1% | up 20d-up |
| GLENMARK | 3329.3 | -0.1% | -0.0 | 0.9x | 0.60 | +6.5% | +22.4% | 3.2% | +14% short build-up | -0.0% | 1.8% | -1% | up NR7 |
| ETERNAL | 410.5 | +3.1% | +1.3 | 0.9x | 0.99 | +0.9% | +10.4% | 2.4% | +5% long build-up | -0.1% | 1.5% | -1% | up |
| MANKIND | 2840.0 | +1.7% | +0.9 | 0.8x | 1.00 | +1.2% | +5.8% | 1.9% | +1% | -0.0% | - | -1% | up |
| ACUTAAS | 4525.0 | +1.8% | +0.6 | 1.6x | 0.65 | +7.6% | +13.3% | 2.9% | +2% | -0.0% | 2.5% | -1% | up 20d-up |
| MARICO | 961.1 | +1.3% | +0.7 | 0.6x | 1.00 | +1.2% | +2.8% | 2.0% | +4% long build-up | -0.0% | - | -1% | up |
| DIVISLAB | 12887.0 | -0.3% | -0.1 | 0.9x | 0.43 | +2.3% | +10.0% | 2.2% | +5% short build-up | -0.0% | 1.6% | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

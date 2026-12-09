# F&O momentum data for 2026-12-09

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-08).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25935.3, last day +0.05%, 5 days +0.16%. Regime: **drift** (10-day efficiency 0.27, against 20/50-day averages: up).
- India VIX: 14.43.
- Momentum crash risk: **normal** (Nifty -0.8% from its 20-day high, above its 50-day average; VIX 0.95 times its 60-day median).
- Expected index gap: +0.10% (GIFT Nifty 26120.5 against the Nifty futures close 26095.0; GIFT's own change +0.56%). An estimate, not the open.
- Overnight: brent +1.25%, nasdaq +1.17%, spx +0.79%, usdinr -0.20%.
- Flows (units as Upstox reports them): FII cash net -10230 (2026-12-08); DII cash net +14879 (2026-12-08); FII index futures 26% long; FII stock futures 58% long.
- Sector indices, last session and 5 sessions: Bank -0.2% / -0.0%, Financials -0.1% / -0.2%, IT +0.6% / +4.1%, Auto +1.0% / +0.8%, Pharma -0.1% / +2.4%, Metal +0.2% / +0.7%, FMCG +0.1% / +0.1%, Energy +0.1% / -0.8%, Realty +2.0% / -1.5%.

## What past gaps did next (all F&O stocks, about one year, 20680 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5074 | 50% | 64% | +0.02% |
| down 1-2% | 2636 | 53% | 41% | +0.17% |
| down 2-4% | 923 | 43% | 28% | -0.30% |
| down 4+% | 193 | 35% | 13% | -0.63% |
| up 0.5-1% | 7148 | 47% | 69% | -0.02% |
| up 1-2% | 3355 | 51% | 46% | +0.07% |
| up 2-4% | 1026 | 53% | 24% | +0.24% |
| up 4+% | 325 | 39% | 9% | -0.50% |

Futures open interest source: end-of-day snapshot of 2026-12-08.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 2032.9 | 2046.6 | 1861.0 | 2417.7 | 2.8 | -0% | +4.0% | 1.12 | 2026-12-29 |
| NYKAA | UP | 95 | tight base | yes | 370.4 | 372.2 | 349.3 | 417.9 | 2.5 | -0% | +3.2% | 1.03 | 2026-12-29 |
| KALYANKJIL | UP | 94 | tight base | no | 705.9 | 725.5 | 624.0 | 928.5 | 3.3 | -3% | +0.3% | 0.72 | 2026-12-29 |
| KOTAKBANK | UP | 94 | tight base | yes | 518.8 | 538.3 | 499.8 | 615.4 | 3.0 | -3% | -0.2% | 0.88 | 2026-12-29 |
| PAYTM | UP | 93 | tight base | no | 1762.0 | 1856.6 | 1695.5 | 2178.7 | 2.3 | -10% | -3.0% | 0.72 | 2026-12-29 |
| MAHABANK | UP | 93 | tight base | no | 100.1 | 103.0 | 93.8 | 121.4 | 2.7 | -2% | +0.4% | 1.26 | 2026-12-29 |
| ICICIBANK | UP | 92 | tight base | no | 1666.5 | 1689.1 | 1584.9 | 1897.6 | 2.6 | -1% | +1.2% | 0.55 | 2026-12-29 |
| ETERNAL | UP | 92 | tight base | yes | 379.4 | 384.4 | 360.8 | 431.5 | 2.3 | -1% | +1.6% | 0.98 | 2026-12-29 |
| INDHOTEL | UP | 91 | tight base | yes | 904.5 | 927.8 | 877.9 | 1027.7 | 2.4 | -2% | -1.5% | 1.00 | 2026-12-29 |
| RADICO | UP | 91 | tight base | no | 4718.0 | 4820.2 | 4532.0 | 5396.6 | 2.5 | -2% | +2.6% | 1.03 | 2026-12-29 |
| PNB | UP | 90 | tight base | no | 150.1 | 155.2 | 144.7 | 176.2 | 2.2 | -4% | -0.0% | 0.90 | 2026-12-29 |
| PHOENIXLTD | UP | 90 | pullback | no | 2273.0 | 2286.2 | 2176.3 | 2506.1 | 1.2 | -11% | +1.1% | 0.84 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1654.0 | 1563.9 | 1695.0 | 1301.7 | 2.9 | -52% | -1.0% | 1.19 | 2026-12-29 |
| INOXWIND | DOWN | 0 | tight base | yes | 51.3 | 50.6 | 54.5 | 42.9 | 2.2 | -62% | -4.9% | 1.46 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 34.9 | 34.4 | 37.1 | 28.9 | 2.8 | -42% | -4.7% | 1.60 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | yes | 262.1 | 255.1 | 273.8 | 217.7 | 2.7 | -36% | -2.9% | 0.69 | 2026-12-29 |
| SWIGGY | DOWN | 2 | tight base | no | 174.7 | 173.3 | 196.0 | 128.0 | 2.9 | -59% | -9.2% | 0.99 | 2026-12-29 |
| TATAPOWER | DOWN | 4 | tight base | yes | 327.7 | 318.4 | 332.8 | 289.5 | 2.0 | -30% | -0.7% | 1.03 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Chemicals | 7 | +1.9% | -0.1% | +5.0% | 43% |
| 2 | Consumer Durables | 10 | +2.4% | +1.5% | +3.7% | 80% |
| 3 | Realty | 6 | +2.1% | -1.5% | +3.4% | 17% |
| 4 | Healthcare | 17 | +0.0% | +2.6% | +2.8% | 82% |
| 5 | Automobile and Auto Components | 16 | +1.0% | +1.2% | +1.6% | 69% |
| 6 | Information Technology | 13 | +0.4% | +3.7% | +1.1% | 85% |
| 7 | Fast Moving Consumer Goods | 14 | -0.0% | -0.1% | +1.0% | 50% |
| 8 | Financial Services | 55 | +0.0% | -0.7% | +0.7% | 29% |
| 9 | Capital Goods | 27 | +0.7% | -0.2% | -0.9% | 48% |
| 10 | Consumer Services | 9 | -0.3% | -1.5% | -2.1% | 22% |
| 11 | Oil Gas & Consumable Fuels | 9 | +0.8% | +0.8% | -3.6% | 56% |
| 12 | Services | 5 | -0.7% | +0.6% | -4.4% | 60% |
| 13 | Telecommunication | 3 | -0.7% | -1.1% | -6.3% | 33% |
| 14 | Construction | 3 | +0.9% | -2.2% | -7.1% | 33% |
| 15 | Construction Materials | 4 | +1.6% | -2.9% | -7.1% | 0% |
| 16 | Metals & Mining | 10 | -0.1% | +0.7% | -8.2% | 70% |
| 17 | Power | 8 | -0.1% | -1.1% | -10.6% | 12% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| DATAPATTNS | Capital Goods (9) | BHARATFORG 0.64, SOLARINDS 0.62, GVT&D 0.57, GODREJPROP 0.54, LICI 0.53 | BHARATFORG +6.8%, SOLARINDS +1.9%, GVT&D +3.1%, GODREJPROP +4.6%, LICI +0.3% |
| FORCEMOT | Automobile and Auto Components (5) | NAVINFLUOR 0.50 | NAVINFLUOR +3.3% |
| ADANIPOWER | Power (17) | BEL 0.58, ADANIENSOL 0.57, JSWENERGY 0.56, ADANIENT 0.54, ADANIGREEN 0.54 | BEL -2.8%, ADANIENSOL +0.7%, JSWENERGY +0.3%, ADANIENT -1.8%, ADANIGREEN +0.5% |
| ATHERENERG | Automobile and Auto Components (5) | POLYCAB 0.54, ENRIN 0.49 | POLYCAB +4.6%, ENRIN +2.1% |
| BHARATFORG | Automobile and Auto Components (5) | DATAPATTNS 0.64, PIIND 0.63, JINDALSTEL 0.54, CUMMINSIND 0.54, SOLARINDS 0.53 | DATAPATTNS +9.6%, PIIND +1.9%, JINDALSTEL +3.8%, CUMMINSIND -1.1%, SOLARINDS +1.9% |
| SRF | Chemicals (1) | NBCC 0.48, POLYCAB 0.47, BHARATFORG 0.47, DIXON 0.47, ABB 0.47 | NBCC +1.1%, POLYCAB +4.6%, BHARATFORG +6.8%, DIXON +1.4%, ABB +1.0% |
| BEL | Capital Goods (9) | ADANIPOWER 0.58, CGPOWER 0.56, BHEL 0.54, APARINDS 0.53, ADANIENT 0.52 | ADANIPOWER -5.5%, CGPOWER -0.0%, BHEL +0.7%, APARINDS +1.5%, ADANIENT -1.8% |
| TATAELXSI | Information Technology (6) | KPITTECH 0.70, TCS 0.50, LTM 0.50, INFY 0.49, TECHM 0.48 | KPITTECH +1.4%, TCS +0.1%, LTM +1.7%, INFY +0.6%, TECHM -0.5% |
| FORTIS | Healthcare (4) | MAXHEALTH 0.63, APOLLOHOSP 0.46 | MAXHEALTH -1.5%, APOLLOHOSP +0.0% |
| GODREJCP | Fast Moving Consumer Goods (7) | DABUR 0.60, HINDUNILVR 0.54, BRITANNIA 0.46 | DABUR -0.0%, HINDUNILVR +1.1%, BRITANNIA -0.8% |
| HCLTECH | Information Technology (6) | TCS 0.77, INFY 0.68, WIPRO 0.66, LTM 0.66, TECHM 0.62 | TCS +0.1%, INFY +0.6%, WIPRO +0.7%, LTM +1.7%, TECHM -0.5% |
| INFY | Information Technology (6) | TCS 0.73, WIPRO 0.72, TECHM 0.70, HCLTECH 0.68, MPHASIS 0.56 | TCS +0.1%, WIPRO +0.7%, TECHM -0.5%, HCLTECH +2.8%, MPHASIS -0.9% |
| TECHM | Information Technology (6) | TCS 0.76, INFY 0.70, WIPRO 0.68, HCLTECH 0.62, LTM 0.61 | TCS +0.1%, INFY +0.6%, WIPRO +0.7%, HCLTECH +2.8%, LTM +1.7% |
| BANKINDIA | Financial Services (8) | PNB 0.75, CANBK 0.71, BANKBARODA 0.67, UNIONBANK 0.60, INDIANB 0.58 | PNB -1.1%, CANBK -0.8%, BANKBARODA +0.0%, UNIONBANK +0.0%, INDIANB -0.4% |
| NYKAA | Consumer Services (10) | POLYCAB 0.49, PREMIERENE 0.49 | POLYCAB +4.6%, PREMIERENE +2.7% |
| KALYANKJIL | Consumer Durables (2) | SWIGGY 0.50, KEI 0.48 | SWIGGY -1.3%, KEI +4.8% |
| KOTAKBANK | Financial Services (8) | - | - |
| PAYTM | Financial Services (8) | - | - |
| MAHABANK | Financial Services (8) | BANKINDIA 0.57, CANBK 0.51, PNB 0.49, UNIONBANK 0.48, CONCOR 0.48 | BANKINDIA +0.4%, CANBK -0.8%, PNB -1.1%, UNIONBANK +0.0%, CONCOR -0.7% |
| ICICIBANK | Financial Services (8) | - | - |
| ETERNAL | Consumer Services (10) | - | - |
| INDHOTEL | Consumer Services (10) | - | - |
| RADICO | Fast Moving Consumer Goods (7) | VBL 0.57, SUPREMEIND 0.48, GODFRYPHLP 0.46 | VBL +2.6%, SUPREMEIND -0.2%, GODFRYPHLP -0.6% |
| PNB | Financial Services (8) | CANBK 0.79, BANKINDIA 0.75, UNIONBANK 0.73, BANKBARODA 0.71, INDIANB 0.64 | CANBK -0.8%, BANKINDIA +0.4%, UNIONBANK +0.0%, BANKBARODA +0.0%, INDIANB -0.4% |
| PHOENIXLTD | Realty (3) | DLF 0.61, OBEROIRLTY 0.58, PRESTIGE 0.54, GODREJPROP 0.47, SHRIRAMFIN 0.46 | DLF +2.2%, OBEROIRLTY +0.8%, PRESTIGE +2.1%, GODREJPROP +4.6%, SHRIRAMFIN +1.5% |
| PIIND | Chemicals (1) | CUMMINSIND 0.70, BHARATFORG 0.63, SUPREMEIND 0.48 | CUMMINSIND -1.1%, BHARATFORG +6.8%, SUPREMEIND -0.2% |
| INOXWIND | Capital Goods (9) | SUZLON 0.72, RVNL 0.65, JIOFIN 0.64, NBCC 0.62, MUTHOOTFIN 0.60 | SUZLON +0.1%, RVNL +0.9%, JIOFIN -1.4%, NBCC +1.1%, MUTHOOTFIN +2.8% |
| SUZLON | Capital Goods (9) | INOXWIND 0.72, RVNL 0.63, IRFC 0.62, BHEL 0.59, UPL 0.59 | INOXWIND +0.2%, RVNL +0.9%, IRFC -0.1%, BHEL +0.7%, UPL +1.6% |
| TMPV | Automobile and Auto Components (5) | - | - |
| SWIGGY | Consumer Services (10) | KALYANKJIL 0.50, JIOFIN 0.46 | KALYANKJIL +2.5%, JIOFIN -1.4% |
| TATAPOWER | Power (17) | JSWENERGY 0.56, RVNL 0.53, SUPREMEIND 0.52, NBCC 0.50, IRFC 0.49 | JSWENERGY +0.3%, RVNL +0.9%, SUPREMEIND -0.2%, NBCC +1.1%, IRFC -0.1% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| FORCEMOT | 24190.0 | +6.5% | +1.8 | 3.9x | 0.74 | +12.0% | +28.0% | 3.5% | +2% | +0.1% | 2.7% | -9% | up 20d-up |
| ADANIPOWER | 186.9 | -5.5% | -1.6 | 73.0x | 0.49 | -6.8% | -8.5% | 3.5% | +72% short build-up | +0.1% | 2.7% | -26% | mixed 20d-down |
| ATHERENERG | 2032.9 | +5.0% | +1.5 | 1.6x | 0.93 | +4.0% | +11.5% | 3.2% | +8% long build-up | +0.1% | 2.8% | -0% | up 20d-up |
| BHARATFORG | 1967.2 | +6.8% | +2.0 | 9.4x | 0.33 | +8.1% | +13.1% | 3.1% | -1% | +0.1% | 2.0% | -14% | mixed 20d-up |
| SRF | 2722.4 | +3.8% | +1.6 | 5.0x | 0.63 | +5.2% | +10.2% | 2.3% | -3% short covering | +0.1% | 1.5% | -13% | up 20d-up |
| BEL | 409.2 | -2.8% | -1.2 | 2.7x | 0.57 | -2.5% | +2.9% | 2.3% | +5% short build-up | +0.1% | 1.6% | -14% | up |
| TATAELXSI | 3927.0 | -3.5% | -1.0 | 3.0x | 0.21 | +1.5% | +1.3% | 3.6% | +11% short build-up | +0.1% | 2.4% | -34% | up |
| FORTIS | 885.8 | +1.7% | +0.6 | 4.3x | 0.26 | +7.3% | +14.5% | 3.0% | +17% long build-up | +0.1% | 2.0% | -12% | up 20d-up |
| GODREJCP | 898.7 | -2.8% | -1.0 | 1.0x | 0.02 | -3.8% | +5.4% | 3.0% | +12% short build-up | +0.1% | 1.7% | -29% | mixed |
| HCLTECH | 1555.0 | +2.8% | +0.9 | 1.9x | 0.95 | +8.5% | +7.8% | 3.2% | +7% long build-up | +0.1% | 1.9% | -13% | up 20d-up |
| INFY | 1228.9 | +0.6% | +0.2 | 2.2x | 0.47 | +4.4% | +4.9% | 3.1% | +3% long build-up | +0.1% | 1.9% | -29% | up 20d-up |
| TECHM | 958.5 | -0.5% | -0.1 | 2.6x | 0.96 | +3.7% | +4.8% | 3.4% | +10% short build-up | +0.1% | 1.8% | -1% | up |
| BANKINDIA | 176.1 | +0.4% | +0.1 | 1.9x | 0.14 | +6.6% | +26.9% | 3.5% | +3% | +0.1% | 2.3% | -4% | up 20d-up |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| BHARATFORG | 1967.2 | +6.8% | +2.0 | 9.4x | 0.33 | +8.1% | +13.1% | 3.1% | -1% | +0.1% | 2.0% | -14% | mixed 20d-up |
| FORCEMOT | 24190.0 | +6.5% | +1.8 | 3.9x | 0.74 | +12.0% | +28.0% | 3.5% | +2% | +0.1% | 2.7% | -9% | up 20d-up |
| WAAREEENER | 2444.0 | +4.3% | +1.6 | 1.7x | 0.90 | +2.3% | +0.2% | 2.6% | -3% short covering | +0.1% | - | -31% | up |
| SRF | 2722.4 | +3.8% | +1.6 | 5.0x | 0.63 | +5.2% | +10.2% | 2.3% | -3% short covering | +0.1% | 1.5% | -13% | up 20d-up |
| POLYCAB | 7648.0 | +4.6% | +1.5 | 1.3x | 1.00 | +0.9% | -2.4% | 3.0% | +0% | +0.1% | - | -24% | mixed |
| ATHERENERG | 2032.9 | +5.0% | +1.5 | 1.6x | 0.93 | +4.0% | +11.5% | 3.2% | +8% long build-up | +0.1% | 2.8% | -0% | up 20d-up |
| JINDALSTEL | 1151.9 | +3.8% | +1.4 | 1.7x | 1.00 | +0.7% | -0.3% | 2.7% | +0% | +0.1% | - | -12% | up |
| AMBER | 7100.0 | +3.9% | +1.3 | 0.9x | 0.81 | +4.3% | +11.7% | 2.9% | +0% | +0.1% | - | -21% | up 20d-up |
| KEI | 3895.0 | +4.8% | +1.3 | 1.9x | 0.65 | +3.7% | -2.9% | 3.6% | +1% | +0.1% | - | -34% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPOWER | 186.9 | -5.5% | -1.6 | 73.0x | 0.49 | -6.8% | -8.5% | 3.5% | +72% short build-up | +0.1% | 2.7% | -26% | mixed 20d-down |
| BEL | 409.2 | -2.8% | -1.2 | 2.7x | 0.57 | -2.5% | +2.9% | 2.3% | +5% short build-up | +0.1% | 1.6% | -14% | up |
| TATAELXSI | 3927.0 | -3.5% | -1.0 | 3.0x | 0.21 | +1.5% | +1.3% | 3.6% | +11% short build-up | +0.1% | 2.4% | -34% | up |
| GODREJCP | 898.7 | -2.8% | -1.0 | 1.0x | 0.02 | -3.8% | +5.4% | 3.0% | +12% short build-up | +0.1% | 1.7% | -29% | mixed |
| NTPC | 322.5 | -1.9% | -0.8 | 1.6x | 0.17 | -1.5% | -0.1% | 2.4% | +2% | +0.1% | - | -22% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPOWER | 186.9 | -5.5% | -1.6 | 73.0x | 0.49 | -6.8% | -8.5% | 3.5% | +72% short build-up | +0.1% | 2.7% | -26% | mixed 20d-down |
| BHARATFORG | 1967.2 | +6.8% | +2.0 | 9.4x | 0.33 | +8.1% | +13.1% | 3.1% | -1% | +0.1% | 2.0% | -14% | mixed 20d-up |
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| SRF | 2722.4 | +3.8% | +1.6 | 5.0x | 0.63 | +5.2% | +10.2% | 2.3% | -3% short covering | +0.1% | 1.5% | -13% | up 20d-up |
| FORTIS | 885.8 | +1.7% | +0.6 | 4.3x | 0.26 | +7.3% | +14.5% | 3.0% | +17% long build-up | +0.1% | 2.0% | -12% | up 20d-up |
| FORCEMOT | 24190.0 | +6.5% | +1.8 | 3.9x | 0.74 | +12.0% | +28.0% | 3.5% | +2% | +0.1% | 2.7% | -9% | up 20d-up |
| CONCOR | 408.0 | -0.7% | -0.3 | 3.3x | 0.26 | -4.2% | -7.6% | 2.5% | +4% short build-up | +0.1% | - | -25% | down |
| CROMPTON | 194.5 | -0.7% | -0.2 | 3.1x | 0.00 | -9.2% | -10.3% | 3.8% | +2% | +0.1% | - | -37% | mixed |
| TATAELXSI | 3927.0 | -3.5% | -1.0 | 3.0x | 0.21 | +1.5% | +1.3% | 3.6% | +11% short build-up | +0.1% | 2.4% | -34% | up |
| BEL | 409.2 | -2.8% | -1.2 | 2.7x | 0.57 | -2.5% | +2.9% | 2.3% | +5% short build-up | +0.1% | 1.6% | -14% | up |
| TECHM | 958.5 | -0.5% | -0.1 | 2.6x | 0.96 | +3.7% | +4.8% | 3.4% | +10% short build-up | +0.1% | 1.8% | -1% | up |
| INFY | 1228.9 | +0.6% | +0.2 | 2.2x | 0.47 | +4.4% | +4.9% | 3.1% | +3% long build-up | +0.1% | 1.9% | -29% | up 20d-up |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BHARATFORG | 1967.2 | +6.8% | +2.0 | 9.4x | 0.33 | +8.1% | +13.1% | 3.1% | -1% | +0.1% | 2.0% | -14% | mixed 20d-up |
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| SRF | 2722.4 | +3.8% | +1.6 | 5.0x | 0.63 | +5.2% | +10.2% | 2.3% | -3% short covering | +0.1% | 1.5% | -13% | up 20d-up |
| FORTIS | 885.8 | +1.7% | +0.6 | 4.3x | 0.26 | +7.3% | +14.5% | 3.0% | +17% long build-up | +0.1% | 2.0% | -12% | up 20d-up |
| FORCEMOT | 24190.0 | +6.5% | +1.8 | 3.9x | 0.74 | +12.0% | +28.0% | 3.5% | +2% | +0.1% | 2.7% | -9% | up 20d-up |
| INFY | 1228.9 | +0.6% | +0.2 | 2.2x | 0.47 | +4.4% | +4.9% | 3.1% | +3% long build-up | +0.1% | 1.9% | -29% | up 20d-up |
| LTM | 4546.8 | +1.7% | +0.5 | 2.0x | 0.81 | +4.2% | +5.2% | 3.1% | -2% | +0.1% | - | -29% | up 20d-up |
| BANKINDIA | 176.1 | +0.4% | +0.1 | 1.9x | 0.14 | +6.6% | +26.9% | 3.5% | +3% | +0.1% | 2.3% | -4% | up 20d-up |
| HCLTECH | 1555.0 | +2.8% | +0.9 | 1.9x | 0.95 | +8.5% | +7.8% | 3.2% | +7% long build-up | +0.1% | 1.9% | -13% | up 20d-up |
| ATHERENERG | 2032.9 | +5.0% | +1.5 | 1.6x | 0.93 | +4.0% | +11.5% | 3.2% | +8% long build-up | +0.1% | 2.8% | -0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPOWER | 186.9 | -5.5% | -1.6 | 73.0x | 0.49 | -6.8% | -8.5% | 3.5% | +72% short build-up | +0.1% | 2.7% | -26% | mixed 20d-down |
| ADANIENT | 2566.8 | -1.8% | -0.7 | 1.6x | 0.24 | -2.0% | -6.0% | 2.7% | +2% | +0.1% | - | -21% | down 20d-down |
| JIOFIN | 214.3 | -1.4% | -0.7 | 0.9x | 0.06 | -4.1% | -6.8% | 2.2% | +3% | +0.1% | - | -30% | mixed 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HINDUNILVR | 2253.3 | +1.1% | +0.5 | 1.5x | 0.60 | +3.5% | +12.8% | 2.5% | +19% long build-up | +0.1% | - | -9% | up 20d-up |
| FORTIS | 885.8 | +1.7% | +0.6 | 4.3x | 0.26 | +7.3% | +14.5% | 3.0% | +17% long build-up | +0.1% | 2.0% | -12% | up 20d-up |
| CHOLAFIN | 1759.5 | +2.5% | +0.9 | 2.2x | 0.66 | -2.4% | -0.6% | 2.8% | +12% long build-up | +0.1% | - | -10% | mixed |
| APARINDS | 15661.0 | +1.5% | +0.4 | 1.2x | 0.47 | +7.5% | +7.5% | 3.5% | +10% long build-up | -0.0% | - | -19% | mixed |
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| ATHERENERG | 2032.9 | +5.0% | +1.5 | 1.6x | 0.93 | +4.0% | +11.5% | 3.2% | +8% long build-up | +0.1% | 2.8% | -0% | up 20d-up |
| HCLTECH | 1555.0 | +2.8% | +0.9 | 1.9x | 0.95 | +8.5% | +7.8% | 3.2% | +7% long build-up | +0.1% | 1.9% | -13% | up 20d-up |
| MAHABANK | 100.1 | +1.2% | +0.3 | 1.5x | 0.45 | +0.4% | +16.2% | 3.5% | +6% long build-up | +0.1% | 2.5% | -2% | up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPOWER | 186.9 | -5.5% | -1.6 | 73.0x | 0.49 | -6.8% | -8.5% | 3.5% | +72% short build-up | +0.1% | 2.7% | -26% | mixed 20d-down |
| GODREJCP | 898.7 | -2.8% | -1.0 | 1.0x | 0.02 | -3.8% | +5.4% | 3.0% | +12% short build-up | +0.1% | 1.7% | -29% | mixed |
| TATAELXSI | 3927.0 | -3.5% | -1.0 | 3.0x | 0.21 | +1.5% | +1.3% | 3.6% | +11% short build-up | +0.1% | 2.4% | -34% | up |
| TECHM | 958.5 | -0.5% | -0.1 | 2.6x | 0.96 | +3.7% | +4.8% | 3.4% | +10% short build-up | +0.1% | 1.8% | -1% | up |
| MPHASIS | 2458.6 | -0.9% | -0.2 | 1.0x | 0.75 | -0.4% | -2.6% | 3.5% | +8% short build-up | +0.0% | - | -17% | up |
| KARURVYSYA | 338.0 | -2.9% | -0.7 | 0.7x | 0.13 | -4.5% | -9.4% | 4.4% | +7% short build-up | +0.0% | - | -15% | mixed |
| ACUTAAS | 4295.2 | -1.0% | -0.3 | 0.7x | 0.22 | +4.4% | +9.4% | 3.0% | +6% short build-up | +0.1% | - | -2% | up |
| BEL | 409.2 | -2.8% | -1.2 | 2.7x | 0.57 | -2.5% | +2.9% | 2.3% | +5% short build-up | +0.1% | 1.6% | -14% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DATAPATTNS | 4812.0 | +9.6% | +2.4 | 6.5x | 0.47 | +8.9% | +29.9% | 3.7% | +9% long build-up | +0.0% | 3.1% | -4% | up 20d-up |
| FORCEMOT | 24190.0 | +6.5% | +1.8 | 3.9x | 0.74 | +12.0% | +28.0% | 3.5% | +2% | +0.1% | 2.7% | -9% | up 20d-up |
| BANKINDIA | 176.1 | +0.4% | +0.1 | 1.9x | 0.14 | +6.6% | +26.9% | 3.5% | +3% | +0.1% | 2.3% | -4% | up 20d-up |
| NAVINFLUOR | 11410.0 | +3.3% | +1.1 | 1.1x | 0.99 | +7.5% | +25.9% | 2.9% | +1% | -0.0% | - | -0% | up 20d-up |
| POLICYBZR | 1198.6 | -0.9% | -0.2 | 0.2x | 0.33 | +0.7% | +23.9% | 4.2% | +0% | +0.1% | - | -39% | up NR7 |
| PNB | 150.1 | -1.1% | -0.4 | 0.5x | 0.02 | -0.0% | +19.6% | 3.1% | +1% | +0.1% | 2.1% | -4% | up |
| KALYANKJIL | 705.9 | +2.5% | +0.5 | 0.7x | 0.70 | +0.3% | +19.2% | 4.4% | +5% long build-up | +0.1% | 2.6% | -3% | up |
| VOLTAS | 1251.0 | +3.8% | +1.1 | 0.9x | 0.98 | +5.7% | +18.4% | 3.4% | +2% | +0.1% | - | -21% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1568.2 | +0.5% | +0.1 | 0.4x | 0.62 | -1.2% | -28.3% | 7.0% | -0% | +0.1% | - | -32% | down NR7 |
| INOXWIND | 51.3 | +0.2% | +0.1 | 0.8x | 0.23 | -4.9% | -21.5% | 3.4% | -0% | +0.1% | 3.1% | -62% | down |
| KAYNES | 2743.0 | +0.7% | +0.2 | 0.5x | 0.23 | +0.8% | -15.9% | 3.7% | -1% | +0.0% | - | -50% | down |
| ASHOKLEY | 151.8 | +1.1% | +0.3 | 0.6x | 0.61 | +2.5% | -14.7% | 3.1% | -0% | +0.1% | - | -30% | mixed NR7 |
| MANAPPURAM | 275.9 | +2.6% | +0.7 | 1.0x | 0.79 | +4.1% | -14.6% | 3.8% | +3% | +0.1% | - | -28% | down |
| ADANIGREEN | 1210.5 | +0.5% | +0.1 | 0.4x | 0.77 | -0.4% | -14.6% | 3.8% | +0% | +0.1% | - | -26% | mixed |
| TATASTEEL | 165.6 | +1.9% | +0.6 | 0.8x | 0.84 | +1.6% | -12.9% | 3.0% | -2% | +0.1% | - | -26% | down |
| TMPV | 262.1 | +0.6% | +0.2 | 0.5x | 0.46 | -2.9% | -11.2% | 2.7% | +0% | +0.1% | 1.9% | -36% | down |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GAIL | 201.0 | +2.3% | +1.0 | 1.1x | 1.00 | +5.3% | +8.8% | 2.3% | +1% | +0.1% | - | +0% | up 20d-up |
| NAVINFLUOR | 11410.0 | +3.3% | +1.1 | 1.1x | 0.99 | +7.5% | +25.9% | 2.9% | +1% | -0.0% | - | -0% | up 20d-up |
| NYKAA | 370.4 | +2.0% | +0.8 | 1.1x | 0.90 | +3.2% | +5.5% | 2.5% | -0% | +0.1% | 1.7% | -0% | up 20d-up |
| ATHERENERG | 2032.9 | +5.0% | +1.5 | 1.6x | 0.93 | +4.0% | +11.5% | 3.2% | +8% long build-up | +0.1% | 2.8% | -0% | up 20d-up |
| DRREDDY | 1446.8 | +0.7% | +0.3 | 1.5x | 0.82 | +5.0% | +5.6% | 2.1% | -0% | +0.0% | - | -0% | up 20d-up |
| 360ONE | 1249.0 | +1.7% | +0.7 | 0.8x | 0.82 | +2.1% | +10.1% | 2.5% | +1% | +0.1% | - | -0% | up |
| COFORGE | 2268.5 | +0.7% | +0.2 | 0.5x | 0.84 | +9.0% | +9.5% | 3.9% | +2% | +0.0% | - | -0% | up 20d-up |
| MCX | 4116.0 | +1.1% | +0.3 | 0.6x | 0.79 | +3.2% | +15.7% | 3.6% | +0% | +0.1% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

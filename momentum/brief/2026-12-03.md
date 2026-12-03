# F&O momentum data for 2026-12-03

Built 08:10 on the VM from Upstox. 218 stocks, 0 failed. Prices are the last completed session (2026-12-02).
Numbers here are measured. Reasons are not: this file cannot tell why a stock moved.

Notes: BSE filings not read (HTTP 403 for https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w: <); the report's web search is the fallback

## Market

- Nifty: close 25670.0, last day -0.86%, 5 days -0.58%. Regime: **chop** (10-day efficiency 0.09, against 20/50-day averages: up).
- India VIX: 16.10.
- Momentum crash risk: **normal** (Nifty -1.8% from its 20-day high, above its 50-day average; VIX 1.06 times its 60-day median).
- Expected index gap: +0.67% (GIFT Nifty 25920.5 against the Nifty futures close 25747.7; GIFT's own change +0.17%). An estimate, not the open.
- Overnight: brent +1.13%, nasdaq -0.18%, spx +0.16%, usdinr +0.52%.
- Flows (units as Upstox reports them): FII cash net +1288 (2026-12-02); DII cash net +2268 (2026-12-02); FII index futures 23% long; FII stock futures 57% long.
- Sector indices, last session and 5 sessions: Bank -0.6% / +0.1%, Financials -0.7% / -0.5%, IT -2.2% / +1.1%, Auto +0.1% / -2.2%, Pharma +0.0% / +2.2%, Metal -0.2% / +2.8%, FMCG -1.4% / -2.5%, Energy -0.9% / +1.3%, Realty -1.0% / +1.8%.

## What past gaps did next (all F&O stocks, about one year, 20629 gaps)

Kept going = closed beyond the open in the gap's direction. Filled = traded back to the previous close that day.

| Gap | Count | Kept going | Filled | Average open-to-close in the gap's direction |
|---|---|---|---|---|
| down 0.5-1% | 5078 | 50% | 64% | +0.02% |
| down 1-2% | 2634 | 52% | 41% | +0.17% |
| down 2-4% | 922 | 43% | 29% | -0.30% |
| down 4+% | 193 | 35% | 13% | -0.64% |
| up 0.5-1% | 7109 | 46% | 69% | -0.03% |
| up 1-2% | 3347 | 50% | 46% | +0.06% |
| up 2-4% | 1023 | 53% | 24% | +0.24% |
| up 4+% | 323 | 39% | 9% | -0.52% |

Futures open interest source: end-of-day snapshot of 2026-12-02.

## Swing candidates (rules v3)

Strong 6- and 12-month momentum adjusted for volatility (NSE's momentum-index method), within 15% of the
52-week high, in a tight base or an orderly pullback. Enter only on a close above the trigger; stop below
the base. Shorts (weak momentum near the 52-week low) need futures or puts.

| Stock | Dir | Momentum pct | Setup | Volume drying up | Close | Trigger | Stop | Target 2R | Risk (ATRs) | From 52w high | 5d | Options IV vs realised | Expiry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | UP | 99 | tight base | yes | 1950.0 | 2009.5 | 1861.0 | 2306.6 | 2.2 | -4% | +4.2% | 0.98 | 2026-12-29 |
| ACUTAAS | UP | 97 | tight base | yes | 4135.0 | 4179.8 | 3720.2 | 5098.9 | 3.2 | -1% | +3.6% | 1.64 | 2026-12-29 |
| KALYANKJIL | UP | 97 | tight base | no | 711.0 | 715.9 | 617.0 | 913.6 | 3.0 | -3% | +11.7% | 0.75 | 2026-12-29 |
| KOTAKBANK | UP | 95 | tight base | yes | 519.4 | 526.3 | 492.0 | 595.0 | 3.0 | -1% | +2.0% | 0.94 | 2026-12-29 |
| AUROPHARMA | UP | 94 | tight base | no | 1830.0 | 1863.6 | 1778.0 | 2034.7 | 2.1 | -2% | -0.7% | 0.85 | 2026-12-29 |
| INDHOTEL | UP | 94 | tight base | yes | 921.0 | 927.9 | 874.0 | 1035.7 | 2.5 | -1% | +1.9% | 1.00 | 2026-12-29 |
| ICICIBANK | UP | 94 | tight base | no | 1650.0 | 1689.0 | 1584.9 | 1897.1 | 2.7 | -2% | +0.6% | 0.50 | 2026-12-29 |
| PAYTM | UP | 93 | tight base | no | 1747.0 | 1930.0 | 1664.3 | 2461.3 | 3.3 | -11% | +1.6% | 0.75 | 2026-12-29 |
| NYKAA | UP | 92 | tight base | no | 360.4 | 367.9 | 349.3 | 404.9 | 2.2 | -2% | +0.7% | 1.19 | 2026-12-29 |
| PNB | UP | 92 | tight base | no | 149.8 | 157.0 | 145.2 | 180.4 | 2.4 | -4% | +0.8% | 0.97 | 2026-12-29 |
| MAHABANK | UP | 91 | tight base | no | 99.6 | 101.7 | 93.8 | 117.6 | 2.5 | -2% | +0.9% | 0.99 | 2026-12-29 |
| ETERNAL | UP | 90 | tight base | no | 373.6 | 383.0 | 356.5 | 436.1 | 2.6 | -2% | +0.5% | 0.90 | 2026-12-29 |
| PIIND | DOWN | 0 | tight base | no | 1620.5 | 1564.0 | 1695.0 | 1301.9 | 3.0 | -53% | +2.8% | 0.45 | 2026-12-29 |
| INOXWIND | DOWN | 1 | tight base | yes | 53.3 | 52.0 | 59.7 | 36.5 | 3.4 | -62% | +1.8% | 1.03 | 2026-12-29 |
| SUZLON | DOWN | 1 | tight base | yes | 35.6 | 35.4 | 37.4 | 31.5 | 2.0 | -41% | -1.4% | 1.15 | 2026-12-29 |
| TMPV | DOWN | 2 | tight base | no | 262.9 | 250.6 | 273.8 | 204.1 | 2.5 | -36% | +0.3% | 0.65 | 2026-12-29 |
| RVNL | DOWN | 3 | tight base | no | 187.4 | 183.3 | 195.9 | 158.2 | 1.9 | -53% | +1.2% | 1.05 | 2026-12-29 |
| SWIGGY | DOWN | 3 | tight base | no | 193.0 | 175.5 | 196.0 | 134.4 | 2.8 | -54% | +9.0% | 0.92 | 2026-12-29 |

## Industry strength among F&O stocks (source: NSE Nifty 500 list)

Ranked by median 20-session strength against Nifty. Industries need 3+ F&O members.

| Rank | Industry | Members | Median last day | Median 5d | Median vs Nifty 20d | Share up 5d |
|---|---|---|---|---|---|---|
| 1 | Realty | 6 | -1.3% | +1.9% | +6.7% | 50% |
| 2 | Financial Services | 55 | -1.1% | -0.7% | +1.7% | 42% |
| 3 | Services | 5 | -1.1% | -2.8% | +0.7% | 0% |
| 4 | Consumer Durables | 10 | -0.7% | -2.4% | -0.6% | 20% |
| 5 | Healthcare | 17 | -0.7% | -0.0% | -0.7% | 41% |
| 6 | Chemicals | 7 | -0.5% | +2.8% | -1.0% | 71% |
| 7 | Consumer Services | 9 | +0.0% | +0.5% | -2.0% | 56% |
| 8 | Fast Moving Consumer Goods | 14 | -1.5% | -2.8% | -2.1% | 14% |
| 9 | Automobile and Auto Components | 16 | +0.1% | +0.3% | -3.3% | 56% |
| 10 | Construction Materials | 4 | -1.6% | -2.4% | -4.1% | 0% |
| 11 | Oil Gas & Consumable Fuels | 9 | -1.1% | -0.5% | -6.0% | 44% |
| 12 | Construction | 3 | -2.1% | -1.1% | -6.1% | 33% |
| 13 | Capital Goods | 27 | -0.5% | +5.0% | -6.8% | 89% |
| 14 | Information Technology | 13 | -1.8% | +0.4% | -7.3% | 69% |
| 15 | Metals & Mining | 10 | -0.5% | +2.5% | -7.7% | 90% |
| 16 | Power | 8 | -1.1% | +0.4% | -8.7% | 50% |
| 17 | Telecommunication | 3 | -2.2% | -1.0% | -10.9% | 0% |

## Industry and peers of focus and swing stocks

Peers = F&O stocks whose daily moves (market move removed) tracked this stock most closely over 60 sessions.
When a stock has news, check whether its peers have moved yet.

| Stock | Industry (rank) | Peers (correlation) | Peers' last day |
|---|---|---|---|
| TRENT | Consumer Services (7) | PGEL 0.49, NAVINFLUOR 0.45 | PGEL -0.2%, NAVINFLUOR +2.8% |
| FORCEMOT | Automobile and Auto Components (9) | NAVINFLUOR 0.52 | NAVINFLUOR +2.8% |
| DIVISLAB | Healthcare (5) | LAURUSLABS 0.57, AUROPHARMA 0.48, SUNPHARMA 0.47, SONACOMS 0.47 | LAURUSLABS +2.1%, AUROPHARMA -1.2%, SUNPHARMA -0.9%, SONACOMS -0.4% |
| NAVINFLUOR | Chemicals (6) | FORCEMOT 0.52, SONACOMS 0.49, LODHA 0.47, TRENT 0.45 | FORCEMOT +5.2%, SONACOMS -0.4%, LODHA -1.8%, TRENT +3.8% |
| BPCL | Oil Gas & Consumable Fuels (11) | HINDPETRO 0.62, IOC 0.57, ADANIGREEN 0.50 | HINDPETRO -3.2%, IOC -1.7%, ADANIGREEN +0.4% |
| GODFRYPHLP | Fast Moving Consumer Goods (8) | SUPREMEIND 0.59, COLPAL 0.55, LICI 0.52, BHARATFORG 0.51, BDL 0.51 | SUPREMEIND -1.7%, COLPAL -2.3%, LICI -1.0%, BHARATFORG -1.5%, BDL -0.8% |
| APARINDS | Capital Goods (13) | ASTRAL 0.57, ENRIN 0.54, BEL 0.54, CGPOWER 0.52, BHEL 0.52 | ASTRAL -0.2%, ENRIN +0.8%, BEL -0.5%, CGPOWER +0.0%, BHEL +0.0% |
| CONCOR | Services (3) | UNOMINDA 0.53, RVNL 0.53, GODFRYPHLP 0.50, DATAPATTNS 0.49, IRFC 0.49 | UNOMINDA +0.4%, RVNL -2.9%, GODFRYPHLP -4.7%, DATAPATTNS -1.1%, IRFC -2.4% |
| PIIND | Chemicals (6) | CUMMINSIND 0.70, BHARATFORG 0.62, SUPREMEIND 0.45, GODFRYPHLP 0.45 | CUMMINSIND -0.1%, BHARATFORG -1.5%, SUPREMEIND -1.7%, GODFRYPHLP -4.7% |
| CUB | Financial Services (2) | BANKINDIA 0.50 | BANKINDIA -0.2% |
| LODHA | Realty (1) | OBEROIRLTY 0.68, DLF 0.67, GODREJPROP 0.64, KFINTECH 0.60, PRESTIGE 0.59 | OBEROIRLTY -0.1%, DLF -1.2%, GODREJPROP -2.7%, KFINTECH -1.8%, PRESTIGE -1.3% |
| MANAPPURAM | Financial Services (2) | MUTHOOTFIN 0.70, HINDZINC 0.60, NAM-INDIA 0.57, INOXWIND 0.51, VEDL 0.50 | MUTHOOTFIN -1.1%, HINDZINC +0.1%, NAM-INDIA -3.3%, INOXWIND -1.3%, VEDL -1.9% |
| HAL | Capital Goods (13) | BDL 0.65, ABB 0.61, SOLARINDS 0.60, BEL 0.54, DATAPATTNS 0.54 | BDL -0.8%, ABB +1.5%, SOLARINDS +0.2%, BEL -0.5%, DATAPATTNS -1.1% |
| HYUNDAI | Automobile and Auto Components (9) | IRFC 0.45 | IRFC -2.4% |
| APLAPOLLO | Capital Goods (13) | TATASTEEL 0.57 | TATASTEEL -1.0% |
| KALYANKJIL | Consumer Durables (4) | SWIGGY 0.48 | SWIGGY +0.3% |
| POLICYBZR | Financial Services (2) | MFSL 0.57, LTF 0.49 | MFSL -1.7%, LTF -1.1% |
| ACUTAAS | Healthcare (5) | ATHERENERG 0.47 | ATHERENERG -0.3% |
| ATHERENERG | Automobile and Auto Components (9) | POLYCAB 0.50, ACUTAAS 0.47, ENRIN 0.47 | POLYCAB -0.5%, ACUTAAS +0.5%, ENRIN +0.8% |
| KOTAKBANK | Financial Services (2) | - | - |
| AUROPHARMA | Healthcare (5) | LAURUSLABS 0.48, DIVISLAB 0.48, SONACOMS 0.46 | LAURUSLABS +2.1%, DIVISLAB +2.6%, SONACOMS -0.4% |
| INDHOTEL | Consumer Services (7) | - | - |
| ICICIBANK | Financial Services (2) | - | - |
| PAYTM | Financial Services (2) | - | - |
| NYKAA | Consumer Services (7) | GVT&D 0.47, POLYCAB 0.46, PREMIERENE 0.45 | GVT&D -2.6%, POLYCAB -0.5%, PREMIERENE -1.2% |
| PNB | Financial Services (2) | CANBK 0.78, BANKINDIA 0.75, BANKBARODA 0.72, UNIONBANK 0.71, INDIANB 0.62 | CANBK -0.9%, BANKINDIA -0.2%, BANKBARODA +0.2%, UNIONBANK -1.7%, INDIANB -0.7% |
| MAHABANK | Financial Services (2) | BANKINDIA 0.60, CANBK 0.52, PNB 0.50, UNIONBANK 0.49, KARURVYSYA 0.48 | BANKINDIA -0.2%, CANBK -0.9%, PNB -0.2%, UNIONBANK -1.7%, KARURVYSYA -0.3% |
| ETERNAL | Consumer Services (7) | - | - |
| INOXWIND | Capital Goods (13) | SUZLON 0.72, RVNL 0.64, JIOFIN 0.62, HINDZINC 0.59, NBCC 0.59 | SUZLON -2.6%, RVNL -2.9%, JIOFIN -1.8%, HINDZINC +0.1%, NBCC -2.1% |
| SUZLON | Capital Goods (13) | INOXWIND 0.72, RVNL 0.61, IRFC 0.61, BHEL 0.57, UPL 0.57 | INOXWIND -1.3%, RVNL -2.9%, IRFC -2.4%, BHEL +0.0%, UPL -1.4% |
| TMPV | Automobile and Auto Components (9) | - | - |
| RVNL | Construction (12) | IRFC 0.77, HINDZINC 0.70, BDL 0.68, INOXWIND 0.64, SUZLON 0.61 | IRFC -2.4%, HINDZINC +0.1%, BDL -0.8%, INOXWIND -1.3%, SUZLON -2.6% |
| SWIGGY | Consumer Services (7) | IDEA 0.48, KALYANKJIL 0.48, JIOFIN 0.46, JSWENERGY 0.45 | IDEA -1.6%, KALYANKJIL +1.0%, JIOFIN -1.8%, JSWENERGY -1.5% |

## Focus list: stocks on two or more lists below

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |
| FORCEMOT | 22725.0 | +5.2% | +1.5 | 2.2x | 0.88 | +11.4% | +27.8% | 3.3% | +2% | +0.6% | 2.4% | -14% | up 20d-up |
| DIVISLAB | 12450.0 | +2.6% | +1.0 | 0.8x | 1.00 | +6.3% | +23.7% | 2.5% | +2% | +0.4% | 1.8% | +0% | up 20d-up |
| NAVINFLUOR | 10910.0 | +2.8% | +0.9 | 0.6x | 1.00 | +9.6% | +27.9% | 3.1% | +1% | -0.1% | 6.3% | +0% | up 20d-up |
| BPCL | 290.9 | -3.9% | -1.6 | 1.6x | 0.07 | -6.1% | -2.0% | 2.6% | +4% short build-up | +0.8% | 1.8% | -26% | mixed 20d-down |
| GODFRYPHLP | 1785.0 | -4.7% | -1.4 | 1.7x | 0.09 | +1.3% | +2.9% | 3.5% | +12% short build-up | +0.9% | 2.5% | -40% | down |
| APARINDS | 15010.0 | +3.0% | +0.8 | 3.1x | 0.65 | +5.3% | -3.3% | 3.5% | +142% long build-up | -0.1% | 3.1% | -22% | mixed |
| CONCOR | 414.0 | -2.8% | -1.3 | 0.9x | 0.08 | -2.8% | -1.2% | 2.3% | +4% short build-up | +0.5% | 1.8% | -24% | down 20d-down |
| PIIND | 1620.5 | -3.0% | -1.1 | 0.8x | 0.04 | +2.8% | -25.8% | 2.7% | +4% short build-up | -0.1% | 2.0% | -53% | down |
| CUB | 236.7 | +2.9% | +0.7 | 1.6x | 0.95 | -4.2% | +14.3% | 4.0% | +9% long build-up | +0.4% | 2.7% | -7% | up |
| LODHA | 1248.4 | -1.8% | -0.5 | 1.6x | 0.00 | +3.9% | +17.7% | 4.0% | +9% short build-up | +0.9% | 2.5% | -7% | up |
| MANAPPURAM | 260.2 | -1.8% | -0.4 | 0.7x | 0.21 | -2.7% | -14.6% | 4.3% | -1% | +0.6% | 3.8% | -32% | down 20d-down |
| HAL | 5460.0 | +0.9% | +0.4 | 1.5x | 0.74 | +10.6% | +10.1% | 2.5% | +0% | +0.4% | 1.7% | -1% | up 20d-up |
| HYUNDAI | 1958.0 | -1.1% | -0.3 | 0.9x | 0.18 | -7.3% | -3.5% | 3.4% | +8% short build-up | +0.7% | 2.0% | -19% | mixed 20d-down |
| APLAPOLLO | 1620.0 | +2.0% | +0.3 | 4.2x | 0.41 | +9.8% | -24.8% | 7.1% | +0% | +0.6% | 2.4% | -30% | down |
| KALYANKJIL | 711.0 | +1.0% | +0.2 | 0.9x | 0.92 | +11.7% | +39.9% | 4.7% | +10% long build-up | +0.4% | 2.8% | -3% | up |
| POLICYBZR | 1200.7 | +0.9% | +0.2 | 0.6x | 0.94 | +6.8% | +29.4% | 4.9% | +4% long build-up | +0.9% | 2.9% | -39% | mixed |
| ACUTAAS | 4135.0 | +0.5% | +0.1 | 0.7x | 1.00 | +3.6% | +5.9% | 3.5% | +9% long build-up | +0.3% | 3.0% | -1% | up NR7 |

## Biggest up-moves last session (in units of the stock's normal daily range)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FORCEMOT | 22725.0 | +5.2% | +1.5 | 2.2x | 0.88 | +11.4% | +27.8% | 3.3% | +2% | +0.6% | 2.4% | -14% | up 20d-up |
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |
| DIVISLAB | 12450.0 | +2.6% | +1.0 | 0.8x | 1.00 | +6.3% | +23.7% | 2.5% | +2% | +0.4% | 1.8% | +0% | up 20d-up |
| NAVINFLUOR | 10910.0 | +2.8% | +0.9 | 0.6x | 1.00 | +9.6% | +27.9% | 3.1% | +1% | -0.1% | 6.3% | +0% | up 20d-up |
| ADANIPORTS | 1904.0 | +1.9% | +0.9 | 1.3x | 0.69 | -1.2% | +2.0% | 2.2% | -1% | +0.4% | - | -4% | mixed |
| APARINDS | 15010.0 | +3.0% | +0.8 | 3.1x | 0.65 | +5.3% | -3.3% | 3.5% | +142% long build-up | -0.1% | 3.1% | -22% | mixed |

## Biggest down-moves last session

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPCL | 290.9 | -3.9% | -1.6 | 1.6x | 0.07 | -6.1% | -2.0% | 2.6% | +4% short build-up | +0.8% | 1.8% | -26% | mixed 20d-down |
| GODFRYPHLP | 1785.0 | -4.7% | -1.4 | 1.7x | 0.09 | +1.3% | +2.9% | 3.5% | +12% short build-up | +0.9% | 2.5% | -40% | down |
| VMM | 93.0 | -4.3% | -1.4 | 0.9x | 0.00 | -1.9% | +2.5% | 3.1% | +2% | +0.7% | - | -33% | down |
| HINDPETRO | 371.5 | -3.2% | -1.3 | 1.2x | 0.16 | -5.0% | +5.4% | 2.5% | +4% short build-up | +0.8% | - | -27% | mixed |
| TCS | 2522.3 | -3.9% | -1.3 | 1.0x | 0.12 | +0.2% | +0.9% | 3.1% | +1% | +0.4% | - | -25% | up |
| CONCOR | 414.0 | -2.8% | -1.3 | 0.9x | 0.08 | -2.8% | -1.2% | 2.3% | +4% short build-up | +0.5% | 1.8% | -24% | down 20d-down |
| INDIGO | 5470.0 | -3.1% | -1.3 | 0.8x | 0.23 | -4.4% | +8.9% | 2.5% | +4% short build-up | +0.7% | - | -8% | mixed |
| PIIND | 1620.5 | -3.0% | -1.1 | 0.8x | 0.04 | +2.8% | -25.8% | 2.7% | +4% short build-up | -0.1% | 2.0% | -53% | down |
| SAGILITY | 43.5 | -3.0% | -1.1 | 0.7x | 0.07 | -5.1% | +2.8% | 2.9% | +1% | +0.1% | - | -20% | mixed |
| BRITANNIA | 4870.0 | -2.8% | -1.0 | 1.2x | 0.10 | -4.1% | -1.2% | 2.7% | +3% | +0.4% | - | -22% | mixed |

## Unusual volume last session (against its own 20-day average)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APLAPOLLO | 1620.0 | +2.0% | +0.3 | 4.2x | 0.41 | +9.8% | -24.8% | 7.1% | +0% | +0.6% | 2.4% | -30% | down |
| APARINDS | 15010.0 | +3.0% | +0.8 | 3.1x | 0.65 | +5.3% | -3.3% | 3.5% | +142% long build-up | -0.1% | 3.1% | -22% | mixed |
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |
| FORCEMOT | 22725.0 | +5.2% | +1.5 | 2.2x | 0.88 | +11.4% | +27.8% | 3.3% | +2% | +0.6% | 2.4% | -14% | up 20d-up |
| DRREDDY | 1365.8 | -0.9% | -0.5 | 1.9x | 0.50 | -2.3% | -0.2% | 1.9% | +6% short build-up | +0.2% | - | -3% | mixed |
| INDUSTOWER | 378.0 | -2.2% | -1.0 | 1.9x | 0.23 | -1.0% | -3.1% | 2.3% | +1% | +0.4% | - | -22% | mixed |
| GODFRYPHLP | 1785.0 | -4.7% | -1.4 | 1.7x | 0.09 | +1.3% | +2.9% | 3.5% | +12% short build-up | +0.9% | 2.5% | -40% | down |
| CUB | 236.7 | +2.9% | +0.7 | 1.6x | 0.95 | -4.2% | +14.3% | 4.0% | +9% long build-up | +0.4% | 2.7% | -7% | up |
| ABCAPITAL | 412.7 | -2.0% | -0.7 | 1.6x | 0.18 | -2.2% | +8.3% | 3.0% | +3% | +0.9% | - | -4% | up |
| BPCL | 290.9 | -3.9% | -1.6 | 1.6x | 0.07 | -6.1% | -2.0% | 2.6% | +4% short build-up | +0.8% | 1.8% | -26% | mixed 20d-down |
| LODHA | 1248.4 | -1.8% | -0.5 | 1.6x | 0.00 | +3.9% | +17.7% | 4.0% | +9% short build-up | +0.9% | 2.5% | -7% | up |
| SWIGGY | 193.0 | +0.3% | +0.1 | 1.6x | 0.55 | +9.0% | +9.2% | 3.8% | +3% long build-up | +0.7% | 2.6% | -54% | mixed |

## Closed above the 20-day high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |
| FORCEMOT | 22725.0 | +5.2% | +1.5 | 2.2x | 0.88 | +11.4% | +27.8% | 3.3% | +2% | +0.6% | 2.4% | -14% | up 20d-up |
| HAL | 5460.0 | +0.9% | +0.4 | 1.5x | 0.74 | +10.6% | +10.1% | 2.5% | +0% | +0.4% | 1.7% | -1% | up 20d-up |
| ABB | 7450.0 | +1.5% | +0.6 | 1.4x | 0.74 | +6.0% | +12.8% | 2.6% | +2% | +0.4% | - | -6% | up 20d-up |
| DIVISLAB | 12450.0 | +2.6% | +1.0 | 0.8x | 1.00 | +6.3% | +23.7% | 2.5% | +2% | +0.4% | 1.8% | +0% | up 20d-up |
| NAVINFLUOR | 10910.0 | +2.8% | +0.9 | 0.6x | 1.00 | +9.6% | +27.9% | 3.1% | +1% | -0.1% | 6.3% | +0% | up 20d-up |

## Closed below the 20-day low

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPCL | 290.9 | -3.9% | -1.6 | 1.6x | 0.07 | -6.1% | -2.0% | 2.6% | +4% short build-up | +0.8% | 1.8% | -26% | mixed 20d-down |
| NAM-INDIA | 952.0 | -3.3% | -0.8 | 1.0x | 0.05 | -7.6% | -3.2% | 4.2% | +1% | +0.7% | - | -25% | mixed 20d-down |
| HYUNDAI | 1958.0 | -1.1% | -0.3 | 0.9x | 0.18 | -7.3% | -3.5% | 3.4% | +8% short build-up | +0.7% | 2.0% | -19% | mixed 20d-down |
| CONCOR | 414.0 | -2.8% | -1.3 | 0.9x | 0.08 | -2.8% | -1.2% | 2.3% | +4% short build-up | +0.5% | 1.8% | -24% | down 20d-down |
| MANAPPURAM | 260.2 | -1.8% | -0.4 | 0.7x | 0.21 | -2.7% | -14.6% | 4.3% | -1% | +0.6% | 3.8% | -32% | down 20d-down |

## Futures: price up with open interest up (long build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | 15010.0 | +3.0% | +0.8 | 3.1x | 0.65 | +5.3% | -3.3% | 3.5% | +142% long build-up | -0.1% | 3.1% | -22% | mixed |
| KALYANKJIL | 711.0 | +1.0% | +0.2 | 0.9x | 0.92 | +11.7% | +39.9% | 4.7% | +10% long build-up | +0.4% | 2.8% | -3% | up |
| ACUTAAS | 4135.0 | +0.5% | +0.1 | 0.7x | 1.00 | +3.6% | +5.9% | 3.5% | +9% long build-up | +0.3% | 3.0% | -1% | up NR7 |
| CUB | 236.7 | +2.9% | +0.7 | 1.6x | 0.95 | -4.2% | +14.3% | 4.0% | +9% long build-up | +0.4% | 2.7% | -7% | up |
| ASHOKLEY | 151.8 | +2.5% | +0.7 | 1.3x | 0.79 | -3.9% | -0.6% | 3.7% | +6% long build-up | +0.9% | - | -30% | mixed |
| ICICIBANK | 1650.0 | +0.2% | +0.1 | 0.7x | 1.00 | +0.6% | +15.8% | 2.4% | +4% long build-up | +0.9% | 1.2% | -2% | up NR7 |
| POLICYBZR | 1200.7 | +0.9% | +0.2 | 0.6x | 0.94 | +6.8% | +29.4% | 4.9% | +4% long build-up | +0.9% | 2.9% | -39% | mixed |
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |

## Futures: price down with open interest up (short build-up)

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAYTM | 1747.0 | -3.8% | -0.9 | 1.4x | 0.35 | +1.6% | +1.6% | 4.6% | +16% short build-up | +0.5% | 2.4% | -11% | mixed |
| KFINTECH | 956.0 | -1.8% | -0.6 | 0.5x | 0.20 | +2.4% | +11.0% | 3.3% | +14% short build-up | +0.6% | - | -14% | up |
| GODFRYPHLP | 1785.0 | -4.7% | -1.4 | 1.7x | 0.09 | +1.3% | +2.9% | 3.5% | +12% short build-up | +0.9% | 2.5% | -40% | down |
| LODHA | 1248.4 | -1.8% | -0.5 | 1.6x | 0.00 | +3.9% | +17.7% | 4.0% | +9% short build-up | +0.9% | 2.5% | -7% | up |
| LUPIN | 2136.6 | -0.7% | -0.3 | 0.8x | 0.47 | +6.6% | +6.0% | 2.2% | +9% short build-up | +0.4% | - | -16% | up |
| HYUNDAI | 1958.0 | -1.1% | -0.3 | 0.9x | 0.18 | -7.3% | -3.5% | 3.4% | +8% short build-up | +0.7% | 2.0% | -19% | mixed 20d-down |
| TITAN | 4600.7 | -2.3% | -0.9 | 1.1x | 0.17 | -1.8% | +0.8% | 2.6% | +7% short build-up | +0.5% | - | -11% | mixed |
| OBEROIRLTY | 1955.5 | -0.1% | -0.0 | 1.4x | 0.23 | +4.7% | +16.6% | 2.9% | +6% short build-up | +0.7% | - | -2% | up |

## Strongest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KALYANKJIL | 711.0 | +1.0% | +0.2 | 0.9x | 0.92 | +11.7% | +39.9% | 4.7% | +10% long build-up | +0.4% | 2.8% | -3% | up |
| POLICYBZR | 1200.7 | +0.9% | +0.2 | 0.6x | 0.94 | +6.8% | +29.4% | 4.9% | +4% long build-up | +0.9% | 2.9% | -39% | mixed |
| NAVINFLUOR | 10910.0 | +2.8% | +0.9 | 0.6x | 1.00 | +9.6% | +27.9% | 3.1% | +1% | -0.1% | 6.3% | +0% | up 20d-up |
| FORCEMOT | 22725.0 | +5.2% | +1.5 | 2.2x | 0.88 | +11.4% | +27.8% | 3.3% | +2% | +0.6% | 2.4% | -14% | up 20d-up |
| PNB | 149.8 | -0.2% | -0.1 | 0.6x | 0.84 | +0.8% | +23.9% | 3.3% | -1% | +0.4% | 2.1% | -4% | up |
| BANKINDIA | 164.9 | -0.2% | -0.1 | 0.5x | 0.79 | +3.1% | +23.8% | 3.2% | +1% | +0.4% | - | -8% | up NR7 |
| DIVISLAB | 12450.0 | +2.6% | +1.0 | 0.8x | 1.00 | +6.3% | +23.7% | 2.5% | +2% | +0.4% | 1.8% | +0% | up 20d-up |
| MAHABANK | 99.6 | -0.1% | -0.0 | 0.7x | 0.59 | +0.9% | +23.6% | 3.2% | +1% | +0.6% | 2.4% | -2% | up |

## Weakest against Nifty over 20 sessions

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PIIND | 1620.5 | -3.0% | -1.1 | 0.8x | 0.04 | +2.8% | -25.8% | 2.7% | +4% short build-up | -0.1% | 2.0% | -53% | down |
| APLAPOLLO | 1620.0 | +2.0% | +0.3 | 4.2x | 0.41 | +9.8% | -24.8% | 7.1% | +0% | +0.6% | 2.4% | -30% | down |
| KAYNES | 2706.0 | -0.6% | -0.1 | 0.5x | 0.51 | +0.3% | -16.5% | 5.0% | +1% | +0.3% | - | -55% | down |
| MANAPPURAM | 260.2 | -1.8% | -0.4 | 0.7x | 0.21 | -2.7% | -14.6% | 4.3% | -1% | +0.6% | 3.8% | -32% | down 20d-down |
| INOXWIND | 53.3 | -1.3% | -0.3 | 0.6x | 0.36 | +1.8% | -10.3% | 4.2% | +1% | +0.7% | 3.0% | -62% | down |
| PAGEIND | 31775.0 | -0.6% | -0.2 | 0.5x | 0.73 | +3.1% | -9.9% | 3.5% | +1% | +0.4% | - | -28% | down |
| ASTRAL | 1255.1 | -0.2% | -0.1 | 0.8x | 0.57 | +0.7% | -9.6% | 1.9% | +0% | +0.2% | - | -29% | down NR7 |
| ADANIGREEN | 1220.0 | +0.4% | +0.1 | 0.8x | 0.22 | -10.6% | -8.9% | 3.8% | +2% | +0.6% | - | -25% | mixed NR7 |

## Within 2% of the 52-week high

| Stock | Close | Last day | In ATRs | Volume | Close in range | 5d | 20d | ATR | Futures OI | Est. gap | Options: 1-day move | From 52w high | Trend, flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DIVISLAB | 12450.0 | +2.6% | +1.0 | 0.8x | 1.00 | +6.3% | +23.7% | 2.5% | +2% | +0.4% | 1.8% | +0% | up 20d-up |
| NAVINFLUOR | 10910.0 | +2.8% | +0.9 | 0.6x | 1.00 | +9.6% | +27.9% | 3.1% | +1% | -0.1% | 6.3% | +0% | up 20d-up |
| TRENT | 3450.0 | +3.8% | +1.5 | 2.9x | 0.92 | +3.9% | +13.6% | 2.4% | +3% long build-up | +0.6% | 1.8% | -0% | up 20d-up |
| HAL | 5460.0 | +0.9% | +0.4 | 1.5x | 0.74 | +10.6% | +10.1% | 2.5% | +0% | +0.4% | 1.7% | -1% | up 20d-up |
| INDHOTEL | 921.0 | +0.3% | +0.1 | 0.6x | 1.00 | +1.9% | +10.2% | 2.3% | +0% | +0.5% | 1.6% | -1% | up |
| GLENMARK | 2912.4 | -0.1% | -0.0 | 0.9x | 0.57 | +7.1% | +20.9% | 2.3% | +2% | +0.4% | - | -1% | up NR7 |
| ACUTAAS | 4135.0 | +0.5% | +0.1 | 0.7x | 1.00 | +3.6% | +5.9% | 3.5% | +9% long build-up | +0.3% | 3.0% | -1% | up NR7 |
| BOSCHLTD | 53810.0 | +0.0% | +0.0 | 1.3x | 0.57 | +9.5% | +8.4% | 2.2% | +2% | +0.5% | - | -1% | up |

## Reading the columns

- In ATRs: last day's move divided by the stock's average true range. Above 1.5 is an unusually large day.
- Close in range: 1.00 closed at the day's high, 0.00 at the low.
- Est. gap: the stock's beta times the expected index gap. It ignores stock news, which usually matters more.
- Options: 1-day move: the daily move implied by the nearest at-the-money straddle. Shown for focus and swing stocks.
- Options IV vs realised: at-the-money implied volatility divided by the stock's 20-day realised volatility.
  Above about 1.6 the options are expensive (often before results) and buying them needs a bigger move.
- Momentum pct: rank 0-100 across F&O stocks on volatility-adjusted 6- and 12-month returns.
- The full per-stock data is in momentum/latest.json.

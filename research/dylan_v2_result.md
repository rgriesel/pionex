# Dylan v2 ablation: result (run 50513974497, 2026-12-19)

Verdict: **FAIL**. Chosen in-sample (highest median profit factor): T--- (trend filter only). Out-of-sample at 4x: BTC 92.65, ETH 90.91, SOL 87.09 USD from 100; median PF 0.94; max DD 29-48%; no ruin. At 10x: 62.57 / 55.23 / 39.14. No variant reached a 70% win rate with PF >= 1.2 out-of-sample. Research on Binance proxy data; simulated trades only; not evidence of profitability.

Variant letters: T=trend filter, R=sweep-and-reclaim entry, Q=quick 1R target, H=high-conviction tier only
| Variant | Period | Median win % | Median PF | BTC $ | ETH $ | SOL $ | Trades (B/E/S) |
|---|---|---|---|---|---|---|---|
| ---- | in_sample | 23% | 0.83 | 23.91 | 20.11 | 9.93 | 389/400/157 |
| ---- | out_of_sample | 24% | 0.87 | 54.05 | 65.62 | 25.28 | 239/266/279 |
| ---H | in_sample | 14% | 0.62 | 28.88 | 36.2 | 28.84 | 70/72/114 |
| ---H | out_of_sample | 19% | 1.11 | 127.54 | 132.13 | 114.89 | 36/52/59 |
| --Q- | in_sample | 43% | 0.79 | 33.92 | 9.99 | 25.9 | 394/358/476 |
| --Q- | out_of_sample | 45% | 0.80 | 49.05 | 46.6 | 31.92 | 241/268/279 |
| --QH | in_sample | 44% | 0.71 | 60.89 | 47.81 | 99.67 | 70/72/114 |
| --QH | out_of_sample | 50% | 1.01 | 75.52 | 101.11 | 108.27 | 36/52/59 |
| -R-- | in_sample | 28% | 0.86 | 38.75 | 51.68 | 9.84 | 321/311/209 |
| -R-- | out_of_sample | 28% | 0.81 | 50.34 | 77.62 | 19.36 | 193/204/219 |
| -R-H | in_sample | 15% | 0.57 | 40.15 | 43.52 | 16.8 | 63/60/95 |
| -R-H | out_of_sample | 20% | 0.76 | 78.42 | 115.7 | 43.91 | 27/39/47 |
| -RQ- | in_sample | 48% | 0.80 | 51.43 | 42.66 | 20.83 | 325/312/376 |
| -RQ- | out_of_sample | 47% | 0.75 | 51.27 | 54.47 | 34.83 | 194/204/219 |
| -RQH | in_sample | 42% | 0.62 | 50.62 | 62.05 | 42.69 | 63/60/95 |
| -RQH | out_of_sample | 38% | 0.60 | 70.02 | 62.66 | 71.99 | 27/39/47 |
| T--- | in_sample | 23% | 0.98 | 94.05 | 44.0 | 116.53 | 127/131/145 |
| T--- | out_of_sample | 31% | 0.94 | 92.65 | 90.91 | 87.09 | 99/102/111 |
| T--H | in_sample | 23% | 0.93 | 96.65 | 59.26 | 159.28 | 17/20/26 |
| T--H | out_of_sample | 27% | 1.56 | 115.25 | 91.75 | 131.63 | 8/16/15 |
| T-Q- | in_sample | 43% | 0.87 | 80.74 | 40.88 | 96.76 | 129/131/145 |
| T-Q- | out_of_sample | 45% | 0.72 | 92.64 | 66.8 | 59.73 | 101/103/111 |
| T-QH | in_sample | 53% | 0.99 | 99.75 | 74.93 | 146.57 | 17/20/26 |
| T-QH | out_of_sample | 50% | 0.87 | 97.73 | 88.56 | 108.18 | 8/16/15 |
| TR-- | in_sample | 27% | 0.76 | 83.15 | 58.27 | 56.75 | 105/100/113 |
| TR-- | out_of_sample | 35% | 0.77 | 75.16 | 134.99 | 57.69 | 83/74/87 |
| TR-H | in_sample | 13% | 0.62 | 96.23 | 71.15 | 72.36 | 14/15/23 |
| TR-H | out_of_sample | 17% | 0.62 | 85.0 | 124.69 | 85.44 | 7/10/12 |
| TRQ- | in_sample | 50% | 0.87 | 83.43 | 63.73 | 87.22 | 107/100/113 |
| TRQ- | out_of_sample | 45% | 0.67 | 69.62 | 97.62 | 65.48 | 83/74/87 |
| TRQH | in_sample | 43% | 0.67 | 88.78 | 85.06 | 105.78 | 14/15/23 |
| TRQH | out_of_sample | 40% | 0.59 | 86.89 | 89.79 | 89.27 | 7/10/12 |


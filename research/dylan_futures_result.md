# Dylan two-tier futures test: result (run 50512222696, 2026-12-19)

Verdict: **FAIL** - no leverage arm was acceptable in-sample (every arm had a drawdown above 50% or ruin on at least one coin). Research on Binance proxy data; simulated trades only.

Known reporting bug: when an account is ruined the loop stops but its open positions are closed at the period's last price, so the Final $ of ruined rows (negative values, SOL 5x 123.89) is not meaningful. Ruin itself is recorded correctly and the verdict does not depend on those numbers. Not re-run: the rules forbid re-running for a better result.

| Arm | Period | Symbol | Final $ | Max DD | Trades | Win % | PF | Liqs | Ruined |
|---|---|---|---|---|---|---|---|---|---|
| risk_4x | in_sample | BTCUSDT | 23.91 | 81% | 389 | 29% | 0.828 | 0 | False |
| risk_4x | in_sample | ETHUSDT | 20.11 | 93% | 400 | 23% | 0.826 | 0 | False |
| risk_4x | in_sample | SOLUSDT | 9.93 | 90% | 157 | 9% | 0.214 | 0 | True |
| risk_4x | out_of_sample | BTCUSDT | 54.05 | 72% | 239 | 31% | 0.873 | 0 | False |
| risk_4x | out_of_sample | ETHUSDT | 65.62 | 70% | 266 | 24% | 0.947 | 0 | False |
| risk_4x | out_of_sample | SOLUSDT | 25.28 | 80% | 279 | 18% | 0.793 | 0 | False |
| 5x | in_sample | BTCUSDT | 15.02 | 89% | 389 | 29% | 0.823 | 0 | False |
| 5x | in_sample | ETHUSDT | 9.8 | 96% | 374 | 23% | 0.819 | 0 | True |
| 5x | in_sample | SOLUSDT | 123.89 | 90% | 92 | 5% | 1.245 | 0 | True |
| 5x | out_of_sample | BTCUSDT | 43.09 | 80% | 239 | 31% | 0.868 | 0 | False |
| 5x | out_of_sample | ETHUSDT | 52.21 | 80% | 266 | 24% | 0.942 | 0 | False |
| 5x | out_of_sample | SOLUSDT | 15.43 | 88% | 279 | 18% | 0.776 | 0 | False |
| 10x | in_sample | BTCUSDT | -9.49 | 94% | 257 | 32% | 0.751 | 0 | True |
| 10x | in_sample | ETHUSDT | 10.0 | 97% | 130 | 18% | 0.85 | 0 | True |
| 10x | in_sample | SOLUSDT | 9.72 | 90% | 37 | 0% | 0.0 | 0 | True |
| 10x | out_of_sample | BTCUSDT | 9.49 | 96% | 231 | 32% | 0.855 | 0 | True |
| 10x | out_of_sample | ETHUSDT | 10.06 | 98% | 264 | 24% | 0.934 | 0 | True |
| 10x | out_of_sample | SOLUSDT | 9.48 | 92% | 94 | 11% | 0.563 | 0 | True |
| 20x | in_sample | BTCUSDT | 9.8 | 93% | 48 | 21% | 0.648 | 0 | True |
| 20x | in_sample | ETHUSDT | 8.33 | 99% | 66 | 20% | 0.91 | 0 | True |
| 20x | in_sample | SOLUSDT | 9.2 | 91% | 20 | 0% | 0.0 | 0 | True |
| 20x | out_of_sample | BTCUSDT | -9.45 | 96% | 109 | 32% | 0.8 | 0 | True |
| 20x | out_of_sample | ETHUSDT | 8.96 | 99% | 99 | 22% | 0.935 | 0 | True |
| 20x | out_of_sample | SOLUSDT | 7.95 | 93% | 21 | 5% | 0.249 | 0 | True |
| 100x | in_sample | BTCUSDT | 8.9 | 91% | 7 | 0% | 0.0 | 7 | True |
| 100x | in_sample | ETHUSDT | 9.59 | 91% | 17 | 12% | 0.567 | 15 | True |
| 100x | in_sample | SOLUSDT | 7.51 | 92% | 9 | 0% | 0.0 | 9 | True |
| 100x | out_of_sample | BTCUSDT | 6.67 | 93% | 8 | 0% | 0.0 | 8 | True |
| 100x | out_of_sample | ETHUSDT | 8.9 | 91% | 7 | 0% | 0.0 | 7 | True |
| 100x | out_of_sample | SOLUSDT | 8.9 | 92% | 7 | 0% | 0.0 | 7 | True |
{
 "chosen_arm": null,
 "acceptable_in_sample": [],
 "missing_archives": [],
 "result": "FAIL (no leverage level acceptable in-sample)"

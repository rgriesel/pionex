# Dylan v2: what is missing? Frozen ablation registration

Registered 2026-12-19 SAST, after the v1 FAIL (`research/dylan_futures_result.md`) and before
any v2 data run. Research only; Binance USD-M perpetuals are a PROXY; simulated trades only.

## Why

v1 took every zone with a resting limit order and lost: 20-30% win rates, profit factor
below 1 on every coin. His transcript shows ingredients v1 left out. Each becomes one switch:

| Switch | Off (v1) | On (his words) |
|---|---|---|
| trend | trade both sides always | longs only above the 200-day average, shorts only below ("these ETFs do not stop selling") |
| entry | limit order at the level | wait for the sweep: a 1h candle trades through the level and CLOSES back on the right side ("sweep of that 786", "look for those rejections") |
| target | 7-day range midpoint | 1R (as far as the stop), a quicker, nearer take-profit ("local" bounces) |
| tiers | both tiers | high-conviction tier 2 only |

2 x 2 x 2 x 2 = 16 variants (mandate cap: 20). Everything else is exactly v1: data, zones, 2%
stop, fees, real funding, liquidation (MMR 0.4% + 0.1%), 25%/50% margin by tier, 7-day time
exit, max 2 positions, USD 100 per coin, ruin below USD 10. One fix: a ruined account now
closes its open positions at that bar's close (v1 closed them at period end, a reporting bug).
With `entry` on, the fill is the closing price of the reclaim candle plus 2 bps slippage, and
the zone must be reclaimed within the 24h it is armed.

## Selection (in-sample 2022-01..2024-12 only)

Leverage 4x for selection (profit factor barely depends on leverage). The chosen variant is the
one with the highest MEDIAN PROFIT FACTOR across BTC, ETH, SOL, among variants with at least 40
trades on every coin. Win rate is reported but is NOT the selection target: a high win rate is
easy to manufacture with near targets and still lose money.

## Out-of-sample judgement (2025-01..2026-11, run once)

The chosen variant at 4x, 5x and 10x. PASS needs, at 4x: median profit factor >= 1.2, final
equity above USD 100 on 2 of 3 coins, no ruin, max drawdown below 50%. The all-16 table is
reported in-sample and out-of-sample as an ablation (which ingredient helps), but only the
pre-chosen variant can PASS. A PASS still needs the red team, risk officer and forward paper
results; it is not evidence of profitability.

## The 70% question

Reported plainly: the win rate of every variant, and whether any variant reaches 70% with a
profit factor above 1.2 out-of-sample. No variant is chosen for its win rate.

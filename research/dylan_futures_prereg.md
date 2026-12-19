# Dylan two-tier futures test: frozen registration

Registered 2026-12-19 SAST, before loading any price or funding data for this test.
One rule set and five pre-declared leverage arms; no parameter search. Research only:
Binance USD-M perpetuals are a PROXY for Pionex futures. Simulated trades only; no orders.
Source: the public method of "Dylan" (Daily Entry / Chart Hackers), see
`research/ideas/2026-12-19-liquidity-sweep-1h.md`. Every video gives two long zones and two
short zones; the deeper one he calls high conviction.

## Data

Binance USD-M 1h klines and settled funding rates from data.binance.vision, BTCUSDT,
ETHUSDT, SOLUSDT, 2022-01 through 2026-11. Each symbol is its own account starting at USD 100.

## Daily plan (00:00 UTC, completed bars only)

- H7/L7 = high/low of the prior 168 hourly bars; H28/L28 = prior 672 bars.
- Long tier 1 = L7. Long tier 2 (high conviction) = L28 if L28 <= 0.98 x L7, else 0.97 x L7.
- Short tier 1 = H7. Short tier 2 (high conviction) = H28 if H28 >= 1.02 x H7, else 1.03 x H7.
- A zone is armed only if at least 0.5% away from the last close. Orders live 24h.
- Stop 2% beyond the fill. Target the 7-day range midpoint (H7 + L7) / 2. Skip a zone whose
  target is closer than its stop (reward:risk below 1). Time exit after 168 bars at the close.

## Fills, exits and costs (conservative)

- Limit fill when a bar trades through the level: at the level, or at the open if it gaps
  through; plus 2 bps adverse slippage. At most 2 open positions per account.
- If the stop or liquidation price is also inside the fill bar, the trade is stopped (or
  liquidated) in that bar. Later bars: whichever of liquidation/stop lies nearer the entry
  hits first; if stop/liquidation and target share a bar, the loss is taken.
- Fees 5 bps of notional per side (taker). Funding: real settled rates at their timestamps,
  longs pay positive rates, shorts receive them, on notional at that hour's open.
- Isolated margin. Liquidation when equity in the position at the bar's worst price falls to
  (MMR + liquidation fee) x notional, MMR 0.4%, liquidation fee 0.1% (Binance small-tier-like;
  Pionex tiers unpublished). A liquidation loses the whole margin. The lab's own stricter
  0.5% + 0.5% assumption is reported as a stress run for the chosen arm.
- An account with equity below USD 10 is ruined and stops.

## Leverage arms (fixed now)

Margin per position: tier 1 = 25% of equity, tier 2 (high conviction) = 50% of equity.
Arms: risk-sized 4x (loses ~2% of equity at a tier-1 stop, ~4% at a tier-2 stop), 5x, 10x,
20x, 100x. The same margin fractions apply in every arm; only leverage changes.

## Evaluation and the leverage decision

In-sample 2022-01..2024-12; out-of-sample 2025-01..2026-11, each starting again at USD 100.
The leverage arm is CHOSEN on in-sample only: the arm with the highest median final equity
across the three symbols among arms with no ruin and max drawdown below 50% on all three. If
none qualifies, the answer is "no leverage level is acceptable". The chosen arm is then judged
on out-of-sample. PASS needs, out-of-sample: final equity above USD 100 on at least 2 of 3
symbols, median profit factor >= 1.2, no ruin, max drawdown below 50%, and still above USD 100
on 2 of 3 under the lab's stricter liquidation stress. Otherwise FAIL. A PASS would still need
the red team, the risk officer and forward paper results; it is not evidence of profitability.

## Amendment 2026-12-19 (before any result existed)

The first run stopped on a missing monthly archive (HTTP 404) before computing anything.
Unpublished months are now skipped and listed in the report (`missing_archives`); no data
is filled in and no rule changed. The workflow now fails on script errors.
Second run (no result produced): the kline archive path lacked its `1h/` folder, so no
bars loaded. Path fixed; the script now refuses to run with under four years of bars or
funding per symbol. No rule changed.

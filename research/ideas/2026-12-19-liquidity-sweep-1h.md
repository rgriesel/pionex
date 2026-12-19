# Liquidity sweep and reclaim, 1h (`liquidity_sweep_1h`)

Rules frozen **2026-12-19 SAST**, before any market data was loaded for this hypothesis, in
`pionex_lab/strategies/catalog.py::LiquiditySweep1h`. Synthetic unit tests only
(`tests/test_new_hypotheses.py::LiquiditySweep`). No result exists yet; this is an
unproven hypothesis, not evidence of an edge.

## Source

The public method of a YouTube trader, "Dylan" (Daily Entry / Chart Hackers, part of the
Crypto Banter network), reconstructed from a full video transcript (16 Dec 2026) and the
descriptions of nine Daily Entry videos (7-17 Dec 2026). Owner's write-up:
https://claude.ai/artifact/MVXLfSGAosVDQyLvqHTgJq. He maps a weekly range, marks liquidity
(weekly and weekend lows/highs, unfilled wicks), builds confluence zones (Fib 0.786/0.382,
anchored VWAP, 50/200-day MA), and enters only when price sweeps a zone and his oscillator
shows a divergence or reversal on the 1-2h chart. Stops are tight beyond the zone.
His oscillator is not named; RSI(14) divergence stands in for it here.

A 10-day public sample of his BTC calls (7-17 Dec 2026) scored 5 wins, 2 losses under a
symmetric 3% rule; far too small to mean anything. His calls are tracked forward separately.

## Frozen rule

- 1h base bars, 4h context, BTC/ETH/SOL as available in the 1h universe. Completed bars only.
- Level = lowest low of the prior `lookback` hours (current bar excluded).
- Entry: the bar's low trades below the level AND it closes above it (sweep and reclaim).
- Optional `div`: RSI(14) at this bar is higher than RSI at the bar that set the swept low.
- Stop: 0.3% under this bar's low; skipped if outside the catalog's 0.15%-3% stop band.
- Target: nearer of the prior range midpoint ((range high + level) / 2) and entry + rr x risk.
- Hold at most 4 bars (mandate `max_intraday_holding_hours` = 4). Long-or-cash only.

Grid (8 trials): lookback {48, 168}, div {0, 1}, rr {1.5, 2.5}. Fixed before data.

## Deliberate gaps

- His short side is out of mandate (spot long-or-cash) and is not tested.
- He often holds for days; the 4h cap tests only the first hours of a reclaim. A multi-day
  variant needs an owner mandate decision first, not an agent change.
- Fib, anchored-VWAP and moving-average confluence are left out of v1 to keep the trial
  count small; `research/ideas/clo129-confluence-grid-v1.md` already covers a confluence
  family close to this method and should be compared before any v2.

## Evaluation

The existing walk-forward research cycle and gates (`pionex_lab/research/walkforward.py`)
on the Monday 1h CI run. Pass/fail by those gates only; no re-tuning after results.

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

## v1b: `liquidity_sweep_wl_1h` (frozen 2026-12-19, before data)

Same sweep and reclaim, triggered by our own WL Oscillator instead of RSI: enter on the 1h bar
where it prints a bullish reversal (`rev`) or confirmed bullish divergence (`div`) within 6 bars
after a sweep, with price still above the swept level. Stop 0.3% under the lowest low since the
sweep; target as v1. Grid (8 trials): lookback {48, 168}, trigger {rev, div}, rr {1.5, 2.5}.

## His tools versus ours (own builds only, no paid or copied code)

| His tool | Ours | Status |
| --- | --- | --- |
| Chart Hackers x Chart Prime oscillator (divergences, "printing reversals") | WL Oscillator, `pionex_lab/waves/oscillator.py` + `tradingview/wl_oscillator.pine`, open formulas from ChartPrime's public descriptions | In use as the v1b trigger |
| Liquidation heat map | `pionex_lab/waves/heatmap.py`, a model from free Binance open interest (30 days of history) | Exists; too little history to backtest, forward use only |
| Anchored VWAP, Fib, 50/200 MA confluence | `pionex_lab/research/confluence_grid.py` (CLO-129) | Exists; uses Fib .5/.618, he favours .786: a v2 question, not a silent change |
| Weekly / weekend lows, unfilled weekly wicks | `prior_min` of 48h/168h lows in v1/v1b | Weekend-low and wick-fill levels not built yet |
| His Discord entries, stops, targets | None (paid, private) | Not replicated; his public calls are tracked forward separately |

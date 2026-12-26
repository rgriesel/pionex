
## 2026-12-26 CLO-925 - new paired readings and restored clean broadcast view

Source: https://www.youtube.com/watch?v=TPaaes94bUY. Three silent video-only yt-dlp -g / ffmpeg -frames:v 1 captures; requests 20 seconds apart. Concurrent /api/state and selected /api/heat?range=24h. All frames visually read and deleted. Numerical transcription, exact acquisition times, field ages, venue/currency aggregates, model metadata and both native/selected band comparisons: docs/status/clo-925-numbers.json. These are historical capture-time readings; broadcast event delay is unknown.

Differences = 100*(desk/stream-1); change and buy-share differences are percentage points. Displayed flow uses display_flow (nine configured fiat venues), distinct from the Coinbase-only top-level minute_btc/buy_share.

|UTC request|Price stream / desk; difference|24h change stream / desk; gap|Minute BTC stream / displayed desk; difference|Buy/sell stream / displayed desk; buy gap|View|
|---|---|---|---|---|---|
|16:01:18.208|49378.54 / 49337.155; -0.08381% PASS|-0.02% / -0.1942%; -0.1742pp|1.753 / 1.06105322; -39.47%|66/34 / 59.10/40.90; -6.90pp PASS|heat|
|16:01:38.217|49374.97 / 49331.425; -0.08819% PASS|+0.01% / -0.2057%; -0.2157pp|1.840 / 2.01935698; +9.75%|58/42 / 48.81/51.19; -9.19pp PASS|clean|
|16:01:58.219|49365.45 / 49325.195; -0.08154% PASS|-0.02% / -0.2183%; -0.1983pp|2.653 / 2.62797842; -0.94%|56/44 / 52.89/47.11; -3.11pp PASS|clean|

All three day ranges: stream 48,688-50,299 / desk 48,619.65-50,239.86 (-0.14038% / -0.11758%). All three 52-week ranges: stream 40,833-97,924 / desk 40,787.96-97,963.62 (-0.11030% / +0.04046%). All quotes PASS 0.3%; all 12 range endpoints PASS 0.5%; all three buy shares PASS 10pp. Small Coinbase spot/composite basis was -0.082% to -0.088%; venue and timing can contribute. Neither 24h change nor minute volume has an assigned numerical tolerance. No feed formula was changed.

|Currency BTC|Pair 1 stream / desk|Pair 2 stream / desk|Pair 3 stream / desk|
|---|---|---|---|
|USD|1.23 / 0.98444|1.69 / 1.87686|2.43 / 2.43324|
|EUR|0.46 / 0.02546|0.06 / 0.06040|0.06 / 0.05988|
|JPY|not shown / 0.00101|0.04 / 0.04192|0.07 / 0.07139|
|KRW|0.01 / 0.01104|0.02 / 0.01595|0.02 / 0.02247|
|GBP|0.01 / 0.00843|0.02 / 0.01185|0.04 / 0.03852|
|TRY|0.02 / 0.02094|not shown / 0.00369|not shown / 0.00002|
|BRL|0.01 / 0.00404|not shown / 0.00459|not shown / 0.00246|
|MXN|not shown / 0.00410|0 / 0.00410|0 / 0.00000|
|CAD|not shown / 0.00160|not shown / 0.00000|not shown / 0.00000|

First minute-volume gap: stream 1.753 vs sampled desk 1.06105 BTC (-39.47%); visible USD gap .24556 BTC and EUR gap .43454 BTC account for most of it. Second pair +9.75%, third -0.94%. Different acquisition/event windows, incomplete sampled REST tails and eight contributing venues per sample vs nine configured prevent equating the populations. bitFlyer had no acquired minute executions in pairs 1/2; Bitso had none in pair 3. The banner venue set is matched, so venue count alone does not explain the large first EUR gap. No evidence here identifies whether a specific missing execution or broadcast delay caused it. API venue fetches reported success; success does not prove full execution coverage. No volume multiplier or side flip was fitted. Coinbase-only controls and all currency rows are retained in the numbers JSON.

Heat frame 1: stream magnet 49,669 / $29.6M / 78%; chart quote box 49,359.1 vs composite headline 49,378.54. Clean frames 2/3 do not expose a magnet card or USD ruler amounts. The following uses the independently captured selected 24h layer, latest modeled inventory only, fixed 0.3% full-width bands and uniform native-cell overlap; never add venues or historical columns.

|Stream ruler / USD|Desk Binance USD (difference)|Desk Bybit USD (difference)|Desk OKX USD (difference)|
|---|---|---|---|
|50653 / $21.8M|$26.712M (+22.53%)|$8.692M (-60.13%)|$5.002M (-77.05%)|
|49964 / $11.5M|$7.844M (-31.79%)|$2.241M (-80.51%)|$3.920M (-65.91%)|
|49669 / $29.6M|$30.173M (+1.94%)|$10.919M (-63.11%)|$6.385M (-78.43%)|
|48531 / $36.7M|$14.276M (-61.10%)|$7.749M (-78.89%)|$6.042M (-83.54%)|
|48206 / $33.1M|$31.131M (-5.95%)|$8.406M (-74.61%)|$4.704M (-85.79%)|
|47766 / $16.5M|$11.571M (-29.87%)|$0.197M (-98.80%)|$0.100M (-99.40%)|

New observation of the CLO-906 fixed width: highlighted span about 26 px at 92 px per $500 = $141.3; fixed 0.3% at 49,669 = $149.01 (+5.45%, within the prior 10% visual-width gate). At this center selected Binance $30.173M vs stream $29.6M (+1.94%); this single center does not establish all-ruler dollar parity. The native /api/state model is a separate shorter-history grid, recorded separately in JSON. Selected Binance has 288 five-minute inputs (~24h), Bybit/OKX fallback 144 (~12h); Binance/Bybit inputs end 16:00 UTC, OKX 15:55 UTC. Model assumptions remain zero unknown initial inventory, equal 10/25/50/100x tiers and price-cross depletion. The stream inventory/history/venue definition is unknown. No USD tolerance was assigned.

Chance parity is unknown: stream 78% has no observed event/horizon definition. Our selected overlapping bands containing 49,669 report 86.2%-88.3% / 24h, n=94 but effective n=1, intervals 15.4%-99.5% or 16.2%-99.7%. These overlapping alternatives are exploratory; no matched creation-time forecast, Brier score or verified profit is inferred.

View comparison: stream heat / clean / clean; heat approximate visible price window 47,600-51,150; clean labelled ticks 49,300-49,440 and approximate full window 49,288-49,448. The desk cycle is independent and not phase synchronized. Pre-fix screenshots var/shots/clo925-stream.png (A) and var/shots/clo925-clean.png (B) were visually inspected: B still painted heat and let nearby magnets widen its price scale. Its header even described a heat map.

FIX: the B switch now disables heat, carries clean mode through every polling redraw and excludes magnet expansion from the clean candle scale. The renderer also clears heat and liquidation canvases when cleanStream is set, independently of the checkbox. A restores heat. The B caption says CANDLES. Before: stream clean had 0 heat layers, desk clean 1; after: both 0. A remains 1 heat layer. World-flow animation, slot cards and probability calculations retained. The stream has an MA curve; ours currently has none, and RSI/condition definitions and ages differ. This fix claims clean background/scale parity only.

Conflict check: tests/live_desk_flow_test.js explicitly required heat to stay on in B under CLO-720. That conflicted with this assigned clean-view comparison and the current firm auto-cycling target; the old assertion was replaced with B hides / A restores. Earlier detection: test the actual switch plus polling redraw and canvas clearing, rather than only the clock class or a B label. New integration regression exercises the real page functions, manual return and clean autoscale; renderer regression checks both canvas clears.

WHY residual overall USD/flow parity remains unknown: stream event membership and model history are unobserved; sampled executions and modeled inventory are different quantities. WHAT changes it: observed matching execution windows and an identified inventory definition. NEXT pre-registered observation (new test, unchanged parameters): three new concurrent pairs at 20s intervals, same nine-venue BTC-weighted trailing 60s, 0.3% full bands, selected 24h cache plus state, 0.3% price / 0.5% range / 10pp buy gates, all visible ruler centers and quantities; no after-result tuning. This preserves unresolved CLO-367 research without labelling this run a full numerical-parity PASS.

Read research/dylan/hits.md updated 15:59:31 UTC before reporting; no new touch/outcome assertion and no morning/nightly cursor consumed. OpenAI quota windows at start: 5h 77%, weekly 26%. No Telegram status notice. Validation and delivery appended below.

Validation: full Python suite PASS (809 tests, 201.963s; expected injected feed errors and socket ResourceWarnings); all nine live-desk Node files PASS. Initial Node run exposed the historical CLO-720 heat-on assertion, updated as described above; all rerun checks pass. After screenshots var/shots/clo925-after-clean.png and var/shots/clo925-after-heat.png were visually inspected: B has a clear candle background and candle scale, A retains heat. Static files were served by the existing process with a fresh browser load; no new route or restart required. No orders or trading rules changed.



## 2026-12-26 CLO-928 - three paired observations and clean-view SMA20

Source: https://www.youtube.com/watch?v=TPaaes94bUY. Video-only yt-dlp -g / ffmpeg -frames:v 1; starts 20s apart, concurrent state and selected 24h heat acquisitions. All three frames visually read and deleted. Historical numbers and full source/window metadata: docs/status/clo-928-numbers.json. Differences = 100*(desk/stream-1); change/buy gaps are percentage points. Displayed flow is the nine configured fiat venues, separate from top-level Coinbase-only controls. Broadcast event alignment is unknown.

|UTC request|Price stream / desk; difference|24h change stream / desk; gap|Minute BTC stream / desk; difference|Buy/sell stream / desk; buy gap|View|
|---|---|---|---|---|---|
|19:01:43.804|49589.81 / 49547.205; -0.08591% PASS|+0.22% / +0.1766%; -0.0434pp|4.242 / 4.05157236; -4.49%|45/55 / 65.62/34.38; +20.62pp FAIL|heat|
|19:02:03.802|49581.16 / 49530.405; -0.10237% PASS|+0.21% / +0.1427%; -0.0673pp|2.631 / 1.19224730; -54.68%|47/53 / 51.96/48.04; +4.96pp PASS|clean|
|19:02:23.803|49578.21 / 49535.125; -0.08690% PASS|+0.23% / +0.1522%; -0.0778pp|2.688 / 3.12165397; +16.13%|54/46 / 47.18/52.82; -6.82pp PASS|clean|

Every pair: day range stream 48,688-50,299 / desk 48,619.65-50,239.86 (-0.14038%, -0.11758%); 52w stream 40,833-97,924 / desk 40,787.96-97,963.62 (-0.11030%, +0.04046%). All 12 endpoints PASS 0.5%; all quotes PASS 0.3%. Coinbase spot/composite basis -0.086% to -0.102%, with acquisition timing also contributing. No numerical tolerance was specified for 24h change or minute volume.

|Currency BTC|Pair 1 stream / desk|Pair 2 stream / desk|Pair 3 stream / desk|
|---|---|---|---|
|USD|3.97 / 3.78217|2.27 / 0.84872|2.04 / 1.95940|
|EUR|0.08 / 0.08065|0.12 / 0.09727|0.13 / 0.12811|
|KRW|0.16 / 0.16384|0.16 / 0.16526|0.21 / 0.87252|
|JPY|not shown / 0.00000|not shown / 0.00000|0.04 / 0.04000|
|GBP|0.02 / 0.01760|0.02 / 0.02040|0.02 / 0.02105|
|TRY|0.01 / 0.00598|0.06 / 0.05646|0.08 / 0.09383|
|BRL|0 / 0.00072|0 / 0.00351|not shown / 0.00358|
|MXN|not shown / 0.00062|not shown / 0.00062|not shown / 0.00316|
|CAD|not shown / 0.00000|not shown / 0.00000|not shown / 0.00000|

Flow diagnosis: pair 1 totals differ only -4.49% but buy share fails +20.62pp. A matching total does not identify the same trades. Pair 2 USD 2.27 vs .84872 BTC explains most of the -1.43875 BTC total gap; pair 3 KRW .21 vs .87252 BTC explains most of the +.43365 BTC net total gap (partly offset by lower USD). Eight venues contributed in pairs 1/2; nine in pair 3. bitFlyer had no acquired minute execution in 1/2. All fetches reported success; Coinbase pages reached cached overlap, not proof of identical broadcast membership. The clean-view countdown implies about 23-25s stream offset if its candle clock is synchronized, but this is unverified and is not used to backdate observations. No stale quote at the captured moments, no detected arithmetic discrepancy, and no justified global side inversion: changing Coinbase maker/aggressor semantics to fit one pair would mislabel executions. Count weighting and the exploratory 120s pressure are different populations, not fixes for the displayed 60s BTC ratio. The exact cause of pair 1 remains unresolved between membership/window and stream formula; no claim that the buy-share miss was repaired.

Heat frame 1: magnet 48,532 / $33.4M / 34%; chart quote 49,564.3 vs composite headline 49,589.81. Visible heat window approximately 48,110-51,085; highlighted span about $134.5 vs fixed .3% width $145.60 (+8.3%, approximate, within prior 10% width gate). Clean frames 2/3 hide the magnet card and USD ruler boxes; visible full window about 49,310-49,745, labelled ticks 49,350-49,700. Stream RSI 36.5 / 35.9 and bullish condition age 489 / 490 minutes use unidentified definitions. Our RSI14 closed 1m and CLOSE/SMA20 condition remain explicitly defined; no parity claim.

|Stream ruler / USD|Selected Binance USD / difference|Selected Bybit USD / difference|Selected OKX USD / difference|
|---|---|---|---|
|50,653 / $20.6M|$26.512M / +28.70%|$1.636M / -92.06%|$1.860M / -90.97%|
|50,272 / $9.6M|$15.586M / +62.36%|$0.684M / -92.88%|$0.653M / -93.19%|
|49,980 / $12.4M|$10.079M / -18.72%|$2.864M / -76.91%|$4.705M / -62.06%|
|49,826 / $7.7M|$10.370M / +34.67%|$1.555M / -79.81%|$4.153M / -46.07%|
|49,129 / $6.0M|$19.881M / +231.36%|$5.523M / -7.96%|$4.661M / -22.31%|
|48,532 / $33.4M|$16.311M / -51.17%|$6.806M / -79.62%|$6.433M / -80.74%|
|48,206 / $31.1M|$30.898M / -0.65%|$1.872M / -93.98%|$1.777M / -94.28%|

These are fixed .3% full bands at the exact observed ruler centers, uniform native-cell overlap, latest column only, separate venues. Selected Binance is 288 five-minute inputs (~24h); Bybit/OKX 144 (~12h). Unknown initial inventory, equal leverage tiers and price-cross depletion remain model assumptions. At the stream magnet center Binance is $16.311M vs $33.4M (-51.17%). Selected top Binance band was 48,128.61-48,273.21 / $30.659M; this differs from the stream selection, and the native state grid is a separate shorter history (both recorded in JSON). No assigned USD tolerance and no fitted multiplier. Stream 34% has no matching observed horizon/event definition. No selected magnet containing 48,532 was exported, so exact-level chance parity is unknown; selected top band estimate was 22.7% / 24h, n=97, effective n=2, interval 2.2%-79.1%. No reversal match, Brier reconstruction, verified profit or forecast qualification follows.

FIX: stream frames heat / clean / clean showed one MA curve in clean mode, our pre-change clean browser render showed zero. renderChart always cleared an existing server SMA20 series. B now consumes state.indicators.ma on 1m and survives polling; A and other candle intervals clear it. Caption identifies SMA20; this is our existing calculation, not a reconstruction of their unidentified MA. Before/after displayed MA count: stream 1, desk 0 -> 1. Existing heat, entries, world-flow animation and chance formulas retained. Earlier detection: integration test actual renderChart data consumption, view switch, poll, missing-data and timeframe isolation.

Evidence: var/shots/clo928-before-clean.png and var/shots/clo928-after-clean.png visually inspected. The browser pane access host was unavailable; repository-authorized headless browser screenshots provide visual verification, with pane verification still outstanding. The first attempted before-shot used an absent helper, so it was discarded and recaptured using the real cycle controls before editing. No current-price claim is made from these historical screenshots.

WHY comparison is not an overall PASS: first buy-share miss and all-ruler USD/model-selection differences persist. WHAT would resolve it: identified broadcast event membership/delay and inventory/window definition, plus a fresh paired check; code/display defect above is fixed separately. NEXT pre-registered new observation: three new 20s pairs with unchanged nine-venue BTC-weighted trailing 60s and .3% full bands, selected 24h cache, all visible rulers; record countdown and a public event identity before assigning any delay; same .3% price/.5% range/10pp buy gates. Do not tune using these three results. Dependency CLO-367 tracks the flow/model definition gap. Remote integration also depends on the tested Live Desk baseline (CLO-925 / PR 27).

Read research/dylan/hits.md updated 19:03:49 UTC before reporting; no new touch/outcome assertion and no morning/nightly cursor consumed. OpenAI windows at start 5h 91%, weekly 28%. No Telegram status notice. Validation/delivery below.

Validation: full Python suite PASS (809 tests, 203.403s; expected injected feed failures and socket ResourceWarnings); all nine Live Desk Node files PASS. Initial new Node assertion failed only on cross-VM object prototypes; serializing at the VM boundary corrected the fixture, then all suites passed. Final screenshot var/shots/clo928-after-caption.png inspected: one SMA20 line in clean B, with labelled caption and no heat. New static content served on fresh browser load by existing server; no new route or restart. Browser pane unavailable as noted above; no claim that requirement passed.

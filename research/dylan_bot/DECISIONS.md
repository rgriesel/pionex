# CLO-924: decision evidence, 26 December 2026

`decisions.csv` is a **draft evidence ledger**, not a trade log or a completed
extraction of every archived transcript. Its initial universe is every BTC entry
in `research/dylan/levels.jsonl` from the two Dylan sources plus `calls_seed.csv`.
One row means video + side + exact recorded zone. Exact duplicates within a video
merge their source references; repeated zones in different videos remain separate.
They must not be counted as independent trades. BTC only for this assignment.

`decision_annotations.json` contains reviewed, paraphrased statements with timestamp
locators. The builder puts Scout interpretations in separate `scout_*` columns.
It never turns those into Dylan's words or evidence that he filled an order.
The source-provided zones remain recorded observations, including screen-derived
points; transcript review does not certify those chart readings. Unstated fields
are `unknown`. Publication times are reported by upstream records, not reverified
here. The 7/8 December assumed times are explicitly unknown and retained only in
`source_asof`. No missing stop, target, partial size or forecast is reconstructed.

Two supported rules, registered in `scripts/dylan_decisions.py::preflight`
at **2026-12-26 17:11:43 SAST**, before the evidence audit:

1. **Selection S1:** distinguish explicitly high-conviction sweep/wick-fill plans
   from degen/aggressive/tentative entries. The November 24 and 25 BTC passages
   contrast these directly. November 17 contrasts a degen retracement with a
   higher-conviction deeper sweep. This supports a preference rule; it does not
   establish which orders he personally filled.
2. **Management M1:** take profits at stated opposing resistance. November 18
   names 66050 and 67000 as short/TP areas and calls for reducing long exposure.
   November 19 names 65100 as a TP area and says approximately 90% out near 68000.
   The 90% is specific to that plan. Earlier TP fractions, exact executions and
   final runner exit are unknown. A universal 50% or 90% exit would be our variant.

Primary locators: `sBm4hFZC1ZY` 08:25-08:51; `IcAzxDLOwPY` 06:15-07:15;
`pbdwB6kw9JU` 07:33-08:18; `fGWbNyycjPE` 09:00-10:25;
`1Dnz6sOE9rg` 07:34-08:02, under `research/dylan/evidence/`.

## Coverage and discrepancies to resolve

The JSON report records input hashes, missing fields, unreviewed corpus videos and
registered calls without evidence in the requested folder. Do not call this corpus
complete. VTT-only and multi-presenter livestreams require speaker/asset attribution
and chart review before additional calls can be promoted. Intro-only clips are not
full BTC decision records. Existing standalone `SiJh1g8RMK8.transcript.txt` must not
be missed simply because it sits outside a video subfolder.

- `pbdwB6kw9JU`: spoken 08:05-08:16 higher-conviction sweep is approximately
  61600-62000, while one recorded screen point is 62469.8. Do not label that screen
  point a transcript-verified high-conviction sweep.
- `sBm4hFZC1ZY`: spoken 07:37-07:49 discusses 61500-61600 and a 15-minute recovery;
  one recorded screen point is 62009. Keep exact price attribution unresolved.
- `GLBWlqo3vno`: screen point 62291.6 is separate from the spoken 61500-62000 range.
- `IcAzxDLOwPY`: 62009 is not a transcript-established personal fill. The management
  passage applies to existing BTC longs, not an independently verified entry there.
- `1Dnz6sOE9rg`: upstream target 71266.6 was described by Scout as a perfect-world
  bounce, not a paired target order. It stays secondary evidence, not a fixed exit.

## D1 actual-decision replay status

**INSUFFICIENT evidence; no actual-decision replay executed.** The requested July 2023
through September 2026 window precedes the decision records in the initial ledger.
Neither candles nor learned zones can recreate his conviction, personal fills or
partial exits. Existing v0/v1, learned-level, mood-filter and one-hour reaction
failures are not rerun. Sources read: arena README and score; the owner's
`Documents/pionex-dylan/RESULTS.md`; strategy log; current hit log. Their past
performance numbers were not independently reproduced in this run.

The conditional cost/random-entry design and gates are in the preflight docstring.
It is a plan, not an implemented simulator or evidence of an edge. Historical data
already used in prior trials cannot become an untouched holdout by changing dates.
The subsequent, separately registered mechanical proxy P1 was tested once and
failed; see `PROXY_P1.md`. Its researcher-defined rules do not fill the missing
decision fields here. No new arena track is proposed, and no running track is edited.

WHY: missing in-window decisions and incomplete executable management instructions.
WHAT changes this: timestamped primary BTC evidence and explicit trigger/partial/
runner definitions, plus verified same-period proxy candles and actual funding.
NEXT **CLO-924-D2, NOT RUN:** prospectively capture the first 40 closed explicit
high-conviction BTC plans after registration, including partial fractions and
triggers before outcomes. Unknown remains unknown. Freeze any researcher-defined
proxy separately, then test versus copied plans and matched random entries. Require
independent Red Team before any win claim. This is an evidence-capture variant,
not a second executed strategy trial or a new arena track.

`py scripts/dylan_decisions.py` builds the initial ledger and records D1 once; it
refuses to replace an existing report. It has no network or execution imports.
Subsequent Scout additions require a new named evidence revision, preserving D1's
input snapshot and audit. Do not rerun or tune D1 after seeing its result.

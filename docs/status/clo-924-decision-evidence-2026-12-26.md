# CLO-924 — BTC decision evidence

26 December 2026. Paper research only. **Assignment remains unfinished.**

Built `research/dylan_bot/decisions.csv`: 80 recorded BTC calls, 34 videos,
October 26–December 23, 2026. Reviewed transcript annotations cover 32 rows;
48 remain secondary records. This is the complete initial registered-call universe,
not a complete extraction of the 33-video evidence folder. Nineteen archived videos
have no registered entry; that does not mean they contain no calls. Twenty registered
videos lack captions in that folder; some material exists elsewhere in `var/frames`.
Scout still needs to reconcile those, attribute livestream speakers and inspect charts.

| D1 evidence check or rule | Result at D1 | Verdict at D1 |
|---|---|---|
| Historical decision coverage, July 2023–September 2026 | 0 ledger rows | INSUFFICIENT evidence |
| High-conviction sweep/wick-fill selection S1 | Source support found; no historical performance run | NOT RUN |
| Opposing-resistance profit taking M1 | Source support found; plan-specific 90% exit near 68000 on Nov 19; remaining instructions incomplete | NOT RUN |
| Fees, funding, matched random entries, excess vs copying calls | Conditional design frozen; no comparable decision sample | NOT RUN; returns and intervals unknown |
| Arena promotion | No rule passed | No new track proposed |

The first evidence check D1 was registered in the new function docstring at
17:11:43 SAST and executed once at 15:13:55 UTC (17:13:55 SAST).
`var/reports/clo-924-evidence.json` contains the results, hashes and coverage lists.
No order path or existing arena track was changed. At D1 no strategy trial
or random-entry comparison was executed. The evidence check does not establish
that the rules lose money or lack an edge.

Missing verified fields in this draft: stop 80/80; target 76/80; partial profits
76/80; conviction words 70/80. These counts include unreviewed rows: they mean
unknown in this ledger, not that Dylan never supplied the details. Three seed
rows used assumed publication times on December 7–8; the actual publication
fields are unknown. The apparent high-conviction screen points at 62469.8 and
62009 must not silently inherit different spoken sweep ranges. Details and exact
transcript locators are in `research/dylan_bot/DECISIONS.md`.

Prior work read: Dylan arena README and arena score, strategy log, and the owner's
`Documents/pionex-dylan/RESULTS.md`. No learned-level, mood or one-hour-reaction
variant was rerun. The stated 31-fill copying benchmark is prior evidence, not a
fresh reproduction. `research/dylan/hits.md` was read (snapshot updated
2026-12-26T15:06:58Z). Its step-reversal replay and frozen 24h hit calibration are
different outcomes from the proposed stop/target/partial strategy. This report
does not turn that replay into profit or a substitute trade benchmark. This is
not a nightly/morning report; neither reporting cursor was consumed.

WHY: no in-window call decisions, incomplete source review, publication verification
and executable trigger/partial/runner instructions.
WHAT would change this: Scout supplies timestamped in-window BTC decisions and
chart/speaker verification, or a distinct researcher-defined proxy is registered
as such. Exact execution definitions and verified proxy bars/funding remain required.
NEXT D2, pre-registered but NOT RUN: prospective capture of the first 40 closed
explicitly high-conviction BTC plans after registration, with partial fractions
and triggers recorded before outcomes. No missing observation is reconstructed.
The later simulator needs frozen definitions before it runs. No winner before
the sample gate and independent Red Team review.

Disposition: **backlog**. Dependency: Research Scout's completed primary decision
extraction/reconciliation, historical evidence or a separately specified measurable
proxy, and operational exit definitions. No Telegram notice: this is a research
status report, outside the entry/reply-only policy.

## Subsequent registered mechanical proxy P1

After D1, a read-only archive coverage check found continuous hourly BTC perpetual
bars and a complete funding grid, permitting a separately labelled mechanical
test. `scripts/dylan_proxy_test.py::experiment` was registered at 17:18:27 SAST
before performance evaluation; the single run completed at 17:21:11 SAST.
This did not reconstruct the missing spoken decisions or change D1's verdict.

| P1 registered arm | Closed | Net mean/trade | Adjusted one-sided lower bound |
|---|---:|---:|---:|
| All candidates, full exit | 407 | -0.4110% | -0.7277% |
| Sweep/wick selection, full exit | 375 | -0.3632% | -0.7041% |
| All candidates, 90% partial plus runner | 367 | -0.4228% | -0.7617% |
| Sweep/wick selection, 90% partial plus runner | 344 | -0.4500% | -0.7924% |

**P1 FAIL.** All means were negative. The combined rule lost in both subperiods,
failed adjusted excess bounds against the controls, and beat only 12.8% of 1,000
random-entry paths (required 99.286%). Fees/slippage were 9 bps per side plus
signed archived funding using remaining units and hourly-open proxy marks.
The bounds use three-day block bootstrap, 3,000 resamples, Bonferroni alpha 0.05/7.
Random paths retained 182-236 trades versus the combined 344, a disclosed
conditional timing comparison with different retained counts. Historical reuse,
hourly recovery and arbitrary runner rules prevent treating this as Dylan's record.

WHY: negative net in both periods, negative adjusted net/excess bounds, failed
random gate. WHAT: independent new forward evidence meeting the frozen gates.
NEXT P2 NOT RUN: replace only the arbitrary runner with a source-explicit,
executable BTC exit after Scout captures it before outcome; retain other P1
rules and register the exact definition before testing. D2 is the separate
unrun prospective evidence-capture plan. No new arena track or win claim.

Full results, assumptions, source support and post-mortem:
`research/dylan_bot/PROXY_P1.md`; machine report:
`var/reports/clo-924-proxy-p1.json`; every simulated trade:
`var/reports/clo-924-proxy-p1-trades.json`. The original assignment remains backlog
for completed primary-source extraction and executable source exit instructions.

## Validation

All 809 Python unittest tests passed (184.282 seconds); all eight live-desk
JavaScript test files passed. Eleven targeted new regressions passed before
the experiment. The initial full Python run identified a missing literal
`Next variant:` label in the new log row; that reporting format was corrected
before the successful final run. No strategy parameters changed after results.
Saved-trade arithmetic, period boundaries and non-overlap checks all passed;
truncating at 10,000 candles left all 290 earlier signals identical. This is one
cutoff check, not an exhaustive look-ahead proof. Frozen P1 code hashes still match.
Details: `docs/status/clo-924-validation.json`.

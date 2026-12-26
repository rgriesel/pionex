# CLO-924-P1: sweep/wick selection plus partial exits — FAIL

Results written after the single run on 26 December 2026. The pre-run specification
is the `experiment` docstring in `scripts/dylan_proxy_test.py`, registered
17:18:27 SAST; results completed 17:21:11 SAST. Code/input-row hashes are in
`var/reports/clo-924-proxy-p1.json`. All simulated trades, including losses, are
in `var/reports/clo-924-proxy-p1-trades.json`.

This tests **our mechanical interpretation**, not a reconstruction of Dylan's
personal decisions. Source support: November 17 and 24 distinguish sweep/wick
plans from aggressive retracements; November 18–19 describe taking profits into
resistance, including a plan-specific approximately 90% exit near 68000.
The general 90% exit, runner target and hourly recovery below are researcher choices.

The existing `dylan_v1.signals` framework and pure `dylan_rules.resample` supply
point-in-time candidate zones/recoveries, unchanged. The four registered arms are
all candidates/full exit; sweep+wick only/full exit; all candidates/partial exit;
sweep+wick only/partial exit. Selection drops Fibonacci-only candidates. Full
exit uses the original opposing seven-day range edge beyond 1.5R, otherwise 3R.
Partial exit takes 90% there; the remaining 10% targets the greater of 3R and twice
that initial target distance. The stop stays fixed. Maximum hold 168 hours.

BTC only, July 2023–September 2026: 28,512 test hours plus 800 warmup hours from
the existing Binance archive PROXY perpetual candles. Complete hourly and eight-hour
funding grids passed the preflight; 3,564 funding records. Costs: 0.07% fee plus
0.02% slippage each side on actual turnover. Funding uses the archived signed
rate, remaining quantity and an hourly-open mark proxy; exact settlement marks
are unavailable. This is not a fully replicated exchange fill/account model.
Entry next open, one position per arm, risk 0.5–3%, target at least 1.5R, stop-first
ambiguous bars, adverse stop gaps, full holding window required before period end.

| Registered arm | Closed trades | Mean net per trade | Adjusted one-sided lower bound | Jul 2023–Jun 2025 mean | Jul 2025–Sep 2026 mean |
|---|---:|---:|---:|---:|---:|
| All candidates, full exit | 407 | -0.4110% | -0.7277% | -0.4686% | -0.3046% |
| Sweep/wick only, full exit | 375 | -0.3632% | -0.7041% | -0.4660% | -0.1760% |
| All candidates, partial exit | 367 | -0.4228% | -0.7617% | -0.5340% | -0.2050% |
| Sweep/wick only, partial exit | 344 | **-0.4500%** | **-0.7924%** | -0.6427% | -0.0713% |

Bounds use the existing calendar-complete three-day block bootstrap, 3,000
resamples, seed 924. Bonferroni alpha 0.05/7 covers four mean tests, two daily
excess tests and the random comparison: each displayed bound is a 99.286%
one-sided bound, not a 95% two-sided interval. The corresponding interval is
[lower bound, positive infinity). They do not establish an independently validated edge.

The combined arm beat **12.8%** of 1,000 conditional random-entry paths versus
the predeclared 99.286% threshold. Random mean: -0.2447% per trade. Random entry
times share quarter/hour and the observed side/risk/target templates, then sort
and skip overlaps. Random paths retained 182–236 trades versus 344 in the combined
arm: count and post-skip side distributions are not exactly matched. This null is
conditional on observed trade geometry and cannot prove causal zone selection.
No redraw or parameter change followed this result.

Combined-minus-all-full daily excess lower bound: -10.7443 bps/day.
Combined-minus-selection-full lower bound: -11.8084 bps/day. These are daily
strategy-stream differences, not paired per-trade treatment effects; partial
exits change holding times and which subsequent trades are eligible.

WHY FAIL: the combined proxy lost after costs in both subperiods, its adjusted
net/excess lower bounds were negative, and it underperformed the random gate.
Only the minimum sample gate passed. Selection alone was less negative than the
unfiltered control, but remained negative; its comparison is exploratory and
does not rescue the failed combined rule. The later combined subperiod was closer
to zero, still negative. No tuning to that near miss is justified.

WHAT would change the conclusion: genuinely new forward evidence meeting the
frozen net, uncertainty, control and random gates. This historical window was
already reused by earlier studies; a retrospective pass would still need new
forward trades and independent Red Team. There is no same-period copied-call
benchmark in the decision ledger, so this cannot establish a win over Dylan.

NEXT P2, NOT RUN: replace only the arbitrary 10% runner target with an executable
source-explicit BTC runner exit **after** Scout captures it before outcome.
Retain other P1 rules; register the exact exit before any new test. This conditional
variant is not permission to invent that missing instruction, tune P1, or execute
a second test now. D2 prospective decision capture remains a separate unrun
evidence-collection plan.

No new arena track proposed. No running track, order path, mandate, risk limit,
key or mode file changed. Simulated returns are not verified profit.

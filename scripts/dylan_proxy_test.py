"""One registered BTC-only mechanical proxy experiment; offline, research only."""
from __future__ import annotations

import hashlib
import json
import random
import sqlite3
import sys
from bisect import bisect_left
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pionex_lab.research.metrics import block_bootstrap_lower, summarize

H = 3_600_000
START = 1_688_169_600_000  # 2023-07-01 UTC
END = 1_790_812_800_000    # 2026-10-01 UTC
COST = 0.0009  # 0.07% fee + 0.02% slippage per side
HOLD = 168
ARMS = ("all_full", "sweep_wick_full", "all_partial", "sweep_wick_partial")


def walk(bars, funding, i, side, stop_distance, target_distance, partial):
    """Fixed entry at open; stop-first ambiguous bars; linear unit notional.

    Funding is charged on bar-open proxy mark and remaining quantity before that
    bar's exits. Exact funding marks unavailable: this is a disclosed proxy.
    Fees/slippage apply to entry and actual exit turnover. Adverse stop gaps fill
    at the worse open; target gaps receive no improvement. Full holding window
    required. No leverage/liquidation/account-equity model.
    """
    if i + HOLD > len(bars):
        return None
    entry = bars[i][1]
    stop = entry * (1 - side * stop_distance)
    target = entry * (1 + side * target_distance)
    runner = entry * (1 + side * max(3 * stop_distance, 2 * target_distance))
    remaining, gross, fees, paid, turnover = 1.0, 0.0, COST, 0.0, 1.0
    clipped = False

    def close(qty, px):
        nonlocal remaining, gross, fees, turnover
        gross += qty * side * (px / entry - 1)
        fees += qty * px / entry * COST
        turnover += qty * px / entry
        remaining -= qty

    for j in range(i, i + HOLD):
        t, op, high, low, cl, _ = bars[j]
        paid += side * remaining * op / entry * funding.get(t, 0.0)
        if (low <= stop if side == 1 else high >= stop):
            close(remaining, min(op, stop) if side == 1 else max(op, stop))
            reason = "stop"
            break
        if not clipped and (high >= target if side == 1 else low <= target):
            close(0.9 if partial else 1.0, target)
            clipped = True
            if not partial:
                reason = "target"
                break
        if partial and clipped and (high >= runner if side == 1 else low <= runner):
            close(remaining, runner)
            reason = "runner_target"
            break
    else:
        close(remaining, bars[j][4])
        reason = "time"
    return dict(entry_time=bars[i][0], exit_time=bars[j][0] + H, side=side,
                entry=entry, risk=stop_distance, target_distance=target_distance,
                net_bps=10000 * (gross - fees - paid), gross_bps=10000 * gross,
                cost_bps=10000 * fees, funding_bps=10000 * paid,
                turnover=turnover, reason=reason, partial_taken=clipped and partial)


def run_arm(bars, funding, signals, selected, partial):
    out, until = [], START
    for s in signals:
        if selected and s["kind"] not in ("sweep", "wick"):
            continue
        i, side = s["i"] + 1, s["side"]
        if i >= len(bars) or bars[i][0] < until or bars[i][0] < START:
            continue
        entry = bars[i][1]
        risk = side * (entry - s["stop"]) / entry
        target = side * (s["final"] - entry) / entry
        if not 0.005 <= risk <= 0.03 or target < 1.5 * risk:
            continue
        r = walk(bars, funding, i, side, risk, target, partial)
        if r:
            r["kind"] = s["kind"]
            out.append(r)
            until = r["exit_time"]
    return out


def paired_daily_difference(a, b):
    days = defaultdict(float)
    for sign, rows in ((1, a), (-1, b)):
        for r in rows:
            days[r["exit_time"] // (24 * H)] += sign * r["net_bps"]
    return [dict(entry_time=d * 24 * H, exit_time=d * 24 * H, net_bps=days[d])
            for d in range(START // (24 * H), END // (24 * H))]


def matched_random(bars, funding, templates):
    """1000 paths: quarter/hour/side/risk/target/exit templates; one position.

    Entry times sampled with replacement before sorting, then overlapping entries
    skipped. Counts therefore differ and are reported; not an exact-count null.
    Templates use realized risk/target distances, so this is a conditional timing
    comparison, not a causal proof that the whole zone process adds value.
    """
    pools = defaultdict(list)
    def group(t):
        dt = datetime.fromtimestamp(t / 1000, timezone.utc)
        return dt.year, (dt.month - 1) // 3, dt.hour
    for i in range(800, len(bars) - HOLD + 1):
        if bars[i][0] >= START:
            pools[group(bars[i][0])].append(i)
    rng = random.Random(924)
    means, counts = [], []
    for _ in range(1000):
        picks = sorted((rng.choice(pools[group(r["entry_time"])]), k)
                       for k, r in enumerate(templates))
        out, until = [], START
        for i, k in picks:
            if bars[i][0] < until:
                continue
            r = templates[k]
            z = walk(bars, funding, i, r["side"], r["risk"], r["target_distance"], True)
            out.append(z)
            until = z["exit_time"]
        counts.append(len(out))
        means.append(sum(r["net_bps"] for r in out) / len(out) if out else 0.0)
    return means, counts


def experiment():
    """CLO-924-P1 REGISTERED 2026-12-26 17:18:27 SAST BEFORE any returns run.

    ONE experiment, fixed four arms (not selected after results): existing
    dylan_v1.signals unfiltered/full, sweep+wick/full, unfiltered/partial,
    sweep+wick/partial. Reuse existing candidate/closed-bar recovery framework
    unchanged, start at 2023-07-01, BTC_USDT_PERP 60M only, end 2026-10-01
    exclusive, 800h warmup. S1 proxy excludes Fibonacci-only candidates; it does
    not pretend to recover spoken conviction. Hourly recovery is an engineering
    proxy, NOT his unmeasured 15m reaction or proprietary oscillator.

    M1 proxy takes 90% at existing final (opposing 7d range if >1.5R, else3R);
    10% runner at max(3R, twice initial target distance), or original stop or
    168h. No stop movement. These exact runner choices and generalization of90%
    are OUR assumptions, not Dylan's instructions. Keep full exits as control.
    Entry next hourly open; risk 0.5-3%, target>=1.5R measured at actual open.
    One position each arm. Ignore entry candidates without full168h before end.
    Costs9bps/side (7fee+2slippage) on turnover; actual archived funding rates
    times remaining units and hourly-open proxy mark. No funding gaps imputed.
    Normalize funding timestamps to nearest hour (archive millisecond offsets).
    Require complete hourly bars and8h funding grid over test window; refuse
    evaluation on missing/duplicate/nonfinite data. Read-only SQLite; no network.

    Null:1000 random entry paths seed924; same quarter/hour, side and observed
    risk/target templates, same partial exit/funding rules; sort then skip
    overlap. Report variable sample count; no redraw to improve results.
    Fixed bootstrap3000, three-day calendar blocks using existing metrics.py.
    Seven comparisons (4 arm net means +2 combined-minus-control daily means
    +1 random comparison), Bonferroni alpha0.05/7; random threshold99.2857%.
    PASS requires combined>=40 closed; positive mean/lower bound; positive net
    in Jul2023-Jun2025 AND Jul2025-Sep2026; combined-minus-all_full AND
    combined-minus-sweep_wick_full daily lower bounds>0; beats>=99.2857% null.
    All arms/results reported; no tuning or second test. Historical window
    already reused in prior studies: exploratory ONLY; no claim of a Dylan win.
    Even PASS only proposes a NEW dated track, no running-track edits, and still
    needs >=40 new forward closes and independent Red Team. On FAIL/INSUFFICIENT
    state why/what/one unrun variant; do not execute that variant in this run.
    """
    import math
    import ctypes
    if sys.platform == "win32":
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
    dest = ROOT / "var/reports/clo-924-proxy-p1.json"
    if dest.exists():
        raise SystemExit("P1 already recorded; no rerun/tuning permitted.")
    sys.path.insert(0, str(ROOT / "research/dylan_bot"))
    import dylan_v1 as v1
    with sqlite3.connect((ROOT / "var/proxy_market.db").as_uri() + "?mode=ro", uri=True) as db:
        raw = db.execute("SELECT open_time,open,high,low,close,volume FROM klines WHERE symbol='BTC_USDT_PERP' AND interval='60M' AND complete=1 AND open_time>=? AND open_time<? ORDER BY open_time", (START - 800 * H, END)).fetchall()
        fr = db.execute("SELECT t,rate FROM funding WHERE symbol='BTC_USDT' AND t>=? AND t<? ORDER BY t", (START, END)).fetchall()
    bars = [(r[0], *(float(x) for x in r[1:])) for r in raw]
    funding = {round(t / H) * H: float(rate) for t, rate in fr}
    expected_t = list(range(START - 800 * H, END, H))
    gaps = (list(r[0] for r in bars) != expected_t or len(fr) != len(funding)
            or sorted(funding) != list(range(START, END, 8 * H)))
    bad = any(not all(math.isfinite(x) for x in r) or min(r[1:5]) <= 0
              or not r[3] <= min(r[1], r[4]) <= max(r[1], r[4]) <= r[2]
              or r[5] < 0 for r in bars) or any(not math.isfinite(x) for x in funding.values())
    if gaps or bad:
        report = dict(registration="CLO-924-P1", verdict="INSUFFICIENT", strategy_test_executed=False,
                      why="Missing/duplicate/nonfinite hourly bars or funding", gaps=gaps, invalid_values=bad,
                      what_would_change_it="Complete verified PROXY inputs", next="P2 NOT RUN: source-reconciled same-rule data repair; no tuning")
    else:
        # Existing framework operates in seconds, metrics operate in milliseconds.
        seconds = [(int(r[0] / 1000), *r[1:]) for r in bars]
        signals = v1.signals(seconds, START // 1000)
        rows = {name: run_arm(bars, funding, signals, "sweep_wick" in name, "partial" in name)
                for name in ARMS}
        alpha = 0.05 / 7
        results = {}
        split = int(datetime(2025, 7, 1, tzinfo=timezone.utc).timestamp() * 1000)
        for name, trades in rows.items():
            result = summarize(trades)
            result["adjusted_one_sided_lower_bps"] = block_bootstrap_lower(trades, alpha, resamples=3000, seed=924)
            result["subperiods"] = {period: summarize([r for r in trades if (r["entry_time"] < split) == early])
                                    for period, early in (("2023-07_to_2025-06", True), ("2025-07_to_2026-09", False))}
            result["average_funding_bps"] = sum(r["funding_bps"] for r in trades) / len(trades) if trades else None
            results[name] = result
        combined = rows["sweep_wick_partial"]
        means, counts = matched_random(bars, funding, combined)
        mean = results["sweep_wick_partial"]["expectancy_bps"]
        null_pct = 100 * sum(mean > x for x in means) / len(means) if mean is not None else None
        differences = {name: block_bootstrap_lower(paired_daily_difference(combined, rows[name]), alpha,
                                                 resamples=3000, seed=924)
                       for name in ("all_full", "sweep_wick_full")}
        gates = dict(sample=len(combined) >= 40,
                     positive_adjusted_lower=(results["sweep_wick_partial"]["adjusted_one_sided_lower_bps"] or -1) > 0,
                     positive_both_subperiods=all((r["expectancy_bps"] or -1) > 0 for r in results["sweep_wick_partial"]["subperiods"].values()),
                     beats_controls=all((v or -1) > 0 for v in differences.values()),
                     beats_random=null_pct is not None and null_pct >= 100 * (1 - alpha))
        report = dict(registration="CLO-924-P1", verdict=("INSUFFICIENT" if len(combined) < 40 else "PASS" if all(gates.values()) else "FAIL"),
                      strategy_test_executed=True, proxy=True, asset="BTC", venue="Binance archive PROXY; not Pionex demo",
                      requested_start_ms=START, requested_end_exclusive_ms=END,
                      bars=len(bars), funding_observations=len(fr), funding_mark="hourly-open proxy; exact settlement mark unavailable",
                      arms=results, gates=gates, daily_excess_adjusted_lower_bps=differences,
                      alpha_per_gate=alpha, bootstrap_resamples=3000, random_runs=1000,
                      random_percent_beaten=null_pct, random_mean_bps=sum(means) / len(means),
                      random_count_min=min(counts), random_count_max=max(counts),
                      why="Failed gates: " + ", ".join(k for k, passed in gates.items() if not passed),
                      what_would_change_it="New independent forward evidence that passes the frozen cost, control, uncertainty and random gates; no claim that a fitted retrospective change fixes this.",
                      next="P2 NOT RUN: replace the arbitrary 10% runner target with a source-explicit runner exit only after Scout records an executable BTC instruction before outcome; retain all other P1 rules and require a new registration before testing.",
                      limitations=["Historical window reused; no untouched holdout", "Not Dylan's actual selection or exits", "No same-period copied-call benchmark", "Variable-count conditional random null", "Funding uses hourly-open proxy marks", "No leverage, liquidation or account return estimate"])
        trades_path = ROOT / "var/reports/clo-924-proxy-p1-trades.json"
        trades_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    paths = [Path(__file__).resolve(), ROOT / "research/dylan_bot/dylan_v1.py", ROOT / "research/dylan_bot/dylan_rules.py", ROOT / "pionex_lab/research/metrics.py"]
    report["code_sha256"] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    report["input_rows_sha256"] = hashlib.sha256(json.dumps([raw, fr], separators=(",", ":")).encode()).hexdigest()
    report["created_utc"] = datetime.now(timezone.utc).isoformat()
    dest.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    experiment()

"""Build the BTC decision evidence ledger. Offline; no trading or price replay.

Run from the repository root: py scripts/dylan_decisions.py
Annotations are human-reviewed paraphrases, never NLP-inferred trading rules.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

UNKNOWN = "unknown"
FIELDS = (
    "call_id video published_utc publication_status source side zone_low zone_high "
    "stated_reasons conviction_words entry_trigger stop target partial_profits "
    "last_call_action evidence_ref review_status scout_trigger scout_stop "
    "scout_targets scout_note source_refs source_asof source_recorded_at"
).split()
DECISION_FIELDS = (
    "stated_reasons conviction_words entry_trigger stop target partial_profits "
    "last_call_action evidence_ref"
).split()


def number(value):
    if value is None or value == "":
        return UNKNOWN
    return format(float(value), ".12g")


def call_key(video, side, lo, hi):
    return "|".join((video, side, number(lo), number(hi)))


def build_rows(levels, seeds, annotations):
    """One row per video/side/exact zone; retain source duplicates as references.

    Repeated zones in different videos stay separate observations, not independent
    trades. Publication times in the 7/8 December seed were assumed, per RESULTS.md.
    Scout commentary stays separate from presenter statements. Unknown never means
    no stop, zero target, no trade, or an observed decision to skip.
    """
    rows = {}
    for r, ref, seeded in (
        [(r, f"research/dylan/levels.jsonl:{i}", False)
         for i, r in enumerate(levels, 1)
         if r.get("kind") == "entry"
         and r.get("source") in ("daily_entry", "chart_hackers")]
        + [(r, f"research/dylan_bot/calls_seed.csv:{i}", True)
           for i, r in enumerate(seeds, 2)]
    ):
        if r.get("side") not in ("long", "short"):
            continue
        zone = ([r.get("zone_low"), r.get("zone_high")] if seeded
                else r.get("zone") or [r.get("low"), r.get("high")])
        lo, hi = zone
        if lo is not None and hi is not None:
            lo, hi = sorted((float(lo), float(hi)))
        key = call_key(r["video"], r["side"], lo, hi)
        if key in rows:
            rows[key]["source_refs"] += ";" + ref
            continue
        asof = r.get("published_utc") if seeded else r.get("asof", UNKNOWN)
        assumed = seeded and asof[:10] in ("2026-12-07", "2026-12-08")
        row = dict.fromkeys(FIELDS, UNKNOWN)
        row.update(call_id=hashlib.sha256(key.encode()).hexdigest()[:16],
                   video=r["video"], source=r.get("source", "seed_unspecified"),
                   side=r["side"], zone_low=number(lo), zone_high=number(hi),
                   published_utc=UNKNOWN if assumed else asof,
                   publication_status="assumed_in_seed" if assumed else "reported_not_reverified",
                   source_asof=asof, source_recorded_at=r.get("recorded_at", UNKNOWN),
                   source_refs=ref, scout_trigger=r.get("trigger") or UNKNOWN,
                   scout_stop=number(r.get("sl") or r.get("stop")),
                   scout_targets=json.dumps(r.get("targets") or r.get("tp") or r.get("target") or UNKNOWN),
                   scout_note=r.get("text") or UNKNOWN, review_status="not_primary_reviewed")
        annotation = annotations.get(key)
        if annotation:
            if any(k not in DECISION_FIELDS for k in annotation):
                raise ValueError(f"Invalid annotation field: {key}")
            if not annotation.get("evidence_ref"):
                raise ValueError(f"Missing evidence reference: {key}")
            row.update(annotation)
            row["review_status"] = "transcript_reviewed_frames_not_rechecked"
        rows[key] = row
    unused = set(annotations) - set(rows)
    if unused:
        raise ValueError(f"Unmatched annotations: {sorted(unused)}")
    return sorted(rows.values(), key=lambda x: (x["source_asof"], x["video"], x["side"], x["zone_low"]))


def preflight(rows):
    """CLO-924-D1 registered 2026-12-26 17:11:43 SAST, BEFORE this audit.

    Selection S1: retain only calls explicitly described by Dylan as high/strong/
    higher conviction or high confidence, with the stated sweep/wick-fill condition.
    Exclude explicit degen/aggressive/tentative calls; unknown remains unknown.
    These are statements of preference, not proof he actually entered.

    Management M1: take profits into his explicitly named opposing resistance;
    on IcAzxDLOwPY 06:15-07:15 he names 65100 as a TP area and says about 90%
    out near 68000. That quantity applies to that plan only. Do not generalize it.
    Unspecified partial quantity/timing/runner exits cannot be filled by default.

    Requested window: 2023-07-01 inclusive to 2026-10-01 exclusive, BTC only.
    Fixed admissibility check ONCE: primary-reviewed decisions in that window,
    verified publication/availability, operational triggers, stops, targets and
    partial quantities; same-period BTC bars and actual funding required.
    If absent: INSUFFICIENT, no return simulation, no random result fabricated.

    Conditional research design (NOT executable until missing definitions are
    registered): copy calls, S1, M1, S1+M1, all reported; matched random entries
    with identical side/session/risk/exit/cost/overlap policy, 1000 runs, seed 924.
    Fees 0.07% each side plus 0.02% slippage each side, signed funding on remaining
    notional at settlement. Stop first for ambiguous OHLC; no same-bar TP after
    an intrabar entry; no liquidation or leverage claim. Partial weights explicit.
    Max 7 days; one BTC position; next bar after information availability.
    Pass: >=40 closed trades per compared arm; net mean and improvement over
    copy calls have positive 95% day-block bootstrap lower bounds, beat >=95%
    matched random means, every result/cost/gap disclosed. Existing historical
    period reused by earlier trials, so even a pass requires NEW forward data
    (>=40 closes) and independent Red Team before any win claim or new track.
    No parameter grid, no tuning, no arena edits. This function checks evidence
    only; it is NOT an implementation or execution of those conditional tests.
    """
    historical = [r for r in rows if r["published_utc"] != UNKNOWN
                  and "2023-07-01" <= r["published_utc"][:10] < "2026-10-01"]
    return {
        "registration": "CLO-924-D1", "verdict": "INSUFFICIENT",
        "scope": "decision evidence feasibility; not a strategy performance test",
        "strategy_test_executed": False, "random_comparison_executed": False,
        "rows": len(rows), "videos": len({r["video"] for r in rows}),
        "primary_reviewed_rows": sum(r["review_status"].startswith("transcript_reviewed") for r in rows),
        "publication_status": dict(Counter(r["publication_status"] for r in rows)),
        "historical_window_call_rows": len(historical), "closed_trades": None,
        "returns": None, "confidence_interval": None,
        "missing_fields": {k: sum(r[k] == UNKNOWN for r in rows) for k in DECISION_FIELDS},
        "why": "No decision rows in the requested historical window; incomplete primary review, publication verification, operational triggers and partial/runner instructions. Price history cannot recreate those decisions.",
        "what_would_change_it": "Research Scout supplies timestamped BTC decision evidence in-window, or a separately registered measurable proxy is explicitly distinguished from Dylan's actions; verified bars/funding and frozen execution definitions then permit a test.",
        "next": "CLO-924-D2 NOT RUN: prospective capture of the first 40 closed, explicitly high-conviction BTC plans after registration; capture stated partial fractions and triggers before outcome, unknown otherwise. Freeze simulator definitions and compare copied plans and matched random entries; Red Team required. No track proposed.",
    }


def main():
    root = Path(__file__).resolve().parents[1]
    dest = root / "research/dylan_bot"
    levels_path = root / "research/dylan/levels.jsonl"
    seed_path = dest / "calls_seed.csv"
    annotation_path = dest / "decision_annotations.json"
    report_path = root / "var/reports/clo-924-evidence.json"
    if report_path.exists():
        raise SystemExit("Evidence audit already recorded; do not rerun CLO-924-D1.")
    levels = [json.loads(s) for s in levels_path.read_text(encoding="utf-8-sig").splitlines() if s.strip()]
    with seed_path.open(encoding="utf-8-sig", newline="") as f:
        seeds = list(csv.DictReader(f))
    annotations = json.loads(annotation_path.read_text(encoding="utf-8"))
    rows = build_rows(levels, seeds, annotations)
    primary_paths = {root / a["evidence_ref"].split()[0] for a in annotations.values()}
    for p in primary_paths:
        if not p.is_file():
            raise ValueError(f"Missing primary evidence: {p}")
    with (dest / "decisions.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    report = preflight(rows)
    report["created_utc"] = datetime.now(timezone.utc).isoformat()
    report["input_sha256"] = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (levels_path, seed_path, annotation_path, Path(__file__).resolve(), *sorted(primary_paths))}
    report["call_asof_range"] = [min(r["source_asof"] for r in rows), max(r["source_asof"] for r in rows)] if rows else None
    corpus = root / "research/dylan/evidence"
    corpus_videos = {p.name for p in corpus.iterdir() if p.is_dir() and any(p.glob("*.vtt"))}
    corpus_videos.update(p.name.split(".transcript")[0] for p in corpus.glob("*.transcript.txt"))
    report["corpus_videos"] = len(corpus_videos)
    report["registered_videos_without_evidence_in_requested_folder"] = sorted({r["video"] for r in rows} - corpus_videos)
    report["corpus_videos_without_registered_entry"] = sorted(corpus_videos - {r["video"] for r in rows})
    report["corpus_review_complete"] = False
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

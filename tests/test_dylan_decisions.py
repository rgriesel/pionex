import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("dylan_decisions", Path(__file__).resolve().parents[1] / "scripts/dylan_decisions.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def level(**kwargs):
    return dict(source="daily_entry", kind="entry", video="abc", side="long",
                zone=[100, 110], asof="2026-11-25T10:00:00Z", **kwargs)


class DecisionsTests(unittest.TestCase):
    def test_scout_trigger_never_becomes_presenter_statement(self):
        rows = m.build_rows([level(trigger="high conviction", stop=90, targets=[130])], [], {})
        self.assertEqual(rows[0]["scout_trigger"], "high conviction")
        for k in m.DECISION_FIELDS:
            self.assertEqual(rows[0][k], "unknown")

    def test_zone_dedup_preserves_references_and_different_videos(self):
        a = level()
        b = dict(a, zone=[110, 100])
        c = dict(a, video="def")
        rows = m.build_rows([a, b, c], [], {})
        self.assertEqual(len(rows), 2)
        self.assertIn("levels.jsonl:2", rows[0]["source_refs"])
        self.assertNotEqual(rows[0]["call_id"], rows[1]["call_id"])

    def test_seed_assumed_time_is_unknown_not_actionable(self):
        seed = dict(video="abc", side="long", zone_low="100", zone_high="110",
                    published_utc="2026-12-07T10:00:00Z", stop="", target="")
        r = m.build_rows([], [seed], {})[0]
        self.assertEqual(r["published_utc"], "unknown")
        self.assertEqual(r["publication_status"], "assumed_in_seed")
        self.assertEqual(r["source_asof"], seed["published_utc"])

    def test_unmatched_or_unreferenced_annotations_fail(self):
        key = m.call_key("abc", "long", 100, 110)
        with self.assertRaises(ValueError):
            m.build_rows([level()], [], {key: {"conviction_words": "high"}})
        with self.assertRaises(ValueError):
            m.build_rows([], [], {key: {"evidence_ref": "file 00:00"}})

    def test_no_fabricated_strategy_results_with_empty_history(self):
        report = m.preflight(m.build_rows([level()], [], {}))
        self.assertEqual(report["historical_window_call_rows"], 0)
        self.assertEqual(report["verdict"], "INSUFFICIENT")
        self.assertFalse(report["strategy_test_executed"])
        self.assertFalse(report["random_comparison_executed"])
        self.assertIsNone(report["returns"])
        self.assertIsNone(report["confidence_interval"])

    def test_review_only_applies_to_exact_video_side_zone(self):
        key = m.call_key("abc", "long", 100, 110)
        rows = m.build_rows([level(), dict(level(), side="short")], [],
                            {key: {"conviction_words": "high conviction", "evidence_ref": "file 01:00"}})
        self.assertEqual(rows[0]["conviction_words"], "high conviction")
        self.assertEqual(rows[1]["conviction_words"], "unknown")


if __name__ == "__main__":
    unittest.main()

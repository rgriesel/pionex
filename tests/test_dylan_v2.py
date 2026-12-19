"""Dylan v2 ablation mechanics (synthetic data only)."""
import sys
import unittest

from pionex_lab.util import PROJECT_ROOT

sys.path.insert(0, str(PROJECT_ROOT / "research"))
import dylan_v2 as v2  # noqa: E402
from test_dylan_futures import walk  # noqa: E402


class DylanV2(unittest.TestCase):
    def test_sixteen_named_variants_within_the_trial_cap(self):
        self.assertEqual(len({v2.name(v) for v in v2.VARIANTS}), 16)

    def test_every_variant_runs_and_respects_isolated_margin(self):
        t, o = walk(24 * 260, 4)
        for v in v2.VARIANTS:
            r = v2.simulate(t, o, {}, 10, t[0], t[-1] + 1, v)
            self.assertTrue(all(x["pnl"] >= -x["margin"] - 1e-9 for x in r["trades"]))
            if v["tier2_only"]:
                self.assertTrue(all(x["tier"] == 2 for x in r["trades"]))

    def test_quick_target_raises_win_rate_on_noise(self):
        t, o = walk(24 * 400, 5)
        base = dict(trend=0, entry=0, target=0, tier2_only=0)
        wr = lambda v: sum(x["pnl"] > 0 for x in v2.simulate(t, o, {}, 4, t[0], t[-1] + 1, v)["trades"])
        self.assertGreaterEqual(wr({**base, "target": 1}), wr(base))

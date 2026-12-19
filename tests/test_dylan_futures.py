"""Dylan two-tier futures test mechanics (synthetic data only)."""
import math
import random
import sys
import unittest

from pionex_lab.util import PROJECT_ROOT

sys.path.insert(0, str(PROJECT_ROOT / "research"))
import dylan_futures as d  # noqa: E402


def walk(n, seed):
    random.seed(seed)
    t, o, px = [], [], 100.0
    for k in range(n):
        op = px
        px *= math.exp(random.gauss(0, 0.006))
        t.append(1_640_995_200_000 + k * d.H)
        o.append((op, max(op, px) * 1.002, min(op, px) * 0.998, px))
    return t, o


class DylanFutures(unittest.TestCase):
    def test_liquidation_price_matches_margin_rule(self):
        for side in (1, -1):
            for lev in (4, 10, 100):
                p = d.liq_price(100.0, side, lev, 0.004, 0.001)
                qty, margin = lev, 1.0                       # notional 100 x lev on margin 100 -> per unit
                eq = margin - d.FEE * lev + side * qty * (p - 100.0) / 100.0
                self.assertAlmostEqual(eq, 0.005 * qty * p / 100.0, places=9)

    def test_plan_uses_only_prior_bars_and_two_tiers_per_side(self):
        t, o = walk(24 * 40, 2)
        i = next(k for k in range(700, len(t)) if t[k] % d.DAY == 0)
        zones = d.plan(o, i)
        self.assertEqual(d.plan(o[:i] + [(1, 1, 1, 1)] * 5, i), zones)  # future bars cannot change the plan
        self.assertTrue(all(z["tier"] in (1, 2) and z["side"] in (1, -1) for z in zones))

    def test_more_leverage_loses_more_on_a_random_walk(self):
        t, o = walk(24 * 300, 1)
        res = {lev: d.simulate(t, o, {}, lev, t[0], t[-1] + 1) for lev in (4, 100)}
        self.assertGreater(res[4]["final"], res[100]["final"])
        self.assertTrue(all(x["pnl"] >= -x["margin"] - 1e-9 for x in res[100]["trades"]))  # isolated margin

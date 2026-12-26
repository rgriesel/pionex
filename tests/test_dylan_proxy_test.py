import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("dylan_proxy_test", Path(__file__).resolve().parents[1] / "scripts/dylan_proxy_test.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def bars():
    return [(m.START + i * m.H, 100, 100.5, 99.5, 100, 1) for i in range(m.HOLD)]


class ProxyExecutionTests(unittest.TestCase):
    def test_ambiguous_stop_precedes_target_long_and_short(self):
        b = bars()
        b[0] = (m.START, 100, 105, 95, 100, 1)
        for side in (1, -1):
            r = m.walk(b, {}, 0, side, .01, .02, True)
            self.assertEqual(r["reason"], "stop")
            self.assertFalse(r["partial_taken"])
            self.assertAlmostEqual(r["gross_bps"], -100)

    def test_partial_exit_reduces_subsequent_funding_and_charges_turnover(self):
        b = bars()
        b[0] = (m.START, 100, 103, 99.5, 102, 1)
        b[1] = (m.START + m.H, 100, 105, 99.5, 104, 1)
        r = m.walk(b, {m.START: .001, m.START + m.H: .001}, 0, 1, .01, .02, True)
        self.assertEqual(r["reason"], "runner_target")
        self.assertAlmostEqual(r["gross_bps"], 220)
        self.assertAlmostEqual(r["funding_bps"], 11)
        self.assertAlmostEqual(r["turnover"], 2.022)
        self.assertAlmostEqual(r["net_bps"], 220 - 11 - 2.022 * 9)

    def test_funding_sign_and_time_exit(self):
        b = bars()
        for side in (1, -1):
            r = m.walk(b, {m.START: .001}, 0, side, .02, .04, False)
            self.assertEqual(r["reason"], "time")
            self.assertEqual(r["exit_time"], m.START + m.HOLD * m.H)
            self.assertAlmostEqual(r["net_bps"], -18 - side * 10)

    def test_no_truncated_horizon(self):
        self.assertIsNone(m.walk(bars()[:-1], {}, 0, 1, .02, .04, True))

    def test_selected_arm_excludes_fib_without_later_relabeling(self):
        b = bars()
        # Signal -1 means entry 0 in this synthetic fixture.
        s = [dict(i=-1, side=1, stop=98, final=104, kind="fib")]
        self.assertEqual(m.run_arm(b, {}, s, True, True), [])
        self.assertEqual(len(m.run_arm(b, {}, s, False, True)), 1)


if __name__ == "__main__":
    unittest.main()

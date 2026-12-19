"""Hypotheses pre-registered 2026-10-06 (synthetic data only) and hypothesis retirement."""
import math
import unittest

from pionex_lab.data.store import resample
from pionex_lab.strategies import catalog

from helpers import T0, make_bars, random_walk

HOUR = 3_600_000


def universe_5m(closes, vol=None, symbol="BTC_USDT"):
    b5 = make_bars(symbol, "5M", closes, vol=vol)
    b60 = make_bars(symbol, "60M", [closes[min(len(closes) - 1, k * 12 + 11)] for k in range(len(closes) // 12)])
    return {symbol: (b5, b60)}


def universe_1h(closes, symbol="BTC_USDT"):
    b = make_bars(symbol, "60M", closes)
    return {symbol: (b, resample(b, "4H"))}


def signals(strategy, universe, symbol="BTC_USDT"):
    prep = strategy.prepare(universe)
    n = len(universe[symbol][0])
    return [s for s in (strategy.check(prep, symbol, i) for i in range(strategy.warmup, n)) if s]


class CapitulationReversal(unittest.TestCase):
    def test_fires_after_a_high_volume_flush_and_not_on_calm_data(self):
        cls = catalog.ALL["capitulation_reversal"]
        calm = random_walk(400, 100.0, 0.0005, seed=3)
        self.assertEqual(signals(cls({"n": 6, "k": 3.0, "rr": 1.0}), universe_5m(calm)), [])
        flush = calm[:330] + [calm[329] * (1 - 0.006 * k) for k in range(1, 6)] + [calm[329] * 0.972]
        flush += [flush[-1] * 1.004] + [flush[-1] * 1.004 * (1 + 0.0002 * k) for k in range(1, 64)]
        vol = [10.0] * len(flush)
        vol[333] = 60.0                                                   # volume spike inside the drop
        sig = signals(cls({"n": 6, "k": 3.0, "rr": 1.0}), universe_5m(flush, vol))
        self.assertTrue(sig)
        s = sig[0]
        self.assertEqual(s.bar_time, T0 + 335 * 300_000)                  # bar 334 is the low; 335 is first green
        self.assertLess(s.stop, min(flush[330:336]))
        self.assertGreater(s.target, s.reference_price)
        self.assertLessEqual(s.max_hold_bars * 5, 240)


class BandSnapbackScalp(unittest.TestCase):
    def test_impulsive_close_below_band_targets_the_mean(self):
        cls = catalog.ALL["band_snapback_scalp"]
        p = {"k": 2.5, "trend": 0, "stop_atr": 1.0, "hold": 6}
        calm = random_walk(400, 100.0, 0.0004, seed=5)
        self.assertEqual(signals(cls(p), universe_5m(calm)), [])
        shock = calm[:350] + [calm[349] * 0.985] + calm[351:]
        sig = signals(cls(p), universe_5m(shock))
        self.assertTrue(sig)
        self.assertEqual(sig[0].bar_time, T0 + 350 * 300_000)
        self.assertGreater(sig[0].target, sig[0].reference_price)
        self.assertEqual(sig[0].max_hold_bars, 6)


class UsOpenBreakoutScalp(unittest.TestCase):
    def day(self, start_ms, breakout=True):
        """5m bars from 00:00 UTC on a US-summer date: flat, a 13:30-13:45 range, then a break."""
        n = 24 * 12
        closes = [100.0] * n
        k0 = (13 * 60 + 30) // 5
        closes[k0:k0 + 3] = [100.2, 99.9, 100.1]
        if breakout:
            closes[k0 + 5] = 100.6
        vol = [10.0] * n
        vol[k0 + 5] = 30.0
        b5 = make_bars("BTC_USDT", "5M", [100.0] * 300 + closes, start=start_ms - 300 * 300_000, spread=0.0005,
                       vol=[10.0] * 300 + vol)
        b60 = make_bars("BTC_USDT", "60M", [100.0] * (len(b5) // 12), start=b5.t[0])
        return {"BTC_USDT": (b5, b60)}

    def test_first_break_after_the_us_open_only_on_weekdays(self):
        from datetime import datetime, timezone
        cls = catalog.ALL["us_open_breakout_scalp"]
        p = {"stop_mid": 0, "rr": 1.5, "v_mult": 1.5}
        wed = int(datetime(2026, 7, 15, tzinfo=timezone.utc).timestamp() * 1000)
        sig = signals(cls(p), self.day(wed))
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0].bar_time, wed + ((13 * 60 + 30) + 25) * 60_000)
        self.assertLess(sig[0].stop, 100.0)
        self.assertEqual(signals(cls(p), self.day(wed, breakout=False)), [])
        sat = int(datetime(2026, 7, 18, tzinfo=timezone.utc).timestamp() * 1000)
        self.assertEqual(signals(cls(p), self.day(sat)), [])


class SessionDrift(unittest.TestCase):
    def test_enters_only_at_the_registered_hour_with_a_time_exit(self):
        cls = catalog.ALL["session_drift_1h"]
        closes = random_walk(24 * 20, 100.0, 0.004, seed=8)
        sig = signals(cls({"hour": 14, "hold": 2, "trend": 0}), universe_1h(closes))
        self.assertTrue(sig)
        for s in sig:
            self.assertEqual(((s.bar_time + HOUR) // HOUR) % 24, 14)     # entry at the 14:00 UTC open
            self.assertIsNone(s.target)
            self.assertEqual(s.max_hold_bars, 2)
        filtered = signals(cls({"hour": 14, "hold": 2, "trend": 1}), universe_1h(closes))
        self.assertLessEqual(len(filtered), len(sig))


class DeepPullback(unittest.TestCase):
    def test_deep_dip_in_uptrend_only(self):
        cls = catalog.ALL["deep_pullback_1h"]
        p = {"k": 1.5, "stop_atr": 1.5, "confirm": 0}
        up = [100 * (1.0015 ** k) for k in range(400)]
        dip = up[:380] + [up[379] * f for f in (0.985, 0.975, 0.97)] + up[383:]
        sig = signals(cls(p), universe_1h(dip))
        self.assertTrue(sig)
        for s in sig:
            self.assertGreater(s.target, s.reference_price)               # target is the EMA above the dip
            self.assertLessEqual(s.max_hold_bars, 4)
        down = [100 * (0.9985 ** k) for k in range(400)]
        crash = down[:380] + [down[379] * f for f in (0.985, 0.975, 0.97)] + down[383:]
        self.assertEqual(signals(cls(p), universe_1h(crash)), [])         # no 4h uptrend, no trade


class FundingExtreme(unittest.TestCase):
    def series(self, n_hours=24 * 120, low_at=None):
        """Hourly bars plus funding settled every 8h: alternating mild rates, one deep negative."""
        b = make_bars("BTC_USDT", "60M", random_walk(n_hours, 100.0, 0.003, seed=12))
        f = []
        for k in range(n_hours // 8):
            t = T0 + k * 8 * HOUR + 1                                     # 1 ms after the hour, as Binance does
            f.append((t, -0.0009 if t == low_at else 0.0001 * (1 + (k % 7))))
        return b, f

    def test_fresh_low_settlement_only_and_point_in_time(self):
        cls = catalog.ALL["funding_extreme_1h"]
        p = {"q": 0.05, "hold": 2, "stop_atr": 1.5}
        low_at = T0 + 300 * 8 * HOUR + 1                                  # after the 270-settlement warm-up
        b, f = self.series(low_at=low_at)
        self.assertEqual(signals(cls(p), {"BTC_USDT": (b, resample(b, "4H"))}), [])   # no funding attached
        b.funding = f
        sig = signals(cls(p), {"BTC_USDT": (b, resample(b, "4H"))})
        self.assertEqual(len(sig), 1)
        self.assertGreaterEqual(sig[0].decided_at, low_at)              # never before the settlement is known
        self.assertEqual(sig[0].bar_time, low_at - 1)                    # the first bar closing after it
        self.assertIsNone(sig[0].target)
        self.assertEqual(sig[0].max_hold_bars, 2)

    def test_fetch_pages_and_stores_settlements(self):
        import sqlite3
        from pionex_lab.data import proxy
        conn = sqlite3.connect(":memory:")
        now = T0 + 3000 * 8 * HOUR
        calls = []

        def get_json(url):
            calls.append(url)
            start = int(url.split("startTime=")[1].split("&")[0])
            first = max(start, T0)
            k0 = -(-(first - T0) // (8 * HOUR))
            return [{"fundingTime": T0 + (k0 + k) * 8 * HOUR, "fundingRate": "0.0001"}
                    for k in range(1000) if T0 + (k0 + k) * 8 * HOUR <= now]
        out = proxy.fetch_funding(conn, "BTC_USDT", now, days=1100, get_json=get_json)
        self.assertEqual(out["funding_rows"], 3001)
        self.assertGreaterEqual(len(calls), 4)                           # paged 1000 at a time
        again = proxy.fetch_funding(conn, "BTC_USDT", now, get_json=get_json)
        self.assertEqual(again["funding_rows_added"], 0)                 # resumes after the last settlement
        self.assertEqual(len(proxy.funding_series(conn, "BTC_USDT")), 3001)


class FundingSettlementBounce(unittest.TestCase):
    def test_after_a_known_crowded_long_settlement_only(self):
        cls = catalog.ALL["funding_settlement_bounce"]
        p = {"q": 0.9, "offset": 1, "hold": 6}
        days = 100
        b = make_bars("BTC_USDT", "5M", random_walk(days * 288, 100.0, 0.001, seed=4))
        hot = T0 + 290 * 8 * HOUR                                         # a settlement after the warm-up
        f = [(T0 + k * 8 * HOUR + 3, 0.0009 if T0 + k * 8 * HOUR == hot else 0.0001)          # baseline ties: mid-rank 0.5
             for k in range(days * 3)]
        self.assertEqual(signals(cls(p), universe_with(b, None)), [])     # no funding attached
        sig = signals(cls(p), universe_with(b, f))
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0].decided_at, hot + 5 * 60_000)             # one 5m bar after the settlement hour
        self.assertGreaterEqual(sig[0].decided_at, hot + 3)               # never before it is known
        self.assertIsNone(sig[0].target)
        neg = [(t, -r if t == hot + 3 else r) for t, r in f]               # the same tail, but longs not paying
        self.assertEqual(signals(cls(p), universe_with(b, neg)), [])


def universe_with(b5, funding):
    b60 = make_bars(b5.symbol, "60M", b5.c[11::12], start=b5.t[0])
    if funding is not None:
        b5.funding = funding
    elif hasattr(b5, "funding"):
        del b5.funding
    return {b5.symbol: (b5, b60)}


def path(waypoints, step=0.5, flat=280, start=103.0):
    """Hourly closes: `flat` bars at `start`, then straight legs through the waypoints."""
    out, last = [start] * flat, start
    for w in waypoints:
        n = max(1, round(abs(w - last) / step))
        out += [last + (w - last) * k / n for k in range(1, n + 1)]
        last = w
    return out + [last] * 10


class ElliottAbc(unittest.TestCase):
    # Sized like real BTC hourly swings (stops must stay within the 3% stop-distance cap).
    #          P0   P1   P2   P3   P4   P5   A      B      C      breakout
    TEXTBOOK = [100, 102, 101, 104, 103, 106, 104.6, 105.4, 103.6, 106]

    def sigs(self, waypoints, **p):
        params = {"k": 2.0, "rr": 1.5, "div": 0, **p}
        closes = path(waypoints, step=0.15, start=101.0)
        b = make_bars("BTC_USDT", "60M", closes, spread=0.0005)
        return closes, signals(catalog.ALL["elliott_abc_continuation_1h"](params), {"BTC_USDT": (b, resample(b, "4H"))})

    def test_buys_the_first_close_above_the_b_high(self):
        closes, sig = self.sigs(self.TEXTBOOK)
        self.assertEqual(len(sig), 1)
        i = (sig[0].bar_time - T0) // HOUR
        self.assertGreater(closes[i], 105.4)
        self.assertLessEqual(closes[i - 1], 105.4)
        self.assertLess(sig[0].stop, 103.6)                                # under the C low
        self.assertAlmostEqual(sig[0].features["retrace"], 0.4, delta=0.02)

    def test_rules_reject_overlap_and_too_deep_or_shallow_corrections(self):
        overlap = list(self.TEXTBOOK)
        overlap[4] = 101.5                                                  # wave 4 below the wave 1 high
        self.assertEqual(self.sigs(overlap)[1], [])
        shallow = list(self.TEXTBOOK)
        shallow[8] = 105.0                                                  # C retraces only ~17%
        self.assertEqual(self.sigs(shallow)[1], [])
        deep = list(self.TEXTBOOK)
        deep[8] = 100.5                                                     # C retraces ~92%
        self.assertEqual(self.sigs(deep)[1], [])

    def test_zigzag_pivots_are_point_in_time(self):
        closes = path(self.TEXTBOOK, step=0.15, start=101.0)
        b = make_bars("BTC_USDT", "60M", closes, spread=0.0005)
        from pionex_lab.strategies.indicators import atr
        for bar, price, kind, confirmed in catalog._zigzag(b.h, b.l, atr(b.h, b.l, b.c, 14), 2.0):
            self.assertGreater(confirmed, bar)                              # known only after the reversal


def with_metrics(b5, oi=None, ls=None):
    n = len(b5)
    b5.metrics = {"oi_usd": oi if oi is not None else [1e9] * n, "ls_count": ls if ls is not None else [1.0] * n}
    return b5


class Positioning(unittest.TestCase):
    def test_metrics_align_to_bar_open_and_gaps_are_nan(self):
        import sqlite3
        from pionex_lab.data import proxy
        conn = sqlite3.connect(":memory:")
        conn.executescript(proxy.METRICS_SCHEMA)
        conn.executemany("INSERT INTO metrics(symbol, t, oi_usd, ls_count) VALUES(?,?,?,?)",
                         [("BTC_USDT", T0 + k * 300_000, 100.0 + k, 1.0) for k in range(10) if k != 5])
        times = [T0 + k * 300_000 for k in range(10)] + [T0 + 30 * 300_000]
        m = proxy.metrics_aligned(conn, "BTC_USDT", times)
        self.assertEqual(m["oi_usd"][3], 103.0)                           # the snapshot at the bar's open
        self.assertEqual(m["oi_usd"][5], 104.0)                           # missing: previous within 10 min
        self.assertTrue(math.isnan(m["oi_usd"][-1]))                      # too old: NaN, never stale data
        rows = proxy.parse_metrics(b"create_time,symbol,a,b,c,d,e,f\n2023-04-01 00:05:00,BTCUSDT,1,2,3,4,5,\n")
        self.assertEqual(rows[0][0] % 300_000, 0)
        self.assertEqual(rows[0][1:], (1.0, 2.0, 3.0, 4.0, 5.0, None))

    def test_oi_flush_reversal_needs_the_oi_drop(self):
        cls = catalog.ALL["oi_flush_reversal"]
        p = {"n": 6, "drop": 0.015, "rr": 1.5}
        closes = random_walk(330, 100.0, 0.0005, seed=7)
        closes += [closes[-1] * (1 - 0.004 * k) for k in range(1, 7)] + [closes[-1] * 0.978]
        oi = [1e9] * 330 + [1e9 * (1 - 0.006 * k) for k in range(1, 8)]        # -4.2% OI over the flush
        u = universe_5m(closes)
        with_metrics(u["BTC_USDT"][0], oi=oi)
        sig = signals(cls(p), u)
        self.assertTrue(sig)
        self.assertEqual(sig[-1].bar_time, T0 + 336 * 300_000)              # the green bar after the flush
        with_metrics(u["BTC_USDT"][0])                                       # flat OI: no flush, no trade
        self.assertEqual(signals(cls(p), u), [])
        del u["BTC_USDT"][0].metrics                                         # no metrics (live engine): none
        self.assertEqual(signals(cls(p), u), [])

    def test_oi_confirmed_breakout_needs_rising_oi(self):
        cls = catalog.ALL["oi_confirmed_breakout"]
        p = {"n": 24, "oi_up": 0.005, "rr": 1.5}
        closes = [100 * (1.0003 ** k) for k in range(400)]
        closes[380:390] = [closes[379]] * 10
        closes[390] = closes[379] * 1.004                                    # first close above the 24-bar high
        u = universe_5m(closes)
        with_metrics(u["BTC_USDT"][0], oi=[1e9 * (1 + 0.001 * k) for k in range(400)])
        fired = [s.bar_time for s in signals(cls(p), u)]
        self.assertIn(T0 + 390 * 300_000, fired)
        with_metrics(u["BTC_USDT"][0])                                       # flat OI: short covering, skip
        self.assertNotIn(T0 + 390 * 300_000, [s.bar_time for s in signals(cls(p), u)])

    def test_crowded_short_squeeze_needs_crowded_shorts(self):
        cls = catalog.ALL["crowded_short_squeeze"]
        p = {"z0": 1.5, "trigger": 12, "rr": 1.5}
        n = 9000
        closes = random_walk(n, 100.0, 0.0008, seed=11)
        closes[-1] = max(closes[-13:-1]) * 1.004                             # breakout on the last bar
        ls = [1.0 + 0.05 * math.sin(k / 50) for k in range(n)]
        u = universe_5m(closes)
        with_metrics(u["BTC_USDT"][0], ls=ls[:-1] + [0.7])                   # ratio collapses: shorts crowded
        self.assertIn(T0 + (n - 1) * 300_000, [s.bar_time for s in signals(cls(p), u)])
        with_metrics(u["BTC_USDT"][0], ls=ls)
        self.assertNotIn(T0 + (n - 1) * 300_000, [s.bar_time for s in signals(cls(p), u)])


class ZeroTradeLabelling(unittest.TestCase):
    def test_zero_oos_trades_is_insufficient_data_and_untestable_ones_retire(self):
        from pionex_lab.cli import select_hypotheses
        from pionex_lab.research.backtest import CostModel
        from pionex_lab.research.registry import Registry
        from pionex_lab.research.walkforward import run_cycle
        from helpers import cleanup, mandate, tmp_paths
        paths, d = tmp_paths()
        try:
            universe = {}
            for k, s in enumerate(("BTC_USDT", "ETH_USDT")):
                b5 = make_bars(s, "5M", random_walk(30 * 288, 100 + 50 * k, 0.002, seed=3 + k))
                universe[s] = (b5, make_bars(s, "60M", b5.c[11::12], start=b5.t[0]))  # no metrics attached
            reg = Registry(paths.research)
            res = run_cycle(universe, reg, mandate(), CostModel(), T0 + 40 * 86_400_000,
                            strategy_names=["oi_flush_reversal"])
            self.assertEqual(res[0]["status"], "INSUFFICIENT_DATA")
            self.assertEqual(reg.rejection_counts(), {})
            self.assertEqual(reg.test_counts(), {"oi_flush_reversal": 1})
        finally:
            cleanup(d)
        active, retired = select_hypotheses(["a", "b"], {}, 5, {"a": 4, "b": 3})
        self.assertEqual((active, retired), (["b"], ["a"]))


class Mandate(unittest.TestCase):
    def test_new_hypotheses_respect_search_budget_and_holding_cap(self):
        from helpers import mandate
        q = mandate().qualification
        for name in ("oi_flush_reversal", "oi_confirmed_breakout", "crowded_short_squeeze", "oi_flush_reversal_1h",
                     "capitulation_reversal", "band_snapback_scalp", "us_open_breakout_scalp", "funding_settlement_bounce",
                     "elliott_abc_continuation",
                     "funding_extreme_1h", "elliott_abc_continuation_1h", "session_drift_1h",
                     "deep_pullback_1h", "liquidity_sweep_1h", "liquidity_sweep_wl_1h"):
            cls = catalog.ALL[name]
            self.assertLessEqual(len(cls.grid), int(q["max_parameter_trials_per_hypothesis"]))
            bar_min = catalog.INTERVAL_MS[cls.base_interval] // 60_000
            self.assertLessEqual(cls.max_hold_bars * bar_min, 240)


class Retirement(unittest.TestCase):
    def test_rejected_twice_is_retired_and_least_tested_go_first(self):
        from pionex_lab.cli import select_hypotheses
        names = ["a", "b", "c", "d"]
        active, retired = select_hypotheses(names, {"a": 2, "b": 1, "c": 5}, 5)
        self.assertEqual(retired, ["a", "c"])
        self.assertEqual(active, ["d", "b"])
        active, _ = select_hypotheses(names, {}, 2)
        self.assertEqual(active, ["a", "b"])                              # budget cap keeps catalog order
        self.assertEqual(select_hypotheses(["a"], {"a": 2}, 5), ([], ["a"]))


if __name__ == "__main__":
    unittest.main()


class LiquiditySweep(unittest.TestCase):
    """Pre-registered 2026-12-19 (synthetic data only)."""

    def bars(self, sweep_close):
        closes = [100 + 0.5 * math.sin(k / 5) for k in range(300)]
        closes[280] = sweep_close
        b = make_bars("BTC_USDT", "60M", closes)
        b.l[280] = 98.0                                                   # wick below the 168h low
        return {"BTC_USDT": (b, resample(b, "4H"))}

    def test_sweep_and_reclaim_goes_long_with_stop_under_the_wick(self):
        cls = catalog.ALL["liquidity_sweep_1h"]
        sig = signals(cls({"lookback": 168, "div": 0, "rr": 1.5}), self.bars(99.8))
        self.assertEqual([s.bar_time for s in sig], [T0 + 280 * HOUR])
        s = sig[0]
        self.assertAlmostEqual(s.stop, 98.0 * 0.997)
        self.assertGreater(s.target, s.reference_price)
        self.assertLessEqual(s.max_hold_bars, 4)

    def test_no_trade_when_price_closes_below_the_swept_low(self):
        cls = catalog.ALL["liquidity_sweep_1h"]
        self.assertEqual(signals(cls({"lookback": 168, "div": 0, "rr": 1.5}), self.bars(98.5)), [])

    def test_grid_is_bounded_and_registered_hourly(self):
        cls = catalog.ALL["liquidity_sweep_1h"]
        self.assertIn(cls.name, catalog.TIMEFRAMES["1h"][2])
        self.assertLessEqual(len(cls.grid), 20)


class LiquiditySweepWl(unittest.TestCase):
    """WL Oscillator-triggered variant, pre-registered 2026-12-19 (synthetic data only)."""

    def fire(self, fire_at, sweep_close=99.8):
        cls = catalog.ALL["liquidity_sweep_wl_1h"]
        st = cls({"lookback": 168, "trigger": "rev", "rr": 1.5})
        uni = LiquiditySweep.bars(self, sweep_close)
        prep = st.prepare(uni)
        n = len(uni["BTC_USDT"][0])
        prep["BTC_USDT"]["wl"] = {"rev": [1 if i == fire_at else 0 for i in range(n)]}
        return [s for s in (st.check(prep, "BTC_USDT", i) for i in range(st.warmup, n)) if s]

    def test_oscillator_trigger_shortly_after_a_sweep(self):
        sig = self.fire(281)
        self.assertEqual([s.bar_time for s in sig], [T0 + 281 * HOUR])
        self.assertAlmostEqual(sig[0].stop, 98.0 * 0.997)

    def test_no_trade_without_a_recent_sweep_or_after_a_failed_reclaim(self):
        self.assertEqual(self.fire(295), [])                               # trigger too long after the sweep
        self.assertEqual(self.fire(281, sweep_close=98.5), [])             # never reclaimed the level

    def test_no_trade_once_price_already_reached_the_range_midpoint(self):
        self.assertEqual(self.fire(283), [])                              # close above the target: nothing left

    def test_real_oscillator_runs_on_hourly_bars(self):
        cls = catalog.ALL["liquidity_sweep_wl_1h"]
        for p in cls.grid:
            signals(cls(p), universe_1h(random_walk(24 * 30, 100.0, 0.006, seed=3)))

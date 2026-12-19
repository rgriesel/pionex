"""Dylan v2 ablation: which missing ingredient helps? Frozen in research/dylan_v2_prereg.md.

Run: python research/dylan_v2.py OUT_DIR. Reuses v1 data loading, zones, costs and liquidation.
Simulated trades only; nothing here can place an order.
"""
from __future__ import annotations

import itertools
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dylan_futures as v1  # noqa: E402

VARIANTS = [dict(zip(("trend", "entry", "target", "tier2_only"), c)) for c in itertools.product((0, 1), repeat=4)]
SMA_BARS = 200 * 24


def name(v):
    return "".join(c if v[k] else "-" for c, k in zip("TRQH", ("trend", "entry", "target", "tier2_only")))


def simulate(t, o, fund, lev, start, end, v, liq=v1.BASE_LIQ):
    mmr, lf = liq
    cash, peak, mdd, ruined = 100.0, 100.0, 0.0, None
    pos, orders, trades = [], [], []
    lo = next(i for i, x in enumerate(t) if x >= start)
    hi = next((i for i, x in enumerate(t) if x >= end), len(t))
    csum = [0.0]
    for b in o:
        csum.append(csum[-1] + b[3])
    for i in range(max(lo, SMA_BARS if v["trend"] else 672), hi):
        ti, (op, hh, ll, cl) = t[i], o[i]
        if ti % v1.DAY == 0:
            orders = v1.plan(o, i)
            if v["tier2_only"]:
                orders = [z for z in orders if z["tier"] == 2]
            if v["trend"]:
                sma = (csum[i] - csum[i - SMA_BARS]) / SMA_BARS
                up = o[i - 1][3] > sma
                orders = [z for z in orders if (z["side"] == 1) == up]
        rate = fund.get(ti)
        if rate is not None:
            for p in pos:
                p["fund"] -= p["side"] * rate * p["qty"] * op
        still = []
        for p in pos:
            s = p["side"]
            worst, best = (ll, hh) if s == 1 else (hh, ll)
            hit = None
            for why, px in sorted([("liq", p["liq"]), ("stop", p["stop"])], key=lambda z: abs(z[1] - p["entry"])):
                if (worst - px) * s <= 0:
                    hit = (why, px if (op - px) * s > 0 else op)
                    break
            if not hit and (best - p["target"]) * s >= 0:
                hit = ("target", p["target"] if (p["target"] - op) * s > 0 else op)
            if not hit and i - p["i"] >= 168:
                hit = ("time", cl)
            if hit:
                cash += v1.close_trade(p, hit, ti, trades)
            else:
                still.append(p)
        pos = still
        for od in list(orders):
            s, lvl = od["side"], od["level"]
            touched = (ll if s == 1 else hh) * s <= lvl * s
            if not touched or len(pos) >= 2:
                continue
            if v["entry"]:
                if (cl - lvl) * s <= 0:
                    continue                                  # swept but not reclaimed yet: keep waiting
                px = cl * (1 + s * v1.SLIP)
            else:
                px = (min(op, lvl) if s == 1 else max(op, lvl)) * (1 + s * v1.SLIP)
            orders.remove(od)
            used = sum(p["margin"] for p in pos)
            margin = min(cash * v1.MARGIN[od["tier"]], cash - used)
            if margin <= 0:
                continue
            qty = margin * lev / px
            stop = px * (1 - s * v1.STOP)
            target = px * (1 + s * v1.STOP) if v["target"] else od["target"]
            if (target - px) * s <= 0:
                continue
            p = {"side": s, "tier": od["tier"], "entry": px, "qty": qty, "margin": margin, "i": i, "t_in": ti,
                 "stop": stop, "target": target, "fund": 0.0, "fee_in": qty * px * v1.FEE,
                 "liq": v1.liq_price(px, s, lev, mmr, lf)}
            near = min([("liq", p["liq"]), ("stop", p["stop"])], key=lambda z: abs(z[1] - px))
            if not v["entry"] and ((ll if s == 1 else hh) - near[1]) * s <= 0:
                cash += v1.close_trade(p, near, ti, trades)      # limit fill bar also hit the stop
            else:
                pos.append(p)                                     # reclaim fills at the close: next bar on
        equity = cash + sum(p["side"] * p["qty"] * (cl - p["entry"]) for p in pos)
        peak = max(peak, equity)
        mdd = max(mdd, 1 - equity / peak)
        if equity < 10:
            for p in pos:
                cash += v1.close_trade(p, ("ruin", cl), ti, trades)
            pos, ruined = [], ti
            break
    for p in pos:
        cash += v1.close_trade(p, ("end", o[hi - 1][3]), t[hi - 1], trades)
    return {"final": round(cash, 2), "max_dd": round(mdd, 4), "ruined_at": ruined, "trades": trades}


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    data = {s: v1.load(s) for s in v1.SYMBOLS}
    from datetime import datetime, timezone
    t0 = lambda ym: int(datetime.strptime(ym, "%Y-%m").replace(tzinfo=timezone.utc).timestamp() * 1000)
    per = {"in_sample": (t0("2022-01"), t0(v1.SPLIT)), "out_of_sample": (t0(v1.SPLIT), t0("2026-12"))}
    table = {}
    for v in VARIANTS:
        for p, (a, b) in per.items():
            table.setdefault(name(v), {})[p] = {s: v1.stats(simulate(*data[s], 4, a, b, v)) for s in v1.SYMBOLS}
    med = lambda rows, k: statistics.median((r[k] or 0) for r in rows.values())
    ok = [n for n in table if all(r["trades"] >= 40 for r in table[n]["in_sample"].values())]
    chosen = max(ok, key=lambda n: med(table[n]["in_sample"], "profit_factor"), default=None)
    verdict = {"chosen": chosen, "eligible": ok}
    if chosen:
        v = next(x for x in VARIANTS if name(x) == chosen)
        oos = {lev: {s: v1.stats(simulate(*data[s], lev, *per["out_of_sample"], v)) for s in v1.SYMBOLS}
               for lev in (4, 5, 10)}
        r4 = oos[4]
        checks = {"median_pf_ge_1_2": med(r4, "profit_factor") >= 1.2,
                  "above_100_on_2of3": sum(x["final"] > 100 for x in r4.values()) >= 2,
                  "no_ruin": not any(x["ruined"] for x in r4.values()),
                  "max_dd_below_50": all(x["max_dd"] < 0.5 for x in r4.values())}
        verdict.update(out_of_sample=oos, checks=checks, result="PASS" if all(checks.values()) else "FAIL")
    seventy = [n for n in table if med(table[n]["out_of_sample"], "win_rate") >= 0.70
               and med(table[n]["out_of_sample"], "profit_factor") >= 1.2]
    verdict["variants_70pct_and_pf_1_2_out_of_sample"] = seventy
    lines = ["Variant letters: T=trend filter, R=sweep-and-reclaim entry, Q=quick 1R target, H=high-conviction tier only",
             "| Variant | Period | Median win % | Median PF | BTC $ | ETH $ | SOL $ | Trades (B/E/S) |", "|" + "---|" * 8]
    for n in table:
        for p in per:
            r = table[n][p]
            lines.append(f"| {n} | {p} | {med(r, 'win_rate'):.0%} | {med(r, 'profit_factor'):.2f} | "
                         + " | ".join(str(r[s]["final"]) for s in v1.SYMBOLS) + " | "
                         + "/".join(str(r[s]["trades"]) for s in v1.SYMBOLS) + " |")
    report = "\n".join(lines) + "\n\n" + json.dumps(verdict, indent=1)
    (out / "dylan_v2_report.md").write_text(report)
    print(report)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dylan_v2_out")

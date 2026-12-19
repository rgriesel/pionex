"""Dylan two-tier futures test: single frozen PROXY experiment. Never imports execution code.

Rules: research/dylan_futures_prereg.md (frozen before any data was loaded).
Run: python research/dylan_futures.py OUT_DIR   (downloads public data.binance.vision archives)
Simulated trades only; nothing here can place an order.
"""
from __future__ import annotations

import csv
import io
import json
import statistics
import sys
import urllib.request
import zipfile
from pathlib import Path

SYMBOLS = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
MONTHS = [f"{y}-{m:02d}" for y in range(2022, 2027) for m in range(1, 13) if f"{y}-{m:02d}" <= "2026-11"]
SPLIT = "2025-01"
H, DAY = 3_600_000, 86_400_000
FEE, SLIP, STOP = 0.0005, 0.0002, 0.02
MARGIN = {1: 0.25, 2: 0.50}
ARMS = {"risk_4x": 4, "5x": 5, "10x": 10, "20x": 20, "100x": 100}
BASE_LIQ, STRESS_LIQ = (0.004, 0.001), (0.005, 0.005)
URL = "https://data.binance.vision/data/futures/um/monthly/{kind}/{s}/{sub}{s}-{iv}{m}.zip"


def _rows(blob):
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        text = z.read(z.namelist()[0]).decode()
    return [r for r in csv.reader(io.StringIO(text)) if r and r[0][:1].isdigit()]


def _get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pionex-lab"}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404 or k == 3:
                raise
        except Exception:
            if k == 3:
                raise


def _ms(x):
    v = int(float(x))
    return v // 1000 if v > 1e14 else v


MISSING = []


def _month(kind, sym, iv, m):
    sub = "1h/" if kind == "klines" else ""
    try:
        return _rows(_get(URL.format(kind=kind, s=sym, sub=sub, iv=iv, m=m)))
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        MISSING.append(f"{sym} {kind} {m}")               # archive not published: recorded, not filled
        return []


def load(sym):
    bars, fund = {}, {}
    for m in MONTHS:
        for r in _month("klines", sym, "1h-", m):
            bars[_ms(r[0])] = (float(r[1]), float(r[2]), float(r[3]), float(r[4]))
        for r in _month("fundingRate", sym, "fundingRate-", m):
            fund[_ms(r[0]) // H * H] = float(r[2])
    t = sorted(bars)
    if len(t) < 24 * 365 * 4 or len(fund) < 3 * 365 * 4:
        raise SystemExit(f"{sym}: only {len(t)} hourly bars and {len(fund)} funding rows; refusing to run")
    return t, [bars[x] for x in t], fund


def plan(o, i):
    """Four zones from completed bars only (i = first bar of the new UTC day)."""
    h7, l7 = max(b[1] for b in o[i - 168:i]), min(b[2] for b in o[i - 168:i])
    h28, l28 = max(b[1] for b in o[i - 672:i]), min(b[2] for b in o[i - 672:i])
    last, mid = o[i - 1][3], (h7 + l7) / 2
    zones = [(1, 1, l7), (1, 2, l28 if l28 <= .98 * l7 else .97 * l7),
             (-1, 1, h7), (-1, 2, h28 if h28 >= 1.02 * h7 else 1.03 * h7)]
    out = []
    for side, tier, lvl in zones:
        if abs(last - lvl) / last < 0.005 or (lvl - last) * side > 0:
            continue                                      # too close, or already through it
        if (mid - lvl) * side < STOP * lvl:
            continue                                      # target nearer than the stop
        out.append({"side": side, "tier": tier, "level": lvl, "target": mid})
    return out


def liq_price(entry, side, lev, mmr, lf):
    """Closed form of: margin + side*qty*(P - entry) - entry fee = (mmr + lf) * qty * P."""
    m = 1 / lev - FEE                                     # margin per unit notional after entry fee
    return entry * (1 - side * m) / (1 - side * (mmr + lf))


def simulate(t, o, fund, lev, start, end, liq=BASE_LIQ):
    mmr, lf = liq
    cash, peak, mdd, ruined = 100.0, 100.0, 0.0, None
    pos, orders, trades = [], [], []
    lo = next(i for i, x in enumerate(t) if x >= start)
    hi = next((i for i, x in enumerate(t) if x >= end), len(t))
    for i in range(max(lo, 672), hi):
        if ruined:
            break
        ti, (op, hh, ll, cl) = t[i], o[i]
        if ti % DAY == 0:
            orders = plan(o, i)
        rate = fund.get(ti)
        if rate is not None:
            for p in pos:
                p["fund"] -= p["side"] * rate * p["qty"] * op
        still = []
        for p in pos:                                     # exits on bars after the fill bar
            s = p["side"]
            worst, best = (ll, hh) if s == 1 else (hh, ll)
            adverse_first = sorted([("liq", p["liq"]), ("stop", p["stop"])], key=lambda z: abs(z[1] - p["entry"]))
            hit = None
            for why, px in adverse_first:
                if (worst - px) * s <= 0:
                    hit = (why, px if (op - px) * s > 0 else op)
                    break
            if not hit and (best - p["target"]) * s >= 0:
                hit = ("target", p["target"] if (p["target"] - op) * s > 0 else op)
            if not hit and i - p["i"] >= 168:
                hit = ("time", cl)
            if hit:
                cash += close_trade(p, hit, ti, trades)
            else:
                still.append(p)
        pos = still
        for od in list(orders):                           # fills
            s, lvl = od["side"], od["level"]
            if (ll if s == 1 else hh) * s > lvl * s or len(pos) >= 2:
                continue
            orders.remove(od)
            used = sum(p["margin"] for p in pos)
            margin = min(cash * MARGIN[od["tier"]], cash - used)
            if margin <= 0:
                continue
            px = (min(op, lvl) if s == 1 else max(op, lvl)) * (1 + s * SLIP)
            qty = margin * lev / px
            p = {"side": s, "tier": od["tier"], "entry": px, "qty": qty, "margin": margin, "i": i, "t_in": ti,
                 "stop": px * (1 - s * STOP), "target": od["target"], "fund": 0.0, "fee_in": qty * px * FEE,
                 "liq": liq_price(px, s, lev, mmr, lf)}
            worst = ll if s == 1 else hh
            near = min([("liq", p["liq"]), ("stop", p["stop"])], key=lambda z: abs(z[1] - px))
            if (worst - near[1]) * s <= 0:
                cash += close_trade(p, near, ti, trades)
            else:
                pos.append(p)
        equity = cash + sum(p["side"] * p["qty"] * (cl - p["entry"]) for p in pos)
        peak = max(peak, equity)
        mdd = max(mdd, 1 - equity / peak)
        if cash < 10:
            ruined = ti
    for p in pos:
        cash += close_trade(p, ("end", o[hi - 1][3]), t[hi - 1], trades)
    return {"final": round(cash, 2), "max_dd": round(mdd, 4), "ruined_at": ruined, "trades": trades}


def close_trade(p, hit, ti, trades):
    why, px = hit
    if why == "liq":
        pnl = -p["margin"]
    else:
        pnl = p["side"] * p["qty"] * (px - p["entry"]) + p["fund"] - p["fee_in"] - p["qty"] * px * FEE
    trades.append({"t_in": p["t_in"], "t_out": ti, "side": p["side"], "tier": p["tier"], "why": why,
                   "entry": round(p["entry"], 4), "exit": round(px, 4), "pnl": round(pnl, 4),
                   "margin": round(p["margin"], 4)})
    return pnl


def stats(r):
    tr = r["trades"]
    wins = [x["pnl"] for x in tr if x["pnl"] > 0]
    loss = [-x["pnl"] for x in tr if x["pnl"] <= 0]
    pf = sum(wins) / sum(loss) if loss and sum(loss) > 0 else None
    by = {}
    for tier in (1, 2):
        sub = [x for x in tr if x["tier"] == tier]
        by[f"tier{tier}_trades"] = len(sub)
        by[f"tier{tier}_win_rate"] = round(sum(x["pnl"] > 0 for x in sub) / len(sub), 3) if sub else None
    return {"final": r["final"], "max_dd": r["max_dd"], "ruined": r["ruined_at"] is not None, "trades": len(tr),
            "win_rate": round(len(wins) / len(tr), 3) if tr else None, "profit_factor": round(pf, 3) if pf else pf,
            "liquidations": sum(x["why"] == "liq" for x in tr), **by}


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    data = {s: load(s) for s in SYMBOLS}
    t0 = lambda ym: int(__import__("datetime").datetime.strptime(ym, "%Y-%m").replace(
        tzinfo=__import__("datetime").timezone.utc).timestamp() * 1000)
    periods = {"in_sample": (t0("2022-01"), t0(SPLIT)), "out_of_sample": (t0(SPLIT), t0("2026-12"))}
    res, raw = {}, {}
    for arm, lev in ARMS.items():
        for per, (a, b) in periods.items():
            for s in SYMBOLS:
                r = simulate(*data[s], lev, a, b)
                res.setdefault(arm, {}).setdefault(per, {})[s] = stats(r)
                raw[f"{arm}/{per}/{s}"] = r["trades"]
    ok = [arm for arm in ARMS if all(not v["ruined"] and v["max_dd"] < 0.5 for v in res[arm]["in_sample"].values())]
    chosen = max(ok, key=lambda arm: statistics.median(v["final"] for v in res[arm]["in_sample"].values()), default=None)
    verdict = {"chosen_arm": chosen, "acceptable_in_sample": ok, "missing_archives": MISSING}
    if chosen:
        oos = res[chosen]["out_of_sample"]
        stress = {s: stats(simulate(*data[s], ARMS[chosen], *periods["out_of_sample"], liq=STRESS_LIQ)) for s in SYMBOLS}
        pfs = [v["profit_factor"] or 0 for v in oos.values()]
        checks = {"above_100_on_2of3": sum(v["final"] > 100 for v in oos.values()) >= 2,
                  "median_pf_ge_1_2": statistics.median(pfs) >= 1.2,
                  "no_ruin": not any(v["ruined"] for v in oos.values()),
                  "max_dd_below_50": all(v["max_dd"] < 0.5 for v in oos.values()),
                  "stress_above_100_on_2of3": sum(v["final"] > 100 for v in stress.values()) >= 2}
        verdict.update(stress_out_of_sample=stress, checks=checks, result="PASS" if all(checks.values()) else "FAIL")
    else:
        verdict["result"] = "FAIL (no leverage level acceptable in-sample)"
    (out / "dylan_futures_results.json").write_text(json.dumps({"results": res, "verdict": verdict}, indent=1))
    (out / "dylan_futures_trades.json").write_text(json.dumps(raw))
    lines = ["| Arm | Period | Symbol | Final $ | Max DD | Trades | Win % | PF | Liqs | Ruined |", "|" + "---|" * 10]
    for arm in ARMS:
        for per in periods:
            for s, v in res[arm][per].items():
                lines.append(f"| {arm} | {per} | {s} | {v['final']} | {v['max_dd']:.0%} | {v['trades']} | "
                             f"{(v['win_rate'] or 0):.0%} | {v['profit_factor']} | {v['liquidations']} | {v['ruined']} |")
    (out / "dylan_futures_report.md").write_text("\n".join(lines) + "\n\n" + json.dumps(verdict, indent=1))
    print("\n".join(lines))
    print(json.dumps(verdict, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dylan_out")

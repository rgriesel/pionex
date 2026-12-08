"""
Opening-range breakout (ORB) backtest — the QQQ strategy from the Algovibes video
(Zarattini & Aziz 2023 rule), with Pionex fees vs. the video's cost assumption.

Rules
  * Opening range = first 5-minute bar of the US session (09:30-09:35 New York time).
  * Green bar -> long, red bar -> short, doji -> no trade. Entry at the open of the next bar.
  * Stop: opposite end of the opening bar ("plain").  Or, with --stop atr,
    10% of the 14-day average daily range ("wider stop" variant).
  * Target: 10 x risk. Anything still open is closed at the 16:00 close.
  * If stop and target are both touched in one bar, the stop is assumed (conservative).
  * Size: risk 1% of equity per trade, capped at --max-lev x equity notional.

Cost models (each charged on entry AND exit)
  video      : $0.01 per share, the bid/ask estimate used in the video
  pionex     : 0.05% taker per side (Pionex perpetual futures, standard tier)
  pionex_mk  : 0.02% maker entry + 0.05% taker exit (limit entry; fills not guaranteed)
  pionex_spot: 0.10% per side (tokenized-stock spot, e.g. QQQX_USDT; fixed fee, long only in practice)
  pionex_2x  : 0.10% per side (the lab mandate's 2x cost stress on the perp fee)
  none       : zero cost
Funding on Pionex perps is NOT modelled (positions are intraday but can cross a settlement).

Input: CSV of 5-minute bars with columns timestamp,open,high,low,close
(timestamp in --tz, default America/New_York). QQQ, QQQX or NQ all work.

Usage:
  python orb_pionex_backtest.py bars.csv [--stop plain|atr] [--equity 25000] [--max-lev 4]
"""
import argparse
import numpy as np
import pandas as pd

COSTS = {
    "none":      lambda px, qty, side: 0.0,
    "video":     lambda px, qty, side: 0.01 * qty,
    "pionex":    lambda px, qty, side: 0.0005 * px * qty,
    "pionex_mk": lambda px, qty, side: (0.0002 if side == "entry" else 0.0005) * px * qty,
    "pionex_spot": lambda px, qty, side: 0.0010 * px * qty,
    "pionex_2x": lambda px, qty, side: 0.0010 * px * qty,
}


def load(path, tz):
    df = pd.read_csv(path)
    df.columns = [c.lower() for c in df.columns]
    ts = pd.to_datetime(df["timestamp"])
    ts = ts.dt.tz_localize(tz) if ts.dt.tz is None else ts.dt.tz_convert(tz)
    df["timestamp"] = ts.dt.tz_convert("America/New_York")
    df = df.set_index("timestamp").sort_index()
    df = df.between_time("09:30", "15:55")  # bar-start times of the regular session
    df = df[df.index.dayofweek < 5]  # tokenized stocks trade 24/7; keep US weekdays only
    return df[["open", "high", "low", "close"]].astype(float)


def daily_range(df):
    d = df.groupby(df.index.date).agg(high=("high", "max"), low=("low", "min"))
    # 14-day average range, known before today's open (shifted by one day)
    return (d["high"] - d["low"]).rolling(14).mean().shift(1)


def trades_for(df, stop_mode):
    adr = daily_range(df)
    out = []
    for day, bars in df.groupby(df.index.date):
        if len(bars) < 10 or bars.index[0].strftime("%H:%M") != "09:30":
            continue
        o = bars.iloc[0]
        if o.close == o.open:
            continue
        direction = 1 if o.close > o.open else -1
        rest = bars.iloc[1:]
        entry = rest.iloc[0].open
        if stop_mode == "atr":
            if pd.isna(adr.get(day)):
                continue
            risk = 0.10 * adr[day]
        else:
            risk = (entry - o.low) if direction == 1 else (o.high - entry)
        if risk <= 0:
            continue
        stop = entry - direction * risk
        target = entry + direction * 10 * risk
        exit_px, reason = rest.iloc[-1].close, "eod"
        for _, b in rest.iterrows():
            hit_stop = b.low <= stop if direction == 1 else b.high >= stop
            hit_tgt = b.high >= target if direction == 1 else b.low <= target
            if hit_stop:
                # gap through the stop fills at the bar open
                exit_px = min(stop, b.open) if direction == 1 else max(stop, b.open)
                reason = "stop"
                break
            if hit_tgt:
                exit_px, reason = target, "target"
                break
        out.append(dict(date=day, dir=direction, entry=entry, exit=exit_px,
                        risk=risk, reason=reason,
                        r_gross=direction * (exit_px - entry) / risk,
                        risk_pct=risk / entry))
    return pd.DataFrame(out)


def run_equity(trades, cost, equity0, max_lev, risk_frac=0.01):
    eq, curve = equity0, []
    fees_total = 0.0
    for t in trades.itertuples():
        qty = min(eq * risk_frac / t.risk, eq * max_lev / t.entry)
        pnl = t.dir * (t.exit - t.entry) * qty
        fees = COSTS[cost](t.entry, qty, "entry") + COSTS[cost](t.exit, qty, "exit")
        eq += pnl - fees
        fees_total += fees
        curve.append(eq)
    curve = pd.Series(curve, index=pd.to_datetime(trades["date"]))
    return curve, fees_total


def stats(curve, equity0, fees_total):
    if curve.empty:
        return {}
    days = (curve.index[-1] - curve.index[0]).days or 1
    rets = curve.pct_change().fillna(curve.iloc[0] / equity0 - 1)
    dd = (curve / curve.cummax() - 1).min()
    cagr = (curve.iloc[-1] / equity0) ** (365.25 / days) - 1
    sharpe = rets.mean() / rets.std() * np.sqrt(252) if rets.std() > 0 else np.nan
    return {"final_equity": round(curve.iloc[-1], 0), "net_pnl": round(curve.iloc[-1] - equity0, 0),
            "cagr_%": round(100 * cagr, 1), "max_dd_%": round(100 * dd, 1),
            "sharpe": round(sharpe, 2), "fees_paid": round(fees_total, 0)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--tz", default="America/New_York")
    ap.add_argument("--stop", choices=["plain", "atr"], default="plain")
    ap.add_argument("--equity", type=float, default=25000)
    ap.add_argument("--max-lev", type=float, default=4)
    ap.add_argument("--out", default="orb_trades.csv")
    a = ap.parse_args()

    df = load(a.csv, a.tz)
    tr = trades_for(df, a.stop)
    if tr.empty:
        raise SystemExit("No trades: check timestamps/timezone (first bar must start 09:30 NY).")

    print(f"Period {tr.date.iloc[0]} -> {tr.date.iloc[-1]} | trades {len(tr)} | stop={a.stop}")
    print(f"Win rate {100 * (tr.r_gross > 0).mean():.1f}% | targets hit {(tr.reason == 'target').sum()}"
          f" | gross expectancy {tr.r_gross.mean():.3f}R per trade")
    print(f"Median stop distance {100 * tr.risk_pct.median():.3f}% of price -> a 0.10% Pionex round trip "
          f"costs ~{0.10 / (100 * tr.risk_pct.median()):.2f}R per trade\n")

    rows = {}
    for c in ["none", "video", "pionex_mk", "pionex", "pionex_spot"]:
        curve, fees = run_equity(tr, c, a.equity, a.max_lev)
        rows[c] = stats(curve, a.equity, fees)
    print(pd.DataFrame(rows).T.to_string())

    tr.to_csv(a.out, index=False)


if __name__ == "__main__":
    main()

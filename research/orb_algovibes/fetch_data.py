"""Download 5-minute bars for the ORB backtest (public endpoints, no keys).

  * Pionex QQQX_USDT (tokenized QQQ, spot) and QQQX_USDT_PERP if listed: paged back until Pionex
    stops serving (about 35 days of 5M bars).
  * Yahoo Finance QQQ 5m: the last 60 days (Yahoo's limit for 5-minute bars).

Writes data/<name>.csv with columns timestamp (UTC ISO), open, high, low, close.
Network failures for one source are reported and skipped, not fatal.
"""
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).parent / "data"
UA = {"User-Agent": "Mozilla/5.0 (orb-backtest research)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def iso(ms):
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S+00:00")


def pionex(symbol, max_pages=60):
    rows, end = {}, None
    for _ in range(max_pages):
        url = f"https://api.pionex.com/api/v1/market/klines?symbol={symbol}&interval=5M&limit=500"
        if end:
            url += f"&endTime={end}"
        j = get(url)
        if not j.get("result", True) or not j.get("data", {}).get("klines"):
            break
        kl = j["data"]["klines"]
        for k in kl:
            rows[k["time"]] = (k["open"], k["high"], k["low"], k["close"])
        oldest = min(k["time"] for k in kl)
        if end is not None and oldest >= end:
            break
        end = oldest - 1
        time.sleep(0.3)  # stay far below the public 10 weight/s limit
    now_ms = time.time() * 1000
    keys = sorted(t for t in rows if t + 300_000 <= now_ms)  # drop the bar in progress
    return [(iso(t), *rows[t]) for t in keys]


def yahoo(ticker="QQQ"):
    j = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?interval=5m&range=60d")
    r = j["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    out = []
    for i, t in enumerate(r["timestamp"]):
        vals = (q["open"][i], q["high"][i], q["low"][i], q["close"][i])
        if None not in vals:
            out.append((iso(t * 1000), *vals))
    return out


def save(name, rows):
    OUT.mkdir(exist_ok=True)
    with open(OUT / f"{name}.csv", "w") as f:
        f.write("timestamp,open,high,low,close\n")
        for r in rows:
            f.write(",".join(map(str, r)) + "\n")
    print(f"{name}: {len(rows)} bars" + (f" ({rows[0][0]} -> {rows[-1][0]})" if rows else ""))


def main():
    jobs = [("pionex_QQQX_USDT", lambda: pionex("QQQX_USDT")),
            ("pionex_QQQX_USDT_PERP", lambda: pionex("QQQX_USDT_PERP")),
            ("yahoo_QQQ", yahoo)]
    ok = 0
    for name, fn in jobs:
        try:
            rows = fn()
            if rows:
                save(name, rows)
                ok += 1
            else:
                print(f"{name}: no data returned")
        except Exception as e:  # report and continue with the other sources
            print(f"{name}: FAILED ({type(e).__name__}: {e})")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

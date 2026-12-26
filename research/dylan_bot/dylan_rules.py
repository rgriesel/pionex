"""Dylan rules v0: an independent, rule-based version of the method described in the rule spec.

Pure functions of closed 1H candles. No network, no clock, no input from any video.
Bars are tuples (time_s, open, high, low, close, volume), oldest first, UTC.

UNPROVEN. The rule spec left some details open. The choices made here, fixed before the first run:
  * levels at the same price (within 0.02%) count once: a weekend low that is also the week's low is one level
  * a zone visit stays valid for 24 hours; it ends early if a 1H candle closes more than 1% beyond the zone
  * oscillator pivots need 3 closed bars on each side; the earlier pivot is at most 60 bars back
  * the runner's target is the nearest opposing zone or range level beyond 1.5R, else 3R
"""
from __future__ import annotations

from bisect import bisect_right

VERSION = "dylan-v0"
H, D = 3600, 86400
ZONE_WIDTH = 0.0075
MIN_SCORE = 2
SAME = 0.0002
VISIT_H = 24
BREAK = 0.01
DIV_RECENT = 10
PIV = 3
PIV_BACK = 60
STOP_PAD = 0.003
MAX_STOP = 0.03
PARTIAL_R = 1.5
FALLBACK_R = 3.0
TIME_STOP_H = 72
SWING = 5


# ---------- candles ----------
def resample(bars, seconds, offset=0):
    out = []
    for t, o, h, l, c, v in bars:
        k = (t - offset) // seconds * seconds + offset
        if out and out[-1][0] == k:
            b = out[-1]
            b[2], b[3], b[4], b[5] = max(b[2], h), min(b[3], l), c, b[5] + v
        else:
            out.append([k, o, h, l, c, v])
    return [tuple(b) for b in out]


WEEK_OFFSET = 4 * D  # 1970-01-05 was a Monday


# ---------- oscillators ----------
def _ema(x, n):
    out, p, a = [], None, 2 / (n + 1)
    for v in x:
        p = v if p is None else v * a + p * (1 - a)
        out.append(p)
    return out


def rsi(close, n=14):
    out, ag, al = [None] * len(close), 0.0, 0.0
    for i in range(1, len(close)):
        ch = close[i] - close[i - 1]
        g, l = max(ch, 0.0), max(-ch, 0.0)
        if i <= n:
            ag += g / n
            al += l / n
        else:
            ag, al = (ag * (n - 1) + g) / n, (al * (n - 1) + l) / n
        if i >= n:
            out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def wavetrend(bars, n1=10, n2=21):
    ap = [(b[2] + b[3] + b[4]) / 3 for b in bars]
    esa = _ema(ap, n1)
    d = _ema([abs(a - e) for a, e in zip(ap, esa)], n1)
    ci = [(a - e) / (0.015 * x) if x > 0 else 0.0 for a, e, x in zip(ap, esa, d)]
    return _ema(ci, n2)


def stoch_rsi(close, n=14, k=3):
    r = rsi(close, n)
    raw = [None] * len(r)
    for i in range(2 * n, len(r)):
        w = r[i - n + 1:i + 1]
        lo, hi = min(w), max(w)
        raw[i] = 50.0 if hi == lo else 100 * (r[i] - lo) / (hi - lo)
    return [None if i < 2 * n + k else sum(raw[i - k + 1:i + 1]) / k for i in range(len(r))]


def divergences(bars, osc):
    """(bull, bear): bar indices at which a divergence became known (pivot + PIV closed bars)."""
    bull, bear = [], []
    lows, highs = [], []
    lo, hi = [b[3] for b in bars], [b[2] for b in bars]
    for i in range(PIV, len(bars) - PIV):
        if osc[i] is None:
            continue
        if lo[i] == min(lo[i - PIV:i + PIV + 1]):
            if lows and i - lows[-1] <= PIV_BACK and lo[i] < lo[lows[-1]] and osc[i] > osc[lows[-1]]:
                bull.append(i + PIV)
            lows.append(i)
        if hi[i] == max(hi[i - PIV:i + PIV + 1]):
            if highs and i - highs[-1] <= PIV_BACK and hi[i] > hi[highs[-1]] and osc[i] < osc[highs[-1]]:
                bear.append(i + PIV)
            highs.append(i)
    return bull, bear


# ---------- levels ----------
def daily_pivots(days):
    """Confirmed daily swings as (index, confirmed_index, kind)."""
    out = []
    for i in range(SWING, len(days) - SWING):
        w = days[i - SWING:i + SWING + 1]
        if days[i][2] == max(b[2] for b in w):
            out.append((i, i + SWING, "high"))
        if days[i][3] == min(b[3] for b in w):
            out.append((i, i + SWING, "low"))
    return out


class LevelBook:
    """Levels known at 00:00 UTC of a day, from closed candles only."""

    def __init__(self, bars):
        self.bars = bars
        self.t = [b[0] for b in bars]
        self.days = resample(bars, D)
        self.day_t = [d[0] for d in self.days]
        self.weeks = resample(bars, 7 * D, WEEK_OFFSET)
        self.week_t = [w[0] for w in self.weeks]
        self.piv = daily_pivots(self.days)
        self.pv, self.vol = [0.0], [0.0]
        for b in bars:
            self.pv.append(self.pv[-1] + (b[2] + b[3] + b[4]) / 3 * b[5])
            self.vol.append(self.vol[-1] + b[5])

    def _avwap(self, start_t, end_t):
        a, z = bisect_right(self.t, start_t - 1), bisect_right(self.t, end_t - 1)
        v = self.vol[z] - self.vol[a]
        return (self.pv[z] - self.pv[a]) / v if v > 0 else None

    def _extreme_hour(self, day, kind):
        a, z = bisect_right(self.t, day[0] - 1), bisect_right(self.t, day[0] + D - 1)
        rows = self.bars[a:z]
        return (max(rows, key=lambda b: b[2]) if kind == "high" else min(rows, key=lambda b: b[3]))[0]

    def at(self, day_start):
        n = bisect_right(self.day_t, day_start - 1)      # days fully closed before day_start
        if n < 200:
            return None
        days = self.days[:n]
        L = []
        w = bisect_right(self.week_t, day_start - 7 * D)  # weeks fully closed
        weeks = self.weeks[:w]
        L += [("prior week high", weeks[-1][2]), ("prior week low", weeks[-1][3])]
        wk = [d for d in days[-9:] if (d[0] // D + 3) % 7 in (5, 6)]
        full = [(a, b) for a, b in zip(wk, wk[1:]) if b[0] - a[0] == D and (a[0] // D + 3) % 7 == 5]
        if full:
            a, b = full[-1]
            L += [("weekend high", max(a[2], b[2])), ("weekend low", min(a[3], b[3]))]
        for i in range(max(0, w - 52), w):
            _, o, h, l, c, _ = weeks[i]
            body = max(abs(c - o), 1e-9)
            later = [x for x in days[-400:] if x[0] >= weeks[i][0] + 7 * D]
            if min(o, c) - l > 2 * body and all(x[3] > l for x in later):
                L.append(("weekly wick low", l))
            if h - max(o, c) > 2 * body and all(x[2] < h for x in later):
                L.append(("weekly wick high", h))
        known = [p for p in self.piv if p[1] < n]
        ph = next((p for p in reversed(known) if p[2] == "high"), None)
        pl = next((p for p in reversed(known) if p[2] == "low"), None)
        if ph and pl:
            hi, lo = days[ph[0]][2], days[pl[0]][3]
            if hi > lo:
                up = pl[0] < ph[0]
                for f in (0.382, 0.618, 0.786):
                    L.append((f"fib {f}", hi - f * (hi - lo) if up else lo + f * (hi - lo)))
            for p, kind in ((ph, "high"), (pl, "low")):
                v = self._avwap(self._extreme_hour(days[p[0]], kind), day_start)
                if v:
                    L.append((f"anchored VWAP from swing {kind}", v))
        closes = [d[4] for d in days]
        L += [("50-day average", sum(closes[-50:]) / 50), ("200-day average", sum(closes[-200:]) / 200)]
        hi4, lo4 = max(d[2] for d in days[-28:]), min(d[3] for d in days[-28:])
        return dict(levels=L, zones=zones(L), hi4=hi4, lo4=lo4, adx=adx(days[-120:]))


def zones(levels):
    uniq = []
    for name, p in sorted(levels, key=lambda x: x[1]):
        if uniq and p / uniq[-1][1] - 1 <= SAME:
            uniq[-1] = (uniq[-1][0] + " = " + name, uniq[-1][1])
        else:
            uniq.append((name, p))
    out = []
    while True:
        best = None
        for i in range(len(uniq)):
            j = i
            while j + 1 < len(uniq) and uniq[j + 1][1] / uniq[i][1] - 1 <= ZONE_WIDTH:
                j += 1
            if j - i + 1 >= MIN_SCORE and (best is None or j - i > best[1] - best[0]):
                best = (i, j)
        if best is None:
            return sorted(out, key=lambda z: z["lo"])
        i, j = best
        out.append(dict(lo=uniq[i][1], hi=uniq[j][1], score=j - i + 1, why=[u[0] for u in uniq[i:j + 1]]))
        uniq = uniq[:i] + uniq[j + 1:]


def adx(days, n=14):
    if len(days) < 3 * n:
        return None
    tr = pdm = ndm = 0.0
    dxs, val = [], None
    for k, (a, b) in enumerate(zip(days, days[1:])):
        up, dn = b[2] - a[2], a[3] - b[3]
        x = (max(b[2] - b[3], abs(b[2] - a[4]), abs(b[3] - a[4])), up if up > dn and up > 0 else 0.0, dn if dn > up and dn > 0 else 0.0)
        if k < n:
            tr, pdm, ndm = tr + x[0], pdm + x[1], ndm + x[2]
        else:
            tr, pdm, ndm = tr - tr / n + x[0], pdm - pdm / n + x[1], ndm - ndm / n + x[2]
        if k >= n - 1 and tr > 0 and pdm + ndm > 0:
            dx = 100 * abs(pdm - ndm) / (pdm + ndm)
            if val is None:
                dxs.append(dx)
                if len(dxs) == n:
                    val = sum(dxs) / n
            else:
                val = (val * (n - 1) + dx) / n
    return val


# ---------- signals ----------
def signals(bars, osc="rsi", book=None, start_t=0):
    """Entry signals. Each is decided at the close of bar i and filled at the open of bar i+1."""
    book = book or LevelBook(bars)
    close = [b[4] for b in bars]
    if osc == "none":
        bull = bear = None
    else:
        series = {"rsi": lambda: rsi(close), "wavetrend": lambda: wavetrend(bars), "stochrsi": lambda: stoch_rsi(close)}[osc]()
        bull, bear = divergences(bars, series)
    out, visits, ctx, day = [], [], None, None
    for i in range(1, len(bars)):
        t, o, h, l, c, _ = bars[i]
        if t < start_t:
            continue
        if t // D != day:
            day = t // D
            ctx = book.at(day * D)
        if ctx is None:
            continue
        prev = close[i - 1]
        for z in ctx["zones"]:
            for side, hit in ((1, prev > z["hi"] and l <= z["hi"]), (-1, prev < z["lo"] and h >= z["lo"])):
                if hit and not any(v["side"] == side and v["z"]["lo"] <= z["hi"] and v["z"]["hi"] >= z["lo"] for v in visits):
                    visits.append(dict(side=side, z=z, i0=i, ext=l if side > 0 else h, ctx=ctx))
        keep = []
        for v in visits:
            s, z = v["side"], v["z"]
            v["ext"] = min(v["ext"], l) if s > 0 else max(v["ext"], h)
            broken = c < z["lo"] * (1 - BREAK) if s > 0 else c > z["hi"] * (1 + BREAK)
            if i - v["i0"] > VISIT_H or broken:
                continue
            back = c > z["lo"] if s > 0 else c < z["hi"]
            if bull is None:
                ok = True
            else:
                d = bull if s > 0 else bear
                k = bisect_right(d, i)
                ok = k > 0 and i - d[k - 1] < DIV_RECENT
            if not (back and ok):
                keep.append(v)
                continue
            swept = v["ext"] < z["lo"] if s > 0 else v["ext"] > z["hi"]
            ref = v["ext"] if swept else (z["lo"] if s > 0 else z["hi"])
            stop = ref * (1 - s * STOP_PAD)
            risk = s * (c - stop) / c
            if not 0 < risk <= MAX_STOP:
                keep.append(v)
                continue
            first = c + s * PARTIAL_R * abs(c - stop)
            x = v["ctx"]
            cand = [q["lo"] if s > 0 else q["hi"] for q in x["zones"]] + [x["hi4"] if s > 0 else x["lo4"]]
            cand = [p for p in cand if s * (p - first) > 0]
            final = min(cand, key=lambda p: abs(p - c)) if cand else c + s * FALLBACK_R * abs(c - stop)
            ranging = x["lo4"] <= c <= x["hi4"] or (x["adx"] is not None and x["adx"] < 25)
            out.append(dict(i=i, t=t + H, side=s, ref=c, stop=stop, first=first, final=final, swept=swept, score=z["score"],
                            zone=(z["lo"], z["hi"]), why=z["why"], ranging=ranging, adx=x["adx"]))
        visits = keep
    return out

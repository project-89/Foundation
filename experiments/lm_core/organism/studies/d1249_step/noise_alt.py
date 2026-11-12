"""noise_alt.py: does another statistic have less path noise than the two-point shift? Judged development runs only."""
import math
import numpy as np
from step_prereg import load, shift, valid, acc_c, GRID, dev32, dev64

def shift_lt(law, marks):
    pts = [(P, float(law[P]["eval"]["target"])) for P in marks if P in law and valid(law[P]) and law[P]["eval"]["target"] < 0.97]
    if not pts:
        return float("nan")
    P, y = np.array([p for p, _ in pts], float), np.array([a for _, a in pts])
    chi = ((acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    return float(GRID[int(np.argmin(chi))])

def pooled(groups):
    return math.sqrt(sum(np.var(g, ddof=1) * (len(g) - 1) for g in groups) / sum(len(g) - 1 for g in groups))

for label, f32, f64 in [
    ("two-point (48, 96)", lambda l: shift(l, (48, 96))[0], lambda l: shift(l, (48, 96))[0]),
    ("all below 0.97: 32 back (24,48,96,160), 64 back (48,96,120)", lambda l: shift_lt(l, (24, 48, 96, 160)), lambda l: shift_lt(l, (48, 96, 120))),
    ("one point, 96 only", lambda l: shift(l, (96,))[0], lambda l: shift(l, (96,))[0]),
    ("one point, 48 only", lambda l: shift(l, (48,))[0], lambda l: shift(l, (48,))[0]),
]:
    g32 = [[f32(load(f, n)) for f, n in dev32[s]] for s in (105, 106)]
    g64 = [[f64(load(f, n)) for f, n in dev64[s]] for s in (105, 106)]
    s32, s64 = pooled(g32), pooled(g64)
    step = [np.mean(b) - np.mean(a) for a, b in zip(g32, g64)]
    print(f"{label}: within-seed sd 32 back {s32:.3f}, 64 back {s64:.3f}; paired sd {math.hypot(s32, s64):.3f}; "
          f"se of 8 seeds {math.hypot(s32, s64) / math.sqrt(8):.3f}; dev steps {step[0]:+.3f} {step[1]:+.3f}")
for P in (48, 96):
    a32 = [[load(f, n)[P]["eval"]["target"] for f, n in dev32[s]] for s in (105, 106)]
    a64 = [[load(f, n)[P]["eval"]["target"] for f, n in dev64[s]] for s in (105, 106)]
    s32, s64 = pooled(a32), pooled(a64)
    d = [np.mean(b) - np.mean(a) for a, b in zip(a32, a64)]
    print(f"accuracy at {P}: within-seed sd 32 back {s32:.3f}, 64 back {s64:.3f}; paired sd {math.hypot(s32, s64):.3f}; "
          f"se of 8 seeds {math.hypot(s32, s64) / math.sqrt(8):.3f}; dev differences 64 minus 32: {d[0]:+.3f} {d[1]:+.3f}")

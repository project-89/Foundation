"""step_prereg.py: numbers for the preregistration of the fresh-seed depth step (32 back to 64 back).

Reads ONLY runs that are already judged: the as-built ladder at 32 back on seeds 105 and 106 (L32, HZ32), the 64-back
cells C64d (seeds 105, 106) and C64f (seeds 1301-1308). It reads nothing of 11.244's batch.
Passive, single-threaded. Usage: python3 -B step_prereg.py > step_prereg.out
"""
import json
import math
import os
import numpy as np

R = "/Users/parzival/workspace/foundation-runs"
A_FIT, K_FIT = 1.000, 3.252          # the soft ladder's shared shape (DESIGN 23306), as in judge_128.py
GRID = np.arange(3.0, 10.0, 0.0005)
T7 = 1.895                           # Student t, 7 dof, 95% one-sided (90% two-sided)
STEPS = {"OLD (11.215, b 0.439)": 0.439, "F1 power (b 0.236)": 0.236,
         "F2 log (b 0.205)": math.log2(1 + 0.205 * 2) - math.log2(1 + 0.205 * 1),
         "F3 linear (b 0.116)": math.log2(1 + 0.116 * 3) - math.log2(1 + 0.116 * 1),
         "F4 saturating (b 0.681)": 0.681 * (0.75 - 0.5), "F0 no cost": 0.0}
B_SE = (0.291 - 0.178) / (2 * 1.645)  # F1's exponent, fit-only 90% interval [0.178, 0.291] (law_data_first.md:265)


def acc_c(c, P):
    return 0.25 + (A_FIT - 0.25) / (1.0 + 2.0 ** (-K_FIT * (np.log2(P) - c)))


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def load(folder, name):
    d = json.load(open(os.path.join(R, folder, name + ".json.law.json")))
    return {int(c["P"]): c for c in d["checkpoints"]}


def shift(law, marks):
    """One run's shift c, unweighted least squares on the given checkpoints (those that are valid)."""
    pts = [(P, float(law[P]["eval"]["target"])) for P in marks if P in law and valid(law[P])]
    if not pts:
        return float("nan"), 0
    P, y = np.array([p for p, _ in pts], float), np.array([a for _, a in pts])
    chi = ((acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    return float(GRID[int(np.argmin(chi))]), len(pts)


M = (48, 96)
dev32 = {s: [("d1215/runs_ks", f"L32_{s}_t{t}") for t in (0, 1, 2)] + [("d1215/runs_ks", f"HZ32_{s}_t3"),
                                                                     ("d1233/runs", f"HZ32_{s}_t4")] for s in (105, 106)}
dev64 = {s: [("d1215/runs64_ks", f"C64d_{s}_t{t}") for t in (0, 1, 2)] for s in (105, 106)}
print("A. development seeds, two-point shifts on checkpoints 48 and 96 (as built)")
within = []
dstep = {}
for s in (105, 106):
    c32 = [shift(load(f, n), M) for f, n in dev32[s]]
    c64 = [shift(load(f, n), M) for f, n in dev64[s]]
    a, b = [c for c, _ in c32], [c for c, _ in c64]
    print(f"   seed {s}: 32 back {[round(x, 3) for x in a]} (points {[n for _, n in c32]}) mean {np.mean(a):.3f} sd {np.std(a, ddof=1):.3f}")
    print(f"             64 back {[round(x, 3) for x in b]} (points {[n for _, n in c64]}) mean {np.mean(b):.3f} sd {np.std(b, ddof=1):.3f}")
    dstep[s] = np.mean(b) - np.mean(a)
    print(f"             step 32 -> 64: {dstep[s]:+.3f}")
    within.append((np.var(a, ddof=1), len(a) - 1, np.var(b, ddof=1), len(b) - 1))
v32 = sum(v * n for v, n, _, _ in within) / sum(n for _, n, _, _ in within)
v64 = sum(v * n for _, _, v, n in within) / sum(n for _, _, _, n in within)
sd_pair = math.sqrt(v32 + v64)
print(f"   pooled within-seed sd of one run's shift: 32 back {math.sqrt(v32):.3f} (8 dof), 64 back {math.sqrt(v64):.3f} (4 dof)")
print(f"   so one seed's paired step (one run a depth) has path sd about {sd_pair:.3f}; mean of 8 seeds: se {sd_pair / math.sqrt(8):.3f}")
print(f"   development step, mean of the two seeds: {np.mean(list(dstep.values())):+.3f}")

print("B. fresh seeds at 64 back (C64f, judged in 11.231): two-point shifts and accuracies")
c64f = {}
for s in range(1301, 1309):
    law = load("d1215/runs64_ks", f"C64f_{s}")
    c, n = shift(law, M)
    c64f[s] = c
    print(f"   seed {s}: c {c:.3f} (points {n}); accuracy at 48 {law[48]['eval']['target']:.3f}, at 96 {law[96]['eval']['target']:.3f}")
cm = np.mean(list(c64f.values()))
print(f"   mean {cm:.3f}, sd {np.std(list(c64f.values()), ddof=1):.3f}")

print("C. each form's step from 32 to 64 back, and what it predicts for the fresh as-built cell at 32 back")
print("   (per seed: c(32) = that seed's C64f shift minus the step; the cell mean of the curve at 48 and 96)")
for name, st in STEPS.items():
    a48 = np.mean([acc_c(c - st, 48.0) for c in c64f.values()])
    a96 = np.mean([acc_c(c - st, 96.0) for c in c64f.values()])
    print(f"   {name:26s} step {st:+.3f}: mean c(32) {cm - st:.3f}; accuracy at 48 {a48:.3f}, at 96 {a96:.3f}")
o48 = np.mean([load("d1215/runs64_ks", f"C64f_{s}")[48]["eval"]["target"] for s in c64f])
o96 = np.mean([load("d1215/runs64_ks", f"C64f_{s}")[96]["eval"]["target"] for s in c64f])
print(f"   C64f itself (64 back): accuracy at 48 {o48:.3f}, at 96 {o96:.3f}")

print("D. what the test can tell apart: Monte Carlo; per-seed step = truth + noise; k noise paths a seed and depth")
rng = np.random.default_rng(1249)
for n, k, extra in ((8, 1, 0.0), (8, 1, 0.15), (8, 3, 0.0), (8, 4, 0.0), (8, 3, 0.15), (16, 1, 0.0)):
    sd = math.sqrt(sd_pair ** 2 / k + extra ** 2)   # extra = a true seed-by-depth spread on top of the path noise
    t = {8: 1.895, 16: 1.753}[n]
    print(f"   {n} seeds, {k} path(s), seed-by-depth spread {extra}: per-seed sd {sd:.3f}, se {sd / math.sqrt(n):.3f}, 90% half-width {t * sd / math.sqrt(n):.3f}")
    for truth in (0.0, 0.047, 0.236, 0.439):
        d = truth + sd * rng.standard_normal((200000, n))
        m, se = d.mean(axis=1), d.std(axis=1, ddof=1) / math.sqrt(n)
        f1 = np.abs(m - 0.236) <= t * np.sqrt(se ** 2 + B_SE ** 2)
        print(f"      true step {truth:+.3f}: S-F1 holds {f1.mean():.2f}; S-BOUND holds {np.mean(m + t * se <= 0.439):.2f}; "
              f"S-COST holds {np.mean(m - t * se > 0):.2f}")

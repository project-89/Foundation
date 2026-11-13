"""leg_prereg.py: the numbers of the fresh-seed 128-back leg's preregistration (DESIGN 11.255). Passive: it reads
judged, stored runs only (C64f, C64d, and the rung's C128d). No fresh-seed 128-back run exists when it is run.
Run from this folder:  python3 -B leg_prereg.py > leg_prereg.out"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1249_step"))
import judge_step as J

C64 = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
C128 = "/Users/parzival/workspace/foundation-runs/d1247/runs"
STEPS = {"F0 no cost": 0.0, "F4 saturating": 0.085, "BAND hand-off": 0.218, "F1 power": 0.236,
         "dev measured (11.254)": 0.374, "OLD first law": 0.439}
M3, M2 = (48, 96, 120), (48, 96)


def law(folder, name):
    return {int(c["P"]): c for c in json.load(open(os.path.join(folder, name + ".json.law.json")))["checkpoints"]}


print("1. C64f's shifts by seed (as built, path 0, judged in 11.231)")
f2, f3, a120 = {}, {}, {}
for s in J.SEEDS:
    lw = J.load(C64, f"C64f_{s}", s, 64, 120, M3, False)
    f2[s], f3[s], a120[s] = J.shift(lw, M2)[0], J.shift(lw, M3)[0], J.acc(lw[120])
    print(f"   {s}: two-point {f2[s]:.3f} (frozen table {J.C64F[s]:.3f}); three-point {f3[s]:.3f}; accuracy at 48/96/120 "
          f"{J.acc(lw[48]):.3f} {J.acc(lw[96]):.3f} {a120[s]:.3f}; valid {[bool(J.valid(lw[P])) for P in M3]}")
print(f"   means: two-point {np.mean(list(f2.values())):.3f}, three-point {np.mean(list(f3.values())):.3f}, accuracy at 120 {np.mean(list(a120.values())):.3f}")

print("2. The development seeds' steps from 64 to 128 back, by run pair (same seed and noise path)")
res = {}
for marks, tag in ((M3, "three-point"), (M2, "two-point")):
    steps, r64, r128 = {}, {}, {}
    for s in (105, 106):
        for t in (0, 1, 2):
            r64[s, t] = J.shift(law(C64, f"C64d_{s}_t{t}"), marks)[0]
            r128[s, t] = J.shift(law(C128, f"C128d_{s}_t{t}"), marks)[0]
            steps[s, t] = r128[s, t] - r64[s, t]
    within = lambda d: math.sqrt(np.mean([np.var([d[s, t] for t in (0, 1, 2)], ddof=1) for s in (105, 106)]))
    resid = [steps[s, t] - np.mean([steps[s, u] for u in (0, 1, 2)]) for s in (105, 106) for t in (0, 1, 2)]
    res[tag] = (steps, resid, within(steps), within(r64), within(r128))
    print(f"   {tag}: steps " + ", ".join(f"{steps[k]:+.3f}" for k in sorted(steps)) + f"; mean {np.mean(list(steps.values())):+.3f}")
    print(f"      by seed: 105 {np.mean([steps[105, t] for t in (0,1,2)]):+.3f}, 106 {np.mean([steps[106, t] for t in (0,1,2)]):+.3f}")
    print(f"      within-seed sd (4 dof): paired step {within(steps):.3f}; run shift at 64 back {within(r64):.3f}, at 128 back {within(r128):.3f}; "
          f"as if independent {math.hypot(within(r64), within(r128)):.3f}")
steps3, resid3, sd3 = res["three-point"][0], np.array(res["three-point"][1]), res["three-point"][2]

print("3. Each seed's predicted accuracy at 120 (its three-point C64f shift plus the step, on the shared curve)")
for name, st in STEPS.items():
    p = [J.acc_c(f3[s] + st, 120.0) for s in J.SEEDS]
    print(f"   {name:22s} step {st:+.3f}: " + " ".join(f"{x:.3f}" for x in p) + f" | mean at 48/96/120: "
          f"{np.mean([J.acc_c(f3[s] + st, 48.0) for s in J.SEEDS]):.3f} {np.mean([J.acc_c(f3[s] + st, 96.0) for s in J.SEEDS]):.3f} {np.mean(p):.3f}")

print("4. The interval for the cell mean at 120 under F1 (bootstrap of the development seeds' paired-step residuals,")
print("   scaled by sqrt(3/2); F1's exponent drawn from N(0.236, 0.034); 200,000 draws, seed 11255)")
rng = np.random.default_rng(11255)
N = 200_000
c0 = np.array([f3[s] for s in J.SEEDS])
noise = rng.choice(resid3, size=(N, 8)) * math.sqrt(1.5)


def cell(st, P=120.0, beta_err=True):
    b = st + (rng.normal(0.0, J.F1_SE, size=(N, 1)) if beta_err else 0.0)
    return J.acc_c(c0[None, :] + b + noise, P).mean(axis=1)


m = cell(0.236)
lo, hi = np.percentile(m, [5, 95])
print(f"   F1: point {np.mean([J.acc_c(c + 0.236, 120.0) for c in c0]):.3f}; bootstrap mean {m.mean():.3f}, sd {m.std():.3f}; 90% interval [{lo:.3f}, {hi:.3f}]")
m96 = cell(0.236, 96.0)
print(f"   F1 at 96: point {np.mean([J.acc_c(c + 0.236, 96.0) for c in c0]):.3f}; 90% interval [{np.percentile(m96, 5):.3f}, {np.percentile(m96, 95):.3f}]")
gauss = J.acc_c(c0[None, :] + 0.236 + rng.normal(0, J.F1_SE, size=(N, 1)) + rng.normal(0, sd3, size=(N, 8)), 120.0).mean(axis=1)
print(f"   the same with normal noise of sd {sd3:.3f}: 90% interval [{np.percentile(gauss, 5):.3f}, {np.percentile(gauss, 95):.3f}]")
for f, lab in ((0.66, "the low end of the paired sd's 90% range"), (2.37, "the high end")):
    g = J.acc_c(c0[None, :] + 0.236 + rng.normal(0, J.F1_SE, size=(N, 1)) + rng.normal(0, sd3 * f, size=(N, 8)), 120.0).mean(axis=1)
    print(f"      with sd x {f} ({lab}): [{np.percentile(g, 5):.3f}, {np.percentile(g, 95):.3f}]")

print("5. How often the level line (cell mean at 120 inside F1's interval) would hold if another step were true")
for name, st in STEPS.items():
    x = cell(st, beta_err=False)
    print(f"   {name:22s}: mean {x.mean():.3f}; inside [{lo:.3f}, {hi:.3f}] {np.mean((x >= lo) & (x <= hi)):.2f}")

print("6. The step lines (11.249's, on this octave), under the same noise: Delta = mean of the eight steps, se = sd/sqrt(8),")
print("   t 1.895; S-F1: |Delta - 0.236| <= t sqrt(se^2 + 0.034^2); S-COST: L > 0; S-BOUND: U <= 0.439")
for name, st in STEPS.items():
    d = st + noise
    D, se = d.mean(axis=1), d.std(axis=1, ddof=1) / math.sqrt(8)
    print(f"   {name:22s}: se median {np.median(se):.3f}; S-F1 holds {np.mean(np.abs(D - 0.236) <= 1.895 * np.sqrt(se ** 2 + J.F1_SE ** 2)):.2f}; "
          f"S-COST {np.mean(D - 1.895 * se > 0):.2f}; S-BOUND {np.mean(D + 1.895 * se <= 0.439):.2f}")

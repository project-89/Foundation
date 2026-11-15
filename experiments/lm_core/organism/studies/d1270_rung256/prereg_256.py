"""11.270 (DESIGN 11.270, the 256-back rung): THE FIXED INPUTS, from stored, judged runs only. Passive: no organism code
is imported and nothing is run. Prints (1) each seed's lever anchor at 64 back (B64l_s of 11.244): its shift on the
shared curve, fitted to its accuracies at 96 and 120; (2) the accuracies each form of the law gives at 256 back for the
two arms; (3) the spread of the measured share over runs in stored cells.
usage: prereg_256.py [RUNS_ROOT] > prereg_256.out"""
import glob
import json
import os
import sys

import numpy as np

R = sys.argv[1] if len(sys.argv) > 1 else "/Users/parzival/workspace/foundation-runs"
K_CURVE, SEEDS, MARKS = 3.252, (1301, 1302, 1303, 1304), (96, 120)
REG = 128
# steps in log2 of the budget, from 64 back to 256 back (two octaves)
F1 = 2 * 0.236                                  # the power law: 0.236 an octave (standard error 0.034)
HO_64_128 = 0.218                               # the hand-off model's step from 64 to 128 back (11.255's table)
HO6 = (HO_64_128 + np.log2(1.6), HO_64_128 + np.log2(1.7))     # six bands: the reading's cost x1.6 to x1.7 (11.266)
HO7 = HO_64_128 + np.log2(1.07)                 # seven bands: x1.07 (11.266)
FORMS = (("no cost past 64 back", 0.0), ("F1, the power law (either arm: it has no band term)", F1),
         ("the hand-off, six bands, low", HO6[0]), ("the hand-off, six bands, high", HO6[1]),
         ("the hand-off, seven bands", HO7))


def curve(P, c):
    return 0.25 + 0.75 / (1.0 + 2.0 ** (-K_CURVE * (np.log2(P) - c)))


def fit(points):
    """The shift c that minimizes the unweighted squared error on [(P, accuracy)] (golden section on [2, 12])."""
    f = lambda c: sum((curve(P, c) - a) ** 2 for P, a in points)  # noqa: E731
    lo, hi, g = 2.0, 12.0, (np.sqrt(5.0) - 1.0) / 2.0
    for _ in range(200):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return 0.5 * (lo + hi)


def marks(law_path):
    law = json.load(open(law_path))
    out = {}
    for ck in law["checkpoints"]:
        P = ck.get("P", ck.get("per_combo"))
        e = ck["eval"]
        out[int(P)] = float(e["target"] if isinstance(e, dict) else e)
    return out


print("1. the lever anchors at 64 back (d1244/runs64/B64l_s; accuracies at 96 and 120; curve k 3.252, top 1)")
c64 = {}
for s in SEEDS:
    m = marks(f"{R}/d1244/runs64/B64l_{s}.json.law.json")
    c64[s] = fit([(P, m[P]) for P in MARKS])
    print(f"   {s}: at 96 {m[96]:.4f}, at 120 {m[120]:.4f}; shift c {c64[s]:.3f}")
print(f"   mean shift {np.mean(list(c64.values())):.3f}")
print("\n2. cell means at 256 back, each seed's anchor plus the step (log2 of the budget)")
print("   form | step | at 96 | at 120")
for name, step in FORMS:
    a = {P: float(np.mean([curve(P, c64[s] + step) for s in SEEDS])) for P in MARKS}
    print(f"   {name} | {step:+.3f} | {a[96]:.3f} | {a[120]:.3f}")
d6 = [np.mean([curve(120, c64[s] + HO7) - curve(120, c64[s] + h) for s in SEEDS]) for h in HO6]
print(f"   the hand-off's arm difference at 120 (seven less six): {min(d6):+.3f} to {max(d6):+.3f}")
d6 = [np.mean([curve(96, c64[s] + HO7) - curve(96, c64[s] + h) for s in SEEDS]) for h in HO6]
print(f"   the hand-off's arm difference at 96 (seven less six): {min(d6):+.3f} to {max(d6):+.3f}")


def split(X, ctx):
    mu, tot = X.mean(axis=0), float(np.mean(np.sum(X ** 2, axis=1)))
    btw = np.zeros(X.shape[1])
    for c in np.unique(ctx):
        btw += np.mean(ctx == c) * (X[ctx == c].mean(axis=0) - mu) ** 2
    return btw, tot


print("\n3. the share s2 and the sum of the band weights, run by run, at 96 per combination (stored cells)")
for cell, pat in (("C64f (64 back, as built)", "d1215/runs64_ks/C64f_13??.json"), ("B64l (64 back, lever)", "d1244/runs64/B64l_13??.json"),
                  ("C128d (128 back, as built)", "d1247/runs/C128d_*_t?.json"), ("C128L (128 back, lever)", "d1247/runs/C128L_*_t0.json")):
    s2, sw = [], []
    for f in sorted(glob.glob(os.path.join(R, pat))):
        z = np.load(f + ".trace.npz", allow_pickle=True)
        if "ck96_reading" not in z.files:
            continue
        X, ctx = z["ck96_reading"].astype(float), z["ck96_rows"][:, 0]
        btw, tot = split(X, ctx)
        nb = X.shape[1] // REG
        pw = np.array([np.mean(np.sum(X[:, b * REG:(b + 1) * REG] ** 2, axis=1)) / tot for b in range(nb)])
        sb = np.array([btw[b * REG:(b + 1) * REG].sum() / tot for b in range(nb)])
        s2.append(sb.sum())
        sw.append((sb / pw / (7.0 / 8.0)).sum())
    if s2:
        print(f"   {cell}: {len(s2)} runs; s2 mean {np.mean(s2):.4f}, sd over runs {np.std(s2, ddof=1):.4f}, "
              f"range {min(s2):.4f} to {max(s2):.4f}; sum of weights mean {np.mean(sw):.3f}, sd {np.std(sw, ddof=1):.3f}")

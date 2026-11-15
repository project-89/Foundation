"""A post hoc look (no preregistered line): does one band always sit in the window, as BandHandoff.lean assumes?

Passive: reads stored traces of judged cells only. No organism code is imported and no dynamics are run. For each
cell and band b (rate 1/(2*3^b), 128 registers a band): the band's share of the reading's power, its
between-context share, and the within-band weight w_b = (between share / power share) / (7/8). The window is
z_b = (D - 1)/(2*3^b) in [5/24, 5/8] (ratio 3; its upper edge is DepthLaw's reach of the slowest band).
usage: handoff_look.py [RUNS_ROOT]"""
import glob
import json
import os
import sys

import numpy as np

R = sys.argv[1] if len(sys.argv) > 1 else "/Users/parzival/workspace/foundation-runs"
REG, BANDS, Z1, Z2 = 128, 6, 5.0 / 24.0, 5.0 / 8.0
CELLS = [("L16", "d1215/runs_ks/L16_*_t?.json", 96), ("L24", "d1215/runs_ks/L24_*_t?.json", 96),
         ("L32", "d1215/runs_ks/L32_*_t?.json", 96), ("C64d", "d1215/runs64_ks/C64d_*_t?.json", 96),
         ("C64d", "d1215/runs64_ks/C64d_*_t?.json", 120), ("C64f", "d1215/runs64_ks/C64f_13??.json", 96),
         ("C128d", "d1247/runs/C128d_*_t?.json", 96), ("C128d", "d1247/runs/C128d_*_t?.json", 120)]


def split(X, ctx):
    mu = X.mean(axis=0)
    tot = float(np.mean(np.sum(X ** 2, axis=1)))
    btw = np.zeros(X.shape[1])
    for c in np.unique(ctx):
        btw += np.mean(ctx == c) * (X[ctx == c].mean(axis=0) - mu) ** 2
    return btw, tot


print("cell   P    D   runs | z_b for b = 0..5 (* = in the window)")
print("                     | power share by band | between-context share by band | weight w_b by band | "
      "in-window w (min over runs) | sum of w | s2")
summary = []
for cell, pat, P in CELLS:
    files = sorted(f for f in glob.glob(os.path.join(R, pat)) if not f.endswith(".cert.json")
                   and not f.endswith(".law.json"))
    pw_all, sb_all, depth = [], [], None
    for f in files:
        tr = f + ".trace.npz"
        if not os.path.exists(tr):
            continue
        z = np.load(tr, allow_pickle=True)
        if f"ck{P}_reading" not in z.files:
            continue
        depth = int(json.load(open(f))["depth"])
        X = z[f"ck{P}_reading"].astype(float)
        ctx = z[f"ck{P}_rows"][:, 0]
        btw, tot = split(X, ctx)
        pw_all.append([np.mean(np.sum(X[:, b * REG:(b + 1) * REG] ** 2, axis=1)) / tot for b in range(BANDS)])
        sb_all.append([btw[b * REG:(b + 1) * REG].sum() / tot for b in range(BANDS)])
    if not pw_all:
        print(cell, P, "no runs with this checkpoint")
        continue
    pw, sb = np.array(pw_all), np.array(sb_all)
    w = sb / pw / (7.0 / 8.0)
    zb = np.array([(depth - 1) / (2.0 * 3 ** b) for b in range(BANDS)])
    inwin = [b for b in range(BANDS) if Z1 <= zb[b] <= Z2]
    mpw, msb, mw = pw.mean(axis=0), sb.mean(axis=0), w.mean(axis=0)
    print(f"{cell:<6} {P:<4} {depth:<3} {len(pw_all):<4} | " + " ".join(
        f"{zb[b]:.3f}{'*' if b in inwin else ''}" for b in range(BANDS)))
    wi = mw[inwin[0]] if inwin else float("nan")
    wi_min = w[:, inwin[0]].min() if inwin else float("nan")
    print("                     | " + " ".join(f"{x:.3f}" for x in mpw) + " | " + " ".join(f"{x:.4f}" for x in msb)
          + " | " + " ".join(f"{x:.3f}" for x in mw) + f" | {wi:.3f} ({wi_min:.3f}) | {mw.sum():.3f} | {msb.sum():.4f}")
    summary.append((cell, P, depth, inwin, mpw, msb, mw, wi, wi_min))

print("\nagainst the expectations")
for cell, P, depth, inwin, mpw, msb, mw, wi, wi_min in summary:
    b = inwin[0] if inwin else None
    top = int(np.argmax(msb))
    near = (b is not None) and msb[b] >= 0.85 * msb[top]
    print(f"{cell:<6} P{P:<4} D{depth:<4} in-window band {b}  w {wi:.3f} (H1 >= 0.17: {'yes' if wi >= 0.17 else 'NO'})  "
          f"largest band {top} (H2: {'yes' if near else 'NO'}; ratio {msb[b] / msb[top]:.2f})  "
          f"power shares {mpw.min():.3f} to {mpw.max():.3f} (H3: {'yes' if mpw.min() >= 0.12 and mpw.max() <= 0.20 else 'NO'})  "
          f"sum w {mw.sum():.3f}")

# Added after the first output was read (exploratory, no expectation written): every (cell, band) weight against
# its z, sorted by z. If the weight depends on z only, the points of different depths fall on one curve.
print("\nadded after the first read: the weights of all cells and bands, sorted by z (96 per combination)")
pts = []
for cell, P, depth, inwin, mpw, msb, mw, wi, wi_min in summary:
    if P != 96:
        continue
    for b in range(BANDS):
        pts.append(((depth - 1) / (2.0 * 3 ** b), mw[b], cell, b))
print("z       w      cell   band")
for z, wv, cell, b in sorted(pts):
    if z <= 4.0:
        print(f"{z:.3f}  {wv:.3f}  {cell:<6} {b}  {'in the window' if Z1 <= z <= Z2 else ''}")
inside = [wv for z, wv, _, _ in pts if Z1 <= z <= Z2]
print(f"inside the window [{Z1:.3f}, {Z2:.3f}]: {len(inside)} points, w from {min(inside):.3f} to {max(inside):.3f}")
past = [wv for z, wv, _, _ in pts if z > 1.0]
print(f"past z = 1: {len(past)} points, w at most {max(past):.3f}")

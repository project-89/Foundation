"""Post hoc looks at the passive count (DESIGN 11.224), written after its six expectations were judged.

Usage: python3 copies_posthoc.py COUNT_JSON
Nothing here was preregistered; every number it prints is labelled post hoc in DESIGN.
"""
import json
import sys

import numpy as np

T = json.load(open(sys.argv[1]))
L = [c for c in T if c["P"] == 256]
DEPTHS = (16, 24, 32)


def cell(key, D, s=None, rows=L):
    return np.array([c["summary"][key] for c in rows if c["depth"] == D and (s is None or c["s"] == s)])


print("by seed at 256 (mean of 3 paths): depth: live, dark, family, working copies")
for s in (105, 106):
    print(" seed", s, "; ".join(
        f"{D}: {cell('live', D, s).mean():.2f}, {cell('dark', D, s).mean():.2f}, "
        f"{cell('family', D, s).mean():.2f}, {cell('extra_live', D, s).mean():.2f}" for D in DEPTHS))
for D in DEPTHS:
    dk, lv = cell("dark", D), cell("live", D)
    use = np.mean([c["in_use"] for c in L if c["depth"] == D])
    print(f" {D} back: dark mean {dk.mean():.2f} sd {dk.std(ddof=1):.2f} range {dk.min()}-{dk.max()}; "
          f"live mean {lv.mean():.2f} sd {lv.std(ddof=1):.2f}; in use {use:.1f}")

rng = np.random.default_rng(1224)
dark = np.array([c["summary"]["dark"] for c in L])
dep = np.array([c["depth"] for c in L])
obs = dark[dep == 32].mean() - dark[dep == 16].mean()
n = 0
for _ in range(20000):
    p = rng.permutation(dep)
    n += dark[p == 32].mean() - dark[p == 16].mean() >= obs
print(f"rise in dark 16->32 {obs:+.2f}; depth-label shuffles over the 18 runs at or above it {n / 20000:.3f}")

for k in ("dark", "live"):
    for D in DEPTHS:
        H = [h for c in L if c["depth"] == D for h in c["homes"] if h["kind"] == k]
        f = np.array([h["first"] for h in H])
        la = np.array([h["last"] for h in H])
        rw = np.array([h["rewarded"] for h in H])
        w = np.array([h["wins"] for h in H])
        sv = np.array([h["serves"] for h in H])
        print(f" {k} {D} back: n {len(H)}; first win median {np.median(f):.3f} (90th {np.percentile(f, 90):.3f}); "
              f"last win median {np.median(la):.3f}, after 0.5: {np.mean(la > 0.5):.2f}; "
              f"rewarded wins median {np.median(rw):.0f}; wins median {np.median(w):.0f}; "
              f"serve at evaluation {np.mean(sv > 0):.2f}")

for D in DEPTHS:
    fam = {P: round(float(cell("family", D, rows=[c for c in T if c["P"] == P]).mean()), 2)
           for P in (24, 48, 96, 160, 256)}
    print(f" {D} back: family by checkpoint {fam}")

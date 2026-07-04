#!/usr/bin/env python3
"""Annealed-extinction cert — the K-sector numbers of UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02 §3.i.

VERIFIES (standalone numpy/scipy, no engine dependency):
  (1) PLM-conditioned CLR drift  K' = eta*[R0(K) - 2K/r]  (locked bonds, c ~ 1) has the corpus
      bulk-well fixed points: K* = 2.1725 at r = 6  and  K* = 2.7242 at r = 6.92 — reproducing
      the spine's "2.17 at r=6 / 2.73 SOC" (COHERENCE_FIRST_FOUNDATION.md:152) and agreeing with
      certs/clr_repulsion (same r* = 6.92 well).
  (2) The repulsion slope at the imported K_BKT = 2/pi is +0.142782 (> 0, repelling) — same
      number as certs/clr_repulsion asserts; re-derived here independently.
  (3) THE EXTINCTION THRESHOLD (the new §3.i result): the fully ANNEALED Gibbs drive
      K' = eta*[R0(K)^2 - 2K/r]  (c averaged to <cos> = R0(K)) has NO positive fixed point for
      r < r_min = min_K 2K/R0(K)^2 = 8.2023, attained at K = 1.894. In particular at the
      emergent r* = 6.92 the annealed flow is strictly negative for all K > 0: the annealed
      ensemble CANNOT sustain coupling — coupling exists only in the PLM/metastable sector.
      This is the "the legality constraint is existence-critical" argument, machine-checked.

HONEST LABELS: R0 = I1/I0 is the von Mises closure (kernel-certified defs); r values are the
emergent resource levels from the corpus (r*=6.92 per clr_repulsion); the ANNEALED column is a
statement about the R0^2 drive of spine:107-108, not about the living (PLM-locked) regime —
the two-regime split IS the point. eta > 0 is irrelevant to fixed-point structure (scales time).
"""
import numpy as np
from scipy.special import i0, i1
from scipy.optimize import brentq, minimize_scalar
import sys

R0 = lambda K: i1(K) / i0(K)
ok = True
rows = []

def check(name, got, want, tol):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    rows.append((name, got, want, "OK" if good else "FAIL"))
    return good

# (1) PLM-conditioned wells: roots of R0(K) - 2K/r
living = lambda K, r: R0(K) - 2.0 * K / r
check("living well K*(r=6)     [root of R0(K)-2K/6, bracket 1..10]", brentq(living, 1.0, 10.0, args=(6.0,)), 2.1725, 1e-3)
check("living well K*(r=6.92)  [root of R0(K)-2K/6.92]", brentq(living, 1.0, 10.0, args=(6.92,)), 2.7242, 1e-3)

# (2) repulsion slope at K_BKT (d/dK of living drift, r=6.92) — matches clr_repulsion
K_BKT = 2.0 / np.pi
h = 1e-6
slope = (living(K_BKT + h, 6.92) - living(K_BKT - h, 6.92)) / (2 * h)
check("repulsion slope at K_BKT (r=6.92)", slope, 0.142782, 5e-4)

# (3) annealed extinction: r_min = min_K 2K/R0(K)^2
g = lambda K: 2.0 * K / R0(K) ** 2
res = minimize_scalar(g, bounds=(0.05, 20.0), method="bounded")
check("extinction threshold r_min = min_K 2K/R0(K)^2", res.fun, 8.2023, 1e-3)
check("argmin K of the threshold", res.x, 1.894, 2e-3)

# at r* = 6.92 the annealed drift is strictly negative for ALL K > 0 (grid + the minimizer point)
annealed = lambda K, r: R0(K) ** 2 - 2.0 * K / r
grid = np.concatenate([np.linspace(1e-4, 1.0, 400), np.linspace(1.0, 60.0, 2000)])
worst = float(np.max(annealed(grid, 6.92)))
good = worst < 0
ok &= good
rows.append(("annealed drift max over K-grid at r*=6.92 (must be < 0)", worst, float("nan"), "OK" if good else "FAIL"))
# and a living-vs-annealed contrast at the same r*: living has a well, annealed does not
good2 = living(2.7242, 6.92) < 1e-3 and annealed(2.7242, 6.92) < 0
ok &= good2
rows.append(("contrast at K=2.7242, r*=6.92: living ~ 0 (well) AND annealed < 0", annealed(2.7242, 6.92), float("nan"), "OK" if good2 else "FAIL"))

print("=" * 88)
print("ANNEALED-EXTINCTION CERT (UNIFIED_FUNCTIONAL_CONSTRAINED §3.i / assertion A5)")
print("=" * 88)
for n, got, want, v in rows:
    w = "" if np.isnan(want) else f"  want {want:.6g}"
    print(f"  [{v:4s}] {n}: {got:.6g}{w}")
print()
if ok:
    print("PASS: PLM-conditioned wells (2.1725 / 2.7242) + repulsion slope (+0.1428) reproduce;")
    print("annealed R0^2 drive has NO positive fixed point below r_min = 8.2023 (min at K=1.894);")
    print("at the emergent r* = 6.92 the annealed flow kills K -> 0. The coherence-legality")
    print("constraint (PLM sector) is EXISTENCE-CRITICAL for the learning substrate's coupling.")
    sys.exit(0)
else:
    print("CERT FAILED — see FAIL rows above.")
    sys.exit(1)

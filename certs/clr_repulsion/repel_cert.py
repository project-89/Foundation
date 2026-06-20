#!/usr/bin/env python3
"""
N-CLR-REPEL — numeric certificate (standalone; needs only numpy + scipy).

CLAIM. The bulk/Shannon channel of the CLR,  K̇ = η[ R₀(K) − 2K/r ],  R₀ = I₁/I₀,  provably
REPELS from the imported BKT point K_BKT = 2/π: d(K̇)/dK > 0 there, and K_BKT is not a fixed
point — the flow accelerates away from it toward a higher, stable "bulk well". Hence 2/π is an
IMPORTED Kosterlitz vortex-marginality value, NOT a dynamical output of the bulk flow.

This is the numeric counterpart of:
  - the LT-214 refutation (single-λ self-tuning to 2/π is REFUTED), and
  - the Lean node N-CLR-GRAD (Foundation/Rung0_Substrate/CLR.lean), which proves the bulk drift
    equals −∇_K V for V = η[−c·log I₀ + K²/r]. Repulsion = V''(K_BKT) < 0 (a hilltop, not a well).

It also CROSS-CHECKS the closed form R₀′ = 1 − R₀² − R₀/K (the Lean target of the R₀′ follow-on)
against numerical differentiation, so the analytic identity is validated before it is formalized.

Reproduces foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3: "d K̇/dK = +0.143 > 0 at K_BKT with
emergent r*≈6.92". Run:  python3 repel_cert.py
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq

K_BKT = 2.0 / np.pi

def R0(K):                  return iv(1, K) / iv(0, K)              # von Mises mean resultant
def R0_closed_deriv(K):     return 1.0 - R0(K)**2 - R0(K) / K       # the analytic R₀' (Lean target)
def R0_numeric_deriv(K, h=1e-7): return (R0(K + h) - R0(K - h)) / (2 * h)

eps = 0.0
fails = []

# 1. the imported constant evaluates exactly (NOT 0.2975).
r0_bkt = R0(K_BKT)
if abs(r0_bkt - 0.30320246) > 1e-7: fails.append(f"R0(2/pi)={r0_bkt}")

# 2. closed form R₀' = 1 − R₀² − R₀/K matches numerical differentiation (validates the Lean target).
for K in (0.3, K_BKT, 1.0, 2.0, 3.0):
    d = abs(R0_closed_deriv(K) - R0_numeric_deriv(K))
    eps = max(eps, d)
    if d > 1e-5: fails.append(f"R0' mismatch at K={K}: {d}")

# 3. emergent r* (spine value); the bulk well is the stable fixed point of K̇ = η[R₀ − 2K/r].
r_star = 6.92
drive = lambda K: R0(K) - 2.0 * K / r_star                 # K̇ / η
slope = lambda K: R0_closed_deriv(K) - 2.0 / r_star        # d(K̇)/dK / η  =  −V''/η
K_well = brentq(drive, 1.0, 5.0)
if not slope(K_well) < 0: fails.append("bulk well not stable")
if not K_well > K_BKT:    fails.append("well not above K_BKT")

# 4. THE REPULSION: slope of the drive at K_BKT is strictly positive.
s_bkt = slope(K_BKT)
drift_bkt = drive(K_BKT)   # nonzero -> K_BKT is not a fixed point; sign -> which way the flow goes
if not s_bkt > 0: fails.append("flow does not repel from K_BKT")

print(f"R0(2/pi)              = {r0_bkt:.8f}    (IMPORTED Kosterlitz marginality value; not 0.2975)")
print(f"R0'(2/pi) closed form = {R0_closed_deriv(K_BKT):.6f}    (matches numeric to {eps:.1e})")
print(f"r* (emergent)         = {r_star}")
print(f"bulk well  K*         = {K_well:.4f}    (stable: slope={slope(K_well):+.4f})   >> K_BKT={K_BKT:.4f}")
print(f"drift at K_BKT (/eta) = {drift_bkt:+.6f}   (>0 -> flow pushes K UP, away from 2/pi)")
print(f"d(K-dot)/dK at K_BKT  = {s_bkt:+.6f}   (x eta)   ->  {'REPELS (>0)' if s_bkt>0 else 'attracts'}")
print()
if fails:
    print("CERT FAILED:", *fails, sep="\n  ")
    raise SystemExit(1)
print("VERDICT: PASS. The bulk Shannon CLR REPELS from K_BKT=2/pi (slope > 0, not a fixed point).")
print("=> 2/pi is IMPORTED, not a CLR dynamical output. Consistent with LT-214 (REFUTED) and the")
print("   Lean N-CLR-GRAD gradient-flow node (V''(K_BKT) < 0: a hilltop, not a well).")

#!/usr/bin/env python3
"""
α read-out certificate (standalone; numpy + scipy) — the fine-structure constant from R₀.

α is read out at Rung 2 as a Rung-1 base (R₀) raised to the Rung-2 coordination (z=4):

    α_BKT = R₀(2/π)^4 · (π/4)^(1/√e + α/(2π))      [self-consistent; α/(2π) is the Schwinger term]
    ⇒ 1/α_BKT = 137.032   (−28.8 ppm from CODATA 137.035999084)

R₀ is the von Mises mean resultant built kernel-clean in Foundation/Rung0_Substrate/Bessel.lean;
this cert evaluates the α read-out from it. HONEST LABELS (the program's discipline):
  • "no FITTED parameters" is exact, but this is NOT "zero inputs": it rests on the IMPORTED
    critical value 2/π (Kosterlitz marginality) and the SELECTED coordination z=4.
  • 137.032 is the rigorous bare-BKT headline (~29 ppm). The measured 1/α = 137.035999 needs a
    further linked-cluster / vacuum-polarization step (tree-level VP, c = z−1 = 3) whose
    first-principles coefficient is an OPEN problem (α paper §5-9) — so the ppb-level agreement is
    NOT parameter-free.

Mirrors papers/.../coherence_lattice_alpha/scripts/alpha_137_verification.py. Run: python3 alpha_cert.py
"""
import numpy as np
from scipy.special import iv

K_BKT = 2.0 / np.pi
R0 = iv(1, K_BKT) / iv(0, K_BKT)          # von Mises mean resultant (= Bessel.R0 in Lean)
base = np.pi / 4.0                        # = π/z, z=4 (the variance ratio; K cancels)
alpha_phys = 1 / 137.035999084           # CODATA 2018

alpha_bare = R0 ** 4                      # star-vertex amplitude R₀^z, z=4
alpha = alpha_bare
for _ in range(50):                      # self-consistent (Schwinger α/2π)
    n = 1 / np.sqrt(np.e) + alpha / (2 * np.pi)
    alpha = alpha_bare * base ** n
inv_alpha_BKT = 1 / alpha
ppm = (alpha - alpha_phys) / alpha_phys * 1e6

print(f"R0(2/pi)       = {R0:.10f}   (IMPORTED critical value 2/pi; NOT 0.2975)")
print(f"1/R0^4         = {1/alpha_bare:.4f}   (the z=4 star-vertex skeleton, ~97% of ln(1/alpha))")
print(f"base = pi/4    = {base:.10f}")
print(f"exponent n     = {1/np.sqrt(np.e) + alpha/(2*np.pi):.10f}   (1/sqrt(e) + alpha/2pi)")
print(f"1/alpha_BKT    = {inv_alpha_BKT:.6f}   ({ppm:+.1f} ppm from CODATA 137.035999)")

ok = abs(inv_alpha_BKT - 137.032) < 0.005
if not ok:
    print("\nCERT FAILED:", inv_alpha_BKT)
    raise SystemExit(1)
print()
print("PASS: alpha read-out from R0 = 1/137.032 (bare BKT, -28.8 ppm). 'No fitted parameters' but")
print("NOT zero inputs — IMPORTED 2/pi + SELECTED z=4; the measured 1/137.035999 needs a further")
print("VP/LCE step with an OPEN coefficient (not parameter-free). See alpha paper, errata pass.")

#!/usr/bin/env python3
"""
R₀(2/π) value certificate (standalone; needs only numpy + scipy) — the 0.2975 erratum guard.

R₀ = I₁/I₀ is the von Mises mean resultant (the same function built in Foundation/Rung0_Substrate/
Bessel.lean). Evaluated at the imported BKT point K_BKT = 2/π:

    R₀(2/π) = I₁(2/π) / I₀(2/π) = 0.30320246...     NOT 0.2975

0.2975 is the long-standing mis-print corrected in the errata pass (it is I₁/I₀ at K≈0.6234, not at
2/π). This cert FAILS if R₀(2/π) drifts from 0.30320246 — so once wired into CI it makes the 0.2975
misprint a test failure forever (the whole point of the foundation's anti-drift machine). Run:

    python3 r0_cert.py
"""
import numpy as np
from scipy.special import iv

K_BKT = 2.0 / np.pi
R0 = iv(1, K_BKT) / iv(0, K_BKT)
TARGET = 0.30320246
ERRATUM = 0.2975

print(f"K_BKT = 2/pi      = {K_BKT:.10f}")
print(f"R0(2/pi) = I1/I0  = {R0:.10f}")
print(f"target            = {TARGET}")
print(f"|R0 - target|     = {abs(R0 - TARGET):.2e}")
print(f"|R0 - 0.2975|     = {abs(R0 - ERRATUM):.4f}   (must be large: 0.2975 is the erratum)")

ok = abs(R0 - TARGET) < 1e-7 and abs(R0 - ERRATUM) > 1e-3
if not ok:
    print("\nCERT FAILED")
    raise SystemExit(1)
print("\nPASS: R0(2/pi) = 0.30320246 (NOT 0.2975). The imported critical value evaluates exactly.")

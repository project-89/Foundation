#!/usr/bin/env python3
"""
LT-186 ratio + LT-60/LT-61 Bessel-root certificate (standalone; needs only numpy + scipy).

Covers the OPEN_DERIVATIONS.md kind-A rows:
    ratios  K_cross = 8/pi^2,  K_cross/K_BKT = 4/pi,  R0(K_cross) = 3/8      (LT-186)
    roots   r_c = 1.528 (LT-60),  K* = 0.97 (LT-61)   [+ K_t = 2.2807, LT-60 Thm 4.1(d)]

TWO DIFFERENT FUNCTIONS ARE BOTH CALLED "R0" IN THE SOURCES — the cert keeps them apart:

  * LT-186 (lt186_schwinger_formula_from_kcloud.md §7): R0 = I1(K)/I0(K), the abelian /
    von Mises mean resultant (same function as certs/R0_value). alpha_D = (I1/I0)^4.
  * LT-60 (canon paper 45 §2-4) / LT-61: R0(K) = a1(K)/a0(K), the SO(3) frame order
    parameter, with a_l(K) = e^K [ I_l(2K) - I_{l+1}(2K) ]  (LT-58 Thm 3.1).
    LT-61 Thm 2.1 explicitly names I1/I0 the *abelian analog* of this R0.

WHAT EACH CLAIM ACTUALLY IS (read from the primary docs, not from the labels):

  1. K_cross/K_BKT = 4/pi        — EXACT ARITHMETIC given the identifications:
                                    (8/pi^2)/(2/pi) = 4/pi to machine precision.
  2. K_cross = 8/pi^2            — a CONJECTURED IDENTIFICATION of a *measured* crossover
                                    (LT-186 §3.3: measured 0.806, matches 8/pi^2 to ~0.57%).
                                    NOT exact-by-derivation; NOT derived. The cert checks the
                                    0.57% claim itself.
  3. R0_vM(8/pi^2) = 3/8         — APPROXIMATE, and the doc says so: LT-186 §6.2 claims it
                                    "(to 0.07% accuracy)". True value 0.3752747682; relative
                                    error vs 3/8 is 7.33e-4 = 0.073%. The cert asserts BOTH
                                    the true value AND that it is NOT exactly 3/8 (guard
                                    against anyone upgrading the label to exact).
  4. r_c ~ 1.528 (LT-60 Thm 4.1) — saddle-node ratio r_c = 2 / max_K[R0_SO3(K)/K].
                                    True value 1.5277445891 (rounds to 1.528). K_peak is the
                                    brentq root of the tangency condition
                                    K*chi_frame(K) = R0(K), chi = 1 + R0 + R0*R1 - R0^2
                                    (paper 45 Thm 3.3: chi = dR0/dK), i.e. d/dK[R0/K] = 0.
  5. K* = 0.97 (LT-61 Thm 4.1)   — K* = K_peak, the interior-max location of
                                    g_SO3(K) = R0_SO3(K)/K. True value 0.9697524681;
                                    max g = 1.3091193477 (doc: 1.309 / 1.3091).
  6. K_t = 2.2807 (LT-60 4.1(d)) — root of R0_SO3(K) = K, equivalently
                                    I1(2K)-I2(2K) = K*(I0(2K)-I1(2K)); the theorem's analytic
                                    coincidence (this root == the a1=a2 level crossing) holds
                                    to machine precision. True value 2.2807437188.
  7. S1 contrast (LT-61 Thm 3)   — g_S1(b) = I1(b)/(b*I0(b)) -> 1/2 at b->0+, strictly
                                    decreasing (boundary max) => abelian r_c = 2/(1/2) = 4.

DOC ERRORS FOUND (the cert asserts reality; the docs' wrong values are recorded below):

  D1. lt186 §6 header: "K_cross = 2 x K_BKT = 4/pi".  WRONG: 2*K_BKT = 1.2732 != 0.8106.
      The correct relation (stated correctly in §3.3/§6.2/§7 of the same doc) is
      K_cross = K_BKT * (4/pi) = 8/pi^2. The *ratio* is 4/pi; K_cross itself is not.
  D2. lt186 §5.2 running-coupling table: "K=0.81 (K_cross): alpha = 1/63".  WRONG:
      R0_vM(8/pi^2)^4 = 1/50.42 — and the doc *contradicts itself*, since §6.2 gives
      alpha(K_cross) = (3/8)^4 = 81/4096 ~ 1/50.6. (Neighbors check out: K_BKT row
      1/118 = 118.32 OK; K=0.87 row 1/40 = 39.68 OK.)
  D3. canon paper 45 §4.1(b),(c): "r_max = 2*max[R0/K] = 2.618; define r_c = 2/r_max
      ~ 1.528".  SYMBOL SLIP: 2/r_max = 2/2.618 = 0.764, not 1.528. The consistent
      formula (used by verification script 66 and by LT-61 §4: r_c = 2/1.309) is
      r_c = 2/max[R0/K] = 4/r_max. The NUMBER 1.528 is correct; the formula as
      written is not.

This cert FAILS if any frozen truth value drifts, if an "approximate" claim silently
becomes exact (or stops holding at its stated tolerance), or if the level-crossing
coincidence breaks. Run:

    python3 bessel_ratios_cert.py
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq

# ---------------------------------------------------------------------------
# The two R0 functions (kept explicitly apart — see docstring)
# ---------------------------------------------------------------------------
K_BKT = 2.0 / np.pi
K_CROSS = 8.0 / np.pi**2


def r0_vonmises(K):
    """LT-186's R0: abelian / von Mises mean resultant I1(K)/I0(K)."""
    return iv(1, K) / iv(0, K)


def a_l(l, K):
    """SO(3) character coefficient, LT-58 Thm 3.1: a_l(K) = e^K [I_l(2K) - I_{l+1}(2K)]."""
    return np.exp(K) * (iv(l, 2 * K) - iv(l + 1, 2 * K))


def r0_so3(K):
    """LT-60's R0: SO(3) frame order parameter a1/a0 (canon paper 45 Thm 3.1)."""
    return a_l(1, K) / a_l(0, K)


def chi_frame(K):
    """Frame susceptibility = dR0/dK (canon paper 45 Thm 3.3), R1 = a2/a1."""
    R0 = r0_so3(K)
    R1 = a_l(2, K) / a_l(1, K)
    return 1.0 + R0 + R0 * R1 - R0**2


# ---------------------------------------------------------------------------
# Frozen truth values (what reality computes — the anti-drift constants)
# ---------------------------------------------------------------------------
R0VM_KCROSS_TRUE = 0.3752747682     # I1/I0 at 8/pi^2 — NOT exactly 3/8
K_PEAK_TRUE = 0.9697524681          # argmax of R0_SO3(K)/K   (LT-61's "K* = 0.97")
G_MAX_TRUE = 1.3091193477           # max of R0_SO3(K)/K      (docs: 1.309 / 1.3091)
R_C_TRUE = 1.5277445891             # 2 / G_MAX               (docs: "r_c ~ 1.528")
K_T_TRUE = 2.2807437188             # root of R0_SO3(K) = K   (docs: "K* = 2.2807")
KCROSS_MEASURED = 0.806             # LT-186 §3.3 measured crossover (empirical input)

failures = []
rows = []


def check(claim, source, computed, verdict, ok):
    rows.append((claim, source, computed, verdict if ok else "FAIL: " + verdict))
    if not ok:
        failures.append(claim)


# ---------------------------------------------------------------------------
# 1. K_cross/K_BKT = 4/pi — exact arithmetic given the identifications
# ---------------------------------------------------------------------------
ratio_err = abs(K_CROSS / K_BKT - 4.0 / np.pi)
check("K_cross/K_BKT = 4/pi (given K_cross=8/pi^2)", "LT-186 §3.3/§7",
      f"|Δ| = {ratio_err:.1e}", "EXACT (machine precision)", ratio_err < 1e-15)

# ---------------------------------------------------------------------------
# 2. K_cross = 8/pi^2 — conjectured identification of measured 0.806 (0.57%)
# ---------------------------------------------------------------------------
rel_meas = abs(KCROSS_MEASURED - K_CROSS) / KCROSS_MEASURED   # doc's 0.57% uses this
check("K_cross = 8/pi^2 = 0.8106 (measured 0.806)", "LT-186 §3.3",
      f"rel diff = {rel_meas * 100:.3f}%",
      "EMPIRICAL MATCH at doc's stated ~0.57% — NOT derived",
      0.005 < rel_meas < 0.0065)

# ---------------------------------------------------------------------------
# 3. R0_vM(8/pi^2) = 3/8 — approximate at the doc's stated 0.07%
# ---------------------------------------------------------------------------
r0k = r0_vonmises(K_CROSS)
rel_38 = abs(r0k - 0.375) / 0.375
ok3 = (abs(r0k - R0VM_KCROSS_TRUE) < 1e-9        # frozen truth
       and 6e-4 < rel_38 < 8e-4                  # matches 3/8 at ~0.073%, as doc claims
       and abs(r0k - 0.375) > 1e-4)              # ... and is NOT exactly 3/8
check("R0_vM(8/pi^2) = 3/8 'to 0.07%'", "LT-186 §6.2",
      f"{r0k:.10f} (vs 3/8: {rel_38 * 100:.3f}%)",
      "APPROX as claimed (0.073%); true value 0.3752747682, NOT exact", ok3)

# ---------------------------------------------------------------------------
# 4+5. SO(3) interior max: K_peak (= LT-61's K*), g_max, r_c = 2/g_max
#      Defining equation (tangency / d/dK[R0/K] = 0):  K * chi_frame(K) = R0(K)
# ---------------------------------------------------------------------------
tangency = lambda K: K * chi_frame(K) - r0_so3(K)
K_peak = brentq(tangency, 0.5, 1.5, xtol=1e-14)
g_max = r0_so3(K_peak) / K_peak
r_c = 2.0 / g_max
is_max = (r0_so3(K_peak) / K_peak > r0_so3(K_peak - 0.05) / (K_peak - 0.05)
          and r0_so3(K_peak) / K_peak > r0_so3(K_peak + 0.05) / (K_peak + 0.05))

check("K* = K_peak = 0.97 (interior max of R0_SO3/K)", "LT-61 Thm 4.1",
      f"{K_peak:.10f}",
      "CONFIRMED root of K*chi=R0; true 0.9697524681, rounds to 0.97",
      abs(K_peak - K_PEAK_TRUE) < 1e-9 and abs(K_peak - 0.97) < 5e-3 and is_max)

check("max g_SO3 = 1.309", "LT-61 Thm 4.1 / paper 45 §4.1(b)",
      f"{g_max:.10f}",
      "CONFIRMED; true 1.3091193477",
      abs(g_max - G_MAX_TRUE) < 1e-9 and abs(g_max - 1.309) < 5e-4)

check("r_c = 1.528 = 2/max[R0_SO3/K]", "LT-60 Thm 4.1(b) / LT-61 §4",
      f"{r_c:.10f}",
      "CONFIRMED; true 1.5277445891, rounds to 1.528",
      abs(r_c - R_C_TRUE) < 1e-9 and abs(r_c - 1.528) < 5e-4)

# ---------------------------------------------------------------------------
# 6. K_t = 2.2807: root of R0_SO3(K) = K  ==  root of a1(K) = a2(K)  (Thm 4.1(d))
#    Reproduced from source:  I1(2K) - I2(2K) = K * (I0(2K) - I1(2K))
# ---------------------------------------------------------------------------
K_t = brentq(lambda K: iv(1, 2 * K) - iv(2, 2 * K) - K * (iv(0, 2 * K) - iv(1, 2 * K)),
             2.0, 2.5, xtol=1e-14)
K_t_lvl = brentq(lambda K: a_l(1, K) - a_l(2, K), 2.0, 2.5, xtol=1e-14)
check("K_t = 2.2807 (root of R0_SO3(K)=K)", "LT-60 Thm 4.1(d)",
      f"{K_t:.10f}",
      "CONFIRMED; true 2.2807437188",
      abs(K_t - K_T_TRUE) < 1e-9 and abs(K_t - 2.2807) < 5e-5)
check("level-crossing coincidence: root(R0=K) == root(a1=a2)", "LT-60 Thm 4.1(d)",
      f"|Δ| = {abs(K_t - K_t_lvl):.1e}",
      "EXACT coincidence (analytic, verified to machine precision)",
      abs(K_t - K_t_lvl) < 1e-10)

# ---------------------------------------------------------------------------
# 7. S1 (abelian) contrast: g_S1 -> 1/2 at 0+, strictly decreasing, r_c^S1 = 4
# ---------------------------------------------------------------------------
g_s1 = lambda b: iv(1, b) / (b * iv(0, b))
b_grid = np.linspace(1e-6, 50.0, 20000)
g_vals = g_s1(b_grid)
check("g_S1(0+) = 1/2, strictly decreasing => r_c^S1 = 4", "LT-61 Thm 3.1-3.3",
      f"g(1e-8) = {g_s1(1e-8):.10f}; decreasing = {bool(np.all(np.diff(g_vals) < 0))}",
      "CONFIRMED boundary max 1/2 => abelian r_c = 2/(1/2) = 4",
      abs(g_s1(1e-8) - 0.5) < 1e-8 and np.all(np.diff(g_vals) < 0))

# ---------------------------------------------------------------------------
# D1-D3. Doc errors — the cert asserts REALITY (and records the docs' wrong values)
# ---------------------------------------------------------------------------
check("D1: 'K_cross = 2 x K_BKT = 4/pi' is WRONG", "LT-186 §6 header",
      f"2*K_BKT = {2 * K_BKT:.4f} != K_cross = {K_CROSS:.4f}",
      "DOC ERROR: correct relation is K_cross = (4/pi)*K_BKT = 8/pi^2",
      abs(2 * K_BKT - K_CROSS) > 0.4)

alpha_kcross_inv = 1.0 / r0_vonmises(K_CROSS)**4
check("D2: 'alpha(K_cross) = 1/63' is WRONG", "LT-186 §5.2 table",
      f"1/R0_vM(8/pi^2)^4 = 1/{alpha_kcross_inv:.2f}",
      "DOC ERROR: truth 1/50.42; doc's own §6.2 gives (3/8)^4 ~ 1/50.6; 1/63 fits neither",
      abs(alpha_kcross_inv - 50.42) < 0.01 and abs(alpha_kcross_inv - 63.0) > 10.0)

check("D3: 'r_c = 2/r_max' (r_max = 2*max g) is a symbol slip", "paper 45 §4.1(b),(c)",
      f"2/r_max = {2.0 / (2.0 * g_max):.4f} != 1.528; 2/max_g = {2.0 / g_max:.4f}",
      "DOC ERROR (symbolic): consistent formula is r_c = 2/max_g = 4/r_max; number 1.528 is right",
      abs(2.0 / (2.0 * g_max) - r_c) > 0.7 and abs(2.0 / g_max - r_c) < 1e-12)

# sanity rows for the two neighbors of the D2 error (they check out)
check("alpha(K_BKT) = 1/118 (neighbor row of D2)", "LT-186 §5.2",
      f"1/{1.0 / r0_vonmises(K_BKT)**4:.2f}", "CONFIRMED (118.32)",
      abs(1.0 / r0_vonmises(K_BKT)**4 - 118.32) < 0.01)
check("alpha(0.87) = 1/40 (neighbor row of D2)", "LT-186 §5.2",
      f"1/{1.0 / r0_vonmises(0.87)**4:.2f}", "CONFIRMED (39.68)",
      abs(1.0 / r0_vonmises(0.87)**4 - 39.68) < 0.01)

# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------
w = (52, 28, 42)
print(f"{'claim':<{w[0]}} | {'source':<{w[1]}} | {'computed':<{w[2]}} | verdict")
print("-" * (w[0] + w[1] + w[2] + 40))
for claim, source, computed, verdict in rows:
    print(f"{claim:<{w[0]}} | {source:<{w[1]}} | {computed:<{w[2]}} | {verdict}")

if failures:
    print(f"\nCERT FAILED ({len(failures)}): " + "; ".join(failures))
    raise SystemExit(1)
print("\nPASS: all LT-186 ratios + LT-60/61 Bessel roots evaluate as asserted "
      "(3 doc errors recorded above as reality-asserting rows).")

#!/usr/bin/env python3
"""
LT-03 de-calibration — numeric certificate (standalone; needs only numpy + scipy).

SOURCE. foundation/docs/LT03_DECALIBRATION_2026-06-24.md (synthesis of the four-front
investigation wf_67dc944b-a82, citations verified). The companion cert certs/noise_band
refuted LT-03's "no free parameters remain" headline by exposing five calibrations; the
decalibration doc claims each is now DEFINED / DERIVED / REPLACED / WINDOW-DERIVED. This
cert independently RE-COMPUTES the load-bearing numerics of those claims rather than
trusting the agent reports.

WHAT IS VERIFIED (each claim recomputed from scratch here):
  (A) tau* identification collapses the Bessel D_high criterion. With
      tau* := R0(K_BKT) = I1(2/pi)/I0(2/pi), the inverse-Bessel root x* solving
      I1(x)/I0(x) = tau* IS K_BKT = 2/pi (< 1e-10; actual ~2e-15), hence
      D_high = K/x* = pi*K/2 EXACTLY (K=2 -> pi, the doc's "3.18 ~ pi" retro-explained).
      At tau = 0.3 the root is 0.6292 — LT-06's magic "0.64" was this root, rounded;
      at tau* the root is exactly K_BKT.
  (B) Sensitivity of the tau=0.30 -> tau* (+1.067%) move: every LT-03 observable
      (arccos^2, (1-tau)/tau, c(64,tau), c_cross, tau/(1-tau)) shifts by <= 2%
      (-0.53 / -1.51 / -0.98 / +0.99 / +1.53 %), while controls at tau = 0.25/0.35
      move >= 5x more on every observable (actual 13.5-18.9x).
  (C) Criterion-A vacuity: the c(N,tau*) threshold that KEEPS the 2 ln N factor exceeds
      the universal ceiling lambda_1/d_max <= N/(N-1) for EVERY N in 4..4096 (all
      integers checked) — the criterion can never fire on any graph; unfalsifiable as
      stated. Ceiling tightness witnessed: complete graph K8 attains lambda_1/d_max =
      N/(N-1) exactly.
  (D) R_cross derivation vs detector onset, on the planted system (kNN-4 ring N=64,
      periodic, 8 contiguous clusters of s=8; intra edges K_intra = R*K0, inter K0 = 2):
      FORMULA R_cross = (b/s) * lambda_max(C8) / lambda_1(S_intra) with b = 3 boundary
      edges (counted from the construction), lambda_max(C8) = 4 (computed), and
      lambda_1(S_intra) = 0.718606 the Fiedler value of the OPEN 8-node path-power
      |i-j| <= 2 induced subgraph (NOT the C8 cycle the LT-03 doc used) -> 2.0874.
      DETECTOR onset (bisect R where J7(R) = lambda[8]/lambda[7] of the full weighted
      Laplacian, ascending 0-based, reaches the acceptance knob 1.5) -> 2.1468;
      |formula - onset|/onset = 2.77% <= 3.5%. KNOB-DEPENDENCE: thresholds 1.2 / 2.0
      move the "empirical" onset to 1.469 / 3.239 — the old "empirical R_crit = 2.5"
      tracked the detector knob, not physics (and "theory 1.5" was the knob itself).
  (E) NOT ASSERTED — Kramers form D_low = Delta_H/ln(T_obs/tau_0): no clean Delta_H is
      unambiguously derivable from the docs (the decalibration doc gives only "matches
      the measured onset to O(1)", no number). DERIVATION SKETCH ONLY — see
      LT03_DECALIBRATION doc section 3. Encoding a number here would be invention.

HONEST LABELS (mandatory, from the doc itself):
  - (A) is a DEFINITIONAL grounding — free input eliminated by identification with a
    kernel-certified constant at zero empirical cost. No experiment distinguishes 0.300
    from 0.3032 (that is exactly what (B) certifies); claiming EMPIRICAL derivation
    would be numerology. K_BKT = 2/pi itself remains the program's one import.
  - (D) certifies that BOTH old R_crit values (theory "1.5", empirical "2.5") were
    detector artifacts and that the knob-free topological formula lands within 3% of
    the true deterministic onset — not that 2.0874 is an exact law.
  - (E)'s T_obs/tau_0 is an OBSERVATIONAL convention, named, not derived.

Exit 0 iff every encoded assertion holds.  Run: python3 decalibration_cert.py
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import i0, i1

DOC = "foundation/docs/LT03_DECALIBRATION_2026-06-24.md"

fails = []
rows = []  # (claim, computed, expected, verdict)


def check(claim, computed, expected, tol):
    ok = abs(computed - expected) <= tol
    rows.append((claim, computed, expected, "OK" if ok else "FAIL"))
    if not ok:
        fails.append(f"{claim}: computed {computed:.10g} vs expected {expected} (tol {tol})")


def require(claim, cond, detail=""):
    rows.append((claim, 1.0 if cond else 0.0, 1, "OK" if cond else "FAIL"))
    if not cond:
        fails.append(f"{claim}: {detail}")


def check_gt(claim, computed, bound):
    """Assert computed > bound (expected column shows the bound as '> x')."""
    ok = computed > bound
    rows.append((claim, computed, f"> {bound:.6g}", "OK" if ok else "FAIL"))
    if not ok:
        fails.append(f"{claim}: computed {computed:.10g} not > bound {bound:.10g}")


# =============================================================== (A) tau* identification
K_BKT = 2 / np.pi
R0 = lambda x: i1(x) / i0(x)           # exact XY neighbor correlation I1/I0
TAU_STAR = R0(K_BKT)                   # tau_PLM := R0(K_BKT), the doc-1 definition
check("(A) tau* = R0(2/pi)", TAU_STAR, 0.30320246, 5e-8)

BRQ = dict(xtol=1e-14, rtol=8.9e-16)   # rtol floor ~4*eps: full-precision roots


def inv_bessel_root(tau):
    """x solving I1(x)/I0(x) = tau (R0 strictly increasing on (0, inf))."""
    return brentq(lambda x: R0(x) - tau, 1e-9, 10.0, **BRQ)


x_star = inv_bessel_root(TAU_STAR)
check("(A) inverse-Bessel root at tau* = K_BKT", x_star, K_BKT, 1e-10)
K = 2.0
check("(A) D_high(Bessel) = K/x* at K=2 = pi", K / x_star, np.pi, 1e-10)
x_03 = inv_bessel_root(0.30)
check("(A) root at tau=0.3 (LT-06's rounded '0.64')", x_03, 0.6292, 5e-5)
require("(A) D_high = pi*K/2 exactly (K/x* == pi*K/2)",
        abs(K / x_star - np.pi * K / 2) <= 1e-10,
        "identification does not collapse D_high to pi*K/2")

# =============================================================== (B) sensitivity table
LN = np.log  # noqa: E741


def observables(tau):
    """The five LT-03 observables the doc's sensitivity table tracks."""
    ac2 = np.arccos(tau) ** 2
    return {
        "arccos(tau)^2": ac2,
        "(1-tau)/tau": (1 - tau) / tau,
        "c(64,tau)": 4 * LN(64) * (1 - tau) / (tau * ac2),   # noise_band c(N,tau), N=64
        "c_cross": tau * ac2 / (2 * (1 - tau)),
        "tau/(1-tau)": tau / (1 - tau),                       # K_thresh coefficient
    }


TAU0 = 0.30
base = observables(TAU0)
star = observables(TAU_STAR)
shift_pct = {k: 100 * (star[k] - base[k]) / base[k] for k in base}

check("(B) tau shift 0.30 -> tau* [%]", 100 * (TAU_STAR - TAU0) / TAU0, 1.067, 5e-3)
EXPECTED_SHIFTS = {"arccos(tau)^2": -0.53, "(1-tau)/tau": -1.51, "c(64,tau)": -0.98,
                   "c_cross": +0.99, "tau/(1-tau)": +1.53}
for k, exp in EXPECTED_SHIFTS.items():
    check(f"(B) shift of {k} [%]", shift_pct[k], exp, 0.01)
    require(f"(B) |shift {k}| <= 2%", abs(shift_pct[k]) <= 2.0,
            f"shift {shift_pct[k]:+.3f}% exceeds 2%")
min_control_ratio = np.inf
for tau_c in (0.25, 0.35):
    ctrl = observables(tau_c)
    for k in base:
        r = abs(100 * (ctrl[k] - base[k]) / base[k]) / abs(shift_pct[k])
        min_control_ratio = min(min_control_ratio, r)
check_gt("(B) min control ratio tau=0.25/0.35 vs tau* (every obs.)",
         min_control_ratio, 5.0)

# =============================================================== (C) criterion-A vacuity
# Criterion A keeps the 2 ln N Boltzmann factor: threshold c(N,tau) = 4 ln N (1-tau) /
# (tau arccos(tau)^2) on lambda_1/d_max. But lambda_1 <= d_max * N/(N-1) for ANY graph
# (Fiedler: algebraic connectivity <= N/(N-1) * d_min <= N/(N-1) * d_max), so if
# c(N,tau*) > N/(N-1) the criterion can NEVER fire -> unfalsifiable as stated.
AC2_STAR = np.arccos(TAU_STAR) ** 2
c_of_N = lambda N: 4 * LN(N) * (1 - TAU_STAR) / (TAU_STAR * AC2_STAR)
violations = [N for N in range(4, 4097) if not c_of_N(N) > N / (N - 1)]
require("(C) c(N,tau*) > N/(N-1) for ALL N in 4..4096 (every integer)",
        not violations, f"violations at N = {violations[:5]}")
for N in (4, 8, 16, 64, 256, 1024, 4096):
    check_gt(f"(C) c(N,tau*) at N={N} vs ceiling N/(N-1)", c_of_N(N), N / (N - 1))
# ceiling tightness witness: complete graph K8 attains lambda_1/d_max = N/(N-1) exactly
K8 = 8 * np.eye(8) - np.ones((8, 8))
lam1_K8 = np.sort(np.linalg.eigvalsh(K8))[1]
check("(C) ceiling tight: K8 lambda_1/d_max = 8/7", lam1_K8 / 7, 8 / 7, 1e-9)

# ===================================================== (D) R_cross formula vs detector onset
K0 = 2.0     # inter-cluster coupling (doc's K0; result is K0-independent, checked below)
N_D = 64     # kNN-4 ring size
S_CL = 8     # cluster size (8 contiguous clusters)


def planted_lap(R, k0=K0):
    """Weighted Laplacian: kNN-4 ring (dist 1,2, periodic), intra R*k0, inter k0."""
    L = np.zeros((N_D, N_D))
    for i in range(N_D):
        for d in (1, 2):
            j = (i + d) % N_D
            w = R * k0 if (i // S_CL == j // S_CL) else k0
            L[i, j] -= w
            L[j, i] -= w
            L[i, i] += w
            L[j, j] += w
    return L


# --- (D.i) the knob-free formula: R_cross = (b/s) * lambda_max(C8) / lambda_1(S_intra)
# b: boundary edges between one adjacent cluster pair, counted from the construction
b_count = 0
for i in range(N_D):
    for d in (1, 2):
        j = (i + d) % N_D
        if {i // S_CL, j // S_CL} == {0, 1}:
            b_count += 1
check("(D) b = boundary edges per adjacent pair", b_count, 3, 0)
# lambda_max of the unweighted 8-cycle Laplacian (coarse cluster graph)
L_C8 = np.zeros((8, 8))
for i in range(8):
    for j in ((i + 1) % 8, (i - 1) % 8):
        L_C8[i, j] -= 1
        L_C8[i, i] += 1
lam_max_C8 = np.max(np.linalg.eigvalsh(L_C8))
check("(D) lambda_max(C8)", lam_max_C8, 4.0, 1e-9)
# lambda_1 of one cluster's INDUCED subgraph: OPEN 8-node segment, edges |i-j| <= 2
# (path power P8^2 — NOT the C8 cycle that LT-03's own sec 5.4 wrongly used)
L_S = np.zeros((8, 8))
for i in range(8):
    for j in range(8):
        if i != j and abs(i - j) <= 2:
            L_S[i, j] -= 1
            L_S[i, i] += 1
lam1_S = np.sort(np.linalg.eigvalsh(L_S))[1]
check("(D) lambda_1(S_intra) open path-power", lam1_S, 0.718606, 1e-6)
R_cross_formula = (b_count / S_CL) * lam_max_C8 / lam1_S
check("(D) FORMULA R_cross = (b/s)*lmax(C8)/l1(S)", R_cross_formula, 2.0874, 1e-3)


# --- (D.ii) detector onset: J7(R) = lambda[8]/lambda[7] (ascending, 0-based; lambda[0]=0
#     trivial, lambda[1..7] the 7 coarse cluster modes, lambda[8] first intra mode)
def J7(R, k0=K0):
    ev = np.sort(np.linalg.eigvalsh(planted_lap(R, k0)))
    return ev[8] / ev[7]


check("(D) J7(R=1) uniform-ring baseline (degenerate pair)", J7(1.0), 1.0, 1e-9)


def onset(threshold, k0=K0):
    return brentq(lambda R: J7(R, k0) - threshold, 1.0 + 1e-9, 8.0, **BRQ)


onset_15 = onset(1.5)
check("(D) DETECTOR onset at knob 1.5 (bisected)", onset_15, 2.1468, 1e-2)
gap_pct = 100 * abs(R_cross_formula - onset_15) / onset_15
check("(D) |formula-onset|/onset [%], <= 3.5 required", gap_pct, 2.77, 0.05)
require("(D) formula within 3.5% of detector onset", gap_pct <= 3.5,
        f"gap {gap_pct:.2f}%")
# K0-independence of the onset (the ratio J7 is scale-free in k0)
require("(D) onset K0-independent (k0=2 vs k0=0.5)",
        abs(onset(1.5, k0=0.5) - onset_15) <= 1e-9,
        "J7 gap-ratio should be invariant under global coupling rescale")
# --- (D.iii) knob-dependence: the "empirical R_crit" tracks the detector threshold
onset_12 = onset(1.2)
onset_20 = onset(2.0)
check("(D) onset at knob 1.2", onset_12, 1.469, 2e-2)
check("(D) onset at knob 2.0", onset_20, 3.239, 2e-2)
require("(D) onset strictly increasing in knob (tracks detector, not physics)",
        onset_12 < onset_15 < onset_20, "onsets not monotone in threshold")

# ================================================================================ report
print("=" * 100)
print("LT-03 DE-CALIBRATION numeric certificate")
print(f"doc: {DOC}")
print("claims: (A) tau* identification  (B) sensitivity  (C) criterion-A vacuity")
print("        (D) R_cross formula vs detector onset  (E) Kramers form [NOT asserted]")
print("=" * 100)
print(f"{'claim':<58}{'computed':>16}{'expected':>16}  verdict")
print("-" * 100)
for claim, comp, exp, verdict in rows:
    exp_s = exp if isinstance(exp, str) else f"{exp:.10g}"
    print(f"{claim:<58}{comp:>16.8f}{exp_s:>16}  {verdict}")
print("-" * 100)
print(f"(A) root(tau*) - K_BKT = {abs(x_star - K_BKT):.3e} (doc claims 1.9e-15 class); "
      f"K/x* - pi = {abs(K / x_star - np.pi):.3e}")
print(f"(B) shifts at tau* [%]: " +
      ", ".join(f"{k} {shift_pct[k]:+.3f}" for k in EXPECTED_SHIFTS) +
      f"; min control ratio {min_control_ratio:.1f}x (>= 5x required)")
print(f"(C) worst-case margin at N=4: c = {c_of_N(4):.4f} vs ceiling 4/3 = 1.3333 "
      f"({c_of_N(4)/(4/3):.1f}x) — criterion A can NEVER fire; unfalsifiable as stated")
print(f"(D) formula {R_cross_formula:.6f} vs onset(1.5) {onset_15:.6f} "
      f"(gap {gap_pct:.2f}%); knob 1.2/2.0 -> onset {onset_12:.4f}/{onset_20:.4f} "
      f"— both old R_crit values (1.5 'theory', 2.5 'empirical') were detector artifacts")
print("(E) Kramers form: DERIVATION SKETCH ONLY, see LT03_DECALIBRATION doc section 3 — "
      "not cert-asserted (no clean Delta_H is unambiguously derivable from the docs; "
      "T_obs/tau_0 is a named observational convention)")
print()
print("HONEST LABELS: (A) is a DEFINITIONAL grounding (identification with a kernel-")
print("  certified constant at zero empirical cost) — (B) is precisely why no experiment")
print("  can distinguish 0.300 from 0.3032; NOT an empirical derivation. K_BKT = 2/pi")
print("  remains the program's one import. (D)'s lambda_1(S_intra) uses the OPEN path-")
print("  power induced subgraph — LT-03 sec 5.4's C8-cycle convention was wrong.")
print()
if fails:
    print("CERT FAILED:", *fails, sep="\n  ")
    raise SystemExit(1)
print("VERDICT: PASS. All encoded assertions hold: tau* identification exact (root =")
print("K_BKT to ~2e-15, D_high = pi*K/2), sensitivity benign (<= 2%, controls >= 13x),")
print("criterion A vacuous for all N in 4..4096, R_cross formula within 2.8% of the")
print("bisected detector onset with knob-tracking confirmed. (E) not asserted.")

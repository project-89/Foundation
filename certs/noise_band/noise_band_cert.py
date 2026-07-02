#!/usr/bin/env python3
"""
LT-03 noise-band [D_low, D_high] — numeric certificate (standalone; needs only numpy + scipy).

SOURCE. papers/current/lattice_theory/canon/v4_2026-02-14/03_spectral_constants_derivation.md
(theorem_registry.yaml id: LT-03, "Spectral Constants Derivation", registry claim_label PROVED).
HONEST STATUS (foundation/docs/LT_1_20_REVIEW.md row LT-03): **mixed** — analytic skeleton +
EMPIRICAL CALIBRATION. The doc's own headline "No free parameters remain" (lines 5-7, 544-545)
is NOT honest: R_crit detection (theory 1.5 vs empirical 2.5, doc line 624), p_min = 1/N, the
c_cross ln-factor drop, and the A9' operating constants are CALIBRATED, not derived. This cert
recomputes the DERIVED-FORM skeleton, checks every reproducible number in the doc, and pins the
calibrations with an honest label.

WHAT IS VERIFIED (analytic skeleton, recomputed from first inputs tau_PLM=0.3, N, graph spectra):
  D_low  = K * lambda_1 * arccos(tau)^2 / (4 ln N)          [Gibbs/Boltzmann accessibility]
  D_high = K * d_max    * (1-tau)/tau                        [degree / local coupling]
  D_high = K * lambda_1 * (1-tau)/tau                        [spectral / Fiedler mode]
  D_high : I1(K/D)/I0(K/D) = tau  (exact Bessel neighbor correlation; ~ K/(2 tau) small-x)
  c(N,tau) = 4 ln N (1-tau)/(tau arccos(tau)^2);  band-ratio D_high_s/D_low = c (lambda_1-free)
  c_cross = tau * arccos(tau)^2 / (2(1-tau));  K_thresh(S,D) = D tau / (lambda_1(S)(1-tau))
plus every worked numeric in the doc (secs 2-7, 9, 10) to stated tolerances.

FINDINGS (documented numbers that do NOT reproduce — encoded as the TRUE values below):
  F1 doc line 403: "nu_7 = 2(1 - cos(7*2pi/8)) = 3.414" — the printed expression evaluates to
     0.586, not 3.414; 3.414 is 2(1-cos(3*2pi/8)) (the C8 eigenvalue at j=3); the actual LARGEST
     C8 Laplacian eigenvalue is 4.0 (j=4). With the true max, R_crit = 10.24, not 8.74.
  F2 doc lines 278, 453: the "kNN ring k=4, N=64" lambda_1 used throughout is 0.0096 =
     2(1-cos(2pi/64)), the PLAIN CYCLE C64 (degree 2) value. The true degree-4 kNN ring has
     lambda_1 = 0.04806 (5x larger) -> table ratio 0.0120 not 0.0024; K_thresh 13.4 not 67.0.
     (Qualitative conclusions survive: 0.0120 << c and K_init=2 < 13.4 both still hold.)
  F3 doc line 279: grid_8x8_k4 lambda_1/d_max = 0.015 does not reproduce under any standard
     convention (non-periodic 0.0381, periodic 0.1464). grid_8x8_k8 = 0.06 (line 280) is nearest
     to Moore non-periodic 0.0521 (~13% off). sbm_4c_p50 (line 281) is a random graph, no seed
     given — not deterministically reproducible.
  F4 internal tension: sec 4.3 table says sbm_4c_p50 (ratio 0.30) observed NO band, but sec 4.5
     (line 331) claims the c_cross=0.343 criterion "experimentally confirmed" for SBM; 0.30<0.343
     predicts YES. The two sections disagree (empirical — not re-runnable here).

CALIBRATED, NOT DERIVED (printed as such — the honest-label core of this cert):
  R_crit empirical 2.5 (theory/necessary 1.5); p_min = 1/N; the c_cross drop of the 2 ln N
  Boltzmann factor; A9' constants D_anneal=0.05, T_consolidate=800, alpha_inter~0.3; tau_PLM=0.3
  is an input PLM parameter, not derived here.

Exit 0 iff every encoded assertion (on the TRUE mathematics) holds.  Run: python3 noise_band_cert.py
"""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq

DOC = "papers/current/lattice_theory/canon/v4_2026-02-14/03_spectral_constants_derivation.md"

# ----------------------------------------------------------------------------- inputs (GIVEN)
TAU = 0.3          # tau_PLM — input PLM parameter (given, NOT derived in LT-03)
fails = []
rows = []          # (name, computed, doc_claim, doc_line, status)


def check(name, computed, claimed, line, tol, status="OK"):
    ok = abs(computed - claimed) <= tol
    rows.append((name, computed, claimed, line, status if ok else "FAIL"))
    if not ok:
        fails.append(f"{name}: computed {computed:.6g} vs doc {claimed} (L{line}, tol {tol})")


def finding(name, computed, doc_value, line):
    rows.append((name, computed, doc_value, line, "FINDING"))


# ------------------------------------------------------------------ graph spectra (recomputed)
def ring_knn_lap(N, half):
    """kNN ring: node i coupled to i+-1..i+-half (degree 2*half)."""
    L = np.zeros((N, N))
    for i in range(N):
        for s in range(1, half + 1):
            for j in ((i + s) % N, (i - s) % N):
                L[i, j] -= 1.0
                L[i, i] += 1.0
    return L


def grid_lap(n, moore=False, periodic=False):
    L = np.zeros((n * n, n * n))
    offs = ([(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
            if moore else [(-1, 0), (1, 0), (0, -1), (0, 1)])
    for r in range(n):
        for c in range(n):
            for dr, dc in offs:
                rr, cc = r + dr, c + dc
                if periodic:
                    rr, cc = rr % n, cc % n
                elif not (0 <= rr < n and 0 <= cc < n):
                    continue
                L[r * n + c, rr * n + cc] -= 1.0
                L[r * n + c, r * n + c] += 1.0
    return L


lam1_C64 = 2 * (1 - np.cos(2 * np.pi / 64))       # plain cycle C64 (the doc's ring convention)
lam1_C8 = 2 * (1 - np.cos(2 * np.pi / 8))         # cycle C8 (doc's cluster convention)
w_k4 = np.sort(np.linalg.eigvalsh(ring_knn_lap(64, 2)))   # TRUE degree-4 kNN ring, N=64
lam1_ring_k4 = w_k4[1]

# ================================================================ 1. D_low skeleton (sec 2)
ac = np.arccos(TAU)
ac2 = ac ** 2
check("arccos(0.3) [rad]", ac, 1.2661, 127, 1e-4)
check("arccos(0.3)^2", ac2, 1.603, 128, 1e-3)
check("D_low coeff arccos^2/4", ac2 / 4, 0.401, 129, 1e-3)
dlow64 = ac2 / (4 * np.log(64))                    # D_low = K*lambda_1*this, N=64
check("D_low coeff, N=64", dlow64, 0.0964, 131, 1e-4)
# algebra: ln(N/p_min) with the CALIBRATED choice p_min=1/N equals 2 ln N  (L115 -> L119-121)
if abs(np.log(64 / (1 / 64)) - 2 * np.log(64)) > 1e-12:
    fails.append("ln(N/p_min) != 2 ln N under p_min=1/N")

# ================================================================ 2. D_high skeleton (secs 3, 9)
check("(1-tau)/tau", (1 - TAU) / TAU, 2.333, 231, 1e-3)
R0 = lambda x: iv(1, x) / iv(0, x)                 # exact XY neighbor correlation I1/I0
xstar = brentq(lambda x: R0(x) - TAU, 1e-9, 10.0)  # I1/I0(K/D_high) = tau
K = 2.0
check("D_high Bessel exact (K=2)", K / xstar, 3.18, 578, 5e-3)
check("D_high small-x approx K/(2tau)", K / (2 * TAU), 3.33, 578, 5e-3)
if not K / xstar < K / (2 * TAU):
    fails.append("exact Bessel D_high should sit below the small-x approx")

# ================================================================ 3. band constants (sec 4)
c64 = 4 * np.log(64) * (1 - TAU) / (TAU * ac2)
c256 = 4 * np.log(256) * (1 - TAU) / (TAU * ac2)
check("c(N=64, tau=0.3)", c64, 24.21, 254, 0.01)
check("c(N=256, tau=0.3)", c256, 32.28, 258, 0.01)
c_cross = TAU * ac2 / (2 * (1 - TAU))
check("c_cross", c_cross, 0.343, 328, 1e-3)
check("band ratio D_high_s/D_low (=c)", ((1 - TAU) / TAU) * 4 * np.log(64) / ac2, 24.2, 337, 0.02)
# lambda_1-independence of the ratio: identical across three decades of lambda_1
ratios = [(lam * (1 - TAU) / TAU) / (lam * dlow64) for lam in (0.0096, 0.1, 1.0)]
if max(ratios) - min(ratios) > 1e-12 or abs(ratios[0] - c64) > 1e-9:
    fails.append("band ratio not lambda_1-independent / != c")
# band non-empty on the ring at K=2 (both D_high notions), sec 4.4 check L300
check("sec4.4: 1.603/(4 ln 64)", ac2 / (4 * np.log(64)), 0.0964, 300, 1e-4)
d_low_ring = K * lam1_C64 * dlow64
if not (d_low_ring < K * lam1_C64 * (1 - TAU) / TAU and d_low_ring < K / xstar):
    fails.append("metastable band empty on ring at K=2 (should be non-empty)")

# ================================================================ 4. K_thresh skeleton (secs 6, 7)
check("tau/(1-tau)", TAU / (1 - TAU), 0.4286, 450, 1e-4)
check("lambda_1(C64 cycle)", lam1_C64, 0.0096, 453, 5e-5)
kth_full = 1.5 * TAU / ((1 - TAU) * lam1_C64)      # doc's convention (C64 cycle), D=1.5
check("K_thresh(full ring, D=1.5)", kth_full, 67.0, 454, 0.7)   # 66.75 exact; 67.0 = rounded-lam1 arithmetic
check("lambda_1(C8)", lam1_C8, 0.586, 459, 5e-4)
check("K_thresh(C8, D=1.5)", 1.5 * TAU / ((1 - TAU) * lam1_C8), 1.10, 460, 5e-3)
check("K_thresh^(1)(C8, D=0.05)", 0.05 * TAU / ((1 - TAU) * lam1_C8), 0.0366, 499, 1e-4)
check("T_sync^(1) = 1/(0.6*lambda_1(C8))", 1 / (0.6 * lam1_C8), 2.85, 521, 5e-3)

# ================================================================ 5. R_crit arithmetic (sec 5.4)
check("mu_min = 2(1-cos(pi/4))", 2 * (1 - np.cos(np.pi / 4)), 0.586, 402, 5e-4)
# F1: the doc's PRINTED expression for nu_7 does not evaluate to the value the doc uses.
nu_as_printed = 2 * (1 - np.cos(7 * 2 * np.pi / 8))   # = 0.586, doc claims 3.414 (L403)
nu_doc_value = 2 * (1 - np.cos(3 * 2 * np.pi / 8))    # = 3.414 (what the doc actually used, j=3)
nu_true_max = np.max(np.linalg.eigvalsh(ring_knn_lap(8, 1)))   # true max eig of C8 = 4.0
finding("F1 nu expr 2(1-cos(7*2pi/8)) as printed", nu_as_printed, 3.414, 403)
if abs(nu_as_printed - 0.5857864376) > 1e-9:
    fails.append("F1: printed nu_7 expression should evaluate to 0.5858")
if abs(nu_doc_value - 3.4142135624) > 1e-9 or abs(nu_true_max - 4.0) > 1e-9:
    fails.append("F1: 3.414 is the j=3 eigenvalue and the true C8 max is 4.0")
# J_{m-1} ~ 1.0 (L404): exact on the true k=4 ring — the +-j degenerate pair.
J7 = w_k4[8] / w_k4[7]
check("J_7 = lam_8/lam_7 (true k=4 ring)", J7, 1.0, 404, 1e-9)
check("R_crit given doc inputs (1.5*3.414/0.586)", 1.5 * nu_doc_value / lam1_C8, 8.74, 405, 5e-3)
finding("F1 R_crit with TRUE max eig 4.0", 1.5 * nu_true_max / lam1_C8, 8.74, 405)

# ================================================================ 6. sec 4.3 table (F2/F3)
finding("F2 lambda_1/d_max ring_k4 (true, deg-4)", lam1_ring_k4 / 4, 0.0024, 278)
if abs(lam1_ring_k4 - 0.0480600) > 1e-4:
    fails.append("F2: true k=4 ring lambda_1 should be 0.04806")
if abs(lam1_C64 / 4 - 0.0024) > 1e-4:
    fails.append("F2: doc's 0.0024 should equal the plain-cycle C64 lambda_1 / 4")
g44 = np.sort(np.linalg.eigvalsh(grid_lap(8, moore=False, periodic=False)))[1]
g48 = np.sort(np.linalg.eigvalsh(grid_lap(8, moore=True, periodic=False)))[1]
finding("F3 grid_8x8_k4 ratio (non-periodic)", g44 / 4, 0.015, 279)
finding("F3 grid_8x8_k8 ratio (Moore non-per.)", g48 / 8, 0.06, 280)
if abs(g44 - 2 * (1 - np.cos(np.pi / 8))) > 1e-9:
    fails.append("F3: grid lambda_1 should equal path-graph value 2(1-cos(pi/8))")
# qualitative band verdicts are ROBUST: every recomputed ratio is far below c=24.21 and c_cross
for r in (lam1_ring_k4 / 4, g44 / 4, g48 / 8):
    if not (r < c_cross < c64):
        fails.append(f"table ratio {r:.4f} should sit below c_cross=0.343 < c=24.21")

# ================================================================ 7. mean-field spot check (sec 10)
mf = 1 / (1 + 5.0 / (2.0 * lam1_C8))               # K=2, D=5, lambda_1 = 0.5858 (8x8 torus mode)
check("mean-field grid pred (K=2,D=5)", mf, 0.190, 619, 1e-3)
finding("mean-field observed (EMPIRICAL, not re-run)", 0.189, 0.190, 619)

# ================================================================ 8. CALIBRATED constants
R_CRIT_THEORY, R_CRIT_EMP = 1.5, 2.5               # L624, L638-641; LT_1_20_REVIEW row LT-03
check("R_crit empirical/theory ratio", R_CRIT_EMP / R_CRIT_THEORY, 1.67, 624, 5e-3)
CALIBRATED = [
    ("R_crit (spectral NPD detection) = 2.5", "theory gives 1.5 as a NECESSARY bound (L624); "
     "the operating 2.5 is fit to detection experiments"),
    ("p_min = 1/N accessibility threshold", "chosen, not derived (L117); sets the 4 ln N in D_low"),
    ("c_cross drops the 2 ln N Boltzmann factor", "sec 4.5 regime split is post-hoc against the "
     "observed band collapse (c=24.21 derived vs c_cross=0.343 operational)"),
    ("A9' constants D_anneal=0.05, T_consolidate=800, alpha_inter~0.3, K_intra~3.0",
     "controller settings from LT-05 runs (secs 7.3-7.4), empirical"),
    ("tau_PLM = 0.3", "input PLM parameter — GIVEN to LT-03, not produced by it"),
]

# ================================================================================ report
print("=" * 100)
print("LT-03 noise-band [D_low, D_high] numeric certificate")
print(f"doc: {DOC}")
print("honest status (LT_1_20_REVIEW row LT-03): MIXED — analytic skeleton + EMPIRICAL CALIBRATION")
print("=" * 100)
print(f"{'quantity':<46}{'computed':>14}{'doc':>10}{'line':>6}  status")
print("-" * 100)
for name, comp, claim, line, status in rows:
    print(f"{name:<46}{comp:>14.6f}{claim:>10}{line:>6}  {status}")
print("-" * 100)
print("DERIVED-FORM (skeleton, recomputed above): D_low = K*lam1*arccos(tau)^2/(4 ln N);")
print("  D_high in {K*d_max*(1-tau)/tau, K*lam1*(1-tau)/tau, Bessel I1/I0(K/D)=tau}; c(N,tau);")
print("  c_cross; band ratio = c (lambda_1-free); K_thresh = D*tau/(lam1*(1-tau)). Forms reproduce.")
print()
print("CALIBRATED, not derived:")
for k, v in CALIBRATED:
    print(f"  - {k}\n      {v}")
print()
print("FINDINGS (doc numbers that do not reproduce; TRUE values encoded above):")
print(f"  F1 L403: printed nu_7 expression = {nu_as_printed:.4f}, not 3.414; 3.414 is the j=3 C8")
print(f"     eigenvalue; TRUE max = {nu_true_max:.1f} -> R_crit = {1.5*nu_true_max/lam1_C8:.2f}, not 8.74.")
print(f"  F2 L278/L453: 'kNN ring k=4' lambda_1 used = 0.0096 (plain C64 cycle); TRUE degree-4 ring")
print(f"     lambda_1 = {lam1_ring_k4:.5f} -> ratio {lam1_ring_k4/4:.4f} not 0.0024; K_thresh "
      f"{1.5*TAU/((1-TAU)*lam1_ring_k4):.1f} not 67.0. Qualitative claims survive.")
print(f"  F3 L279-281: grid_8x8_k4 ratio 0.015 NOT reproduced (non-per. {g44/4:.4f}, periodic "
      f"{2*(1-np.cos(2*np.pi/8))/4:.4f}); grid_8x8_k8 0.06 vs Moore {g48/8:.4f} (~13% off); sbm row"
      " not reproducible (no seed).")
print("  F4 L281 vs L331: sbm ratio 0.30 < c_cross=0.343 predicts a band; sec 4.3 observed NO,")
print("     sec 4.5 says 'experimentally confirmed' — the doc disagrees with itself (empirical).")
print()
print("NOTE: the doc's headline 'No free parameters remain' (L5-7, L544-545) overstates — see the")
print("      CALIBRATED list. This cert certifies the SKELETON + honest labels, not parameter-freeness.")
print()
if fails:
    print("CERT FAILED:", *fails, sep="\n  ")
    raise SystemExit(1)
print("VERDICT: PASS. Analytic skeleton reproduces (all OK rows within tolerance); calibrations")
print("labeled CALIBRATED not derived; findings F1-F4 pinned as the true values. LT-03 is a")
print("calibration cert, NOT parameter-free (R_crit 1.5 theory vs 2.5 empirical).")

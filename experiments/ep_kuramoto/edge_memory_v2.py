#!/usr/bin/env python3
"""
THE EDGE-MEMORY TEST — V2 (2026-07-05).  Is memory ALGEBRAIC (power-law, marginal) through the
2D-XY quasi-ordered critical PHASE, vs EXPONENTIAL (gapped) in the bulk — measured with an
UNBIASED instrument, on FRESH runs, with the BKT universal jump located by Weber-Minnhagen FSS?

This is a NEW pre-registration (docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md), NOT a rescue of v1.
v1 (edge_memory_test.py) is FROZEN and untouched.  v1's frozen verdict was NULL; the referee
erratum showed the SOLE failed tooth (decade-stability drift, 18/18) was ESTIMATOR-BIAS-dominated:
the biased (1-t/N) ACF normalization + a LINEAR-lag drift split fit the 2nd-half slope on the last
~0.3 decades where the (1-t/N) droop peaks, so a TRUE power law fails the tooth at every beta>=1.12.
The debiased re-read of v1's frozen data is v2's HYPOTHESIS (predicted to certify POWER in the
QLRO band) — it is NOT read into v2's rows (fresh-runs discipline, G1).

The instrument can lie in BOTH directions.  The biased ACF manufactured a FALSE NEGATIVE; the
symmetric danger is that the unbiased /(N-t) ACF (higher variance at large lag) manufactures a
FALSE POSITIVE — marginal non-power-laws reading as scale-free.  So v2's headline guard (G2) is a
BIDIRECTIONAL CALIBRATION BATTERY that HARD-GATES the run: the new estimator MUST certify POWER on
synthetic ground-truth power laws (incl alpha=0.04) AND MUST reject exponential / stretched-exp /
log-corrected / crossover forms AND stay clean on a short spin-glass control — else abort, no rows.

FIVE HARD DESIGN GATES (see the prereg for the full statement):
  G1 FRESH-RUNS       : new seeds {101,102,103} (NOT v1's {42,43,44}); adjudication frozen before
                        rows; the v1 debiased re-read is the HYPOTHESIS, never read into the rows.
  G2 BIDIRECTIONAL    : the calibration battery (unbiased ACF /(N-t) + LOG-LAG drift split) must
     CALIBRATION        pass ground-truth power laws AND reject non-power-laws AND stay clean on the
     (PRE-VERDICT)      spin-glass control, at rig start.  Fail => abort, no rows.
  G3 HELICITY / JUMP  : measure Upsilon(beta,L) on the XY torus at L in {32,48,64,96} and locate the
     (WEBER-MINNHAGEN)  universal jump by MULTI-SIZE crossing vs the line beta*Upsilon = 2/pi — not a
                        single-size shoulder.  tokens JUMP-AT-2PI-CONFIRMED / JUMP-ELSEWHERE / NO-CLEAN-JUMP.
  G4 EQUILIBRATION    : annealed (coupling-ramp) init + beta-dependent burn on the QLRO side (v1's
     HARDENING          N_BURN=40000 under-annealed at L=96); keep the r-monotonicity gate.
  G5 NAMED TOKEN      : MARGINAL-UNCERTIFIED (marginal + power-favoured window that fails shape
                        certification) so no verdict wording contradicts its own cells.  Memory
                        tokens: CONFIRMED / MARGINAL-UNCERTIFIED / ORDINARY-POINT / NULL.

HONEST LABELS (mandatory): STANDARD / DERIVED / EMPIRICAL / DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS.
Never round up.  A NULL is a result.  SAME-VALUE-WRONG-OBJECT discipline (name WHICH OBJECT every
imported number is):
  * beta = K/D          : the BARE local control coupling (fixed D=1, K=beta).            [control]
  * beta_BKT^latt ~1.12 : the BARE square-lattice BKT coupling (Hasenbusch 2005).          [geometry]
  * 2/pi = 0.63662      : the Nelson-Kosterlitz UNIVERSAL JUMP = the RENORMALIZED stiffness
                          K_R(T_c^-)=2/pi — NOT a bare coupling (EDGE_ADJUDICATION_SPLIT_2026-07-05).
                          Located here by helicity FSS, in the object it actually is (renormalized).
  * alpha = eta/2 = 1/(4 pi beta) : the spin-wave QLRO decay exponent (the HYPOTHESIS band).

Run:  python3 edge_memory_v2.py --smoke     # machinery + calibration both-ways + lattice lock + helicity-sane
      python3 edge_memory_v2.py --run --confirm-verdict   # GATED verdict grid (prereg committed + battery passes)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

# ============================================================================
# FROZEN CONSTANTS (v2 prereg §3.0)
# ============================================================================
DT = 0.01                      # Euler-Maruyama step (matches sigma_dot_instrument.py:210 convention)
K_BKT = 2.0 / math.pi          # 0.63662 — the PROGRAM IMPORT = Nelson-Kosterlitz UNIVERSAL JUMP
                               # (RENORMALIZED stiffness K_R(T_c^-)=2/pi), NOT a bare coupling.
BETA_BKT_LATTICE_REF = 1.12    # DERIVED-STANDARD: 2D XY T_BKT ~ 0.893 J => (J/T)_c ~ 1.12 (Hasenbusch
                               # 2005). The BARE square-lattice BKT coupling. Reported; edge is MEASURED.

# Noise convention: dtheta = -gradU*dt + sqrt(2 D dt)*xi   (D == temperature T). beta = K/D. D=1, K=beta.
D_FIXED = 1.0

# --- observable sampling (frozen) ---
SAMPLE_EVERY = 5               # record the observable every 5 EM steps
N_RECORD = 40_000              # number of recorded A(t) samples (=> 200k measurement steps)
N_CORR_SITES = 256             # subset of sites whose e^{i theta} trajectory is stored for A(t)
# sample_dt = SAMPLE_EVERY*DT = 0.05 time-units per recorded lag.

# --- G4 EQUILIBRATION HARDENING (frozen): annealed coupling-ramp init + beta-dependent burn ---
N_ANNEAL = 30_000              # coupling-ramp steps K: K_ANNEAL_START -> beta (anneal INTO order,
                               # so equilibrium vortex density is reached by injection, not by slow
                               # annihilation of an over-vortexed hot random start — v1's L=96 flaw).
K_ANNEAL_START = 0.30          # ramp start coupling (deep disordered); ramp to the cell's beta.
N_BURN_BASE = 40_000           # base post-anneal burn (= v1's N_BURN); scaled up on the QLRO side.
BURN_BETA_MULT_CAP = 2.5       # n_burn(beta) = N_BURN_BASE * clip(beta/beta_BKT^latt, 1.0, 2.5)
                               #   => 40k for beta<=1.12; up to 100k for the deep-QLRO cells.

# --- C(t) fit window (frozen) ---
LAG_LO = 1
T_LO_SKIP_TIME = 0.5           # skip the microscopic (ballistic) head; fit the asymptotic tail.
C_FLOOR = 1e-3                 # stop the window where C first falls to the noise floor.
FSS_TAIL_FRAC = 0.02           # lattice cap: fit t <= FSS_TAIL_FRAC * L^2 / K (below t_FSS).
FIT_MAX_FRAC = 0.10            # G2 VARIANCE CAP (new): also cap t_hi <= FIT_MAX_FRAC * N_RECORD samples,
                               # so the unbiased factor N/(N-t) <= 1/(1-0.10) = 1.111 over the whole fit
                               # window — the unbiased estimator's higher tail-variance is bounded
                               # (the referee's false-positive danger controlled by construction).
MIN_DECADES = 2.0             # require >= 2 decades of lag span for a POWER (scale-free) verdict.

# --- model-comparison rule (frozen, PARAMOUNT anti-mirage guard; teeth INHERITED from v1 §2.2) ---
DAIC_MIN = 10.0                # AIC_exp - AIC_pow >= 10 => power decisively better (Burnham-Anderson).
POW_R2_MIN = 0.98              # power-law log-log R^2 floor.
EXP_R2_MIN = 0.98              # exponential semilog R^2 floor.
ALPHA_DRIFT_MAX = 0.25         # |alpha_1st - alpha_2nd|/alpha_full <= 0.25 (decade-stable), computed on
                               # a LOG-LAG split (G2 FIX): both halves span EQUAL DECADES.  v1 split by
                               # POINT INDEX (linear lag) => 2nd half = last ~0.3 decades where the
                               # biased droop peaks => manufactured a universal 'steepening'.
CURV_RATIO_MIN = 3.0           # exp-residual bow >= 3x power-residual bow => exp is the WRONG shape.
ALPHA_BAND = (0.01, 2.0)       # physical power-law exponent band (QLRO alpha=eta/2 can be ~0.03).
RUNS_Z_CRIT = 3.0              # reported only (n-sensitive; curvature RATIO carries the shape call).

# --- lambda_mem marginality (frozen): tau_e = lag where C first <= 1/e, in TIME units ---
TAU_MARG_TIME = 5.0            # tau_e >= 5.0 => MARGINAL (slow); tau_e <= 0.5 => BULK (fast).
TAU_BULK_TIME = 0.5

# --- lambda_lyap (Benettin FTLE, SECONDARY stiffness/gap diagnostic; NOT the marginality axis) ---
LYAP_RENORM_EVERY = 10

# --- marginal-window / plateau thresholds (frozen) ---
PLATEAU_MIN_CELLS = 3          # >= 3 contiguous MARGINAL beta cells (incl an edge-region cell) = PHASE.
POINT_MAX_CELLS = 1            # marginal at <= 1 isolated cell = ORDINARY POINT.

# --- frozen beta grid for the MEMORY test (brackets disorder < 2/pi < lattice-BKT < deep QLRO) ---
BETA_GRID = [0.20, 0.35, 0.50, 0.63662, 0.80, 1.00, 1.12, 1.30, 1.60, 2.00, 3.00]

# --- G3 HELICITY / UNIVERSAL-JUMP (Weber-Minnhagen FSS) frozen sub-design ---
HELICITY_L = [32, 48, 64, 96]  # multiple sizes for the multi-size crossing (NOT a single-size shoulder).
HELICITY_BETA_GRID = [0.90, 1.00, 1.05, 1.12, 1.20, 1.35, 1.55]  # focused to bracket the jump.
HELICITY_SEEDS = [101, 102]    # 2 seeds (budget-aware).
N_HEL_ANNEAL = 20_000          # helicity equilibration anneal (coupling ramp).
N_HEL_BURN_BASE = 30_000       # helicity post-anneal burn (beta-scaled, same rule as memory).
N_HEL_SAMPLES = 2_500          # equilibrium configs contributing to <Upsilon> moments (online-accumulated).
HEL_SAMPLE_EVERY = 10          # decorrelation stride between helicity samples.
JUMP_TARGET = 2.0 / math.pi    # the universal line beta*Upsilon = 2/pi.
JUMP_TOL = 0.05                # frozen tolerance on beta*Upsilon at the extrapolated crossing (~8%).

# --- vehicle sizes for the MEMORY grid ---
L_LATTICE = 96                 # verdict: 96x96 torus. Large L REQUIRED so [T_LO_SKIP, FSS cap] >= 2 decades.
N_GENERIC = 256                # generic-W dense graph size (spin-glass control).

# --- G1 FRESH SEEDS (NOT v1's {42,43,44}) ---
SEEDS = [101, 102, 103]

# --- G2 calibration battery (frozen) ---
# The RELEVANT QLRO band: alpha = eta/2 = 1/(4 pi beta) runs ~0.027 (beta=3.0) to ~0.10 (beta=0.8);
# the frozen set brackets it and INCLUDES the hard shallow alpha=0.04 the mandate names, plus a
# steeper 0.25 stress point.  (Steeper-than-QLRO exponents are not "relevant" and are not required.)
CAL_ALPHAS = [0.04, 0.07, 0.10, 0.16, 0.25]    # ground-truth power exponents that MUST certify POWER
CAL_N = N_RECORD                               # synthetic series length == the real measurement length
CAL_SITES = 64                                 # independent realizations averaged (mimics site-averaging)
CAL_SPINGLASS_BETA = 3.0                       # short generic-W control coupling (v1: BULK at all beta)
CAL_SPINGLASS_N = 128                          # small & short so the battery gates fast
CAL_SPINGLASS_NREC = 10_000                    # long enough for a SHAPE-based (not range-based) rejection

PREREG = "docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md"


# ============================================================================
# VEHICLE (i) — 2D XY LATTICE PATCH ON A TORUS (the honest BKT geometry)
# ============================================================================
def lattice_neighbors(L):
    """4-nearest-neighbour bond list on an L x L periodic torus (each undirected bond once)."""
    idx = lambda r, c: (r % L) * L + c % L
    PI, PJ = [], []
    for r in range(L):
        for c in range(L):
            i = idx(r, c)
            PI.append(i); PJ.append(idx(r, c + 1))   # right (x-bond)
            PI.append(i); PJ.append(idx(r + 1, c))   # down  (y-bond)
    return np.array(PI), np.array(PJ), L * L


def x_bonds(L):
    """The L^2 x-direction bonds only (site -> right neighbour) for the helicity current."""
    idx = lambda r, c: (r % L) * L + c % L
    PI, PJ = [], []
    for r in range(L):
        for c in range(L):
            PI.append(idx(r, c)); PJ.append(idx(r, c + 1))
    return np.array(PI), np.array(PJ)


def generic_weights(n, rng):
    """Dense symmetric random-sign coupling (ep_vehicle.make_weights class): frustrated =>
    mean-field/spin-glass synchronization, a DIFFERENT transition from BKT (NAMED)."""
    A = rng.normal(0.0, 1.0 / math.sqrt(n), size=(n, n))
    W = (A + A.T) / math.sqrt(2.0)
    np.fill_diagonal(W, 0.0)
    return W


# ============================================================================
# PHYSICS — noisy Kuramoto / stochastic XY (overdamped Langevin, EM)
# ============================================================================
def grad_H_bonds(theta, PI, PJ, N, K):
    """gradient of H = -K sum_bonds cos(th_i - th_j): dH/dth_i = K sum_{j~i} sin(th_i - th_j)."""
    s = K * np.sin(theta[PI] - theta[PJ])
    g = np.zeros(N)
    np.add.at(g, PI, s)
    np.add.at(g, PJ, -s)
    return g


def grad_H_dense(theta, W, K):
    """gradient for a dense weight matrix W: dH/dth_i = K sum_j W_ij sin(th_i - th_j)."""
    c, s = np.cos(theta), np.sin(theta)
    return K * (s * (W @ c) - c * (W @ s))


def bond_energy(theta, PI, PJ):
    return float(np.mean(np.cos(theta[PI] - theta[PJ])))


def n_burn_beta(beta, base=N_BURN_BASE):
    """G4: beta-dependent burn — deeper QLRO needs a longer post-anneal equilibration."""
    return int(base * min(max(beta / BETA_BKT_LATTICE_REF, 1.0), BURN_BETA_MULT_CAP))


def anneal_lattice(theta, PI, PJ, N, beta, n_anneal, rng, dt=DT):
    """G4: ramp the coupling K from K_ANNEAL_START up to the cell's beta over n_anneal EM steps
    (annealing INTO the ordered phase reaches the equilibrium dilute vortex gas by injection rather
    than by slow annihilation of an over-vortexed hot start). D=1 throughout."""
    noise = math.sqrt(2.0 * D_FIXED * dt)
    for s in range(n_anneal):
        frac = (s + 1) / n_anneal
        K = K_ANNEAL_START + frac * (beta - K_ANNEAL_START)
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    return theta


def run_lattice(L, beta, seed, n_record=N_RECORD, sample_every=SAMPLE_EVERY,
                dt=DT, corr_sites=N_CORR_SITES, n_anneal=N_ANNEAL):
    """Overdamped noisy XY on an L x L torus at K=beta, D=1, with G4 annealed init + beta-dep burn.
    Stores the complex e^{i theta} co-rotating trajectory for a subset of sites (for A(t)) plus the
    scalar r/energy series (SECONDARY)."""
    PI, PJ, N = lattice_neighbors(L)
    K = beta
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    sites = np.sort(rng.choice(N, size=min(corr_sites, N), replace=False))

    theta = anneal_lattice(theta, PI, PJ, N, beta, n_anneal, rng, dt)     # G4 anneal
    for _ in range(n_burn_beta(beta)):                                    # G4 beta-dep burn
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)

    Z = np.empty((len(sites), n_record), dtype=np.complex64)
    r_ser = np.empty(n_record)
    e_ser = np.empty(n_record)
    step, ri = 0, 0
    while ri < n_record:
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            m = np.mean(np.exp(1j * theta))
            u = m / abs(m) if abs(m) > 1e-12 else 1.0 + 0j
            Z[:, ri] = np.exp(1j * theta[sites]) * np.conj(u)   # co-rotating (k=0 zero-mode removed)
            r_ser[ri] = abs(m)
            e_ser[ri] = bond_energy(theta, PI, PJ)
            ri += 1
    return {"N": N, "K": K, "D": D_FIXED, "Z": Z, "r_series": r_ser, "e_series": e_ser,
            "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser))}


def run_generic(W, beta, seed, n_record=N_RECORD, sample_every=SAMPLE_EVERY, dt=DT, corr_sites=N_CORR_SITES):
    N = W.shape[0]
    K = beta
    rng = np.random.default_rng(seed + 900)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    row = float(np.max(np.sum(np.abs(W), axis=1)))
    dt_eff = min(dt, 0.9 / (K * row + 1e-9))     # step guard for dense W spectral scale
    noise = math.sqrt(2.0 * D_FIXED * dt_eff)
    sites = np.sort(rng.choice(N, size=min(corr_sites, N), replace=False))
    for _ in range(n_burn_beta(beta)):
        g = grad_H_dense(theta, W, K)
        theta = theta - g * dt_eff + noise * rng.standard_normal(N)
    Z = np.empty((len(sites), n_record), dtype=np.complex64)
    r_ser = np.empty(n_record)
    step, ri = 0, 0
    while ri < n_record:
        g = grad_H_dense(theta, W, K)
        theta = theta - g * dt_eff + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            m = np.mean(np.exp(1j * theta))
            u = m / abs(m) if abs(m) > 1e-12 else 1.0 + 0j
            Z[:, ri] = np.exp(1j * theta[sites]) * np.conj(u)
            r_ser[ri] = abs(m)
            ri += 1
    return {"N": N, "K": K, "D": D_FIXED, "dt_eff": dt_eff, "Z": Z, "r_series": r_ser,
            "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser))}


def fss_cap_time(L, K):
    """Lattice fit-window cap: algebraic spin-wave window ends at t_FSS ~ L^2/(K(2pi)^2); fit below."""
    return FSS_TAIL_FRAC * L * L / max(K, 1e-9)


# ============================================================================
# G2 — THE UNBIASED ACF ESTIMATOR (divide by N-t)  +  a biased one for diagnostics
# ============================================================================
def _raw_acf_complex(Z):
    """Sum over sites of the per-site complex FFT autocovariance (linear, zero-padded).
    Returns the real part acc[t] = Re sum_i sum_{k} Z_i[k] conj(Z_i[k+t]), UN-normalized.
    acc[t] has (N-t) terms per site (before any /N or /(N-t))."""
    ns, n = Z.shape
    nf = 1 << (2 * n - 1).bit_length()
    acc = np.zeros(n)
    for i in range(ns):
        f = np.fft.fft(Z[i].astype(np.complex128), nf)
        acc += np.fft.ifft(f * np.conj(f))[:n].real
    return acc / ns, n


def phase_two_time_acf_unbiased(Z):
    """PRIMARY A(t) with the UNBIASED normalization (G2): divide the lag-t autocovariance by its
    OWN term count (N-t) rather than N.  Equivalently A_unbiased[t] = A_biased[t] * N/(N-t):
    this removes the (1-t/N) Bartlett droop that (in v1) manufactured the universal tail steepening
    and killed a TRUE power law.  A(0)=1.  The last few lags (N/(N-t) blows up) are irrelevant: the
    fit window is capped at FIT_MAX_FRAC*N (variance-controlled) and tau_e crosses 1/e far earlier."""
    acc, n = _raw_acf_complex(Z)
    a_biased = acc / acc[0]
    counts = (n - np.arange(n)).astype(float)
    a_unbiased = a_biased * (n / np.maximum(counts, 1.0))
    return a_unbiased


def phase_two_time_acf_biased(Z):
    """v1's BIASED estimator, kept for a WITHIN-RUN diagnostic (biased-vs-unbiased token per cell).
    This is NOT read through v1's re-read (G1); it is a live instrument comparison frozen in the rig."""
    acc, n = _raw_acf_complex(Z)
    return acc / acc[0]


def autocorr_unbiased_scalar(x):
    """Unbiased normalized autocorrelation of a real scalar series (SECONDARY observables)."""
    x = np.asarray(x, float)
    x = x - x.mean()
    n = len(x)
    if np.allclose(x, 0.0):
        return np.zeros(n)
    nf = 1 << (2 * n - 1).bit_length()
    f = np.fft.rfft(x, nf)
    acf = np.fft.irfft(f * np.conj(f), nf)[:n]
    a_biased = acf / acf[0]
    counts = (n - np.arange(n)).astype(float)
    return a_biased * (n / np.maximum(counts, 1.0))


# ============================================================================
# THE FROZEN FITTER — exp vs power-law model comparison + anti-mirage guard (LOG-LAG drift split)
# ============================================================================
def _ols(A, y):
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    pred = A @ coef
    resid = y - pred
    rss = float(resid @ resid)
    ss = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - rss / ss if ss > 0 else 0.0
    return coef, rss, r2, resid


def _ols_loglin(t, logc):
    A = np.vstack([np.ones_like(t), t]).T
    coef, rss, r2, resid = _ols(A, logc)
    return coef[0], coef[1], rss, r2, resid


def _ols_loglog(logt, logc):
    A = np.vstack([np.ones_like(logt), logt]).T
    coef, rss, r2, resid = _ols(A, logc)
    return coef[0], coef[1], rss, r2, resid


def _runs_z(resid):
    s = np.sign(resid); s = s[s != 0]; n = len(s)
    if n < 8:
        return 0.0
    n1 = int(np.sum(s > 0)); n2 = n - n1
    if n1 == 0 or n2 == 0:
        return -float(n)
    runs = 1 + int(np.sum(s[1:] != s[:-1]))
    mu = 2.0 * n1 * n2 / n + 1.0
    var = 2.0 * n1 * n2 * (2.0 * n1 * n2 - n) / (n * n * (n - 1.0))
    return (runs - mu) / math.sqrt(var) if var > 0 else 0.0


def _aic(rss, n, k=2):
    if rss <= 0 or n <= 0:
        return -1e18
    return n * math.log(rss / n) + 2.0 * k


def _bow(x, resid):
    """|quadratic coefficient| of resid vs the normalized abscissa — n-robust systematic curvature."""
    x = np.asarray(x, float)
    xn = (x - x.mean()) / (x.std() + 1e-12)
    try:
        c2, _c1, _c0 = np.polyfit(xn, resid, 2)
    except Exception:  # noqa: BLE001
        return 0.0
    return abs(float(c2))


def fit_memory(C, sample_dt, t_lo_time=T_LO_SKIP_TIME, t_hi_time=None):
    """FROZEN model-comparison of C(t): exponential vs power-law with the anti-mirage guard.
    G2 changes vs v1: (a) C is the UNBIASED A(t); (b) the decade-stability drift split is by LOG-LAG
    (equal decades per half); (c) the window is additionally capped at FIT_MAX_FRAC*len(C) samples so
    the unbiased tail variance is bounded.  Returns POWER / EXPONENTIAL / AMBIGUOUS(<reason>)."""
    n = len(C)
    lo = max(LAG_LO, int(round(t_lo_time / sample_dt)))
    hi = lo
    while hi + 1 < n and C[hi + 1] > C_FLOOR:
        hi += 1
    if t_hi_time is not None:
        hi = min(hi, int(round(t_hi_time / sample_dt)))
    hi = min(hi, int(FIT_MAX_FRAC * n))          # G2 variance cap
    while hi > lo and C[hi] <= 0:
        hi -= 1
    if hi <= lo or C[lo] <= 0:
        return {"token": "AMBIGUOUS(no-positive-window)", "hi": int(hi), "lo": int(lo)}
    idx = np.arange(lo, hi + 1)
    idx = idx[C[idx] > 0]
    if len(idx) < 12:
        return {"token": "AMBIGUOUS(too-few-points)", "n_points": int(len(idx))}
    decades = math.log10(idx[-1] / idx[0]) if idx[0] > 0 else 0.0
    t = idx * sample_dt
    logt = np.log(idx.astype(float))
    logc = np.log(C[idx])

    a_e, b_e, rss_e, r2_e, res_e = _ols_loglin(t, logc)
    a_p, b_p, rss_p, r2_p, res_p = _ols_loglog(logt, logc)
    alpha = -b_p
    tau_exp = (-1.0 / b_e) if b_e < 0 else float("inf")   # TIME units

    daic = _aic(rss_e, len(idx)) - _aic(rss_p, len(idx))  # >0 favours power
    z_exp = _runs_z(res_e); z_pow = _runs_z(res_p)
    bow_exp = _bow(t, res_e); bow_pow = _bow(logt, res_p)
    curv_ratio = bow_exp / (bow_pow + 1e-12)

    # --- G2 LOG-LAG decade-stability split: partition at the geometric midpoint in log-lag so both
    #     halves span EQUAL decades (v1 split by point index => last ~0.3 decades only). ---
    mid_log = 0.5 * (logt[0] + logt[-1])
    m1 = logt <= mid_log
    m2 = ~m1
    if int(m1.sum()) >= 4 and int(m2.sum()) >= 4:
        _, b1, _, _, _ = _ols_loglog(logt[m1], logc[m1])
        _, b2, _, _, _ = _ols_loglog(logt[m2], logc[m2])
        a1, a2 = -b1, -b2
        drift = abs(a1 - a2) / abs(alpha) if abs(alpha) > 1e-9 else float("inf")
    else:
        a1 = a2 = float("nan")
        drift = float("inf")
    power_favoured = bool(daic >= DAIC_MIN)

    out = {"lo": int(idx[0]), "hi": int(idx[-1]), "n_points": int(len(idx)),
           "decades": float(decades), "tau_exp_time": float(tau_exp),
           "alpha": float(alpha), "alpha_firsthalf": float(a1), "alpha_lasthalf": float(a2),
           "alpha_drift": float(drift), "delta_aic_exp_minus_pow": float(daic),
           "r2_exp": float(r2_e), "r2_pow": float(r2_p),
           "bow_exp": float(bow_exp), "bow_pow": float(bow_pow),
           "curv_ratio_exp_over_pow": float(curv_ratio),
           "runs_z_exp": float(z_exp), "runs_z_pow": float(z_pow),
           "split": "log-lag", "power_favoured": power_favoured}

    power_ok = (decades >= MIN_DECADES and daic >= DAIC_MIN and r2_p >= POW_R2_MIN
                and drift <= ALPHA_DRIFT_MAX and ALPHA_BAND[0] < alpha < ALPHA_BAND[1]
                and curv_ratio >= CURV_RATIO_MIN)
    exp_ok = (daic <= -DAIC_MIN and r2_e >= EXP_R2_MIN and curv_ratio <= 1.0 / CURV_RATIO_MIN)
    if power_ok:
        out["token"] = "POWER"
    elif exp_ok:
        out["token"] = "EXPONENTIAL"
    elif decades < MIN_DECADES and power_favoured:
        out["token"] = f"AMBIGUOUS(power-favoured-but-insufficient-range={decades:.2f}dec)"
    else:
        reasons = []
        if -DAIC_MIN < daic < DAIC_MIN:
            reasons.append(f"dAIC={daic:.1f}(indecisive)")
        if daic >= DAIC_MIN and curv_ratio < CURV_RATIO_MIN:
            reasons.append(f"exp-not-worse-shape(curv_ratio={curv_ratio:.1f})")
        if daic >= DAIC_MIN and drift > ALPHA_DRIFT_MAX:
            reasons.append(f"slope-drifts({drift:.2f})")
        if daic >= DAIC_MIN and r2_p < POW_R2_MIN:
            reasons.append(f"pow-r2={r2_p:.3f}")
        out["token"] = "AMBIGUOUS(" + ",".join(reasons or ["unclassified"]) + ")"
    return out


def lambda_mem(C, sample_dt):
    """tau_e = first lag where C <= 1/e (TIME units); lambda_mem = 1/tau_e. Slow = MARGINAL."""
    n = len(C)
    thr = 1.0 / math.e
    tau_e = None
    for k in range(1, n):
        if C[k] <= thr:
            c0, c1 = C[k - 1], C[k]
            frac = (c0 - thr) / (c0 - c1) if c0 != c1 else 0.0
            tau_e = (k - 1 + frac) * sample_dt
            break
    censored = tau_e is None
    if censored:
        tau_e = n * sample_dt
    lam = 1.0 / tau_e if tau_e > 0 else float("inf")
    return {"tau_e_time": float(tau_e), "lambda_mem": float(lam), "censored": bool(censored),
            "marginal": bool(tau_e >= TAU_MARG_TIME), "bulk": bool(tau_e <= TAU_BULK_TIME)}


# ============================================================================
# lambda_lyap — Benettin FTLE (SECONDARY stiffness/gap diagnostic; not the marginality axis)
# ============================================================================
def lyapunov_lattice(L, beta, seed, n_steps=4000, dt=DT):
    PI, PJ, N = lattice_neighbors(L)
    K = beta
    rng = np.random.default_rng(seed + 1300)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    for _ in range(n_steps // 2):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    u = rng.standard_normal(N); u /= np.linalg.norm(u)
    logsum, nrenorm = 0.0, 0
    for step in range(n_steps):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        d = np.cos(theta[PI] - theta[PJ])
        hu = np.zeros(N)
        contrib = K * d * (u[PI] - u[PJ])
        np.add.at(hu, PI, contrib)
        np.add.at(hu, PJ, -contrib)
        u = u - dt * hu
        if (step + 1) % LYAP_RENORM_EVERY == 0:
            nrm = np.linalg.norm(u)
            if nrm > 0:
                logsum += math.log(nrm); u /= nrm; nrenorm += 1
    T = n_steps * dt
    return {"lambda_lyap": float(logsum / T if T > 0 else 0.0), "n_renorm": nrenorm}


# ============================================================================
# G3 — HELICITY MODULUS (K-reduced) + Weber-Minnhagen multi-size crossing
# ============================================================================
def run_helicity_cell(L, beta, seed, n_anneal=N_HEL_ANNEAL, n_burn=None,
                      n_samples=N_HEL_SAMPLES, sample_every=HEL_SAMPLE_EVERY, dt=DT):
    """Sample the K-reduced helicity modulus at equilibrium by the Langevin sampler (G4 annealed
    init + beta-dep burn).  K-REDUCED estimator (so the universal line is beta*Upsilon = 2/pi):

        Upsilon_tilde = (1/N) <sum_x cos(dtheta)>  -  beta * (1/N) * Var(sum_x sin(dtheta))

    where sum_x runs over the L^2 x-direction bonds and Var is the CONNECTED fluctuation of the
    x-current.  Then  beta * Upsilon_tilde = Upsilon/T  -> 2/pi at the Nelson-Kosterlitz jump.
    (Derivation: Upsilon/T = beta*e1 - beta^2*varI/N = beta*(e1 - beta*varI/N) = beta*Upsilon_tilde,
    with beta = K/D = J/T, D=1.)  Moments accumulated ONLINE (configs not stored)."""
    if n_burn is None:
        n_burn = n_burn_beta(beta, base=N_HEL_BURN_BASE)
    PI, PJ, N = lattice_neighbors(L)
    PIx, PJx = x_bonds(L)
    K = beta
    rng = np.random.default_rng(seed + 1500)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    theta = anneal_lattice(theta, PI, PJ, N, beta, n_anneal, rng, dt)
    for _ in range(n_burn):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)

    s_cos = 0.0; s_I = 0.0; s_I2 = 0.0; s_r = 0.0; cnt = 0
    step = 0
    total = n_samples * sample_every
    while cnt < n_samples:
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            d = theta[PIx] - theta[PJx]
            s_cos += float(np.sum(np.cos(d)))
            Ix = float(np.sum(np.sin(d)))
            s_I += Ix; s_I2 += Ix * Ix
            s_r += abs(np.mean(np.exp(1j * theta)))
            cnt += 1
    e1 = (s_cos / cnt) / N
    meanI = s_I / cnt
    varI = s_I2 / cnt - meanI * meanI       # connected x-current fluctuation
    upsilon_tilde = e1 - beta * varI / N
    g_line = beta * upsilon_tilde           # -> 2/pi at the jump
    _ = total
    return {"L": L, "beta": beta, "seed": seed, "n_burn": int(n_burn),
            "cos_term": float(e1), "varI_over_N": float(varI / N),
            "upsilon_tilde": float(upsilon_tilde), "beta_upsilon": float(g_line),
            "r_mean": float(s_r / cnt)}


def _interp_cross(xs, ys, target):
    """First x where the piecewise-linear (xs,ys) crosses `target` (ys assumed to pass through it)."""
    for i in range(len(xs) - 1):
        y0, y1 = ys[i], ys[i + 1]
        if (y0 - target) == 0.0:
            return xs[i]
        if (y0 - target) * (y1 - target) < 0.0:
            f = (target - y0) / (y1 - y0)
            return xs[i] + f * (xs[i + 1] - xs[i])
    return None


def _curve_crossing(xs, ya, yb):
    """First x where two curves ya, yb (on the same grid xs) cross; returns (x, y_at_cross)."""
    da = np.asarray(ya) - np.asarray(yb)
    for i in range(len(xs) - 1):
        if da[i] == 0.0:
            return xs[i], ya[i]
        if da[i] * da[i + 1] < 0.0:
            f = (0.0 - da[i]) / (da[i + 1] - da[i])
            x = xs[i] + f * (xs[i + 1] - xs[i])
            y = ya[i] + f * (ya[i + 1] - ya[i])
            return x, y
    return None, None


def adjudicate_jump(helicity):
    """Weber-Minnhagen multi-size analysis of g(beta,L) = beta*Upsilon_tilde against the universal
    line 2/pi.  Frozen metrics: (i) per-L crossing beta*(L) of the line 2/pi; (ii) pairwise
    curve-crossings of adjacent-L g-curves with their g-value (WM: g_cross -> 2/pi from ABOVE as
    L grows); (iii) beta_c(L->inf) extrapolated linearly in 1/ln(L).  tokens:
      JUMP-AT-2PI-CONFIRMED : every L crosses 2/pi AND the largest-L pair's g_cross is within
                              JUMP_TOL of 2/pi (and pair g_cross non-increasing toward it).
      JUMP-ELSEWHERE        : consistent curve-crossings exist but g_cross(largest L) is NOT within
                              JUMP_TOL of 2/pi (a jump, but not at the universal value).
      NO-CLEAN-JUMP         : no consistent crossing structure (curves don't cross / g never reaches 2/pi)."""
    grid = HELICITY_BETA_GRID
    by_L = {}
    for L in HELICITY_L:
        gs = []
        for beta in grid:
            vals = [c["beta_upsilon"] for c in helicity["cells"]
                    if c["L"] == L and abs(c["beta"] - beta) < 1e-9]
            gs.append(float(np.mean(vals)) if vals else float("nan"))
        by_L[L] = gs

    # (i) per-L crossing of the 2/pi line
    beta_star = {}
    for L in HELICITY_L:
        gs = by_L[L]
        if any(math.isnan(x) for x in gs):
            beta_star[L] = None
        else:
            beta_star[L] = _interp_cross(grid, gs, JUMP_TARGET)

    # (ii) pairwise curve crossings of adjacent L
    Ls = sorted(HELICITY_L)
    pair_cross = []
    for a, b in zip(Ls[:-1], Ls[1:]):
        if any(math.isnan(x) for x in by_L[a]) or any(math.isnan(x) for x in by_L[b]):
            pair_cross.append({"L_pair": [a, b], "beta_cross": None, "g_cross": None})
            continue
        bx, gx = _curve_crossing(grid, by_L[a], by_L[b])
        pair_cross.append({"L_pair": [a, b],
                           "beta_cross": (float(bx) if bx is not None else None),
                           "g_cross": (float(gx) if gx is not None else None)})

    # (iii) beta_c(inf) extrapolation from per-L 2/pi crossings, linear in 1/ln(L)
    xs, ys = [], []
    for L in HELICITY_L:
        if beta_star[L] is not None:
            xs.append(1.0 / math.log(L)); ys.append(beta_star[L])
    beta_c_inf = None
    if len(xs) >= 2:
        m, c = np.polyfit(np.array(xs), np.array(ys), 1)
        beta_c_inf = float(c)   # intercept at 1/ln L -> 0  (L -> inf)

    all_cross = all(beta_star[L] is not None for L in HELICITY_L)
    valid_pairs = [p for p in pair_cross if p["g_cross"] is not None]
    if not all_cross or not valid_pairs:
        token = "NO-CLEAN-JUMP"
        g_hi = None
    else:
        g_hi = valid_pairs[-1]["g_cross"]      # largest-L pair
        if abs(g_hi - JUMP_TARGET) <= JUMP_TOL:
            token = "JUMP-AT-2PI-CONFIRMED"
        else:
            token = "JUMP-ELSEWHERE"

    return {"by_L_g": by_L, "beta_star_per_L": {str(k): v for k, v in beta_star.items()},
            "pair_crossings": pair_cross, "g_cross_largest_pair": g_hi,
            "beta_c_inf": beta_c_inf, "jump_target": JUMP_TARGET, "jump_tol": JUMP_TOL,
            "JUMP_VERDICT": token}


# ============================================================================
# G2 — SYNTHETIC GROUND-TRUTH GENERATOR (spectral synthesis) + THE CALIBRATION BATTERY
# ============================================================================
# The calibration series are PHYSICALLY FAITHFUL synthetics: unit-modulus complex phase trajectories
# Z=e^{i phi}, so the measured A(t)=<Z(t)conj Z(0)>=exp(-1/2 <(phi(t)-phi(0))^2>) is EXACTLY the QLRO
# relation, and — like the real observable — carries NO mean subtraction.  The GROUND-TRUTH SHAPE is
# set by the phase's structure function D(t)=<(Delta phi)^2>, controlled by the phase PSD:
#   1/f phase      -> D ~ ln t          -> A = t^{-alpha}         (scale-free POWER)
#   random-walk    -> D ~ t             -> A = exp(-t/tau)        (gapped exponential)
#   1/f^1.5 phase  -> D ~ t^{1/2}       -> A = stretched-exp
#   1/f^{1.18}     -> D ~ t^{0.18}      -> a RUNNING (steepening) exponent = log-corrected marginal
#   1/f + rand-walk-> D ~ ln t + t      -> power then exp cutoff  (crossover)
# This avoids the finite-window synthesis floor that afflicts direct long-range ACF synthesis (a
# shallow power ACF stays high across the window and cannot be faithfully embedded) — so the POWER
# leg is FAITHFUL (no artificial steepening that would mask the debias), and the decoy legs are
# faithful too (no artifact that could HIDE an estimator false-positive).
CAL_POWER_K = 0.0926           # empirical alpha ~ CAL_POWER_K * sigma^2 for the frozen 1/f-phase
                               # generator (SHAPE is power-law by construction; sigma sets the EXPONENT).
CAL_EXP_SIGMA = 0.06           # random-walk phase step (exp decoy)
CAL_STRETCH_SIGMA = 3.0        # 1/f^1.5 phase std (stretched-exp decoy)
CAL_LOGCORR_PSD = 1.18         # super-1/f exponent (log-corrected / running-exponent decoy)
CAL_LOGCORR_SIGMA = 2.2
CAL_CROSS_SIGMA_P = 0.9        # 1/f (power) component of the crossover decoy
CAL_CROSS_SIGMA_RW = 0.04      # random-walk (exp cutoff) component of the crossover decoy
CAL_ALPHA_TOL = 0.02           # frozen recovered-exponent tolerance: |alpha_fit - alpha_true| <=
CAL_ALPHA_RELTOL = 0.50        #   CAL_ALPHA_TOL + CAL_ALPHA_RELTOL*alpha_true  (POWER leg must also RECOVER it)


def _phase_psd(n, p, sigma, rng):
    """Gaussian phase of length n with PSD ~ 1/f^p (zero at DC), scaled to std=sigma."""
    nf = 1 << (2 * n).bit_length()
    fr = np.fft.rfftfreq(nf)
    S = np.zeros_like(fr)
    S[1:] = fr[1:] ** (-p)
    amp = np.sqrt(S)
    spec = amp * (rng.standard_normal(len(fr)) + 1j * rng.standard_normal(len(fr)))
    phi = np.fft.irfft(spec, nf)[:n]
    return phi / (phi.std() + 1e-12) * sigma


def synth_phase_acf(kind, n=CAL_N, sites=CAL_SITES, seed=0, alpha=0.10):
    """Build `sites` unit-modulus complex phase trajectories with a known ground-truth A(t) SHAPE and
    estimate A(t) with BOTH the UNBIASED (primary) and BIASED (v1, diagnostic) estimators — the exact
    PRIMARY pipeline, site-averaged.  Exercises the estimator end-to-end (this is what makes the
    calibration BIDIRECTIONAL, not a fitter-only smoke)."""
    rng = np.random.default_rng(seed)
    Z = np.empty((sites, n), dtype=np.complex64)
    for i in range(sites):
        if kind == "power":
            sigma = math.sqrt(max(alpha, 1e-6) / CAL_POWER_K)
            phi = _phase_psd(n, 1.0, sigma, rng)
        elif kind == "exp":
            phi = np.cumsum(rng.standard_normal(n)) * CAL_EXP_SIGMA
        elif kind == "stretched":
            phi = _phase_psd(n, 1.5, CAL_STRETCH_SIGMA, rng)
        elif kind == "logcorr":
            phi = _phase_psd(n, CAL_LOGCORR_PSD, CAL_LOGCORR_SIGMA, rng)
        elif kind == "crossover":
            phi = _phase_psd(n, 1.0, CAL_CROSS_SIGMA_P, rng) + np.cumsum(rng.standard_normal(n)) * CAL_CROSS_SIGMA_RW
        else:
            raise ValueError(kind)
        Z[i] = np.exp(1j * phi)
    return phase_two_time_acf_unbiased(Z), phase_two_time_acf_biased(Z)


def calibration_battery(verbose=True):
    """G2 (the sharpest guard).  Runs at rig start; HARD-GATES the verdict.  Bidirectional:
      (a) PASS  : ground-truth power laws (incl alpha=0.04) must certify POWER through the unbiased pipeline.
      (b) REJECT: exp / stretched / log-corrected / crossover must NOT certify POWER.
      (c) CLEAN : a short real spin-glass (generic-W) run must NOT certify POWER (false-positive check).
    Returns (passed, report).  On any failure the verdict run aborts with NO rows written."""
    sample_dt = SAMPLE_EVERY * DT
    rep = {"sample_dt": sample_dt, "power_pass": [], "reject": [], "spinglass": {}}
    if verbose:
        print("\n[G2] BIDIRECTIONAL CALIBRATION BATTERY (unbiased ACF /(N-t) + LOG-LAG split) — HARD GATE")

    # (a) PASS direction — ground-truth power laws must certify POWER *and RECOVER the exponent* ---
    pass_ok = True
    for al in CAL_ALPHAS:
        Cu, Cb = synth_phase_acf("power", alpha=al, seed=1000 + int(al * 1000))
        fu = fit_memory(Cu, sample_dt)
        fb = fit_memory(Cb, sample_dt)          # the OLD (biased) instrument, for the swap-demonstration
        a_fit = fu.get("alpha", float("nan"))
        acc = math.isfinite(a_fit) and abs(a_fit - al) <= CAL_ALPHA_TOL + CAL_ALPHA_RELTOL * al
        ok = (fu["token"] == "POWER") and acc
        pass_ok = pass_ok and ok
        rep["power_pass"].append({"alpha_true": al, "unbiased_token": fu["token"], "alpha_fit": fu.get("alpha"),
                                  "recovered_in_tol": bool(acc), "drift": fu.get("alpha_drift"),
                                  "curv_ratio": fu.get("curv_ratio_exp_over_pow"),
                                  "biased_token": fb["token"], "pass": bool(ok)})
        if verbose:
            print(f"    power alpha={al:.2f} -> unbiased {fu['token']:22s} "
                  f"(fit a={fu.get('alpha', float('nan')):.3f} drift={fu.get('alpha_drift', float('nan')):.2f} "
                  f"cr={fu.get('curv_ratio_exp_over_pow', float('nan')):.1f} rec={'Y' if acc else 'N'}) | "
                  f"biased {fb['token']:22s}  {'PASS' if ok else 'FAIL'}")

    # (b) REJECT direction — non-power-laws must NOT read as POWER (faithful phase decoys) ---
    rej_ok = True
    for kind in ("exp", "stretched", "logcorr", "crossover"):
        Cu, _Cb = synth_phase_acf(kind, seed=2000 + abs(hash(kind)) % 1000)
        fu = fit_memory(Cu, sample_dt)
        ok = (fu["token"] != "POWER")           # must be rejected
        rej_ok = rej_ok and ok
        rep["reject"].append({"kind": kind, "unbiased_token": fu["token"],
                              "drift": fu.get("alpha_drift"), "curv_ratio": fu.get("curv_ratio_exp_over_pow"),
                              "pass": bool(ok)})
        if verbose:
            print(f"    {kind:10s}      -> unbiased {fu['token']:40s} (must NOT be POWER)  "
                  f"{'PASS' if ok else 'FAIL'}")

    # (c) spin-glass control — a short REAL generic-W run must stay clean (no POWER)
    rng = np.random.default_rng(9999)
    W = generic_weights(CAL_SPINGLASS_N, rng)
    res = run_generic(W, CAL_SPINGLASS_BETA, seed=101, n_record=CAL_SPINGLASS_NREC, corr_sites=min(96, CAL_SPINGLASS_N))
    Csg = phase_two_time_acf_unbiased(res["Z"])
    fsg = fit_memory(Csg, sample_dt)
    sg_ok = (fsg["token"] != "POWER")
    rep["spinglass"] = {"beta": CAL_SPINGLASS_BETA, "N": CAL_SPINGLASS_N, "r_mean": res["r_mean"],
                        "token": fsg["token"], "pass": bool(sg_ok)}
    if verbose:
        print(f"    spin-glass(genericW,beta={CAL_SPINGLASS_BETA},N={CAL_SPINGLASS_N}) -> "
              f"{fsg['token']:22s} r={res['r_mean']:.3f}  (must NOT be POWER)  {'PASS' if sg_ok else 'FAIL'}")

    passed = bool(pass_ok and rej_ok and sg_ok)
    rep["passed"] = passed
    rep["power_pass_ok"] = bool(pass_ok)
    rep["reject_ok"] = bool(rej_ok)
    rep["spinglass_ok"] = bool(sg_ok)
    if verbose:
        print(f"  [G2] battery: power-pass={pass_ok} reject-nonpower={rej_ok} spinglass-clean={sg_ok} "
              f"=> {'PASS (verdict may proceed)' if passed else 'FAIL (verdict ABORTS, no rows)'}")
    return passed, rep


# ============================================================================
# ADJUDICATION — G5 memory tokens (CONFIRMED / MARGINAL-UNCERTIFIED / ORDINARY-POINT / NULL)
# ============================================================================
def _cell_label(c):
    """Per-cell regime label:
      POWER-MARGINAL      : shape POWER (certified) AND lambda_mem.marginal (the critical signature)
      MARGINAL-UNRESOLVED : marginal AND power-favoured (AIC) but shape NOT certified
      BULK                : not marginal (fast tau_e)
      OTHER               : marginal but not power-favoured / ambiguous."""
    fit = c.get("fit", {})
    tok = fit.get("token", "")
    marg = c.get("lambda_mem", {}).get("marginal", False)
    if tok == "POWER" and marg:
        return "POWER-MARGINAL"
    if marg and fit.get("power_favoured"):
        return "MARGINAL-UNRESOLVED"
    if not marg:
        return "BULK"
    return "OTHER"


def _longest_run(labels, member, require_power):
    best, i, n = 0, 0, len(labels)
    while i < n:
        if labels[i] in member:
            j = i; has_power = False
            while j < n and labels[j] in member:
                has_power = has_power or labels[j] == "POWER-MARGINAL"
                j += 1
            length = j - i
            if (not require_power or has_power) and length > best:
                best = length
            i = j
        else:
            i += 1
    return best


def adjudicate_memory(results):
    """Frozen memory tokens (G5): CONFIRMED / MARGINAL-UNCERTIFIED / ORDINARY-POINT / NULL."""
    v = {}
    for vehicle in ("lattice", "generic"):
        cells = results.get(vehicle, {}).get("cells", [])
        if not cells:
            continue
        by_beta = {}
        for c in cells:
            by_beta.setdefault(c["beta"], []).append(c)
        agg = []
        for beta in sorted(by_beta):
            labs = [_cell_label(c) for c in by_beta[beta]]
            npm = labs.count("POWER-MARGINAL"); nmu = labs.count("MARGINAL-UNRESOLVED")
            nseed = len(labs); need = math.ceil(2 * nseed / 3)
            if npm >= need:
                lab = "POWER-MARGINAL"
            elif (npm + nmu) >= need:
                lab = "MARGINAL-UNRESOLVED"
            elif labs.count("BULK") >= need:
                lab = "BULK"
            else:
                lab = "OTHER"
            agg.append({"beta": beta, "label": lab, "seed_labels": labs})
        labels = [a["label"] for a in agg]
        plateau_power = _longest_run(labels, ("POWER-MARGINAL", "MARGINAL-UNRESOLVED"), require_power=True)
        marg_window = _longest_run(labels, ("POWER-MARGINAL", "MARGINAL-UNRESOLVED"), require_power=False)
        n_power_marg = labels.count("POWER-MARGINAL")
        n_marg_unres = labels.count("MARGINAL-UNRESOLVED")
        low_beta_bulk = (labels[0] == "BULK") if labels else False
        v[vehicle] = {"per_beta": agg, "plateau_with_power_len": plateau_power,
                      "marginal_window_len": marg_window, "n_power_marginal_beta": n_power_marg,
                      "n_marginal_unresolved_beta": n_marg_unres, "low_beta_is_bulk": bool(low_beta_bulk)}

    latt = v.get("lattice", {})
    plateau = latt.get("plateau_with_power_len", 0)
    marg_win = latt.get("marginal_window_len", 0)
    n_pm = latt.get("n_power_marginal_beta", 0)
    low_bulk = latt.get("low_beta_is_bulk", False)

    confirmed = plateau >= PLATEAU_MIN_CELLS and low_bulk
    ordinary = (n_pm > 0) and plateau <= POINT_MAX_CELLS
    marginal_uncert = (n_pm == 0) and (marg_win >= PLATEAU_MIN_CELLS)   # G5 token
    if confirmed:
        token = "CONFIRMED (algebraic memory in a marginal critical PHASE)"
    elif ordinary:
        token = "ORDINARY-POINT (certified power-marginal only at a point, not a PHASE)"
    elif marginal_uncert:
        token = "MARGINAL-UNCERTIFIED (a marginal power-favoured PHASE whose scale-free SHAPE is not certified)"
    elif n_pm == 0 and marg_win == 0:
        token = "NULL (exponential/fast everywhere — the tension is a LAW)"
    else:
        token = "PARTIAL"
    v["MEMORY_VERDICT"] = token
    return v


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based) — reported by the smoke
# ============================================================================
def project_runtime():
    """Time a representative L=96 EM step and a generic-W step, then multiply by the FROZEN verdict
    step budget (memory lattice + generic + lyapunov + helicity FSS).  Honest projection, not a guess."""
    # --- micro-benchmark: L=96 lattice EM step cost ---
    PI, PJ, N = lattice_neighbors(96)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    nb = 120
    for _ in range(20):   # warm
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    t0 = time.time()
    for _ in range(nb):
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    sec_per_site_step = (time.time() - t0) / nb / N

    # --- generic-W step cost (dense O(N^2)) ---
    Wg = generic_weights(N_GENERIC, np.random.default_rng(1))
    th = np.random.default_rng(2).uniform(-math.pi, math.pi, N_GENERIC)
    for _ in range(5):
        g = grad_H_dense(th, Wg, 1.12); th = th - g * DT
    t0 = time.time()
    for _ in range(60):
        g = grad_H_dense(th, Wg, 1.12); th = th - g * DT
    sec_per_generic_step = (time.time() - t0) / 60

    # --- FROZEN step budgets ---
    # memory lattice: per (beta,seed): anneal + burn(beta) + N_RECORD*SAMPLE_EVERY ; cost ~ steps*N(=96^2)
    mem_site_steps = 0
    for beta in BETA_GRID:
        steps = N_ANNEAL + n_burn_beta(beta) + N_RECORD * SAMPLE_EVERY
        mem_site_steps += steps * (96 * 96)
    mem_site_steps *= len(SEEDS)
    # lyapunov: per (beta,seed): ~1.5 * 4000 steps of bond ops at N=96^2
    lyap_site_steps = len(BETA_GRID) * len(SEEDS) * int(1.5 * 4000) * (96 * 96)
    # helicity FSS: per (L,beta,seed): anneal + burn + N_HEL_SAMPLES*HEL_SAMPLE_EVERY ; cost ~ steps*L^2
    hel_site_steps = 0
    for L in HELICITY_L:
        for beta in HELICITY_BETA_GRID:
            steps = N_HEL_ANNEAL + n_burn_beta(beta, base=N_HEL_BURN_BASE) + N_HEL_SAMPLES * HEL_SAMPLE_EVERY
            hel_site_steps += steps * (L * L)
    hel_site_steps *= len(HELICITY_SEEDS)
    # generic memory grid: per (beta,seed): burn + N_RECORD*SAMPLE_EVERY dense steps
    gen_steps = 0
    for beta in BETA_GRID:
        gen_steps += n_burn_beta(beta) + N_RECORD * SAMPLE_EVERY
    gen_steps *= len(SEEDS)

    sec_lattice = (mem_site_steps + lyap_site_steps + hel_site_steps) * sec_per_site_step
    sec_generic = gen_steps * sec_per_generic_step
    total_sec = sec_lattice + sec_generic
    return {"sec_per_site_step": sec_per_site_step, "sec_per_generic_step": sec_per_generic_step,
            "mem_site_steps": int(mem_site_steps), "lyap_site_steps": int(lyap_site_steps),
            "hel_site_steps": int(hel_site_steps), "generic_steps": int(gen_steps),
            "projected_sec_lattice": float(sec_lattice), "projected_sec_generic": float(sec_generic),
            "projected_total_sec": float(total_sec), "projected_total_min": float(total_sec / 60.0)}


# ============================================================================
# SMOKE — machinery + calibration both-ways + lattice lock + helicity-sane + runtime projection
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    sample_dt = SAMPLE_EVERY * DT
    print("=" * 88)
    print("EDGE-MEMORY TEST V2 [SMOKE] — machinery + calibration battery (NOT the verdict)")
    print("=" * 88)

    # --- SMOKE G2: the calibration battery, both directions (the sharpest guard) ---
    battery_pass, battery = calibration_battery(verbose=True)
    out["calibration_battery"] = battery

    # --- SMOKE B: the 2D XY lattice patch PHASE-LOCKS below the edge (tiny-lattice lock) ---
    print("\n[B] TINY-LATTICE LOCK (16x16 torus): order parameter r vs beta (cold=high beta should lock):")
    L = 16
    lock = {}
    for beta in (0.20, 0.63662, 2.00):
        res = run_lattice(L, beta, seed=101, n_record=3000, n_anneal=2000)
        lock[f"{beta:.5f}"] = {"r_mean": res["r_mean"], "r_std": res["r_std"]}
        print(f"    beta={beta:.5f}: r_mean={res['r_mean']:.3f} +/- {res['r_std']:.3f}")
    r_cold = lock["2.00000"]["r_mean"]; r_hot = lock["0.20000"]["r_mean"]
    lock_pass = r_cold > 0.6 and r_cold > 2.0 * r_hot
    out["lattice_lock_smoke"] = lock
    print(f"    -> r_cold={r_cold:.3f} > 0.6 AND > 2x r_hot={r_hot:.3f} : {'PASS' if lock_pass else 'FAIL'}")

    # --- SMOKE G3: the K-reduced helicity estimator is sane at small L ---
    print("\n[G3] HELICITY estimator sane at small L (24x24): beta*Upsilon should rise through 2/pi:")
    hcheck = {}
    for beta in (0.50, 1.00, 1.60):
        h = run_helicity_cell(24, beta, seed=101, n_anneal=3000, n_burn=6000, n_samples=600, sample_every=8)
        hcheck[f"{beta:.2f}"] = {"beta_upsilon": h["beta_upsilon"], "upsilon_tilde": h["upsilon_tilde"],
                                 "r_mean": h["r_mean"]}
        print(f"    beta={beta:.2f}: Upsilon~={h['upsilon_tilde']:+.4f}  beta*Upsilon={h['beta_upsilon']:+.4f} "
              f"(target 2/pi={JUMP_TARGET:.4f})  r={h['r_mean']:.3f}")
    g_lo = hcheck["0.50"]["beta_upsilon"]; g_hi = hcheck["1.60"]["beta_upsilon"]
    # sane: disordered ~0 & below 2/pi; ordered above 2/pi; monotone increasing across the three
    hel_sane = (g_lo < JUMP_TARGET < g_hi) and (g_lo < hcheck["1.00"]["beta_upsilon"] < g_hi)
    out["helicity_sane_smoke"] = {"points": hcheck, "sane": bool(hel_sane)}
    print(f"    -> beta*Upsilon rises through 2/pi (disordered<2/pi<ordered, monotone): "
          f"{'PASS' if hel_sane else 'FAIL'}")

    # --- SMOKE C: end-to-end memory machinery on one short lattice run (unbiased A(t)) ---
    print("\n[C] END-TO-END memory machinery on one short lattice run (edge region beta=1.30):")
    res = run_lattice(24, 1.30, seed=101, n_record=8000, n_anneal=4000)
    Cu = phase_two_time_acf_unbiased(res["Z"])
    Cb = phase_two_time_acf_biased(res["Z"])
    fit_u = fit_memory(Cu, sample_dt, t_hi_time=fss_cap_time(24, 1.30))
    fit_b = fit_memory(Cb, sample_dt, t_hi_time=fss_cap_time(24, 1.30))
    lm = lambda_mem(Cu, sample_dt)
    print(f"    unbiased A(t) token={fit_u['token']}  (alpha={fit_u.get('alpha', float('nan')):.3f} "
          f"drift={fit_u.get('alpha_drift', float('nan')):.2f})  [biased token={fit_b['token']}]")
    print(f"    lambda_mem: tau_e={lm['tau_e_time']:.2f} marginal={lm['marginal']} bulk={lm['bulk']} "
          f"(short L=24 run — NOT a verdict)")
    machinery_pass = (math.isfinite(lm["tau_e_time"]) and isinstance(fit_u.get("token"), str))
    out["machinery_smoke"] = {"unbiased_fit": fit_u, "biased_fit": fit_b, "lambda_mem": lm,
                              "pass": bool(machinery_pass)}

    # --- SMOKE D: honest runtime projection for the frozen verdict grid ---
    print("\n[D] RUNTIME PROJECTION (micro-benchmark x frozen verdict step budget):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/site-step(L=96)={proj['sec_per_site_step']:.2e}  sec/generic-step={proj['sec_per_generic_step']:.2e}")
    print(f"    projected verdict runtime ~ {proj['projected_total_min']:.1f} min "
          f"(lattice {proj['projected_sec_lattice']/60:.1f} + generic {proj['projected_sec_generic']/60:.1f})")

    # --- gate self-check (informational) ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    out["smoke_pass"] = bool(battery_pass and lock_pass and hel_sane and machinery_pass)
    out["battery_pass"] = bool(battery_pass)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 88)
    print(f"SMOKE SUMMARY: G2-battery={battery_pass} lattice_lock={lock_pass} helicity_sane={hel_sane} "
          f"machinery={machinery_pass}  =>  {'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed AND the G2 battery passing at run start.")
    print("=" * 88)
    with open(os.path.join(here, "edge_memory_v2_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def frozen_constants():
    return {"DT": DT, "K_BKT_import_ROLE": "renormalized universal jump (NOT bare coupling)",
            "K_BKT": K_BKT, "beta_BKT_lattice_ref": BETA_BKT_LATTICE_REF, "D_fixed": D_FIXED,
            "sample_every": SAMPLE_EVERY, "n_record": N_RECORD, "n_corr_sites": N_CORR_SITES,
            "n_anneal": N_ANNEAL, "k_anneal_start": K_ANNEAL_START, "n_burn_base": N_BURN_BASE,
            "burn_beta_mult_cap": BURN_BETA_MULT_CAP, "fit_max_frac": FIT_MAX_FRAC,
            "min_decades": MIN_DECADES, "daic_min": DAIC_MIN, "pow_r2_min": POW_R2_MIN,
            "exp_r2_min": EXP_R2_MIN, "alpha_drift_max": ALPHA_DRIFT_MAX, "curv_ratio_min": CURV_RATIO_MIN,
            "alpha_band": ALPHA_BAND, "tau_marg_time": TAU_MARG_TIME, "tau_bulk_time": TAU_BULK_TIME,
            "plateau_min_cells": PLATEAU_MIN_CELLS, "point_max_cells": POINT_MAX_CELLS,
            "beta_grid": BETA_GRID, "L_lattice": L_LATTICE, "N_generic": N_GENERIC, "seeds": SEEDS,
            "helicity_L": HELICITY_L, "helicity_beta_grid": HELICITY_BETA_GRID,
            "helicity_seeds": HELICITY_SEEDS, "n_hel_anneal": N_HEL_ANNEAL,
            "n_hel_burn_base": N_HEL_BURN_BASE, "n_hel_samples": N_HEL_SAMPLES,
            "hel_sample_every": HEL_SAMPLE_EVERY, "jump_target_2overpi": JUMP_TARGET, "jump_tol": JUMP_TOL,
            "cal_alphas": CAL_ALPHAS, "cal_sites": CAL_SITES, "cal_spinglass_nrec": CAL_SPINGLASS_NREC,
            "cal_power_k": CAL_POWER_K, "cal_alpha_tol": CAL_ALPHA_TOL, "cal_alpha_reltol": CAL_ALPHA_RELTOL,
            "cal_generator": "faithful unit-modulus phase processes (1/f power; RW exp; 1/f^1.5 stretched; "
                             "1/f^1.18 logcorr; 1/f+RW crossover)",
            "drift_split": "LOG-LAG (equal decades per half)"}


# ============================================================================
# VERDICT RUN (GATED — prereg committed BEFORE launch AND the G2 battery passes)
# ============================================================================
def prereg_committed():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


def run_verdict():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 88)
    print("EDGE-MEMORY TEST V2 [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 88)

    # --- G2 HARD GATE: the calibration battery must pass BEFORE any row is computed ---
    battery_pass, battery = calibration_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (G2): the bidirectional calibration battery FAILED — the unbiased "
                 "estimator is not certified in both directions; NO rows written.")

    sample_dt = SAMPLE_EVERY * DT
    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "sample_dt": sample_dt,
               "calibration_battery": battery, "lattice": {"cells": []}, "generic": {"cells": []},
               "helicity": {"cells": []}}

    # --- (i) MEMORY: lattice patch across the frozen beta grid, all seeds (G4 annealed) ---
    for beta in BETA_GRID:
        for seed in SEEDS:
            res = run_lattice(L_LATTICE, beta, seed)
            Cu = phase_two_time_acf_unbiased(res["Z"])     # PRIMARY A(t) (unbiased)
            Cb = phase_two_time_acf_biased(res["Z"])       # diagnostic (biased) token
            fit_u = fit_memory(Cu, sample_dt, t_hi_time=fss_cap_time(L_LATTICE, beta))
            fit_b = fit_memory(Cb, sample_dt, t_hi_time=fss_cap_time(L_LATTICE, beta))
            lm = lambda_mem(Cu, sample_dt)
            ly = lyapunov_lattice(L_LATTICE, beta, seed)
            C_r = autocorr_unbiased_scalar(res["r_series"])
            fit_r = fit_memory(C_r, sample_dt)
            cell = {"vehicle": "lattice", "beta": beta, "seed": seed,
                    "r_mean": res["r_mean"], "r_std": res["r_std"],
                    "fit": fit_u, "fit_biased_token": fit_b["token"], "lambda_mem": lm,
                    "lambda_lyap": ly, "secondary_r_fit": fit_r["token"]}
            results["lattice"]["cells"].append(cell)
            print(f"  [lattice] beta={beta:.5f} seed{seed}: r={res['r_mean']:.3f} "
                  f"fit={fit_u['token']:24s} [biased={fit_b['token']:16s}] "
                  f"tau_e={lm['tau_e_time']:.2f} marg={int(lm['marginal'])} lyap={ly['lambda_lyap']:+.3f}")

    # --- (ii) generic-W spin-glass control (NOT BKT — the ordinary-point / false-positive control) ---
    for seed in SEEDS:
        W = generic_weights(N_GENERIC, np.random.default_rng(seed))
        for beta in BETA_GRID:
            res = run_generic(W, beta, seed)
            Cu = phase_two_time_acf_unbiased(res["Z"])
            fit_u = fit_memory(Cu, sample_dt)
            lm = lambda_mem(Cu, sample_dt)
            cell = {"vehicle": "generic", "beta": beta, "seed": seed,
                    "r_mean": res["r_mean"], "r_std": res["r_std"], "fit": fit_u, "lambda_mem": lm}
            results["generic"]["cells"].append(cell)
            print(f"  [generic] beta={beta:.5f} seed{seed}: r={res['r_mean']:.3f} "
                  f"fit={fit_u['token']:24s} tau_e={lm['tau_e_time']:.2f} marg={int(lm['marginal'])}")

    # --- (iii) HELICITY / UNIVERSAL JUMP — Weber-Minnhagen multi-size (G3) ---
    for L in HELICITY_L:
        for beta in HELICITY_BETA_GRID:
            for seed in HELICITY_SEEDS:
                h = run_helicity_cell(L, beta, seed)
                results["helicity"]["cells"].append(h)
                print(f"  [helicity] L={L:3d} beta={beta:.3f} seed{seed}: "
                      f"Upsilon~={h['upsilon_tilde']:+.4f} beta*Upsilon={h['beta_upsilon']:+.4f} "
                      f"r={h['r_mean']:.3f}")

    # --- r-monotonicity sanity gate (G4), reported per seed on the ordered side ---
    mono_flags = []
    for seed in SEEDS:
        rs = [(c["beta"], c["r_mean"]) for c in results["lattice"]["cells"]
              if c["seed"] == seed and c["beta"] >= BETA_BKT_LATTICE_REF]
        rs.sort()
        for i in range(1, len(rs)):
            if rs[i][1] < rs[i - 1][1] - 0.02:
                mono_flags.append({"seed": seed, "beta": rs[i][0], "r": rs[i][1], "prev_r": rs[i - 1][1]})
    results["r_monotonicity_flags"] = mono_flags

    mem_v = adjudicate_memory(results)
    jump_v = adjudicate_jump(results["helicity"])
    results["memory_verdict"] = mem_v
    results["jump_verdict"] = jump_v
    results["VERDICT"] = {"MEMORY (Column A)": mem_v["MEMORY_VERDICT"],
                          "JUMP/tau* (Column B)": jump_v["JUMP_VERDICT"]}
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 88)
    print("FROZEN VERDICT  —  MEMORY (Column A):", mem_v["MEMORY_VERDICT"])
    print("FROZEN VERDICT  —  JUMP/tau* (Column B):", jump_v["JUMP_VERDICT"],
          f"[beta_c(inf)~{jump_v.get('beta_c_inf')}, g_cross(largest pair)={jump_v.get('g_cross_largest_pair')}]")
    print("=" * 88)
    with open(os.path.join(here, "edge_memory_v2_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + calibration (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()

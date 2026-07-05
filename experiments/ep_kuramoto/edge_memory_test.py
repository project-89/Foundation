#!/usr/bin/env python3
"""
THE EDGE-MEMORY TEST — is memory ALGEBRAIC (power-law, marginal) at the BKT edge and
through the quasi-ordered critical PHASE, vs EXPONENTIAL (gapped) in the bulks?  (2026-07-04)

Implements the FROZEN pre-registration docs/EDGE_MEMORY_PREREG_2026-07-04.md (§1-4 frozen;
the verdict run is GATED on that file being git-committed BEFORE launch). This is the LAST
untested regime for the memory-law arc: CRITICALITY. The three prior nulls all probed BULK
phases —
    BASIN_CREDIT_T   (T>0 basin credit)    : no Goldilocks, NULL
    OMEGA_VEHICLE    (omega on generic W)   : PINNED->CHAOS, NULL-by-chaos
    (SU2/skyrmion)   (static topology)      : energetic, family-resemblance only
— none sat the vehicle AT the edge. Here we tune to the edge two ways, both-way honest:

  (i)  PRIMARY — a 2D XY lattice patch on a torus, uniform W>0, beta = K/D swept through
       2/pi. This is the HONEST BKT geometry (BKT is DEFINED on the 2D XY model). Prediction:
       through the quasi-ordered critical PHASE (the whole low-noise/QLRO side) memory C(t)
       is POWER-LAW and the memory-decay lambda_mem sits ~0 (marginal) across a WINDOW, while
       the disordered bulk is EXPONENTIAL with |lambda_mem| >> 0.  Distinguishing a marginal
       PHASE (BKT) from a marginal POINT (ordinary transition) is the sharpest signature.

  (ii) SECONDARY — the generic dense random-sign (spin-glass-class) vehicle graph at its OWN
       synchronization edge. A DIFFERENT transition (mean-field/frustrated, NOT BKT — NAMED).
       Expected to show the ORDINARY-POINT control: marginal only AT beta_c, exponential
       either side. The CONTRAST lattice-PHASE vs generic-POINT is the test.

HONEST LABELS (mandatory): STANDARD / DERIVED / EMPIRICAL / DESIGN-CHOICE / CONJECTURAL.
Never round up. A NULL is a result.  K_BKT = 2/pi is the PROGRAM IMPORT — this test does NOT
derive 2/pi from nothing; it asks whether the memory-law criticality signatures appear where
the import puts the edge. The mean-field import beta_MF = 2/pi and the true 2D-XY lattice BKT
beta_BKT^latt ~ 1.12 are DIFFERENT numbers (mean-field overestimates T_c); the rig reports the
lattice's OWN measured edge and where 2/pi falls relative to it — same-word guard on
"edge" (mean-field connectivity != lattice geometry).

SAME-WORD GUARD (paramount, burned 3x — holonomy=backprop, skyrmion=energetic, omega=chaos):
  * "power law" is VOID unless the EXPONENTIAL fit FAILS by systematic residual curvature
    (not merely fits slightly worse) AND the power-law slope is decade-stable. A lazy log-log
    line is not a power law.  (fitter §MODEL COMPARISON, frozen rule)
  * "chaos" (lambda_lyap > 0) does NOT exist in this relaxational (no-omega) gradient flow —
    gradient descent has no positive Lyapunov. The two lattice bulks are deep-ordered-stiff
    and disordered-gapped, BOTH fast-memory. The lambda>0 chaos bulk is the OMEGA-restored
    phenomenon (OMEGA_VEHICLE_TEST); lambda_lyap here is a stiffness/gap diagnostic, reported
    but NOT the marginality axis. Marginality is carried by lambda_mem (the memory-decay rate).

Run:  python3 edge_memory_test.py --smoke      # machinery proof (fitter + lattice lock), fast
      python3 edge_memory_test.py --run --confirm-verdict   # GATED verdict grid (prereg committed)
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
# FROZEN CONSTANTS (prereg §3.0)
# ============================================================================
DT = 0.01                      # Euler-Maruyama step (matches sigma_dot_instrument convention)
K_BKT = 2.0 / math.pi          # 0.63662  — the PROGRAM IMPORT (mean-field von-Mises edge)
BETA_BKT_LATTICE_REF = 1.12    # DERIVED-STANDARD ref: 2D XY T_BKT ~ 0.893 J => (J/T)_c ~ 1.12
                               # (Hasenbusch 2005). Reported for comparison; lattice edge is MEASURED.

# Noise convention: dtheta = -gradU * dt + sqrt(2 D dt) * xi   (D == temperature T).
# Single control beta = K / D. We FIX D = 1 and set K = beta (so beta = K directly).
D_FIXED = 1.0

# --- observable sampling (frozen) ---
SAMPLE_EVERY = 5               # record the observable every 5 EM steps
N_BURN = 40_000                # burn-in EM steps before recording (equilibration)
N_RECORD = 40_000              # number of recorded samples (=> 200k measurement steps)
N_CORR_SITES = 256             # subset of sites whose e^{i theta} trajectory is stored for A(t)
# => C(t)=A(t) is defined on lags 1..N_RECORD in units of (SAMPLE_EVERY*DT) = 0.05 time.
#
# PRIMARY observable (frozen): the single-site TWO-TIME phase autocorrelation, measured in the
# GLOBAL-PHASE-SUBTRACTED (co-rotating) frame:
#   phi_i(t) = theta_i(t) - theta_bar(t),  theta_bar = arg( sum_j e^{i theta_j} )
#   A(t) = < cos( phi_i(t0+t) - phi_i(t0) ) >   averaged over sites i and origins t0.
# This is the textbook BKT dynamical order parameter: in the quasi-ordered (QLRO) critical phase
# A(t) ~ t^{-eta/2} (ALGEBRAIC, eta = D/(2 pi K) varies continuously through the phase); above
# T_BKT vortices give A(t) ~ exp(-t/tau) (EXPONENTIAL). Rotation-invariant (a phase DIFFERENCE).
# WHY SUBTRACT theta_bar (frozen DESIGN-CHOICE, same-word/zero-mode guard): the global rotation is
# a Goldstone zero mode that DIFFUSES (Var ~ 2Dt/N) => an un-subtracted single-site A(t) carries a
# spurious slow EXPONENTIAL envelope exp(-Dt/N) that dominates the tail and MASKS the algebraic
# spin-wave decay (measured: un-subtracted QLRO A(t) reads exp-favoured despite a stable alpha).
# Removing the k=0 mode isolates the spin-wave (relative-phase) memory the edge-theory is about —
# the same relative-phase discipline used elsewhere in the program. The un-subtracted global order
# parameter r (whose finite-size fluctuation is ONE slow soft mode = a spurious exponential even in
# the critical phase) is the SECONDARY corroborating observable, reported not adjudicated.

# --- C(t) fit window (frozen): head-skip past the microscopic transient, cap before the
#     finite-size plateau, require >= 2 decades of positive decreasing envelope for a POWER claim ---
LAG_LO = 1                     # absolute first lag
T_LO_SKIP_TIME = 0.5           # FROZEN: skip the microscopic (ballistic) head; fit the ASYMPTOTIC
                               # tail from t >= 0.5 time-units (10 samples). Standard critical-
                               # dynamics practice: the scale-free exponent lives in the tail.
C_FLOOR = 1e-3                 # stop the window where C first falls to the noise floor
FSS_TAIL_FRAC = 0.02           # FROZEN lattice cap: fit t <= FSS_TAIL_FRAC * L^2 / K — the algebraic
                               # spin-wave window sits BELOW the finite-size relaxation time
                               # t_FSS ~ L^2/(K (2pi)^2); fitting past it hits the L-dependent
                               # QLRO plateau (~L^{-eta}) and flattens the slope. (honest gap: needs
                               # L large enough that [T_LO_SKIP, FSS cap] spans >= 2 decades; L ~ 96
                               # at K~2. If too small the cell returns AMBIGUOUS(insufficient-range).)
MIN_DECADES = 2.0             # require >= 2 decades of lag span for a POWER (scale-free) verdict

# --- model-comparison rule (frozen, PARAMOUNT anti-mirage guard) ---
# Teeth (all n-robust; the task's demand = "the EXPONENTIAL fit must FAIL, not just the power fit
# pass"):  (1) power decisively better by AIC;  (2) power fits well (r2);  (3) the power slope is
# DECADE-STABLE (a scale-free law has the SAME log-log slope in the first vs last half — this is
# what kills a stretched-exponential / crossover / lazy-log-log mirage, whose slope steepens);
# (4) the EXPONENTIAL fit FAILS by systematic residual CURVATURE, quantified as the ratio of the
# quadratic-bow of the exp residuals to that of the power residuals (exp bows >> power = exp is the
# WRONG shape). The absolute Wald-Wolfowitz runs-z is REPORTED (diagnostic) but NOT gated: with
# thousands of lag points runs-z ~ sqrt(n) for any tiny systematic deviation, so an absolute
# |z|<3 "structureless" cut is unachievable and inappropriate — curvature-RATIO is the n-robust form.
DAIC_MIN = 10.0                # AIC_exp - AIC_pow >= 10 => power decisively better (Burnham-Anderson)
POW_R2_MIN = 0.98              # power-law log-log R^2 floor
EXP_R2_MIN = 0.98              # exponential semilog R^2 floor
ALPHA_DRIFT_MAX = 0.25         # |alpha_1sthalf - alpha_2ndhalf|/alpha_full <= 0.25 (decade-stable, anti-mirage)
CURV_RATIO_MIN = 3.0           # exp-residual bow >= 3x power-residual bow => exp is the wrong shape (exp FAILS)
ALPHA_BAND = (0.01, 2.0)       # physical power-law exponent band (QLRO alpha=eta/2 can be ~0.03)
RUNS_Z_CRIT = 3.0              # reported only (see note above)

# --- lambda_mem marginality (frozen) : tau_e = lag where C first <= 1/e, in TIME units ---
TAU_MARG_TIME = 5.0            # tau_e >= 5.0 time-units => MARGINAL (slow, algebraic memory)
TAU_BULK_TIME = 0.5            # tau_e <= 0.5 => BULK (fast, gapped memory)
# (marginal window = a contiguous run of MARGINAL beta cells; BKT predicts a WIDE plateau.)

# --- lambda_lyap (Benettin FTLE, stiffness/gap diagnostic) ---
LYAP_RENORM_EVERY = 10         # renormalize the tangent every 10 EM steps
LYAP_CHAOS = 0.02              # lambda_lyap > +0.02 would be "chaos" — NOT expected in gradient flow

# --- marginal-window verdict thresholds (frozen) ---
PLATEAU_MIN_CELLS = 3          # >= 3 contiguous MARGINAL beta cells (incl. an edge-region cell) = PHASE
POINT_MAX_CELLS = 1            # marginal at <= 1 isolated cell = ORDINARY POINT

# --- frozen beta grid (brackets disorder < 2/pi < lattice-BKT < deep QLRO) ---
BETA_GRID = [0.20, 0.35, 0.50, 0.63662, 0.80, 1.00, 1.12, 1.30, 1.60, 2.00, 3.00]

# --- vehicle sizes ---
L_LATTICE = 96                 # verdict: 96x96 torus = 9216 oscillators. Large L is REQUIRED so the
                               # algebraic window [T_LO_SKIP, FSS cap] spans >= 2 decades across the
                               # QLRO phase (at L=64 only beta~1.1-1.5 resolves; L~96 widens it — the
                               # honest-gap FSS requirement above). Verdict is a ~1-2 h offline run.
N_GENERIC = 256                # verdict: generic-W dense graph size (spin-glass control)
SEEDS = [42, 43, 44]

PREREG = "docs/EDGE_MEMORY_PREREG_2026-07-04.md"


# ============================================================================
# VEHICLE (i) — 2D XY LATTICE PATCH ON A TORUS (the honest BKT geometry)
# ============================================================================
def lattice_neighbors(L):
    """4-nearest-neighbour bond list on an L x L periodic torus (each undirected bond once)."""
    idx = lambda r, c: (r % L) * L + c % L
    bonds = []
    for r in range(L):
        for c in range(L):
            i = idx(r, c)
            bonds.append((i, idx(r, c + 1)))   # right
            bonds.append((i, idx(r + 1, c)))   # down
    return np.array([b[0] for b in bonds]), np.array([b[1] for b in bonds]), L * L


# ============================================================================
# VEHICLE (ii) — GENERIC DENSE RANDOM-SIGN W  (spin-glass class, NOT BKT — NAMED)
# ============================================================================
def generic_weights(n, rng):
    """Dense symmetric random-sign coupling (same class as ep_vehicle.make_weights):
    A ~ N(0, 1/n); W = (A+A^T)/sqrt(2); zero diagonal. Frustrated => mean-field/spin-glass
    synchronization, a DIFFERENT transition from BKT (label it)."""
    A = rng.normal(0.0, 1.0 / math.sqrt(n), size=(n, n))
    W = (A + A.T) / math.sqrt(2.0)
    np.fill_diagonal(W, 0.0)
    return W


# ============================================================================
# PHYSICS — noisy Kuramoto / stochastic XY (overdamped Langevin, EM)
# ============================================================================
def grad_H_bonds(theta, PI, PJ, N, K):
    """gradient of H = -K sum_bonds cos(th_i - th_j) on a bond list (uniform K).
    dH/dth_i = K sum_{j~i} sin(th_i - th_j)."""
    d = theta[PI] - theta[PJ]
    s = K * np.sin(d)
    g = np.zeros(N)
    np.add.at(g, PI, s)
    np.add.at(g, PJ, -s)
    return g


def grad_H_dense(theta, W, K):
    """gradient for a dense weight matrix W (generic vehicle): dH/dth_i = K sum_j W_ij sin(th_i-th_j)."""
    c, s = np.cos(theta), np.sin(theta)
    return K * (s * (W @ c) - c * (W @ s))


def bond_energy(theta, PI, PJ):
    """mean cos(dtheta) over bonds (rotation-invariant local-structure observable)."""
    return float(np.mean(np.cos(theta[PI] - theta[PJ])))


def run_lattice(L, beta, seed, n_burn, n_record, sample_every, dt=DT, corr_sites=N_CORR_SITES):
    """Overdamped noisy XY on an L x L torus at coupling K=beta, noise D=1. Stores the complex
    e^{i theta} trajectory for a fixed random subset of `corr_sites` sites (for the PRIMARY
    two-time phase autocorrelation A(t)) plus the scalar r / energy series (SECONDARY)."""
    PI, PJ, N = lattice_neighbors(L)
    K = beta
    D = D_FIXED
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D * dt)
    sites = np.sort(rng.choice(N, size=min(corr_sites, N), replace=False))

    for _ in range(n_burn):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)

    Z = np.empty((len(sites), n_record), dtype=np.complex64)   # e^{i theta} on the subset
    r_ser = np.empty(n_record)
    e_ser = np.empty(n_record)
    step, ri = 0, 0
    while ri < n_record:
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            m = np.mean(np.exp(1j * theta))
            u = m / abs(m) if abs(m) > 1e-12 else 1.0 + 0j     # unit global phase
            Z[:, ri] = np.exp(1j * theta[sites]) * np.conj(u)  # co-rotating (k=0 removed)
            r_ser[ri] = abs(m)
            e_ser[ri] = bond_energy(theta, PI, PJ)
            ri += 1
    return {"N": N, "K": K, "D": D, "Z": Z, "r_series": r_ser, "e_series": e_ser,
            "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser))}


def run_generic(W, beta, seed, n_burn, n_record, sample_every, dt=DT, corr_sites=N_CORR_SITES):
    N = W.shape[0]
    K = beta
    D = D_FIXED
    rng = np.random.default_rng(seed + 900)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    # step size guard for dense W (spectral scale): keep dt*K*|W|_row < ~0.9
    row = float(np.max(np.sum(np.abs(W), axis=1)))
    dt_eff = min(dt, 0.9 / (K * row + 1e-9))
    noise = math.sqrt(2.0 * D * dt_eff)
    sites = np.sort(rng.choice(N, size=min(corr_sites, N), replace=False))
    for _ in range(n_burn):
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
    return {"N": N, "K": K, "D": D, "dt_eff": dt_eff, "Z": Z, "r_series": r_ser,
            "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser))}


def fss_cap_time(L, K):
    """Frozen lattice fit-window cap: the algebraic spin-wave window ends at the finite-size
    relaxation time t_FSS ~ L^2/(K (2pi)^2); fit BELOW it. t_hi = FSS_TAIL_FRAC * L^2 / K."""
    return FSS_TAIL_FRAC * L * L / max(K, 1e-9)


def phase_two_time_acf(Z):
    """PRIMARY observable A(t) = < cos(theta_i(t0+t) - theta_i(t0)) >_{i,t0}, from the stored
    complex trajectory Z (n_sites x n_record, Z=e^{i theta}). Per-site complex autocorrelation
    (FFT), real part, averaged over sites, normalized A(0)=1. Biased estimator (acf/acf[0])."""
    ns, n = Z.shape
    nf = 1 << (2 * n - 1).bit_length()
    acc = np.zeros(n)
    for i in range(ns):
        f = np.fft.fft(Z[i].astype(np.complex128), nf)
        ac = np.fft.ifft(f * np.conj(f))[:n].real
        acc += ac
    acc /= ns
    return acc / acc[0]


# ============================================================================
# C(t) — stationary autocorrelation of an observable's fluctuation
# ============================================================================
def autocorrelation(x):
    """Normalized biased autocorrelation C(t), C(0)=1, via FFT. Positive lags only."""
    x = np.asarray(x, float)
    x = x - x.mean()
    n = len(x)
    if np.allclose(x, 0.0):
        return np.zeros(n)
    nf = 1 << (2 * n - 1).bit_length()
    f = np.fft.rfft(x, nf)
    acf = np.fft.irfft(f * np.conj(f), nf)[:n]
    return acf / acf[0]


# ============================================================================
# THE FROZEN FITTER — exp vs power-law model comparison + anti-mirage guard
# ============================================================================
def _ols_loglin(t, logc):
    """log C = a + b t  (exponential). Returns (a, b, rss, r2, resid)."""
    A = np.vstack([np.ones_like(t), t]).T
    coef, *_ = np.linalg.lstsq(A, logc, rcond=None)
    pred = A @ coef
    resid = logc - pred
    rss = float(resid @ resid)
    ss = float(((logc - logc.mean()) ** 2).sum())
    r2 = 1.0 - rss / ss if ss > 0 else 0.0
    return coef[0], coef[1], rss, r2, resid


def _ols_loglog(logt, logc):
    """log C = a + b log t  (power law, alpha = -b). Returns (a, b, rss, r2, resid)."""
    A = np.vstack([np.ones_like(logt), logt]).T
    coef, *_ = np.linalg.lstsq(A, logc, rcond=None)
    pred = A @ coef
    resid = logc - pred
    rss = float(resid @ resid)
    ss = float(((logc - logc.mean()) ** 2).sum())
    r2 = 1.0 - rss / ss if ss > 0 else 0.0
    return coef[0], coef[1], rss, r2, resid


def _runs_z(resid):
    """Wald-Wolfowitz runs test on residual signs. z << 0 => too few runs => systematic
    curvature (the fit has the WRONG functional shape). Structureless resid => z ~ 0."""
    s = np.sign(resid)
    s = s[s != 0]
    n = len(s)
    if n < 8:
        return 0.0
    n1 = int(np.sum(s > 0))
    n2 = n - n1
    if n1 == 0 or n2 == 0:
        return -float(n)  # all one sign = maximal systematic misfit
    runs = 1 + int(np.sum(s[1:] != s[:-1]))
    mu = 2.0 * n1 * n2 / n + 1.0
    var = 2.0 * n1 * n2 * (2.0 * n1 * n2 - n) / (n * n * (n - 1.0))
    if var <= 0:
        return 0.0
    return (runs - mu) / math.sqrt(var)


def _aic(rss, n, k=2):
    """Gaussian-residual AIC (up to a shared constant): n*ln(rss/n) + 2k."""
    if rss <= 0 or n <= 0:
        return -1e18
    return n * math.log(rss / n) + 2.0 * k


def _bow(x, resid):
    """Systematic-curvature magnitude of a fit's residuals: |quadratic coefficient| of resid vs
    the normalized abscissa. Large = the residuals bow = the model is the WRONG functional shape.
    n-robust (unlike the runs test)."""
    x = np.asarray(x, float)
    xn = (x - x.mean()) / (x.std() + 1e-12)
    try:
        c2, c1, c0 = np.polyfit(xn, resid, 2)
    except Exception:  # noqa: BLE001
        return 0.0
    return abs(float(c2))


def fit_memory(C, sample_dt, t_lo_time=T_LO_SKIP_TIME, t_hi_time=None):
    """FROZEN model-comparison of C(t): exponential vs power-law, with the anti-mirage guard.
    C is the autocorrelation (index = lag in samples). sample_dt = SAMPLE_EVERY*DT (time/sample).
    Fit window: [t_lo_time, t_hi_time] (head-skip past the microscopic transient; optional cap
    before the finite-size plateau). Returns token POWER / EXPONENTIAL / AMBIGUOUS(<reason>)."""
    n = len(C)
    # --- build the positive, monotone-decreasing fit window ---
    lo = max(LAG_LO, int(round(t_lo_time / sample_dt)))
    hi = lo
    while hi + 1 < n and C[hi + 1] > C_FLOOR:
        hi += 1
    if t_hi_time is not None:
        hi = min(hi, int(round(t_hi_time / sample_dt)))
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
    tau_exp = (-1.0 / b_e) * 1.0 if b_e < 0 else float("inf")  # in TIME units

    daic = _aic(rss_e, len(idx)) - _aic(rss_p, len(idx))       # >0 favours power
    z_exp = _runs_z(res_e)                                     # reported only (n-sensitive)
    z_pow = _runs_z(res_p)
    bow_exp = _bow(t, res_e)                                   # systematic curvature of each fit
    bow_pow = _bow(logt, res_p)
    curv_ratio = bow_exp / (bow_pow + 1e-12)                   # >1 => exp is the worse shape

    # decade-stability of the power-law slope (split the window in half in log-lag)
    half = len(idx) // 2
    _, b_p1, _, _, _ = _ols_loglog(logt[:half], logc[:half])
    _, b_p2, _, _, _ = _ols_loglog(logt[half:], logc[half:])
    a1, a2 = -b_p1, -b_p2
    drift = abs(a1 - a2) / abs(alpha) if abs(alpha) > 1e-9 else float("inf")
    power_favoured = bool(daic >= DAIC_MIN)                    # AIC decisively prefers power

    out = {"lo": int(idx[0]), "hi": int(idx[-1]), "n_points": int(len(idx)),
           "decades": float(decades), "tau_exp_time": float(tau_exp),
           "alpha": float(alpha), "alpha_firsthalf": float(a1), "alpha_lasthalf": float(a2),
           "alpha_drift": float(drift), "delta_aic_exp_minus_pow": float(daic),
           "r2_exp": float(r2_e), "r2_pow": float(r2_p),
           "bow_exp": float(bow_exp), "bow_pow": float(bow_pow), "curv_ratio_exp_over_pow": float(curv_ratio),
           "runs_z_exp": float(z_exp), "runs_z_pow": float(z_pow),
           "power_favoured": power_favoured}

    # POWER: decisive AIC + >=2 decades + power fits well + DECADE-STABLE slope in band + the
    #        EXPONENTIAL FAILS by systematic curvature (bow ratio). The 2-decade floor gates ONLY
    #        the scale-free (POWER) claim; a fast exponential hits the floor in <2 decades and is
    #        still classifiable as EXPONENTIAL.
    power_ok = (decades >= MIN_DECADES and daic >= DAIC_MIN and r2_p >= POW_R2_MIN
                and drift <= ALPHA_DRIFT_MAX and ALPHA_BAND[0] < alpha < ALPHA_BAND[1]
                and curv_ratio >= CURV_RATIO_MIN)
    exp_ok = (daic <= -DAIC_MIN and r2_e >= EXP_R2_MIN and curv_ratio <= 1.0 / CURV_RATIO_MIN)
    if power_ok:
        out["token"] = "POWER"
    elif exp_ok:
        out["token"] = "EXPONENTIAL"
    elif decades < MIN_DECADES and power_favoured:
        # power-favoured but too short to certify scale-free: NOT a POWER verdict (honest)
        out["token"] = f"AMBIGUOUS(power-favoured-but-insufficient-range={decades:.2f}dec)"
    else:
        reasons = []
        if -DAIC_MIN < daic < DAIC_MIN:
            reasons.append(f"dAIC={daic:.1f}(indecisive)")
        if daic >= DAIC_MIN and curv_ratio < CURV_RATIO_MIN:
            reasons.append(f"exp-not-worse-shape(curv_ratio={curv_ratio:.1f})")  # mirage guard
        if daic >= DAIC_MIN and drift > ALPHA_DRIFT_MAX:
            reasons.append(f"slope-drifts({drift:.2f})")                          # stretched/crossover
        if daic >= DAIC_MIN and r2_p < POW_R2_MIN:
            reasons.append(f"pow-r2={r2_p:.2f}")
        out["token"] = "AMBIGUOUS(" + ",".join(reasons or ["unclassified"]) + ")"
    return out


def lambda_mem(C, sample_dt):
    """tau_e = first lag where C <= 1/e (TIME units); lambda_mem = 1/tau_e. Slow (large tau_e,
    small lambda) = MARGINAL; fast = BULK. Censored at the window if C never crosses 1/e."""
    n = len(C)
    thr = 1.0 / math.e
    tau_e = None
    for k in range(1, n):
        if C[k] <= thr:
            # linear interpolation between k-1 and k
            c0, c1 = C[k - 1], C[k]
            frac = (c0 - thr) / (c0 - c1) if c0 != c1 else 0.0
            tau_e = (k - 1 + frac) * sample_dt
            break
    censored = tau_e is None
    if censored:
        # C stayed above 1/e across the whole record: strongly marginal (lower bound)
        tau_e = n * sample_dt
    lam = 1.0 / tau_e if tau_e > 0 else float("inf")
    marginal = tau_e >= TAU_MARG_TIME
    bulk = tau_e <= TAU_BULK_TIME
    return {"tau_e_time": float(tau_e), "lambda_mem": float(lam),
            "censored": bool(censored), "marginal": bool(marginal), "bulk": bool(bulk)}


# ============================================================================
# lambda_lyap — Benettin FTLE of the deterministic tangent (stiffness/gap diagnostic)
# ============================================================================
def lyapunov_lattice(L, beta, seed, n_steps=4000, dt=DT):
    """Leading finite-time Lyapunov exponent of the deterministic tangent flow along the NOISE-
    DRIVEN stationary trajectory (Benettin). This is NOT deterministic chaos (the flow is
    gradient): it is the sign of the mean local landscape curvature sampled by the stationary
    ensemble. In the COHERENT/ordered phase the clamped Hessian is a positive weighted Laplacian
    => -Hess contracts => lambda_lyap < 0 (stiff bowl). In the DISORDERED phase the rough
    landscape has indefinite Hessian along the noisy path => tangent net-EXPANDS =>
    lambda_lyap > 0. The sign crossing near the edge is a SECONDARY marginality axis; the
    PRIMARY marginality axis is lambda_mem (memory-decay). Reported both, never conflated with
    the omega-restored deterministic chaos of OMEGA_VEHICLE_TEST (same-word guard)."""
    PI, PJ, N = lattice_neighbors(L)
    K = beta
    rng = np.random.default_rng(seed + 1300)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    # burn a little to reach the stationary set
    for _ in range(n_steps // 2):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    u = rng.standard_normal(N)
    u /= np.linalg.norm(u)
    logsum = 0.0
    nrenorm = 0
    for step in range(n_steps):
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        # tangent: u_dot = -Hess(theta) u ; Hess of -K sum cos(dtheta):
        #   (Hess u)_i = K sum_{j~i} cos(th_i-th_j) (u_i - u_j)
        d = np.cos(theta[PI] - theta[PJ])
        hu = np.zeros(N)
        contrib = K * d * (u[PI] - u[PJ])
        np.add.at(hu, PI, contrib)
        np.add.at(hu, PJ, -contrib)
        u = u - dt * hu           # u_dot = -Hess u
        if (step + 1) % LYAP_RENORM_EVERY == 0:
            nrm = np.linalg.norm(u)
            if nrm > 0:
                logsum += math.log(nrm)
                u /= nrm
                nrenorm += 1
    T = n_steps * dt
    lam = logsum / T if T > 0 else 0.0
    return {"lambda_lyap": float(lam), "n_renorm": nrenorm}


# ============================================================================
# SYNTHETIC FITTER SMOKE — prove the frozen rule separates exp vs power
# ============================================================================
def synthetic_series(kind, n=4000, seed=0, noise=0.02):
    """Generate a synthetic C(t)-like decaying series with known ground truth.
    'exp'   : C = exp(-t/tau)             (tau chosen ~ 8 samples => gapped)
    'power' : C = (t/t0)^(-alpha)         (alpha=0.6 => slow scale-free)
    'stretched' : exp(-(t/tau)^0.5)       (a MIRAGE: looks linear-ish on log-log for a bit)
    Multiplicative log-space noise added; C(0)=1."""
    rng = np.random.default_rng(seed)
    lags = np.arange(n)
    if kind == "exp":
        tau = 8.0
        C = np.exp(-lags / tau)
    elif kind == "power":
        alpha = 0.6
        C = (np.maximum(lags, 1) / 1.0) ** (-alpha)
        C[0] = 1.0
    elif kind == "stretched":
        tau = 6.0
        C = np.exp(-np.sqrt(np.maximum(lags, 0) / tau))
    else:
        raise ValueError(kind)
    logn = rng.normal(0.0, noise, size=n)
    C = C * np.exp(logn)
    C = np.clip(C, 1e-8, None)
    C[0] = 1.0
    return C


# ============================================================================
# ADJUDICATION — both-way falsifiers (prereg §3.4)
# ============================================================================
def _cell_label(c):
    """Per-cell regime label for the plateau logic (frozen §3.4):
      POWER-MARGINAL     : shape POWER (certified) AND lambda_mem.marginal  = the critical signature
      MARGINAL-UNRESOLVED: lambda_mem.marginal AND power-favoured (AIC) but shape not certified
                           (near-flat deep-QLRO / insufficient-decades) — corroborates the plateau
      BULK               : NOT marginal (fast tau_e) = a bulk (exponential/ambiguous fast-memory)
      OTHER              : ambiguous, non-marginal, not power-favoured."""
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


def _plateau(cells_sorted):
    """Longest contiguous run of (POWER-MARGINAL | MARGINAL-UNRESOLVED) cells that CONTAINS at
    least one certified POWER-MARGINAL cell (so the plateau is not purely marginal-without-shape).
    Uses a precomputed `label` if present (aggregated cells), else derives it from the raw fit."""
    labels = [c.get("label") or _cell_label(c) for c in cells_sorted]
    best_len, best_has_power = 0, False
    i, n = 0, len(labels)
    while i < n:
        if labels[i] in ("POWER-MARGINAL", "MARGINAL-UNRESOLVED"):
            j = i
            has_power = False
            while j < n and labels[j] in ("POWER-MARGINAL", "MARGINAL-UNRESOLVED"):
                has_power = has_power or labels[j] == "POWER-MARGINAL"
                j += 1
            length = j - i
            if has_power and length > best_len:
                best_len, best_has_power = length, True
            i = j
        else:
            i += 1
    return best_len if best_has_power else 0


def adjudicate(results):
    """Frozen verdict tokens: EDGE-MEMORY-CONFIRMED / ORDINARY-POINT / NULL / PARTIAL (prereg §3.4)."""
    v = {}
    for vehicle in ("lattice", "generic"):
        cells = results.get(vehicle, {}).get("cells", [])
        if not cells:
            continue
        # aggregate seed-replicated cells per beta: a beta is POWER-MARGINAL if the MAJORITY of its
        # seeds are (>= 2/3), else demote — seed-robustness is built into the label (prereg §3.4).
        by_beta = {}
        for c in cells:
            by_beta.setdefault(c["beta"], []).append(c)
        agg = []
        for beta in sorted(by_beta):
            labs = [_cell_label(c) for c in by_beta[beta]]
            npm = labs.count("POWER-MARGINAL")
            nmu = labs.count("MARGINAL-UNRESOLVED")
            nseed = len(labs)
            if npm >= math.ceil(2 * nseed / 3):
                lab = "POWER-MARGINAL"
            elif (npm + nmu) >= math.ceil(2 * nseed / 3):
                lab = "MARGINAL-UNRESOLVED"
            elif labs.count("BULK") >= math.ceil(2 * nseed / 3):
                lab = "BULK"
            else:
                lab = "OTHER"
            agg.append({"beta": beta, "label": lab, "seed_labels": labs,
                        "fit": {"token": lab}, "lambda_mem": {"marginal": lab.startswith(("POWER-M", "MARGINAL"))},
                        "power_favoured": lab.startswith(("POWER-M", "MARGINAL"))})
        plateau = _plateau(agg)
        n_power_marg = sum(1 for a in agg if a["label"] == "POWER-MARGINAL")
        n_bulk = sum(1 for a in agg if a["label"] == "BULK")
        low_beta_bulk = agg[0]["label"] == "BULK" if agg else False
        v[vehicle] = {"per_beta": agg, "marginal_plateau_len": plateau,
                      "n_power_marginal_beta": n_power_marg, "n_bulk_beta": n_bulk,
                      "low_beta_is_bulk": bool(low_beta_bulk)}

    latt = v.get("lattice", {})
    plateau = latt.get("marginal_plateau_len", 0)
    n_pm = latt.get("n_power_marginal_beta", 0)
    confirmed = plateau >= PLATEAU_MIN_CELLS and latt.get("low_beta_is_bulk", False)
    point = (0 < n_pm) and plateau <= POINT_MAX_CELLS
    null = n_pm == 0 and plateau == 0
    if confirmed:
        token = "EDGE-MEMORY-CONFIRMED (algebraic memory in a marginal critical PHASE)"
    elif null:
        token = "NULL (exponential/fast everywhere — the tension is a LAW)"
    elif point:
        token = "ORDINARY-POINT (marginal only at a point, not a critical PHASE)"
    else:
        token = "PARTIAL"
    v["VERDICT"] = token
    return v


# ============================================================================
# SMOKE — prove the machinery (fitter separates exp/power; lattice phase-locks)
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    sample_dt = SAMPLE_EVERY * DT
    print("=" * 84)
    print("EDGE-MEMORY TEST [SMOKE] — machinery proof only (NOT the verdict)")
    print("=" * 84)

    # --- SMOKE A: the fitter distinguishes synthetic exp vs power at the frozen rule ---
    print("\n[A] FITTER on synthetic ground-truth series (frozen model-comparison rule):")
    fitter = {}
    expect = {"exp": "EXPONENTIAL", "power": "POWER", "stretched": "not-POWER"}
    for kind in ("exp", "power", "stretched"):
        C = synthetic_series(kind, n=4000, seed=7)
        fit = fit_memory(C, sample_dt)
        fitter[kind] = fit
        got = fit["token"]
        ok = ((kind == "exp" and got == "EXPONENTIAL") or
              (kind == "power" and got == "POWER") or
              (kind == "stretched" and got != "POWER"))   # mirage must NOT read as POWER
        print(f"    {kind:10s} -> {got:28s} expect {expect[kind]:14s} "
              f"[dAIC={fit.get('delta_aic_exp_minus_pow', float('nan')):7.1f} "
              f"z_exp={fit.get('runs_z_exp', float('nan')):6.1f} "
              f"z_pow={fit.get('runs_z_pow', float('nan')):6.1f} "
              f"alpha={fit.get('alpha', float('nan')):.3f} "
              f"drift={fit.get('alpha_drift', float('nan')):.2f}]  {'PASS' if ok else 'FAIL'}")
        fitter[kind]["smoke_pass"] = bool(ok)
    out["fitter_smoke"] = fitter
    fitter_pass = all(fitter[k]["smoke_pass"] for k in ("exp", "power", "stretched"))

    # --- SMOKE B: the 2D XY lattice patch PHASE-LOCKS below the edge (deep-cold, high beta) ---
    print("\n[B] LATTICE phase-lock (16x16 torus): order parameter r vs beta "
          "(cold=high beta should lock):")
    L = 16
    lock = {}
    for beta in (0.20, 0.63662, 2.00):
        res = run_lattice(L, beta, seed=42, n_burn=3000, n_record=3000, sample_every=SAMPLE_EVERY)
        lock[f"{beta:.5f}"] = {"r_mean": res["r_mean"], "r_std": res["r_std"]}
        print(f"    beta={beta:.5f} (K={beta:.3f}, D=1): r_mean={res['r_mean']:.3f} "
              f"+/- {res['r_std']:.3f}")
    out["lattice_lock_smoke"] = lock
    # phase-lock proof: cold (beta=2) has substantially higher order than hot (beta=0.2)
    r_cold = lock["2.00000"]["r_mean"]
    r_hot = lock["0.20000"]["r_mean"]
    lock_pass = r_cold > 0.6 and r_cold > 2.0 * r_hot
    print(f"    -> r_cold={r_cold:.3f} > 0.6 AND > 2x r_hot={r_hot:.3f} : "
          f"{'PASS' if lock_pass else 'FAIL'}")

    # --- SMOKE C: end-to-end machinery on one short lattice run (A(t), lambda_mem, lambda_lyap) ---
    print("\n[C] END-TO-END machinery on one short lattice run (edge region, beta=2/pi):")
    res = run_lattice(16, K_BKT, seed=42, n_burn=4000, n_record=6000, sample_every=SAMPLE_EVERY)
    C = phase_two_time_acf(res["Z"])         # PRIMARY observable A(t)
    fit = fit_memory(C, sample_dt, t_hi_time=fss_cap_time(16, K_BKT))
    lm = lambda_mem(C, sample_dt)
    ly_edge = lyapunov_lattice(16, K_BKT, seed=42, n_steps=2000)
    # sign sanity: cold/ordered coherent phase => contracting (lambda_lyap < 0);
    #              hot/disordered rough phase   => expanding  (lambda_lyap > 0).
    ly_cold = lyapunov_lattice(16, 2.0, seed=42, n_steps=2000)
    ly_hot = lyapunov_lattice(16, 0.20, seed=42, n_steps=2000)
    print(f"    C(t) fit token = {fit['token']}  (short-run, NOT a verdict)")
    print(f"    lambda_mem: tau_e={lm['tau_e_time']:.3f}  marginal={lm['marginal']} "
          f"bulk={lm['bulk']} censored={lm['censored']}")
    print(f"    lambda_lyap  cold(beta=2, ordered)={ly_cold['lambda_lyap']:+.4f} (expect <0)  "
          f"hot(beta=0.2, disorder)={ly_hot['lambda_lyap']:+.4f} (expect >0)  "
          f"edge={ly_edge['lambda_lyap']:+.4f}")
    lyap_sign_ok = ly_cold["lambda_lyap"] < 0.0 < ly_hot["lambda_lyap"]
    machinery_pass = (math.isfinite(lm["tau_e_time"]) and math.isfinite(ly_edge["lambda_lyap"])
                      and isinstance(fit.get("token"), str) and lyap_sign_ok)
    print(f"    -> lambda_lyap sign ordering cold<0<hot: {'PASS' if lyap_sign_ok else 'FAIL'}")
    out["machinery_smoke"] = {"fit": fit, "lambda_mem": lm, "lambda_lyap_edge": ly_edge,
                              "lambda_lyap_cold": ly_cold, "lambda_lyap_hot": ly_hot,
                              "lyap_sign_ok": bool(lyap_sign_ok), "pass": bool(machinery_pass)}

    out["smoke_pass"] = bool(fitter_pass and lock_pass and machinery_pass)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 84)
    print(f"SMOKE SUMMARY: fitter={fitter_pass} lattice_lock={lock_pass} "
          f"machinery={machinery_pass}  =>  {'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT run is GATED "
          f"on {PREREG} being git-committed.")
    print("=" * 84)
    with open(os.path.join(here, "edge_memory_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def frozen_constants():
    return {"DT": DT, "K_BKT_import": K_BKT, "beta_BKT_lattice_ref": BETA_BKT_LATTICE_REF,
            "D_fixed": D_FIXED, "sample_every": SAMPLE_EVERY, "n_burn": N_BURN,
            "n_record": N_RECORD, "min_decades": MIN_DECADES, "daic_min": DAIC_MIN,
            "runs_z_crit": RUNS_Z_CRIT, "pow_r2_min": POW_R2_MIN, "exp_r2_min": EXP_R2_MIN,
            "alpha_drift_max": ALPHA_DRIFT_MAX, "alpha_band": ALPHA_BAND,
            "tau_marg_time": TAU_MARG_TIME, "tau_bulk_time": TAU_BULK_TIME,
            "plateau_min_cells": PLATEAU_MIN_CELLS, "point_max_cells": POINT_MAX_CELLS,
            "beta_grid": BETA_GRID, "L_lattice": L_LATTICE, "N_generic": N_GENERIC,
            "seeds": SEEDS}


# ============================================================================
# VERDICT RUN (GATED — prereg must be git-committed BEFORE launch)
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
    print("=" * 84)
    print("EDGE-MEMORY TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 84)
    sample_dt = SAMPLE_EVERY * DT
    results = {"mode": "verdict", "frozen_constants": frozen_constants(),
               "sample_dt": sample_dt, "lattice": {"cells": []}, "generic": {"cells": []}}

    # --- (i) lattice patch across the frozen beta grid, all seeds ---
    for beta in BETA_GRID:
        for seed in SEEDS:
            res = run_lattice(L_LATTICE, beta, seed, N_BURN, N_RECORD, SAMPLE_EVERY)
            C = phase_two_time_acf(res["Z"])          # PRIMARY A(t)
            fit = fit_memory(C, sample_dt, t_hi_time=fss_cap_time(L_LATTICE, beta))
            lm = lambda_mem(C, sample_dt)
            ly = lyapunov_lattice(L_LATTICE, beta, seed)
            C_r = autocorrelation(res["r_series"])    # SECONDARY (corroborating)
            fit_r = fit_memory(C_r, sample_dt)
            cell = {"vehicle": "lattice", "beta": beta, "seed": seed,
                    "r_mean": res["r_mean"], "r_std": res["r_std"],
                    "fit": fit, "lambda_mem": lm, "lambda_lyap": ly,
                    "secondary_r_fit": fit_r["token"]}
            results["lattice"]["cells"].append(cell)
            print(f"  [lattice] beta={beta:.5f} seed{seed}: r={res['r_mean']:.3f} "
                  f"fit={fit['token']:22s} tau_e={lm['tau_e_time']:.2f} "
                  f"marg={int(lm['marginal'])} lyap={ly['lambda_lyap']:+.3f}")

    # --- (ii) generic-W secondary (spin-glass class, NOT BKT — the ordinary-point control) ---
    for seed in SEEDS:
        W = generic_weights(N_GENERIC, np.random.default_rng(seed))
        for beta in BETA_GRID:
            res = run_generic(W, beta, seed, N_BURN, N_RECORD, SAMPLE_EVERY)
            C = phase_two_time_acf(res["Z"])          # PRIMARY A(t)
            fit = fit_memory(C, sample_dt)
            lm = lambda_mem(C, sample_dt)
            cell = {"vehicle": "generic", "beta": beta, "seed": seed,
                    "r_mean": res["r_mean"], "r_std": res["r_std"],
                    "fit": fit, "lambda_mem": lm}
            results["generic"]["cells"].append(cell)
            print(f"  [generic] beta={beta:.5f} seed{seed}: r={res['r_mean']:.3f} "
                  f"fit={fit['token']:22s} tau_e={lm['tau_e_time']:.2f} marg={int(lm['marginal'])}")

    results["verdict"] = adjudicate(results)
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 84)
    print("FROZEN VERDICT:", results["verdict"]["VERDICT"])
    print("=" * 84)
    with open(os.path.join(here, "edge_memory_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery proof (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not (args.run):
        smoke()
        return
    # verdict path — GATED
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()

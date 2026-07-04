#!/usr/bin/env python3
"""
T3 FISHER DISAMBIGUATION SWEEP — information rate of the EP estimator vs D (toy units T).

Companion to docs/T3_FISHER_DISAMBIGUATION_2026-07-04.md (EP_GAP_LEDGER Appendix C
item 3: "Fisher information of the EP ESTIMATOR as a function of D within the
certified frame: is 'accessible beats informative' a theorem or a hope?").

WHAT IS MEASURED (fixed W = the ep_toy seed-0 instance's W0, inputs clamped, no
training — the certified frame is the basin-conditioned, input-clamped Gibbs state
at fixed weights; deterministic settle anchors every run in the E1-certified basin,
clamped-Hessian min-eigs 0.416-0.667 per ep_toy_results.json):

  (a) TRUE THERMAL GRADIENT s(T) = |grad_W <L>_T|, two independent routes:
      - identity route (full 175-pair vector): g = -(1/T) Cov_T(L, dH/dW) from a
        long free-phase Langevin run (FiniteTempEP / LT-21 score identity with
        task cost; kernel-certified equality at the Gibbs state);
      - finite-difference route (12-pair subset): common-random-number paired
        Langevin at W +/- delta*e_k, d<L>/dW = (<L>+ - <L>-)/(2 delta).
      Plus the T -> 0 anchor g0 = batch-mean implicit/adjoint gradient (exact).

  (b) TWO-PHASE ESTIMATOR VARIANCE AT FIXED WALLCLOCK: R_EP independent replicas
      of the certified protocol (settle 1000 + measure 1000 steps, dt = 0.01,
      beta_nudge = 0.1 SYMMETRIC — the Gap-4-mandated form), per-pair variance of
      the pattern-mean contrast estimator ghat = (Abar+ - Abar-)/(2 beta_n).

  (c) EMPIRICAL INFORMATION RATE  I_hat(T) = |g_ref(T)|^2 / (tr Var[ghat] * tau_wall)
      (the task's I(D) = signal^2/(variance * mixing-cost); tau_wall = the nudged
      wallclock 2 * 2000 * dt = 40 time units, identical at every T, so shape in T
      is unaffected by the accounting choice). Also the COMPENSATED constant
      C(T) = T * I_hat(T): the derivation gives I ~ const/T at BOTH ends, so the
      cold-vs-hot question is decided by C(T)'s ordering, not by the trivial 1/T.

ZERO-PARAMETER PREDICTIONS TESTED (derived in the companion doc BEFORE this ran):
  P1 (cold variance law, OU around the clamped minimum): per (pattern, pair)
      Var(Abar_w) = (2T/w^2) * sum_m b_m^2 [w/lam_m - (1 - e^{-lam_m w})/lam_m^2],
      b = eigcoords of grad_theta(dH/dW) in the clamped Hessian eigenbasis;
      => tr Var[ghat]_pred(T) = sum_pairs mean_p Var(Abar_w) / (12 beta_n^2)
      (12 = 4 beta_n^2-contrast x ... : per-pattern contrast variance
      2*Var(Abar)/(4 beta_n^2), /6 for the 6-pattern batch mean).
  P2 (cold tau_int law, OU): tau_int = (a^T Hc^-2 a)/(a^T Hc^-1 a), T-independent.
  P3 (hot signal law, exact beta-expansion at the uniform measure): Cov_0(L, cos
      dtheta) = 0 for EVERY trainable pair EXCEPT direct input-output bonds, where
      Cov_0 = -(1/2) cos(t_o - c_a); hence
      g_pair(T) -> coef_pair / T with coef = -(1/2) mean_p cos(t_o^p - c_a^p)
      on the 24 direct bonds, O(T^-2) on the other 151.

VERDICT GATES (descriptive, NOT pre-registered in the prereg sense — but fixed in
this file, from the derivation, before the sweep was first run):
  G1 peak-in-cold-band: argmax_T I_hat = the coldest grid point, and no interior
     point exceeds it.
  G2 cold zero-parameter variance: |tr Var_meas / tr Var_pred - 1| <= 0.30 at
     T = 0.0130 (ANNEAL-mapped).
  G3 hot direct-bond dominance: at T = 0.48, cos-sim(g_direct, coef/T) >= 0.8 AND
     the direct-pair fraction of s^2 is larger at T = 0.48 than at T = 0.0130.
  G4 identity-vs-FD agreement: cos-sim(g_cov[subset], g_fd[subset]) >= 0.95 at
     every T at which >= 8 of the 12 subset pairs have |g_fd| > 3 SE.

T GRID: 6 points spanning ANNEAL-mapped -> NOISE-mapped (BAND_INTERSECTION
conversion table: 0.0130 = ANNEAL K=2 rms; 0.3888 = NOISE K_init rms; 0.4800 =
NOISE hot edge K_bulk) + one crossover shape point (0.25). T_crit ~ 0.152 = the
EP-viability edge from band_intersection_results.json.

LABEL: EMPIRICAL (toy: 20 oscillators, 6 patterns, single task instance).
DOES NOT touch ep_vehicle.py or any existing experiment file.

Run:  python3 t3_fisher_sweep.py     (~10-15 min, numpy only)
Writes t3_fisher_results.json next to itself.
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ep_toy  # noqa: E402
import sigma_dot_instrument as sdi  # noqa: E402  (module-level: exact task instance)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
T_GRID = [0.0130, 0.04, 0.10, 0.152, 0.25, 0.3888, 0.4800]
T_LABELS = {0.0130: "ANNEAL-mapped (K=2, rms)", 0.152: "viability edge T_crit",
            0.3888: "NOISE-mapped (K_init=2, rms)", 0.4800: "NOISE hot edge (K_bulk)",
            0.25: "crossover shape point"}

DT = sdi.TRAIN_DT            # 0.01
BN = sdi.TRAIN_BETA          # 0.1 symmetric nudge (certified protocol)
N_SETTLE = sdi.N_SETTLE      # 1000
N_MEAS = sdi.N_MEAS          # 1000
W_MEAS = N_MEAS * DT         # measurement window, time units (10)
TAU_WALL = 2 * (N_SETTLE + N_MEAS) * DT   # nudged-phase wallclock per estimate (40)

R_FREE = 64                  # replicas/pattern, long free run (moments + Cov)
FREE_BURN = 2000             # burn-in steps (20 time units)
FREE_MEAS = 10000            # moment-accumulation steps (100 time units)

R_SER = 16                   # replicas/pattern for the tau_int series run
SER_STEPS = 10000

R_EP = 64                    # replicas/pattern for estimator-variance runs

N_SUB = 12                   # FD subset size
FD_DELTA = 0.02
R_FD = 32
FD_BURN = 1000
FD_MEAS = 4000

N = ep_toy.N
NP_ = ep_toy.N_PATTERNS
PAIRS = ep_toy.PAIRS
P_DIM = len(PAIRS)           # 175
FREE_IDX = ep_toy.FREE_IDX
IN_IDX = ep_toy.IN_IDX
OUT_IDX = ep_toy.OUT_IDX
W0, INPUTS, TARGETS = sdi.W0, sdi.INPUTS, sdi.TARGETS
FREE_MASK = sdi.FREE_MASK

rng_local = np.random.default_rng(89)


# ---------------------------------------------------------------------------
# Plain EM integrator — same update law as sdi.langevin_segment, no heat
# bookkeeping (verified against it step-for-step below).
# ---------------------------------------------------------------------------
def em_run(theta, W, beta, targets, T, dt, n_steps, rng,
           series_pairs=None, series_from=None, cost_from=None):
    theta = theta.copy()
    noise_scale = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
    series = [] if series_pairs is not None else None
    cost_sum, n_cost = 0.0, 0
    cost_rows = None
    for step in range(n_steps):
        g = sdi.net_gradU(theta, W, beta, targets) * FREE_MASK
        dth = -g * dt
        if T > 0:
            dth = dth + noise_scale * (rng.standard_normal(theta.shape) * FREE_MASK)
        theta = theta + dth
        if series is not None and step >= series_from:
            A = sdi.net_dHdW(theta)
            series.append(A[:, series_pairs].astype(np.float32))
        if cost_from is not None and step >= cost_from:
            c = sdi.net_cost(theta, TARGETS_TILED)
            cost_rows = c if cost_rows is None else cost_rows + c
            n_cost += 1
    out = {"theta": theta}
    if series is not None:
        out["series"] = np.stack(series, axis=0)        # (n, B, len(pairs))
    if cost_from is not None:
        out["cost_rows"] = cost_rows / max(n_cost, 1)   # per-row time-avg cost
    return out


# ---------------------------------------------------------------------------
# Exact anchors at T = 0 (deterministic settle; certified basin)
# ---------------------------------------------------------------------------
print("=" * 78)
print("SETUP - deterministic anchors, Hessian predictions, FD subset")
print("=" * 78)

TH_STAR = np.zeros((NP_, N))
g0_per_pattern = np.zeros((NP_, P_DIM))
HESS = []
for p in range(NP_):
    th0 = sdi.THETA_INITS[p].copy()
    th0[IN_IDX] = INPUTS[p]
    th, iters, ok = ep_toy.settle(W0, th0, 0.0, TARGETS[p], tol=1e-12)
    assert ok, f"free settle failed on pattern {p}"
    TH_STAR[p] = th
    g0_per_pattern[p] = ep_toy.true_grad_implicit(W0, th, TARGETS[p])
    HESS.append(ep_toy.hessian_free(W0, th, 0.0, TARGETS[p]))
G0 = g0_per_pattern.mean(axis=0)                        # batch-mean exact gradient
print(f"|g0| (batch-mean exact gradient) = {np.linalg.norm(G0):.6f}")

# grad_theta of A_k = -cos(th_i - th_j) at th*, restricted to free coords
fpos = {int(i): k for k, i in enumerate(FREE_IDX)}
AMAT = np.zeros((NP_, P_DIM, len(FREE_IDX)))
for p in range(NP_):
    for k, (i, j) in enumerate(PAIRS):
        s = np.sin(TH_STAR[p, i] - TH_STAR[p, j])
        if i in fpos:
            AMAT[p, k, fpos[i]] += s
        if j in fpos:
            AMAT[p, k, fpos[j]] -= s

# OU predictions per (pattern, pair): v1 = a^T H^-1 a, v2 = a^T H^-2 a,
# exact window variance Var(Abar_w) at window w for arbitrary T (factor T out).
V1 = np.zeros((NP_, P_DIM))
V2 = np.zeros((NP_, P_DIM))
VARBAR_OVER_T = np.zeros((NP_, P_DIM))    # Var(Abar_w)/T
for p in range(NP_):
    lam, Q = np.linalg.eigh(HESS[p])
    B = AMAT[p] @ Q                        # (P_DIM, nfree)
    V1[p] = np.sum(B * B / lam, axis=1)
    V2[p] = np.sum(B * B / lam ** 2, axis=1)
    integ = W_MEAS / lam - (1.0 - np.exp(-lam * W_MEAS)) / lam ** 2
    VARBAR_OVER_T[p] = (2.0 / W_MEAS ** 2) * np.sum(B * B * integ, axis=1)
TAU_PRED = V2 / np.maximum(V1, 1e-300)                 # (NP_, P_DIM), time units
TRVAR_PRED_OVER_T = float(np.sum(VARBAR_OVER_T.mean(axis=0)) / (12.0 * BN ** 2))
print(f"tr Var[ghat]_pred / T (zero-parameter, OU + exact window) = "
      f"{TRVAR_PRED_OVER_T:.6f}")

# Hot-tail coefficients: direct input-output bonds only
DIRECT = np.zeros(P_DIM, dtype=bool)
COEF = np.zeros(P_DIM)
for k, (i, j) in enumerate(PAIRS):
    if i in IN_IDX and j in OUT_IDX:
        DIRECT[k] = True
        opos = int(j) - (ep_toy.N_IN + ep_toy.N_HID)
        COEF[k] = -0.5 * float(np.mean(np.cos(TARGETS[:, opos] - INPUTS[:, i])))
print(f"direct input-output bonds: {int(DIRECT.sum())} of {P_DIM}; "
      f"|coef| range [{np.abs(COEF[DIRECT]).min():.4f}, {np.abs(COEF[DIRECT]).max():.4f}]")

# FD subset: top-6 |g0|, top-3 direct |coef| (not already in), 3 random others
order_g0 = np.argsort(-np.abs(G0))
sub = list(order_g0[:6])
for k in np.argsort(-np.abs(COEF)):
    if len(sub) >= 9:
        break
    if DIRECT[k] and k not in sub:
        sub.append(int(k))
rest = [k for k in range(P_DIM) if k not in sub]
sub += list(rng_local.choice(rest, size=3, replace=False))
SUBSET = np.array(sorted(int(k) for k in sub))
print(f"FD subset (pair indices): {SUBSET.tolist()}")

# tiled targets for cost accumulation in em_run (rows grouped by pattern)
def tile_rows(arr, reps):
    return np.repeat(arr, reps, axis=0)

# integrator equivalence check: em_run vs sdi.langevin_segment, same seed
_th = tile_rows(TH_STAR, 2)
_r1, _r2 = np.random.default_rng(5), np.random.default_rng(5)
TARGETS_TILED = tile_rows(TARGETS, 2)
_a = em_run(_th, W0, 0.0, None, 0.1, DT, 50, _r1)
_b = sdi.langevin_segment(_th.copy(), lambda t: sdi.net_U(t, W0, 0.0, None),
                          lambda t: sdi.net_gradU(t, W0, 0.0, None),
                          0.1, DT, 50, FREE_MASK, _r2)
assert np.allclose(_a["theta"], _b["theta"], atol=1e-12), "integrator mismatch"
print("integrator equivalence em_run == langevin_segment: OK (50 steps, bit-tight)")


# ---------------------------------------------------------------------------
# Per-temperature measurements
# ---------------------------------------------------------------------------
def free_moments(T, seed):
    """Long free-phase run: pooled per-pattern moments of (L, A) + Cov(L, A)."""
    reps = R_FREE
    theta = tile_rows(TH_STAR, reps)
    rng = np.random.default_rng(seed)
    n_steps = FREE_BURN + FREE_MEAS
    tt = tile_rows(TARGETS, reps)

    def meas(t):
        A = sdi.net_dHdW(t)
        L = sdi.net_cost(t, tt)
        return np.concatenate([L[:, None], A, A ** 2, L[:, None] * A,
                               (L ** 2)[:, None]], axis=1)
    seg = sdi.langevin_segment(theta, lambda t: sdi.net_U(t, W0, 0.0, None),
                               lambda t: sdi.net_gradU(t, W0, 0.0, None),
                               T, DT, n_steps, FREE_MASK, rng,
                               measure_fn=meas, n_meas=FREE_MEAS)
    M = seg["meas"]                                     # (B, 2 + 3*P_DIM)
    L_bar = M[:, 0]
    A_bar = M[:, 1:1 + P_DIM]
    A2_bar = M[:, 1 + P_DIM:1 + 2 * P_DIM]
    LA_bar = M[:, 1 + 2 * P_DIM:1 + 3 * P_DIM]
    L2_bar = M[:, 1 + 3 * P_DIM]
    out = {"loss": [], "varL": [], "cov": [], "varA": [], "meanA": []}
    for p in range(NP_):
        rows = slice(p * reps, (p + 1) * reps)
        eL = float(np.mean(L_bar[rows]))
        eA = A_bar[rows].mean(axis=0)
        out["loss"].append(eL)
        out["varL"].append(float(np.mean(L2_bar[rows]) - eL ** 2))
        out["cov"].append(LA_bar[rows].mean(axis=0) - eL * eA)
        out["varA"].append(A2_bar[rows].mean(axis=0) - eA ** 2)
        out["meanA"].append(eA)
    # identity-route gradient: g = -(1/T) Cov(L, dH/dW), batch mean
    g_cov = -np.mean(np.stack(out["cov"]), axis=0) / T
    return g_cov, out


def tau_int_series(T, seed):
    """Autocorrelation time of A on the FD subset, FFT, first-negative cutoff."""
    reps = R_SER
    theta = tile_rows(TH_STAR, reps)
    rng = np.random.default_rng(seed)
    r = em_run(theta, W0, 0.0, None, T, DT, FREE_BURN + SER_STEPS, rng,
               series_pairs=SUBSET, series_from=FREE_BURN)
    S = r["series"].astype(np.float64)                  # (SER_STEPS, B, N_SUB)
    n = S.shape[0]
    taus = np.zeros((NP_, N_SUB))
    for p in range(NP_):
        rows = slice(p * reps, (p + 1) * reps)
        X = S[:, rows, :] - S[:, rows, :].mean(axis=0, keepdims=True)
        F = np.fft.rfft(X, n=2 * n, axis=0)
        ac = np.fft.irfft(F * np.conj(F), axis=0)[:n]   # (n, reps, N_SUB)
        ac = ac / (n - np.arange(n))[:, None, None]
        c = ac.mean(axis=1)                             # (n, N_SUB) row-averaged
        for k in range(N_SUB):
            c0 = c[0, k]
            if c0 <= 0:
                taus[p, k] = np.nan
                continue
            rho = c[1:, k] / c0
            neg = np.argmax(rho <= 0)
            cut = neg if rho[neg] <= 0 else len(rho)
            taus[p, k] = DT * (0.5 + float(np.sum(rho[:cut])))
    return taus                                         # time units


def ep_estimator(T, seed):
    """R_EP replicas of the certified two-phase protocol; per-pair variance."""
    reps = R_EP
    theta = tile_rows(TH_STAR, reps)
    rng = np.random.default_rng(seed)
    tt = tile_rows(TARGETS, reps)
    n_steps = N_SETTLE + N_MEAS
    seg_f = sdi.langevin_segment(theta, lambda t: sdi.net_U(t, W0, 0.0, None),
                                 lambda t: sdi.net_gradU(t, W0, 0.0, None),
                                 T, DT, n_steps, FREE_MASK, rng,
                                 measure_fn=lambda t: sdi.net_cost(t, tt)[:, None],
                                 n_meas=N_MEAS)
    th_free = seg_f["theta"]
    Abar = {}
    for s in (+1.0, -1.0):
        seg_n = sdi.langevin_segment(th_free.copy(),
                                     lambda t: sdi.net_U(t, W0, s * BN, tt),
                                     lambda t: sdi.net_gradU(t, W0, s * BN, tt),
                                     T, DT, n_steps, FREE_MASK, rng,
                                     measure_fn=lambda t: sdi.net_dHdW(t),
                                     n_meas=N_MEAS)
        Abar[s] = seg_n["meas"]                         # (B, P_DIM)
    contrast = (Abar[+1.0] - Abar[-1.0]) / (2.0 * BN)
    # rows are pattern-major: reshape (NP_, reps, P_DIM), average patterns
    ghat_reps = contrast.reshape(NP_, reps, P_DIM).mean(axis=0)   # (reps, P_DIM)
    mean_ghat = ghat_reps.mean(axis=0)
    var_ghat = ghat_reps.var(axis=0, ddof=1)
    loss_free = float(np.mean(seg_f["meas"][:, 0]))
    return mean_ghat, var_ghat, loss_free


def fd_subset(T, seed_base):
    """CRN paired finite differences of <L>_T on the subset pairs."""
    g_fd = np.zeros(N_SUB)
    se_fd = np.zeros(N_SUB)
    global TARGETS_TILED
    TARGETS_TILED = tile_rows(TARGETS, R_FD)
    for m, k in enumerate(SUBSET):
        i, j = PAIRS[k]
        Lbar = {}
        for s in (+1.0, -1.0):
            Wk = W0.copy()
            Wk[i, j] += s * FD_DELTA
            Wk[j, i] += s * FD_DELTA
            rng = np.random.default_rng(seed_base + 17 * m)     # SAME for +/-
            r = em_run(tile_rows(TH_STAR, R_FD), Wk, 0.0, None, T, DT,
                       FD_BURN + FD_MEAS, rng, cost_from=FD_BURN)
            Lbar[s] = r["cost_rows"]                            # per-row averages
        d = (Lbar[+1.0] - Lbar[-1.0]) / (2.0 * FD_DELTA)
        g_fd[m] = float(np.mean(d))
        se_fd[m] = float(np.std(d, ddof=1) / np.sqrt(len(d)))
    return g_fd, se_fd


def cos_sim(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(np.dot(a, b) / (na * nb)) if na > 0 and nb > 0 else float("nan")


# ---------------------------------------------------------------------------
def main():
    t0 = time.time()
    results = {
        "config": {
            "T_grid": T_GRID, "labels": {str(k): v for k, v in T_LABELS.items()},
            "dt": DT, "beta_nudge": BN, "n_settle": N_SETTLE, "n_meas": N_MEAS,
            "tau_wall_nudged": TAU_WALL, "R_free": R_FREE, "R_ep": R_EP,
            "R_fd": R_FD, "fd_delta": FD_DELTA, "subset_pairs": SUBSET.tolist(),
            "subset_pair_nodes": [list(map(int, PAIRS[k])) for k in SUBSET],
            "protocol": "certified frame: fixed W0, inputs clamped, settle-anchored "
                        "basin, symmetric nudge (sigma_dot_instrument conventions)",
            "gates_fixed_before_run": True,
            "label": "EMPIRICAL (toy, single task instance)",
        },
        "anchors": {
            "g0_norm": float(np.linalg.norm(G0)),
            "g0_direct_frac_sq": float(np.sum(G0[DIRECT] ** 2) / np.sum(G0 ** 2)),
            "trvar_pred_over_T": TRVAR_PRED_OVER_T,
            "n_direct_pairs": int(DIRECT.sum()),
            "hess_min_eigs": [float(np.linalg.eigvalsh(H)[0]) for H in HESS],
        },
        "rows": [],
    }

    for idx, T in enumerate(T_GRID):
        tt0 = time.time()
        g_cov, mom = free_moments(T, seed=7000 + idx)
        taus = tau_int_series(T, seed=7100 + idx)
        mean_ghat, var_ghat, loss_free = ep_estimator(T, seed=7200 + idx)
        g_fd, se_fd = fd_subset(T, seed_base=8000 + 100 * idx)

        s_full = float(np.linalg.norm(g_cov))
        trvar = float(np.sum(var_ghat))
        trvar_se = float(np.sqrt(np.sum(2.0 * var_ghat ** 2 / (R_EP - 1))))
        snr2 = s_full ** 2 / trvar
        i_hat = snr2 / TAU_WALL
        varA_mean = np.stack(mom["varA"]).mean(axis=0)          # (P_DIM,)
        tau_meas_mean = float(np.nanmean(taus))
        # cold zero-parameter comparisons
        trvar_pred = TRVAR_PRED_OVER_T * T
        varA_pred = (V1.mean(axis=0)) * T
        med_varA_ratio = float(np.median(varA_mean / np.maximum(varA_pred, 1e-300)))
        tau_pred_sub = TAU_PRED[:, SUBSET].mean(axis=0)
        tau_meas_sub = np.nanmean(taus, axis=0)
        # hot direct-bond law
        g_dir = g_cov[DIRECT]
        pred_dir = COEF[DIRECT] / T
        row = {
            "T": T, "label": T_LABELS.get(T, ""),
            "loss_thermal": float(np.mean(mom["loss"])),
            "loss_free_protocol": loss_free,
            "signal_norm_gcov": s_full,
            "signal_direct_frac_sq": float(np.sum(g_cov[DIRECT] ** 2) / s_full ** 2),
            "cos_gcov_g0": cos_sim(g_cov, G0),
            "mean_ghat_norm": float(np.linalg.norm(mean_ghat)),
            "cos_meanghat_gcov": cos_sim(mean_ghat, g_cov),
            "trvar_ghat": trvar, "trvar_ghat_se": trvar_se,
            "trvar_pred_ou": trvar_pred,
            "trvar_ratio_meas_over_pred": trvar / trvar_pred,
            "snr2_fixed_wallclock": snr2,
            "info_rate_I": i_hat,
            "info_rate_I_aligned_g0": i_hat * cos_sim(g_cov, G0) ** 2,
            "compensated_C_T_times_I": T * i_hat,
            "varA_median_ratio_meas_over_ouT": med_varA_ratio,
            "tau_int_mean_subset": tau_meas_mean,
            "tau_int_subset_meas": [float(x) for x in tau_meas_sub],
            "tau_int_subset_pred_ou": [float(x) for x in tau_pred_sub],
            "hot_law_cos_direct": cos_sim(g_dir, pred_dir),
            "hot_law_norm_ratio": float(np.linalg.norm(g_dir) / np.linalg.norm(pred_dir)),
            "fd": {"g_fd": [float(x) for x in g_fd],
                   "se_fd": [float(x) for x in se_fd],
                   "g_cov_subset": [float(g_cov[k]) for k in SUBSET],
                   "mean_ghat_subset": [float(mean_ghat[k]) for k in SUBSET],
                   "n_resolved": int(np.sum(np.abs(g_fd) > 3 * se_fd)),
                   "cos_fd_gcov": cos_sim(g_fd, np.array([g_cov[k] for k in SUBSET]))},
            "seconds": round(time.time() - tt0, 1),
        }
        results["rows"].append(row)
        print(f"T={T:<7} |g|={s_full:8.4f} (cos g0 {row['cos_gcov_g0']:+.3f}, "
              f"direct^2 {row['signal_direct_frac_sq']:.2f})  "
              f"trVar={trvar:.3e} (pred {trvar_pred:.3e}, x{row['trvar_ratio_meas_over_pred']:.2f})  "
              f"I={i_hat:.4e}  C=T*I={T * i_hat:.4e}  tau_int={tau_meas_mean:.3f}  "
              f"FD cos={row['fd']['cos_fd_gcov']:+.3f} ({row['fd']['n_resolved']}/12)  "
              f"[{row['seconds']}s]", flush=True)

    # ---------------- gates ----------------
    rows = results["rows"]
    I_vals = [r["info_rate_I"] for r in rows]
    g1 = bool(np.argmax(I_vals) == 0)
    r_cold = rows[0]
    g2 = bool(abs(r_cold["trvar_ratio_meas_over_pred"] - 1.0) <= 0.30)
    r_hot = rows[-1]
    g3 = bool(r_hot["hot_law_cos_direct"] >= 0.8 and
              r_hot["signal_direct_frac_sq"] > r_cold["signal_direct_frac_sq"])
    g4_checks = [(r["T"], r["fd"]["cos_fd_gcov"]) for r in rows
                 if r["fd"]["n_resolved"] >= 8]
    g4 = bool(all(c >= 0.95 for _, c in g4_checks)) and len(g4_checks) > 0
    results["gates"] = {
        "G1_peak_at_coldest": g1,
        "G1_detail": {str(r["T"]): r["info_rate_I"] for r in rows},
        "G2_cold_zero_param_trvar_within_30pct": g2,
        "G2_detail": r_cold["trvar_ratio_meas_over_pred"],
        "G3_hot_direct_bond_law": g3,
        "G3_detail": {"cos": r_hot["hot_law_cos_direct"],
                      "norm_ratio": r_hot["hot_law_norm_ratio"],
                      "direct_frac_hot": r_hot["signal_direct_frac_sq"],
                      "direct_frac_cold": r_cold["signal_direct_frac_sq"]},
        "G4_fd_vs_identity": g4,
        "G4_detail": g4_checks,
    }
    print("\nGATES: " + "  ".join(
        f"[{'PASS' if v else 'FAIL'}] {k}" for k, v in results["gates"].items()
        if not k.endswith("_detail")))

    results["runtime_seconds"] = round(time.time() - t0, 1)
    out = os.path.join(HERE, "t3_fisher_results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"results written to {out} ({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()

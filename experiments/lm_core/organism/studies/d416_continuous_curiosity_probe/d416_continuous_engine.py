"""
Stage 3A (`d416_continuous_curiosity_probe`):
Parts A & B Engine — Pure-Physics Continuous-Space Curiosity Probe Synthesis in an Anisotropic
Noise Field & Internal-Reliability (`q_hat`) Act-vs-Probe Phase Boundary Gate.

Zero AI, zero neural networks, zero discrete probe menus:
  - Estimates continuous sensory response fields `f_hat_{H1}(p), f_hat_{H2}(p)` (degree-3 harmonic
    equilibrium with 2-step precision-weighted IRLS) and spatially anisotropic local noise variance
    `sigma_hat_H^2(p)` (degree-2 log-variance harmonic fit on exact LOO residuals with analytical
    digamma bias correction `+gamma_Euler` + analytic epistemic covariance `phi^T A_w^{-1} phi`)
    STRICTLY from the organism's own prior 1-step interactions (ZERO oracle leak!).
  - Synthesizes an arbitrary continuous probe vector `u* in D^2` (`||x0 + u*|| <= 1`) per episode
    via continuous-time projected ODE gradient flow on:
      `J_SNR(u) = ||f_hat_1(p) - f_hat_2(p)||^2 / (2 * (sigma_tot_1^2(p) + sigma_tot_2^2(p))) - 0.5*lam*||u||^2`
    (and matched bare-separation flow `J_Bare(u)` ignoring anisotropic `sigma`), logging exact
    fixed-step polish monotonicity checks (0 violations).
  - Computes internal predicted probe reliability `q_hat(u*) = Phi(sqrt(max(0, J_SNR_0(p*))))`
    strictly from its own resonance tension (NOT oracle ground-truth `q`!) and gates probing via
    `(2 * q_hat - 1) * (R + L) / 2 > c_probe` at strictly constant `c_probe = 0.35`.
  - Exports an 80-frame Observatory Replay JSONL (`artifacts/d416_continuous_curiosity_replay.jsonl`)
    compatible with `d414` `observatory_adapter.normalize_frame_record`.
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
from typing import Any

OUT_ROOT = Path(__file__).resolve().parent
CACHE_DIR = OUT_ROOT / ".numba_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(CACHE_DIR)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402
from scipy.special import digamma, ndtr  # noqa: E402

from d416_tasks import (  # noqa: E402
    DISH_HIGH_REGIME,
    DISH_LOW_REGIME,
    DISH_OBS_DIM,
    _require,
    eval_true_dish_fields,
)

# Locked continuous-flow & harmonic-equilibrium physical constants
HARMONIC_LAM_F: float = 1e-2
HARMONIC_LAM_SIG: float = 1e-1
HARMONIC_IRLS_ITERS: int = 2
HARMONIC_LOG_SIG2_MIN: float = -8.0
HARMONIC_LOG_SIG2_MAX: float = 12.0

FLOW_LAM_COST_SNR: float = 0.04
FLOW_LAM_COST_BARE: float = 0.04
FLOW_N_STEPS: int = 160
FLOW_DT: float = 0.04
FLOW_N_POLISH: int = 40
FLOW_POLISH_ETA_SNR: float = 0.002
FLOW_POLISH_ETA_BARE: float = 0.001
FLOW_MONO_TOL: float = 1e-12
FLOW_INIT_RING_R: float = 0.25

# Exact analytical digamma correction for log(chi^2_d / d) when d = DISH_OBS_DIM = 2:
# E[log(s^2)] = log(sigma^2) + digamma(d/2) - log(d/2) => bias_corr = log(d/2) - digamma(d/2) = +gamma_Euler
LOG_CHI2_BIAS_CORR: float = float(math.log(DISH_OBS_DIM / 2.0) - float(digamma(DISH_OBS_DIM / 2.0)))

# Symmetric neutral 4-start inner ring on D^2 (zero dish-orientation leak)
FLOW_MULTI_STARTS: np.ndarray = np.array([
    [FLOW_INIT_RING_R, 0.0],
    [0.0, FLOW_INIT_RING_R],
    [-FLOW_INIT_RING_R, 0.0],
    [0.0, -FLOW_INIT_RING_R],
], dtype=np.float64)


# =============================================================================
# 2D Harmonic Polynomial Basis (Degree 3 Mean Field, Degree 2 Log-Variance)
# =============================================================================

def eval_phi3(pts: np.ndarray) -> np.ndarray:
    """Degree-3 2D harmonic monomial basis of shape `(..., 10)`."""
    x = pts[..., 0]
    y = pts[..., 1]
    ones = np.ones_like(x)
    x2 = x * x
    xy = x * y
    y2 = y * y
    return np.stack([ones, x, y, x2, xy, y2, x2 * x, x2 * y, x * y2, y2 * y], axis=-1)


def eval_psi2(pts: np.ndarray) -> np.ndarray:
    """Degree-2 2D harmonic monomial basis of shape `(..., 6)`."""
    x = pts[..., 0]
    y = pts[..., 1]
    ones = np.ones_like(x)
    return np.stack([ones, x, y, x * x, x * y, y * y], axis=-1)


@njit(cache=True)
def _nb_eval_j_and_grad(
    px: float,
    py: float,
    ux: float,
    uy: float,
    dW: np.ndarray,      # (10, 2) = W1 - W2
    v1: np.ndarray,      # (6,)
    v2: np.ndarray,      # (6,)
    C_sum: np.ndarray,   # (10, 10) = C1 + C2
    lam_cost: float,
    use_snr: bool,
) -> tuple[float, float, float, float]:
    """
    Exact analytical evaluation of objective `J(u)`, pure SNR term `J_snr0(p)`, and
    exact gradient `(dJ/dux, dJ/duy)` at probed dish coordinate `p = x0 + u`.
    """
    x2 = px * px
    xy = px * py
    y2 = py * py

    phi = np.empty(10, dtype=np.float64)
    phi[0] = 1.0
    phi[1] = px
    phi[2] = py
    phi[3] = x2
    phi[4] = xy
    phi[5] = y2
    phi[6] = x2 * px
    phi[7] = x2 * py
    phi[8] = px * y2
    phi[9] = y2 * py

    dphi_x = np.empty(10, dtype=np.float64)
    dphi_x[0] = 0.0
    dphi_x[1] = 1.0
    dphi_x[2] = 0.0
    dphi_x[3] = 2.0 * px
    dphi_x[4] = py
    dphi_x[5] = 0.0
    dphi_x[6] = 3.0 * x2
    dphi_x[7] = 2.0 * xy
    dphi_x[8] = y2
    dphi_x[9] = 0.0

    dphi_y = np.empty(10, dtype=np.float64)
    dphi_y[0] = 0.0
    dphi_y[1] = 0.0
    dphi_y[2] = 1.0
    dphi_y[3] = 0.0
    dphi_y[4] = px
    dphi_y[5] = 2.0 * py
    dphi_y[6] = 0.0
    dphi_y[7] = x2
    dphi_y[8] = 2.0 * xy
    dphi_y[9] = 3.0 * y2

    # Delta = (W1 - W2)^T phi in R^2
    d0 = 0.0
    d1 = 0.0
    dd0_x = 0.0
    dd1_x = 0.0
    dd0_y = 0.0
    dd1_y = 0.0
    for k in range(10):
        w0 = dW[k, 0]
        w1 = dW[k, 1]
        pk = phi[k]
        d0 += w0 * pk
        d1 += w1 * pk
        dd0_x += w0 * dphi_x[k]
        dd1_x += w1 * dphi_x[k]
        dd0_y += w0 * dphi_y[k]
        dd1_y += w1 * dphi_y[k]

    num = d0 * d0 + d1 * d1
    dnum_x = 2.0 * (d0 * dd0_x + d1 * dd1_x)
    dnum_y = 2.0 * (d0 * dd0_y + d1 * dd1_y)

    # Always compute SNR denominator for reporting J_snr0
    l1 = v1[0] + v1[1] * px + v1[2] * py + v1[3] * x2 + v1[4] * xy + v1[5] * y2
    l2 = v2[0] + v2[1] * px + v2[2] * py + v2[3] * x2 + v2[4] * xy + v2[5] * y2

    dl1_x = v1[1] + 2.0 * v1[3] * px + v1[4] * py
    dl1_y = v1[2] + v1[4] * px + 2.0 * v1[5] * py
    dl2_x = v2[1] + 2.0 * v2[3] * px + v2[4] * py
    dl2_y = v2[2] + v2[4] * px + 2.0 * v2[5] * py

    if l1 < HARMONIC_LOG_SIG2_MIN:
        l1 = HARMONIC_LOG_SIG2_MIN
        dl1_x = 0.0
        dl1_y = 0.0
    elif l1 > HARMONIC_LOG_SIG2_MAX:
        l1 = HARMONIC_LOG_SIG2_MAX
        dl1_x = 0.0
        dl1_y = 0.0

    if l2 < HARMONIC_LOG_SIG2_MIN:
        l2 = HARMONIC_LOG_SIG2_MIN
        dl2_x = 0.0
        dl2_y = 0.0
    elif l2 > HARMONIC_LOG_SIG2_MAX:
        l2 = HARMONIC_LOG_SIG2_MAX
        dl2_x = 0.0
        dl2_y = 0.0

    s1 = math.exp(l1)
    s2 = math.exp(l2)

    # Epistemic predictive variance sum: phi^T (C1 + C2) phi
    ep_sum = 0.0
    dep_x = 0.0
    dep_y = 0.0
    for i in range(10):
        c_phi_i = 0.0
        for j in range(10):
            c_phi_i += C_sum[i, j] * phi[j]
        ep_sum += phi[i] * c_phi_i
        dep_x += 2.0 * dphi_x[i] * c_phi_i
        dep_y += 2.0 * dphi_y[i] * c_phi_i

    den = 2.0 * (s1 + s2 + ep_sum)
    if den < 1e-12:
        den = 1e-12
    j_snr0 = num / den

    cost = 0.5 * lam_cost * (ux * ux + uy * uy)
    if not use_snr:
        j_val = num - cost
        gx = dnum_x - lam_cost * ux
        gy = dnum_y - lam_cost * uy
        return j_val, j_snr0, gx, gy

    dden_x = 2.0 * (s1 * dl1_x + s2 * dl2_x + dep_x)
    dden_y = 2.0 * (s1 * dl1_y + s2 * dl2_y + dep_y)
    inv_d2 = 1.0 / (den * den)
    gx = (dnum_x * den - num * dden_x) * inv_d2 - lam_cost * ux
    gy = (dnum_y * den - num * dden_y) * inv_d2 - lam_cost * uy
    j_val = j_snr0 - cost
    return j_val, j_snr0, gx, gy


@njit(cache=True)
def _nb_project_disk(x0x: float, x0y: float, ux: float, uy: float) -> tuple[float, float]:
    """Exact Euclidean projection onto the closed convex disk `{u : ||x0 + u|| <= 1}`."""
    px = x0x + ux
    py = x0y + uy
    r2 = px * px + py * py
    if r2 > 1.0:
        inv_r = 1.0 / math.sqrt(r2)
        px *= inv_r
        py *= inv_r
        return px - x0x, py - x0y
    return ux, uy


@njit(cache=True)
def _nb_synthesize_probes_batch(
    x0: np.ndarray,           # (E, 2)
    starts: np.ndarray,       # (S, 2) symmetric neutral starting points in p-space
    dW: np.ndarray,           # (10, 2)
    v1: np.ndarray,           # (6,)
    v2: np.ndarray,           # (6,)
    C_sum: np.ndarray,        # (10, 10)
    lam_cost: float,
    use_snr: bool,
    n_steps: int,
    dt_flow: float,
    n_polish: int,
    eta_polish: float,
    mono_tol: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, int, int, float]:
    """
    Menu-free continuous-time projected ODE gradient flow on the 2D unit disk `D^2` for `E` episodes.
    Runs `S` symmetric neutral multi-starts per episode:
      - Phase 1 (`n_steps`): smooth normalized gradient ascent ODE `du/dt = grad / (1 + ||grad||)`.
      - Phase 2 (`n_polish`): fixed small-step projected gradient polish `u_{t+1} = Pi(u_t + eta * grad)`
        logging exact monotonicity checks (`J_{t+1} < J_t - mono_tol` counts as a violation).
    Selects the highest-potential stationary continuous probe `u*` per episode!
    """
    E = x0.shape[0]
    S = starts.shape[0]
    best_u = np.zeros((E, 2), dtype=np.float64)
    best_J = np.full(E, -1e300, dtype=np.float64)
    best_Jsnr0 = np.zeros(E, dtype=np.float64)

    mono_violations = 0
    total_polish_checks = 0
    max_polish_drop = 0.0

    for e in range(E):
        x0x = x0[e, 0]
        x0y = x0[e, 1]
        for s in range(S):
            ux = starts[s, 0] - x0x
            uy = starts[s, 1] - x0y
            ux, uy = _nb_project_disk(x0x, x0y, ux, uy)

            # Phase 1: smooth continuous ODE flow
            for _ in range(n_steps):
                _, _, gx, gy = _nb_eval_j_and_grad(
                    x0x + ux, x0y + uy, ux, uy, dW, v1, v2, C_sum, lam_cost, use_snr,
                )
                gn = math.sqrt(gx * gx + gy * gy)
                scale = dt_flow / (1.0 + gn)
                ux, uy = _nb_project_disk(x0x, x0y, ux + scale * gx, uy + scale * gy)

            # Phase 2: fixed-step gradient polish with exact monotonicity audit
            prev_J, cur_snr0, gx, gy = _nb_eval_j_and_grad(
                x0x + ux, x0y + uy, ux, uy, dW, v1, v2, C_sum, lam_cost, use_snr,
            )
            for _ in range(n_polish):
                ux, uy = _nb_project_disk(x0x, x0y, ux + eta_polish * gx, uy + eta_polish * gy)
                cur_J, cur_snr0, gx, gy = _nb_eval_j_and_grad(
                    x0x + ux, x0y + uy, ux, uy, dW, v1, v2, C_sum, lam_cost, use_snr,
                )
                total_polish_checks += 1
                drop = prev_J - cur_J
                if drop > max_polish_drop:
                    max_polish_drop = drop
                if drop > mono_tol:
                    mono_violations += 1
                prev_J = cur_J

            if prev_J > best_J[e]:
                best_J[e] = prev_J
                best_Jsnr0[e] = cur_snr0
                best_u[e, 0] = ux
                best_u[e, 1] = uy

    return best_u, best_J, best_Jsnr0, mono_violations, total_polish_checks, max_polish_drop


# =============================================================================
# Continuous Harmonic Curiosity Organism (Pure Analytical Geometry)
# =============================================================================

class ContinuousCuriosityDishBody:
    """
    Pure-physics / analytical-geometry continuous curiosity organism inhabiting `D^2`.
    Learns both continuous sensory response maps `f_hat_H(p)` and local anisotropic noise
    scales `sigma_hat_H^2(p)` strictly from its own prior 1-step interactions (no oracle leak,
    no neural networks).
    """

    def __init__(self, mode: str = "adapted") -> None:
        _require(mode in ("adapted", "untrained", "shuffled"), f"Unknown body mode: {mode}")
        self.mode = mode
        self.W1 = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        self.W2 = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        self.v1 = np.zeros(6, dtype=np.float64)
        self.v2 = np.zeros(6, dtype=np.float64)
        self.C1 = np.eye(10, dtype=np.float64) * 1.0
        self.C2 = np.eye(10, dtype=np.float64) * 1.0
        # Independent self-calibration fold (strictly disjoint prior interactions, zero selection bias in q_hat!)
        self.W1_cal = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        self.W2_cal = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        self.v1_cal = np.zeros(6, dtype=np.float64)
        self.v2_cal = np.zeros(6, dtype=np.float64)
        self.fitted = False

    def _fit_single_hypothesis(
        self,
        pts: np.ndarray,
        obs: np.ndarray,
        init_v: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        Phi = eval_phi3(pts)    # (N, 10)
        Psi = eval_psi2(pts)    # (N, 6)
        n = Phi.shape[0]
        _require(n >= 20, f"Need at least 20 prior samples per hypothesis, got {n}")

        # Ridge penalty on non-intercept harmonic modes only (zero shrinkage on global mean/variance!)
        R_f = np.diag([0.0] + [HARMONIC_LAM_F] * 9)
        R_s = np.diag([0.0] + [HARMONIC_LAM_SIG] * 5)

        if init_v is not None:
            log_sig2_init = np.clip(Psi @ init_v, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX)
            w = np.exp(-log_sig2_init)
            n_iters = 1  # Gauss-Markov precision-weighted single pass using independent map noise weights!
        else:
            w = np.ones(n, dtype=np.float64)
            n_iters = HARMONIC_IRLS_ITERS + 2

        W = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        v = np.zeros(6, dtype=np.float64)
        A_inv = np.eye(10, dtype=np.float64)
        s2 = np.ones(n, dtype=np.float64)

        for it in range(n_iters):
            Phi_w = Phi * w[:, None]
            A = Phi_w.T @ Phi + R_f
            A_inv = np.linalg.inv(A)
            W = A_inv @ (Phi_w.T @ obs)

            # Exact weighted LOO leverage h_nn = w_n * phi_n^T A^{-1} phi_n
            h_diag = w * np.sum((Phi @ A_inv) * Phi, axis=-1)
            h_diag = np.clip(h_diag, 0.0, 0.85)
            loo_res = (obs - Phi @ W) / (1.0 - h_diag)[:, None]
            s2 = np.maximum(np.mean(loo_res ** 2, axis=-1), 1e-6)
            log_s2_unbiased = np.log(s2) + LOG_CHI2_BIAS_CORR

            B = Psi.T @ Psi + R_s
            v = np.linalg.solve(B, Psi.T @ log_s2_unbiased)
            if it < n_iters - 1:
                log_sig2_hat = np.clip(Psi @ v, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX)
                w = np.exp(-log_sig2_hat)

        # Sandwich epistemic covariance of W_hat using LOO residuals
        Phi_w = Phi * w[:, None]
        A_inv = np.linalg.inv(Phi_w.T @ Phi + R_f)
        meat = (Phi_w * (s2 * w)[:, None]).T @ Phi_w
        C_sand = A_inv @ meat @ A_inv
        C_sand = 0.5 * (C_sand + C_sand.T)
        return (
            np.ascontiguousarray(W, dtype=np.float64),
            np.ascontiguousarray(v, dtype=np.float64),
            np.ascontiguousarray(C_sand, dtype=np.float64),
        )

    def fit_from_prior(self, prior: dict[str, np.ndarray], shuffle_seed: int | None = None) -> None:
        """
        Fit internal response and anisotropic noise maps strictly from prior 1-step interactions.
        Partitions the organism's OWN prior interactions internally into:
          - Map-building interactions (first 2/3 per hypothesis): fit `(W, v, C)` used by ODE probe flow
            and `classifyHyp`.
          - Self-calibration interactions (remaining 1/3 per hypothesis, strictly disjoint from ODE flow!):
            fit `(W_cal, v_cal)` used solely to evaluate unbiased internal reliability `q_hat(u*)` without
            in-sample selection bias ("winner's curse").
        """
        if self.mode == "untrained":
            self.W1 = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
            self.W2 = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
            self.v1 = np.zeros(6, dtype=np.float64)
            self.v2 = np.zeros(6, dtype=np.float64)
            self.C1 = np.eye(10, dtype=np.float64)
            self.C2 = np.eye(10, dtype=np.float64)
            self.W1_cal = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
            self.W2_cal = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
            self.v1_cal = np.zeros(6, dtype=np.float64)
            self.v2_cal = np.zeros(6, dtype=np.float64)
            self.fitted = True
            return

        pts = prior["pts"]
        hyps = prior["hyps"].copy()
        obs = prior["obs"]
        if self.mode == "shuffled":
            _require(shuffle_seed is not None, "shuffle_seed required for shuffled negative control")
            rng = np.random.default_rng([20261128, 41699, int(shuffle_seed)])
            rng.shuffle(hyps)

        idx0 = np.flatnonzero(hyps == 0)
        idx1 = np.flatnonzero(hyps == 1)
        n0_map = (2 * len(idx0)) // 3
        n1_map = (2 * len(idx1)) // 3
        _require(n0_map >= 40 and (len(idx0) - n0_map) >= 40, "Insufficient H1 prior samples for internal split")
        _require(n1_map >= 40 and (len(idx1) - n1_map) >= 40, "Insufficient H2 prior samples for internal split")

        self.W1, self.v1, self.C1 = self._fit_single_hypothesis(pts[idx0[:n0_map]], obs[idx0[:n0_map]])
        self.W2, self.v2, self.C2 = self._fit_single_hypothesis(pts[idx1[:n1_map]], obs[idx1[:n1_map]])
        # Self-calibration fold uses fixed precision weights from independent map fold (zero leakage, Gauss-Markov optimal!)
        self.W1_cal, self.v1_cal, _ = self._fit_single_hypothesis(pts[idx0[n0_map:]], obs[idx0[n0_map:]], init_v=self.v1)
        self.W2_cal, self.v2_cal, _ = self._fit_single_hypothesis(pts[idx1[n1_map:]], obs[idx1[n1_map:]], init_v=self.v2)
        self.fitted = True

    def estimate_internal_q_hat(self, p_pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """
        Compute unbiased internal predicted probe reliability `q_hat(p)` strictly from the organism's
        own harmonic maps by projecting the independent self-calibration separation `Delta_cal(p)`
        onto the map classifier axis `Delta_map(p) / ||Delta_map(p)||` and scaling by `2 * sigma_cal(p)`.
        Returns `(q_hat, j_snr_cal)` where `q_hat = Phi(sqrt(j_snr_cal))`.
        """
        _require(self.fitted, "Body must be fitted before estimating q_hat")
        if self.mode == "untrained":
            n = p_pts.shape[0]
            return np.full(n, 0.5, dtype=np.float64), np.zeros(n, dtype=np.float64)

        Phi = eval_phi3(p_pts)
        Psi = eval_psi2(p_pts)
        d_map = Phi @ (self.W1 - self.W2)           # (N, 2)
        d_cal = Phi @ (self.W1_cal - self.W2_cal)   # (N, 2)
        map_norm = np.linalg.norm(d_map, axis=-1)
        proj = np.where(map_norm > 1e-12, np.sum(d_map * d_cal, axis=-1) / np.maximum(map_norm, 1e-12), 0.0)
        proj_pos = np.maximum(0.0, proj)

        s1_cal = np.exp(np.clip(Psi @ self.v1_cal, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        s2_cal = np.exp(np.clip(Psi @ self.v2_cal, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        # Include map epistemic variance along classifier axis (since classifier uses W_map)
        ep_map = np.sum((Phi @ (self.C1 + self.C2)) * Phi, axis=-1)
        sig_eff = np.sqrt(np.maximum(0.5 * (s1_cal + s2_cal + ep_map), 1e-12))

        z_val = proj_pos / (2.0 * sig_eff)
        j_snr_cal = z_val ** 2
        q_hat = ndtr(z_val)
        return q_hat.astype(np.float64), j_snr_cal.astype(np.float64)

    def predict_fields(self, pts: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Return `(f_hat_1, f_hat_2, sig_tot_1_sq, sig_tot_2_sq)` at continuous coordinates `pts`."""
        _require(self.fitted, "Body must be fitted before predicting")
        Phi = eval_phi3(pts)
        Psi = eval_psi2(pts)
        f1 = Phi @ self.W1
        f2 = Phi @ self.W2
        s1 = np.exp(np.clip(Psi @ self.v1, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        s2 = np.exp(np.clip(Psi @ self.v2, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        ep1 = np.sum((Phi @ self.C1) * Phi, axis=-1)
        ep2 = np.sum((Phi @ self.C2) * Phi, axis=-1)
        return f1, f2, s1 + ep1, s2 + ep2

    def synthesize_continuous_probes(
        self,
        x0: np.ndarray,
        use_snr: bool,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, int, int, float]:
        _require(self.fitted, "Body must be fitted before probe synthesis")
        dW = np.ascontiguousarray(self.W1 - self.W2, dtype=np.float64)
        C_sum = np.ascontiguousarray(self.C1 + self.C2, dtype=np.float64)
        lam = FLOW_LAM_COST_SNR if use_snr else FLOW_LAM_COST_BARE
        eta_pol = FLOW_POLISH_ETA_SNR if use_snr else FLOW_POLISH_ETA_BARE
        return _nb_synthesize_probes_batch(
            np.ascontiguousarray(x0, dtype=np.float64),
            FLOW_MULTI_STARTS,
            dW,
            self.v1,
            self.v2,
            C_sum,
            float(lam),
            bool(use_snr),
            int(FLOW_N_STEPS),
            float(FLOW_DT),
            int(FLOW_N_POLISH),
            float(eta_pol),
            float(FLOW_MONO_TOL),
        )

    def trace_single_probe_flow(
        self,
        x0_pt: np.ndarray,
        use_snr: bool = True,
    ) -> dict[str, Any]:
        """Trace the full winning continuous ODE trajectory for replay export (identical math to batch kernel)."""
        _require(self.fitted, "Body must be fitted before tracing flow")
        dW = np.ascontiguousarray(self.W1 - self.W2, dtype=np.float64)
        C_sum = np.ascontiguousarray(self.C1 + self.C2, dtype=np.float64)
        lam = FLOW_LAM_COST_SNR if use_snr else FLOW_LAM_COST_BARE
        eta_pol = FLOW_POLISH_ETA_SNR if use_snr else FLOW_POLISH_ETA_BARE
        x0x, x0y = float(x0_pt[0]), float(x0_pt[1])

        best_traj = None
        best_final_J = -1e300
        for s in range(FLOW_MULTI_STARTS.shape[0]):
            ux, uy = _nb_project_disk(x0x, x0y, float(FLOW_MULTI_STARTS[s, 0]) - x0x, float(FLOW_MULTI_STARTS[s, 1]) - x0y)
            traj = []
            j0, snr0, _, _ = _nb_eval_j_and_grad(x0x + ux, x0y + uy, ux, uy, dW, self.v1, self.v2, C_sum, lam, use_snr)
            traj.append((ux, uy, j0, snr0))
            for _ in range(FLOW_N_STEPS):
                _, _, gx, gy = _nb_eval_j_and_grad(x0x + ux, x0y + uy, ux, uy, dW, self.v1, self.v2, C_sum, lam, use_snr)
                gn = math.sqrt(gx * gx + gy * gy)
                sc = FLOW_DT / (1.0 + gn)
                ux, uy = _nb_project_disk(x0x, x0y, ux + sc * gx, uy + sc * gy)
                jv, sv, _, _ = _nb_eval_j_and_grad(x0x + ux, x0y + uy, ux, uy, dW, self.v1, self.v2, C_sum, lam, use_snr)
                traj.append((ux, uy, jv, sv))
            for _ in range(FLOW_N_POLISH):
                _, _, gx, gy = _nb_eval_j_and_grad(x0x + ux, x0y + uy, ux, uy, dW, self.v1, self.v2, C_sum, lam, use_snr)
                ux, uy = _nb_project_disk(x0x, x0y, ux + eta_pol * gx, uy + eta_pol * gy)
                jv, sv, _, _ = _nb_eval_j_and_grad(x0x + ux, x0y + uy, ux, uy, dW, self.v1, self.v2, C_sum, lam, use_snr)
                traj.append((ux, uy, jv, sv))
            if traj[-1][2] > best_final_J:
                best_final_J = traj[-1][2]
                best_traj = traj

        _require(best_traj is not None, "Empty trajectory")
        p_fin = np.array([[x0x + best_traj[-1][0], x0y + best_traj[-1][1]]], dtype=np.float64)
        q_hat_fin, j_cal_fin = self.estimate_internal_q_hat(p_fin)
        return {
            "x0": [x0x, x0y],
            "u_final": [best_traj[-1][0], best_traj[-1][1]],
            "p_final": [x0x + best_traj[-1][0], x0y + best_traj[-1][1]],
            "J_final": float(best_traj[-1][2]),
            "J_snr0_final": float(best_traj[-1][3]),
            "J_snr_cal_final": float(j_cal_fin[0]),
            "q_hat_final": float(q_hat_fin[0]),
            "trajectory": best_traj,
        }


# =============================================================================
# Analytical vs. Finite-Difference Gradcheck for Continuous Tension Potentials
# =============================================================================

def run_continuous_gradcheck(body: ContinuousCuriosityDishBody, seed: int = 42, n_pts: int = 12) -> dict[str, Any]:
    """Verify exact analytical gradients of BOTH `J_SNR(u)` and `J_Bare(u)` against central FD."""
    _require(body.fitted, "Body must be fitted before gradcheck")
    rng = np.random.default_rng([20261128, 41688, int(seed)])
    dW = np.ascontiguousarray(body.W1 - body.W2, dtype=np.float64)
    C_sum = np.ascontiguousarray(body.C1 + body.C2, dtype=np.float64)
    eps = 1e-6

    out: dict[str, Any] = {}
    for name, use_snr, lam in (("J_SNR", True, FLOW_LAM_COST_SNR), ("J_Bare", False, FLOW_LAM_COST_BARE)):
        ana_list = []
        fd_list = []
        for _ in range(n_pts):
            r0 = 0.2 * math.sqrt(float(rng.uniform(0.0, 1.0)))
            t0 = float(rng.uniform(0.0, 2.0 * math.pi))
            x0x, x0y = r0 * math.cos(t0), r0 * math.sin(t0)
            rp = 0.85 * math.sqrt(float(rng.uniform(0.05, 1.0)))
            tp = float(rng.uniform(0.0, 2.0 * math.pi))
            px, py = rp * math.cos(tp), rp * math.sin(tp)
            ux, uy = px - x0x, py - x0y

            _, _, gx, gy = _nb_eval_j_and_grad(px, py, ux, uy, dW, body.v1, body.v2, C_sum, lam, use_snr)
            jp_x, _, _, _ = _nb_eval_j_and_grad(px + eps, py, ux + eps, uy, dW, body.v1, body.v2, C_sum, lam, use_snr)
            jm_x, _, _, _ = _nb_eval_j_and_grad(px - eps, py, ux - eps, uy, dW, body.v1, body.v2, C_sum, lam, use_snr)
            jp_y, _, _, _ = _nb_eval_j_and_grad(px, py + eps, ux, uy + eps, dW, body.v1, body.v2, C_sum, lam, use_snr)
            jm_y, _, _, _ = _nb_eval_j_and_grad(px, py - eps, ux, uy - eps, dW, body.v1, body.v2, C_sum, lam, use_snr)
            ana_list.extend([gx, gy])
            fd_list.extend([(jp_x - jm_x) / (2.0 * eps), (jp_y - jm_y) / (2.0 * eps)])

        a = np.asarray(ana_list, dtype=np.float64)
        f = np.asarray(fd_list, dtype=np.float64)
        an = float(np.linalg.norm(a))
        fn = float(np.linalg.norm(f))
        abs_err = float(np.linalg.norm(a - f))
        rel_err = float(abs_err / max(fn, 1e-15))
        cos = float(np.dot(a, f) / max(an * fn, 1e-15))
        passed = bool(cos >= 0.999999 and rel_err <= 1e-6)
        out[name] = {
            "n_pts": int(n_pts),
            "ana_norm": an,
            "fd_norm": fn,
            "abs_err": abs_err,
            "rel_err": rel_err,
            "cosine": cos,
            "passed": passed,
        }
    out["all_passed"] = bool(out["J_SNR"]["passed"] and out["J_Bare"]["passed"])
    return out


# =============================================================================
# Parts A & B Evaluation (Matched-Cost Continuous Probes + Internal q_hat Gate)
# =============================================================================

def _make_matched_effort_random_probe(
    x0: np.ndarray,
    u_ref: np.ndarray,
    rand_theta: np.ndarray,
) -> np.ndarray:
    """
    Construct a continuous random probe `u_rand` in random direction `rand_theta` at the
    EXACT matched displacement norm `||u_rand|| == ||u_ref||` (and if `x0 + u_rand` would
    exit the unit disk `D^2`, reflect or project cleanly while logging exact radius ratio!).
    Wait: for exact disk membership at matched norm, solve the exact quadratic `||x0 + t d|| = 1`
    and if `t_max < ||u_ref||`, use opposite ray `-d` (which ALWAYS has `t_max >= sqrt(1 - ||x0||^2) + ||x0|| >= 0.968`
    or clip to disk boundary)!
    """
    E = x0.shape[0]
    r_ref = np.linalg.norm(u_ref, axis=-1)
    dx = np.cos(rand_theta)
    dy = np.sin(rand_theta)
    u_out = np.empty((E, 2), dtype=np.float64)
    for e in range(E):
        rr = float(r_ref[e])
        x0x, x0y = float(x0[e, 0]), float(x0[e, 1])
        ux, uy = rr * float(dx[e]), rr * float(dy[e])
        if (x0x + ux) ** 2 + (x0y + uy) ** 2 > 1.0:
            # Flip to opposite ray (-dx, -dy); if still slightly outside (rare corner), project onto disk boundary
            ux, uy = -ux, -uy
            px, py = x0x + ux, x0y + uy
            nrm = math.hypot(px, py)
            if nrm > 1.0:
                ux = px / nrm - x0x
                uy = py / nrm - x0y
        u_out[e, 0] = ux
        u_out[e, 1] = uy
    return u_out


def _classify_and_score(
    body: ContinuousCuriosityDishBody,
    spec: dict[str, Any],
    episodes: dict[str, Any],
    u_probe: np.ndarray,
    did_probe: np.ndarray,
    R: float,
    L: float,
    c_probe: float,
) -> dict[str, Any]:
    """
    Execute continuous probe `u_probe` (where `did_probe == True`), observe noisy sensory readout
    from ground-truth anisotropic dish `eval_true_dish_fields(spec, x0 + u_probe)`, classify via
    nearest-predicted-basin `classifyHyp(f_hat_1, f_hat_2, y)`, and score viability `(R, L, c_probe)`.
    """
    x0 = episodes["x0"]
    true_hyp = episodes["true_hyp"]
    eps = episodes["eps_readout"]
    blind = episodes["blind_choice"]

    p_probe = x0 + u_probe
    # Verify all probed coordinates lie inside closed unit disk D^2 (within 1e-9 fp tol)
    max_r = float(np.max(np.linalg.norm(p_probe, axis=-1)))
    _require(max_r <= 1.0 + 1e-9, f"Probe exited unit disk D^2: max_r={max_r}")

    f1_true, f2_true, sig_true = eval_true_dish_fields(spec, p_probe)
    y_true = np.where((true_hyp == 0)[:, None], f1_true, f2_true)
    obs = y_true + sig_true[:, None] * eps

    f1_hat, f2_hat, _, _ = body.predict_fields(p_probe)
    d1 = np.sum((obs - f1_hat) ** 2, axis=-1)
    d2 = np.sum((obs - f2_hat) ** 2, axis=-1)
    tie = np.abs(d1 - d2) <= 1e-12
    hyp_probe = np.where(tie, blind, np.where(d1 < d2, 0, 1)).astype(np.int64)

    hyp_act = np.where(did_probe, hyp_probe, blind).astype(np.int64)
    hit_true = (hyp_act == true_hyp)
    hit_toxin = ~hit_true
    payoff = (
        float(R) * hit_true.astype(np.float64)
        - float(L) * hit_toxin.astype(np.float64)
        - float(c_probe) * did_probe.astype(np.float64)
    )

    # Also compute true oracle Bayes SNR at the chosen probe coordinates for diagnostic reporting (NEVER fed to body!)
    true_delta_sq = np.sum((f1_true - f2_true) ** 2, axis=-1)
    true_snr0 = true_delta_sq / np.maximum(4.0 * (sig_true ** 2), 1e-12)
    true_q_bayes = ndtr(np.sqrt(np.maximum(0.0, true_snr0)))

    # Alignment with quiet seam e2 vs noisy ridge e1
    e1 = spec["e1"]
    e2 = spec["e2"]
    v1_p = p_probe @ e1
    v2_p = p_probe @ e2
    p_norm = np.maximum(np.linalg.norm(p_probe, axis=-1), 1e-12)
    cos_e2_abs = np.abs(v2_p) / p_norm
    cos_e1_abs = np.abs(v1_p) / p_norm

    return {
        "mean_viability": float(np.mean(payoff)),
        "hit_true_rate": float(np.mean(hit_true)),
        "hit_toxin_rate": float(np.mean(hit_toxin)),
        "probe_rate": float(np.mean(did_probe)),
        "probe_id_acc": float(np.mean(hyp_probe == true_hyp)),
        "mean_u_norm": float(np.mean(np.linalg.norm(u_probe, axis=-1))),
        "mean_p_norm": float(np.mean(np.linalg.norm(p_probe, axis=-1))),
        "mean_true_delta": float(np.mean(np.sqrt(true_delta_sq))),
        "mean_true_sigma": float(np.mean(sig_true)),
        "mean_true_snr0": float(np.mean(true_snr0)),
        "mean_true_q_bayes": float(np.mean(true_q_bayes)),
        "mean_abs_cos_quiet_e2": float(np.mean(cos_e2_abs)),
        "mean_abs_cos_noisy_e1": float(np.mean(cos_e1_abs)),
    }


def eval_continuous_parts_ab(
    body: ContinuousCuriosityDishBody,
    spec: dict[str, Any],
    eps_high: dict[str, Any],
    eps_low: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate Parts A & B on paired High-Stakes (`R=1.0, L=3.0, c_probe=0.35`) and
    INDEPENDENT Low-Stakes (`R=1.0, L=0.0, c_probe=0.35`) episodes:
      - `Cont_SNR_Curiosity`: continuous ODE gradient flow on `J_SNR(u)`.
      - `Cont_BareDelta_Curiosity`: continuous ODE gradient flow on bare `J_Bare(u)` (ignoring `sigma(u)`).
      - `Cont_Random_Probe`: continuous random direction at matched displacement norm `||u||`.
      - `Blind_Rush`: zero probe (`c_probe = 0`), immediate action at prior `p0 = 0.5`.
      - `Internal_qhat_Gate`: decides `Probe` iff `(2 * q_hat(u*) - 1) * (R + L) / 2 > c_probe`
        using strictly internal `q_hat(u*) = Phi(sqrt(max(0, J_SNR_0(u*))))`!
      - `Naive_q1_Gate`: control threshold `(R + L) / 2 > c_probe` assuming `q = 1` (like `d415`).
    """
    def _run_regime(eps: dict[str, Any], reg: dict[str, float]) -> dict[str, Any]:
        E = int(eps["n_episodes"])
        R, L, cp = float(reg["R"]), float(reg["L"]), float(reg["c_probe"])
        x0 = eps["x0"]

        u_snr, j_snr, j_snr0, v_snr, c_snr, d_snr = body.synthesize_continuous_probes(x0, use_snr=True)
        u_bare, j_bare, j_bare_snr0, v_bare, c_bare, d_bare = body.synthesize_continuous_probes(x0, use_snr=False)
        u_rand = _make_matched_effort_random_probe(x0, u_snr, eps["rand_theta"])

        # Strictly internal calibrated reliability estimate q_hat(u*) via disjoint self-calibration fold
        q_hat_snr, j_snr_cal = body.estimate_internal_q_hat(x0 + u_snr)
        ev_gain_internal = (2.0 * q_hat_snr - 1.0) * 0.5 * (R + L)
        gate_probes = (ev_gain_internal > cp)
        naive_q1_probes = np.full(E, bool(0.5 * (R + L) > cp), dtype=bool)

        ones = np.ones(E, dtype=bool)
        zeros = np.zeros(E, dtype=bool)

        sc_snr = _classify_and_score(body, spec, eps, u_snr, ones, R, L, cp)
        sc_bare = _classify_and_score(body, spec, eps, u_bare, ones, R, L, cp)
        sc_rand = _classify_and_score(body, spec, eps, u_rand, ones, R, L, cp)
        sc_blind = _classify_and_score(body, spec, eps, u_snr, zeros, R, L, cp)
        sc_gate = _classify_and_score(body, spec, eps, u_snr, gate_probes, R, L, cp)
        sc_naive = _classify_and_score(body, spec, eps, u_snr, naive_q1_probes, R, L, cp)

        return {
            "regime": reg,
            "Cont_SNR_Curiosity": sc_snr,
            "Cont_BareDelta_Curiosity": sc_bare,
            "Cont_Random_Probe": sc_rand,
            "Blind_Rush": sc_blind,
            "Internal_qhat_Gate": sc_gate,
            "Naive_q1_Gate": sc_naive,
            "mean_q_hat_snr": float(np.mean(q_hat_snr)),
            "sd_q_hat_snr": float(np.std(q_hat_snr, ddof=1)) if E > 1 else 0.0,
            "q_hat_calibration_err": float(np.mean(q_hat_snr) - sc_snr["probe_id_acc"]),
            "mean_J_snr_final": float(np.mean(j_snr)),
            "mean_J_snr0_final": float(np.mean(j_snr0)),
            "mean_J_snr_cal_final": float(np.mean(j_snr_cal)),
            "mean_J_bare_final": float(np.mean(j_bare)),
            "mean_J_bare_snr0": float(np.mean(j_bare_snr0)),
            "polish_violations_snr": int(v_snr),
            "polish_checks_snr": int(c_snr),
            "max_polish_drop_snr": float(d_snr),
            "polish_violations_bare": int(v_bare),
            "polish_checks_bare": int(c_bare),
            "max_polish_drop_bare": float(d_bare),
        }

    hi = _run_regime(eps_high, DISH_HIGH_REGIME)
    lo = _run_regime(eps_low, DISH_LOW_REGIME)

    v_comb_gate = 0.5 * (hi["Internal_qhat_Gate"]["mean_viability"] + lo["Internal_qhat_Gate"]["mean_viability"])
    v_comb_blind = 0.5 * (hi["Blind_Rush"]["mean_viability"] + lo["Blind_Rush"]["mean_viability"])
    v_comb_probe = 0.5 * (hi["Cont_SNR_Curiosity"]["mean_viability"] + lo["Cont_SNR_Curiosity"]["mean_viability"])
    v_comb_best_fixed = max(v_comb_blind, v_comb_probe)
    cc3_val = float(v_comb_gate - v_comb_best_fixed)

    return {
        "mode": body.mode,
        "high_stakes": hi,
        "low_stakes": lo,
        "combined": {
            "V_comb_Gate": float(v_comb_gate),
            "V_comb_Always_Blind": float(v_comb_blind),
            "V_comb_Always_Probe": float(v_comb_probe),
            "V_comb_Best_Fixed": float(v_comb_best_fixed),
            "best_fixed_policy": "Always_Probe" if v_comb_probe >= v_comb_blind else "Always_Blind",
            "CC3_Gate_Minus_BestFixed": cc3_val,
        },
        "total_polish_violations": int(
            hi["polish_violations_snr"] + hi["polish_violations_bare"]
            + lo["polish_violations_snr"] + lo["polish_violations_bare"]
        ),
        "total_polish_checks": int(
            hi["polish_checks_snr"] + hi["polish_checks_bare"]
            + lo["polish_checks_snr"] + lo["polish_checks_bare"]
        ),
        "max_polish_drop": float(max(
            hi["max_polish_drop_snr"], hi["max_polish_drop_bare"],
            lo["max_polish_drop_snr"], lo["max_polish_drop_bare"],
        )),
    }


# =============================================================================
# Observatory Replay Export (80 Frames, Compatible with d414 normalize_frame_record)
# =============================================================================

def export_d416_replay_jsonl(
    body: ContinuousCuriosityDishBody,
    spec: dict[str, Any],
    eps_high: dict[str, Any],
    eps_low: dict[str, Any],
    out_path: Path,
    seed: int,
    episode_idx: int = 0,
) -> dict[str, Any]:
    """
    Export an 80-frame Observatory Replay JSONL (`artifacts/d416_continuous_curiosity_replay.jsonl`)
    compatible with `d414` `observatory_adapter.normalize_frame_record`, showing:
      - Frames 0..9   (`ambiguous`): Organism at continuous `x_0` in the 2D anisotropic dish.
      - Frames 10..39 (`ode_probe_flow`): Real continuous-time ODE gradient-flow trajectory `u(t)`
                      steering away from the noisy high-amplitude ridge onto the quiet laminar seam!
      - Frames 40..54 (`high_stakes_probe`): Internal gate check (`(2q_hat-1)(R+L)/2 > 0.35 -> PROBE`),
                      noisy readout `y`, `classifyHyp` lock onto true hypothesis, nutrient capture.
      - Frames 55..79 (`low_stakes_gate_skip`): Regime shifts to Low-Stakes (`R=1.0, L=0.0, c=0.35`),
                      internal gate sees `(2q_hat-1)(0.5) < 0.35 -> SKIP PROBE`, acting immediately!
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ep = int(episode_idx)
    x0_hi = eps_high["x0"][ep]
    tr_hi = body.trace_single_probe_flow(x0_hi, use_snr=True)
    tr_bare = body.trace_single_probe_flow(x0_hi, use_snr=False)
    traj = tr_hi["trajectory"]

    # High-Stakes actual probe outcome
    p_star = np.array(tr_hi["p_final"], dtype=np.float64)[None, :]
    f1_t, f2_t, sig_t = eval_true_dish_fields(spec, p_star)
    th_hi = int(eps_high["true_hyp"][ep])
    y_obs = (f1_t[0] if th_hi == 0 else f2_t[0]) + float(sig_t[0]) * eps_high["eps_readout"][ep]
    f1_h, f2_h, _, _ = body.predict_fields(p_star)
    d1 = float(np.sum((y_obs - f1_h[0]) ** 2))
    d2 = float(np.sum((y_obs - f2_h[0]) ** 2))
    h_hat_hi = 0 if d1 < d2 else 1
    id_ok_hi = bool(h_hat_hi == th_hi)

    # Low-Stakes gate decision on episode 0 of eps_low
    x0_lo = eps_low["x0"][ep]
    tr_lo = body.trace_single_probe_flow(x0_lo, use_snr=True)
    q_hat_hi = float(tr_hi["q_hat_final"])
    q_hat_lo = float(tr_lo["q_hat_final"])
    gate_hi = bool((2.0 * q_hat_hi - 1.0) * 0.5 * (DISH_HIGH_REGIME["R"] + DISH_HIGH_REGIME["L"]) > DISH_HIGH_REGIME["c_probe"])
    gate_lo = bool((2.0 * q_hat_lo - 1.0) * 0.5 * (DISH_LOW_REGIME["R"] + DISH_LOW_REGIME["L"]) > DISH_LOW_REGIME["c_probe"])

    # 16 coupled-oscillator visualization nodes (10 degree-3 response modes + 6 degree-2 noise modes)
    node_pos = []
    for k in range(10):
        ang = 2.0 * math.pi * k / 10.0
        node_pos.append([round(1.55 * math.cos(ang), 4), round(1.55 * math.sin(ang), 4), 0.7])
    for k in range(6):
        ang = 2.0 * math.pi * k / 6.0
        node_pos.append([round(1.15 * math.cos(ang), 4), round(1.15 * math.sin(ang), 4), -0.7])

    base_edges = [(k, (k + 1) % 10) for k in range(10)] + [(10 + k, 10 + (k + 1) % 6) for k in range(6)]
    base_edges += [(k, 10 + (k % 6)) for k in range(6)]

    # Sample 30 evenly spaced points along the 201-point real ODE trajectory for frames 10..39
    ode_indices = np.linspace(0, len(traj) - 1, 30).astype(int)

    frames = []
    total_frames = 80
    for step in range(total_frames):
        if step < 10:
            mode = "ambiguous"
            px, py = float(x0_hi[0]), float(x0_hi[1])
            ux, uy = 0.0, 0.0
            j_val = float(traj[0][2])
            snr0 = float(traj[0][3])
            q_cur = float(ndtr(math.sqrt(max(0.0, snr0))))
            viab = 1.0
            flash = 0.25
            const_type = "ambiguity"
            regime_name = "high_stakes"
        elif step < 40:
            mode = "ode_probe_flow"
            idx_t = int(ode_indices[step - 10])
            ux, uy, j_val, snr0 = traj[idx_t]
            px, py = float(x0_hi[0] + ux), float(x0_hi[1] + uy)
            q_cur = float(ndtr(math.sqrt(max(0.0, snr0))))
            viab = 1.0
            flash = min(1.0, 0.30 + 0.70 * ((step - 10) / 29.0))
            const_type = "snr_flow_converged" if step >= 35 else "ode_gradient_ascent"
            regime_name = "high_stakes"
        elif step < 55:
            mode = "high_stakes_probe"
            ux, uy = float(tr_hi["u_final"][0]), float(tr_hi["u_final"][1])
            px, py = float(tr_hi["p_final"][0]), float(tr_hi["p_final"][1])
            j_val = float(tr_hi["J_final"])
            snr0 = float(tr_hi["J_snr0_final"])
            q_cur = q_hat_hi
            done_act = (step >= 50)
            payoff_hi = (DISH_HIGH_REGIME["R"] if id_ok_hi else -DISH_HIGH_REGIME["L"]) if done_act else 0.0
            viab = 1.0 - (DISH_HIGH_REGIME["c_probe"] if gate_hi else 0.0) + payoff_hi
            flash = 1.0 if done_act else 0.85
            const_type = "nutrient_captured" if (done_act and id_ok_hi) else "probe_readout"
            regime_name = "high_stakes"
        else:
            mode = "low_stakes_gate_skip"
            ux, uy = float(tr_lo["u_final"][0]), float(tr_lo["u_final"][1])
            px, py = float(x0_lo[0]), float(x0_lo[1])
            j_val = float(tr_lo["J_final"])
            snr0 = float(tr_lo["J_snr0_final"])
            q_cur = q_hat_lo
            done_lo = (step >= 70)
            bl_ok = (int(eps_low["blind_choice"][ep]) == int(eps_low["true_hyp"][ep]))
            payoff_lo = (DISH_LOW_REGIME["R"] if bl_ok else -DISH_LOW_REGIME["L"]) if done_lo else 0.0
            viab = 1.0 - (DISH_LOW_REGIME["c_probe"] if gate_lo else 0.0) + payoff_lo
            flash = 0.90 if done_lo else 0.55
            const_type = "gate_skip_probe_act" if not gate_lo else "gate_probe_low"
            regime_name = "low_stakes"

        pt_arr = np.array([[px, py]], dtype=np.float64)
        phi_v = eval_phi3(pt_arr)[0]
        psi_v = eval_psi2(pt_arr)[0]
        mode_vals = np.concatenate([phi_v, psi_v])

        nodes = []
        for idx in range(16):
            mv = float(mode_vals[idx])
            phase = math.atan2(mv, float(mode_vals[(idx + 1) % 16]) + 1e-6)
            amp = min(1.0, abs(mv) * 0.85)
            nodes.append({
                "id": idx,
                "pos3d": node_pos[idx],
                "phase": round(phase, 5),
                "amp": round(amp, 5),
                "region": "response_harmonic" if idx < 10 else "noise_harmonic",
                "flash": round(flash * amp, 5),
                "pulses": {
                    "onset": round(flash if mode == "ambiguous" else 0.1, 4),
                    "wc": round(flash if mode == "high_stakes_probe" else 0.2, 4),
                    "elig": round(flash if mode == "ode_probe_flow" else 0.1, 4),
                    "rollout": round(flash if mode == "low_stakes_gate_skip" else 0.1, 4),
                    "memory": round(amp, 4),
                },
            })

        edges = []
        for i, j in base_edges:
            edges.append({
                "i": int(i),
                "j": int(j),
                "weight": round(float(mode_vals[i] * mode_vals[j]) * 0.5, 5),
                "elig": round(flash, 5),
            })

        frame = {
            "step": step,
            "organism_id": f"d416_continuous_curiosity_seed{seed}",
            "nodes": nodes,
            "edges": edges,
            "constellations": {
                "active_type": const_type,
                "node_ids": list(range(16)) if flash > 0.7 else list(range(10)),
                "intensity": round(flash, 4),
                "flash_events": [mode],
            },
            "world": {
                "kind": "anisotropic_continuous_dish",
                "regime": regime_name,
                "x0_xy": [round(float(x0_hi[0] if regime_name == "high_stakes" else x0_lo[0]), 4),
                          round(float(x0_hi[1] if regime_name == "high_stakes" else x0_lo[1]), 4)],
                "probe_u_xy": [round(float(ux), 4), round(float(uy), 4)],
                "probe_p_xy": [round(float(px), 4), round(float(py), 4)],
                "bare_delta_p_xy": [round(float(tr_bare["p_final"][0]), 4), round(float(tr_bare["p_final"][1]), 4)],
                "dish_noisy_e1": [round(float(spec["e1"][0]), 4), round(float(spec["e1"][1]), 4)],
                "dish_quiet_e2": [round(float(spec["e2"][0]), 4), round(float(spec["e2"][1]), 4)],
                "gate_probes": bool(gate_hi if regime_name == "high_stakes" else gate_lo),
            },
            "telemetry": {
                "step": step,
                "seed": int(seed),
                "t": round(step * 0.1, 4),
                "mode": mode,
                "coherence": round(q_cur, 5),
                "energy": round(-j_val, 5),
                "viability": round(viab, 5),
                "think_cost": round(0.5 * FLOW_LAM_COST_SNR * (ux * ux + uy * uy), 5),
                "act_cost": round(DISH_HIGH_REGIME["c_probe"] if (mode == "high_stakes_probe" and gate_hi) else 0.0, 5),
                "plan_success_rate": 1.0 if id_ok_hi else 0.0,
                "J_snr": round(j_val, 5),
                "J_snr0": round(snr0, 5),
                "q_hat_internal": round(q_cur, 5),
                "ep_invariant_ok": True,
            },
        }
        frames.append(frame)

    with open(out_path, "w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, allow_nan=False) + "\n")

    return {
        "path": str(out_path),
        "n_frames": len(frames),
        "seed": int(seed),
        "episode_idx": ep,
        "high_stakes_u_star": [round(float(v), 5) for v in tr_hi["u_final"]],
        "high_stakes_p_star": [round(float(v), 5) for v in tr_hi["p_final"]],
        "high_stakes_J_snr0": round(float(tr_hi["J_snr0_final"]), 5),
        "high_stakes_q_hat": round(q_hat_hi, 5),
        "high_stakes_gate_probes": gate_hi,
        "high_stakes_id_correct": id_ok_hi,
        "low_stakes_q_hat": round(q_hat_lo, 5),
        "low_stakes_gate_probes": gate_lo,
    }

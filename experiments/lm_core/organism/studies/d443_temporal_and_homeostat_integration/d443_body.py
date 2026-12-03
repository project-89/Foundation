"""
Pure-Physics Coupled-Oscillator Substrate (`d443_body.py`) for Stage S10-B (`d443_temporal_and_homeostat_integration`):
Focused `TEMPORAL` (#11) + `HOMEOSTAT` (#13) Organ Integration.

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`, ZERO bare `assert`s.
- ZERO ranking / order-statistic / factorized linear-algebra primitives in this module.
- Exact `SO(D)` orthogonal wire operators (`SO(64)` and `SO(8)`) constructed strictly via composed 2x2 Givens
  rotations and even-count Householder reflections `I - 2 u u^T / ||u||^2` (machine-precision orthogonal,
  `det = +1`, non-identity `||Q - I||_F > 8.0`, exact `I_outer` block invariance).
- Endogenous physical salience gate (`g_t = sigmoid(k_gate * (||x_t|| - theta_gate))`) and endogenous
  slot-occupancy gate for `I_outer (+) Q_in` commit-eligibility credit (`Wave 22 Theorem 2(b)`).
- Unified complex quintic Stuart-Landau + Kuramoto coupled-oscillator homeostat substrate (`Wave 22 Theorem 3(a)`)
  governed strictly by local `(R, nov)` observables (`select_homeo_point(R, nov)` has ZERO occupancy or regime
  arguments) with `AnswerHomeostasis` norm capping and `ContHbarOsc_SatCap` damped transitions.
"""
from __future__ import annotations

from dataclasses import dataclass
import inspect
import math
import os
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402


def require(cond: bool, msg: str) -> None:
    """Explicit invariant guard replacing bare assert statements (python3 == python3 -O parity)."""
    if not cond:
        raise ValueError(msg)


def vec_norm(v: np.ndarray) -> float:
    arr = np.asarray(v, dtype=np.float64).ravel()
    return math.sqrt(float(np.dot(arr, arr)))


def unit_vec(v: np.ndarray) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64)
    n = vec_norm(arr)
    if n <= 1e-15:
        out = np.zeros_like(arr, dtype=np.float64)
        if out.size > 0:
            out.ravel()[0] = 1.0
        return out
    return arr / n


def row_unit_normalize(mat: np.ndarray) -> np.ndarray:
    arr = np.asarray(mat, dtype=np.float64)
    norms = np.sqrt(np.sum(arr * arr, axis=-1, keepdims=True))
    safe = np.where(norms > 1e-15, norms, 1.0)
    return arr / safe


def sigmoid_scalar(z: float) -> float:
    if z >= 35.0:
        return 1.0
    if z <= -35.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-z))


def sigmoid_vec(z: np.ndarray) -> np.ndarray:
    zc = np.clip(np.asarray(z, dtype=np.float64), -35.0, 35.0)
    return 1.0 / (1.0 + np.exp(-zc))


def boltzmann_probs(logits: np.ndarray, temp: float) -> np.ndarray:
    """Thermal Boltzmann probabilities over action oscillator states (axis=-1)."""
    inv_t = 1.0 / max(float(temp), 1e-6)
    scaled = np.asarray(logits, dtype=np.float64) * inv_t
    # Shift by row maximum for numerical stability (scalar reduction along last axis)
    shift = np.max(scaled, axis=-1, keepdims=True)
    ex = np.exp(scaled - shift)
    denom = np.sum(ex, axis=-1, keepdims=True)
    return ex / np.maximum(denom, 1e-15)


def sample_boltzmann_actions(probs: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Sample discrete physical actions from thermal Boltzmann distribution (zero ranking calls)."""
    p = np.asarray(probs, dtype=np.float64)
    bsz, n_act = p.shape
    u = rng.random(bsz)
    cdf = np.cumsum(p, axis=1)
    actions = np.zeros(bsz, dtype=np.int64)
    for b in range(bsz):
        chosen = n_act - 1
        ub = float(u[b])
        for k in range(n_act):
            if ub <= float(cdf[b, k]):
                chosen = k
                break
        actions[b] = chosen
    return actions


# =============================================================================
# Exact SO(D) Orthogonal Operators via Givens 2x2 Rotations + Householder Reflections
# =============================================================================
def build_householder_so_d(dim: int, rng: np.random.Generator, n_pairs: int | None = None) -> np.ndarray:
    """
    Construct an exact `SO(dim)` orthogonal matrix via an EVEN number of Householder reflections
    `H(u) = I - 2 u u^T / ||u||^2`. Guarantees `U^T U = I` to ~1e-15 and `det(U) = +1` exactly.
    """
    d = int(dim)
    require(d >= 2 and (d % 2 == 0), f"SO(dim) requires even dim >= 2, got {d}")
    pairs = int(n_pairs) if n_pairs is not None else max(d // 2, 4)
    n_refl = 2 * pairs  # Strictly EVEN -> det = (-1)^(2*pairs) = +1
    u_mat = np.eye(d, dtype=np.float64)
    for _ in range(n_refl):
        v = unit_vec(rng.standard_normal(d))
        # Apply H(v) on the left: U <- U - 2 v (v^T U)
        proj = v @ u_mat
        u_mat = u_mat - 2.0 * np.outer(v, proj)
    return u_mat


def block_givens_2x2(angles: np.ndarray) -> np.ndarray:
    """Exact block-diagonal 2x2 Givens rotation matrix `B(theta) in SO(2*m)`."""
    ang = np.asarray(angles, dtype=np.float64).ravel()
    m = len(ang)
    d = 2 * m
    b_mat = np.zeros((d, d), dtype=np.float64)
    c = np.cos(ang)
    s = np.sin(ang)
    for k in range(m):
        i0 = 2 * k
        i1 = i0 + 1
        b_mat[i0, i0] = c[k]
        b_mat[i0, i1] = -s[k]
        b_mat[i1, i0] = s[k]
        b_mat[i1, i1] = c[k]
    return b_mat


def make_so_d_givens_householder(
    dim: int,
    rng: np.random.Generator,
    angle_low: float = 1.40,
    angle_high: float = 2.75,
) -> np.ndarray:
    """
    Exact non-identity `SO(dim)` operator `Q = U B(theta) U^T` built exclusively from
    even-count Householder reflections and 2x2 Givens rotations.
    """
    d = int(dim)
    require(d >= 2 and (d % 2 == 0), f"SO(dim) requires even dim >= 2, got {d}")
    u_frame = build_householder_so_d(d, rng)
    angles = rng.uniform(float(angle_low), float(angle_high), size=d // 2)
    b_rot = block_givens_2x2(angles)
    return (u_frame @ b_rot) @ u_frame.T


class GivensHouseholderSO64Wire:
    """
    Exact block-factored `SO(64)` gauge wire `Q(t) = diag(I_{d_outer}, Q_in(t))` on
    `R^64 = R^{d_outer} (+) R^{d_in}`, where `Q_in(t) = U_in B(omega * t) U_in^T` is an
    exact one-parameter subgroup in `SO(d_in)` generated purely by Householder reflections
    and 2x2 Givens rotations.

    Properties:
    - Exact `I_outer` invariance (`z[:d_outer]` has literal `0.0` drift across any number of steps).
    - Exact `SO(64)` orthogonality (`||Q^T Q - I||_F < 1e-12`, `det(Q) = +1`).
    - Non-trivial active transport (`||Q(1) - I||_F > 8.0`).
    """

    def __init__(self, dim: int, d_outer: int, rng: np.random.Generator) -> None:
        self.dim = int(dim)
        self.d_outer = int(d_outer)
        self.d_in = self.dim - self.d_outer
        require(self.dim == 64 and self.d_outer == 16 and self.d_in == 48, "Expected 64 = 16 + 48 split")
        self.u_in = build_householder_so_d(self.d_in, rng)
        n_blocks = self.d_in // 2
        # Stratified frequencies across (0.65, 5.65) + seed phase offset so ||Q(t) - I||_F > 8.0 at every step
        base_grid = np.linspace(0.75, 5.45, n_blocks, dtype=np.float64)
        self.omega_in = base_grid + rng.uniform(-0.12, 0.12, size=n_blocks)
        self.phase0_in = np.linspace(1.65, 4.65, n_blocks, dtype=np.float64) + rng.uniform(-0.10, 0.10, size=n_blocks)
        self.t_phase: float = 0.0
        self.n_steps_taken: int = 0
        self.q_in: np.ndarray = self._eval_q_in(self.t_phase)

    def _eval_q_in(self, phase: float) -> np.ndarray:
        b_rot = block_givens_2x2(self.phase0_in + self.omega_in * float(phase))
        return (self.u_in @ b_rot) @ self.u_in.T

    def step(self, dt: float = 1.0) -> np.ndarray:
        """Advance live wire phase by `dt`, updating active `Q_in(t)` while preserving `I_outer`."""
        self.t_phase += float(dt)
        self.n_steps_taken += 1
        self.q_in = self._eval_q_in(self.t_phase)
        return self.q_in

    def full_matrix(self) -> np.ndarray:
        q_full = np.eye(self.dim, dtype=np.float64)
        q_full[self.d_outer :, self.d_outer :] = self.q_in
        return q_full

    def transport(self, z: np.ndarray) -> np.ndarray:
        """Apply exact block operator `diag(I_outer, Q_in)` to state vector `z in R^64` (or batch `(B, 64)`)."""
        arr = np.asarray(z, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = self.q_in @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ self.q_in.T
        return out

    def transport_in(self, z_in: np.ndarray) -> np.ndarray:
        arr = np.asarray(z_in, dtype=np.float64)
        if arr.ndim == 1:
            return self.q_in @ arr
        return arr @ self.q_in.T

    def nonidentity_fro(self) -> float:
        diff = self.q_in - np.eye(self.d_in, dtype=np.float64)
        return math.sqrt(float(np.sum(diff * diff)))

    def orthogonality_err(self) -> float:
        q_full = self.full_matrix()
        err = (q_full.T @ q_full) - np.eye(self.dim, dtype=np.float64)
        return math.sqrt(float(np.sum(err * err)))


# =============================================================================
# Body Configuration & Pure-Physics LivingMindS10BBody
# =============================================================================
@dataclass(frozen=True)
class S10BBodyConfig:
    """Physical constants for Stage S10-B (`d443`) TEMPORAL + HOMEOSTAT organism body."""

    dim: int = 64
    d_outer: int = 16
    ep_h_dim: int = 24
    ep_alpha_h: float = 2.20
    ep_lambda4_h: float = 0.50
    ep_alpha_y: float = 2.20
    ep_lambda4_y: float = 0.50
    ep_g_mouth: float = 0.65
    ep_dt: float = 0.14
    ep_train_settle_steps: int = 18
    ep_fd_settle_steps: int = 110
    ep_beta: float = 0.08
    ep_act_temp: float = 0.35
    ep_weight_decay: float = 0.008
    # Endogenous physical salience & slot-occupancy gates
    gate_slope_sal: float = 16.0
    gate_theta_sal: float = 1.24
    gate_slope_occ: float = 18.0
    gate_theta_occ: float = 0.40
    commit_elig_gamma: float = 0.985
    # Homeostatic coupled-oscillator bank (polar quintic Stuart-Landau + Kuramoto)
    homeo_g_drive: float = 6.50
    homeo_c_bist: float = 2.25
    homeo_gamma_lat: float = 0.20
    homeo_k_sync: float = 1.80
    homeo_alpha_plastic: float = 0.22
    homeo_amp_noise_scale: float = 0.38
    homeo_dt: float = 0.03
    homeo_n_steps: int = 50
    homeo_probe_steps: int = 10
    homeo_probe_T: float = 0.04
    homeo_probe_hbar: float = 0.45
    homeo_nov_beta: float = 18.0
    homeo_theta_lit: float = 0.25
    homeo_cold_R_min: float = 0.70
    homeo_hot_explore_min: float = 0.12
    # AnswerHomeostasis & ContHbarOsc_SatCap caps
    answer_homeo_kappa: float = 1.05
    satcap_hbar_max: float = 0.96
    satcap_damp_alpha: float = 0.65


def apply_answer_homeostasis_cap(mat: np.ndarray, kappa: float) -> np.ndarray:
    """Wave 22 `AnswerHomeostasis`: project every column/row vector norm onto `<= kappa`."""
    arr = np.asarray(mat, dtype=np.float64).copy()
    cap = max(float(kappa), 1e-8)
    norms = np.sqrt(np.sum(arr * arr, axis=0, keepdims=True))
    scale = np.where(norms > cap, cap / np.maximum(norms, 1e-15), 1.0)
    return arr * scale


def apply_satcap_hbar(h_bar: float, h_cap: float) -> float:
    """Wave 20 `ContHbarOsc_SatCap`: saturating upper cap keeping global suppression in `[0, h_cap]`."""
    return float(min(max(float(h_bar), 0.0), float(h_cap)))


def smooth_damped_hbar_step(h_cur: float, h_target: float, damp_alpha: float, h_cap: float) -> float:
    """Wave 22 `smoothDampedBgHbarTraj`: bounded damped homeostatic trajectory strictly `<= h_cap`."""
    a = min(max(float(damp_alpha), 0.0), 1.0)
    nxt = (1.0 - a) * float(h_cur) + a * apply_satcap_hbar(h_target, h_cap)
    return apply_satcap_hbar(nxt, h_cap)


def select_homeo_point(R: float, nov: float, selector_params: dict[str, Any]) -> tuple[float, float, str]:
    """
    Strictly endogenous C4 Homeostat operating-point selector (`Wave 22 Theorem 3(a)`).

    Accepts ONLY the two local physical observables `(R, nov)` plus dev-locked threshold
    parameters `selector_params`. Has LITERALLY ZERO occupancy (`occ`) and ZERO regime-label
    inputs (enforced by hard unit check on `inspect.signature`).
    """
    r_val = float(R)
    nov_val = float(nov)
    r_thr = float(selector_params["R_thresh"])
    nov_thr = float(selector_params["nov_thresh"])
    pts = selector_params["operating_points"]
    if r_val >= r_thr and nov_val < nov_thr:
        pt = pts["Cold_Consolidation"]
        return (float(pt["T"]), float(pt["h_bar"]), "Cold_Consolidation")
    if nov_val >= nov_thr:
        pt = pts["Hot_Exploration"]
        return (float(pt["T"]), float(pt["h_bar"]), "Hot_Exploration")
    pt = pts["Critical_Recall"]
    return (float(pt["T"]), float(pt["h_bar"]), "Critical_Recall")


class LivingMindS10BBody:
    """
    Unified Pure-Physics Coupled-Oscillator Organism Body integrating:
    - `TEMPORAL` (#11): Reciprocal Equilibrium-Propagation body (`W_ear`, `K_sym`, `J_mouth`)
      paired with exact Givens+Householder `SO(64)` `I_outer (+) Q_in` working wire,
      non-Abelian `SO(8)` bilinear binding (`I_outer (x) Q_in -> R^64`), and endogenous-gate
      commit-slot delayed eligibility register `e_commit`.
    - `HOMEOSTAT` (#13): Unified complex quintic Stuart-Landau + Kuramoto coupled-oscillator
      memory bank (`M = 64` or `M = 256`) controlled by `(T, h_bar)` via `select_homeo_point(R, nov)`,
      `AnswerHomeostasis` norm cap, and `ContHbarOsc_SatCap` damped transitions.
    """

    def __init__(self, cfg: S10BBodyConfig, y_dim: int, rng: np.random.Generator) -> None:
        self.cfg = cfg
        self.in_dim = int(cfg.dim)
        self.h_dim = int(cfg.ep_h_dim)
        self.y_dim = int(y_dim)

        # Reciprocal coupled-oscillator EP parameters (strictly symmetric K_sym)
        raw_k = rng.standard_normal((self.h_dim, self.h_dim)) * (0.14 / math.sqrt(float(self.h_dim)))
        self.K_sym: np.ndarray = 0.5 * (raw_k + raw_k.T)
        np.fill_diagonal(self.K_sym, 0.0)
        self.W_ear: np.ndarray = rng.standard_normal((self.h_dim, self.in_dim)) * (0.18 / math.sqrt(float(self.in_dim)))
        self.J_mouth: np.ndarray = rng.standard_normal((self.y_dim, self.h_dim)) * (0.55 / math.sqrt(float(self.h_dim)))
        self.b_h: np.ndarray = np.zeros(self.h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.y_dim, dtype=np.float64)

        # Exact Givens+Householder SO(64) working wire (`I_16 (+) Q_48`)
        self.wire = GivensHouseholderSO64Wire(cfg.dim, cfg.d_outer, rng)

        # Fixed orthogonal projections & non-Abelian SO(8) binder for 2-hop `I_outer (x) Q_in -> R^64`
        q_proj = make_so_d_givens_householder(cfg.dim, rng)
        self.P_outer: np.ndarray = q_proj[: cfg.d_outer, :].copy()        # (16, 64)
        self.P_bind_1: np.ndarray = np.eye(8, cfg.d_outer, dtype=np.float64)
        self.P_bind_2: np.ndarray = q_proj[cfg.d_outer : cfg.d_outer + 8, :].copy()  # (8, 64)
        self.R_bind_so8: np.ndarray = make_so_d_givens_householder(8, rng, angle_low=1.1, angle_high=2.4)

        # Live homeostatic state (for multiphase switching)
        self.live_T: float = cfg.homeo_probe_T
        self.live_hbar: float = cfg.homeo_probe_hbar

    def clone_weights_only(self, other: "LivingMindS10BBody") -> None:
        """Copy all physical body parameters identically to guarantee matched initialization across arms."""
        self.K_sym = other.K_sym.copy()
        self.W_ear = other.W_ear.copy()
        self.J_mouth = other.J_mouth.copy()
        self.b_h = other.b_h.copy()
        self.b_y = other.b_y.copy()
        self.P_outer = other.P_outer.copy()
        self.P_bind_1 = other.P_bind_1.copy()
        self.P_bind_2 = other.P_bind_2.copy()
        self.R_bind_so8 = other.R_bind_so8.copy()

    # -------------------------------------------------------------------------
    # Reciprocal EP Energy Functional & Batched Settling (TEMPORAL-1)
    # -------------------------------------------------------------------------
    def ep_energy_batch(
        self,
        h: np.ndarray,
        y: np.ndarray,
        x: np.ndarray,
        u_nudge: np.ndarray | None = None,
        beta: float = 0.0,
    ) -> np.ndarray:
        """Exact reciprocal total energy `E(h, y; x) - beta * (u_nudge . y)` per sample in batch."""
        c = self.cfg
        e_h = 0.5 * c.ep_alpha_h * np.sum(h * h, axis=1) + 0.25 * c.ep_lambda4_h * np.sum(h ** 4, axis=1)
        e_h = e_h - 0.5 * np.sum((h @ self.K_sym) * h, axis=1)
        e_h = e_h - np.sum(h * (x @ self.W_ear.T + self.b_h[None, :]), axis=1)
        e_y = 0.5 * c.ep_alpha_y * np.sum(y * y, axis=1) + 0.25 * c.ep_lambda4_y * np.sum(y ** 4, axis=1)
        e_y = e_y - c.ep_g_mouth * np.sum(y * (h @ self.J_mouth.T), axis=1) - np.sum(y * self.b_y[None, :], axis=1)
        tot = e_h + e_y
        if u_nudge is not None and beta != 0.0:
            tot = tot - float(beta) * np.sum(u_nudge * y, axis=1)
        return tot

    def settle_ep_batch(
        self,
        x: np.ndarray,
        u_nudge: np.ndarray | None = None,
        beta: float = 0.0,
        n_steps: int | None = None,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Settle batched reciprocal coupled-oscillator body `(h, y)` to fixed point under `-grad E`."""
        c = self.cfg
        steps = int(n_steps) if n_steps is not None else int(c.ep_train_settle_steps)
        bsz = x.shape[0]
        h = np.zeros((bsz, self.h_dim), dtype=np.float64) if h_init is None else h_init.copy()
        y = np.zeros((bsz, self.y_dim), dtype=np.float64) if y_init is None else y_init.copy()

        drive_h = x @ self.W_ear.T + self.b_h[None, :]
        drive_y = np.broadcast_to(self.b_y[None, :], (bsz, self.y_dim)).copy()
        if u_nudge is not None and beta != 0.0:
            drive_y = drive_y + float(beta) * u_nudge

        dt = float(c.ep_dt)
        ah = float(c.ep_alpha_h)
        lh = float(c.ep_lambda4_h)
        ay = float(c.ep_alpha_y)
        ly = float(c.ep_lambda4_y)
        gm = float(c.ep_g_mouth)
        k_sym = self.K_sym
        j_m = self.J_mouth
        j_t = j_m.T

        for _ in range(steps):
            dh = -ah * h - lh * (h * h * h) + (h @ k_sym) + drive_h + gm * (y @ j_m)
            dy = -ay * y - ly * (y * y * y) + gm * (h @ j_t) + drive_y
            h = np.clip(h + dt * dh, -6.0, 6.0)
            y = np.clip(y + dt * dy, -6.0, 6.0)
        return h, y

    def settle_ep_batch_with_tape(
        self,
        x: np.ndarray,
        n_steps: int | None = None,
    ) -> tuple[np.ndarray, np.ndarray, list[tuple[np.ndarray, np.ndarray]]]:
        """Forward settle recording full discrete state tape (for genuine reverse-mode BPTT reference)."""
        c = self.cfg
        steps = int(n_steps) if n_steps is not None else int(c.ep_train_settle_steps)
        bsz = x.shape[0]
        h = np.zeros((bsz, self.h_dim), dtype=np.float64)
        y = np.zeros((bsz, self.y_dim), dtype=np.float64)
        drive_h = x @ self.W_ear.T + self.b_h[None, :]
        drive_y = np.broadcast_to(self.b_y[None, :], (bsz, self.y_dim))

        dt = float(c.ep_dt)
        ah = float(c.ep_alpha_h)
        lh = float(c.ep_lambda4_h)
        ay = float(c.ep_alpha_y)
        ly = float(c.ep_lambda4_y)
        gm = float(c.ep_g_mouth)
        k_sym = self.K_sym
        j_m = self.J_mouth
        j_t = j_m.T

        tape: list[tuple[np.ndarray, np.ndarray]] = []
        for _ in range(steps):
            tape.append((h.copy(), y.copy()))
            dh = -ah * h - lh * (h * h * h) + (h @ k_sym) + drive_h + gm * (y @ j_m)
            dy = -ay * y - ly * (y * y * y) + gm * (h @ j_t) + drive_y
            h = np.clip(h + dt * dh, -6.0, 6.0)
            y = np.clip(y + dt * dy, -6.0, 6.0)
        return h, y, tape

    def bptt_reverse_grad_w_ear(
        self,
        x: np.ndarray,
        tape: list[tuple[np.ndarray, np.ndarray]],
        d_obj_dy: np.ndarray,
    ) -> np.ndarray:
        """
        Genuine reverse-mode Backpropagation Through Time through the discrete Euler settling tape.
        Computes exact `d(obj)/dW_ear` for scalar objective gradient `d_obj_dy` at settled `y_final`,
        returning shape `(B, H, in_dim)` per-episode gradients.
        """
        c = self.cfg
        dt = float(c.ep_dt)
        ah = float(c.ep_alpha_h)
        lh = float(c.ep_lambda4_h)
        ay = float(c.ep_alpha_y)
        ly = float(c.ep_lambda4_y)
        gm = float(c.ep_g_mouth)
        k_sym = self.K_sym
        j_m = self.J_mouth
        j_t = j_m.T

        bsz = x.shape[0]
        adj_h = np.zeros((bsz, self.h_dim), dtype=np.float64)
        adj_y = np.asarray(d_obj_dy, dtype=np.float64).copy()
        grad_drive_h = np.zeros((bsz, self.h_dim), dtype=np.float64)

        for s in range(len(tape) - 1, -1, -1):
            h_s, y_s = tape[s]
            grad_drive_h = grad_drive_h + dt * adj_h
            # Jacobian transpose of one Euler step:
            # h_{s+1} = h_s + dt*(-ah*h_s - lh*h_s^3 + h_s@K + drive_h + gm*y_s@J)
            # y_{s+1} = y_s + dt*(-ay*y_s - ly*y_s^3 + gm*h_s@J^T + drive_y)
            next_adj_h = (
                adj_h * (1.0 - dt * (ah + 3.0 * lh * h_s * h_s))
                + dt * (adj_h @ k_sym)
                + dt * gm * (adj_y @ j_m)
            )
            next_adj_y = (
                adj_y * (1.0 - dt * (ay + 3.0 * ly * y_s * y_s))
                + dt * gm * (adj_h @ j_t)
            )
            adj_h = next_adj_h
            adj_y = next_adj_y

        return grad_drive_h[:, :, None] * x[:, None, :]

    def compute_local_ep_eligibility_batch(
        self,
        x: np.ndarray,
        rng: np.random.Generator,
        *,
        beta: float | None = None,
        n_steps: int | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        100% forward-time, spatially local centered +/-beta EP eligibility at tick `t`:
        1. Settle free equilibrium `(h_0, y_0)` on sensory input `x` through `W_ear`.
        2. Sample physical action `a ~ Boltzmann(y_0 / T_act)` BEFORE any reward exists.
        3. Form local score nudge `u = (e_a - p) / T_act`.
        4. Settle centered `(+beta u)` and `(-beta u)` nudged equilibria (starting from `(h_0, y_0)`).
        5. Local pre/post synaptic eligibility: `phi_ep = (h_+ - h_-) (x) x^T / (2*beta)`.
        """
        c = self.cfg
        b_val = float(c.ep_beta) if beta is None else float(beta)
        steps = int(c.ep_train_settle_steps) if n_steps is None else int(n_steps)
        bsz = x.shape[0]

        h0, y0 = self.settle_ep_batch(x, u_nudge=None, beta=0.0, n_steps=steps)
        probs = boltzmann_probs(y0, c.ep_act_temp)
        actions = sample_boltzmann_actions(probs, rng)

        one_hot = np.zeros((bsz, self.y_dim), dtype=np.float64)
        one_hot[np.arange(bsz), actions] = 1.0
        u_nudge = (one_hot - probs) / max(float(c.ep_act_temp), 1e-6)

        # Warm-start +/-beta settles from (h0, y0) in one stacked (2*B) batch for speed & exactness
        x_cat = np.concatenate([x, x], axis=0)
        u_cat = np.concatenate([u_nudge, -u_nudge], axis=0)
        h_init = np.concatenate([h0, h0], axis=0)
        y_init = np.concatenate([y0, y0], axis=0)
        nudge_steps = max(12, steps // 2) if n_steps is None else steps
        h_cat, _ = self.settle_ep_batch(
            x_cat, u_nudge=u_cat, beta=b_val, n_steps=nudge_steps, h_init=h_init, y_init=y_init
        )
        h_pos = h_cat[:bsz]
        h_neg = h_cat[bsz:]
        dh_ep = (h_pos - h_neg) / (2.0 * b_val)
        phi_ep = dh_ep[:, :, None] * x[:, None, :]
        return y0, actions, probs, phi_ep, dh_ep

    def endogenous_salience_gate(self, x: np.ndarray, theta_sal: float | None = None) -> np.ndarray:
        """
        Smooth endogenous physical salience gate `g_t = sigmoid(k_sal * (||x_t|| - theta_sal))`.
        Reads ONLY instantaneous ear energy `||x_t||_2` (ZERO oracle timing or write-gate flag!).
        """
        c = self.cfg
        thr = float(c.gate_theta_sal) if theta_sal is None else float(theta_sal)
        x_arr = np.asarray(x, dtype=np.float64)
        norms = np.sqrt(np.sum(x_arr * x_arr, axis=-1))
        return sigmoid_vec(float(c.gate_slope_sal) * (norms - thr))

    def endogenous_slot_occupancy_gate(self, slot_vec: np.ndarray) -> np.ndarray:
        """Smooth endogenous slot-occupancy detector `occ_t = sigmoid(k_occ * (||slot|| - theta_occ))`."""
        c = self.cfg
        s_arr = np.asarray(slot_vec, dtype=np.float64)
        norms = np.sqrt(np.sum(s_arr * s_arr, axis=-1))
        return sigmoid_vec(float(c.gate_slope_occ) * (norms - float(c.gate_theta_occ)))

    def bilinear_nonabelian_bind(self, slot_outer: np.ndarray, x_cur: np.ndarray) -> np.ndarray:
        """
        Order-sensitive non-Abelian `I_outer (x) Q_in -> R^64` bilinear tensor binding:
        `psi(slot, x) = vec( (P_1 slot) (x) (R_bind_SO8 (P_2 x)) ) in R^64`.
        """
        u1 = slot_outer @ self.P_bind_1.T                 # (B, 8)
        u2 = (x_cur @ self.P_bind_2.T) @ self.R_bind_so8.T  # (B, 8)
        prod = u1[:, :, None] * u2[:, None, :]            # (B, 8, 8)
        return prod.reshape(slot_outer.shape[0], 64)

    # -------------------------------------------------------------------------
    # Unified Polar Quintic Stuart-Landau + Kuramoto Homeostat Bank (HOMEOSTAT)
    # -------------------------------------------------------------------------
    def compute_phase_coherence(self, theta: np.ndarray) -> float:
        """Exact circular Kuramoto phase order parameter `R = |(1/M) sum_k exp(i theta_k)|`."""
        th = np.asarray(theta, dtype=np.float64)
        mx = float(np.mean(np.cos(th)))
        my = float(np.mean(np.sin(th)))
        return math.sqrt(mx * mx + my * my)

    def compute_local_novelty_residual(
        self,
        x_cue: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
    ) -> float:
        """
        Scale- and occupancy-invariant local sensory surprise/novelty dispersion:
        `nov = 0.5 * ||x_u - sum_{m < n_occ} softmax(beta * (K_m . x_u)) K_m||^2`.
        Uses unit-normalized direction `x_u` so raw norm never leaks regime identity.
        """
        n_use = int(n_occ)
        if n_use <= 0:
            return 1.0
        xu = unit_vec(x_cue)
        keys = K_bank[:n_use]
        dots = keys @ xu
        beta = float(self.cfg.homeo_nov_beta)
        scaled = beta * dots
        shift = float(np.max(scaled))
        w = np.exp(scaled - shift)
        w = w / max(float(np.sum(w)), 1e-15)
        x_hat = w @ keys
        diff = xu - x_hat
        return 0.5 * float(np.dot(diff, diff))

    def run_homeo_oscillators(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_cue: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
        T_noise: float,
        h_bar: float,
        rng: np.random.Generator,
        n_steps: int | None = None,
    ) -> dict[str, Any]:
        """
        Single unified polar quintic Stuart-Landau + Kuramoto coupled-oscillator SDE
        governing ALL 3 regimes (`Cold_Consolidation`, `Critical_Recall`, `Hot_Exploration`),
        ALL occupancies (`occ in {0.25, 0.75}`), and ALL scales (`M in {64, 256}`),
        with ZERO regime-conditional branches!
        """
        c = self.cfg
        m_tot = len(amp_init)
        n_use = int(n_occ)
        steps = int(c.homeo_n_steps) if n_steps is None else int(n_steps)
        dt = float(c.homeo_dt)
        g_drv = float(c.homeo_g_drive)
        c_bist = float(c.homeo_c_bist)
        g_lat = float(c.homeo_gamma_lat)
        k_sync = float(c.homeo_k_sync)
        a_plas = float(c.homeo_alpha_plastic)
        hb = apply_satcap_hbar(h_bar, c.satcap_hbar_max)
        t_val = max(float(T_noise), 0.0)
        sigma_th = math.sqrt(2.0 * (2.4 * t_val) * dt)
        sigma_amp = math.sqrt(2.0 * (float(c.homeo_amp_noise_scale) * t_val) * dt)

        # Sensory resonance drive for occupied slots
        h_drive = np.zeros(m_tot, dtype=np.float64)
        if n_use > 0:
            raw_dots = K_bank[:n_use] @ np.asarray(x_cue, dtype=np.float64)
            h_drive[:n_use] = np.maximum(raw_dots, 0.0)

        amp = np.abs(np.asarray(amp_init, dtype=np.float64)).copy()
        th = np.asarray(theta_init, dtype=np.float64).copy()

        for _ in range(steps):
            # 1. Global Kuramoto circular mean field (O(M) exact)
            cos_th = np.cos(th)
            sin_th = np.sin(th)
            mx = float(np.mean(cos_th))
            my = float(np.mean(sin_th))
            # R * sin(psi - theta_k) = my * cos(theta_k) - mx * sin(theta_k)
            dth = k_sync * (my * cos_th - mx * sin_th)

            # 2. Hollow (j != k) active lateral inhibition over occupied slots
            r2 = amp * amp
            active_excess = np.maximum(r2[:n_use] - 0.14, 0.0)
            tot_excess = float(np.sum(active_excess))

            da = np.empty(m_tot, dtype=np.float64)
            if n_use > 0:
                other_excess = tot_excess - active_excess
                mu_occ = g_drv * (h_drive[:n_use] - hb) - g_lat * other_excess
                da[:n_use] = amp[:n_use] * (mu_occ + c_bist * r2[:n_use] - (r2[:n_use] * r2[:n_use]))
            if n_use < m_tot:
                # Unoccupied plastic exploratory oscillators in confining potential (equipartition ~ T)
                r2_p = r2[n_use:]
                da[n_use:] = amp[n_use:] * (-a_plas - r2_p)

            if t_val > 0.0:
                # Reflected amplitude Langevin step + circular Kuramoto Langevin step
                amp = np.clip(np.abs(amp + dt * da + sigma_amp * rng.standard_normal(m_tot)), 0.0, 2.5)
                th = th + dt * dth + sigma_th * rng.standard_normal(m_tot)
            else:
                amp = np.clip(np.abs(amp + dt * da), 0.0, 2.5)
                th = th + dt * dth

        p_final = amp * amp
        r_final = self.compute_phase_coherence(th)
        e_explore = float(np.mean(p_final[n_use:])) if n_use < m_tot else 0.0
        return {
            "amp": amp,
            "theta": th,
            "powers": p_final,
            "coherence_R": float(r_final),
            "explore_energy": float(e_explore),
        }

    def sense_homeo_observables(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_cue: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
        rng: np.random.Generator,
    ) -> tuple[float, float]:
        """
        Short unsupervised physical probe window (`K_probe = 10` steps at neutral probe operating point)
        measuring strictly local `(R_probe, nov_probe)` observables.
        """
        probe_out = self.run_homeo_oscillators(
            amp_init,
            theta_init,
            x_cue,
            K_bank,
            n_occ,
            T_noise=self.cfg.homeo_probe_T,
            h_bar=self.cfg.homeo_probe_hbar,
            rng=rng,
            n_steps=self.cfg.homeo_probe_steps,
        )
        r_probe = float(probe_out["coherence_R"])
        nov_probe = float(self.compute_local_novelty_residual(x_cue, K_bank, n_occ))
        return (r_probe, nov_probe)


# =============================================================================
# Deterministic Body Construction & Analytic Unit Checks (ZERO empirical tuning)
# =============================================================================
def verify_s10b_body_unit_checks(seed: int = 44301) -> dict[str, Any]:
    """
    Deterministic analytic / construction checks belonging strictly to `unit_checks`:
    1. Givens+Householder `SO(64)` wire orthogonality (`< 1e-12`), `||Q - I||_F > 8.0`,
       and exact `I_outer` block invariance (`drift == 0.0`) across multiple live steps.
    2. Single-step centered +/-beta EP FD gradcheck (`cos >= 0.999999`, `TEMPORAL-1`)
       and reverse-mode BPTT exactness (`cos >= 0.999999`).
    3. `select_homeo_point(R, nov)` signature & zero-occupancy/regime dependence check.
    4. `AnswerHomeostasis` column-norm cap & `ContHbarOsc_SatCap` saturation bound check.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 9001]))
    cfg = S10BBodyConfig()
    body = LivingMindS10BBody(cfg, y_dim=4, rng=rng)

    # 1. SO(64) Givens+Householder wire orthogonality, non-identity, and I_outer invariance
    z_probe = rng.standard_normal(cfg.dim)
    outer_orig = z_probe[: cfg.d_outer].copy()
    max_orth_err = body.wire.orthogonality_err()
    min_nonid = body.wire.nonidentity_fro()
    z_cur = z_probe.copy()
    max_outer_drift = 0.0
    for _ in range(8):
        body.wire.step(1.0)
        z_cur = body.wire.transport(z_cur)
        drift = vec_norm(z_cur[: cfg.d_outer] - outer_orig)
        if drift > max_outer_drift:
            max_outer_drift = drift
        o_err = body.wire.orthogonality_err()
        if o_err > max_orth_err:
            max_orth_err = o_err
        nid = body.wire.nonidentity_fro()
        if nid < min_nonid:
            min_nonid = nid

    # Also check SO(8) non-Abelian binder orthogonality and non-commutativity with an independent SO(8)
    r_bind = body.R_bind_so8
    r_other = make_so_d_givens_householder(8, rng)
    r_bind_orth_err = math.sqrt(float(np.sum(((r_bind.T @ r_bind) - np.eye(8)) ** 2)))
    comm = (r_bind @ r_other) - (r_other @ r_bind)
    so8_nonabelian_fro = math.sqrt(float(np.sum(comm * comm)))

    so64_ok = bool(
        max_orth_err < 1e-12
        and min_nonid > 8.0
        and max_outer_drift == 0.0
        and r_bind_orth_err < 1e-12
        and so8_nonabelian_fro > 1.0
    )

    # 2. Single-step centered +/-beta EP FD gradcheck (TEMPORAL-1: cos >= 0.999999) + BPTT exact check
    x_one = rng.standard_normal((1, cfg.dim))
    u_one = rng.standard_normal((1, 4))
    u_one = u_one - np.mean(u_one, axis=1, keepdims=True)
    beta_fd = 1e-3
    n_fd_steps = cfg.ep_fd_settle_steps

    h0, y0, tape_fd = body.settle_ep_batch_with_tape(x_one, n_steps=n_fd_steps)
    h_pos, _ = body.settle_ep_batch(x_one, u_nudge=u_one, beta=beta_fd, n_steps=n_fd_steps, h_init=h0, y_init=y0)
    h_neg, _ = body.settle_ep_batch(x_one, u_nudge=u_one, beta=-beta_fd, n_steps=n_fd_steps, h_init=h0, y_init=y0)
    g_ep_w = ((h_pos[0] - h_neg[0])[:, None] * x_one[0][None, :]) / (2.0 * beta_fd)
    g_bptt_w = body.bptt_reverse_grad_w_ear(x_one, tape_fd, u_one)[0]

    # Central finite difference on 48 sampled entries of W_ear (exact deterministic subset covering rows & cols)
    eps_fd = 1e-5
    sample_coords = [((idx * 5) % body.h_dim, (idx * 11) % body.in_dim) for idx in range(48)]
    fd_vals = np.zeros(len(sample_coords), dtype=np.float64)
    ep_vals = np.zeros(len(sample_coords), dtype=np.float64)
    bptt_vals = np.zeros(len(sample_coords), dtype=np.float64)
    for k, (rr, cc) in enumerate(sample_coords):
        orig = float(body.W_ear[rr, cc])
        body.W_ear[rr, cc] = orig + eps_fd
        _, yp = body.settle_ep_batch(x_one, n_steps=n_fd_steps)
        body.W_ear[rr, cc] = orig - eps_fd
        _, ym = body.settle_ep_batch(x_one, n_steps=n_fd_steps)
        body.W_ear[rr, cc] = orig
        obj_p = float(np.dot(u_one[0], yp[0]))
        obj_m = float(np.dot(u_one[0], ym[0]))
        fd_vals[k] = (obj_p - obj_m) / (2.0 * eps_fd)
        ep_vals[k] = float(g_ep_w[rr, cc])
        bptt_vals[k] = float(g_bptt_w[rr, cc])

    ep_fd_cos = float(np.dot(ep_vals, fd_vals) / max(vec_norm(ep_vals) * vec_norm(fd_vals), 1e-15))
    bptt_fd_cos = float(np.dot(bptt_vals, fd_vals) / max(vec_norm(bptt_vals) * vec_norm(fd_vals), 1e-15))
    ep_fd_rel_err = vec_norm(ep_vals - fd_vals) / max(vec_norm(fd_vals), 1e-15)
    ep_fd_ok = bool(ep_fd_cos >= 0.999999 and bptt_fd_cos >= 0.999999 and ep_fd_rel_err < 1e-3)

    # 3. C4 Selector strict signature & zero-occupancy-dependence invariant
    sig = inspect.signature(select_homeo_point)
    param_names = tuple(sig.parameters.keys())
    dummy_sel = {
        "R_thresh": 0.55,
        "nov_thresh": 0.45,
        "operating_points": {
            "Cold_Consolidation": {"T": 0.02, "h_bar": 0.20},
            "Critical_Recall": {"T": 0.04, "h_bar": 0.68},
            "Hot_Exploration": {"T": 0.62, "h_bar": 0.86},
        },
    }
    sel_cold = select_homeo_point(0.90, 0.10, dummy_sel)
    sel_crit = select_homeo_point(0.20, 0.20, dummy_sel)
    sel_hot = select_homeo_point(0.20, 0.80, dummy_sel)
    selector_ok = bool(
        param_names == ("R", "nov", "selector_params")
        and sel_cold[2] == "Cold_Consolidation"
        and sel_crit[2] == "Critical_Recall"
        and sel_hot[2] == "Hot_Exploration"
    )

    # 4. AnswerHomeostasis & ContHbarOsc_SatCap caps
    wild_w = rng.standard_normal((16, 12)) * 4.0
    capped_w = apply_answer_homeostasis_cap(wild_w, cfg.answer_homeo_kappa)
    max_col_norm = float(np.max(np.sqrt(np.sum(capped_w * capped_w, axis=0))))
    h_cur = 0.20
    max_hbar_traj = h_cur
    for target in (0.68, 1.50, 2.20, 0.20, 1.80):
        h_cur = smooth_damped_hbar_step(h_cur, target, cfg.satcap_damp_alpha, cfg.satcap_hbar_max)
        if h_cur > max_hbar_traj:
            max_hbar_traj = h_cur
    caps_ok = bool(
        max_col_norm <= cfg.answer_homeo_kappa + 1e-12
        and max_hbar_traj <= cfg.satcap_hbar_max + 1e-12
    )

    passed = bool(so64_ok and ep_fd_ok and selector_ok and caps_ok)
    return {
        "passed": passed,
        "so64_wire_ok": so64_ok,
        "so64_max_orth_err": float(max_orth_err),
        "so64_min_nonidentity_fro": float(min_nonid),
        "i_outer_max_drift": float(max_outer_drift),
        "so8_binder_orth_err": float(r_bind_orth_err),
        "so8_nonabelian_comm_fro": float(so8_nonabelian_fro),
        "ep_fd_ok": ep_fd_ok,
        "ep_fd_cos": float(ep_fd_cos),
        "bptt_fd_cos": float(bptt_fd_cos),
        "ep_fd_rel_err": float(ep_fd_rel_err),
        "selector_zero_occ_ok": selector_ok,
        "selector_param_names": list(param_names),
        "caps_ok": caps_ok,
        "answer_homeo_max_col_norm": float(max_col_norm),
        "satcap_max_hbar_traj": float(max_hbar_traj),
    }


__all__ = [
    "GivensHouseholderSO64Wire",
    "LivingMindS10BBody",
    "S10BBodyConfig",
    "apply_answer_homeostasis_cap",
    "apply_satcap_hbar",
    "block_givens_2x2",
    "boltzmann_probs",
    "build_householder_so_d",
    "make_so_d_givens_householder",
    "require",
    "row_unit_normalize",
    "sample_boltzmann_actions",
    "select_homeo_point",
    "sigmoid_scalar",
    "sigmoid_vec",
    "smooth_damped_hbar_step",
    "unit_vec",
    "vec_norm",
    "verify_s10b_body_unit_checks",
]

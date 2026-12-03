"""
Pure-Physics Coupled-Oscillator Substrate (`d445_body.py`) for Stage S10-B2
(`d445_cured_temporal_and_homeostat_integration`): Cured `TEMPORAL` (#11) + `HOMEOSTAT` (#13)
Organ Integration satisfying ALL 5 Mandatory Physical-Causality Laws.

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`, ZERO bare `assert`s.
- ZERO ranking / order-statistic / factorized linear-algebra primitives in this module.
- Exact `SO(64)` orthogonal wire operators (`diag(I_16, Q_in)`) constructed strictly via composed
  2x2 Givens rotations and even-count Householder reflections `I - 2 u u^T / ||u||^2`:
  - Continuous resonator-driven non-Abelian `SO(48)` transport `Q_wire(g_t * r*)` (`||[Q_A, Q_B]||_F > 4.0`,
    exact `I_outer` invariance `drift == 0.0`) for `CTH-2`.
  - Live clock-stepped orthogonal gauge transport `Q(t) = diag(I_16, Q_in(t))` (`||Q(t) - I||_F > 8.0`,
    exact `I_outer` invariance `drift == 0.0`) for `CTH-4`.
- Collective quintic Stuart-Landau `C0` sensory resonator (`K_sub = 8` orthonormal sensory manifold
  extracted from a Givens+Householder `SO(64)` frame) enabling endogenous subspace-resonance gating
  at STRICTLY EQUAL NORM `||x_t|| == 1.000000` (zero norm shortcut, zero oracle write flag).
- Reciprocal coupled-oscillator Equilibrium-Propagation body (`W_ear`, symmetric `K_sym`, `J_mouth`)
  with continuous cross-tick oscillator carry-over (`ep_tick_carry`) and genuine full-episode
  reverse-mode BPTT across BOTH episode ticks and Euler settling micro-steps.
- Unified complex quintic Stuart-Landau + resonance-purity Kuramoto coupled-oscillator homeostat
  (`CTH-3` & `CTH-4`) where `(R_probe, nov)` emerges strictly dynamically from identical uniform
  `[-pi, pi]` initial phases driven by the sensory stream (surviving adversarial Phase-Swap),
  plus a SINGLE smooth regime-blind, arm-blind local Hebbian plasticity law driven strictly by
  settled Langevin oscillator power `p_m = amp_m^2` under binding `AnswerHomeostasis` norm caps
  and `ContHbarOsc_SatCap` damped transitions.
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
    shift = np.max(scaled, axis=-1, keepdims=True)
    ex = np.exp(scaled - shift)
    denom = np.sum(ex, axis=-1, keepdims=True)
    return ex / np.maximum(denom, 1e-15)


def sample_boltzmann_actions(probs: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Sample discrete physical actions from thermal Boltzmann distribution (vectorized, zero ranking calls)."""
    p = np.asarray(probs, dtype=np.float64)
    bsz, n_act = p.shape
    u = rng.random(bsz)[:, None]
    cdf = np.cumsum(p, axis=1)
    return np.clip(np.sum(u > cdf, axis=1), 0, n_act - 1).astype(np.int64)


def calibrate_unsupervised_1d_threshold(values: np.ndarray, n_iters: int = 16) -> float:
    """
    100% unsupervised 1D two-cluster midpoint estimator (Lloyd 2-means on unlabeled scalar observables).
    Uses ZERO regime labels, ZERO sorting, and ZERO external ML libraries.
    """
    arr = np.asarray(values, dtype=np.float64).ravel()
    require(arr.size >= 2, "Need >= 2 samples for 1D unsupervised threshold calibration")
    lo = float(np.min(arr))
    hi = float(np.max(arr))
    if hi - lo <= 1e-12:
        return 0.5 * (lo + hi)
    c_low = lo + 0.25 * (hi - lo)
    c_high = lo + 0.75 * (hi - lo)
    for _ in range(int(n_iters)):
        mid = 0.5 * (c_low + c_high)
        mask_hi = arr >= mid
        mask_lo = ~mask_hi
        if bool(np.any(mask_lo)):
            c_low = float(np.mean(arr[mask_lo]))
        if bool(np.any(mask_hi)):
            c_high = float(np.mean(arr[mask_hi]))
    return 0.5 * (c_low + c_high)


# =============================================================================
# Exact SO(D) Orthogonal Operators via Givens 2x2 Rotations + Householder Reflections
# =============================================================================
def build_householder_so_d(dim: int, rng: np.random.Generator, n_pairs: int | None = None) -> np.ndarray:
    """
    Construct an exact `SO(dim)` orthogonal matrix via an EVEN number of Householder reflections
    `H(v) = I - 2 v v^T / ||v||^2`. Guarantees `U^T U = I` to ~1e-14 and `det(U) = +1` exactly.
    """
    d = int(dim)
    require(d >= 2 and (d % 2 == 0), f"SO(dim) requires even dim >= 2, got {d}")
    pairs = int(n_pairs) if n_pairs is not None else max(d // 2, 4)
    n_refl = 2 * pairs  # Strictly EVEN -> determinant = (-1)^(2*pairs) = +1
    u_mat = np.eye(d, dtype=np.float64)
    for _ in range(n_refl):
        v = unit_vec(rng.standard_normal(d))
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
    `R^64 = R^{16} (+) R^{48}`, supporting BOTH:
    1. Live clock-stepped orthogonal gauge transport `step(dt)` -> `Q_in(t) = U_in B(phi0 + omega*t) U_in^T`
       with `transport_forward` and `transport_inverse` (used causally in `CTH-4`), AND
    2. Continuous resonator-driven non-Abelian `SO(48)` group composition
       `transport_resonator_batch(z_work, r_gated)` applying
       `Q_wire(r) = Prod_{k=0}^{3} U_k B(W_ang[k] r) U_k^T` directly from `C0` resonator state `r in R^8`
       (with ZERO knowledge of task prototypes; `||[Q_A, Q_B]||_F > 4.0`, used causally in `CTH-2`).

    Supports explicit causal ablation modes:
    - `wire_mode = "nonabelian"` (full physical wire, default)
    - `wire_mode = "identity"` (`Q_in = I_48`, causal wire kill-test `WireFrozen_Identity_Ablation` / `CommutingWire_I_Ablation`)
    - `wire_mode = "abelian"` (all 4 frames collapsed to `U_0` so `Q_A Q_B == Q_B Q_A` while `Q != I`, diagnostic control)
    """

    def __init__(self, dim: int, d_outer: int, k_sub: int, rng: np.random.Generator) -> None:
        self.dim = int(dim)
        self.d_outer = int(d_outer)
        self.d_in = self.dim - self.d_outer
        self.k_sub = int(k_sub)
        require(self.dim == 64 and self.d_outer == 16 and self.d_in == 48, "Expected 64 = 16 + 48 split")
        self.u_in = build_householder_so_d(self.d_in, rng, n_pairs=16)
        n_blocks = self.d_in // 2
        base_grid = np.linspace(0.75, 5.45, n_blocks, dtype=np.float64)
        self.omega_in = base_grid + rng.uniform(-0.12, 0.12, size=n_blocks)
        self.phase0_in = np.linspace(1.65, 4.65, n_blocks, dtype=np.float64) + rng.uniform(-0.10, 0.10, size=n_blocks)

        # 4 non-commuting Householder frames + angle maps for continuous resonator-driven SO(48) transport
        self.n_nonabelian_frames = 4
        self.u_frames: list[np.ndarray] = [
            build_householder_so_d(self.d_in, rng, n_pairs=12) for _ in range(self.n_nonabelian_frames)
        ]
        self.w_ang: np.ndarray = rng.standard_normal((self.n_nonabelian_frames, n_blocks, self.k_sub)) * 0.95

        self.wire_mode: str = "nonabelian"
        self.t_phase: float = 0.0
        self.n_steps_taken: int = 0
        self.q_in: np.ndarray = self._eval_q_in(self.t_phase)

    def clone_from(self, other: "GivensHouseholderSO64Wire") -> None:
        self.u_in = other.u_in.copy()
        self.omega_in = other.omega_in.copy()
        self.phase0_in = other.phase0_in.copy()
        self.u_frames = [u.copy() for u in other.u_frames]
        self.w_ang = other.w_ang.copy()
        self.wire_mode = str(other.wire_mode)
        self.t_phase = float(other.t_phase)
        self.n_steps_taken = int(other.n_steps_taken)
        self.q_in = other.q_in.copy()

    def set_mode(self, mode: str) -> None:
        require(mode in ("nonabelian", "identity", "abelian"), f"Invalid wire_mode: {mode}")
        self.wire_mode = mode
        if mode == "identity":
            self.q_in = np.eye(self.d_in, dtype=np.float64)
        else:
            self.q_in = self._eval_q_in(self.t_phase)

    def _eval_q_in(self, phase: float) -> np.ndarray:
        if self.wire_mode == "identity":
            return np.eye(self.d_in, dtype=np.float64)
        b_rot = block_givens_2x2(self.phase0_in + self.omega_in * float(phase))
        return (self.u_in @ b_rot) @ self.u_in.T

    def eval_env_q_in(self, phase: float) -> np.ndarray:
        """True world-clock orthogonal gauge operator independent of body wire ablation mode."""
        b_rot = block_givens_2x2(self.phase0_in + self.omega_in * float(phase))
        return (self.u_in @ b_rot) @ self.u_in.T

    def step(self, dt: float = 1.0) -> np.ndarray:
        """Advance live wire clock by `dt`, updating `Q_in(t)` while leaving `I_outer` invariant."""
        self.t_phase += float(dt)
        self.n_steps_taken += 1
        self.q_in = self._eval_q_in(self.t_phase)
        return self.q_in

    def full_matrix(self) -> np.ndarray:
        q_full = np.eye(self.dim, dtype=np.float64)
        q_full[self.d_outer :, self.d_outer :] = self.q_in
        return q_full

    def transport(self, z: np.ndarray) -> np.ndarray:
        """Forward block transport `diag(I_outer, Q_in)` on vector `(64,)` or batch `(B, 64)`."""
        arr = np.asarray(z, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = self.q_in @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ self.q_in.T
        return out

    def transport_inverse(self, z: np.ndarray) -> np.ndarray:
        """Inverse parallel transport `diag(I_outer, Q_in^T)` returning rotated sensory stream to canonical frame."""
        arr = np.asarray(z, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = self.q_in.T @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ self.q_in
        return out

    def transport_with_matrix(self, z: np.ndarray, q_in_mat: np.ndarray) -> np.ndarray:
        arr = np.asarray(z, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = q_in_mat @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ q_in_mat.T
        return out

    def transport_resonator_batch(self, z_work: np.ndarray, r_gated: np.ndarray) -> np.ndarray:
        """
        Apply exact block `SO(64)` operator `diag(I_16, Q_wire(r_gated))` to batch `z_work (B, 64)`.
        Leaves `z_work[:, :16]` (`I_outer`) bit-identically invariant (`0.0` drift!).
        When `r_gated == 0` (non-resonant distractor), `Q_wire(0) == I_48` identically.
        When `wire_mode == "identity"`, applies exact identity `I_64`.
        When `wire_mode == "abelian"`, uses a single shared frame `U_0` (`Q_A Q_B == Q_B Q_A`).
        """
        out = np.asarray(z_work, dtype=np.float64).copy()
        if self.wire_mode == "identity":
            return out
        z_in = out[:, self.d_outer :]
        for k in range(self.n_nonabelian_frames):
            u_f = self.u_frames[0] if self.wire_mode == "abelian" else self.u_frames[k]
            u_coord = z_in @ u_f
            ang = r_gated @ self.w_ang[k].T  # (B, 24)
            c = np.cos(ang)
            s = np.sin(ang)
            u0 = u_coord[:, 0::2]
            u1 = u_coord[:, 1::2]
            v_coord = np.empty_like(u_coord)
            v_coord[:, 0::2] = c * u0 - s * u1
            v_coord[:, 1::2] = s * u0 + c * u1
            z_in = v_coord @ u_f.T
        out[:, self.d_outer :] = z_in
        return out

    def resonator_operator_matrix(self, r_vec: np.ndarray) -> np.ndarray:
        """Explicit `64 x 64` matrix `diag(I_16, Q_wire(r_vec))` for exact algebraic verification."""
        r_row = np.asarray(r_vec, dtype=np.float64).reshape(1, self.k_sub)
        eye64 = np.eye(self.dim, dtype=np.float64)
        r_rep = np.repeat(r_row, self.dim, axis=0)
        return self.transport_resonator_batch(eye64, r_rep).T

    def nonidentity_fro(self) -> float:
        diff = self.q_in - np.eye(self.d_in, dtype=np.float64)
        return math.sqrt(float(np.sum(diff * diff)))

    def orthogonality_err(self) -> float:
        q_full = self.full_matrix()
        err = (q_full.T @ q_full) - np.eye(self.dim, dtype=np.float64)
        return math.sqrt(float(np.sum(err * err)))


# =============================================================================
# Body Configuration & Pure-Physics LivingMindS10B2Body
# =============================================================================
@dataclass(frozen=True)
class S10B2BodyConfig:
    """Physical constants for Stage S10-B2 (`d445`) Cured TEMPORAL + HOMEOSTAT organism body."""

    dim: int = 64
    d_outer: int = 16
    k_sub: int = 8
    # C0 collective quintic Stuart-Landau sensory resonator (equal-norm ||x|| == 1.0 gating!)
    c0_alpha_r: float = 2.60
    c0_c_r: float = 4.20
    c0_lam_r: float = 2.00
    c0_g_r: float = 1.35
    c0_dt: float = 0.12
    c0_n_steps: int = 16
    gate_slope_res: float = 14.0
    gate_theta_res_default: float = 0.62
    gate_slope_cnt: float = 14.0
    gate_theta_cnt: float = 0.55
    # Reciprocal EP body (TEMPORAL-1/2/3)
    ep_h_dim: int = 24
    ep_alpha_h: float = 2.20
    ep_lambda4_h: float = 0.50
    ep_alpha_y: float = 2.20
    ep_lambda4_y: float = 0.50
    ep_g_mouth: float = 0.65
    ep_dt: float = 0.14
    ep_tick_carry: float = 0.25
    ep_train_settle_steps: int = 14
    ep_nudge_steps: int = 10
    ep_fd_settle_steps: int = 110
    ep_beta: float = 0.08
    ep_act_temp: float = 0.35
    ep_weight_decay: float = 0.008
    commit_elig_gamma: float = 0.985
    # Homeostatic coupled-oscillator bank (polar quintic Stuart-Landau + resonance-purity Kuramoto)
    homeo_g_drive: float = 6.50
    homeo_c_bist: float = 2.25
    homeo_gamma_lat: float = 0.22
    homeo_k_sync: float = 7.00
    homeo_k_sens: float = 4.50
    homeo_p_crit: float = 0.90
    homeo_omega_span: float = 1.60
    homeo_alpha_plastic: float = 0.22
    homeo_amp_noise_scale: float = 0.42
    homeo_phase_noise_scale: float = 2.60
    homeo_dt: float = 0.035
    homeo_probe_steps: int = 22
    homeo_main_steps: int = 48
    homeo_probe_T: float = 0.02
    homeo_probe_hbar: float = 0.45
    homeo_res_beta: float = 14.0
    homeo_theta_lit: float = 0.25
    homeo_cold_R_min: float = 0.70
    homeo_hot_explore_min: float = 0.12
    # CTH-4 smooth maturity & uniform Hebbian plasticity parameters (single smooth law across all M slots!)
    life_maturity_slope: float = 14.0
    life_maturity_theta: float = 0.45
    life_imm_a: float = 0.60
    life_imm_c: float = 3.10
    life_imm_lam: float = 1.30
    life_imm_wta_gamma: float = 7.50
    life_imm_wta_thresh: float = 0.50
    life_imm_plastic_p_th: float = 0.65
    life_imm_plastic_eta: float = 1.85
    life_imm_plastic_max: float = 0.99
    life_mat_plastic_p_th: float = 0.035
    life_mat_plastic_eta: float = 0.08
    life_mat_plastic_max: float = 0.25
    life_hebb_pull: float = 1.12
    life_hebb_decay: float = 0.92
    life_hot_explore_min: float = 0.08
    # AnswerHomeostasis & ContHbarOsc_SatCap caps
    answer_homeo_kappa: float = 1.05
    satcap_hbar_max: float = 0.96
    satcap_damp_alpha: float = 0.65


def apply_answer_homeostasis_cap(mat: np.ndarray, kappa: float) -> np.ndarray:
    """Wave 22 `AnswerHomeostasis`: project every column norm onto `<= kappa`."""
    arr = np.asarray(mat, dtype=np.float64).copy()
    cap = max(float(kappa), 1e-8)
    norms = np.sqrt(np.sum(arr * arr, axis=0, keepdims=True))
    scale = np.where(norms > cap, cap / np.maximum(norms, 1e-15), 1.0)
    return arr * scale


def apply_row_homeostasis_cap(mat: np.ndarray, kappa: float) -> tuple[np.ndarray, float]:
    """Row-wise `AnswerHomeostasis` norm cap returning `(capped_mat, max_raw_norm_before_cap)`."""
    arr = np.asarray(mat, dtype=np.float64).copy()
    cap = max(float(kappa), 1e-8)
    norms = np.sqrt(np.sum(arr * arr, axis=1, keepdims=True))
    max_raw = float(np.max(norms)) if norms.size > 0 else 0.0
    scale = np.where(norms > cap, cap / np.maximum(norms, 1e-15), 1.0)
    return arr * scale, max_raw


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
    if nov_val >= nov_thr:
        pt = pts["Hot_Exploration"]
        return (float(pt["T"]), float(pt["h_bar"]), "Hot_Exploration")
    if r_val >= r_thr:
        pt = pts["Cold_Consolidation"]
        return (float(pt["T"]), float(pt["h_bar"]), "Cold_Consolidation")
    pt = pts["Critical_Recall"]
    return (float(pt["T"]), float(pt["h_bar"]), "Critical_Recall")


class LivingMindS10B2Body:
    """
    Unified Pure-Physics Coupled-Oscillator Organism Body for Stage S10-B2 (`d445`):
    - `C0` Resonator Sensory Filter Bank (`U_sens in R^{8 x 64}` from exact Givens+Householder `SO(64)`)
      performing endogenous resonance-subspace gating at strict equal norm `||x_t|| == 1.0`.
    - `TEMPORAL` (#11): Reciprocal EP body (`W_ear`, `K_sym`, `J_mouth`) with cross-tick carry-over,
      genuine full-episode reverse-mode BPTT reference, and causal non-Abelian `SO(64)` working wire.
    - `HOMEOSTAT` (#13): Unified polar quintic Stuart-Landau + resonance-purity Kuramoto oscillator
      bank (identical uniform `[-pi, pi]` initial phases, dynamic `(R_probe, nov)` emergence,
      single smooth uniform Hebbian plasticity law, binding `AnswerHomeostasis` norm cap, and
      live causal `SO(64)` gauge transport).
    """

    def __init__(self, cfg: S10B2BodyConfig, y_dim: int, rng: np.random.Generator) -> None:
        self.cfg = cfg
        self.in_dim = int(cfg.dim)
        self.h_dim = int(cfg.ep_h_dim)
        self.y_dim = int(y_dim)
        self.k_sub = int(cfg.k_sub)

        # Pre-existing orthonormal sensory manifold frame (pure Householder SO(64), ZERO svd/qr!)
        q_sens = build_householder_so_d(self.in_dim, rng, n_pairs=16)
        self.U_sens: np.ndarray = q_sens[: self.k_sub, :].copy()      # (8, 64)
        self.U_orth: np.ndarray = q_sens[self.k_sub :, :].copy()      # (56, 64)

        # Reciprocal coupled-oscillator EP parameters (strictly symmetric K_sym)
        raw_k = rng.standard_normal((self.h_dim, self.h_dim)) * (0.14 / math.sqrt(float(self.h_dim)))
        self.K_sym: np.ndarray = 0.5 * (raw_k + raw_k.T)
        np.fill_diagonal(self.K_sym, 0.0)
        self.W_ear: np.ndarray = rng.standard_normal((self.h_dim, self.in_dim)) * (0.18 / math.sqrt(float(self.in_dim)))
        self.J_mouth: np.ndarray = rng.standard_normal((self.y_dim, self.h_dim)) * (0.55 / math.sqrt(float(self.h_dim)))
        self.b_h: np.ndarray = np.zeros(self.h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.y_dim, dtype=np.float64)

        # Exact Givens+Householder SO(64) working & gauge wire (`I_16 (+) Q_48`)
        self.wire = GivensHouseholderSO64Wire(cfg.dim, cfg.d_outer, cfg.k_sub, rng)

        # Canonical initial 64-D working state z_0 = (z_outer_0, z_in_0) for SO(64) wire transport
        self.z_work_init = np.zeros(self.in_dim, dtype=np.float64)
        self.z_work_init[: cfg.d_outer] = 0.25 * unit_vec(rng.standard_normal(cfg.d_outer))
        self.z_work_init[cfg.d_outer :] = 1.35 * unit_vec(rng.standard_normal(cfg.dim - cfg.d_outer))

        # Orthonormal sensory quadrature axes for Kuramoto sensory carrier phase phi_sens(x)
        u_c = unit_vec(rng.standard_normal(self.in_dim))
        u_s = rng.standard_normal(self.in_dim)
        u_s = unit_vec(u_s - float(np.dot(u_s, u_c)) * u_c)
        self.u_phase_cos: np.ndarray = u_c
        self.u_phase_sin: np.ndarray = u_s

        # Live homeostatic operating state
        self.live_T: float = cfg.homeo_probe_T
        self.live_hbar: float = cfg.homeo_probe_hbar

    def clone(self) -> "LivingMindS10B2Body":
        """Fast exact structural clone copying all physical parameters (zero redundant SO(64) rebuilds)."""
        obj = LivingMindS10B2Body.__new__(LivingMindS10B2Body)
        obj.cfg = self.cfg
        obj.in_dim = self.in_dim
        obj.h_dim = self.h_dim
        obj.y_dim = self.y_dim
        obj.k_sub = self.k_sub
        obj.U_sens = self.U_sens.copy()
        obj.U_orth = self.U_orth.copy()
        obj.K_sym = self.K_sym.copy()
        obj.W_ear = self.W_ear.copy()
        obj.J_mouth = self.J_mouth.copy()
        obj.b_h = self.b_h.copy()
        obj.b_y = self.b_y.copy()
        w_new = GivensHouseholderSO64Wire.__new__(GivensHouseholderSO64Wire)
        w_new.dim = self.wire.dim
        w_new.d_outer = self.wire.d_outer
        w_new.d_in = self.wire.d_in
        w_new.k_sub = self.wire.k_sub
        w_new.n_nonabelian_frames = self.wire.n_nonabelian_frames
        w_new.clone_from(self.wire)
        obj.wire = w_new
        obj.z_work_init = self.z_work_init.copy()
        obj.u_phase_cos = self.u_phase_cos.copy()
        obj.u_phase_sin = self.u_phase_sin.copy()
        obj.live_T = float(self.live_T)
        obj.live_hbar = float(self.live_hbar)
        return obj

    def clone_weights_only(self, other: "LivingMindS10B2Body") -> None:
        """Copy all physical parameters identically for strictly matched initialization across arms."""
        self.U_sens = other.U_sens.copy()
        self.U_orth = other.U_orth.copy()
        self.K_sym = other.K_sym.copy()
        self.W_ear = other.W_ear.copy()
        self.J_mouth = other.J_mouth.copy()
        self.b_h = other.b_h.copy()
        self.b_y = other.b_y.copy()
        self.wire.clone_from(other.wire)
        self.z_work_init = other.z_work_init.copy()
        self.u_phase_cos = other.u_phase_cos.copy()
        self.u_phase_sin = other.u_phase_sin.copy()

    # -------------------------------------------------------------------------
    # C0 Collective Quintic Stuart-Landau Sensory Resonator (Equal-Norm Gating)
    # -------------------------------------------------------------------------
    def settle_c0_resonator(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """
        Settle the `K_sub = 8` collective quintic Stuart-Landau sensory resonator on equal-norm
        inputs `x (B, 64)` (`||x|| == 1.0`):
          `dr/dt = (-alpha_r + c_r ||r||^2 - lam_r ||r||^4) r + g_r (x U_sens^T)`
        Returns `(r_star (B, 8), amp_res (B,))` where manifold-aligned cues ignite into the
        lit limit cycle (`||r*|| ~ 1.0-1.3`) while equal-norm isotropic distractors remain
        sub-threshold (`||r*|| ~ 0.18-0.30`).
        """
        c = self.cfg
        proj = np.asarray(x, dtype=np.float64) @ self.U_sens.T
        r = np.zeros_like(proj)
        a_r = float(c.c0_alpha_r)
        c_r = float(c.c0_c_r)
        l_r = float(c.c0_lam_r)
        g_r = float(c.c0_g_r)
        dt = float(c.c0_dt)
        for _ in range(int(c.c0_n_steps)):
            a2 = np.sum(r * r, axis=-1, keepdims=True)
            dr = (-a_r + c_r * a2 - l_r * (a2 * a2)) * r + g_r * proj
            r = np.clip(r + dt * dr, -3.0, 3.0)
        amp = np.sqrt(np.sum(r * r, axis=-1))
        return r, amp

    def endogenous_resonance_gate(
        self,
        x: np.ndarray,
        theta_res: float | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Endogenous equal-norm resonance gate `g_t = sigmoid(k_res * (||r*(x_t)|| - theta_res))`.
        Reads ONLY the physical `C0` oscillator settle amplitude on unit-norm sensory input `x_t`.
        Returns `(g_t, r_star, amp_res)`.
        """
        c = self.cfg
        thr = float(c.gate_theta_res_default) if theta_res is None else float(theta_res)
        r_star, amp = self.settle_c0_resonator(x)
        g_t = sigmoid_vec(float(c.gate_slope_res) * (amp - thr))
        return g_t, r_star, amp

    def endogenous_cue_counter_gate(self, cue_count: np.ndarray) -> np.ndarray:
        """
        Endogenous 2nd-hop occupancy gate `occ_t = sigmoid(k_cnt * (cue_count - theta_cnt))`
        computed purely from integrated resonance gate `cue_count += g_t` (decoupled from wire
        state so `CommutingWire_I_Ablation` retains an intact 2nd-cue credit gate!).
        """
        c = self.cfg
        return sigmoid_vec(float(c.gate_slope_cnt) * (np.asarray(cue_count, dtype=np.float64) - float(c.gate_theta_cnt)))

    # -------------------------------------------------------------------------
    # Reciprocal EP Energy Functional, Batched Settling, & Full-Episode BPTT
    # -------------------------------------------------------------------------
    def settle_ep_batch(
        self,
        x: np.ndarray,
        u_nudge: np.ndarray | None = None,
        beta: float = 0.0,
        n_steps: int | None = None,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Settle batched reciprocal coupled-oscillator body `(h, y)` under `-grad E`."""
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
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, list[tuple[np.ndarray, np.ndarray]]]:
        """Forward settle recording full discrete Euler tape (for genuine full-episode reverse-mode BPTT)."""
        c = self.cfg
        steps = int(n_steps) if n_steps is not None else int(c.ep_train_settle_steps)
        bsz = x.shape[0]
        h = np.zeros((bsz, self.h_dim), dtype=np.float64) if h_init is None else h_init.copy()
        y = np.zeros((bsz, self.y_dim), dtype=np.float64) if y_init is None else y_init.copy()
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

    def bptt_full_episode_grad_w_ear(
        self,
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]],
        t_decision: int,
        d_obj_dy_dec: np.ndarray,
        carry: float | None = None,
    ) -> np.ndarray:
        """
        Genuine FULL-EPISODE reverse-mode Backpropagation Through Time traversing EVERY episode
        tick `t = T_ep - 1, ..., 0` AND every Euler settling micro-step within each tick, propagating
        adjoints continuously backward across tick boundaries via `carry` (`ep_tick_carry`).
        Returns exact per-episode gradient `d(obj)/dW_ear` of shape `(B, H, in_dim)`.
        """
        c = self.cfg
        dt = float(c.ep_dt)
        ah = float(c.ep_alpha_h)
        lh = float(c.ep_lambda4_h)
        ay = float(c.ep_alpha_y)
        ly = float(c.ep_lambda4_y)
        gm = float(c.ep_g_mouth)
        c_carry = float(c.ep_tick_carry) if carry is None else float(carry)
        k_sym = self.K_sym
        j_m = self.J_mouth
        j_t = j_m.T

        bsz = d_obj_dy_dec.shape[0]
        adj_h = np.zeros((bsz, self.h_dim), dtype=np.float64)
        adj_y = np.zeros((bsz, self.y_dim), dtype=np.float64)
        grad_w_total = np.zeros((bsz, self.h_dim, self.in_dim), dtype=np.float64)

        for t in range(len(ep_tapes) - 1, -1, -1):
            if t == int(t_decision):
                adj_y = adj_y + np.asarray(d_obj_dy_dec, dtype=np.float64)
            x_t, tick_tape = ep_tapes[t]
            grad_drive_h = np.zeros((bsz, self.h_dim), dtype=np.float64)
            for s in range(len(tick_tape) - 1, -1, -1):
                h_s, y_s = tick_tape[s]
                grad_drive_h = grad_drive_h + dt * adj_h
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
            grad_w_total = grad_w_total + grad_drive_h[:, :, None] * x_t[:, None, :]
            # Propagate adjoint continuously across tick boundary t -> t - 1
            adj_h = c_carry * adj_h
            adj_y = c_carry * adj_y

        return grad_w_total

    def compute_local_ep_eligibility_batch(
        self,
        x: np.ndarray,
        rng: np.random.Generator,
        *,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
        beta: float | None = None,
        n_steps: int | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        100% forward-time, spatially local centered +/-beta EP eligibility at tick `t`:
        Returns `(h0, y0, actions, phi_ep, probs)`.
        """
        c = self.cfg
        b_val = float(c.ep_beta) if beta is None else float(beta)
        steps = int(c.ep_train_settle_steps) if n_steps is None else int(n_steps)
        bsz = x.shape[0]

        h0, y0 = self.settle_ep_batch(x, u_nudge=None, beta=0.0, n_steps=steps, h_init=h_init, y_init=y_init)
        probs = boltzmann_probs(y0, c.ep_act_temp)
        actions = sample_boltzmann_actions(probs, rng)

        one_hot = np.zeros((bsz, self.y_dim), dtype=np.float64)
        one_hot[np.arange(bsz), actions] = 1.0
        u_nudge = (one_hot - probs) / max(float(c.ep_act_temp), 1e-6)

        x_cat = np.concatenate([x, x], axis=0)
        u_cat = np.concatenate([u_nudge, -u_nudge], axis=0)
        h_cat_in = np.concatenate([h0, h0], axis=0)
        y_cat_in = np.concatenate([y0, y0], axis=0)
        nudge_steps = int(c.ep_nudge_steps) if n_steps is None else steps
        h_cat, _ = self.settle_ep_batch(
            x_cat, u_nudge=u_cat, beta=b_val, n_steps=nudge_steps, h_init=h_cat_in, y_init=y_cat_in
        )
        dh_ep = (h_cat[:bsz] - h_cat[bsz:]) / (2.0 * b_val)
        phi_ep = dh_ep[:, :, None] * x[:, None, :]
        return h0, y0, actions, phi_ep, probs

    # -------------------------------------------------------------------------
    # Unified Polar Quintic Stuart-Landau + Resonance-Purity Kuramoto Bank (CTH-3)
    # -------------------------------------------------------------------------
    def compute_phase_coherence(self, theta: np.ndarray) -> float:
        """Exact circular Kuramoto phase order parameter `R = |(1/M) sum_k exp(i theta_k)|`."""
        th = np.asarray(theta, dtype=np.float64)
        mx = float(np.mean(np.cos(th)))
        my = float(np.mean(np.sin(th)))
        return math.sqrt(mx * mx + my * my)

    def _local_resonance_purity_and_nov(
        self,
        x_u: np.ndarray,
        k_keys: np.ndarray,
    ) -> tuple[float, float]:
        """
        Compute scale- and occupancy-invariant local resonance consensus `P_cons = sum_m w_m^2`
        and novelty residual `nov = 0.5 * ||x_u - sum_m w_m K_m||^2` from unit direction `x_u`.
        """
        if k_keys.shape[0] <= 0:
            return (0.0, 1.0)
        dots = k_keys @ x_u
        sc = float(self.cfg.homeo_res_beta) * dots
        w = np.exp(sc - float(np.max(sc)))
        w = w / max(float(np.sum(w)), 1e-15)
        p_cons = float(np.sum(w * w))
        diff = x_u - (w @ k_keys)
        nov = 0.5 * float(np.dot(diff, diff))
        return (p_cons, nov)

    def run_homeo_oscillators(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_stream: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
        T_noise: float,
        h_bar: float,
        rng: np.random.Generator,
    ) -> dict[str, Any]:
        """
        Single unified polar quintic Stuart-Landau + resonance-purity Kuramoto SDE governing ALL
        regimes, ALL occupancies (`0.25, 0.75`), and ALL scales (`M = 64, 256`) with ZERO regime
        branches and ZERO planted initial-phase dependencies!
        - `x_stream`: shape `(n_steps, 64)` time-varying sensory stream.
        - Attractive Kuramoto synchronization + sensory carrier phase-locking emerges when
          single-attractor resonance purity `P_cons > p_crit`; repulsive frustration emerges when
          dual-attractor ambiguity or novelty lowers `P_cons < p_crit`!
        """
        c = self.cfg
        m_tot = len(amp_init)
        n_use = int(n_occ)
        xs_arr = np.asarray(x_stream, dtype=np.float64)
        steps = xs_arr.shape[0]
        dt = float(c.homeo_dt)
        g_drv = float(c.homeo_g_drive)
        c_bist = float(c.homeo_c_bist)
        g_lat = float(c.homeo_gamma_lat)
        a_plas = float(c.homeo_alpha_plastic)
        k_sync = float(c.homeo_k_sync)
        k_sens = float(c.homeo_k_sens)
        p_crit = float(c.homeo_p_crit)
        hb = apply_satcap_hbar(h_bar, c.satcap_hbar_max)
        t_val = max(float(T_noise), 0.0)
        sigma_th = math.sqrt(2.0 * (float(c.homeo_phase_noise_scale) * t_val) * dt)
        sigma_amp = math.sqrt(2.0 * (float(c.homeo_amp_noise_scale) * t_val) * dt)
        omega = np.linspace(-float(c.homeo_omega_span), float(c.homeo_omega_span), m_tot, dtype=np.float64)

        k_occ = K_bank[:n_use] if n_use > 0 else K_bank[:0]
        xs_u = row_unit_normalize(xs_arr)
        phi_sens_all = np.arctan2(xs_u @ self.u_phase_sin, xs_u @ self.u_phase_cos)
        if n_use > 0:
            dots_all = xs_u @ k_occ.T
            sc_all = float(c.homeo_res_beta) * dots_all
            sc_all = sc_all - np.max(sc_all, axis=1, keepdims=True)
            w_all = np.exp(sc_all)
            w_all = w_all / np.maximum(np.sum(w_all, axis=1, keepdims=True), 1e-15)
            p_cons_all = np.sum(w_all * w_all, axis=1)
            diff_all = xs_u - (w_all @ k_occ)
            nov_all = 0.5 * np.sum(diff_all * diff_all, axis=1)
            h_drv_occ_all = np.maximum(xs_arr @ k_occ.T, 0.0)
        else:
            p_cons_all = np.zeros(steps, dtype=np.float64)
            nov_all = np.ones(steps, dtype=np.float64)
            h_drv_occ_all = np.zeros((steps, 0), dtype=np.float64)

        delta_p_all = (p_cons_all - p_crit) / max(1.0 - p_crit, 1e-6)
        k_eff_all = k_sync * delta_p_all
        f_lock_all = k_sens * np.maximum(delta_p_all, 0.0)

        amp = np.abs(np.asarray(amp_init, dtype=np.float64)).copy()
        th = np.asarray(theta_init, dtype=np.float64).copy()
        nov_mean = float(np.mean(nov_all)) if steps > 0 else 1.0
        pcons_mean = float(np.mean(p_cons_all)) if steps > 0 else 0.0

        for s in range(steps):
            cos_th = np.cos(th)
            sin_th = np.sin(th)
            mx = float(np.mean(cos_th))
            my = float(np.mean(sin_th))
            dth = omega + float(k_eff_all[s]) * (my * cos_th - mx * sin_th) + float(f_lock_all[s]) * np.sin(float(phi_sens_all[s]) - th)

            r2 = amp * amp
            da = np.empty(m_tot, dtype=np.float64)
            if n_use > 0:
                active_ex = np.maximum(r2[:n_use] - 0.14, 0.0)
                tot_ex = float(np.sum(active_ex))
                mu_occ = g_drv * (h_drv_occ_all[s] - hb) - g_lat * (tot_ex - active_ex)
                da[:n_use] = amp[:n_use] * (mu_occ + c_bist * r2[:n_use] - (r2[:n_use] * r2[:n_use]))
            if n_use < m_tot:
                r2_p = r2[n_use:]
                da[n_use:] = amp[n_use:] * (-a_plas - r2_p)

            if t_val > 0.0:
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
            "novelty": nov_mean,
            "mean_p_cons": pcons_mean,
            "explore_energy": float(e_explore),
        }

    def sense_homeo_observables(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_probe_stream: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
        rng: np.random.Generator,
    ) -> tuple[float, float, np.ndarray]:
        """
        Unsupervised dynamical probe window (`K_probe` steps at neutral probe operating point)
        measuring strictly local `(R_probe, nov_probe)` emerging dynamically from the ODE,
        returning `(R_probe, nov_probe, theta_after_probe)`.
        """
        out = self.run_homeo_oscillators(
            amp_init,
            theta_init,
            x_probe_stream,
            K_bank,
            n_occ,
            T_noise=self.cfg.homeo_probe_T,
            h_bar=self.cfg.homeo_probe_hbar,
            rng=rng,
        )
        return (float(out["coherence_R"]), float(out["novelty"]), out["theta"])

    # -------------------------------------------------------------------------
    # Unified Smooth Continual-Life Oscillator ODE & Uniform Hebbian Plasticity (CTH-4)
    # -------------------------------------------------------------------------
    def run_unified_life_oscillators(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_stream: np.ndarray,
        K_bank: np.ndarray,
        T_noise: float,
        h_bar: float,
        rng: np.random.Generator,
    ) -> dict[str, Any]:
        """
        Single smooth, regime-blind, arm-blind, index-blind coupled-oscillator ODE over ALL `M`
        memory oscillators in `CTH-4`. Slot maturity `m_k = sigmoid(14 * (||K_k|| - 0.45))`
        emerges continuously from synaptic norm alone (ZERO `n_occ` split, ZERO regime label!).
        """
        c = self.cfg
        m_tot = len(amp_init)
        xs_arr = np.asarray(x_stream, dtype=np.float64)
        steps = xs_arr.shape[0]
        dt = float(c.homeo_dt)
        g_drv = float(c.homeo_g_drive)
        c_bist = float(c.homeo_c_bist)
        g_lat = float(c.homeo_gamma_lat)
        k_sync = float(c.homeo_k_sync)
        k_sens = float(c.homeo_k_sens)
        p_crit = float(c.homeo_p_crit)
        hb = apply_satcap_hbar(h_bar, c.satcap_hbar_max)
        t_val = max(float(T_noise), 0.0)
        sigma_th = math.sqrt(2.0 * (float(c.homeo_phase_noise_scale) * t_val) * dt)
        sigma_amp = math.sqrt(2.0 * (float(c.homeo_amp_noise_scale) * t_val) * dt)
        omega = np.linspace(-float(c.homeo_omega_span), float(c.homeo_omega_span), m_tot, dtype=np.float64)

        # Continuous physical maturity from key norm ||K_m||_2
        k_norms = np.sqrt(np.sum(K_bank * K_bank, axis=1))
        mat_w = sigmoid_vec(float(c.life_maturity_slope) * (k_norms - float(c.life_maturity_theta)))
        imm_w = 1.0 - mat_w
        k_unit = K_bank / np.maximum(k_norms[:, None], 1e-12)

        a_imm = float(c.life_imm_a)
        c_imm = float(c.life_imm_c)
        l_imm = float(c.life_imm_lam)
        g_wta = float(c.life_imm_wta_gamma)
        th_wta = float(c.life_imm_wta_thresh)

        # Precompute static stream projections in one BLAS pass (mathematically identical to per-step matvecs!)
        xs_u = row_unit_normalize(xs_arr)
        phi_sens_all = np.arctan2(xs_u @ self.u_phase_sin, xs_u @ self.u_phase_cos)
        dots_all = xs_u @ k_unit.T
        sc_all = float(c.homeo_res_beta) * dots_all - 20.0 * imm_w[None, :]
        sc_all = sc_all - np.max(sc_all, axis=1, keepdims=True)
        w_all = np.exp(sc_all)
        w_all = w_all / np.maximum(np.sum(w_all, axis=1, keepdims=True), 1e-15)
        p_cons_all = np.sum(w_all * w_all, axis=1)
        diff_all = xs_u - (w_all @ k_unit)
        nov_mean = float(np.mean(0.5 * np.sum(diff_all * diff_all, axis=1))) if steps > 0 else 1.0
        delta_p_all = (p_cons_all - p_crit) / max(1.0 - p_crit, 1e-6)
        k_eff_all = k_sync * delta_p_all
        f_lock_all = k_sens * np.maximum(delta_p_all, 0.0)
        h_drv_all = np.maximum(xs_arr @ K_bank.T, 0.0)

        amp = np.abs(np.asarray(amp_init, dtype=np.float64)).copy()
        th = np.asarray(theta_init, dtype=np.float64).copy()

        for s in range(steps):
            cos_th = np.cos(th)
            sin_th = np.sin(th)
            mx = float(np.mean(cos_th))
            my = float(np.mean(sin_th))
            dth = omega + float(k_eff_all[s]) * (my * cos_th - mx * sin_th) + float(f_lock_all[s]) * np.sin(float(phi_sens_all[s]) - th)

            # Smooth unified amplitude dynamics across ALL M oscillators
            r2 = amp * amp
            act_ex_m = mat_w * np.maximum(r2 - 0.14, 0.0)
            tot_ex_m = float(np.sum(act_ex_m))
            mu_m = g_drv * (h_drv_all[s] - hb) - g_lat * (tot_ex_m - act_ex_m)
            da_m = amp * (mu_m + c_bist * r2 - (r2 * r2))

            act_ex_p = imm_w * np.maximum(r2 - th_wta, 0.0)
            tot_ex_p = float(np.sum(act_ex_p))
            da_p = amp * (-a_imm + c_imm * r2 - l_imm * (r2 * r2) - g_wta * (tot_ex_p - act_ex_p))

            da = mat_w * da_m + imm_w * da_p

            if t_val > 0.0:
                amp = np.clip(np.abs(amp + dt * da + sigma_amp * rng.standard_normal(m_tot)), 0.0, 2.5)
                th = th + dt * dth + sigma_th * rng.standard_normal(m_tot)
            else:
                amp = np.clip(np.abs(amp + dt * da), 0.0, 2.5)
                th = th + dt * dth

        p_final = amp * amp
        r_final = self.compute_phase_coherence(th)
        e_explore = float(np.sum(imm_w * p_final) / max(float(np.sum(imm_w)), 1e-12))
        return {
            "amp": amp,
            "theta": th,
            "powers": p_final,
            "coherence_R": float(r_final),
            "novelty": nov_mean,
            "explore_energy": float(e_explore),
            "imm_weights": imm_w,
        }

    def apply_uniform_hebbian_plasticity(
        self,
        K_bank: np.ndarray,
        powers: np.ndarray,
        x_sensory: np.ndarray,
        *,
        use_answer_homeo_cap: bool = True,
    ) -> tuple[np.ndarray, float, int]:
        """
        SINGLE uniform, regime-blind, arm-blind, temperature-branch-free local Hebbian plasticity
        law executed identically by EVERY `CTH-4` arm on EVERY trial of EVERY phase:
          - Driven strictly by settled Langevin oscillator power `p_m = amp_m^2` and smooth
            synaptic maturity `m_k = sigmoid(14 * (||K_k|| - 0.45))`.
          - Immature winners nucleated at high `T` imprint novel Day-2 concepts directly into `K_bank`.
          - Sustained high `T` (`AlwaysHot`) thermally excites rival/neighboring Day-1 oscillators
            across consolidation/recall phases, physically eroding Day-1 keys with ZERO scripted drift!
          - Bounded by binding `AnswerHomeostasis` norm cap `<= kappa = 1.05`.
        Returns `(K_bank_new, max_raw_norm_before_cap, n_immature_imprints)`.
        """
        c = self.cfg
        x_u = unit_vec(x_sensory)
        k_norms = np.sqrt(np.sum(K_bank * K_bank, axis=1))
        mat_w = sigmoid_vec(float(c.life_maturity_slope) * (k_norms - float(c.life_maturity_theta)))
        imm_w = 1.0 - mat_w

        act_imm = np.maximum(powers - float(c.life_imm_plastic_p_th), 0.0)
        act_mat = np.maximum(powers - float(c.life_mat_plastic_p_th), 0.0)
        n_imm = int(np.sum((imm_w > 0.5) & (powers > float(c.life_imm_plastic_p_th))))

        step_imm = np.minimum(float(c.life_imm_plastic_eta) * act_imm, float(c.life_imm_plastic_max))
        step_mat = np.minimum(float(c.life_mat_plastic_eta) * act_mat, float(c.life_mat_plastic_max))
        step_w = (imm_w * step_imm + mat_w * step_mat)[:, None]

        k_updated = K_bank + step_w * (float(c.life_hebb_pull) * x_u[None, :] - float(c.life_hebb_decay) * K_bank)
        if use_answer_homeo_cap:
            k_capped, max_raw = apply_row_homeostasis_cap(k_updated, c.answer_homeo_kappa)
            return (k_capped, max_raw, n_imm)
        max_raw = float(np.max(np.sqrt(np.sum(k_updated * k_updated, axis=1))))
        return (k_updated, max_raw, n_imm)


# =============================================================================
# Deterministic Body Construction & Analytic Unit Checks (ZERO empirical tuning)
# =============================================================================
def verify_s10b2_body_unit_checks(seed: int = 44501) -> dict[str, Any]:
    """
    Deterministic analytic / construction checks belonging strictly to `unit_checks`:
    1. Givens+Householder `SO(64)` clock wire AND resonator-driven non-Abelian wire orthogonality
       (`< 1e-12`), `||Q - I||_F > 8.0`, commutator `||[Q_A, Q_B]||_F > 4.0`, and exact `I_outer`
       invariance (`drift == 0.0`).
    2. Single-step equilibrium centered +/-beta EP FD gradcheck (`cos >= 0.999999`),
       full-episode multi-tick `CTH-1` reverse-mode BPTT FD gradcheck (`cos >= 0.999999`), AND
       full-episode 2-hop `SO(64)` `CTH-2` reverse-mode BPTT FD gradcheck (`cos >= 0.999999`).
    3. `select_homeo_point(R, nov, selector_params)` signature & zero-occupancy/regime dependence.
    4. `AnswerHomeostasis` cap & `ContHbarOsc_SatCap` saturation bound invariant.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 9001]))
    cfg = S10B2BodyConfig()
    body = LivingMindS10B2Body(cfg, y_dim=4, rng=rng)

    # 1. Clock-stepped SO(64) wire + continuous resonator-driven non-Abelian SO(64) wire checks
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

    # Continuous resonator-driven non-Abelian operators Q_A, Q_B in SO(64)
    p_a = body.U_sens[0][None, :]
    p_b = body.U_sens[1][None, :]
    r_a, _ = body.settle_c0_resonator(p_a)
    r_b, _ = body.settle_c0_resonator(p_b)
    q_a = body.wire.resonator_operator_matrix(r_a[0])
    q_b = body.wire.resonator_operator_matrix(r_b[0])
    qa_orth_err = math.sqrt(float(np.sum(((q_a.T @ q_a) - np.eye(cfg.dim)) ** 2)))
    qb_orth_err = math.sqrt(float(np.sum(((q_b.T @ q_b) - np.eye(cfg.dim)) ** 2)))
    comm = (q_a @ q_b) - (q_b @ q_a)
    nonabelian_comm_fro = math.sqrt(float(np.sum(comm * comm)))
    # Check exact I_outer invariance of resonator wire
    z_batch = body.z_work_init[None, :].copy()
    z_ab = body.wire.transport_resonator_batch(body.wire.transport_resonator_batch(z_batch, r_a), r_b)
    res_outer_drift = vec_norm(z_ab[0, : cfg.d_outer] - body.z_work_init[: cfg.d_outer])
    max_outer_drift = max(max_outer_drift, res_outer_drift)
    max_orth_err = max(max_orth_err, qa_orth_err, qb_orth_err)

    so64_ok = bool(
        max_orth_err < 1e-12
        and min_nonid > 8.0
        and nonabelian_comm_fro > 4.0
        and max_outer_drift == 0.0
    )

    # 2a. Single-step equilibrium centered +/-beta EP FD gradcheck (cos >= 0.999999)
    x_one = unit_vec(rng.standard_normal(cfg.dim))[None, :]
    u_one = rng.standard_normal((1, 4))
    u_one = u_one - np.mean(u_one, axis=1, keepdims=True)
    beta_fd = 1e-3
    n_fd_steps = cfg.ep_fd_settle_steps

    h0, y0, tape_fd = body.settle_ep_batch_with_tape(x_one, n_steps=n_fd_steps)
    h_pos, _ = body.settle_ep_batch(x_one, u_nudge=u_one, beta=beta_fd, n_steps=n_fd_steps, h_init=h0, y_init=y0)
    h_neg, _ = body.settle_ep_batch(x_one, u_nudge=u_one, beta=-beta_fd, n_steps=n_fd_steps, h_init=h0, y_init=y0)
    g_ep_w = ((h_pos[0] - h_neg[0])[:, None] * x_one[0][None, :]) / (2.0 * beta_fd)

    eps_fd = 1e-5
    sample_coords = [((idx * 5) % body.h_dim, (idx * 11) % body.in_dim) for idx in range(36)]
    fd_vals = np.zeros(len(sample_coords), dtype=np.float64)
    ep_vals = np.zeros(len(sample_coords), dtype=np.float64)
    for k, (rr, cc) in enumerate(sample_coords):
        orig = float(body.W_ear[rr, cc])
        body.W_ear[rr, cc] = orig + eps_fd
        _, yp = body.settle_ep_batch(x_one, n_steps=n_fd_steps)
        body.W_ear[rr, cc] = orig - eps_fd
        _, ym = body.settle_ep_batch(x_one, n_steps=n_fd_steps)
        body.W_ear[rr, cc] = orig
        fd_vals[k] = (float(np.dot(u_one[0], yp[0])) - float(np.dot(u_one[0], ym[0]))) / (2.0 * eps_fd)
        ep_vals[k] = float(g_ep_w[rr, cc])
    ep_fd_cos = float(np.dot(ep_vals, fd_vals) / max(vec_norm(ep_vals) * vec_norm(fd_vals), 1e-15))
    ep_fd_rel_err = vec_norm(ep_vals - fd_vals) / max(vec_norm(fd_vals), 1e-15)

    # 2b. Full-episode multi-tick reverse-mode BPTT FD gradcheck (CTH-1 carry + CTH-2 SO(64) wire sequence!)
    def _full_episode_bptt_check(x_seq_check: np.ndarray, t_dec: int) -> tuple[float, float]:
        t_len = x_seq_check.shape[1]
        n_st = cfg.ep_train_settle_steps

        def _fwd_ep() -> tuple[float, list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]]]:
            hc = np.zeros((1, body.h_dim), dtype=np.float64)
            yc = np.zeros((1, body.y_dim), dtype=np.float64)
            tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []
            y_dec = yc
            for tt in range(t_len):
                xt = x_seq_check[:, tt, :]
                hc, yc, t_tape = body.settle_ep_batch_with_tape(
                    xt, n_steps=n_st, h_init=cfg.ep_tick_carry * hc, y_init=cfg.ep_tick_carry * yc
                )
                tapes.append((xt, t_tape))
                if tt == t_dec:
                    y_dec = yc.copy()
            return float(np.dot(u_one[0], y_dec[0])), tapes

        _, tapes0 = _fwd_ep()
        g_bptt = body.bptt_full_episode_grad_w_ear(tapes0, t_decision=t_dec, d_obj_dy_dec=u_one)[0]
        fd_v = np.zeros(len(sample_coords), dtype=np.float64)
        bp_v = np.zeros(len(sample_coords), dtype=np.float64)
        eps_ep = 1e-6
        for k, (rr, cc) in enumerate(sample_coords):
            orig = float(body.W_ear[rr, cc])
            body.W_ear[rr, cc] = orig + eps_ep
            vp, _ = _fwd_ep()
            body.W_ear[rr, cc] = orig - eps_ep
            vm, _ = _fwd_ep()
            body.W_ear[rr, cc] = orig
            fd_v[k] = (vp - vm) / (2.0 * eps_ep)
            bp_v[k] = float(g_bptt[rr, cc])
        cos_v = float(np.dot(bp_v, fd_v) / max(vec_norm(bp_v) * vec_norm(fd_v), 1e-15))
        rel_v = vec_norm(bp_v - fd_v) / max(vec_norm(fd_v), 1e-15)
        return cos_v, rel_v

    x_seq_cth1 = row_unit_normalize(rng.standard_normal((1, 6, cfg.dim)))
    bptt_cth1_cos, bptt_cth1_rel = _full_episode_bptt_check(x_seq_cth1, t_dec=3)

    # Full-episode CTH-2 sequence driven through live SO(64) resonator wire
    z_seq_list: list[np.ndarray] = []
    zw_cur = body.z_work_init[None, :].copy()
    for tt in range(6):
        xt_raw = p_a if tt == 1 else (p_b if tt == 3 else row_unit_normalize(rng.standard_normal((1, cfg.dim))))
        gt, r_st, _ = body.endogenous_resonance_gate(xt_raw)
        zw_cur = body.wire.transport_resonator_batch(zw_cur, gt[:, None] * r_st)
        z_seq_list.append(zw_cur.copy())
    z_seq_cth2 = np.stack(z_seq_list, axis=1)  # (1, 6, 64)
    bptt_cth2_cos, bptt_cth2_rel = _full_episode_bptt_check(z_seq_cth2, t_dec=3)

    ep_fd_ok = bool(
        ep_fd_cos >= 0.999999
        and ep_fd_rel_err < 1e-3
        and bptt_cth1_cos >= 0.999999
        and bptt_cth1_rel < 1e-6
        and bptt_cth2_cos >= 0.999999
        and bptt_cth2_rel < 1e-6
    )

    # 3. C4 Selector strict signature & zero-occupancy/regime dependence check
    sig = inspect.signature(select_homeo_point)
    param_names = tuple(sig.parameters.keys())
    dummy_sel = {
        "R_thresh": 0.50,
        "nov_thresh": 0.24,
        "operating_points": {
            "Cold_Consolidation": {"T": 0.01, "h_bar": 0.24},
            "Critical_Recall": {"T": 0.01, "h_bar": 0.74},
            "Hot_Exploration": {"T": 0.72, "h_bar": 0.84},
        },
    }
    sel_cold = select_homeo_point(0.92, 0.02, dummy_sel)
    sel_crit = select_homeo_point(0.08, 0.04, dummy_sel)
    sel_hot = select_homeo_point(0.08, 0.45, dummy_sel)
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
    h_cur = 0.24
    max_hbar_traj = h_cur
    for target in (0.74, 1.50, 2.20, 0.24, 1.80):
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
        "so64_nonabelian_comm_fro": float(nonabelian_comm_fro),
        "i_outer_max_drift": float(max_outer_drift),
        "ep_fd_ok": ep_fd_ok,
        "ep_fd_cos": float(ep_fd_cos),
        "ep_fd_rel_err": float(ep_fd_rel_err),
        "bptt_cth1_full_ep_cos": float(bptt_cth1_cos),
        "bptt_cth1_full_ep_rel": float(bptt_cth1_rel),
        "bptt_cth2_full_ep_cos": float(bptt_cth2_cos),
        "bptt_cth2_full_ep_rel": float(bptt_cth2_rel),
        "selector_zero_occ_ok": selector_ok,
        "selector_param_names": list(param_names),
        "caps_ok": caps_ok,
        "answer_homeo_max_col_norm": float(max_col_norm),
        "satcap_max_hbar_traj": float(max_hbar_traj),
    }


__all__ = [
    "GivensHouseholderSO64Wire",
    "LivingMindS10B2Body",
    "S10B2BodyConfig",
    "apply_answer_homeostasis_cap",
    "apply_row_homeostasis_cap",
    "apply_satcap_hbar",
    "block_givens_2x2",
    "boltzmann_probs",
    "build_householder_so_d",
    "calibrate_unsupervised_1d_threshold",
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
    "verify_s10b2_body_unit_checks",
]

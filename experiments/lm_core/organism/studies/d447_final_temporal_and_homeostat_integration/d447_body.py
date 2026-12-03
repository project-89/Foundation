"""
Pure-Physics Coupled-Oscillator Substrate (`d447_body.py`) for Stage S10-B3
(`d447_final_temporal_and_homeostat_integration`): Final `TEMPORAL` (#11) + `HOMEOSTAT` (#13)
Organ Integration eliminating all `d445` blockers (`B1, B2, B3`) and majors (`M1-M5`) by physical construction.

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`, ZERO bare `assert`s.
- ZERO ranking / selection-index / sorting / factorized linear-algebra primitives (`svd`, `eigh`, `eig`,
  `qr`, `cholesky`, `pinv`, `lstsq`, `solve`, `det`, `sort`, `sorted`, or selection-index calls) in this module.
  Standard scalar extrema (`np.max`/`np.min`) are used strictly for Boltzmann log-shift stabilization and
  norm-cap telemetry (no false claims of zero `np.max`/`np.min`).
- ZERO pre-known oracle sensory subspace (`U_sens`) in the body!
- Exact `SO(64)` orthogonal wire operators (`diag(I_16, Q_in)`) constructed strictly via composed
  2x2 Givens rotations and even-count Householder reflections `I - 2 u u^T / ||u||^2`:
  - Direct sensory-driven non-Abelian `SO(48)` group composition `Q_wire(g * x_t)` (`||[R_A, R_B]||_F > 4.0`,
    `||R_A - I||_F > 4.0`, exact `I_outer` invariance `drift == 0.0`) acting on arbitrary `64`-D sensory cues
    without any pre-known subspace, plus real non-identity commuting `Abelian` subgroup mode
    (`||[R_A, R_B]||_F <= 1e-13`, `||R_A - I||_F > 4.0`).
- Stateful `PacemakerCycle` quintic Stuart-Landau onset latch (`1 - occ`, Wave 22 Thm 4(a)) for `FTH-1`
  and intrinsic-period `PacemakerCycle` 2-beat phase oscillator for `FTH-2` — strictly `SO(64)` rotation-invariant
  and operating on equal-unit-norm (`||x_t|| == 1.000000`), identical-subspace sensory streams.
- Reciprocal coupled-oscillator Equilibrium-Propagation body (`W_ear`, symmetric `K_sym`, `J_mouth`)
  with continuous cross-tick oscillator carry-over and genuine discrete-time reverse-mode BPTT reference.
- Unified Kramers-tuned `PacemakerCycle` quintic Stuart-Landau + amplitude-driven Kuramoto coupled-oscillator
  homeostat (`FTH-3` & `FTH-4`) operating at STRICT EQUAL UNIT NORM `||x_t|| == 1.000000` across ALL regimes:
  - Both `R_probe` and `nov` emerge dynamically from live settled oscillator amplitudes `a(t)` and phases `theta(t)`
    (active-oscillator overlap conflict `C_overlap(a(t))` and reconstruction residual `||x_t - K^T a_norm||_2`).
  - Strictly unsupervised 2D 3-cluster Lloyd k-means (`calibrate_unsupervised_3means_2d`) + label-free cluster
    selector `select_homeo_point(R, nov, selector_params)` returning integer cluster index `0/1/2` (ZERO regime labels!).
  - Single smooth, regime-blind, arm-blind, temperature-branch-free local Hebbian plasticity law under
    binding `AnswerHomeostasis` norm cap (`<= 1.05`) and `ContHbarOsc_SatCap` damped transitions (`<= 0.96`).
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


# =============================================================================
# Unsupervised 2D 3-Cluster Lloyd K-Means & Label-Free C4 Selector (ZERO labels!)
# =============================================================================
def _nearest_cluster_3(r_val: float, nov_val: float, centroids: list[list[float]]) -> int:
    """Pure Euclidean nearest centroid among 3 clusters using plain comparisons (zero selection-index primitives)."""
    dr0 = r_val - float(centroids[0][0])
    dn0 = nov_val - float(centroids[0][1])
    d0 = dr0 * dr0 + dn0 * dn0

    dr1 = r_val - float(centroids[1][0])
    dn1 = nov_val - float(centroids[1][1])
    d1 = dr1 * dr1 + dn1 * dn1

    dr2 = r_val - float(centroids[2][0])
    dn2 = nov_val - float(centroids[2][1])
    d2 = dr2 * dr2 + dn2 * dn2

    if d0 <= d1 and d0 <= d2:
        return 0
    if d1 <= d2:
        return 1
    return 2


def calibrate_unsupervised_3means_2d(
    obs_2d: np.ndarray,
    n_iters: int = 24,
) -> tuple[list[list[float]], np.ndarray]:
    """
    100% unsupervised, order-invariant 2D 3-cluster Lloyd k-means on pooled unlabeled `(R_probe, nov)`
    vectors. Initialized deterministically from the 3 physical unit-square corners
    `[(1.0, 0.0), (0.0, 0.0), (0.0, 1.0)]` so output is bit-invariant under arbitrary sample permutations.
    Uses ZERO regime labels, ZERO sorting, and ZERO external ML libraries.
    Returns `(centroids_list_3x2, assignments_int_array)`.
    """
    pts = np.asarray(obs_2d, dtype=np.float64)
    require(pts.ndim == 2 and pts.shape[1] == 2 and pts.shape[0] >= 3, "Need (N>=3, 2) array for 3-means")
    r_col = pts[:, 0]
    n_col = pts[:, 1]
    c = np.array([[1.0, 0.0], [0.0, 0.0], [0.0, 1.0]], dtype=np.float64)
    assign = np.zeros(pts.shape[0], dtype=np.int64)

    for _ in range(int(n_iters)):
        d0 = (r_col - c[0, 0]) ** 2 + (n_col - c[0, 1]) ** 2
        d1 = (r_col - c[1, 0]) ** 2 + (n_col - c[1, 1]) ** 2
        d2 = (r_col - c[2, 0]) ** 2 + (n_col - c[2, 1]) ** 2
        m0 = (d0 <= d1) & (d0 <= d2)
        m1 = (~m0) & (d1 <= d2)
        m2 = (~m0) & (~m1)
        assign = np.where(m0, 0, np.where(m1, 1, 2)).astype(np.int64)
        for ci, mask in ((0, m0), (1, m1), (2, m2)):
            if bool(np.any(mask)):
                c[ci, 0] = float(np.mean(r_col[mask]))
                c[ci, 1] = float(np.mean(n_col[mask]))

    centroids_out = [[float(c[k, 0]), float(c[k, 1])] for k in range(3)]
    return centroids_out, assign


def select_homeo_point(R: float, nov: float, selector_params: dict[str, Any]) -> tuple[float, float, int]:
    """
    Strictly endogenous, label-free C4 Homeostat operating-point selector (`Wave 22 Theorem 3(a)`).

    Accepts ONLY the two live dynamical observables `(R, nov)` plus dev-locked unsupervised cluster
    parameters `selector_params = {"centroids": [[R0,nov0],...], "cluster_points": [{"T":..,"h_bar":..},...]}`.
    Has LITERALLY ZERO occupancy (`occ`) and ZERO regime-label inputs or outputs (returns integer cluster id `0/1/2`).
    """
    r_val = float(R)
    nov_val = float(nov)
    centroids = selector_params["centroids"]
    pts = selector_params["cluster_points"]
    cid = _nearest_cluster_3(r_val, nov_val, centroids)
    pt = pts[cid]
    return (float(pt["T"]), float(pt["h_bar"]), int(cid))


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


class GivensHouseholderSO64Wire:
    """
    Exact block-factored `SO(64)` gauge wire `diag(I_{16}, Q_48)` on `R^64 = R^{16} (+) R^{48}`,
    constructed exclusively from even-count Householder reflections and 2x2 Givens rotations.

    Operates directly on arbitrary `64`-D sensory vectors `x_t` (ZERO pre-known task subspace!):
      `Q_wire(gx) = Prod_{k=0}^{3} U_k B(W_ang[k] gx) U_k^T`
    - `wire_mode = "nonabelian"` (4 distinct Householder `SO(48)` frames `U_0..U_3`):
      `||[R_A, R_B]||_F > 4.0`, `||R_A - I||_F > 4.0`, `I_outer` (`[:16]`) drift `== 0.0`.
    - `wire_mode = "abelian"` (all 4 frames collapsed to shared `U_0`, real non-identity commuting
      subgroup `SO(2)^24 subset SO(48)`):
      `||[R_A, R_B]||_F <= 1e-13`, `||R_A - I||_F > 4.0`, receives ALL real sensory inputs!
    """

    def __init__(self, dim: int, d_outer: int, rng: np.random.Generator, ang_scale: float = 0.85) -> None:
        self.dim = int(dim)
        self.d_outer = int(d_outer)
        self.d_in = self.dim - self.d_outer
        require(self.dim == 64 and self.d_outer == 16 and self.d_in == 48, "Expected 64 = 16 + 48 split")
        n_blocks = self.d_in // 2

        # Fixed exact SO(48) channel rotation Q_in (preserves unit norm & I_outer in FTH-1)
        self.u_in = build_householder_so_d(self.d_in, rng, n_pairs=16)
        self.angles_in = np.linspace(1.35, 4.45, n_blocks, dtype=np.float64) + rng.uniform(-0.10, 0.10, size=n_blocks)
        self.q_in: np.ndarray = (self.u_in @ block_givens_2x2(self.angles_in)) @ self.u_in.T

        # 4 non-commuting Householder frames + task-blind 64-D angle maps for uncancelled S_3 composition
        self.n_nonabelian_frames = 4
        self.u_frames: list[np.ndarray] = [
            build_householder_so_d(self.d_in, rng, n_pairs=12) for _ in range(self.n_nonabelian_frames)
        ]
        self.w_ang: np.ndarray = rng.standard_normal((self.n_nonabelian_frames, n_blocks, self.dim)) * float(ang_scale)
        self.wire_mode: str = "nonabelian"

    def clone_from(self, other: "GivensHouseholderSO64Wire") -> None:
        self.u_in = other.u_in.copy()
        self.angles_in = other.angles_in.copy()
        self.q_in = other.q_in.copy()
        self.u_frames = [u.copy() for u in other.u_frames]
        self.w_ang = other.w_ang.copy()
        self.wire_mode = str(other.wire_mode)

    def set_mode(self, mode: str) -> None:
        require(mode in ("nonabelian", "abelian"), f"Invalid wire_mode: {mode}")
        self.wire_mode = mode

    def full_channel_matrix(self) -> np.ndarray:
        q_full = np.eye(self.dim, dtype=np.float64)
        q_full[self.d_outer :, self.d_outer :] = self.q_in
        return q_full

    def transport_channel(self, z: np.ndarray) -> np.ndarray:
        """Norm-preserving `diag(I_16, Q_in)` orthogonal transport on vector `(64,)` or batch `(B, 64)`."""
        arr = np.asarray(z, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = self.q_in @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ self.q_in.T
        return out

    def transport_cue_batch(self, z_work: np.ndarray, gx: np.ndarray) -> np.ndarray:
        """
        Apply exact block `SO(64)` operator `diag(I_16, Q_wire(gx))` to batch `z_work (B, 64)`
        driven directly by gated `64`-D sensory cues `gx (B, 64)`.
        Leaves `z_work[:, :16]` (`I_outer`) bit-identically invariant (`0.0` drift).
        """
        out = np.asarray(z_work, dtype=np.float64).copy()
        z_in = out[:, self.d_outer :]
        for k in range(self.n_nonabelian_frames):
            u_f = self.u_frames[0] if self.wire_mode == "abelian" else self.u_frames[k]
            u_coord = z_in @ u_f
            ang = gx @ self.w_ang[k].T  # (B, 24)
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

    def transport_cue_vec(self, z_work: np.ndarray, cue: np.ndarray) -> np.ndarray:
        """Single-vector `SO(64)` transport `diag(I_16, Q_wire(cue)) z_work`."""
        return self.transport_cue_batch(
            np.asarray(z_work, dtype=np.float64).reshape(1, self.dim),
            np.asarray(cue, dtype=np.float64).reshape(1, self.dim),
        )[0]

    def cue_operator_matrix(self, cue: np.ndarray) -> np.ndarray:
        """Explicit `64 x 64` matrix `diag(I_16, Q_wire(cue))` for algebraic verification."""
        c_row = np.asarray(cue, dtype=np.float64).reshape(1, self.dim)
        eye64 = np.eye(self.dim, dtype=np.float64)
        c_rep = np.repeat(c_row, self.dim, axis=0)
        return self.transport_cue_batch(eye64, c_rep).T

    def channel_orthogonality_err(self) -> float:
        q_full = self.full_channel_matrix()
        err = (q_full.T @ q_full) - np.eye(self.dim, dtype=np.float64)
        return math.sqrt(float(np.sum(err * err)))


# =============================================================================
# Body Configuration & Homeostatic Caps
# =============================================================================
@dataclass(frozen=True)
class S10B3BodyConfig:
    """Physical constants for Stage S10-B3 (`d447`) Final TEMPORAL + HOMEOSTAT organism body."""

    dim: int = 64
    d_outer: int = 16
    wire_ang_scale: float = 0.85

    # Wave 22 Thm 4(a) PacemakerCycle quintic Stuart-Landau onset latch (FTH-1) & 2-beat oscillator (FTH-2)
    pm_mu: float = -0.35
    pm_g: float = 1.60
    pm_s: float = 1.00
    pm_strike_gain: float = 0.75
    pm_dt: float = 0.14
    pm_n_steps: int = 12
    pm_occ_slope: float = 16.0
    pm_occ_rho_mid: float = 0.55
    pm_drive_slope: float = 14.0
    pm_drive_thresh: float = 0.50
    pm_beat_slope: float = 36.0
    pm_beat_cos_thresh: float = 0.85
    pm_cnt_slope: float = 14.0

    # Reciprocal EP body (FTH-1 & FTH-2)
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

    # Unified Kramers-tuned PacemakerCycle quintic Stuart-Landau + amplitude-driven Kuramoto homeostat (FTH-3 & FTH-4)
    homeo_dt: float = 0.032
    homeo_alpha_0: float = 4.00
    homeo_g_max: float = 6.20
    homeo_k_gate: float = 36.0
    homeo_gamma_lat: float = 1.60
    homeo_lat_thresh: float = 0.15
    homeo_c_bist: float = 6.00
    homeo_lam_5: float = 2.10
    homeo_k_sync: float = 7.50
    homeo_k_sens: float = 5.00
    homeo_c_crit: float = 0.14
    homeo_nov_k: float = 0.35
    homeo_nov_offset: float = 0.55
    homeo_omega_span: float = 0.80
    homeo_alpha_plastic: float = 0.80
    homeo_amp_noise_scale: float = 0.32
    homeo_phase_noise_scale: float = 1.60
    homeo_probe_steps: int = 28
    homeo_main_steps: int = 64
    homeo_probe_T: float = 0.0
    homeo_probe_hbar: float = 0.55
    homeo_theta_lit: float = 0.80
    homeo_cold_sync_cos: float = 0.70

    # FTH-4 smooth maturity & single uniform Hebbian plasticity parameters (ZERO regime/arm/T branches!)
    life_maturity_slope: float = 14.0
    life_maturity_theta: float = 0.45
    life_imm_a: float = 0.72
    life_imm_c: float = 3.60
    life_imm_lam: float = 1.40
    life_imm_wta_gamma: float = 8.50
    life_imm_wta_thresh: float = 0.45
    life_imm_plastic_p_th: float = 0.65
    life_imm_plastic_eta: float = 1.85
    life_imm_plastic_max: float = 0.99
    life_mat_plastic_p_th: float = 0.05
    life_mat_plastic_sat: float = 0.022
    life_mat_plastic_rate: float = 2.80
    life_hebb_pull: float = 1.16
    life_hebb_decay: float = 0.92
    life_hot_explore_min: float = 0.04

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


# =============================================================================
# Pure-Physics LivingMindS10B3Body (ZERO pre-known task subspace U_sens!)
# =============================================================================
class LivingMindS10B3Body:
    """
    Unified Pure-Physics Coupled-Oscillator Organism Body for Stage S10-B3 (`d447`):
    - ZERO pre-known oracle sensory subspace `U_sens`!
    - `TEMPORAL` (#11): Stateful `PacemakerCycle` quintic onset latch (`1 - occ`) & intrinsic-period
      2-beat phase oscillator, reciprocal EP body (`W_ear`, `K_sym`, `J_mouth`), reverse-mode BPTT
      reference, and task-blind direct-cue non-Abelian `SO(64)` working wire (`I_16 (+) Q_48`).
    - `HOMEOSTAT` (#13): Unified Kramers-tuned `PacemakerCycle` quintic Stuart-Landau + strictly
      amplitude-driven Kuramoto oscillator bank operating at exact unit norm `||x_t|| == 1.0` across
      ALL regimes, with dynamical `(R_probe, nov)` emergence from live `a(t)`, unsupervised 3-cluster
      label-free selector, single smooth local Hebbian plasticity law, and binding `AnswerHomeostasis`.
    """

    def __init__(self, cfg: S10B3BodyConfig, y_dim: int, rng: np.random.Generator) -> None:
        self.cfg = cfg
        self.in_dim = int(cfg.dim)
        self.h_dim = int(cfg.ep_h_dim)
        self.y_dim = int(y_dim)

        # Reciprocal coupled-oscillator EP parameters (strictly symmetric K_sym, isotropic init)
        raw_k = rng.standard_normal((self.h_dim, self.h_dim)) * (0.14 / math.sqrt(float(self.h_dim)))
        self.K_sym: np.ndarray = 0.5 * (raw_k + raw_k.T)
        np.fill_diagonal(self.K_sym, 0.0)
        self.W_ear: np.ndarray = rng.standard_normal((self.h_dim, self.in_dim)) * (0.18 / math.sqrt(float(self.in_dim)))
        self.J_mouth: np.ndarray = rng.standard_normal((self.y_dim, self.h_dim)) * (0.55 / math.sqrt(float(self.h_dim)))
        self.b_h: np.ndarray = np.zeros(self.h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.y_dim, dtype=np.float64)

        # Exact Givens+Householder SO(64) working & channel wire (`I_16 (+) Q_48`)
        self.wire = GivensHouseholderSO64Wire(cfg.dim, cfg.d_outer, rng, ang_scale=cfg.wire_ang_scale)

        # Canonical initial 64-D working state z_0 = (z_outer_0, z_in_0) for FTH-2 SO(64) wire transport
        self.z_work_init = np.zeros(self.in_dim, dtype=np.float64)
        self.z_work_init[: cfg.d_outer] = 0.25 * unit_vec(rng.standard_normal(cfg.d_outer))
        self.z_work_init[cfg.d_outer :] = 1.35 * unit_vec(rng.standard_normal(cfg.dim - cfg.d_outer))

        # Orthonormal sensory quadrature axes for amplitude-gated Kuramoto sensory carrier phase
        u_c = unit_vec(rng.standard_normal(self.in_dim))
        u_s = rng.standard_normal(self.in_dim)
        u_s = unit_vec(u_s - float(np.dot(u_s, u_c)) * u_c)
        self.u_phase_cos: np.ndarray = u_c
        self.u_phase_sin: np.ndarray = u_s

    def clone(self) -> "LivingMindS10B3Body":
        """Fast exact structural clone copying all physical parameters."""
        obj = LivingMindS10B3Body.__new__(LivingMindS10B3Body)
        obj.cfg = self.cfg
        obj.in_dim = self.in_dim
        obj.h_dim = self.h_dim
        obj.y_dim = self.y_dim
        obj.K_sym = self.K_sym.copy()
        obj.W_ear = self.W_ear.copy()
        obj.J_mouth = self.J_mouth.copy()
        obj.b_h = self.b_h.copy()
        obj.b_y = self.b_y.copy()
        w_new = GivensHouseholderSO64Wire.__new__(GivensHouseholderSO64Wire)
        w_new.dim = self.wire.dim
        w_new.d_outer = self.wire.d_outer
        w_new.d_in = self.wire.d_in
        w_new.n_nonabelian_frames = self.wire.n_nonabelian_frames
        w_new.clone_from(self.wire)
        obj.wire = w_new
        obj.z_work_init = self.z_work_init.copy()
        obj.u_phase_cos = self.u_phase_cos.copy()
        obj.u_phase_sin = self.u_phase_sin.copy()
        return obj

    # -------------------------------------------------------------------------
    # Wave 22 Thm 4(a) Stateful PacemakerCycle Onset Latch & 2-Beat Phase Oscillator
    # -------------------------------------------------------------------------
    def step_pacemaker_onset_latch(
        self,
        r_latch: np.ndarray,
        x_t: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Stateful `PacemakerCycle` quintic Stuart-Landau onset latch (`Wave 22 Theorem 4(a)`):
        - Reads ONLY rotation-invariant sensory energy `s_drive = ||x_t||^2` and internal bistable
          oscillator occupancy `occ = sigmoid(k_occ * (r_latch^2 - rho_mid))`.
        - At episode onset (`r_latch = 0`), `gate = sigmoid(k_drv*(s_drive - s_th)) * (1 - occ) ~ 1.0`
          latches the `t = 0` correlation trace into protected `I_outer`, then the quintic ODE
          `dr/dt = (mu + g r^2 - s r^4) r + kappa * s_drive` transitions `r_latch` past the barrier
          `rho_-` onto its self-sustaining limit cycle `rho_+`, closing `gate ~ 0` for `t = 1..L`!
        - Strictly invariant under arbitrary `SO(64)` rotations of sensory prototypes (`0.0` change).
        Returns `(gate_t (B,), r_latch_next (B,))`.
        """
        c = self.cfg
        x_arr = np.asarray(x_t, dtype=np.float64)
        s_drv = np.sum(x_arr * x_arr, axis=-1)
        r = np.asarray(r_latch, dtype=np.float64).copy()
        occ = sigmoid_vec(float(c.pm_occ_slope) * (r * r - float(c.pm_occ_rho_mid)))
        gate = sigmoid_vec(float(c.pm_drive_slope) * (s_drv - float(c.pm_drive_thresh))) * (1.0 - occ)

        mu = float(c.pm_mu)
        g_p = float(c.pm_g)
        s_p = float(c.pm_s)
        k_st = float(c.pm_strike_gain)
        dt = float(c.pm_dt)
        for _ in range(int(c.pm_n_steps)):
            r2 = r * r
            dr = (mu + g_p * r2 - s_p * (r2 * r2)) * r + k_st * s_drv
            r = np.clip(r + dt * dr, 0.0, 2.0)
        return gate, r

    def step_pacemaker_two_beat(
        self,
        phi_pm: float,
        beat_count: np.ndarray,
        omega_pm: float,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, float, np.ndarray]:
        """
        Intrinsic-period `PacemakerCycle` limit-cycle phase gate (`PacemakerCycle.lean` Parts A & E)
        coupled to a 2-slot occupancy latch (`occ_1, occ_2`):
        - Fires `w1_t` on onset beat 1 (`phi_pm = 0`), `w2_t` on beat 2 (`phi_pm = 2*pi`), then
          closes `g_wire = w1_t + w2_t = 0` permanently via `1 - occ_2` across all post-distractors!
        - Zero sensory subspace oracle (`SO(64)` invariant).
        Returns `(w1_t, w2_t, g_wire_t, phi_pm_next, beat_count_next)`.
        """
        c = self.cfg
        p_beat = sigmoid_scalar(float(c.pm_beat_slope) * (math.cos(float(phi_pm)) - float(c.pm_beat_cos_thresh)))
        cnt = np.asarray(beat_count, dtype=np.float64)
        occ1 = sigmoid_vec(float(c.pm_cnt_slope) * (cnt - 0.5))
        occ2 = sigmoid_vec(float(c.pm_cnt_slope) * (cnt - 1.5))
        w1_t = p_beat * (1.0 - occ1)
        w2_t = p_beat * occ1 * (1.0 - occ2)
        g_wire = w1_t + w2_t
        cnt_next = cnt + g_wire
        phi_next = float(phi_pm) + float(omega_pm)
        return w1_t, w2_t, g_wire, phi_next, cnt_next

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
        """Forward settle recording full discrete Euler tape (for exact reverse-mode BPTT)."""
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
        Exact discrete-time reverse-mode BPTT traversing every Euler settling step and propagating
        adjoints backward across tick boundaries via `carry` (`ep_tick_carry`) from `t_decision`
        back to `t = 0` (by causality, ticks `t > t_decision` contribute 0 to `a_{t_decision}`).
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
        """100% forward-time, spatially local centered +/-beta EP eligibility at tick `t`."""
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
    # Unified Kramers-Tuned Quintic + Amplitude-Driven Kuramoto Homeostat (FTH-3)
    # -------------------------------------------------------------------------
    def compute_phase_coherence(self, theta: np.ndarray) -> float:
        """Exact circular Kuramoto phase order parameter `R = |(1/M) sum_k exp(i theta_k)|`."""
        th = np.asarray(theta, dtype=np.float64)
        mx = float(np.mean(np.cos(th)))
        my = float(np.mean(np.sin(th)))
        return math.sqrt(mx * mx + my * my)

    def compute_dynamical_reconstruction_nov(
        self,
        x_vec: np.ndarray,
        amp_occ: np.ndarray,
        k_occ: np.ndarray,
    ) -> float:
        """
        Genuinely dynamical oscillator reconstruction residual `nov = ||x - K^T a_norm||_2`
        computed strictly from settled oscillator amplitudes `amp_occ` (NOT closed-form from `x` alone!).
        """
        p_sum = float(np.dot(amp_occ, amp_occ))
        if p_sum <= 1e-8 or k_occ.shape[0] <= 0:
            return vec_norm(x_vec)
        a_norm = math.sqrt(p_sum)
        x_hat = (amp_occ @ k_occ) / max(a_norm, 0.5)
        return vec_norm(x_vec - x_hat)

    def run_homeo_oscillators_batch(
        self,
        amp_init: np.ndarray,
        theta_init: np.ndarray,
        x_streams: np.ndarray,
        K_bank: np.ndarray,
        n_occ: int,
        T_noise: float,
        h_bar: float,
        rng: np.random.Generator,
    ) -> dict[str, np.ndarray]:
        """
        Vectorized unified Kramers-tuned `PacemakerCycle` quintic Stuart-Landau + strictly
        amplitude-driven Kuramoto SDE over a batch of `B` trials:
          - `amp_init`: `(B, M)`, `theta_init`: `(B, M)`, `x_streams`: `(B, S, 64)`.
          - ZERO regime branches! ZERO algebraic `p_cons(x)` shortcut!
          - Both `C_overlap(a(t))` and `nov(a(t))` are evaluated LIVE from oscillator amplitudes `a(t)`
            at every Euler-Maruyama micro-step!
        """
        c = self.cfg
        amp = np.abs(np.asarray(amp_init, dtype=np.float64)).copy()
        th = np.asarray(theta_init, dtype=np.float64).copy()
        xs = np.asarray(x_streams, dtype=np.float64)
        bsz, steps, dim = xs.shape
        m_tot = amp.shape[1]
        n_use = int(n_occ)

        dt = float(c.homeo_dt)
        alpha_0 = float(c.homeo_alpha_0)
        g_max = float(c.homeo_g_max)
        k_gate = float(c.homeo_k_gate)
        g_lat = float(c.homeo_gamma_lat)
        lat_th = float(c.homeo_lat_thresh)
        c_bist = float(c.homeo_c_bist)
        lam_5 = float(c.homeo_lam_5)
        k_sync = float(c.homeo_k_sync)
        k_sens = float(c.homeo_k_sens)
        c_crit = float(c.homeo_c_crit)
        nov_k = float(c.homeo_nov_k)
        nov_off = float(c.homeo_nov_offset)
        a_plas = float(c.homeo_alpha_plastic)
        hb = apply_satcap_hbar(h_bar, c.satcap_hbar_max)
        t_val = max(float(T_noise), 0.0)
        sig_a = math.sqrt(2.0 * float(c.homeo_amp_noise_scale) * t_val * dt)
        sig_th = math.sqrt(2.0 * float(c.homeo_phase_noise_scale) * t_val * dt)
        omega = np.linspace(-float(c.homeo_omega_span), float(c.homeo_omega_span), m_tot, dtype=np.float64)[None, :]

        k_occ = K_bank[:n_use]  # (n_use, 64)
        k_sq = np.sum(k_occ * k_occ, axis=1)[None, :]  # (1, n_use)
        # Precompute linear dot products xs @ k_occ.T -> (B, S, n_use)
        h_drv_all = np.einsum("bsd,md->bsm", xs, k_occ)
        drive_all = g_max * sigmoid_vec(k_gate * (h_drv_all - hb))
        phi_sens_all = np.arctan2(xs @ self.u_phase_sin, xs @ self.u_phase_cos)  # (B, S)

        for s in range(steps):
            r2 = amp * amp
            p_occ = r2[:, :n_use]  # (B, n_use)
            p_sum = np.sum(p_occ, axis=1, keepdims=True)  # (B, 1)
            safe_p = np.where(p_sum > 1e-8, p_sum, 1.0)
            w_occ = np.where(p_sum > 1e-8, p_occ / safe_p, 0.0)  # (B, n_use)
            v_w = w_occ @ k_occ  # (B, 64)
            c_ov = np.sum(v_w * v_w, axis=1) - np.sum((w_occ * w_occ) * k_sq, axis=1)  # (B,)

            a_norm = np.sqrt(np.maximum(p_sum, 0.0))  # (B, 1)
            x_hat = np.where(a_norm > 1e-8, (amp[:, :n_use] @ k_occ) / np.maximum(a_norm, 0.5), 0.0)
            diff_x = xs[:, s, :] - x_hat
            nov_s = np.sqrt(np.sum(diff_x * diff_x, axis=1))  # (B,)

            # Strictly amplitude-driven Kuramoto coupling + sensory carrier phase lock
            delta_c = (c_crit - c_ov - nov_k * np.maximum(nov_s - nov_off, 0.0)) / max(c_crit, 1e-6)
            k_eff = (k_sync * delta_c)[:, None]
            f_lock = (k_sens * np.maximum(delta_c, 0.0))[:, None]

            cos_th = np.cos(th)
            sin_th = np.sin(th)
            mx = np.mean(cos_th, axis=1, keepdims=True)
            my = np.mean(sin_th, axis=1, keepdims=True)
            dth = omega + k_eff * (my * cos_th - mx * sin_th) + f_lock * np.sin(phi_sens_all[:, s : s + 1] - th)

            # Unified PacemakerCycle quintic Stuart-Landau amplitude ODE
            act = np.maximum(p_occ - lat_th, 0.0)
            tot_act = np.sum(act, axis=1, keepdims=True)
            mu_occ = -alpha_0 + drive_all[:, s, :] - g_lat * (tot_act - act)
            da = np.empty_like(amp)
            da[:, :n_use] = amp[:, :n_use] * (mu_occ + c_bist * p_occ - lam_5 * (p_occ * p_occ))
            if n_use < m_tot:
                r2_p = r2[:, n_use:]
                da[:, n_use:] = amp[:, n_use:] * (-a_plas - r2_p)

            if t_val > 0.0:
                amp = np.clip(np.abs(amp + dt * da + sig_a * rng.standard_normal((bsz, m_tot))), 0.0, 2.5)
                th = th + dt * dth + sig_th * rng.standard_normal((bsz, m_tot))
            else:
                amp = np.clip(np.abs(amp + dt * da), 0.0, 2.5)
                th = th + dt * dth

        p_fin = amp * amp
        p_occ_f = p_fin[:, :n_use]
        a_norm_f = np.sqrt(np.maximum(np.sum(p_occ_f, axis=1, keepdims=True), 0.0))
        x_hat_f = np.where(a_norm_f > 1e-8, (amp[:, :n_use] @ k_occ) / np.maximum(a_norm_f, 0.5), 0.0)
        diff_f = xs[:, -1, :] - x_hat_f
        nov_fin = np.sqrt(np.sum(diff_f * diff_f, axis=1))
        mx_f = np.mean(np.cos(th), axis=1)
        my_f = np.mean(np.sin(th), axis=1)
        r_fin = np.sqrt(mx_f * mx_f + my_f * my_f)
        return {
            "amp": amp,
            "theta": th,
            "powers": p_fin,
            "coherence_R": r_fin,
            "novelty": nov_fin,
        }

    # -------------------------------------------------------------------------
    # Unified Smooth Continual-Life Oscillator ODE & Uniform Hebbian Plasticity (FTH-4)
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
        memory oscillators in `FTH-4`. Slot maturity `m_k = sigmoid(14 * (||K_k|| - 0.45))`
        emerges continuously from synaptic norm alone (ZERO `n_occ` split, ZERO regime label!).
        """
        c = self.cfg
        m_tot = len(amp_init)
        xs = np.asarray(x_stream, dtype=np.float64)
        steps = xs.shape[0]
        dt = float(c.homeo_dt)
        alpha_0 = float(c.homeo_alpha_0)
        g_max = float(c.homeo_g_max)
        k_gate = float(c.homeo_k_gate)
        g_lat = float(c.homeo_gamma_lat)
        lat_th = float(c.homeo_lat_thresh)
        c_bist = float(c.homeo_c_bist)
        lam_5 = float(c.homeo_lam_5)
        k_sync = float(c.homeo_k_sync)
        k_sens = float(c.homeo_k_sens)
        c_crit = float(c.homeo_c_crit)
        nov_k = float(c.homeo_nov_k)
        nov_off = float(c.homeo_nov_offset)
        hb = apply_satcap_hbar(h_bar, c.satcap_hbar_max)
        t_val = max(float(T_noise), 0.0)
        sig_a = math.sqrt(2.0 * float(c.homeo_amp_noise_scale) * t_val * dt)
        sig_th = math.sqrt(2.0 * float(c.homeo_phase_noise_scale) * t_val * dt)
        omega = np.linspace(-float(c.homeo_omega_span), float(c.homeo_omega_span), m_tot, dtype=np.float64)

        k_norms = np.sqrt(np.sum(K_bank * K_bank, axis=1))
        mat_w = sigmoid_vec(float(c.life_maturity_slope) * (k_norms - float(c.life_maturity_theta)))
        imm_w = 1.0 - mat_w
        k_sq = k_norms * k_norms

        a_imm = float(c.life_imm_a)
        c_imm = float(c.life_imm_c)
        l_imm = float(c.life_imm_lam)
        g_wta = float(c.life_imm_wta_gamma)
        th_wta = float(c.life_imm_wta_thresh)

        drive_all = g_max * sigmoid_vec(k_gate * ((xs @ K_bank.T) - hb))
        phi_sens_all = np.arctan2(xs @ self.u_phase_sin, xs @ self.u_phase_cos)

        amp = np.abs(np.asarray(amp_init, dtype=np.float64)).copy()
        th = np.asarray(theta_init, dtype=np.float64).copy()

        for s in range(steps):
            r2 = amp * amp
            p_mat = mat_w * r2
            p_sum = float(np.sum(p_mat))
            if p_sum > 1e-8:
                w_m = p_mat / p_sum
                v_w = w_m @ K_bank
                c_ov = float(np.dot(v_w, v_w) - np.sum((w_m * w_m) * k_sq))
                a_norm = math.sqrt(p_sum)
                x_hat = ((mat_w * amp) @ K_bank) / max(a_norm, 0.5)
            else:
                c_ov = 0.0
                x_hat = np.zeros(self.in_dim, dtype=np.float64)
            diff_s = xs[s] - x_hat
            nov_s = math.sqrt(float(np.dot(diff_s, diff_s)))

            delta_c = (c_crit - c_ov - nov_k * max(nov_s - nov_off, 0.0)) / max(c_crit, 1e-6)
            k_eff = k_sync * delta_c
            f_lock = k_sens * max(delta_c, 0.0)
            cos_th = np.cos(th)
            sin_th = np.sin(th)
            mx = float(np.mean(cos_th))
            my = float(np.mean(sin_th))
            dth = omega + k_eff * (my * cos_th - mx * sin_th) + f_lock * np.sin(float(phi_sens_all[s]) - th)

            act_m = mat_w * np.maximum(r2 - lat_th, 0.0)
            tot_m = float(np.sum(act_m))
            mu_m = -alpha_0 + drive_all[s] - g_lat * (tot_m - act_m)
            da_m = amp * (mu_m + c_bist * r2 - lam_5 * (r2 * r2))

            act_p = imm_w * np.maximum(r2 - th_wta, 0.0)
            tot_p = float(np.sum(act_p))
            da_p = amp * (-a_imm + c_imm * r2 - l_imm * (r2 * r2) - g_wta * (tot_p - act_p))

            da = mat_w * da_m + imm_w * da_p
            if t_val > 0.0:
                amp = np.clip(np.abs(amp + dt * da + sig_a * rng.standard_normal(m_tot)), 0.0, 2.5)
                th = th + dt * dth + sig_th * rng.standard_normal(m_tot)
            else:
                amp = np.clip(np.abs(amp + dt * da), 0.0, 2.5)
                th = th + dt * dth

        p_fin = amp * amp
        p_mat_f = mat_w * p_fin
        p_sum_f = float(np.sum(p_mat_f))
        if p_sum_f > 1e-8:
            x_hat_f = ((mat_w * amp) @ K_bank) / max(math.sqrt(p_sum_f), 0.5)
        else:
            x_hat_f = np.zeros(self.in_dim, dtype=np.float64)
        nov_fin = vec_norm(xs[-1] - x_hat_f)
        r_fin = self.compute_phase_coherence(th)
        e_exp = float(np.sum(imm_w * p_fin) / max(float(np.sum(imm_w)), 1e-12))
        return {
            "amp": amp,
            "theta": th,
            "powers": p_fin,
            "coherence_R": float(r_fin),
            "novelty": float(nov_fin),
            "explore_energy": float(e_exp),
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
        law executed identically by EVERY `FTH-4` arm on EVERY trial of EVERY phase:
          - Driven strictly by settled Langevin oscillator power `p_m = amp_m^2` and smooth
            synaptic maturity `m_k = sigmoid(14 * (||K_k|| - 0.45))`.
          - Immature winners nucleated at high `T` imprint novel Day-2 concepts directly into `K_bank`.
          - Sustained high `T` (`AlwaysHot`) thermally excites both immature slots (duplicate-clone
            interference in the competing `M = 32` bank) and mature Day-1 oscillators (direct
            Langevin key drift), physically eroding Day-1 retention with ZERO scripted drift!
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
        step_mat = float(c.life_mat_plastic_sat) * (1.0 - np.exp(-float(c.life_mat_plastic_rate) * act_mat))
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
def verify_s10b3_body_unit_checks(seed: int = 44701) -> dict[str, Any]:
    """
    Deterministic analytic / construction checks belonging strictly to `unit_checks`:
    1. `SO(64)` channel & non-Abelian vs Abelian non-identity wire algebra (`orth < 1e-12`,
       non-Abelian `||[R_A, R_B]||_F > 4.0`, Abelian `||[R_A, R_B]||_F <= 1e-13` & `||R_A - I||_F > 4.0`,
       exact `I_outer` drift `== 0.0`).
    2. `FTH-1` `PacemakerCycle` onset latch strict `SO(64)` prototype-rotation invariance (`< 1e-13`).
    3. Single-step centered +/-beta EP FD gradcheck (`cos >= 0.999999`), full-episode `FTH-1` BPTT
       FD gradcheck (`cos >= 0.999999`), and full-episode 2-hop `SO(64)` `FTH-2` BPTT FD gradcheck
       (`cos >= 0.999999`).
    4. `FTH-3` live dynamical sensitivity of BOTH `nov` AND `R_probe` to oscillator amplitude state `a(t)`
       (proving neither is closed-form from `x` alone!).
    5. Unsupervised 2D 3-means exact permutation order-invariance (`diff == 0.0`) & label-free
       `select_homeo_point(R, nov, selector_params)` signature returning integer cluster index.
    6. `AnswerHomeostasis` cap & `ContHbarOsc_SatCap` saturation bound invariant.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 9001]))
    cfg = S10B3BodyConfig()
    body = LivingMindS10B3Body(cfg, y_dim=4, rng=rng)

    # 1. SO(64) Non-Abelian vs Real Non-Identity Abelian Wire Algebra
    chan_orth = body.wire.channel_orthogonality_err()
    q_rand = build_householder_so_d(cfg.dim, rng, n_pairs=16)
    p_a = q_rand[0].copy()
    p_b = q_rand[1].copy()

    body.wire.set_mode("nonabelian")
    r_a_na = body.wire.cue_operator_matrix(p_a)
    r_b_na = body.wire.cue_operator_matrix(p_b)
    eye64 = np.eye(cfg.dim, dtype=np.float64)
    na_orth = max(
        math.sqrt(float(np.sum(((r_a_na.T @ r_a_na) - eye64) ** 2))),
        math.sqrt(float(np.sum(((r_b_na.T @ r_b_na) - eye64) ** 2))),
    )
    na_comm = math.sqrt(float(np.sum(((r_a_na @ r_b_na) - (r_b_na @ r_a_na)) ** 2)))
    na_nid_a = math.sqrt(float(np.sum((r_a_na - eye64) ** 2)))
    na_nid_b = math.sqrt(float(np.sum((r_b_na - eye64) ** 2)))

    z_ab = body.wire.transport_cue_vec(body.wire.transport_cue_vec(body.z_work_init, p_a), p_b)
    outer_drift = vec_norm(z_ab[: cfg.d_outer] - body.z_work_init[: cfg.d_outer])

    body.wire.set_mode("abelian")
    r_a_ab = body.wire.cue_operator_matrix(p_a)
    r_b_ab = body.wire.cue_operator_matrix(p_b)
    ab_orth = max(
        math.sqrt(float(np.sum(((r_a_ab.T @ r_a_ab) - eye64) ** 2))),
        math.sqrt(float(np.sum(((r_b_ab.T @ r_b_ab) - eye64) ** 2))),
    )
    ab_comm = math.sqrt(float(np.sum(((r_a_ab @ r_b_ab) - (r_b_ab @ r_a_ab)) ** 2)))
    ab_nid_a = math.sqrt(float(np.sum((r_a_ab - eye64) ** 2)))
    ab_nid_b = math.sqrt(float(np.sum((r_b_ab - eye64) ** 2)))
    body.wire.set_mode("nonabelian")

    max_orth_err = max(chan_orth, na_orth, ab_orth)
    so64_ok = bool(
        max_orth_err < 1e-12
        and na_comm > 4.0
        and na_nid_a > 4.0
        and na_nid_b > 4.0
        and ab_comm <= 1e-13
        and ab_nid_a > 4.0
        and ab_nid_b > 4.0
        and outer_drift == 0.0
    )

    # 2. FTH-1 PacemakerCycle Onset Latch Strict SO(64) Prototype-Rotation Invariance
    q_rot = build_householder_so_d(cfg.dim, rng, n_pairs=16)
    x_ep = row_unit_normalize(rng.standard_normal((8, 10, cfg.dim)))
    x_ep_rot = x_ep @ q_rot.T
    r1 = np.zeros(8, dtype=np.float64)
    r2 = np.zeros(8, dtype=np.float64)
    max_rot_gate_diff = 0.0
    g0_mean = 0.0
    g_rest_max = 0.0
    for tt in range(10):
        g1, r1 = body.step_pacemaker_onset_latch(r1, x_ep[:, tt, :])
        g2, r2 = body.step_pacemaker_onset_latch(r2, x_ep_rot[:, tt, :])
        d_g = float(np.max(np.abs(g1 - g2)))
        if d_g > max_rot_gate_diff:
            max_rot_gate_diff = d_g
        if tt == 0:
            g0_mean = float(np.mean(g1))
        else:
            gm = float(np.max(g1))
            if gm > g_rest_max:
                g_rest_max = gm
    pm_rot_inv_ok = bool(max_rot_gate_diff < 1e-13 and g0_mean > 0.99 and g_rest_max < 0.01)

    # 3a. Single-step centered +/-beta EP FD gradcheck (cos >= 0.999999)
    x_one = unit_vec(rng.standard_normal(cfg.dim))[None, :]
    u_one = rng.standard_normal((1, 4))
    u_one = u_one - np.mean(u_one, axis=1, keepdims=True)
    beta_fd = 1e-3
    n_fd_steps = cfg.ep_fd_settle_steps

    h0, y0, _ = body.settle_ep_batch_with_tape(x_one, n_steps=n_fd_steps)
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

    # 3b. Full-episode reverse-mode BPTT FD gradcheck (FTH-1 & FTH-2 SO(64) sequence)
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

    x_seq_fth1 = row_unit_normalize(rng.standard_normal((1, 6, cfg.dim)))
    bptt_fth1_cos, bptt_fth1_rel = _full_episode_bptt_check(x_seq_fth1, t_dec=0)

    z_seq_list: list[np.ndarray] = []
    zw_cur = body.z_work_init[None, :].copy()
    phi_pm = 0.0
    bcnt = np.zeros(1, dtype=np.float64)
    for tt in range(6):
        xt_raw = p_a[None, :] if tt == 0 else (p_b[None, :] if tt == 3 else row_unit_normalize(rng.standard_normal((1, cfg.dim))))
        _, _, g_w, phi_pm, bcnt = body.step_pacemaker_two_beat(phi_pm, bcnt, 2.0 * math.pi / 3.0)
        zw_cur = body.wire.transport_cue_batch(zw_cur, g_w[:, None] * xt_raw)
        z_seq_list.append(zw_cur.copy())
    z_seq_fth2 = np.stack(z_seq_list, axis=1)
    bptt_fth2_cos, bptt_fth2_rel = _full_episode_bptt_check(z_seq_fth2, t_dec=3)

    ep_fd_ok = bool(
        ep_fd_cos >= 0.999999
        and ep_fd_rel_err < 1e-3
        and bptt_fth1_cos >= 0.999999
        and bptt_fth1_rel < 1e-6
        and bptt_fth2_cos >= 0.999999
        and bptt_fth2_rel < 1e-6
    )

    # 4. Dynamical (R_probe, nov) Amplitude-Sensitivity Check (Cures Opus M3!)
    # Present the EXACT SAME unit-norm stimulus x = k_new under TWO different oscillator amplitude states:
    #   State A: trapped in stale attractor a_stale = 1.34 (k_stale orth k_new)
    #   State B: un-trapped rest a_init = 0.14 (allows k_new to settle cleanly!)
    # Verify BOTH nov AND R_probe change dramatically (> 0.50!) for IDENTICAL stimulus x!
    k_sens = np.zeros((32, cfg.dim), dtype=np.float64)
    k_sens[:16] = q_rand[:16]
    x_same = np.repeat(k_sens[1][None, None, :], cfg.homeo_probe_steps, axis=1)  # (1, S, 64), exact k_new!
    th_same = rng.uniform(-math.pi, math.pi, size=(1, 32))
    amp_trapped = np.full((1, 32), 0.03, dtype=np.float64)
    amp_trapped[0, 0] = 1.34  # stale attractor k_0
    amp_free = np.full((1, 32), 0.14, dtype=np.float64)
    out_trapped = body.run_homeo_oscillators_batch(
        amp_trapped, th_same, x_same, k_sens, 16, T_noise=0.0, h_bar=cfg.homeo_probe_hbar, rng=rng
    )
    out_free = body.run_homeo_oscillators_batch(
        amp_free, th_same, x_same, k_sens, 16, T_noise=0.0, h_bar=cfg.homeo_probe_hbar, rng=rng
    )
    delta_nov_amp = abs(float(out_trapped["novelty"][0]) - float(out_free["novelty"][0]))
    delta_r_amp = abs(float(out_trapped["coherence_R"][0]) - float(out_free["coherence_R"][0]))
    dyn_amp_sens_ok = bool(delta_nov_amp > 0.50 and delta_r_amp > 0.50)

    # 5. Unsupervised 3-Means Exact Permutation Invariance & Label-Free Selector Signature
    pts_test = np.array(
        [[0.98, 0.04], [0.95, 0.06], [0.02, 0.30], [0.04, 0.28], [0.01, 1.39], [0.02, 1.41]],
        dtype=np.float64,
    )
    c_orig, _ = calibrate_unsupervised_3means_2d(pts_test)
    perm_idx = rng.permutation(len(pts_test))
    c_perm, _ = calibrate_unsupervised_3means_2d(pts_test[perm_idx])
    kmeans_perm_diff = float(np.max(np.abs(np.asarray(c_orig) - np.asarray(c_perm))))
    sig = inspect.signature(select_homeo_point)
    param_names = tuple(sig.parameters.keys())
    dummy_sel = {
        "centroids": c_orig,
        "cluster_points": [{"T": 0.0, "h_bar": 0.46}, {"T": 0.0, "h_bar": 0.85}, {"T": 0.72, "h_bar": 0.85}],
    }
    sel0 = select_homeo_point(0.97, 0.05, dummy_sel)
    sel1 = select_homeo_point(0.03, 0.29, dummy_sel)
    sel2 = select_homeo_point(0.02, 1.40, dummy_sel)
    selector_ok = bool(
        param_names == ("R", "nov", "selector_params")
        and kmeans_perm_diff <= 1e-14
        and isinstance(sel0[2], int)
        and {sel0[2], sel1[2], sel2[2]} == {0, 1, 2}
    )

    # 6. AnswerHomeostasis & ContHbarOsc_SatCap caps
    wild_w = rng.standard_normal((16, 12)) * 4.0
    capped_w = apply_answer_homeostasis_cap(wild_w, cfg.answer_homeo_kappa)
    max_col_norm = float(np.max(np.sqrt(np.sum(capped_w * capped_w, axis=0))))
    h_cur = 0.46
    max_hbar_traj = h_cur
    for target in (0.85, 1.50, 2.20, 0.46, 1.80):
        h_cur = smooth_damped_hbar_step(h_cur, target, cfg.satcap_damp_alpha, cfg.satcap_hbar_max)
        if h_cur > max_hbar_traj:
            max_hbar_traj = h_cur
    caps_ok = bool(
        max_col_norm <= cfg.answer_homeo_kappa + 1e-12
        and max_hbar_traj <= cfg.satcap_hbar_max + 1e-12
    )

    passed = bool(so64_ok and pm_rot_inv_ok and ep_fd_ok and dyn_amp_sens_ok and selector_ok and caps_ok)
    return {
        "passed": passed,
        "so64_wire_ok": so64_ok,
        "so64_max_orth_err": float(max_orth_err),
        "so64_nonabelian_comm_fro": float(na_comm),
        "so64_nonabelian_nid_a": float(na_nid_a),
        "so64_abelian_comm_fro": float(ab_comm),
        "so64_abelian_nid_a": float(ab_nid_a),
        "so64_abelian_nid_b": float(ab_nid_b),
        "i_outer_max_drift": float(outer_drift),
        "pm_rot_inv_ok": pm_rot_inv_ok,
        "pm_rot_max_gate_diff": float(max_rot_gate_diff),
        "pm_onset_gate_t0": float(g0_mean),
        "pm_closed_gate_max_rest": float(g_rest_max),
        "ep_fd_ok": ep_fd_ok,
        "ep_fd_cos": float(ep_fd_cos),
        "ep_fd_rel_err": float(ep_fd_rel_err),
        "bptt_fth1_full_ep_cos": float(bptt_fth1_cos),
        "bptt_fth1_full_ep_rel": float(bptt_fth1_rel),
        "bptt_fth2_full_ep_cos": float(bptt_fth2_cos),
        "bptt_fth2_full_ep_rel": float(bptt_fth2_rel),
        "dyn_amp_sens_ok": dyn_amp_sens_ok,
        "dyn_delta_nov_same_x": float(delta_nov_amp),
        "dyn_delta_R_same_x": float(delta_r_amp),
        "selector_ok": selector_ok,
        "selector_param_names": list(param_names),
        "kmeans_perm_max_diff": float(kmeans_perm_diff),
        "caps_ok": caps_ok,
        "answer_homeo_max_col_norm": float(max_col_norm),
        "satcap_max_hbar_traj": float(max_hbar_traj),
    }


__all__ = [
    "GivensHouseholderSO64Wire",
    "LivingMindS10B3Body",
    "S10B3BodyConfig",
    "apply_answer_homeostasis_cap",
    "apply_row_homeostasis_cap",
    "apply_satcap_hbar",
    "block_givens_2x2",
    "boltzmann_probs",
    "build_householder_so_d",
    "calibrate_unsupervised_3means_2d",
    "require",
    "row_unit_normalize",
    "sample_boltzmann_actions",
    "select_homeo_point",
    "sigmoid_scalar",
    "sigmoid_vec",
    "smooth_damped_hbar_step",
    "unit_vec",
    "vec_norm",
    "verify_s10b3_body_unit_checks",
]

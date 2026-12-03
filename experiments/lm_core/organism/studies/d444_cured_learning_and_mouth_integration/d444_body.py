"""
Stage S10-A2 Cured Single-Spine Living Mind Organism (`d444_body.py`):
`LivingMindS10A2Body`, `MetriplecticGaugeWireS10A2`, `S10A2BodyConfig`.

Directly realizes Wave 23 Lean 4 Theorems 1, 2, & 3 (`LearningMouthAndAdaptiveHaltingLaws.lean`)
onto one unified coupled-oscillator spine integrating `LEARNING` (#3) and `MOUTH` (#8):
  1. `LEARNING` (#3 — Wave 22 & Wave 23 Thm 2):
     - Reciprocal `C0` Stuart-Landau/Lohe energy network (`K_fast = K_fast^T`, hollow `diag = 0`),
       exact Centered `+/-beta` Equilibrium Propagation with Hard-Off Global Invariant #2 Scheduler
       and stationary skew overlay testing (`phase_advance = 0`).
     - Pure continuous-time **Oja / Stiefel manifold flow** (`dU/dt = C U - U sym(U^T C U)`) with
       pure matrix-multiply Newton-Schulz Stiefel retraction for unlabeled structure-agnostic rank-`r`
       subspace discovery (`P_perp = I - U U^T`), applying **identical uniform isotropic weight decay**
       to the ENTIRE `W_ear` matrix across all arms (Wave 23 Thm 2`(a)`).
  2. `MOUTH` (#8 — Wave 23 Thm 1 & Thm 3):
     - Two-block recurrent reverberation mouth (`J_fill`, `J_rare` symmetric hollow `16 x 16`) with
       exact local Centered `+/-beta` EP learning under global-clock isotropic weight decay and
       pure-physics **local per-row L1 Gershgorin spectral saturation** (`min(s_i, s_j) J_ij`,
       guaranteeing `rho(J_b) <= g_max = 0.82 < 1.0` without any matrix eigendecomposition!).
     - Feedforward EP-legal physical mouth (`J_mouth` inside reciprocal energy with back-action
       `+g_mouth J_mouth^T y`, supporting MSE and `FiniteNudge` alignment nudges).
     - Exact continuous-time hollow-inhibited (`j != i`) `loheRHS` sphere competition ODE
       (`da_i/dt = (h_i - sum_j h_j a_j^2) a_i`) with blind zero-oracle `leaderContrast` halting
       (Wave 23 Thm 3) and subcritical (`mu_recall = -0.25 < 0`) hollow associative recall.

Strict Purity Guarantees of `d444_body.py` (Python stdlib + NumPy ONLY):
  - ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert`s.
  - ZERO matrix factorizations (`svd`, `eigh`, `eig`, `qr`, `cholesky`, `pinv`, `lstsq`, `solve`, `det`)
    defined OR imported in this module; ZERO sorting or discrete index selection operators.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
import struct
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_S10A2_MAGIC: bytes = b"LMS10A2B"
_S10A2_VERSION: int = 1


def _require(cond: bool, msg: str) -> None:
    """Assertion-free invariant check identical under `python3` and `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return arr / n


def _row_l2_normalize(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(X, dtype=np.float64)
    if arr.ndim == 1:
        return _unit_vec(arr, eps=eps)
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    safe = np.where(norms > eps, norms, 1.0)
    out = np.where(norms > eps, arr / safe, 0.0)
    return np.ascontiguousarray(out, dtype=np.float64)


# ---------------------------------------------------------------------------
# Pure-Physics Lie Group, Givens SO(D), Oja/Stiefel Flow, & Scalar Contrast
# (ZERO svd/eigh/eig/qr/cholesky/pinv/lstsq/solve/det, ZERO sorting!)
# ---------------------------------------------------------------------------
def su2_left_basis_so4() -> np.ndarray:
    """Exact self-dual chiral `su(2)_L` Lie-algebra basis in `so(4)` (`[E_a, E_b] = eps_{abc} E_c`)."""
    E1 = np.array(
        [[0.0, -1.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, -1.0], [0.0, 0.0, 1.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    E2 = np.array(
        [[0.0, 0.0, -1.0, 0.0], [0.0, 0.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0], [0.0, -1.0, 0.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    E3 = np.array(
        [[0.0, 0.0, 0.0, -1.0], [0.0, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    return np.ascontiguousarray(np.stack([E1, E2, E3], axis=0), dtype=np.float64)


def expm_su2_left_rodrigues(angles: np.ndarray) -> np.ndarray:
    """
    Exact closed-form `SO(4)` exponential `exp(a_1 E_1 + a_2 E_2 + a_3 E_3)` on `su(2)_L`:
    since `X^2 = -(||a||^2 / 4) I_4`, `exp(X) = cos(||a||/2) I_4 + (sin(||a||/2)/(||a||/2)) X`.
    Machine precision (~2e-16) with ZERO spectral decomposition!
    """
    a = np.asarray(angles, dtype=np.float64).ravel()
    _require(a.shape[0] == 3, f"Expected 3 su(2)_L angles, got {a.shape}")
    su2 = su2_left_basis_so4()
    X = a[0] * su2[0] + a[1] * su2[1] + a[2] * su2[2]
    r = math.sqrt(float(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]))
    half = 0.5 * r
    c = math.cos(half)
    s_over = (math.sin(half) / half) if half > 1e-12 else (1.0 - (half * half) / 6.0)
    R = c * np.eye(4, dtype=np.float64) + s_over * X
    return np.ascontiguousarray(R, dtype=np.float64)


def make_givens_so_d(dim: int, rng: np.random.Generator, n_sweeps: int = 4) -> np.ndarray:
    """Pure Givens 2x2 plane-rotation `Q in SO(dim)` (`Q^T Q = I`, proper rotation by construction)."""
    d = int(dim)
    _require(d >= 2, f"SO(dim) requires dim >= 2, got {d}")
    Q = np.eye(d, dtype=np.float64)
    for _ in range(int(n_sweeps)):
        for i in range(d - 1):
            j = int(rng.integers(i + 1, d))
            theta = float(rng.uniform(-math.pi, math.pi))
            c = math.cos(theta)
            s = math.sin(theta)
            qi = Q[:, i].copy()
            qj = Q[:, j].copy()
            Q[:, i] = c * qi - s * qj
            Q[:, j] = s * qi + c * qj
    return np.ascontiguousarray(Q, dtype=np.float64)


def learn_oja_stiefel_subspace(
    X: np.ndarray,
    rank: int,
    *,
    seed: int = 0,
    n_steps: int = 240,
    dt: float = 0.18,
) -> np.ndarray:
    """
    Pure continuous-time **Oja / Stiefel manifold flow** for unlabeled structure-agnostic rank-`r`
    subspace extraction from raw inputs `X in R^{N x D}` (`ZERO` labels, `ZERO` antipodal priors,
    `ZERO` matrix factorizations):
        dU/dt = C U - U sym(U^T C U),   C = (1/N) X^T X,   sym(M) = 0.5 (M + M^T)
    Integrated via RK2 midpoint with pure matrix-multiply Newton-Schulz Stiefel retraction
    `U <- 0.5 U (3 I_r - U^T U)` keeping `||U^T U - I_r||_F < 1e-14`.
    """
    Xm = np.asarray(X, dtype=np.float64)
    _require(Xm.ndim == 2 and Xm.shape[0] >= 1, f"Invalid X shape for Oja flow: {Xm.shape}")
    N, D = Xm.shape
    r = int(rank)
    _require(1 <= r <= D, f"Invalid rank {r} for dim {D}")

    C = (Xm.T @ Xm) / float(N)
    tr_scale = float(np.trace(C)) / float(r)
    if tr_scale <= 1e-12:
        tr_scale = 1.0
    Cn = C / tr_scale

    rng_u = np.random.default_rng(np.random.SeedSequence([int(seed), 444, 777]))
    U = make_givens_so_d(D, rng_u, n_sweeps=4)[:, :r].copy()
    I_r = np.eye(r, dtype=np.float64)
    step_dt = float(dt)

    for _ in range(int(n_steps)):
        CU1 = Cn @ U
        M1 = U.T @ CU1
        dU1 = CU1 - U @ (0.5 * (M1 + M1.T))
        U_mid = U + 0.5 * step_dt * dU1
        CU2 = Cn @ U_mid
        M2 = U_mid.T @ CU2
        dU2 = CU2 - U_mid @ (0.5 * (M2 + M2.T))
        U = U + step_dt * dU2
        U = 0.5 * (U @ (3.0 * I_r - (U.T @ U)))

    for _ in range(4):
        U = 0.5 * (U @ (3.0 * I_r - (U.T @ U)))
    return np.ascontiguousarray(U, dtype=np.float64)


def compute_leader_contrast(amps: np.ndarray) -> tuple[float, float, float]:
    """
    Pure-physics O(N) scalar leader-vs-runner-up amplitude contrast (`Wave 23 Thm 3`):
        leaderContrast = (a_lead - a_runner) / a_lead in [0, 1]
    Uses a direct O(N) scalar pass returning ONLY continuous amplitude magnitudes (zero indices).
    """
    arr = np.asarray(amps, dtype=np.float64).ravel()
    n = int(arr.size)
    if n == 0:
        return 0.0, 0.0, 0.0
    if n == 1:
        a0 = float(arr[0])
        return (a0, 0.0, 1.0) if a0 > 1e-12 else (0.0, 0.0, 0.0)
    if n == 2:
        x0 = float(arr[0])
        x1 = float(arr[1])
        a1 = x0 if x0 >= x1 else x1
        a2 = x1 if x0 >= x1 else x0
        if a1 <= 1e-12:
            return 0.0, 0.0, 0.0
        lc = (a1 - a2) / a1
        return a1, a2, (0.0 if lc < 0.0 else (1.0 if lc > 1.0 else lc))

    m1 = -1.0
    m2 = -1.0
    for val in arr.tolist():
        vf = float(val)
        if vf >= m1:
            m2 = m1
            m1 = vf
        elif vf > m2:
            m2 = vf
    if m1 <= 1e-12:
        return 0.0, 0.0, 0.0
    if m2 < 0.0:
        m2 = 0.0
    lc = (m1 - m2) / m1
    if lc < 0.0:
        lc = 0.0
    elif lc > 1.0:
        lc = 1.0
    return float(m1), float(m2), float(lc)


def spectral_norm_power_iter(M: np.ndarray, n_iters: int = 20) -> float:
    """Deterministic pure-NumPy spectral norm `||M||_2` via symmetric power iteration on `M^T M`."""
    A = np.asarray(M, dtype=np.float64)
    if A.size == 0:
        return 0.0
    frob = float(np.linalg.norm(A, ord="fro"))
    if frob <= 1e-15:
        return 0.0
    m, n = A.shape
    if m <= n:
        G = A @ A.T
        v = np.linspace(1.0, 2.0, m, dtype=np.float64)
    else:
        G = A.T @ A
        v = np.linspace(1.0, 2.0, n, dtype=np.float64)
    vn = float(np.linalg.norm(v))
    v = v / (vn if vn > 1e-15 else 1.0)
    lam = 0.0
    for _ in range(int(n_iters)):
        w = G @ v
        wn = float(np.linalg.norm(w))
        if wn <= 1e-30:
            return 0.0
        v = w / wn
        lam = float(np.dot(v, G @ v))
    return math.sqrt(lam) if lam > 0.0 else 0.0


def enforce_local_gershgorin_cap(J: np.ndarray, g_max: float = 0.82) -> tuple[np.ndarray, float]:
    """
    Pure-physics **local per-oscillator synaptic saturation** (`Wave 23 Thm 1` escape!):
      1. Each oscillator `i` computes its own incoming L1 weight sum `r_i = sum_j |J_{ij}|`.
      2. Each oscillator computes its local scale factor `s_i = min(1, g_max / r_i)`.
      3. Each reciprocal synapse `(i, j)` applies `min(s_i, s_j) * J_{ij}` (hollow `diag = 0`).
    Proof of exact symmetry + spectral bound:
      - `min(s_i, s_j) J_{ij} = min(s_j, s_i) J_{ji}` preserves exact symmetry.
      - `sum_j |min(s_i, s_j) J_{ij}| <= s_i sum_j |J_{ij}| <= g_max` for every oscillator `i`.
      - By Gershgorin's Circle Theorem, `rho(J) <= max_i sum_j |J_{ij}| <= g_max < 1.0` strictly!
    """
    cap = float(g_max)
    _require(0.0 < cap < 1.0, f"Local Gershgorin cap must lie in (0, 1), got {cap}")
    Jm = 0.5 * (np.asarray(J, dtype=np.float64) + np.asarray(J, dtype=np.float64).T)
    np.fill_diagonal(Jm, 0.0)
    row_l1 = np.sum(np.abs(Jm), axis=1)
    scales = np.where(row_l1 > cap, cap / np.maximum(row_l1, 1e-15), 1.0)
    J_cap = Jm * np.minimum(scales[:, None], scales[None, :])
    J_cap = 0.5 * (J_cap + J_cap.T)
    np.fill_diagonal(J_cap, 0.0)
    max_row_l1 = float(np.max(np.sum(np.abs(J_cap), axis=1))) if J_cap.size > 0 else 0.0
    return np.ascontiguousarray(J_cap, dtype=np.float64), max_row_l1


# ---------------------------------------------------------------------------
# Frozen Physical Configuration (ZERO Inert Parameters)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class S10A2BodyConfig:
    """Immutable physical constants of the Stage S10-A2 Cured LEARNING + MOUTH Body."""

    dim: int = 64
    d_outer: int = 16
    n_fast_registers: int = 24
    n_outer_registers: int = 8
    # Reciprocal Coupled-Oscillator Energy Network (CLM-1 & CLM-2 & CLM-3 MSE calibration)
    ep_in_dim: int = 16
    ep_hidden_dim: int = 24
    ep_out_dim: int = 6
    ep_alpha_h: float = 1.35
    ep_lambda4_h: float = 0.35
    ep_alpha_y: float = 1.25
    ep_lambda4_y: float = 0.30
    ep_dt: float = 0.06
    ep_settle_steps: int = 50
    ep_beta: float = 0.45
    ep_weight_decay_r: float = 120.0
    mouth_g_scale: float = 1.00
    mouth_col_cap_kappa: float = 0.36
    mouth_max_loop_gain: float = 0.85
    # Two-block Recurrent Reverberation Mouth (CLM-3 — Wave 23 Thm 1)
    rec_block_dim: int = 16
    rec_alpha: float = 1.00           # Exact zero-input seizure threshold g_crit = 1.0!
    rec_lambda4: float = 0.25
    rec_dt: float = 0.08
    rec_beta: float = 0.20
    rec_g_max: float = 0.82           # Local Gershgorin saturation cap < g_crit = 1.0!
    # Subcritical Hollow (j != i) Associative C0 Stuart-Landau ODE
    dt: float = 0.05
    n_steps: int = 200
    gamma_inh: float = 4.2
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    mu_recall: float = -0.25          # Strictly subcritical (< 0) bare linear drive!
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    r_gap_rest: float = 0.025
    # Wave 23 Thm 3 Hollow loheRHS Competition Halting
    lohe_dt: float = 0.15
    lohe_c_min: float = 0.72
    lohe_t_max: int = 260
    lohe_sigma_noise: float = 0.012
    # Associative trace bookkeeping
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20


# ---------------------------------------------------------------------------
# Active Non-Abelian SO(D) MetriplecticGaugeWire (Rodrigues Closed-Form SO(4))
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS10A2:
    """
    Active Non-Abelian `SO(D)` Gauge Wire (`C2`) with exact `I_outer (+) Q_in` block factoring:
      - Exact identity `I_{d_outer}` on `[0 : d_outer]`.
      - Chiral quaternionic `SO(4)^{d_inner / 4}` rotations via exact closed-form `su(2)_L`
        Rodrigues formula (`expm_su2_left_rodrigues`, ZERO `eigh`/`svd`/`qr`/`det`!).
      - Supplies a genuine **stationary** skew-symmetric nonreciprocal field `Omega in so(N_h)`
        when Global Invariant #2 is deliberately broken in `CLM-1` (`phase_advance = 0` strictly!).
    """

    def __init__(self, dim: int = 64, d_outer: int = 16, *, seed: int = 101) -> None:
        self.dim: int = int(dim)
        self.d_outer: int = int(d_outer)
        self.d_inner: int = self.dim - self.d_outer
        _require(self.d_outer >= 4 and self.d_outer % 4 == 0, f"d_outer must be positive multiple of 4, got {d_outer}")
        _require(self.d_inner >= 8 and self.d_inner % 4 == 0, f"d_inner must be >= 8 multiple of 4, got {self.d_inner}")
        self.n_inner_blocks: int = self.d_inner // 4
        self.live_om_order: tuple[int, ...] = (0, 1)

        rng = np.random.default_rng(np.random.SeedSequence([int(seed), 444, 202]))
        su2 = su2_left_basis_so4()

        self.live_angles: dict[int, np.ndarray] = {}
        self.live_om_a: dict[int, np.ndarray] = {}
        for op_id in self.live_om_order:
            angs = np.zeros((self.n_inner_blocks, 3), dtype=np.float64)
            blocks = np.zeros((self.n_inner_blocks, 4, 4), dtype=np.float64)
            for b in range(self.n_inner_blocks):
                if op_id == 0:
                    ang = np.array([
                        1.45 + 0.10 * rng.standard_normal(),
                        0.35 * rng.standard_normal(),
                        0.25 * rng.standard_normal(),
                    ], dtype=np.float64)
                else:
                    ang = np.array([
                        0.25 * rng.standard_normal(),
                        1.45 + 0.10 * rng.standard_normal(),
                        0.55 + 0.10 * rng.standard_normal(),
                    ], dtype=np.float64)
                angs[b] = ang
                om_b = ang[0] * su2[0] + ang[1] * su2[1] + ang[2] * su2[2]
                blocks[b] = 0.5 * (om_b - om_b.T)
            self.live_angles[op_id] = np.ascontiguousarray(angs, dtype=np.float64)
            self.live_om_a[op_id] = np.ascontiguousarray(blocks, dtype=np.float64)

        self._r_cache: dict[int, tuple[bytes, np.ndarray]] = {}

    def full_operator(self, op_id: int) -> np.ndarray:
        """Exact `dim x dim` block-orthogonal matrix `diag(I_{d_outer}, Q_in(op_id)) in SO(dim)`."""
        oid = int(op_id)
        _require(oid in self.live_angles, f"Unknown wire op_id: {oid}")
        angs = self.live_angles[oid]
        fp = angs.tobytes()
        cached = self._r_cache.get(oid)
        if cached is not None and cached[0] == fp:
            return cached[1]
        R = np.eye(self.dim, dtype=np.float64)
        for b in range(self.n_inner_blocks):
            sl = slice(self.d_outer + 4 * b, self.d_outer + 4 * (b + 1))
            R[sl, sl] = expm_su2_left_rodrigues(angs[b])
        R = np.ascontiguousarray(R, dtype=np.float64)
        self._r_cache[oid] = (fp, R)
        return R

    def hidden_skew_overlay(self, n_hidden: int) -> np.ndarray:
        """
        Genuine **stationary** skew-symmetric nonreciprocal overlay `Omega in so(n_hidden)`
        derived directly from live `su(2)_L` wire blocks (`phase_advance = 0` strictly!).
        """
        nh = int(n_hidden)
        Om = np.zeros((nh, nh), dtype=np.float64)
        n_blk = nh // 4
        om0 = self.live_om_a[0]
        for b in range(n_blk):
            src = b % self.n_inner_blocks
            blk = om0[src]
            sl = slice(4 * b, 4 * (b + 1))
            Om[sl, sl] = 0.5 * (blk - blk.T)
        return np.ascontiguousarray(Om, dtype=np.float64)

    def diagnostics(self) -> dict[str, float]:
        I_d = np.eye(self.dim, dtype=np.float64)
        R0 = self.full_operator(0)
        R1 = self.full_operator(1)
        d0 = float(np.linalg.norm(R0 - I_d, ord="fro"))
        d1 = float(np.linalg.norm(R1 - I_d, ord="fro"))
        min_nonid = d0 if d0 < d1 else d1
        comm = float(np.linalg.norm(R0 @ R1 - R1 @ R0, ord="fro"))
        orth0 = float(np.linalg.norm(R0.T @ R0 - I_d, ord="fro"))
        orth1 = float(np.linalg.norm(R1.T @ R1 - I_d, ord="fro"))
        max_orth = orth0 if orth0 > orth1 else orth1
        outer_err0 = float(np.linalg.norm(R0[: self.d_outer, : self.d_outer] - np.eye(self.d_outer), ord="fro"))
        outer_err1 = float(np.linalg.norm(R1[: self.d_outer, : self.d_outer] - np.eye(self.d_outer), ord="fro"))
        return {
            "min_nonidentity_fro": float(min_nonid),
            "commutator_fro": float(comm),
            "max_orth_err": float(max_orth),
            "max_outer_block_err": float(outer_err0 if outer_err0 > outer_err1 else outer_err1),
        }


# ---------------------------------------------------------------------------
# Unified Stage S10-A2 Cured LEARNING + MOUTH Body (`LivingMindS10A2Body`)
# ---------------------------------------------------------------------------
class LivingMindS10A2Body:
    """Unified Single-Spine Coupled-Oscillator Living Mind Body (`LEARNING` #3 + `MOUTH` #8)."""

    def __init__(self, cfg: S10A2BodyConfig | None = None, *, seed: int = 44401) -> None:
        self.cfg: S10A2BodyConfig = cfg if cfg is not None else S10A2BodyConfig()
        self.seed: int = int(seed)
        self.dim: int = int(self.cfg.dim)
        self.d_outer: int = int(self.cfg.d_outer)
        self.d_inner: int = self.dim - self.d_outer
        self.M_fast: int = int(self.cfg.n_fast_registers)
        self.M_outer: int = int(self.cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer

        rng = np.random.default_rng(np.random.SeedSequence([self.seed, 444, 1]))

        # Active Non-Abelian SO(D) Gauge Wire
        self.wire: MetriplecticGaugeWireS10A2 = MetriplecticGaugeWireS10A2(
            dim=self.dim, d_outer=self.d_outer, seed=self.seed + 777
        )

        # Global Invariant #2 Scheduler State
        self.directed_overlay_active: bool = False
        self.wire_gain: float = 0.0
        self.homeostat_frozen: bool = False

        # Reciprocal C0 Energy Network + EP-Legal Feedforward Mouth
        self.ep_in_dim: int = int(self.cfg.ep_in_dim)
        self.ep_h_dim: int = int(self.cfg.ep_hidden_dim)
        self.ep_y_dim: int = int(self.cfg.ep_out_dim)
        self.ep_alpha_h_live: float = float(self.cfg.ep_alpha_h)
        self.ep_alpha_y_live: float = float(self.cfg.ep_alpha_y)

        raw_k = rng.standard_normal((self.ep_h_dim, self.ep_h_dim)) * (0.14 / math.sqrt(float(self.ep_h_dim)))
        K_sym = 0.5 * (raw_k + raw_k.T)
        np.fill_diagonal(K_sym, 0.0)
        self.K_fast: np.ndarray = np.ascontiguousarray(K_sym, dtype=np.float64)
        self.W_ear: np.ndarray = np.ascontiguousarray(
            rng.standard_normal((self.ep_h_dim, self.ep_in_dim)) * (0.45 / math.sqrt(float(self.ep_in_dim))),
            dtype=np.float64,
        )
        self.J_mouth: np.ndarray = np.ascontiguousarray(
            rng.standard_normal((self.ep_y_dim, self.ep_h_dim)) * (0.25 / math.sqrt(float(self.ep_h_dim))),
            dtype=np.float64,
        )
        self.b_h: np.ndarray = np.zeros(self.ep_h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.ep_y_dim, dtype=np.float64)
        self.enforce_mouth_caps(g_mouth=float(self.cfg.mouth_g_scale))

        # Orthonormal Oja/Stiefel protected subspace U_hat in R^{ep_in_dim x r}
        self.protected_U: np.ndarray = np.zeros((self.ep_in_dim, 0), dtype=np.float64)

        # Two-block Recurrent Reverberation Mouth (CLM-3: J_fill, J_rare symmetric hollow)
        nb = int(self.cfg.rec_block_dim)
        self.rec_block_dim: int = nb
        self.J_fill: np.ndarray = np.zeros((nb, nb), dtype=np.float64)
        self.J_rare: np.ndarray = np.zeros((nb, nb), dtype=np.float64)

        # Subcritical Hollow (j != i) Associative Stuart-Landau Bank
        birth_dirs = _row_l2_normalize(rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = np.ascontiguousarray(birth_dirs * float(self.cfg.birth_trace_norm), dtype=np.float64)
        self.K: np.ndarray = np.ascontiguousarray(birth_dirs, dtype=np.float64)
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.amps: np.ndarray = np.full(self.M, float(self.cfg.init_amp), dtype=np.float64)

    # =========================================================================
    # Feedforward Physical Mouth Bounds (AnswerHomeostasis & FillerLoop)
    # =========================================================================
    def enforce_answer_homeostasis_cap(self, kappa: float | None = None) -> float:
        cap = float(self.cfg.mouth_col_cap_kappa if kappa is None else kappa)
        _require(cap > 0.0, f"AnswerHomeostasis cap must be > 0, got {cap}")
        col_norms = np.linalg.norm(self.J_mouth, axis=0)
        scales = np.where(col_norms > cap, cap / np.maximum(col_norms, 1e-15), 1.0)
        self.J_mouth = np.ascontiguousarray(self.J_mouth * scales[None, :], dtype=np.float64)
        after = np.linalg.norm(self.J_mouth, axis=0)
        return float(np.max(after)) if after.size > 0 else 0.0

    def compute_mouth_loop_gain(self, g_mouth: float | None = None) -> float:
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        sn = spectral_norm_power_iter(self.J_mouth, n_iters=20)
        denom = float(self.ep_alpha_h_live) * float(self.ep_alpha_y_live)
        _require(denom > 1e-12, "Non-positive confinement denominator in compute_mouth_loop_gain")
        return float((gm * gm * sn * sn) / denom)

    def enforce_mouth_caps(
        self,
        *,
        g_mouth: float | None = None,
        kappa: float | None = None,
        loop_cap: float | None = None,
    ) -> dict[str, float]:
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        max_col = self.enforce_answer_homeostasis_cap(kappa=kappa)
        l_cap = float(self.cfg.mouth_max_loop_gain if loop_cap is None else loop_cap)
        _require(0.0 < l_cap < 0.95, f"FillerLoop cap must lie in (0, 0.95), got {l_cap}")
        sn = spectral_norm_power_iter(self.J_mouth, n_iters=20)
        if gm > 1e-12 and sn > 1e-12:
            max_sn = math.sqrt(l_cap * float(self.ep_alpha_h_live) * float(self.ep_alpha_y_live)) / gm
            if sn > max_sn:
                self.J_mouth = np.ascontiguousarray(self.J_mouth * (max_sn / sn), dtype=np.float64)
                after = np.linalg.norm(self.J_mouth, axis=0)
                max_col = float(np.max(after)) if after.size > 0 else 0.0
        g_loop = self.compute_mouth_loop_gain(g_mouth=gm)
        return {"max_col_norm": float(max_col), "filler_loop_gain": float(g_loop)}

    # =========================================================================
    # Reciprocal C0 Energy + C1 Centered +/-beta EP + Uniform Isotropic Decay
    # =========================================================================
    def ep_total_energy(
        self,
        h: np.ndarray,
        y: np.ndarray,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
    ) -> float:
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)

        e_h = 0.5 * ah * float(np.dot(h, h)) + 0.25 * l4h * float(np.sum(h * h * h * h))
        e_y = 0.5 * ay * float(np.dot(y, y)) + 0.25 * l4y * float(np.sum(y * y * y * y))
        e_kk = -0.5 * float(h @ (self.K_fast @ h))
        e_ear = -float(h @ (self.W_ear @ x)) - float(np.dot(self.b_h, h))
        e_mouth = -gm * float(y @ (self.J_mouth @ h)) - float(np.dot(self.b_y, y))
        e_tot = e_h + e_y + e_kk + e_ear + e_mouth
        if y_tgt is not None and abs(float(beta)) > 0.0:
            if loss_type == "mse":
                diff = y - y_tgt
                e_tot += 0.5 * float(beta) * float(np.dot(diff, diff))
            elif loss_type == "reward":
                e_tot -= float(beta) * float(np.dot(y, y_tgt))
            else:
                raise ValueError(f"Unknown loss_type: {loss_type}")
        return float(e_tot)

    def settle_reciprocal_ep(
        self,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(xv.shape[0] == self.ep_in_dim, f"Expected x dim {self.ep_in_dim}, got {xv.shape[0]}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        steps = int(self.cfg.ep_settle_steps if n_steps is None else n_steps)
        step_dt = float(self.cfg.ep_dt if dt is None else dt)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)
        bf = float(beta)
        eps_ov = float(overlay_skew_eps)

        h = np.zeros(self.ep_h_dim, dtype=np.float64) if h_init is None else np.asarray(h_init, dtype=np.float64).copy()
        y = np.zeros(self.ep_y_dim, dtype=np.float64) if y_init is None else np.asarray(y_init, dtype=np.float64).copy()
        ear_drive = self.W_ear @ xv + self.b_h
        Om_ov = self.wire.hidden_skew_overlay(self.ep_h_dim) if abs(eps_ov) > 0.0 else None

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0
        is_reward = loss_type == "reward"
        if loss_type not in ("mse", "reward"):
            raise ValueError(f"Unknown loss_type: {loss_type}")

        for _ in range(steps):
            dh = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
            if Om_ov is not None:
                dh = dh + eps_ov * (Om_ov @ h)
            dy = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
            if y_tgt is not None and abs(bf) > 0.0:
                dy = (dy + bf * y_tgt) if is_reward else (dy - bf * (y - y_tgt))
            if use_noise:
                h = h + step_dt * dh + noise_scale * rng_use.standard_normal(self.ep_h_dim)
                y = y + step_dt * dy + noise_scale * rng_use.standard_normal(self.ep_y_dim)
            else:
                h = h + step_dt * dh
                y = y + step_dt * dy
            np.clip(h, -8.0, 8.0, out=h)
            np.clip(y, -8.0, 8.0, out=y)

        dh_f = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
        if Om_ov is not None:
            dh_f = dh_f + eps_ov * (Om_ov @ h)
        dy_f = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
        if y_tgt is not None and abs(bf) > 0.0:
            dy_f = (dy_f + bf * y_tgt) if is_reward else (dy_f - bf * (y - y_tgt))
        res_norm = math.sqrt(float(np.dot(dh_f, dh_f) + np.dot(dy_f, dy_f)))
        return h, y, float(res_norm)

    def compute_c1_ep_gradients(
        self,
        x: np.ndarray,
        y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
    ) -> dict[str, Any]:
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)

        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = True

        try:
            h_free, y_free, res_0 = self.settle_reciprocal_ep(
                x, y_tgt=None, beta=0.0, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
            )
            h_pos, y_pos, res_p = self.settle_reciprocal_ep(
                x, y_tgt=y_tgt, beta=bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                h_init=h_free, y_init=y_free,
            )
            if mode == "centered":
                h_neg, y_neg, res_m = self.settle_reciprocal_ep(
                    x, y_tgt=y_tgt, beta=-bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                    thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                    h_init=h_free, y_init=y_free,
                )
                inv_denom = 1.0 / (2.0 * bf)
                h_ref, y_ref = h_neg, y_neg
            elif mode == "uncentered":
                inv_denom = 1.0 / bf
                h_ref, y_ref = h_free, y_free
                res_m = res_0
            else:
                raise ValueError(f"Unknown EP mode: {mode}")

            xv = np.asarray(x, dtype=np.float64).ravel()
            d_hh = np.outer(h_pos, h_pos) - np.outer(h_ref, h_ref)
            d_hh = 0.5 * (d_hh + d_hh.T)
            np.fill_diagonal(d_hh, 0.0)
            g_K = -0.5 * inv_denom * d_hh
            g_W = -inv_denom * np.outer(h_pos - h_ref, xv)
            g_J = -(gm * inv_denom) * (np.outer(y_pos, h_pos) - np.outer(y_ref, h_ref))
            g_bh = -inv_denom * (h_pos - h_ref)
            g_by = -inv_denom * (y_pos - y_ref)

            return {
                "g_K": np.ascontiguousarray(g_K, dtype=np.float64),
                "g_W": np.ascontiguousarray(g_W, dtype=np.float64),
                "g_J": np.ascontiguousarray(g_J, dtype=np.float64),
                "g_bh": np.ascontiguousarray(g_bh, dtype=np.float64),
                "g_by": np.ascontiguousarray(g_by, dtype=np.float64),
                "h_free": h_free,
                "y_free": y_free,
                "max_settle_res": float(max(res_0, res_p, res_m)),
                "invariant2_hard_off": bool((not self.directed_overlay_active) and self.homeostat_frozen),
            }
        finally:
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def settle_reciprocal_ep_batch(
        self,
        X: np.ndarray,
        *,
        Y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        H_init: np.ndarray | None = None,
        Y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        Xm = np.asarray(X, dtype=np.float64)
        B = int(Xm.shape[0])
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        steps = int(self.cfg.ep_settle_steps if n_steps is None else n_steps)
        step_dt = float(self.cfg.ep_dt if dt is None else dt)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)
        bf = float(beta)
        eps_ov = float(overlay_skew_eps)

        H = np.zeros((B, self.ep_h_dim), dtype=np.float64) if H_init is None else np.asarray(H_init, dtype=np.float64).copy()
        Y = np.zeros((B, self.ep_y_dim), dtype=np.float64) if Y_init is None else np.asarray(Y_init, dtype=np.float64).copy()
        ear_drive = Xm @ self.W_ear.T + self.b_h[None, :]
        Om_T = self.wire.hidden_skew_overlay(self.ep_h_dim).T if abs(eps_ov) > 0.0 else None
        K_T = self.K_fast
        J_m = self.J_mouth
        J_T = J_m.T
        by_row = self.b_y[None, :]

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0
        is_reward = loss_type == "reward"
        if loss_type not in ("mse", "reward"):
            raise ValueError(f"Unknown loss_type: {loss_type}")

        has_k = bool(np.any(K_T))
        dt_ah = step_dt * ah
        dt_ay = step_dt * ay
        dt_l4h = step_dt * l4h
        dt_l4y = step_dt * l4y
        dt_gm = step_dt * gm
        dt_ear = step_dt * ear_drive
        dt_by = step_dt * by_row
        dt_bf = step_dt * bf
        dt_eps = step_dt * eps_ov
        has_nudge = Y_tgt is not None and abs(bf) > 0.0
        dt_bf_yt = (dt_bf * Y_tgt) if has_nudge else None
        for _ in range(steps):
            H_prev = H
            Y_prev = Y
            H = H_prev - dt_ah * H_prev - dt_l4h * (H_prev * H_prev * H_prev) + dt_ear + dt_gm * (Y_prev @ J_m)
            if has_k:
                H += step_dt * (H_prev @ K_T)
            if Om_T is not None:
                H += dt_eps * (H_prev @ Om_T)
            Y = Y_prev - dt_ay * Y_prev - dt_l4y * (Y_prev * Y_prev * Y_prev) + dt_gm * (H_prev @ J_T) + dt_by
            if has_nudge:
                if is_reward:
                    Y += dt_bf_yt
                else:
                    Y -= dt_bf * Y_prev
                    Y += dt_bf_yt
            if use_noise:
                H += noise_scale * rng_use.standard_normal((B, self.ep_h_dim))
                Y += noise_scale * rng_use.standard_normal((B, self.ep_y_dim))
            np.clip(H, -8.0, 8.0, out=H)
            np.clip(Y, -8.0, 8.0, out=Y)
        return H, Y

    def compute_c1_ep_gradients_batch(
        self,
        X: np.ndarray,
        Y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
    ) -> dict[str, Any]:
        Xm = np.asarray(X, dtype=np.float64)
        Ym = np.asarray(Y_tgt, dtype=np.float64)
        B = int(Xm.shape[0])
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)

        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = True

        try:
            H_free, Y_free = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=None, beta=0.0, loss_type=loss_type, g_mouth=gm, n_steps=n_steps, dt=dt,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
            )
            H_pos, Y_pos = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=Ym, beta=bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps, dt=dt,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                H_init=H_free, Y_init=Y_free,
            )
            if mode == "centered":
                H_neg, Y_neg = self.settle_reciprocal_ep_batch(
                    Xm, Y_tgt=Ym, beta=-bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps, dt=dt,
                    thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                    H_init=H_free, Y_init=Y_free,
                )
                inv_denom = 1.0 / (2.0 * bf * float(B))
                H_ref, Y_ref = H_neg, Y_neg
            elif mode == "uncentered":
                inv_denom = 1.0 / (bf * float(B))
                H_ref, Y_ref = H_free, Y_free
            else:
                raise ValueError(f"Unknown EP mode: {mode}")

            d_hh = (H_pos.T @ H_pos) - (H_ref.T @ H_ref)
            d_hh = 0.5 * (d_hh + d_hh.T)
            np.fill_diagonal(d_hh, 0.0)
            g_K = -0.5 * inv_denom * d_hh
            g_W = -inv_denom * ((H_pos - H_ref).T @ Xm)
            g_J = -(gm * inv_denom) * ((Y_pos.T @ H_pos) - (Y_ref.T @ H_ref))
            g_bh = -inv_denom * np.sum(H_pos - H_ref, axis=0)
            g_by = -inv_denom * np.sum(Y_pos - Y_ref, axis=0)
            return {
                "g_K": np.ascontiguousarray(g_K, dtype=np.float64),
                "g_W": np.ascontiguousarray(g_W, dtype=np.float64),
                "g_J": np.ascontiguousarray(g_J, dtype=np.float64),
                "g_bh": np.ascontiguousarray(g_bh, dtype=np.float64),
                "g_by": np.ascontiguousarray(g_by, dtype=np.float64),
                "H_free": H_free,
                "Y_free": Y_free,
            }
        finally:
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def fit_oja_protected_subspace(
        self,
        X_unlabeled: np.ndarray,
        rank: int = 8,
        *,
        seed: int = 0,
        n_steps: int = 240,
        dt: float = 0.18,
    ) -> dict[str, float]:
        """Learn orthonormal `U_hat in R^{ep_in_dim x rank}` from unlabeled inputs via Oja/Stiefel flow."""
        U = learn_oja_stiefel_subspace(X_unlabeled, rank=int(rank), seed=int(seed), n_steps=n_steps, dt=dt)
        _require(U.shape == (self.ep_in_dim, int(rank)), f"Unexpected U shape {U.shape}")
        self.protected_U = U
        orth_err = float(np.linalg.norm(U.T @ U - np.eye(int(rank), dtype=np.float64), ord="fro"))
        return {
            "rank": float(rank),
            "orth_err": orth_err,
            "bytes": float(self.protected_basis_bytes()),
        }

    def protected_basis_bytes(self) -> int:
        """Exact IEEE-754 float64 byte footprint of `self.protected_U` (`D * r * 8`, 0 target bytes)."""
        return int(self.protected_U.size * 8)

    def apply_c1_ep_step(
        self,
        grads: dict[str, Any],
        *,
        eta: float = 0.06,
        sign: float = 1.0,
        update_K: bool = True,
        update_W: bool = True,
        update_J: bool = True,
        update_bh: bool = True,
        update_by: bool = True,
        protect_subspace: bool = False,
        enforce_mouth_caps: bool = True,
        g_mouth: float | None = None,
        mouth_kappa: float | None = None,
        mouth_loop_cap: float | None = None,
        weight_decay: bool = True,
        weight_decay_r: float | None = None,
        weight_decay_lambda: float | None = None,
        max_k_spec: float = 0.65,
    ) -> dict[str, float]:
        """
        Apply a `C1` EP parameter update enforcing Wave 23 Thm 2`(a)`:
          - IDENTICAL uniform isotropic weight decay `(1 - eta * lam) * W_ear` on the ENTIRE `W_ear`
            matrix across EVERY arm (ZERO decay exemption for `protect_subspace=True`!).
          - When `protect_subspace=True`: projects ONLY the innovation gradient `gW_eff = gW P_perp`.
        """
        step = float(eta) * float(sign)
        if weight_decay_lambda is not None:
            lam = float(weight_decay_lambda) if weight_decay else 0.0
        else:
            wd_r = float(self.cfg.ep_weight_decay_r if weight_decay_r is None else weight_decay_r)
            lam = (1.0 / wd_r) if (weight_decay and wd_r > 0.0) else 0.0
        decay_factor = max(0.0, 1.0 - float(eta) * lam)

        if update_K:
            gK = grads["g_K"]
            self.K_fast = decay_factor * self.K_fast - step * gK
            self.K_fast = 0.5 * (self.K_fast + self.K_fast.T)
            np.fill_diagonal(self.K_fast, 0.0)
            ksn = spectral_norm_power_iter(self.K_fast, n_iters=15)
            if ksn > float(max_k_spec):
                self.K_fast = self.K_fast * (float(max_k_spec) / ksn)

        if update_W:
            gW = np.asarray(grads["g_W"], dtype=np.float64)
            if protect_subspace and self.protected_U.shape[1] > 0:
                U = self.protected_U
                gW_eff = gW - (gW @ U) @ U.T
            else:
                gW_eff = gW
            # IDENTICAL uniform isotropic weight decay on ENTIRE W_ear across ALL arms (Wave 23 Thm 2(a))!
            self.W_ear = np.ascontiguousarray(decay_factor * self.W_ear - step * gW_eff, dtype=np.float64)

        if update_J:
            gJ = np.asarray(grads["g_J"], dtype=np.float64)
            self.J_mouth = np.ascontiguousarray(decay_factor * self.J_mouth - step * gJ, dtype=np.float64)
            if enforce_mouth_caps:
                self.enforce_mouth_caps(g_mouth=g_mouth, kappa=mouth_kappa, loop_cap=mouth_loop_cap)

        if update_bh:
            self.b_h = np.ascontiguousarray(decay_factor * self.b_h - step * grads["g_bh"], dtype=np.float64)
        if update_by:
            self.b_y = np.ascontiguousarray(decay_factor * self.b_y - step * grads["g_by"], dtype=np.float64)

        return {
            "k_sym_err": float(np.max(np.abs(self.K_fast - self.K_fast.T))),
            "k_diag_max": float(np.max(np.abs(np.diag(self.K_fast)))),
            "mouth_max_col_norm": float(np.max(np.linalg.norm(self.J_mouth, axis=0))),
        }

    # =========================================================================
    # Two-Block Recurrent Reverberation Mouth (`CLM-3` — Wave 23 Thm 1)
    # =========================================================================
    def recurrent_block_energy(
        self,
        J: np.ndarray,
        h: np.ndarray,
        x: np.ndarray,
        *,
        p_tgt: np.ndarray | None = None,
        beta: float = 0.0,
    ) -> float:
        """Exact reciprocal energy of a single recurrent mouth block under `FiniteNudge` alignment."""
        alpha = float(self.cfg.rec_alpha)
        lam4 = float(self.cfg.rec_lambda4)
        e = (
            0.5 * alpha * float(np.dot(h, h))
            + 0.25 * lam4 * float(np.sum(h * h * h * h))
            - 0.5 * float(h @ (J @ h))
            - float(np.dot(x, h))
        )
        if p_tgt is not None and abs(float(beta)) > 0.0:
            e -= float(beta) * float(np.dot(h, p_tgt))
        return float(e)

    def settle_recurrent_block_batch(
        self,
        J: np.ndarray,
        X_in: np.ndarray,
        *,
        P_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        n_steps: int = 16,
        dt: float | None = None,
        H_init: np.ndarray | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
    ) -> np.ndarray:
        Xm = np.asarray(X_in, dtype=np.float64)
        B, Nb = Xm.shape
        alpha = float(self.cfg.rec_alpha)
        lam4 = float(self.cfg.rec_lambda4)
        step_dt = float(self.cfg.rec_dt if dt is None else dt)
        bf = float(beta)
        H = np.zeros((B, Nb), dtype=np.float64) if H_init is None else np.asarray(H_init, dtype=np.float64).copy()
        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        ns = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0
        for _ in range(int(n_steps)):
            dH = -alpha * H - lam4 * (H * H * H) + (H @ J) + Xm
            if P_tgt is not None and abs(bf) > 0.0:
                dH += bf * P_tgt
            H += step_dt * dH
            if use_noise:
                H += ns * rng_use.standard_normal((B, Nb))
            np.clip(H, -8.0, 8.0, out=H)
        return np.ascontiguousarray(H, dtype=np.float64)

    def compute_recurrent_block_ep_grad_batch(
        self,
        J: np.ndarray,
        X_in: np.ndarray,
        P_tgt: np.ndarray,
        *,
        beta: float | None = None,
        n_steps_free: int = 16,
        n_steps_nudge: int = 12,
        norm_denom: float = 4.0,
    ) -> np.ndarray:
        """Exact Centered `+/-beta` EP gradient `dL/dJ` summed over `P_tgt` (scaled by `1/norm_denom`)."""
        bf = float(self.cfg.rec_beta if beta is None else beta)
        _require(bf > 0.0, f"Recurrent EP beta must be > 0, got {bf}")
        H0 = self.settle_recurrent_block_batch(J, X_in, n_steps=n_steps_free)
        Hp = self.settle_recurrent_block_batch(J, X_in, P_tgt=P_tgt, beta=+bf, n_steps=n_steps_nudge, H_init=H0)
        Hm = self.settle_recurrent_block_batch(J, X_in, P_tgt=P_tgt, beta=-bf, n_steps=n_steps_nudge, H_init=H0)
        dhh = (Hp.T @ Hp) - (Hm.T @ Hm)
        dhh = 0.5 * (dhh + dhh.T)
        np.fill_diagonal(dhh, 0.0)
        return np.ascontiguousarray(-(0.5 / (2.0 * bf * float(norm_denom))) * dhh, dtype=np.float64)

    def step_recurrent_mouth_zipf(
        self,
        g_fill: np.ndarray,
        g_rare: np.ndarray,
        *,
        eta: float,
        wd: float,
        sign: float = 1.0,
        apply_local_cap: bool = True,
        g_max: float | None = None,
    ) -> dict[str, float]:
        """
        Apply IDENTICAL global-clock continuous isotropic weight decay `exp(-eta * wd)` and
        learning rate `eta` to BOTH `J_fill` and `J_rare` (exact Wave 23 Thm 1!), with optional
        pure-physics local per-row Gershgorin saturation `<= g_max = 0.82 < 1.0`.
        """
        dec = math.exp(-float(eta) * float(wd))
        step = float(eta) * float(sign)
        Jf = dec * self.J_fill - step * np.asarray(g_fill, dtype=np.float64)
        Jr = dec * self.J_rare - step * np.asarray(g_rare, dtype=np.float64)
        Jf = 0.5 * (Jf + Jf.T)
        Jr = 0.5 * (Jr + Jr.T)
        np.fill_diagonal(Jf, 0.0)
        np.fill_diagonal(Jr, 0.0)
        cap_val = float(self.cfg.rec_g_max if g_max is None else g_max)
        if apply_local_cap:
            Jf, rl1_f = enforce_local_gershgorin_cap(Jf, cap_val)
            Jr, rl1_r = enforce_local_gershgorin_cap(Jr, cap_val)
        else:
            rl1_f = float(np.max(np.sum(np.abs(Jf), axis=1)))
            rl1_r = float(np.max(np.sum(np.abs(Jr), axis=1)))
        self.J_fill = np.ascontiguousarray(Jf, dtype=np.float64)
        self.J_rare = np.ascontiguousarray(Jr, dtype=np.float64)
        return {"fill_max_row_l1": rl1_f, "rare_max_row_l1": rl1_r}

    # =========================================================================
    # Wave 23 Thm 3 Hollow-Inhibited `loheRHS` Competition & Blind Halting
    # =========================================================================
    def settle_lohe_competition(
        self,
        drives: np.ndarray,
        a_init: np.ndarray,
        *,
        adaptive_halt: bool = True,
        c_min: float | None = None,
        t_fixed: int | None = None,
        t_max: int | None = None,
        dt: float | None = None,
        sigma_noise: float | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Exact continuous-time hollow-inhibited (`j != i`) `loheRHS` sphere ODE (`Wave 23 Thm 3`):
            da_i/dt = h_i (1 - a_i^2) a_i - (sum_{j != i} h_j a_j^2) a_i
                    = (h_i - sum_j h_j a_j^2) a_i
        Maintains `||a||_2 = 1` on `S^{K-1}` with ZERO `n_lit = 2` double-lighting trough!
        Blind zero-oracle stopping: halts when `leaderContrast(a) >= c_min` (never knows target vs rival).
        """
        h = np.asarray(drives, dtype=np.float64).ravel()
        a = np.asarray(a_init, dtype=np.float64).ravel().copy()
        K = int(h.shape[0])
        _require(a.shape[0] == K and K >= 2, f"Invalid drives/a_init shapes: {h.shape}, {a.shape}")
        an = float(np.linalg.norm(a))
        a = a / (an if an > 1e-12 else 1.0)

        step_dt = float(self.cfg.lohe_dt if dt is None else dt)
        c_thr = float(self.cfg.lohe_c_min if c_min is None else c_min)
        sig = float(self.cfg.lohe_sigma_noise if sigma_noise is None else sigma_noise)
        max_steps = int(self.cfg.lohe_t_max if t_max is None else t_max)
        if not adaptive_halt:
            _require(t_fixed is not None and int(t_fixed) >= 1, f"Fixed horizon requires t_fixed >= 1, got {t_fixed}")
            max_steps = int(t_fixed)

        use_noise = sig > 0.0 and rng_use is not None
        ns = sig * math.sqrt(step_dt) if use_noise else 0.0

        t_stop = max_steps
        a1_fin, a2_fin, lc_fin = compute_leader_contrast(a)
        for t in range(1, max_steps + 1):
            # Exact hollow lateral inhibition: h_i (1 - a_i^2) a_i - (sum_{j!=i} h_j a_j^2) a_i
            a_sq = a * a
            tot_h = float(np.dot(h, a_sq))
            da = (h - tot_h) * a
            a = a + step_dt * da
            if use_noise:
                a = a + ns * rng_use.standard_normal(K)
            a = np.maximum(a, 1e-6)
            a = a / float(np.linalg.norm(a))
            if adaptive_halt:
                a1_fin, a2_fin, lc_fin = compute_leader_contrast(a)
                if lc_fin >= c_thr:
                    t_stop = t
                    break
        if not adaptive_halt:
            a1_fin, a2_fin, lc_fin = compute_leader_contrast(a)
        return {
            "amps": np.ascontiguousarray(a, dtype=np.float64),
            "t_stop": int(t_stop),
            "a1_final": float(a1_fin),
            "a2_final": float(a2_fin),
            "leader_contrast": float(lc_fin),
        }

    # =========================================================================
    # Subcritical Hollow (j != i) Associative C0 Bank (Carried-Forward Unit Check)
    # =========================================================================
    def in_use_mask(self) -> np.ndarray:
        return np.linalg.norm(self.T_key, axis=1) >= float(self.cfg.in_use_norm_thresh)

    def write_associative_slot(
        self,
        slot_idx: int,
        key_vec: np.ndarray,
        val_vec: np.ndarray,
        *,
        trace_strength: float = 1.0,
    ) -> None:
        idx = int(slot_idx)
        _require(0 <= idx < self.M, f"slot_idx out of range: {idx} vs M={self.M}")
        ku = _unit_vec(key_vec)
        vu = _unit_vec(val_vec)
        st = float(trace_strength)
        self.T_key[idx] = ku * st
        self.K[idx] = ku
        self.T_val[idx] = vu * st
        self.V[idx] = vu

    def query_associative_recall(
        self,
        x_query: np.ndarray,
        *,
        mu_override: float | None = None,
        sigma_noise_override: float | None = None,
        g_recall_override: float | None = None,
        dt_override: float | None = None,
        hollow_inhibition: bool = True,
        n_steps: int | None = None,
        active_mask_override: np.ndarray | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """Subcritical (`mu_recall = -0.25 < 0`) hollow (`j != i`) Stuart-Landau associative recall."""
        cfg = self.cfg
        qu = _unit_vec(x_query)
        in_use = self.in_use_mask() if active_mask_override is None else np.asarray(active_mask_override, dtype=bool)
        n_act = int(np.sum(in_use))
        if n_act == 0:
            return {
                "y_out": np.zeros(self.dim, dtype=np.float64),
                "amps": np.zeros(self.M, dtype=np.float64),
                "lit_mask": np.zeros(self.M, dtype=bool),
                "n_lit": 0,
            }

        mu_val = float(cfg.mu_recall if mu_override is None else mu_override)
        sig_val = float(cfg.sigma_noise if sigma_noise_override is None else sigma_noise_override)
        g_rec = float(cfg.g_recall if g_recall_override is None else g_recall_override)
        dt_val = float(cfg.dt if dt_override is None else dt_override)
        steps = int(cfg.n_steps if n_steps is None else n_steps)
        gamma = float(cfg.gamma_inh)
        r_rest = float(cfg.r_gap_rest)
        a_max = float(cfg.amp_max)

        cos_k = np.maximum(0.0, self.K @ qu)
        h_raw = np.where(in_use, cos_k ** float(cfg.recall_drive_power), 0.0)
        h_sum = float(np.sum(h_raw))
        if hollow_inhibition:
            h_inh = np.where(in_use, (h_sum - h_raw) / float(max(1, n_act - 1)), 0.0) if n_act > 1 else np.zeros(self.M, dtype=np.float64)
        else:
            h_inh = np.where(in_use, h_sum / float(n_act), 0.0)
        drive = np.where(in_use, mu_val + g_rec * (h_raw - h_inh), -2.0)

        a = np.where(in_use, float(cfg.init_amp), 0.0)
        ns = sig_val * math.sqrt(dt_val)
        use_noise = sig_val > 0.0 and rng_use is not None

        for _ in range(steps):
            a_sq = a * a
            tot_sq = float(np.sum(a_sq))
            other_sq = np.maximum(0.0, tot_sq - a_sq)
            da = (drive - a_sq - gamma * other_sq) * a
            a = a + dt_val * da
            if use_noise:
                a = a + ns * rng_use.standard_normal(self.M)
            a = np.where(in_use, np.clip(a, r_rest, a_max), 0.0)

        powers = a * a
        lit_mask = in_use & (powers >= float(cfg.theta_lit))
        n_lit = int(np.sum(lit_mask))
        w_sum = float(np.sum(powers))
        y_out = _unit_vec(powers @ self.V) if w_sum > 1e-12 else np.zeros(self.dim, dtype=np.float64)
        self.amps = np.ascontiguousarray(a, dtype=np.float64)
        return {
            "y_out": np.ascontiguousarray(y_out, dtype=np.float64),
            "amps": np.ascontiguousarray(a, dtype=np.float64),
            "lit_mask": lit_mask,
            "n_lit": n_lit,
        }

    # =========================================================================
    # Deterministic Binary Serialization (`LMS10A2B`, ZERO `pickle`, ZERO sort!)
    # =========================================================================
    def to_bytes(self) -> bytes:
        meta = {
            "seed": int(self.seed),
            "cfg": asdict(self.cfg),
            "ep_alpha_h_live": float(self.ep_alpha_h_live),
            "ep_alpha_y_live": float(self.ep_alpha_y_live),
            "prot_cols": int(self.protected_U.shape[1]),
        }
        meta_bytes = json.dumps(meta, separators=(",", ":")).encode("utf-8")
        arrs = [
            self.wire.live_angles[0],
            self.wire.live_angles[1],
            self.K_fast,
            self.W_ear,
            self.J_mouth,
            self.b_h,
            self.b_y,
            self.protected_U,
            self.J_fill,
            self.J_rare,
            self.T_key,
            self.K,
            self.T_val,
            self.V,
            self.amps,
        ]
        blob = b"".join(np.ascontiguousarray(a, dtype="<f8").tobytes() for a in arrs)
        payload = struct.pack("<8sIII", _S10A2_MAGIC, _S10A2_VERSION, len(meta_bytes), len(blob)) + meta_bytes + blob
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(cls, data: bytes) -> "LivingMindS10A2Body":
        raw = bytes(data)
        _require(len(raw) >= 20 + 32, f"Truncated LMS10A2B payload: {len(raw)} bytes")
        payload, digest = raw[:-32], raw[-32:]
        _require(hashlib.sha256(payload).digest() == digest, "LMS10A2B SHA-256 mismatch!")
        magic, ver, mlen, blen = struct.unpack("<8sIII", payload[:20])
        _require(magic == _S10A2_MAGIC and ver == _S10A2_VERSION, f"Bad LMS10A2B header: {magic!r} v={ver}")
        _require(20 + mlen + blen == len(payload), "LMS10A2B section length mismatch!")

        meta = json.loads(payload[20 : 20 + mlen].decode("utf-8"))
        cfg = S10A2BodyConfig(**meta["cfg"])
        body = cls(cfg, seed=int(meta["seed"]))
        body.ep_alpha_h_live = float(meta["ep_alpha_h_live"])
        body.ep_alpha_y_live = float(meta["ep_alpha_y_live"])
        prot_cols = int(meta["prot_cols"])

        blob = payload[20 + mlen :]
        off = 0

        def _take(shape: tuple[int, ...]) -> np.ndarray:
            nonlocal off
            cnt = 1
            for s in shape:
                cnt *= int(s)
            nbytes = cnt * 8
            arr = np.frombuffer(blob[off : off + nbytes], dtype="<f8").reshape(shape).astype(np.float64, copy=True)
            off += nbytes
            return np.ascontiguousarray(arr, dtype=np.float64)

        su2 = su2_left_basis_so4()
        for oid in (0, 1):
            angs = _take((body.wire.n_inner_blocks, 3))
            body.wire.live_angles[oid] = angs
            blks = np.zeros((body.wire.n_inner_blocks, 4, 4), dtype=np.float64)
            for b in range(body.wire.n_inner_blocks):
                om_b = angs[b, 0] * su2[0] + angs[b, 1] * su2[1] + angs[b, 2] * su2[2]
                blks[b] = 0.5 * (om_b - om_b.T)
            body.wire.live_om_a[oid] = np.ascontiguousarray(blks, dtype=np.float64)
        body.wire._r_cache.clear()

        body.K_fast = _take((body.ep_h_dim, body.ep_h_dim))
        body.W_ear = _take((body.ep_h_dim, body.ep_in_dim))
        body.J_mouth = _take((body.ep_y_dim, body.ep_h_dim))
        body.b_h = _take((body.ep_h_dim,))
        body.b_y = _take((body.ep_y_dim,))
        body.protected_U = _take((body.ep_in_dim, prot_cols))
        body.J_fill = _take((body.rec_block_dim, body.rec_block_dim))
        body.J_rare = _take((body.rec_block_dim, body.rec_block_dim))
        body.T_key = _take((body.M, body.dim))
        body.K = _take((body.M, body.dim))
        body.T_val = _take((body.M, body.dim))
        body.V = _take((body.M, body.dim))
        body.amps = _take((body.M,))
        _require(off == len(blob), f"Trailing LMS10A2B bytes: consumed {off} of {len(blob)}")
        return body


# ---------------------------------------------------------------------------
# Deterministic Body Construction Unit Checks
# ---------------------------------------------------------------------------
def verify_s10a2_body_unit_checks(seed: int = 44401) -> dict[str, Any]:
    """Deterministic unit checks for wire SO(D) Rodrigues, Givens SO(64), Oja Stiefel, Gershgorin cap, and serialization."""
    body = LivingMindS10A2Body(S10A2BodyConfig(), seed=int(seed))
    wdiag = body.wire.diagnostics()

    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 444, 999]))
    Q_giv = make_givens_so_d(64, rng, n_sweeps=4)
    giv_orth_err = float(np.linalg.norm(Q_giv.T @ Q_giv - np.eye(64), ord="fro"))

    # Oja/Stiefel orthonormality on noiseless rank-8 synthetic cloud
    U_ref = Q_giv[:, :8]
    X_syn = rng.standard_normal((80, 8)) @ U_ref.T
    U_oja = learn_oja_stiefel_subspace(X_syn, rank=8, seed=int(seed))
    oja_orth_err = float(np.linalg.norm(U_oja.T @ U_oja - np.eye(8), ord="fro"))
    oja_proj_err = float(np.linalg.norm(U_oja @ U_oja.T - U_ref @ U_ref.T, ord="fro"))

    # Local Gershgorin cap check
    J_raw = rng.standard_normal((16, 16)) * 1.5
    J_cap, rl1 = enforce_local_gershgorin_cap(J_raw, g_max=0.82)
    cap_sym_err = float(np.max(np.abs(J_cap - J_cap.T)))
    cap_diag_err = float(np.max(np.abs(np.diag(J_cap))))
    cap_spec_pi = spectral_norm_power_iter(J_cap, n_iters=30)

    # Leader contrast check
    a1, a2, lc = compute_leader_contrast(np.array([0.2, 0.8, 0.4, 0.1], dtype=np.float64))
    lc_err = abs(a1 - 0.8) + abs(a2 - 0.4) + abs(lc - 0.5)

    # Serialization round-trip check
    b1 = body.to_bytes()
    body2 = LivingMindS10A2Body.from_bytes(b1)
    b2 = body2.to_bytes()
    rt_exact = bool(b1 == b2)

    passed = bool(
        wdiag["min_nonidentity_fro"] > 2.0
        and wdiag["commutator_fro"] > 1.0
        and wdiag["max_orth_err"] < 1e-12
        and wdiag["max_outer_block_err"] < 1e-14
        and giv_orth_err < 1e-12
        and oja_orth_err < 1e-12
        and oja_proj_err < 1e-6
        and rl1 <= 0.82 + 1e-12
        and cap_sym_err < 1e-14
        and cap_diag_err == 0.0
        and cap_spec_pi <= 0.82 + 1e-6
        and lc_err < 1e-12
        and rt_exact
    )
    return {
        "passed": passed,
        "wire_diagnostics": wdiag,
        "givens_so64_orth_err": giv_orth_err,
        "oja_stiefel_orth_err": oja_orth_err,
        "oja_noiseless_proj_err": oja_proj_err,
        "gershgorin_max_row_l1": rl1,
        "gershgorin_power_iter_spec": cap_spec_pi,
        "leader_contrast_unit_err": lc_err,
        "serialization_bit_exact": rt_exact,
    }


__all__ = [
    "LivingMindS10A2Body",
    "MetriplecticGaugeWireS10A2",
    "S10A2BodyConfig",
    "compute_leader_contrast",
    "enforce_local_gershgorin_cap",
    "expm_su2_left_rodrigues",
    "learn_oja_stiefel_subspace",
    "make_givens_so_d",
    "spectral_norm_power_iter",
    "su2_left_basis_so4",
    "verify_s10a2_body_unit_checks",
]

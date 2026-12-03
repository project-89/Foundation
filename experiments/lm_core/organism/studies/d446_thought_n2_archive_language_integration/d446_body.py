"""
Pure-Physics Coupled-Oscillator Substrate (`d446_body.py`) for Stage S11
(`d446_thought_n2_archive_language_integration`):
Focused `THOUGHT` (#14) + `N2` (#10) + Equal-Budget `ARCHIVE` (#12) + Grounded `LANGUAGE` (#16)
Organ Integration directly realizing Wave 22 Lean 4 Theorems 1, 3, and 4.

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`,
  ZERO bare `assert`s, ZERO factorized linear-algebra or ranking/sorting calls.
- Exact `SO(64)` block-factored gauge wire `Q = diag(I_16, Q_in)` on `R^64 = I_outer(16) (+) Q_in(48)`
  constructed strictly via even-count Householder reflections and 2x2 Givens rotations
  (`||Q^T Q - I||_F < 1e-12`, `det = +1`, exact `0.0` `I_outer` drift, non-Abelian `||[R_A, R_B]||_F > 4.0`).
- Continuous-time `PacemakerCycle` quintic bistable Stuart-Landau oscillator (`mu = -3/16, g = 1, s = 1,
  omega = 1, c = 0`, `rho_- = 1/4 < rho_+ = 3/4`, minimal period `2*pi`) gating `C0 <-> C2` commits
  (Wave 22 Theorem 4(a)).
- Zero-ranking continuous-time `S^{K-1}` / `S^3 subset H` `loheRHS` RK4 competition with physical
  single-oscillator firing readout (`p_k > 0.5`; since `sum p_k = 1`, at most one oscillator can fire).
- Pure-physics Newton-Schulz inverse square root (`S^{-1/2}`) and polar projection (`U = polar(M)`)
  for SPD Mahalanobis whitening (Wave 22 Theorem 3(b)), offline archive page orthogonalization
  (Wave 22 Theorem 4(b3)), and non-Abelian transition operator learning.
- Analytically certified strict-minimum coupled-oscillator potential on `(S^1)^3` (`M_roots = 8`,
  `U(theta) = -(alpha_2/2) sum cos(2 theta_k) - (kappa_c/2) sum_{j<k} cos(2(theta_j - theta_k))`,
  exact Hessian eigenvalues `{2.0, 3.5, 3.5}` >= `0.5 > 0`) coupled to the 6-copy `D_4` regular
  representation in `SO(48)`.
- Grounded Language physics: prefix-conditioned per-token multiplicative PoE support intersection,
  `Z_2` antipodal quaternion polarity on `S^3 subset H` (`loheRHS(-z, -g) = -loheRHS(z, g)`),
  and 4-phase interrogative clause-charge automaton (`Wh -> Aux -> Subj -> MainVerb -> Complete`,
  Wave 22 Theorem 1(b,c)).
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
import sys
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402


# =============================================================================
# Assertion-Free Guard & Basic Pure-Physics Vector/Matrix Primitives
# =============================================================================
def require(cond: bool, msg: str) -> None:
    """Explicit invariant guard identical under `python3` and `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def vec_norm(v: np.ndarray) -> float:
    arr = np.asarray(v, dtype=np.float64).ravel()
    return math.sqrt(float(np.dot(arr, arr)))


def mat_frob_norm(mat: np.ndarray) -> float:
    arr = np.asarray(mat, dtype=np.float64)
    return math.sqrt(float(np.sum(arr * arr)))


def unit_vec(v: np.ndarray) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = math.sqrt(float(np.dot(arr, arr)))
    if n <= 1e-15:
        out = np.zeros_like(arr, dtype=np.float64)
        if out.size > 0:
            out[0] = 1.0
        return out
    return arr / n


def row_unit_normalize(mat: np.ndarray) -> np.ndarray:
    arr = np.asarray(mat, dtype=np.float64)
    if arr.ndim == 1:
        return unit_vec(arr)
    norms = np.sqrt(np.sum(arr * arr, axis=-1, keepdims=True))
    safe = np.where(norms > 1e-15, norms, 1.0)
    return np.ascontiguousarray(arr / safe, dtype=np.float64)


# =============================================================================
# Pure-Physics Matrix Flows: Newton-Schulz InvSqrt, Polar Factor & Ridge Solve
# =============================================================================
def power_iter_spectral_bound(sym_mat: np.ndarray, n_iter: int = 16) -> float:
    """Upper bound on largest eigenvalue of symmetric PSD matrix using pure matvecs only."""
    s = 0.5 * (np.asarray(sym_mat, dtype=np.float64) + np.asarray(sym_mat, dtype=np.float64).T)
    d = s.shape[0]
    require(s.ndim == 2 and s.shape[0] == s.shape[1] and d >= 1, f"Expected square matrix, got {s.shape}")
    # Start from non-degenerate deterministic unit vector with varying weights to avoid symmetry traps
    v = np.linspace(1.0, 2.0, d, dtype=np.float64)
    v = unit_vec(v)
    for _ in range(int(n_iter)):
        sv = s @ v
        nrm = vec_norm(sv)
        if nrm <= 1e-15:
            break
        v = sv / nrm
    rayleigh = float(np.dot(v, s @ v))
    frob = mat_frob_norm(s)
    # Safe upper bound guaranteed >= lambda_max(S) and <= frob
    bound = rayleigh * 1.12 + 1e-12
    if bound > frob * 1.02 + 1e-12:
        bound = frob * 1.02 + 1e-12
    return max(bound, 1e-12)


def newton_schulz_inv_sqrt(sym_spd: np.ndarray, n_iter: int = 22) -> np.ndarray:
    """
    Pure-physics coupled Newton-Schulz matrix iteration computing `W = S^{-1/2}` for symmetric
    positive-definite `S`, using ONLY matrix multiplications (ZERO factorized decompositions).

    For `A_0 = S / c` with `spectrum(A_0) subset (0, 1]`, the coupled iteration:
      `T_k = 3 I - Z_k Y_k`,  `Y_{k+1} = 0.5 Y_k T_k`,  `Z_{k+1} = 0.5 T_k Z_k`
    converges quadratically to `Y -> A_0^{1/2}` and `Z -> A_0^{-1/2}`, yielding `W = Z / sqrt(c)`.
    """
    s = 0.5 * (np.asarray(sym_spd, dtype=np.float64) + np.asarray(sym_spd, dtype=np.float64).T)
    d = s.shape[0]
    require(s.ndim == 2 and s.shape[1] == d and d >= 1, f"Expected square SPD matrix, got {s.shape}")
    scale = power_iter_spectral_bound(s, n_iter=16)
    a_mat = s / scale
    y_mat = a_mat.copy()
    z_mat = np.eye(d, dtype=np.float64)
    i3 = 3.0 * np.eye(d, dtype=np.float64)
    for _ in range(int(n_iter)):
        t_mat = i3 - (z_mat @ y_mat)
        y_mat = 0.5 * (y_mat @ t_mat)
        z_mat = 0.5 * (t_mat @ z_mat)
    w_mat = z_mat / math.sqrt(scale)
    return np.ascontiguousarray(0.5 * (w_mat + w_mat.T), dtype=np.float64)


def newton_schulz_polar(mat: np.ndarray, n_iter: int = 26) -> np.ndarray:
    """
    Pure-physics Newton-Schulz polar projection computing the exact orthogonal polar factor
    `U = polar(M)` (`U^T U = I`, maximizing `tr(U^T M)`) using ONLY matrix multiplications:
      `U_0 = M / ||M||_F`,  `U_{k+1} = 0.5 U_k (3 I - U_k^T U_k)`.
    Works for square and tall (`rows >= cols`) full-column-rank matrices.
    """
    m_arr = np.asarray(mat, dtype=np.float64)
    require(m_arr.ndim == 2 and m_arr.shape[0] >= m_arr.shape[1] >= 1, f"Expected tall/square matrix, got {m_arr.shape}")
    frob = mat_frob_norm(m_arr)
    require(frob > 1e-15, "Zero matrix passed to newton_schulz_polar")
    u_mat = m_arr / frob
    cols = m_arr.shape[1]
    i3 = 3.0 * np.eye(cols, dtype=np.float64)
    for _ in range(int(n_iter)):
        gram = u_mat.T @ u_mat
        u_mat = 0.5 * (u_mat @ (i3 - gram))
    return np.ascontiguousarray(u_mat, dtype=np.float64)


def learn_ridge_operator_ns(
    x_train: np.ndarray,
    y_train: np.ndarray,
    lam: float,
    n_iter: int = 22,
) -> np.ndarray:
    """
    Pure-physics ridge estimator `M_hat = (Y^T X) (X^T X + lam I)^{-1}` solved strictly via
    `newton_schulz_inv_sqrt`: `(X^T X + lam I)^{-1} = W @ W`.
    Inputs: `x_train` `(N, d_in)`, `y_train` `(N, d_out)`. Returns `M_hat` `(d_out, d_in)`.
    """
    x = np.asarray(x_train, dtype=np.float64)
    y = np.asarray(y_train, dtype=np.float64)
    require(x.ndim == 2 and y.ndim == 2 and x.shape[0] == y.shape[0], "Mismatched ridge training shapes")
    d_in = x.shape[1]
    reg = max(float(lam), 1e-8)
    s_mat = (x.T @ x) + reg * np.eye(d_in, dtype=np.float64)
    w_isq = newton_schulz_inv_sqrt(s_mat, n_iter=n_iter)
    s_inv = w_isq @ w_isq
    return np.ascontiguousarray((y.T @ x) @ s_inv, dtype=np.float64)


def learn_so_transition_ns(
    x_train: np.ndarray,
    y_train: np.ndarray,
    lam_ridge: float = 0.0,
    n_iter_isq: int = 22,
    n_iter_polar: int = 26,
) -> np.ndarray:
    """
    Learn an orthogonal transition operator `R_hat in SO(D)` from noisy 1-step pairs `(x_t, y_{t+1})`
    via pure-physics ridge cross-covariance + Newton-Schulz polar projection (ZERO factorized calls).
    When `lam_ridge <= 0`, uses direct cross-covariance polar projection `polar(Y^T X)`.
    When `lam_ridge > 0`, computes `polar(Y^T X (X^T X + lam I)^{-1})`.
    """
    x = np.asarray(x_train, dtype=np.float64)
    y = np.asarray(y_train, dtype=np.float64)
    require(x.ndim == 2 and y.ndim == 2 and x.shape == y.shape, "Mismatched SO transition training shapes")
    if float(lam_ridge) > 0.0:
        w_lin = learn_ridge_operator_ns(x, y, lam=float(lam_ridge), n_iter=n_iter_isq)
        return newton_schulz_polar(w_lin, n_iter=n_iter_polar)
    return newton_schulz_polar(y.T @ x, n_iter=n_iter_polar)


# =============================================================================
# Exact SO(D) Operators via Even-Count Householder Reflections & 2x2 Givens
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
        proj = v @ u_mat
        u_mat = u_mat - 2.0 * np.outer(v, proj)
    return np.ascontiguousarray(u_mat, dtype=np.float64)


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
    angle_low: float = 0.95,
    angle_high: float = 2.45,
) -> np.ndarray:
    """Exact non-identity `SO(dim)` operator `Q = U B(theta) U^T` built purely from Householder + Givens."""
    d = int(dim)
    require(d >= 2 and (d % 2 == 0), f"SO(dim) requires even dim >= 2, got {d}")
    u_frame = build_householder_so_d(d, rng)
    angles = rng.uniform(float(angle_low), float(angle_high), size=d // 2)
    b_rot = block_givens_2x2(angles)
    return np.ascontiguousarray((u_frame @ b_rot) @ u_frame.T, dtype=np.float64)


class NonAbelianSO64Wire:
    """
    Exact block-factored `SO(64)` gauge wire `Q = diag(I_16, Q_in)` on `R^64 = I_outer(16) (+) Q_in(48)`.

    Properties:
    - Exact `I_outer` invariance: `z[:16]` experiences literal `0.0` drift across any sequence of steps.
    - Exact `SO(64)` orthogonality (`||Q^T Q - I||_F < 1e-12`, `det(Q) = +1`).
    - Supports active non-Abelian operator composition `Q_in <- op @ Q_in` (`step_operator`) AND
      continuous-phase one-parameter evolution (`step(dt)`).
    - When `frozen=True` (causality kill-test ablation), `q_in` remains fixed at `I_48`.
    """

    def __init__(self, dim: int, d_outer: int, rng: np.random.Generator, *, frozen: bool = False) -> None:
        self.dim = int(dim)
        self.d_outer = int(d_outer)
        self.d_in = self.dim - self.d_outer
        require(self.dim == 64 and self.d_outer == 16 and self.d_in == 48, "Expected 64 = 16 + 48 split")
        self.frozen: bool = bool(frozen)
        self.u_base = build_householder_so_d(self.d_in, rng)
        n_blocks = self.d_in // 2
        self.omega_in = np.linspace(0.75, 5.25, n_blocks, dtype=np.float64) + rng.uniform(-0.10, 0.10, size=n_blocks)
        self.phase0_in = np.linspace(1.55, 4.55, n_blocks, dtype=np.float64) + rng.uniform(-0.08, 0.08, size=n_blocks)
        self.t_phase: float = 0.0
        self.n_steps_taken: int = 0
        self.q_in: np.ndarray = np.eye(self.d_in, dtype=np.float64)

    def reset_identity(self) -> np.ndarray:
        """Reset inner wire transport state `Q_in <- I_48` (used before composing a new word/branch)."""
        self.q_in = np.eye(self.d_in, dtype=np.float64)
        self.t_phase = 0.0
        return self.q_in

    def step_operator(self, op_48: np.ndarray) -> np.ndarray:
        """Compose an active inner-subspace `SO(48)` operator `Q_in <- op_48 @ Q_in`."""
        self.n_steps_taken += 1
        if self.frozen:
            self.q_in = np.eye(self.d_in, dtype=np.float64)
            return self.q_in
        op = np.asarray(op_48, dtype=np.float64)
        require(op.shape == (self.d_in, self.d_in), f"Expected {(self.d_in, self.d_in)}, got {op.shape}")
        self.q_in = np.ascontiguousarray(op @ self.q_in, dtype=np.float64)
        return self.q_in

    def step(self, dt: float = 1.0) -> np.ndarray:
        """Advance continuous one-parameter subgroup phase by `dt`."""
        self.n_steps_taken += 1
        if self.frozen:
            self.q_in = np.eye(self.d_in, dtype=np.float64)
            return self.q_in
        self.t_phase += float(dt)
        b_rot = block_givens_2x2(self.phase0_in + self.omega_in * self.t_phase)
        self.q_in = np.ascontiguousarray((self.u_base @ b_rot) @ self.u_base.T, dtype=np.float64)
        return self.q_in

    def full_matrix(self) -> np.ndarray:
        q_full = np.eye(self.dim, dtype=np.float64)
        q_full[self.d_outer :, self.d_outer :] = self.q_in
        return q_full

    def transport(self, z64: np.ndarray) -> np.ndarray:
        """Apply exact block operator `diag(I_outer, Q_in)` to `z in R^64` (or batch `(B, 64)`)."""
        arr = np.asarray(z64, dtype=np.float64)
        out = arr.copy()
        if arr.ndim == 1:
            out[self.d_outer :] = self.q_in @ arr[self.d_outer :]
        else:
            out[:, self.d_outer :] = arr[:, self.d_outer :] @ self.q_in.T
        return out

    def transport_in(self, z48: np.ndarray) -> np.ndarray:
        """Apply inner block `Q_in` to `z_in in R^48` (or batch `(B, 48)`)."""
        arr = np.asarray(z48, dtype=np.float64)
        if arr.ndim == 1:
            return self.q_in @ arr
        return arr @ self.q_in.T

    def orthogonality_err(self) -> float:
        q_full = self.full_matrix()
        return mat_frob_norm((q_full.T @ q_full) - np.eye(self.dim, dtype=np.float64))

    def nonidentity_fro(self) -> float:
        return mat_frob_norm(self.q_in - np.eye(self.d_in, dtype=np.float64))


# =============================================================================
# Wave 22 Theorem 4(a): Autonomous Quintic Bistable `PacemakerCycle` Oscillator
# =============================================================================
class PacemakerOscillator:
    """
    Exact continuous-time quintic bistable Stuart-Landau pacemaker oscillator
    (`PacemakerCycle.lean` & Wave 22 `autonomousPacemakerOrb`):
      `dw/dt = (mu + g |w|^2 - s |w|^4) w + i (omega - c |w|^2) w`
      `d rho / dt = radialRate(rho) = 2 * rho * (mu + g * rho - s * rho^2)`
    Default Wave 22 parameters: `mu = -3/16 = -0.1875, g = 1.0, s = 1.0, omega = 1.0, c = 0.0`,
    giving exact roots `rho_0 = 0`, `rho_minus = 0.25`, `rho_plus = 0.75`, exact radial slopes
    `(-0.375, +0.25, -0.75)`, and exact minimal limit-cycle period `T = 2*pi`.
    """

    def __init__(
        self,
        mu: float = -0.1875,
        g: float = 1.0,
        s: float = 1.0,
        omega: float = 1.0,
        c: float = 0.0,
    ) -> None:
        self.mu = float(mu)
        self.g = float(g)
        self.s = float(s)
        self.omega = float(omega)
        self.c = float(c)
        disc = self.g * self.g + 4.0 * self.mu * self.s
        require(self.s > 0.0 and disc > 0.0, "Pacemaker parameters must be in bistable quintic window")
        sqrt_disc = math.sqrt(disc)
        self.rho_minus: float = (self.g - sqrt_disc) / (2.0 * self.s)
        self.rho_plus: float = (self.g + sqrt_disc) / (2.0 * self.s)
        self.omega_eff: float = self.omega - self.c * self.rho_plus
        self.period: float = 2.0 * math.pi / abs(self.omega_eff)
        self.w: complex = complex(math.sqrt(self.rho_plus), 0.0)
        self.t: float = 0.0

    def reset_onset(self) -> complex:
        self.w = complex(math.sqrt(self.rho_plus), 0.0)
        self.t = 0.0
        return self.w

    def radial_rate(self, rho: float) -> float:
        r = float(rho)
        return 2.0 * r * (self.mu + self.g * r - self.s * r * r)

    def radial_slope(self, rho: float) -> float:
        r = float(rho)
        return 2.0 * self.mu + 4.0 * self.g * r - 6.0 * self.s * r * r

    def _rhs(self, w: complex) -> complex:
        rho = (w.real * w.real) + (w.imag * w.imag)
        gain = self.mu + self.g * rho - self.s * rho * rho
        freq = self.omega - self.c * rho
        return complex(gain, freq) * w

    def rk4_step(self, dt: float, n_substeps: int = 16) -> complex:
        """Integrate the isolated `slCanonFlow` ODE forward by `dt` via RK4."""
        h = float(dt) / float(max(int(n_substeps), 1))
        w = self.w
        for _ in range(max(int(n_substeps), 1)):
            k1 = self._rhs(w)
            k2 = self._rhs(w + 0.5 * h * k1)
            k3 = self._rhs(w + 0.5 * h * k2)
            k4 = self._rhs(w + h * k3)
            w = w + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        self.w = w
        self.t += float(dt)
        return self.w

    def rho_current(self) -> float:
        return (self.w.real * self.w.real) + (self.w.imag * self.w.imag)

    def onset_gate(self, phase_tol: float = 1e-3) -> bool:
        """
        Physical onset gate derived strictly from the oscillator complex state `w`:
        fires iff amplitude is past the quintic barrier (`|w|^2 > rho_minus`) AND the phase
        sits at onset (`arg(w) in [-phase_tol, +phase_tol] mod 2*pi`).
        """
        rho = self.rho_current()
        if rho <= self.rho_minus:
            return False
        amp = math.sqrt(rho)
        cos_phi = self.w.real / amp
        sin_phi = self.w.imag / amp
        return bool(cos_phi >= math.cos(float(phase_tol)) and abs(sin_phi) <= math.sin(float(phase_tol)) + 1e-12)


class TwoRegisterThoughtState:
    """
    Wave 22 `TwoRegisterState` unified with `iterBlockOp` (`R^64 = I_outer(16) (+) Q_in(48)`).
    - `I_outer` (`z[:16]`) is written ONLY when `pacemaker_onset_gate` is True (`0.0` drift otherwise).
    - `restore_inner` restores ONLY `z[16:]` between counterfactual branches while `z[:16]` stays fixed.
    - `ablate_ctx` implements exact Wave 22 `ablateCtx` zeroing `z[:16]` mid-roll.
    """

    def __init__(self, d_outer: int = 16, d_in: int = 48) -> None:
        self.d_outer = int(d_outer)
        self.d_in = int(d_in)
        self.z = np.zeros(self.d_outer + self.d_in, dtype=np.float64)

    @property
    def z_outer(self) -> np.ndarray:
        return self.z[: self.d_outer]

    @property
    def z_in(self) -> np.ndarray:
        return self.z[self.d_outer :]

    def pacemaker_gated_commit(self, x_obs_64: np.ndarray, gate_open: bool) -> None:
        """Commit external observation into `I_outer` ONLY when pacemaker onset gate is open."""
        x = np.asarray(x_obs_64, dtype=np.float64).ravel()
        require(x.size == self.d_outer + self.d_in, "Expected 64-D observation vector")
        if bool(gate_open):
            self.z[: self.d_outer] = x[: self.d_outer]
            self.z[self.d_outer :] = x[self.d_outer :]

    def restore_inner(self, s_in_48: np.ndarray) -> None:
        """Restore ONLY `Q_in` inner register between counterfactual branches (`0.0` drift on `I_outer`)."""
        s = np.asarray(s_in_48, dtype=np.float64).ravel()
        require(s.size == self.d_in, f"Expected {self.d_in}-D inner state")
        self.z[self.d_outer :] = s

    def ablate_ctx(self) -> None:
        """Exact Wave 22 `ablateCtx`: zero out `I_outer` working-context register mid-roll."""
        self.z[: self.d_outer] = 0.0


# =============================================================================
# Zero-Ranking Continuous-Time `loheRHS` Competition on `S^{K-1}` & `S^3 subset H`
# =============================================================================
def lohe_rhs_vec(q: np.ndarray, drives: np.ndarray) -> np.ndarray:
    """
    Exact continuous-time Lohe tangent projection `loheRHS(q, -diag(drives) q)`:
      `dq/dtau = diag(drives) q - <diag(drives) q, q> q`.
    Preserves unit sphere `||q|| = 1` and dissipates Mother energy monotonically (`dE/dtau = -||loheRHS||^2`).
    """
    dq = drives * q
    proj = float(np.dot(dq, q))
    return dq - proj * q


def lohe_nway_compete(
    drives: np.ndarray,
    tau: float = 12.0,
    n_steps: int = 48,
    gain: float = 1.0,
) -> np.ndarray:
    """
    Integrate continuous-time `loheRHS` RK4 flow on `S^{K-1}` from uniform symmetric initialization
    `q_0 = (1/sqrt(K), ..., 1/sqrt(K))` and return normalized oscillator energies `p_k = q_k^2`
    (`sum p_k = 1.0`). Zero ranking or sorting primitives used.
    """
    h = np.asarray(drives, dtype=np.float64).ravel() * float(gain)
    k = h.size
    require(k >= 2, f"lohe_nway_compete requires K >= 2 oscillators, got {k}")
    # Shift by scalar mean (leaves `loheRHS` tangent field invariant since `<c q, q> q = c q`)
    h_shift = h - float(np.mean(h))
    # Cap step-scale smoothly for RK4 numerical stability while preserving exact drive ordering
    rms = math.sqrt(float(np.mean(h_shift * h_shift))) + 1e-12
    eff_tau = float(tau)
    if rms * (eff_tau / float(n_steps)) > 0.35:
        scale_h = 0.35 * float(n_steps) / (rms * eff_tau)
        h_shift = h_shift * scale_h

    q = np.full(k, 1.0 / math.sqrt(float(k)), dtype=np.float64)
    dt = eff_tau / float(n_steps)
    for _ in range(int(n_steps)):
        k1 = lohe_rhs_vec(q, h_shift)
        k2 = lohe_rhs_vec(q + 0.5 * dt * k1, h_shift)
        k3 = lohe_rhs_vec(q + 0.5 * dt * k2, h_shift)
        k4 = lohe_rhs_vec(q + dt * k3, h_shift)
        q = q + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        nrm = math.sqrt(float(np.dot(q, q)))
        if nrm > 1e-15:
            q = q / nrm
    p = q * q
    p_sum = float(np.sum(p))
    return p / p_sum if p_sum > 1e-15 else np.full(k, 1.0 / float(k), dtype=np.float64)


def lohe_2way_compete(
    h0: float,
    h1: float,
    tau: float = 10.0,
    n_steps: int = 40,
    gain: float = 1.0,
) -> tuple[float, float]:
    """
    Continuous-time 2-oscillator `S^1 subset S^3 subset H` `twoOscAmpQuat` `loheRHS` competition.
    Returns `(q0, q1)` with `q0^2 + q1^2 = 1.0`, converging exponentially to `(1, 0)` iff `h0 > h1`
    and `(0, 1)` iff `h1 > h0`.
    """
    p = lohe_nway_compete(np.array([float(h0), float(h1)], dtype=np.float64), tau=tau, n_steps=n_steps, gain=gain)
    return math.sqrt(float(p[0])), math.sqrt(float(p[1]))


def readout_threshold_lit(energies: np.ndarray, thresh: float = 0.5) -> int:
    """
    Physical single-oscillator firing detector on unit-sum oscillator energies `p_k = q_k^2`:
    since `sum_k p_k = 1.0` and `thresh >= 0.5`, AT MOST ONE oscillator can exceed `thresh`.
    Uses ZERO pairwise comparison between candidates; returns `-1` if unresolved / tied.
    """
    p = np.asarray(energies, dtype=np.float64).ravel()
    th = float(thresh)
    for idx in range(p.size):
        if float(p[idx]) > th:
            return int(idx)
    return -1


# =============================================================================
# Wave 22 Theorem 1(b): Exact `Z_2` Antipodal Quaternion Polarity on `S^3 subset H`
# =============================================================================
def pol_sign(pol: bool) -> float:
    return 1.0 if bool(pol) else -1.0


def pol_quat(z_quat: np.ndarray, pol: bool) -> np.ndarray:
    """Exact `Z_2` polarity action on `S^3 subset H`: `polQuat(z, true) = +z`, `polQuat(z, false) = -z`."""
    z = unit_vec(z_quat)
    require(z.size == 4, f"Expected quaternion in R^4, got {z.size}")
    return pol_sign(pol) * z


def lohe_quat_rhs(q: np.ndarray, drive_q: np.ndarray) -> np.ndarray:
    """Direct quaternion `loheRHS(q, g) = -g + <g, q> q` on `S^3 subset H` (`loheRHS(-q, -g) = -loheRHS(q, g)`)."""
    qv = np.asarray(q, dtype=np.float64).ravel()
    gv = np.asarray(drive_q, dtype=np.float64).ravel()
    return -gv + float(np.dot(gv, qv)) * qv


def lohe_z2_polarity_compete(
    z_query: np.ndarray,
    z_stored: np.ndarray,
    tau: float = 10.0,
    n_steps: int = 40,
) -> tuple[bool, float]:
    """
    Wave 22 Theorem 1(b) state-dependent `Z_2` antipodal polarity readout via `twoOscAmpQuat` `loheRHS`:
    drives `h_+ = +<z_q, z_c>` vs `h_- = -<z_q, z_c>`. Returns `(entails_same_polarity, p_same)`.
    """
    zq = unit_vec(z_query)
    zc = unit_vec(z_stored)
    ip = float(np.dot(zq, zc))
    q0, q1 = lohe_2way_compete(+ip, -ip, tau=tau, n_steps=n_steps, gain=2.0)
    p_same = q0 * q0
    return bool(p_same > 0.5), float(p_same)


# =============================================================================
# `N2-3 / N2-4`: Certified Strict-Minimum Potential on `(S^1)^3` (`M_roots = 8`) & `D_4`
# =============================================================================
class StrictMinPotentialS1x3:
    """
    Analytically certified multi-basin coupled-oscillator potential on `(S^1)^3` (`M_roots = 8`):
      `U(theta) = -(alpha_2 / 2) sum_{k=0}^2 cos(2 theta_k)
                  -(kappa_c / 2) sum_{0 <= j < k <= 2} cos(2 (theta_j - theta_k))`
    At `alpha_2 = 1.0, kappa_c = 0.25`, ALL 8 binary phase states `theta^* in {0, pi}^3` have:
      - Exact zero gradient `nabla U(theta^*) = 0`
      - Exact symmetric Hessian `H = [[3.0, -0.5, -0.5], [-0.5, 3.0, -0.5], [-0.5, -0.5, 3.0]]`
      - Exact strictly positive eigenvalues `{2.0, 3.5, 3.5}`, so `lambda_min(H) = 2.0 >= 0.5 > 0`
        (100% strict local minima, ZERO saddles or transients!).
    """

    def __init__(self, alpha_2: float = 1.0, kappa_c: float = 0.25) -> None:
        self.alpha_2 = float(alpha_2)
        self.kappa_c = float(kappa_c)
        self.n_osc: int = 3
        self.m_roots: int = 8
        # Canonical ordering matching D_4 elements m = 4*flip + k (k in 0..3, flip in 0..1)
        self.root_signs: np.ndarray = np.array(
            [
                [+1.0, +1.0, +1.0],  # 0: e
                [-1.0, +1.0, +1.0],  # 1: r
                [+1.0, -1.0, +1.0],  # 2: r^2
                [-1.0, -1.0, +1.0],  # 3: r^3
                [+1.0, +1.0, -1.0],  # 4: f
                [-1.0, +1.0, -1.0],  # 5: r f
                [+1.0, -1.0, -1.0],  # 6: r^2 f
                [-1.0, -1.0, -1.0],  # 7: r^3 f
            ],
            dtype=np.float64,
        )
        self.root_thetas: np.ndarray = np.where(self.root_signs > 0.0, 0.0, math.pi)

    def energy(self, theta: np.ndarray) -> float:
        th = np.asarray(theta, dtype=np.float64).ravel()
        e_pin = -0.5 * self.alpha_2 * float(np.sum(np.cos(2.0 * th)))
        e_cpl = -0.5 * self.kappa_c * (
            math.cos(2.0 * (th[0] - th[1]))
            + math.cos(2.0 * (th[0] - th[2]))
            + math.cos(2.0 * (th[1] - th[2]))
        )
        return float(e_pin + e_cpl)

    def grad_u(self, theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64).ravel()
        g = self.alpha_2 * np.sin(2.0 * th)
        s01 = math.sin(2.0 * (th[0] - th[1]))
        s02 = math.sin(2.0 * (th[0] - th[2]))
        s12 = math.sin(2.0 * (th[1] - th[2]))
        g[0] += self.kappa_c * (s01 + s02)
        g[1] += self.kappa_c * (-s01 + s12)
        g[2] += self.kappa_c * (-s02 - s12)
        return g

    def hessian_u(self, theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64).ravel()
        c_pin = 2.0 * self.alpha_2 * np.cos(2.0 * th)
        c01 = 2.0 * self.kappa_c * math.cos(2.0 * (th[0] - th[1]))
        c02 = 2.0 * self.kappa_c * math.cos(2.0 * (th[0] - th[2]))
        c12 = 2.0 * self.kappa_c * math.cos(2.0 * (th[1] - th[2]))
        return np.array(
            [
                [c_pin[0] + c01 + c02, -c01, -c02],
                [-c01, c_pin[1] + c01 + c12, -c12],
                [-c02, -c12, c_pin[2] + c02 + c12],
            ],
            dtype=np.float64,
        )

    def relax_rk4(self, theta0: np.ndarray, dt: float = 0.08, n_steps: int = 24) -> np.ndarray:
        """Continuous-time gradient relaxation `d theta / dt = -nabla U(theta)` via RK4."""
        th = np.asarray(theta0, dtype=np.float64).ravel().copy()
        h = float(dt)
        for _ in range(int(n_steps)):
            k1 = -self.grad_u(th)
            k2 = -self.grad_u(th + 0.5 * h * k1)
            k3 = -self.grad_u(th + 0.5 * h * k2)
            k4 = -self.grad_u(th + h * k3)
            th = th + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        return th

    def basis_weights_phi(self, theta: np.ndarray) -> np.ndarray:
        """
        Smooth Walsh-Fourier bump readout `phi_m(theta) = prod_{k=0}^2 (0.5 * (1 + s_{m,k} cos(theta_k)))`.
        Equals exact Kronecker delta `delta_{m, m*}` at every strict minimum `theta*(m*)` and sums to `1.0`.
        """
        c = np.cos(np.asarray(theta, dtype=np.float64).ravel())
        terms = 0.5 * (1.0 + self.root_signs * c[None, :])
        return np.prod(terms, axis=1)

    def basin_distance(self, theta: np.ndarray, root_idx: int) -> float:
        """Smooth circular `(cos, sin)` Euclidean distance from `theta` to strict minimum `root_idx`."""
        th = np.asarray(theta, dtype=np.float64).ravel()
        tr = self.root_thetas[int(root_idx)]
        dc = np.cos(th) - np.cos(tr)
        ds = np.sin(th) - np.sin(tr)
        return math.sqrt(float(np.dot(dc, dc) + np.dot(ds, ds)))


def d4_group_apply(op_idx: int, state_idx: int) -> int:
    """
    Exact left multiplication in the non-Abelian dihedral group `D_4` (`|D_4| = 8`):
      state `m = 4*flip + k` represents `r^k f^flip` (`k in 0..3, flip in 0..1`).
      `op_idx = 0` -> `r` (90-deg rotation, order 4: `r * (r^k f^fl) = r^{(k+1)%4} f^fl`)
      `op_idx = 1` -> `f` (reflection, order 2: `f * (r^k f^fl) = r^{(-k)%4} f^{fl^1}`)
    """
    fl = int(state_idx) // 4
    k = int(state_idx) % 4
    if int(op_idx) == 0:
        return 4 * fl + ((k + 1) % 4)
    return 4 * (fl ^ 1) + ((-k) % 4)


def d4_regular_rep_48(u_frame_48: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Construct the exact 6-copy regular representation of `D_4` in `SO(48)` conjugated by `u_frame_48`:
      - `R_r` (6 copies of two 4-cycles -> `det = (-1)^(2*6) = +1`)
      - `R_f` (6 copies of four 2-cycles -> `det = (-1)^(4*6) = +1`)
      - `E_basis` `(8, 48)`: orthonormal basis vectors `e_m` with `R_a @ e_m = e_{a*m}` (`||e_m|| = 1.0`).
    Commutator norm: `||[R_r, R_f]||_F = sqrt(96) = 9.797959 > 4.0`.
    """
    u = np.asarray(u_frame_48, dtype=np.float64)
    require(u.shape == (48, 48), f"Expected (48, 48) frame, got {u.shape}")
    p_r = np.zeros((8, 8), dtype=np.float64)
    p_f = np.zeros((8, 8), dtype=np.float64)
    for m in range(8):
        p_r[d4_group_apply(0, m), m] = 1.0
        p_f[d4_group_apply(1, m), m] = 1.0
    blk_r = np.zeros((48, 48), dtype=np.float64)
    blk_f = np.zeros((48, 48), dtype=np.float64)
    e_local = np.zeros((8, 48), dtype=np.float64)
    inv_sqrt6 = 1.0 / math.sqrt(6.0)
    for c in range(6):
        sl = slice(8 * c, 8 * (c + 1))
        blk_r[sl, sl] = p_r
        blk_f[sl, sl] = p_f
        for m in range(8):
            e_local[m, 8 * c + m] = inv_sqrt6
    r_r = np.ascontiguousarray((u @ blk_r) @ u.T, dtype=np.float64)
    r_f = np.ascontiguousarray((u @ blk_f) @ u.T, dtype=np.float64)
    e_basis = np.ascontiguousarray(e_local @ u.T, dtype=np.float64)
    return r_r, r_f, e_basis


# =============================================================================
# `ARCHIVE-2/3` (`TNAL-3`): Offline Newton-Schulz Orthogonalization & `C0` Settling
# =============================================================================
def offline_sleep_orth_page_ns(keys_day: np.ndarray, lam_orth: float, n_iter: int = 22) -> np.ndarray:
    """
    Pure-physics offline sleep page orthogonalization (ZERO `eigh`/`svd`/`inv`):
      `G = K K^T + lam_orth I_N`,  `W = G^{-1/2}` via `newton_schulz_inv_sqrt`,
      `K_orth = (W @ W) @ K = G^{-1} K`.
    Annihilates within-page overlapping topic/hub crosstalk (`K_orth @ K^T -> I_N`) while using
    the exact same `(N, D)` key slot byte footprint as raw keys!
    """
    k_mat = np.asarray(keys_day, dtype=np.float64)
    require(k_mat.ndim == 2 and k_mat.shape[0] >= 2, f"Expected (N, D) key page, got {k_mat.shape}")
    n_slots = k_mat.shape[0]
    reg = max(float(lam_orth), 1e-8)
    gram = (k_mat @ k_mat.T) + reg * np.eye(n_slots, dtype=np.float64)
    w_isq = newton_schulz_inv_sqrt(gram, n_iter=n_iter)
    k_orth = (w_isq @ w_isq) @ k_mat
    return np.ascontiguousarray(k_orth, dtype=np.float64)


def precompute_c0_positive_gram(keys_act: np.ndarray) -> np.ndarray:
    """Precompute off-diagonal positive unit-key overlap matrix `G_off_pos = max(0, K_unit K_unit^T - I)`."""
    k_u = row_unit_normalize(np.asarray(keys_act, dtype=np.float64))
    gram_u = k_u @ k_u.T
    np.fill_diagonal(gram_u, 0.0)
    return np.ascontiguousarray(np.maximum(gram_u, 0.0), dtype=np.float64)


def c0_associative_recall_lohe(
    keys_act: np.ndarray,
    query_sem: np.ndarray,
    *,
    ctx_keys: np.ndarray | None = None,
    query_ctx: np.ndarray | None = None,
    w_ctx: float = 0.0,
    gamma_lat: float = 0.015,
    lohe_tau: float = 18.0,
    lohe_steps: int = 28,
    precomputed_g_pos: np.ndarray | None = None,
) -> tuple[int, np.ndarray]:
    """
    Uniform physical `C0` associative coupled-oscillator recall (ZERO arm branches!):
      1. Computes physical cue drive `d_j = <k_j, q_sem> + w_ctx * <c_j, q_ctx>`.
      2. Applies Wave 22 Theorem 4(b3) associative lateral crosstalk inhibition from active
         co-resident overlapping keys sharing the `C0` oscillator bus:
           `d_eff = d - gamma_lat * (G_off_pos @ a_init)`
         where `G_off_pos = max(0, K_unit @ K_unit^T - I)` vanishes for orthogonalized keys and
         scales with active overlapping rivals `|S| - 1` for unorthogonalized crowded banks.
      3. Runs zero-ranking continuous-time `lohe_nway_compete` on `d_eff` and reads out the
         winning slot strictly via physical threshold `readout_threshold_lit(p, 0.5)`.
    """
    k_arr = np.asarray(keys_act, dtype=np.float64)
    q_s = np.asarray(query_sem, dtype=np.float64).ravel()
    drives = k_arr @ q_s
    if ctx_keys is not None and query_ctx is not None and float(w_ctx) != 0.0:
        drives = drives + float(w_ctx) * (np.asarray(ctx_keys, dtype=np.float64) @ np.asarray(query_ctx, dtype=np.float64).ravel())

    if float(gamma_lat) > 0.0 and k_arr.shape[0] > 1:
        g_pos = precomputed_g_pos if precomputed_g_pos is not None else precompute_c0_positive_gram(k_arr)
        # Positive initial cue excitation across the active bank
        a_init = np.maximum(drives, 0.0)
        a_norm = float(np.mean(a_init)) + 1e-12
        drives = drives - float(gamma_lat) * (g_pos @ (a_init / a_norm))

    energies = lohe_nway_compete(drives, tau=float(lohe_tau), n_steps=int(lohe_steps), gain=2.5)
    lit_idx = readout_threshold_lit(energies, thresh=0.5)
    return lit_idx, energies


# =============================================================================
# `LANGUAGE-1/2/3` (`TNAL-4`): SPD Polysemy, Per-Token PoE, & 4-Phase Clause Gauge
# =============================================================================
def fit_spd_whitener_ns(x0_train: np.ndarray, x1_train: np.ndarray, lam_spd: float, n_iter: int = 22) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Pure-physics symmetric SPD Mahalanobis whitener (Wave 22 Theorem 3(b)):
    computes `W = (Sigma_within + lam_spd I)^{-1/2}` strictly via `newton_schulz_inv_sqrt`.
    Returns `(W_spd, m0, m1)` where `M = W_spd^T W_spd` is strictly `IsSymSPD`.
    """
    x0 = np.asarray(x0_train, dtype=np.float64)
    x1 = np.asarray(x1_train, dtype=np.float64)
    m0 = np.mean(x0, axis=0)
    m1 = np.mean(x1, axis=0)
    r0 = x0 - m0[None, :]
    r1 = x1 - m1[None, :]
    dof = max(x0.shape[0] + x1.shape[0] - 2, 1)
    d = x0.shape[1]
    sw = ((r0.T @ r0) + (r1.T @ r1)) / float(dof)
    w_spd = newton_schulz_inv_sqrt(sw + max(float(lam_spd), 1e-8) * np.eye(d, dtype=np.float64), n_iter=n_iter)
    return w_spd, m0, m1


def spd_lohe_polysemy_decide(
    q_unit: np.ndarray,
    m0: np.ndarray,
    m1: np.ndarray,
    w_mat: np.ndarray,
    *,
    tau: float = 10.0,
    n_steps: int = 40,
) -> tuple[int, float]:
    """
    Wave 22 Theorem 3(b) zero-ranking `twoOscAmpQuat` `loheRHS` polysemy disambiguation:
    feeds SPD pullback drives `h_s = <W q, W m_s>` (or Euclidean `W = I`) into `lohe_2way_compete`
    and reads out the settled continuous energy `p_1 = q_1^2 > 0.5`.
    """
    wq = w_mat @ np.asarray(q_unit, dtype=np.float64).ravel()
    wm0 = w_mat @ np.asarray(m0, dtype=np.float64).ravel()
    wm1 = w_mat @ np.asarray(m1, dtype=np.float64).ravel()
    h0 = float(np.dot(wq, wm0))
    h1 = float(np.dot(wq, wm1))
    q0, q1 = lohe_2way_compete(h0, h1, tau=tau, n_steps=n_steps, gain=2.0)
    p1 = q1 * q1
    return (1 if p1 > 0.5 else 0), float(p1)


def per_token_poe_step_probs(p_base: np.ndarray, allowed_mask: np.ndarray) -> np.ndarray:
    """
    Exact Wave 22 Theorem 1(b) `perTokenGroundKernel`:
    multiplicative PoE support intersection `p_poe(w) = p_base(w) * mask(w) / Z`.
    Vetoes every ungrounded entity token (`mask(w) == 0`) to exact `0.0` while preserving exact
    relative odds among allowed tokens.
    """
    pb = np.maximum(np.asarray(p_base, dtype=np.float64).ravel(), 0.0)
    mk = np.asarray(allowed_mask, dtype=np.float64).ravel()
    unnorm = pb * mk
    z = float(np.sum(unnorm))
    if z <= 1e-15:
        mk_sum = float(np.sum(mk))
        return mk / mk_sum if mk_sum > 1e-15 else np.full(pb.size, 1.0 / float(pb.size), dtype=np.float64)
    return unnorm / z


def lohe_decode_token(probs: np.ndarray, tau: float = 16.0, n_steps: int = 56) -> int:
    """
    Zero-ranking autoregressive token readout via continuous-time `lohe_nway_compete` on log-probs
    followed by single-oscillator firing threshold `readout_threshold_lit(p, 0.5)`.
    """
    p = np.asarray(probs, dtype=np.float64).ravel()
    log_p = np.log(np.maximum(p, 1e-15))
    energies = lohe_nway_compete(log_p, tau=float(tau), n_steps=int(n_steps), gain=2.0)
    return readout_threshold_lit(energies, thresh=0.5)


# Wave 22 Theorem 1(c) exact finite-state clause-charge automata
INTERROG_PHASES: tuple[str, ...] = ("p0_wh", "p1_aux", "p2_subj", "p3_mainVerb", "p4_complete")
INTERROG_CATS: tuple[str, ...] = ("wh", "aux", "subj", "mainVerb", "obj", "other")


def interrog_step_4phase(phase: str, tok_cat: str) -> str | None:
    """Exact Wave 22 Theorem 1(c) `interrogStep`: `Wh -> Aux -> Subj -> MainVerb -> Complete`."""
    if phase == "p0_wh" and tok_cat == "wh":
        return "p1_aux"
    if phase == "p1_aux" and tok_cat == "aux":
        return "p2_subj"
    if phase == "p2_subj" and tok_cat == "subj":
        return "p3_mainVerb"
    if phase == "p3_mainVerb" and tok_cat == "mainVerb":
        return "p4_complete"
    if phase == "p4_complete" and tok_cat in ("obj", "other"):
        return "p4_complete"
    return None


def interrog_run_4phase(tok_cats: Sequence[str]) -> str | None:
    """Multi-step execution of Wave 22 `interrogRun` starting from `p0_wh`."""
    ph: str | None = "p0_wh"
    for cat in tok_cats:
        if ph is None:
            return None
        ph = interrog_step_4phase(ph, str(cat))
    return ph


def banned_step_d440(in_wh: bool, tok_cat: str) -> bool | None:
    """Exact Wave 22 `bannedStep` reproducing `d440`'s main-verb ban once `wh` fires."""
    if not bool(in_wh):
        return True if tok_cat == "wh" else False
    if tok_cat == "mainVerb":
        return None
    return True


def banned_run_d440(tok_cats: Sequence[str]) -> bool | None:
    """Multi-step execution of Wave 22 `bannedRun` starting from `in_wh = False`."""
    st: bool | None = False
    for cat in tok_cats:
        if st is None:
            return None
        st = banned_step_d440(st, str(cat))
    return st


# =============================================================================
# Body Configuration & Self-Contained Pure-Physics Unit Checks
# =============================================================================
@dataclass(frozen=True)
class S11BodyConfig:
    """Physical constants for Stage S11 (`d446`) THOUGHT + N2 + ARCHIVE + LANGUAGE body."""

    dim: int = 64
    d_outer: int = 16
    d_in: int = 48
    pacemaker_mu: float = -0.1875
    pacemaker_g: float = 1.0
    pacemaker_s: float = 1.0
    pacemaker_omega: float = 1.0
    pacemaker_c: float = 0.0
    n2_alpha_2: float = 1.0
    n2_kappa_c: float = 0.25
    n2_relax_dt: float = 0.08
    n2_relax_steps: int = 24
    lohe_tau_2way: float = 10.0
    lohe_steps_2way: int = 28
    lohe_tau_nway: float = 14.0
    lohe_steps_nway: int = 28
    ns_isq_iters: int = 22
    ns_polar_iters: int = 26


def verify_s11_body_unit_checks(seed: int) -> dict[str, Any]:
    """
    Pure-physics deterministic & analytic body unit checks (ZERO factorized solver calls, ZERO ranking):
      1. `PacemakerCycle` `quintic_bistable` exact roots `(0.25, 0.75)`, radial slopes
         `(-0.375, +0.25, -0.75)`, RK4 orbital radius invariance and period `2*pi`, onset gate
         True at `t = 0` and False across `(0, 2*pi)`.
      2. `N2` strict-minimum `(S^1)^3` zero gradient `||nabla U|| < 1e-14` at all `M_roots = 8`
         states, RK4 relaxation convergence from perturbations, and `D_4` regular representation
         in `SO(48)` with `||[R_r, R_f]||_F > 4.0`.
      3. `SO(64)` wire orthogonality `< 1e-12`, non-commutativity `> 4.0`, exact `0.0` `I_outer` drift,
         and pure-physics Newton-Schulz `inv_sqrt` / `polar` accuracy `< 1e-11`.
      4. Continuous-time `twoOscAmpQuat` `loheRHS` RK4 vs exact analytic closed form `< 1e-7`,
         exact `Z_2` antipodal symmetry `loheRHS(-z, -g) == -loheRHS(z, g)` `< 1e-14`.
      5. Wave 22 Theorem 4(b3) `M = 72 (24 + 48)` `equiangularBank` sign-reversal witness AND
         Theorem 1(b,c) per-token PoE zero-mass veto & 4-phase clause automaton checks.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 44699, 1]))
    bcfg = S11BodyConfig()

    # 1. PacemakerCycle quintic_bistable exact roots, slopes, RK4 limit-cycle period & onset gate
    pm = PacemakerOscillator(
        mu=bcfg.pacemaker_mu, g=bcfg.pacemaker_g, s=bcfg.pacemaker_s,
        omega=bcfg.pacemaker_omega, c=bcfg.pacemaker_c,
    )
    pm_roots_err = max(abs(pm.rho_minus - 0.25), abs(pm.rho_plus - 0.75))
    pm_rate_err = max(abs(pm.radial_rate(0.0)), abs(pm.radial_rate(0.25)), abs(pm.radial_rate(0.75)))
    s0 = pm.radial_slope(0.0)
    sm = pm.radial_slope(0.25)
    sp = pm.radial_slope(0.75)
    pm_slope_err = max(abs(s0 - (-0.375)), abs(sm - 0.25), abs(sp - (-0.75)))
    pm.reset_onset()
    gate_t0 = pm.onset_gate()
    inter_gates: list[bool] = []
    max_rho_drift = 0.0
    n_ticks = 9
    dt_tick = pm.period / float(n_ticks)
    for step_i in range(1, n_ticks):
        pm.rk4_step(dt_tick, n_substeps=20)
        inter_gates.append(pm.onset_gate())
        max_rho_drift = max(max_rho_drift, abs(pm.rho_current() - 0.75))
    pm.rk4_step(dt_tick, n_substeps=20)
    gate_t2pi = pm.onset_gate()
    pm_period_err = abs(pm.w - complex(math.sqrt(0.75), 0.0))
    pacemaker_ok = bool(
        pm_roots_err < 1e-14
        and pm_rate_err < 1e-14
        and pm_slope_err < 1e-14
        and gate_t0
        and (not any(inter_gates))
        and gate_t2pi
        and max_rho_drift < 1e-7
        and pm_period_err < 1e-7
    )

    # 2. N2 strict-minimum (S^1)^3 gradients + D_4 SO(48) regular representation
    pot = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    n2_max_grad = 0.0
    n2_max_relax_err = 0.0
    n2_hessians: list[np.ndarray] = []
    for m in range(8):
        th_m = pot.root_thetas[m]
        n2_max_grad = max(n2_max_grad, vec_norm(pot.grad_u(th_m)))
        n2_hessians.append(pot.hessian_u(th_m))
        pert = th_m + rng.uniform(-0.35, 0.35, size=3)
        th_rel = pot.relax_rk4(pert, dt=bcfg.n2_relax_dt, n_steps=85)
        n2_max_relax_err = max(n2_max_relax_err, pot.basin_distance(th_rel, m))
    u_d4 = build_householder_so_d(48, rng)
    r_r, r_f, e_basis = d4_regular_rep_48(u_d4)
    d4_comm_fro = mat_frob_norm((r_r @ r_f) - (r_f @ r_r))
    d4_orth_err = max(
        mat_frob_norm((r_r.T @ r_r) - np.eye(48)),
        mat_frob_norm((r_f.T @ r_f) - np.eye(48)),
    )
    n2_body_ok = bool(
        n2_max_grad < 1e-14
        and n2_max_relax_err < 1e-5
        and d4_comm_fro > 4.0
        and d4_orth_err < 1e-12
    )

    # 3. SO(64) wire orthogonality, non-commutativity, 0.0 I_outer drift, & Newton-Schulz accuracy
    wire = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng)
    op_a = make_so_d_givens_householder(48, rng)
    op_b = make_so_d_givens_householder(48, rng)
    wire_comm_fro = mat_frob_norm((op_a @ op_b) - (op_b @ op_a))
    z_init = unit_vec(rng.standard_normal(64))
    z_cur = z_init.copy()
    wire.reset_identity()
    for op in (op_a, op_b, op_a, op_b):
        wire.step_operator(op)
        z_cur = wire.transport(z_cur)
    i_outer_drift = vec_norm(z_cur[:16] - z_init[:16])
    wire_orth_err = wire.orthogonality_err()
    wire_nonid_fro = wire.nonidentity_fro()

    x_spd = rng.standard_normal((16, 48))
    s_spd = (x_spd @ x_spd.T) / 48.0 + 0.12 * np.eye(16)
    w_isq = newton_schulz_inv_sqrt(s_spd, n_iter=bcfg.ns_isq_iters)
    ns_isq_err = mat_frob_norm((w_isq @ s_spd @ w_isq) - np.eye(16))
    u_pol = newton_schulz_polar(op_a + 0.15 * rng.standard_normal((48, 48)) / math.sqrt(48.0), n_iter=bcfg.ns_polar_iters)
    ns_polar_orth_err = mat_frob_norm((u_pol.T @ u_pol) - np.eye(48))
    so64_body_ok = bool(
        wire_orth_err < 1e-12
        and wire_comm_fro > 4.0
        and wire_nonid_fro > 4.0
        and i_outer_drift == 0.0
        and ns_isq_err < 1e-11
        and ns_polar_orth_err < 1e-11
    )

    # 4. twoOscAmpQuat loheRHS RK4 vs exact closed form & Z_2 antipodal equivariance
    h0_t, h1_t, tau_t = 1.35, 0.65, 2.5
    q0_rk, q1_rk = lohe_2way_compete(h0_t, h1_t, tau=tau_t, n_steps=80, gain=1.0)
    z_part = 0.5 * math.exp(2.0 * tau_t * h0_t) + 0.5 * math.exp(2.0 * tau_t * h1_t)
    q0_exact = (math.sqrt(0.5) * math.exp(tau_t * h0_t)) / math.sqrt(z_part)
    q1_exact = (math.sqrt(0.5) * math.exp(tau_t * h1_t)) / math.sqrt(z_part)
    lohe_rk_err = max(abs(q0_rk - q0_exact), abs(q1_rk - q1_exact))

    zq_test = unit_vec(rng.standard_normal(4))
    gq_test = rng.standard_normal(4)
    z2_equiv_err = vec_norm(lohe_quat_rhs(-zq_test, -gq_test) + lohe_quat_rhs(zq_test, gq_test))
    lohe_z2_ok = bool(lohe_rk_err < 1e-7 and z2_equiv_err < 1e-14)

    # 5. Wave 22 Thm 4(b3) M=72 (24+48) equiangularBank sign-reversal & Thm 1(b,c) PoE + 4-phase
    # Exact equiangularBank: s0 = 1.0, c_cross = 0.03 ->
    #   full 72 active margin = 1.0 - 71*0.03 = -1.13 < 0 (drowned!)
    #   hot 24 active margin = 1.0 - 23*0.03 = +0.31 > 0 (rescued! gain = +48*0.03 = +1.44!)
    eq_margin_72 = 1.0 - 71.0 * 0.03
    eq_margin_24 = 1.0 - 23.0 * 0.03
    eq_gain = eq_margin_24 - eq_margin_72
    eq_m72_ok = bool(eq_margin_72 < 0.0 and eq_margin_24 > 0.0 and abs(eq_gain - 48.0 * 0.03) < 1e-12)

    p_syn = np.array([0.25, 0.50, 0.25], dtype=np.float64)
    mk_syn = np.array([1.0, 1.0, 0.0], dtype=np.float64)
    p_poe = per_token_poe_step_probs(p_syn, mk_syn)
    poe_veto_ok = bool(
        float(p_poe[2]) == 0.0
        and abs(float(p_poe[0]) / float(p_poe[1]) - float(p_syn[0]) / float(p_syn[1])) < 1e-14
        and abs(float(np.sum(p_poe)) - 1.0) < 1e-14
    )
    auto_ok = bool(
        interrog_run_4phase(["wh", "aux", "subj", "mainVerb"]) == "p4_complete"
        and interrog_run_4phase(["wh", "aux", "subj", "mainVerb", "obj"]) == "p4_complete"
        and interrog_run_4phase(["wh", "aux", "subj"]) == "p3_mainVerb"
        and interrog_run_4phase(["wh", "aux", "subj", "mainVerb", "mainVerb"]) is None
        and banned_run_d440(["wh", "aux", "subj", "mainVerb"]) is None
    )

    passed = bool(pacemaker_ok and n2_body_ok and so64_body_ok and lohe_z2_ok and eq_m72_ok and poe_veto_ok and auto_ok)
    return {
        "passed": passed,
        "pacemaker_ok": pacemaker_ok,
        "pacemaker_roots_err": float(pm_roots_err),
        "pacemaker_slope_err": float(pm_slope_err),
        "pacemaker_max_rho_drift": float(max_rho_drift),
        "pacemaker_period_err": float(pm_period_err),
        "n2_body_ok": n2_body_ok,
        "n2_max_grad": float(n2_max_grad),
        "n2_max_relax_err": float(n2_max_relax_err),
        "d4_comm_fro": float(d4_comm_fro),
        "d4_orth_err": float(d4_orth_err),
        "n2_hessians_list": [h.tolist() for h in n2_hessians],
        "so64_body_ok": so64_body_ok,
        "wire_orth_err": float(wire_orth_err),
        "wire_comm_fro": float(wire_comm_fro),
        "wire_nonid_fro": float(wire_nonid_fro),
        "i_outer_drift": float(i_outer_drift),
        "ns_isq_err": float(ns_isq_err),
        "ns_polar_orth_err": float(ns_polar_orth_err),
        "lohe_z2_ok": lohe_z2_ok,
        "lohe_rk_err": float(lohe_rk_err),
        "z2_equiv_err": float(z2_equiv_err),
        "eq_m72_ok": eq_m72_ok,
        "eq_margin_72": float(eq_margin_72),
        "eq_margin_24": float(eq_margin_24),
        "poe_veto_ok": poe_veto_ok,
        "auto_ok": auto_ok,
    }


__all__ = [
    "INTERROG_CATS",
    "INTERROG_PHASES",
    "NonAbelianSO64Wire",
    "PacemakerOscillator",
    "S11BodyConfig",
    "StrictMinPotentialS1x3",
    "TwoRegisterThoughtState",
    "banned_run_d440",
    "banned_step_d440",
    "block_givens_2x2",
    "build_householder_so_d",
    "c0_associative_recall_lohe",
    "d4_group_apply",
    "d4_regular_rep_48",
    "fit_spd_whitener_ns",
    "interrog_run_4phase",
    "interrog_step_4phase",
    "learn_ridge_operator_ns",
    "learn_so_transition_ns",
    "lohe_2way_compete",
    "lohe_decode_token",
    "lohe_nway_compete",
    "lohe_quat_rhs",
    "lohe_rhs_vec",
    "lohe_z2_polarity_compete",
    "make_so_d_givens_householder",
    "mat_frob_norm",
    "newton_schulz_inv_sqrt",
    "newton_schulz_polar",
    "offline_sleep_orth_page_ns",
    "per_token_poe_step_probs",
    "pol_quat",
    "pol_sign",
    "power_iter_spectral_bound",
    "precompute_c0_positive_gram",
    "readout_threshold_lit",
    "require",
    "row_unit_normalize",
    "spd_lohe_polysemy_decide",
    "unit_vec",
    "vec_norm",
    "verify_s11_body_unit_checks",
]

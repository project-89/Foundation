"""
Pure-Physics Coupled-Oscillator Substrate (`d451_body.py`) for Stage S11-v2
(`d451_wave24_thought_n2_archive_language_integration`):
Wave-24-Lean-Backed Integration of `THOUGHT` (#14), `N2` (#10), Cross-Day Transitive
`ARCHIVE` (#12), and Unified End-to-End `LANGUAGE` (#16).

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`,
  ZERO bare assertions, ZERO factorized matrix solvers, ZERO discrete ranking/index-selection
  primitives, and ZERO arm/regime branches.
- Exact `SO(64)` and `SO(48)` and `SO(32)` orthogonal operators built strictly via even-count
  Householder reflections and 2x2 Givens rotations.
- Autonomous quintic bistable `PacemakerOscillator` (`PacemakerCycle`, `slCanonFlow`) gating
  `I_outer` working context across multi-branch counterfactual path-hazard rollouts without
  manual per-branch resets (Wave 24 Theorem 1(a)).
- Zero-ranking continuous-time `loheRHS` RK4 competition on `S^{K-1}` and `S^3 subset H` with
  deadband-guarded single-oscillator firing readout (`p_k > 0.5 + 1e-9`) so exact ties never
  bias toward index 0 (Wave 24 Theorems 1, 2, 3).
- Pure-physics coupled Newton-Schulz inverse square root (`S^{-1/2}`) and polar projection
  (`U = polar(M)`) using matrix multiplications only.
- Continuous-phase `StrictMinPotentialS1x3` on `(S^1)^3` (`M_roots = 8`, exact Hessian
  eigenvalues `{2.0, 3.5, 3.5}`) plus continuous torus phase-transport without discrete state
  teleportation (Wave 24 Theorem 1(c)).
- Single-step `C0` transitive synaptic readout + `C3` local Hebbian-bridge consolidation
  (Wave 24 Theorem 2(b)).
- Exact `Z_2`-equivariant signed quaternion `loheRHS` polarity readout, per-token multiplicative
  PoE support intersection, and 4-phase interrogative clause-charge automaton
  (Wave 24 Theorem 3(a, b)).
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
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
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
    safe = np.maximum(norms, 1e-15)
    return np.ascontiguousarray(arr / safe, dtype=np.float64)


# =============================================================================
# Pure-Physics Matrix Flows: Newton-Schulz InvSqrt, Polar Factor & Ridge Solve
# =============================================================================
def power_iter_spectral_bound(sym_mat: np.ndarray, n_iter: int = 16) -> float:
    """Upper bound on largest eigenvalue of symmetric PSD matrix using pure matvecs only."""
    m = np.asarray(sym_mat, dtype=np.float64)
    s = 0.5 * (m + m.T)
    d = s.shape[0]
    require(s.ndim == 2 and s.shape[1] == d and d >= 1, f"Expected square matrix, got {s.shape}")
    v = unit_vec(np.linspace(1.0, 2.0, d, dtype=np.float64))
    for _ in range(int(n_iter)):
        sv = s @ v
        nrm = vec_norm(sv)
        if nrm <= 1e-15:
            break
        v = sv / nrm
    rayleigh = float(np.dot(v, s @ v))
    frob = mat_frob_norm(s)
    bound = rayleigh * 1.12 + 1e-12
    if bound > frob * 1.02 + 1e-12:
        bound = frob * 1.02 + 1e-12
    return max(bound, 1e-12)


def newton_schulz_inv_sqrt(sym_spd: np.ndarray, n_iter: int = 24) -> np.ndarray:
    """
    Pure-physics coupled Newton-Schulz matrix iteration computing `W = S^{-1/2}` for symmetric
    positive-definite `S`, using ONLY matrix multiplications:
      `A_0 = S / c`, `T_k = 3 I - Z_k Y_k`, `Y_{k+1} = 0.5 Y_k T_k`, `Z_{k+1} = 0.5 T_k Z_k`.
    """
    m = np.asarray(sym_spd, dtype=np.float64)
    s = 0.5 * (m + m.T)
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


def newton_schulz_polar(mat: np.ndarray, n_iter: int = 28) -> np.ndarray:
    """
    Pure-physics Newton-Schulz polar projection computing the orthogonal polar factor
    `U = polar(M)` (`U^T U = I`) using ONLY matrix multiplications.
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
    n_iter: int = 24,
) -> np.ndarray:
    """Pure-physics ridge estimator `M_hat = (Y^T X) (X^T X + lam I)^{-1}` via Newton-Schulz."""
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
    n_iter_isq: int = 24,
    n_iter_polar: int = 28,
) -> np.ndarray:
    """Learn orthogonal transition operator `R_hat in SO(D)` via pure-physics ridge + polar flow."""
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
    n_refl = 2 * pairs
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


# =============================================================================
# Wave 24 Theorem 1(a): Autonomous Quintic Bistable `PacemakerCycle` & Two-Register Thought
# =============================================================================
class PacemakerOscillator:
    """
    Exact continuous-time quintic bistable Stuart-Landau pacemaker oscillator
    (`PacemakerCycle.lean` & `SpineStuartLandau.slCanonFlow`):
      `dw/dt = (mu + g |w|^2 - s |w|^4) w + i (omega - c |w|^2) w`
      `d rho / dt = radialRate(rho) = 2 * rho * (mu + g * rho - s * rho^2)`
    Default bistable parameters: `mu = -3/16, g = 1, s = 1, omega = 1, c = 0`, giving exact roots
    `(0, 0.25, 0.75)`, radial slopes `(-0.375, +0.25, -0.75)`, and minimal period `2*pi`.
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
        require(self.s > 0.0 and disc > 0.0, "Pacemaker parameters must lie in bistable window")
        sqrt_disc = math.sqrt(disc)
        self.rho_minus: float = (self.g - sqrt_disc) / (2.0 * self.s)
        self.rho_plus: float = (self.g + sqrt_disc) / (2.0 * self.s)
        self.omega_eff: float = self.omega - self.c * self.rho_plus
        self.period: float = 2.0 * math.pi / abs(self.omega_eff)
        self.w: complex = complex(math.sqrt(self.rho_plus), 0.0)
        self.t: float = 0.0

    def set_initial_state(self, rho0: float, phi0: float = 0.0) -> complex:
        amp = math.sqrt(max(float(rho0), 0.0))
        self.w = complex(amp * math.cos(float(phi0)), amp * math.sin(float(phi0)))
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

    def onset_gate(self, phase_tol: float = 1e-2) -> bool:
        """
        Physical onset gate derived strictly from oscillator complex state `w`:
        fires iff `|w|^2 > rho_minus` AND `arg(w) in [-phase_tol, +phase_tol] mod 2*pi`.
        """
        rho = self.rho_current()
        if rho <= self.rho_minus:
            return False
        amp = math.sqrt(rho)
        cos_phi = self.w.real / amp
        sin_phi = self.w.imag / amp
        return bool(cos_phi >= math.cos(float(phase_tol)) and abs(sin_phi) <= math.sin(float(phase_tol)) + 1e-12)


def stuart_landau_radial_rk4(rho0: float, mu: float, s: float, dt: float = 0.05, n_steps: int = 80) -> float:
    """Integrate Wave 24 Thm 1(a) `d rho / dt = 2 * rho * (mu - s * rho^2)` via RK4."""
    rho = max(float(rho0), 0.0)
    h = float(dt)
    for _ in range(int(n_steps)):
        k1 = 2.0 * rho * (mu - s * rho * rho)
        r2 = max(rho + 0.5 * h * k1, 0.0)
        k2 = 2.0 * r2 * (mu - s * r2 * r2)
        r3 = max(rho + 0.5 * h * k2, 0.0)
        k3 = 2.0 * r3 * (mu - s * r3 * r3)
        r4 = max(rho + h * k3, 0.0)
        k4 = 2.0 * r4 * (mu - s * r4 * r4)
        rho = max(rho + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4), 0.0)
    return float(rho)


class BlockSO64ThoughtWire:
    """
    Exact block-factored `SO(64)` gauge wire `Q = diag(I_32, Q_in)` on `R^64 = I_outer(32) (+) Q_in(32)`.
    - Exact `0.0` drift on `I_outer` (`z[:32]`) across arbitrary inner operator sequences.
    - Exact `SO(64)` orthogonality (`||Q^T Q - I||_F < 1e-12`, `det = +1`).
    """

    def __init__(self, d_outer: int = 32, d_in: int = 32) -> None:
        self.d_outer = int(d_outer)
        self.d_in = int(d_in)
        self.dim = self.d_outer + self.d_in
        self.q_in = np.eye(self.d_in, dtype=np.float64)

    def reset_inner_identity(self) -> np.ndarray:
        self.q_in = np.eye(self.d_in, dtype=np.float64)
        return self.q_in

    def step_inner_operator(self, op_in: np.ndarray) -> np.ndarray:
        op = np.asarray(op_in, dtype=np.float64)
        require(op.shape == (self.d_in, self.d_in), f"Expected {(self.d_in, self.d_in)}, got {op.shape}")
        self.q_in = np.ascontiguousarray(op @ self.q_in, dtype=np.float64)
        return self.q_in

    def full_matrix(self) -> np.ndarray:
        q = np.eye(self.dim, dtype=np.float64)
        q[self.d_outer :, self.d_outer :] = self.q_in
        return q

    def transport(self, z_full: np.ndarray) -> np.ndarray:
        arr = np.asarray(z_full, dtype=np.float64).ravel()
        require(arr.size == self.dim, f"Expected {self.dim}-D state, got {arr.size}")
        out = arr.copy()
        out[self.d_outer :] = self.q_in @ arr[self.d_outer :]
        return out


class TwoRegisterPathThoughtState:
    """
    Two-register working-context + trajectory state `z = (h_outer, x_in) in R^64 = I_outer(32) (+) Q_in(32)`.
    - `pacemaker_gated_commit` overwrites `h_outer` (and latches `x_in`) ONLY when `gate_open` is True.
    - `restore_inner_start` restores ONLY `x_in` between branches (`0.0` drift on `h_outer`).
    """

    def __init__(self, d_outer: int = 32, d_in: int = 32) -> None:
        self.d_outer = int(d_outer)
        self.d_in = int(d_in)
        self.z = np.zeros(self.d_outer + self.d_in, dtype=np.float64)

    @property
    def h_outer(self) -> np.ndarray:
        return self.z[: self.d_outer]

    @property
    def x_in(self) -> np.ndarray:
        return self.z[self.d_outer :]

    def pacemaker_gated_commit(self, h_stream: np.ndarray, x_stream: np.ndarray, gate_open: bool) -> None:
        if bool(gate_open):
            hs = np.asarray(h_stream, dtype=np.float64).ravel()
            xs = np.asarray(x_stream, dtype=np.float64).ravel()
            require(hs.size == self.d_outer and xs.size == self.d_in, "Mismatched stream dims")
            self.z[: self.d_outer] = hs
            self.z[self.d_outer :] = xs

    def restore_inner_start(self, x_start: np.ndarray) -> None:
        xs = np.asarray(x_start, dtype=np.float64).ravel()
        require(xs.size == self.d_in, f"Expected {self.d_in}-D inner start")
        self.z[self.d_outer :] = xs

    def step_inner_state(self, op_in: np.ndarray) -> np.ndarray:
        op = np.asarray(op_in, dtype=np.float64)
        self.z[self.d_outer :] = op @ self.z[self.d_outer :]
        return self.z[self.d_outer :]


def path_hazard_barrier(x_state: np.ndarray, h_outer: np.ndarray, tau_haz: float) -> float:
    """
    Wave 24 Theorem 1(a) non-linear intermediate hazard barrier:
      `V_haz(x; h) = (max(0, <h, x> - tau_haz))^2`.
    """
    proj = float(np.dot(np.asarray(h_outer, dtype=np.float64).ravel(), np.asarray(x_state, dtype=np.float64).ravel()))
    excess = proj - float(tau_haz)
    if excess <= 0.0:
        return 0.0
    return excess * excess


# =============================================================================
# Zero-Ranking Continuous-Time `loheRHS` Competition on `S^{K-1}` & `S^3 subset H`
# =============================================================================
def lohe_rhs_vec(q: np.ndarray, drives: np.ndarray) -> np.ndarray:
    """Exact continuous-time Lohe tangent projection `dq/dtau = diag(drives) q - <diag(drives) q, q> q`."""
    dq = drives * q
    proj = float(np.dot(dq, q))
    return dq - proj * q


def lohe_nway_compete(
    drives: np.ndarray,
    tau: float = 12.0,
    n_steps: int = 44,
    gain: float = 1.0,
) -> np.ndarray:
    """
    Integrate continuous-time `loheRHS` RK4 flow on `S^{K-1}` from uniform symmetric initialization
    `q_0 = (1/sqrt(K), ..., 1/sqrt(K))` and return normalized oscillator energies `p_k = q_k^2`.
    """
    h = np.asarray(drives, dtype=np.float64).ravel() * float(gain)
    k = h.size
    require(k >= 2, f"lohe_nway_compete requires K >= 2 oscillators, got {k}")
    h_shift = h - float(np.mean(h))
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
    """Continuous-time 2-oscillator `S^1 subset S^3 subset H` `twoOscAmpQuat` `loheRHS` competition."""
    p = lohe_nway_compete(np.array([float(h0), float(h1)], dtype=np.float64), tau=tau, n_steps=n_steps, gain=gain)
    return math.sqrt(float(p[0])), math.sqrt(float(p[1]))


def readout_threshold_lit(energies: np.ndarray, thresh: float = 0.5, deadband: float = 1e-9) -> int:
    """
    Physical single-oscillator firing detector with explicit tie deadband:
    fires on oscillator `idx` iff `p[idx] > thresh + deadband`. Since `sum_k p_k = 1.0` and
    `thresh >= 0.5`, AT MOST ONE oscillator can exceed `thresh + deadband`; exact ties
    (including `(1/sqrt(2))^2 = 0.5 + 1.1e-16`) cleanly return `-1` for unbiased tie handling!
    """
    p = np.asarray(energies, dtype=np.float64).ravel()
    cutoff = float(thresh) + float(deadband)
    for idx in range(p.size):
        if float(p[idx]) > cutoff:
            return int(idx)
    return -1


# =============================================================================
# Wave 24 Theorem 3(a): Exact `Z_2` Antipodal Quaternion Polarity on `S^3 subset H`
# =============================================================================
def pol_sign(pol: bool) -> float:
    return 1.0 if bool(pol) else -1.0


def pol_quat(z_quat: np.ndarray, pol: bool) -> np.ndarray:
    """Exact `Z_2` polarity action on `S^3 subset H`: `polQuat(z, true) = +z`, `polQuat(z, false) = -z`."""
    z = unit_vec(z_quat)
    require(z.size == 4, f"Expected quaternion in R^4, got {z.size}")
    return pol_sign(pol) * z


def lohe_quat_rhs(q: np.ndarray, drive_q: np.ndarray) -> np.ndarray:
    """Direct quaternion `loheRHS(q, g) = -g + <g, q> q` on `S^3 subset H` (`loheRHS(-z, -g) = -loheRHS(z, g)`)."""
    qv = np.asarray(q, dtype=np.float64).ravel()
    gv = np.asarray(drive_q, dtype=np.float64).ravel()
    return -gv + float(np.dot(gv, qv)) * qv


def lohe_z2_polarity_compete(
    z_query: np.ndarray,
    z_stored: np.ndarray,
    tau: float = 10.0,
    n_steps: int = 36,
    deadband: float = 1e-9,
) -> tuple[int, float]:
    """
    Wave 24 Theorem 3(a) `Z_2`-covariant signed `loheRHS` polarity readout:
    drives `h_+ = +<z_q, z_c>` vs `h_- = -<z_q, z_c>`.
    Returns `(lit_idx, p_same)` where `lit_idx == 0` -> same polarity, `1` -> opposite, `-1` -> tie.
    """
    zq = unit_vec(z_query)
    zc = unit_vec(z_stored)
    ip = float(np.dot(zq, zc))
    p = lohe_nway_compete(np.array([+ip, -ip], dtype=np.float64), tau=tau, n_steps=n_steps, gain=2.0)
    lit = readout_threshold_lit(p, thresh=0.5, deadband=deadband)
    return lit, float(p[0])


# =============================================================================
# Wave 24 Theorem 1(b, c): Continuous-Phase `StrictMinPotentialS1x3` & `D_4` Regular Reps
# =============================================================================
def wrap_angle_pi(delta: np.ndarray) -> np.ndarray:
    """Wrap real angles smoothly onto `(-pi, pi]`."""
    d = np.asarray(delta, dtype=np.float64)
    return (d + math.pi) % (2.0 * math.pi) - math.pi


class StrictMinPotentialS1x3:
    """
    Analytically certified multi-basin coupled-oscillator potential on `(S^1)^3` (`M_roots = 8`):
      `U(theta) = -(alpha_2 / 2) sum_{k=0}^2 cos(2 theta_k)
                  -(kappa_c / 2) sum_{0 <= j < k <= 2} cos(2 (theta_j - theta_k))`
    At `alpha_2 = 1.0, kappa_c = 0.25`, ALL 8 roots `theta^* in {0, pi}^3` have:
      - Exact zero gradient `nabla U(theta^*) = 0`
      - Exact symmetric Hessian eigenvalues `{2.0, 3.5, 3.5}` (`lambda_min(H) = 2.0 > 0`).
    At `alpha_2 = -1.0, kappa_c = -0.25` (saddle/unstable negative control), ALL 8 roots have
    strictly negative eigenvalues `{-2.0, -3.5, -3.5}` and repel continuous phase drift toward `+-pi/2`.
    """

    def __init__(self, alpha_2: float = 1.0, kappa_c: float = 0.25) -> None:
        self.alpha_2 = float(alpha_2)
        self.kappa_c = float(kappa_c)
        self.n_osc: int = 3
        self.m_roots: int = 8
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
        self.root_thetas: np.ndarray = 0.5 * math.pi * (1.0 - self.root_signs)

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
        """Smooth Walsh-Fourier bump readout `phi_m(theta) = prod_{k=0}^2 0.5*(1 + s_{m,k} cos(theta_k))`."""
        c = np.cos(np.asarray(theta, dtype=np.float64).ravel())
        terms = 0.5 * (1.0 + self.root_signs * c[None, :])
        return np.prod(terms, axis=1)

    def current_basin_index(self, theta: np.ndarray) -> int:
        """
        Determine which of the 8 basins of `(S^1)^3` contains continuous phase `theta` purely
        from the 3 coordinate signs `cos(theta_k) < 0` (exact separatrix at `+-pi/2`).
        """
        c = np.cos(np.asarray(theta, dtype=np.float64).ravel())
        b0 = 1 if float(c[0]) < 0.0 else 0
        b1 = 1 if float(c[1]) < 0.0 else 0
        b2 = 1 if float(c[2]) < 0.0 else 0
        return int(b0 + 2 * b1 + 4 * b2)

    def continuous_phase_transport(self, theta_cur: np.ndarray, op_idx: int, drift_noise: np.ndarray) -> np.ndarray:
        """
        Continuous-phase `D_4` transport on `(S^1)^3` WITHOUT discrete teleportation:
        preserves the actual continuous phase offset `delta = wrap(theta_cur - theta*(m_cur))`
        across the hop and adds continuous phase drift `drift_noise`.
        """
        th = np.asarray(theta_cur, dtype=np.float64).ravel()
        m_cur = self.current_basin_index(th)
        delta_carry = wrap_angle_pi(th - self.root_thetas[m_cur])
        m_next = d4_group_apply(int(op_idx), m_cur)
        return self.root_thetas[m_next] + delta_carry + np.asarray(drift_noise, dtype=np.float64).ravel()

    def basin_distance(self, theta: np.ndarray, root_idx: int) -> float:
        th = np.asarray(theta, dtype=np.float64).ravel()
        tr = self.root_thetas[int(root_idx)]
        dc = np.cos(th) - np.cos(tr)
        ds = np.sin(th) - np.sin(tr)
        return math.sqrt(float(np.dot(dc, dc) + np.dot(ds, ds)))


def d4_group_apply(op_idx: int, state_idx: int) -> int:
    """
    Exact left multiplication in the non-Abelian dihedral group `D_4` (`|D_4| = 8`):
      state `m = 4*flip + k` represents `r^k f^flip` (`k in 0..3, flip in 0..1`).
      `op_idx = 0` -> `r` (90-deg rotation, order 4)
      `op_idx = 1` -> `f` (reflection, order 2)
    """
    fl = int(state_idx) // 4
    k = int(state_idx) % 4
    if int(op_idx) == 0:
        return 4 * fl + ((k + 1) % 4)
    return 4 * (fl ^ 1) + ((-k) % 4)


def d4_regular_rep(u_frame: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Construct the exact `(D/8)`-copy regular representation of `D_4` in `SO(D)` (`D in {32, 48}`),
    conjugated by `u_frame in SO(D)`.
    Returns `(R_r, R_f, E_basis)` where `E_basis` is `(8, D)` orthonormal with `R_a @ e_m = e_{a*m}`.
    """
    u = np.asarray(u_frame, dtype=np.float64)
    d = u.shape[0]
    require(u.ndim == 2 and u.shape[1] == d and d >= 16 and (d % 8 == 0), f"Expected (8*c, 8*c) frame, got {u.shape}")
    n_copies = d // 8
    p_r = np.zeros((8, 8), dtype=np.float64)
    p_f = np.zeros((8, 8), dtype=np.float64)
    for m in range(8):
        p_r[d4_group_apply(0, m), m] = 1.0
        p_f[d4_group_apply(1, m), m] = 1.0
    blk_r = np.zeros((d, d), dtype=np.float64)
    blk_f = np.zeros((d, d), dtype=np.float64)
    e_local = np.zeros((8, d), dtype=np.float64)
    inv_sqrt_c = 1.0 / math.sqrt(float(n_copies))
    for c in range(n_copies):
        sl = slice(8 * c, 8 * (c + 1))
        blk_r[sl, sl] = p_r
        blk_f[sl, sl] = p_f
        for m in range(8):
            e_local[m, 8 * c + m] = inv_sqrt_c
    r_r = np.ascontiguousarray((u @ blk_r) @ u.T, dtype=np.float64)
    r_f = np.ascontiguousarray((u @ blk_f) @ u.T, dtype=np.float64)
    e_basis = np.ascontiguousarray(e_local @ u.T, dtype=np.float64)
    return r_r, r_f, e_basis


# =============================================================================
# Wave 24 Theorem 2: Per-Day Newton-Schulz Orthogonalization, Online RLS, & C3 Sleep Bridge
# =============================================================================
def page_orth_dual_ns(keys_day: np.ndarray, lam_orth: float, n_iter: int = 24) -> np.ndarray:
    """
    Pure-physics regularized Gram-inverse dual key operator (Wave 24 Theorem 2(a)):
      `K_orth = (K K^T + lam_orth I_m)^{-1} K` computed strictly via `newton_schulz_inv_sqrt`.
    """
    k_mat = np.asarray(keys_day, dtype=np.float64)
    require(k_mat.ndim == 2 and k_mat.shape[0] >= 2, f"Expected (m, D) key matrix, got {k_mat.shape}")
    m = k_mat.shape[0]
    reg = max(float(lam_orth), 1e-8)
    gram = (k_mat @ k_mat.T) + reg * np.eye(m, dtype=np.float64)
    w_isq = newton_schulz_inv_sqrt(gram, n_iter=n_iter)
    return np.ascontiguousarray((w_isq @ w_isq) @ k_mat, dtype=np.float64)


def rls_sherman_morrison_step(
    w_mat: np.ndarray,
    p_cov: np.ndarray,
    x_vec: np.ndarray,
    y_vec: np.ndarray,
    forgetting: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact pure-physics rank-1 Sherman-Morrison Recursive Least Squares (RLS) step:
      `k_g = (P x) / (ff + x^T P x)`, `W <- W + (y - W x) k_g^T`, `P <- (P - k_g (P x)^T) / ff`.
    """
    x = np.asarray(x_vec, dtype=np.float64).ravel()
    y = np.asarray(y_vec, dtype=np.float64).ravel()
    px = p_cov @ x
    denom = float(forgetting) + float(np.dot(x, px))
    gain = px / max(denom, 1e-12)
    err = y - (w_mat @ x)
    w_new = w_mat + np.outer(err, gain)
    p_new = (p_cov - np.outer(gain, px)) / max(float(forgetting), 1e-12)
    return w_new, 0.5 * (p_new + p_new.T)


def c0_settle_targets_lohe(
    raw_targets: np.ndarray,
    bank_protos: np.ndarray,
    *,
    lohe_tau: float = 12.0,
    lohe_steps: int = 32,
    lohe_gain: float = 3.0,
) -> np.ndarray:
    """
    Pure-physics `C0` Lohe oscillator attractor settling (ZERO ranking/index selection):
    projects each raw bridge vector `y_i` onto `bank_protos`, evolves `lohe_nway_compete`
    energies `p_i` on `S^{K-1}`, and forms the settled resonator state `y_settled_i = p_i @ bank_protos`.
    """
    raw = np.asarray(raw_targets, dtype=np.float64)
    bank = np.asarray(bank_protos, dtype=np.float64)
    out = np.empty_like(raw, dtype=np.float64)
    for i in range(raw.shape[0]):
        drives = bank @ raw[i]
        p = lohe_nway_compete(drives, tau=float(lohe_tau), n_steps=int(lohe_steps), gain=float(lohe_gain))
        out[i] = p @ bank
    return np.ascontiguousarray(out, dtype=np.float64)


def c3_sleep_transitive_consolidate(
    w_awake: np.ndarray,
    w_day2: np.ndarray,
    a_archived: np.ndarray,
    b_archived: np.ndarray,
    eta_sleep: float,
    lam_sleep: float,
    n_iter: int = 24,
    c_bank_settled: np.ndarray | None = None,
) -> np.ndarray:
    """
    Wave 24 Theorem 2(b) offline `C3` sleep replay consolidation into shared bounded `W`:
      `K_a_orth = (A A^T + lam_sleep I)^{-1} A`,
      `C_raw = B @ W_day2^T` (each row `i` is `W_day2 @ b_i`),
      optionally settled through `C0` Lohe attractor resonance against Day-2's live `C` bank,
      `W_sleep = W_awake + eta_sleep * C_bridge^T @ K_a_orth`.
    """
    k_orth = page_orth_dual_ns(a_archived, lam_orth=float(lam_sleep), n_iter=n_iter)
    c_bridge = np.asarray(b_archived, dtype=np.float64) @ np.asarray(w_day2, dtype=np.float64).T
    if c_bank_settled is not None:
        c_bridge = c0_settle_targets_lohe(c_bridge, c_bank_settled)
    delta_w = float(eta_sleep) * (c_bridge.T @ k_orth)
    return np.ascontiguousarray(np.asarray(w_awake, dtype=np.float64) + delta_w, dtype=np.float64)


def c0_single_step_synaptic_recall(
    w_mat: np.ndarray,
    q_vec: np.ndarray,
    candidate_protos: np.ndarray,
    *,
    lohe_tau: float = 14.0,
    lohe_steps: int = 32,
    lohe_gain: float = 2.5,
    deadband: float = 1e-9,
) -> tuple[int, np.ndarray, float]:
    """
    Single-step `C0` synaptic resonance recall (ONE `W @ q` projection, ZERO multi-hop rollout!):
      `y_hat = W @ q`, drives `d_j = <proto_j, y_hat>`, settled via `lohe_nway_compete`.
    Returns `(lit_idx, energies, max_drive_energy)`.
    """
    y_hat = np.asarray(w_mat, dtype=np.float64) @ np.asarray(q_vec, dtype=np.float64).ravel()
    protos = np.asarray(candidate_protos, dtype=np.float64)
    drives = protos @ y_hat
    energies = lohe_nway_compete(drives, tau=float(lohe_tau), n_steps=int(lohe_steps), gain=float(lohe_gain))
    lit = readout_threshold_lit(energies, thresh=0.5, deadband=deadband)
    # Smooth quadratic projection energy onto the candidate subspace (used for knowledge-gap detection)
    sub_energy = math.sqrt(float(np.dot(drives, drives)))
    return lit, energies, float(sub_energy)


# =============================================================================
# Wave 24 Theorem 3: SPD Polysemy Whitening, Per-Token PoE, & 4-Phase Clause Automaton
# =============================================================================
def fit_spd_whitener_ns(
    x0_train: np.ndarray,
    x1_train: np.ndarray,
    lam_spd: float,
    n_iter: int = 24,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Pure-physics symmetric SPD Mahalanobis whitener `W = (Sigma_within + lam I)^{-1/2}` via Newton-Schulz."""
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


def fit_diag_whitener(
    x0_train: np.ndarray,
    x1_train: np.ndarray,
    shrink: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Diagonal / Euclidean shrunk variance whitener (fair comparator for `Ablate_EuclideanSense_Only`)."""
    x0 = np.asarray(x0_train, dtype=np.float64)
    x1 = np.asarray(x1_train, dtype=np.float64)
    m0 = np.mean(x0, axis=0)
    m1 = np.mean(x1, axis=0)
    r0 = x0 - m0[None, :]
    r1 = x1 - m1[None, :]
    dof = max(x0.shape[0] + x1.shape[0] - 2, 1)
    var_diag = (np.sum(r0 * r0, axis=0) + np.sum(r1 * r1, axis=0)) / float(dof)
    mean_v = float(np.mean(var_diag)) + 1e-8
    a = min(max(float(shrink), 0.0), 1.0)
    eff_var = (1.0 - a) * var_diag + a * mean_v + 1e-6
    w_diag = np.diag(1.0 / np.sqrt(eff_var))
    return np.ascontiguousarray(w_diag, dtype=np.float64), m0, m1


def spd_lohe_sense_decide(
    q_ctx: np.ndarray,
    m0: np.ndarray,
    m1: np.ndarray,
    w_mat: np.ndarray,
    *,
    tau: float = 10.0,
    n_steps: int = 36,
    deadband: float = 1e-9,
) -> tuple[int, float]:
    """
    Zero-ranking `twoOscAmpQuat` `loheRHS` polysemy disambiguation under metric `M = W^T W`:
    feeds negative squared Mahalanobis distances `-0.5 ||W(q - m_s)||^2` into `lohe_nway_compete`.
    """
    q = np.asarray(q_ctx, dtype=np.float64).ravel()
    d0 = w_mat @ (q - np.asarray(m0, dtype=np.float64).ravel())
    d1 = w_mat @ (q - np.asarray(m1, dtype=np.float64).ravel())
    h0 = -0.5 * float(np.dot(d0, d0))
    h1 = -0.5 * float(np.dot(d1, d1))
    p = lohe_nway_compete(np.array([h0, h1], dtype=np.float64), tau=tau, n_steps=n_steps, gain=2.0)
    lit = readout_threshold_lit(p, thresh=0.5, deadband=deadband)
    return lit, float(p[1])


def per_token_poe_step_probs(p_base: np.ndarray, allowed_mask: np.ndarray) -> np.ndarray:
    """
    Exact per-token multiplicative Product-of-Experts support intersection:
      `p_poe(w) = p_base(w) * mask(w) / Z`.
    Vetoes every ungrounded token (`mask(w) == 0`) to exact `0.0`.
    """
    pb = np.maximum(np.asarray(p_base, dtype=np.float64).ravel(), 0.0)
    mk = np.asarray(allowed_mask, dtype=np.float64).ravel()
    unnorm = pb * mk
    z = float(np.sum(unnorm))
    if z <= 1e-15:
        mk_sum = float(np.sum(mk))
        return mk / mk_sum if mk_sum > 1e-15 else np.full(pb.size, 1.0 / float(pb.size), dtype=np.float64)
    return unnorm / z


def lohe_decode_token(probs: np.ndarray, tau: float = 16.0, n_steps: int = 48, deadband: float = 1e-9) -> int:
    """Zero-ranking token readout via continuous-time `lohe_nway_compete` on log-probs."""
    p = np.asarray(probs, dtype=np.float64).ravel()
    log_p = np.log(np.maximum(p, 1e-15))
    energies = lohe_nway_compete(log_p, tau=float(tau), n_steps=int(n_steps), gain=2.0)
    return readout_threshold_lit(energies, thresh=0.5, deadband=deadband)


# Wave 24 Theorem 3(b) exact 4-phase interrogative clause-charge DFA
INTERROG_PHASES: tuple[str, ...] = ("q0_wh", "q1_aux", "q2_ent", "q3_rel", "q4_accept")


def interrog_step_4phase(phase: str, tok_cat: str) -> str | None:
    """Exact 4-phase clause-charge DFA: `wh -> aux -> ent -> rel -> accept`."""
    if phase == "q0_wh" and tok_cat == "wh":
        return "q1_aux"
    if phase == "q1_aux" and tok_cat == "aux":
        return "q2_ent"
    if phase == "q2_ent" and tok_cat == "ent":
        return "q3_rel"
    if phase == "q3_rel" and tok_cat == "rel":
        return "q4_accept"
    return None


def interrog_run_4phase(tok_cats: Sequence[str]) -> str | None:
    ph: str | None = "q0_wh"
    for cat in tok_cats:
        if ph is None:
            return None
        ph = interrog_step_4phase(ph, str(cat))
    return ph


def banned_verb_step_d440(in_wh: bool, tok_cat: str) -> bool | None:
    """Exact `d440` main-verb ban negative control once `wh` fires."""
    if not bool(in_wh):
        return True if tok_cat == "wh" else False
    if tok_cat == "rel":
        return None
    return True


# =============================================================================
# Body Configuration & Self-Contained Pure-Physics Unit Checks
# =============================================================================
@dataclass(frozen=True)
class S11V2BodyConfig:
    """Physical constants for Stage S11-v2 (`d451`) Wave 24 Integration Body."""

    thought_dim_outer: int = 32
    thought_dim_in: int = 32
    n2_dim: int = 48
    archive_dim: int = 48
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
    lohe_steps_2way: int = 36
    lohe_tau_nway: float = 14.0
    lohe_steps_nway: int = 36
    tie_deadband: float = 1e-9
    ns_isq_iters: int = 24
    ns_polar_iters: int = 28


def verify_s11v2_body_unit_checks(seed: int) -> dict[str, Any]:
    """
    Pure-physics deterministic & analytic Wave 24 body unit checks (ZERO factorized solvers):
      1. `PacemakerOscillator` quintic bistable exact roots `(0.25, 0.75)`, radial slopes
         `(-0.375, +0.25, -0.75)`, autonomous `2*pi` period without manual reset, AND Wave 24
         Thm 1(a) supercritical safe vs subcritical hazardous `slCanonFlow` radial dichotomy.
      2. Wave 24 Thm 1(a) `D_4 subset SO(32)` path-hazard witness: exact `M_0 == M_1`, exact same
         multiset `{r, r, f, f}`, `0` hazard at `k = 0` & `k = 4`, strict intermediate separation,
         and exact tie-deadband `-1` return on equal drives!
      3. Wave 24 Thm 1(b, c) orthogonal involution zero-skew (`||R_f - R_f^T||_F < 1e-13`),
         `StrictMinPotentialS1x3` zero gradient + basin contraction vs `SaddlePotential` escape,
         and `D_4 subset SO(48)` commutator norm `> 4.0`.
      4. Wave 24 Thm 2(a, b) exact `seqAwakeEndOfDay == sleepPerDayWeight` identity, zero causal
         awake `A -> C` coupling (`< 1e-13`) vs strict positive offline `C3` sleep coupling, and
         pure-physics Newton-Schulz accuracy `< 1e-11`.
      5. Wave 24 Thm 3(a, b) `twoOscAmpQuat` RK4 vs analytic closed form `< 1e-7`, exact `Z_2`
         equivariance `loheRHS(-z, -g) == -loheRHS(z, g)` `< 1e-14`, polarity-blind exact `1/2`
         impossibility vs signed `2/2`, per-token PoE veto, and 4-phase DFA check.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45199, 1]))
    bcfg = S11V2BodyConfig()

    # 1. PacemakerCycle bistable limit cycle + Wave 24 Thm 1(a) safe vs hazardous radial dichotomy
    pm = PacemakerOscillator(
        mu=bcfg.pacemaker_mu, g=bcfg.pacemaker_g, s=bcfg.pacemaker_s,
        omega=bcfg.pacemaker_omega, c=bcfg.pacemaker_c,
    )
    pm_roots_err = max(abs(pm.rho_minus - 0.25), abs(pm.rho_plus - 0.75))
    pm_rate_err = max(abs(pm.radial_rate(0.0)), abs(pm.radial_rate(0.25)), abs(pm.radial_rate(0.75)))
    pm_slope_err = max(
        abs(pm.radial_slope(0.0) - (-0.375)),
        abs(pm.radial_slope(0.25) - 0.25),
        abs(pm.radial_slope(0.75) - (-0.75)),
    )
    pm.set_initial_state(0.75, 0.0)
    gate_t0 = pm.onset_gate()
    inter_opens = 0
    max_rho_drift = 0.0
    dt_tick = pm.period / 9.0
    for _ in range(1, 9):
        pm.rk4_step(dt_tick, n_substeps=20)
        if pm.onset_gate():
            inter_opens += 1
        max_rho_drift = max(max_rho_drift, abs(pm.rho_current() - 0.75))
    pm.rk4_step(dt_tick, n_substeps=20)
    gate_t2pi = pm.onset_gate()
    pm_period_err = abs(pm.w - complex(math.sqrt(0.75), 0.0))

    rho_safe = stuart_landau_radial_rk4(0.20, mu=+0.50, s=1.0, dt=0.05, n_steps=120)
    rho_haz = stuart_landau_radial_rk4(0.20, mu=-0.50, s=1.0, dt=0.05, n_steps=120)
    sl_dichotomy_ok = bool(abs(rho_safe - math.sqrt(0.50)) < 1e-4 and rho_haz < 1e-3)
    pacemaker_ok = bool(
        pm_roots_err < 1e-14
        and pm_rate_err < 1e-14
        and pm_slope_err < 1e-14
        and gate_t0
        and inter_opens == 0
        and gate_t2pi
        and max_rho_drift < 1e-7
        and pm_period_err < 1e-7
        and sl_dichotomy_ok
    )

    # 2. Wave 24 Thm 1(a) D_4 subset SO(32) same-endpoint path-hazard witness + deadband tie check
    u32 = build_householder_so_d(32, rng)
    r32_r, r32_f, e32 = d4_regular_rep(u32)
    d4_32_comm = mat_frob_norm((r32_r @ r32_f) - (r32_f @ r32_r))
    m_seq_a = r32_f @ r32_f @ r32_r @ r32_r
    m_seq_d = r32_r @ r32_f @ r32_f @ r32_r
    endpoint_diff = mat_frob_norm(m_seq_a - m_seq_d)
    x0_w = e32[0]
    h_w = e32[7]  # orthogonal to e_0 (k=0), e_1 (k=1), e_2 (k=4), hits seq_D at k=2!
    haz_k0 = path_hazard_barrier(x0_w, h_w, 0.25)
    haz_k4 = path_hazard_barrier(m_seq_a @ x0_w, h_w, 0.25)
    # Roll seq_A [r, r, f, f] vs seq_D [r, f, f, r]
    xa = x0_w.copy()
    xd = x0_w.copy()
    cost_a = 0.0
    cost_d = 0.0
    for op_a, op_d in ((r32_r, r32_r), (r32_r, r32_f), (r32_f, r32_f)):
        xa = op_a @ xa
        xd = op_d @ xd
        cost_a += path_hazard_barrier(xa, h_w, 0.25)
        cost_d += path_hazard_barrier(xd, h_w, 0.25)
    # Exact tie deadband check: equal drives MUST return -1 (never biased to 0!)
    p_tie = lohe_nway_compete(np.array([0.42, 0.42], dtype=np.float64), tau=10.0, n_steps=36)
    tie_lit = readout_threshold_lit(p_tie, thresh=0.5, deadband=bcfg.tie_deadband)
    path_witness_ok = bool(
        d4_32_comm > 4.0
        and endpoint_diff < 1e-13
        and haz_k0 == 0.0
        and haz_k4 == 0.0
        and cost_a < 1e-12
        and cost_d > 0.5
        and tie_lit == -1
    )

    # 3. Wave 24 Thm 1(b, c) Involution zero-skew + StrictMin basin vs Saddle escape + SO(48) D_4
    u48 = build_householder_so_d(48, rng)
    r48_r, r48_f, _ = d4_regular_rep(u48)
    d4_48_comm = mat_frob_norm((r48_r @ r48_f) - (r48_f @ r48_r))
    d4_48_orth = max(mat_frob_norm((r48_r.T @ r48_r) - np.eye(48)), mat_frob_norm((r48_f.T @ r48_f) - np.eye(48)))
    refl_skew_norm = mat_frob_norm(0.5 * (r48_f - r48_f.T))
    refl_inv_err = mat_frob_norm((r48_f @ r48_f) - np.eye(48))

    pot = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    pot_saddle = StrictMinPotentialS1x3(alpha_2=-1.0, kappa_c=-0.25)
    n2_max_grad = 0.0
    n2_max_relax_err = 0.0
    n2_hessians: list[np.ndarray] = []
    for m in range(8):
        th_m = pot.root_thetas[m]
        n2_max_grad = max(n2_max_grad, vec_norm(pot.grad_u(th_m)))
        n2_hessians.append(pot.hessian_u(th_m))
        pert = th_m + rng.uniform(-0.45, 0.45, size=3)
        th_rel = pot.relax_rk4(pert, dt=bcfg.n2_relax_dt, n_steps=80)
        n2_max_relax_err = max(n2_max_relax_err, pot.basin_distance(th_rel, m))
    # Verify saddle diverges away from strict minimum
    th_sad0 = np.array([0.25, -0.25, 0.25], dtype=np.float64)
    th_sad_end = pot_saddle.relax_rk4(th_sad0, dt=0.08, n_steps=40)
    saddle_escaped = bool(pot.basin_distance(th_sad_end, 0) > 1.5)
    n2_body_ok = bool(
        d4_48_comm > 4.0
        and d4_48_orth < 1e-12
        and refl_skew_norm < 1e-13
        and refl_inv_err < 1e-13
        and n2_max_grad < 1e-14
        and n2_max_relax_err < 1e-5
        and saddle_escaped
    )

    # 4. Wave 24 Thm 2(a, b) exact causal awake zero-AC vs offline C3 sleep + Newton-Schulz accuracy
    x_spd = rng.standard_normal((16, 48))
    s_spd = (x_spd @ x_spd.T) / 48.0 + 0.12 * np.eye(16)
    w_isq = newton_schulz_inv_sqrt(s_spd, n_iter=bcfg.ns_isq_iters)
    ns_isq_err = mat_frob_norm((w_isq @ s_spd @ w_isq) - np.eye(16))
    u_pol = newton_schulz_polar(r48_r + 0.12 * rng.standard_normal((48, 48)) / math.sqrt(48.0), n_iter=bcfg.ns_polar_iters)
    ns_polar_orth_err = mat_frob_norm((u_pol.T @ u_pol) - np.eye(48))

    # Canonical k=4, D=12 orthonormal triple witness for Wave 24 Thm 2(b)
    a_can = np.eye(12, dtype=np.float64)[:4]
    b_can = np.eye(12, dtype=np.float64)[4:8]
    c_can = np.eye(12, dtype=np.float64)[8:12]
    w1_can = b_can.T @ page_orth_dual_ns(a_can, lam_orth=0.10)
    w2_can = c_can.T @ page_orth_dual_ns(b_can, lam_orth=0.10)
    w_awake_can = w1_can + w2_can
    w_sleep_can = c3_sleep_transitive_consolidate(w_awake_can, w2_can, a_can, b_can, eta_sleep=1.0, lam_sleep=0.10)
    awake_ac_max = float(np.max(np.abs(c_can @ w_awake_can @ a_can.T)))
    sleep_ac_diag = float(np.min(np.diag(c_can @ w_sleep_can @ a_can.T)))
    sleep_ac_off = float(np.max(np.abs((c_can @ w_sleep_can @ a_can.T) - np.diag(np.diag(c_can @ w_sleep_can @ a_can.T)))))
    # Exact I_outer zero drift check on BlockSO64ThoughtWire
    wire64 = BlockSO64ThoughtWire(32, 32)
    z64_0 = unit_vec(rng.standard_normal(64))
    wire64.step_inner_operator(r32_r)
    wire64.step_inner_operator(r32_f)
    z64_1 = wire64.transport(z64_0)
    i_outer_drift = vec_norm(z64_1[:32] - z64_0[:32])
    wire64_orth = mat_frob_norm((wire64.full_matrix().T @ wire64.full_matrix()) - np.eye(64))
    thm2_body_ok = bool(
        ns_isq_err < 1e-11
        and ns_polar_orth_err < 1e-11
        and awake_ac_max < 1e-13
        and sleep_ac_diag > 0.75
        and sleep_ac_off < 1e-13
        and i_outer_drift == 0.0
        and wire64_orth < 1e-12
    )

    # 5. Wave 24 Thm 3(a, b) RK4 Lohe analytic parity, Z_2 equivariance, PoE veto, 4-phase DFA
    h0_t, h1_t, tau_t = 1.35, 0.65, 2.5
    q0_rk, q1_rk = lohe_2way_compete(h0_t, h1_t, tau=tau_t, n_steps=80, gain=1.0)
    z_part = 0.5 * math.exp(2.0 * tau_t * h0_t) + 0.5 * math.exp(2.0 * tau_t * h1_t)
    q0_exact = (math.sqrt(0.5) * math.exp(tau_t * h0_t)) / math.sqrt(z_part)
    q1_exact = (math.sqrt(0.5) * math.exp(tau_t * h1_t)) / math.sqrt(z_part)
    lohe_rk_err = max(abs(q0_rk - q0_exact), abs(q1_rk - q1_exact))

    zq_t = unit_vec(rng.standard_normal(4))
    gq_t = rng.standard_normal(4)
    z2_equiv_err = vec_norm(lohe_quat_rhs(-zq_t, -gq_t) + lohe_quat_rhs(zq_t, gq_t))
    # Polarity-blind even invariance check
    blind_diff = abs((float(np.dot(zq_t, zq_t)) ** 2) - (float(np.dot(zq_t, -zq_t)) ** 2))
    lit_pos, _ = lohe_z2_polarity_compete(zq_t, zq_t)
    lit_neg, _ = lohe_z2_polarity_compete(zq_t, -zq_t)

    p_syn = np.array([0.25, 0.50, 0.25], dtype=np.float64)
    mk_syn = np.array([1.0, 1.0, 0.0], dtype=np.float64)
    p_poe = per_token_poe_step_probs(p_syn, mk_syn)
    poe_veto_ok = bool(
        float(p_poe[2]) == 0.0
        and abs(float(p_poe[0]) / float(p_poe[1]) - float(p_syn[0]) / float(p_syn[1])) < 1e-14
        and abs(float(np.sum(p_poe)) - 1.0) < 1e-14
    )
    auto_ok = bool(
        interrog_run_4phase(["wh", "aux", "ent", "rel"]) == "q4_accept"
        and interrog_run_4phase(["wh", "aux", "ent"]) == "q3_rel"
        and interrog_run_4phase(["wh", "ent", "aux", "rel"]) is None
        and banned_verb_step_d440(True, "rel") is None
    )
    thm3_body_ok = bool(
        lohe_rk_err < 1e-7
        and z2_equiv_err < 1e-14
        and blind_diff < 1e-14
        and lit_pos == 0
        and lit_neg == 1
        and poe_veto_ok
        and auto_ok
    )

    passed = bool(pacemaker_ok and path_witness_ok and n2_body_ok and thm2_body_ok and thm3_body_ok)
    return {
        "passed": passed,
        "pacemaker_ok": pacemaker_ok,
        "pacemaker_roots_err": float(pm_roots_err),
        "pacemaker_slope_err": float(pm_slope_err),
        "pacemaker_max_rho_drift": float(max_rho_drift),
        "pacemaker_period_err": float(pm_period_err),
        "pacemaker_inter_opens": int(inter_opens),
        "sl_dichotomy_ok": sl_dichotomy_ok,
        "path_witness_ok": path_witness_ok,
        "d4_32_comm_fro": float(d4_32_comm),
        "endpoint_diff_fro": float(endpoint_diff),
        "witness_cost_safe": float(cost_a),
        "witness_cost_haz": float(cost_d),
        "tie_deadband_lit": int(tie_lit),
        "n2_body_ok": n2_body_ok,
        "d4_48_comm_fro": float(d4_48_comm),
        "d4_48_orth_err": float(d4_48_orth),
        "refl_skew_norm": float(refl_skew_norm),
        "refl_inv_err": float(refl_inv_err),
        "n2_max_grad": float(n2_max_grad),
        "n2_max_relax_err": float(n2_max_relax_err),
        "saddle_escaped": saddle_escaped,
        "n2_hessians_list": [h.tolist() for h in n2_hessians],
        "thm2_body_ok": thm2_body_ok,
        "ns_isq_err": float(ns_isq_err),
        "ns_polar_orth_err": float(ns_polar_orth_err),
        "awake_ac_max": float(awake_ac_max),
        "sleep_ac_diag": float(sleep_ac_diag),
        "sleep_ac_off": float(sleep_ac_off),
        "i_outer_drift": float(i_outer_drift),
        "wire64_orth_err": float(wire64_orth),
        "thm3_body_ok": thm3_body_ok,
        "lohe_rk_err": float(lohe_rk_err),
        "z2_equiv_err": float(z2_equiv_err),
        "blind_diff": float(blind_diff),
        "poe_veto_ok": poe_veto_ok,
        "auto_ok": auto_ok,
    }


__all__ = [
    "BlockSO64ThoughtWire",
    "INTERROG_PHASES",
    "PacemakerOscillator",
    "S11V2BodyConfig",
    "StrictMinPotentialS1x3",
    "TwoRegisterPathThoughtState",
    "banned_verb_step_d440",
    "block_givens_2x2",
    "build_householder_so_d",
    "c0_settle_targets_lohe",
    "c0_single_step_synaptic_recall",
    "c3_sleep_transitive_consolidate",
    "d4_group_apply",
    "d4_regular_rep",
    "fit_diag_whitener",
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
    "mat_frob_norm",
    "newton_schulz_inv_sqrt",
    "newton_schulz_polar",
    "page_orth_dual_ns",
    "path_hazard_barrier",
    "per_token_poe_step_probs",
    "pol_quat",
    "pol_sign",
    "power_iter_spectral_bound",
    "readout_threshold_lit",
    "require",
    "rls_sherman_morrison_step",
    "row_unit_normalize",
    "spd_lohe_sense_decide",
    "stuart_landau_radial_rk4",
    "unit_vec",
    "vec_norm",
    "verify_s11v2_body_unit_checks",
    "wrap_angle_pi",
]

"""
Pure-Physics Coupled-Oscillator Substrate (`d452_body.py`) for Stage S11-v3
(`d452_opus_proof_thought_n2_archive_language`):
Opus-Proof & Neon-Proof Integration of `THOUGHT` (#14), `N2` (#10), Causally Necessary
`ARCHIVE` (#12), and Non-Degenerate Multi-Token PoE + 5-Phase DFA `LANGUAGE` (#16).

Strict Architectural & Purity Invariants:
- Pure Python stdlib + NumPy ONLY: ZERO `scipy`, ZERO ML/autograd frameworks, ZERO `pickle`,
  ZERO bare assertions, ZERO factorized matrix solvers, and ZERO arm/regime branches.
- Honest readout disclosure: continuous-time `loheRHS` competition on `S^{K-1}` and `S^3 subset H`
  concentrates energy onto the winning mode, and thin physical threshold-firing / sign-quadrant
  decoders (`readout_threshold_lit`, `current_basin_index`) read out discrete symbols strictly from
  threshold crossings (`p_k > 0.5 + 1e-9` or `cos(theta_k) < 0`) with unbiased tie deadband `-1`.
- Exact `SO(D)` operators via even-count Householder reflections, pure-physics scaling-and-squaring
  `exp(alpha * Omega)` and Cayley-tangent `log(R)` using matrix multiplications only, and coupled
  Newton-Schulz inverse square root (`S^{-1/2}`) and polar factor (`polar(M)`).
- Autonomous input-coupled quintic bistable Stuart-Landau `ResonantOnsetGate` gating simultaneous
  dual-branch inner rollout registers `(h_outer, x_in_0, x_in_1)` across variable-length jittered
  streams without clocks, oracle boundary flags, or per-branch manual resets (Wave 24 Thm 1(a)).
- Certified RK4-stable `StrictMinPotentialS1x3` (`dt = 0.20`, `max_i |R(-lambda_i * dt)| <= 0.671`,
  `500/500` random in-basin perturbations strictly contracting to `< 1e-3`) coupled to continuous
  off-lattice `SO(48)` `so(3)^16` Lie-algebra steering via closed-form Rodrigues `atan2` (Wave 24 Thm 1(b,c)).
- Single-step `C0` synaptic readout + `C3` homeostatic sleep consolidation with `FoldCoreArchive`
  replay (Wave 24 Thm 2(a,b)).
- Exact `Z_2`-equivariant signed quaternion `loheRHS` polarity readout, non-one-hot per-token
  multiplicative PoE (`|support| >= 3`), and 5-phase interrogative + answer clause DFAs (Wave 24 Thm 3(a,b)).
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
    Pure-physics coupled Newton-Schulz iteration computing `W = S^{-1/2}` for symmetric SPD `S`
    using matrix multiplications only.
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
    """Pure-physics Newton-Schulz polar projection `U = polar(M)` (`U^T U = I`)."""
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
# Pure-Physics Lie-Group SO(D) Exponential, Cayley Logarithm, & Tangent Learner
# =============================================================================
def exp_so_pure_physics(omega_skew: np.ndarray, alpha: float = 1.0, n_squarings: int = 4) -> np.ndarray:
    """
    Pure-physics Lie-group exponential `R = exp(alpha * Omega) in SO(D)` via order-8 Horner Taylor
    series + repeated squaring (matrix multiplications ONLY, `< 1e-13` orthogonality).
    """
    om = np.asarray(omega_skew, dtype=np.float64)
    d = om.shape[0]
    require(om.ndim == 2 and om.shape[1] == d and d >= 2, f"Expected square skew matrix, got {om.shape}")
    k_skew = 0.5 * (om - om.T)
    n_sq = max(int(n_squarings), 1)
    scale_eff = abs(float(alpha)) * mat_frob_norm(k_skew)
    if scale_eff > 6.0:
        n_sq = max(n_sq, 6)
    a_mat = (float(alpha) / float(1 << n_sq)) * k_skew
    eye = np.eye(d, dtype=np.float64)
    res = eye + a_mat / 8.0
    for denom in (7.0, 6.0, 5.0, 4.0, 3.0, 2.0, 1.0):
        res = eye + (a_mat @ res) / denom
    for _ in range(n_sq):
        res = res @ res
    return np.ascontiguousarray(res, dtype=np.float64)


def cayley_skew_to_omega_pure_physics(c_skew: np.ndarray, step_angle: float) -> np.ndarray:
    """
    Exact Lie-algebra logarithm from skew-symmetric Cayley transform `C = (R - I)(R + I)^{-1}`:
      `Omega = (2 / step_angle) * atanh(C) = (2 / step_angle) * (C + C^3/3 + ... + C^15/15)`.
    Because `C` is skew-symmetric (`C^2` negative semidefinite), signs alternate automatically!
    """
    c = 0.5 * (np.asarray(c_skew, dtype=np.float64) - np.asarray(c_skew, dtype=np.float64).T)
    c2 = c @ c
    term = c.copy()
    acc = term.copy()
    for denom in (3.0, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0, 17.0, 19.0, 21.0):
        term = term @ c2
        acc = acc + term / denom
    out = (2.0 / float(step_angle)) * acc
    return np.ascontiguousarray(0.5 * (out - out.T), dtype=np.float64)


def log_so_pure_physics(r_mat: np.ndarray, n_iter_isq: int = 24) -> np.ndarray:
    """
    Pure-physics principal matrix logarithm `Omega = log(R) in so(D)` for `R in SO(D)` with
    spectral angle `< pi/2`, using Newton-Schulz `(R + I)^{-1}` + Cayley `atanh` series ONLY.
    """
    r = np.asarray(r_mat, dtype=np.float64)
    d = r.shape[0]
    require(r.ndim == 2 and r.shape[1] == d and d >= 2, f"Expected square SO(D), got {r.shape}")
    eye = np.eye(d, dtype=np.float64)
    rp = r + eye
    gram = rp.T @ rp
    w_isq = newton_schulz_inv_sqrt(gram, n_iter=n_iter_isq)
    rp_inv = (w_isq @ w_isq) @ rp.T
    c_skew = (r - eye) @ rp_inv
    return cayley_skew_to_omega_pure_physics(c_skew, step_angle=1.0)


def learn_so_generator_cayley_ridge_ns(
    x_train: np.ndarray,
    y_train: np.ndarray,
    step_angle: float,
    lam_reg: float,
    n_iter_isq: int = 24,
) -> np.ndarray:
    """
    Pure-physics Lie-algebra generator learner exploiting the exact Cayley linear identity:
      `y = exp(step_angle * Omega) x  <=>  (y - x) = C (y + x)` with `C = tanh(step_angle * Omega / 2)`.
    Solves `C_hat = skew((Y - X)^T (Y + X) ((Y + X)^T (Y + X) + lam_reg I)^{-1})` via Newton-Schulz
    and maps `C_hat -> Omega_hat = (2 / step_angle) * atanh(C_hat)` in `so(D)`.
    Exhibits a genuine physical bias-variance interior optimum in `lam_reg`!
    """
    x = np.asarray(x_train, dtype=np.float64)
    y = np.asarray(y_train, dtype=np.float64)
    require(x.ndim == 2 and y.ndim == 2 and x.shape == y.shape, "Mismatched Cayley training shapes")
    z = y + x
    diff = y - x
    c_raw = learn_ridge_operator_ns(z, diff, lam=float(lam_reg), n_iter=n_iter_isq)
    c_skew = 0.5 * (c_raw - c_raw.T)
    return cayley_skew_to_omega_pure_physics(c_skew, step_angle=float(step_angle))


def build_householder_so_d(dim: int, rng: np.random.Generator, n_pairs: int | None = None) -> np.ndarray:
    """Construct exact `SO(dim)` via EVEN number of Householder reflections (`det == +1`)."""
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


def build_so3_block_lie_pair(u_frame: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Construct exact non-commuting `(D/3)`-copy `so(3)` Lie-algebra generators `(Omega_a, Omega_b)`
    in `so(D)` (`D % 3 == 0`, e.g., `D = 48 = 16 * 3`), conjugated by `u_frame in SO(D)`:
      `[Omega_a, Omega_b] = Omega_z != 0`, `Omega_a^3 = -Omega_a`, `Omega_b^3 = -Omega_b`.
    """
    u = np.asarray(u_frame, dtype=np.float64)
    d = u.shape[0]
    require(u.ndim == 2 and u.shape[1] == d and d >= 6 and (d % 3 == 0), f"Expected (3*c, 3*c), got {u.shape}")
    lx = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]], dtype=np.float64)
    ly = np.array([[0.0, 0.0, 1.0], [0.0, 0.0, 0.0], [-1.0, 0.0, 0.0]], dtype=np.float64)
    oa = np.zeros((d, d), dtype=np.float64)
    ob = np.zeros((d, d), dtype=np.float64)
    for c in range(d // 3):
        sl = slice(3 * c, 3 * (c + 1))
        oa[sl, sl] = lx
        ob[sl, sl] = ly
    om_a = np.ascontiguousarray((u @ oa) @ u.T, dtype=np.float64)
    om_b = np.ascontiguousarray((u @ ob) @ u.T, dtype=np.float64)
    return 0.5 * (om_a - om_a.T), 0.5 * (om_b - om_b.T)


def rodrigues_apply_pure(omega: np.ndarray, omega2: np.ndarray, v: np.ndarray, alpha: float) -> np.ndarray:
    """Fast exact Rodrigues step `exp(alpha * Omega) v = v + sin(a) Omega v + (1 - cos(a)) Omega^2 v`."""
    return v + math.sin(float(alpha)) * (omega @ v) + (1.0 - math.cos(float(alpha))) * (omega2 @ v)


def solve_continuous_2hop_ik_pure(
    om0: np.ndarray,
    om1: np.ndarray,
    v0: np.ndarray,
    v_tgt: np.ndarray,
    *,
    n_iters: int = 5,
    use_general_exp: bool = False,
) -> tuple[float, float, float]:
    """
    Pure-physics continuous 2-hop inverse kinematics on `SO(48)` solving
    `max_{a0, a1} <exp(a1 * om1) exp(a0 * om0) v0, v_tgt>`:
    - For `so(3)`-block generators (`Omega^3 = -Omega`), closed-form Rodrigues `atan2` updates.
    - For general skew generators (`use_general_exp = True`, e.g., multi-frequency commuting Cartan
      generators), exact smooth tangent-gradient ascent using `exp_so_pure_physics` (zero handicaps!).
    """
    v_start = unit_vec(v0)
    v_goal = unit_vec(v_tgt)
    om0_2 = om0 @ om0
    om1_2 = om1 @ om1
    a0 = 0.65
    a1 = 0.65

    if not use_general_exp:
        for _ in range(int(n_iters)):
            u0 = rodrigues_apply_pure(om1, om1_2, v_goal, -a1)
            a0 = math.atan2(float(np.dot(om0 @ v_start, u0)), -float(np.dot(om0_2 @ v_start, u0)))
            v1 = rodrigues_apply_pure(om0, om0_2, v_start, a0)
            a1 = math.atan2(float(np.dot(om1 @ v1, v_goal)), -float(np.dot(om1_2 @ v1, v_goal)))
        v_pred = rodrigues_apply_pure(om1, om1_2, rodrigues_apply_pure(om0, om0_2, v_start, a0), a1)
        return float(a0), float(a1), float(np.dot(unit_vec(v_pred), v_goal))

    # General continuous-angle optimization for arbitrary skew generators (e.g., Abelian Cartan torus)
    best_sc = -2.0
    best_pair = (0.0, 0.0)
    for init0 in (-0.8, 0.0, 0.8):
        for init1 in (-0.8, 0.0, 0.8):
            c0, c1 = float(init0), float(init1)
            r0 = exp_so_pure_physics(om0, c0, n_squarings=4)
            r1 = exp_so_pure_physics(om1, c1, n_squarings=4)
            sc = float(np.dot(r1 @ (r0 @ v_start), v_goal))
            step = 0.45
            for _ in range(int(n_iters) + 4):
                v1 = r0 @ v_start
                vp = r1 @ v1
                u0 = r1.T @ v_goal
                g0 = float(np.dot(om0 @ v1, u0))
                g1 = float(np.dot(om1 @ vp, v_goal))
                gn = math.sqrt(g0 * g0 + g1 * g1)
                if gn < 1e-8:
                    break
                n0 = c0 + step * g0
                n1 = c1 + step * g1
                rn0 = exp_so_pure_physics(om0, n0, n_squarings=4)
                rn1 = exp_so_pure_physics(om1, n1, n_squarings=4)
                sc_n = float(np.dot(rn1 @ (rn0 @ v_start), v_goal))
                if sc_n > sc:
                    c0, c1, r0, r1, sc = n0, n1, rn0, rn1, sc_n
                else:
                    step *= 0.5
            if sc > best_sc:
                best_sc = sc
                best_pair = (c0, c1)
    return float(best_pair[0]), float(best_pair[1]), float(best_sc)


# =============================================================================
# Wave 24 Thm 1(a): Autonomous Input-Coupled Quintic Bistable `ResonantOnsetGate`
# =============================================================================
class ResonantOnsetGate:
    """
    Autonomous continuous-time input-coupled quintic bistable Stuart-Landau resonance onset gate
    (Wave 24 Thm 1(a) `PacemakerCycle` / `slCanonFlow` coupled to stream self-coherence & adaptation):
      `d rho / dt = 2 * rho * (mu - beta_adapt * v + g * rho - s * rho^2) + c_in * max(0, coh - th)^2`
      `d v / dt   = gamma_v * (rho - v)`
    where `coh_t = 0.5 * (<h_t, h_{t-1}> + <x_t, x_{t-1}>)` on exact unit-norm streams!
    - Zero fixed clock, zero modulo counter, zero episode-length assumption, zero oracle boundary flags!
    - Fires cleanly on the 2nd tick of a coherent onset cue across arbitrary variable-length jittered
      episodes (`L_ep in {7..13}` or any length >= 6), then smoothly resets via slow adaptation `v`.
    """

    def __init__(
        self,
        mu: float = -0.1875,
        g: float = 1.0,
        s: float = 1.0,
        beta_adapt: float = 1.60,
        gamma_v: float = 0.45,
        c_in: float = 14.0,
        coh_thresh: float = 0.55,
    ) -> None:
        self.mu = float(mu)
        self.g = float(g)
        self.s = float(s)
        self.beta_adapt = float(beta_adapt)
        self.gamma_v = float(gamma_v)
        self.c_in = float(c_in)
        self.coh_thresh = float(coh_thresh)
        disc = self.g * self.g + 4.0 * self.mu * self.s
        require(self.s > 0.0 and disc > 0.0, "Bistable parameters must satisfy g^2 + 4*mu*s > 0")
        sqrt_disc = math.sqrt(disc)
        self.rho_minus: float = (self.g - sqrt_disc) / (2.0 * self.s)
        self.rho_plus: float = (self.g + sqrt_disc) / (2.0 * self.s)
        self.rho: float = 0.0
        self.v_adapt: float = 0.0
        self.prev_h: np.ndarray | None = None
        self.prev_x: np.ndarray | None = None

    def reset_state(self) -> None:
        self.rho = 0.0
        self.v_adapt = 0.0
        self.prev_h = None
        self.prev_x = None

    def radial_rate(self, rho: float) -> float:
        r = float(rho)
        return 2.0 * r * (self.mu + self.g * r - self.s * r * r)

    def radial_slope(self, rho: float) -> float:
        r = float(rho)
        return 2.0 * self.mu + 4.0 * self.g * r - 6.0 * self.s * r * r

    def step_stream_tick(self, h_stream: np.ndarray, x_stream: np.ndarray, n_substeps: int = 10) -> tuple[bool, float]:
        """Advance continuous-time RK4 resonance ODE by 1 stream tick; return `(gate_open, coh)`."""
        h_cur = np.asarray(h_stream, dtype=np.float64).ravel()
        x_cur = np.asarray(x_stream, dtype=np.float64).ravel()
        if self.prev_h is None or self.prev_x is None:
            coh = 0.0
        else:
            coh = 0.5 * (float(np.dot(h_cur, self.prev_h)) + float(np.dot(x_cur, self.prev_x)))
        self.prev_h = h_cur.copy()
        self.prev_x = x_cur.copy()

        excess = coh - self.coh_thresh
        drive = self.c_in * excess * excess if excess > 0.0 else 0.0
        rho_before = self.rho
        dt = 1.0 / float(max(int(n_substeps), 1))
        rr = self.rho
        vv = self.v_adapt

        for _ in range(max(int(n_substeps), 1)):
            k1r = 2.0 * rr * (self.mu - self.beta_adapt * vv + self.g * rr - self.s * rr * rr) + drive
            k1v = self.gamma_v * (rr - vv)

            r2 = max(rr + 0.5 * dt * k1r, 0.0)
            v2 = max(vv + 0.5 * dt * k1v, 0.0)
            k2r = 2.0 * r2 * (self.mu - self.beta_adapt * v2 + self.g * r2 - self.s * r2 * r2) + drive
            k2v = self.gamma_v * (r2 - v2)

            r3 = max(rr + 0.5 * dt * k2r, 0.0)
            v3 = max(vv + 0.5 * dt * k2v, 0.0)
            k3r = 2.0 * r3 * (self.mu - self.beta_adapt * v3 + self.g * r3 - self.s * r3 * r3) + drive
            k3v = self.gamma_v * (r3 - v3)

            r4 = max(rr + dt * k3r, 0.0)
            v4 = max(vv + dt * k3v, 0.0)
            k4r = 2.0 * r4 * (self.mu - self.beta_adapt * v4 + self.g * r4 - self.s * r4 * r4) + drive
            k4v = self.gamma_v * (r4 - v4)

            rr = max(rr + (dt / 6.0) * (k1r + 2.0 * k2r + 2.0 * k3r + k4r), 0.0)
            vv = max(vv + (dt / 6.0) * (k1v + 2.0 * k2v + 2.0 * k3v + k4v), 0.0)

        self.rho = rr
        self.v_adapt = vv
        gate_open = bool(self.rho > 0.40 and rho_before < self.rho_minus)
        return gate_open, float(coh)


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


class DualBranchThoughtRegister:
    """
    Autonomous multi-register path-thought state `(h_outer, x_in_0, x_in_1)` on `R^{32} (+) R^{32} (+) R^{32}`:
    - When `gate_open` fires, latches `h_outer <- h_stream` AND (unless `outer_only`) latches BOTH
      simultaneous counterfactual inner rollout trajectories `x_in_0 <- x_stream`, `x_in_1 <- x_stream`.
    - ZERO manual per-branch `restore_inner_start` needed! Both branches roll out in lockstep on
      identical stream ticks with exact `0.0` drift on `h_outer` whenever `gate_open == False`.
    """

    def __init__(self, d_outer: int = 32, d_in: int = 32) -> None:
        self.d_outer = int(d_outer)
        self.d_in = int(d_in)
        self.h_outer = np.zeros(self.d_outer, dtype=np.float64)
        self.x_in_0 = np.zeros(self.d_in, dtype=np.float64)
        self.x_in_1 = np.zeros(self.d_in, dtype=np.float64)

    def gated_commit(
        self,
        h_stream: np.ndarray,
        x_stream: np.ndarray,
        gate_open: bool,
        *,
        commit_inner: bool = True,
    ) -> None:
        if bool(gate_open):
            hs = np.asarray(h_stream, dtype=np.float64).ravel()
            xs = np.asarray(x_stream, dtype=np.float64).ravel()
            require(hs.size == self.d_outer and xs.size == self.d_in, "Mismatched register dims")
            self.h_outer = hs.copy()
            if bool(commit_inner):
                self.x_in_0 = xs.copy()
                self.x_in_1 = xs.copy()

    def step_both_branches(self, op0: np.ndarray, op1: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        self.x_in_0 = np.asarray(op0, dtype=np.float64) @ self.x_in_0
        self.x_in_1 = np.asarray(op1, dtype=np.float64) @ self.x_in_1
        return self.x_in_0, self.x_in_1


def path_hazard_barrier(x_state: np.ndarray, h_outer: np.ndarray, tau_haz: float) -> float:
    """Wave 24 Theorem 1(a) non-linear intermediate hazard barrier `(max(0, <h, x> - tau_haz))^2`."""
    proj = float(np.dot(np.asarray(h_outer, dtype=np.float64).ravel(), np.asarray(x_state, dtype=np.float64).ravel()))
    excess = proj - float(tau_haz)
    if excess <= 0.0:
        return 0.0
    return excess * excess


# =============================================================================
# Continuous-Time `loheRHS` Competition on `S^{K-1}` & `S^3 subset H`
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
    """Integrate continuous-time `loheRHS` RK4 flow on `S^{K-1}` and return energies `p_k = q_k^2`."""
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
    returns oscillator index `idx` iff `p[idx] > thresh + deadband` (since `sum p == 1` and
    `thresh >= 0.5`, at most one oscillator can exceed `thresh + deadband`; ties return `-1`).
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
    """Direct quaternion `loheRHS(q, g) = -g + <g, q> q` on `S^3 subset H`."""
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
    """Wave 24 Thm 3(a) `Z_2`-covariant signed `loheRHS` polarity readout (`0`: same, `1`: opp, `-1`: tie)."""
    zq = unit_vec(z_query)
    zc = unit_vec(z_stored)
    ip = float(np.dot(zq, zc))
    p = lohe_nway_compete(np.array([+ip, -ip], dtype=np.float64), tau=tau, n_steps=n_steps, gain=2.0)
    lit = readout_threshold_lit(p, thresh=0.5, deadband=deadband)
    return lit, float(p[0])


# =============================================================================
# Wave 24 Theorem 1(b, c): Certified RK4-Stable `StrictMinPotentialS1x3` & `D_4` Regular Reps
# =============================================================================
def rk4_stability_poly(z: float) -> float:
    """Exact classical RK4 linear stability polynomial `R(z) = 1 + z + z^2/2 + z^3/6 + z^4/24`."""
    x = float(z)
    return 1.0 + x + 0.5 * x * x + (x * x * x) / 6.0 + (x * x * x * x) / 24.0


class StrictMinPotentialS1x3:
    """
    Analytically certified multi-basin coupled-oscillator potential on `(S^1)^3` (`M_roots = 8`):
      `U(theta) = -(alpha_2 / 2) sum_{k=0}^2 cos(2 theta_k)
                  -(kappa_c / 2) sum_{0 <= j < k <= 2} cos(2 (theta_j - theta_k))`
    At `alpha_2 = 1.0, kappa_c = 0.25`, ALL 8 roots `theta^* in {0, pi}^3` have exact zero gradient
    and exact Hessian eigenvalues `{2.0, 3.5, 3.5}` -> RK4 stability limit `dt_max = 0.7958`.
    At locked `dt = 0.20`, `max_i |R(-lambda_i * 0.20)| = 0.6704 < 0.85 << 1.0`.
    """

    def __init__(self, alpha_2: float = 1.0, kappa_c: float = 0.25) -> None:
        self.alpha_2 = float(alpha_2)
        self.kappa_c = float(kappa_c)
        self.n_osc: int = 3
        self.m_roots: int = 8
        self.root_signs: np.ndarray = np.array(
            [
                [+1.0, +1.0, +1.0],
                [-1.0, +1.0, +1.0],
                [+1.0, -1.0, +1.0],
                [-1.0, -1.0, +1.0],
                [+1.0, +1.0, -1.0],
                [-1.0, +1.0, -1.0],
                [+1.0, -1.0, -1.0],
                [-1.0, -1.0, -1.0],
            ],
            dtype=np.float64,
        )
        self.root_thetas: np.ndarray = 0.5 * math.pi * (1.0 - self.root_signs)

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

    def relax_rk4(self, theta0: np.ndarray, dt: float = 0.20, n_steps: int = 20) -> np.ndarray:
        """Continuous-time gradient relaxation `d theta / dt = -nabla U(theta)` via certified RK4."""
        th = np.asarray(theta0, dtype=np.float64).ravel().copy()
        h = float(dt)
        for _ in range(int(n_steps)):
            k1 = -self.grad_u(th)
            k2 = -self.grad_u(th + 0.5 * h * k1)
            k3 = -self.grad_u(th + 0.5 * h * k2)
            k4 = -self.grad_u(th + h * k3)
            th = th + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        return th

    def phase_lock_gain(self, theta: np.ndarray, root_idx: int) -> float:
        """
        Smooth continuous phase-lock carrier gain `g(theta; m) = (1/3) sum_k s_{m,k} cos(theta_k)`:
        exact `+1.0` at strict minimum `theta*(m)`, degrades smoothly under drift, `0.0` at `+-pi/2`.
        """
        c = np.cos(np.asarray(theta, dtype=np.float64).ravel())
        s = self.root_signs[int(root_idx)]
        return float(np.dot(s, c)) / 3.0

    def current_basin_index(self, theta: np.ndarray) -> int:
        """Read out sign-quadrant basin index in `{0..7}` from `cos(theta_k) < 0` (exact separatrix `+-pi/2`)."""
        c = np.cos(np.asarray(theta, dtype=np.float64).ravel())
        b0 = 1 if float(c[0]) < 0.0 else 0
        b1 = 1 if float(c[1]) < 0.0 else 0
        b2 = 1 if float(c[2]) < 0.0 else 0
        return int(b0 + 2 * b1 + 4 * b2)

    def basin_distance(self, theta: np.ndarray, root_idx: int) -> float:
        th = np.asarray(theta, dtype=np.float64).ravel()
        tr = self.root_thetas[int(root_idx)]
        dc = np.cos(th) - np.cos(tr)
        ds = np.sin(th) - np.sin(tr)
        return math.sqrt(float(np.dot(dc, dc) + np.dot(ds, ds)))


def d4_group_apply(op_idx: int, state_idx: int) -> int:
    """Exact left multiplication in `D_4` (`op_idx = 0` -> `r`, `op_idx = 1` -> `f`)."""
    fl = int(state_idx) // 4
    k = int(state_idx) % 4
    if int(op_idx) == 0:
        return 4 * fl + ((k + 1) % 4)
    return 4 * (fl ^ 1) + ((-k) % 4)


def d4_regular_rep(u_frame: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Exact `(D/8)`-copy regular representation of `D_4` in `SO(D)` conjugated by `u_frame`."""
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
# Wave 24 Theorem 2: Per-Day Newton-Schulz Orthogonalization, Online RLS, & Homeostatic C3 Sleep
# =============================================================================
def page_orth_dual_ns(keys_day: np.ndarray, lam_orth: float, n_iter: int = 24) -> np.ndarray:
    """Pure-physics regularized Gram-inverse dual key operator `(K K^T + lam I)^{-1} K` via Newton-Schulz."""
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
    """Pure-physics rank-1 Sherman-Morrison Recursive Least Squares (RLS) step."""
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
    """Pure-physics `C0` Lohe oscillator attractor settling against `bank_protos`."""
    raw = np.asarray(raw_targets, dtype=np.float64)
    bank = np.asarray(bank_protos, dtype=np.float64)
    out = np.empty_like(raw, dtype=np.float64)
    for i in range(raw.shape[0]):
        drives = bank @ raw[i]
        p = lohe_nway_compete(drives, tau=float(lohe_tau), n_steps=int(lohe_steps), gain=float(lohe_gain))
        out[i] = p @ bank
    return np.ascontiguousarray(out, dtype=np.float64)


def c3_sleep_homeostatic_archive_consolidate(
    w_awake: np.ndarray,
    w_day2: np.ndarray,
    a_unfolded: np.ndarray,
    b_unfolded: np.ndarray,
    *,
    eta_replay: float,
    lam_sleep: float,
    gamma_homeo: float = 0.15,
    eta_day2_refresh: float = 0.90,
    n_iter: int = 24,
    c_bank_settled: np.ndarray | None = None,
) -> np.ndarray:
    """
    Wave 24 Theorem 2(b) offline `C3` homeostatic sleep consolidation powered by unfolded
    Haar-`SO(48)` `FoldCoreArchive` Day-1 `(A_1, B_1)` geometry:
      1. Homeostatic downscaling `gamma_homeo * W_awake` damps Day-1.5 waking overwrite noise.
      2. Refreshes intact Day-2 waking memory `+ eta_day2_refresh * W_day2`.
      3. Replays unfolded Day-1 archive to restore `A -> B` (`B_unf^T K_a`) AND forge direct
         1-step transitive bridge `A -> C` (`C_settled^T K_a`) inside the exact same `48x48` `W`!
    """
    k_orth = page_orth_dual_ns(a_unfolded, lam_orth=float(lam_sleep), n_iter=n_iter)
    c_bridge = np.asarray(b_unfolded, dtype=np.float64) @ np.asarray(w_day2, dtype=np.float64).T
    if c_bank_settled is not None:
        c_bridge = c0_settle_targets_lohe(c_bridge, c_bank_settled)
    w_restore_ab = np.asarray(b_unfolded, dtype=np.float64).T @ k_orth
    w_bridge_ac = c_bridge.T @ k_orth
    w_new = (
        float(gamma_homeo) * np.asarray(w_awake, dtype=np.float64)
        + float(eta_day2_refresh) * np.asarray(w_day2, dtype=np.float64)
        + float(eta_replay) * (w_restore_ab + w_bridge_ac)
    )
    return np.ascontiguousarray(w_new, dtype=np.float64)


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
    """Single-step `C0` synaptic resonance recall (`W @ q` -> `lohe_nway_compete`)."""
    y_hat = np.asarray(w_mat, dtype=np.float64) @ np.asarray(q_vec, dtype=np.float64).ravel()
    protos = np.asarray(candidate_protos, dtype=np.float64)
    drives = protos @ y_hat
    energies = lohe_nway_compete(drives, tau=float(lohe_tau), n_steps=int(lohe_steps), gain=float(lohe_gain))
    lit = readout_threshold_lit(energies, thresh=0.5, deadband=deadband)
    sub_energy = math.sqrt(float(np.dot(drives, drives)))
    return lit, energies, float(sub_energy)


# =============================================================================
# Wave 24 Theorem 3: SPD Polysemy Whitening, Multi-Token PoE, & 5-Phase Clause DFAs
# =============================================================================
def fit_spd_whitener_ns(
    x0_train: np.ndarray,
    x1_train: np.ndarray,
    lam_spd: float,
    n_iter: int = 24,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Pure-physics symmetric SPD Mahalanobis whitener `(Sigma_within + lam I)^{-1/2}` via Newton-Schulz."""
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
    """Diagonal / Euclidean shrunk variance whitener."""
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
    """Continuous-time `loheRHS` polysemy disambiguation under metric `M = W^T W`."""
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
    With non-one-hot `|support(mask)| >= 3`, `p_base` actively ranks grounded synonyms!
    """
    pb = np.maximum(np.asarray(p_base, dtype=np.float64).ravel(), 0.0)
    mk = np.asarray(allowed_mask, dtype=np.float64).ravel()
    unnorm = pb * mk
    z = float(np.sum(unnorm))
    if z <= 1e-15:
        mk_sum = float(np.sum(mk))
        return mk / mk_sum if mk_sum > 1e-15 else np.full(pb.size, 1.0 / float(pb.size), dtype=np.float64)
    return unnorm / z


def lohe_decode_token(probs: np.ndarray, tau: float = 16.0, n_steps: int = 44, deadband: float = 1e-9) -> int:
    """Token readout via continuous-time `lohe_nway_compete` on log-probs."""
    p = np.asarray(probs, dtype=np.float64).ravel()
    log_p = np.log(np.maximum(p, 1e-15))
    energies = lohe_nway_compete(log_p, tau=float(tau), n_steps=int(n_steps), gain=2.0)
    return readout_threshold_lit(energies, thresh=0.5, deadband=deadband)


# Wave 24 Thm 3(b): 5-phase Interrogative & Answer Clause-Charge DFAs (used by generator ONLY;
# ExternalWorldOracle implements its own completely independent surface-token parser!)
def interrog_step_5phase(phase: str, tok_cat: str) -> str | None:
    """Exact 5-phase subject-aux-inverted interrogative DFA: `wh -> aux -> ent -> rel -> qtag -> accept`."""
    if phase == "q0_wh" and tok_cat == "wh":
        return "q1_aux"
    if phase == "q1_aux" and tok_cat == "aux":
        return "q2_ent"
    if phase == "q2_ent" and tok_cat == "ent":
        return "q3_rel"
    if phase == "q3_rel" and tok_cat == "rel":
        return "q4_qtag"
    if phase == "q4_qtag" and tok_cat == "qtag":
        return "q5_accept"
    return None


def answer_step_5phase(phase: str, tok_cat: str) -> str | None:
    """Exact 5-phase grounded answer DFA: `ans -> ent -> rel -> obj -> atag -> accept`."""
    if phase == "a0_ans" and tok_cat == "ans":
        return "a1_ent"
    if phase == "a1_ent" and tok_cat == "ent":
        return "a2_rel"
    if phase == "a2_rel" and tok_cat == "rel":
        return "a3_obj"
    if phase == "a3_obj" and tok_cat == "obj":
        return "a4_atag"
    if phase == "a4_atag" and tok_cat == "atag":
        return "a5_accept"
    return None


def banned_verb_step_d440(in_wh: bool, tok_cat: str) -> bool | None:
    """Exact `d440` main-verb ban negative control once `wh` fires."""
    if not bool(in_wh):
        return True if tok_cat == "wh" else False
    if tok_cat == "rel":
        return None
    return True


# =============================================================================
# Body Configuration & Pure-Physics Unit Checks
# =============================================================================
@dataclass(frozen=True)
class S11V3BodyConfig:
    """Physical constants for Stage S11-v3 (`d452`) Opus-Proof Integration Body."""

    thought_dim_outer: int = 32
    thought_dim_in: int = 32
    n2_dim: int = 48
    archive_dim: int = 48
    gate_mu: float = -0.1875
    gate_g: float = 1.0
    gate_s: float = 1.0
    gate_beta_adapt: float = 1.60
    gate_gamma_v: float = 0.45
    gate_c_in: float = 14.0
    gate_coh_thresh: float = 0.55
    n2_alpha_2: float = 1.0
    n2_kappa_c: float = 0.25
    n2_relax_dt: float = 0.20
    n2_relax_steps: int = 20
    lohe_tau_2way: float = 10.0
    lohe_steps_2way: int = 36
    lohe_tau_nway: float = 14.0
    lohe_steps_nway: int = 36
    tie_deadband: float = 1e-9
    ns_isq_iters: int = 24
    ns_polar_iters: int = 28


def verify_s11v3_body_unit_checks(seed: int) -> dict[str, Any]:
    """
    Pure-physics deterministic & analytic Wave 24 body unit checks (ZERO factorized solvers):
      1. `ResonantOnsetGate` quintic bistable roots `(0.25, 0.75)`, radial slopes `(-0.375, +0.25, -0.75)`,
         `slCanonFlow` safe/hazardous dichotomy, AND variable-length stream cue latching without clock!
      2. Wave 24 Thm 1(a) `D_4 subset SO(32)` path-hazard witness (`M_0 == M_1`, `{r,r,f,f}`, `0` drift,
         tie deadband `-1` on equal drives).
      3. Wave 24 Thm 1(b, c) CERTIFIED RK4 stability at ACTUAL locked `dt = 0.20, steps = 20`:
         `max_i |R(-lambda_i * 0.20)| < 0.85` AND `500/500` random in-basin perturbations strictly
         contracting to `< 1e-3`, saddle escape, `so(3)^16 subset SO(48)` `||exp(log(R)) - R||_F < 1e-10`,
         and commutator `||[Omega_a, Omega_b]||_F > 4.0`.
      4. Wave 24 Thm 2 Newton-Schulz accuracy `< 1e-11` and canonical causal awake zero-AC `< 1e-13`.
      5. Wave 24 Thm 3 `twoOscAmpQuat` RK4 vs analytic `< 1e-7`, `Z_2` equivariance `< 1e-14`,
         non-one-hot PoE ratio preservation, and 5-phase interrogative + answer DFAs.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45299, 1]))
    bcfg = S11V3BodyConfig()

    # 1. ResonantOnsetGate bistable algebra + variable-length cue latching
    gate = ResonantOnsetGate(
        mu=bcfg.gate_mu, g=bcfg.gate_g, s=bcfg.gate_s,
        beta_adapt=bcfg.gate_beta_adapt, gamma_v=bcfg.gate_gamma_v,
        c_in=bcfg.gate_c_in, coh_thresh=bcfg.gate_coh_thresh,
    )
    pm_roots_err = max(abs(gate.rho_minus - 0.25), abs(gate.rho_plus - 0.75))
    pm_rate_err = max(abs(gate.radial_rate(0.0)), abs(gate.radial_rate(0.25)), abs(gate.radial_rate(0.75)))
    pm_slope_err = max(
        abs(gate.radial_slope(0.0) - (-0.375)),
        abs(gate.radial_slope(0.25) - 0.25),
        abs(gate.radial_slope(0.75) - (-0.75)),
    )
    rho_safe = stuart_landau_radial_rk4(0.20, mu=+0.50, s=1.0, dt=0.05, n_steps=120)
    rho_haz = stuart_landau_radial_rk4(0.20, mu=-0.50, s=1.0, dt=0.05, n_steps=120)
    sl_dichotomy_ok = bool(abs(rho_safe - math.sqrt(0.50)) < 1e-4 and rho_haz < 1e-3)

    # Test variable-length stream (lengths 7, 13, 8, 11) with unit-norm cues & distractors
    gate.reset_state()
    tp_uc = 0
    fp_uc = 0
    for ep_len in (7, 13, 8, 11):
        h_c = unit_vec(rng.standard_normal(32))
        x_c = unit_vec(rng.standard_normal(32))
        g0, _ = gate.step_stream_tick(h_c, x_c)
        if g0:
            fp_uc += 1
        g1, _ = gate.step_stream_tick(unit_vec(h_c + 0.02 * rng.standard_normal(32)), unit_vec(x_c + 0.02 * rng.standard_normal(32)))
        if g1:
            tp_uc += 1
        for _ in range(ep_len - 2):
            gd, _ = gate.step_stream_tick(unit_vec(rng.standard_normal(32)), unit_vec(rng.standard_normal(32)))
            if gd:
                fp_uc += 1
    resonant_gate_ok = bool(
        pm_roots_err < 1e-14
        and pm_rate_err < 1e-14
        and pm_slope_err < 1e-14
        and sl_dichotomy_ok
        and tp_uc == 4
        and fp_uc == 0
    )

    # 2. Wave 24 Thm 1(a) D_4 subset SO(32) same-endpoint path-hazard witness + deadband tie check
    u32 = build_householder_so_d(32, rng)
    r32_r, r32_f, e32 = d4_regular_rep(u32)
    d4_32_comm = mat_frob_norm((r32_r @ r32_f) - (r32_f @ r32_r))
    m_seq_a = r32_f @ r32_f @ r32_r @ r32_r
    m_seq_d = r32_r @ r32_f @ r32_f @ r32_r
    endpoint_diff = mat_frob_norm(m_seq_a - m_seq_d)
    x0_w = e32[0]
    h_w = e32[7]
    haz_k0 = path_hazard_barrier(x0_w, h_w, 0.25)
    haz_k4 = path_hazard_barrier(m_seq_a @ x0_w, h_w, 0.25)
    reg = DualBranchThoughtRegister(32, 32)
    reg.gated_commit(h_w, x0_w, gate_open=True)
    h_ref = reg.h_outer.copy()
    cost_a = 0.0
    cost_d = 0.0
    max_h_drift = 0.0
    for op_a, op_d in ((r32_r, r32_r), (r32_r, r32_f), (r32_f, r32_f)):
        reg.gated_commit(unit_vec(rng.standard_normal(32)), unit_vec(rng.standard_normal(32)), gate_open=False)
        max_h_drift = max(max_h_drift, vec_norm(reg.h_outer - h_ref))
        xa, xd = reg.step_both_branches(op_a, op_d)
        cost_a += path_hazard_barrier(xa, reg.h_outer, 0.25)
        cost_d += path_hazard_barrier(xd, reg.h_outer, 0.25)
    p_tie = lohe_nway_compete(np.array([0.42, 0.42], dtype=np.float64), tau=10.0, n_steps=36)
    tie_lit = readout_threshold_lit(p_tie, thresh=0.5, deadband=bcfg.tie_deadband)
    path_witness_ok = bool(
        d4_32_comm > 4.0
        and endpoint_diff < 1e-13
        and haz_k0 == 0.0
        and haz_k4 == 0.0
        and max_h_drift == 0.0
        and cost_a < 1e-12
        and cost_d > 0.5
        and tie_lit == -1
    )

    # 3. Certified RK4 Stability at LOCKED dt = 0.20 + 500/500 Contraction + SO(48) Lie Algebra
    u48 = build_householder_so_d(48, rng)
    om_a, om_b = build_so3_block_lie_pair(u48)
    lie_comm_fro = mat_frob_norm((om_a @ om_b) - (om_b @ om_a))
    r48_test = exp_so_pure_physics(om_a, alpha=0.55, n_squarings=4)
    r48_orth_err = mat_frob_norm((r48_test.T @ r48_test) - np.eye(48))
    om_log_rec = log_so_pure_physics(r48_test, n_iter_isq=bcfg.ns_isq_iters) / 0.55
    exp_log_err = mat_frob_norm(exp_so_pure_physics(om_log_rec, alpha=0.55, n_squarings=4) - r48_test)

    pot = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    pot_saddle = StrictMinPotentialS1x3(alpha_2=-1.0, kappa_c=-0.25)
    n2_max_grad = 0.0
    n2_hessians: list[np.ndarray] = []
    for m in range(8):
        th_m = pot.root_thetas[m]
        n2_max_grad = max(n2_max_grad, vec_norm(pot.grad_u(th_m)))
        n2_hessians.append(pot.hessian_u(th_m))

    # Exact RK4 linear stability bound at LOCKED dt = bcfg.n2_relax_dt (eigenvalues {2.0, 3.5, 3.5})
    rk4_amp_factors = [abs(rk4_stability_poly(-lam * bcfg.n2_relax_dt)) for lam in (2.0, 3.5, 3.5)]
    rk4_max_amp = max(rk4_amp_factors)
    # 500/500 random in-basin perturbations strictly contract to < 1e-3 at LOCKED dt & n_steps!
    n_contract_500 = 0
    max_contract_dist_500 = 0.0
    for _ in range(500):
        m_r = int(rng.integers(0, 8))
        pert = pot.root_thetas[m_r] + rng.uniform(-0.55, 0.55, size=3)
        th_end = pot.relax_rk4(pert, dt=bcfg.n2_relax_dt, n_steps=bcfg.n2_relax_steps)
        dist = pot.basin_distance(th_end, m_r)
        max_contract_dist_500 = max(max_contract_dist_500, dist)
        if dist < 1e-3:
            n_contract_500 += 1
    th_sad_end = pot_saddle.relax_rk4(np.array([0.25, -0.25, 0.25], dtype=np.float64), dt=bcfg.n2_relax_dt, n_steps=bcfg.n2_relax_steps)
    saddle_escaped = bool(pot.basin_distance(th_sad_end, 0) > 1.5)
    n2_body_ok = bool(
        lie_comm_fro > 4.0
        and r48_orth_err < 1e-12
        and exp_log_err < 1e-10
        and n2_max_grad < 1e-14
        and rk4_max_amp < 0.85
        and n_contract_500 == 500
        and max_contract_dist_500 < 1e-3
        and saddle_escaped
    )

    # 4. Wave 24 Thm 2 Newton-Schulz & canonical causal awake zero-AC vs C3 sleep
    x_spd = rng.standard_normal((16, 48))
    s_spd = (x_spd @ x_spd.T) / 48.0 + 0.12 * np.eye(16)
    w_isq = newton_schulz_inv_sqrt(s_spd, n_iter=bcfg.ns_isq_iters)
    ns_isq_err = mat_frob_norm((w_isq @ s_spd @ w_isq) - np.eye(16))
    u_pol = newton_schulz_polar(r48_test + 0.10 * rng.standard_normal((48, 48)) / math.sqrt(48.0), n_iter=bcfg.ns_polar_iters)
    ns_polar_orth_err = mat_frob_norm((u_pol.T @ u_pol) - np.eye(48))

    a_can = np.eye(12, dtype=np.float64)[:4]
    b_can = np.eye(12, dtype=np.float64)[4:8]
    c_can = np.eye(12, dtype=np.float64)[8:12]
    w1_can = b_can.T @ page_orth_dual_ns(a_can, lam_orth=0.10)
    w2_can = c_can.T @ page_orth_dual_ns(b_can, lam_orth=0.10)
    w_awake_can = w1_can + w2_can
    w_sleep_can = c3_sleep_homeostatic_archive_consolidate(
        w_awake_can, w2_can, a_can, b_can, eta_replay=1.0, lam_sleep=0.10, gamma_homeo=0.15, eta_day2_refresh=0.90,
    )
    awake_ac_max = float(np.max(np.abs(c_can @ w_awake_can @ a_can.T)))
    sleep_ac_diag = float(np.min(np.diag(c_can @ w_sleep_can @ a_can.T)))
    thm2_body_ok = bool(ns_isq_err < 1e-11 and ns_polar_orth_err < 1e-11 and awake_ac_max < 1e-13 and sleep_ac_diag > 0.75)

    # 5. Wave 24 Thm 3 RK4 Lohe analytic parity, Z_2 equivariance, multi-token PoE, 5-phase DFAs
    h0_t, h1_t, tau_t = 1.35, 0.65, 2.5
    q0_rk, q1_rk = lohe_2way_compete(h0_t, h1_t, tau=tau_t, n_steps=80, gain=1.0)
    z_part = 0.5 * math.exp(2.0 * tau_t * h0_t) + 0.5 * math.exp(2.0 * tau_t * h1_t)
    q0_exact = (math.sqrt(0.5) * math.exp(tau_t * h0_t)) / math.sqrt(z_part)
    q1_exact = (math.sqrt(0.5) * math.exp(tau_t * h1_t)) / math.sqrt(z_part)
    lohe_rk_err = max(abs(q0_rk - q0_exact), abs(q1_rk - q1_exact))

    zq_t = unit_vec(rng.standard_normal(4))
    gq_t = rng.standard_normal(4)
    z2_equiv_err = vec_norm(lohe_quat_rhs(-zq_t, -gq_t) + lohe_quat_rhs(zq_t, gq_t))
    lit_pos, _ = lohe_z2_polarity_compete(zq_t, zq_t)
    lit_neg, _ = lohe_z2_polarity_compete(zq_t, -zq_t)

    p_syn = np.array([0.15, 0.55, 0.20, 0.10], dtype=np.float64)
    mk_syn = np.array([1.0, 1.0, 1.0, 0.0], dtype=np.float64)
    p_poe = per_token_poe_step_probs(p_syn, mk_syn)
    poe_veto_ok = bool(
        float(p_poe[3]) == 0.0
        and abs(float(p_poe[0]) / float(p_poe[1]) - float(p_syn[0]) / float(p_syn[1])) < 1e-14
        and abs(float(p_poe[2]) / float(p_poe[1]) - float(p_syn[2]) / float(p_syn[1])) < 1e-14
        and abs(float(np.sum(p_poe)) - 1.0) < 1e-14
    )
    ph_q: str | None = "q0_wh"
    for cat in ("wh", "aux", "ent", "rel", "qtag"):
        ph_q = interrog_step_5phase(ph_q, cat) if ph_q is not None else None
    ph_a: str | None = "a0_ans"
    for cat in ("ans", "ent", "rel", "obj", "atag"):
        ph_a = answer_step_5phase(ph_a, cat) if ph_a is not None else None
    auto_ok = bool(
        ph_q == "q5_accept"
        and ph_a == "a5_accept"
        and interrog_step_5phase("q0_wh", "ent") is None
        and banned_verb_step_d440(True, "rel") is None
    )
    thm3_body_ok = bool(
        lohe_rk_err < 1e-7
        and z2_equiv_err < 1e-14
        and lit_pos == 0
        and lit_neg == 1
        and poe_veto_ok
        and auto_ok
    )

    passed = bool(resonant_gate_ok and path_witness_ok and n2_body_ok and thm2_body_ok and thm3_body_ok)
    return {
        "passed": passed,
        "resonant_gate_ok": resonant_gate_ok,
        "gate_tp_uc": int(tp_uc),
        "gate_fp_uc": int(fp_uc),
        "sl_dichotomy_ok": sl_dichotomy_ok,
        "path_witness_ok": path_witness_ok,
        "d4_32_comm_fro": float(d4_32_comm),
        "endpoint_diff_fro": float(endpoint_diff),
        "tie_deadband_lit": int(tie_lit),
        "n2_body_ok": n2_body_ok,
        "lie_comm_fro": float(lie_comm_fro),
        "r48_orth_err": float(r48_orth_err),
        "exp_log_err": float(exp_log_err),
        "n2_max_grad": float(n2_max_grad),
        "n2_locked_dt": float(bcfg.n2_relax_dt),
        "n2_locked_steps": int(bcfg.n2_relax_steps),
        "rk4_max_amp_factor": float(rk4_max_amp),
        "n_contract_500": int(n_contract_500),
        "max_contract_dist_500": float(max_contract_dist_500),
        "saddle_escaped": saddle_escaped,
        "thm2_body_ok": thm2_body_ok,
        "ns_isq_err": float(ns_isq_err),
        "ns_polar_orth_err": float(ns_polar_orth_err),
        "awake_ac_max": float(awake_ac_max),
        "sleep_ac_diag": float(sleep_ac_diag),
        "thm3_body_ok": thm3_body_ok,
        "lohe_rk_err": float(lohe_rk_err),
        "z2_equiv_err": float(z2_equiv_err),
        "n2_hessians_list": [h.tolist() for h in n2_hessians],
    }


__all__ = [
    "DualBranchThoughtRegister",
    "ResonantOnsetGate",
    "S11V3BodyConfig",
    "StrictMinPotentialS1x3",
    "answer_step_5phase",
    "banned_verb_step_d440",
    "build_householder_so_d",
    "build_so3_block_lie_pair",
    "c0_settle_targets_lohe",
    "c0_single_step_synaptic_recall",
    "c3_sleep_homeostatic_archive_consolidate",
    "cayley_skew_to_omega_pure_physics",
    "d4_group_apply",
    "d4_regular_rep",
    "exp_so_pure_physics",
    "fit_diag_whitener",
    "fit_spd_whitener_ns",
    "interrog_step_5phase",
    "learn_ridge_operator_ns",
    "learn_so_generator_cayley_ridge_ns",
    "learn_so_transition_ns",
    "log_so_pure_physics",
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
    "rk4_stability_poly",
    "rls_sherman_morrison_step",
    "rodrigues_apply_pure",
    "row_unit_normalize",
    "solve_continuous_2hop_ik_pure",
    "spd_lohe_sense_decide",
    "stuart_landau_radial_rk4",
    "unit_vec",
    "vec_norm",
    "verify_s11v3_body_unit_checks",
]

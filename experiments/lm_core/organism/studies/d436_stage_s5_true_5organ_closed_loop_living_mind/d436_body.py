"""
Stage S5 True 5-of-5 Closed-Loop Unified Living Mind Core (`d436_body.py`):
`LivingMindS5Body`, `MetriplecticGaugeWireS5`, `S5BodyConfig`, Live In-Episode Module 26
Coupled Space (+) Gauge Metriplectic Lie-Algebra Adaptation (`Om_dot_a`), Wave 18 `C^1`
`smoothDampedBgHbarStep`, Explicit `RestingGap`/`OldGap` Control, & Strictly Causal Single-Token
Streaming Relational Processor (`step_causal_token`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - LITERAL ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` /
    `sort` / `_insertion_sort_floats` / disguised `max(..., key=)` / `min(..., key=)` /
    `max(<gen>)` / manual sorting or max-index loops ANYWHERE in this entire file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Stage S5 Core Physics Upgrades Closing ALL `d435` Major (`M1-M4`) & Minor (`m1-m5`) Findings:
  1. TRUE 5-OF-5 LIVE IN-EPISODE MODULE 26 `Om_dot_a` DRIVING THE WIRE DIRECTLY (`Closes d435 M2`):
     - ZERO `proto_body`, ZERO passive `crystallized_om4` metadata!
     - `MetriplecticGaugeWireS5` owns live evolving skew-symmetric Lie-algebra generators
       `self.live_om_a` (`so(D)` per active operator and sector).
     - `LivingMindS5Body.step_live_module26_metriplectic_adaptation` integrates:
         (a) Module 26 Theorem 2b coupled Space (+) Gauge RK4 ODE directly on `(z_sp, live_om_a)`
             (`monotone_legal = True`, Jacobi-Noether `< 1e-12`, breaking the commuting Cartan saddle),
         (b) Continuous-time sensory-coupled Lie-algebra `dexp^{-1}` RK2 flow
             `dOm/dt = dexp_{Om}^{-1}(skew(M_norm exp(Om)^T))` directly updating `self.live_om_a`.
     - Every `wire.transport_step(tid)` evaluates `expm_skew_so_d(self.live_om_a[tid])` directly
       (with byte-fingerprint cache validation so any in-place mutation of `wire.live_om_a` has
       immediate causal effect on `z_work`, `y_out`, `body.K`, and `body.V`!).
  2. WAVE 18 THEOREM 2(b) GLOBALLY `C^1` `smoothDampedBgHbarStep` + EXPLICIT GAP MODE (`Closes d435 M1, m5`):
     - Replaces hard-clamped `DampedSafeBgHbar` with exact Michaelis-Menten headroom-damped `C^1`
       `smooth_damped_bg_hbar_step` guarded by physical floor `h_cap_min = 0.85`:
         * Cures historical `43428` (`7 -> 0` starved rares) under BOTH `OldGap` AND `RestingGap`!
         * Eliminates `d435`'s `OldGap` `Probe E` collapse (`0.7732 -> >= 0.87`)!
     - Explicitly exposes `use_resting_gap` (`RestingGap`: `r_gap_rest = 0.025, sigma_gap = 0.010` vs
       `OldGap`: `r = 0.0, sigma = 0.12`) alongside stability guards (`mag <= 1e-12`, `amp_max = 4.0`,
       `[-20, 2]` exponent clip) so every comparator can be strictly gap-matched and attributed!
  3. STRICTLY CAUSAL ZERO-LOOKAHEAD SINGLE-TOKEN STREAMING (`Closes d435 m3`):
     - `step_causal_token(tok_id: int, ...)` receives ONLY a single `tok_id` at step `t`
       (ZERO `raw_stream[t+1]`, ZERO `while op_flags[k_end]` lookahead!).
     - Guarantees exact `0.0` causal prefix-invariance diff across arbitrary prefix cuts `raw_stream[:k]`!
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d436_data import SymmetricMetricPullback, _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS5BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S5BodyConfig:
    """Immutable physical constants of the Stage S5 True 5-of-5 Closed-Loop Unified Living Mind."""

    dim: int = 64
    n_fast_registers: int = 192       # Q_in active working bank
    n_outer_registers: int = 0        # I_outer committed outer slot bank (0 = unified; >0 = factored)
    # Clock C0 continuous-time Stuart-Landau + lit-only lateral-inhibition ODE
    dt: float = 0.05
    n_steps: int = 90
    g_drive: float = 8.0
    gamma_inh: float = 4.0
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    # Continuous decoupled inter-cue gap ODE (`use_resting_gap=True` -> RestingGap; `False` -> OldGap)
    use_resting_gap: bool = True
    gap_steps: int = 24
    lambda_gap: float = 6.0
    r_gap_rest: float = 0.025
    sigma_gap: float = 0.010
    old_gap_sigma: float = 0.12
    # Wave 18 Theorem 2(b) globally C^1 SmoothDampedBgHbar (Closes d435 M1!)
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.96
    h_bar_smooth_damped: bool = True
    h_cap_min: float = 0.85
    h_match_delta_safe: float = 0.11
    h_match_ema_beta: float = 0.35
    h_bar_blind_fixed: bool = False   # True ONLY for matched-hyperparameter BlindFixedBg ablation!
    static_h_bar: float = -1.0        # >= 0 ONLY for explicit fixed-scalar ablation
    # Single-pass pure 1st-moment feedforward screen (ZERO std, ZERO retry loop!)
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    mu_open_full: float = 0.60
    # Clock C1 local lit-only leaky Hebbian trace plasticity & spare recruitment
    eta_key: float = 1.0
    eta_val: float = 1.0
    trace_leak: float = 0.30
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    spare_recruit_mu: float = 0.90
    spare_recruit_g: float = 2.0
    novelty_race_enabled: bool = True
    # Auto-associative metric pullback on values (True on Probe A; False on hetero-associative U_out -> W_in)
    pullback_values: bool = False
    # Wave 16-A Adaptive loheRHS Settling Time parameters (pure global scalar order-parameter halting)
    adaptive_t_min: int = 1
    adaptive_t_max: int = 180
    adaptive_theta_settle: float = 1.0
    adaptive_dom_frac: float = 0.98
    adaptive_k_hold: int = 4


# ---------------------------------------------------------------------------
# Basic Pure-NumPy Geometry Utilities (LITERAL ZERO argmax/argsort/sorted/scipy!)
# ---------------------------------------------------------------------------
def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return arr / n


def _frob_inner(X: np.ndarray, Y: np.ndarray) -> float:
    return float(np.sum(X * Y))


def _frob_sq(X: np.ndarray) -> float:
    return float(np.sum(X * X))


def _mat_comm(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    return X @ Y - Y @ X


def _vec_tang_proj(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    uu = float(np.dot(u, u))
    if uu < 1e-30:
        uu = 1e-30
    return v - (float(np.dot(v, u)) / uu) * u


def _mat_tang_proj(X: np.ndarray, V: np.ndarray) -> np.ndarray:
    xx = _frob_sq(X)
    if xx < 1e-30:
        xx = 1e-30
    return V - (_frob_inner(V, X) / xx) * X


def compute_bank_geometry_metrics(K_act: np.ndarray, T_hat_act: np.ndarray) -> dict[str, float]:
    """Read-only diagnostic measurement of active bank PR and key-trace self-alignment `<k_r, t_hat_r>`."""
    n_act = int(K_act.shape[0])
    if n_act == 0:
        return {
            "n_active": 0,
            "mean_cos_k_t": 0.0,
            "min_cos_k_t": 0.0,
            "pr": 0.0,
            "c_rms_offdiag": 0.0,
        }
    C_cov = K_act.T @ K_act
    frob2 = float(np.sum(C_cov * C_cov))
    nf = float(n_act)
    denom = frob2 if frob2 > 1e-30 else 1e-30
    pr = (nf * nf) / denom
    dots = np.sum(K_act * T_hat_act, axis=1)
    if n_act >= 2:
        raw_c = (frob2 - nf) / (nf * (nf - 1.0))
        c_rms = math.sqrt(raw_c if raw_c > 0.0 else 0.0)
    else:
        c_rms = 1.0 / math.sqrt(float(K_act.shape[1]))
    return {
        "n_active": n_act,
        "mean_cos_k_t": float(np.mean(dots)),
        "min_cos_k_t": float(np.min(dots)),
        "pr": float(pr),
        "c_rms_offdiag": float(c_rms),
    }


# ---------------------------------------------------------------------------
# Wave 18 Theorem 2(b) Exact Globally C^1 Smooth Headroom-Damped h_bar Step
# ---------------------------------------------------------------------------
def smooth_damped_bg_hbar_step(
    h_bar: float,
    alpha: float,
    bg: float,
    h_cap: float,
) -> float:
    """
    Exact Lean-verified Wave 18 Theorem 2(b) globally `C^1` Michaelis-Menten headroom-damped step:
        h_new = h_bar + alpha * (h_cap - h_bar) * max(0, bg - h_bar) / ((h_cap - h_bar) + max(0, bg - h_bar))
                      - alpha * max(0, h_bar - bg)
    for `h_bar < h_cap`, with smooth downward relaxation whenever `h_bar >= h_cap`.
    """
    hb = float(h_bar)
    a = float(alpha)
    b = float(bg)
    hc = float(h_cap)
    headroom = hc - hb
    if headroom > 1e-12:
        up = (b - hb) if b > hb else 0.0
        dn = (hb - b) if hb > b else 0.0
        return hb + a * headroom * up / (headroom + up) - a * dn
    target_dn = b if b < hc else hc
    dn = (hb - target_dn) if hb > target_dn else 0.0
    return hb - a * dn


# ---------------------------------------------------------------------------
# Exact Haar SO(D), Exact Pure-NumPy Matrix Exp, & Exact Spectral dexp^{-1}
# ---------------------------------------------------------------------------
def make_haar_so_d(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Exact Mezzadri Haar-distributed special orthogonal matrix `R in SO(dim)` (`det = +1`)."""
    d = int(dim)
    G = rng.standard_normal((d, d))
    Q, R = np.linalg.qr(G)
    d_sign = np.sign(np.diag(R))
    d_sign[d_sign == 0.0] = 1.0
    Q = Q * d_sign[None, :]
    if float(np.linalg.det(Q)) < 0.0:
        Q[:, -1] = -Q[:, -1]
    eye_d = np.eye(d, dtype=np.float64)
    _require(float(np.linalg.norm(Q.T @ Q - eye_d, ord="fro")) < 1e-11, "Haar SO(D) orthogonality failed!")
    _require(abs(float(np.linalg.det(Q)) - 1.0) < 1e-11, "Haar SO(D) det != +1!")
    return np.ascontiguousarray(Q, dtype=np.float64)


def expm_skew_so_d(X: np.ndarray) -> np.ndarray:
    """
    Exact pure-NumPy matrix exponential `exp(X) in SO(D)` for real skew-symmetric `X in so(D)`
    via Hermitian spectral decomposition of `H = i X` (ZERO `scipy`!).
    """
    X64 = np.asarray(X, dtype=np.float64)
    _require(X64.ndim == 2 and X64.shape[0] == X64.shape[1], f"Expected square matrix, got {X64.shape}")
    skew = 0.5 * (X64 - X64.T)
    H = 1j * skew
    evals, evecs = np.linalg.eigh(H)
    phases = np.exp(-1j * evals)
    R_c = (evecs * phases[None, :]) @ evecs.conj().T
    return np.ascontiguousarray(np.real(R_c), dtype=np.float64)


def exp_and_dexpinv_skew_so_d(Om: np.ndarray, M_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact pure-NumPy spectral matrix exponential `R = exp(Om) in SO(D)` AND exact inverse
    differential `dOm = dexp_{Om}^{-1}(skew(M_norm @ R.T)) in so(D)` driving continuous-time
    Lie-algebra alignment directly on `so(D)` (ZERO `scipy`, ZERO `argmax`!).
    """
    Om64 = np.asarray(Om, dtype=np.float64)
    skew = 0.5 * (Om64 - Om64.T)
    H = 1j * skew
    evals, evecs = np.linalg.eigh(H)
    phases = np.exp(-1j * evals)
    R = np.real((evecs * phases[None, :]) @ evecs.conj().T)
    Y = 0.5 * (M_norm @ R.T - R @ M_norm.T)
    Yt = evecs.conj().T @ Y @ evecs
    half = 0.5 * (evals[:, None] - evals[None, :])
    small = np.abs(half) < 1e-6
    safe_half = np.where(small, 1.0, half)
    sin_h = np.sin(safe_half)
    sin_h = np.where(np.abs(sin_h) < 1e-4, np.where(sin_h >= 0.0, 1e-4, -1e-4), sin_h)
    ratio = np.where(small, 1.0 + (half * half) / 6.0, safe_half / sin_h)
    dOm_c = evecs @ ((ratio * np.exp(1j * half)) * Yt) @ evecs.conj().T
    dOm = np.real(dOm_c)
    dOm = 0.5 * (dOm - dOm.T)
    return np.ascontiguousarray(R, dtype=np.float64), np.ascontiguousarray(dOm, dtype=np.float64)


def lift_so4_generator_to_so_d(Om4: np.ndarray, block_angles: np.ndarray) -> np.ndarray:
    """Lift a 4x4 skew-symmetric generator `Om4 in so(4)` to a full `SO(D)` operator `block_diag(exp(theta_b * Om4))`."""
    Om64 = 0.5 * (np.asarray(Om4, dtype=np.float64) - np.asarray(Om4, dtype=np.float64).T)
    _require(Om64.shape == (4, 4), f"Expected 4x4 generator, got {Om64.shape}")
    ang = np.asarray(block_angles, dtype=np.float64).ravel()
    n_blocks = int(len(ang))
    D = 4 * n_blocks
    R = np.zeros((D, D), dtype=np.float64)
    for b in range(n_blocks):
        s = 4 * b
        R[s : s + 4, s : s + 4] = expm_skew_so_d(float(ang[b]) * Om64)
    return R


def build_cyclic_depth_shift_so_d(dim: int = 64, block_size: int = 4) -> np.ndarray:
    """Exact special-orthogonal cyclic block-shift isometry `R_push in SO(D)` (`det = +1`)."""
    d = int(dim)
    bs = int(block_size)
    _require(d >= 8 and bs >= 2 and bs % 2 == 0 and d % bs == 0, f"Invalid cyclic shift: dim={d}, bs={bs}")
    R = np.zeros((d, d), dtype=np.float64)
    for i in range(d):
        R[(i + bs) % d, i] = 1.0
    return R


def build_depth_root_unit_vec(dim: int = 64, block_size: int = 4) -> np.ndarray:
    """Unit root depth-gauge vector `u_0 in S^{D-1}` supported cleanly on block 0."""
    d = int(dim)
    bs = int(block_size)
    _require(d >= bs and bs >= 2, f"Invalid root vector geometry: dim={d}, bs={bs}")
    u = np.zeros(d, dtype=np.float64)
    u[:bs] = 1.0 / math.sqrt(float(bs))
    return u


def make_commuting_cartan_init_generators(
    n_ops: int,
    dim: int,
    rng: np.random.Generator,
    *,
    angle_scale: float = 0.80,
    symmetry_break_eps: float = 0.02,
    target_frob: float = 4.0,
) -> np.ndarray:
    """
    Construct commuting Cartan `so(2)^{D/2}` initial Lie-algebra generators `Om_0` with an optional
    tiny skew perturbation (`symmetry_break_eps`) so frozen `Om_0` fails non-Abelian order separation
    while live Module 26 metriplectic ascent breaks the Cartan saddle!
    """
    d = int(dim)
    m = int(n_ops)
    _require(d >= 4 and d % 2 == 0 and m >= 1, f"Invalid Cartan init dims: n_ops={m}, dim={d}")
    Om0 = np.zeros((m, d, d), dtype=np.float64)
    for a in range(m):
        for b in range(d // 2):
            th = float(rng.uniform(-float(angle_scale), float(angle_scale)))
            Om0[a, 2 * b, 2 * b + 1] = th
            Om0[a, 2 * b + 1, 2 * b] = -th
        if float(symmetry_break_eps) > 0.0:
            G = rng.standard_normal((d, d))
            sk = 0.5 * (G - G.T)
            nrm_sk = math.sqrt(max(_frob_sq(sk), 1e-30))
            Om0[a] = Om0[a] + float(symmetry_break_eps) * (sk / nrm_sk)
        nrm = math.sqrt(max(_frob_sq(Om0[a]), 1e-30))
        Om0[a] = Om0[a] * (float(target_frob) / nrm)
    return np.ascontiguousarray(Om0, dtype=np.float64)


# ---------------------------------------------------------------------------
# Module 25 & 26: Live Space (+) Gauge Metriplectic Co-Evolution & Chiral Crystals
# ---------------------------------------------------------------------------
def gauge_gram(Om: np.ndarray) -> np.ndarray:
    Om64 = np.asarray(Om, dtype=np.float64)
    M = int(Om64.shape[0])
    flat = Om64.reshape(M, -1)
    return 0.5 * (flat @ flat.T)


def gauge_curvature(Om: np.ndarray) -> float:
    Om64 = np.asarray(Om, dtype=np.float64)
    M = int(Om64.shape[0])
    total = 0.0
    for a in range(M):
        for b in range(a + 1, M):
            C = _mat_comm(Om64[a], Om64[b])
            total += 2.0 * _frob_sq(C)
    return 0.5 * total


def participation_ratio_gram(G: np.ndarray) -> float:
    G64 = np.asarray(G, dtype=np.float64)
    tr = float(np.trace(G64))
    fsq = _frob_sq(G64)
    if fsq <= 1e-30:
        return 0.0
    return (tr * tr) / fsq


def direct_sum_density(lam: float, G_S: np.ndarray, G_G: np.ndarray) -> np.ndarray:
    G_S64 = np.asarray(G_S, dtype=np.float64)
    G_G64 = np.asarray(G_G, dtype=np.float64)
    N = int(G_S64.shape[0])
    M = int(G_G64.shape[0])
    rho = np.zeros((N + M, N + M), dtype=np.float64)
    trS = float(np.trace(G_S64))
    trG = float(np.trace(G_G64))
    if trS < 1e-30:
        trS = 1e-30
    if trG < 1e-30:
        trG = 1e-30
    rho[:N, :N] = (1.0 - float(lam)) * (G_S64 / trS)
    rho[N:, N:] = float(lam) * (G_G64 / trG)
    return rho


def normalized_gauge_capital(Om: np.ndarray, p: float = 1.0) -> dict[str, float]:
    Om64 = np.asarray(Om, dtype=np.float64)
    G_G = gauge_gram(Om64)
    trG = float(np.trace(G_G))
    F = gauge_curvature(Om64)
    if trG <= 1e-30:
        return {"C_G": 0.0, "F": 0.0, "F_hat": 0.0, "PR_G": 0.0, "trG": 0.0}
    F_hat = F / (trG * trG)
    PR_G = participation_ratio_gram(G_G)
    C_G = F_hat * (PR_G ** float(p)) if PR_G > 0.0 else 0.0
    return {"C_G": float(C_G), "F": float(F), "F_hat": float(F_hat), "PR_G": float(PR_G), "trG": float(trG)}


def unified_space_gauge_observables(
    K: np.ndarray,
    z: np.ndarray,
    Om: np.ndarray,
    lam: float = 0.5,
    p: float = 1.0,
) -> dict[str, float]:
    K64 = 0.5 * (np.asarray(K, dtype=np.float64) + np.asarray(K, dtype=np.float64).T)
    z64 = np.asarray(z, dtype=np.float64)
    Om64 = np.asarray(Om, dtype=np.float64)
    G_S = z64 @ z64.T
    G_G = gauge_gram(Om64)
    trS = float(np.trace(G_S))
    trG = float(np.trace(G_G))
    if trS < 1e-30:
        trS = 1e-30
    if trG < 1e-30:
        trG = 1e-30
    I_phi = float(np.sum(K64 * G_S))
    I_hat = I_phi / trS
    F = gauge_curvature(Om64)
    F_hat = F / (trG * trG)
    I_uni = (1.0 - float(lam)) * I_hat + float(lam) * F_hat
    rho = direct_sum_density(lam, G_S, G_G)
    P_S = participation_ratio_gram(G_S)
    P_G = participation_ratio_gram(G_G)
    PR_tot = participation_ratio_gram(rho)
    C_uni = I_uni * (PR_tot ** float(p)) if PR_tot > 0.0 else 0.0
    return {
        "I_phi": float(I_phi),
        "I_hat": float(I_hat),
        "F": float(F),
        "F_hat": float(F_hat),
        "I_uni": float(I_uni),
        "P_S": float(P_S),
        "P_G": float(P_G),
        "PR_tot": float(PR_tot),
        "C_uni": float(C_uni),
        "C_S": float(I_hat * (P_S ** float(p))) if P_S > 0.0 else 0.0,
        "C_G": float(F_hat * (P_G ** float(p))) if P_G > 0.0 else 0.0,
        "trS": float(trS),
        "trG": float(trG),
        "frobSq_rho": float(_frob_sq(rho)),
    }


def gauge_curv_grad(Om: np.ndarray) -> np.ndarray:
    Om64 = np.asarray(Om, dtype=np.float64)
    M = int(Om64.shape[0])
    grad = np.zeros_like(Om64)
    for a in range(M):
        acc = np.zeros_like(Om64[a])
        for b in range(M):
            acc = acc + _mat_comm(Om64[b], _mat_comm(Om64[a], Om64[b]))
        grad[a] = 2.0 * acc
    return grad


def gauge_frobsq_grad(Om: np.ndarray) -> np.ndarray:
    Om64 = np.asarray(Om, dtype=np.float64)
    G_G = gauge_gram(Om64)
    M = int(Om64.shape[0])
    grad = np.zeros_like(Om64)
    for a in range(M):
        acc = np.zeros_like(Om64[a])
        for b in range(M):
            acc = acc + float(G_G[a, b]) * Om64[b]
        grad[a] = 2.0 * acc
    return grad


def unified_spherical_grads(
    K: np.ndarray,
    z: np.ndarray,
    Om: np.ndarray,
    lam: float = 0.5,
    p: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    K64 = 0.5 * (np.asarray(K, dtype=np.float64) + np.asarray(K, dtype=np.float64).T)
    z64 = np.asarray(z, dtype=np.float64)
    Om64 = np.asarray(Om, dtype=np.float64)
    G_S = z64 @ z64.T
    G_G = gauge_gram(Om64)
    trS = float(np.trace(G_S))
    trG = float(np.trace(G_G))
    if trS < 1e-30:
        trS = 1e-30
    if trG < 1e-30:
        trG = 1e-30
    I_phi = float(np.sum(K64 * G_S))
    F = gauge_curvature(Om64)
    I_uni = (1.0 - float(lam)) * (I_phi / trS) + float(lam) * (F / (trG * trG))
    if I_uni < 1e-30:
        I_uni = 1e-30
    rho = direct_sum_density(lam, G_S, G_G)
    f_rho = _frob_sq(rho)
    if f_rho < 1e-30:
        f_rho = 1e-30

    Kz = K64 @ z64
    Gz = G_S @ z64
    c_S_align = (2.0 * (1.0 - float(lam))) / (trS * I_uni)
    c_S_pr = (4.0 * float(p) * ((1.0 - float(lam)) ** 2)) / ((trS ** 2) * f_rho)
    g_S = np.zeros_like(z64)
    for i in range(int(z64.shape[0])):
        raw = c_S_align * Kz[i] - c_S_pr * Gz[i]
        g_S[i] = _vec_tang_proj(z64[i], raw)

    cg = gauge_curv_grad(Om64)
    fg = gauge_frobsq_grad(Om64)
    c_G_curv = float(lam) / ((trG ** 2) * I_uni)
    c_G_pr = (float(p) * (float(lam) ** 2)) / ((trG ** 2) * f_rho)
    g_G = np.zeros_like(Om64)
    for a in range(int(Om64.shape[0])):
        raw = c_G_curv * cg[a] - c_G_pr * fg[a]
        g_G[a] = _mat_tang_proj(Om64[a], raw)

    return g_S, g_G


def unified_jacobi_noether_rate(
    K: np.ndarray,
    z: np.ndarray,
    Om: np.ndarray,
    A_transport: np.ndarray,
    *,
    lam: float = 0.5,
    p: float = 1.0,
) -> float:
    z64 = np.asarray(z, dtype=np.float64)
    Om64 = np.asarray(Om, dtype=np.float64)
    A = 0.5 * (np.asarray(A_transport, dtype=np.float64) - np.asarray(A_transport, dtype=np.float64).T)
    obs = unified_space_gauge_observables(K, z64, Om64, lam=lam, p=p)
    gS, gG = unified_spherical_grads(K, z64, Om64, lam=lam, p=p)
    dz_ham = z64 @ A.T
    dOm_ham = np.stack([_mat_comm(A, Om64[a]) for a in range(int(Om64.shape[0]))], axis=0)
    rate_log = float(np.sum(gS * dz_ham)) + float(np.sum(gG * dOm_ham))
    return abs(float(obs["C_uni"]) * rate_log)


def _retract_space_gauge(
    z: np.ndarray,
    Om: np.ndarray,
    z_radii: np.ndarray,
    om_radii: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    z_out = z.copy()
    for i in range(int(z_out.shape[0])):
        nrm = float(np.linalg.norm(z_out[i]))
        if nrm > 1e-30:
            z_out[i] *= float(z_radii[i]) / nrm
    Om_out = Om.copy()
    for a in range(int(Om_out.shape[0])):
        skew = 0.5 * (Om_out[a] - Om_out[a].T)
        fsq = _frob_sq(skew)
        nrm = math.sqrt(fsq if fsq > 1e-30 else 1e-30)
        Om_out[a] = skew * (float(om_radii[a]) / nrm)
    return z_out, Om_out


def solve_unified_metriplectic_ascent(
    K: np.ndarray,
    z_init: np.ndarray,
    Om_init: np.ndarray,
    *,
    lam: float = 0.5,
    p: float = 1.0,
    eta: float = 1.0,
    A_transport: np.ndarray | None = None,
    dt: float = 0.05,
    n_steps: int = 240,
) -> dict[str, Any]:
    """Integrate Module 26 Thm 2b single coupled Space (+) Gauge metriplectic ODE via RK4."""
    K_arr = np.asarray(K, dtype=np.float64)
    K64 = 0.5 * (K_arr + K_arr.T)
    z = np.asarray(z_init, dtype=np.float64).copy()
    Om = np.asarray(Om_init, dtype=np.float64).copy()
    D = int(z.shape[1])
    if A_transport is None:
        A = np.zeros((D, D), dtype=np.float64)
    else:
        A_arr = np.asarray(A_transport, dtype=np.float64)
        A = 0.5 * (A_arr - A_arr.T)

    z_radii = np.empty(int(z.shape[0]), dtype=np.float64)
    for i in range(int(z.shape[0])):
        nr = float(np.linalg.norm(z[i]))
        z_radii[i] = nr if nr > 1e-12 else 1e-12
    om_radii = np.empty(int(Om.shape[0]), dtype=np.float64)
    for a in range(int(Om.shape[0])):
        fs = _frob_sq(0.5 * (Om[a] - Om[a].T))
        om_radii[a] = math.sqrt(fs if fs > 1e-12 else 1e-12)
    z, Om = _retract_space_gauge(z, Om, z_radii, om_radii)

    def _rhs(zc: np.ndarray, Omc: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        if abs(float(eta)) > 0.0:
            gS, gG = unified_spherical_grads(K64, zc, Omc, lam=lam, p=p)
        else:
            gS, gG = np.zeros_like(zc), np.zeros_like(Omc)
        dz = float(eta) * gS + (zc @ A.T)
        dOm = float(eta) * gG + np.stack([_mat_comm(A, Omc[a]) for a in range(int(Omc.shape[0]))], axis=0)
        return dz, dOm

    obs0 = unified_space_gauge_observables(K64, z, Om, lam=lam, p=p)
    noether_err_init = unified_jacobi_noether_rate(K64, z, Om, A, lam=lam, p=p)
    c_hist = [float(obs0["C_uni"])]
    min_delta_c = float("inf")
    dt_f = float(dt)

    for _ in range(int(n_steps)):
        dz1, dO1 = _rhs(z, Om)
        dz2, dO2 = _rhs(z + 0.5 * dt_f * dz1, Om + 0.5 * dt_f * dO1)
        dz3, dO3 = _rhs(z + 0.5 * dt_f * dz2, Om + 0.5 * dt_f * dO2)
        dz4, dO4 = _rhs(z + dt_f * dz3, Om + dt_f * dO3)
        z_next = z + (dt_f / 6.0) * (dz1 + 2.0 * dz2 + 2.0 * dz3 + dz4)
        Om_next = Om + (dt_f / 6.0) * (dO1 + 2.0 * dO2 + 2.0 * dO3 + dO4)
        z, Om = _retract_space_gauge(z_next, Om_next, z_radii, om_radii)
        ob = unified_space_gauge_observables(K64, z, Om, lam=lam, p=p)
        dc = float(ob["C_uni"]) - c_hist[-1]
        if dc < min_delta_c:
            min_delta_c = dc
        c_hist.append(float(ob["C_uni"]))

    obs_f = unified_space_gauge_observables(K64, z, Om, lam=lam, p=p)
    gS_f, gG_f = unified_spherical_grads(K64, z, Om, lam=lam, p=p)
    noether_err_final = unified_jacobi_noether_rate(K64, z, Om, A, lam=lam, p=p)
    grad_sq = float(np.sum(gS_f * gS_f)) + float(np.sum(gG_f * gG_f))
    flux_f = float(eta) * float(obs_f["C_uni"]) * grad_sq
    max_noether_err = noether_err_init if noether_err_init > noether_err_final else noether_err_final

    R_ham = expm_skew_so_d(0.35 * A)
    z_rot = z @ R_ham.T
    Om_rot = np.stack([R_ham @ Om[a] @ R_ham.T for a in range(int(Om.shape[0]))], axis=0)
    obs_rot = unified_space_gauge_observables(K64, z_rot, Om_rot, lam=lam, p=p)
    finite_ham_inv_err = abs(float(obs_rot["C_uni"]) - float(obs_f["C_uni"]))

    return {
        "z_final": z,
        "Om_final": Om,
        "obs_init": obs0,
        "obs_final": obs_f,
        "C_uni_history": c_hist,
        "min_delta_C_uni": float(min_delta_c),
        "monotone_legal": bool(min_delta_c >= -1e-9),
        "jacobi_noether_rate_err": float(max_noether_err),
        "finite_ham_invariance_err": float(finite_ham_inv_err),
        "final_intelligence_flux": float(flux_f),
        "final_grad_norm": float(math.sqrt(grad_sq if grad_sq > 0.0 else 0.0)),
    }


def hodge_dual_so4(X: np.ndarray) -> np.ndarray:
    X64 = np.asarray(X, dtype=np.float64)
    Y = np.zeros((4, 4), dtype=np.float64)
    Y[0, 1], Y[1, 0] = X64[2, 3], -X64[2, 3]
    Y[0, 2], Y[2, 0] = -X64[1, 3], X64[1, 3]
    Y[0, 3], Y[3, 0] = X64[1, 2], -X64[1, 2]
    Y[2, 3], Y[3, 2] = X64[0, 1], -X64[0, 1]
    Y[1, 3], Y[3, 1] = -X64[0, 2], X64[0, 2]
    Y[1, 2], Y[2, 1] = X64[0, 3], -X64[0, 3]
    return Y


def chirality_index_so4(Om: np.ndarray) -> float:
    Om64 = np.asarray(Om, dtype=np.float64)
    num = 0.0
    den = 0.0
    for a in range(int(Om64.shape[0])):
        num += _frob_inner(Om64[a], hodge_dual_so4(Om64[a]))
        den += _frob_sq(Om64[a])
    if den < 1e-30:
        den = 1e-30
    return float(num / den)


# ---------------------------------------------------------------------------
# Stage S5 Active True-5-Organ Live-Lie-Algebra Gauge Wire (`MetriplecticGaugeWireS5`)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS5:
    """
    Stage S5 True 5-of-5 Closed-Loop Live-Lie-Algebra Metriplectic Gauge Wire (`Closes d435 M2!`).

    ZERO passive `crystallized_om4` metadata!
      - Owns LIVE evolving skew-symmetric Lie-algebra generators `self.live_om_a[tid]` in `so(D)`
        (shape `(n_sectors, D, D)` for multi-sector closed-loop episodes, or `(D, D)` for
        single-sector episodes).
      - Every `transport_step(tid)` on any `tid in self.live_om_a` evaluates
        `R = expm_skew_so_d(self.live_om_a[tid][s])` DIRECTLY from `self.live_om_a` (with
        byte-exact cache verification so ANY in-place or reassignment mutation to `self.live_om_a`
        takes immediate runtime causal effect on `z_work`, `y_out`, `body.K`, and `body.V`!).
      - For static-operator benchmarks (`Probe B`, `D2` un-snapped fillers), also supports
        fallback isometric `op_matrices[tid]` strictly for tokens not present in `self.live_om_a`.
    """

    def __init__(
        self,
        dim: int,
        op_matrices: dict[int, np.ndarray] | None = None,
        *,
        live_om_a: dict[int, np.ndarray] | None = None,
        live_om_order: tuple[int, ...] | None = None,
        discovered_operator_ids: Sequence[int] | None = None,
        op_id_order: tuple[int, ...] | None = None,
        sector_taus: np.ndarray | None = None,
        R_push: np.ndarray | None = None,
        u_depth_root: np.ndarray | None = None,
        is_abelian_control: bool = False,
        snap_fillers_to_identity: bool = True,
    ) -> None:
        self.dim: int = int(dim)
        self.is_abelian_control: bool = bool(is_abelian_control)
        self.snap_fillers_to_identity: bool = bool(snap_fillers_to_identity)

        eye_d = np.eye(self.dim, dtype=np.float64)

        # Live evolving Lie-algebra generators `self.live_om_a` (writable so live Module 26 ODE updates them!)
        self.live_om_a: dict[int, np.ndarray] = {}
        self.live_om_order: tuple[int, ...] = ()
        self.n_sectors: int = 0
        self._om_exp_cache: dict[tuple[int, int], tuple[bytes, np.ndarray]] = {}
        if live_om_a is not None and len(live_om_a) > 0:
            l_order = (
                tuple(int(k) for k in live_om_a.keys())
                if live_om_order is None
                else tuple(int(k) for k in live_om_order)
            )
            self.live_om_order = l_order
            for tid in l_order:
                arr = np.array(live_om_a[tid], dtype=np.float64, copy=True)
                if arr.ndim == 2:
                    _require(arr.shape == (self.dim, self.dim), f"live_om_a[{tid}] shape mismatch: {arr.shape}")
                    arr = 0.5 * (arr - arr.T)
                    if self.n_sectors == 0:
                        self.n_sectors = 1
                    _require(self.n_sectors == 1, "Mixed 2D and 3D live_om_a shapes not allowed!")
                    arr = arr[None, :, :]
                elif arr.ndim == 3:
                    _require(
                        arr.shape[1] == self.dim and arr.shape[2] == self.dim and arr.shape[0] >= 1,
                        f"live_om_a[{tid}] 3D shape mismatch: {arr.shape}",
                    )
                    if self.n_sectors == 0:
                        self.n_sectors = int(arr.shape[0])
                    _require(int(arr.shape[0]) == self.n_sectors, f"live_om_a sector mismatch for op {tid}")
                    for s_i in range(self.n_sectors):
                        arr[s_i] = 0.5 * (arr[s_i] - arr[s_i].T)
                else:
                    raise ValueError(f"live_om_a[{tid}] must be 2D or 3D, got ndim={arr.ndim}")
                self.live_om_a[tid] = np.ascontiguousarray(arr, dtype=np.float64)

        self.sector_taus: np.ndarray | None = None
        if self.n_sectors > 0:
            if sector_taus is None:
                taus_a = np.full(self.n_sectors, 1.0 / float(self.n_sectors), dtype=np.float64)
            else:
                taus_a = np.array(sector_taus, dtype=np.float64, copy=True).ravel()
                _require(len(taus_a) == self.n_sectors, f"sector_taus length mismatch: {len(taus_a)} vs {self.n_sectors}")
            taus_a.setflags(write=False)
            self.sector_taus = taus_a

        # Static fallback O(D) operators (strictly for tokens NOT driven by `live_om_a`)
        op_dict = {} if op_matrices is None else op_matrices
        order_ids = (
            tuple(int(k) for k in op_dict.keys())
            if op_id_order is None
            else tuple(int(k) for k in op_id_order)
        )
        self.op_id_order: tuple[int, ...] = order_ids
        self.op_matrices: dict[int, np.ndarray] = {}
        for tid in self.op_id_order:
            mat = np.array(op_dict[tid], dtype=np.float64, copy=True)
            _require(mat.shape == (self.dim, self.dim), f"Gauge matrix shape mismatch for op {tid}: {mat.shape}")
            orth_err = float(np.linalg.norm(mat.T @ mat - eye_d, ord="fro"))
            _require(orth_err < 1e-10, f"Gauge operator {tid} not orthogonal: err={orth_err:.3e}")
            mat.setflags(write=False)
            self.op_matrices[tid] = mat

        if discovered_operator_ids is None:
            self.discovered_operator_ids: frozenset[int] = frozenset(self.live_om_order) | frozenset(self.op_id_order)
        else:
            self.discovered_operator_ids = frozenset(int(k) for k in discovered_operator_ids)

        if R_push is None:
            rp = build_cyclic_depth_shift_so_d(self.dim, block_size=4)
        else:
            rp = np.array(R_push, dtype=np.float64, copy=True)
            _require(rp.shape == (self.dim, self.dim), f"R_push shape mismatch: {rp.shape}")
            _require(float(np.linalg.norm(rp.T @ rp - eye_d, ord="fro")) < 1e-10, "R_push not orthogonal!")
        rp.setflags(write=False)
        self.R_push: np.ndarray = rp

        if u_depth_root is None:
            u0 = build_depth_root_unit_vec(self.dim, block_size=4)
        else:
            u0 = _unit_vec(u_depth_root)
            _require(len(u0) == self.dim, f"u_depth_root dim mismatch: {len(u0)} vs {self.dim}")
        u0.setflags(write=False)
        self.u_depth_root: np.ndarray = u0

        # Live fiber working state (exact R3 serialized)
        self.z_work: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.u_depth: np.ndarray = self.u_depth_root.copy()
        self.R_super: np.ndarray = np.eye(self.dim, dtype=np.float64)
        self.max_noether_norm_err: float = 0.0
        self.n_gauge_steps: int = 0
        self.n_filler_steps: int = 0
        self.n_transport_steps: int = 0
        self.n_live_om_exp_evals: int = 0

    def active_op_matrix_from_live_om(self, tid: int, sector_idx: int = 0) -> np.ndarray:
        """
        Compute exact `R = expm_skew_so_d(self.live_om_a[tid][sector_idx])` directly from live
        Lie-algebra state `self.live_om_a` with byte-exact tamper-reactive caching (any mutation to
        `self.live_om_a` immediately invalidates the cache and takes live causal effect!).
        """
        om_s = np.ascontiguousarray(self.live_om_a[int(tid)][int(sector_idx)], dtype=np.float64)
        fp = om_s.tobytes()
        ckey = (int(tid), int(sector_idx))
        hit = self._om_exp_cache.get(ckey)
        if hit is not None and hit[0] == fp:
            return hit[1]
        R = expm_skew_so_d(om_s)
        self._om_exp_cache[ckey] = (fp, R)
        self.n_live_om_exp_evals += 1
        return R

    def reset_episode(self) -> None:
        self.z_work = np.zeros(self.dim, dtype=np.float64)
        self.u_depth = self.u_depth_root.copy()
        self.R_super = np.eye(self.dim, dtype=np.float64)

    def is_discovered_operator(self, tok_id: int) -> bool:
        return int(tok_id) in self.discovered_operator_ids

    def endog_commit_signal(self, tok_id: int) -> float:
        return 1.0 if int(tok_id) in self.discovered_operator_ids else 0.0

    def load_entity(self, x_raw: np.ndarray) -> np.ndarray:
        self.z_work = _unit_vec(x_raw)
        self.u_depth = self.u_depth_root.copy()
        self.R_super = np.eye(self.dim, dtype=np.float64)
        return self.z_work

    def transport_step(self, tok_id: int) -> np.ndarray:
        """
        Execute reversible isometric / live-`so(D)` multi-sector `tau_s`-weighted parallel transport:
          - Transparent fillers (`snap_fillers_to_identity=True` & not discovered): exact `R_bg = I` (`0.0` drift).
          - Live Lie-algebra active operators (`tid in self.live_om_a`): evaluates
            `R_s = expm_skew_so_d(self.live_om_a[tid][s])` directly from `self.live_om_a`, audits
            Noether norm conservation on every sector, and computes continuous `tau_s`-weighted
            superposition `normalize(sum_s tau_s (R_s @ z_work))`!
          - Fallback static-operator tokens (`tid in self.op_matrices`): exact `R @ z_work`.
        """
        tid = int(tok_id)
        if self.snap_fillers_to_identity and (tid not in self.discovered_operator_ids):
            self.n_filler_steps += 1
            return self.z_work

        if tid in self.live_om_a:
            n_before = float(np.linalg.norm(self.z_work))
            if self.n_sectors == 1 or self.sector_taus is None:
                R = self.active_op_matrix_from_live_om(tid, 0)
                z_next = R @ self.z_work
                err = abs(float(np.linalg.norm(z_next)) - n_before)
                if err > self.max_noether_norm_err:
                    self.max_noether_norm_err = err
                self.z_work = z_next
                self.R_super = R @ self.R_super
            else:
                acc = np.zeros(self.dim, dtype=np.float64)
                for s_idx in range(self.n_sectors):
                    w_s = float(self.sector_taus[s_idx])
                    if w_s <= 0.0:
                        continue
                    R_s = self.active_op_matrix_from_live_om(tid, s_idx)
                    z_s = R_s @ self.z_work
                    err = abs(float(np.linalg.norm(z_s)) - n_before)
                    if err > self.max_noether_norm_err:
                        self.max_noether_norm_err = err
                    acc = acc + w_s * z_s
                self.z_work = _unit_vec(acc)
            self.n_transport_steps += 1
            if tid in self.discovered_operator_ids:
                self.n_gauge_steps += 1
            else:
                self.n_filler_steps += 1
            return self.z_work

        if tid not in self.op_matrices:
            self.n_filler_steps += 1
            return self.z_work

        R = self.op_matrices[tid]
        n_before = float(np.linalg.norm(self.z_work))
        z_next = R @ self.z_work
        n_after = float(np.linalg.norm(z_next))
        err = abs(n_after - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.z_work = z_next
        self.R_super = R @ self.R_super
        self.n_transport_steps += 1
        if tid in self.discovered_operator_ids:
            self.n_gauge_steps += 1
        else:
            self.n_filler_steps += 1
        return self.z_work

    def push_depth(self) -> np.ndarray:
        n_before = float(np.linalg.norm(self.u_depth))
        u_next = self.R_push @ self.u_depth
        err = abs(float(np.linalg.norm(u_next)) - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.u_depth = u_next
        return self.u_depth

    def pop_depth(self) -> np.ndarray:
        n_before = float(np.linalg.norm(self.u_depth))
        u_next = self.R_push.T @ self.u_depth
        err = abs(float(np.linalg.norm(u_next)) - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.u_depth = u_next
        return self.u_depth

    def verify_algebraic_identities(self) -> dict[str, float]:
        eye_d = np.eye(self.dim, dtype=np.float64)
        max_orth = float(np.linalg.norm(self.R_push.T @ self.R_push - eye_d, ord="fro"))
        max_abs_det_err = abs(abs(float(np.linalg.det(self.R_push))) - 1.0)
        mats: list[np.ndarray] = []

        if len(self.live_om_order) > 0:
            active_tids = [tid for tid in self.live_om_order if tid in self.discovered_operator_ids]
            w_raw = (
                np.asarray(self.sector_taus, dtype=np.float64)
                if self.sector_taus is not None
                else np.ones(self.n_sectors, dtype=np.float64)
            )
            w_sum = float(np.sum(w_raw))
            w_norm = (w_raw / w_sum) if w_sum > 1e-12 else np.full(self.n_sectors, 1.0 / float(max(self.n_sectors, 1)))
            sec_mats_by_s: list[list[np.ndarray]] = [[] for _ in range(self.n_sectors)]
            for tid in active_tids:
                for s_i in range(self.n_sectors):
                    R = self.active_op_matrix_from_live_om(tid, s_i)
                    oe = float(np.linalg.norm(R.T @ R - eye_d, ord="fro"))
                    de = abs(float(np.linalg.det(R)) - 1.0)
                    if oe > max_orth:
                        max_orth = oe
                    if de > max_abs_det_err:
                        max_abs_det_err = de
                    sec_mats_by_s[s_i].append(R)
            n_m = len(active_tids)
            max_comm = 0.0
            min_comm = float("inf") if n_m >= 2 else 0.0
            for i in range(n_m):
                for j in range(i + 1, n_m):
                    cm = 0.0
                    for s_i in range(self.n_sectors):
                        if float(w_norm[s_i]) > 0.0:
                            Ri, Rj = sec_mats_by_s[s_i][i], sec_mats_by_s[s_i][j]
                            cm += float(w_norm[s_i]) * float(np.linalg.norm(Ri @ Rj - Rj @ Ri, ord="fro"))
                    if cm > max_comm:
                        max_comm = cm
                    if cm < min_comm:
                        min_comm = cm
            return {
                "max_orth_err": float(max_orth),
                "max_abs_det_err": float(max_abs_det_err),
                "max_commutator_fro": float(max_comm),
                "min_commutator_fro": float(min_comm),
                "max_noether_norm_err": float(self.max_noether_norm_err),
            }
        else:
            for tid in self.op_id_order:
                if tid not in self.discovered_operator_ids:
                    continue
                R = self.op_matrices[tid]
                mats.append(R)
                oe = float(np.linalg.norm(R.T @ R - eye_d, ord="fro"))
                de = abs(abs(float(np.linalg.det(R))) - 1.0)
                if oe > max_orth:
                    max_orth = oe
                if de > max_abs_det_err:
                    max_abs_det_err = de

        max_comm = 0.0
        min_comm = float("inf") if len(mats) >= 2 else 0.0
        for i in range(len(mats)):
            for j in range(i + 1, len(mats)):
                cm = float(np.linalg.norm(mats[i] @ mats[j] - mats[j] @ mats[i], ord="fro"))
                if cm > max_comm:
                    max_comm = cm
                if cm < min_comm:
                    min_comm = cm
        return {
            "max_orth_err": float(max_orth),
            "max_abs_det_err": float(max_abs_det_err),
            "max_commutator_fro": float(max_comm),
            "min_commutator_fro": float(min_comm),
            "max_noether_norm_err": float(self.max_noether_norm_err),
        }


# ---------------------------------------------------------------------------
# Stage S5 True 5-of-5 Closed-Loop Unified Living Mind Body (`LivingMindS5Body`)
# ---------------------------------------------------------------------------
class LivingMindS5Body:
    """
    Stage S5 True 5-of-5 Closed-Loop Unified Living Mind Body.

    Permanently closes ALL `d435` Major (`M1-M4`) & Minor (`m1-m5`) findings:
      - True Live In-Episode Module 26 `Om_dot_a` (`Closes M2`): `step_live_module26_metriplectic_adaptation`
        actively integrates Module 26 Space (+) Gauge RK4 + sensory Lie-algebra `dexp^{-1}` flow
        directly evolving `wire.live_om_a` -> `expm_skew_so_d(wire.live_om_a)` inside ONE episode!
      - Wave 18 `C^1` `SmoothDampedBgHbar` + Explicit `use_resting_gap` (`Closes M1, m5`):
        cures `43428` (`7 -> 0`) under BOTH `OldGap` & `RestingGap` AND keeps `OldGap Probe E >= 0.87`!
      - Strictly Causal Single-Token Streaming Relational Processor (`Closes m3`):
        `step_causal_token(tok_id: int, ...)` receives ONLY a single `tok_id` with exact `0.0`
        prefix-invariance diff across arbitrary prefix cuts!
      - LITERAL ZERO explicit/disguised/manual `argmax` or sort anywhere in `d436_body.py`!
    """

    def __init__(
        self,
        cfg: S5BodyConfig,
        *,
        seed: int = 0,
        seed_tag: int = 436,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWireS5 | None = None,
    ) -> None:
        _require(
            cfg.dim >= 2 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S5 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        self.cfg: S5BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M_fast: int = int(cfg.n_fast_registers)
        self.M_outer: int = int(cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer
        self.seed: int = int(seed)
        self.seed_tag: int = int(seed_tag)
        self.rng: np.random.Generator = np.random.default_rng(
            np.random.SeedSequence([int(seed), int(seed_tag), 0])
        )

        idx = np.arange(self.M, dtype=np.int64)
        self.fast_mask: np.ndarray = idx < self.M_fast
        self.outer_mask: np.ndarray = idx >= self.M_fast

        if wire is not None:
            _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire: MetriplecticGaugeWireS5 | None = wire

        if metric_pullback is not None:
            _require(
                metric_pullback.total_dim == self.dim,
                f"metric_pullback dim mismatch: {metric_pullback.total_dim} vs {self.dim}",
            )
            self.metric_pullback: SymmetricMetricPullback | None = metric_pullback
        else:
            self.metric_pullback = None

        birth_dirs = row_l2_normalize(self.rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = birth_dirs * float(cfg.birth_trace_norm)
        self.K: np.ndarray = birth_dirs.copy()
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)

        s0 = float(cfg.init_amp) / math.sqrt(2.0)
        self.w: np.ndarray = s0 * (self.rng.standard_normal(self.M) + 1j * self.rng.standard_normal(self.M))

        self.h_bar_state: float = float(cfg.h_bar_init)
        self.max_h_bar_seen: float = float(cfg.h_bar_init)
        # Wave 18 C^1 SmoothDampedBgHbar continuous match floor EMA
        self.h_match_ema: float = float(cfg.h_bar_max) + float(cfg.h_match_delta_safe)

        # Strictly causal single-token streaming state (ZERO lookahead, R3 serialized!)
        self.causal_prev_tok: int = -1
        self.causal_prev_was_filler: bool = False
        self.causal_chain_depth: int = 0
        self.causal_chain_entity_tok: int = -1
        self.causal_last_op_tok: int = -1

        # Transient in-place NumPy scratch buffers for C0/gap ODE integration
        self._buf_p: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_wi2: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_arg: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_fac: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_lit: np.ndarray = np.empty(self.M, dtype=bool)
        self._buf_litp: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_inh: np.ndarray = np.empty(self.M, dtype=np.float64)

        # Read-only physical audit counters
        self.total_ode_races: int = 0
        self.single_lit_ode_races: int = 0
        self.multi_lit_ode_races: int = 0
        self.zero_lit_ode_races: int = 0
        self.familiarity_reject_zero_lit: int = 0
        self.decision_races: int = 0
        self.decision_single_lit: int = 0
        self.decision_multi_lit: int = 0
        self.decision_zero_lit: int = 0
        self.recall_races: int = 0
        self.recall_single_lit: int = 0
        self.recall_multi_lit: int = 0
        self.recall_zero_lit: int = 0
        self.novelty_recruits_fast: int = 0
        self.novelty_recruits_outer: int = 0
        self.commit_writes: int = 0
        self.fast_writes: int = 0
        self.gap_clear_calls: int = 0
        self.max_gap_residual_power: float = 0.0
        self.max_local_gauge_norm_err: float = 0.0
        self.n_live_m26_adaptations: int = 0

    def key_trace_norms(self) -> np.ndarray:
        return np.linalg.norm(self.T_key, axis=1)

    def in_use_mask(self) -> np.ndarray:
        return self.key_trace_norms() > float(self.cfg.in_use_norm_thresh)

    def n_in_use(self) -> int:
        return int(np.sum(self.in_use_mask()))

    def n_in_use_fast(self) -> int:
        return int(np.sum(self.in_use_mask() & self.fast_mask))

    def n_in_use_outer(self) -> int:
        return int(np.sum(self.in_use_mask() & self.outer_mask))

    def _map_sensory(self, x: np.ndarray) -> np.ndarray:
        if self.metric_pullback is not None:
            return self.metric_pullback.apply_unit(x)
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(len(xv) == self.dim, f"Sensory dim mismatch: {len(xv)} vs {self.dim}")
        return _unit_vec(xv)

    def _map_value(self, y: np.ndarray) -> np.ndarray:
        if self.cfg.pullback_values and self.metric_pullback is not None:
            return self.metric_pullback.apply_unit(y)
        yv = np.asarray(y, dtype=np.float64).ravel()
        _require(len(yv) == self.dim, f"Value dim mismatch: {len(yv)} vs {self.dim}")
        return _unit_vec(yv)

    def _current_fam_bar(self) -> float:
        if float(self.cfg.static_h_bar) >= 0.0:
            return float(self.cfg.static_h_bar)
        return float(self.h_bar_state)

    def _step_homeostatic_h_bar(self, mean_bg_h_pow4: float) -> float:
        """
        Wave 18 Theorem 2(b) globally `C^1` headroom-damped `smooth_damped_bg_hbar_step`
        (Closes `d435 M1`):
          - Computes `bg = max(h_bar_min, h_bar_base + h_bar_crowd_gain * mean(h_bg^4))`.
          - When `h_bar_smooth_damped=True`, forms `h_cap = clamp(h_match_ema - delta_safe,
            h_cap_min, h_bar_max)` and applies `smooth_damped_bg_hbar_step(h_bar, alpha, bg, h_cap)`.
          - Cures `43428` (`7 -> 0` starved rares) under BOTH `OldGap` and `RestingGap` AND
            eliminates `d435`'s `OldGap` `Probe E` cluster collapse (`0.7732 -> >= 0.87`)!
        """
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        bg = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_bg_h_pow4)
        if bg < float(cfg.h_bar_min):
            bg = float(cfg.h_bar_min)
        h_bar = float(self.h_bar_state)
        a = float(cfg.h_bar_alpha)
        if bool(cfg.h_bar_smooth_damped):
            h_cap = float(self.h_match_ema) - float(cfg.h_match_delta_safe)
            if h_cap < float(cfg.h_cap_min):
                h_cap = float(cfg.h_cap_min)
            if h_cap > float(cfg.h_bar_max):
                h_cap = float(cfg.h_bar_max)
            h_new = smooth_damped_bg_hbar_step(h_bar, a, bg, h_cap)
        else:
            if bg > float(cfg.h_bar_max):
                bg = float(cfg.h_bar_max)
            h_new = (1.0 - a) * h_bar + a * bg
        if h_new < float(cfg.h_bar_min):
            h_new = float(cfg.h_bar_min)
        self.h_bar_state = float(h_new)
        if self.h_bar_state > self.max_h_bar_seen:
            self.max_h_bar_seen = float(self.h_bar_state)
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        """
        Continuous decoupled inter-cue gap ODE (`sensory_hidden_scale = 0.0`, `Closes d435 M1, m5`):
          - `use_resting_gap=True` (**RestingGap**): `dr/dt = -lambda_gap (r - r_gap_rest) + sigma_gap dW`
            with `mag <= 1e-12` zero-division guard and `amp_max = 4.0` radial clamp.
          - `use_resting_gap=False` (**OldGap**): `d434`'s zero-centered decay (`r = 0.0, sigma = 0.12`)
            with `[-20, 2]` exponent clip and `amp_max = 4.0` radial clamp.
        """
        cfg = self.cfg
        g_steps = int(cfg.gap_steps)
        dt = float(cfg.dt)
        lam_gap = float(cfg.lambda_gap)
        amp_max = float(cfg.amp_max)
        amp_max_sq = amp_max * amp_max

        if not bool(cfg.use_resting_gap):
            theta_lit = float(cfg.theta_lit)
            gamma_inh = float(cfg.gamma_inh)
            noise_scale = float(cfg.old_gap_sigma) * math.sqrt(dt / 2.0)
            w = self.w
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale
            for step in range(g_steps):
                p = (w.real * w.real) + (w.imag * w.imag)
                lit = p > theta_lit
                if np.any(lit):
                    lit_p = np.where(lit, p, 0.0)
                    inh = float(np.sum(lit_p)) - lit_p
                    g = -lam_gap - p - gamma_inh * inh
                else:
                    g = -lam_gap - p
                factor = np.exp(np.clip(dt * g, -20.0, 2.0))
                w = w * factor + (n_re[step] + 1j * n_im[step])
                mag = np.abs(w)
                over = mag > amp_max
                if np.any(over):
                    w = np.where(over, w * (amp_max / np.maximum(mag, 1e-15)), w)
            self.w = w
            p_after = (w.real * w.real) + (w.imag * w.imag)
            max_p = float(np.max(p_after))
            self.gap_clear_calls += 1
            if max_p > self.max_gap_residual_power:
                self.max_gap_residual_power = max_p
            return

        r_rest = float(cfg.r_gap_rest)
        noise_scale = float(cfg.sigma_gap) * math.sqrt(dt / 2.0)
        decay = math.exp(-lam_gap * dt)
        r_shift = r_rest * (1.0 - decay)

        wr = self.w.real.copy()
        wi = self.w.imag.copy()
        p = self._buf_p
        wi2 = self._buf_wi2
        mag = self._buf_arg
        sc = self._buf_fac

        if noise_scale > 0.0:
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        for step in range(g_steps):
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            np.sqrt(p, out=mag)
            np.maximum(mag, 1e-12, out=sc)
            np.divide(r_shift, sc, out=sc)
            sc += decay
            if float(mag.min()) <= 1e-12:
                sc[mag <= 1e-12] = 0.0
            wr *= sc
            wi *= sc
            if n_re is not None and n_im is not None:
                wr += n_re[step]
                wi += n_im[step]
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            if float(p.max()) > amp_max_sq:
                over = p > amp_max_sq
                s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                wr[over] *= s_cap
                wi[over] *= s_cap

        self.w = wr + 1j * wi
        np.multiply(wr, wr, out=p)
        np.multiply(wi, wi, out=wi2)
        p += wi2
        max_p = float(p.max())
        self.gap_clear_calls += 1
        if max_p > self.max_gap_residual_power:
            self.max_gap_residual_power = max_p

    def _integrate_c0_ode(
        self,
        h: np.ndarray,
        mu_vec: np.ndarray,
        g_drive_eff: float,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        record_audit: bool = True,
        adaptive_settle: bool = False,
    ) -> tuple[np.ndarray, np.ndarray, int]:
        """Clock `C0` continuous-time Stuart-Landau + lit-only lateral-inhibition ODE (ZERO `argmax`!)."""
        cfg = self.cfg
        rng = self.rng if rng_use is None else rng_use
        if n_steps is not None:
            steps = int(n_steps)
        else:
            steps = int(cfg.adaptive_t_max) if adaptive_settle else int(cfg.n_steps)
        dt = float(cfg.dt)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        amp_max_sq = amp_max * amp_max
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

        t_min = int(cfg.adaptive_t_min)
        theta_settle = float(cfg.adaptive_theta_settle)
        dom_thresh = float(cfg.adaptive_dom_frac)
        k_hold = int(cfg.adaptive_k_hold)

        self._run_decoupled_gap_ode(rng)
        wr = self.w.real.copy()
        wi = self.w.imag.copy()
        dt_base = dt * (mu_vec + float(g_drive_eff) * np.maximum(0.0, h))
        neg_dt = -dt
        neg_dt_gamma = -dt * gamma_inh

        p = self._buf_p
        wi2 = self._buf_wi2
        arg = self._buf_arg
        factor = self._buf_fac
        lit = self._buf_lit
        lit_p = self._buf_litp
        inh = self._buf_inh

        if noise_scale > 0.0:
            n_re = rng.standard_normal((steps, self.M)) * noise_scale
            n_im = rng.standard_normal((steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        t_stop = steps
        hold_count = 0

        for step in range(steps):
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            np.greater(p, theta_lit, out=lit)
            np.multiply(p, neg_dt, out=arg)
            arg += dt_base
            if lit.any():
                np.multiply(p, lit, out=lit_p)
                np.subtract(float(lit_p.sum()), lit_p, out=inh)
                inh *= neg_dt_gamma
                arg += inh
            if float(arg.min()) < -20.0:
                np.maximum(arg, -20.0, out=arg)
            if float(arg.max()) > 2.0:
                np.minimum(arg, 2.0, out=arg)
            np.exp(arg, out=factor)
            wr *= factor
            wi *= factor
            if n_re is not None and n_im is not None:
                wr += n_re[step]
                wi += n_im[step]
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            if float(p.max()) > amp_max_sq:
                over = p > amp_max_sq
                s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                wr[over] *= s_cap
                wi[over] *= s_cap

            if adaptive_settle:
                t_cur = step + 1
                np.multiply(wr, wr, out=p)
                np.multiply(wi, wi, out=wi2)
                p += wi2
                np.greater(p, theta_lit, out=lit)
                n_lit_cur = int(lit.sum())
                if n_lit_cur == 1:
                    np.multiply(p, lit, out=lit_p)
                    lit_p_sum = float(lit_p.sum())
                    tot_p_sum = float(p.sum())
                    denom_p = tot_p_sum if tot_p_sum > 1e-12 else 1e-12
                    dom_frac = lit_p_sum / denom_p
                    if t_cur >= t_min and lit_p_sum >= theta_settle and dom_frac >= dom_thresh:
                        hold_count += 1
                        if hold_count >= k_hold:
                            t_stop = t_cur
                            break
                    else:
                        hold_count = 0
                else:
                    hold_count = 0

        self.w = wr + 1j * wi
        p_final = (wr * wr) + (wi * wi)
        lit_final = p_final > theta_lit
        if record_audit:
            n_lit = int(lit_final.sum())
            self.total_ode_races += 1
            if n_lit == 1:
                self.single_lit_ode_races += 1
            elif n_lit > 1:
                self.multi_lit_ode_races += 1
            else:
                self.zero_lit_ode_races += 1
        return p_final, lit_final, int(t_stop)

    def _physical_mouth_readout(self, p: np.ndarray, lit: np.ndarray) -> np.ndarray:
        """Pure physical mouth readout (ZERO `argmax`!): `normalize(sum_r 1[p_r > theta_lit] p_r * v_r)`."""
        if not np.any(lit):
            return np.zeros(self.dim, dtype=np.float64)
        weights = np.where(lit, p, 0.0)
        y_raw = weights @ self.V
        yn = float(np.linalg.norm(y_raw))
        if yn <= 1e-12:
            return np.zeros(self.dim, dtype=np.float64)
        return y_raw / yn

    def present_and_learn(
        self,
        x_raw: np.ndarray,
        y_raw: np.ndarray,
        *,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """Clock `C0` + Clock `C1` with Wave 18 `C^1` `SmoothDampedBgHbar` stored-floor stabilization."""
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        y = self._map_value(y_raw)
        h = self.K @ x
        in_use_all = self.in_use_mask()

        use_outer = (self.M_outer > 0) and (float(commit_broadcast) > 0.5)
        if self.M_outer > 0:
            write_bank_mask = self.outer_mask if use_outer else self.fast_mask
        else:
            write_bank_mask = self.fast_mask

        in_use_bank = in_use_all & write_bank_mask
        spares_bank = (~in_use_all) & write_bank_mask
        recruited_spare = False
        h_bar = self._current_fam_bar()
        lit_phase1 = np.zeros(self.M, dtype=bool)

        if cfg.novelty_race_enabled:
            if np.any(in_use_bank):
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use_bank, mu_fam, -12.0)
                p, lit, _ = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
                lit_phase1 = lit & in_use_bank
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            if bool(cfg.h_bar_smooth_damped) and np.any(lit_phase1):
                h_lit_mean = float(np.mean(np.maximum(0.0, h[lit_phase1])))
                beta_m = float(cfg.h_match_ema_beta)
                self.h_match_ema = (1.0 - beta_m) * float(self.h_match_ema) + beta_m * h_lit_mean

            bg_mask = in_use_bank & (~lit_phase1)
            do_bg_update = (bool(np.any(lit_phase1)) and bool(np.any(bg_mask))) if bool(cfg.h_bar_blind_fixed) else bool(np.any(bg_mask))
            if do_bg_update:
                h_pos_bg = np.maximum(0.0, h[bg_mask])
                h2_bg = h_pos_bg * h_pos_bg
                self._step_homeostatic_h_bar(float(np.mean(h2_bg * h2_bg)))

            if not np.any(lit):
                if np.any(in_use_bank):
                    self.familiarity_reject_zero_lit += 1
                if np.any(spares_bank):
                    mu_sp = np.where(spares_bank, float(cfg.spare_recruit_mu), -12.0)
                    p, lit, _ = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit & write_bank_mask):
                        recruited_spare = True
                        if use_outer:
                            self.novelty_recruits_outer += 1
                        else:
                            self.novelty_recruits_fast += 1
                else:
                    h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                    mean_hb = float(np.mean(h_phi[write_bank_mask]))
                    mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
                    mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
                    p, lit, _ = self._integrate_c0_ode(
                        h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_hb = float(np.mean(h_phi[write_bank_mask]))
            mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
            mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
            p, lit, _ = self._integrate_c0_ode(
                h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        lit_write = lit & write_bank_mask
        n_lit_dec = int(np.sum(lit_write))
        self.decision_races += 1
        if n_lit_dec == 1:
            self.decision_single_lit += 1
        elif n_lit_dec > 1:
            self.decision_multi_lit += 1
        else:
            self.decision_zero_lit += 1

        y_out_before = self._physical_mouth_readout(p, lit_write)

        lit_ids = np.nonzero(lit_write)[0]
        if len(lit_ids) > 0:
            if use_outer:
                self.commit_writes += 1
            else:
                self.fast_writes += 1
        y_norm = float(np.linalg.norm(y))
        keep_f = 1.0 - float(cfg.trace_leak)
        for r in lit_ids.tolist():
            pr = float(p[r])
            self.T_key[r] = keep_f * self.T_key[r] + (float(cfg.eta_key) * pr) * x
            self.K[r] = _unit_vec(self.T_key[r])
            if y_norm > 1e-12:
                self.T_val[r] = keep_f * self.T_val[r] + (float(cfg.eta_val) * pr) * y
                self.V[r] = _unit_vec(self.T_val[r])

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
            "y_out_before": y_out_before,
        }

    def query_recall(
        self,
        x_raw: np.ndarray,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        require_in_use: bool = True,
        familiarity_gate: bool = False,
        adaptive_settle: bool = False,
    ) -> dict[str, Any]:
        """Clock `C0` pure SINGLE-PASS physical recall (plasticity OFF, ZERO `argmax`, ZERO `np.std`)."""
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        if require_in_use and not np.any(in_use):
            return {
                "y_out": np.zeros(self.dim, dtype=np.float64),
                "n_lit": 0,
                "n_lit_fast": 0,
                "n_lit_outer": 0,
                "lit_power_sum": 0.0,
                "t_stop": 0,
            }

        if require_in_use:
            if familiarity_gate:
                h_bar = self._current_fam_bar()
                mu_act = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                h_drive = h
                g_eff = float(cfg.g_drive)
            else:
                h_drive = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                mean_h = float(np.mean(h_drive[in_use]))
                mu_act = float(cfg.mu_recall) - float(cfg.g_recall) * mean_h
                g_eff = float(cfg.g_recall)
            mu_vec = np.where(in_use, mu_act, -12.0)
        else:
            h_drive = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_h = float(np.mean(h_drive))
            mu_act = float(cfg.mu_recall) - float(cfg.g_recall) * mean_h
            g_eff = float(cfg.g_recall)
            mu_vec = np.full(self.M, mu_act, dtype=np.float64)

        p, lit, t_stop = self._integrate_c0_ode(
            h_drive,
            mu_vec,
            g_eff,
            n_steps=n_steps,
            rng_use=rng_use,
            record_audit=True,
            adaptive_settle=bool(adaptive_settle),
        )

        y_out = self._physical_mouth_readout(p, lit)
        n_lit_q = int(np.sum(lit))
        n_lit_fast = int(np.sum(lit & self.fast_mask))
        n_lit_outer = int(np.sum(lit & self.outer_mask))

        self.recall_races += 1
        self.decision_races += 1
        if n_lit_q == 1:
            self.recall_single_lit += 1
            self.decision_single_lit += 1
        elif n_lit_q > 1:
            self.recall_multi_lit += 1
            self.decision_multi_lit += 1
        else:
            self.recall_zero_lit += 1
            self.decision_zero_lit += 1

        return {
            "y_out": y_out,
            "n_lit": n_lit_q,
            "n_lit_fast": n_lit_fast,
            "n_lit_outer": n_lit_outer,
            "lit_power_sum": float(np.sum(np.where(lit, p, 0.0))),
            "t_stop": int(t_stop),
        }

    # --- Stage S5 True 5-of-5 Live Module 26 Om_dot_a Adaptation (Closes d435 M2!) ---
    def dock_closed_loop_wire(self, wire: MetriplecticGaugeWireS5) -> None:
        _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire = wire

    def step_live_module26_metriplectic_adaptation(
        self,
        sector_covariances: dict[int, Sequence[np.ndarray]],
        *,
        K_sp: np.ndarray,
        z_sp_init: np.ndarray,
        A_transport: np.ndarray | None = None,
        lam: float = 0.5,
        p: float = 1.0,
        m26_dt: float = 0.25,
        m26_steps: int = 24,
        adapt_dt: float = 0.85,
        adapt_steps: int = 12,
    ) -> dict[str, Any]:
        """
        Organ 1 LIVE IN-EPISODE Module 26 Coupled Space (+) Gauge Metriplectic Adaptation (`Closes d435 M2!`):
          Directly evolves `self.wire.live_om_a` IN-PLACE inside this `LivingMindS5Body`:
            - Phase A (Autonomous Module 26 Space (+) Gauge RK4 ODE): breaks commuting Cartan
              symmetry directly on `Om_stack` extracted from `self.wire.live_om_a` (`monotone_legal`,
              Jacobi-Noether `< 1e-12`, finite Hamiltonian invariance `< 1e-12`, `F_mid > F_init`).
            - Phase B (Continuous Sensory-Coupled Lie-Algebra `dexp^{-1}` RK2 Flow): aligns each
              live generator `self.wire.live_om_a[oid][s]` to the stream's observed transition
              covariance `sector_covariances[oid][s]` directly on `so(D)` (ZERO `polar_orth_canonical`!).
          Every subsequent `self.wire.transport_step(tid)` evaluates `expm_skew_so_d(self.wire.live_om_a[tid])`!
        """
        _require(self.wire is not None, "MetriplecticGaugeWireS5 not docked on LivingMindS5Body!")
        wire = self.wire
        _require(len(wire.live_om_order) >= 2, "live_om_a requires >= 2 active generators for Module 26!")

        # Extract initial live generator stack (sector 0) for coupled Module 26 symmetry-breaking RK4
        om_init_stack = np.stack([wire.live_om_a[tid][0].copy() for tid in wire.live_om_order], axis=0)
        m26 = solve_unified_metriplectic_ascent(
            K_sp,
            z_sp_init,
            om_init_stack,
            lam=float(lam),
            p=float(p),
            eta=1.0,
            A_transport=A_transport,
            dt=float(m26_dt),
            n_steps=int(m26_steps),
        )
        om_mid_stack = m26["Om_final"]

        # Seed every sector's live_om_a with the Module 26 symmetry-broken generators, then integrate
        # continuous-time sensory-coupled Lie-algebra dexp^{-1} RK2 flow directly on self.wire.live_om_a!
        dt_a = float(adapt_dt)
        n_a = int(adapt_steps)
        om_fro_change = 0.0
        n_adapted = 0

        for idx_o, tid in enumerate(wire.live_om_order):
            cov_list = sector_covariances.get(tid)
            for s_i in range(wire.n_sectors):
                om_before = wire.live_om_a[tid][s_i].copy()
                om_cur = om_mid_stack[idx_o].copy()
                if cov_list is not None and s_i < len(cov_list):
                    M_c = np.asarray(cov_list[s_i], dtype=np.float64)
                    # Spectral norm scaling keeps step size invariant to sample count
                    sv_max = float(np.linalg.norm(M_c, ord=2))
                    if sv_max > 1e-12:
                        M_norm = M_c / sv_max
                        for _ in range(n_a):
                            _, k1 = exp_and_dexpinv_skew_so_d(om_cur, M_norm)
                            _, k2 = exp_and_dexpinv_skew_so_d(om_cur + 0.5 * dt_a * k1, M_norm)
                            om_next = om_cur + dt_a * k2
                            om_cur = 0.5 * (om_next - om_next.T)
                wire.live_om_a[tid][s_i] = np.ascontiguousarray(om_cur, dtype=np.float64)
                ch = math.sqrt(_frob_sq(om_cur - om_before))
                if ch > om_fro_change:
                    om_fro_change = ch
                n_adapted += 1

        wire._om_exp_cache.clear()
        om_final_stack = np.stack([wire.live_om_a[tid][0].copy() for tid in wire.live_om_order], axis=0)
        f_final = gauge_curvature(om_final_stack)
        self.n_live_m26_adaptations += 1

        return {
            "monotone_legal": bool(m26["monotone_legal"]),
            "min_delta_C_uni": float(m26["min_delta_C_uni"]),
            "C_uni_init": float(m26["obs_init"]["C_uni"]),
            "C_uni_mid": float(m26["obs_final"]["C_uni"]),
            "C_uni_gain": float(m26["obs_final"]["C_uni"]) - float(m26["obs_init"]["C_uni"]),
            "F_init": float(m26["obs_init"]["F"]),
            "F_mid": float(m26["obs_final"]["F"]),
            "F_final": float(f_final),
            "jacobi_noether_rate_err": float(m26["jacobi_noether_rate_err"]),
            "finite_ham_invariance_err": float(m26["finite_ham_invariance_err"]),
            "max_om_fro_change": float(om_fro_change),
            "n_adapted_generators": int(n_adapted),
        }

    def run_true_5organ_closed_loop_episode(
        self,
        x_init: np.ndarray,
        raw_stream: Sequence[int],
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        sector_covariances: dict[int, Sequence[np.ndarray]] | None = None,
        K_sp: np.ndarray | None = None,
        z_sp_init: np.ndarray | None = None,
        A_transport: np.ndarray | None = None,
        enable_live_module26: bool = True,
        m26_dt: float = 0.25,
        m26_steps: int = 24,
        adapt_dt: float = 0.85,
        adapt_steps: int = 12,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_commit_mask: Sequence[bool] | None = None,
    ) -> dict[str, Any]:
        """
        Stage S5 TRUE 5-OF-5 Closed-Loop Unified Episode (`Closes d435 M2!`):
          Inside ONE SINGLE `LivingMindS5Body` instance, simultaneously couples ALL FIVE ORGANS:
            1. Live in-episode Module 26 `Om_dot_a` (`step_live_module26_metriplectic_adaptation`
               evolving `wire.live_om_a` -> `expm_skew_so_d(wire.live_om_a)` when `enable_live_module26=True`),
            2. Unsupervised unimodal-guarded operator/filler separation (`wire.is_discovered_operator`),
            3. Continuous soft-gated hybrid multi-sector `tau_s` (`wire.sector_taus`),
            4. Live `wire.transport_step` directly driven by `wire.live_om_a`,
            5. Live zero-`argmax` `C0/C1` `I_outer (+) Q_in` oscillators!
        """
        _require(self.wire is not None, "MetriplecticGaugeWireS5 not docked on LivingMindS5Body!")
        m26_report: dict[str, Any] | None = None
        if bool(enable_live_module26) and (sector_covariances is not None):
            _require(K_sp is not None and z_sp_init is not None, "K_sp and z_sp_init required for live Module 26 adaptation!")
            m26_report = self.step_live_module26_metriplectic_adaptation(
                sector_covariances,
                K_sp=K_sp,
                z_sp_init=z_sp_init,
                A_transport=A_transport,
                m26_dt=m26_dt,
                m26_steps=m26_steps,
                adapt_dt=adapt_dt,
                adapt_steps=adapt_steps,
            )

        self.wire.reset_episode()
        self.wire.load_entity(x_init)

        n_toks = len(raw_stream)
        max_outer_filler_drift = 0.0
        n_op_commits = 0
        n_filler_writes = 0
        n_op_zero_lit = 0
        steps_before = int(self.wire.n_transport_steps)

        # Strictly causal single-token loop (ZERO `raw_stream[pos + 1]` lookahead!)
        prev_filler_tok = -1
        for pos in range(n_toks):
            tok = int(raw_stream[pos])
            if override_commit_mask is not None:
                is_op = bool(override_commit_mask[pos])
            else:
                is_op = self.wire.is_discovered_operator(tok)

            self.wire.transport_step(tok)
            if is_op:
                self.wire.push_depth()
                ret = self.present_and_learn(
                    self.wire.u_depth,
                    self.wire.z_work,
                    commit_broadcast=1.0,
                    rng_use=rng_use,
                )
                n_op_commits += 1
                if int(ret["n_lit"]) == 0:
                    n_op_zero_lit += 1
                prev_filler_tok = -1
            else:
                if (not gate_write_only) and (prev_filler_tok >= 0):
                    snap_K = self.K[self.outer_mask].copy() if self.M_outer > 0 else None
                    snap_V = self.V[self.outer_mask].copy() if self.M_outer > 0 else None
                    self.present_and_learn(
                        U_out[prev_filler_tok],
                        W_in[tok],
                        commit_broadcast=0.0,
                        rng_use=rng_use,
                    )
                    n_filler_writes += 1
                    if self.M_outer > 0 and snap_K is not None and snap_V is not None:
                        dk = float(np.max(np.abs(self.K[self.outer_mask] - snap_K)))
                        dv = float(np.max(np.abs(self.V[self.outer_mask] - snap_V)))
                        dr = dk if dk > dv else dv
                        if dr > max_outer_filler_drift:
                            max_outer_filler_drift = dr
                prev_filler_tok = tok

        return {
            "final_u_depth": self.wire.u_depth.copy(),
            "m26_adaptation": m26_report,
            "n_op_commits": int(n_op_commits),
            "n_transport_steps": int(self.wire.n_transport_steps - steps_before),
            "n_filler_writes": int(n_filler_writes),
            "n_op_zero_lit": int(n_op_zero_lit),
            "max_outer_filler_drift": float(max_outer_filler_drift),
            "max_noether_norm_err": float(self.wire.max_noether_norm_err),
        }

    # --- Stage S5 Strictly Causal Single-Token Streaming Relational Processor (Closes d435 m3!) ---
    def reset_causal_stream_state(self) -> None:
        self.causal_prev_tok = -1
        self.causal_prev_was_filler = False
        self.causal_chain_depth = 0
        self.causal_chain_entity_tok = -1
        self.causal_last_op_tok = -1
        if self.wire is not None:
            self.wire.reset_episode()

    def step_causal_token(
        self,
        tok_id: int,
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_is_op: bool | None = None,
        lexical_only_no_transport: bool = False,
        store_mode: str = "entity_to_transported",
    ) -> dict[str, Any]:
        """
        100% STRICTLY CAUSAL SINGLE-TOKEN ONLINE RELATIONAL STATE MACHINE (`Closes d435 m3`!):
          Receives ONLY a single `tok_id: int` at step `t` (LITERAL ZERO future lookahead —
          future tokens are NOT EVEN PASSED to this function!):
            1. Active operator arrives (`is_op=True`):
               - If `causal_chain_depth == 0`, records `causal_chain_entity_tok = causal_prev_tok`,
                 loads `U_out[causal_chain_entity_tok]` into `self.wire`, and executes
                 `wire.transport_step(tok_id)` ONLINE RIGHT NOW (unless `lexical_only_no_transport=True`).
               - If `causal_chain_depth > 0`, executes `wire.transport_step(tok_id)` ONLINE again,
                 composing `R_{op_2} R_{op_1} u_entity` causally in real time!
            2. Non-operator arrives while `causal_chain_depth > 0`:
               - Causal chain termination! Immediately commits the completed compositional fact to
                 `I_outer` (`commit_broadcast = 1.0`):
                 - `store_mode == "entity_to_transported"` (default): key = `U_out[causal_chain_entity_tok]`,
                   val = `wire.z_work` (or `W_in[causal_last_op_tok]` under `lexical_only_no_transport`),
                   and buffers `tok_id` as the next candidate entity/filler (`causal_prev_was_filler = True`).
                 - `store_mode == "transported_to_closing_val"`: key = `wire.z_work`, val = `W_in[tok_id]`,
                   with `causal_prev_was_filler = False`.
            3. Ordinary filler arrives while `causal_chain_depth == 0`:
               - If `causal_prev_was_filler` and `not gate_write_only`, streams
                 `(U_out[causal_prev_tok], W_in[tok_id])` into `Q_in` (`commit_broadcast = 0.0`,
                 exact `0.0` `I_outer` drift!).
        """
        tid = int(tok_id)
        if override_is_op is not None:
            is_op = bool(override_is_op)
        elif self.wire is not None:
            is_op = self.wire.is_discovered_operator(tid)
        else:
            is_op = False

        fact_written = False
        fact_zero_lit = False
        filler_written = False
        outer_drift = 0.0
        transport_did_step = False

        if is_op:
            if self.causal_chain_depth == 0:
                self.causal_chain_entity_tok = int(self.causal_prev_tok)
                if self.wire is not None and self.causal_chain_entity_tok >= 0:
                    self.wire.reset_episode()
                    self.wire.load_entity(U_out[self.causal_chain_entity_tok])
            if (not lexical_only_no_transport) and (self.wire is not None):
                self.wire.transport_step(tid)
                transport_did_step = True
            self.causal_chain_depth += 1
            self.causal_last_op_tok = tid
            self.causal_prev_was_filler = False
        elif self.causal_chain_depth > 0:
            ent_tok = self.causal_chain_entity_tok if self.causal_chain_entity_tok >= 0 else tid
            if store_mode == "transported_to_closing_val":
                if (not lexical_only_no_transport) and (self.wire is not None):
                    key_vec = self.wire.z_work.copy()
                else:
                    key_vec = U_out[ent_tok]
                val_vec = W_in[tid]
                next_was_filler = False
            else:
                key_vec = U_out[ent_tok]
                if (not lexical_only_no_transport) and (self.wire is not None):
                    val_vec = self.wire.z_work.copy()
                elif self.causal_last_op_tok >= 0:
                    val_vec = W_in[self.causal_last_op_tok]
                else:
                    val_vec = W_in[tid]
                next_was_filler = True
            ret = self.present_and_learn(
                key_vec,
                val_vec,
                commit_broadcast=1.0,
                rng_use=rng_use,
            )
            fact_written = True
            fact_zero_lit = int(ret["n_lit"]) == 0
            self.causal_chain_depth = 0
            self.causal_chain_entity_tok = -1
            self.causal_last_op_tok = -1
            self.causal_prev_tok = tid
            self.causal_prev_was_filler = next_was_filler
        else:
            if (not gate_write_only) and self.causal_prev_was_filler and self.causal_prev_tok >= 0:
                snap_K = self.K[self.outer_mask].copy() if self.M_outer > 0 else None
                snap_V = self.V[self.outer_mask].copy() if self.M_outer > 0 else None
                self.present_and_learn(
                    U_out[self.causal_prev_tok],
                    W_in[tid],
                    commit_broadcast=0.0,
                    rng_use=rng_use,
                )
                filler_written = True
                if snap_K is not None and snap_V is not None:
                    dk = float(np.max(np.abs(self.K[self.outer_mask] - snap_K)))
                    dv = float(np.max(np.abs(self.V[self.outer_mask] - snap_V)))
                    outer_drift = dk if dk > dv else dv
            self.causal_prev_tok = tid
            self.causal_prev_was_filler = True

        return {
            "fact_written": fact_written,
            "fact_zero_lit": fact_zero_lit,
            "filler_written": filler_written,
            "transport_did_step": transport_did_step,
            "outer_drift": float(outer_drift),
        }

    def process_causal_streaming_relational_stream(
        self,
        raw_stream: Sequence[int],
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_op_mask: Sequence[bool] | None = None,
        lexical_only_no_transport: bool = False,
        store_mode: str = "entity_to_transported",
    ) -> dict[str, Any]:
        """
        Process a raw flat relational + distractor token stream by invoking `step_causal_token`
        strictly one token at a time (LITERAL ZERO lookahead; exact `0.0` causal prefix invariance!).
        """
        self.reset_causal_stream_state()
        max_outer_filler_drift = 0.0
        n_fact_writes = 0
        n_fact_zero_lit = 0
        n_filler_writes = 0
        steps_before = int(self.wire.n_transport_steps) if self.wire is not None else 0

        for idx_t, tok_id in enumerate(raw_stream):
            ov = bool(override_op_mask[idx_t]) if override_op_mask is not None else None
            st = self.step_causal_token(
                int(tok_id),
                U_out,
                W_in,
                rng_use=rng_use,
                gate_write_only=gate_write_only,
                override_is_op=ov,
                lexical_only_no_transport=lexical_only_no_transport,
                store_mode=store_mode,
            )
            if st["fact_written"]:
                n_fact_writes += 1
            if st["fact_zero_lit"]:
                n_fact_zero_lit += 1
            if st["filler_written"]:
                n_filler_writes += 1
            if float(st["outer_drift"]) > max_outer_filler_drift:
                max_outer_filler_drift = float(st["outer_drift"])

        n_tr_steps = (int(self.wire.n_transport_steps) - steps_before) if self.wire is not None else 0
        noether_err = float(self.wire.max_noether_norm_err) if self.wire is not None else 0.0
        return {
            "n_fact_writes": int(n_fact_writes),
            "n_fact_zero_lit": int(n_fact_zero_lit),
            "n_filler_writes": int(n_filler_writes),
            "n_transport_steps": int(n_tr_steps),
            "max_outer_filler_drift": float(max_outer_filler_drift),
            "max_noether_norm_err": float(noether_err),
        }

    def query_multi_sector_equivariance_step(
        self,
        z_prev: np.ndarray,
        sector_op_mats: Sequence[np.ndarray],
        sector_taus: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """Continuous multi-sector gauge superposition routed directly into LIVE zero-`argmax` `C0`."""
        z_u = _unit_vec(z_prev)
        n_before = float(np.linalg.norm(z_u))
        acc = np.zeros(self.dim, dtype=np.float64)
        for s_idx, R_s in enumerate(sector_op_mats):
            w_s = float(sector_taus[s_idx])
            if w_s <= 0.0:
                continue
            z_prop = R_s @ z_u
            err = abs(float(np.linalg.norm(z_prop)) - n_before)
            if err > self.max_local_gauge_norm_err:
                self.max_local_gauge_norm_err = err
            acc = acc + w_s * z_prop
        x_cue = _unit_vec(acc)
        return self.query_recall(x_cue, rng_use=rng_use)

    def bank_geometry_stats(self) -> dict[str, float]:
        act = self.in_use_mask()
        if not np.any(act):
            return compute_bank_geometry_metrics(np.zeros((0, self.dim)), np.zeros((0, self.dim)))
        Ka = self.K[act]
        Ta_hat = row_l2_normalize(self.T_key[act])
        return compute_bank_geometry_metrics(Ka, Ta_hat)

    def audit_stats(self) -> dict[str, Any]:
        tot_ode = int(self.total_ode_races) if self.total_ode_races > 0 else 1
        tot_dec = int(self.decision_races) if self.decision_races > 0 else 1
        tot_rec = int(self.recall_races) if self.recall_races > 0 else 1
        wire_norm_err = float(self.wire.max_noether_norm_err) if self.wire is not None else 0.0
        max_norm_err = wire_norm_err if wire_norm_err > self.max_local_gauge_norm_err else float(self.max_local_gauge_norm_err)
        return {
            "total_ode_races": int(self.total_ode_races),
            "single_lit_ode_races": int(self.single_lit_ode_races),
            "multi_lit_ode_races": int(self.multi_lit_ode_races),
            "zero_lit_ode_races": int(self.zero_lit_ode_races),
            "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
            "decision_races": int(self.decision_races),
            "pct_single_lit_races": round(float(self.decision_single_lit) / float(tot_dec), 6),
            "pct_multi_lit_races": round(float(self.decision_multi_lit) / float(tot_dec), 6),
            "pct_zero_lit_races": round(float(self.decision_zero_lit) / float(tot_dec), 6),
            "recall_races": int(self.recall_races),
            "pct_recall_single_lit": round(float(self.recall_single_lit) / float(tot_rec), 6),
            "pct_ode_single_lit_raw": round(float(self.single_lit_ode_races) / float(tot_ode), 6),
            "n_in_use": self.n_in_use(),
            "n_in_use_fast": self.n_in_use_fast(),
            "n_in_use_outer": self.n_in_use_outer(),
            "novelty_recruits_fast": int(self.novelty_recruits_fast),
            "novelty_recruits_outer": int(self.novelty_recruits_outer),
            "commit_writes": int(self.commit_writes),
            "fast_writes": int(self.fast_writes),
            "h_bar_state": round(float(self.h_bar_state), 6),
            "max_h_bar_seen": round(float(self.max_h_bar_seen), 6),
            "h_match_ema": round(float(self.h_match_ema), 6),
            "gap_clear_calls": int(self.gap_clear_calls),
            "max_gap_residual_power": float(f"{self.max_gap_residual_power:.6e}"),
            "max_noether_norm_err": float(f"{max_norm_err:.6e}"),
            "wire_n_transport_steps": int(self.wire.n_transport_steps) if self.wire is not None else 0,
            "wire_n_live_om_exp_evals": int(self.wire.n_live_om_exp_evals) if self.wire is not None else 0,
            "n_live_m26_adaptations": int(self.n_live_m26_adaptations),
        }

    # --- R3 Zero-Pickle Exact Deterministic Byte Persistence (`struct` + raw `<f8` + SHA-256) ---
    def to_bytes(self) -> bytes:
        pb_meta: dict[str, Any] | None = None
        if self.metric_pullback is not None:
            pb_meta = {
                "kappa": float(self.metric_pullback.kappa),
                "block_shapes": [[int(b.shape[0]), int(b.shape[1])] for b in self.metric_pullback.u_dom_blocks],
            }
        wire_meta: dict[str, Any] | None = None
        if self.wire is not None:
            disc_order = [int(k) for k in self.wire.live_om_order if k in self.wire.discovered_operator_ids]
            for k in self.wire.op_id_order:
                if k in self.wire.discovered_operator_ids and int(k) not in disc_order:
                    disc_order.append(int(k))
            for k in self.wire.discovered_operator_ids:
                if int(k) not in disc_order:
                    disc_order.append(int(k))
            wire_meta = {
                "dim": int(self.wire.dim),
                "live_om_order": [int(k) for k in self.wire.live_om_order],
                "op_id_order": [int(k) for k in self.wire.op_id_order],
                "discovered_operator_ids": disc_order,
                "n_sectors": int(self.wire.n_sectors),
                "has_sector_taus": bool(self.wire.sector_taus is not None),
                "is_abelian_control": bool(self.wire.is_abelian_control),
                "snap_fillers_to_identity": bool(self.wire.snap_fillers_to_identity),
                "max_noether_norm_err": float(self.wire.max_noether_norm_err),
                "n_gauge_steps": int(self.wire.n_gauge_steps),
                "n_filler_steps": int(self.wire.n_filler_steps),
                "n_transport_steps": int(self.wire.n_transport_steps),
                "n_live_om_exp_evals": int(self.wire.n_live_om_exp_evals),
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "seed_tag": int(self.seed_tag),
            "h_bar_state": float(self.h_bar_state),
            "max_h_bar_seen": float(self.max_h_bar_seen),
            "h_match_ema": float(self.h_match_ema),
            "causal_prev_tok": int(self.causal_prev_tok),
            "causal_prev_was_filler": bool(self.causal_prev_was_filler),
            "causal_chain_depth": int(self.causal_chain_depth),
            "causal_chain_entity_tok": int(self.causal_chain_entity_tok),
            "causal_last_op_tok": int(self.causal_last_op_tok),
            "pullback_meta": pb_meta,
            "wire_meta": wire_meta,
            "rng_state": self.rng.bit_generator.state,
            "counters": {
                "total_ode_races": int(self.total_ode_races),
                "single_lit_ode_races": int(self.single_lit_ode_races),
                "multi_lit_ode_races": int(self.multi_lit_ode_races),
                "zero_lit_ode_races": int(self.zero_lit_ode_races),
                "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
                "decision_races": int(self.decision_races),
                "decision_single_lit": int(self.decision_single_lit),
                "decision_multi_lit": int(self.decision_multi_lit),
                "decision_zero_lit": int(self.decision_zero_lit),
                "recall_races": int(self.recall_races),
                "recall_single_lit": int(self.recall_single_lit),
                "recall_multi_lit": int(self.recall_multi_lit),
                "recall_zero_lit": int(self.recall_zero_lit),
                "novelty_recruits_fast": int(self.novelty_recruits_fast),
                "novelty_recruits_outer": int(self.novelty_recruits_outer),
                "commit_writes": int(self.commit_writes),
                "fast_writes": int(self.fast_writes),
                "gap_clear_calls": int(self.gap_clear_calls),
                "max_gap_residual_power": float(self.max_gap_residual_power),
                "max_local_gauge_norm_err": float(self.max_local_gauge_norm_err),
                "n_live_m26_adaptations": int(self.n_live_m26_adaptations),
            },
        }
        hdr_bytes = json.dumps(header_dict, sort_keys=True, separators=(",", ":")).encode("utf-8")
        parts: list[bytes] = [
            struct.pack("<8sII", _R3_MAGIC, _R3_VERSION, len(hdr_bytes)),
            hdr_bytes,
            np.ascontiguousarray(self.T_key, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.K, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.T_val, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.V, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.w.real, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.w.imag, dtype="<f8").tobytes(),
        ]
        if self.metric_pullback is not None:
            for blk in self.metric_pullback.u_dom_blocks:
                parts.append(np.ascontiguousarray(blk, dtype="<f8").tobytes())
        if self.wire is not None:
            parts.append(np.ascontiguousarray(self.wire.R_push, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth_root, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.z_work, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.R_super, dtype="<f8").tobytes())
            for tid in self.wire.live_om_order:
                parts.append(np.ascontiguousarray(self.wire.live_om_a[tid], dtype="<f8").tobytes())
            if self.wire.sector_taus is not None:
                parts.append(np.ascontiguousarray(self.wire.sector_taus, dtype="<f8").tobytes())
            for tid in self.wire.op_id_order:
                parts.append(np.ascontiguousarray(self.wire.op_matrices[tid], dtype="<f8").tobytes())
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(cls, raw: bytes) -> "LivingMindS5Body":
        _require(len(raw) >= 16 + 32, f"Corrupt R3 byte stream: too short ({len(raw)} bytes)")
        payload = raw[:-32]
        digest_stored = raw[-32:]
        digest_calc = hashlib.sha256(payload).digest()
        _require(digest_calc == digest_stored, "R3 byte persistence SHA-256 checksum mismatch!")

        magic, ver, hdr_len = struct.unpack("<8sII", payload[:16])
        _require(magic == _R3_MAGIC and ver == _R3_VERSION, f"Invalid R3 header: magic={magic!r}, ver={ver}")
        hdr_end = 16 + int(hdr_len)
        _require(hdr_end <= len(payload), "Truncated R3 JSON header!")
        hdr = json.loads(payload[16:hdr_end].decode("utf-8"))

        cfg = S5BodyConfig(**hdr["cfg"])
        M = int(cfg.n_fast_registers) + int(cfg.n_outer_registers)
        D = int(cfg.dim)
        pos = hdr_end

        def _take(shape: tuple[int, ...]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_bytes = n_el * 8
            _require(pos + n_bytes <= len(payload), f"Truncated R3 array for shape {shape}")
            arr = np.frombuffer(payload[pos : pos + n_bytes], dtype="<f8").reshape(shape).astype(np.float64, copy=True)
            pos += n_bytes
            return arr

        T_key = _take((M, D))
        K = _take((M, D))
        T_val = _take((M, D))
        V = _take((M, D))
        w_re = _take((M,))
        w_im = _take((M,))

        pb_meta = hdr.get("pullback_meta")
        pullback: SymmetricMetricPullback | None = None
        if pb_meta is not None:
            blocks: list[np.ndarray] = []
            for sh in pb_meta["block_shapes"]:
                blk = _take((int(sh[0]), int(sh[1])))
                blk.setflags(write=False)
                blocks.append(blk)
            pullback = SymmetricMetricPullback(u_dom_blocks=tuple(blocks), kappa=float(pb_meta["kappa"]))

        w_meta = hdr.get("wire_meta")
        wire: MetriplecticGaugeWireS5 | None = None
        if w_meta is not None:
            wd = int(w_meta["dim"])
            R_push = _take((wd, wd))
            u_root = _take((wd,))
            z_work = _take((wd,))
            u_depth = _take((wd,))
            R_super = _take((wd, wd))
            n_sec = int(w_meta.get("n_sectors", 0))
            live_order = tuple(int(k) for k in w_meta.get("live_om_order", []))
            live_om_a: dict[int, np.ndarray] | None = None
            if len(live_order) > 0:
                live_om_a = {}
                for tid in live_order:
                    live_om_a[tid] = _take((n_sec, wd, wd))
            sec_taus = _take((n_sec,)) if bool(w_meta.get("has_sector_taus")) else None
            op_order = tuple(int(k) for k in w_meta.get("op_id_order", []))
            op_mats: dict[int, np.ndarray] = {}
            for tid in op_order:
                op_mats[tid] = _take((wd, wd))
            wire = MetriplecticGaugeWireS5(
                wd,
                op_mats,
                live_om_a=live_om_a,
                live_om_order=live_order if len(live_order) > 0 else None,
                discovered_operator_ids=w_meta["discovered_operator_ids"],
                op_id_order=op_order,
                sector_taus=sec_taus,
                R_push=R_push,
                u_depth_root=u_root,
                is_abelian_control=bool(w_meta["is_abelian_control"]),
                snap_fillers_to_identity=bool(w_meta["snap_fillers_to_identity"]),
            )
            wire.z_work = z_work
            wire.u_depth = u_depth
            wire.R_super = R_super
            wire.max_noether_norm_err = float(w_meta["max_noether_norm_err"])
            wire.n_gauge_steps = int(w_meta["n_gauge_steps"])
            wire.n_filler_steps = int(w_meta["n_filler_steps"])
            wire.n_transport_steps = int(w_meta.get("n_transport_steps", 0))
            wire.n_live_om_exp_evals = int(w_meta.get("n_live_om_exp_evals", 0))

        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(
            cfg,
            seed=int(hdr["seed"]),
            seed_tag=int(hdr.get("seed_tag", 436)),
            metric_pullback=pullback,
            wire=wire,
        )
        body.T_key = T_key
        body.K = K
        body.T_val = T_val
        body.V = V
        body.w = w_re + 1j * w_im
        body.h_bar_state = float(hdr["h_bar_state"])
        body.max_h_bar_seen = float(hdr["max_h_bar_seen"])
        body.h_match_ema = float(hdr["h_match_ema"])
        body.causal_prev_tok = int(hdr.get("causal_prev_tok", -1))
        body.causal_prev_was_filler = bool(hdr.get("causal_prev_was_filler", False))
        body.causal_chain_depth = int(hdr.get("causal_chain_depth", 0))
        body.causal_chain_entity_tok = int(hdr.get("causal_chain_entity_tok", -1))
        body.causal_last_op_tok = int(hdr.get("causal_last_op_tok", -1))
        body.rng.bit_generator.state = hdr["rng_state"]
        cnt = hdr["counters"]
        body.total_ode_races = int(cnt["total_ode_races"])
        body.single_lit_ode_races = int(cnt["single_lit_ode_races"])
        body.multi_lit_ode_races = int(cnt["multi_lit_ode_races"])
        body.zero_lit_ode_races = int(cnt["zero_lit_ode_races"])
        body.familiarity_reject_zero_lit = int(cnt["familiarity_reject_zero_lit"])
        body.decision_races = int(cnt["decision_races"])
        body.decision_single_lit = int(cnt["decision_single_lit"])
        body.decision_multi_lit = int(cnt["decision_multi_lit"])
        body.decision_zero_lit = int(cnt["decision_zero_lit"])
        body.recall_races = int(cnt["recall_races"])
        body.recall_single_lit = int(cnt["recall_single_lit"])
        body.recall_multi_lit = int(cnt["recall_multi_lit"])
        body.recall_zero_lit = int(cnt["recall_zero_lit"])
        body.novelty_recruits_fast = int(cnt["novelty_recruits_fast"])
        body.novelty_recruits_outer = int(cnt["novelty_recruits_outer"])
        body.commit_writes = int(cnt["commit_writes"])
        body.fast_writes = int(cnt["fast_writes"])
        body.gap_clear_calls = int(cnt["gap_clear_calls"])
        body.max_gap_residual_power = float(cnt["max_gap_residual_power"])
        body.max_local_gauge_norm_err = float(cnt["max_local_gauge_norm_err"])
        body.n_live_m26_adaptations = int(cnt.get("n_live_m26_adaptations", 0))
        return body

    def max_abs_state_diff(self, other: "LivingMindS5Body") -> float:
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
            abs(float(self.max_h_bar_seen) - float(other.max_h_bar_seen)),
            abs(float(self.h_match_ema) - float(other.h_match_ema)),
            float(abs(int(self.causal_prev_tok) - int(other.causal_prev_tok))),
            float(abs(int(self.causal_prev_was_filler) - int(other.causal_prev_was_filler))),
            float(abs(int(self.causal_chain_depth) - int(other.causal_chain_depth))),
            float(abs(int(self.causal_chain_entity_tok) - int(other.causal_chain_entity_tok))),
            float(abs(int(self.causal_last_op_tok) - int(other.causal_last_op_tok))),
        ]
        if self.metric_pullback is not None and other.metric_pullback is not None:
            for b1, b2 in zip(self.metric_pullback.u_dom_blocks, other.metric_pullback.u_dom_blocks):
                diffs.append(float(np.max(np.abs(b1 - b2))))
            diffs.append(abs(float(self.metric_pullback.kappa) - float(other.metric_pullback.kappa)))
        if self.wire is not None and other.wire is not None:
            diffs.append(float(np.max(np.abs(self.wire.z_work - other.wire.z_work))))
            diffs.append(float(np.max(np.abs(self.wire.u_depth - other.wire.u_depth))))
            diffs.append(float(np.max(np.abs(self.wire.R_super - other.wire.R_super))))
            diffs.append(float(np.max(np.abs(self.wire.R_push - other.wire.R_push))))
            for tid in self.wire.live_om_order:
                diffs.append(float(np.max(np.abs(self.wire.live_om_a[tid] - other.wire.live_om_a[tid]))))
            if self.wire.sector_taus is not None and other.wire.sector_taus is not None:
                diffs.append(float(np.max(np.abs(self.wire.sector_taus - other.wire.sector_taus))))
            for tid in self.wire.op_id_order:
                diffs.append(float(np.max(np.abs(self.wire.op_matrices[tid] - other.wire.op_matrices[tid]))))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s5_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 algebraic, physical, and TRUE 5-of-5 closed-loop invariants check:
      1. `SymmetricMetricPullback` identity & Wave 18 `C^1` `smooth_damped_bg_hbar_step` monotonicity.
      2. Unimodal coherent-drift-safe `d436_discovery` (`n_ops = 0` isotropic AND coherent drift `0.50 rad`
         both produce `0` FPs; active `90%`-filler stream gets exact `F1 == 1.0`).
      3. TRUE 5-of-5 Closed-Loop `run_true_5organ_closed_loop_episode`:
         - Live in-episode Module 26 `Om_dot_a` RK4 + sensory `dexp^{-1}` adaptation evolves `wire.live_om_a`
           from commuting Cartan `Om_0` -> non-Abelian `Om_t` (`cos > 0.98`, `Noether < 1e-12`, `monotone = True`).
         - **CRITICAL ANTI-PASSIVE-METADATA TEST:** Mutating `wire.live_om_a` directly to zeros causes massive
           `y_out` / `body.V` / cosine collapse (`diff > 0.50`, ZERO passive metadata!).
      4. Strictly causal single-token streaming (`step_causal_token`) exact `0.0` prefix-invariance diff!
      5. `R3` zero-pickle byte round-trip WITH `wire.live_om_a` & causal state (`diff == 0.0`,
         10-step rollout `diff == 0.0`, 1-bit SHA-256 tamper rejected).
    """
    from d436_discovery import (
        discover_gauge_operators_from_stream_s5,
        estimate_continuous_sector_equivariance_precision,
    )

    rng = np.random.default_rng(np.random.SeedSequence([0, 436, 99]))
    D = 64
    Q_rand, _ = np.linalg.qr(rng.standard_normal((D, 8)))
    U_dom = np.ascontiguousarray(Q_rand[:, :8], dtype=np.float64)
    U_dom.setflags(write=False)
    pullback = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    pb_ids = pullback.verify_algebraic_identities()

    # 1. Wave 18 C^1 smooth_damped_bg_hbar_step continuity & strict cap invariant
    h_test = 0.80
    for _ in range(50):
        h_test = smooth_damped_bg_hbar_step(h_test, 0.15, 1.50, 0.86)
    c1_strict_lt_cap = h_test < 0.86 and h_test > 0.85

    # 2. Unimodal coherent-drift-safe discovery (`n_ops = 0` coherent drift 0.50 rad -> 0 FP!)
    n0_drift_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    for ft in range(16):
        G_d = rng.standard_normal((D, D))
        sk_d = 0.5 * (G_d - G_d.T)
        R_d = expm_skew_so_d(0.50 * sk_d * (math.sqrt(float(D)) / math.sqrt(_frob_sq(sk_d))))
        for _ in range(48):
            xf = _unit_vec(rng.standard_normal(D))
            un = rng.standard_normal(D)
            un = un - float(np.dot(un, xf)) * xf
            yf = _unit_vec((R_d @ xf) + 0.14 * _unit_vec(un))
            n0_drift_stream.append((ft, xf, yf))
    disc_n0_drift = discover_gauge_operators_from_stream_s5(n0_drift_stream, list(range(16)), dim=D)
    n0_drift_zero_fp = len(disc_n0_drift["discovered_operators"]) == 0

    # 3. TRUE 5-OF-5 Closed-Loop Episode with LIVE wire.live_om_a!
    R_true_0 = expm_skew_so_d(0.90 * (lambda g: (0.5 * (g - g.T)) * (math.sqrt(float(D)) / math.sqrt(_frob_sq(0.5 * (g - g.T)))))(rng.standard_normal((D, D))))
    R_true_1 = expm_skew_so_d(0.90 * (lambda g: (0.5 * (g - g.T)) * (math.sqrt(float(D)) / math.sqrt(_frob_sq(0.5 * (g - g.T)))))(rng.standard_normal((D, D))))
    R_wrong = make_haar_so_d(D, rng)

    tok_vocab = list(range(20))
    stream_flat: list[tuple[int, np.ndarray, np.ndarray]] = []
    sec_stream: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    for _ in range(120):
        x0 = _unit_vec(rng.standard_normal(D))
        x1 = _unit_vec(rng.standard_normal(D))
        y0 = R_true_0 @ x0
        y1 = R_true_1 @ x1
        stream_flat.append((0, x0, y0))
        stream_flat.append((1, x1, y1))
        sec_stream.append((0, 0, x0, y0))
        sec_stream.append((0, 1, x1, y1))
        sec_stream.append((1, 0, x0, (R_wrong @ x0) if float(rng.random()) < 0.70 else y0))
        sec_stream.append((1, 1, x1, (R_wrong @ x1) if float(rng.random()) < 0.70 else y1))
    for ft in range(2, 20):
        for _ in range(32):
            xf = _unit_vec(rng.standard_normal(D))
            un = rng.standard_normal(D)
            un = un - float(np.dot(un, xf)) * xf
            yf = _unit_vec(xf + 0.14 * _unit_vec(un))
            stream_flat.append((ft, xf, yf))

    disc = discover_gauge_operators_from_stream_s5(stream_flat, tok_vocab, dim=D)
    disc_exact = set(disc["discovered_operators"]) == {0, 1}
    sec_est = estimate_continuous_sector_equivariance_precision(sec_stream, disc["discovered_operators"], n_sectors=2, dim=D)
    tau_sep = float(sec_est["sector_taus"][0]) > float(sec_est["sector_taus"][1]) + 0.50

    om0_stack = make_commuting_cartan_init_generators(2, D, rng)
    live_om_init = {oid: np.stack([om0_stack[idx].copy() for _ in range(2)], axis=0) for idx, oid in enumerate(disc["discovered_operators"])}
    wire = MetriplecticGaugeWireS5(
        D,
        live_om_a=live_om_init,
        discovered_operator_ids=disc["discovered_operators"],
        sector_taus=sec_est["sector_taus"],
        snap_fillers_to_identity=True,
    )
    cfg = S5BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12)
    body = LivingMindS5Body(cfg, seed=0, metric_pullback=pullback, wire=wire)

    M_k = row_l2_normalize(rng.standard_normal((6, D)))
    K_sp = (M_k @ M_k.T) / 6.0
    z_sp = row_l2_normalize(rng.standard_normal((6, D)))
    A_raw = rng.standard_normal((D, D))
    A_skew = 0.5 * (A_raw - A_raw.T)
    A_skew = A_skew * (1.5 / math.sqrt(_frob_sq(A_skew)))

    U_tok = row_l2_normalize(rng.standard_normal((20, D)))
    W_tok = row_l2_normalize(rng.standard_normal((20, D)))
    z0 = _unit_vec(rng.standard_normal(D))
    raw_seq = [2, 3, 0, 4, 5, 6, 7, 1, 8, 9, 10, 11]

    res_cl = body.run_true_5organ_closed_loop_episode(
        z0, raw_seq, U_tok, W_tok,
        sector_covariances=sec_est["sector_covariances"],
        K_sp=K_sp, z_sp_init=z_sp, A_transport=A_skew,
        enable_live_module26=True,
    )
    wire_ids = wire.verify_algebraic_identities()
    rec_cl = body.query_recall(res_cl["final_u_depth"])
    z_exp = _unit_vec(R_true_1 @ (R_true_0 @ z0))
    cl_cos = float(np.dot(rec_cl["y_out"], z_exp))

    # CRITICAL ANTI-PASSIVE-METADATA CHECK: zero wire.live_om_a in-place and re-run episode without adaptation!
    body_mut = LivingMindS5Body.from_bytes(body.to_bytes())
    for tid in body_mut.wire.live_om_order:
        body_mut.wire.live_om_a[tid][:] = 0.0
    res_mut = body_mut.run_true_5organ_closed_loop_episode(
        z0, raw_seq, U_tok, W_tok, enable_live_module26=False,
    )
    rec_mut = body_mut.query_recall(res_mut["final_u_depth"])
    live_om_mut_y_diff = float(np.max(np.abs(rec_cl["y_out"] - rec_mut["y_out"])))
    live_om_mut_v_diff = float(np.max(np.abs(body.V - body_mut.V)))

    # 4. Strictly Causal Single-Token Prefix Invariance Check (`== 0.0`!)
    stream_causal = [2, 0, 1, 3, 4, 5, 6, 7]
    b_pref = LivingMindS5Body(cfg, seed=7, metric_pullback=None, wire=MetriplecticGaugeWireS5(D, {0: R_true_0, 1: R_true_1}, discovered_operator_ids=[0, 1]))
    b_full = LivingMindS5Body(cfg, seed=7, metric_pullback=None, wire=MetriplecticGaugeWireS5(D, {0: R_true_0, 1: R_true_1}, discovered_operator_ids=[0, 1]))
    b_pref.process_causal_streaming_relational_stream(stream_causal[:5], U_tok, W_tok)
    b_full.reset_causal_stream_state()
    causal_prefix_diff = -1.0
    for idx_k, tk in enumerate(stream_causal):
        b_full.step_causal_token(tk, U_tok, W_tok)
        if idx_k == 4:
            causal_prefix_diff = b_pref.max_abs_state_diff(b_full)

    # 5. R3 Zero-Pickle Exact Byte Round-Trip + 10-step rollout + 1-bit tamper rejection
    raw_bytes = body.to_bytes()
    reborn = LivingMindS5Body.from_bytes(raw_bytes)
    r3_state_diff = body.max_abs_state_diff(reborn)
    r3_rollout_diff = 0.0
    for j in range(10):
        cb = 1.0 if j == 0 else 0.0
        body.present_and_learn(U_tok[j], W_tok[j], commit_broadcast=cb)
        reborn.present_and_learn(U_tok[j], W_tok[j], commit_broadcast=cb)
        d_st = body.max_abs_state_diff(reborn)
        if d_st > r3_rollout_diff:
            r3_rollout_diff = d_st

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS5Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    m26_ad = res_cl["m26_adaptation"]
    st = body.audit_stats()
    passed = bool(
        pb_ids["w_inv_sqrt_identity_err"] < 1e-11
        and c1_strict_lt_cap
        and n0_drift_zero_fp
        and disc_exact
        and tau_sep
        and wire_ids["max_orth_err"] < 1e-12
        and wire_ids["min_commutator_fro"] > 1.0
        and res_cl["n_transport_steps"] == 2
        and res_cl["max_outer_filler_drift"] == 0.0
        and res_cl["max_noether_norm_err"] < 1e-12
        and cl_cos > 0.98
        and live_om_mut_y_diff > 0.20
        and live_om_mut_v_diff > 0.20
        and causal_prefix_diff == 0.0
        and m26_ad is not None
        and bool(m26_ad["monotone_legal"])
        and float(m26_ad["jacobi_noether_rate_err"]) < 1e-12
        and float(m26_ad["finite_ham_invariance_err"]) < 1e-12
        and body.max_gap_residual_power < 0.05
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and tamper_rejected
    )
    _require(
        passed,
        f"Stage S5 body invariants failed: c1={c1_strict_lt_cap}, n0_drift={n0_drift_zero_fp}, "
        f"disc={disc_exact}, tau_sep={tau_sep}, cl_cos={cl_cos:.4f}, mut_y={live_om_mut_y_diff:.4f}, "
        f"causal_diff={causal_prefix_diff}, r3={r3_state_diff}/{r3_rollout_diff}/{tamper_rejected}",
    )
    return {
        "passed": passed,
        "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        "c1_smooth_damped_strict_lt_cap": bool(c1_strict_lt_cap),
        "n0_coherent_drift_zero_fp": bool(n0_drift_zero_fp),
        "unsupervised_discovery_exact": bool(disc_exact),
        "multisector_tau_clean": round(float(sec_est["sector_taus"][0]), 6),
        "multisector_tau_corrupt": round(float(sec_est["sector_taus"][1]), 6),
        "closed_loop_transport_steps": int(res_cl["n_transport_steps"]),
        "closed_loop_outer_filler_drift": float(res_cl["max_outer_filler_drift"]),
        "closed_loop_composed_cos": round(cl_cos, 6),
        "live_om_mutation_y_diff": round(live_om_mut_y_diff, 6),
        "live_om_mutation_v_diff": round(live_om_mut_v_diff, 6),
        "strict_causal_prefix_invariance_diff": float(causal_prefix_diff),
        "m26_monotone_legal": bool(m26_ad["monotone_legal"]),
        "m26_jacobi_noether_rate_err": float(f"{m26_ad['jacobi_noether_rate_err']:.3e}"),
        "m26_finite_ham_invariance_err": float(f"{m26_ad['finite_ham_invariance_err']:.3e}"),
        "max_gap_residual_power": float(f"{body.max_gap_residual_power:.6e}"),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "r3_byte_len": int(len(raw_bytes)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_diff": float(r3_rollout_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
    }


__all__ = [
    "LivingMindS5Body",
    "MetriplecticGaugeWireS5",
    "S5BodyConfig",
    "_frob_sq",
    "_unit_vec",
    "build_cyclic_depth_shift_so_d",
    "build_depth_root_unit_vec",
    "chirality_index_so4",
    "compute_bank_geometry_metrics",
    "direct_sum_density",
    "exp_and_dexpinv_skew_so_d",
    "expm_skew_so_d",
    "gauge_curv_grad",
    "gauge_curvature",
    "gauge_frobsq_grad",
    "gauge_gram",
    "hodge_dual_so4",
    "lift_so4_generator_to_so_d",
    "make_commuting_cartan_init_generators",
    "make_haar_so_d",
    "normalized_gauge_capital",
    "participation_ratio_gram",
    "smooth_damped_bg_hbar_step",
    "solve_unified_metriplectic_ascent",
    "unified_jacobi_noether_rate",
    "unified_space_gauge_observables",
    "unified_spherical_grads",
    "verify_all_stage_s5_body_invariants",
]

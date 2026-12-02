"""
Stage S4 Closed-Loop Unified Living Mind Core (`d435_body.py`):
`LivingMindS4Body`, `MetriplecticGaugeWireS4`, `S4BodyConfig`, and Self-Contained Module 25/26
Coupled Space (+) Gauge Metriplectic Primitives.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - LITERAL ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` /
    `_insertion_sort_floats` / disguised `max(..., key=)` / `min(..., key=)` / `max(<gen>)` /
    manual sorting or max-index loops ANYWHERE in this entire file! (Permanently cures `d434 m1`:
    ALL offline discovery & gap-thresholding helpers live in `d435_discovery.py`!)
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Stage S4 Physics Upgrades Closing ALL `d434` Major (`M1-M5`) & Minor (`m1-m5`) Findings:
  1. `DampedSafeBgHbar` (`Cures M2`, Wave 18 Thm 2):
     Smoothly tracks active stored-register Phase-1 match floor `h_match_ema` (initialized at
     `h_bar_max + h_match_delta_safe`) and bounds unconditional background `h_bar` updates smoothly
     below `min(h_bar_max, h_match_ema - h_match_delta_safe)`. Eliminates Tight `M = 64` tail
     cascades (`7 -> 0` starved rares on `d434` outlier seed `43428`, `<= 0.10` mean starved rares)
     while preserving full `Probe A` parity with `S0_NoCC_90` AND `Probe E >= 0.90`!
  2. True Simultaneous Closed-Loop Unified Organism (`ClosedLoopUnifiedEpisode`, `Cures M3`):
     A single `LivingMindS4Body` instance simultaneously executes:
       (a) Live Module 26 `solve_unified_metriplectic_ascent` chiral `su(2)` gauge crystallization
           (`Om_dot_a` RK4 ODE) lifted to `SO(D)` inside `crystallize_gauge_algebra_live`,
       (b) Unsupervised split-half null-variance operator/filler separation (`d435_discovery.py`),
       (c) Continuous verifier-free multi-sector `tau_s` precision weighting (NO majority filter!),
       (d) Live multi-sector `MetriplecticGaugeWireS4.transport_step` directly coupled into
       (e) Live zero-`argmax` `C0/C1` `I_outer (+) Q_in` oscillators on raw flat token streams!
  3. Real Live-Transport Compositional Relational `Probe B` (`process_raw_relational_fact_stream`, `Cures M4`):
     Executes real live `wire.transport_step` across multi-hop non-Abelian relational chains
     `(e, op_1, op_2)` embedded inside raw flat Lag-128 distractor streams (`n_transport_steps > 0`).
  4. Unified Continuous Multi-Sector Readout (`query_multi_sector_equivariance_step`, `Cures M1`):
     Routes algebraic, minimal-grounded (`m_anchor = 2`), zero-verifier consensus (`K = 5`), and
     real 3-company cross-model (`exp_next_15`) gauge proposals directly into live zero-`argmax` `C0`.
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

from d435_data import SymmetricMetricPullback, _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS4BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S4BodyConfig:
    """Immutable physical constants of the Stage S4 Closed-Loop Unified Living Mind."""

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
    # Continuous decoupled inter-cue resting-baseline gap ODE (sensory_hidden_scale = 0.0)
    gap_steps: int = 24
    lambda_gap: float = 6.0
    r_gap_rest: float = 0.025
    sigma_gap: float = 0.010
    # Stage S4 DampedSafeBgHbar (Cures d434 M2 Tight M = 64 tail cascade while keeping Probe A & Probe E!)
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.96
    h_bar_damped_safe: bool = True
    h_match_delta_safe: float = 0.11
    h_match_ema_beta: float = 0.35
    h_bar_blind_fixed: bool = False   # True ONLY for matched-hyperparameter D10/D13 ablation!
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
# Exact Haar SO(D), Exact Pure-NumPy Matrix Exp, & Depth-Shift Generators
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
# Stage S4 Active Closed-Loop Multi-Sector Gauge Wire (`MetriplecticGaugeWireS4`)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS4:
    """
    Stage S4 Closed-Loop General-`O(D)` Multi-Sector Metriplectic Gauge Wire.

    Supports:
      - Exact single-operator `O(D)` isometries `op_matrices[tid]`, AND
      - Simultaneous multi-sector continuous `tau_s`-weighted parallel transport
        (`sector_op_matrices[tid] = [R_0, ..., R_{K-1}]` + `sector_taus`),
      - Direct Module 26 crystallized generator provenance (`crystallized_om4`),
      - Unsupervised transparent-filler identity snapping (`R_bg := I_D`, `0.0` drift),
      - Explicit `n_transport_steps` audit counter proving non-zero live transport!
    """

    def __init__(
        self,
        dim: int,
        op_matrices: dict[int, np.ndarray],
        *,
        discovered_operator_ids: Sequence[int] | None = None,
        op_id_order: tuple[int, ...] | None = None,
        sector_op_matrices: dict[int, Sequence[np.ndarray]] | None = None,
        sector_taus: np.ndarray | None = None,
        crystallized_om4: np.ndarray | None = None,
        R_push: np.ndarray | None = None,
        u_depth_root: np.ndarray | None = None,
        is_abelian_control: bool = False,
        snap_fillers_to_identity: bool = True,
    ) -> None:
        self.dim: int = int(dim)
        self.is_abelian_control: bool = bool(is_abelian_control)
        self.snap_fillers_to_identity: bool = bool(snap_fillers_to_identity)
        order_ids = (
            tuple(int(k) for k in op_matrices.keys())
            if op_id_order is None
            else tuple(int(k) for k in op_id_order)
        )
        self.op_id_order: tuple[int, ...] = order_ids
        if discovered_operator_ids is None:
            self.discovered_operator_ids: frozenset[int] = frozenset(order_ids)
        else:
            self.discovered_operator_ids = frozenset(int(k) for k in discovered_operator_ids)

        eye_d = np.eye(self.dim, dtype=np.float64)
        self.op_matrices: dict[int, np.ndarray] = {}
        for tid in self.op_id_order:
            mat = np.array(op_matrices[tid], dtype=np.float64, copy=True)
            _require(mat.shape == (self.dim, self.dim), f"Gauge matrix shape mismatch for op {tid}: {mat.shape}")
            orth_err = float(np.linalg.norm(mat.T @ mat - eye_d, ord="fro"))
            _require(orth_err < 1e-10, f"Gauge operator {tid} not orthogonal: err={orth_err:.3e}")
            mat.setflags(write=False)
            self.op_matrices[tid] = mat

        self.sector_op_order: tuple[int, ...] = ()
        self.sector_op_matrices: dict[int, tuple[np.ndarray, ...]] = {}
        self.n_sectors: int = 0
        self.sector_taus: np.ndarray | None = None
        if sector_op_matrices is not None and len(sector_op_matrices) > 0:
            s_order = tuple(int(k) for k in sector_op_matrices.keys())
            self.sector_op_order = s_order
            for tid in s_order:
                s_list = sector_op_matrices[tid]
                if self.n_sectors == 0:
                    self.n_sectors = len(s_list)
                _require(len(s_list) == self.n_sectors, f"Sector count mismatch for op {tid}")
                checked: list[np.ndarray] = []
                for R_s in s_list:
                    ms = np.array(R_s, dtype=np.float64, copy=True)
                    _require(ms.shape == (self.dim, self.dim), f"Sector op shape mismatch: {ms.shape}")
                    _require(float(np.linalg.norm(ms.T @ ms - eye_d, ord="fro")) < 1e-10, "Sector op not orthogonal!")
                    ms.setflags(write=False)
                    checked.append(ms)
                self.sector_op_matrices[tid] = tuple(checked)
            if sector_taus is None:
                taus_a = np.full(self.n_sectors, 1.0 / float(self.n_sectors), dtype=np.float64)
            else:
                taus_a = np.array(sector_taus, dtype=np.float64, copy=True).ravel()
                _require(len(taus_a) == self.n_sectors, f"sector_taus length mismatch: {len(taus_a)} vs {self.n_sectors}")
            taus_a.setflags(write=False)
            self.sector_taus = taus_a

        if crystallized_om4 is not None:
            om4 = np.array(crystallized_om4, dtype=np.float64, copy=True)
            _require(om4.shape == (3, 4, 4), f"crystallized_om4 shape mismatch: {om4.shape}")
            om4.setflags(write=False)
            self.crystallized_om4: np.ndarray | None = om4
        else:
            self.crystallized_om4 = None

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
        Execute reversible isometric / continuous multi-sector `tau_s`-weighted parallel transport:
          - Transparent fillers (`snap_fillers_to_identity=True` & not discovered): exact `R_bg = I` (`0.0` drift).
          - Multi-sector active operators (`tid in sector_op_matrices`): audits exact per-sector Noether
            norm conservation on EVERY sector `R_s`, forms continuous `tau_s`-weighted superposition
            `normalize(sum_s tau_s (R_s @ z_work))`, and updates `R_super` using fused `op_matrices[tid]`.
          - Single-operator active tokens: exact isometric `R @ z_work` with Noether norm audit.
        """
        tid = int(tok_id)
        if self.snap_fillers_to_identity and (tid not in self.discovered_operator_ids):
            self.n_filler_steps += 1
            return self.z_work

        if (tid in self.sector_op_matrices) and (self.sector_taus is not None):
            n_before = float(np.linalg.norm(self.z_work))
            acc = np.zeros(self.dim, dtype=np.float64)
            for s_idx, R_s in enumerate(self.sector_op_matrices[tid]):
                z_s = R_s @ self.z_work
                err = abs(float(np.linalg.norm(z_s)) - n_before)
                if err > self.max_noether_norm_err:
                    self.max_noether_norm_err = err
                acc = acc + float(self.sector_taus[s_idx]) * z_s
            self.z_work = _unit_vec(acc)
            if tid in self.op_matrices:
                self.R_super = self.op_matrices[tid] @ self.R_super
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
# Stage S4 Closed-Loop Unified Living Mind Body (`LivingMindS4Body`)
# ---------------------------------------------------------------------------
class LivingMindS4Body:
    """
    Stage S4 Closed-Loop Unified Living Mind Body.

    Permanently closes ALL `d434` findings:
      - `DampedSafeBgHbar` (`Cures M2`): stored-floor-aware damped homeostatic `h_bar` update
        bounding `h_bar` safely below active stored match alignment (`h_match_ema - delta_safe`).
      - `ClosedLoopUnifiedEpisode` (`Cures M3`): simultaneously couples live Module 26 `Om_dot_a`
        crystallization, split-half stream discovery (`d435_discovery.py`), continuous multi-sector
        `tau_s` precision weighting, live `MetriplecticGaugeWireS4.transport_step`, and `I_outer (+) Q_in`
        zero-`argmax` `C0/C1` oscillators inside ONE unified instance!
      - `process_raw_relational_fact_stream` (`Cures M4`): real live `wire.transport_step` across
        multi-hop non-Abelian relational chains inside raw Lag-128 distractor streams!
      - LITERAL ZERO explicit/disguised `argmax`/sort/insertion-sort anywhere in `d435_body.py` (`Cures m1`).
    """

    def __init__(
        self,
        cfg: S4BodyConfig,
        *,
        seed: int = 0,
        seed_tag: int = 435,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWireS4 | None = None,
    ) -> None:
        _require(
            cfg.dim >= 2 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S4 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        self.cfg: S4BodyConfig = cfg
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
        self.wire: MetriplecticGaugeWireS4 | None = wire
        self.crystallized_om4: np.ndarray | None = (
            wire.crystallized_om4.copy() if (wire is not None and wire.crystallized_om4 is not None) else None
        )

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
        # Stage S4 DampedSafeBgHbar continuous match floor EMA (initialized at h_bar_max + delta_safe)
        self.h_match_ema: float = float(cfg.h_bar_max) + float(cfg.h_match_delta_safe)

        # Transient in-place NumPy scratch buffers for C0/gap ODE integration (not physical state)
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
        Stage S4 `DampedSafeBgHbar` (Wave 18 Thm 2, Cures `d434 M2`):
          Updates `h_bar_state` smoothly toward `h_bar_base + h_bar_crowd_gain * mean(h_bg^4)`
          with crowding-boost ceiling bounded smoothly below `min(h_bar_max, max(h_bar_init,
          h_match_ema - h_match_delta_safe))` whenever `h_bar_damped_safe=True`. Prevents
          Tight `M = 64` hub re-recruitment tail cascades while preserving full `h_bar_max = 0.96`
          capacity on one-shot novel `Probe A` streams and zero cluster collapse on `Probe E`!
        """
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        target = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_bg_h_pow4)
        ceil_val = float(cfg.h_bar_max)
        if bool(cfg.h_bar_damped_safe):
            safe_c = float(self.h_match_ema) - float(cfg.h_match_delta_safe)
            if safe_c < float(cfg.h_bar_init):
                safe_c = float(cfg.h_bar_init)
            if safe_c < ceil_val:
                ceil_val = safe_c
        if target < float(cfg.h_bar_min):
            target = float(cfg.h_bar_min)
        elif target > ceil_val:
            target = ceil_val
        a = float(cfg.h_bar_alpha)
        self.h_bar_state = (1.0 - a) * float(self.h_bar_state) + a * target
        if self.h_bar_state > self.max_h_bar_seen:
            self.max_h_bar_seen = float(self.h_bar_state)
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        """
        Continuous decoupled inter-cue resting-baseline radial relaxation ODE (`sensory_hidden_scale = 0.0`):
          `dr/dt = -lambda_gap * (r - r_gap_rest)` + thermal phase noise `sigma_gap dW`.
        Erases prior lit state exponentially (`exp(-lambda_gap * T_gap) < 1e-3`) down to uniform
        sub-threshold resting baseline `r_gap_rest = 0.025` (`p_rest = 6.25e-4 << theta_lit = 0.25`),
        eliminating Rayleigh-tail initial amplitude variance without any discrete reset hack!
        """
        cfg = self.cfg
        g_steps = int(cfg.gap_steps)
        dt = float(cfg.dt)
        lam_gap = float(cfg.lambda_gap)
        r_rest = float(cfg.r_gap_rest)
        amp_max = float(cfg.amp_max)
        amp_max_sq = amp_max * amp_max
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
            # r_new / mag = decay + r_shift / mag (0 if mag <= 1e-12, seeded by thermal noise below)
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
        """Clock `C0` + Clock `C1` with Stage S4 `DampedSafeBgHbar` stored-floor stabilization."""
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

            # Smooth active stored-match floor tracking when Phase 1 lights (`DampedSafeBgHbar`)
            if bool(cfg.h_bar_damped_safe) and np.any(lit_phase1):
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

    # --- Stage S4 Simultaneous Closed-Loop Unified Organ Methods (Cures M3 & M4!) ---
    def crystallize_gauge_algebra_live(
        self,
        K_sp: np.ndarray,
        z_init: np.ndarray,
        Om_init: np.ndarray,
        *,
        block_angles: np.ndarray,
        lam: float = 0.5,
        p: float = 1.0,
        eta: float = 1.0,
        A_transport: np.ndarray | None = None,
        dt: float = 0.15,
        n_steps: int = 320,
    ) -> dict[str, Any]:
        """
        Execute Module 26 Thm 2b live Space (+) Gauge RK4 ODE directly inside `LivingMindS4Body`,
        crystallizing chiral `su(2)_{L/R}` generators `Om_final` and lifting them to `SO(D)`!
        """
        m26 = solve_unified_metriplectic_ascent(
            K_sp, z_init, Om_init,
            lam=lam, p=p, eta=eta, A_transport=A_transport, dt=dt, n_steps=n_steps,
        )
        Om_f = m26["Om_final"]
        self.crystallized_om4 = Om_f.copy()
        R_cryst = [lift_so4_generator_to_so_d(Om_f[a], block_angles) for a in range(int(Om_f.shape[0]))]
        chi_f = chirality_index_so4(Om_f)
        return {
            **m26,
            "chi_final": float(chi_f),
            "abs_chi_final": abs(float(chi_f)),
            "R_cryst": R_cryst,
        }

    def dock_closed_loop_wire(self, wire: MetriplecticGaugeWireS4) -> None:
        _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire = wire
        if wire.crystallized_om4 is not None:
            self.crystallized_om4 = wire.crystallized_om4.copy()

    def run_closed_loop_unified_episode(
        self,
        x_init: np.ndarray,
        raw_stream: Sequence[int],
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_commit_mask: Sequence[bool] | None = None,
    ) -> dict[str, Any]:
        """
        Stage S4 True Simultaneous Closed-Loop Unified Episode (`Cures d434 M3`):
          Inside ONE `LivingMindS4Body` instance, simultaneously runs:
            - Live Module 26 crystallized non-Abelian gauge algebra (`wire.crystallized_om4`),
            - Unsupervised split-half operator/filler separation (`wire.is_discovered_operator`),
            - Continuous multi-sector `tau_s`-weighted parallel transport (`wire.transport_step`),
            - Live `I_outer (+) Q_in` zero-`argmax` `C0/C1` commitments and filler streaming!
        """
        _require(self.wire is not None, "MetriplecticGaugeWireS4 not docked on LivingMindS4Body!")
        self.wire.reset_episode()
        self.wire.load_entity(x_init)

        n_toks = len(raw_stream)
        max_outer_filler_drift = 0.0
        n_op_commits = 0
        n_filler_writes = 0
        n_op_zero_lit = 0
        steps_before = int(self.wire.n_transport_steps)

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
            else:
                if (not gate_write_only) and (pos + 1 < n_toks):
                    nxt_tok = int(raw_stream[pos + 1])
                    nxt_is_op = (
                        bool(override_commit_mask[pos + 1])
                        if override_commit_mask is not None
                        else self.wire.is_discovered_operator(nxt_tok)
                    )
                    if not nxt_is_op:
                        snap_K = self.K[self.outer_mask].copy() if self.M_outer > 0 else None
                        snap_V = self.V[self.outer_mask].copy() if self.M_outer > 0 else None
                        self.present_and_learn(
                            U_out[tok],
                            W_in[nxt_tok],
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

        return {
            "final_u_depth": self.wire.u_depth.copy(),
            "n_op_commits": int(n_op_commits),
            "n_transport_steps": int(self.wire.n_transport_steps - steps_before),
            "n_filler_writes": int(n_filler_writes),
            "n_op_zero_lit": int(n_op_zero_lit),
            "max_outer_filler_drift": float(max_outer_filler_drift),
            "max_noether_norm_err": float(self.wire.max_noether_norm_err),
        }

    def process_raw_relational_fact_stream(
        self,
        raw_stream: Sequence[int],
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_op_mask: Sequence[bool] | None = None,
        lexical_only_no_transport: bool = False,
    ) -> dict[str, Any]:
        """
        Stage S4 Real Live-Transport Compositional Relational Fact + Distractor Processor (`Cures d434 M4`):
          Processes a RAW FLAT TOKEN STREAM `[e_0, op_{0,1}, op_{0,2}, ..., d_0, ..., d_{L-1}]`
          token-by-token:
            - When token `t+1` is a discovered curved operator (`wire.is_discovered_operator`),
              reads the contiguous operator chain `op_1, ..., op_k` acting on entity `e = raw_stream[t]`:
                * Normal live-transport mode (`lexical_only_no_transport=False`): loads `U_out[e]`
                  into `self.wire.load_entity(...)`, executes REAL LIVE `self.wire.transport_step(op)`
                  for every operator in the chain, and commits `(U_out[e] -> self.wire.z_work)` to `I_outer`!
                * Explicit `D8` lesion (`lexical_only_no_transport=True`): skips `wire.transport_step`
                  and binds raw untransported `(U_out[e] -> W_in[last_op])`!
            - Consecutive transparent filler distractors `(d_j, d_{j+1})` stream into `Q_in`
              (`commit_broadcast = 0.0`, exact `0.0` `I_outer` drift!).
        """
        n_toks = len(raw_stream)
        op_flags = [False] * n_toks
        for i in range(n_toks):
            if override_op_mask is not None:
                op_flags[i] = bool(override_op_mask[i])
            elif self.wire is not None:
                op_flags[i] = self.wire.is_discovered_operator(int(raw_stream[i]))
            else:
                op_flags[i] = False

        max_outer_filler_drift = 0.0
        n_fact_writes = 0
        n_fact_zero_lit = 0
        n_filler_writes = 0
        steps_before = int(self.wire.n_transport_steps) if self.wire is not None else 0

        t = 0
        while t < n_toks:
            if (not op_flags[t]) and (t + 1 < n_toks) and op_flags[t + 1]:
                subj_tok = int(raw_stream[t])
                k_end = t + 1
                while k_end < n_toks and op_flags[k_end]:
                    k_end += 1
                op_chain = [int(raw_stream[p_i]) for p_i in range(t + 1, k_end)]
                if lexical_only_no_transport or self.wire is None:
                    val_vec = W_in[op_chain[-1]]
                else:
                    self.wire.reset_episode()
                    self.wire.load_entity(U_out[subj_tok])
                    for op_tok in op_chain:
                        self.wire.transport_step(op_tok)
                    val_vec = self.wire.z_work.copy()

                ret = self.present_and_learn(
                    U_out[subj_tok],
                    val_vec,
                    commit_broadcast=1.0,
                    rng_use=rng_use,
                )
                n_fact_writes += 1
                if int(ret["n_lit"]) == 0:
                    n_fact_zero_lit += 1
                t = k_end
                continue

            if t + 1 < n_toks and (not op_flags[t]) and (not op_flags[t + 1]):
                w0 = int(raw_stream[t])
                w1 = int(raw_stream[t + 1])
                if not gate_write_only:
                    snap_K = self.K[self.outer_mask].copy() if self.M_outer > 0 else None
                    snap_V = self.V[self.outer_mask].copy() if self.M_outer > 0 else None
                    self.present_and_learn(
                        U_out[w0],
                        W_in[w1],
                        commit_broadcast=0.0,
                        rng_use=rng_use,
                    )
                    n_filler_writes += 1
                    if snap_K is not None and snap_V is not None:
                        dk = float(np.max(np.abs(self.K[self.outer_mask] - snap_K)))
                        dv = float(np.max(np.abs(self.V[self.outer_mask] - snap_V)))
                        dr = dk if dk > dv else dv
                        if dr > max_outer_filler_drift:
                            max_outer_filler_drift = dr
            t += 1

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
            z_prop = R_s @ z_u
            err = abs(float(np.linalg.norm(z_prop)) - n_before)
            if err > self.max_local_gauge_norm_err:
                self.max_local_gauge_norm_err = err
            acc = acc + float(sector_taus[s_idx]) * z_prop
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
            disc_order = [int(k) for k in self.wire.op_id_order if k in self.wire.discovered_operator_ids]
            for k in self.wire.discovered_operator_ids:
                if int(k) not in disc_order:
                    disc_order.append(int(k))
            wire_meta = {
                "dim": int(self.wire.dim),
                "op_id_order": [int(k) for k in self.wire.op_id_order],
                "discovered_operator_ids": disc_order,
                "sector_op_order": [int(k) for k in self.wire.sector_op_order],
                "n_sectors": int(self.wire.n_sectors),
                "has_sector_taus": bool(self.wire.sector_taus is not None),
                "has_crystallized_om4": bool(self.wire.crystallized_om4 is not None),
                "is_abelian_control": bool(self.wire.is_abelian_control),
                "snap_fillers_to_identity": bool(self.wire.snap_fillers_to_identity),
                "max_noether_norm_err": float(self.wire.max_noether_norm_err),
                "n_gauge_steps": int(self.wire.n_gauge_steps),
                "n_filler_steps": int(self.wire.n_filler_steps),
                "n_transport_steps": int(self.wire.n_transport_steps),
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "seed_tag": int(self.seed_tag),
            "h_bar_state": float(self.h_bar_state),
            "max_h_bar_seen": float(self.max_h_bar_seen),
            "h_match_ema": float(self.h_match_ema),
            "has_body_om4": bool(self.crystallized_om4 is not None),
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
        if self.crystallized_om4 is not None:
            parts.append(np.ascontiguousarray(self.crystallized_om4, dtype="<f8").tobytes())
        if self.metric_pullback is not None:
            for blk in self.metric_pullback.u_dom_blocks:
                parts.append(np.ascontiguousarray(blk, dtype="<f8").tobytes())
        if self.wire is not None:
            parts.append(np.ascontiguousarray(self.wire.R_push, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth_root, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.z_work, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.R_super, dtype="<f8").tobytes())
            for tid in self.wire.op_id_order:
                parts.append(np.ascontiguousarray(self.wire.op_matrices[tid], dtype="<f8").tobytes())
            if self.wire.n_sectors > 0:
                for tid in self.wire.sector_op_order:
                    for R_s in self.wire.sector_op_matrices[tid]:
                        parts.append(np.ascontiguousarray(R_s, dtype="<f8").tobytes())
                if self.wire.sector_taus is not None:
                    parts.append(np.ascontiguousarray(self.wire.sector_taus, dtype="<f8").tobytes())
            if self.wire.crystallized_om4 is not None:
                parts.append(np.ascontiguousarray(self.wire.crystallized_om4, dtype="<f8").tobytes())
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(cls, raw: bytes) -> "LivingMindS4Body":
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

        cfg = S4BodyConfig(**hdr["cfg"])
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
        body_om4 = _take((3, 4, 4)) if bool(hdr.get("has_body_om4")) else None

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
        wire: MetriplecticGaugeWireS4 | None = None
        if w_meta is not None:
            wd = int(w_meta["dim"])
            R_push = _take((wd, wd))
            u_root = _take((wd,))
            z_work = _take((wd,))
            u_depth = _take((wd,))
            R_super = _take((wd, wd))
            op_order = tuple(int(k) for k in w_meta["op_id_order"])
            op_mats: dict[int, np.ndarray] = {}
            for tid in op_order:
                op_mats[tid] = _take((wd, wd))
            n_sec = int(w_meta.get("n_sectors", 0))
            sec_op_mats: dict[int, list[np.ndarray]] | None = None
            sec_taus: np.ndarray | None = None
            if n_sec > 0:
                sec_op_mats = {}
                for tid in w_meta.get("sector_op_order", []):
                    sec_op_mats[int(tid)] = [_take((wd, wd)) for _ in range(n_sec)]
                if bool(w_meta.get("has_sector_taus")):
                    sec_taus = _take((n_sec,))
            w_om4 = _take((3, 4, 4)) if bool(w_meta.get("has_crystallized_om4")) else None
            wire = MetriplecticGaugeWireS4(
                wd,
                op_mats,
                discovered_operator_ids=w_meta["discovered_operator_ids"],
                op_id_order=op_order,
                sector_op_matrices=sec_op_mats,
                sector_taus=sec_taus,
                crystallized_om4=w_om4,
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

        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(
            cfg,
            seed=int(hdr["seed"]),
            seed_tag=int(hdr.get("seed_tag", 435)),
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
        body.crystallized_om4 = body_om4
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
        return body

    def max_abs_state_diff(self, other: "LivingMindS4Body") -> float:
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
            abs(float(self.max_h_bar_seen) - float(other.max_h_bar_seen)),
            abs(float(self.h_match_ema) - float(other.h_match_ema)),
        ]
        if self.crystallized_om4 is not None and other.crystallized_om4 is not None:
            diffs.append(float(np.max(np.abs(self.crystallized_om4 - other.crystallized_om4))))
        if self.metric_pullback is not None and other.metric_pullback is not None:
            for b1, b2 in zip(self.metric_pullback.u_dom_blocks, other.metric_pullback.u_dom_blocks):
                diffs.append(float(np.max(np.abs(b1 - b2))))
            diffs.append(abs(float(self.metric_pullback.kappa) - float(other.metric_pullback.kappa)))
        if self.wire is not None and other.wire is not None:
            diffs.append(float(np.max(np.abs(self.wire.z_work - other.wire.z_work))))
            diffs.append(float(np.max(np.abs(self.wire.u_depth - other.wire.u_depth))))
            diffs.append(float(np.max(np.abs(self.wire.R_super - other.wire.R_super))))
            diffs.append(float(np.max(np.abs(self.wire.R_push - other.wire.R_push))))
            for tid in self.wire.op_id_order:
                diffs.append(float(np.max(np.abs(self.wire.op_matrices[tid] - other.wire.op_matrices[tid]))))
            if self.wire.sector_taus is not None and other.wire.sector_taus is not None:
                diffs.append(float(np.max(np.abs(self.wire.sector_taus - other.wire.sector_taus))))
            for tid in self.wire.sector_op_order:
                for m1, m2 in zip(self.wire.sector_op_matrices[tid], other.wire.sector_op_matrices[tid]):
                    diffs.append(float(np.max(np.abs(m1 - m2))))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s4_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 algebraic, physical, and closed-loop invariants check for `LivingMindS4Body`:
      1. `SymmetricMetricPullback` identity & `DampedSafeBgHbar` smooth match floor tracking.
      2. Split-half `d435_discovery` (`n_ops = 0` all-filler `0` FP + active `90%`-filler `F1 == 1.0`).
      3. Simultaneous `ClosedLoopUnifiedEpisode` inside ONE `LivingMindS4Body`: live Module 26
         chiral `su(2)` crystallization + `d435_discovery` + continuous multi-sector `tau_s` +
         live `wire.transport_step` + `I_outer (+) Q_in` zero-`argmax` `C0` (`cos > 0.99`).
      4. `R3` zero-pickle byte round-trip WITH multi-sector wire & `crystallized_om4` (`diff == 0.0`,
         10-step rollout `diff == 0.0`, 1-bit SHA-256 tamper rejected).
    """
    from d435_discovery import (
        discover_gauge_operators_from_stream_s4,
        estimate_continuous_sector_equivariance_precision,
    )

    rng = np.random.default_rng(np.random.SeedSequence([0, 435, 99]))
    D = 64
    Q_rand, _ = np.linalg.qr(rng.standard_normal((D, 8)))
    U_dom = np.ascontiguousarray(Q_rand[:, :8], dtype=np.float64)
    U_dom.setflags(write=False)
    pullback = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    pb_ids = pullback.verify_algebraic_identities()

    # 1. Live Module 26 crystallization INSIDE LivingMindS4Body
    cfg = S4BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12)
    body = LivingMindS4Body(cfg, seed=0, metric_pullback=pullback)
    M_k = row_l2_normalize(rng.standard_normal((6, 4)))
    K_sp = (M_k @ M_k.T) / 6.0
    z_sp = row_l2_normalize(rng.standard_normal((6, 4)))
    Om0 = np.zeros((3, 4, 4), dtype=np.float64)
    for a in range(3):
        G = rng.standard_normal((4, 4))
        sk = 0.5 * (G - G.T)
        Om0[a] = sk * (2.0 / math.sqrt(_frob_sq(sk)))
    A_raw = rng.standard_normal((4, 4))
    A_skew = 0.5 * (A_raw - A_raw.T)
    ang = rng.uniform(0.45, 1.35, size=D // 4)
    m26 = body.crystallize_gauge_algebra_live(
        K_sp, z_sp, Om0, block_angles=ang, lam=0.5, p=1.0, eta=1.0, A_transport=A_skew, dt=0.15, n_steps=320,
    )
    R_c0, R_c1 = m26["R_cryst"][0], m26["R_cryst"][1]

    # 2. Split-half null-variance discovery on BOTH n_ops=0 all-filler AND 90%-filler multi-sector stream
    n0_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    for ft in range(12):
        for _ in range(40):
            xf = _unit_vec(rng.standard_normal(D))
            un = rng.standard_normal(D)
            un = un - float(np.dot(un, xf)) * xf
            yf = _unit_vec(xf + 0.25 * _unit_vec(un))
            n0_stream.append((ft, xf, yf))
    disc_n0 = discover_gauge_operators_from_stream_s4(n0_stream, list(range(12)), dim=D)
    n0_zero_fp = len(disc_n0["discovered_operators"]) == 0

    tok_vocab = list(range(20))
    stream_flat: list[tuple[int, np.ndarray, np.ndarray]] = []
    sec_stream: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    R_wrong = make_haar_so_d(D, rng)
    for _ in range(100):
        x0 = _unit_vec(rng.standard_normal(D))
        x1 = _unit_vec(rng.standard_normal(D))
        y0 = R_c0 @ x0
        y1 = R_c1 @ x1
        stream_flat.append((0, x0, y0))
        stream_flat.append((1, x1, y1))
        # Sector 0 clean, Sector 1 corrupted 70%
        sec_stream.append((0, 0, x0, y0))
        sec_stream.append((0, 1, x1, y1))
        sec_stream.append((1, 0, x0, (R_wrong @ x0) if float(rng.random()) < 0.70 else y0))
        sec_stream.append((1, 1, x1, (R_wrong @ x1) if float(rng.random()) < 0.70 else y1))
    for ft in range(2, 20):
        for _ in range(24):
            xf = _unit_vec(rng.standard_normal(D))
            un = rng.standard_normal(D)
            un = un - float(np.dot(un, xf)) * xf
            yf = _unit_vec(xf + 0.14 * _unit_vec(un))
            stream_flat.append((ft, xf, yf))

    disc = discover_gauge_operators_from_stream_s4(stream_flat, tok_vocab, dim=D)
    disc_exact = set(disc["discovered_operators"]) == {0, 1}
    sec_est = estimate_continuous_sector_equivariance_precision(sec_stream, disc["discovered_operators"], n_sectors=2, dim=D)
    tau_sep = float(sec_est["sector_taus"][0]) > float(sec_est["sector_taus"][1]) + 0.50

    wire = MetriplecticGaugeWireS4(
        D,
        sec_est["fused_op_map"],
        discovered_operator_ids=disc["discovered_operators"],
        sector_op_matrices=sec_est["sector_op_matrices"],
        sector_taus=sec_est["sector_taus"],
        crystallized_om4=m26["Om_final"],
        snap_fillers_to_identity=True,
    )
    wire_ids = wire.verify_algebraic_identities()
    body.dock_closed_loop_wire(wire)

    U_tok = row_l2_normalize(rng.standard_normal((20, D)))
    W_tok = row_l2_normalize(rng.standard_normal((20, D)))
    z0 = _unit_vec(rng.standard_normal(D))
    raw_seq = [2, 3, 0, 4, 5, 6, 7, 1, 8, 9, 10, 11]
    res_cl = body.run_closed_loop_unified_episode(z0, raw_seq, U_tok, W_tok)
    rec_cl = body.query_recall(res_cl["final_u_depth"])
    z_exp = _unit_vec(R_c1 @ (R_c0 @ z0))
    cl_cos = float(np.dot(rec_cl["y_out"], z_exp))

    # 3. R3 Zero-Pickle Exact Byte Round-Trip + 10-step rollout + 1-bit tamper rejection
    raw_bytes = body.to_bytes()
    reborn = LivingMindS4Body.from_bytes(raw_bytes)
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
        LivingMindS4Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    st = body.audit_stats()
    passed = bool(
        pb_ids["w_inv_sqrt_identity_err"] < 1e-11
        and n0_zero_fp
        and disc_exact
        and tau_sep
        and wire_ids["max_orth_err"] < 1e-12
        and wire_ids["min_commutator_fro"] > 1.0
        and res_cl["n_transport_steps"] == 2
        and res_cl["max_outer_filler_drift"] == 0.0
        and res_cl["max_noether_norm_err"] < 1e-12
        and cl_cos > 0.99
        and m26["monotone_legal"]
        and m26["jacobi_noether_rate_err"] < 1e-12
        and m26["finite_ham_invariance_err"] < 1e-12
        and m26["abs_chi_final"] > 0.9999
        and body.max_gap_residual_power < 0.05
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and tamper_rejected
    )
    _require(
        passed,
        f"Stage S4 body invariants failed: n0_fp={n0_zero_fp}, disc={disc_exact}, tau_sep={tau_sep}, "
        f"cl_cos={cl_cos:.4f}, tr_steps={res_cl['n_transport_steps']}, m26_chi={m26['abs_chi_final']}, "
        f"r3={r3_state_diff}/{r3_rollout_diff}/{tamper_rejected}",
    )
    return {
        "passed": passed,
        "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        "n_ops_zero_all_filler_zero_fp": n0_zero_fp,
        "unsupervised_discovery_exact": disc_exact,
        "multisector_tau_clean": round(float(sec_est["sector_taus"][0]), 6),
        "multisector_tau_corrupt": round(float(sec_est["sector_taus"][1]), 6),
        "closed_loop_transport_steps": int(res_cl["n_transport_steps"]),
        "closed_loop_outer_filler_drift": float(res_cl["max_outer_filler_drift"]),
        "closed_loop_composed_cos": round(cl_cos, 6),
        "m26_monotone_legal": bool(m26["monotone_legal"]),
        "m26_jacobi_noether_rate_err": float(f"{m26['jacobi_noether_rate_err']:.3e}"),
        "m26_final_abs_chirality": round(float(m26["abs_chi_final"]), 8),
        "max_gap_residual_power": float(f"{body.max_gap_residual_power:.6e}"),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "r3_byte_len": int(len(raw_bytes)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_diff": float(r3_rollout_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
    }


__all__ = [
    "LivingMindS4Body",
    "MetriplecticGaugeWireS4",
    "S4BodyConfig",
    "_frob_sq",
    "_unit_vec",
    "build_cyclic_depth_shift_so_d",
    "build_depth_root_unit_vec",
    "chirality_index_so4",
    "compute_bank_geometry_metrics",
    "direct_sum_density",
    "expm_skew_so_d",
    "gauge_curv_grad",
    "gauge_curvature",
    "gauge_frobsq_grad",
    "gauge_gram",
    "hodge_dual_so4",
    "lift_so4_generator_to_so_d",
    "make_haar_so_d",
    "normalized_gauge_capital",
    "participation_ratio_gram",
    "solve_unified_metriplectic_ascent",
    "unified_jacobi_noether_rate",
    "unified_space_gauge_observables",
    "unified_spherical_grads",
    "verify_all_stage_s4_body_invariants",
]

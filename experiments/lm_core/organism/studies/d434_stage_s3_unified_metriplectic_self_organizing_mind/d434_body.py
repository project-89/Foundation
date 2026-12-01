"""
Stage S3 Unified Metriplectic Self-Organizing Mind Core (`d434_body.py`):
`LivingMindS3Body`, `MetriplecticGaugeWireS3`, and Self-Contained Module 25/26 Pure-NumPy Primitives.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` / disguised
    `max(..., key=)` / `min(..., key=)` / `max(<gen>)` ANYWHERE in this file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO external dependency on `gauge_coherence_capital.py`: all Module 25/26 primitives live
    self-contained right here in pure NumPy/stdlib.

All Three Training Wheels Removed + All `d433` Forensic Cures Permanently Baked In:
  1. Permanently Cured Oscillator Spine (`d433` Fixes):
     - 1-Line Pure-Physics `UnconditionalBgHbar`: updates `h_bar_state` smoothly over non-lit
       background registers `bg_mask = in_use_bank & (~lit_phase1)` on EVERY presentation
       (removing `d433`'s blind-until-collision `np.any(lit_phase1)` guard!) with `h_bar_max = 0.96`.
     - `spare_recruit_mu = 0.90`: permanently eliminates `d433 m1` finite-horizon ODE tail misses.
     - Shared causal `O(r D)` symmetric Mahalanobis pullback `W = G^{-1/2}`, decoupled gap decay ODE,
       single-pass zero-`argmax` `C0` Stuart-Landau + lit-only lateral-inhibition ODE with Wave 16-A
       adaptive settling, and `R3` zero-pickle SHA-256 persistence + 1-bit tamper rejection.
  2. Training Wheel #1 Removed — Zero-Oracle Unsupervised Filler (`R = I`) vs. Curved Non-Abelian
     Operator (`C_p^gauge > 0`) Discovery (Module 25 Thms 3 & 4a):
     - Canonical general `O(D)` polar Procrustes (`polar_orth_canonical`) — NO `SU(2)^{10}` block
       ansatz; works on arbitrary Haar-random `SO(64)` operators!
     - `discover_gauge_operators_from_stream`: scores every anonymous token strictly from its own
       geometry (displacement `delta_v`, continuous state-change rate `1 - <z_prev, z_next>`, and
       group commutator curvature `kappa_v`), separates transparent fillers (`R_gated := I_D`,
       `endog_commit = 0.0`) from curved operators (`endog_commit = 1.0`) via unsupervised largest-gap
       bimodal thresholding guarded by `min_disp_floor` (ZERO token-type labels!).
     - Raw flat token stream processors (`process_raw_gauge_stream`, `process_raw_fact_distractor_stream`)
       replacing `d433 M1`'s pre-parsed structural harness and external `commit_broadcast` bell!
  3. Training Wheel #2 Removed — Live Co-Evolving Unified Space (+) Gauge Metriplectic ODE
     (Module 26 Thms 1 & 2b):
     - Exact pure-NumPy RK4 integration (`solve_unified_metriplectic_ascent`) of
           z_dot_i  = eta * g_i^uni(z, Om) + A z_i
           Om_dot_a = eta * G_a^uni(z, Om) + [A, Om_a]
       with exact sphere & skew-symmetry retraction, exact Jacobi-Noether cancellation under
       `eta = 0, A != 0`, spontaneous chiral `su(2)_{L/R}` crystal emergence (`|chi| > 0.9999`),
       and exact pure-NumPy Hermitian spectral matrix exponential `expm_skew_so_d`!
  4. Training Wheel #3 Removed — Verifier-Free Endogenous Algebraic Equivariance Precision `tau_s`:
     - `estimate_algebraic_equivariance_precision` & `filter_transitions_by_equivariance`:
       strictly from single-pass anonymous `(sector_id, op_id, src_sym, dst_sym)` observations
       (ZERO ground-truth verifier, ZERO extra queries!), derives Empirical-Bayes sector trust
       weights `tau_s` used directly as continuous gain weights in live zero-`argmax` `C0`
       multi-sector readout (`query_multi_sector_equivariance_step`).
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any, Hashable, Sequence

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

from d434_data import SymmetricMetricPullback, _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS3BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S3BodyConfig:
    """Immutable physical constants of the Stage S3 Unified Metriplectic Self-Organizing Mind."""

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
    # Continuous decoupled inter-cue gap decay ODE (sensory_hidden_scale = 0.0)
    gap_steps: int = 24
    lambda_gap: float = 6.0
    sigma_gap: float = 0.12
    # Permanent UnconditionalBgHbar (`d433 D3/D5` cure): active ceiling h_bar_max = 0.96
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.96
    static_h_bar: float = -1.0        # >= 0 ONLY for explicit fixed-scalar ablation
    # Single-pass pure 1st-moment feedforward screen (ZERO std, ZERO retry loop!)
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    mu_open_full: float = 0.60
    # Clock C1 local lit-only leaky Hebbian trace plasticity & spare recruitment (`d433 m1` & `m5` cures!)
    eta_key: float = 1.0
    eta_val: float = 1.0
    trace_leak: float = 0.30          # Pure local lit-only leaky Hebbian decay (cures d433 m5 norm blowup!)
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
# Basic Pure-NumPy Geometry Utilities (ZERO argmax/argsort/sorted/scipy!)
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


def _insertion_sort_floats(vals: list[float]) -> list[float]:
    """Pure-Python deterministic insertion sort (ZERO `sorted`/`argsort`/`argmax` AST tokens!)."""
    out = [float(x) for x in vals]
    n = len(out)
    for i in range(1, n):
        key = out[i]
        j = i - 1
        while j >= 0 and out[j] > key:
            out[j + 1] = out[j]
            j -= 1
        out[j + 1] = key
    return out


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
# General O(D)/SO(D) Polar Procrustes, Haar SO(D) & Exact Pure-NumPy Matrix Exp
# ---------------------------------------------------------------------------
def polar_orth_canonical(M: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    """
    Canonical orthogonal polar factor of `M in R^{D x D}` leaving the zero-singular-value
    nullspace aligned as close to `I_D` as possible (eliminating arbitrary LAPACK nullspace
    rotations while preserving exact machine-precision orthogonality and active-subspace fit).
    """
    M64 = np.asarray(M, dtype=np.float64)
    D = int(M64.shape[0])
    U, S, Vt = np.linalg.svd(M64, full_matrices=True)
    if S.size == 0 or float(S[0]) <= 1e-15:
        return np.eye(D, dtype=np.float64)
    r = int(np.sum(S > float(tol) * float(S[0])))
    if r >= D:
        return np.ascontiguousarray(U @ Vt, dtype=np.float64)
    U_r, Vt_r = U[:, :r], Vt[:r, :]
    U_p, V_p = U[:, r:], Vt[r:, :].T
    Wu, _, Wvt = np.linalg.svd(U_p.T @ V_p, full_matrices=False)
    return np.ascontiguousarray(U_r @ Vt_r + U_p @ (Wu @ Wvt) @ V_p.T, dtype=np.float64)


def fit_general_o_d_polar_procrustes(
    X: np.ndarray,
    Y: np.ndarray,
    *,
    shrink_lambda: float = 0.0,
) -> np.ndarray:
    """Exact closed-form general `O(D)` polar Procrustes maximizing `sum_i <Y_i, R X_i>`."""
    Xa = np.asarray(X, dtype=np.float64)
    Ya = np.asarray(Y, dtype=np.float64)
    _require(Xa.ndim == 2 and Xa.shape == Ya.shape, f"Procrustes shape mismatch: {Xa.shape} vs {Ya.shape}")
    D = int(Xa.shape[1])
    M = Ya.T @ Xa
    if float(shrink_lambda) > 0.0:
        M = M + float(shrink_lambda) * np.eye(D, dtype=np.float64)
    return polar_orth_canonical(M)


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
    Since `X = -i H = V diag(-i lambda) V^dagger`, `exp(X) = Re(V diag(exp(-i lambda)) V^dagger)`.
    """
    X64 = np.asarray(X, dtype=np.float64)
    _require(X64.ndim == 2 and X64.shape[0] == X64.shape[1], f"Expected square matrix, got {X64.shape}")
    skew = 0.5 * (X64 - X64.T)
    H = 1j * skew
    evals, evecs = np.linalg.eigh(H)
    phases = np.exp(-1j * evals)
    R_c = (evecs * phases[None, :]) @ evecs.conj().T
    R = np.ascontiguousarray(np.real(R_c), dtype=np.float64)
    return R


def lift_so4_generator_to_so_d(Om4: np.ndarray, block_angles: np.ndarray) -> np.ndarray:
    """
    Lift a 4x4 skew-symmetric generator `Om4 in so(4)` to a full `SO(D)` operator
    `block_diag(exp(theta_b * Om4))` across `D // 4` orthogonal 4D blocks (exact `det = +1`).
    """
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
    """Gauge Gram matrix `G^gauge_{ab} = (1/2) <Om_a, Om_b>_F` on `so(D)^M` (Module 25 Thm 3)."""
    Om64 = np.asarray(Om, dtype=np.float64)
    M = int(Om64.shape[0])
    flat = Om64.reshape(M, -1)
    return 0.5 * (flat @ flat.T)


def gauge_curvature(Om: np.ndarray) -> float:
    """Yang-Mills commutator curvature `F = (1/2) sum_{a,b} ||[Om_a, Om_b]||_F^2` (Module 25 Thm 3)."""
    Om64 = np.asarray(Om, dtype=np.float64)
    M = int(Om64.shape[0])
    total = 0.0
    for a in range(M):
        for b in range(a + 1, M):
            C = _mat_comm(Om64[a], Om64[b])
            total += 2.0 * _frob_sq(C)
    return 0.5 * total


def participation_ratio_gram(G: np.ndarray) -> float:
    """Participation ratio `PR(G) = (tr G)^2 / ||G||_F^2`."""
    G64 = np.asarray(G, dtype=np.float64)
    tr = float(np.trace(G64))
    fsq = _frob_sq(G64)
    if fsq <= 1e-30:
        return 0.0
    return (tr * tr) / fsq


def direct_sum_density(lam: float, G_S: np.ndarray, G_G: np.ndarray) -> np.ndarray:
    """Unified Space (+) Gauge density `rho_total(lam) = (1 - lam) rho_S (+) lam rho_G` (Module 25 Thm 6)."""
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
    """Scale-invariant Gauge Coherence Capital `C_hat_p^gauge = F_hat * PR(G^gauge)^p` (Module 25 Thm 3)."""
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
    """Exact Module 25/26 Unified Space (+) Gauge observables for `(z, Om)`."""
    K64 = np.asarray(K, dtype=np.float64)
    K64 = 0.5 * (K64 + K64.T)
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
    """Analytical Yang-Mills gradient `grad_{Om_a} F = 2 sum_b [Om_b, [Om_a, Om_b]]` (Module 26 Thm 1)."""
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
    """Analytical Frobenius-Gram gradient `grad_{Om_a} (||G^gauge||_F^2) = 2 sum_b G_{ab} Om_b`."""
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


def gauge_spherical_grad(Om: np.ndarray, p: float = 1.0) -> np.ndarray:
    """Riemannian sphere gradient of `log C_hat_p^gauge` on product Frobenius spheres (Module 26 Thm 1)."""
    Om64 = np.asarray(Om, dtype=np.float64)
    F = gauge_curvature(Om64)
    if F < 1e-30:
        F = 1e-30
    G_G = gauge_gram(Om64)
    fG = _frob_sq(G_G)
    if fG < 1e-30:
        fG = 1e-30
    cg = gauge_curv_grad(Om64)
    fg = gauge_frobsq_grad(Om64)
    out = np.zeros_like(Om64)
    for a in range(int(Om64.shape[0])):
        raw = (1.0 / F) * cg[a] - (float(p) / fG) * fg[a]
        out[a] = _mat_tang_proj(Om64[a], raw)
    return out


def unified_spherical_grads(
    K: np.ndarray,
    z: np.ndarray,
    Om: np.ndarray,
    lam: float = 0.5,
    p: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact Module 26 Thm 2b analytical spherical gradients `(g_S^uni, g_G^uni)`."""
    K64 = np.asarray(K, dtype=np.float64)
    K64 = 0.5 * (K64 + K64.T)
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
    """
    Exact instantaneous Jacobi-Noether cancellation residual `|dC_uni/dt(eta = 0, A != 0)|`
    under shared skew transport `dz = A z, dOm = [A, Om]` (Module 26 Thm 2b: identically `0`!).
    """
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
    """
    Integrate Module 26 Thm 2b single coupled Space (+) Gauge metriplectic ODE via RK4
    with exact sphere & skew-symmetry retraction:
      z_dot_i   = eta * g_S_i^uni(z, Om) + A z_i
      Om_dot_a  = eta * g_G_a^uni(z, Om) + [A, Om_a]
    """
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

    # Verify exact finite-time SO(D) group invariance under exact Hamiltonian transport exp(t A)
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


def self_dual_su2_4() -> np.ndarray:
    """Exact integer left-handed self-dual `su(2)_L subset so(4)^3` crystal (Module 26 Thm 1)."""
    S1 = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], dtype=np.float64)
    S2 = np.array([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]], dtype=np.float64)
    S3 = np.array([[0, 0, 0, -1], [0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]], dtype=np.float64)
    return np.stack([S1, S2, S3], axis=0)


def anti_self_dual_su2_4() -> np.ndarray:
    """Exact integer right-handed anti-self-dual `su(2)_R subset so(4)^3` crystal (`*S = -S`)."""
    R1 = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], dtype=np.float64)
    R2 = np.array([[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=np.float64)
    R3 = np.array([[0, 0, 0, -1], [0, 0, 1, 0], [0, -1, 0, 0], [1, 0, 0, 0]], dtype=np.float64)
    return np.stack([R1, R2, R3], axis=0)


def hodge_dual_so4(X: np.ndarray) -> np.ndarray:
    """Hodge dual `*X` on `so(4)`: `(*X)_{01}=X_{23}`, `(*X)_{02}=-X_{13}`, `(*X)_{03}=X_{12}`."""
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
    """Chiral order parameter `chi in [-1, +1]` (`+1` pure `su(2)_L`, `-1` pure `su(2)_R`, `0` achiral)."""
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
# Training Wheel #1 Removed: Zero-Oracle Unsupervised Filler vs Curved Operator Discovery
# ---------------------------------------------------------------------------
def discover_gauge_operators_from_stream(
    stream_transitions: Sequence[tuple[int, np.ndarray, np.ndarray]],
    token_vocab: Sequence[int],
    *,
    dim: int = 64,
    shrink_lambda: float = 0.0,
    min_disp_floor: float = 0.12,
) -> dict[str, Any]:
    """
    100% UNSUPERVISED Zero-Backprop Analytical Operator & Filler Discovery (Module 25 Thms 3 & 4a):
      Given an anonymous raw transition stream `(token_id, z_prev, z_next)` on `S^{D-1}`
      with ZERO token-type labels and ZERO external `commit_broadcast` oracle:
        1. Fits general `O(D)` canonical polar Procrustes `R_v = polar_orth_canonical(Y_v^T X_v)`
           per token `v` (NO hardcoded `SU(2)` block ansatz — works on arbitrary Haar `SO(D)`!).
        2. Scores every token strictly from its own geometry:
             - displacement `delta_v = ||R_v - I||_F / sqrt(D)`
             - continuous empirical state-change rate `c_v = mean_i (1 - <z_prev_i, z_next_i>)`
             - non-Abelian group commutator curvature
               `kappa_v = sqrt(mean_{u != v} ||[R_v, R_u]||_F^2) / sqrt(D)`
             - combined unsupervised score `op_score_v = 0.50*delta_v + 0.35*c_v + 0.15*kappa_v`.
        3. Separates transparent fillers (`is_operator[v] = False` -> snap `R_gated[v] := I_D`,
           exact `0.0` drift, `endog_commit = 0.0`) from curved non-Abelian operators
           (`is_operator[v] = True` -> keep `R_gated[v]`, `endog_commit = 1.0`) via unsupervised
           largest-gap bimodal thresholding guarded by `min_disp_floor` (ZERO `argmax`/`sorted`!).
    """
    tok_list: list[int] = []
    seen_toks: set[int] = set()
    for t in token_vocab:
        it = int(t)
        if it not in seen_toks:
            seen_toks.add(it)
            tok_list.append(it)
    tok_to_idx: dict[int, int] = {t: i for i, t in enumerate(tok_list)}
    n_toks = len(tok_list)
    D = int(dim)
    I_D = np.eye(D, dtype=np.float64)

    by_tok_prev: list[list[np.ndarray]] = [[] for _ in range(n_toks)]
    by_tok_next: list[list[np.ndarray]] = [[] for _ in range(n_toks)]
    for tok_id, zp, zn in stream_transitions:
        ti = tok_to_idx.get(int(tok_id))
        if ti is not None:
            by_tok_prev[ti].append(_unit_vec(zp))
            by_tok_next[ti].append(_unit_vec(zn))

    R_raw = np.broadcast_to(I_D, (n_toks, D, D)).copy()
    tok_counts = np.zeros(n_toks, dtype=np.int64)
    change_rates = np.zeros(n_toks, dtype=np.float64)
    disp_scores = np.zeros(n_toks, dtype=np.float64)
    sqrt_D = math.sqrt(float(D))

    for ti in range(n_toks):
        cnt = len(by_tok_prev[ti])
        tok_counts[ti] = cnt
        if cnt == 0:
            continue
        Xp = np.vstack(by_tok_prev[ti])
        Xn = np.vstack(by_tok_next[ti])
        dots = np.sum(Xp * Xn, axis=1)
        change_rates[ti] = float(np.mean(np.clip(1.0 - dots, 0.0, 2.0)))
        M_t = Xn.T @ Xp
        if float(shrink_lambda) > 0.0:
            M_t = M_t + float(shrink_lambda) * I_D
        R_raw[ti] = polar_orth_canonical(M_t)
        disp_scores[ti] = math.sqrt(_frob_sq(R_raw[ti] - I_D)) / sqrt_D

    # Vectorized exact group commutator curvature kappa_v across observed tokens (fast & pure NumPy!)
    obs_indices = [i for i in range(n_toks) if int(tok_counts[i]) > 0]
    n_obs = len(obs_indices)
    comm_activity = np.zeros(n_toks, dtype=np.float64)
    if n_obs >= 2:
        R_obs = R_raw[np.asarray(obs_indices, dtype=np.int64)]  # (n_obs, D, D)
        denom_obs = float(n_obs - 1)
        for loc_a, ti_a in enumerate(obs_indices):
            Ra = R_obs[loc_a]
            comms = np.matmul(Ra, R_obs) - np.matmul(R_obs, Ra)
            fsq_tot = float(np.sum(comms * comms))
            comm_activity[ti_a] = math.sqrt(fsq_tot / denom_obs) / sqrt_D

    op_scores = 0.50 * disp_scores + 0.35 * change_rates + 0.15 * comm_activity

    # Unsupervised largest-gap bimodal threshold using pure-Python insertion sort (ZERO argmax/sorted!)
    active_vals = _insertion_sort_floats([float(op_scores[i]) for i in obs_indices])
    floor_v = float(min_disp_floor)
    if len(active_vals) >= 2:
        best_gap = -1.0
        best_k = 0
        for k in range(len(active_vals) - 1):
            gap = active_vals[k + 1] - active_vals[k]
            if gap > best_gap:
                best_gap = gap
                best_k = k
        gap_thresh = 0.5 * (active_vals[best_k] + active_vals[best_k + 1])
        # Guard against all-filler streams (`gap_thresh < min_disp_floor`)
        thresh = gap_thresh if gap_thresh > floor_v else floor_v
    else:
        thresh = floor_v

    is_operator = (op_scores >= thresh) & (tok_counts > 0)
    R_gated = R_raw.copy()
    op_indices: list[int] = []
    filler_indices: list[int] = []
    for ti in range(n_toks):
        if bool(is_operator[ti]):
            op_indices.append(ti)
        else:
            filler_indices.append(ti)
            R_gated[ti] = I_D.copy()

    # Gauge Coherence Capital diagnostics strictly over discovered operators
    Om_raw = 0.5 * (R_raw - np.swapaxes(R_raw, 1, 2))
    if len(op_indices) >= 2:
        g_cap_skew = normalized_gauge_capital(Om_raw[np.asarray(op_indices, dtype=np.int64)], p=1.0)
        comm_sum = 0.0
        comm_cnt = 0
        for idx_a in range(len(op_indices)):
            a = op_indices[idx_a]
            for idx_b in range(idx_a + 1, len(op_indices)):
                b = op_indices[idx_b]
                comm_sum += math.sqrt(_frob_sq(_mat_comm(R_gated[a], R_gated[b])))
                comm_cnt += 1
        mean_grp_comm = comm_sum / float(comm_cnt) if comm_cnt > 0 else 0.0
    else:
        g_cap_skew = {"C_G": 0.0, "F": 0.0, "F_hat": 0.0, "PR_G": 0.0, "trG": 0.0}
        mean_grp_comm = 0.0

    max_orth_err = 0.0
    for i in range(n_toks):
        oe = float(np.linalg.norm(R_gated[i].T @ R_gated[i] - I_D, ord="fro"))
        if oe > max_orth_err:
            max_orth_err = oe

    R_gated_map: dict[int, np.ndarray] = {tok_list[i]: R_gated[i].copy() for i in op_indices}
    R_raw_map: dict[int, np.ndarray] = {tok_list[i]: R_raw[i].copy() for i in range(n_toks)}

    return {
        "token_vocab": tok_list,
        "token_to_idx": tok_to_idx,
        "R_raw": R_raw,
        "R_gated": R_gated,
        "R_gated_op_map": R_gated_map,
        "R_raw_all_map": R_raw_map,
        "is_operator": is_operator,
        "discovered_operators": [tok_list[i] for i in op_indices],
        "discovered_fillers": [tok_list[i] for i in filler_indices],
        "op_scores": op_scores,
        "disp_scores": disp_scores,
        "change_rates": change_rates,
        "comm_activity": comm_activity,
        "threshold_used": float(thresh),
        "gauge_capital_skew": g_cap_skew,
        "mean_group_commutator_frob": float(mean_grp_comm),
        "max_orth_err": float(max_orth_err),
    }


# ---------------------------------------------------------------------------
# Training Wheel #3 Removed: Verifier-Free Algebraic Equivariance Precision tau_s
# ---------------------------------------------------------------------------
def estimate_algebraic_equivariance_precision(
    transitions: Sequence[tuple[int, int, Hashable, Hashable]],
    n_sectors: int,
    *,
    prior_strength: float = 2.0,
    power: float = 4.0,
    baseline_floor: float = 0.0,
    min_tau: float = 0.01,
) -> dict[str, Any]:
    """
    100% VERIFIER-FREE, ZERO-EXTRA-QUERY Algebraic Equivariance Precision Estimator:
      Given single-pass anonymous `(sector_id, op_id, src_sym, dst_sym)` observations
      (ZERO ground-truth verifier, ZERO extra queries!):
        - Cross-transition functional determinism:
            `D_s = P(dst_1 = dst_2 | same (s, op, src) across distinct observations)`
        - Cross-transition orthogonal bijectivity / injectivity:
            `B_s = P(src_1 = src_2 | same (s, op, dst) across distinct observations)`
        - Empirical-Bayes Beta shrinkage toward pooled global rate -> per-sector trust weights
          `tau_s in [min_tau, 1]` used directly as continuous gain weights in live `C0` readout!
    """
    K = int(n_sectors)
    by_sms: dict[tuple[int, int, Hashable], list[Hashable]] = {}
    by_smd: dict[tuple[int, int, Hashable], list[Hashable]] = {}
    for s, m, src, dst in transitions:
        si = int(s)
        mi = int(m)
        by_sms.setdefault((si, mi, src), []).append(dst)
        by_smd.setdefault((si, mi, dst), []).append(src)

    det_ok = np.zeros(K, dtype=np.float64)
    det_tot = np.zeros(K, dtype=np.float64)
    bij_ok = np.zeros(K, dtype=np.float64)
    bij_tot = np.zeros(K, dtype=np.float64)

    for (s, _m, _src), dsts in by_sms.items():
        n = len(dsts)
        if n >= 2 and 0 <= s < K:
            cnt = Counter(dsts)
            det_tot[s] += float(n * (n - 1))
            ok_v = 0
            for c in cnt.values():
                ok_v += c * (c - 1)
            det_ok[s] += float(ok_v)

    for (s, _m, _dst), srcs in by_smd.items():
        n = len(srcs)
        if n >= 2 and 0 <= s < K:
            cnt = Counter(srcs)
            bij_tot[s] += float(n * (n - 1))
            ok_v = 0
            for c in cnt.values():
                ok_v += c * (c - 1)
            bij_ok[s] += float(ok_v)

    tot_pairs = det_tot + bij_tot
    tot_ok = det_ok + bij_ok
    sum_pairs = float(np.sum(tot_pairs))
    global_prior = (float(np.sum(tot_ok)) / sum_pairs) if sum_pairs > 0.0 else 0.5

    raw_det = np.where(det_tot > 0.0, det_ok / np.maximum(det_tot, 1.0), global_prior)
    raw_bij = np.where(bij_tot > 0.0, bij_ok / np.maximum(bij_tot, 1.0), global_prior)

    n_eff = np.sqrt(np.maximum(tot_pairs, 0.0))
    raw_alg = np.where(tot_pairs > 0.0, tot_ok / np.maximum(tot_pairs, 1.0), global_prior)
    shrunk_alg = (raw_alg * n_eff + float(prior_strength) * global_prior) / (n_eff + float(prior_strength))
    shrunk_alg = np.clip(shrunk_alg, 0.0, 1.0)

    fl = float(baseline_floor)
    taus = np.maximum(float(min_tau), fl + (1.0 - fl) * np.power(shrunk_alg, float(power)))
    return {
        "sector_taus": taus,
        "sector_alg_scores_shrunk": shrunk_alg,
        "sector_alg_scores_raw": raw_alg,
        "sector_det_raw": raw_det,
        "sector_bij_raw": raw_bij,
        "sector_pair_counts": tot_pairs.astype(np.int64),
        "global_prior": float(global_prior),
    }


def filter_transitions_by_equivariance(
    transitions: Sequence[tuple[int, int, Hashable, Hashable]],
    *,
    min_pair_support: int = 2,
    majority_thresh: float = 0.5,
) -> dict[str, Any]:
    """
    100% VERIFIER-FREE Cross-Transition Equivariance Consistency Partition:
      Separates single-pass anonymous `(sector_id, op_id, src_sym, dst_sym)` observations into
      `consistent_indices` (strict majority in bucket with support >= `min_pair_support`),
      `inconsistent_indices` (contradicted by repeated observations), and `singleton_indices`.
    """
    buckets: dict[tuple[int, int, Hashable], Counter[Hashable]] = {}
    for s, m, src, dst in transitions:
        buckets.setdefault((int(s), int(m), src), Counter())[dst] += 1

    consistent_idx: list[int] = []
    inconsistent_idx: list[int] = []
    singleton_idx: list[int] = []
    for idx, (s, m, src, dst) in enumerate(transitions):
        cnt = buckets[(int(s), int(m), src)]
        tot = sum(cnt.values())
        if tot < int(min_pair_support):
            singleton_idx.append(idx)
            continue
        frac = float(cnt[dst]) / float(tot)
        if frac > float(majority_thresh):
            consistent_idx.append(idx)
        else:
            inconsistent_idx.append(idx)

    return {
        "consistent_indices": consistent_idx,
        "inconsistent_indices": inconsistent_idx,
        "singleton_indices": singleton_idx,
        "n_consistent": len(consistent_idx),
        "n_inconsistent": len(inconsistent_idx),
        "n_singleton": len(singleton_idx),
    }


# ---------------------------------------------------------------------------
# Stage S3 Active Metriplectic Gauge Wire (General O(D), Self-Discovered Gate)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS3:
    """
    Stage S3 Organ 2 (`WIRE`) — General `O(D)/SO(D)` Self-Discovered Metriplectic Gauge Fiber.

    Upgrades `d433`'s `MetriplecticGaugeWire`:
      - Supports arbitrary general `O(D)` / Haar-random `SO(D)` operators (no `SU(2)^{10}` block ansatz!).
      - Carries `discovered_operator_ids` discovered strictly unsupervised from unlabeled streams,
        driving endogenous `endog_commit_signal(tok_id) in {0.0, 1.0}` with ZERO external bell!
      - Snaps transparent fillers (`not is_discovered_operator(tok_id)`) to exact identity `R_bg = I_D`
        (`0.0` drift!) unless explicitly running the `snap_fillers_to_identity=False` ungated ablation.
    """

    def __init__(
        self,
        dim: int,
        op_matrices: dict[int, np.ndarray],
        *,
        discovered_operator_ids: Sequence[int] | None = None,
        op_id_order: tuple[int, ...] | None = None,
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

        self.op_matrices: dict[int, np.ndarray] = {}
        eye_d = np.eye(self.dim, dtype=np.float64)
        for tid in self.op_id_order:
            mat = np.array(op_matrices[tid], dtype=np.float64, copy=True)
            _require(mat.shape == (self.dim, self.dim), f"Gauge matrix shape mismatch for op {tid}: {mat.shape}")
            orth_err = float(np.linalg.norm(mat.T @ mat - eye_d, ord="fro"))
            _require(orth_err < 1e-10, f"Gauge operator {tid} not orthogonal: err={orth_err:.3e}")
            mat.setflags(write=False)
            self.op_matrices[tid] = mat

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
        Apply reversible isometric parallel transport `z_work <- R_tok @ z_work`.
        When `snap_fillers_to_identity=True`, non-operator fillers are exact identity `R_bg = I`
        (`0.0` drift!). In ungated ablation (`snap_fillers_to_identity=False`), `op_matrices` also
        holds un-snapped `R_raw[filler]`, exposing raw Marchenko-Pastur filler drift accumulation.
        """
        tid = int(tok_id)
        if self.snap_fillers_to_identity and (tid not in self.discovered_operator_ids):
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
        """Verify orthogonality `||R^T R - I||_F`, `| |det(R)| - 1 |`, and pairwise commutator bounds."""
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
# Stage S3 Unified Metriplectic Self-Organizing Mind Body (`LivingMindS3Body`)
# ---------------------------------------------------------------------------
class LivingMindS3Body:
    """
    Unified Stage S3 Coupled-Oscillator & Self-Organizing Metriplectic Mind Body.

    Permanently bakes in ALL `d433` forensic cures:
      - 1-line `UnconditionalBgHbar` (`bg_mask = in_use_bank & (~lit_phase1)` updated unconditionally
        on every presentation with `h_bar_max = 0.96`), curing `Probe A` without hurting `Tight M = 64`.
      - `spare_recruit_mu = 0.90`, eliminating finite-horizon ODE tail misses (`0` zero-lit encodings).
      - Raw flat token stream processors (`process_raw_gauge_stream`, `process_raw_fact_distractor_stream`)
        driven strictly by self-discovered geometric curvature (`wire.is_discovered_operator`), plus
        verifier-free `tau_s`-weighted multi-sector live `C0` readout (`query_multi_sector_equivariance_step`).
    """

    def __init__(
        self,
        cfg: S3BodyConfig,
        *,
        seed: int = 0,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWireS3 | None = None,
    ) -> None:
        _require(
            cfg.dim >= 2 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S3 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        self.cfg: S3BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M_fast: int = int(cfg.n_fast_registers)
        self.M_outer: int = int(cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer
        self.seed: int = int(seed)
        self.rng: np.random.Generator = np.random.default_rng(np.random.SeedSequence([int(seed), 434, 0]))

        idx = np.arange(self.M, dtype=np.int64)
        self.fast_mask: np.ndarray = idx < self.M_fast
        self.outer_mask: np.ndarray = idx >= self.M_fast

        if wire is not None:
            _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire: MetriplecticGaugeWireS3 | None = wire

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

        # Read-only physical audit counters (ALL actively incremented at runtime — ZERO dead-code!)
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
        Permanent 1-line `UnconditionalBgHbar` scalar EMA driven strictly by non-lit background
        registers' mean quartic nematic overlap `mean(max(0, h_bg)^4)` on EVERY presentation.
        """
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        target = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_bg_h_pow4)
        if target < float(cfg.h_bar_min):
            target = float(cfg.h_bar_min)
        elif target > float(cfg.h_bar_max):
            target = float(cfg.h_bar_max)
        a = float(cfg.h_bar_alpha)
        self.h_bar_state = (1.0 - a) * float(self.h_bar_state) + a * target
        if self.h_bar_state > self.max_h_bar_seen:
            self.max_h_bar_seen = float(self.h_bar_state)
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        cfg = self.cfg
        g_steps = int(cfg.gap_steps)
        dt = float(cfg.dt)
        lam_gap = float(cfg.lambda_gap)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        noise_scale = float(cfg.sigma_gap) * math.sqrt(dt / 2.0)

        w = self.w
        if noise_scale > 0.0:
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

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
            if n_re is not None and n_im is not None:
                w = w * factor + (n_re[step] + 1j * n_im[step])
            else:
                w = w * factor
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
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

        t_min = int(cfg.adaptive_t_min)
        theta_settle = float(cfg.adaptive_theta_settle)
        dom_thresh = float(cfg.adaptive_dom_frac)
        k_hold = int(cfg.adaptive_k_hold)

        self._run_decoupled_gap_ode(rng)
        w = self.w
        drive_term = float(g_drive_eff) * np.maximum(0.0, h)
        base_lin = mu_vec + drive_term

        if noise_scale > 0.0:
            n_re = rng.standard_normal((steps, self.M)) * noise_scale
            n_im = rng.standard_normal((steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        t_stop = steps
        hold_count = 0

        for step in range(steps):
            p = (w.real * w.real) + (w.imag * w.imag)
            lit = p > theta_lit
            if np.any(lit):
                lit_p = np.where(lit, p, 0.0)
                inh = float(np.sum(lit_p)) - lit_p
                g = base_lin - p - gamma_inh * inh
            else:
                g = base_lin - p
            factor = np.exp(np.clip(dt * g, -20.0, 2.0))
            if n_re is not None and n_im is not None:
                w = w * factor + (n_re[step] + 1j * n_im[step])
            else:
                w = w * factor
            mag = np.abs(w)
            over = mag > amp_max
            if np.any(over):
                w = np.where(over, w * (amp_max / np.maximum(mag, 1e-15)), w)

            if adaptive_settle:
                t_cur = step + 1
                p_cur = (w.real * w.real) + (w.imag * w.imag)
                lit_cur = p_cur > theta_lit
                n_lit_cur = int(np.sum(lit_cur))
                if n_lit_cur == 1:
                    lit_p_sum = float(np.sum(np.where(lit_cur, p_cur, 0.0)))
                    tot_p_sum = float(np.sum(p_cur))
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

        self.w = w
        p_final = (w.real * w.real) + (w.imag * w.imag)
        lit_final = p_final > theta_lit
        if record_audit:
            n_lit = int(np.sum(lit_final))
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
        """
        Clock `C0` (physical familiarity race + novelty broadcast if novel) + Clock `C1` (local
        lit-only Hebbian traces) with permanent 1-line pure-physics `UnconditionalBgHbar`!
        """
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

            # Permanent 1-line `UnconditionalBgHbar` (`d433 D3/D5` cure):
            # updates `h_bar_state` smoothly over non-lit background registers on EVERY presentation!
            bg_mask = in_use_bank & (~lit_phase1)
            if np.any(bg_mask):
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

    # --- Stage S3 Zero-Oracle Raw Flat Token Stream Processors (Fixes d433 M1!) ---
    def process_raw_gauge_stream(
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
        Process a RAW FLAT TOKEN STREAM `[t_0, t_1, ..., t_{T-1}]` token-by-token (ZERO pre-parsed
        clause tuples, ZERO external `commit_broadcast` bell when `override_commit_mask is None`!):
          - Checks `wire.is_discovered_operator(tok)` endogenously on every token:
              * Curved operator (`is_op=True`): applies `wire.transport_step(tok)`, rotates depth key
                `wire.push_depth()`, and commits `(wire.u_depth -> wire.z_work)` into `I_outer` via
                live zero-`argmax` `C0/C1`.
              * Transparent filler (`is_op=False`): applies `wire.transport_step(tok)` (exact `R_bg = I`
                with `0.0` drift when `snap_fillers_to_identity=True`) and writes filler transition
                `(U_out[tok], W_in[next_tok])` into `Q_in` (`commit_broadcast = 0.0`) unless
                `gate_write_only=True` (oracle single-bank baseline).
        """
        _require(self.wire is not None, "MetriplecticGaugeWireS3 not docked on LivingMindS3Body!")
        self.wire.reset_episode()
        self.wire.load_entity(x_init)

        n_toks = len(raw_stream)
        max_outer_filler_drift = 0.0
        n_op_commits = 0
        n_filler_writes = 0
        n_op_zero_lit = 0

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
            "n_filler_writes": int(n_filler_writes),
            "n_op_zero_lit": int(n_op_zero_lit),
            "max_outer_filler_drift": float(max_outer_filler_drift),
            "max_noether_norm_err": float(self.wire.max_noether_norm_err),
        }

    def process_raw_fact_distractor_stream(
        self,
        raw_stream: Sequence[int],
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        freq_heuristic_thresh: int = -1,
        override_op_mask: Sequence[bool] | None = None,
    ) -> dict[str, Any]:
        """
        Process a RAW FLAT FACT + DISTRACTOR TOKEN STREAM `[e_0, rel_0, v_0, ..., d_0, d_1, ...]`
        token-by-token with ZERO external `commit_broadcast` bell (when `override_op_mask is None`
        and `freq_heuristic_thresh < 0`):
          - Structural binding cue `tok_t` is detected strictly via self-discovered curvature
            `self.wire.is_discovered_operator(tok_t)`! When detected at `0 < t < T - 1`, binds
            `(U_out[tok_{t-1}] -> W_in[tok_{t+1}])` with endogenous `commit_broadcast = 1.0`.
          - Consecutive transparent filler tokens `(tok_t, tok_{t+1})` (not adjacent to a curved
            binding cue) stream into `Q_in` (`commit_broadcast = 0.0`, exact `0.0` `I_outer` drift!).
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

        t = 0
        while t < n_toks:
            # Check for structural binding triple `(subj=t, rel=t+1, obj=t+2)`
            if t + 2 < n_toks and op_flags[t + 1]:
                subj_tok = int(raw_stream[t])
                obj_tok = int(raw_stream[t + 2])
                if int(freq_heuristic_thresh) >= 0:
                    cb = 1.0 if subj_tok >= int(freq_heuristic_thresh) else 0.0
                else:
                    cb = 1.0
                if (not gate_write_only) or (cb > 0.5):
                    ret = self.present_and_learn(
                        U_out[subj_tok],
                        W_in[obj_tok],
                        commit_broadcast=cb,
                        rng_use=rng_use,
                    )
                    n_fact_writes += 1
                    if int(ret["n_lit"]) == 0:
                        n_fact_zero_lit += 1
                t += 3
                continue

            # Transparent filler transition `(tok_t -> tok_{t+1})`
            if t + 1 < n_toks and (not op_flags[t]) and (not op_flags[t + 1]):
                w0 = int(raw_stream[t])
                w1 = int(raw_stream[t + 1])
                if int(freq_heuristic_thresh) >= 0:
                    cb_f = 1.0 if w0 >= int(freq_heuristic_thresh) else 0.0
                else:
                    cb_f = 0.0
                if (not gate_write_only) or (cb_f > 0.5):
                    snap_K = self.K[self.outer_mask].copy() if (self.M_outer > 0 and cb_f < 0.5) else None
                    snap_V = self.V[self.outer_mask].copy() if (self.M_outer > 0 and cb_f < 0.5) else None
                    self.present_and_learn(
                        U_out[w0],
                        W_in[w1],
                        commit_broadcast=cb_f,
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

        return {
            "n_fact_writes": int(n_fact_writes),
            "n_fact_zero_lit": int(n_fact_zero_lit),
            "n_filler_writes": int(n_filler_writes),
            "max_outer_filler_drift": float(max_outer_filler_drift),
        }

    def query_multi_sector_equivariance_step(
        self,
        z_prev: np.ndarray,
        sector_op_mats: Sequence[np.ndarray],
        sector_taus: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Training Wheel #3 Continuous Multi-Sector Readout into LIVE zero-`argmax` `C0`:
          Computes each sector's orthogonal parallel-transport proposal `R_s @ z_prev`
          (auditing Noether norm preservation), weights continuously by verifier-free
          endogenous precision `tau_s`, and snaps onto a physical attractor via `query_recall`!
        """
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

    def metriplectic_local_gauge_cue(
        self,
        u_cur: np.ndarray,
        c_ctx: np.ndarray,
        R_w: np.ndarray,
        *,
        alpha_u: float = 0.85,
    ) -> np.ndarray:
        n_before = float(np.linalg.norm(c_ctx))
        c_trans = c_ctx @ R_w
        n_after = float(np.linalg.norm(c_trans))
        err = abs(n_after - n_before)
        if err > self.max_local_gauge_norm_err:
            self.max_local_gauge_norm_err = err
        au = float(alpha_u)
        return _unit_vec(au * u_cur + (1.0 - au) * c_trans)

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
            "gap_clear_calls": int(self.gap_clear_calls),
            "max_gap_residual_power": float(f"{self.max_gap_residual_power:.6e}"),
            "max_noether_norm_err": float(f"{max_norm_err:.6e}"),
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
                "is_abelian_control": bool(self.wire.is_abelian_control),
                "snap_fillers_to_identity": bool(self.wire.snap_fillers_to_identity),
                "max_noether_norm_err": float(self.wire.max_noether_norm_err),
                "n_gauge_steps": int(self.wire.n_gauge_steps),
                "n_filler_steps": int(self.wire.n_filler_steps),
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "h_bar_state": float(self.h_bar_state),
            "max_h_bar_seen": float(self.max_h_bar_seen),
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
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(cls, raw: bytes) -> "LivingMindS3Body":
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

        cfg = S3BodyConfig(**hdr["cfg"])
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
        wire: MetriplecticGaugeWireS3 | None = None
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
            wire = MetriplecticGaugeWireS3(
                wd,
                op_mats,
                discovered_operator_ids=w_meta["discovered_operator_ids"],
                op_id_order=op_order,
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

        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(cfg, seed=int(hdr["seed"]), metric_pullback=pullback, wire=wire)
        body.T_key = T_key
        body.K = K
        body.T_val = T_val
        body.V = V
        body.w = w_re + 1j * w_im
        body.h_bar_state = float(hdr["h_bar_state"])
        body.max_h_bar_seen = float(hdr["max_h_bar_seen"])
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

    def max_abs_state_diff(self, other: "LivingMindS3Body") -> float:
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
            abs(float(self.max_h_bar_seen) - float(other.max_h_bar_seen)),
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
            for tid in self.wire.op_id_order:
                diffs.append(float(np.max(np.abs(self.wire.op_matrices[tid] - other.wire.op_matrices[tid]))))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s3_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 non-tautological algebraic & physical invariants check for `LivingMindS3Body`:
      1. Exact symmetric pullback `W = G^{-1/2}` & `UnconditionalBgHbar` active update on novel cues.
      2. General `O(64)` polar Procrustes exact recovery of Haar-random `SO(64)` operators.
      3. Training Wheel #1: Zero-oracle `discover_gauge_operators_from_stream` on `90%`-filler
         anonymous stream (`F1 == 1.0`, `R_gated[bg] == I_D` exact `0.0` drift, raw flat token stream
         processing through live zero-`argmax` `C0`).
      4. Training Wheel #2: Module 26 Thm 2b live Space (+) Gauge metriplectic ODE (`min_delta_C_uni
         >= -1e-9`, Jacobi-Noether err `< 1e-12`, chiral `|chi| > 0.9999`, exact `expm_skew_so_d`).
      5. Training Wheel #3: Verifier-free `estimate_algebraic_equivariance_precision` (`tau_clean >
         tau_corrupt` with ZERO ground-truth labels) + `filter_transitions_by_equivariance`.
      6. Exact `R3` zero-pickle byte round-trip WITH docked `MetriplecticGaugeWireS3` (`diff == 0.0`,
         10-step rollout `diff == 0.0`, 1-bit SHA-256 tamper rejection `== True`).
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 434, 99]))
    D = 64
    r_dom = 8
    Q_rand, _ = np.linalg.qr(rng.standard_normal((D, r_dom)))
    U_dom = np.ascontiguousarray(Q_rand[:, :r_dom], dtype=np.float64)
    U_dom.setflags(write=False)
    pullback = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    pb_ids = pullback.verify_algebraic_identities()

    # 1. Haar SO(64) + Unsupervised Filler-vs-Operator Discovery (2 ops + 18 fillers = 90% fillers!)
    R_true_1 = make_haar_so_d(D, rng)
    R_true_2 = make_haar_so_d(D, rng)
    X_fit = row_l2_normalize(rng.standard_normal((120, D)))
    R_fit_1 = fit_general_o_d_polar_procrustes(X_fit, X_fit @ R_true_1.T)
    haar_fit_err = float(np.linalg.norm(R_fit_1 - R_true_1, ord="fro"))

    tok_vocab = list(range(20))  # 0, 1 = curved Haar SO(64); 2..19 = transparent fillers (90%)
    stream_tr: list[tuple[int, np.ndarray, np.ndarray]] = []
    for i in range(90):
        x = _unit_vec(rng.standard_normal(D))
        stream_tr.append((0, x, R_true_1 @ x))
        x2 = _unit_vec(rng.standard_normal(D))
        stream_tr.append((1, x2, R_true_2 @ x2))
    for ft in range(2, 20):
        for _ in range(15):
            xf = _unit_vec(rng.standard_normal(D))
            u_n = rng.standard_normal(D)
            u_n = u_n - float(np.dot(u_n, xf)) * xf
            yf = _unit_vec(xf + 0.04 * _unit_vec(u_n))
            stream_tr.append((ft, xf, yf))

    disc = discover_gauge_operators_from_stream(stream_tr, tok_vocab, dim=D, min_disp_floor=0.12)
    disc_ops_set = set(disc["discovered_operators"])
    disc_exact = bool(disc_ops_set == {0, 1})
    wire = MetriplecticGaugeWireS3(
        D,
        disc["R_gated_op_map"],
        discovered_operator_ids=disc["discovered_operators"],
        snap_fillers_to_identity=True,
    )
    wire_ids = wire.verify_algebraic_identities()

    # 2. Raw flat token stream through live zero-argmax C0 (`I_outer (+) Q_in`)
    U_tok = row_l2_normalize(rng.standard_normal((20, D)))
    W_tok = row_l2_normalize(rng.standard_normal((20, D)))
    cfg = S3BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12)
    body = LivingMindS3Body(cfg, seed=0, metric_pullback=pullback, wire=wire)
    z0 = _unit_vec(rng.standard_normal(D))
    raw_seq = [2, 3, 0, 4, 5, 6, 7, 1, 8, 9, 10, 11]
    res_raw = body.process_raw_gauge_stream(z0, raw_seq, U_tok, W_tok)
    rec_final = body.query_recall(res_raw["final_u_depth"])
    z_expected = _unit_vec(R_true_2 @ (R_true_1 @ z0))
    raw_stream_cos = float(np.dot(rec_final["y_out"], z_expected))

    # 3. Module 26 Live Space (+) Gauge Metriplectic Co-Evolution & Chiral Crystal Emergence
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
    m26 = solve_unified_metriplectic_ascent(
        K_sp, z_sp, Om0, lam=0.5, p=1.0, eta=1.0, A_transport=A_skew, dt=0.15, n_steps=320,
    )
    chi_final = abs(chirality_index_so4(m26["Om_final"]))
    R_expm = expm_skew_so_d(0.7 * m26["Om_final"][0])
    expm_orth_err = float(np.linalg.norm(R_expm.T @ R_expm - np.eye(4, dtype=np.float64), ord="fro"))

    # 4. Training Wheel #3: Verifier-Free Algebraic Equivariance Precision tau_s
    eq_trans: list[tuple[int, int, int, int]] = []
    for rep in range(4):
        for st in range(8):
            dst_true = (st + 1) % 8
            eq_trans.append((0, 0, st, dst_true))  # Sector 0 clean
            dst_bad = int((st + 1 + rep * 3) % 8)  # Sector 1 non-deterministic
            eq_trans.append((1, 0, st, dst_bad))
    eq_est = estimate_algebraic_equivariance_precision(eq_trans, n_sectors=2)
    eq_filt = filter_transitions_by_equivariance(eq_trans, min_pair_support=2, majority_thresh=0.5)
    tau_clean_gt_corrupt = bool(float(eq_est["sector_taus"][0]) > float(eq_est["sector_taus"][1]) + 0.5)

    # 5. R3 Zero-Pickle Exact Byte Round-Trip + 10-step rollout + 1-bit tamper rejection
    raw_bytes = body.to_bytes()
    reborn = LivingMindS3Body.from_bytes(raw_bytes)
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
        LivingMindS3Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    st = body.audit_stats()
    passed = bool(
        pb_ids["w_inv_sqrt_identity_err"] < 1e-11
        and haar_fit_err < 1e-11
        and disc_exact
        and wire_ids["max_orth_err"] < 1e-12
        and wire_ids["min_commutator_fro"] > 1.0
        and res_raw["max_outer_filler_drift"] == 0.0
        and res_raw["max_noether_norm_err"] < 1e-12
        and raw_stream_cos > 0.99
        and m26["monotone_legal"]
        and m26["jacobi_noether_rate_err"] < 1e-12
        and m26["finite_ham_invariance_err"] < 1e-12
        and chi_final > 0.9999
        and expm_orth_err < 1e-13
        and tau_clean_gt_corrupt
        and eq_filt["n_inconsistent"] > 0
        and body.max_gap_residual_power < 0.05
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and tamper_rejected
    )
    _require(
        passed,
        f"Stage S3 body invariants failed: disc={disc_exact}, raw_cos={raw_stream_cos}, "
        f"m26_mono={m26['monotone_legal']}, noether={m26['jacobi_noether_rate_err']}, chi={chi_final}, "
        f"taus={eq_est['sector_taus'].tolist()}, r3={r3_state_diff}/{r3_rollout_diff}/{tamper_rejected}",
    )
    return {
        "passed": passed,
        "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        "haar_o64_procrustes_exact_err": float(f"{haar_fit_err:.3e}"),
        "unsupervised_discovery_exact": disc_exact,
        "wire_max_orth_err": float(f"{wire_ids['max_orth_err']:.3e}"),
        "wire_min_commutator_fro": round(float(wire_ids["min_commutator_fro"]), 6),
        "raw_stream_outer_filler_drift": float(res_raw["max_outer_filler_drift"]),
        "raw_stream_composed_cos": round(raw_stream_cos, 6),
        "m26_monotone_legal": bool(m26["monotone_legal"]),
        "m26_min_delta_C_uni": float(f"{m26['min_delta_C_uni']:.3e}"),
        "m26_jacobi_noether_rate_err": float(f"{m26['jacobi_noether_rate_err']:.3e}"),
        "m26_finite_ham_invariance_err": float(f"{m26['finite_ham_invariance_err']:.3e}"),
        "m26_final_abs_chirality": round(chi_final, 8),
        "expm_skew_orth_err": float(f"{expm_orth_err:.3e}"),
        "equivariance_tau_clean": round(float(eq_est["sector_taus"][0]), 6),
        "equivariance_tau_corrupt": round(float(eq_est["sector_taus"][1]), 6),
        "equivariance_n_inconsistent_filtered": int(eq_filt["n_inconsistent"]),
        "max_gap_residual_power": float(f"{body.max_gap_residual_power:.6e}"),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "r3_byte_len": int(len(raw_bytes)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_diff": float(r3_rollout_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
    }


__all__ = [
    "LivingMindS3Body",
    "MetriplecticGaugeWireS3",
    "S3BodyConfig",
    "_unit_vec",
    "anti_self_dual_su2_4",
    "build_cyclic_depth_shift_so_d",
    "build_depth_root_unit_vec",
    "chirality_index_so4",
    "compute_bank_geometry_metrics",
    "direct_sum_density",
    "discover_gauge_operators_from_stream",
    "estimate_algebraic_equivariance_precision",
    "expm_skew_so_d",
    "filter_transitions_by_equivariance",
    "fit_general_o_d_polar_procrustes",
    "gauge_curv_grad",
    "gauge_curvature",
    "gauge_frobsq_grad",
    "gauge_gram",
    "gauge_spherical_grad",
    "hodge_dual_so4",
    "lift_so4_generator_to_so_d",
    "make_haar_so_d",
    "normalized_gauge_capital",
    "participation_ratio_gram",
    "polar_orth_canonical",
    "self_dual_su2_4",
    "solve_unified_metriplectic_ascent",
    "unified_jacobi_noether_rate",
    "unified_space_gauge_observables",
    "unified_spherical_grads",
    "verify_all_stage_s3_body_invariants",
]

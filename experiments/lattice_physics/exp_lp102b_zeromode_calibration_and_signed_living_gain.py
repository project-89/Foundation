#!/usr/bin/env python3
"""
EXP-LP-102B — Non-Perturbative L=4 Gauge-Covariant Zero-Mode & Wilson-Flow Calibration
and Signed Multi-Amplitude Fixed-Group Living Susceptibility Curve (Native Compiled C99)
========================================================================================

Companion 5D Monte Carlo showdown to Lean 4 Module 102
(`Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean`)
and `EXP-LP-102A`.

Core Paradigm ("No AI, No Neural Networks, All Physics, Math & Geometry"):
Every physical arm evolves a living, self-adjusting 5D `CliffordCLR` lattice (`dK/dt != 0`)
and is benchmarked head-to-head against exact-sweep-matched Profile-Matched Frozen and
Uniform Frozen controls (`dK/dt = 0`) under Directive #0 symmetric sweep budgets.

Parts:
  - B0: Exact unit self-tests for gauge-covariant vertical parallel transport, polar SU(4)
        projection, reference-slice independence (z_ref=0 vs 3), locked-slice 4D recovery,
        Luscher RK3 4-diamond Wilson flow gauge invariance & monotonicity, and 4D A_4
        weak-coupling 1-loop equipartition.
        - B1: Non-perturbative L=4 (V=256) SU(4) zero-mode extraction on living 5D N_5=7, xi=6.0
        (pure-gauge kappa_W=0 Cold/Hot, unquenched kappa_W=0.12 Cold/Hot, Profile-Matched
        Frozen, Uniform Frozen) inverted through an independent 12-point 4D A_4 SU(4) L=4
        monotone calibration ladder for BOTH projected hexagon P_0 AND fixed Wilson-flow
        P_0^{flow}(t_flow=0.04), directly testing EXP-LP-102A's A_MSbar ~ 30.06 vs old 38.65!
  - B2: Shared-baseline paired seed-block signed multi-amplitude living susceptibility curve
        h in {-0.075, -0.0375, +0.0375, +0.075, +0.15} at FIXED gauge group SU(4) (N_5=7):
        near-cliff xi=6.5 (n=8 paired blocks, in-criterion), mid xi=7.0 (n=5, in-criterion),
        and far-from-cliff xi=8.0 (n=8, explicitly labeled mechanism control outside xi<=N_5),
        plus direct measurement of the local frozen susceptibility matrix dc/dK and collective
        feedback loop matrix L = diag[R_i/(2/r_i - c_i R'_i)] dc/dK!
"""

from __future__ import annotations

import ctypes
import hashlib
import json
import math
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.stats import norm as scipy_norm, t as scipy_t

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_REL = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
FIGURES_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(REPO_ROOT / "experiments" / "lattice_physics"))
import exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab as exp075  # noqa: E402
import exp_lp100b_living_uv_escape_hatch_audit as exp100b  # noqa: E402
import exp_lp101a_cyclic_su4_mass_kernel_and_precision_court as exp101a  # noqa: E402

LEAN_MOD102_PATH = (
    REPO_ROOT
    / "Foundation"
    / "Rung2_Matter_3D"
    / "LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean"
)
LOCKED_071D_PATH = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_100B_PATH = RESULTS_DIR / "exp_lp100b_results.json"
LOCKED_102A_PATH = RESULTS_DIR / "exp_lp102a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp102b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp102b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig119_exp_lp102b_zeromode_and_signed_living_gain.png"

CG_SU4_A4 = math.pi * math.sqrt(5.0) / 2.0
RVH_ISO_A4 = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"])
MAX_WORKERS = 8

# Global compiled C99 engine handle (shared thread-safely across ctypes calls: no global C mutable state!)
_C99_LIB = None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True
    ).strip()
    dirty = bool(
        subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True
        ).strip()
    )
    return head, dirty


# ==============================================================================
# EXACT A_4 GEOMETRY, GAUGE-COVARIANT ZERO-MODE PROJECTION & LUSCHER RK3 FLOW
# ==============================================================================

A4_DELTA = np.array([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=np.int64)
A4_HEX_TRIPLES = [
    (0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 2, 3), (0, 2, 4),
    (0, 3, 4), (1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4),
]


def _build_a4_index_tables(L: int) -> dict:
    """Exact bit-for-bit match to exp_lp075 C99 build_a4_tables."""
    V = L ** 4

    def z4_coords(cell: int) -> list[int]:
        c = [0, 0, 0, 0]
        s = cell
        c[3] = s % L; s //= L
        c[2] = s % L; s //= L
        c[1] = s % L; s //= L
        c[0] = s
        return c

    def z4_idx(c0: int, c1: int, c2: int, c3: int) -> int:
        return (((c0 % L) * L + (c1 % L)) * L + (c2 % L)) * L + (c3 % L)

    def shift_vec(cell: int, d) -> int:
        c = z4_coords(cell)
        return z4_idx(c[0] + int(d[0]), c[1] + int(d[1]), c[2] + int(d[2]), c[3] + int(d[3]))

    nb_plus = np.zeros((V, 5), dtype=np.int64)
    for cell in range(V):
        for a in range(5):
            nb_plus[cell, a] = shift_vec(cell, A4_DELTA[a])

    hex_steps = []
    for p, q, r in A4_HEX_TRIPLES:
        dpq = A4_DELTA[p] - A4_DELTA[q]
        drq = A4_DELTA[r] - A4_DELTA[q]
        z = np.zeros(4, dtype=np.int64)
        hex_steps.append([(z, p, +1), (dpq, q, -1), (dpq, r, +1), (drq, p, -1), (drq, q, +1), (z, r, -1)])

    staples = [[] for _ in range(5)]
    for h in range(10):
        for k in range(6):
            d_k, a_k, s_k = hex_steps[h][k]
            steps5 = []
            for m in range(5):
                pos = (k + 1 + m) % 6 if s_k == +1 else (k + 6 - 1 - m) % 6
                d_p, a_p, s_p = hex_steps[h][pos]
                steps5.append((d_p - d_k, a_p, s_p if s_k == +1 else -s_p))
            staples[a_k].append(steps5)

    # Vectorized index tables:
    # hex_idx: (V*10, 6), hex_sgn: (V*10, 6)
    # st_idx:  (V*5, 12, 5), st_sgn: (V*5, 12, 5)
    hex_idx = np.zeros((V * 10, 6), dtype=np.int64)
    hex_sgn = np.zeros((V * 10, 6), dtype=np.int8)
    st_idx = np.zeros((V * 5, 12, 5), dtype=np.int64)
    st_sgn = np.zeros((V * 5, 12, 5), dtype=np.int8)

    for cell in range(V):
        for h in range(10):
            row = cell * 10 + h
            for k in range(6):
                d_k, a_k, s_k = hex_steps[h][k]
                hex_idx[row, k] = shift_vec(cell, d_k) * 5 + a_k
                hex_sgn[row, k] = s_k
        for a in range(5):
            row = cell * 5 + a
            for s_i in range(12):
                for m in range(5):
                    d_m, a_m, s_m = staples[a][s_i][m]
                    st_idx[row, s_i, m] = shift_vec(cell, d_m) * 5 + a_m
                    st_sgn[row, s_i, m] = s_m

    return {
        "L": L,
        "V": V,
        "nb_plus": nb_plus,
        "hex_idx": hex_idx,
        "hex_sgn": hex_sgn,
        "st_idx": st_idx,
        "st_sgn": st_sgn,
    }


def _su4_polar_project(M: np.ndarray) -> tuple[np.ndarray, dict]:
    """Exact LAPACK polar SU(4) projection on batch (..., 4, 4) complex128 with branch & conditioning tracking."""
    orig_shape = M.shape
    M_flat = M.reshape(-1, 4, 4)
    U_svd, svals, Vh_svd = np.linalg.svd(M_flat)
    U_u = U_svd @ Vh_svd
    det_u = np.linalg.det(U_u)
    phase = np.angle(det_u) / 4.0  # principal branch in (-pi/4, pi/4] closest to +1
    U_su4 = U_u * np.exp(-1j * phase)[:, None, None]
    min_sv = float(np.min(svals))
    max_cond = float(np.max(svals[:, 0] / np.maximum(svals[:, 3], 1e-30)))
    det_err = float(np.max(np.abs(np.linalg.det(U_su4) - 1.0)))
    unit_err = float(np.max(np.abs(U_su4 @ np.conj(np.swapaxes(U_su4, -1, -2)) - np.eye(4)[None, :, :])))
    branch_failures = int(np.sum((svals[:, 3] < 1e-6) | (np.abs(np.linalg.det(U_su4) - 1.0) > 1e-11)))
    return U_su4.reshape(orig_shape), {
        "min_sv": min_sv,
        "max_cond": max_cond,
        "max_det_err": det_err,
        "max_unit_err": unit_err,
        "branch_failures": branch_failures,
    }


def project_5d_to_4d_zeromode_su4(
    U4_buf: np.ndarray,
    VA_buf: np.ndarray,
    VB_buf: np.ndarray,
    weights: np.ndarray,
    tables: dict,
    N5: int,
    z_ref: int = 0,
) -> tuple[np.ndarray, dict]:
    """
    Gauge-covariant vertical parallel transport to reference slice z_ref followed by
    weight-averaged polar SU(4) projection:
      U_tilde[s, cell, a] = T_A[s, cell] U4[s, cell, a] T_B[s, nb_plus[cell, a]]^dag
      U_bar[cell, a]      = PolarProj_{SU(4)}( (sum_s w_s U_tilde[s, cell, a]) / sum_s w_s ).
    """
    V = tables["V"]
    nb_plus = tables["nb_plus"]  # (V, 5)
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, 4, 4)
    if N5 == 1:
        U_bar = U4[0].copy()
        det_err = float(np.max(np.abs(np.linalg.det(U_bar.reshape(-1, 4, 4)) - 1.0)))
        return U_bar, {"min_sv": 1.0, "max_cond": 1.0, "max_det_err": det_err, "max_unit_err": det_err, "branch_failures": 0}

    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4)
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4)
    TA = np.zeros((N5, V, 4, 4), dtype=np.complex128)
    TB = np.zeros((N5, V, 4, 4), dtype=np.complex128)
    TA[z_ref] = np.eye(4, dtype=np.complex128)[None, :, :]
    TB[z_ref] = np.eye(4, dtype=np.complex128)[None, :, :]
    for s in range(z_ref + 1, N5):
        TA[s] = TA[s - 1] @ VA[s - 1]
        TB[s] = TB[s - 1] @ VB[s - 1]
    for s in range(z_ref - 1, -1, -1):
        TA[s] = TA[s + 1] @ np.conj(np.swapaxes(VA[s], -1, -2))
        TB[s] = TB[s + 1] @ np.conj(np.swapaxes(VB[s], -1, -2))

    w_norm = np.asarray(weights, dtype=np.float64)
    w_norm = w_norm / float(np.sum(w_norm))
    M = np.zeros((V, 5, 4, 4), dtype=np.complex128)
    for s in range(N5):
        # TA[s]: (V, 4, 4) -> broadcast over a=0..4; TB_nb: (V, 5, 4, 4)
        TB_nb_dag = np.conj(np.swapaxes(TB[s][nb_plus], -1, -2))
        U_tilde_s = TA[s][:, None, :, :] @ U4[s] @ TB_nb_dag
        M += w_norm[s] * U_tilde_s
    return _su4_polar_project(M)


def a4_mean_hex_plaq_su4(U_links: np.ndarray, tables: dict) -> float:
    """Exact mean 6-link hexagon plaquette (1/4) Re Tr W_hex on 4D A_4 links (V, 5, 4, 4)."""
    U_flat = U_links.reshape(-1, 4, 4)
    U_dag = np.conj(np.swapaxes(U_flat, -1, -2))
    h_idx = tables["hex_idx"]
    h_sgn = tables["hex_sgn"]

    def get_step(k: int) -> np.ndarray:
        idx = h_idx[:, k]
        sgn = h_sgn[:, k]
        return np.where((sgn > 0)[:, None, None], U_flat[idx], U_dag[idx])

    acc = get_step(0)
    for k in range(1, 6):
        acc = acc @ get_step(k)
    tr = np.real(np.trace(acc, axis1=-2, axis2=-1))
    return float(np.mean(tr) / 4.0)


def _a4_staples_su4(U_links: np.ndarray, tables: dict) -> np.ndarray:
    """Sum of all 12 hexagonal 5-link staples W for each link U (such that Re Tr(U W) is Wilson term)."""
    U_flat = U_links.reshape(-1, 4, 4)
    U_dag = np.conj(np.swapaxes(U_flat, -1, -2))
    st_idx = tables["st_idx"]  # (V*5, 12, 5)
    st_sgn = tables["st_sgn"]
    W = np.zeros_like(U_flat)
    for s_i in range(12):
        idx0 = st_idx[:, s_i, 0]
        sgn0 = st_sgn[:, s_i, 0]
        acc = np.where((sgn0 > 0)[:, None, None], U_flat[idx0], U_dag[idx0])
        for m in range(1, 5):
            idxm = st_idx[:, s_i, m]
            sgnm = st_sgn[:, s_i, m]
            Lm = np.where((sgnm > 0)[:, None, None], U_flat[idxm], U_dag[idxm])
            acc = acc @ Lm
        W += acc
    return W.reshape(U_links.shape)


def _su4_expm_batch(A: np.ndarray) -> np.ndarray:
    """Exact scaling-and-squaring 10th-order Taylor expm for traceless anti-Hermitian 4x4 batch."""
    orig = A.shape
    Af = A.reshape(-1, 4, 4)
    max_norm = float(np.max(np.linalg.norm(Af, axis=(-2, -1))))
    n_sq = max(0, int(math.ceil(math.log2(max(max_norm / 0.25, 1.0)))))
    X = Af / (2.0 ** n_sq)
    I4 = np.eye(4, dtype=np.complex128)[None, :, :]
    res = I4 + X
    term = X
    for k in range(2, 12):
        term = (term @ X) / float(k)
        res = res + term
    for _ in range(n_sq):
        res = res @ res
    return res.reshape(orig)


def _a4_flow_force_Z(U_links: np.ndarray, tables: dict) -> np.ndarray:
    """Traceless anti-Hermitian generator Z(U) = 0.5*(Omega - Omega^dag) - (1/8) Tr(Omega - Omega^dag) I."""
    W = _a4_staples_su4(U_links, tables)
    Omega = U_links @ W  # transforms as g_A Omega g_A^dag
    anti = 0.5 * (Omega - np.conj(np.swapaxes(Omega, -1, -2)))
    tr = np.trace(anti, axis1=-2, axis2=-1)
    Z = anti - (tr / 4.0)[..., None, None] * np.eye(4, dtype=np.complex128)
    return Z


def a4_wilson_flow_rk3_su4(
    U_links: np.ndarray, tables: dict, dt: float = 0.02, n_steps: int = 8
) -> tuple[float, list[float], float]:
    """
    Exact gauge-covariant Luscher 3rd-order RK3 4-diamond Wilson flow (t_flow = n_steps * dt).
    Note: U_next = exp(-dt * Z) @ U performs steepest ascent of Re Tr(U W) (gradient descent of S_W).
    """
    U = U_links.copy()
    hist = [a4_mean_hex_plaq_su4(U, tables)]
    for _ in range(n_steps):
        Z0 = _a4_flow_force_Z(U, tables)
        U1 = _su4_expm_batch(-0.25 * dt * Z0) @ U
        Z1 = _a4_flow_force_Z(U1, tables)
        U2 = _su4_expm_batch(-(8.0 / 9.0) * dt * Z1 + (17.0 / 36.0) * dt * Z0) @ U1
        Z2 = _a4_flow_force_Z(U2, tables)
        U = _su4_expm_batch(-(3.0 / 4.0) * dt * Z2 + (8.0 / 9.0) * dt * Z1 - (17.0 / 36.0) * dt * Z0) @ U2
        hist.append(a4_mean_hex_plaq_su4(U, tables))
    Uf = U.reshape(-1, 4, 4)
    unit_err = float(np.max(np.abs(Uf @ np.conj(np.swapaxes(Uf, -1, -2)) - np.eye(4)[None, :, :])))
    det_err = float(np.max(np.abs(np.linalg.det(Uf) - 1.0)))
    return hist[-1], hist, max(unit_err, det_err)


def _random_su4_batch(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    M = rng.normal(size=shape + (4, 4)) + 1j * rng.normal(size=shape + (4, 4))
    U, _ = _su4_polar_project(M)
    return U


def _apply_random_5d_gauge_transform(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray,
    tables: dict, N5: int, seed: int
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    V = tables["V"]
    nb_plus = tables["nb_plus"]
    gA = _random_su4_batch(rng, (N5, V))
    gB = _random_su4_batch(rng, (N5, V))
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, 4, 4).copy()
    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4).copy() if N5 > 1 else np.zeros(0, dtype=np.complex128)
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4).copy() if N5 > 1 else np.zeros(0, dtype=np.complex128)
    for s in range(N5):
        gB_nb_dag = np.conj(np.swapaxes(gB[s][nb_plus], -1, -2))
        U4[s] = gA[s][:, None, :, :] @ U4[s] @ gB_nb_dag
    for s in range(N5 - 1):
        VA[s] = gA[s] @ VA[s] @ np.conj(np.swapaxes(gA[s + 1], -1, -2))
        VB[s] = gB[s] @ VB[s] @ np.conj(np.swapaxes(gB[s + 1], -1, -2))
    return (
        np.ascontiguousarray(U4).view(np.float64).ravel(),
        np.ascontiguousarray(VA).view(np.float64).ravel() if N5 > 1 else np.zeros(0, dtype=np.float64),
        np.ascontiguousarray(VB).view(np.float64).ravel() if N5 > 1 else np.zeros(0, dtype=np.float64),
    )


# ==============================================================================
# C99 4D/5D SLAB RUNNER WITH EXACT ABSORBING-STATE MATCHED HORIZON
# ==============================================================================

def _c99_step_su4(
    L: int, N5: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    dp = ctypes.POINTER(ctypes.c_double)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = bv if n_vert > 0 else np.zeros(1, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(32, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(32, dtype=np.float64)
    rc = _C99_LIB.run_5d_slab_mc_layered(
        int(L), int(N5), 0, 0, 4,
        bh.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
    )
    if rc != 0:
        raise RuntimeError(f"C99 run_5d_slab_mc_layered failed rc={rc}")
    P4_mean = np.mean(p4.reshape(n_meas, N5), axis=0)
    P5_mean = np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0, dtype=np.float64)
    return P4_mean, P5_mean


def _jackknife_mean_se(series: np.ndarray, n_blocks: int = 8) -> tuple[float, float]:
    arr = np.asarray(series, dtype=np.float64)
    n = len(arr)
    nb = min(n_blocks, n)
    bs = n // nb
    blocks = np.array([np.mean(arr[i * bs : (i + 1) * bs]) for i in range(nb)], dtype=np.float64)
    mu = float(np.mean(blocks))
    if nb <= 1:
        return mu, 0.0
    se = float(math.sqrt(np.sum((blocks - mu) ** 2) / (nb * (nb - 1))))
    return mu, se


def _classify_living_branch(
    Kh: np.ndarray, hist_Kw: list[float], hist_ia: list[float], K_cut: float, K_peak: float, mode: str
) -> tuple[str, float]:
    if mode == "frozen_profile":
        return "frozen_profile_control", 0.0
    if mode == "frozen_uniform":
        return "frozen_uniform_control", 0.0
    n_alive = int(np.sum(Kh > K_cut))
    wall_alive = bool(Kh[0] > K_cut and Kh[-1] > K_cut)
    tail_kw = np.asarray(hist_Kw[-16:], dtype=np.float64)
    tail_ia = np.asarray(hist_ia[-16:], dtype=np.float64)
    slope_kw = float(np.polyfit(np.arange(len(tail_kw), dtype=np.float64), tail_kw, 1)[0]) if len(tail_kw) >= 2 else 0.0
    slope_ia = float(np.polyfit(np.arange(len(tail_ia), dtype=np.float64), tail_ia, 1)[0]) if len(tail_ia) >= 2 else 0.0
    if n_alive == 0:
        return "collapsed", slope_kw
    if not wall_alive:
        return "wall_lost", slope_kw
    if (0.5 * (Kh[0] + Kh[-1]) <= K_peak) or (slope_kw < -0.005):
        return "peeling", slope_kw
    if (
        abs(slope_kw) <= 0.0015
        and abs(slope_ia) <= 0.025
        and abs(float(hist_ia[-1]) - float(np.mean(tail_ia))) <= 0.30
        and n_alive == len(Kh)
    ):
        return "stationary_alive", slope_kw
    return "alive_drifting", slope_kw


def run_su4_slab_trajectory(
    clr: exp100b.MultiGroupCLRSolver,
    tag: str,
    L: int,
    N5: int,
    xi_geom: float,
    mode: str,
    n_epochs: int,
    seed_base: int,
    kappa_W: float = 0.0,
    ext_db_h: float = 0.0,
    cold_start: bool = True,
    init_Kh: np.ndarray | None = None,
    init_Kv: np.ndarray | None = None,
    init_U4: np.ndarray | None = None,
    init_VA: np.ndarray | None = None,
    init_VB: np.ndarray | None = None,
    measure_zeromode_tail: bool = False,
    tables: dict | None = None,
    return_state: bool = False,
) -> dict:
    """
    Runs a 5D A_4 x N_5 SU(4) slab trajectory with EXACT absorbing-state matched horizon
    (NO early break on collapse — sweeps and epochs are 100% identical across all arms!).
    """
    V = L ** 4
    n_vert = max(0, N5 - 1)
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_peak = float(clr.K_peak["SU(4)"])
    K_cut = 0.08
    eta_dt = 2.00
    K_init = float(clr.K_r7["SU(4)"])

    # Leading hopping shifts for SU(4) Nf_eff=6 when kappa_W > 0
    if kappa_W > 0.0:
        w_h = 4.0 * 6.0
        db_v = 16.0 * w_h * (kappa_W ** 4)
        db_h = 62.5 * w_h * (kappa_W ** 6)
    else:
        db_v, db_h = 0.0, 0.0

    Kh = np.full(N5, K_init, dtype=np.float64) if init_Kh is None else np.array(init_Kh, dtype=np.float64)
    Kv = np.full(n_vert, K_init, dtype=np.float64) if init_Kv is None else np.array(init_Kv, dtype=np.float64)
    U4 = np.zeros(N5 * V * 5 * 32, dtype=np.float64) if init_U4 is None else np.array(init_U4, dtype=np.float64)
    VA = np.zeros(max(1, n_vert * V * 32), dtype=np.float64) if init_VA is None else np.array(init_VA, dtype=np.float64)
    VB = np.zeros(max(1, n_vert * V * 32), dtype=np.float64) if init_VB is None else np.array(init_VB, dtype=np.float64)

    init_mode_0 = 2 if init_U4 is not None else (0 if cold_start else 1)
    n_therm_0 = 28
    n_therm_step = 6
    n_meas = 10

    hist_Kw, hist_Kb, hist_Pw, hist_Pb, hist_Ph, hist_Pv, hist_ia = [], [], [], [], [], [], []
    zm_P0_tail, zm_P0flow_tail, zm_zref3_errs, zm_conds = [], [], [], []
    total_hb = 0
    total_meas = 0

    for ep in range(n_epochs):
        bh = np.array(
            [max(0.0, (Kh[s] + db_h + ext_db_h)) if Kh[s] > K_cut else 0.0 for s in range(N5)],
            dtype=np.float64,
        )
        bv = np.array(
            [
                max(0.0, (rvh * Kv[s] + db_v)) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
                for s in range(n_vert)
            ],
            dtype=np.float64,
        )
        imode = init_mode_0 if ep == 0 else 2
        nth = n_therm_0 if ep == 0 else n_therm_step
        n_or_ep = 1 if ep == 0 else 0
        total_hb += int(nth + n_meas)
        total_meas += int(n_meas)

        P4, P5 = _c99_step_su4(L, N5, bh, bv, nth, n_meas, n_or_ep, seed_base + 1009 * ep, imode, U4, VA, VB)

        # Symmetrized living CliffordCLR 32-substep ODE update (exact match to EXP-LP-100B/101B, NO early break!)
        if mode == "living":
            P4_sym = 0.5 * (P4 + P4[::-1])
            P5_sym = 0.5 * (P5 + P5[::-1]) if n_vert > 0 else P5
            alive_h = Kh > K_cut
            alive_v = np.array(
                [bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)],
                dtype=bool,
            )
            z_deg = np.zeros(N5, dtype=np.float64)
            Kh_next = np.zeros(N5, dtype=np.float64)
            r4 = 5.0
            np_l = 12.0
            for s in range(N5):
                if not alive_h[s]:
                    z_deg[s] = r4
                    continue
                dn = 1 if (s > 0 and alive_v[s - 1]) else 0
                up = 1 if (s < N5 - 1 and alive_v[s]) else 0
                nv = dn + up
                rs = r4 + float(nv)
                z_deg[s] = rs
                p4s = max(0.0, float(P4_sym[s]))
                p5_dn = max(0.0, float(P5_sym[s - 1])) if dn else 0.0
                p5_up = max(0.0, float(P5_sym[s])) if up else 0.0
                cs = (np_l * p4s + p5_dn + p5_up) / (np_l + float(nv))
                ks = float(Kh[s])
                for _ in range(32):
                    ks = max(0.0, ks + (eta_dt / 32.0) * (cs * clr.R_fast("SU(4)", ks) - 2.0 * ks / rs))
                if ks < K_cut:
                    ks = 0.0
                Kh_next[s] = ks

            Kv_next = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_next[s] > K_cut and Kh_next[s + 1] > K_cut):
                    continue
                rv = 0.5 * (z_deg[s] + z_deg[s + 1])
                cvs = max(0.0, float(P5_sym[s]))
                kv = float(Kv[s])
                for _ in range(32):
                    kv = max(0.0, kv + (eta_dt / 32.0) * (cvs * clr.R_fast("SU(4)", kv) - 2.0 * kv / rv))
                if kv < K_cut:
                    kv = 0.0
                Kv_next[s] = kv

            Kh = 0.5 * (Kh_next + Kh_next[::-1])
            Kv = 0.5 * (Kv_next + Kv_next[::-1]) if n_vert > 0 else Kv_next

        Kw_now = float(0.5 * (Kh[0] + Kh[-1]))
        Kb_now = float(np.mean(Kh[1:-1])) if N5 > 2 else Kw_now
        Pw_now = float(0.5 * (P4[0] + P4[-1]))
        Pb_now = float(np.mean(P4[1:-1])) if N5 > 2 else Pw_now
        hist_Kw.append(Kw_now)
        hist_Kb.append(Kb_now)
        hist_Pw.append(Pw_now)
        hist_Pb.append(Pb_now)
        hist_Ph.append(float(np.mean(P4)))
        hist_Pv.append(float(np.mean(P5)) if n_vert > 0 else 0.0)
        hist_ia.append(CG_SU4_A4 * float(np.sum(Kh)))

        # Tail-16 gauge-covariant zero-mode & Wilson-flow measurements (Part B1)
        if measure_zeromode_tail and tables is not None and ep >= n_epochs - 16 and float(np.sum(bh)) > 1e-12:
            Ubar0, st0 = project_5d_to_4d_zeromode_su4(U4, VA, VB, bh, tables, N5, z_ref=0)
            p0_val = a4_mean_hex_plaq_su4(Ubar0, tables)
            p0_flow, _, _ = a4_wilson_flow_rk3_su4(Ubar0, tables, dt=0.01, n_steps=4)
            zm_P0_tail.append(p0_val)
            zm_P0flow_tail.append(p0_flow)
            zm_conds.append(st0)
            if N5 > 1 and ep == n_epochs - 1:
                Ubar3, _ = project_5d_to_4d_zeromode_su4(U4, VA, VB, bh, tables, N5, z_ref=N5 // 2)
                p0_3 = a4_mean_hex_plaq_su4(Ubar3, tables)
                p0f_3, _, _ = a4_wilson_flow_rk3_su4(Ubar3, tables, dt=0.01, n_steps=4)
                zm_zref3_errs.append(max(abs(p0_val - p0_3), abs(p0_flow - p0f_3)))

    status, slope_kw = _classify_living_branch(Kh, hist_Kw, hist_ia, K_cut, K_peak, mode)
    rec = {
        "tag": tag,
        "L": L,
        "N5": N5,
        "xi_geom": xi_geom,
        "mode": mode,
        "kappa_W": kappa_W,
        "ext_db_h": ext_db_h,
        "cold_start": cold_start,
        "seed_base": seed_base,
        "epochs_run": n_epochs,
        "total_heatbath_sweeps": total_hb,
        "total_meas_sweeps": total_meas,
        "stationarity_status": status,
        "slope_Kw_last16": slope_kw,
        "K_wall_mean": float(np.mean(hist_Kw[-16:])),
        "K_bulk_mean": float(np.mean(hist_Kb[-16:])),
        "K_wall_final": float(hist_Kw[-1]),
        "K_h_profile_final": [float(x) for x in Kh],
        "K_v_profile_final": [float(x) for x in Kv],
        "P_wall_last16": float(np.mean(hist_Pw[-16:])),
        "P_bulk_last16": float(np.mean(hist_Pb[-16:])),
        "P_h_unproj_last16": float(np.mean(hist_Ph[-16:])),
        "P_v_last16": float(np.mean(hist_Pv[-16:])),
        "inv_alpha_bare_last16": float(np.mean(hist_ia[-16:])),
        "inv_alpha_bare_final": float(hist_ia[-1]),
    }
    if measure_zeromode_tail and len(zm_P0_tail) > 0:
        p0_mu, p0_se = _jackknife_mean_se(np.array(zm_P0_tail), n_blocks=8)
        p0f_mu, p0f_se = _jackknife_mean_se(np.array(zm_P0flow_tail), n_blocks=8)
        rec["zeromode"] = {
            "n_tail_configs": len(zm_P0_tail),
            "P0_mean": p0_mu,
            "P0_jackknife_se": p0_se,
            "P0_flow_t0p04_mean": p0f_mu,
            "P0_flow_t0p04_jackknife_se": p0f_se,
            "min_polar_sv": float(min(s["min_sv"] for s in zm_conds)),
            "max_polar_cond": float(max(s["max_cond"] for s in zm_conds)),
            "total_branch_failures": int(sum(s["branch_failures"] for s in zm_conds)),
            "zref_0_vs_mid_max_err": float(max(zm_zref3_errs)) if zm_zref3_errs else 0.0,
        }
    if return_state:
        rec["_state"] = {"Kh": Kh, "Kv": Kv, "U4": U4, "VA": VA, "VB": VB}
    return rec


# ==============================================================================
# PART B0 — EXACT UNIT SELF-TESTS (GAUGE INVARIANCE, Z_REF, FLOW, 4D 1-LOOP)
# ==============================================================================

def run_part_b0_self_tests(tables_L3: dict, tables_L4: dict) -> dict:
    t0 = time.perf_counter()
    # 1. Generate a nontrivial 5D SU(4) L=3, N5=7 MC config
    V3 = tables_L3["V"]
    N5 = 7
    U4 = np.zeros(N5 * V3 * 5 * 32, dtype=np.float64)
    VA = np.zeros((N5 - 1) * V3 * 32, dtype=np.float64)
    VB = np.zeros((N5 - 1) * V3 * 32, dtype=np.float64)
    bh = np.array([1.3, 2.0, 2.1, 2.15, 2.1, 2.0, 1.3], dtype=np.float64)
    bv = np.full(N5 - 1, 220.0, dtype=np.float64)
    P4_c99, _ = _c99_step_su4(3, N5, bh, bv, 20, 1, 2, 102001, 1, U4, VA, VB)

    # Check exact match between Python hexagon plaquette and C99 a4_mean_plaq_su on slice 0
    U4_c = U4.view(np.complex128).reshape(N5, V3, 5, 4, 4)
    p_py_s0 = a4_mean_hex_plaq_su4(U4_c[0], tables_L3)
    py_vs_c99_err = abs(p_py_s0 - float(P4_c99[0]))

    # 2. Zero-mode projection & Wilson flow at z_ref=0 vs z_ref=3
    Ubar0, st0 = project_5d_to_4d_zeromode_su4(U4, VA, VB, bh, tables_L3, N5, z_ref=0)
    Ubar3, st3 = project_5d_to_4d_zeromode_su4(U4, VA, VB, bh, tables_L3, N5, z_ref=3)
    p0_z0 = a4_mean_hex_plaq_su4(Ubar0, tables_L3)
    p0_z3 = a4_mean_hex_plaq_su4(Ubar3, tables_L3)
    pf_z0, hist_f0, unit_err_f0 = a4_wilson_flow_rk3_su4(Ubar0, tables_L3, dt=0.01, n_steps=4)
    pf_z3, _, _ = a4_wilson_flow_rk3_su4(Ubar3, tables_L3, dt=0.01, n_steps=4)
    zref_err = max(abs(p0_z0 - p0_z3), abs(pf_z0 - pf_z3))
    flow_monotone_increasing = all(hist_f0[i + 1] > hist_f0[i] for i in range(len(hist_f0) - 1))

    # 3. Random local SU(4) 5D gauge transformation invariance
    U4_g, VA_g, VB_g = _apply_random_5d_gauge_transform(U4, VA, VB, tables_L3, N5, seed=998877)
    Ubar_g, _ = project_5d_to_4d_zeromode_su4(U4_g, VA_g, VB_g, bh, tables_L3, N5, z_ref=0)
    p0_g = a4_mean_hex_plaq_su4(Ubar_g, tables_L3)
    pf_g, _, _ = a4_wilson_flow_rk3_su4(Ubar_g, tables_L3, dt=0.01, n_steps=4)
    gauge_inv_err = max(abs(p0_z0 - p0_g), abs(pf_z0 - pf_g))

    # 4. Identical locked slices (VA=VB=I, all slices = U_single) recover exact 4D links
    U4_lock = np.broadcast_to(U4_c[0][None, :, :, :, :], (N5, V3, 5, 4, 4)).copy()
    I_v = np.broadcast_to(np.eye(4, dtype=np.complex128)[None, None, :, :], (N5 - 1, V3, 4, 4)).copy()
    Ubar_lock, _ = project_5d_to_4d_zeromode_su4(
        np.ascontiguousarray(U4_lock).view(np.float64).ravel(),
        np.ascontiguousarray(I_v).view(np.float64).ravel(),
        np.ascontiguousarray(I_v).view(np.float64).ravel(),
        bh, tables_L3, N5, z_ref=0,
    )
    locked_4d_recovery_err = float(np.max(np.abs(Ubar_lock - U4_c[0])))

    # 5. 4D A_4 SU(4) weak-coupling 1-loop equipartition self-test (beta_4D = 120.0 on L=4)
    V4 = tables_L4["V"]
    beta_wk = 120.0
    U4_wk = np.zeros(V4 * 5 * 32, dtype=np.float64)
    P4_wk, _ = _c99_step_su4(4, 1, np.array([beta_wk]), np.zeros(0), 60, 120, 2, 102099, 0, U4_wk, np.zeros(0), np.zeros(0))
    pred_def = (9.0 / (4.0 * beta_wk)) * (1.0 - 1.0 / float(V4))
    meas_def = 1.0 - float(P4_wk[0])
    eq_4d_rel_err = abs(meas_def - pred_def) / pred_def

    res = {
        "elapsed_s": time.perf_counter() - t0,
        "py_vs_c99_hex_plaq_err": py_vs_c99_err,
        "zref_0_vs_3_err": zref_err,
        "random_5d_gauge_inv_err": gauge_inv_err,
        "locked_4d_recovery_err": locked_4d_recovery_err,
        "flow_monotone_increasing": flow_monotone_increasing,
        "flow_hist_P0": hist_f0,
        "flow_max_su4_err": unit_err_f0,
        "polar_min_sv_test": st0["min_sv"],
        "polar_branch_failures_test": st0["branch_failures"] + st3["branch_failures"],
        "a4_4d_su4_1loop_equipartition": {
            "L": 4,
            "beta_4D": beta_wk,
            "measured_1_minus_P": meas_def,
            "predicted_1loop": pred_def,
            "rel_err": eq_4d_rel_err,
        },
        "all_b0_tests_pass": bool(
            py_vs_c99_err < 1e-13
            and zref_err < 1e-13
            and gauge_inv_err < 1e-13
            and locked_4d_recovery_err < 1e-13
            and flow_monotone_increasing
            and unit_err_f0 < 1e-12
            and eq_4d_rel_err < 0.02
        ),
    }
    print(
        f"[B0] done in {res['elapsed_s']:.2f}s | py_vs_c99={py_vs_c99_err:.1e} gauge_inv={gauge_inv_err:.1e} "
        f"zref={zref_err:.1e} lock4d={locked_4d_recovery_err:.1e} flow_mono={flow_monotone_increasing} "
        f"4D_1L_err={eq_4d_rel_err:.4f}",
        flush=True,
    )
    return res


# ==============================================================================
# PART B1 — NON-PERTURBATIVE L=4 ZERO-MODE & WILSON-FLOW CALIBRATION (4D vs 5D)
# ==============================================================================

def _run_4d_cal_job(args):
    beta_4d, cold, seed, tables_L4 = args
    V = tables_L4["V"]
    U4 = np.zeros(V * 5 * 32, dtype=np.float64)
    n_ep = 36
    p0_tail, pf_tail = [], []
    bh = np.array([float(beta_4d)], dtype=np.float64)
    total_hb, total_meas = 0, 0
    for ep in range(n_ep):
        nth = 28 if ep == 0 else 6
        nm = 10
        imode = (0 if cold else 1) if ep == 0 else 2
        total_hb += nth + nm
        total_meas += nm
        _c99_step_su4(4, 1, bh, np.zeros(0), nth, nm, (1 if ep == 0 else 0), seed + 1009 * ep, imode, U4, np.zeros(0), np.zeros(0))
        if ep >= n_ep - 16:
            U_c = U4.view(np.complex128).reshape(V, 5, 4, 4)
            p0_tail.append(a4_mean_hex_plaq_su4(U_c, tables_L4))
            pf, _, _ = a4_wilson_flow_rk3_su4(U_c, tables_L4, dt=0.01, n_steps=4)
            pf_tail.append(pf)
    p0_mu, p0_se = _jackknife_mean_se(np.array(p0_tail), n_blocks=8)
    pf_mu, pf_se = _jackknife_mean_se(np.array(pf_tail), n_blocks=8)
    return {
        "beta_4D": float(beta_4d),
        "A_4D_lat_bare": float(CG_SU4_A4 * beta_4d),
        "cold_start": cold,
        "seed": seed,
        "total_heatbath_sweeps": total_hb,
        "total_meas_sweeps": total_meas,
        "P0_mean": p0_mu,
        "P0_jackknife_se": p0_se,
        "P0_flow_t0p04_mean": pf_mu,
        "P0_flow_t0p04_jackknife_se": pf_se,
    }


def _invert_monotone_calibration(
    p_val: float, p_se: float, p_grid: np.ndarray, a_grid: np.ndarray, p_cal_se: np.ndarray
) -> dict:
    """Invert P(A) strictly inside [min(p_grid), max(p_grid)] propagating BOTH 5D SE and 4D cal SE."""
    in_range = bool(p_grid[0] <= p_val <= p_grid[-1])
    if not in_range:
        return {"in_monotone_range": False, "A_eq_4D_lat": None, "se_total": None}
    inv_interp = PchipInterpolator(p_grid, a_grid)
    A_eq = float(inv_interp(p_val))
    dA_dP = float(inv_interp.derivative()(p_val))
    # Interpolate local 4D calibration SE at p_val
    cal_se_local = float(np.interp(p_val, p_grid, p_cal_se))
    se_5d = abs(dA_dP) * p_se
    se_cal = abs(dA_dP) * cal_se_local
    se_tot = math.hypot(se_5d, se_cal)
    return {
        "in_monotone_range": True,
        "A_eq_4D_lat": A_eq,
        "dA_dP": dA_dP,
        "se_from_5d_mc": se_5d,
        "se_from_4d_cal": se_cal,
        "se_total": se_tot,
    }


def run_part_b1_zeromode_calibration(
    clr: exp100b.MultiGroupCLRSolver, d071d: dict, d102a: dict, tables_L4: dict
) -> dict:
    t0 = time.perf_counter()
    # 1. 14-point 4D A_4 SU(4) L=4 calibration ladder (12 Cold covering A_4D in [24.6, 70.2] + 2 Hot checks)
    beta_grid = [7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 18.0, 20.0]
    cal_jobs = [(b, True, 110000 + i * 100, tables_L4) for i, b in enumerate(beta_grid)]
    cal_jobs.append((9.0, False, 119001, tables_L4))
    cal_jobs.append((13.0, False, 119002, tables_L4))

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        cal_all = list(ex.map(_run_4d_cal_job, cal_jobs))

    cal_cold = [r for r in cal_all if r["cold_start"]]
    cal_hot = [r for r in cal_all if not r["cold_start"]]
    A_grid = np.array([r["A_4D_lat_bare"] for r in cal_cold], dtype=np.float64)
    P0_grid = np.array([r["P0_mean"] for r in cal_cold], dtype=np.float64)
    P0_se_grid = np.array([r["P0_jackknife_se"] for r in cal_cold], dtype=np.float64)
    Pf_grid = np.array([r["P0_flow_t0p04_mean"] for r in cal_cold], dtype=np.float64)
    Pf_se_grid = np.array([r["P0_flow_t0p04_jackknife_se"] for r in cal_cold], dtype=np.float64)
    p0_mono = bool(np.all(np.diff(P0_grid) > 0))
    pf_mono = bool(np.all(np.diff(Pf_grid) > 0))

    # 2. First run Living Pure-Gauge Cold & Hot + Living Unquenched Cold & Hot on L=4 in parallel
    def _run_5d_job(spec):
        return run_su4_slab_trajectory(
            clr=clr, L=4, N5=7, xi_geom=6.0, n_epochs=56,
            measure_zeromode_tail=True, tables=tables_L4, **spec
        )

    living_specs = [
        {"tag": "L4_5D_SU4_N7_xi6_Liv_PureGauge_Cold", "mode": "living", "kappa_W": 0.0, "cold_start": True, "seed_base": 120101, "return_state": True},
        {"tag": "L4_5D_SU4_N7_xi6_Liv_PureGauge_Hot", "mode": "living", "kappa_W": 0.0, "cold_start": False, "seed_base": 120102},
        {"tag": "L4_5D_SU4_N7_xi6_Liv_Unq_kw0p12_Cold", "mode": "living", "kappa_W": 0.12, "cold_start": True, "seed_base": 120103},
        {"tag": "L4_5D_SU4_N7_xi6_Liv_Unq_kw0p12_Hot", "mode": "living", "kappa_W": 0.12, "cold_start": False, "seed_base": 120104},
    ]
    with ThreadPoolExecutor(max_workers=4) as ex:
        liv_res = list(ex.map(_run_5d_job, living_specs))

    # Now run exact-sweep-matched Profile-Matched Frozen & Uniform Frozen controls (using Liv_PureGauge_Cold's profile!)
    liv_pg_cold = liv_res[0]
    kh_prof = np.array(liv_pg_cold["K_h_profile_final"], dtype=np.float64)
    kv_prof = np.array(liv_pg_cold["K_v_profile_final"], dtype=np.float64)
    K_unif = float(clr.K_r7["SU(4)"])
    liv_pg_cold.pop("_state", None)

    frz_specs = [
        {
            "tag": "L4_5D_SU4_N7_xi6_FrzProfile_PureGauge_Cold",
            "mode": "frozen_profile", "kappa_W": 0.0, "cold_start": True, "seed_base": 120201,
            "init_Kh": kh_prof, "init_Kv": kv_prof,
        },
        {
            "tag": "L4_5D_SU4_N7_xi6_FrzUniform_PureGauge_Cold",
            "mode": "frozen_uniform", "kappa_W": 0.0, "cold_start": True, "seed_base": 120202,
            "init_Kh": np.full(7, K_unif, dtype=np.float64), "init_Kv": np.full(6, K_unif, dtype=np.float64),
        },
    ]
    with ThreadPoolExecutor(max_workers=2) as ex:
        frz_res = list(ex.map(_run_5d_job, frz_specs))

    all_5d = liv_res + frz_res

    # Exact 4D A_4 MSbar shift from locked EXP-LP-071D
    kappa1_A4 = 3.0 * math.sqrt(5.0) / 20.0
    k_BF_A4 = float(d071d["part1_exact_dashen_gross_Z4_and_A4"]["four_diamond_A4_background_field"]["k_BF_A4_aeff"])
    shift_4D_MSbar = -4.0 * math.pi * (kappa1_A4 * (15.0 / 8.0) + k_BF_A4 * 4.0)

    extracted = {}
    for rec in all_5d:
        zm = rec["zeromode"]
        inv_p0 = _invert_monotone_calibration(zm["P0_mean"], zm["P0_jackknife_se"], P0_grid, A_grid, P0_se_grid)
        inv_pf = _invert_monotone_calibration(zm["P0_flow_t0p04_mean"], zm["P0_flow_t0p04_jackknife_se"], Pf_grid, A_grid, Pf_se_grid)
        A_ms_p0 = (inv_p0["A_eq_4D_lat"] + shift_4D_MSbar) if inv_p0["in_monotone_range"] else None
        A_ms_pf = (inv_pf["A_eq_4D_lat"] + shift_4D_MSbar) if inv_pf["in_monotone_range"] else None
        A_boost_p0 = (inv_p0["A_eq_4D_lat"] * zm["P0_mean"]) if inv_p0["in_monotone_range"] else None
        obs_dep = (
            abs(inv_p0["A_eq_4D_lat"] - inv_pf["A_eq_4D_lat"])
            if (inv_p0["in_monotone_range"] and inv_pf["in_monotone_range"])
            else None
        )
        rec["nonpert_calibration"] = {
            "from_P0_hex": inv_p0,
            "from_P0_flow_t0p04": inv_pf,
            "A_MSbar_4D_conv_from_P0": A_ms_p0,
            "A_MSbar_4D_conv_from_P0_flow": A_ms_pf,
            "A_boosted_4D_from_P0": A_boost_p0,
            "observable_dependence_abs_diff": obs_dep,
            "unproj_P_h_vs_P0_kk_contamination": float(zm["P0_mean"] - rec["P_h_unproj_last16"]),
        }
        extracted[rec["tag"]] = rec

    # Reference values from EXP-LP-102A
    a2_ref = d102a["parts"]["a2_exact_openslab_1loop_matching"]["final_non_double_counted_anchors_at_1_over_aeff"]
    ref_102a_pg = float(a2_ref["profile_only_pure_gauge_Wilson"]["A_MSbar_1_over_aeff"])
    ref_102a_hop = float(a2_ref["conditional_leading_hopping_effective_Wilson_Nf6_kw0p12"]["A_MSbar_1_over_aeff"])
    pg_c = extracted["L4_5D_SU4_N7_xi6_Liv_PureGauge_Cold"]
    elapsed = time.perf_counter() - t0
    print(
        f"[B1] done in {elapsed:.1f}s | 4D cal mono=(P0:{p0_mono}, Pf:{pf_mono}) | "
        f"Liv PG Cold: P_unproj={pg_c['P_h_unproj_last16']:.4f} -> P0={pg_c['zeromode']['P0_mean']:.4f} "
        f"-> A_eq_4D(P0)={pg_c['nonpert_calibration']['from_P0_hex']['A_eq_4D_lat']:.3f}±{pg_c['nonpert_calibration']['from_P0_hex']['se_total']:.3f}, "
        f"A_eq_4D(flow)={pg_c['nonpert_calibration']['from_P0_flow_t0p04']['A_eq_4D_lat']:.3f}±{pg_c['nonpert_calibration']['from_P0_flow_t0p04']['se_total']:.3f} | "
        f"A_MSbar(P0)={pg_c['nonpert_calibration']['A_MSbar_4D_conv_from_P0']:.3f}, "
        f"A_MSbar(flow)={pg_c['nonpert_calibration']['A_MSbar_4D_conv_from_P0_flow']:.3f} (102A 1-loop={ref_102a_pg:.3f})",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "four_dim_L4_calibration_cold": cal_cold,
        "four_dim_L4_calibration_hot_checks": cal_hot,
        "cal_P0_strictly_monotone": p0_mono,
        "cal_P0_flow_strictly_monotone": pf_mono,
        "shift_4D_A4_MSbar_exact": shift_4D_MSbar,
        "five_dim_L4_runs": extracted,
        "reference_102A_1loop_comparison": {
            "A_MSbar_102A_pure_gauge_1loop": ref_102a_pg,
            "A_MSbar_102A_hopping_cond_1loop": ref_102a_hop,
            "old_100B_A_ref_plus_KK": 38.65405417795078,
            "old_100B_A_MF_5D_boosted": 31.29224856394425,
        },
    }


# ==============================================================================
# PART B2 — SIGNED MULTI-AMPLITUDE LIVING SUSCEPTIBILITY CURVE,
#           FIXED-GROUP CLIFF PROXIMITY & COLLECTIVE LOOP MATRIX L
# ==============================================================================

def _paired_ratio_delta_stats(x: np.ndarray, y: np.ndarray) -> dict:
    """Exact paired ratio-of-means G = mean(x)/mean(y) and paired delta-method SE s(x - G y)/(sqrt(n)|mean(y)|)."""
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    n = len(x)
    mx = float(np.mean(x))
    my = float(np.mean(y))
    sex = float(np.std(x, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    sey = float(np.std(y, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    snr_y = abs(my) / sey if sey > 1e-15 else 0.0
    if abs(my) < 1e-15:
        return {"n": n, "mean_x": mx, "se_x": sex, "mean_y": my, "se_y": sey, "snr_y": snr_y, "G": None, "G_se": None}
    G = mx / my
    resid = x - G * y
    G_se = float(np.std(resid, ddof=1) / (math.sqrt(n) * abs(my))) if n > 1 else 0.0
    return {
        "n": n,
        "mean_x": mx,
        "se_x": sex,
        "mean_y": my,
        "se_y": sey,
        "snr_y": snr_y,
        "G": float(G),
        "G_se": G_se,
        "influence_vec": (resid / (my * n)).tolist(),  # for exact paired delta-method contrasts!
    }


def _paired_ratio_diff_test(x1: np.ndarray, y1: np.ndarray, x2: np.ndarray, y2: np.ndarray) -> dict:
    """
    Exact paired delta-method contrast for G1 - G2 on shared seed blocks (1..n):
    Influence function for block s is psi_s = (x1_s - G1 y1_s)/mean(y1) - (x2_s - G2 y2_s)/mean(y2),
    SE(G1 - G2) = std(psi, ddof=1) / sqrt(n)!
    """
    n = len(x1)
    assert len(x2) == n
    G1 = float(np.mean(x1) / np.mean(y1))
    G2 = float(np.mean(x2) / np.mean(y2))
    psi = (x1 - G1 * y1) / float(np.mean(y1)) - (x2 - G2 * y2) / float(np.mean(y2))
    se = float(np.std(psi, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    diff = G1 - G2
    z = diff / se if se > 1e-15 else 0.0
    p_one_sided = float(scipy_norm.sf(z))  # H1: G1 > G2
    p_two_sided = float(2.0 * scipy_norm.sf(abs(z)))
    p_one_sided_t = float(scipy_t.sf(z, df=max(1, n - 1)))
    p_two_sided_t = float(2.0 * scipy_t.sf(abs(z), df=max(1, n - 1)))
    # Also exact paired sign count of block-level G1_s > G2_s (only where both y1_s, y2_s have expected sign)
    g1_s = x1 / y1
    g2_s = x2 / y2
    n_pos = int(np.sum(g1_s > g2_s))
    p_sign_one_sided = float(sum(math.comb(n, k) for k in range(n_pos, n + 1)) / (2 ** n))
    return {
        "n_blocks": n,
        "G1": G1,
        "G2": G2,
        "diff": diff,
        "paired_delta_se": se,
        "z_stat": z,
        "p_one_sided_norm": p_one_sided,
        "p_two_sided_norm": p_two_sided,
        "student_t_df": max(1, n - 1),
        "p_one_sided_student_t": p_one_sided_t,
        "p_two_sided_student_t": p_two_sided_t,
        "n_blocks_G1_gt_G2": n_pos,
        "p_one_sided_exact_sign": p_sign_one_sided,
    }


def _unpaired_ratio_diff_test(st1: dict, st2: dict) -> dict:
    diff = float(st1["G"] - st2["G"])
    se1 = float(st1["G_se"])
    se2 = float(st2["G_se"])
    n1 = int(st1["n"])
    n2 = int(st2["n"])
    se = math.hypot(se1, se2)
    z = diff / se if se > 1e-15 else 0.0
    v1, v2 = se1 * se1, se2 * se2
    denom_w = (v1 * v1) / max(1, n1 - 1) + (v2 * v2) / max(1, n2 - 1)
    df_welch = ((v1 + v2) ** 2) / denom_w if denom_w > 1e-30 else float(max(1, n1 + n2 - 2))
    return {
        "G1": float(st1["G"]),
        "G2": float(st2["G"]),
        "diff": diff,
        "se": se,
        "z_stat": z,
        "p_one_sided_norm": float(scipy_norm.sf(z)),
        "p_two_sided_norm": float(2.0 * scipy_norm.sf(abs(z))),
        "welch_t_df": float(df_welch),
        "p_one_sided_welch_t": float(scipy_t.sf(z, df=df_welch)),
        "p_two_sided_welch_t": float(2.0 * scipy_t.sf(abs(z), df=df_welch)),
    }


def _measure_collective_loop_matrix(
    clr: exp100b.MultiGroupCLRSolver, xi_geom: float, base_state: dict, seed0: int, n_reps: int = 4
) -> dict:
    """
    Directly measure the COMPLETE coupled 7x7 reflection-symmetric living Jacobian dc_a/dK_b
    on the equilibrated living profile at xi_geom, spanning ALL 7 reflection-symmetric living
    degrees of freedom:
      - 4 horizontal slice groups: h0={0,6} (r=6), h1={1,5} (r=7), h2={2,4} (r=7), h3={3} (r=7)
      - 3 vertical link groups:    v0={0,5} (r=6.5), v1={1,4} (r=7), v2={2,3} (r=7)
    Constructs the complete coupled 7x7 collective feedback loop matrix
      L_{7x7}[a, b] = [R_a / (2/r_a - c_a* R'_a)] (dc_a / dK_b),
    its horizontal-only 4x4 subblock L_{hh}, replicate-level Jacobians & spectral radii, and
    multiplicity-weighted ([2, 2, 1]/5) bulk & wall small-signal amplification predictions.
    """
    N5 = 7
    Kh0 = base_state["Kh"].copy()
    Kv0 = base_state["Kv"].copy()
    U4_0 = base_state["U4"].copy()
    VA_0 = base_state["VA"].copy()
    VB_0 = base_state["VB"].copy()
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    dK_h = 0.06
    dK_v = 0.06

    # 7 reflection-symmetric living groups: 0..3 horizontal Kh, 4..6 vertical Kv (entering bv = rvh * Kv)
    sym_groups = [
        ("h", [0, 6], dK_h),
        ("h", [1, 5], dK_h),
        ("h", [2, 4], dK_h),
        ("h", [3], dK_h),
        ("v", [0, 5], dK_v),
        ("v", [1, 4], dK_v),
        ("v", [2, 3], dK_v),
    ]

    def _run_dc_job(job):
        g_idx, sgn, rep = job
        kind, idxs, step_k = sym_groups[g_idx]
        Kh_p = Kh0.copy()
        Kv_p = Kv0.copy()
        if kind == "h":
            for s in idxs:
                Kh_p[s] += sgn * step_k
        else:
            for s in idxs:
                Kv_p[s] += sgn * step_k
        U4_c = U4_0.copy()
        VA_c = VA_0.copy()
        VB_c = VB_0.copy()
        c_hist = []
        p4_hist = []
        for ep in range(16):
            P4, P5 = _c99_step_su4(
                3, N5, Kh_p, rvh * Kv_p, 6, 10, (1 if ep == 0 else 0),
                seed0 + g_idx * 20000 + (0 if sgn > 0 else 10000) + rep * 100 + ep,
                2, U4_c, VA_c, VB_c,
            )
            if ep >= 4:
                P4s = 0.5 * (P4 + P4[::-1])
                P5s = 0.5 * (P5 + P5[::-1])
                c_vec = np.array([
                    (12.0 * P4s[0] + P5s[0]) / 13.0,
                    (12.0 * P4s[1] + P5s[0] + P5s[1]) / 14.0,
                    (12.0 * P4s[2] + P5s[1] + P5s[2]) / 14.0,
                    (12.0 * P4s[3] + P5s[2] + P5s[3]) / 14.0,
                    P5s[0],
                    P5s[1],
                    P5s[2],
                ], dtype=np.float64)
                c_hist.append(c_vec)
                p4_hist.append(P4s[:4])
        return g_idx, sgn, rep, np.mean(c_hist, axis=0), np.mean(p4_hist, axis=0)

    jobs = [(g_idx, sgn, rep) for g_idx in range(7) for sgn in (+1, -1) for rep in range(n_reps)]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        outs = list(ex.map(_run_dc_job, jobs))

    # Index outputs by (g_idx, sgn, rep)
    out_map = {(o[0], o[1], o[2]): (o[3], o[4]) for o in outs}

    # Diagonal CLR slope factor R_a / (2/r_a - c_a* R'_a) for all 7 reflection-symmetric living coordinates
    r_vec = np.array([6.0, 7.0, 7.0, 7.0, 6.5, 7.0, 7.0], dtype=np.float64)
    K_sym = np.array([
        0.5 * (Kh0[0] + Kh0[6]),
        0.5 * (Kh0[1] + Kh0[5]),
        0.5 * (Kh0[2] + Kh0[4]),
        Kh0[3],
        0.5 * (Kv0[0] + Kv0[5]),
        0.5 * (Kv0[1] + Kv0[4]),
        0.5 * (Kv0[2] + Kv0[3]),
    ], dtype=np.float64)
    diag_fac = np.zeros(7, dtype=np.float64)
    eps_k = 1e-4
    for i in range(7):
        Ri = float(clr.R_fast("SU(4)", K_sym[i]))
        Rpi = (float(clr.R_fast("SU(4)", K_sym[i] + eps_k)) - float(clr.R_fast("SU(4)", K_sym[i] - eps_k))) / (2.0 * eps_k)
        ci = 2.0 * K_sym[i] / (r_vec[i] * Ri)  # exact fixed-point alignment c_i*
        s_i = 2.0 / r_vec[i] - ci * Rpi
        diag_fac[i] = Ri / s_i

    # Build replicate-level 7x7 Jacobians & loop matrices (stored in receipt for full sampling-noise transparency!)
    dc_dK_reps = []
    dP4_dK_reps = []
    rho_7x7_reps = []
    rho_4x4_hh_reps = []
    L00_reps = []
    for rep in range(n_reps):
        dc_r = np.zeros((7, 7), dtype=np.float64)
        dp_r = np.zeros((4, 7), dtype=np.float64)
        for g_idx in range(7):
            step_k = sym_groups[g_idx][2]
            cp, pp = out_map[(g_idx, +1, rep)]
            cm, pm = out_map[(g_idx, -1, rep)]
            dc_r[:, g_idx] = (cp - cm) / (2.0 * step_k)
            dp_r[:, g_idx] = (pp - pm) / (2.0 * step_k)
        L_r = diag_fac[:, None] * dc_r
        dc_dK_reps.append(dc_r)
        dP4_dK_reps.append(dp_r)
        rho_7x7_reps.append(float(np.max(np.abs(np.linalg.eigvals(L_r)))))
        rho_4x4_hh_reps.append(float(np.max(np.abs(np.linalg.eigvals(L_r[:4, :4])))))
        L00_reps.append(float(L_r[0, 0]))

    dc_dK_7x7 = np.mean(dc_dK_reps, axis=0)
    dP4_dK_4x7 = np.mean(dP4_dK_reps, axis=0)
    L_mat_7x7 = diag_fac[:, None] * dc_dK_7x7
    L_mat_4x4_hh = L_mat_7x7[:4, :4]

    eigs_7x7 = np.linalg.eigvals(L_mat_7x7)
    rho_L_7x7 = float(np.max(np.abs(eigs_7x7)))
    rho_L_4x4_hh = float(np.max(np.abs(np.linalg.eigvals(L_mat_4x4_hh))))

    # Jackknife SE on spectral radius from leave-one-replicate-out mean Jacobians (eliminates upward eigenvalue bias!)
    jk_rhos_7x7 = []
    jk_rhos_4x4 = []
    if n_reps >= 2:
        for drop in range(n_reps):
            dc_loo = np.mean([dc_dK_reps[r] for r in range(n_reps) if r != drop], axis=0)
            L_loo = diag_fac[:, None] * dc_loo
            jk_rhos_7x7.append(float(np.max(np.abs(np.linalg.eigvals(L_loo)))))
            jk_rhos_4x4.append(float(np.max(np.abs(np.linalg.eigvals(L_loo[:4, :4])))))
        jk_arr7 = np.asarray(jk_rhos_7x7, dtype=np.float64)
        jk_arr4 = np.asarray(jk_rhos_4x4, dtype=np.float64)
        rho_7x7_jk_se = float(math.sqrt(((n_reps - 1) / n_reps) * float(np.sum((jk_arr7 - np.mean(jk_arr7)) ** 2))))
        rho_4x4_jk_se = float(math.sqrt(((n_reps - 1) / n_reps) * float(np.sum((jk_arr4 - np.mean(jk_arr4)) ** 2))))
    else:
        rho_7x7_jk_se, rho_4x4_jk_se = 0.0, 0.0

    # Exact coupled 7D linear-response prediction under uniform horizontal source e_h = [1,1,1,1,0,0,0]
    # Exact bulk multiplicity weights on slices {1,5}, {2,4}, {3} are [2, 2, 1] / 5!
    e_h7 = np.array([1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0], dtype=np.float64)
    w_bulk = np.array([2.0, 2.0, 1.0], dtype=np.float64) / 5.0
    y_u = dP4_dK_4x7 @ e_h7
    y_bulk = float(w_bulk @ y_u[1:])

    if rho_L_7x7 < 0.999:
        dK_7 = np.linalg.solve(np.eye(7) - L_mat_7x7, L_mat_7x7 @ e_h7)
        x_7 = y_u + dP4_dK_4x7 @ dK_7
        G_wall_pred_7x7 = float(x_7[0] / y_u[0]) if abs(y_u[0]) > 1e-12 else None
        G_bulk_pred_7x7 = float((w_bulk @ x_7[1:]) / y_bulk) if abs(y_bulk) > 1e-12 else None
    else:
        G_wall_pred_7x7, G_bulk_pred_7x7 = None, None

    e_h4 = np.ones(4, dtype=np.float64)
    dP4_hh = dP4_dK_4x7[:, :4]
    if rho_L_4x4_hh < 0.999:
        dK_4 = np.linalg.solve(np.eye(4) - L_mat_4x4_hh, L_mat_4x4_hh @ e_h4)
        x_4 = y_u + dP4_hh @ dK_4
        G_wall_pred_4x4_hh = float(x_4[0] / y_u[0]) if abs(y_u[0]) > 1e-12 else None
        G_bulk_pred_4x4_hh = float((w_bulk @ x_4[1:]) / y_bulk) if abs(y_bulk) > 1e-12 else None
    else:
        G_wall_pred_4x4_hh, G_bulk_pred_4x4_hh = None, None

    return {
        "xi_geom": xi_geom,
        "n_reps": n_reps,
        "coord_labels_7": ["h0_{0,6}", "h1_{1,5}", "h2_{2,4}", "h3_{3}", "v0_{0,5}", "v1_{1,4}", "v2_{2,3}"],
        "r_vec_7": r_vec.tolist(),
        "bulk_multiplicity_weights": w_bulk.tolist(),
        "K_sym_base_7": K_sym.tolist(),
        "diag_R_over_sK_7": diag_fac.tolist(),
        "dc_dK_7x7": dc_dK_7x7.tolist(),
        "dP4_dK_4x7": dP4_dK_4x7.tolist(),
        "L_mat_7x7": L_mat_7x7.tolist(),
        "L_mat_4x4_hh": L_mat_4x4_hh.tolist(),
        "max_abs_L_hv_vert_to_horiz": float(np.max(np.abs(L_mat_7x7[:4, 4:]))),
        "max_abs_L_vh_horiz_to_vert": float(np.max(np.abs(L_mat_7x7[4:, :4]))),
        "max_abs_L_vv_vert_to_vert": float(np.max(np.abs(L_mat_7x7[4:, 4:]))),
        "spectral_radius_rho_L_7x7": rho_L_7x7,
        "spectral_radius_rho_L_7x7_jk_se": rho_7x7_jk_se,
        "spectral_radius_rho_L_4x4_hh": rho_L_4x4_hh,
        "spectral_radius_rho_L_4x4_hh_jk_se": rho_4x4_jk_se,
        "L_wall_diag_00": float(L_mat_7x7[0, 0]),
        "L_wall_diag_00_se": float(np.std(L00_reps, ddof=1) / math.sqrt(n_reps)) if n_reps > 1 else 0.0,
        "G_wall_pred_small_signal_7x7": G_wall_pred_7x7,
        "G_bulk_pred_small_signal_7x7": G_bulk_pred_7x7,
        "G_wall_pred_small_signal_4x4_hh": G_wall_pred_4x4_hh,
        "G_bulk_pred_small_signal_4x4_hh": G_bulk_pred_4x4_hh,
        "replicate_diagnostics": {
            "rho_7x7_per_rep": rho_7x7_reps,
            "rho_4x4_hh_per_rep": rho_4x4_hh_reps,
            "L00_per_rep": L00_reps,
            "dc_dK_7x7_per_rep": [m.tolist() for m in dc_dK_reps],
        },
    }


def _run_paired_seed_block(args):
    """
    Runs ONE complete shared-baseline paired seed block:
      1. 72-epoch living equilibration baseline (saving exact U4, VA, VB, Kh, Kv)
      2. L_0 (living null, 40 ep) & F_0 (profile-matched frozen null, 40 ep)
      3. For EVERY signed amplitude h in amps: L_h (40 ep) & F_h (40 ep) from exact cloned baseline!
    """
    clr, xi_geom, block_idx, seed_base, amps = args
    n_base = 72
    n_cont = 40

    base = run_su4_slab_trajectory(
        clr=clr, tag=f"P3_xi{xi_geom}_b{block_idx}_base", L=3, N5=7, xi_geom=xi_geom,
        mode="living", n_epochs=n_base, seed_base=seed_base, kappa_W=0.0, ext_db_h=0.0,
        cold_start=True, return_state=True,
    )
    st = base.pop("_state")
    common_seed = seed_base + 50000

    L0 = run_su4_slab_trajectory(
        clr=clr, tag=f"P3_xi{xi_geom}_b{block_idx}_L0", L=3, N5=7, xi_geom=xi_geom,
        mode="living", n_epochs=n_cont, seed_base=common_seed, kappa_W=0.0, ext_db_h=0.0,
        init_Kh=st["Kh"], init_Kv=st["Kv"], init_U4=st["U4"], init_VA=st["VA"], init_VB=st["VB"],
    )
    F0 = run_su4_slab_trajectory(
        clr=clr, tag=f"P3_xi{xi_geom}_b{block_idx}_F0", L=3, N5=7, xi_geom=xi_geom,
        mode="frozen_profile", n_epochs=n_cont, seed_base=common_seed, kappa_W=0.0, ext_db_h=0.0,
        init_Kh=st["Kh"], init_Kv=st["Kv"], init_U4=st["U4"], init_VA=st["VA"], init_VB=st["VB"],
    )

    by_amp = {}
    all_sweeps_ok = (
        L0["total_heatbath_sweeps"] == F0["total_heatbath_sweeps"]
        and L0["total_meas_sweeps"] == F0["total_meas_sweeps"]
    )
    for h in amps:
        Lh = run_su4_slab_trajectory(
            clr=clr, tag=f"P3_xi{xi_geom}_b{block_idx}_Lh{h:+.4f}", L=3, N5=7, xi_geom=xi_geom,
            mode="living", n_epochs=n_cont, seed_base=common_seed, kappa_W=0.0, ext_db_h=float(h),
            init_Kh=st["Kh"], init_Kv=st["Kv"], init_U4=st["U4"], init_VA=st["VA"], init_VB=st["VB"],
        )
        Fh = run_su4_slab_trajectory(
            clr=clr, tag=f"P3_xi{xi_geom}_b{block_idx}_Fh{h:+.4f}", L=3, N5=7, xi_geom=xi_geom,
            mode="frozen_profile", n_epochs=n_cont, seed_base=common_seed, kappa_W=0.0, ext_db_h=float(h),
            init_Kh=st["Kh"], init_Kv=st["Kv"], init_U4=st["U4"], init_VA=st["VA"], init_VB=st["VB"],
        )
        sw_ok = (
            Lh["total_heatbath_sweeps"] == Fh["total_heatbath_sweeps"] == L0["total_heatbath_sweeps"]
            and Lh["total_meas_sweeps"] == Fh["total_meas_sweeps"] == L0["total_meas_sweeps"]
        )
        all_sweeps_ok = all_sweeps_ok and sw_ok
        by_amp[f"{h:+.4f}"] = {
            "h": float(h),
            "sweeps_exact_match_all4": sw_ok,
            "Lh_status": Lh["stationarity_status"],
            "L0_status": L0["stationarity_status"],
            "dP_wall_liv_adj": float(Lh["P_wall_last16"] - L0["P_wall_last16"]),
            "dP_wall_frz_adj": float(Fh["P_wall_last16"] - F0["P_wall_last16"]),
            "dP_bulk_liv_adj": float(Lh["P_bulk_last16"] - L0["P_bulk_last16"]),
            "dP_bulk_frz_adj": float(Fh["P_bulk_last16"] - F0["P_bulk_last16"]),
            "dK_wall_liv_adj": float(Lh["K_wall_mean"] - L0["K_wall_mean"]),
            "dK_bulk_liv_adj": float(Lh["K_bulk_mean"] - L0["K_bulk_mean"]),
            "Lh_K_wall_final": float(Lh["K_wall_final"]),
            "L0_K_wall_final": float(L0["K_wall_final"]),
            "Lh_sweeps_hb": int(Lh["total_heatbath_sweeps"]),
            "Fh_sweeps_hb": int(Fh["total_heatbath_sweeps"]),
        }

    return {
        "xi_geom": xi_geom,
        "block_idx": block_idx,
        "seed_base": seed_base,
        "base_status": base["stationarity_status"],
        "base_K_wall_mean": base["K_wall_mean"],
        "base_P_wall_last16": base["P_wall_last16"],
        "L0_status": L0["stationarity_status"],
        "L0_sweeps_hb": int(L0["total_heatbath_sweeps"]),
        "F0_sweeps_hb": int(F0["total_heatbath_sweeps"]),
        "all_sweeps_exact_match": all_sweeps_ok,
        "by_amplitude": by_amp,
        "_base_state": st if block_idx == 0 else None,
    }


def _summarize_xi_blocks(xi_geom: float, blocks: list[dict], amps: list[float], uv_label: str) -> dict:
    by_amp_summary = {}
    for h in amps:
        hk = f"{h:+.4f}"
        rows = [b["by_amplitude"][hk] for b in blocks]
        status_counts: dict[str, int] = {}
        for r in rows:
            st = r["Lh_status"]
            status_counts[st] = status_counts.get(st, 0) + 1
        xw = np.array([r["dP_wall_liv_adj"] for r in rows], dtype=np.float64)
        yw = np.array([r["dP_wall_frz_adj"] for r in rows], dtype=np.float64)
        xb = np.array([r["dP_bulk_liv_adj"] for r in rows], dtype=np.float64)
        yb = np.array([r["dP_bulk_frz_adj"] for r in rows], dtype=np.float64)
        dkw = np.array([r["dK_wall_liv_adj"] for r in rows], dtype=np.float64)
        st_w = _paired_ratio_delta_stats(xw, yw)
        st_b = _paired_ratio_delta_stats(xb, yb)

        # Also report smooth-branch (non-collapsed, non-wall-lost) subset separately if any branch peeled/collapsed!
        smooth_rows = [r for r in rows if r["Lh_status"] in ("stationary_alive", "alive_drifting")]
        n_smooth = len(smooth_rows)
        if 0 < n_smooth < len(rows):
            st_w_smooth = _paired_ratio_delta_stats(
                np.array([r["dP_wall_liv_adj"] for r in smooth_rows]),
                np.array([r["dP_wall_frz_adj"] for r in smooth_rows]),
            )
        else:
            st_w_smooth = None

        # Strict stationary-baseline-only sensitivity check
        stat_base_rows = [b["by_amplitude"][hk] for b in blocks if b["base_status"] == "stationary_alive"]
        if len(stat_base_rows) >= 2:
            st_w_stat_base = _paired_ratio_delta_stats(
                np.array([r["dP_wall_liv_adj"] for r in stat_base_rows]),
                np.array([r["dP_wall_frz_adj"] for r in stat_base_rows]),
            )
        else:
            st_w_stat_base = None

        by_amp_summary[hk] = {
            "h": float(h),
            "n_blocks": len(rows),
            "status_counts_Lh": status_counts,
            "n_smooth_alive": n_smooth,
            "dK_wall_liv_adj_mean": float(np.mean(dkw)),
            "dK_wall_liv_adj_se": float(np.std(dkw, ddof=1) / math.sqrt(len(dkw))),
            "wall_all_blocks": {k: v for k, v in st_w.items() if k != "influence_vec"},
            "bulk_all_blocks": {k: v for k, v in st_b.items() if k != "influence_vec"},
            "wall_smooth_subset_if_partial_loss": (
                {k: v for k, v in st_w_smooth.items() if k != "influence_vec"} if st_w_smooth else None
            ),
            "wall_strict_stationary_base_sensitivity": (
                {k: v for k, v in st_w_stat_base.items() if k != "influence_vec"} if st_w_stat_base else None
            ),
            "frozen_expected_sign_ok": bool((st_w["mean_y"] > 0) if h > 0 else (st_w["mean_y"] < 0)),
        }

    # Paired contrasts within this xi_geom
    contrasts = {}
    def _vecs(h_val):
        hk = f"{h_val:+.4f}"
        xw = np.array([b["by_amplitude"][hk]["dP_wall_liv_adj"] for b in blocks], dtype=np.float64)
        yw = np.array([b["by_amplitude"][hk]["dP_wall_frz_adj"] for b in blocks], dtype=np.float64)
        return xw, yw

    for h_mag in (0.075, 0.0375):
        if (+h_mag in amps) and (-h_mag in amps):
            xm, ym = _vecs(-h_mag)
            xp, yp = _vecs(+h_mag)
            c = _paired_ratio_diff_test(xm, ym, xp, yp)
            c["frozen_symmetry_neg_over_pos"] = float((-np.mean(ym)) / np.mean(yp))
            c["living_asymmetry_neg_over_pos"] = float((-np.mean(xm)) / np.mean(xp))
            contrasts[f"signed_asymmetry_G_minus_{h_mag}_minus_G_plus_{h_mag}"] = c

    if (+0.0375 in amps) and (+0.075 in amps):
        x1, y1 = _vecs(+0.0375)
        x2, y2 = _vecs(+0.075)
        contrasts["positive_compression_G_0p0375_minus_G_0p075"] = _paired_ratio_diff_test(x1, y1, x2, y2)
    if (+0.075 in amps) and (+0.15 in amps):
        x1, y1 = _vecs(+0.075)
        x2, y2 = _vecs(+0.15)
        contrasts["positive_compression_G_0p075_minus_G_0p15"] = _paired_ratio_diff_test(x1, y1, x2, y2)

    # Small-signal linear extrapolation G(0) = 0.5 * (G(-h_min) + G(+h_min))
    h_min = 0.0375 if (+0.0375 in amps and -0.0375 in amps) else 0.075
    g_m = by_amp_summary[f"{-h_min:+.4f}"]["wall_all_blocks"]["G"]
    g_p = by_amp_summary[f"{+h_min:+.4f}"]["wall_all_blocks"]["G"]
    g0_extrap = 0.5 * (g_m + g_p) if (g_m is not None and g_p is not None) else None

    return {
        "xi_geom": xi_geom,
        "uv_cutoff_status": uv_label,
        "n_blocks": len(blocks),
        "n_base_stationary_alive": int(sum(1 for b in blocks if b["base_status"] == "stationary_alive")),
        "all_sweeps_exact_match": bool(all(b["all_sweeps_exact_match"] for b in blocks)),
        "by_amplitude": by_amp_summary,
        "paired_contrasts": contrasts,
        "small_signal_G0_midpoint_extrap": g0_extrap,
        "blocks": blocks,
    }


def run_part_b2_signed_living_gain(clr: exp100b.MultiGroupCLRSolver) -> dict:
    t0 = time.perf_counter()
    amps_full5 = [-0.075, -0.0375, +0.0375, +0.075, +0.15]
    amps_xi7 = [-0.075, +0.075]
    amps_xi8 = [-0.075, +0.075, +0.15]

    all_jobs = []
    # 8 paired blocks at xi=6.5 (near-cliff, in-criterion)
    for bi in range(8):
        all_jobs.append((clr, 6.5, bi, 210000 + bi * 1000, amps_full5))
    # 5 paired blocks at xi=7.0 (mid-cliff, in-criterion)
    for bi in range(5):
        all_jobs.append((clr, 7.0, bi, 220000 + bi * 1000, amps_xi7))
    # 8 paired blocks at xi=8.0 (far-from-cliff, explicitly labeled mechanism control outside xi<=N_5)
    for bi in range(8):
        all_jobs.append((clr, 8.0, bi, 230000 + bi * 1000, amps_xi8))

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        raw_blocks = list(ex.map(_run_paired_seed_block, all_jobs))

    blocks_65 = [b for b in raw_blocks if b["xi_geom"] == 6.5]
    blocks_70 = [b for b in raw_blocks if b["xi_geom"] == 7.0]
    blocks_80 = [b for b in raw_blocks if b["xi_geom"] == 8.0]

    # Measure local frozen susceptibility matrix & collective loop matrix L at xi=6.5, 7.0, 8.0
    st_65 = blocks_65[0].pop("_base_state")
    st_70 = blocks_70[0].pop("_base_state")
    st_80 = blocks_80[0].pop("_base_state")
    for b in raw_blocks:
        b.pop("_base_state", None)

    loop_65 = _measure_collective_loop_matrix(clr, 6.5, st_65, seed0=240000)
    loop_70 = _measure_collective_loop_matrix(clr, 7.0, st_70, seed0=250000)
    loop_80 = _measure_collective_loop_matrix(clr, 8.0, st_80, seed0=260000)

    sum_65 = _summarize_xi_blocks(6.5, blocks_65, amps_full5, "in_criterion_xi_le_N5_near_cliff")
    sum_70 = _summarize_xi_blocks(7.0, blocks_70, amps_xi7, "in_criterion_xi_le_N5_mid")
    sum_80 = _summarize_xi_blocks(8.0, blocks_80, amps_xi8, "mechanism_control_outside_xi_le_N5_far_from_cliff")

    # Fixed-group cliff-proximity contrasts: G(xi=6.5) vs G(xi=8.0) at matched amplitudes {-0.075, +0.075, +0.15}
    proximity_contrasts = {}
    for h in (-0.075, +0.075, +0.15):
        hk = f"{h:+.4f}"
        proximity_contrasts[f"xi6p5_minus_xi8p0_at_h{hk}"] = _unpaired_ratio_diff_test(
            sum_65["by_amplitude"][hk]["wall_all_blocks"],
            sum_80["by_amplitude"][hk]["wall_all_blocks"],
        )

    def _holm_adjust(p_pairs):
        sorted_p = sorted(p_pairs, key=lambda kv: kv[1])
        m = len(sorted_p)
        tbl = {}
        running_max = 0.0
        for rank, (name, p_raw) in enumerate(sorted_p):
            p_adj = min(1.0, max(running_max, p_raw * (m - rank)))
            running_max = p_adj
            tbl[name] = {"p_raw_one_sided": float(p_raw), "p_holm_adjusted": float(p_adj), "pass_0p05": bool(p_adj < 0.05)}
        return tbl

    # Holm-Bonferroni multiplicity correction across the 5 primary confirmatory directional contrasts (normal + small-sample t sensitivity!)
    primary_pvals_norm = [
        ("xi6p5_signed_asym_0p075", sum_65["paired_contrasts"]["signed_asymmetry_G_minus_0.075_minus_G_plus_0.075"]["p_one_sided_norm"]),
        ("xi6p5_signed_asym_0p0375", sum_65["paired_contrasts"]["signed_asymmetry_G_minus_0.0375_minus_G_plus_0.0375"]["p_one_sided_norm"]),
        ("xi6p5_pos_comp_0p075_vs_0p15", sum_65["paired_contrasts"]["positive_compression_G_0p075_minus_G_0p15"]["p_one_sided_norm"]),
        ("xi6p5_vs_xi8p0_at_plus_0p075", proximity_contrasts["xi6p5_minus_xi8p0_at_h+0.0750"]["p_one_sided_norm"]),
        ("xi6p5_vs_xi8p0_at_minus_0p075", proximity_contrasts["xi6p5_minus_xi8p0_at_h-0.0750"]["p_one_sided_norm"]),
    ]
    primary_pvals_t = [
        ("xi6p5_signed_asym_0p075", sum_65["paired_contrasts"]["signed_asymmetry_G_minus_0.075_minus_G_plus_0.075"]["p_one_sided_student_t"]),
        ("xi6p5_signed_asym_0p0375", sum_65["paired_contrasts"]["signed_asymmetry_G_minus_0.0375_minus_G_plus_0.0375"]["p_one_sided_student_t"]),
        ("xi6p5_pos_comp_0p075_vs_0p15", sum_65["paired_contrasts"]["positive_compression_G_0p075_minus_G_0p15"]["p_one_sided_student_t"]),
        ("xi6p5_vs_xi8p0_at_plus_0p075", proximity_contrasts["xi6p5_minus_xi8p0_at_h+0.0750"]["p_one_sided_welch_t"]),
        ("xi6p5_vs_xi8p0_at_minus_0p075", proximity_contrasts["xi6p5_minus_xi8p0_at_h-0.0750"]["p_one_sided_welch_t"]),
    ]
    holm_table = _holm_adjust(primary_pvals_norm)
    holm_table_t = _holm_adjust(primary_pvals_t)

    elapsed = time.perf_counter() - t0
    g65_m075 = sum_65["by_amplitude"]["-0.0750"]["wall_all_blocks"]
    g65_m037 = sum_65["by_amplitude"]["-0.0375"]["wall_all_blocks"]
    g65_p037 = sum_65["by_amplitude"]["+0.0375"]["wall_all_blocks"]
    g65_p075 = sum_65["by_amplitude"]["+0.0750"]["wall_all_blocks"]
    g65_p150 = sum_65["by_amplitude"]["+0.1500"]["wall_all_blocks"]
    g80_m075 = sum_80["by_amplitude"]["-0.0750"]["wall_all_blocks"]
    g80_p075 = sum_80["by_amplitude"]["+0.0750"]["wall_all_blocks"]
    print(
        f"[B2] done in {elapsed:.1f}s | SU(4) xi=6.5 wall G(h): "
        f"-0.075={g65_m075['G']:.3f}±{g65_m075['G_se']:.3f}, -0.0375={g65_m037['G']:.3f}±{g65_m037['G_se']:.3f}, "
        f"+0.0375={g65_p037['G']:.3f}±{g65_p037['G_se']:.3f}, +0.075={g65_p075['G']:.3f}±{g65_p075['G_se']:.3f}, "
        f"+0.15={g65_p150['G']:.3f}±{g65_p150['G_se']:.3f}\n"
        f"     SU(4) xi=8.0 wall G(h): -0.075={g80_m075['G']:.3f}±{g80_m075['G_se']:.3f}, "
        f"+0.075={g80_p075['G']:.3f}±{g80_p075['G_se']:.3f} | "
        f"rho(L_7x7): xi6.5={loop_65['spectral_radius_rho_L_7x7']:.3f}±{loop_65['spectral_radius_rho_L_7x7_jk_se']:.3f} (Gpred={loop_65['G_wall_pred_small_signal_7x7']:.3f}), "
        f"xi7.0={loop_70['spectral_radius_rho_L_7x7']:.3f}±{loop_70['spectral_radius_rho_L_7x7_jk_se']:.3f} (Gpred={loop_70['G_wall_pred_small_signal_7x7']:.3f}), "
        f"xi8.0={loop_80['spectral_radius_rho_L_7x7']:.3f}±{loop_80['spectral_radius_rho_L_7x7_jk_se']:.3f} (Gpred={loop_80['G_wall_pred_small_signal_7x7']:.3f})",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "by_xi": {"xi_6.5": sum_65, "xi_7.0": sum_70, "xi_8.0": sum_80},
        "collective_loop_matrix_L": {"xi_6.5": loop_65, "xi_7.0": loop_70, "xi_8.0": loop_80},
        "fixed_group_proximity_contrasts": proximity_contrasts,
        "holm_bonferroni_primary_contrasts": holm_table,
        "holm_bonferroni_small_sample_t_sensitivity": holm_table_t,
    }


# ==============================================================================
# FIGURE 119 — 4-PANEL PUBLICATION SUMMARY OF EXP-LP-102B
# ==============================================================================

def make_figure_119(b1: dict, b2: dict) -> str:
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=160)
    fig.patch.set_facecolor("#0f172a")
    for ax in axes.ravel():
        ax.set_facecolor("#1e293b")
        ax.tick_params(colors="#e2e8f0", labelsize=9)
        for sp_ax in ax.spines.values():
            sp_ax.set_color("#475569")

    # Panel 1: 4D L=4 Monotone Calibration Curves (P_0 & P_0^flow) + 5D Living Extraction
    ax = axes[0, 0]
    cal = b1["four_dim_L4_calibration_cold"]
    A_g = [r["A_4D_lat_bare"] for r in cal]
    P0_g = [r["P0_mean"] for r in cal]
    Pf_g = [r["P0_flow_t0p04_mean"] for r in cal]
    ax.plot(A_g, P0_g, "-o", color="#38bdf8", lw=2.0, ms=5, label="4D L=4 Hexagon $P_0(A)$")
    ax.plot(A_g, Pf_g, "-s", color="#10b981", lw=2.0, ms=5, label="4D L=4 Wilson Flow $P_0^{\\rm flow}(t=0.04)$")
    pg_c = b1["five_dim_L4_runs"]["L4_5D_SU4_N7_xi6_Liv_PureGauge_Cold"]
    A_p0 = pg_c["nonpert_calibration"]["from_P0_hex"]["A_eq_4D_lat"]
    A_pf = pg_c["nonpert_calibration"]["from_P0_flow_t0p04"]["A_eq_4D_lat"]
    ax.scatter([A_p0], [pg_c["zeromode"]["P0_mean"]], s=95, color="#f59e0b", zorder=6, label=f"5D Liv PG $P_0$: $A_{{\\rm eq}}={A_p0:.1f}$")
    ax.scatter([A_pf], [pg_c["zeromode"]["P0_flow_t0p04_mean"]], s=95, marker="D", color="#f472b6", zorder=6, label=f"5D Liv PG Flow: $A_{{\\rm eq}}={A_pf:.1f}$")
    ax.set_xlabel("Equivalent 4D Lattice Bare Coupling $A_{\\rm eq}^{4D\\,lat}$", color="#e2e8f0", fontsize=9.5)
    ax.set_ylabel("Gauge-Invariant Plaquette Observable", color="#e2e8f0", fontsize=9.5)
    ax.set_title("B1: L=4 Non-Perturbative 4D Calibration vs 5D Zero Mode", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=7.6, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0", loc="lower right")

    # Panel 2: Head-to-Head A_MSbar Comparison (102A 1-Loop vs 102B Non-Perturbative vs Old 100B)
    ax = axes[0, 1]
    ref = b1["reference_102A_1loop_comparison"]
    unq_c = b1["five_dim_L4_runs"]["L4_5D_SU4_N7_xi6_Liv_Unq_kw0p12_Cold"]
    names = ["102A Exact\n1-Loop PG", "102B Non-Pert\nP₀ (PG)", "102B Non-Pert\nFlow (PG)", "102B Non-Pert\nFlow (Unq)", "Old 100B\n5D MF", "Old 100B\n+2.17 KK"]
    vals = [
        ref["A_MSbar_102A_pure_gauge_1loop"],
        pg_c["nonpert_calibration"]["A_MSbar_4D_conv_from_P0"],
        pg_c["nonpert_calibration"]["A_MSbar_4D_conv_from_P0_flow"],
        unq_c["nonpert_calibration"]["A_MSbar_4D_conv_from_P0_flow"],
        ref["old_100B_A_MF_5D_boosted"],
        ref["old_100B_A_ref_plus_KK"],
    ]
    errs = [
        0.0,
        pg_c["nonpert_calibration"]["from_P0_hex"]["se_total"],
        pg_c["nonpert_calibration"]["from_P0_flow_t0p04"]["se_total"],
        unq_c["nonpert_calibration"]["from_P0_flow_t0p04"]["se_total"],
        0.0, 0.0,
    ]
    cols = ["#38bdf8", "#10b981", "#22c55e", "#a78bfa", "#f59e0b", "#ef4444"]
    xp = np.arange(len(names))
    ax.bar(xp, vals, yerr=errs, capsize=4, color=cols, alpha=0.88, ecolor="#f8fafc")
    ax.axhline(ref["A_MSbar_102A_pure_gauge_1loop"], color="#38bdf8", ls="--", lw=1.1, alpha=0.8)
    ax.set_xticks(xp)
    ax.set_xticklabels(names, color="#e2e8f0", fontsize=7.8)
    ax.set_ylabel("$A_{\\overline{\\rm MS}}(1/a_{\\rm eff})$", color="#e2e8f0", fontsize=9.5)
    ax.set_title("B1: Perturbative 1-Loop vs Non-Perturbative L=4 Anchor", color="#f8fafc", fontsize=10.5, fontweight="bold")
    for i, v in enumerate(vals):
        ax.text(i, v + errs[i] + 0.6, f"{v:.2f}", ha="center", color="#f8fafc", fontsize=8.2, fontweight="bold")

    # Panel 3: Signed Multi-Amplitude Living Susceptibility Curve G(h) at xi=6.5 vs xi=8.0
    ax = axes[1, 0]
    for xi_k, lbl, col, mk in [
        ("xi_6.5", "SU(4) ξ=6.5 (near cliff, n=8)", "#10b981", "o"),
        ("xi_7.0", "SU(4) ξ=7.0 (mid, n=5)", "#f59e0b", "^"),
        ("xi_8.0", "SU(4) ξ=8.0 (far control, n=8)", "#38bdf8", "s"),
    ]:
        bx = b2["by_xi"][xi_k]["by_amplitude"]
        hs = sorted([v["h"] for v in bx.values()])
        gs = [bx[f"{h:+.4f}"]["wall_all_blocks"]["G"] for h in hs]
        es = [bx[f"{h:+.4f}"]["wall_all_blocks"]["G_se"] for h in hs]
        ax.errorbar(hs, gs, yerr=es, fmt=f"-{mk}", color=col, lw=2.0, ms=6, capsize=4, label=lbl)
    ax.axhline(1.0, color="#94a3b8", ls="--", lw=1.2, label="Profile-Matched Frozen (1.000)")
    ax.axvline(0.0, color="#64748b", ls=":", lw=1.0)
    ax.set_xlabel("Signed Horizontal Source Perturbation $h$", color="#e2e8f0", fontsize=9.5)
    ax.set_ylabel("Control-Adjusted Living Wall Gain $G_{\\rm wall}(h)$", color="#e2e8f0", fontsize=9.5)
    ax.set_title("B2: Signed Multi-Amplitude Living Gain $G_{\\rm wall}(h)$ & Cliff Proximity", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=7.6, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0", loc="upper right")

    # Panel 4: Complete Coupled 7x7 Collective Loop Matrix rho(L_7x7) & Small-Signal Prediction vs Observed G(0)
    ax = axes[1, 1]
    xis = [6.5, 7.0, 8.0]
    x_i = np.arange(3)
    g_obs = [b2["by_xi"][f"xi_{x}"]["small_signal_G0_midpoint_extrap"] for x in xis]
    g_pred = [b2["collective_loop_matrix_L"][f"xi_{x}"]["G_wall_pred_small_signal_7x7"] for x in xis]
    rhos = [b2["collective_loop_matrix_L"][f"xi_{x}"]["spectral_radius_rho_L_7x7"] for x in xis]
    rhos_se = [b2["collective_loop_matrix_L"][f"xi_{x}"]["spectral_radius_rho_L_7x7_jk_se"] for x in xis]
    ax.bar(x_i - 0.18, g_obs, width=0.34, color="#10b981", label="Observed $G_{\\rm wall}(h\\to 0)$ midpoint")
    ax.bar(x_i + 0.18, g_pred, width=0.34, color="#38bdf8", label="Predicted $[(I-\\mathcal{L}_{7\\times 7})^{-1}]$ (coupled $K_h,K_v$)")
    ax.axhline(1.0, color="#94a3b8", ls="--", lw=1.0)
    ax2 = ax.twinx()
    ax2.errorbar(x_i, rhos, yerr=rhos_se, fmt="-D", color="#f59e0b", lw=2.0, ms=7, capsize=4, label="Coupled $\\rho(\\mathcal{L}_{7\\times 7}) \\pm {\\rm SE}$")
    ax2.set_ylabel("Coupled Spectral Radius $\\rho(\\mathcal{L}_{7\\times 7})$", color="#f59e0b", fontsize=9.5)
    ax2.tick_params(colors="#f59e0b", labelsize=8.5)
    ax.set_xticks(x_i)
    ax.set_xticklabels([f"ξ = {x}\n({'near cliff' if x==6.5 else ('mid' if x==7.0 else 'far ctrl')})" for x in xis], color="#e2e8f0", fontsize=8.5)
    ax.set_ylabel("Small-Signal Living Amplification $G(0)$", color="#e2e8f0", fontsize=9.5)
    ax.set_title("B2: Fixed-Group Cliff Proximity & Coupled $7\\times 7$ Loop Matrix $\\mathcal{L}$", color="#f8fafc", fontsize=10.5, fontweight="bold")
    l1, lb1 = ax.get_legend_handles_labels()
    l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, loc="upper right", fontsize=7.5, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0")

    fig.suptitle("EXP-LP-102B — Non-Perturbative L=4 Zero-Mode Calibration & Signed Living Susceptibility", color="#f8fafc", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(OUT_FIG, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)
    return sha256_file(OUT_FIG)


def main() -> None:
    global _C99_LIB
    t0 = time.perf_counter()
    head, dirty = git_info()

    with LOCKED_071D_PATH.open() as f:
        d071d = json.load(f)
    with LOCKED_100B_PATH.open() as f:
        d100b = json.load(f)
    with LOCKED_102A_PATH.open() as f:
        d102a = json.load(f)

    clr = exp100b.MultiGroupCLRSolver(exp075)
    tables_L3 = _build_a4_index_tables(3)
    tables_L4 = _build_a4_index_tables(4)

    with tempfile.TemporaryDirectory() as tmpdir:
        _C99_LIB = exp075.compile_c_engine(Path(tmpdir))
        b0 = run_part_b0_self_tests(tables_L3, tables_L4)
        if not b0["all_b0_tests_pass"]:
            raise RuntimeError(f"B0 self-tests failed: {b0}")
        b1 = run_part_b1_zeromode_calibration(clr, d071d, d102a, tables_L4)
        b2 = run_part_b2_signed_living_gain(clr)

    fig_sha = make_figure_119(b1, b2)

    # Gates (strict audit integrity vs honest physical outcomes separated!)
    pg_c = b1["five_dim_L4_runs"]["L4_5D_SU4_N7_xi6_Liv_PureGauge_Cold"]
    pg_h = b1["five_dim_L4_runs"]["L4_5D_SU4_N7_xi6_Liv_PureGauge_Hot"]
    s65 = b2["by_xi"]["xi_6.5"]
    s70 = b2["by_xi"]["xi_7.0"]
    s80 = b2["by_xi"]["xi_8.0"]

    all_b1_branch_zero = all(
        r["zeromode"]["total_branch_failures"] == 0 and r["zeromode"]["zref_0_vs_mid_max_err"] < 1e-12
        for r in b1["five_dim_L4_runs"].values()
    )
    all_b1_in_range = all(
        r["nonpert_calibration"]["from_P0_hex"]["in_monotone_range"]
        and r["nonpert_calibration"]["from_P0_flow_t0p04"]["in_monotone_range"]
        for r in b1["five_dim_L4_runs"].values()
        if "Uniform" not in r["tag"]
    )
    all_b2_sweeps_matched = bool(
        s65["all_sweeps_exact_match"] and s70["all_sweeps_exact_match"] and s80["all_sweeps_exact_match"]
    )
    all_b2_denoms_resolved = all(
        amp["frozen_expected_sign_ok"] and amp["wall_all_blocks"]["snr_y"] >= 5.0
        for s_xi in (s65, s70, s80)
        for amp in s_xi["by_amplitude"].values()
    )

    gates = {
        "B01_zeromode_gauge_inv_zref_flow_and_4d_1loop_pass": bool(b0["all_b0_tests_pass"]),
        "B02_4d_L4_calibration_P0_and_flow_strictly_monotone": bool(
            b1["cal_P0_strictly_monotone"] and b1["cal_P0_flow_strictly_monotone"]
        ),
        "B03_5d_L4_living_and_frozen_zeromode_well_conditioned_in_range": bool(
            all_b1_branch_zero and all_b1_in_range
            and pg_c["stationarity_status"] in ("stationary_alive", "alive_drifting")
            and pg_h["stationarity_status"] in ("stationary_alive", "alive_drifting")
        ),
        "B04_collective_loop_matrix_L7x7_coupled_finite_and_subcritical": bool(
            all(
                0.0 < b2["collective_loop_matrix_L"][k]["spectral_radius_rho_L_7x7"] < 1.0
                and 0.0 < b2["collective_loop_matrix_L"][k]["spectral_radius_rho_L_4x4_hh"] < 1.0
                for k in ("xi_6.5", "xi_7.0", "xi_8.0")
            )
        ),
        "B05_signed_multi_amplitude_all_frozen_denominators_high_snr": bool(all_b2_denoms_resolved),
        "B06_all_xi6p5_xi7p0_xi8p0_paired_ratios_finite_and_resolved": bool(
            all(
                amp["wall_all_blocks"]["G"] is not None
                and math.isfinite(amp["wall_all_blocks"]["G"])
                and amp["wall_all_blocks"]["G_se"] is not None
                and math.isfinite(amp["wall_all_blocks"]["G_se"])
                for s_xi in (s65, s70, s80)
                for amp in s_xi["by_amplitude"].values()
            )
        ),
        "B07_exact_matched_sweep_budgets_all_branches_and_controls": bool(all_b2_sweeps_matched),
        "B08_holm_bonferroni_and_stationary_sensitivity_complete": bool(
            len(b2["holm_bonferroni_primary_contrasts"]) == 5
        ),
    }
    all_pass = all(gates.values())

    # Honest physical outcomes (never forced into audit gates!)
    g65_m075 = s65["by_amplitude"]["-0.0750"]["wall_all_blocks"]["G"]
    g65_m037 = s65["by_amplitude"]["-0.0375"]["wall_all_blocks"]["G"]
    g65_p037 = s65["by_amplitude"]["+0.0375"]["wall_all_blocks"]["G"]
    g65_p075 = s65["by_amplitude"]["+0.0750"]["wall_all_blocks"]["G"]
    g65_p150 = s65["by_amplitude"]["+0.1500"]["wall_all_blocks"]["G"]
    g80_p075 = s80["by_amplitude"]["+0.0750"]["wall_all_blocks"]["G"]
    rho65 = b2["collective_loop_matrix_L"]["xi_6.5"]["spectral_radius_rho_L_7x7"]
    rho80 = b2["collective_loop_matrix_L"]["xi_8.0"]["spectral_radius_rho_L_7x7"]

    flow_pg_c = pg_c["nonpert_calibration"]["A_MSbar_4D_conv_from_P0_flow"]
    phys_outcomes = {
        "B1_pg_cold_and_hot_stationary_alive": bool(
            pg_c["stationarity_status"] == "stationary_alive" and pg_h["stationarity_status"] == "stationary_alive"
        ),
        "B1_nonpert_A_MSbar_P0_pg_cold": pg_c["nonpert_calibration"]["A_MSbar_4D_conv_from_P0"],
        "B1_nonpert_A_MSbar_flow_pg_cold": flow_pg_c,
        "B1_closer_to_102A_30p06_than_old_38p65": bool(
            flow_pg_c is not None
            and abs(flow_pg_c - 30.058420) < abs(flow_pg_c - 38.654054)
        ),
        "B2_all_gains_strictly_gt_1": bool(
            all(
                amp["wall_all_blocks"]["G"] > 1.0
                for s_xi in (s65, s70, s80)
                for amp in s_xi["by_amplitude"].values()
            )
        ),
        "B2_xi6p5_signed_asymmetry_G_minus_gt_G_plus_at_0p075": bool(g65_m075 > g65_p075),
        "B2_xi6p5_signed_asymmetry_G_minus_gt_G_plus_at_0p0375": bool(g65_m037 > g65_p037),
        "B2_xi6p5_positive_compression_0p0375_gt_0p075_gt_0p15": bool(g65_p037 > g65_p075 > g65_p150 > 1.0),
        "B2_fixed_group_proximity_xi6p5_gt_xi8p0_at_0p075": bool(g65_p075 > g80_p075),
        "B2_collective_rho_L7x7_near_cliff_gt_far_cliff": bool(rho65 > rho80),
        "B2_holm_sig_count_at_0p05_norm": int(sum(1 for v in b2["holm_bonferroni_primary_contrasts"].values() if v["pass_0p05"])),
        "B2_holm_sig_count_at_0p05_small_sample_t": int(sum(1 for v in b2["holm_bonferroni_small_sample_t_sensitivity"].values() if v["pass_0p05"])),
    }

    elapsed = time.perf_counter() - t0
    receipt = {
        "experiment": "EXP-LP-102B",
        "title": "Non-Perturbative L=4 Gauge-Covariant Zero-Mode Calibration & Signed Multi-Amplitude Fixed-Group Living Susceptibility",
        "lean_module": LEAN_MOD102_PATH.relative_to(REPO_ROOT).as_posix(),
        "lean_module_sha256": sha256_file(LEAN_MOD102_PATH),
        "script_relpath": SCRIPT_REL,
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": head,
        "git_worktree_dirty": dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D_PATH),
            "exp_lp100b_results.json": sha256_file(LOCKED_100B_PATH),
            "exp_lp102a_results.json": sha256_file(LOCKED_102A_PATH),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_pass else "AUDIT_FAIL",
            "physics_outcomes": phys_outcomes,
        },
        "gates": gates,
        "all_gates_passed": all_pass,
        "parts": {
            "b0_unit_self_tests": b0,
            "b1_L4_zeromode_and_wilson_flow_calibration": b1,
            "b2_signed_multi_amplitude_and_cliff_proximity": b2,
        },
        "figure_relpath": OUT_FIG.relative_to(REPO_ROOT).as_posix(),
        "figure_sha256": fig_sha,
    }

    OUT_JSON.write_text(json.dumps(receipt, indent=2) + "\n")
    out_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{out_sha}  {OUT_JSON.name}\n")

    print(
        f"EXP-LP-102B finished in {elapsed:.1f}s | git_head={head[:12]} dirty={dirty}\n"
        f"  audit_integrity={receipt['verdicts']['audit_integrity']} | all_gates_passed={all_pass} | sha256={out_sha}\n"
        f"  physics_outcomes={json.dumps(phys_outcomes)}"
    )
    for k, v in gates.items():
        print(f"    {k}: {'PASS' if v else 'FAIL'}")
    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()

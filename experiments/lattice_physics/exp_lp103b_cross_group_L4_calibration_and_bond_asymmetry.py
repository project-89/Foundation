#!/usr/bin/env python3
"""
EXP-LP-103B — Non-Perturbative L=4 Cross-Group & Cross-Thickness Open-Slab Calibration
(SU(4) N_5=8, Chiral d=4 Two-Field N_5=8, SU(2) N_5=4) & High-SNR Paired Living-Bond
Asymmetry + Non-Circular Compliance + Tangent-Linear Dynamical Ablation
======================================================================================

Strictly paired with Lean 4 Module 103
(`Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean`)
and `EXP-LP-103A`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked head-to-head
against exact-sweep-matched Profile-Matched Frozen (`dK/dt = 0`), Uniform Frozen (`dK/dt = 0`),
and Tangent-Linearized (`F'' = 0`, `dK/dt != 0`) controls under Directive #0 symmetric sweep budgets.

Parts:
  - B0: Exact cross-group (SU(2) & SU(4)) unit self-tests: Python vs C99 hexagon plaquette,
        random 5D gauge invariance of P_0 & P_0^{flow}, reference-slice independence (z_ref=0 vs 3),
        locked-4D recovery, exact SU(2) quaternionic polar projection M / sqrt(det M) with norm
        monitoring, RK3 Wilson-flow 4-step vs 8-step convergence at fixed t_flow=0.04 & monotonicity,
        and 4D A_4 L=4 SU(2) 1-loop equipartition 9(1 - 1/V)/(20 beta).
  - B1: Non-perturbative L=4 (V=256) open-slab matching verification across BOTH thickness and group:
          (1) SU(4) N_5=8, xi=6.0 (cutoff-eligible; Living PG Cold/Hot, Leading-Hopping kappa_W=0.12
              Cold, Profile-Frozen Cold, Uniform-Frozen Cold) calibrated on a 10-pt 4D A_4 SU(4) L=4
              ladder + 2 hot checks;
          (2) Genuine TWO-FIELD Chiral d=4 SU(2)_L x SU(2)_R N_5=8, xi=6.0 (cutoff-eligible, declared
              constitutive shared-bond hypothesis; two independent SU(2) gauge fields projected & flowed
              independently per block; Living PG Cold/Hot, Profile-Frozen Cold, Uniform-Frozen Cold)
              calibrated on a 12-pt 4D A_4 SU(2) L=4 ladder + 2 hot checks;
          (3) Native SU(2) N_5=4, xi=6.0 (explicitly labeled mechanism control outside xi <= N_5;
              Living PG Cold/Hot, Profile-Frozen Cold, Uniform-Frozen Cold).
        Directly tests the non-perturbative heavy shift A_eq,lat - A_bare against EXP-LP-103A's
        exact 1-loop T_open (zero circularity with shift_4D!) via joint ladder+5D bootstrap resampling,
        and directly extracts the electroweak-color gap (non-perturbative lattice calibration plus
        shared perturbative 1-loop 4D scheme conversion).
  - B2: Preregistered 12-block paired living-bond asymmetry & non-circular compliance audit at
        L=3, N_5=7, xi=6.5, h=+-0.075 (72 baseline + 40 continuation epochs, fixed 16-epoch primary
        tail + 24-epoch & stationary-only sensitivities, exact matched sweeps across all 9 cloned arms:
        Living {L_0, L_-, L_+}, Profile-Frozen {F_0, F_-, F_+}, and Curvature-Only Tangent-Linearized
        F_lin {T_0, T_-, T_+} with dK/dt = eta * R(K) * [c - F_lin(K)] retaining state-dependent
        mobility R(K) so ONLY constitutive curvature F''=0 is ablated).
        Strictly separates Primary H1 (direct paired living wall-bond asymmetry 2 K_0 - K_- - K_+ > 0)
        from Secondary H2 (non-circular measured compliance contrast M_- - M_+ > 0 using exact
        c_wall = (12 P_h_wall + P_v_wall)/13 with full shared-baseline ratio-of-means covariance),
        applying Holm-Bonferroni correction across {H1, H2} using Student-t_11 (exact for H1;
        asymptotic delta-method small-sample approximation for H2).
"""

from __future__ import annotations

import ctypes
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import t as scipy_t

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"

OUT_JSON = RESULTS_DIR / "exp_lp103b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp103b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig121_exp_lp103b_cross_group_L4_and_bond_asymmetry.png"

MOD103_LEAN = (
    REPO_ROOT
    / "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean"
)
LOCKED_071D = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"

MAX_WORKERS = min(8, os.cpu_count() or 4)
CG_SU4_A4 = math.pi * math.sqrt(5.0) / 2.0
CG_SU2_A4 = math.pi * math.sqrt(5.0)
CG_CHIRAL_A4 = math.pi * math.sqrt(5.0) / 2.0


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp075 = _load_module("exp075_103b", "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py")
exp100b = _load_module("exp100b_103b", "experiments/lattice_physics/exp_lp100b_living_uv_escape_hatch_audit.py")
exp102b = _load_module("exp102b_103b", "experiments/lattice_physics/exp_lp102b_zeromode_calibration_and_signed_living_gain.py")
RVH_ISO_A4 = float(exp102b.RVH_ISO_A4)  # exact 5^(3/4) = 3.343701524882110 (single source of truth!)

_TMPDIR = tempfile.TemporaryDirectory()
_C99_LIB = exp075.compile_c_engine(Path(_TMPDIR.name))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(REPO_ROOT), text=True).strip()
    st = subprocess.check_output(["git", "status", "--porcelain"], cwd=str(REPO_ROOT), text=True).strip()
    return head, (len(st) > 0)


# ==============================================================================
# GENERALIZED SU(N) (N in {2, 4}) ZERO-MODE PROJECTION & RK3 WILSON FLOW ON A_4
# ==============================================================================

def _sun_polar_project(M: np.ndarray, N: int) -> tuple[np.ndarray, dict[str, Any]]:
    """Exact polar SU(N) projection:
    - N == 2: exact quaternionic projection M / sqrt(det M) (since real linear comb. of SU(2)
              satisfies M^dag M = (det M) I), monitoring min sqrt(det M) against near-zero norms!
    - N == 4: exact LAPACK SVD polar projection with principal determinant phase branch.
    """
    orig = M.shape
    Mf = M.reshape(-1, N, N)
    if N == 2:
        # Check exact quaternionic norm sqrt(det M)
        det_m = np.real(Mf[:, 0, 0] * Mf[:, 1, 1] - Mf[:, 0, 1] * Mf[:, 1, 0])
        q_norm = np.sqrt(np.maximum(det_m, 0.0))
        U_su = Mf / np.maximum(q_norm, 1e-30)[:, None, None]
        unit_err = float(np.max(np.abs(U_su @ np.conj(np.swapaxes(U_su, -1, -2)) - np.eye(2)[None, :, :])))
        det_err = float(np.max(np.abs(np.linalg.det(U_su) - 1.0)))
        min_norm = float(np.min(q_norm))
        branch_failures = int(np.sum((det_m <= 1e-12) | (q_norm < 1e-4) | (np.abs(np.linalg.det(U_su) - 1.0) > 1e-11)))
        return U_su.reshape(orig), {
            "min_sv_or_qnorm": min_norm,
            "max_cond": 1.0,
            "max_det_err": det_err,
            "max_unit_err": unit_err,
            "branch_failures": branch_failures,
        }
    U_su4, st = exp102b._su4_polar_project(M)
    return U_su4, {
        "min_sv_or_qnorm": st["min_sv"],
        "max_cond": st["max_cond"],
        "max_det_err": st["max_det_err"],
        "max_unit_err": st["max_unit_err"],
        "branch_failures": st["branch_failures"],
    }


def project_5d_to_4d_zeromode_sun(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray,
    weights: np.ndarray, tables: dict, N5: int, N: int, z_ref: int = 0
) -> tuple[np.ndarray, dict[str, Any]]:
    V = tables["V"]
    nb_plus = tables["nb_plus"]
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, N, N)
    if N5 == 1:
        U_bar = U4[0].copy()
        det_err = float(np.max(np.abs(np.linalg.det(U_bar.reshape(-1, N, N)) - 1.0)))
        return U_bar, {"min_sv_or_qnorm": 1.0, "max_cond": 1.0, "max_det_err": det_err, "max_unit_err": det_err, "branch_failures": 0}
    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, N, N)
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, N, N)
    TA = np.zeros((N5, V, N, N), dtype=np.complex128)
    TB = np.zeros((N5, V, N, N), dtype=np.complex128)
    IN = np.eye(N, dtype=np.complex128)[None, :, :]
    TA[z_ref] = IN
    TB[z_ref] = IN
    for s in range(z_ref + 1, N5):
        TA[s] = TA[s - 1] @ VA[s - 1]
        TB[s] = TB[s - 1] @ VB[s - 1]
    for s in range(z_ref - 1, -1, -1):
        TA[s] = TA[s + 1] @ np.conj(np.swapaxes(VA[s], -1, -2))
        TB[s] = TB[s + 1] @ np.conj(np.swapaxes(VB[s], -1, -2))
    w_norm = np.asarray(weights, dtype=np.float64)
    w_norm = w_norm / float(np.sum(w_norm))
    M = np.zeros((V, 5, N, N), dtype=np.complex128)
    for s in range(N5):
        TB_nb_dag = np.conj(np.swapaxes(TB[s][nb_plus], -1, -2))
        M += w_norm[s] * (TA[s][:, None, :, :] @ U4[s] @ TB_nb_dag)
    return _sun_polar_project(M, N)


def a4_mean_hex_plaq_sun(U_links: np.ndarray, tables: dict, N: int) -> float:
    U_flat = U_links.reshape(-1, N, N)
    U_dag = np.conj(np.swapaxes(U_flat, -1, -2))
    h_idx, h_sgn = tables["hex_idx"], tables["hex_sgn"]
    acc = np.where((h_sgn[:, 0] > 0)[:, None, None], U_flat[h_idx[:, 0]], U_dag[h_idx[:, 0]])
    for k in range(1, 6):
        step = np.where((h_sgn[:, k] > 0)[:, None, None], U_flat[h_idx[:, k]], U_dag[h_idx[:, k]])
        acc = acc @ step
    return float(np.mean(np.real(np.trace(acc, axis1=-2, axis2=-1))) / float(N))


def _a4_staples_sun(U_links: np.ndarray, tables: dict, N: int) -> np.ndarray:
    U_flat = U_links.reshape(-1, N, N)
    U_dag = np.conj(np.swapaxes(U_flat, -1, -2))
    st_idx, st_sgn = tables["st_idx"], tables["st_sgn"]
    W = np.zeros_like(U_flat)
    for s_i in range(12):
        acc = np.where((st_sgn[:, s_i, 0] > 0)[:, None, None], U_flat[st_idx[:, s_i, 0]], U_dag[st_idx[:, s_i, 0]])
        for m in range(1, 5):
            Lm = np.where((st_sgn[:, s_i, m] > 0)[:, None, None], U_flat[st_idx[:, s_i, m]], U_dag[st_idx[:, s_i, m]])
            acc = acc @ Lm
        W += acc
    return W.reshape(U_links.shape)


def _sun_expm_batch(A: np.ndarray, N: int) -> np.ndarray:
    if N == 2:
        # Exact closed-form Rodrigues expm for traceless anti-Hermitian 2x2:
        # A = i (a1 sigma1 + a2 sigma2 + a3 sigma3) => A^2 = -r^2 I => exp(A) = cos(r) I + (sin r / r) A
        orig = A.shape
        Af = A.reshape(-1, 2, 2)
        # det(A) = r^2 >= 0 for traceless anti-Hermitian 2x2
        r2 = np.maximum(0.0, np.real(Af[:, 0, 0] * Af[:, 1, 1] - Af[:, 0, 1] * Af[:, 1, 0]))
        r = np.sqrt(r2)
        c = np.cos(r)
        s_over_r = np.where(r > 1e-7, np.sin(r) / np.where(r > 1e-7, r, 1.0), 1.0 - r2 / 6.0 + (r2 * r2) / 120.0)
        res = c[:, None, None] * np.eye(2, dtype=np.complex128)[None, :, :] + s_over_r[:, None, None] * Af
        return res.reshape(orig)
    return exp102b._su4_expm_batch(A)


def _a4_flow_force_Z_sun(U_links: np.ndarray, tables: dict, N: int) -> np.ndarray:
    W = _a4_staples_sun(U_links, tables, N)
    Omega = U_links @ W
    anti = 0.5 * (Omega - np.conj(np.swapaxes(Omega, -1, -2)))
    tr = np.trace(anti, axis1=-2, axis2=-1)
    return anti - (tr / float(N))[..., None, None] * np.eye(N, dtype=np.complex128)


def a4_wilson_flow_rk3_sun(
    U_links: np.ndarray, tables: dict, N: int, dt: float = 0.01, n_steps: int = 4
) -> tuple[float, list[float], float]:
    """Exact gauge-covariant Luscher 3rd-order RK3 4-diamond Wilson flow (t_flow = n_steps * dt = 0.04)."""
    U = U_links.copy()
    hist = [a4_mean_hex_plaq_sun(U, tables, N)]
    for _ in range(n_steps):
        Z0 = _a4_flow_force_Z_sun(U, tables, N)
        U1 = _sun_expm_batch(-0.25 * dt * Z0, N) @ U
        Z1 = _a4_flow_force_Z_sun(U1, tables, N)
        U2 = _sun_expm_batch(-(8.0 / 9.0) * dt * Z1 + (17.0 / 36.0) * dt * Z0, N) @ U1
        Z2 = _a4_flow_force_Z_sun(U2, tables, N)
        U = _sun_expm_batch(-(3.0 / 4.0) * dt * Z2 + (8.0 / 9.0) * dt * Z1 - (17.0 / 36.0) * dt * Z0, N) @ U2
        hist.append(a4_mean_hex_plaq_sun(U, tables, N))
    Uf = U.reshape(-1, N, N)
    unit_err = float(np.max(np.abs(Uf @ np.conj(np.swapaxes(Uf, -1, -2)) - np.eye(N)[None, :, :])))
    det_err = float(np.max(np.abs(np.linalg.det(Uf) - 1.0)))
    return hist[-1], hist, max(unit_err, det_err)


def _random_sun_batch(rng: np.random.Generator, shape: tuple[int, ...], N: int) -> np.ndarray:
    if N == 2:
        q = rng.normal(size=shape + (4,))
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        U = np.zeros(shape + (2, 2), dtype=np.complex128)
        U[..., 0, 0] = q[..., 0] + 1j * q[..., 3]
        U[..., 0, 1] = q[..., 2] + 1j * q[..., 1]
        U[..., 1, 0] = -q[..., 2] + 1j * q[..., 1]
        U[..., 1, 1] = q[..., 0] - 1j * q[..., 3]
        return U
    return exp102b._random_su4_batch(rng, shape)


def _apply_random_5d_gauge_transform_sun(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray, tables: dict, N5: int, N: int, seed: int
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    V, nb_plus = tables["V"], tables["nb_plus"]
    gA = _random_sun_batch(rng, (N5, V), N)
    gB = _random_sun_batch(rng, (N5, V), N)
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, N, N).copy()
    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, N, N).copy() if N5 > 1 else np.zeros(0, dtype=np.complex128)
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, N, N).copy() if N5 > 1 else np.zeros(0, dtype=np.complex128)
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


def _c99_step_sun(
    L: int, N5: int, N: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    dp = ctypes.POINTER(ctypes.c_double)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = bv if n_vert > 0 else np.zeros(1, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(2 * N * N, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(2 * N * N, dtype=np.float64)
    rc = _C99_LIB.run_5d_slab_mc_layered(
        int(L), int(N5), 0, 0, int(N),
        bh.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
    )
    if rc != 0:
        raise RuntimeError(f"C99 run_5d_slab_mc_layered failed rc={rc}")
    return np.mean(p4.reshape(n_meas, N5), axis=0), (
        np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0, dtype=np.float64)
    )


# ==============================================================================
# PART B0 — EXACT CROSS-GROUP (SU(2) & SU(4)) UNIT SELF-TESTS
# ==============================================================================

def run_part_b0_self_tests() -> dict[str, Any]:
    t0 = time.perf_counter()
    tab3 = exp102b._build_a4_index_tables(3)
    tab4 = exp102b._build_a4_index_tables(4)
    out_by_group = {}

    for gname, N in [("SU(2)", 2), ("SU(4)", 4)]:
        N5 = 4
        V3 = tab3["V"]
        msz = 2 * N * N
        U4 = np.zeros(N5 * V3 * 5 * msz, dtype=np.float64)
        VA = np.zeros((N5 - 1) * V3 * msz, dtype=np.float64)
        VB = np.zeros((N5 - 1) * V3 * msz, dtype=np.float64)
        bh = np.array([1.2, 1.8, 1.8, 1.2], dtype=np.float64)
        bv = np.full(N5 - 1, 20.0, dtype=np.float64)
        P4_c, _ = _c99_step_sun(3, N5, N, bh, bv, 10, 1, 1, 93001 + N, 1, U4, VA, VB)
        U4_c = U4.view(np.complex128).reshape(N5, V3, 5, N, N)
        py_vs_c99 = max(abs(a4_mean_hex_plaq_sun(U4_c[s], tab3, N) - float(P4_c[s])) for s in range(N5))

        Ubar_0, st0 = project_5d_to_4d_zeromode_sun(U4, VA, VB, bh, tab3, N5, N, z_ref=0)
        Ubar_3, _ = project_5d_to_4d_zeromode_sun(U4, VA, VB, bh, tab3, N5, N, z_ref=3)
        P0_0 = a4_mean_hex_plaq_sun(Ubar_0, tab3, N)
        P0_3 = a4_mean_hex_plaq_sun(Ubar_3, tab3, N)
        Pf_0_4st, hist_4st, ferr_4st = a4_wilson_flow_rk3_sun(Ubar_0, tab3, N, dt=0.01, n_steps=4)
        Pf_0_8st, _, _ = a4_wilson_flow_rk3_sun(Ubar_0, tab3, N, dt=0.005, n_steps=8)
        Pf_3_4st, _, _ = a4_wilson_flow_rk3_sun(Ubar_3, tab3, N, dt=0.01, n_steps=4)

        U4_g, VA_g, VB_g = _apply_random_5d_gauge_transform_sun(U4, VA, VB, tab3, N5, N, seed=94001 + N)
        Ubar_g, _ = project_5d_to_4d_zeromode_sun(U4_g, VA_g, VB_g, bh, tab3, N5, N, z_ref=0)
        P0_g = a4_mean_hex_plaq_sun(Ubar_g, tab3, N)
        Pf_g, _, _ = a4_wilson_flow_rk3_sun(Ubar_g, tab3, N, dt=0.01, n_steps=4)

        # Locked-slice 4D recovery
        U4_lock = np.zeros_like(U4)
        U4_lview = U4_lock.view(np.complex128).reshape(N5, V3, 5, N, N)
        for s in range(N5):
            U4_lview[s] = U4_c[0]
        VA_id = np.zeros((N5 - 1, V3, N, N), dtype=np.complex128)
        VB_id = np.zeros((N5 - 1, V3, N, N), dtype=np.complex128)
        VA_id[:] = np.eye(N, dtype=np.complex128)
        VB_id[:] = np.eye(N, dtype=np.complex128)
        Ubar_lk, _ = project_5d_to_4d_zeromode_sun(
            U4_lock, VA_id.view(np.float64).ravel(), VB_id.view(np.float64).ravel(), bh, tab3, N5, N, z_ref=0
        )
        locked_err = abs(a4_mean_hex_plaq_sun(Ubar_lk, tab3, N) - a4_mean_hex_plaq_sun(U4_c[0], tab3, N))

        out_by_group[gname] = {
            "py_vs_c99_hex_plaq_err": float(py_vs_c99),
            "zref_0_vs_3_P0_err": float(abs(P0_0 - P0_3)),
            "zref_0_vs_3_flow_err": float(abs(Pf_0_4st - Pf_3_4st)),
            "random_5d_gauge_inv_P0_err": float(abs(P0_0 - P0_g)),
            "random_5d_gauge_inv_flow_err": float(abs(Pf_0_4st - Pf_g)),
            "locked_4d_recovery_err": float(locked_err),
            "flow_monotone_increasing": bool(all(hist_4st[i + 1] >= hist_4st[i] - 1e-13 for i in range(len(hist_4st) - 1))),
            "flow_4st_vs_8st_abs_diff": float(abs(Pf_0_4st - Pf_0_8st)),
            "flow_max_sun_err": float(ferr_4st),
            "polar_min_sv_or_qnorm": float(st0["min_sv_or_qnorm"]),
            "polar_branch_failures": int(st0["branch_failures"]),
        }

    # 4D A_4 L=4 SU(2) weak-coupling 1-loop equipartition self-test at beta=80: 1 - P = 9(1 - 1/V)/(20 beta)
    beta_eq = 80.0
    V4 = tab4["V"]
    U4_eq = np.zeros(V4 * 5 * 8, dtype=np.float64)
    VA_eq = np.zeros(8, dtype=np.float64)
    VB_eq = np.zeros(8, dtype=np.float64)
    eq_series = []
    for ep in range(36):
        p4_e, _ = _c99_step_sun(
            4, 1, 2, np.array([beta_eq]), np.zeros(1),
            (30 if ep == 0 else 6), 10, (1 if ep == 0 else 0), 95100 + ep, (0 if ep == 0 else 2),
            U4_eq, VA_eq, VB_eq,
        )
        if ep >= 8:
            eq_series.append(float(p4_e[0]))
    one_m_P_mc = 1.0 - float(np.mean(eq_series))
    one_m_P_se = float(np.std(eq_series, ddof=1) / math.sqrt(len(eq_series)))
    one_m_P_1loop = 9.0 * (1.0 - 1.0 / float(V4)) / (20.0 * beta_eq)
    eq_rel_err = abs(one_m_P_mc - one_m_P_1loop) / one_m_P_1loop

    all_ok = bool(
        all(
            g["py_vs_c99_hex_plaq_err"] < 1e-13
            and g["zref_0_vs_3_P0_err"] < 1e-11
            and g["zref_0_vs_3_flow_err"] < 1e-11
            and g["random_5d_gauge_inv_P0_err"] < 1e-11
            and g["random_5d_gauge_inv_flow_err"] < 1e-11
            and g["locked_4d_recovery_err"] < 1e-11
            and g["flow_monotone_increasing"]
            and g["flow_4st_vs_8st_abs_diff"] < 1e-5
            and g["flow_max_sun_err"] < 1e-11
            and g["polar_branch_failures"] == 0
            and g["polar_min_sv_or_qnorm"] > 0.1
            for g in out_by_group.values()
        )
        and eq_rel_err < 0.02
    )
    elapsed = time.perf_counter() - t0
    print(
        f"[B0] done in {elapsed:.1f}s | all_ok={all_ok} | SU2 4D equipartition rel_err={eq_rel_err*100:.3f}% | "
        f"flow 4vs8 diff: SU2={out_by_group['SU(2)']['flow_4st_vs_8st_abs_diff']:.2e}, SU4={out_by_group['SU(4)']['flow_4st_vs_8st_abs_diff']:.2e}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "by_group": out_by_group,
        "su2_4d_L4_equipartition_beta80": {
            "beta": beta_eq,
            "one_minus_P_mc": one_m_P_mc,
            "one_minus_P_se": one_m_P_se,
            "one_minus_P_1loop_exact": one_m_P_1loop,
            "rel_err": eq_rel_err,
        },
        "all_b0_tests_pass": all_ok,
    }


# ==============================================================================
# PART B1 — NON-PERTURBATIVE L=4 CROSS-GROUP & CROSS-THICKNESS CALIBRATION
# ==============================================================================

def _run_4d_L4_ladder_point(N: int, beta: float, cold_start: bool, seed_base: int, tables4: dict) -> dict[str, Any]:
    V = tables4["V"]
    msz = 2 * N * N
    U4 = np.zeros(V * 5 * msz, dtype=np.float64)
    VA = np.zeros(msz, dtype=np.float64)
    VB = np.zeros(msz, dtype=np.float64)
    p0_list, pf_list = [], []
    n_ep = 32
    for ep in range(n_ep):
        _c99_step_sun(
            4, 1, N, np.array([beta], dtype=np.float64), np.zeros(1, dtype=np.float64),
            (36 if ep == 0 else 6), 8, (1 if ep == 0 else 0),
            seed_base + 31 * ep, ((0 if cold_start else 1) if ep == 0 else 2),
            U4, VA, VB,
        )
        if ep >= 8:
            U_s = U4.view(np.complex128).reshape(V, 5, N, N)
            p0_list.append(a4_mean_hex_plaq_sun(U_s, tables4, N))
            pf, _, _ = a4_wilson_flow_rk3_sun(U_s, tables4, N, dt=0.01, n_steps=4)
            pf_list.append(pf)
    CG = CG_SU4_A4 if N == 4 else CG_SU2_A4
    p0_m, p0_se = exp102b._jackknife_mean_se(np.array(p0_list), n_blocks=6)
    pf_m, pf_se = exp102b._jackknife_mean_se(np.array(pf_list), n_blocks=6)
    return {
        "N": N, "beta": float(beta), "A_4D_lat": float(CG * beta), "cold_start": cold_start,
        "P0_mean": p0_m, "P0_se": p0_se, "P0_samples": [float(x) for x in p0_list],
        "P0_flow_mean": pf_m, "P0_flow_se": pf_se, "P0_flow_samples": [float(x) for x in pf_list],
    }


def _invert_ladder_joint_bootstrap(
    obs_samples: np.ndarray, ladder: list[dict], key_samples: str, key_mean: str,
    n_boot: int = 1000, seed: int = 103101
) -> dict[str, Any]:
    """Invert 4D monotone ladder with joint bootstrap resampling of BOTH ladder points and 5D observations."""
    As = np.array([r["A_4D_lat"] for r in ladder], dtype=np.float64)
    Ps = np.array([r[key_mean] for r in ladder], dtype=np.float64)
    obs_mean = float(np.mean(obs_samples))
    in_range = bool(Ps[0] <= obs_mean <= Ps[-1])
    if not in_range:
        return {"obs_mean": obs_mean, "in_monotone_range": False, "A_eq_4D_lat": None, "se_joint": None, "ci95": None}
    A_pt = float(np.interp(obs_mean, Ps, As))

    rng = np.random.default_rng(seed)
    n_obs = len(obs_samples)
    lad_arrs = [np.asarray(r[key_samples], dtype=np.float64) for r in ladder]
    boots = []
    for _ in range(n_boot):
        p_obs_b = float(np.mean(obs_samples[rng.integers(0, n_obs, size=n_obs)]))
        Ps_b = np.array([float(np.mean(a[rng.integers(0, len(a), size=len(a))])) for a in lad_arrs], dtype=np.float64)
        # Keep monotone order (tiny ladder noise never flips wide spacing, guard anyway)
        if np.all(np.diff(Ps_b) > 0) and Ps_b[0] <= p_obs_b <= Ps_b[-1]:
            boots.append(float(np.interp(p_obs_b, Ps_b, As)))
    b_arr = np.array(boots, dtype=np.float64)
    return {
        "obs_mean": obs_mean,
        "in_monotone_range": True,
        "A_eq_4D_lat": A_pt,
        "se_joint": float(np.std(b_arr, ddof=1)),
        "ci95": [float(np.percentile(b_arr, 2.5)), float(np.percentile(b_arr, 97.5))],
        "n_boot_valid": int(len(b_arr)),
    }


def _run_5d_L4_slab_with_zm(
    clr: exp100b.MultiGroupCLRSolver, tables4: dict,
    tag: str, family: str, N5: int, xi_geom: float, mode: str,
    cold_start: bool, kappa_W: float, seed_base: int, n_epochs: int = 56,
    init_Kh: np.ndarray | None = None, init_Kv: np.ndarray | None = None,
) -> dict[str, Any]:
    """Run L=4 5D slab trajectory with pre-update action-weighted zero-mode P_0 & P_0^{flow}(t=0.04)
    over fixed final tail=16 epochs. Supports:
      - family == "SU4": N=4, single field, bh=Kh + db_h, bv=rvh*Kv + db_v, CG=pi*sqrt(5)/2
      - family == "SU2": N=2, single field, bh=Kh, bv=rvh*Kv, CG=pi*sqrt(5)
      - family == "Chiral_d4": N=2, TWO independent fields (L, R) at bh=Kh/2, bv=rvh*Kv/2,
                               projected & flowed independently per block, CG=pi*sqrt(5)/2
    """
    L = 4
    V = tables4["V"]
    N = 4 if family == "SU4" else 2
    g_clr = "SU(4)" if family == "SU4" else "SU(2)"
    CG = CG_SU4_A4 if family == "SU4" else (CG_CHIRAL_A4 if family == "Chiral_d4" else CG_SU2_A4)
    two_field = (family == "Chiral_d4")
    msz = 2 * N * N
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0

    db_v, db_h = (exp100b.hopping_shifts_multigroup("SU(4)", kappa_W) if (family == "SU4" and kappa_W > 0.0) else (0.0, 0.0))
    K_init = clr.K_r7[g_clr]
    Kh = np.full(N5, K_init, dtype=np.float64) if init_Kh is None else np.array(init_Kh, dtype=np.float64)
    Kv = np.full(n_vert, K_init, dtype=np.float64) if init_Kv is None else np.array(init_Kv, dtype=np.float64)

    U4_A = np.zeros(N5 * V * 5 * msz, dtype=np.float64)
    VA_A = np.zeros(n_vert * V * msz, dtype=np.float64)
    VB_A = np.zeros(n_vert * V * msz, dtype=np.float64)
    if two_field:
        U4_B = np.zeros(N5 * V * 5 * msz, dtype=np.float64)
        VA_B = np.zeros(n_vert * V * msz, dtype=np.float64)
        VB_B = np.zeros(n_vert * V * msz, dtype=np.float64)

    init_mode_0 = 0 if cold_start else 1
    n_therm_0 = 36 if (not cold_start) else 28
    hist_Kw, hist_ia, hist_Ph = [], [], []
    p0_tail, pf_tail, lr_diff_tail = [], [], []
    min_qnorm_all = 1e9
    branch_fail_all = 0
    total_hb = 0

    for ep in range(n_epochs):
        scale_b = 0.5 if two_field else 1.0
        bh = np.array([(scale_b * Kh[s] + db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([
            (scale_b * rvh * Kv[s] + db_v) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        imode = init_mode_0 if ep == 0 else 2
        nth = n_therm_0 if ep == 0 else 6
        total_hb += nth + 10

        P4_A, P5_A = _c99_step_sun(L, N5, N, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_base + 31 * ep, imode, U4_A, VA_A, VB_A)
        if two_field:
            P4_B, P5_B = _c99_step_sun(L, N5, N, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_base + 800003 + 37 * ep, imode, U4_B, VA_B, VB_B)
            P4 = 0.5 * (P4_A + P4_B)
            P5 = 0.5 * (P5_A + P5_B)
        else:
            P4, P5 = P4_A, P5_A

        # IMPORTANT: Measure zero-mode projection using action weights `bh` BEFORE CLR update!
        if ep >= n_epochs - 16 and float(np.sum(bh)) > 1e-12:
            Ubar_A, stA = project_5d_to_4d_zeromode_sun(U4_A, VA_A, VB_A, bh, tables4, N5, N, z_ref=0)
            p0A = a4_mean_hex_plaq_sun(Ubar_A, tables4, N)
            pfA, _, _ = a4_wilson_flow_rk3_sun(Ubar_A, tables4, N, dt=0.01, n_steps=4)
            min_qnorm_all = min(min_qnorm_all, stA["min_sv_or_qnorm"])
            branch_fail_all += stA["branch_failures"]
            if two_field:
                Ubar_B, stB = project_5d_to_4d_zeromode_sun(U4_B, VA_B, VB_B, bh, tables4, N5, N, z_ref=0)
                p0B = a4_mean_hex_plaq_sun(Ubar_B, tables4, N)
                pfB, _, _ = a4_wilson_flow_rk3_sun(Ubar_B, tables4, N, dt=0.01, n_steps=4)
                min_qnorm_all = min(min_qnorm_all, stB["min_sv_or_qnorm"])
                branch_fail_all += stB["branch_failures"]
                p0_tail.append(0.5 * (p0A + p0B))
                pf_tail.append(0.5 * (pfA + pfB))
                lr_diff_tail.append(abs(p0A - p0B))
            else:
                p0_tail.append(p0A)
                pf_tail.append(pfA)

        P4s = 0.5 * (P4 + P4[::-1])
        P5s = 0.5 * (P5 + P5[::-1])
        hist_Ph.append(float(np.mean(P4s)))
        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_ia.append(float(CG * np.sum(Kh)))

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_next = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]:
                    continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * max(0.0, float(P4s[s])), 12.0
                if s > 0 and alive_v[s - 1]:
                    num += max(0.0, float(P5s[s - 1])); den += 1.0
                if s < n_vert and alive_v[s]:
                    num += max(0.0, float(P5s[s])); den += 1.0
                c_s = num / den
                k = float(Kh[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_s * clr.R_fast(g_clr, k) - 2.0 * k / r_eff))
                Kh_next[s] = k if k > K_cut else 0.0
            Kv_next = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_next[s] > K_cut and Kh_next[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = max(0.0, float(P5s[s]))
                k = float(Kv[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_v * clr.R_fast(g_clr, k) - 2.0 * k / r_v))
                Kv_next[s] = k if k > K_cut else 0.0
            Kh, Kv = Kh_next, Kv_next

    slope_kw = exp100b.ols_slope(hist_Kw[-16:])
    slope_ia = exp100b.ols_slope(hist_ia[-16:])
    alive_all = bool(np.all(Kh > K_cut))
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)
    p0_arr = np.array(p0_tail, dtype=np.float64)
    pf_arr = np.array(pf_tail, dtype=np.float64)
    if len(p0_arr) >= 8:
        p0_m, p0_se = exp102b._jackknife_mean_se(p0_arr, n_blocks=8)
        pf_m, pf_se = exp102b._jackknife_mean_se(pf_arr, n_blocks=8)
    else:
        p0_m = float(np.mean(p0_arr)) if len(p0_arr) > 0 else float("nan")
        p0_se = float("nan")
        pf_m = float(np.mean(pf_arr)) if len(pf_arr) > 0 else float("nan")
        pf_se = float("nan")
    return {
        "tag": tag, "family": family, "two_independent_fields": two_field,
        "N5": N5, "xi_geom": xi_geom, "uv_cutoff_safe": bool(xi_geom <= N5),
        "mode": mode, "cold_start": cold_start, "kappa_W": kappa_W,
        "matter_prescription": ("pure_gauge" if kappa_W == 0.0 else "conditional_leading_hopping_Nf6_eff"),
        "n_epochs": n_epochs, "total_hb_sweeps": total_hb,
        "stationarity_status": "stationary_alive" if (mode != "living" or stationary) else ("alive_drifting" if alive_all else "collapsed"),
        "K_h_profile": [float(x) for x in Kh],
        "K_v_profile": [float(x) for x in Kv],
        "K_wall_final": float(0.5 * (Kh[0] + Kh[-1])),
        "A_bare_last16_mean": float(np.mean(hist_ia[-16:])),
        "A_bare_final": float(CG * np.sum(Kh)),
        "P_h_unproj_last16": float(np.mean(hist_Ph[-16:])),
        "slope_Kw_last16": float(slope_kw),
        "slope_inv_alpha_last16": float(slope_ia),
        "zeromode": {
            "P0_mean": p0_m, "P0_se": p0_se, "P0_samples": [float(x) for x in p0_arr],
            "P0_flow_mean": pf_m, "P0_flow_se": pf_se, "P0_flow_samples": [float(x) for x in pf_arr],
            "lr_block_abs_diff_mean": (float(np.mean(lr_diff_tail)) if two_field else None),
            "min_sv_or_qnorm": float(min_qnorm_all),
            "branch_failures": int(branch_fail_all),
        },
    }


def run_part_b1_cross_group_L4(clr: exp100b.MultiGroupCLRSolver, d103a: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    tables4 = exp102b._build_a4_index_tables(4)
    s4_dict = d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["four_dim_matching_shifts_A4_and_Z4"]["A4_aeff"]
    s4_su4 = float(s4_dict["SU(4)"])
    s4_su2 = float(s4_dict["SU(2)"])

    # 1. Independent L=4 4D calibration ladders (SU(2) 12-pt + 2 hot; SU(4) 10-pt + 2 hot)
    su2_betas = [4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 10.5, 12.0]
    su4_betas = [10.0, 11.5, 13.0, 14.5, 16.0, 18.0, 20.0, 22.0, 24.0, 26.0]
    lad_jobs = (
        [(2, b, True, 110000 + i * 1000) for i, b in enumerate(su2_betas)]
        + [(2, b, False, 130000 + i * 1000) for i, b in enumerate([6.0, 8.5])]
        + [(4, b, True, 140000 + i * 1000) for i, b in enumerate(su4_betas)]
        + [(4, b, False, 160000 + i * 1000) for i, b in enumerate([13.0, 16.0])]
    )
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        lad_res = list(ex.map(lambda j: _run_4d_L4_ladder_point(j[0], j[1], j[2], j[3], tables4), lad_jobs))

    su2_cal_cold = [r for r in lad_res if r["N"] == 2 and r["cold_start"]]
    su2_cal_hot = [r for r in lad_res if r["N"] == 2 and not r["cold_start"]]
    su4_cal_cold = [r for r in lad_res if r["N"] == 4 and r["cold_start"]]
    su4_cal_hot = [r for r in lad_res if r["N"] == 4 and not r["cold_start"]]

    su2_mono = bool(
        all(su2_cal_cold[i + 1]["P0_mean"] > su2_cal_cold[i]["P0_mean"] for i in range(len(su2_cal_cold) - 1))
        and all(su2_cal_cold[i + 1]["P0_flow_mean"] > su2_cal_cold[i]["P0_flow_mean"] for i in range(len(su2_cal_cold) - 1))
    )
    su4_mono = bool(
        all(su4_cal_cold[i + 1]["P0_mean"] > su4_cal_cold[i]["P0_mean"] for i in range(len(su4_cal_cold) - 1))
        and all(su4_cal_cold[i + 1]["P0_flow_mean"] > su4_cal_cold[i]["P0_flow_mean"] for i in range(len(su4_cal_cold) - 1))
    )

    # 2. Primary Living + Uniform Frozen L=4 5D runs (Wave 1 in parallel)
    wave1_specs = [
        ("L4_SU4_N8_xi6_Liv_PG_Cold", "SU4", 8, 6.0, "living", True, 0.0, 201001),
        ("L4_SU4_N8_xi6_Liv_PG_Hot", "SU4", 8, 6.0, "living", False, 0.0, 202001),
        ("L4_SU4_N8_xi6_Liv_Hop_Cold", "SU4", 8, 6.0, "living", True, 0.12, 203001),
        ("L4_SU4_N8_xi6_FrzUnif_Cold", "SU4", 8, 6.0, "frozen_uniform", True, 0.0, 204001),
        ("L4_Chiral_N8_xi6_Liv_PG_Cold", "Chiral_d4", 8, 6.0, "living", True, 0.0, 205001),
        ("L4_Chiral_N8_xi6_Liv_PG_Hot", "Chiral_d4", 8, 6.0, "living", False, 0.0, 206001),
        ("L4_Chiral_N8_xi6_FrzUnif_Cold", "Chiral_d4", 8, 6.0, "frozen_uniform", True, 0.0, 207001),
        ("L4_SU2_N4_xi6_Liv_PG_Cold", "SU2", 4, 6.0, "living", True, 0.0, 208001),
        ("L4_SU2_N4_xi6_Liv_PG_Hot", "SU2", 4, 6.0, "living", False, 0.0, 209001),
        ("L4_SU2_N4_xi6_FrzUnif_Cold", "SU2", 4, 6.0, "frozen_uniform", True, 0.0, 210001),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        w1_list = list(ex.map(
            lambda sp: _run_5d_L4_slab_with_zm(clr, tables4, sp[0], sp[1], sp[2], sp[3], sp[4], sp[5], sp[6], sp[7], 56),
            wave1_specs,
        ))
    runs = {r["tag"]: r for r in w1_list}

    # Wave 2: Exact Profile-Matched Frozen controls (copied from Wave 1 Living PG Cold final profiles!)
    wave2_specs = [
        ("L4_SU4_N8_xi6_FrzProf_Cold", "SU4", 8, 6.0, "L4_SU4_N8_xi6_Liv_PG_Cold", 211001),
        ("L4_Chiral_N8_xi6_FrzProf_Cold", "Chiral_d4", 8, 6.0, "L4_Chiral_N8_xi6_Liv_PG_Cold", 212001),
        ("L4_SU2_N4_xi6_FrzProf_Cold", "SU2", 4, 6.0, "L4_SU2_N4_xi6_Liv_PG_Cold", 213001),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        w2_list = list(ex.map(
            lambda sp: _run_5d_L4_slab_with_zm(
                clr, tables4, sp[0], sp[1], sp[2], sp[3], "frozen_profile", True, 0.0, sp[5], 56,
                init_Kh=np.array(runs[sp[4]]["K_h_profile"]), init_Kv=np.array(runs[sp[4]]["K_v_profile"]),
            ),
            wave2_specs,
        ))
    for r in w2_list:
        runs[r["tag"]] = r

    # 3. Joint bootstrap calibration + direct non-perturbative heavy-shift test (A_eq,lat - A_bare vs T_open!)
    ref_103a = {
        "SU4_N8": float(d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["conditional_casimir_gap_audit_SU4_N8_xi6"]["T4_open_N8"]),
        "Chiral_N8": float(d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["two_method_su2_openslab_M12"]["by_slab"]["Chiral_d4_N8_xi6.0"]["M1_T_open"]),
        "SU2_N4": float(d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["two_method_su2_openslab_M12"]["by_slab"]["SU2_N4_xi6.0"]["M1_T_open"]),
    }

    for idx, (tag, rec) in enumerate(runs.items()):
        lad = su4_cal_cold if rec["family"] == "SU4" else su2_cal_cold
        s4 = s4_su4 if rec["family"] == "SU4" else s4_su2
        zm = rec["zeromode"]
        inv_p0 = _invert_ladder_joint_bootstrap(np.array(zm["P0_samples"]), lad, "P0_samples", "P0_mean", 1000, 300001 + idx)
        inv_pf = _invert_ladder_joint_bootstrap(np.array(zm["P0_flow_samples"]), lad, "P0_flow_samples", "P0_flow_mean", 1000, 310001 + idx)
        A_b = rec["A_bare_last16_mean"]
        dA_p0 = (inv_p0["A_eq_4D_lat"] - A_b) if inv_p0["in_monotone_range"] else None
        dA_pf = (inv_pf["A_eq_4D_lat"] - A_b) if inv_pf["in_monotone_range"] else None
        T_ref = ref_103a["SU4_N8"] if rec["family"] == "SU4" else (ref_103a["Chiral_N8"] if rec["family"] == "Chiral_d4" else ref_103a["SU2_N4"])
        rec["nonpert_calibration"] = {
            "from_P0": inv_p0,
            "from_P0_flow": inv_pf,
            "A_MSbar_P0": (inv_p0["A_eq_4D_lat"] + s4) if inv_p0["in_monotone_range"] else None,
            "A_MSbar_flow": (inv_pf["A_eq_4D_lat"] + s4) if inv_pf["in_monotone_range"] else None,
            "direct_heavy_shift_P0": dA_p0,
            "direct_heavy_shift_flow": dA_pf,
            "ref_103A_T_open": T_ref,
            "heavy_residual_P0": (dA_p0 - T_ref) if dA_p0 is not None else None,
            "heavy_residual_flow": (dA_pf - T_ref) if dA_pf is not None else None,
            "beats_zero_heavy_baseline_both": bool(
                dA_p0 is not None and dA_pf is not None
                and abs(dA_p0 - T_ref) < abs(dA_p0)
                and abs(dA_pf - T_ref) < abs(dA_pf)
            ),
            "observable_spread_P0_vs_flow": (
                abs(inv_p0["A_eq_4D_lat"] - inv_pf["A_eq_4D_lat"])
                if (inv_p0["in_monotone_range"] and inv_pf["in_monotone_range"]) else None
            ),
        }

    # Non-perturbative lattice calibration + shared 1-loop 4D scheme conversion gap on N_5=8, xi=6.0 (Chiral d=4 minus SU(4))
    su4_c = runs["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]
    ch_c = runs["L4_Chiral_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]
    su2_c = runs["L4_SU2_N4_xi6_Liv_PG_Cold"]["nonpert_calibration"]
    lat_gap_p0 = float(ch_c["from_P0"]["A_eq_4D_lat"] - su4_c["from_P0"]["A_eq_4D_lat"])
    lat_gap_pf = float(ch_c["from_P0_flow"]["A_eq_4D_lat"] - su4_c["from_P0_flow"]["A_eq_4D_lat"])
    shared_s4_conv = float(s4_su2 - s4_su4)
    gap_p0 = ch_c["A_MSbar_P0"] - su4_c["A_MSbar_P0"]
    gap_pf = ch_c["A_MSbar_flow"] - su4_c["A_MSbar_flow"]
    gap_se_p0 = math.hypot(ch_c["from_P0"]["se_joint"], su4_c["from_P0"]["se_joint"])
    gap_se_pf = math.hypot(ch_c["from_P0_flow"]["se_joint"], su4_c["from_P0_flow"]["se_joint"])

    # Trim raw sample arrays from JSON to keep JSON readable while preserving exact summaries
    for r in su2_cal_cold + su2_cal_hot + su4_cal_cold + su4_cal_hot:
        r.pop("P0_samples", None); r.pop("P0_flow_samples", None)
    for rec in runs.values():
        rec["zeromode"].pop("P0_samples", None); rec["zeromode"].pop("P0_flow_samples", None)

    elapsed = time.perf_counter() - t0
    print(
        f"[B1] done in {elapsed:.1f}s | mono=(SU2:{su2_mono}, SU4:{su4_mono}) | "
        f"SU4_N8 A_MSbar={su4_c['A_MSbar_P0']:.3f}/{su4_c['A_MSbar_flow']:.3f} (dA={su4_c['direct_heavy_shift_P0']:.3f} vs T={ref_103a['SU4_N8']:.3f}) | "
        f"Chiral_N8 A_MSbar={ch_c['A_MSbar_P0']:.3f}/{ch_c['A_MSbar_flow']:.3f} (dA={ch_c['direct_heavy_shift_P0']:.3f} vs T={ref_103a['Chiral_N8']:.3f}) | "
        f"SU2_N4 A_MSbar={su2_c['A_MSbar_P0']:.3f}/{su2_c['A_MSbar_flow']:.3f} (dA={su2_c['direct_heavy_shift_P0']:.3f} vs T={ref_103a['SU2_N4']:.3f}) | "
        f"Nonpert gap={gap_p0:+.3f}±{gap_se_p0:.3f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "su2_4d_L4_ladder_cold": su2_cal_cold,
        "su2_4d_L4_ladder_hot_checks": su2_cal_hot,
        "su4_4d_L4_ladder_cold": su4_cal_cold,
        "su4_4d_L4_ladder_hot_checks": su4_cal_hot,
        "su2_ladder_strictly_monotone": su2_mono,
        "su4_ladder_strictly_monotone": su4_mono,
        "five_dim_L4_runs": runs,
        "nonpert_electroweak_color_gap_N8_xi6": {
            "A_MSbar_Chiral_N8_P0": ch_c["A_MSbar_P0"],
            "A_MSbar_SU4_N8_P0": su4_c["A_MSbar_P0"],
            "directly_calibrated_lattice_gap_P0": lat_gap_p0,
            "directly_calibrated_lattice_gap_flow": lat_gap_pf,
            "shared_1loop_4D_scheme_conversion_s2_minus_s4": shared_s4_conv,
            "gap_P0": gap_p0, "gap_P0_se": gap_se_p0,
            "gap_flow": gap_pf, "gap_flow_se": gap_se_pf,
            "ref_103A_1loop_gap": float(d103a["parts"]["a2_chiral_sp4_clr_and_two_method_openslab_matching"]["conditional_casimir_gap_audit_SU4_N8_xi6"]["living_chiral_gap_A2_minus_A4"]),
            "classification": (
                "Non-perturbative lattice calibration with shared perturbative 1-loop 4D scheme conversion "
                "(gap_MSbar = directly_calibrated_lattice_gap + shared_1loop_4D_scheme_conversion_s2_minus_s4); "
                "bootstrap SE captures Monte Carlo and 4D ladder statistics only and excludes perturbative "
                "scheme-conversion systematics."
            ),
        },
        "note_on_ps_matter_doublets": "All primary B1 calibrations are pure-gauge (kappa_W=0); for Pati-Salam matter, the weak sector carries 8 Dirac-equivalent doublets (including custodial hyperfermions) vs 6 in historical SU(2)-only runs, so leading-hopping kappa_W=0.12 is run only on SU(4) and explicitly labeled.",
    }


# ==============================================================================
# PART B2 — 12-BLOCK PAIRED LIVING-BOND ASYMMETRY, NON-CIRCULAR COMPLIANCE
#           & TANGENT-LINEARIZED F_lin DYNAMICAL ABLATION
# ==============================================================================

def _run_su4_b2_arm(
    clr: exp100b.MultiGroupCLRSolver,
    mode: str,   # "living" | "frozen_profile" | "living_tangent_linear"
    n_epochs: int, seed_base: int, ext_db_h: float,
    init_Kh: np.ndarray, init_Kv: np.ndarray,
    init_U4: np.ndarray, init_VA: np.ndarray, init_VB: np.ndarray,
    lin_params: dict[str, np.ndarray] | None = None,
) -> dict[str, Any]:
    """Run exact matched-sweep L=3, N_5=7, xi=6.5 SU(4) continuation recording pre- & post-update
    wall bonds, exact wall plaquettes P4[0], P4[6], adjacent vertical plaquettes P5[0], P5[5],
    and exact measured wall alignment c_wall = (12 P4_wall + P5_wall)/13.
    """
    L, N5, N = 3, 7, 4
    xi_geom = 6.5
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    n_vert = N5 - 1

    Kh = init_Kh.copy()
    Kv = init_Kv.copy()
    U4 = init_U4.copy()
    VA = init_VA.copy()
    VB = init_VB.copy()

    pre_Kw, post_Kw, p4w_hist, p5w_hist, cw_hist, ia_hist = [], [], [], [], [], []
    total_hb = 0
    total_meas = 0

    for ep in range(n_epochs):
        pre_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        bh = np.array([max(0.0, Kh[s] + ext_db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([
            (rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        nth = 6
        nm = 10
        total_hb += nth + nm
        total_meas += nm
        P4, P5 = _c99_step_sun(L, N5, N, bh, bv, nth, nm, 0, seed_base + 31 * ep, 2, U4, VA, VB)
        P4s = 0.5 * (P4 + P4[::-1])
        P5s = 0.5 * (P5 + P5[::-1])
        p4_w = float(P4s[0])
        p5_w = float(P5s[0])
        c_w = (12.0 * p4_w + p5_w) / 13.0
        p4w_hist.append(p4_w)
        p5w_hist.append(p5_w)
        cw_hist.append(c_w)

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_n = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]:
                    continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]:
                    num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]:
                    num += P5s[s]; den += 1.0
                c_s = num / den
                k = float(Kh[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff))
                Kh_n[s] = k if k > K_cut else 0.0
            Kv_n = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = float(P5s[s])
                k = float(Kv[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v))
                Kv_n[s] = k if k > K_cut else 0.0
            Kh, Kv = Kh_n, Kv_n
        elif mode == "living_tangent_linear":
            # Exact curvature-only tangent-linearized control (P1.2 fix):
            # dK/dt = eta * R(K) * [c - F_lin(K)], F_lin(K) = c0 + f0 * (K - K0),
            # retaining the exact state-dependent mobility prefactor R(K) so ONLY constitutive
            # curvature F''(K) -> 0 is ablated while relaxation kinetics remain identical to living!
            assert lin_params is not None
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_n = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]:
                    continue
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]:
                    num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]:
                    num += P5s[s]; den += 1.0
                c_s = num / den
                k0 = float(lin_params["Kh0"][s])
                c0 = float(lin_params["ch0"][s])
                f0 = float(lin_params["fh0"][s])
                k = float(Kh[s])
                for _ in range(32):
                    F_lin = c0 + f0 * (k - k0)
                    k = max(0.0, k + dt * clr.R_fast("SU(4)", k) * (c_s - F_lin))
                Kh_n[s] = k if k > K_cut else 0.0
            Kv_n = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                c_v = float(P5s[s])
                k0 = float(lin_params["Kv0"][s])
                c0 = float(lin_params["cv0"][s])
                f0 = float(lin_params["fv0"][s])
                k = float(Kv[s])
                for _ in range(32):
                    F_lin = c0 + f0 * (k - k0)
                    k = max(0.0, k + dt * clr.R_fast("SU(4)", k) * (c_v - F_lin))
                Kv_n[s] = k if k > K_cut else 0.0
            Kh, Kv = Kh_n, Kv_n

        post_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        ia_hist.append(float(CG_SU4_A4 * np.sum(Kh)))

    slope_kw = exp100b.ols_slope(post_Kw[-16:])
    slope_ia = exp100b.ols_slope(ia_hist[-16:])
    alive_all = bool(np.all(Kh > K_cut))
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)

    def _win(arr, w):
        return float(np.mean(arr[-w:]))

    return {
        "mode": mode, "h": float(ext_db_h),
        "total_hb": total_hb, "total_meas": total_meas,
        "status": "stationary_alive" if (mode == "frozen_profile" or stationary) else ("alive_drifting" if alive_all else "collapsed"),
        "slope_Kw_last16": float(slope_kw),
        "tail16": {
            "K_wall_post": _win(post_Kw, 16), "K_wall_pre": _win(pre_Kw, 16),
            "P4_wall": _win(p4w_hist, 16), "P5_wall": _win(p5w_hist, 16), "c_wall": _win(cw_hist, 16),
        },
        "tail24": {
            "K_wall_post": _win(post_Kw, 24), "K_wall_pre": _win(pre_Kw, 24),
            "P4_wall": _win(p4w_hist, 24), "P5_wall": _win(p5w_hist, 24), "c_wall": _win(cw_hist, 24),
        },
    }


def _run_one_b2_block(clr: exp100b.MultiGroupCLRSolver, block_idx: int) -> dict[str, Any]:
    """One fresh independent paired seed block: 72 baseline epochs -> exact state clone into 9 matched 40-epoch arms."""
    L, N5, N = 3, 7, 4
    V = L ** 4
    msz = 32
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (6.5 ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    seed_base = 510000 + block_idx * 100000

    Kh = np.full(N5, clr.K_r7["SU(4)"], dtype=np.float64)
    Kv = np.full(n_vert, clr.K_r7["SU(4)"], dtype=np.float64)
    U4 = np.zeros(N5 * V * 5 * msz, dtype=np.float64)
    VA = np.zeros(n_vert * V * msz, dtype=np.float64)
    VB = np.zeros(n_vert * V * msz, dtype=np.float64)

    base_kw, base_ia = [], []
    for ep in range(72):
        bh = np.array([Kh[s] if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
        P4, P5 = _c99_step_sun(L, N5, N, bh, bv, (28 if ep == 0 else 6), 10, (1 if ep == 0 else 0), seed_base + 31 * ep, (0 if ep == 0 else 2), U4, VA, VB)
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        dt = eta_dt / 32.0
        Kh_n = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if not alive_h[s]:
                continue
            r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
            num, den = 12.0 * P4s[s], 12.0
            if s > 0 and alive_v[s - 1]:
                num += P5s[s - 1]; den += 1.0
            if s < n_vert and alive_v[s]:
                num += P5s[s]; den += 1.0
            c_s = num / den
            k = float(Kh[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff))
            Kh_n[s] = k if k > K_cut else 0.0
        Kv_n = np.zeros(n_vert, dtype=np.float64)
        for s in range(n_vert):
            if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5s[s])
            k = float(Kv[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v))
            Kv_n[s] = k if k > K_cut else 0.0
        Kh, Kv = Kh_n, Kv_n
        base_kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        base_ia.append(float(CG_SU4_A4 * np.sum(Kh)))

    base_stat = bool(
        np.all(Kh > K_cut)
        and abs(exp100b.ols_slope(base_kw[-16:])) <= 0.004
        and abs(exp100b.ols_slope(base_ia[-16:])) <= 0.12
    )

    # Exact tangent-linearization parameters (c0 = F(K0), f0 = F'(K0)) at cloned baseline state;
    # state-dependent mobility R(K) is retained dynamically in _run_su4_b2_arm to isolate F''(K) -> 0 alone.
    def _F_su4(r_eff: float, k: float) -> float:
        return (2.0 * k) / (r_eff * clr.R_fast("SU(4)", k))

    eps_d = 1e-5
    ch0 = np.zeros(N5); fh0 = np.zeros(N5); Rh0 = np.zeros(N5)
    for s in range(N5):
        r_e = 6.0 if (s == 0 or s == N5 - 1) else 7.0
        k = float(Kh[s])
        ch0[s] = _F_su4(r_e, k)
        fh0[s] = (_F_su4(r_e, k + eps_d) - _F_su4(r_e, k - eps_d)) / (2.0 * eps_d)
        Rh0[s] = clr.R_fast("SU(4)", k)
    cv0 = np.zeros(n_vert); fv0 = np.zeros(n_vert); Rv0 = np.zeros(n_vert)
    for s in range(n_vert):
        r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
        k = float(Kv[s])
        cv0[s] = _F_su4(r_v, k)
        fv0[s] = (_F_su4(r_v, k + eps_d) - _F_su4(r_v, k - eps_d)) / (2.0 * eps_d)
        Rv0[s] = clr.R_fast("SU(4)", k)
    lin_params = {"Kh0": Kh.copy(), "ch0": ch0, "fh0": fh0, "Rh0": Rh0, "Kv0": Kv.copy(), "cv0": cv0, "fv0": fv0, "Rv0": Rv0}

    # Exact cloned continuation across all 9 arms with common RNG seed and identical 40-epoch sweep budget
    cseed = seed_base + 50000
    h_val = 0.075
    arms = {}
    for nm, mode, hv in [
        ("L0", "living", 0.0), ("Lm", "living", -h_val), ("Lp", "living", +h_val),
        ("F0", "frozen_profile", 0.0), ("Fm", "frozen_profile", -h_val), ("Fp", "frozen_profile", +h_val),
        ("T0", "living_tangent_linear", 0.0), ("Tm", "living_tangent_linear", -h_val), ("Tp", "living_tangent_linear", +h_val),
    ]:
        arms[nm] = _run_su4_b2_arm(
            clr, mode, 40, cseed, hv, Kh, Kv, U4, VA, VB,
            lin_params=(lin_params if mode == "living_tangent_linear" else None),
        )

    all_sw_ok = len({(a["total_hb"], a["total_meas"]) for a in arms.values()}) == 1
    all_stat = bool(base_stat and all(arms[k]["status"] == "stationary_alive" for k in ("L0", "Lm", "Lp")))
    return {
        "block_idx": block_idx, "seed_base": seed_base,
        "base_stationary_alive": base_stat,
        "all_living_arms_stationary": all_stat,
        "all_9_arms_sweeps_exact_match": all_sw_ok,
        "base_K_wall_cloned": float(0.5 * (Kh[0] + Kh[-1])),
        "base_f0_wall": float(0.5 * (fh0[0] + fh0[-1])),
        "arms": arms,
    }


def _analyze_b2_window(blocks: list[dict], win_key: str, label: str) -> dict[str, Any]:
    """Compute Primary H1 (paired living bond asymmetry), Secondary H2 (non-circular ratio-of-means
    compliance contrast M_- - M_+ with full shared-baseline delta-method covariance), Tangent-Linear
    dynamical ablation D_K(nl) - D_K(lin), and Module 103 Part 4 fractional attenuation check.
    """
    n = len(blocks)
    if n < 2:
        return {"label": label, "n_blocks": n, "insufficient_blocks": True}

    def vec(arm_k: str, field: str) -> np.ndarray:
        return np.array([b["arms"][arm_k][win_key][field] for b in blocks], dtype=np.float64)

    K0, Km, Kp = vec("L0", "K_wall_post"), vec("Lm", "K_wall_post"), vec("Lp", "K_wall_post")
    c0, cm, cp = vec("L0", "c_wall"), vec("Lm", "c_wall"), vec("Lp", "c_wall")
    P0, Pm, Pp = vec("L0", "P4_wall"), vec("Lm", "P4_wall"), vec("Lp", "P4_wall")
    F0, Fm, Fp = vec("F0", "P4_wall"), vec("Fm", "P4_wall"), vec("Fp", "P4_wall")
    T0, Tm, Tp = vec("T0", "K_wall_post"), vec("Tm", "K_wall_post"), vec("Tp", "K_wall_post")
    cT0, cTm, cTp = vec("T0", "c_wall"), vec("Tm", "c_wall"), vec("Tp", "c_wall")

    # 1. Primary H1: Direct paired living wall-bond asymmetry D_K = 2 K_0 - K_- - K_+ = |dK_-| - |dK_+| > 0
    dKm = Km - K0
    dKp = Kp - K0
    D_K = 2.0 * K0 - Km - Kp  # = (-dKm) - dKp
    DK_mean = float(np.mean(D_K))
    DK_se = float(np.std(D_K, ddof=1) / math.sqrt(n))
    t_H1 = DK_mean / DK_se if DK_se > 1e-15 else 0.0
    p_H1_1s = float(scipy_t.sf(t_H1, df=n - 1))

    # 2. Secondary H2: Non-circular measured compliance contrast M_- - M_+ (ratio of means, full 4x4 covariance!)
    #    Let X = [dKm, dcm, dKp, dcp], mean vector mu = [a, b, c, d]
    #    M_minus = a / b, M_plus = c / d, delta_M = a/b - c/d
    #    Gradient g = [1/b, -a/b^2, -1/d, c/d^2], Var(delta_M) = g^T (Cov(X)/n) g
    dcm = cm - c0
    dcp = cp - c0
    X = np.vstack([dKm, dcm, dKp, dcp])  # (4, n)
    mu = np.mean(X, axis=1)
    cov_mean = np.cov(X, ddof=1) / float(n)
    a, b_v, c_v, d_v = [float(x) for x in mu]
    M_minus = a / b_v
    M_plus = c_v / d_v
    dM = M_minus - M_plus
    grad_M = np.array([1.0 / b_v, -a / (b_v * b_v), -1.0 / d_v, c_v / (d_v * d_v)], dtype=np.float64)
    dM_se = float(math.sqrt(max(0.0, float(grad_M @ cov_mean @ grad_M))))
    t_H2 = dM / dM_se if dM_se > 1e-15 else 0.0
    p_H2_1s = float(scipy_t.sf(t_H2, df=n - 1))

    # Exact Holm-Bonferroni across the two preregistered hypotheses {H1, H2}
    p_order = sorted([(p_H1_1s, "H1"), (p_H2_1s, "H2")], key=lambda z: z[0])
    p_holm = {}
    running_max = 0.0
    for rank, (pv, nm) in enumerate(p_order):
        adj = min(1.0, (2 - rank) * pv)
        running_max = max(running_max, adj)
        p_holm[nm] = running_max

    # 3. Matched Dynamical Tangent-Linear (F'' == 0) Ablation!
    dTm = Tm - T0
    dTp = Tp - T0
    D_T = 2.0 * T0 - Tm - Tp
    DT_mean = float(np.mean(D_T))
    DT_se = float(np.std(D_T, ddof=1) / math.sqrt(n))
    t_DT = DT_mean / DT_se if DT_se > 1e-15 else 0.0
    p_DT_1s = float(scipy_t.sf(t_DT, df=n - 1))

    # Direct nonlinear minus tangent-linear excess bond asymmetry: isolates F'' > 0 dynamically!
    D_excess = D_K - D_T
    Dex_mean = float(np.mean(D_excess))
    Dex_se = float(np.std(D_excess, ddof=1) / math.sqrt(n))
    t_Dex = Dex_mean / Dex_se if Dex_se > 1e-15 else 0.0
    p_Dex_1s = float(scipy_t.sf(t_Dex, df=n - 1))

    # Tangent-linear compliance null check (M_lin_- vs M_lin_+, should match 1/f_0!)
    dcTm, dcTp = cTm - cT0, cTp - cT0
    M_lin_m = float(np.mean(dTm) / np.mean(dcTm))
    M_lin_p = float(np.mean(dTp) / np.mean(dcTp))

    # 4. Gain ratio G(+-h) & Module 103 Part 4 fractional attenuation check
    dPm, dPp = Pm - P0, Pp - P0
    dFm, dFp = Fm - F0, Fp - F0
    Gm = float(np.mean(dPm) / np.mean(dFm))
    Gp = float(np.mean(dPp) / np.mean(dFp))
    frac_asym_K = float((abs(np.mean(dKm)) - abs(np.mean(dKp))) / (abs(np.mean(dKm)) + abs(np.mean(dKp))))
    frac_asym_G = float((Gm - Gp) / (Gm + Gp))
    frac_asym_T = float((abs(np.mean(dTm)) - abs(np.mean(dTp))) / (abs(np.mean(dTm)) + abs(np.mean(dTp))))

    # Analytic equilibrium-predicted M_- and M_+ (diagnostic reference ONLY, NOT used for H2 test!)
    inv_f0_mean = float(np.mean([1.0 / b["base_f0_wall"] for b in blocks]))
    denom_snr_m = float(abs(b_v) / (np.std(dcm, ddof=1) / math.sqrt(n)))
    denom_snr_p = float(abs(d_v) / (np.std(dcp, ddof=1) / math.sqrt(n)))

    return {
        "label": label, "n_blocks": n, "df": n - 1,
        "means": {
            "dK_minus": a, "dK_plus": c_v,
            "dc_minus": b_v, "dc_plus": d_v,
            "dT_minus": float(np.mean(dTm)), "dT_plus": float(np.mean(dTp)),
            "dP_liv_minus": float(np.mean(dPm)), "dP_liv_plus": float(np.mean(dPp)),
            "dP_frz_minus": float(np.mean(dFm)), "dP_frz_plus": float(np.mean(dFp)),
            "G_minus": Gm, "G_plus": Gp,
            "inv_f0_wall_mean": inv_f0_mean,
            "dc_minus_snr": denom_snr_m, "dc_plus_snr": denom_snr_p,
        },
        "H1_primary_paired_bond_asymmetry": {
            "D_K_mean": DK_mean, "D_K_se": DK_se, "t_stat": t_H1,
            "p_one_sided_student_t": p_H1_1s, "p_holm": p_holm["H1"],
            "n_blocks_positive": int(np.sum(D_K > 0.0)),
            "ratio_abs_dKm_over_dKp": float(abs(a) / abs(c_v)),
            "significant_at_0p05_holm": bool(p_holm["H1"] < 0.05),
        },
        "H2_secondary_noncircular_compliance_contrast": {
            "M_minus": M_minus, "M_plus": M_plus, "delta_M": dM, "delta_M_se": dM_se,
            "t_stat": t_H2, "p_one_sided_student_t": p_H2_1s, "p_holm": p_holm["H2"],
            "significant_at_0p05_holm": bool(p_holm["H2"] < 0.05),
            "note": (
                "Strictly non-circular (uses measured c_wall=(12 P4_w + P5_w)/13, never F(K)); "
                "delta-method Student-t_{n-1} inference is an asymptotic small-sample approximation; "
                "locked as a distinct verdict from H1."
            ),
        },
        "tangent_linear_dynamical_ablation_Fpp_eq_0": {
            "ablation_equation": "dK/dt = eta * R(K) * [c - F_lin(K)] (retains state-dependent mobility R(K); isolates constitutive curvature F''(K) -> 0 alone)",
            "D_T_mean": DT_mean, "D_T_se": DT_se, "t_stat": t_DT, "p_one_sided_student_t": p_DT_1s,
            "ratio_abs_dTm_over_dTp": float(abs(np.mean(dTm)) / abs(np.mean(dTp))),
            "M_lin_minus": M_lin_m, "M_lin_plus": M_lin_p, "M_lin_diff": M_lin_m - M_lin_p,
            "excess_nonlinear_minus_linear_D_K_minus_D_T": {
                "mean": Dex_mean, "se": Dex_se, "t_stat": t_Dex, "p_one_sided_student_t": p_Dex_1s,
                "n_blocks_positive": int(np.sum(D_excess > 0.0)),
            },
        },
        "module103_part4_fractional_attenuation_check": {
            "frac_asym_living_bond_K": frac_asym_K,
            "frac_asym_tangent_linear_bond_T": frac_asym_T,
            "frac_asym_gain_ratio_G": frac_asym_G,
            "bond_exceeds_gain_attenuation_observed": bool(frac_asym_K > frac_asym_G),
            "nonlinear_exceeds_tangent_linear_observed": bool(frac_asym_K > frac_asym_T),
        },
    }


def run_part_b2_paired_bond_asymmetry(clr: exp100b.MultiGroupCLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()
    n_blocks = 12
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blocks = list(ex.map(lambda idx: _run_one_b2_block(clr, idx), range(n_blocks)))

    primary_t16 = _analyze_b2_window(blocks, "tail16", "primary_all12_tail16")
    sens_t24 = _analyze_b2_window(blocks, "tail24", "sensitivity_all12_tail24")
    stat_blocks = [b for b in blocks if b["all_living_arms_stationary"]]
    sens_stat = _analyze_b2_window(stat_blocks, "tail16", "sensitivity_stationary_only_tail16")

    all_sweeps_match = all(b["all_9_arms_sweeps_exact_match"] for b in blocks)
    h1 = primary_t16["H1_primary_paired_bond_asymmetry"]
    h2 = primary_t16["H2_secondary_noncircular_compliance_contrast"]
    ab = primary_t16["tangent_linear_dynamical_ablation_Fpp_eq_0"]
    elapsed = time.perf_counter() - t0
    print(
        f"[B2] done in {elapsed:.1f}s | n={n_blocks} (all_stat={len(stat_blocks)}, sweeps_ok={all_sweeps_match}) | "
        f"H1 D_K={h1['D_K_mean']:.5f}±{h1['D_K_se']:.5f} (t={h1['t_stat']:.2f}, p_Holm={h1['p_holm']:.5f}) | "
        f"H2 dM={h2['delta_M']:+.4f}±{h2['delta_M_se']:.4f} (t={h2['t_stat']:.2f}, p_Holm={h2['p_holm']:.4f}) | "
        f"Ablation D_T={ab['D_T_mean']:.5f}, D_K-D_T={ab['excess_nonlinear_minus_linear_D_K_minus_D_T']['mean']:+.5f}±{ab['excess_nonlinear_minus_linear_D_K_minus_D_T']['se']:.5f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "design": {
            "L": 3, "N5": 7, "xi_geom": 6.5, "h": 0.075,
            "n_blocks": n_blocks, "n_base_epochs": 72, "n_cont_epochs": 40,
            "primary_tail_epochs": 16, "sensitivity_tail_epochs": 24,
            "cloned_arms_per_block": ["L0", "Lm", "Lp", "F0", "Fm", "Fp", "T0", "Tm", "Tp"],
        },
        "all_9_arms_sweeps_exact_match": all_sweeps_match,
        "n_blocks_base_stationary": int(sum(1 for b in blocks if b["base_stationary_alive"])),
        "n_blocks_all_living_stationary": len(stat_blocks),
        "primary_all12_tail16": primary_t16,
        "sensitivity_all12_tail24": sens_t24,
        "sensitivity_stationary_only_tail16": sens_stat,
        "per_block_summary": [
            {
                "block_idx": b["block_idx"],
                "base_stationary": b["base_stationary_alive"],
                "all_living_stationary": b["all_living_arms_stationary"],
                "sweeps_match": b["all_9_arms_sweeps_exact_match"],
                "D_K_tail16": float(
                    2.0 * b["arms"]["L0"]["tail16"]["K_wall_post"]
                    - b["arms"]["Lm"]["tail16"]["K_wall_post"]
                    - b["arms"]["Lp"]["tail16"]["K_wall_post"]
                ),
                "D_T_tail16": float(
                    2.0 * b["arms"]["T0"]["tail16"]["K_wall_post"]
                    - b["arms"]["Tm"]["tail16"]["K_wall_post"]
                    - b["arms"]["Tp"]["tail16"]["K_wall_post"]
                ),
                "L0_status": b["arms"]["L0"]["status"],
                "Lm_status": b["arms"]["Lm"]["status"],
                "Lp_status": b["arms"]["Lp"]["status"],
            }
            for b in blocks
        ],
    }


# ==============================================================================
# FIGURE 121 — 4-PANEL PUBLICATION DIAGNOSTIC
# ==============================================================================

def make_figure(b1: dict, b2: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.5), dpi=160)

    # Panel A: Direct Non-Perturbative Heavy Shift (A_eq,lat - A_bare) vs EXP-LP-103A 1-Loop T_open
    ax = axes[0, 0]
    runs = b1["five_dim_L4_runs"]
    slabs = [
        ("SU(4) N₈\n(cutoff-elig.)", "L4_SU4_N8_xi6_Liv_PG_Cold"),
        ("Chiral d=4 N₈\n(2-field)", "L4_Chiral_N8_xi6_Liv_PG_Cold"),
        ("SU(2) N₄\n(mech. ctrl)", "L4_SU2_N4_xi6_Liv_PG_Cold"),
    ]
    x = np.arange(len(slabs))
    w = 0.25
    t_pred = [runs[k]["nonpert_calibration"]["ref_103A_T_open"] for _, k in slabs]
    d_p0 = [runs[k]["nonpert_calibration"]["direct_heavy_shift_P0"] for _, k in slabs]
    e_p0 = [runs[k]["nonpert_calibration"]["from_P0"]["se_joint"] for _, k in slabs]
    d_pf = [runs[k]["nonpert_calibration"]["direct_heavy_shift_flow"] for _, k in slabs]
    e_pf = [runs[k]["nonpert_calibration"]["from_P0_flow"]["se_joint"] for _, k in slabs]
    ax.bar(x - w, t_pred, w, color="#4C78A8", label="EXP-LP-103A 1-loop T_open")
    ax.bar(x, d_p0, w, yerr=e_p0, capsize=4, color="#F58518", label="Non-pert L=4 (P₀ hex)")
    ax.bar(x + w, d_pf, w, yerr=e_pf, capsize=4, color="#54A24B", label="Non-pert L=4 (Wilson flow)")
    ax.axhline(0.0, color="black", ls="--", lw=1.1, label="Zero-heavy naive baseline")
    min_a = min(t_pred + [d - e for d, e in zip(d_p0, e_p0)] + [d - e for d, e in zip(d_pf, e_pf)])
    ax.set_ylim(min_a * 1.32, 1.4)
    ax.set_xticks(x); ax.set_xticklabels([lbl for lbl, _ in slabs], fontsize=8.5)
    ax.set_ylabel("Heavy KK shift ΔA = A_eq,4D,lat − A_bare")
    ax.set_title("B1: Non-Perturbative L=4 Heavy KK Shift vs 1-Loop T_open")
    ax.legend(fontsize=7.4, loc="lower right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Non-Perturbative A_MSbar Across Living vs Profile-Frozen vs Uniform-Frozen Controls
    ax = axes[0, 1]
    groups = [
        ("SU(4) N₈\n(Cold)", "L4_SU4_N8_xi6_Liv_PG_Cold", "L4_SU4_N8_xi6_FrzProf_Cold", "L4_SU4_N8_xi6_FrzUnif_Cold"),
        ("Chiral N₈\n(2-field)", "L4_Chiral_N8_xi6_Liv_PG_Cold", "L4_Chiral_N8_xi6_FrzProf_Cold", "L4_Chiral_N8_xi6_FrzUnif_Cold"),
        ("SU(2) N₄\n(ctrl)", "L4_SU2_N4_xi6_Liv_PG_Cold", "L4_SU2_N4_xi6_FrzProf_Cold", "L4_SU2_N4_xi6_FrzUnif_Cold"),
    ]
    xg = np.arange(len(groups))
    v_liv = [runs[a]["nonpert_calibration"]["A_MSbar_flow"] for _, a, _, _ in groups]
    v_prf = [runs[b]["nonpert_calibration"]["A_MSbar_flow"] for _, _, b, _ in groups]
    v_uni = [runs[c]["nonpert_calibration"]["A_MSbar_flow"] for _, _, _, c in groups]
    ax.bar(xg - w, v_liv, w, color="#E45756", label="Living (dK/dt ≠ 0)")
    ax.bar(xg, v_prf, w, color="#72B7B2", label="Profile-Frozen (dK/dt = 0)")
    ax.bar(xg + w, v_uni, w, color="#BAB0AC", label="Uniform-Frozen (dK/dt = 0)")
    for i, vl in enumerate(v_liv):
        ax.text(i - w, vl + 1.4, f"{vl:.1f}", ha="center", fontsize=8, fontweight="bold")
    ax.set_ylim(0, max(v_liv + v_prf + v_uni) * 1.32)
    ax.set_xticks(xg); ax.set_xticklabels([g[0] for g in groups], fontsize=8.5)
    ax.set_ylabel("Calibrated A_MSbar (Wilson flow + 1-loop 4D)")
    ax.set_title("B1: L=4 Calibrated A_MSbar & Electroweak–Color Gap")
    ax.legend(fontsize=7.4, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Paired 12-Block Direct Living-Bond Asymmetry (Nonlinear vs Curvature-Only Tangent-Linear Ablation)
    ax = axes[1, 0]
    p16 = b2["primary_all12_tail16"]
    m = p16["means"]
    cats_b = ["Living (F'' > 0)\n|ΔK(−h)| vs |ΔK(+h)|", "Curvature-Ablated (F''=0, R(K))\n|ΔK(−h)| vs |ΔK(+h)|"]
    xb = np.arange(2)
    wb = 0.32
    neg_v = [abs(m["dK_minus"]), abs(m["dT_minus"])]
    pos_v = [abs(m["dK_plus"]), abs(m["dT_plus"])]
    ax.bar(xb - wb / 2, neg_v, wb, color="#E45756", label="Pull h = −0.075 (toward cliff)")
    ax.bar(xb + wb / 2, pos_v, wb, color="#4C78A8", label="Push h = +0.075 (away from cliff)")
    for i in range(2):
        ax.text(i - wb / 2, neg_v[i] + 0.0018, f"{neg_v[i]:.4f}", ha="center", fontsize=8)
        ax.text(i + wb / 2, pos_v[i] + 0.0018, f"{pos_v[i]:.4f}", ha="center", fontsize=8)
    ax.set_ylim(0, max(neg_v + pos_v) * 1.36)
    ax.set_xticks(xb); ax.set_xticklabels(cats_b, fontsize=8.5)
    ax.set_ylabel("Mean wall bond displacement |ΔK_wall|")
    ax.set_title(
        f"B2 (H1): 12-Block Paired Bond Asymmetry (t₁₁={p16['H1_primary_paired_bond_asymmetry']['t_stat']:.2f}, "
        f"p_Holm={p16['H1_primary_paired_bond_asymmetry']['p_holm']:.4f})"
    )
    ax.legend(fontsize=7.6, loc="upper right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Non-Circular Compliance (H2) & Module 103 Fractional Attenuation (Bond vs Gain)
    ax = axes[1, 1]
    fa = p16["module103_part4_fractional_attenuation_check"]
    h2 = p16["H2_secondary_noncircular_compliance_contrast"]
    labs_d = ["Living bond\nfrac. asym.", "Curvature-ablated\nbond frac. asym.", "Gain ratio G\nfrac. asym."]
    vals_d = [
        100.0 * fa["frac_asym_living_bond_K"],
        100.0 * fa["frac_asym_tangent_linear_bond_T"],
        100.0 * fa["frac_asym_gain_ratio_G"],
    ]
    cols_d = ["#E45756", "#F58518", "#4C78A8"]
    ax.bar(np.arange(3), vals_d, width=0.52, color=cols_d)
    for i, vd in enumerate(vals_d):
        ax.text(i, vd + 0.45, f"{vd:.2f}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(min(0.0, min(vals_d) - 1.5), max(vals_d) * 1.30)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xticks(np.arange(3)); ax.set_xticklabels(labs_d, fontsize=8.5)
    ax.set_ylabel("Signed fractional asymmetry (%)")
    ax.set_title(
        f"B2 (Part 4 & H2): Attenuation & Compliance ΔM={h2['delta_M']:+.3f}±{h2['delta_M_se']:.3f}"
    )
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER & 8 PREREGISTERED AUDIT GATES
# ==============================================================================

def main() -> None:
    t0 = time.perf_counter()
    git_head, git_dirty = git_info()
    print(f"=== EXP-LP-103B: Cross-Group L=4 Open-Slab Calibration & 12-Block Living-Bond Asymmetry (threads={MAX_WORKERS}) ===", flush=True)

    d103a = json.loads(LOCKED_103A.read_text())
    clr = exp100b.MultiGroupCLRSolver(exp075)

    b0 = run_part_b0_self_tests()
    b1 = run_part_b1_cross_group_L4(clr, d103a)
    b2 = run_part_b2_paired_bond_asymmetry(clr)
    make_figure(b1, b2)

    runs = b1["five_dim_L4_runs"]
    p16 = b2["primary_all12_tail16"]
    h1 = p16["H1_primary_paired_bond_asymmetry"]
    h2 = p16["H2_secondary_noncircular_compliance_contrast"]
    fa = p16["module103_part4_fractional_attenuation_check"]

    # Strict audit-integrity gates (keeping technical integrity cleanly separated from physical outcomes!)
    gates = {
        "G1_b0_cross_group_gauge_flow_polar_and_equipartition": bool(b0["all_b0_tests_pass"]),
        "G2_b1_both_L4_ladders_monotone_and_no_extrapolation": bool(
            b1["su2_ladder_strictly_monotone"]
            and b1["su4_ladder_strictly_monotone"]
            and all(
                r["nonpert_calibration"]["from_P0"]["in_monotone_range"]
                and r["nonpert_calibration"]["from_P0_flow"]["in_monotone_range"]
                and r["zeromode"]["branch_failures"] == 0
                for r in runs.values()
            )
        ),
        "G3_b1_all_three_living_L4_slabs_alive_cold_and_hot": bool(
            all(
                runs[k]["stationarity_status"] in ("stationary_alive", "alive_drifting")
                and runs[k]["K_wall_final"] > 0.5
                for k in (
                    "L4_SU4_N8_xi6_Liv_PG_Cold", "L4_SU4_N8_xi6_Liv_PG_Hot",
                    "L4_Chiral_N8_xi6_Liv_PG_Cold", "L4_Chiral_N8_xi6_Liv_PG_Hot",
                    "L4_SU2_N4_xi6_Liv_PG_Cold", "L4_SU2_N4_xi6_Liv_PG_Hot",
                )
            )
        ),
        "G4_b1_joint_bootstrap_finite_and_hot_cold_recorded": bool(
            all(
                r["nonpert_calibration"]["from_P0"]["n_boot_valid"] >= 900
                and r["nonpert_calibration"]["from_P0_flow"]["n_boot_valid"] >= 900
                for r in runs.values()
            )
        ),
        "G5_b1_two_field_chiral_LR_symmetry_and_control_spread_finite": bool(
            runs["L4_Chiral_N8_xi6_Liv_PG_Cold"]["zeromode"]["lr_block_abs_diff_mean"] < 0.02
            and math.isfinite(b1["nonpert_electroweak_color_gap_N8_xi6"]["gap_flow"])
        ),
        "G6_b2_all_12_blocks_9_arms_exact_sweep_match": bool(
            b2["all_9_arms_sweeps_exact_match"]
            and b2["n_blocks_base_stationary"] >= 6
        ),
        "G7_b2_alignment_denominators_resolved_and_finite": bool(
            p16["means"]["dc_minus_snr"] > 10.0
            and p16["means"]["dc_plus_snr"] > 10.0
            and math.isfinite(h1["t_stat"])
            and math.isfinite(h2["t_stat"])
        ),
        "G8_b2_clean_noncircular_reporting_and_sensitivities_complete": bool(
            b2["sensitivity_all12_tail24"]["n_blocks"] == 12
            and "n_blocks" in b2["sensitivity_stationary_only_tail16"]
            and math.isfinite(b2["primary_all12_tail16"]["tangent_linear_dynamical_ablation_Fpp_eq_0"]["D_T_mean"])
        ),
    }
    all_passed = all(gates.values())
    elapsed = time.perf_counter() - t0

    payload = {
        "experiment": "EXP-LP-103B",
        "title": "Non-Perturbative L=4 Cross-Group/Cross-Thickness Open-Slab Calibration & 12-Block Paired Living-Bond Asymmetry / Compliance / Tangent-Linear Ablation",
        "lean_module": str(MOD103_LEAN.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(MOD103_LEAN),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D),
            "exp_lp103a_results.json": sha256_file(LOCKED_103A),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_passed else "AUDIT_FAIL",
            "physics_outcomes": {
                "B1_SU4_N8_A_MSbar_P0_flow": [
                    runs["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_P0"],
                    runs["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"],
                ],
                "B1_Chiral_N8_A_MSbar_P0_flow": [
                    runs["L4_Chiral_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_P0"],
                    runs["L4_Chiral_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"],
                ],
                "B1_SU2_N4_A_MSbar_P0_flow": [
                    runs["L4_SU2_N4_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_P0"],
                    runs["L4_SU2_N4_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"],
                ],
                "B1_nonpert_gap_Chiral_minus_SU4_flow": b1["nonpert_electroweak_color_gap_N8_xi6"]["gap_flow"],
                "B1_heavy_shift_beats_zero_heavy_all3": bool(
                    all(
                        runs[k]["nonpert_calibration"]["beats_zero_heavy_baseline_both"]
                        for k in ("L4_SU4_N8_xi6_Liv_PG_Cold", "L4_Chiral_N8_xi6_Liv_PG_Cold", "L4_SU2_N4_xi6_Liv_PG_Cold")
                    )
                ),
                "B2_H1_primary_bond_asymmetry_sig_0p05_holm": h1["significant_at_0p05_holm"],
                "B2_H2_secondary_compliance_contrast_sig_0p05_holm": h2["significant_at_0p05_holm"],
                "B2_H2_compliance_point_estimate_positive": bool(h2["delta_M"] > 0.0),
                "B2_bond_exceeds_gain_fractional_attenuation": fa["bond_exceeds_gain_attenuation_observed"],
                "B2_nonlinear_exceeds_tangent_linear_point_est": fa["nonlinear_exceeds_tangent_linear_observed"],
            },
        },
        "gates": gates,
        "all_gates_passed": all_passed,
        "parts": {
            "b0_cross_group_unit_self_tests": b0,
            "b1_cross_group_L4_openslab_calibration": b1,
            "b2_paired_12block_bond_asymmetry_compliance_and_ablation": b2,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    json_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{json_sha}  {OUT_JSON.name}\n")

    print(f"=== EXP-LP-103B DONE in {elapsed:.1f}s | all_gates_passed={all_passed} ({sum(gates.values())}/{len(gates)}) | dirty={git_dirty} ===", flush=True)
    for k, v in gates.items():
        print(f"  {k}: {v}")
    assert all_passed, f"EXP-LP-103B gates failed: {[k for k, v in gates.items() if not v]}"


if __name__ == "__main__":
    main()

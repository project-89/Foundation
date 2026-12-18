#!/usr/bin/env python3
"""
EXP-LP-106B — Preregistered 8-Block x 3-Regime x 2x2 Factorial (L, W, B, T)
Living-Curvature Decomposition & Zero-Feedback Local Nonlinear Wall Replay Null
================================================================================

Strictly paired with Lean 4 Module 106
(`Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean`)
and `EXP-LP-106A`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked head-to-head
across the exact 2x2 curvature factorial (all retaining exact state-dependent mobility R(K) and
identical cloned baseline states, sweep budgets, and Philox4x32-10 counter streams under Directive #0):
  - L (`Living_All`):               wall slices {0,6} nonlinear + non-wall-horizontal {1..5, v=0..5} nonlinear
  - W (`Wall_Nonlinear_Only`):      wall slices {0,6} nonlinear + non-wall-horizontal {1..5, v=0..5} tangent-linear
  - B (`NonWallHoriz_Nonlinear`):   wall slices {0,6} tangent-linear + non-wall-horizontal {1..5, v=0..5} nonlinear
  - T (`Tangent_All`):              all slices and vertical bonds tangent-linear (F'' = 0)
PLUS the zero-feedback local open-loop nonlinear wall replay (`X_local_replay`) driving the exact
nonlinear wall CLR update with the recorded T-arm alignment trajectories (zero feedback to gauge field)
to rule out finite-h O(h^2) Taylor-curvature confounds above unity in Q_W / C_0.

Preregistered Gates (Astra Rung 2.11 Co-Design G1-G8):
  - G1: Clean commit check, predecessor digest verification (103A-105B + Mod106), strictly disjoint
        0x106BF... self-test vs 0x106B1... production Philox keys, bit-exact 1-vs-8-thread replay.
  - G2: Exact curvature masks, common baseline tangent jet, spline-vs-55-digit SU(4) character
        derivative cross-check, and exact 2-node / 13-bond linear-algebra J^{-1} fixture check.
  - G3: 24 baselines + 288 factorial continuations + 72 zero-feedback local wall replays with
        identical cloned initial states and exact matched sweep budgets across all 12 arms/regime.
  - G4: Every baseline and continuation arm stationary_alive, unclipped, strictly above K_*=0.7163,
        local f > 0 on all bonds, and strict regime proximity ordering Kw(far) > Kw(mid) > Kw(near) > K_*.
  - G5: All 24 signed denominator families (3 regimes x 4 modes x {-,+}) positive blockwise with
        aggregate SNR >= 5, and all sensitivity windows finite.
  - G6: Exact epochwise discrete tangent-relaxation endpoint identity (< 1e-11) on BOTH B and T
        walls, exact averaged weighted correction reported alongside raw compliance, and replay check.
  - G7: Primary 4-hypothesis conjunction family (H1-H4) on tail32 with common tangent denominator Z_T,
        per-block anchor C_0(K_anchor_wall), conservative-tie exact one-sided paired sign test,
        intersection-union p_j = max p_comp, m=4 Holm-Bonferroni (alpha=0.05), plus distinct
        arm-specific denominator, C_0(K_W0), tail24/tail16/ep25_40, t_7, and ratio-of-means jackknife
        sensitivities.
  - G8: Independent reload of raw serialized per-block arm windows reproducing ALL contrasts,
        sign counts, intersection-union maxima, Holm rank ordering, and Holm-adjusted p-values (< 1e-12).
"""

from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import argparse
import hashlib
import importlib.util
import json
import math
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import binomtest, t as scipy_t

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD106_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"
LOCKED_104A = RESULTS_DIR / "exp_lp104a_results.json"
LOCKED_104B = RESULTS_DIR / "exp_lp104b_results.json"
LOCKED_105A = RESULTS_DIR / "exp_lp105a_results.json"
LOCKED_105B = RESULTS_DIR / "exp_lp105b_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp106b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp106b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig127_exp_lp106b_2x2_curvature_decomposition_and_replay_null.png"


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp105b = _load_module("exp105b_106b", "experiments/lattice_physics/exp_lp105b_native_L4_thin_chiral_court_and_3regime_cliff_scaling.py")
exp105a = exp105b.exp105a
exp104b = exp105b.exp104b
exp100b = exp105b.exp100b
exp075 = exp105b.exp075

MAX_WORKERS = min(8, os.cpu_count() or 4)
RVH_ISO_A4 = float(exp105b.RVH_ISO_A4)
CG_SU4_A4 = float(exp105b.CG_SU4_A4)
K_STAR_SU4 = float(exp105b.K_STAR_SU4)

REGIMES = [
    ("far",  +0.08),
    ("mid",   0.00),
    ("near", -0.08),
]

MODES_2X2 = [
    ("L", True,  True),   # Living_All: wall NL + non-wall-horiz NL
    ("W", True,  False),  # Wall_Nonlinear_Only: wall NL + non-wall-horiz TL
    ("B", False, True),   # NonWallHoriz_Nonlinear: wall TL + non-wall-horiz NL
    ("T", False, False),  # Tangent_All: wall TL + non-wall-horiz TL
]

H_VAL = 0.075
EPS_CAL_H4 = 0.05  # Preregistered practical calibration tolerance for H4: |R_B| < 0.05 * R_L

# Strictly disjoint Philox4x32-10 prefixes (disjoint from 0x104B, 0x105B, 0x106B0 pilot, and B0 self-test 0x106BF)
PREFIX_B0_SELFTEST = 0x106BF0000000
PREFIX_B1_PROD     = 0x106B10000000


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--short"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


def _F_su4_spline(clr: exp100b.MultiGroupCLRSolver, r_eff: float, k: float) -> float:
    return (2.0 * k) / (r_eff * clr.R_fast("SU(4)", k))


def _su4_wall_jet_spline(clr: exp100b.MultiGroupCLRSolver, k: float, r_eff: float = 6.0) -> dict[str, float]:
    """O(h^4) centered finite-difference jet of F(K) = 2K / (r * R_fast(K)) on the simulator spline."""
    dh = 1e-4
    fm2 = _F_su4_spline(clr, r_eff, k - 2.0 * dh)
    fm1 = _F_su4_spline(clr, r_eff, k - dh)
    f0  = _F_su4_spline(clr, r_eff, k)
    fp1 = _F_su4_spline(clr, r_eff, k + dh)
    fp2 = _F_su4_spline(clr, r_eff, k + 2.0 * dh)
    d1 = (-fp2 + 8.0 * fp1 - 8.0 * fm1 + fm2) / (12.0 * dh)
    d2 = (-fp2 + 16.0 * fp1 - 30.0 * f0 + 16.0 * fm1 - fm2) / (12.0 * dh ** 2)
    C0 = d2 / (2.0 * d1 ** 3)
    return {"K": float(k), "F": float(f0), "Fp": float(d1), "Fpp": float(d2), "C0": float(C0)}


# ==============================================================================
# PART B0 — PREDECESSOR DIGESTS, KEY DISJOINTNESS, SPLINE/55-DIGIT & J^{-1} CHECKS
# ==============================================================================

def run_part_b0_self_tests(clr: exp100b.MultiGroupCLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()

    # 1. Predecessor sidecars + Mod 106 Lean digest
    pred_files = [LOCKED_103A, LOCKED_103B, LOCKED_104A, LOCKED_104B, LOCKED_105A, LOCKED_105B]
    pred_digests = {}
    sidecars_ok = True
    for p in pred_files:
        got = sha256_file(p)
        sc = Path(str(p) + ".sha256")
        exp_sha = sc.read_text().strip().split()[0] if sc.exists() else ""
        ok = (got == exp_sha)
        sidecars_ok = sidecars_ok and ok
        pred_digests[p.name] = {"sha256": got, "sidecar_match": ok}
    mod106_sha = sha256_file(MOD106_LEAN) if MOD106_LEAN.exists() else ""

    # 2. Philox4x32-10 1-vs-8-thread deterministic replay using strictly disjoint 0x106BF prefix
    L_c, N5_c = 2, 3
    V_c = L_c ** 4
    bh_c = np.full(N5_c, 1.8, dtype=np.float64)
    bv_c = np.full(N5_c - 1, 30.0, dtype=np.float64)
    b0_probe_key = PREFIX_B0_SELFTEST | 0x0001

    def _probe(_tid: int):
        u = np.zeros(N5_c * V_c * 5 * 32, dtype=np.float64)
        va = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        vb = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        rh = np.zeros(16, dtype=np.int64)
        p4, p5, ah = exp104b._c99_step_su4_cbrng(L_c, N5_c, bh_c, bv_c, 6, 6, 1, b0_probe_key, 5, 0, u, va, vb, rh)
        return p4, p5, ah, u

    r0 = _probe(0)
    with ThreadPoolExecutor(max_workers=8) as ex:
        rs = list(ex.map(_probe, range(8)))
    philox_bit_exact = all(
        np.array_equal(r0[0], r[0]) and np.array_equal(r0[1], r[1]) and r0[2] == r[2] and np.array_equal(r0[3], r[3])
        for r in rs
    )

    # 3. Verify strict key disjointness between B0 self-test and all 8 blocks x (3 base + 1 cont) production keys
    prod_keys = set()
    for b in range(8):
        for r_i in range(3):
            prod_keys.add(PREFIX_B1_PROD | (b << 16) | (r_i << 8) | 0x01)
        prod_keys.add(PREFIX_B1_PROD | (b << 16) | 0x00FF)
    keys_disjoint = (
        len(prod_keys) == 8 * 4
        and b0_probe_key not in prod_keys
        and all((k >> 28) == 0x106B1 for k in prod_keys)
        and (b0_probe_key >> 28) == 0x106BF
    )

    # 4. Spline-vs-55-digit SU(4) character derivative cross-check across the 3 operating wall couplings
    spline_vs_mp55 = {}
    max_rel_Fp = 0.0; max_rel_Fpp = 0.0; max_rel_C0 = 0.0
    for k_test in (1.32, 1.38, 1.43):
        sp = _su4_wall_jet_spline(clr, k_test, 6.0)
        mp55 = exp105a._F_derivs_mp50(exp105a._R_su4_mp50, k_test, 6.0)
        rFp  = abs(sp["Fp"]  - mp55["Fp"])  / abs(mp55["Fp"])
        rFpp = abs(sp["Fpp"] - mp55["Fpp"]) / abs(mp55["Fpp"])
        rC0  = abs(sp["C0"]  - mp55["C0"])  / abs(mp55["C0"])
        max_rel_Fp  = max(max_rel_Fp, rFp)
        max_rel_Fpp = max(max_rel_Fpp, rFpp)
        max_rel_C0  = max(max_rel_C0, rC0)
        spline_vs_mp55[f"K_{k_test:.2f}"] = {
            "spline": sp, "mp55": {k: mp55[k] for k in ("F", "Fp", "Fpp", "C0")},
            "rel_err_Fp": rFp, "rel_err_Fpp": rFpp, "rel_err_C0": rC0,
        }
    spline_checks_ok = bool(max_rel_Fp < 1e-5 and max_rel_Fpp < 5e-4 and max_rel_C0 < 5e-4)

    # 5. Exact Module 106 Part 1 & Part 2 numerical matrix fixture (2-node + 13-bond M-matrix + scalar replay check)
    # 13-bond coupled system (7 horizontal + 6 vertical, symmetric wall pair W={0,6})
    rng_f = np.random.default_rng(10601)
    f_vec = np.array([0.42, 0.55, 0.58, 0.60, 0.58, 0.55, 0.42, 0.50, 0.56, 0.57, 0.57, 0.56, 0.50])
    P_mat = np.zeros((13, 13))
    for i in range(13):
        P_mat[i, i] = 0.08
    for s in range(6):
        P_mat[s, s + 1] = P_mat[s + 1, s] = 0.04
        P_mat[s, 7 + s] = P_mat[7 + s, s] = 0.03
        P_mat[s + 1, 7 + s] = P_mat[7 + s, s + 1] = 0.03
    J_mat = np.diag(f_vec) - P_mat
    G_mat = np.linalg.inv(J_mat)
    b_vec = np.array([0.31, 0.22, 0.20, 0.19, 0.20, 0.22, 0.31, 0.25, 0.21, 0.20, 0.20, 0.21, 0.25])
    u_vec = np.array([0.85, 0.72, 0.68, 0.66, 0.68, 0.72, 0.85, 0.60, 0.58, 0.57, 0.57, 0.58, 0.60])
    q_vec = rng_f.normal(size=13)
    W_mask = np.array([1 if i in (0, 6) else 0 for i in range(13)], dtype=np.float64)
    B_mask = 1.0 - W_mask

    def _asym(m_vec):
        return G_mat @ (m_vec * (u_vec ** 2) - q_vec)

    DL_v, DW_v, DB_v, DT_v = _asym(b_vec), _asym(b_vec * W_mask), _asym(b_vec * B_mask), _asym(np.zeros(13))
    XW_avg = 0.5 * ((DW_v[0] - DT_v[0]) + (DW_v[6] - DT_v[6]))
    XB_avg = 0.5 * ((DB_v[0] - DT_v[0]) + (DB_v[6] - DT_v[6]))
    XL_avg = 0.5 * ((DL_v[0] - DT_v[0]) + (DL_v[6] - DT_v[6]))
    XS_avg = XL_avg - XW_avg - XB_avg
    C0_w_f = b_vec[0] / (2.0 * f_vec[0] ** 3)
    Gamma_pair = f_vec[0] * 0.5 * (G_mat[0, 0] + G_mat[0, 6] + G_mat[6, 0] + G_mat[6, 6])
    QW_f = XW_avg / (2.0 * (f_vec[0] * u_vec[0]) ** 2)
    m_mat_err = float(np.max(np.abs(G_mat @ np.diag(f_vec) - (np.eye(13) + G_mat @ P_mat))))
    fixture_err = max(abs(XS_avg), abs(QW_f / C0_w_f - Gamma_pair), m_mat_err)

    # Scalar zero-feedback finite-h benchmark (Astra's exact example F(1+x)=1/2+x+x^2/2, c=1/2+h, h=0.075)
    # x(h) = -1 + sqrt(1 + 2h); D = 2*0 - x(-h) - x(+h); C0 = 1/2; Q/C0 = D / (2 h^2 * 0.5) = D / h^2
    h_sc = 0.075
    x_p = -1.0 + math.sqrt(1.0 + 2.0 * h_sc)
    x_m = -1.0 + math.sqrt(1.0 - 2.0 * h_sc)
    D_sc = -(x_p + x_m)
    scalar_zero_fb_ratio = D_sc / (h_sc ** 2)  # exact 1.00711550...
    fixture_ok = bool(
        np.all(G_mat >= -1e-15)
        and fixture_err < 1e-13
        and Gamma_pair > 1.0
        and XB_avg > 0.0
        and abs(scalar_zero_fb_ratio - 1.0071155008) < 1e-7
    )

    g1_ok = bool(sidecars_ok and bool(mod106_sha) and philox_bit_exact and keys_disjoint)
    g2_ok = bool(spline_checks_ok and fixture_ok)
    elapsed = time.perf_counter() - t0
    print(
        f"[B0] done in {elapsed:.1f}s | G1={g1_ok} G2={g2_ok} | "
        f"max_rel_C0={max_rel_C0:.2e} fixture_err={fixture_err:.2e} scalar_0fb_Q/C0={scalar_zero_fb_ratio:.7f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "G1_pass": g1_ok,
        "G2_pass": g2_ok,
        "mod106_lean_sha256": mod106_sha,
        "predecessor_sidecars_verified": sidecars_ok,
        "predecessor_digests": pred_digests,
        "philox_106b_domain_bit_exact_1_vs_8": philox_bit_exact,
        "philox_106b_keys_disjoint": keys_disjoint,
        "b0_probe_key": hex(b0_probe_key),
        "spline_vs_mp55_checks": spline_vs_mp55,
        "max_rel_err_Fp": max_rel_Fp,
        "max_rel_err_Fpp": max_rel_Fpp,
        "max_rel_err_C0": max_rel_C0,
        "multislice_13bond_fixture": {
            "max_err": fixture_err, "m_matrix_err": m_mat_err,
            "Gamma_pair": float(Gamma_pair), "QW_over_C0": float(QW_f / C0_w_f),
            "XB_avg": float(XB_avg), "XS_avg": float(XS_avg),
            "scalar_zero_feedback_h0p075_Q_over_C0": float(scalar_zero_fb_ratio),
        },
    }


# ==============================================================================
# PART B1 — 8-BLOCK x 3-REGIME x 2x2 FACTORIAL (L, W, B, T) + LOCAL REPLAY NULL
# ==============================================================================

def _run_su4_2x2_arm(
    clr: exp100b.MultiGroupCLRSolver,
    wall_nl: bool, int_nl: bool, n_epochs: int,
    seed_key: int, epoch_offset: int, delta_0: float, h_val: float,
    init_Kh: np.ndarray, init_Kv: np.ndarray,
    init_U4: np.ndarray, init_VA: np.ndarray, init_VB: np.ndarray,
    lin_params: dict[str, np.ndarray],
    record_cw_series: bool = False,
) -> dict[str, Any]:
    """Matched-sweep L=3, N_5=7, xi=6.5 SU(4) continuation for one 2x2 curvature-mask arm.
      - wall_nl=True:  horizontal wall slices s in {0, 6} use full nonlinear CLR; else tangent-linear.
      - int_nl=True:   non-wall-horizontal bonds (s in {1..5} AND vertical v in {0..5}) use full nonlinear CLR; else tangent-linear.
    All 4 arms retain exact state-dependent mobility R(K) and identical Philox4x32-10 streams.
    """
    L, N5 = 3, 7
    xi_geom = 6.5
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    n_vert = N5 - 1

    Kh = init_Kh.copy(); Kv = init_Kv.copy()
    U4 = init_U4.copy(); VA = init_VA.copy(); VB = init_VB.copy()

    pre_Kw, post_Kw, cw_hist, ia_hist = [], [], [], []
    # Exact epochwise discrete tangent-relaxation quantities (for wall-linear modes B and T)
    keq_w_hist, wcorr_hist, ep_id_err_hist = [], [], []
    rej_hist = np.zeros(16, dtype=np.int64)
    min_applied_bh = 1e9
    min_Kh_seen = 1e9
    min_Kv_seen = 1e9
    any_clipped = False
    total_hb = 0
    total_meas = 0

    for ep in range(n_epochs):
        pre_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        bh = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if Kh[s] > K_cut:
                val = Kh[s] + delta_0 + h_val
                min_applied_bh = min(min_applied_bh, val)
                if val <= 0.0:
                    any_clipped = True
                bh[s] = max(0.0, val)
        bv = np.array([
            (rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        nth, nm = 6, 10
        total_hb += nth + nm; total_meas += nm
        P4, P5, _ = exp104b._c99_step_su4_cbrng(
            L, N5, bh, bv, nth, nm, 0, seed_key, epoch_offset + ep, 2, U4, VA, VB, rej_hist
        )
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        cw_ep = float((12.0 * P4s[0] + P5s[0]) / 13.0)
        cw_hist.append(cw_ep)

        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        dt = eta_dt / 32.0
        Kh_n = np.zeros(N5, dtype=np.float64)
        Kv_n = np.zeros(n_vert, dtype=np.float64)
        keq_s_list, wcorr_s_list, id_err_s_list = [], [], []

        for s in range(N5):
            if not alive_h[s]:
                continue
            is_wall = (s == 0 or s == N5 - 1)
            use_nl = wall_nl if is_wall else int_nl
            r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
            num, den = 12.0 * P4s[s], 12.0
            if s > 0 and alive_v[s - 1]:
                num += P5s[s - 1]; den += 1.0
            if s < n_vert and alive_v[s]:
                num += P5s[s]; den += 1.0
            c_s = num / den
            k_pre_s = float(Kh[s]); k = k_pre_s
            if use_nl:
                for _ in range(32):
                    kn = k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff)
                    if kn <= K_cut:
                        any_clipped = True
                    k = max(0.0, kn)
            else:
                k0 = float(lin_params["Kh0"][s])
                c0 = float(lin_params["ch0"][s])
                f0 = float(lin_params["fh0"][s])
                rho_prod = 1.0
                for _ in range(32):
                    R_k = clr.R_fast("SU(4)", k)
                    rho_prod *= (1.0 - dt * f0 * R_k)
                    kn = k + dt * R_k * (c_s - (c0 + f0 * (k - k0)))
                    if kn <= K_cut:
                        any_clipped = True
                    k = max(0.0, kn)
                if is_wall and k > K_cut:
                    k_eq_s = k0 + (c_s - c0) / f0
                    wcorr_s = -(rho_prod / (1.0 - rho_prod)) * (k - k_pre_s)
                    pred_post = k_eq_s + wcorr_s
                    keq_s_list.append(k_eq_s)
                    wcorr_s_list.append(wcorr_s)
                    id_err_s_list.append(abs(k - pred_post))
            Kh_n[s] = k if k > K_cut else 0.0

        for s in range(n_vert):
            if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5s[s]); k = float(Kv[s])
            if int_nl:
                for _ in range(32):
                    kn = k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v)
                    if kn <= K_cut:
                        any_clipped = True
                    k = max(0.0, kn)
            else:
                k0 = float(lin_params["Kv0"][s])
                c0 = float(lin_params["cv0"][s])
                f0 = float(lin_params["fv0"][s])
                for _ in range(32):
                    kn = k + dt * clr.R_fast("SU(4)", k) * (c_v - (c0 + f0 * (k - k0)))
                    if kn <= K_cut:
                        any_clipped = True
                    k = max(0.0, kn)
            Kv_n[s] = k if k > K_cut else 0.0

        if not wall_nl:
            keq_w_hist.append(float(np.mean(keq_s_list)) if keq_s_list else float("nan"))
            wcorr_hist.append(float(np.mean(wcorr_s_list)) if wcorr_s_list else float("nan"))
            ep_id_err_hist.append(float(max(id_err_s_list)) if id_err_s_list else float("nan"))

        Kh, Kv = Kh_n, Kv_n
        min_Kh_seen = min(min_Kh_seen, float(np.min(Kh)))
        min_Kv_seen = min(min_Kv_seen, float(np.min(Kv)))
        post_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        ia_hist.append(float(CG_SU4_A4 * np.sum(Kh)))

    alive_all = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
    slope_kw = exp100b.ols_slope(post_Kw[-32:])
    slope_ia = exp100b.ols_slope(ia_hist[-32:])
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)

    def _win(lo: int, hi: int) -> dict[str, float]:
        d = {
            "K_wall_post": float(np.mean(post_Kw[lo:hi])),
            "c_wall": float(np.mean(cw_hist[lo:hi])),
            "K_end_minus_start": float(post_Kw[hi - 1] - pre_Kw[lo]),
        }
        if not wall_nl:
            d["K_eq_wall_mean"] = float(np.mean(keq_w_hist[lo:hi]))
            d["weighted_endpoint_corr_mean"] = float(np.mean(wcorr_hist[lo:hi]))
        return d

    out = {
        "wall_nl": wall_nl, "int_nl": int_nl,
        "delta_0": float(delta_0), "h": float(h_val),
        "total_hb": total_hb, "total_meas": total_meas,
        "status": "stationary_alive" if stationary else ("alive_drifting" if alive_all else "collapsed"),
        "min_Kh_seen": float(min_Kh_seen), "min_Kv_seen": float(min_Kv_seen),
        "min_applied_bh": float(min_applied_bh), "any_clipped": any_clipped,
        "min_Kw_above_Kstar": bool(min(post_Kw) > K_STAR_SU4),
        "slope_Kw_last32": float(slope_kw), "slope_ia_last32": float(slope_ia),
        "max_discrete_endpoint_id_err": float(max(ep_id_err_hist)) if ep_id_err_hist else 0.0,
        "windows": {
            "tail32": _win(32, 64),
            "tail24": _win(40, 64),
            "tail16": _win(48, 64),
            "ep25_40": _win(24, 40),
        },
    }
    if record_cw_series:
        out["_cw_series"] = cw_hist
    return out


def _run_zero_feedback_local_wall_replay(
    clr: exp100b.MultiGroupCLRSolver,
    init_Kw_wall: float,
    cw_series: list[float],
) -> dict[str, Any]:
    """Zero-feedback local nonlinear wall replay null (Astra Rung 2.11 strongest additional null):
    Drives the exact 32-substep nonlinear living wall update (r_eff=6.0, retaining exact R(K) mobility
    and starting from the exact regime baseline wall anchor) with the recorded T-arm wall alignment
    trajectory c_w^{(T)}(ep), with ZERO response fed back to the gauge field.
    """
    K_cut = 0.08
    dt = 2.0 / 32.0
    k = float(init_Kw_wall)
    post_kw = []
    any_clipped = False
    for c_ep in cw_series:
        for _ in range(32):
            kn = k + dt * (c_ep * clr.R_fast("SU(4)", k) - 2.0 * k / 6.0)
            if kn <= K_cut:
                any_clipped = True
            k = max(0.0, kn)
        k = k if k > K_cut else 0.0
        post_kw.append(float(k))
    return {
        "any_clipped": any_clipped,
        "min_Kw_above_Kstar": bool(min(post_kw) > K_STAR_SU4),
        "windows": {
            "tail32":  {"K_wall_post": float(np.mean(post_kw[32:64]))},
            "tail24":  {"K_wall_post": float(np.mean(post_kw[40:64]))},
            "tail16":  {"K_wall_post": float(np.mean(post_kw[48:64]))},
            "ep25_40": {"K_wall_post": float(np.mean(post_kw[24:40]))},
        },
    }


def _run_one_block_regime_job(clr: exp100b.MultiGroupCLRSolver, block_idx: int, r_i: int) -> tuple[int, str, dict[str, Any]]:
    """Run one independent (block_idx, regime_idx) job: 72-epoch baseline + 12 cloned 64-epoch arms + 3 local replays."""
    rname, delta_0 = REGIMES[r_i]
    L, N5 = 3, 7
    V = L ** 4
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (6.5 ** 2)
    K_cut = 0.08
    eta_dt = 2.0

    base_key = PREFIX_B1_PROD | (block_idx << 16) | (r_i << 8) | 0x01
    shared_cont_key = PREFIX_B1_PROD | (block_idx << 16) | 0x00FF

    Kh = np.full(N5, clr.K_r7["SU(4)"], dtype=np.float64)
    Kv = np.full(n_vert, clr.K_r7["SU(4)"], dtype=np.float64)
    U4 = np.zeros(N5 * V * 5 * 32, dtype=np.float64)
    VA = np.zeros(n_vert * V * 32, dtype=np.float64)
    VB = np.zeros(n_vert * V * 32, dtype=np.float64)

    base_kw, base_ia = [], []
    min_bh_base = 1e9
    base_clipped = False
    for ep in range(72):
        bh = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if Kh[s] > K_cut:
                val = Kh[s] + delta_0
                min_bh_base = min(min_bh_base, val)
                if val <= 0.0:
                    base_clipped = True
                bh[s] = max(0.0, val)
        bv = np.array([
            (rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        P4, P5, _ = exp104b._c99_step_su4_cbrng(
            L, N5, bh, bv, (28 if ep == 0 else 6), 10, (1 if ep == 0 else 0),
            base_key, ep, (0 if ep == 0 else 2), U4, VA, VB
        )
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
            c_s = num / den; k = float(Kh[s])
            for _ in range(32):
                kn = k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff)
                if kn <= K_cut:
                    base_clipped = True
                k = max(0.0, kn)
            Kh_n[s] = k if k > K_cut else 0.0
        Kv_n = np.zeros(n_vert, dtype=np.float64)
        for s in range(n_vert):
            if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5s[s]); k = float(Kv[s])
            for _ in range(32):
                kn = k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v)
                if kn <= K_cut:
                    base_clipped = True
                k = max(0.0, kn)
            Kv_n[s] = k if k > K_cut else 0.0
        Kh, Kv = Kh_n, Kv_n
        base_kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        base_ia.append(float(CG_SU4_A4 * np.sum(Kh)))

    base_alive = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
    base_slope_kw = exp100b.ols_slope(base_kw[-16:])
    base_slope_ia = exp100b.ols_slope(base_ia[-16:])
    base_stat = bool(base_alive and abs(base_slope_kw) <= 0.004 and abs(base_slope_ia) <= 0.12)
    Kw_base_tail16 = float(np.mean(base_kw[-16:]))
    Kw_anchor = float(0.5 * (Kh[0] + Kh[-1]))

    if (not base_alive) or Kw_anchor <= K_STAR_SU4:
        return block_idx, rname, {
            "delta_0": float(delta_0), "base_key": hex(base_key), "shared_cont_key": hex(shared_cont_key),
            "base_stationary_alive": False, "continuation_available": False,
            "Kw_base_tail16": Kw_base_tail16, "Kw_anchor_wall": Kw_anchor,
        }

    # Exact common baseline tangent jet (shared identically by W, B, T)
    ch0 = np.zeros(N5); fh0 = np.zeros(N5)
    for s in range(N5):
        r_e = 6.0 if (s == 0 or s == N5 - 1) else 7.0
        jet = _su4_wall_jet_spline(clr, float(Kh[s]), r_e)
        ch0[s] = jet["F"]; fh0[s] = jet["Fp"]
    cv0 = np.zeros(n_vert); fv0 = np.zeros(n_vert)
    for s in range(n_vert):
        r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
        jet = _su4_wall_jet_spline(clr, float(Kv[s]), r_v)
        cv0[s] = jet["F"]; fv0[s] = jet["Fp"]
    lin_params = {"Kh0": Kh.copy(), "ch0": ch0, "fh0": fh0, "Kv0": Kv.copy(), "cv0": cv0, "fv0": fv0}
    local_f_pos = bool(np.all(fh0 > 0.0) and np.all(fv0 > 0.0))

    # Wall open-loop C0 at the exact tangent anchor K_anchor_wall
    anchor_jet = _su4_wall_jet_spline(clr, Kw_anchor, 6.0)

    # Run all 12 cloned continuations ({L, W, B, T} x {0, -h, +h})
    arms = {}
    for m_code, w_nl, i_nl in MODES_2X2:
        for h_tag, hv in [("0", 0.0), ("m", -H_VAL), ("p", +H_VAL)]:
            ak = f"{m_code}{h_tag}"
            arms[ak] = _run_su4_2x2_arm(
                clr, w_nl, i_nl, 64, shared_cont_key, 72, delta_0, hv,
                Kh, Kv, U4, VA, VB, lin_params,
                record_cw_series=(m_code == "T"),
            )

    # Zero-feedback local nonlinear wall replay driven by T0, Tm, Tp alignment trajectories
    replays = {}
    for h_tag in ("0", "m", "p"):
        cw_ser = arms[f"T{h_tag}"].pop("_cw_series")
        replays[f"R{h_tag}"] = _run_zero_feedback_local_wall_replay(clr, Kw_anchor, cw_ser)

    # Sensitivity: C0 evaluated at W0 tail32 mean
    w0_jet = _su4_wall_jet_spline(clr, float(arms["W0"]["windows"]["tail32"]["K_wall_post"]), 6.0)

    max_id_err_T = float(max(arms[f"T{h}"]["max_discrete_endpoint_id_err"] for h in ("0", "m", "p")))
    max_id_err_B = float(max(arms[f"B{h}"]["max_discrete_endpoint_id_err"] for h in ("0", "m", "p")))

    rec = {
        "delta_0": float(delta_0), "base_key": hex(base_key), "shared_cont_key": hex(shared_cont_key),
        "base_stationary_alive": base_stat, "base_clipped": base_clipped, "min_bh_base": float(min_bh_base),
        "continuation_available": True, "local_f_all_pos": local_f_pos,
        "Kw_base_tail16": Kw_base_tail16,
        "Kw_anchor_wall": Kw_anchor,
        "f_anchor_wall": anchor_jet["Fp"],
        "b_anchor_wall": anchor_jet["Fpp"],
        "C0_anchor_wall": anchor_jet["C0"],
        "C0_W0_tail32": w0_jet["C0"],
        "all_12_arms_stationary": bool(all(arms[k]["status"] == "stationary_alive" for k in arms)),
        "all_12_arms_no_clip": bool(all(not arms[k]["any_clipped"] for k in arms)),
        "all_12_arms_above_Kstar": bool(all(arms[k]["min_Kw_above_Kstar"] for k in arms)),
        "all_12_arms_sweeps_match": len({(a["total_hb"], a["total_meas"]) for a in arms.values()}) == 1,
        "all_3_replays_ok": bool(all((not replays[k]["any_clipped"]) and replays[k]["min_Kw_above_Kstar"] for k in replays)),
        "max_discrete_endpoint_id_err_T": max_id_err_T,
        "max_discrete_endpoint_id_err_B": max_id_err_B,
        "arms": arms,
        "local_wall_replays": replays,
    }
    print(
        f"  [job b={block_idx} {rname:4s}] Kw_anc={Kw_anchor:.4f} C0={anchor_jet['C0']:.3f} "
        f"stat12={rec['all_12_arms_stationary']} idErr(T={max_id_err_T:.1e},B={max_id_err_B:.1e})",
        flush=True,
    )
    return block_idx, rname, rec


# ==============================================================================
# STATISTICAL ANALYSIS & EXACT RECOMPUTATION ENGINE (G5, G7, G8)
# ==============================================================================

def _metrics_from_raw_regime(reg_d: dict, win_key: str) -> dict[str, float]:
    """Pure function from raw per-block arm windows & replays -> all 2x2 factorial observables."""
    arms = reg_d["arms"]
    reps = reg_d["local_wall_replays"]

    def _dK_dc(code: str) -> tuple[float, float, float, float, float, float]:
        w0 = arms[f"{code}0"]["windows"][win_key]
        wm = arms[f"{code}m"]["windows"][win_key]
        wp = arms[f"{code}p"]["windows"][win_key]
        dKm = float(w0["K_wall_post"] - wm["K_wall_post"])
        dKp = float(wp["K_wall_post"] - w0["K_wall_post"])
        dcm = float(w0["c_wall"] - wm["c_wall"])
        dcp = float(wp["c_wall"] - w0["c_wall"])
        D = dKm - dKp
        m = (dKm / dcm) - (dKp / dcp)
        return dKm, dKp, dcm, dcp, D, m

    dK_Lm, dK_Lp, dc_Lm, dc_Lp, D_L, m_L = _dK_dc("L")
    dK_Wm, dK_Wp, dc_Wm, dc_Wp, D_W, m_W = _dK_dc("W")
    dK_Bm, dK_Bp, dc_Bm, dc_Bp, D_B, m_B = _dK_dc("B")
    dK_Tm, dK_Tp, dc_Tm, dc_Tp, D_T, m_T = _dK_dc("T")

    # Exact endpoint-corrected wall compliance for wall-linear arms B and T
    def _m_corr(code: str, dcm: float, dcp: float) -> float:
        w0 = arms[f"{code}0"]["windows"][win_key]
        wm = arms[f"{code}m"]["windows"][win_key]
        wp = arms[f"{code}p"]["windows"][win_key]
        # K_eq = K_post - weighted_endpoint_corr_mean (exact average of epochwise identity!)
        k0_eq = float(w0["K_wall_post"] - w0["weighted_endpoint_corr_mean"])
        km_eq = float(wm["K_wall_post"] - wm["weighted_endpoint_corr_mean"])
        kp_eq = float(wp["K_wall_post"] - wp["weighted_endpoint_corr_mean"])
        return ((k0_eq - km_eq) / dcm) - ((kp_eq - k0_eq) / dcp)

    m_B_corr = _m_corr("B", dc_Bm, dc_Bp)
    m_T_corr = _m_corr("T", dc_Tm, dc_Tp)

    # Zero-feedback local nonlinear wall replay
    r0 = float(reps["R0"]["windows"][win_key]["K_wall_post"])
    rm = float(reps["Rm"]["windows"][win_key]["K_wall_post"])
    rp = float(reps["Rp"]["windows"][win_key]["K_wall_post"])
    D_loc_rep = (r0 - rm) - (rp - r0)
    X_loc_rep = D_loc_rep - D_T

    # Exact 2x2 telescoping decomposition
    X_L = D_L - D_T
    X_W = D_W - D_T
    X_B = D_B - D_T
    X_S = D_L - D_W - D_B + D_T  # exact synergy = X_L - X_W - X_B

    # Common tangent denominator Z_T (PRIMARY: guarantees exact Q_L = Q_W + Q_B + Q_S!)
    Z_T = dc_Tm ** 2 + dc_Tp ** 2
    Z_W = dc_Wm ** 2 + dc_Wp ** 2
    Z_B = dc_Bm ** 2 + dc_Bp ** 2
    Z_L = dc_Lm ** 2 + dc_Lp ** 2

    Q_L = X_L / Z_T
    Q_W = X_W / Z_T
    Q_B = X_B / Z_T
    Q_S = X_S / Z_T
    Q_loc_rep = X_loc_rep / Z_T

    # Arm-specific denominator sensitivities
    Q_W_arm = X_W / Z_W
    Q_B_arm = X_B / Z_B
    Q_L_arm = X_L / Z_L

    C0_anc = float(reg_d["C0_anchor_wall"])
    C0_w0 = float(reg_d["C0_W0_tail32"])
    Gamma_hat = Q_W / C0_anc
    Gamma_hat_arm = Q_W_arm / C0_anc
    Gamma_hat_C0W0 = Q_W / C0_w0

    R_L = m_L - m_T
    R_W = m_W - m_T
    R_B = m_B - m_T
    R_B_corr = m_B_corr - m_T_corr

    return {
        "K0_L": float(arms["L0"]["windows"][win_key]["K_wall_post"]),
        "Kw_anchor": float(reg_d["Kw_anchor_wall"]),
        "C0_anchor": C0_anc, "C0_W0": C0_w0,
        "D_L": D_L, "D_W": D_W, "D_B": D_B, "D_T": D_T, "D_loc_rep": D_loc_rep,
        "X_L": X_L, "X_W": X_W, "X_B": X_B, "X_S": X_S, "X_loc_rep": X_loc_rep,
        "X_W_minus_replay": X_W - X_loc_rep,
        "Z_T": Z_T, "Z_W": Z_W, "Z_B": Z_B, "Z_L": Z_L,
        "Q_L": Q_L, "Q_W": Q_W, "Q_B": Q_B, "Q_S": Q_S, "Q_loc_rep": Q_loc_rep,
        "Q_W_arm": Q_W_arm, "Q_B_arm": Q_B_arm, "Q_L_arm": Q_L_arm,
        "Gamma_hat": Gamma_hat, "Gamma_hat_arm": Gamma_hat_arm, "Gamma_hat_C0W0": Gamma_hat_C0W0,
        "Gamma_hat_minus_1": Gamma_hat - 1.0,
        "m_L": m_L, "m_W": m_W, "m_B": m_B, "m_T": m_T,
        "m_B_corr": m_B_corr, "m_T_corr": m_T_corr,
        "R_L": R_L, "R_W": R_W, "R_B": R_B, "R_B_corr": R_B_corr,
        "H4_margin": EPS_CAL_H4 * R_L - abs(R_B),
        "dc_Lm": dc_Lm, "dc_Lp": dc_Lp, "dc_Wm": dc_Wm, "dc_Wp": dc_Wp,
        "dc_Bm": dc_Bm, "dc_Bp": dc_Bp, "dc_Tm": dc_Tm, "dc_Tp": dc_Tp,
        "dK_Lm": dK_Lm, "dK_Lp": dK_Lp, "dK_Wm": dK_Wm, "dK_Wp": dK_Wp,
        "dK_Bm": dK_Bm, "dK_Bp": dK_Bp, "dK_Tm": dK_Tm, "dK_Tp": dK_Tp,
    }


def _holm_adjust(pvals: list[float]) -> tuple[list[int], list[float]]:
    m = len(pvals)
    order = [int(i) for i in np.argsort(pvals, kind="mergesort")]
    adj = [0.0] * m
    run_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * float(pvals[idx]))
        run_max = max(run_max, val)
        adj[idx] = run_max
    return order, adj


def _one_sample_pos_test(arr: np.ndarray) -> dict[str, Any]:
    n = len(arr)
    df = n - 1
    k_pos = int(np.sum(arr > 0.0))  # ties conservatively counted as non-positive!
    p_sign = float(binomtest(k_pos, n, 0.5, alternative="greater").pvalue)
    mu = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / math.sqrt(n))
    t_st = mu / se if se > 0.0 else (float("inf") if mu > 0.0 else float("-inf"))
    p_t = float(scipy_t.sf(t_st, df))
    jk = np.array([float(np.mean(np.delete(arr, i))) for i in range(n)], dtype=np.float64)
    se_jk = float(math.sqrt((n - 1.0) / n * np.sum((jk - np.mean(jk)) ** 2)))
    return {
        "mean": mu, "se": se, "se_jackknife": se_jk,
        "min_block": float(np.min(arr)), "max_block": float(np.max(arr)),
        "n_blocks_positive": k_pos, "n_blocks": n,
        "p_sign_exact_one_sided": p_sign,
        "t_stat": t_st, "p_t7_one_sided": p_t,
    }


def analyze_2x2_window_from_raw(raw_blocks: list[dict], win_key: str) -> dict[str, Any]:
    """Complete primary & companion inference from raw per-block custody for a given window."""
    n = len(raw_blocks)
    df = n - 1
    per_r: dict[str, list[dict[str, float]]] = {
        r: [_metrics_from_raw_regime(b["regimes"][r], win_key) for b in raw_blocks]
        for r, _ in REGIMES
    }

    # G5: Verify all 24 signed denominator families positive blockwise AND aggregate SNR >= 5
    denom_snrs = {}
    all_24_denoms_ok = True
    for r, _ in REGIMES:
        for dk in ("dc_Lm", "dc_Lp", "dc_Wm", "dc_Wp", "dc_Bm", "dc_Bp", "dc_Tm", "dc_Tp"):
            arr = np.array([m[dk] for m in per_r[r]], dtype=np.float64)
            mu = float(np.mean(arr))
            se = float(np.std(arr, ddof=1) / math.sqrt(n))
            snr = mu / se if se > 0 else float("inf")
            all_pos = bool(np.all(arr > 0.0))
            denom_snrs[f"{r}_{dk}"] = {"mean": mu, "se": se, "snr": snr, "all_blocks_pos": all_pos}
            if not (all_pos and mu > 0.0 and snr >= 5.0):
                all_24_denoms_ok = False

    # Per-regime summaries + exact ratio-of-means sensitivities
    reg_sums = {}
    for r, d0 in REGIMES:
        ms = per_r[r]
        def _ms(k: str) -> tuple[float, float]:
            a = np.array([m[k] for m in ms], dtype=np.float64)
            return float(np.mean(a)), float(np.std(a, ddof=1) / math.sqrt(n))

        XL_m, XL_se = _ms("X_L"); XW_m, XW_se = _ms("X_W"); XB_m, XB_se = _ms("X_B"); XS_m, XS_se = _ms("X_S")
        Xrep_m, Xrep_se = _ms("X_loc_rep")
        QL_m, QL_se = _ms("Q_L"); QW_m, QW_se = _ms("Q_W"); QB_m, QB_se = _ms("Q_B"); QS_m, QS_se = _ms("Q_S")
        Qrep_m, Qrep_se = _ms("Q_loc_rep")
        G_m, G_se = _ms("Gamma_hat"); Ga_m, Ga_se = _ms("Gamma_hat_arm"); Gw0_m, Gw0_se = _ms("Gamma_hat_C0W0")
        C0_m, C0_se = _ms("C0_anchor")
        RL_m, RL_se = _ms("R_L"); RW_m, RW_se = _ms("R_W"); RB_m, RB_se = _ms("R_B"); RBc_m, RBc_se = _ms("R_B_corr")

        # Ratio-of-means estimands (kept strictly distinct from blockwise means!)
        dcTm_b = float(np.mean([m["dc_Tm"] for m in ms])); dcTp_b = float(np.mean([m["dc_Tp"] for m in ms]))
        ZT_rom = dcTm_b ** 2 + dcTp_b ** 2
        QW_rom = XW_m / ZT_rom
        QB_rom = XB_m / ZT_rom
        QL_rom = XL_m / ZT_rom
        G_rom = QW_rom / C0_m

        reg_sums[r] = {
            "delta_0": d0,
            "Kw_anchor_mean": float(np.mean([m["Kw_anchor"] for m in ms])),
            "K0_L_mean": float(np.mean([m["K0_L"] for m in ms])),
            "C0_anchor_mean": C0_m, "C0_anchor_se": C0_se,
            "X_L_mean": XL_m, "X_L_se": XL_se,
            "X_W_mean": XW_m, "X_W_se": XW_se, "X_W_share_pct": 100.0 * XW_m / XL_m,
            "X_B_mean": XB_m, "X_B_se": XB_se, "X_B_share_pct": 100.0 * XB_m / XL_m,
            "X_S_mean": XS_m, "X_S_se": XS_se, "X_S_share_pct": 100.0 * XS_m / XL_m,
            "X_loc_rep_mean": Xrep_m, "X_loc_rep_se": Xrep_se,
            "Q_L_mean": QL_m, "Q_L_se": QL_se, "Q_L_rom": QL_rom,
            "Q_W_mean": QW_m, "Q_W_se": QW_se, "Q_W_rom": QW_rom,
            "Q_B_mean": QB_m, "Q_B_se": QB_se, "Q_B_rom": QB_rom,
            "Q_S_mean": QS_m, "Q_S_se": QS_se,
            "Q_loc_rep_mean": Qrep_m, "Q_loc_rep_se": Qrep_se,
            "Q_loc_rep_over_C0_mean": float(np.mean([m["Q_loc_rep"] / m["C0_anchor"] for m in ms])),
            "Gamma_hat_mean": G_m, "Gamma_hat_se": G_se, "Gamma_hat_rom": G_rom,
            "Gamma_hat_arm_mean": Ga_m, "Gamma_hat_arm_se": Ga_se,
            "Gamma_hat_C0W0_mean": Gw0_m, "Gamma_hat_C0W0_se": Gw0_se,
            "R_L_mean": RL_m, "R_L_se": RL_se,
            "R_W_mean": RW_m, "R_W_se": RW_se,
            "R_B_mean": RB_m, "R_B_se": RB_se,
            "R_B_corr_mean": RBc_m, "R_B_corr_se": RBc_se,
            "abs_RB_over_RL_ratio": abs(RB_m) / abs(RL_m) if abs(RL_m) > 0 else float("nan"),
            "max_exact_Q_additivity_err": float(max(abs(m["Q_L"] - (m["Q_W"] + m["Q_B"] + m["Q_S"])) for m in ms)),
        }

    # Build the 4 preregistered primary conjunctions (H1-H4)
    def _arr(r: str, k: str) -> np.ndarray:
        return np.array([m[k] for m in per_r[r]], dtype=np.float64)

    conj_specs = {
        "H1_collective_feedback_gain_and_replay_excess": {
            "Gamma_gt_1_far":  _arr("far",  "Gamma_hat_minus_1"),
            "Gamma_gt_1_mid":  _arr("mid",  "Gamma_hat_minus_1"),
            "Gamma_gt_1_near": _arr("near", "Gamma_hat_minus_1"),
            "Gamma_mid_minus_far":  _arr("mid",  "Gamma_hat") - _arr("far", "Gamma_hat"),
            "Gamma_near_minus_mid": _arr("near", "Gamma_hat") - _arr("mid", "Gamma_hat"),
            "XW_minus_replay_far":  _arr("far",  "X_W_minus_replay"),
            "XW_minus_replay_mid":  _arr("mid",  "X_W_minus_replay"),
            "XW_minus_replay_near": _arr("near", "X_W_minus_replay"),
        },
        "H2_nonwall_horiz_curvature_transmission_QB": {
            "QB_pos_far":  _arr("far",  "Q_B"),
            "QB_pos_mid":  _arr("mid",  "Q_B"),
            "QB_pos_near": _arr("near", "Q_B"),
            "QB_mid_minus_far":  _arr("mid",  "Q_B") - _arr("far", "Q_B"),
            "QB_near_minus_mid": _arr("near", "Q_B") - _arr("mid", "Q_B"),
        },
        "H3_wall_channel_QW_monotone_climb": {
            "QW_mid_minus_far":  _arr("mid",  "Q_W") - _arr("far", "Q_W"),
            "QW_near_minus_mid": _arr("near", "Q_W") - _arr("mid", "Q_W"),
        },
        "H4_wall_linear_calibration_bound_RB": {
            "RL_pos_far":  _arr("far",  "R_L"),
            "RL_pos_mid":  _arr("mid",  "R_L"),
            "RL_pos_near": _arr("near", "R_L"),
            "eps_RL_minus_abs_RB_far":  _arr("far",  "H4_margin"),
            "eps_RL_minus_abs_RB_mid":  _arr("mid",  "H4_margin"),
            "eps_RL_minus_abs_RB_near": _arr("near", "H4_margin"),
        },
    }

    h_keys = list(conj_specs.keys())
    hyps = {}
    p_iu_sign_list = []
    p_iu_t7_list = []
    for hk in h_keys:
        comps = {ck: _one_sample_pos_test(carr) for ck, carr in conj_specs[hk].items()}
        p_iu_s = max(v["p_sign_exact_one_sided"] for v in comps.values())
        p_iu_t = max(v["p_t7_one_sided"] for v in comps.values())
        p_iu_sign_list.append(p_iu_s)
        p_iu_t7_list.append(p_iu_t)
        hyps[hk] = {
            "n_components": len(comps),
            "components": comps,
            "p_iu_sign_exact": p_iu_s,
            "p_iu_t7_companion": p_iu_t,
        }

    order_s, holm_s = _holm_adjust(p_iu_sign_list)
    order_t, holm_t = _holm_adjust(p_iu_t7_list)
    for idx, hk in enumerate(h_keys):
        hyps[hk]["p_holm_sign_primary"] = holm_s[idx]
        hyps[hk]["sig_0p05_holm_sign_primary"] = bool(holm_s[idx] < 0.05)
        hyps[hk]["p_holm_t7_companion"] = holm_t[idx]
        hyps[hk]["sig_0p05_holm_t7_companion"] = bool(holm_t[idx] < 0.05)

    # Sensitivity checks: arm-specific denominators, C0(K_W0), and ratio-of-means delete-1 jackknife for Gamma_hat & QB
    sens_checks = {
        "Gamma_arm_denom_mid_minus_far":  _one_sample_pos_test(_arr("mid",  "Gamma_hat_arm")  - _arr("far", "Gamma_hat_arm")),
        "Gamma_arm_denom_near_minus_mid": _one_sample_pos_test(_arr("near", "Gamma_hat_arm")  - _arr("mid", "Gamma_hat_arm")),
        "Gamma_C0W0_mid_minus_far":       _one_sample_pos_test(_arr("mid",  "Gamma_hat_C0W0") - _arr("far", "Gamma_hat_C0W0")),
        "Gamma_C0W0_near_minus_mid":      _one_sample_pos_test(_arr("near", "Gamma_hat_C0W0") - _arr("mid", "Gamma_hat_C0W0")),
        "QB_arm_denom_mid_minus_far":     _one_sample_pos_test(_arr("mid",  "Q_B_arm") - _arr("far", "Q_B_arm")),
        "QB_arm_denom_near_minus_mid":    _one_sample_pos_test(_arr("near", "Q_B_arm") - _arr("mid", "Q_B_arm")),
        "QS_synergy_far":  _one_sample_pos_test(_arr("far",  "Q_S")),
        "QS_synergy_mid":  _one_sample_pos_test(_arr("mid",  "Q_S")),
        "QS_synergy_near": _one_sample_pos_test(_arr("near", "Q_S")),
    }

    def _rom_jk_step(kind: str, r_hi: str, r_lo: str) -> dict[str, float]:
        def _ev(idxs: list[int]) -> float:
            vals = {}
            for r in (r_hi, r_lo):
                sub = [per_r[r][i] for i in idxs]
                zt = float(np.mean([m["dc_Tm"] for m in sub])) ** 2 + float(np.mean([m["dc_Tp"] for m in sub])) ** 2
                if kind == "Gamma":
                    vals[r] = (float(np.mean([m["X_W"] for m in sub])) / zt) / float(np.mean([m["C0_anchor"] for m in sub]))
                else:
                    vals[r] = float(np.mean([m["X_B"] for m in sub])) / zt
            return vals[r_hi] - vals[r_lo]
        full = _ev(list(range(n)))
        jks = np.array([_ev([j for j in range(n) if j != i]) for i in range(n)], dtype=np.float64)
        se_jk = float(math.sqrt((n - 1.0) / n * np.sum((jks - np.mean(jks)) ** 2)))
        t_jk = full / se_jk if se_jk > 0 else float("inf")
        return {"diff_rom": full, "se_jk": se_jk, "t_jk": t_jk, "p_t7_jk_one_sided": float(scipy_t.sf(t_jk, df))}

    rom_sens = {
        "Gamma_near_minus_mid": _rom_jk_step("Gamma", "near", "mid"),
        "Gamma_mid_minus_far":  _rom_jk_step("Gamma", "mid",  "far"),
        "QB_near_minus_mid":    _rom_jk_step("QB",    "near", "mid"),
        "QB_mid_minus_far":     _rom_jk_step("QB",    "mid",  "far"),
    }

    # Descriptive exact additive log-decomposition of total Q_L amplification from far -> near
    QL_f, QL_n = reg_sums["far"]["Q_L_mean"], reg_sums["near"]["Q_L_mean"]
    C0_f, C0_n = reg_sums["far"]["C0_anchor_mean"], reg_sums["near"]["C0_anchor_mean"]
    QW_f, QW_n = reg_sums["far"]["Q_W_mean"], reg_sums["near"]["Q_W_mean"]
    QB_f, QB_n = reg_sums["far"]["Q_B_mean"], reg_sums["near"]["Q_B_mean"]
    QS_f, QS_n = reg_sums["far"]["Q_S_mean"], reg_sums["near"]["Q_S_mean"]
    Gf_eff, Gn_eff = QW_f / C0_f, QW_n / C0_n
    tot_log = math.log(QL_n / QL_f)
    loc_log = math.log(C0_n / C0_f)
    fb_log  = math.log(Gn_eff / Gf_eff)
    int_log = math.log((1.0 + QB_n / QW_n) / (1.0 + QB_f / QW_f))
    syn_log = math.log((1.0 + QS_n / (QW_n + QB_n)) / (1.0 + QS_f / (QW_f + QB_f)))
    log_decomp = {
        "QL_near_over_far": QL_n / QL_f,
        "ln_total": tot_log,
        "ln_local_C0": loc_log,           "pct_local_C0": 100.0 * loc_log / tot_log,
        "ln_collective_Gamma": fb_log,    "pct_collective_Gamma": 100.0 * fb_log / tot_log,
        "ln_nonwall_interior": int_log,   "pct_nonwall_interior": 100.0 * int_log / tot_log,
        "ln_higher_order_syn": syn_log,   "pct_higher_order_syn": 100.0 * syn_log / tot_log,
        "closure_err": abs(tot_log - (loc_log + fb_log + int_log + syn_log)),
    }

    return {
        "window": win_key, "n_blocks": n, "df": df,
        "all_24_denominators_valid_pos_and_snr_ge_5": all_24_denoms_ok,
        "denominator_snrs_24": denom_snrs,
        "by_regime": reg_sums,
        "holm_sign_rank_order": [h_keys[i] for i in order_s],
        "holm_t7_rank_order":   [h_keys[i] for i in order_t],
        "hypotheses": hyps,
        "descriptive_log_amplification_far_to_near": log_decomp,
        "sensitivities_blockwise": sens_checks,
        "sensitivities_ratio_of_means_jk": rom_sens,
    }


def run_part_b1_2x2_sweep(clr: exp100b.MultiGroupCLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()
    jobs = [(b, r_i) for b in range(8) for r_i in range(3)]
    block_map: dict[int, dict[str, Any]] = {
        b: {"block_idx": b, "shared_cont_key": hex(PREFIX_B1_PROD | (b << 16) | 0x00FF), "regimes": {}}
        for b in range(8)
    }
    print(f"[B1] launching {len(jobs)} independent (block, regime) jobs on {MAX_WORKERS} workers ...", flush=True)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(_run_one_block_regime_job, clr, b, r_i) for b, r_i in jobs]
        for fut in futs:
            b, rname, rec = fut.result()
            block_map[b]["regimes"][rname] = rec
    raw_blocks = [block_map[b] for b in range(8)]

    all_base_stat = all(b["regimes"][r]["base_stationary_alive"] for b in raw_blocks for r, _ in REGIMES)
    all_arms_stat = all(b["regimes"][r]["all_12_arms_stationary"] for b in raw_blocks for r, _ in REGIMES)
    all_no_clip = all((not b["regimes"][r]["base_clipped"]) and b["regimes"][r]["all_12_arms_no_clip"] for b in raw_blocks for r, _ in REGIMES)
    all_above_kstar = all(b["regimes"][r]["all_12_arms_above_Kstar"] for b in raw_blocks for r, _ in REGIMES)
    all_local_f_pos = all(b["regimes"][r]["local_f_all_pos"] for b in raw_blocks for r, _ in REGIMES)
    all_sw_ok = all(b["regimes"][r]["all_12_arms_sweeps_match"] for b in raw_blocks for r, _ in REGIMES)
    all_rep_ok = all(b["regimes"][r]["all_3_replays_ok"] for b in raw_blocks for r, _ in REGIMES)
    max_id_err_T = max(b["regimes"][r]["max_discrete_endpoint_id_err_T"] for b in raw_blocks for r, _ in REGIMES)
    max_id_err_B = max(b["regimes"][r]["max_discrete_endpoint_id_err_B"] for b in raw_blocks for r, _ in REGIMES)
    kw_anc_means = {r: float(np.mean([b["regimes"][r]["Kw_anchor_wall"] for b in raw_blocks])) for r, _ in REGIMES}
    proximity_ordered = bool(kw_anc_means["far"] > kw_anc_means["mid"] > kw_anc_means["near"] > K_STAR_SU4)

    prim_t32 = analyze_2x2_window_from_raw(raw_blocks, "tail32")
    sens_t24 = analyze_2x2_window_from_raw(raw_blocks, "tail24")
    sens_t16 = analyze_2x2_window_from_raw(raw_blocks, "tail16")
    sens_2540 = analyze_2x2_window_from_raw(raw_blocks, "ep25_40")

    elapsed = time.perf_counter() - t0
    print(f"[B1] done in {elapsed:.1f}s | Kw_anc={kw_anc_means} | idErr(T={max_id_err_T:.2e}, B={max_id_err_B:.2e})", flush=True)
    for hk, hv in prim_t32["hypotheses"].items():
        print(f"  {hk}: p_iu_sign={hv['p_iu_sign_exact']:.5f}, p_holm_sign={hv['p_holm_sign_primary']:.5f}, p_holm_t7={hv['p_holm_t7_companion']:.2e}, SIG={hv['sig_0p05_holm_sign_primary']}", flush=True)

    return {
        "elapsed_s": elapsed,
        "n_blocks": 8, "n_regimes": 3, "n_cloned_arms_per_regime": 12,
        "total_baselines": 24, "total_continuations": 288, "total_local_replays": 72,
        "all_base_stationary": all_base_stat,
        "all_288_arms_stationary": all_arms_stat,
        "all_no_clipping": all_no_clip,
        "all_above_Kstar": all_above_kstar,
        "all_local_f_pos": all_local_f_pos,
        "all_sweeps_exact_matched": all_sw_ok,
        "all_72_replays_ok": all_rep_ok,
        "kw_anchor_means_by_regime": kw_anc_means,
        "proximity_strictly_ordered": proximity_ordered,
        "max_discrete_endpoint_id_err_T": max_id_err_T,
        "max_discrete_endpoint_id_err_B": max_id_err_B,
        "both_B_and_T_endpoint_id_lt_1e11": bool(max_id_err_T < 1e-11 and max_id_err_B < 1e-11),
        "primary_tail32": prim_t32,
        "sensitivity_tail24": sens_t24,
        "sensitivity_tail16": sens_t16,
        "sensitivity_ep25_40": sens_2540,
        "raw_per_block_arm_windows_custody": raw_blocks,
    }


# ==============================================================================
# G8 — INDEPENDENT SERIALIZED RELOAD & FULL HOLM RE-EXECUTION
# ==============================================================================

def verify_g8_from_serialized_json(json_path: Path) -> dict[str, Any]:
    """Reload serialized JSON from disk and independently recompute ALL primary contrasts,
    sign counts, intersection-union maxima, Holm rank ordering, and adjusted p-values."""
    data = json.loads(json_path.read_text())
    b1 = data["parts"]["b1_2x2_living_curvature_decomposition_and_replay"]
    raw_blocks = b1["raw_per_block_arm_windows_custody"]
    stored = b1["primary_tail32"]
    recomp = analyze_2x2_window_from_raw(raw_blocks, "tail32")

    max_diff = 0.0
    rank_match = (stored["holm_sign_rank_order"] == recomp["holm_sign_rank_order"]) and (
        stored["holm_t7_rank_order"] == recomp["holm_t7_rank_order"]
    )
    sign_counts_match = True
    for hk in stored["hypotheses"]:
        hs = stored["hypotheses"][hk]
        hr = recomp["hypotheses"][hk]
        for fk in ("p_iu_sign_exact", "p_iu_t7_companion", "p_holm_sign_primary", "p_holm_t7_companion"):
            max_diff = max(max_diff, abs(float(hs[fk]) - float(hr[fk])))
        for ck in hs["components"]:
            cs = hs["components"][ck]; cr = hr["components"][ck]
            if cs["n_blocks_positive"] != cr["n_blocks_positive"]:
                sign_counts_match = False
            for fk in ("mean", "se", "se_jackknife", "p_sign_exact_one_sided", "t_stat", "p_t7_one_sided"):
                max_diff = max(max_diff, abs(float(cs[fk]) - float(cr[fk])))
    for r in ("far", "mid", "near"):
        for fk in ("X_L_mean", "X_W_mean", "X_B_mean", "X_S_mean", "Q_L_mean", "Q_W_mean", "Q_B_mean", "Gamma_hat_mean", "R_L_mean", "R_B_mean"):
            max_diff = max(max_diff, abs(float(stored["by_regime"][r][fk]) - float(recomp["by_regime"][r][fk])))
    g8_ok = bool(rank_match and sign_counts_match and max_diff < 1e-12)
    return {
        "G8_pass": g8_ok,
        "max_recomputation_abs_diff": max_diff,
        "holm_rank_order_exact_match": rank_match,
        "all_component_sign_counts_exact_match": sign_counts_match,
    }


# ==============================================================================
# FIGURE 127 — 4-PANEL PUBLICATION FIGURE (EXACT LABELS & CHANNELS)
# ==============================================================================

def make_figure_127(b1: dict[str, Any]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    p32 = b1["primary_tail32"]
    br = p32["by_regime"]
    hyps = p32["hypotheses"]
    regs = ["far", "mid", "near"]
    x = np.arange(3)
    xlabs = ["Far\n($\\delta_0=+0.08$)", "Mid\n($\\delta_0=0.00$)", "Near\n($\\delta_0=-0.08$)"]

    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.4), dpi=160)
    fig.suptitle(
        "EXP-LP-106B: 2×2 Living-Curvature Decomposition ($L, W, B, T$) & Local Replay Null "
        "($L=3, N_5=7, \\xi=6.5$, 8 Philox Blocks, tail32, Common $Z_T$)",
        fontsize=11.5, fontweight="bold", y=0.985,
    )

    # Panel A: Isolated Collective Feedback Gain Gamma_hat = Q_W / C_0 vs Zero-Feedback Replay Ratio
    ax = axes[0, 0]
    g_m = [br[r]["Gamma_hat_mean"] for r in regs]
    g_se = [br[r]["Gamma_hat_se"] for r in regs]
    rep_r = [br[r]["Q_loc_rep_over_C0_mean"] for r in regs]
    ax.errorbar(x, g_m, yerr=g_se, marker="o", lw=2.2, ms=7, capsize=4, color="#1f77b4",
                label="$\\widehat{\\Gamma}_w = Q_W / C_0(K_{\\mathrm{anc}})$ (Wall NL, $Z_T$)")
    ax.plot(x, rep_r, marker="s", lw=1.8, ls="--", ms=6, color="#d62728",
            label="Zero-Feedback Local Replay $Q_{\\mathrm{loc,rep}} / C_0$")
    ax.axhline(1.0, color="#666666", ls=":", lw=1.2, label="Open-loop $O(h^2)$ baseline ($\\Gamma=1$)")
    for i in range(3):
        ax.annotate(f"{g_m[i]:.3f}", (x[i], g_m[i]), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5, fontweight="bold", color="#1f77b4")
        ax.annotate(f"{rep_r[i]:.3f}", (x[i], rep_r[i]), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=8.0, color="#d62728")
    p_h1 = hyps["H1_collective_feedback_gain_and_replay_excess"]["p_holm_sign_primary"]
    ax.set_title(f"(A) Isolated Collective Gain $\\widehat{{\\Gamma}}_w$ vs Local Replay\n(H1 Holm sign $p={p_h1:.5f}$)", fontsize=9.8)
    ax.set_xticks(x); ax.set_xticklabels(xlabs)
    ax.set_ylabel("Ratio to $C_0(K_{\\mathrm{anchor}})$")
    ax.set_ylim(0.92, max(g_m) * 1.12)
    ax.grid(alpha=0.25); ax.legend(fontsize=7.8, loc="upper left")

    # Panel B: Nonlocal Non-Wall-Horizontal Curvature Transmission Q_B (slices 1..5 + vertical 0..5)
    ax = axes[0, 1]
    qb_m = [br[r]["Q_B_mean"] for r in regs]
    qb_se = [br[r]["Q_B_se"] for r in regs]
    qs_m = [br[r]["Q_S_mean"] for r in regs]
    qs_se = [br[r]["Q_S_se"] for r in regs]
    ax.errorbar(x - 0.06, qb_m, yerr=qb_se, marker="^", lw=2.2, ms=7, capsize=4, color="#2ca02c",
                label="Non-Wall-Horiz Transmitted $Q_B = (D_B - D_T)/Z_T$")
    ax.errorbar(x + 0.06, qs_m, yerr=qs_se, marker="D", lw=1.8, ls="--", ms=5.5, capsize=4, color="#9467bd",
                label="Higher-Order Synergy $Q_S = (D_L - D_W - D_B + D_T)/Z_T$")
    ax.axhline(0.0, color="#666666", ls=":", lw=1.1)
    for i in range(3):
        ax.annotate(f"{qb_m[i]:.3f}", (x[i] - 0.06, qb_m[i]), textcoords="offset points", xytext=(-6, 8), ha="center", fontsize=8.5, fontweight="bold", color="#2ca02c")
    p_h2 = hyps["H2_nonwall_horiz_curvature_transmission_QB"]["p_holm_sign_primary"]
    ax.set_title(f"(B) Non-Wall-Horiz Curvature $Q_B$ & $O(h^4)$ Synergy $Q_S$\n(H2 Holm sign $p={p_h2:.5f}$)", fontsize=9.8)
    ax.set_xticks(x); ax.set_xticklabels(xlabs)
    ax.set_ylabel("Normalized Curvature Excess ($Z_T$)")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.8, loc="upper left")

    # Panel C: Additive Log-Amplification Budget (Far -> Near) & Raw X_L Partition
    ax = axes[1, 0]
    ld = p32["descriptive_log_amplification_far_to_near"]
    cats = ["Local Bare\n$C_0$", "Collective\n$\\widehat{\\Gamma}_w$", "Non-Wall\nInterior $Q_B$", "$O(h^4)$\nSynergy $Q_S$"]
    pcts = [ld["pct_local_C0"], ld["pct_collective_Gamma"], ld["pct_nonwall_interior"], ld["pct_higher_order_syn"]]
    cols = ["#4c78a8", "#f58518", "#54a24b", "#b279a2"]
    bars = ax.bar(np.arange(4), pcts, color=cols, alpha=0.9, edgecolor="#222222", lw=0.8)
    for bi, pv in enumerate(pcts):
        ax.annotate(f"{pv:.1f}%", (bi, pv), textcoords="offset points", xytext=(0, 5), ha="center", fontsize=8.8, fontweight="bold")
    ax.set_title(f"(C) Descriptive Log-Amplification Partition (Far $\\to$ Near)\nTotal $Q_L$ Factor = {ld['QL_near_over_far']:.2f}× (closure err {ld['closure_err']:.1e})", fontsize=9.8)
    ax.set_xticks(np.arange(4)); ax.set_xticklabels(cats, fontsize=8.5)
    ax.set_ylabel("Share of $\\ln(Q_{L,\\mathrm{near}}/Q_{L,\\mathrm{far}})$ (%)")
    ax.set_ylim(min(0.0, min(pcts) - 5.0), max(pcts) * 1.18)
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Wall-Linear Compliance Calibration Bound (H4: R_L, R_W vs R_B & 5% Margin)
    ax = axes[1, 1]
    rl_m = [br[r]["R_L_mean"] for r in regs]; rl_se = [br[r]["R_L_se"] for r in regs]
    rw_m = [br[r]["R_W_mean"] for r in regs]; rw_se = [br[r]["R_W_se"] for r in regs]
    rb_a = [abs(br[r]["R_B_mean"]) for r in regs]
    mar  = [EPS_CAL_H4 * br[r]["R_L_mean"] for r in regs]
    ax.errorbar(x - 0.12, rl_m, yerr=rl_se, marker="o", lw=2.0, ms=6.5, capsize=4, color="#1f77b4", label="$R_L = m_L - m_T$")
    ax.errorbar(x + 0.00, rw_m, yerr=rw_se, marker="^", lw=1.8, ls="--", ms=6, capsize=4, color="#ff7f0e", label="$R_W = m_W - m_T$")
    ax.plot(x + 0.12, mar, marker="None", lw=1.4, ls=":", color="#666666", label="Preregistered 5% bound ($0.05\\,R_L$)")
    ax.bar(x + 0.12, rb_a, width=0.14, color="#d62728", alpha=0.85, label="$|R_B| = |m_B - m_T|$ (Wall-Linear Null)")
    for i in range(3):
        ax.annotate(f"{100*br[regs[i]]['abs_RB_over_RL_ratio']:.2f}%", (x[i] + 0.12, rb_a[i]),
                    textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.0, color="#d62728", fontweight="bold")
    p_h4 = hyps["H4_wall_linear_calibration_bound_RB"]["p_holm_sign_primary"]
    ax.set_title(f"(D) Wall-Linear Compliance Calibration ($R_L, R_W$ vs $|R_B|$)\n(H4 Holm sign $p={p_h4:.5f}$, $\\epsilon=0.05$)", fontsize=9.8)
    ax.set_xticks(x); ax.set_xticklabels(xlabs)
    ax.set_ylabel("Compliance Difference-in-Differences")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.6, loc="upper left")

    fig.tight_layout(rect=(0.0, 0.01, 1.0, 0.955))
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-106B 2x2 Living Curvature Decomposition & Local Replay Null")
    parser.add_argument("--b0-only", action="store_true", help="Run B0 self-tests only (smoke test)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    head, dirty = git_info()
    print(f"EXP-LP-106B | HEAD={head[:12]} dirty={dirty} | workers={MAX_WORKERS}", flush=True)

    # Initialize high-precision spline SERIALLY before spawning worker threads!
    clr = exp100b.MultiGroupCLRSolver(exp075)
    b0 = run_part_b0_self_tests(clr)
    if args.b0_only:
        print(json.dumps({"b0_only": True, "G1": b0["G1_pass"], "G2": b0["G2_pass"]}, indent=2))
        if not (b0["G1_pass"] and b0["G2_pass"]):
            sys.exit(1)
        return

    b1 = run_part_b1_2x2_sweep(clr)
    make_figure_127(b1)

    p32 = b1["primary_tail32"]
    g1_ok = bool(b0["G1_pass"])
    g2_ok = bool(b0["G2_pass"])
    g3_ok = bool(b1["total_baselines"] == 24 and b1["total_continuations"] == 288 and b1["total_local_replays"] == 72 and b1["all_sweeps_exact_matched"])
    g4_ok = bool(b1["all_base_stationary"] and b1["all_288_arms_stationary"] and b1["all_no_clipping"] and b1["all_above_Kstar"] and b1["all_local_f_pos"] and b1["proximity_strictly_ordered"])
    g5_ok = bool(
        p32["all_24_denominators_valid_pos_and_snr_ge_5"]
        and b1["sensitivity_tail24"]["all_24_denominators_valid_pos_and_snr_ge_5"]
        and b1["sensitivity_tail16"]["all_24_denominators_valid_pos_and_snr_ge_5"]
        and b1["sensitivity_ep25_40"]["all_24_denominators_valid_pos_and_snr_ge_5"]
    )
    g6_ok = bool(b1["both_B_and_T_endpoint_id_lt_1e11"] and b1["all_72_replays_ok"])
    g7_ok = bool(len(p32["hypotheses"]) == 4 and all(math.isfinite(h["p_holm_sign_primary"]) for h in p32["hypotheses"].values()))

    payload = {
        "experiment": "EXP-LP-106B",
        "title": "Preregistered 8-Block x 3-Regime x 2x2 Factorial (L,W,B,T) Living-Curvature Decomposition & Zero-Feedback Local Replay Null",
        "git": {"head": head, "dirty": dirty},
        "script_sha256": sha256_file(SCRIPT_PATH),
        "elapsed_total_s": time.perf_counter() - t_start,
        "parts": {
            "b0_predecessor_integrity_spline_and_fixtures": b0,
            "b1_2x2_living_curvature_decomposition_and_replay": b1,
        },
        "gates": {
            "G1_clean_digests_disjoint_keys_philox_replay": g1_ok,
            "G2_masks_spline_mp55_and_multislice_fixture": g2_ok,
            "G3_24_baselines_288_arms_72_replays_matched_sweeps": g3_ok,
            "G4_all_stationary_unclipped_above_Kstar_ordered": g4_ok,
            "G5_all_24_denominators_pos_snr_ge_5_all_windows": g5_ok,
            "G6_both_B_and_T_endpoint_id_lt_1e11_and_replays": g6_ok,
            "G7_primary_4_conjunctions_holm_and_sensitivities_finite": g7_ok,
            "G8_serialized_reload_full_holm_recomputation": False,
        },
        "scientific_outcomes_tail32": {
            hk: {
                "p_iu_sign_exact": hv["p_iu_sign_exact"],
                "p_holm_sign_primary": hv["p_holm_sign_primary"],
                "sig_0p05_holm_sign_primary": hv["sig_0p05_holm_sign_primary"],
                "p_holm_t7_companion": hv["p_holm_t7_companion"],
            }
            for hk, hv in p32["hypotheses"].items()
        },
        "figure_127_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8_res = verify_g8_from_serialized_json(OUT_JSON)
    payload["parts"]["b2_g8_independent_serialized_recomputation"] = g8_res
    payload["gates"]["G8_serialized_reload_full_holm_recomputation"] = bool(g8_res["G8_pass"])
    all_gates_pass = bool(all(payload["gates"].values()))
    payload["audit_verdict"] = "AUDIT_PASS" if all_gates_pass else "AUDIT_FAIL"
    payload["elapsed_total_s"] = time.perf_counter() - t_start

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
    print(f"EXP-LP-106B COMPLETE | verdict={payload['audit_verdict']} ({sum(payload['gates'].values())}/8 gates) | sha256={digest}", flush=True)


if __name__ == "__main__":
    main()

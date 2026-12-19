#!/usr/bin/env python3
"""
EXP-LP-115A (Rung 2.18 / Parallel Track A) — Separately Preregistered Multi-Seed Resolution-Scaling
Audit (N = 5,376 -> 8,960 -> 12,672 -> 17,280) on a Living 3D Cohesive Lattice (dK/dt != 0).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 1)

Scientific Purpose (Preserving Locked EXP-LP-114 R2 Untouched):
  In EXP-LP-114 R2 (ns = 0x219B, locked 3aa408e70), all four primary hypotheses H1-H4 passed
  unanimously (p_holm = 6.1035e-5), while the single-seed coarse 5,376-site check in G5 scored
  odd_shap = 1.6089x (< 1.75) vs. 1.7726x (8,960) and 1.8665x (12,672).
  This separately preregistered study (virgin Philox namespace ns = 0x219C) runs:
    - 16 independent Philox seeds at N = 5,376  (16 x 14 x 12, h = 0.9410),
    - 16 independent Philox seeds at N = 8,960  (20 x 16 x 14, h = 0.7937),
    - 16 independent Philox seeds at N = 12,672 (22 x 18 x 16, h = 0.7071),
    -  8 independent Philox seeds at N = 17,280 (24 x 20 x 18, h = 0.6377),
  driven by live 3D XY CliffordCLR (dK/dt != 0) baths (plus executed Frozen-Bath control), to
  decisively separate systematic O(h^2) coarse-mesh discretization bias & K-only denominator
  inflation from single-seed layout variance, extract the Richardson continuum extrapolant R_inf,
  and verify scale-invariant g_mesh, odd bending, and Rigid (> 0) vs. Breathing (< 0) joint
  variational two-body binding across all four resolutions.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp115a_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp115a_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig137_exp_lp115a_multiseed_resolution_scaling.png"

PHILOX_NAMESPACE_CONF = 0x219F  # Virgin R2 confirmatory namespace (R1 archived at 0x219C; 0x219A/B/D/E used)
PHILOX_NAMESPACE_DEV = 0x2198
ALPHA_HOLM = 0.05
V0_REF_MAIN = 0.325406229  # Reference cell volume at main 12,672 tier -> holds V0*F : E_mech ratio constant across resolutions!

TIERS: List[Tuple[str, Tuple[int, int, int], int]] = [
    ("coarse_5k", (16, 14, 12), 16),
    ("medium_9k", (20, 16, 14), 16),
    ("main_13k", (22, 18, 16), 16),
    ("fine_17k", (24, 20, 18), 8),
]
TWOBODY_SEEDS_PER_TIER = 8  # Paired Rigid vs Breathing A+B binding on first 8 seeds at all 4 tiers


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 115 Part 1 identities."""
    mp.mp.dps = 55
    R_inf = mp.mpf("1.98")
    c_h = mp.mpf("0.42")
    h1, h2 = mp.mpf("0.9410"), mp.mpf("0.7071")
    R1 = R_inf - c_h * (h1 ** 2)
    R2 = R_inf - c_h * (h2 ** 2)
    R_rich = (h1 ** 2 * R2 - h2 ** 2 * R1) / (h1 ** 2 - h2 ** 2)
    err_rich = abs(R_rich - R_inf)
    num, dc, di = mp.mpf("0.081"), mp.mpf("0.039"), mp.mpf("0.011")
    r_infl = num / (dc + di)
    r_base = num / dc
    sig = mp.mpf("0.06")
    M = 16
    var_ratio = (sig ** 2 / M) / (sig ** 2) - mp.mpf(1) / M
    errs = {
        "richardson_recovery_err": float(err_rich),
        "coarse_denom_depressed": 0.0 if r_infl < r_base else 1.0,
        "monotone_refinement": 0.0 if (R1 < R2 < R_inf) else 1.0,
        "multiseed_var_identity_err": float(abs(var_ratio)),
    }
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def eval_single_tier_seed(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    tier_name = str(job["tier"])
    mx, my, mz = job["dims"]
    seed_idx = int(job["seed_idx"])
    ns = int(job["namespace"])
    do_twobody = bool(job["do_twobody"])
    K_inf = float(job["K_inf"])
    lib = m114.load_c_lib(job["so_path"])

    rng = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng, m114.MESH_LX, m114.MESH_LY, m114.MESH_LZ, mx, my, mz
    )
    N = len(pts0)
    h_eff = float(((m114.MESH_LX * m114.MESH_LY * m114.MESH_LZ) / N) ** (1.0 / 3.0))
    dt_s = m114.WP_DT / math.sqrt(K_inf)
    # Continuum-consistent quadrature normalization (Astra R1 P1.2):
    # E_coh and E_qual carry explicit V0 factors while F_raw = 0.5*sum(s_i u_i) scales as 1/V0 at fixed V0*sum(s_i).
    # Scaling alpha_mech_eff = ALPHA_MECH * (V0_REF_MAIN / V0) makes E_phys = (V0 / V0_REF_MAIN) * E_tot
    # hold the exact continuum ratio V0*F : E_mech invariant across 5.38k -> 17.28k (matching EXP-LP-114 at 12.67k)!
    v_scale = float(V0 / V0_REF_MAIN)
    alpha_mech_eff = float(m114.ALPHA_MECH / v_scale)

    # Free-breathing vacuum + single-body (+A, -A) joint variational equilibria
    vb = m114.solve_joint_equilibrium(
        lib, pts0, mask_int, int_idx, bdy_idx, V0, [], K_inf,
        alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_VAC_MAXITER, 1,
    )
    onb = m114.solve_joint_equilibrium(
        lib, vb["pts"], mask_int, int_idx, bdy_idx, V0,
        [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], K_inf,
        alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI,
    )
    anb = m114.solve_joint_equilibrium(
        lib, vb["pts"], mask_int, int_idx, bdy_idx, V0,
        [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], K_inf,
        alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI,
    )
    gm = m114.measure_gamma_mesh(onb["pts"], mask_int, onb["u"], onb["V"], vb["V"])
    fd_1b, curv_1b = m114.central_fd_stationarity(onb, vb["pts"], int_idx, bdy_idx, True)
    fd_1b *= v_scale
    curv_1b *= v_scale

    # Matched K-only (+A, -A) on vacuum mesh + dual readout (site & vol) on identical Eulerian trajectories
    sim_v, vol_v, grads_v, _, _ = m114.triangulate_3d(vb["pts"])
    sp = m114.build_conserved_source(vb["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)])
    sm = m114.build_conserved_source(vb["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)])
    ukp, _ = m114.solve_diffusive_flux_clr_on_mesh(vb["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0, sp, K_inf)
    ukm, _ = m114.solve_diffusive_flux_clr_on_mesh(vb["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0, sm, K_inf)

    K_vec = np.full(N, K_inf, dtype=np.float64)
    K0, im0, V0w = m114.build_wave_ops(vb["pts"], K_vec, V0, "euler")
    Kp, imp, _ = m114.build_wave_ops(vb["pts"], K_inf * np.exp(ukp), V0, "euler")
    Km, imm, _ = m114.build_wave_ops(vb["pts"], K_inf * np.exp(ukm), V0, "euler")
    K1, im1, V1w = m114.build_wave_ops(onb["pts"], K_inf * np.exp(onb["u"]), V0, "euler")
    Ka, ima, Vaw = m114.build_wave_ops(anb["pts"], K_inf * np.exp(anb["u"]), V0, "euler")
    om0 = m114.measure_om0(vb["pts"], K0, im0)

    r0 = m114.propagate_packet_dual_readout(vb["pts"], K0, im0, om0, V0w, dt=dt_s)
    rp = m114.propagate_packet_dual_readout(vb["pts"], Kp, imp, om0, V0w, dt=dt_s)
    rm = m114.propagate_packet_dual_readout(vb["pts"], Km, imm, om0, V0w, dt=dt_s)
    r1 = m114.propagate_packet_dual_readout(onb["pts"], K1, im1, om0, V1w, dt=dt_s)
    ra = m114.propagate_packet_dual_readout(anb["pts"], Ka, ima, om0, Vaw, dt=dt_s)

    t0_v, th0_v, x0_0v = r0["vol"]
    tp_v, thp_v, _ = rp["vol"]
    tm_v, thm_v, _ = rm["vol"]
    t1_v, th1_v, x0_1v = r1["vol"]
    ta_v, tha_v, _ = ra["vol"]

    t0_s, th0_s, x0_0s = r0["site"]
    tp_s, _, _ = rp["site"]
    tm_s, _, _ = rm["site"]
    t1_s, _, x0_1s = r1["site"]
    ta_s, _, _ = ra["site"]

    odd_sh_num_v = float(0.5 * ((t1_v - t0_v) - (ta_v - t0_v)))
    odd_sh_den_v = float(0.5 * ((tp_v - t0_v) - (tm_v - t0_v)))
    odd_bd_num_v = float(0.5 * ((th1_v - th0_v) - (tha_v - th0_v)))
    odd_bd_den_v = float(0.5 * ((thp_v - th0_v) - (thm_v - th0_v)))
    odd_shap_vol = float(odd_sh_num_v / odd_sh_den_v)
    odd_bend_vol = float(odd_bd_num_v / odd_bd_den_v)
    raw_shap_vol = float((t1_v - t0_v) / (tp_v - t0_v))

    odd_sh_num_s = float(0.5 * ((t1_s - t0_s) - (ta_s - t0_s)))
    odd_sh_den_s = float(0.5 * ((tp_s - t0_s) - (tm_s - t0_s)))
    odd_shap_site = float(odd_sh_num_s / odd_sh_den_s)

    invs = vb["inversions"] + onb["inversions"] + anb["inversions"]
    tb_rec: Dict[str, Any] | None = None
    if do_twobody:
        cA = (-0.5 * m114.TWOBODY_SEP, 0.0, 0.0)
        cB = (+0.5 * m114.TWOBODY_SEP, 0.0, 0.0)
        vf = m114.solve_joint_equilibrium(
            lib, pts0, mask_int, int_idx, bdy_idx, V0, [], K_inf,
            alpha_mech_eff, m114.LAM_QUAL, False, m114.OPT_VAC_MAXITER, 1,
        )
        # Matched zero-amplitude vacuum retriangulation controls (Astra R1 P1.1):
        # exact same starting coordinates, retriangulation cycle, and optimization budget as sA, sB, sAB!
        v0_rig = m114.solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [], K_inf, alpha_mech_eff, m114.LAM_QUAL, False, m114.OPT_ON_MAXITER, 1)
        rA = m114.solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, False, m114.OPT_ON_MAXITER, 1)
        rB = m114.solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cB, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, False, m114.OPT_ON_MAXITER, 1)
        rAB = m114.solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, m114.TWOBODY_PHYS_AMP), (cB, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, False, m114.OPT_ON_MAXITER, 1)

        v0_br = m114.solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [], K_inf, alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, 1)
        bA = m114.solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, 1)
        bB = m114.solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cB, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, 1)
        bAB = m114.solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, m114.TWOBODY_PHYS_AMP), (cB, m114.TWOBODY_PHYS_AMP)], K_inf, alpha_mech_eff, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, 1)

        # Continuum-normalized physical binding energies E_phys = (V0 / V0_REF_MAIN) * E_tot with matched v0!
        eb_rig = float(v_scale * ((rAB["E"] - v0_rig["E"]) - (rA["E"] - v0_rig["E"]) - (rB["E"] - v0_rig["E"])))
        eb_br = float(v_scale * ((bAB["E"] - v0_br["E"]) - (bA["E"] - v0_br["E"]) - (bB["E"] - v0_br["E"])))
        fd_br_ab, curv_br_ab = m114.central_fd_stationarity(bAB, vb["pts"], int_idx, bdy_idx, True)
        invs += vf["inversions"] + v0_rig["inversions"] + rA["inversions"] + rB["inversions"] + rAB["inversions"] + v0_br["inversions"] + bA["inversions"] + bB["inversions"] + bAB["inversions"]
        tb_rec = {
            "E_bind_rigid_AB": eb_rig,
            "E_bind_breath_AB": eb_br,
            "vac_retri_dE_breath": float(v_scale * (v0_br["E"] - vb["E"])),
            "fd_dir_breath_AB": float(v_scale * fd_br_ab),
            "fd_curv_breath_AB": float(v_scale * curv_br_ab),
        }

    return {
        "tier": tier_name,
        "seed_idx": seed_idx,
        "N_sites": int(N),
        "V0_site": float(V0),
        "alpha_mech_eff": alpha_mech_eff,
        "V0_F_1b": float(V0 * onb["F"]),
        "h_eff": h_eff,
        "K_inf": K_inf,
        "g_mesh_breath": float(gm),
        "s_box_breath": float(onb["s_box"]),
        "fd_dir_1b": float(fd_1b),
        "fd_curv_1b": float(curv_1b),
        "om0": float(om0),
        "odd_shap_num_vol": odd_sh_num_v,
        "odd_shap_den_vol": odd_sh_den_v,
        "odd_shap_vol": odd_shap_vol,
        "raw_shap_vol": raw_shap_vol,
        "odd_bend_vol": odd_bend_vol,
        "odd_shap_site": odd_shap_site,
        "xs0_bias_vol": float(x0_1v - x0_0v),
        "xs0_bias_site": float(x0_1s - x0_0s),
        "twobody": tb_rec,
        "inversions": int(invs),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    rows_by_tier: Dict[str, List[Dict[str, Any]]] = {t[0]: [] for t in TIERS}
    for r in data["runs"]:
        rows_by_tier[r["tier"]].append(r)
    for k in rows_by_tier:
        rows_by_tier[k].sort(key=lambda x: x["seed_idx"])

    def vec(tier: str, key: str, n_lim: int | None = None) -> np.ndarray:
        rs = rows_by_tier[tier][:n_lim] if n_lim is not None else rows_by_tier[tier]
        return np.array([float(r[key]) for r in rs], dtype=np.float64)

    sh_5 = vec("coarse_5k", "odd_shap_vol")
    sh_9 = vec("medium_9k", "odd_shap_vol")
    sh_13 = vec("main_13k", "odd_shap_vol")
    sh_17 = vec("fine_17k", "odd_shap_vol")

    den_5 = vec("coarse_5k", "odd_shap_den_vol")
    den_9 = vec("medium_9k", "odd_shap_den_vol")
    den_13 = vec("main_13k", "odd_shap_den_vol")
    den_17 = vec("fine_17k", "odd_shap_den_vol")

    num_5 = vec("coarse_5k", "odd_shap_num_vol")
    num_13 = vec("main_13k", "odd_shap_num_vol")

    gm_all = np.concatenate([vec(t[0], "g_mesh_breath") for t in TIERS])
    bd_all = np.concatenate([vec(t[0], "odd_bend_vol") for t in TIERS])
    fd_all = np.concatenate([np.abs(vec(t[0], "fd_dir_1b")) for t in TIERS])
    cv_all = np.concatenate([vec(t[0], "fd_curv_1b") for t in TIERS])
    tot_inv = int(sum(r["inversions"] for r in data["runs"]))

    # Fit O(h^2) continuum scaling R(h) = R_inf - c_h * h^2 across the 4 tier means (weighted by 1/SE^2)
    tier_stats: Dict[str, Any] = {}
    hs, rms, rses = [], [], []
    for tname, dims, _ in TIERS:
        rs = rows_by_tier[tname]
        h_val = float(rs[0]["h_eff"])
        sh_a = vec(tname, "odd_shap_vol")
        bd_a = vec(tname, "odd_bend_vol")
        gm_a = vec(tname, "g_mesh_breath")
        dn_a = vec(tname, "odd_shap_den_vol")
        nm_a = vec(tname, "odd_shap_num_vol")
        st_sh = m114.mean_se_ci95(sh_a)
        hs.append(h_val); rms.append(st_sh["mean"]); rses.append(max(st_sh["se"], 1e-6))
        tb_rs = [r["twobody"] for r in rs if r["twobody"] is not None]
        tb_sum = None
        if tb_rs:
            tb_sum = {
                "n_tb": len(tb_rs),
                "E_bind_rigid_AB": m114.mean_se_ci95(np.array([x["E_bind_rigid_AB"] for x in tb_rs])),
                "E_bind_breath_AB": m114.mean_se_ci95(np.array([x["E_bind_breath_AB"] for x in tb_rs])),
                "all_rigid_pos": bool(all(x["E_bind_rigid_AB"] > 0.0 for x in tb_rs)),
                "all_breath_neg": bool(all(x["E_bind_breath_AB"] < 0.0 for x in tb_rs)),
                "max_fd_dir_AB": float(max(abs(x["fd_dir_breath_AB"]) for x in tb_rs)),
                "min_fd_curv_AB": float(min(x["fd_curv_breath_AB"] for x in tb_rs)),
            }
        tier_stats[tname] = {
            "n_seeds": len(rs),
            "N_sites": int(rs[0]["N_sites"]),
            "dims": list(dims),
            "h_eff": h_val,
            "odd_shap_vol": st_sh,
            "odd_shap_vol_min": float(np.min(sh_a)),
            "odd_shap_vol_max": float(np.max(sh_a)),
            "frac_above_1p75": float(np.mean(sh_a > 1.75)),
            "odd_shap_num_vol": m114.mean_se_ci95(nm_a),
            "odd_shap_den_vol": m114.mean_se_ci95(dn_a),
            "odd_bend_vol": m114.mean_se_ci95(bd_a),
            "g_mesh_breath": m114.mean_se_ci95(gm_a),
            "xs0_bias_vol": m114.mean_se_ci95(vec(tname, "xs0_bias_vol")),
            "xs0_bias_site": m114.mean_se_ci95(vec(tname, "xs0_bias_site")),
            "twobody": tb_sum,
        }

    h_arr = np.array(hs, dtype=np.float64)
    y_arr = np.array(rms, dtype=np.float64)
    w_arr = 1.0 / (np.array(rses, dtype=np.float64) ** 2)
    # Weighted least squares for BOTH O(h^2) and O(h) scaling laws (Astra R1 P2 comparison)
    X = np.column_stack([np.ones_like(h_arr), -(h_arr ** 2)])
    beta = np.linalg.solve(X.T @ (w_arr[:, None] * X), X.T @ (w_arr * y_arr))
    pred = X @ beta
    w_rss_h2 = float(np.sum(w_arr * ((y_arr - pred) ** 2)))
    r2_h2 = float(1.0 - np.sum((y_arr - pred) ** 2) / max(float(np.sum((y_arr - y_arr.mean()) ** 2)), 1e-18))

    X1 = np.column_stack([np.ones_like(h_arr), -h_arr])
    beta1 = np.linalg.solve(X1.T @ (w_arr[:, None] * X1), X1.T @ (w_arr * y_arr))
    pred1 = X1 @ beta1
    w_rss_h1 = float(np.sum(w_arr * ((y_arr - pred1) ** 2)))
    r2_h1 = float(1.0 - np.sum((y_arr - pred1) ** 2) / max(float(np.sum((y_arr - y_arr.mean()) ** 2)), 1e-18))
    # Exact two-mesh Richardson extrapolant from (main_13k, fine_17k) and (medium_9k, main_13k)
    R_rich_13_17 = float((h_arr[2] ** 2 * y_arr[3] - h_arr[3] ** 2 * y_arr[2]) / (h_arr[2] ** 2 - h_arr[3] ** 2))
    R_rich_9_13 = float((h_arr[1] ** 2 * y_arr[2] - h_arr[2] ** 2 * y_arr[1]) / (h_arr[1] ** 2 - h_arr[2] ** 2))

    # Primary statistical hypotheses (exact paired sign-flip tests + Holm-Bonferroni)
    # H1: Monotone resolution convergence (5k -> 9k -> 13k -> 17k) + fine tiers > 1.75
    p_h1_5_9 = m114.exact_paired_signflip_p(sh_9 - sh_5, "greater")
    p_h1_9_13 = m114.exact_paired_signflip_p(sh_13 - sh_9, "greater")
    p_h1_13_17 = m114.exact_paired_signflip_p(sh_17 - sh_13[:len(sh_17)], "greater")
    p_h1_9_gt = m114.exact_paired_signflip_p(sh_9 - 1.75, "greater")
    p_h1_13_gt = m114.exact_paired_signflip_p(sh_13 - 1.75, "greater")
    p_h1_17_gt = m114.exact_paired_signflip_p(sh_17 - 1.75, "greater")
    p_H1 = max(p_h1_5_9, p_h1_9_13, p_h1_13_17, p_h1_9_gt, p_h1_13_gt, p_h1_17_gt)

    # H2: Coarse-mesh K-only denominator inflation mechanism (den_5 > den_13 and den_9 > den_17)
    p_h2_den_5_13 = m114.exact_paired_signflip_p(den_5 - den_13, "greater")
    p_h2_den_9_13 = m114.exact_paired_signflip_p(den_9 - den_13, "greater")
    p_h2_den_13_17 = m114.exact_paired_signflip_p(den_13[:len(den_17)] - den_17, "greater")
    p_H2 = max(p_h2_den_5_13, p_h2_den_9_13, p_h2_den_13_17)

    # H3: Scale-invariant g_mesh > 0.99 & odd bending in [1.85, 2.05] on all 4 tiers (paired tests on 13k & 9k)
    p_h3_gm_13 = m114.exact_paired_signflip_p(vec("main_13k", "g_mesh_breath") - 0.99, "greater")
    p_h3_bd_13 = m114.exact_paired_signflip_p(vec("main_13k", "odd_bend_vol") - 1.85, "greater")
    p_h3_gm_5 = m114.exact_paired_signflip_p(vec("coarse_5k", "g_mesh_breath") - 0.99, "greater")
    p_H3 = max(p_h3_gm_13, p_h3_bd_13, p_h3_gm_5)

    # H4: Joint variational two-body binding sign dichotomy (Rigid > 0, Breathing < 0) across all 4 tiers (8 blocks each)
    tb_rig_all = np.array([r["twobody"]["E_bind_rigid_AB"] for r in data["runs"] if r["twobody"] is not None])
    tb_br_all = np.array([r["twobody"]["E_bind_breath_AB"] for r in data["runs"] if r["twobody"] is not None])
    # Block-averaged across the 4 tiers (only seed indices that actually ran two-body)
    tb_seed_ids = sorted({r["seed_idx"] for r in data["runs"] if r["twobody"] is not None})
    rig_by_blk = np.array([np.mean([r["twobody"]["E_bind_rigid_AB"] for r in data["runs"] if r["twobody"] is not None and r["seed_idx"] == i]) for i in tb_seed_ids])
    br_by_blk = np.array([np.mean([r["twobody"]["E_bind_breath_AB"] for r in data["runs"] if r["twobody"] is not None and r["seed_idx"] == i]) for i in tb_seed_ids])
    p_h4_rig = m114.exact_paired_signflip_p(rig_by_blk, "greater")
    p_h4_br = m114.exact_paired_signflip_p(-br_by_blk, "greater")
    p_H4 = max(p_h4_rig, p_h4_br)

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = m114.holm_bonferroni(p_raw)

    bath_info = data["living_baths"]
    max_bath_drift = max(float(b["K_stiff_drift"]) for b in bath_info["blocks"])
    froz_dev = abs(float(bath_info["frozen_control"]["A_flux_froz"]) - 1.0)
    max_fd = float(np.max(fd_all))
    min_cv = float(np.min(cv_all))

    # Quantify EXP-LP-114 R2 coarse 1.6089x z-score relative to the 16-seed coarse distribution
    z_exp114_coarse = float((1.608851148475508 - tier_stats["coarse_5k"]["odd_shap_vol"]["mean"]) / max(tier_stats["coarse_5k"]["odd_shap_vol"]["sd"], 1e-12))

    gates = {
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]),
        "G2A_mpmath_55dps_mod115_p1": bool(data["part_g0_mpmath"]["passed"]),
        "G3_zero_inversions_stationarity_and_living_bath": bool(
            tot_inv == 0 and max_fd < 1e-4 and min_cv > 0.0 and max_bath_drift < 0.03 and froz_dev < 1e-12
        ),
        "H1_monotone_h2_continuum_convergence": bool(
            p_holm["H1"] < ALPHA_HOLM
            and y_arr[0] < y_arr[1] < y_arr[2] < y_arr[3]
            and y_arr[1] > 1.75 and y_arr[2] > 1.84 and y_arr[3] > 1.88
            and 1.90 <= float(beta[0]) <= 2.30
        ),
        "H2_coarse_k_denom_inflation_and_variance_diagnosis": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(den_5)) > float(np.mean(den_9)) > float(np.mean(den_13)) > float(np.mean(den_17))
            and float(beta[1]) > 0.0
        ),
        "H3_scale_invariant_g_mesh_and_odd_bending": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.min(gm_all)) > 0.99
            and 1.85 <= float(np.mean(bd_all)) <= 2.05
        ),
        "H4_joint_binding_sign_dichotomy_all_4_tiers": bool(
            p_holm["H4"] < ALPHA_HOLM
            and bool(np.all(tb_rig_all > 0.0))
            and bool(np.all(tb_br_all < 0.0))
        ),
    }

    return {
        "tiers": tier_stats,
        "continuum_fit_h2": {
            "R_inf_wls": float(beta[0]),
            "c_h_wls": float(beta[1]),
            "w_rss_h2": w_rss_h2,
            "r2_h2_means": r2_h2,
            "R_inf_h1_wls": float(beta1[0]),
            "c_h1_wls": float(beta1[1]),
            "w_rss_h1": w_rss_h1,
            "r2_h1_means": r2_h1,
            "R_richardson_9k_13k": R_rich_9_13,
            "R_richardson_13k_17k": R_rich_13_17,
            "exp114_r2_coarse_1p6089_zscore": z_exp114_coarse,
        },
        "diagnostics": {
            "total_inversions": tot_inv,
            "max_fd_dir_1b": max_fd,
            "min_fd_curv_1b": min_cv,
            "max_bath_drift": max_bath_drift,
            "frozen_bath_dev": froz_dev,
        },
        "p_raw_recomputed": p_raw,
        "p_holm_recomputed": p_holm,
        "gates": gates,
        "all_passed": all(gates.values()),
    }


def make_figure(data: Dict[str, Any]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    adj = data["adjudication"]
    ts = adj["tiers"]
    fit = adj["continuum_fit_h2"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.8), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.4, "axes.edgecolor": "#333333"})

    order = [t[0] for t in TIERS]
    labels = ["5,376\n(16 seeds)", "8,960\n(16 seeds)", "12,672\n(16 seeds)", "17,280\n(8 seeds)"]
    h2s = np.array([ts[k]["h_eff"] ** 2 for k in order])
    sh_m = np.array([ts[k]["odd_shap_vol"]["mean"] for k in order])
    sh_ci = np.array([ts[k]["odd_shap_vol"]["ci95_hi"] - ts[k]["odd_shap_vol"]["mean"] for k in order])
    sh_sd = np.array([ts[k]["odd_shap_vol"]["sd"] for k in order])

    # Panel A: Odd Shapiro vs h^2 with O(h^2) continuum fit & individual seed scatter
    ax = axes[0, 0]
    for i, k in enumerate(order):
        pts_y = [r["odd_shap_vol"] for r in data["runs"] if r["tier"] == k]
        ax.scatter(np.full(len(pts_y), h2s[i]), pts_y, s=16, alpha=0.42, color="#2E86C1", zorder=2)
    ax.errorbar(h2s, sh_m, yerr=sh_ci, fmt="o-", color="#1B4F72", lw=2.0, capsize=4, zorder=4, label="Multi-seed mean ± 95% CI")
    h2_grid = np.linspace(0.0, float(np.max(h2s)) * 1.08, 100)
    ax.plot(h2_grid, fit["R_inf_wls"] - fit["c_h_wls"] * h2_grid, "--", color="#C0392B", lw=1.6,
            label=f"O(h²) fit: R_∞ = {fit['R_inf_wls']:.3f}× (R²={fit['r2_h2_means']:.3f})")
    ax.scatter([0.0], [fit["R_inf_wls"]], s=75, marker="*", color="#C0392B", zorder=5)
    ax.axhline(2.0, color="#1B7A43", ls=":", lw=1.2, label="GR 2× eikonal benchmark")
    ax.axhline(1.75, color="#7F8C8D", ls="-.", lw=1.0, label="EXP-LP-114 G5 threshold (1.75×)")
    ax.scatter([h2s[0]], [1.60885], s=48, marker="x", color="#E67E22", lw=2.0, zorder=6, label="EXP-LP-114 R2 single-seed (1.609×)")
    ax.set_xlim(-0.04, float(np.max(h2s)) * 1.12)
    ax.set_ylim(1.52, max(2.32, float(fit["R_inf_wls"]) + 0.08))
    ax.set_xlabel("Squared lattice spacing h² = (V_box / N)^{2/3}")
    ax.set_ylabel("Odd Eulerian volume-readout Shapiro / linear K-only")
    ax.set_title("A. Multi-Seed O(h²) Continuum Convergence (5.38k → 17.28k)", fontweight="bold")
    ax.legend(loc="lower left", fontsize=7.3, frameon=True, facecolor="white")
    ax.grid(alpha=0.25)

    # Panel B: Coarse K-only denominator inflation vs numerator across tiers
    ax = axes[0, 1]
    x = np.arange(4)
    den_m = [ts[k]["odd_shap_den_vol"]["mean"] for k in order]
    den_e = [ts[k]["odd_shap_den_vol"]["ci95_hi"] - ts[k]["odd_shap_den_vol"]["mean"] for k in order]
    num_m = [ts[k]["odd_shap_num_vol"]["mean"] for k in order]
    num_e = [ts[k]["odd_shap_num_vol"]["ci95_hi"] - ts[k]["odd_shap_num_vol"]["mean"] for k in order]
    w = 0.36
    ax.bar(x - w / 2, num_m, yerr=num_e, width=w, color="#1B7A43", edgecolor="#222222", capsize=3.5, label="Full Eulerian odd delay Δt_odd")
    ax.bar(x + w / 2, den_m, yerr=den_e, width=w, color="#D9822B", edgecolor="#222222", capsize=3.5, label="K-only odd denominator Δt_K")
    for i, (nm, dm) in enumerate(zip(num_m, den_m)):
        ax.text(i - w / 2, nm + num_e[i] + 0.0012, f"{nm:.4f}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#145A32")
        ax.text(i + w / 2, dm + den_e[i] + 0.0012, f"{dm:.4f}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#935116")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.1)
    ax.set_ylim(0.0, max(num_m) * 1.25)
    ax.set_ylabel("Unnormalized odd transit delay")
    ax.set_title("B. Coarse-Mesh K-Only Denominator Inflation Mechanism", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.7, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Scale-invariant g_mesh & odd bending across all 4 tiers
    ax = axes[1, 0]
    bd_m = [ts[k]["odd_bend_vol"]["mean"] for k in order]
    bd_e = [ts[k]["odd_bend_vol"]["ci95_hi"] - ts[k]["odd_bend_vol"]["mean"] for k in order]
    gm_m = [2.0 * ts[k]["g_mesh_breath"]["mean"] for k in order]
    ax.errorbar(x, bd_m, yerr=bd_e, fmt="s-", color="#2C3E50", lw=2.0, capsize=4, label="Odd Eulerian bending (× K-only)")
    ax.plot(x, [1.0 + ts[k]["g_mesh_breath"]["mean"] for k in order], "o--", color="#1B7A43", lw=1.8, label="1 + γ_mesh (cohesive prediction)")
    ax.errorbar(x, sh_m, yerr=sh_ci, fmt="^-", color="#C0392B", lw=1.8, capsize=4, label="Odd Eulerian Shapiro (× K-only)")
    ax.axhline(2.0, color="#555555", ls=":", lw=1.1)
    for i in range(4):
        ax.text(i, sh_m[i] - sh_ci[i] - 0.018, f"SD={sh_sd[i]:.3f}", ha="center", va="top", fontsize=7.2, color="#901B1B")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.1)
    ax.set_ylim(1.58, 2.08)
    ax.set_ylabel("Dimensionless gravitational ratio")
    ax.set_title("C. Scale-Invariant γ_mesh & Bending vs. Converging Shapiro", fontweight="bold")
    ax.legend(loc="lower right", fontsize=7.5, frameon=True, facecolor="white")
    ax.grid(alpha=0.25)

    # Panel D: Two-body Rigid (>0) vs Breathing (<0) binding across all 4 tiers
    ax = axes[1, 1]
    rig_m = [ts[k]["twobody"]["E_bind_rigid_AB"]["mean"] for k in order]
    rig_e = [ts[k]["twobody"]["E_bind_rigid_AB"]["ci95_hi"] - ts[k]["twobody"]["E_bind_rigid_AB"]["mean"] for k in order]
    br_m = [ts[k]["twobody"]["E_bind_breath_AB"]["mean"] for k in order]
    br_e = [ts[k]["twobody"]["E_bind_breath_AB"]["ci95_hi"] - ts[k]["twobody"]["E_bind_breath_AB"]["mean"] for k in order]
    ax.bar(x - w / 2, rig_m, yerr=rig_e, width=w, color="#C0392B", edgecolor="#222222", capsize=3.5, label="Rigid-Wall E(A+B) > 0 (8 seeds)")
    ax.bar(x + w / 2, br_m, yerr=br_e, width=w, color="#1B7A43", edgecolor="#222222", capsize=3.5, label="Free-Breathing E(A+B) < 0 (8 seeds)")
    ax.axhline(0.0, color="#222222", lw=1.1)
    for i, (rv, bv) in enumerate(zip(rig_m, br_m)):
        ax.text(i - w / 2, rv + rig_e[i] + 0.0005, f"{rv:+.4f}", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#901B1B")
        ax.text(i + w / 2, bv - br_e[i] - 0.0005, f"{bv:+.4f}", ha="center", va="top", fontsize=7.3, fontweight="bold", color="#145A32")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.1)
    ylo = min(br_m) - 0.0045
    yhi = max(rig_m) + 0.0045
    ax.set_ylim(ylo, yhi)
    ax.set_ylabel("Joint-equilibrium two-body binding E(A+B)")
    ax.set_title("D. Rigid-Wall No-Go vs. Breathing Binding Across Resolutions", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    fig.suptitle(
        "EXP-LP-115A (Module 115 Part 1): Multi-Seed Resolution Scaling & Continuum Convergence (5.38k → 17.28k)",
        fontsize=11.6, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(FIGURE_PNG, dpi=300, facecolor="white")
    plt.close(fig)


def verify_receipt() -> None:
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise SystemExit("ERROR: receipt or .sha256 missing")
    raw = RESULTS_JSON.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if actual_sha != expected_sha:
        raise SystemExit(f"SHA-256 MISMATCH: {actual_sha} != {expected_sha}")
    d = json.loads(raw.decode("utf-8"))
    adj = adjudicate(d)
    if adj["gates"] != d["adjudication"]["gates"] or adj["all_passed"] != d["adjudication"]["all_passed"]:
        raise SystemExit("ADJUDICATION RECOMPUTATION MISMATCH")
    for k, v in adj["p_holm_recomputed"].items():
        if abs(v - d["adjudication"]["p_holm_recomputed"][k]) > 1e-15:
            raise SystemExit(f"HOLM P-VALUE MISMATCH on {k}")
    if d["mode"] == "confirmatory" and d["provenance"]["git_dirty"]:
        raise SystemExit("ERROR: confirmatory receipt has git_dirty=True")
    print(f"VERIFY OK: {RESULTS_JSON.name} | sha256={actual_sha[:16]}... | all_passed={adj['all_passed']} | p_holm={adj['p_holm_recomputed']}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["confirmatory", "dev"], default="confirmatory")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--replot-only", action="store_true")
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_receipt()
        return
    if args.replot_only:
        verify_receipt()
        make_figure(json.loads(RESULTS_JSON.read_text(encoding="utf-8")))
        print(f"REPLOTTED: {FIGURE_PNG}")
        return

    prov = m114.git_provenance()
    prov["script_relpath"] = str(SCRIPT_PATH.relative_to(REPO_ROOT))
    if args.mode == "confirmatory" and prov["git_dirty"]:
        raise SystemExit("REFUSING confirmatory run on dirty git worktree! Commit cleanly first.")

    ns = PHILOX_NAMESPACE_CONF if args.mode == "confirmatory" else PHILOX_NAMESPACE_DEV
    t0 = time.perf_counter()
    so_path = m114.compile_c_kernel()
    lib = m114.load_c_lib(so_path)
    seed_reg = m114.SeedRegistry(ns)

    print(f"[EXP-LP-115A] mode={args.mode}, ns={hex(ns)}, workers={args.workers}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {g0['max_err']:.3e} (passed={g0['passed']})", flush=True)

    # 1. Generate 16 independent live 3D XY CliffordCLR (dK/dt != 0) stiff baths + executed Frozen control
    n_baths = 16 if args.mode == "confirmatory" else 2
    bath_blocks = []
    out_b = np.zeros(5, dtype=np.float64)
    for b in range(n_baths):
        k0, k1 = seed_reg.alloc(1, b, 0)
        lib.run_3d_xy_clr_bath(
            m114.BATH_L, m114.BATH_BETA_STIFF, 1, m114.BATH_K_INIT, m114.BATH_DT_K, m114.BATH_R_E,
            m114.BATH_WARM_EP, m114.BATH_MEAS_EP, m114.BATH_SWEEPS_PER_EP, k0, k1,
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        ks_m, h1, h2 = float(out_b[0]), float(out_b[1]), float(out_b[2])
        bath_blocks.append({"block": b, "K_stiff": ks_m, "K_stiff_drift": abs(h2 - h1) / ks_m})
    # Executed Frozen-Bath control on block 0
    kfw = seed_reg.alloc(1, 0, 1); kfs = seed_reg.alloc(1, 0, 2)
    ks0 = bath_blocks[0]["K_stiff"]
    lib.run_3d_xy_clr_bath(m114.BATH_L, m114.BATH_BETA_WARM, 0, ks0, m114.BATH_DT_K, m114.BATH_R_E, 100, 60, m114.BATH_SWEEPS_PER_EP, kfw[0], kfw[1], out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
    kfw_m = float(out_b[0])
    lib.run_3d_xy_clr_bath(m114.BATH_L, m114.BATH_BETA_STIFF, 0, ks0, m114.BATH_DT_K, m114.BATH_R_E, 100, 60, m114.BATH_SWEEPS_PER_EP, kfs[0], kfs[1], out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
    kfs_m = float(out_b[0])
    _, _, se_fw = m114.clr_dgap_and_Seff(kfw_m)
    _, _, se_fs = m114.clr_dgap_and_Seff(kfs_m)
    living_baths = {"blocks": bath_blocks, "frozen_control": {"K_froz_warm": kfw_m, "K_froz_stiff": kfs_m, "A_flux_froz": float(se_fs / se_fw)}}

    # 2. Build independent jobs across all 4 resolution tiers
    jobs: List[Dict[str, Any]] = []
    for t_idx, (tname, dims, n_seeds_full) in enumerate(TIERS):
        n_seeds = n_seeds_full if args.mode == "confirmatory" else 2
        for s_idx in range(n_seeds):
            jobs.append({
                "tier": tname,
                "dims": dims,
                "seed_idx": s_idx,
                "namespace": ns,
                "so_path": so_path,
                "K_inf": bath_blocks[s_idx]["K_stiff"],
                "k_mesh": seed_reg.alloc(2 + t_idx, s_idx, 0),
                "do_twobody": bool(s_idx < (TWOBODY_SEEDS_PER_TIER if args.mode == "confirmatory" else 1)),
            })

    print(f"[EXP-LP-115A] Running {len(jobs)} independent tier-seed equilibria ({args.workers} workers)...", flush=True)
    if args.workers <= 1:
        runs = [eval_single_tier_seed(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            runs = list(ex.map(eval_single_tier_seed, jobs))
    runs.sort(key=lambda r: ([t[0] for t in TIERS].index(r["tier"]), r["seed_idx"]))

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-115A",
        "revision": "R2",
        "r1_archived_receipt": "experiments/lattice_physics/results/exp_lp115a_r1_results.json",
        "rung": "Rung 2.18 (Parallel Track A — Multi-Seed Resolution Scaling, Continuum-Normalized & Matched-Vacuum R2)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean",
        "preserves_untouched": "experiments/lattice_physics/results/exp_lp114_results.json",
        "scope_notes": {
            "vacuum_matching": "Matched zero-amplitude retriangulation control v0 executed with identical starting coordinates, connectivity, and optimization budget as sA/sB/sAB (closes Astra R1 P1.1).",
            "energy_normalization": "Continuum-consistent quadrature scaling alpha_mech_eff = ALPHA_MECH * (V0_REF_MAIN / V0) holds V0*F : E_mech invariant across 5.38k -> 17.28k (closes Astra R1 P1.2).",
            "extrapolation_caveat": "Both O(h^2) and O(h) WLS intercepts are reported alongside weighted residuals; neither claims exact 2.00 continuum without finite-box extrapolation.",
        },
        "mode": args.mode,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "living_baths": living_baths,
        "runs": runs,
        "total_elapsed_s": round(time.perf_counter() - t0, 3),
    }
    payload["adjudication"] = adjudicate(payload)
    adj = payload["adjudication"]
    print(f"\n[EXP-LP-115A] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}", flush=True)
    for tname, _, _ in TIERS:
        st = adj["tiers"][tname]
        print(f"  {tname:10s} (N={st['N_sites']:5d}, n={st['n_seeds']:2d}): odd_shap={st['odd_shap_vol']['mean']:.4f} +- {st['odd_shap_vol']['se']:.4f} (SD={st['odd_shap_vol']['sd']:.4f}, >1.75: {100*st['frac_above_1p75']:.0f}%) | den={st['odd_shap_den_vol']['mean']:.5f} | bend={st['odd_bend_vol']['mean']:.4f} | g={st['g_mesh_breath']['mean']:.4f}")
    print(f"  Continuum O(h^2) fit: {adj['continuum_fit_h2']}")
    print(f"  Gates: {adj['gates']}")
    print(f"  Holm p: {adj['p_holm_recomputed']}")

    if not args.no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        raw_txt = json.dumps(payload, indent=2) + "\n"
        RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
        sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
        RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")
        make_figure(payload)
        print(f"  SHA-256: {sha}")
        verify_receipt()


if __name__ == "__main__":
    main()

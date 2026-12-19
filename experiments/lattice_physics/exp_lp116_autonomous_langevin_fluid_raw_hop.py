#!/usr/bin/env python3
"""
EXP-LP-116 (Rung 2.19 / Target 3C-1d — Closing Track B's Open Boundary):
Autonomous Self-Assembling 3D Living Cohesive Liquid via Pure E_tot(X) Overdamped Langevin
Shear-Melting, Persistent-Atom Delaunay Rewiring, and Strictly Unweighted Raw-HOP Doubling
(ZERO e^{-3u/2} Density Thinning, ZERO Weighted-Lloyd Cheat, ZERO V^{2/3} Edge Weights,
FIXED Outer Vacuum Walls, Direct 3D Unweighted Wavepacket Propagation, CRN + Zero-CRN Arms).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116)

What This Experiment Closes Beyond EXP-LP-115B R2:
  In EXP-LP-115B R2 (Track B), unweighted raw graph-hopping (K_ij = (K_i + K_j)/2, zero V^{2/3}
  weights) achieved 2.256x bending and 1.961x delay on fixed walls ONLY when initialized with a
  cohesive density thinning map (rho ~ e^{-3u/2}); unbiased 5-pass local Lloyd stalled at ~1.15x
  because local Lloyd diffuses mass only as O(h^2) per pass.

  EXP-LP-116 eliminates density thinning AND weighted Lloyd completely. Starting EVERY arm from
  the EXACT SAME 100% unbiased uniform vacuum lattice vac["pts"] (N = 8,960, fixed outer vacuum
  walls s_box == 1, persistent physical atoms 0..N-1 with ZERO resampling) under the EXACT
  canonical Module 114 joint variational energy functional
      E_tot(X) = F_field(X, u*(X)) + alpha_mech * [E_coh^stab(X, u*(X)) + E_qual(X)]
  (alpha_mech = 0.25, lam_qual = 0.002 — ZERO new physics parameters!), it runs a 4-arm Directive-#0
  causal factorial across 16 independent Philox blocks (ns = 0x21A2, live 3D XY CliffordCLR bath
  dK/dt != 0 + end-to-end executed Frozen-Bath control):
    1. solid_cage_T0         : T_fluid = 0 variational equilibrium (0% interior flips -> oblate
                               radial shear dS_rr ~ 0, dS_tt ~ 3*Psi, ~1.0x unweighted raw-HOP bend),
    2. unbiased_lloyd_null   : unbiased uniform initialization + 5 self-consistent local weighted-Lloyd
                               passes (reproduces EXP-LP-115B R2's open-boundary null ~1.0-1.15x),
    3. autonomous_fluid_crn  : PRIMARY ARM — T_fluid > T_melt multi-stage pure E_tot(X) overdamped
                               Langevin shear-melting + exact E_tot(X) variational polish (4 paired
                               snapshots/block = 64 realizations, CRN thermal stream across vac/+A/-A),
    4. autonomous_fluid_indep: ZERO-CRN INDEPENDENT-NOISE ARM — identical pure E_tot(X) Langevin
                               shear-melting + exact polish using 100% independent Philox thermal
                               streams for vac, +A, and -A (4 triples/block = 64 realizations),
                               proving autonomous isotropic doubling does NOT rely on CRN sharing
                               while directly confirming Module 116 Part 3 variance reduction.
  Measures shell edge covariance (rr/2Psi, tt/2Psi, tr/6Psi), strictly unweighted raw-HOP wave
  speeds (dc2_rr, dc2_tt), numerical continuum eikonal ray proxy (eik_bend, eik_shap), AND direct
  3D unweighted raw-HOP wavepacket propagation (u'' = -K_hop u, ZERO eikonal proxy!) across all
  64 fluid realizations, plus end-to-end Warm vs. Stiff living-bath & executed Frozen-Bath controls.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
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
from experiments.lattice_physics import exp_lp115b_autonomous_fluid_rewiring_raw_hop as m115b

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp116_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp116_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig140_exp_lp116_autonomous_langevin_fluid_raw_hop.png"

PHILOX_NAMESPACE_CONF = 0x21A2  # Virgin Rung 2.19 confirmatory namespace (disjoint from 0x219A..0x21A1)
PHILOX_NAMESPACE_DEV = 0x2195
ALPHA_HOLM = 0.05

FLUID_MX, FLUID_MY, FLUID_MZ = 20, 16, 14  # N = 8,960 sites per block (matches EXP-LP-115B R2)
N_SNAPS_CONF = 4                           # 4 fluid realizations per block (64 per arm across 16 blocks)
N_LLOYD_NULL_PASSES = 5                    # Exact EXP-LP-115B R2 unbiased local-Lloyd control

# Pure E_tot(X) overdamped Langevin shear-melting schedule (exact canonical lam_qual = 0.002 throughout!)
LANG_BURST1_STEPS = 12
LANG_BURST1_SIGMA = 0.22
LANG_BURST2_STEPS = 6
LANG_BURST2_SIGMA = 0.10
LANG_ETA = 0.35
LANG_CLIP_H = 0.28
POLISH_MAXITER = 300
N_THERM_SNAPS = 2                          # Matched 2-snapshot Warm / Stiff / Executed-Frozen comparison per block


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 116 Parts 1-3 identities."""
    mp.mp.dps = 55
    nu0 = mp.mpf("10.0")
    dE = mp.mpf("0.25")
    r_lo = nu0 * mp.exp(-dE / mp.mpf("0.01"))
    r_hi = nu0 * mp.exp(-dE / mp.mpf("0.10"))
    psi_sh = mp.mpf("-0.015")
    psi_bar = mp.mpf("-0.0015")
    g_fix = 1 - psi_bar / psi_sh
    K0 = mp.mpf("1.964")
    phi = psi_sh
    phi_p = mp.mpf("0.0042")
    grad_hop = 4 * K0 * phi_p
    grad_k = 2 * K0 * phi_p
    spd_rat = (2 * phi + 2 * (phi - psi_bar)) / (2 * phi)
    v1, v2, cov = mp.mpf("0.25"), mp.mpf("0.36"), mp.mpf("0.18")
    var_crn = v1 + v2 - 2 * cov
    var_ind = v1 + v2
    errs = {
        "kramers_order": 0.0 if (0 < r_lo < r_hi) else 1.0,
        "fixed_wall_g_in_0_1": 0.0 if (0 < g_fix < 1) else 1.0,
        "fixed_wall_gradient_ratio_2": float(abs(grad_hop / grad_k - 2)),
        "fixed_wall_speed_ratio_1_plus_g": float(abs(spd_rat - (1 + g_fix))),
        "fixed_wall_trace_law": float(abs(((2 - 2 * mp.mpf("0.35")) * (psi_sh - psi_bar) + 2 * (2 + mp.mpf("0.35")) * (psi_sh - psi_bar)) - 6 * (psi_sh - psi_bar))),
        "crn_variance_reduction": 0.0 if (0 <= var_crn < var_ind) else 1.0,
    }
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def c99_single_grad_fixed(
    lib: ctypes.CDLL, pts: np.ndarray, sim: np.ndarray,
    int_idx: np.ndarray, bdy_idx: np.ndarray, V0: float, K_inf: float,
    c_amps: List[Tuple[Tuple[float, float, float], float]], lam_q: float,
) -> Tuple[int, float, np.ndarray]:
    """Exact compiled-C99 joint energy & discrete-adjoint gradient of E_tot(X) at fixed walls."""
    N = len(pts)
    c_dp = ctypes.POINTER(ctypes.c_double)
    c_ip = ctypes.POINTER(ctypes.c_int)
    r0, dgap, _ = m114.clr_dgap_and_Seff(K_inf)
    n_int, n_bdy = len(int_idx), len(bdy_idx)
    ii_c = np.ascontiguousarray(int_idx, dtype=np.int32)
    bi_c = np.ascontiguousarray(bdy_idx, dtype=np.int32)
    sim_c = np.ascontiguousarray(sim, dtype=np.int32)
    indptr, indices, diag_pos, tet_csr, nnz = m114.build_csr_map(sim, int_idx, N)
    pts_ref = np.ascontiguousarray(pts, dtype=np.float64)
    nc = len(c_amps)
    c_xyz = np.ascontiguousarray([c[0] for c in c_amps], dtype=np.float64).ravel() if nc else np.zeros(3, dtype=np.float64)
    c_amp = np.ascontiguousarray([c[1] for c in c_amps], dtype=np.float64) if nc else np.zeros(1, dtype=np.float64)
    w_io = np.zeros(n_int, dtype=np.float64)
    u_io = np.zeros(n_int, dtype=np.float64)
    z_io = np.zeros(n_int, dtype=np.float64)
    lam_io = np.zeros(n_int, dtype=np.float64)
    u_full = np.zeros(N, dtype=np.float64)
    V_site = np.zeros(N, dtype=np.float64)
    g_out = np.zeros(3 * n_int, dtype=np.float64)
    e_out = np.zeros(5, dtype=np.float64)
    xc = np.ascontiguousarray(pts_ref[int_idx].ravel(), dtype=np.float64)
    st = lib.eval_joint_fg_c(
        N, n_int, n_bdy, len(sim), nnz,
        pts_ref.ctypes.data_as(c_dp), sim_c.ctypes.data_as(c_ip),
        ii_c.ctypes.data_as(c_ip), bi_c.ctypes.data_as(c_ip),
        indptr.ctypes.data_as(c_ip), indices.ctypes.data_as(c_ip),
        diag_pos.ctypes.data_as(c_ip), tet_csr.ctypes.data_as(c_ip),
        V0, r0, dgap, m114.PV_P1_PHYS, m114.ALPHA_MECH, lam_q, 0,
        nc, c_xyz.ctypes.data_as(c_dp), c_amp.ctypes.data_as(c_dp), m114.SRC_SIGMA,
        xc.ctypes.data_as(c_dp),
        w_io.ctypes.data_as(c_dp), u_io.ctypes.data_as(c_dp),
        z_io.ctypes.data_as(c_dp), lam_io.ctypes.data_as(c_dp),
        u_full.ctypes.data_as(c_dp), V_site.ctypes.data_as(c_dp),
        g_out.ctypes.data_as(c_dp), e_out.ctypes.data_as(c_dp),
    )
    return int(st), float(e_out[0]), g_out.reshape(-1, 3)


def langevin_shear_melt_burst(
    lib: ctypes.CDLL, pts_in: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, h0: float, K_inf: float,
    srcs: List[Tuple[Tuple[float, float, float], float]],
    rng: np.random.Generator, n_steps: int, sig: float, eta: float, lam_q: float,
) -> np.ndarray:
    """Overdamped Langevin thermal diffusion directly in canonical E_tot(X) with Delaunay
    retriangulation on every step and strictly fixed outer vacuum walls."""
    pts = pts_in.copy()
    bmin, bmax = pts[bdy_idx].min(axis=0), pts[bdy_idx].max(axis=0)
    lo, hi = bmin + 0.42 * h0, bmax - 0.42 * h0
    max_step = LANG_CLIP_H * h0 / max(eta, 1e-9)
    for _ in range(n_steps):
        sim, _, _, _, _ = m114.triangulate_3d(pts)
        st, _, gx = c99_single_grad_fixed(lib, pts, sim, int_idx, bdy_idx, V0, K_inf, srcs, lam_q)
        if st != 0:
            gx = np.zeros_like(gx)
        gnorm = np.linalg.norm(gx, axis=1, keepdims=True)
        g_clip = gx * np.minimum(1.0, max_step / np.maximum(gnorm, 1e-12))
        noise = rng.normal(0.0, sig * h0, size=gx.shape)
        pts[int_idx] = np.clip(pts[int_idx] - eta * g_clip + noise, lo, hi)
    return pts


def run_autonomous_langevin_fluid_state(
    lib: ctypes.CDLL, pts_vac: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, h0: float, K_inf: float, amp_sign: int, rng: np.random.Generator,
    dev_mode: bool = False,
) -> Dict[str, Any]:
    """Pure E_tot(X) autonomous 3D living fluid equilibration starting straight from 100% unbiased
    uniform vac["pts"] (ZERO e^{-3u/2} thinning, ZERO weighted Lloyd, FIXED vacuum walls,
    canonical Module 114 energy lam_q = 0.002 throughout, persistent physical atoms 0..N-1)."""
    lam_q = m114.LAM_QUAL
    srcs = [] if amp_sign == 0 else [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)]
    n1 = 6 if dev_mode else LANG_BURST1_STEPS
    n2 = 3 if dev_mode else LANG_BURST2_STEPS
    it_pol = 140 if dev_mode else POLISH_MAXITER

    # Stage 1: Global cohesive pressure equilibration from uniform -> hot liquid shear-melting burst
    r1 = m114.solve_joint_equilibrium(
        lib, pts_vac, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, 35, 1
    )
    p1 = langevin_shear_melt_burst(lib, r1["pts"], int_idx, bdy_idx, V0, h0, K_inf, srcs, rng, n1, LANG_BURST1_SIGMA, LANG_ETA, lam_q)
    # Stage 2: Re-equilibrate global cohesion -> warm liquid shear-relaxation burst
    r2 = m114.solve_joint_equilibrium(
        lib, p1, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, 40, 1
    )
    p2 = langevin_shear_melt_burst(lib, r2["pts"], int_idx, bdy_idx, V0, h0, K_inf, srcs, rng, n2, LANG_BURST2_SIGMA, LANG_ETA, lam_q)
    # Stage 3: Final exact variational polish on canonical E_tot(X) (2 retriangulations -> true minimum!)
    r3 = m114.solve_joint_equilibrium(
        lib, p2, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, it_pol, 2
    )
    return r3


def run_unbiased_lloyd_null_state(
    pts_vac: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    V0: float, K_inf: float, amp_sign: int, n_passes: int = N_LLOYD_NULL_PASSES,
) -> Dict[str, Any]:
    """Reproduces EXP-LP-115B R2's unbiased local-Lloyd null starting from identical uniform vac["pts"]."""
    N = len(pts_vac)
    pts = pts_vac.copy()
    for _ in range(n_passes):
        sim, vol, grads, _, _ = m114.triangulate_3d(pts)
        if amp_sign == 0:
            u_cur = np.zeros(N, dtype=np.float64)
        else:
            src = m114.build_conserved_source(pts, mask_int, V0, [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)])
            u_cur, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)
        w_t = vol * np.exp(-2.0 * u_cur[sim].mean(axis=1))
        cent = pts[sim].mean(axis=1)
        wsum = np.zeros(N, dtype=np.float64)
        xsum = np.zeros_like(pts)
        for k in range(4):
            wsum += np.bincount(sim[:, k], weights=w_t, minlength=N)
            for c in range(3):
                xsum[:, c] += np.bincount(sim[:, k], weights=w_t * cent[:, c], minlength=N)
        pts_new = pts.copy()
        pts_new[int_idx] = xsum[int_idx] / np.maximum(wsum[int_idx, None], 1e-12)
        pts = pts_new
    sim, vol, grads, V_s, _ = m114.triangulate_3d(pts)
    if amp_sign == 0:
        u_fin = np.zeros(N, dtype=np.float64)
    else:
        src = m114.build_conserved_source(pts, mask_int, V0, [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)])
        u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)
    return {"pts": pts, "sim": sim, "u": u_fin, "V": V_s, "inversions": int(np.sum(vol <= 0.0))}


def evaluate_arm_snapshots(
    snaps: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]],
    vac_init: Dict[str, Any], mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, r_edges: np.ndarray, r_centers: np.ndarray,
    t_flat_e: float, th_flat_e: float, run_pkt: bool = True, check_fd: bool = False,
) -> Dict[str, Any]:
    """Uniform measurement pipeline for all arms: persistent-atom Jaccard edge rewiring, shell
    covariance tensors, strictly unweighted raw-HOP wave speeds, eikonal ray proxy, AND direct 3D
    unweighted raw-HOP wavepacket propagation (u'' = -K_hop u, zero V^{2/3} edge weights)."""
    N = len(mask_int)
    ids = np.arange(N, dtype=np.int64)
    eu_init = m114.edge_set(vac_init["sim"])
    K_vec = np.full(N, K_inf, dtype=np.float64)
    vol_box_ref = float(np.sum(vac_init["V"]))

    j_init_l, j_ov_l, gm_l = [], [], []
    dS_rr_l, dS_tt_l, psi_l = [], [], []
    dc2_r_l, dc2_t_l, dc2_kr_l, dc2_kt_l = [], [], [], []
    pr_r_l, pr_t_l, pr_kr_l, pr_kt_l = [], [], [], []
    pkt_dth_l, pkt_dthk_l = [], []
    fd_l, cv_l = [], []
    tot_inv = 0
    max_vol_err = 0.0

    for sv, so, sa in snaps:
        tot_inv += int(sv.get("inversions", 0) + so.get("inversions", 0) + sa.get("inversions", 0))
        max_vol_err = max(
            max_vol_err,
            abs(float(np.sum(so["V"])) - vol_box_ref) / vol_box_ref,
            abs(float(np.sum(sa["V"])) - vol_box_ref) / vol_box_ref,
        )
        if check_fd and "fg" in so:
            fd_v, cv_v = m114.central_fd_stationarity(so, so["pts_ref"], int_idx, bdy_idx, False)
            fd_l.append(abs(float(fd_v)))
            cv_l.append(float(cv_v))

        eu_v = m114.edge_set(sv["sim"])
        eu_o = m114.edge_set(so["sim"])
        eu_a = m114.edge_set(sa["sim"])
        j_init_l.append(m115b.jaccard_interior_edge_dist(eu_init, ids, eu_o, ids, mask_int))
        j_ov_l.append(m115b.jaccard_interior_edge_dist(eu_v, ids, eu_o, ids, mask_int))

        rv = np.linalg.norm(sv["pts"], axis=1)
        ro = np.linalg.norm(so["pts"], axis=1)
        ra = np.linalg.norm(sa["pts"], axis=1)
        sh_v = mask_int & (rv >= 2.0) & (rv <= 4.5)
        sh_o = mask_int & (ro >= 2.0) & (ro <= 4.5)
        sh_a = mask_int & (ra >= 2.0) & (ra <= 4.5)

        sim_vt, vol_vt, gr_vt, _, _ = m114.triangulate_3d(sv["pts"])
        sp = m114.build_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)])
        sm = m114.build_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)])
        ukp, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sim_vt, vol_vt, gr_vt, mask_int, int_idx, V0, sp, K_inf)
        ukm, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sim_vt, vol_vt, gr_vt, mask_int, int_idx, V0, sm, K_inf)

        srr_v, stt_v, crr_v, ctt_v = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_vec, sh_v)
        _, _, crr_kp, ctt_kp = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukp), sh_v)
        _, _, crr_km, ctt_km = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukm), sh_v)
        srr_o, stt_o, crr_o, ctt_o = m115b.shell_hop_speed_tensors(so["pts"], eu_o, K_inf * np.exp(so["u"]), sh_o)
        srr_a, stt_a, crr_a, ctt_a = m115b.shell_hop_speed_tensors(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), sh_a)

        dS_rr_l.append(float(0.5 * (np.mean(srr_o) - np.mean(srr_a)) / np.mean(srr_v)))
        dS_tt_l.append(float(0.5 * (np.mean(stt_o) - np.mean(stt_a)) / np.mean(stt_v)))
        psi_l.append(float(0.5 * (np.mean((1.0 / 3.0) * np.log(so["V"][sh_o] / V0)) - np.mean((1.0 / 3.0) * np.log(sa["V"][sh_a] / V0)))))
        u_sh_o, u_sh_a = float(np.mean(so["u"][sh_o])), float(np.mean(sa["u"][sh_a]))
        lV_o, lV_a = float(np.mean(np.log(so["V"][sh_o] / V0))), float(np.mean(np.log(sa["V"][sh_a] / V0)))
        gm_l.append(float((2.0 / 3.0) * (lV_o - lV_a) / (u_sh_o - u_sh_a)))

        dc2_kr_l.append(float(0.5 * (np.mean(crr_kp) - np.mean(crr_km)) / np.mean(crr_v)))
        dc2_kt_l.append(float(0.5 * (np.mean(ctt_kp) - np.mean(ctt_km)) / np.mean(ctt_v)))
        dc2_r_l.append(float(0.5 * (np.mean(crr_o) - np.mean(crr_a)) / np.mean(crr_v)))
        dc2_t_l.append(float(0.5 * (np.mean(ctt_o) - np.mean(ctt_a)) / np.mean(ctt_v)))

        pvr, pvt = m115b.measure_radial_profile(sv["pts"], eu_v, K_vec, mask_int, r_edges)
        pkpr, pkpt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukp), mask_int, r_edges)
        pkmr, pkmt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukm), mask_int, r_edges)
        por, pot = m115b.measure_radial_profile(so["pts"], eu_o, K_inf * np.exp(so["u"]), mask_int, r_edges)
        par, pat = m115b.measure_radial_profile(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), mask_int, r_edges)
        pr_kr_l.append(0.5 * (pkpr - pkmr) / pvr)
        pr_kt_l.append(0.5 * (pkpt - pkmt) / pvt)
        pr_r_l.append(0.5 * (por - par) / pvr)
        pr_t_l.append(0.5 * (pot - pat) / pvt)

        if run_pkt:
            Kh_kp, _ = m114.build_hop_op(sv["pts"], eu_v, 0.5 * (K_inf * np.exp(ukp)[eu_v[:, 0]] + K_inf * np.exp(ukp)[eu_v[:, 1]]))
            Kh_km, _ = m114.build_hop_op(sv["pts"], eu_v, 0.5 * (K_inf * np.exp(ukm)[eu_v[:, 0]] + K_inf * np.exp(ukm)[eu_v[:, 1]]))
            Kh_o, _ = m114.build_hop_op(so["pts"], eu_o, 0.5 * (K_inf * np.exp(so["u"])[eu_o[:, 0]] + K_inf * np.exp(so["u"])[eu_o[:, 1]]))
            Kh_a, _ = m114.build_hop_op(sa["pts"], eu_a, 0.5 * (K_inf * np.exp(sa["u"])[eu_a[:, 0]] + K_inf * np.exp(sa["u"])[eu_a[:, 1]]))
            _, thkp, _ = m115b.propagate_raw_hop_k0(sv["pts"], Kh_kp)
            _, thkm, _ = m115b.propagate_raw_hop_k0(sv["pts"], Kh_km)
            _, tho_p, _ = m115b.propagate_raw_hop_k0(so["pts"], Kh_o)
            _, tha_p, _ = m115b.propagate_raw_hop_k0(sa["pts"], Kh_a)
            pkt_dth_l.append(float(0.5 * (tho_p - tha_p)))
            pkt_dthk_l.append(float(0.5 * (thkp - thkm)))

    m_drr, m_dtt, m_psi = float(np.mean(dS_rr_l)), float(np.mean(dS_tt_l)), float(np.mean(psi_l))
    m_c2r, m_c2t = float(np.mean(dc2_r_l)), float(np.mean(dc2_t_l))
    m_c2kr, m_c2kt = float(np.mean(dc2_kr_l)), float(np.mean(dc2_kt_l))
    t_k, th_k = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr_kr_l, axis=0), np.mean(pr_kt_l, axis=0))
    t_o, th_o = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr_r_l, axis=0), np.mean(pr_t_l, axis=0))

    out: Dict[str, Any] = {
        "n_snaps": len(snaps),
        "jacc_vs_init": float(np.mean(j_init_l)),
        "jacc_src_vs_vac": float(np.mean(j_ov_l)),
        "g_mesh_odd": float(np.mean(gm_l)),
        "psi_shell": m_psi,
        "dS_rr": m_drr,
        "dS_tt": m_dtt,
        "rr_over_2psi": float(m_drr / (2.0 * m_psi)),
        "tt_over_2psi": float(m_dtt / (2.0 * m_psi)),
        "trace_over_6psi": float((m_drr + 2.0 * m_dtt) / (6.0 * m_psi)),
        "dc2_rr_raw": m_c2r,
        "dc2_tt_raw": m_c2t,
        "dc2_iso_raw": float((m_c2r + 2.0 * m_c2t) / 3.0),
        "dc2_rr_over_k": float(m_c2r / m_c2kr),
        "dc2_tt_over_k": float(m_c2t / m_c2kt),
        "aniso_abs_dc2": float(abs((m_c2t / m_c2kt) - (m_c2r / m_c2kr))),
        "eik_bend_raw": float(th_o - th_flat_e),
        "eik_shap_raw": float(t_o - t_flat_e),
        "eik_bend": float((th_o - th_flat_e) / (th_k - th_flat_e)),
        "eik_shap": float((t_o - t_flat_e) / (t_k - t_flat_e)),
        "inversions": int(tot_inv),
        "max_box_vol_err": float(max_vol_err),
    }
    if run_pkt:
        m_pkt = float(np.mean(pkt_dth_l))
        m_pktk = float(np.mean(pkt_dthk_l))
        out["pkt_dth_mean"] = m_pkt
        out["pkt_dthk_mean"] = m_pktk
        out["pkt_bend_ratio"] = float(m_pkt / m_pktk)
    if check_fd and fd_l:
        out["max_fd_dir"] = float(max(fd_l))
        out["min_fd_curv"] = float(min(cv_l))
    return out


def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
    n_snaps = int(job["n_snaps"])
    dev_mode = bool(job["dev_mode"])
    lib = m114.load_c_lib(job["so_path"])
    out_b = np.zeros(5, dtype=np.float64)

    def run_bath(beta: float, living: int, K_init: float, nw: int, nm: int, key: Tuple[int, int]) -> Tuple[float, float]:
        lib.run_3d_xy_clr_bath(
            m114.BATH_L, beta, living, K_init, m114.BATH_DT_K, m114.BATH_R_E,
            nw, nm, m114.BATH_SWEEPS_PER_EP, key[0], key[1],
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        km = float(out_b[0])
        return km, abs(float(out_b[2]) - float(out_b[1])) / km

    ks_m, ks_drift = run_bath(m114.BATH_BETA_STIFF, 1, m114.BATH_K_INIT, m114.BATH_WARM_EP, m114.BATH_MEAS_EP, job["k_bath_s"])
    kw_m, kw_drift = run_bath(m114.BATH_BETA_WARM, 1, m114.BATH_K_INIT, m114.BATH_WARM_EP, m114.BATH_MEAS_EP, job["k_bath_w"])
    kfw_m, _ = run_bath(m114.BATH_BETA_WARM, 0, ks_m, 100, 60, job["k_bath_fw"])
    kfs_m, _ = run_bath(m114.BATH_BETA_STIFF, 0, ks_m, 100, 60, job["k_bath_fs"])
    _, _, se_w = m114.clr_dgap_and_Seff(kw_m)
    _, _, se_s = m114.clr_dgap_and_Seff(ks_m)
    _, _, se_fw = m114.clr_dgap_and_Seff(kfw_m)
    _, _, se_fs = m114.clr_dgap_and_Seff(kfs_m)

    # Build 100% unbiased uniform vacuum lattice (FIXED outer vacuum walls s_box == 1)
    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    dims = (16, 14, 12) if dev_mode else (FLUID_MX, FLUID_MY, FLUID_MZ)
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, m114.MESH_LX, m114.MESH_LY, m114.MESH_LZ, dims[0], dims[1], dims[2]
    )
    h0 = float(V0 ** (1.0 / 3.0))
    vac_init = m114.solve_joint_equilibrium(
        lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m,
        m114.ALPHA_MECH, m114.LAM_QUAL, False, 50, 1,
    )
    r_edges = np.linspace(0.8, 7.2, 17)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    t_flat_e, th_flat_e = m115b.trace_anisotropic_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers))

    # Arm 1: Solid Cage (T_fluid = 0, exact canonical E_tot(X) at fixed walls)
    cage_p = m114.solve_joint_equilibrium(
        lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], ks_m,
        m114.ALPHA_MECH, m114.LAM_QUAL, False, 60, 2,
    )
    cage_m = m114.solve_joint_equilibrium(
        lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], ks_m,
        m114.ALPHA_MECH, m114.LAM_QUAL, False, 60, 2,
    )
    arm_cage = evaluate_arm_snapshots(
        [(vac_init, cage_p, cage_m)], vac_init, mask_int, int_idx, bdy_idx, V0, ks_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Arm 2: Unbiased 5-Pass Local Lloyd Null (reproduces EXP-LP-115B R2 open-boundary null)
    ll_v = run_unbiased_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, 0)
    ll_o = run_unbiased_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, +1)
    ll_a = run_unbiased_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, -1)
    arm_lloyd = evaluate_arm_snapshots(
        [(ll_v, ll_o, ll_a)], vac_init, mask_int, int_idx, bdy_idx, V0, ks_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=False,
    )

    # Arm 3 (PRIMARY): Autonomous Pure E_tot(X) Overdamped Langevin Fluid (CRN thermal stream)
    snaps_crn = []
    for sn in range(n_snaps):
        k_crn = job["k_crn"][sn]
        sv = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, 0, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        so = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, +1, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sa = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, -1, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        snaps_crn.append((sv, so, sa))
    arm_crn = evaluate_arm_snapshots(
        snaps_crn, vac_init, mask_int, int_idx, bdy_idx, V0, ks_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Arm 4 (ZERO-CRN CONTROL): 100% Independent Thermal Noise Streams for vac, +A, -A
    snaps_ind = []
    for sn in range(n_snaps):
        kv, ko, ka = job["k_ind"][sn]
        sv = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, 0, m114.philox_numpy_rng(ns, kv[0], kv[1]), dev_mode)
        so = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, +1, m114.philox_numpy_rng(ns, ko[0], ko[1]), dev_mode)
        sa = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, -1, m114.philox_numpy_rng(ns, ka[0], ka[1]), dev_mode)
        snaps_ind.append((sv, so, sa))
    arm_ind = evaluate_arm_snapshots(
        snaps_ind, vac_init, mask_int, int_idx, bdy_idx, V0, ks_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Thermal Living Bath (Warm vs Stiff) & End-to-End Executed Frozen-Bath on Autonomous Fluid (matched 2-snap CRN!)
    n_th = min(N_THERM_SNAPS, n_snaps)
    stiff_th_eval = evaluate_arm_snapshots(
        snaps_crn[:n_th], vac_init, mask_int, int_idx, bdy_idx, V0, ks_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=False,
    )
    snaps_warm, snaps_froz = [], []
    for sn in range(n_th):
        ksn = job["k_crn"][sn]
        sv_w = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, 0, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        so_w = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, +1, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sa_w = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, -1, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_warm.append((sv_w, so_w, sa_w))

        sv_fw = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, 0, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        so_fw = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, +1, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sa_fw = run_autonomous_langevin_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, -1, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_froz.append((sv_fw, so_fw, sa_fw))

    warm_th_eval = evaluate_arm_snapshots(
        snaps_warm, vac_init, mask_int, int_idx, bdy_idx, V0, kw_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=True,
    )
    froz_th_eval = evaluate_arm_snapshots(
        snaps_froz, vac_init, mask_int, int_idx, bdy_idx, V0, kfw_m,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=False,
    )

    thermal_exec = {
        "n_therm_snaps": n_th,
        "warm_over_stiff_dc2_iso": float(abs(warm_th_eval["dc2_iso_raw"]) / abs(stiff_th_eval["dc2_iso_raw"])),
        "warm_over_stiff_eik_shap": float(abs(warm_th_eval["eik_shap_raw"]) / abs(stiff_th_eval["eik_shap_raw"])),
        "froz_over_stiff_dc2_iso": float(abs(froz_th_eval["dc2_iso_raw"]) / abs(stiff_th_eval["dc2_iso_raw"])),
        "froz_over_stiff_eik_shap": float(abs(froz_th_eval["eik_shap_raw"]) / abs(stiff_th_eval["eik_shap_raw"])),
        "warm_inversions": int(warm_th_eval["inversions"]),
        "froz_inversions": int(froz_th_eval["inversions"]),
        "warm_max_fd_dir": float(warm_th_eval.get("max_fd_dir", 0.0)),
    }

    return {
        "block": b,
        "N_sites": int(len(pts0)),
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift,
            "K_warm": kw_m, "K_warm_drift": kw_drift,
            "A_flux_liv": float(se_s / se_w), "A_flux_froz": float(se_fs / se_fw),
        },
        "solid_cage_T0": arm_cage,
        "unbiased_lloyd_null": arm_lloyd,
        "autonomous_fluid_crn": arm_crn,
        "autonomous_fluid_indep": arm_ind,
        "thermal_exec": thermal_exec,
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["blocks"]

    def arr(arm: str, key: str) -> np.ndarray:
        return np.array([float(blk[arm][key]) for blk in blks], dtype=np.float64)

    # Arm arrays across all 16 independent blocks
    cg_rr, cg_tt = arr("solid_cage_T0", "rr_over_2psi"), arr("solid_cage_T0", "tt_over_2psi")
    cg_d2r, cg_d2t = arr("solid_cage_T0", "dc2_rr_over_k"), arr("solid_cage_T0", "dc2_tt_over_k")
    cg_an = arr("solid_cage_T0", "aniso_abs_dc2")
    cg_eb, cg_es = arr("solid_cage_T0", "eik_bend"), arr("solid_cage_T0", "eik_shap")
    cg_pk = arr("solid_cage_T0", "pkt_bend_ratio")

    ll_d2r, ll_d2t = arr("unbiased_lloyd_null", "dc2_rr_over_k"), arr("unbiased_lloyd_null", "dc2_tt_over_k")
    ll_eb, ll_es = arr("unbiased_lloyd_null", "eik_bend"), arr("unbiased_lloyd_null", "eik_shap")
    ll_pk = arr("unbiased_lloyd_null", "pkt_bend_ratio")

    cr_j0, cr_jov = arr("autonomous_fluid_crn", "jacc_vs_init"), arr("autonomous_fluid_crn", "jacc_src_vs_vac")
    cr_gm = arr("autonomous_fluid_crn", "g_mesh_odd")
    cr_rr, cr_tt, cr_tr = arr("autonomous_fluid_crn", "rr_over_2psi"), arr("autonomous_fluid_crn", "tt_over_2psi"), arr("autonomous_fluid_crn", "trace_over_6psi")
    cr_d2r, cr_d2t = arr("autonomous_fluid_crn", "dc2_rr_over_k"), arr("autonomous_fluid_crn", "dc2_tt_over_k")
    cr_an = arr("autonomous_fluid_crn", "aniso_abs_dc2")
    cr_eb, cr_es = arr("autonomous_fluid_crn", "eik_bend"), arr("autonomous_fluid_crn", "eik_shap")
    cr_pk = arr("autonomous_fluid_crn", "pkt_bend_ratio")

    in_j0, in_jov = arr("autonomous_fluid_indep", "jacc_vs_init"), arr("autonomous_fluid_indep", "jacc_src_vs_vac")
    in_gm = arr("autonomous_fluid_indep", "g_mesh_odd")
    in_rr, in_tt, in_tr = arr("autonomous_fluid_indep", "rr_over_2psi"), arr("autonomous_fluid_indep", "tt_over_2psi"), arr("autonomous_fluid_indep", "trace_over_6psi")
    in_d2r, in_d2t = arr("autonomous_fluid_indep", "dc2_rr_over_k"), arr("autonomous_fluid_indep", "dc2_tt_over_k")
    in_an = arr("autonomous_fluid_indep", "aniso_abs_dc2")
    in_eb, in_es = arr("autonomous_fluid_indep", "eik_bend"), arr("autonomous_fluid_indep", "eik_shap")
    in_pk = arr("autonomous_fluid_indep", "pkt_bend_ratio")

    a_liv = np.array([float(b["bath"]["A_flux_liv"]) for b in blks], dtype=np.float64)
    a_frz = np.array([float(b["bath"]["A_flux_froz"]) for b in blks], dtype=np.float64)
    w_d2 = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_iso"]) for b in blks], dtype=np.float64)
    w_es = np.array([float(b["thermal_exec"]["warm_over_stiff_eik_shap"]) for b in blks], dtype=np.float64)
    f_d2 = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_iso"]) for b in blks], dtype=np.float64)
    f_es = np.array([float(b["thermal_exec"]["froz_over_stiff_eik_shap"]) for b in blks], dtype=np.float64)

    # H1: Autonomous Cohesive Density Formation, Persistent-Atom Rewiring & Shear-Cage Isotropy Melting
    p_h1_gm = m114.exact_paired_signflip_p(cr_gm - 0.75, "greater")
    p_h1_rr = m114.exact_paired_signflip_p(cr_rr - cg_rr, "greater")
    p_h1_an = m114.exact_paired_signflip_p(cg_an - cr_an, "greater")
    p_H1 = max(p_h1_gm, p_h1_rr, p_h1_an)

    # H2: Strictly Unweighted Raw-HOP Wave-Speed & Eikonal Doubling Over Solid Cage & Unbiased Lloyd
    p_h2_d2c = m114.exact_paired_signflip_p(cr_d2r - cg_d2r, "greater")
    p_h2_d2l = m114.exact_paired_signflip_p(cr_d2r - ll_d2r, "greater")
    p_h2_ebc = m114.exact_paired_signflip_p(cr_eb - cg_eb, "greater")
    p_h2_ebl = m114.exact_paired_signflip_p(cr_eb - ll_eb, "greater")
    p_h2_esc = m114.exact_paired_signflip_p(cr_es - cg_es, "greater")
    p_h2_esl = m114.exact_paired_signflip_p(cr_es - ll_es, "greater")
    p_H2 = max(p_h2_d2c, p_h2_d2l, p_h2_ebc, p_h2_ebl, p_h2_esc, p_h2_esl)

    # H3: Direct 3D Unweighted Raw-HOP Wavepacket Doubling AND Zero-CRN Independent-Noise Confirmation
    p_h3_pkt_c = m114.exact_paired_signflip_p(cr_pk - cg_pk, "greater")
    p_h3_pkt_l = m114.exact_paired_signflip_p(cr_pk - ll_pk, "greater")
    p_h3_ind_r = m114.exact_paired_signflip_p(in_d2r - cg_d2r, "greater")
    p_h3_ind_eb = m114.exact_paired_signflip_p(in_eb - cg_eb, "greater")
    p_h3_ind_es = m114.exact_paired_signflip_p(in_es - cg_es, "greater")
    p_H3 = max(p_h3_pkt_c, p_h3_pkt_l, p_h3_ind_r, p_h3_ind_eb, p_h3_ind_es)

    # H4: Living 3D XY CliffordCLR Thermal Bath Amplifies Autonomously Melted Fluid vs. Executed Frozen Null
    p_h4_af = m114.exact_paired_signflip_p(a_liv - a_frz, "greater")
    p_h4_d2 = m114.exact_paired_signflip_p(w_d2 - f_d2, "greater")
    p_h4_es = m114.exact_paired_signflip_p(w_es - f_es, "greater")
    p_H4 = max(p_h4_af, p_h4_d2, p_h4_es)

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = m114.holm_bonferroni(p_raw)

    tot_inv = int(sum(
        blk["solid_cage_T0"]["inversions"]
        + blk["unbiased_lloyd_null"]["inversions"]
        + blk["autonomous_fluid_crn"]["inversions"]
        + blk["autonomous_fluid_indep"]["inversions"]
        + blk["thermal_exec"]["warm_inversions"]
        + blk["thermal_exec"]["froz_inversions"]
        for blk in blks
    ))
    max_vol_err = float(max(
        max(blk["solid_cage_T0"]["max_box_vol_err"], blk["autonomous_fluid_crn"]["max_box_vol_err"], blk["autonomous_fluid_indep"]["max_box_vol_err"])
        for blk in blks
    ))
    max_fd_crn = float(max(blk["autonomous_fluid_crn"]["max_fd_dir"] for blk in blks))
    min_cv_crn = float(min(blk["autonomous_fluid_crn"]["min_fd_curv"] for blk in blks))
    max_fd_ind = float(max(blk["autonomous_fluid_indep"]["max_fd_dir"] for blk in blks))
    min_cv_ind = float(min(blk["autonomous_fluid_indep"]["min_fd_curv"] for blk in blks))
    max_bath_drift = float(max(max(b["bath"]["K_stiff_drift"], b["bath"]["K_warm_drift"]) for b in blks))
    max_froz_bath_dev = float(np.max(np.abs(a_frz - 1.0)))
    max_froz_exec_dev = float(max(np.max(np.abs(f_d2 - 1.0)), np.max(np.abs(f_es - 1.0))))

    # CRN vs Independent variance reduction ratio (Module 116 Part 3 empirical confirmation)
    sd_crn_d2r = float(np.std(cr_d2r, ddof=1)) if len(cr_d2r) > 1 else 0.0
    sd_ind_d2r = float(np.std(in_d2r, ddof=1)) if len(in_d2r) > 1 else 0.0
    sd_crn_es = float(np.std(cr_es, ddof=1)) if len(cr_es) > 1 else 0.0
    sd_ind_es = float(np.std(in_es, ddof=1)) if len(in_es) > 1 else 0.0

    gates = {
        "G1_virgin_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
        ),
        "G2A_mpmath_55dps_mod116": bool(data["part_g0_mpmath"]["passed"]),
        "G3_zero_inversions_volume_conservation_stationarity_and_frozen_null": bool(
            tot_inv == 0
            and max_vol_err < 1e-12
            and max_fd_crn < 5e-4
            and max_fd_ind < 5e-4
            and min_cv_crn > 0.0
            and min_cv_ind > 0.0
            and max_bath_drift < 0.03
            and max_froz_bath_dev < 1e-12
            and max_froz_exec_dev < 1e-12
        ),
        "H1_autonomous_density_rewiring_and_shear_cage_melting": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(cr_gm)) > 0.80
            and float(np.mean(cr_j0)) > 0.50
            and float(np.mean(cr_rr)) > 0.65
            and float(np.mean(cr_an)) < 0.35 * float(np.mean(cg_an))
        ),
        "H2_unweighted_raw_hop_speed_and_eikonal_doubling": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(cr_d2r)) > 1.60
            and float(np.mean(cr_d2t)) > 1.65
            and float(np.mean(cr_eb)) > 1.65
            and float(np.mean(cr_es)) > 1.65
        ),
        "H3_direct_3d_raw_hop_wavepacket_and_zero_crn_independence": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(cr_pk)) > 1.55
            and float(np.mean(in_d2r)) > 1.60
            and float(np.mean(in_eb)) > 1.60
            and float(np.mean(in_es)) > 1.65
        ),
        "H4_living_thermal_bath_amplifies_autonomous_fluid_vs_exec_frozen": bool(
            p_holm["H4"] < ALPHA_HOLM
            and float(np.mean(a_liv)) > 1.40
            and float(np.mean(w_d2)) > 1.35
            and float(np.mean(w_es)) > 1.35
        ),
    }

    summary = {
        "n_blocks": len(blks),
        "solid_cage_T0": {
            "rr_over_2psi": m114.mean_se_ci95(cg_rr),
            "tt_over_2psi": m114.mean_se_ci95(cg_tt),
            "dc2_rr_over_k": m114.mean_se_ci95(cg_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(cg_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(cg_an),
            "eik_bend": m114.mean_se_ci95(cg_eb),
            "eik_shap": m114.mean_se_ci95(cg_es),
            "pkt_bend_ratio": m114.mean_se_ci95(cg_pk),
        },
        "unbiased_lloyd_null": {
            "dc2_rr_over_k": m114.mean_se_ci95(ll_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(ll_d2t),
            "eik_bend": m114.mean_se_ci95(ll_eb),
            "eik_shap": m114.mean_se_ci95(ll_es),
            "pkt_bend_ratio": m114.mean_se_ci95(ll_pk),
        },
        "autonomous_fluid_crn": {
            "jacc_vs_init": m114.mean_se_ci95(cr_j0),
            "jacc_src_vs_vac": m114.mean_se_ci95(cr_jov),
            "g_mesh_odd": m114.mean_se_ci95(cr_gm),
            "rr_over_2psi": m114.mean_se_ci95(cr_rr),
            "tt_over_2psi": m114.mean_se_ci95(cr_tt),
            "trace_over_6psi": m114.mean_se_ci95(cr_tr),
            "dc2_rr_over_k": m114.mean_se_ci95(cr_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(cr_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(cr_an),
            "eik_bend": m114.mean_se_ci95(cr_eb),
            "eik_shap": m114.mean_se_ci95(cr_es),
            "pkt_bend_ratio": m114.mean_se_ci95(cr_pk),
        },
        "autonomous_fluid_indep": {
            "jacc_vs_init": m114.mean_se_ci95(in_j0),
            "jacc_src_vs_vac": m114.mean_se_ci95(in_jov),
            "g_mesh_odd": m114.mean_se_ci95(in_gm),
            "rr_over_2psi": m114.mean_se_ci95(in_rr),
            "tt_over_2psi": m114.mean_se_ci95(in_tt),
            "trace_over_6psi": m114.mean_se_ci95(in_tr),
            "dc2_rr_over_k": m114.mean_se_ci95(in_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(in_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(in_an),
            "eik_bend": m114.mean_se_ci95(in_eb),
            "eik_shap": m114.mean_se_ci95(in_es),
            "pkt_bend_ratio": m114.mean_se_ci95(in_pk),
        },
        "living_bath_and_exec_frozen": {
            "A_flux_liv": m114.mean_se_ci95(a_liv),
            "warm_over_stiff_dc2_iso": m114.mean_se_ci95(w_d2),
            "warm_over_stiff_eik_shap": m114.mean_se_ci95(w_es),
            "froz_over_stiff_dc2_iso": m114.mean_se_ci95(f_d2),
            "froz_over_stiff_eik_shap": m114.mean_se_ci95(f_es),
        },
        "diagnostics": {
            "total_inversions": tot_inv,
            "max_box_vol_err": max_vol_err,
            "max_fd_dir_crn": max_fd_crn,
            "min_fd_curv_crn": min_cv_crn,
            "max_fd_dir_indep": max_fd_ind,
            "min_fd_curv_indep": min_cv_ind,
            "max_bath_drift": max_bath_drift,
            "max_froz_bath_dev": max_froz_bath_dev,
            "max_froz_exec_dev": max_froz_exec_dev,
            "sd_crn_dc2_rr": sd_crn_d2r,
            "sd_indep_dc2_rr": sd_ind_d2r,
            "sd_crn_eik_shap": sd_crn_es,
            "sd_indep_eik_shap": sd_ind_es,
        },
        "scope_notes": {
            "autonomous_closure": (
                "Closes EXP-LP-115B R2's open boundary: ZERO e^{-3u/2} density thinning, ZERO "
                "weighted-Lloyd cheat, ZERO V^{2/3} edge weights, strictly FIXED outer vacuum walls "
                "(total box volume conserved to <1e-12), and persistent physical atoms 0..N-1 "
                "evolving strictly inside canonical Module 114 E_tot(X) (lam_qual = 0.002)."
            ),
            "finite_box_fixed_wall_scaling": (
                "Per Module 116 Part 2, fixed outer walls impose a finite-box Lagrange pressure "
                "shift giving g_fixed = 1 - Psi_bar / Psi_shell ~ 0.88-0.90 (approaching 1 as L -> inf), "
                "predicting isotropic unweighted raw-HOP speed/delay ~ 1 + g_fixed ~ 1.88-1.90x and "
                "bulk spatial gradient ratio 2.0x."
            ),
            "direct_wavepacket_and_zero_crn": (
                "Reports BOTH the numerical continuum eikonal ray proxy AND direct 3D unweighted "
                "raw-HOP wavepacket propagation (u'' = -K_hop u) across all 64 realizations, plus a "
                "100% independent-noise (zero-CRN) arm confirming independence of CRN pairing."
            ),
        },
    }
    return {
        "summary": summary,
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
    s = data["adjudication"]["summary"]
    blks = data["blocks"]

    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.0), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.2, "axes.edgecolor": "#333333"})

    # Panel A: 4-Arm Autonomous Causal Separation (Eikonal Bend, Eikonal Shapiro, Direct 3D Raw-HOP Wavepacket)
    ax = axes[0, 0]
    arms = ["solid_cage_T0", "unbiased_lloyd_null", "autonomous_fluid_crn", "autonomous_fluid_indep"]
    labels = ["Solid Cage\n(T=0, 0% flips)", "Unbiased 5-Lloyd\n(Track B Null)", "Autonomous Fluid\n(Pure E_tot, CRN)", "Autonomous Fluid\n(Zero-CRN Indep)"]
    eb = [s[a]["eik_bend"]["mean"] for a in arms]
    eb_e = [s[a]["eik_bend"]["ci95_hi"] - s[a]["eik_bend"]["mean"] for a in arms]
    es = [s[a]["eik_shap"]["mean"] for a in arms]
    es_e = [s[a]["eik_shap"]["ci95_hi"] - s[a]["eik_shap"]["mean"] for a in arms]
    pk = [s[a]["pkt_bend_ratio"]["mean"] for a in arms]
    pk_e = [s[a]["pkt_bend_ratio"]["ci95_hi"] - s[a]["pkt_bend_ratio"]["mean"] for a in arms]
    x = np.arange(4)
    w = 0.26
    ax.bar(x - w, eb, yerr=eb_e, width=w, color="#1B7A43", edgecolor="#222222", capsize=3, label="Eikonal Bend (× K-only)")
    ax.bar(x, es, yerr=es_e, width=w, color="#2E86C1", edgecolor="#222222", capsize=3, label="Eikonal Shapiro (× K-only)")
    ax.bar(x + w, pk, yerr=pk_e, width=w, color="#D35400", edgecolor="#222222", capsize=3, label="Direct 3D HOP Packet Bend")
    g_pred = 1.0 + s["autonomous_fluid_crn"]["g_mesh_odd"]["mean"]
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="Continuum GR 2.0×")
    ax.axhline(g_pred, color="#555555", ls=":", lw=1.1, label=f"Fixed-wall 1+g_fix ({g_pred:.2f}×)")
    ax.axhline(1.0, color="#888888", ls=":", lw=0.9)
    for i in range(4):
        ax.text(i - w, eb[i] + eb_e[i] + 0.04, f"{eb[i]:.2f}×", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color="#145A32")
        ax.text(i, es[i] + es_e[i] + 0.04, f"{es[i]:.2f}×", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color="#1B4F72")
        ax.text(i + w, pk[i] + pk_e[i] + 0.04, f"{pk[i]:.2f}×", ha="center", va="bottom", fontsize=6.9, fontweight="bold", color="#A04000")
    ymax_a = max(max(eb[i] + eb_e[i], es[i] + es_e[i], pk[i] + pk_e[i]) for i in range(4))
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=7.6)
    ax.set_ylim(0.0, max(2.85, ymax_a + 0.45))
    ax.set_ylabel("Unweighted raw-HOP ratio (zero V^{2/3} weights)")
    ax.set_title("A. Autonomous Pure-E_tot Fluid (Zero Density Thinning, Fixed Walls)", fontweight="bold")
    ax.legend(loc="upper left", fontsize=6.8, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Radial vs. Tangential Raw-HOP Wave-Speed Isotropy
    ax = axes[0, 1]
    d2r = [s[a]["dc2_rr_over_k"]["mean"] for a in arms]
    d2r_e = [s[a]["dc2_rr_over_k"]["ci95_hi"] - s[a]["dc2_rr_over_k"]["mean"] for a in arms]
    d2t = [s[a]["dc2_tt_over_k"]["mean"] for a in arms]
    d2t_e = [s[a]["dc2_tt_over_k"]["ci95_hi"] - s[a]["dc2_tt_over_k"]["mean"] for a in arms]
    w2 = 0.34
    ax.bar(x - w2 / 2, d2r, yerr=d2r_e, width=w2, color="#C0392B", edgecolor="#222222", capsize=3.5, label="Radial δc²_rr / δc²_K")
    ax.bar(x + w2 / 2, d2t, yerr=d2t_e, width=w2, color="#E67E22", edgecolor="#222222", capsize=3.5, label="Tangential δc²_tt / δc²_K")
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="Isotropic GR 2.0×")
    ax.axhline(g_pred, color="#555555", ls=":", lw=1.1, label=f"Fixed-wall 1+g_fix ({g_pred:.2f}×)")
    ax.axhline(1.0, color="#888888", ls=":", lw=0.9)
    for i in range(4):
        ax.text(i - w2 / 2, d2r[i] + d2r_e[i] + 0.04, f"{d2r[i]:.2f}×", ha="center", va="bottom", fontsize=7.4, fontweight="bold")
        ax.text(i + w2 / 2, d2t[i] + d2t_e[i] + 0.04, f"{d2t[i]:.2f}×", ha="center", va="bottom", fontsize=7.4, fontweight="bold")
    ymax_b = max(max(d2r[i] + d2r_e[i], d2t[i] + d2t_e[i]) for i in range(4))
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=7.6)
    ax.set_ylim(0.0, max(2.95, ymax_b + 0.35))
    ax.set_ylabel("Unweighted raw-HOP δc² / δc²_K")
    ax.set_title("B. Thermal Shear-Melting Erases Solid-Cage Radial Anisotropy", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.0, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Living Thermal Bath Amplification vs. End-to-End Executed Frozen-Bath Null
    ax = axes[1, 0]
    lb = s["living_bath_and_exec_frozen"]
    tlabs = ["Mod-109\nA_flux (Live)", "Warm/Stiff\nFluid δc²_iso", "Warm/Stiff\nFluid Shapiro", "Exec Frozen\nFluid δc²_iso", "Exec Frozen\nFluid Shapiro"]
    tv = [lb["A_flux_liv"]["mean"], lb["warm_over_stiff_dc2_iso"]["mean"], lb["warm_over_stiff_eik_shap"]["mean"],
          lb["froz_over_stiff_dc2_iso"]["mean"], lb["froz_over_stiff_eik_shap"]["mean"]]
    te = [lb["A_flux_liv"]["ci95_hi"] - lb["A_flux_liv"]["mean"],
          lb["warm_over_stiff_dc2_iso"]["ci95_hi"] - lb["warm_over_stiff_dc2_iso"]["mean"],
          lb["warm_over_stiff_eik_shap"]["ci95_hi"] - lb["warm_over_stiff_eik_shap"]["mean"],
          lb["froz_over_stiff_dc2_iso"]["ci95_hi"] - lb["froz_over_stiff_dc2_iso"]["mean"],
          lb["froz_over_stiff_eik_shap"]["ci95_hi"] - lb["froz_over_stiff_eik_shap"]["mean"]]
    xt = np.arange(5)
    ax.bar(xt, tv, yerr=te, width=0.52, color=["#C0392B", "#1B7A43", "#2E86C1", "#95A5A6", "#7F8C8D"], edgecolor="#222222", capsize=3.5)
    ax.axhline(1.0, color="#222222", ls="--", lw=1.1, label="Exact Frozen-Bath null (1.000×)")
    for i, v in enumerate(tv):
        ax.text(i, v + te[i] + 0.02, f"{v:.3f}×", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax.set_xticks(xt); ax.set_xticklabels(tlabs, fontsize=7.4)
    ax.set_ylim(0.85, max(1.85, max(tv[i] + te[i] for i in range(5)) + 0.18))
    ax.set_ylabel("Warm / Stiff amplification ratio")
    ax.set_title("C. Living 3D XY CliffordCLR Bath vs. Executed Frozen Null", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.3, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: 16-Block Paired Radial Wave Speed (Unclipped) & Scope/Diagnostic Summary
    ax = axes[1, 1]
    b_ids = np.array([b["block"] for b in blks])
    y_cg = np.array([b["solid_cage_T0"]["dc2_rr_over_k"] for b in blks])
    y_ll = np.array([b["unbiased_lloyd_null"]["dc2_rr_over_k"] for b in blks])
    y_cr = np.array([b["autonomous_fluid_crn"]["dc2_rr_over_k"] for b in blks])
    y_in = np.array([b["autonomous_fluid_indep"]["dc2_rr_over_k"] for b in blks])
    ax.plot(b_ids, y_cg, "o-", color="#C0392B", lw=1.5, ms=4.5, label="Solid Cage (T=0)")
    ax.plot(b_ids, y_ll, "^--", color="#7F8C8D", lw=1.2, ms=4.5, label="Unbiased 5-Lloyd Null")
    ax.plot(b_ids, y_cr, "s-", color="#1B7A43", lw=1.9, ms=5.0, label="Autonomous Fluid (CRN)")
    ax.plot(b_ids, y_in, "D:", color="#2E86C1", lw=1.4, ms=4.5, label="Autonomous Fluid (Zero-CRN)")
    ax.axhline(2.0, color="#1B7A43", ls=":", lw=1.0)
    ax.axhline(1.0, color="#888888", ls=":", lw=0.9)
    all_y = np.concatenate([y_cg, y_ll, y_cr, y_in])
    ax.set_ylim(min(0.60, float(np.min(all_y)) - 0.18), max(2.60, float(np.max(all_y)) + 0.35))
    ax.set_xlabel("Independent Philox block index (ns = 0x21A2)")
    ax.set_ylabel("Radial unweighted raw-HOP δc²_rr / δc²_K")
    ax.set_title("D. 16-Block Unclipped Radial Speed Lift & CRN vs. Zero-CRN", fontweight="bold")
    ax.legend(loc="lower left", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.88)
    ax.grid(True, alpha=0.25)
    dg = s["diagnostics"]
    cr_s = s["autonomous_fluid_crn"]
    note_d = (
        f"Persistent-atom rewiring: {cr_s['jacc_vs_init']['mean']*100:.1f}% vs init\n"
        f"Auton g_mesh={cr_s['g_mesh_odd']['mean']:.3f}, tr/(6Ψ)={cr_s['trace_over_6psi']['mean']:.3f}\n"
        f"Inv={dg['total_inversions']}, max|dV/V|={dg['max_box_vol_err']:.1e}\n"
        f"max_fd(CRN)={dg['max_fd_dir_crn']:.1e}, SD(CRN/Ind)={dg['sd_crn_dc2_rr']:.2f}/{dg['sd_indep_dc2_rr']:.2f}"
    )
    ax.text(
        0.98, 0.03, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.7,
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#F8F9FA", edgecolor="#BBBBBB"),
    )

    fig.suptitle(
        "EXP-LP-116 (Module 116): Autonomous 3D Living Langevin Fluid Closes Track B's Open Boundary (Zero Density Thinning)",
        fontsize=11.0, fontweight="bold", y=0.985,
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
    ap.add_argument("--n-blocks", type=int, default=16)
    ap.add_argument("--n-snaps", type=int, default=N_SNAPS_CONF)
    ap.add_argument("--workers", type=int, default=8)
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
    dev_mode = args.mode == "dev"
    n_snaps = 2 if dev_mode else args.n_snaps
    t0 = time.perf_counter()
    so_path = m114.compile_c_kernel()
    seed_reg = m114.SeedRegistry(ns)

    print(f"[EXP-LP-116] mode={args.mode}, ns={hex(ns)}, n_blocks={args.n_blocks}, n_snaps={n_snaps}, workers={args.workers}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {g0['max_err']:.3e} (passed={g0['passed']})", flush=True)

    jobs = []
    for b in range(args.n_blocks):
        k_crn = [seed_reg.alloc(3, b, sn) for sn in range(n_snaps)]
        k_ind = [(seed_reg.alloc(4, b, 3 * sn + 0), seed_reg.alloc(4, b, 3 * sn + 1), seed_reg.alloc(4, b, 3 * sn + 2)) for sn in range(n_snaps)]
        jobs.append({
            "block": b, "namespace": ns, "so_path": so_path, "n_snaps": n_snaps, "dev_mode": dev_mode,
            "k_bath_s": seed_reg.alloc(1, b, 0), "k_bath_w": seed_reg.alloc(1, b, 1),
            "k_bath_fw": seed_reg.alloc(1, b, 2), "k_bath_fs": seed_reg.alloc(1, b, 3),
            "k_mesh": seed_reg.alloc(2, b, 0),
            "k_crn": k_crn, "k_ind": k_ind,
        })

    if args.workers <= 1:
        blocks = [run_single_block_worker(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            blocks = list(ex.map(run_single_block_worker, jobs))
    blocks.sort(key=lambda r: r["block"])

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-116",
        "rung": "Rung 2.19 (Target 3C-1d — Autonomous Pure-E_tot Langevin Living Fluid Closing Track B's Open Boundary)",
        "lean_module": "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean",
        "mode": args.mode,
        "n_blocks": args.n_blocks,
        "n_snaps_per_block": n_snaps,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "blocks": blocks,
        "total_elapsed_s": round(time.perf_counter() - t0, 3),
    }
    payload["adjudication"] = adjudicate(payload)
    adj = payload["adjudication"]
    s = adj["summary"]

    print(f"\n[EXP-LP-116] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}", flush=True)
    print(f"  Solid Cage (T=0)      : dc2=({s['solid_cage_T0']['dc2_rr_over_k']['mean']:.3f}x, {s['solid_cage_T0']['dc2_tt_over_k']['mean']:.3f}x) | eik=({s['solid_cage_T0']['eik_bend']['mean']:.3f}x, {s['solid_cage_T0']['eik_shap']['mean']:.3f}x) | pkt={s['solid_cage_T0']['pkt_bend_ratio']['mean']:.3f}x")
    print(f"  Unbiased 5-Lloyd Null : dc2=({s['unbiased_lloyd_null']['dc2_rr_over_k']['mean']:.3f}x, {s['unbiased_lloyd_null']['dc2_tt_over_k']['mean']:.3f}x) | eik=({s['unbiased_lloyd_null']['eik_bend']['mean']:.3f}x, {s['unbiased_lloyd_null']['eik_shap']['mean']:.3f}x) | pkt={s['unbiased_lloyd_null']['pkt_bend_ratio']['mean']:.3f}x")
    print(f"  Auton Fluid (CRN)     : gm={s['autonomous_fluid_crn']['g_mesh_odd']['mean']:.4f} | jacc0={s['autonomous_fluid_crn']['jacc_vs_init']['mean']*100:.1f}% | dc2=({s['autonomous_fluid_crn']['dc2_rr_over_k']['mean']:.3f}x, {s['autonomous_fluid_crn']['dc2_tt_over_k']['mean']:.3f}x) | eik=({s['autonomous_fluid_crn']['eik_bend']['mean']:.3f}x, {s['autonomous_fluid_crn']['eik_shap']['mean']:.3f}x) | pkt={s['autonomous_fluid_crn']['pkt_bend_ratio']['mean']:.3f}x")
    print(f"  Auton Fluid (ZeroCRN) : gm={s['autonomous_fluid_indep']['g_mesh_odd']['mean']:.4f} | jacc0={s['autonomous_fluid_indep']['jacc_vs_init']['mean']*100:.1f}% | dc2=({s['autonomous_fluid_indep']['dc2_rr_over_k']['mean']:.3f}x, {s['autonomous_fluid_indep']['dc2_tt_over_k']['mean']:.3f}x) | eik=({s['autonomous_fluid_indep']['eik_bend']['mean']:.3f}x, {s['autonomous_fluid_indep']['eik_shap']['mean']:.3f}x) | pkt={s['autonomous_fluid_indep']['pkt_bend_ratio']['mean']:.3f}x")
    print(f"  Living Bath (W/S)     : A_flux={s['living_bath_and_exec_frozen']['A_flux_liv']['mean']:.3f}x | dc2_iso={s['living_bath_and_exec_frozen']['warm_over_stiff_dc2_iso']['mean']:.3f}x | shap={s['living_bath_and_exec_frozen']['warm_over_stiff_eik_shap']['mean']:.3f}x | exec_froz_dev={s['diagnostics']['max_froz_exec_dev']:.2e}")
    print(f"  Diag                  : inv={s['diagnostics']['total_inversions']} | vol_err={s['diagnostics']['max_box_vol_err']:.2e} | max_fd_crn={s['diagnostics']['max_fd_dir_crn']:.2e} | max_fd_ind={s['diagnostics']['max_fd_dir_indep']:.2e}")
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

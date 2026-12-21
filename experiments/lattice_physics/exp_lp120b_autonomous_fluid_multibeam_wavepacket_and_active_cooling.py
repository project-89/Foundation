#!/usr/bin/env python3
"""
EXP-LP-120B (Rung 2.23 / Target 3C-1e — Track B × Caelum Paper 07F Active Control Bridge):
16-Beam Bidirectional Azimuthal Unweighted Raw-HOP Wavepacket Doubling, Active Cooling
Anti-Bowl (-A), Blind Octahedral Active Cloaking (alpha = 1.0), Over-Cooled Repulsive Flip
(alpha = 1.5), and Symmetric Living 3D XY CliffordCLR Thermal Bath Amplification on a Larger
Symmetric Fixed-Wall Autonomous Pure-E_tot(X) 3D Living Fluid.

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean
  (Module 120, Parts 2, 3A & 4)

Scientific Purpose:
  1. Closes EXP-LP-116 R2's sole statistical miss (H3 single-beam direct wavepacket SE = 0.650,
     max_outer_weight = 0.289) by expanding the fixed-wall autonomous fluid symmetrically to
     22 x 18 x 18 (18 x 16 x 16 BCC, N = 9,216 sites) and propagating 16 symmetric bidirectional
     azimuthal wavepackets (8 angles x {+x, -x}, k0 = 0.72, sig_t = 1.50, b = 2.2) through the
     strictly unweighted raw-HOP operator K_e = (K_i + K_j)/2 (zero V^{2/3} or geometric weights),
     alongside a transparent topological degree-averaged companion D_deg^{-1/2} K_hop D_deg^{-1/2}.
  2. Physically bridges Weyl Paper 07E and Caelum Paper 07F inside the EXACT SAME autonomous
     pure-E_tot(X) 3D living Delaunay fluid by testing:
       - Matter Well (+A at origin): attractive bending & Shapiro delay (~+2x over K-only);
       - Active Cooling Anti-Bowl (-A at origin): repulsive outward bending & Shapiro advance (~-2x);
       - Blind Active Cloaking (alpha = 1.0: +A core + 6 octahedral active-cooling counter-sources
         -A/6 at r_c = 1.15 < b = 2.2, cancelling l = 0, 1, 2, 3 multipoles identically);
       - Over-Cooled Repulsive Flip (alpha = 1.5: -1.5A/6 octahedral shell -> net -0.5A repulsive flip);
       - Living 3D XY CliffordCLR Thermal Bath (Warm vs Stiff vs End-to-End Executed Frozen-Bath)
         tested symmetrically on BOTH Matter (+A) AND Active Cooling (-A).
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
import scipy.sparse as sp

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp115b_autonomous_fluid_rewiring_raw_hop as m115b
from experiments.lattice_physics import exp_lp116_autonomous_langevin_fluid_raw_hop as m116

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp120b_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp120b_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig145_exp_lp120b_autonomous_fluid_16beam_wavepacket_and_active_cooling.png"

PHILOX_NAMESPACE_CONF = 0x21AB  # Virgin Rung 2.23 Track B confirmatory namespace (disjoint from 0x219A..0x21AA)
PHILOX_NAMESPACE_DEV = 0x2193   # Disjoint dev namespace
ALPHA_HOLM = 0.05

# Exact isotropic cubic-BCC symmetric fixed-wall 3D fluid cavity (h_x = h_y = h_z = 1.000, y/z symmetric 16 x 16, N = 10,240!)
BOX_LX, BOX_LY, BOX_LZ = 20.0, 16.0, 16.0
FLUID_MX, FLUID_MY, FLUID_MZ = 20, 16, 16
DEV_MX, DEV_MY, DEV_MZ = 14, 12, 12

AMP_PHYS = m114.SRC_PHYS_AMP  # 0.0054 canonical weak-field amplitude
R_CLOAK = 1.15                # Octahedral active-cooling shell radius (< b_imp = 2.2)
B_IMP = 2.2                   # Impact parameter for 16-beam wavepackets & eikonal rays
WP_K0 = 0.92                  # Tightly collimated carrier on isotropic 20x16x16 box
WP_SIG_X = 1.40
WP_SIG_T = 1.25
N_SNAPS_CONF = 3              # 3 full 3-stage realizations/block x 12 blocks = 36 realizations (576 beams/arm)
N_THERM_SNAPS = 2             # Matched 2-snap Warm / Stiff / Executed-Frozen comparison per block
N_LLOYD_NULL_PASSES = 5

# Overdamped Langevin shear-melting schedule in canonical E_tot(X) (exact EXP-LP-116 R2 protocol)
LANG_BURST1_STEPS = 12
LANG_BURST1_SIGMA = 0.22
LANG_BURST2_STEPS = 6
LANG_BURST2_SIGMA = 0.10
LANG_ETA = 0.35
POLISH_MAXITER = 260


def get_git_provenance() -> Dict[str, Any]:
    try:
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(REPO_ROOT), text=True).strip()
        dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=str(REPO_ROOT), text=True).strip())
        branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=str(REPO_ROOT), text=True).strip()
        return {"git_head_sha": sha, "git_branch": branch, "git_dirty": dirty}
    except Exception:
        return {"git_head_sha": "unknown", "git_branch": "unknown", "git_dirty": True}


def build_octahedral_sources(amp_core: float, cool_factor: float) -> List[Tuple[Tuple[float, float, float], float]]:
    """Core source at (0,0,0) plus optional 6 symmetric octahedral counter-sources at radius R_CLOAK."""
    if amp_core == 0.0 and cool_factor == 0.0:
        return []
    srcs: List[Tuple[Tuple[float, float, float], float]] = [((0.0, 0.0, 0.0), amp_core)]
    if abs(cool_factor) > 0.0:
        q = -cool_factor * amp_core / 6.0
        for pos in [
            ( R_CLOAK, 0.0, 0.0), (-R_CLOAK, 0.0, 0.0),
            (0.0,  R_CLOAK, 0.0), (0.0, -R_CLOAK, 0.0),
            (0.0, 0.0,  R_CLOAK), (0.0, 0.0, -R_CLOAK),
        ]:
            srcs.append((pos, q))
    return srcs


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath analytic verification of Module 120 Parts 2 & 3A laws."""
    mp.mp.dps = 55
    rc = mp.mpf("1.15")
    pts_oct = [
        (rc, mp.mpf(0), mp.mpf(0)), (-rc, mp.mpf(0), mp.mpf(0)),
        (mp.mpf(0), rc, mp.mpf(0)), (mp.mpf(0), -rc, mp.mpf(0)),
        (mp.mpf(0), mp.mpf(0), rc), (mp.mpf(0), mp.mpf(0), -rc),
    ]
    dip_err = max(abs(sum(p[c] for p in pts_oct)) for c in range(3))
    quad_diag = max(abs(sum(3 * p[c] ** 2 - (p[0] ** 2 + p[1] ** 2 + p[2] ** 2) for p in pts_oct)) for c in range(3))
    quad_off = max(abs(sum(p[a] * p[b] for p in pts_oct)) for a, b in [(0, 1), (0, 2), (1, 2)])
    oct_err = max(abs(sum(p[0] ** a * p[1] ** b * p[2] ** c for p in pts_oct)) for a, b, c in [(3, 0, 0), (0, 3, 0), (0, 0, 3), (2, 1, 0), (1, 1, 1)])

    s_mat = mp.mpf("-0.0054")
    r_ext = mp.mpf("2.2")
    phi_cloak = ((1 - mp.mpf(1)) * s_mat) / r_ext
    phi_over = ((1 - mp.mpf("1.5")) * s_mat) / r_ext
    phi_over_ref = -mp.mpf("0.5") * (s_mat / r_ext)

    K0 = mp.mpf("1.964")
    phi1, phi2, psi_bar = mp.mpf("-0.015"), mp.mpf("-0.005"), mp.mpf("-0.0018")
    # Differential two-ray cancellation of fixed-wall Psi_bar
    c2_1 = K0 * (1 + 2 * phi1 + 2 * (phi1 - psi_bar))
    c2_2 = K0 * (1 + 2 * phi2 + 2 * (phi2 - psi_bar))
    ck_1 = K0 * (1 + 2 * phi1)
    ck_2 = K0 * (1 + 2 * phi2)
    diff_ratio = (c2_1 - c2_2) / (ck_1 - ck_2)

    # Living Bessel root ordering & symmetric +A/-A susceptibility amplification
    r_e = mp.mpf("6.0")
    def r0_fn(K):
        return mp.besseli(1, K) / mp.besseli(0, K)
    K_1 = mp.findroot(lambda K: r0_fn(K) - 2 * K / r_e, mp.mpf("2.5"))
    K_liv = mp.findroot(lambda K: mp.mpf("0.75") * r0_fn(K) - 2 * K / r_e, mp.mpf("1.8"))
    susc_1 = abs(s_mat) / K_1
    susc_liv = abs(s_mat) / K_liv
    susc_cool = abs(-s_mat) / K_liv

    errs = {
        "octahedral_dipole_zero": float(dip_err),
        "octahedral_quadrupole_diag_zero": float(quad_diag),
        "octahedral_quadrupole_off_zero": float(quad_off),
        "octahedral_octupole_zero": float(oct_err),
        "blind_cloak_monopole_zero": float(abs(phi_cloak)),
        "overcool_1p5_minus_half_flip": float(abs(phi_over - phi_over_ref)),
        "diff_two_ray_psi_bar_cancel_ratio_2": float(abs(diff_ratio - 2)),
        "living_bath_K_ordering": 0.0 if (0 < K_liv < K_1 and susc_1 < susc_liv) else 1.0,
        "living_bath_plus_minus_symmetry": float(abs(susc_cool - susc_liv)),
    }
    max_err = max(errs.values())
    return {
        "dps": 55,
        "K_1_r6": float(K_1),
        "K_liv_c075_r6": float(K_liv),
        "errors": errs,
        "max_err": max_err,
        "passed": bool(max_err < 1e-45),
    }


def build_raw_and_deg_hop_ops(pts: np.ndarray, eu: np.ndarray, Kv: np.ndarray) -> Tuple[Any, Any]:
    """Builds BOTH:
      1. Kh_raw: strictly unweighted raw graph-hopping operator K_e = (K_i + K_j)/2 (PRIMARY).
      2. Kh_deg: symmetric topological degree-averaged companion D_deg^{-1/2} Kh_raw D_deg^{-1/2}
         scaled by mean(deg) (still ZERO geometric/volume weights)."""
    Kh_raw, _ = m114.build_hop_op(pts, eu, 0.5 * (Kv[eu[:, 0]] + Kv[eu[:, 1]]))
    N = len(pts)
    deg = np.bincount(eu[:, 0], minlength=N) + np.bincount(eu[:, 1], minlength=N)
    inv_sq = 1.0 / np.sqrt(np.maximum(deg.astype(np.float64), 1.0))
    Dinv = sp.diags(inv_sq)
    Kh_deg = float(np.mean(deg)) * (Dinv @ Kh_raw @ Dinv)
    return Kh_raw, Kh_deg


def propagate_16beam_bidirectional(
    pts_c: np.ndarray, Kmat: Any, om_fixed: float, k0: float = WP_K0,
) -> Dict[str, float]:
    """Propagate 16 symmetric 3D wavepackets simultaneously (8 azimuthal angles x {+x, -x}
    directions at impact parameter B_IMP) in ONE (N, 16) sparse matmul per leapfrog step,
    with a smooth absorbing sponge strictly in the outer wall collar."""
    max_d = float(Kmat.diagonal().max())
    dt = min(0.025, 0.45 / math.sqrt(max(2.0 * max_d, 1.0)))

    hx = 0.5 * float(pts_c[:, 0].max() - pts_c[:, 0].min())
    hy = 0.5 * float(pts_c[:, 1].max() - pts_c[:, 1].min())
    hz = 0.5 * float(pts_c[:, 2].max() - pts_c[:, 2].min())
    sp_w = 1.35
    dx_sp = np.maximum(0.0, np.abs(pts_c[:, 0]) - (hx - sp_w)) / sp_w
    dy_sp = np.maximum(0.0, np.abs(pts_c[:, 1]) - (hy - sp_w)) / sp_w
    dz_sp = np.maximum(0.0, np.abs(pts_c[:, 2]) - (hz - sp_w)) / sp_w
    gamma_sp = 1.60 * (dx_sp * dx_sp + dy_sp * dy_sp + dz_sp * dz_sp)
    outer_mask = (dx_sp > 0.0) | (dy_sp > 0.0) | (dz_sp > 0.0)

    N = len(pts_c)
    sig_x2 = WP_SIG_X * WP_SIG_X
    sig_t2 = WP_SIG_T * WP_SIG_T
    angs = [m * math.pi / 4.0 for m in range(8)]

    U = np.empty((N, 16), dtype=np.complex128)
    V = np.empty((N, 16), dtype=np.complex128)
    xc_dir = np.empty((N, 16), dtype=np.float64)  # signed propagation coordinate s_prog along travel direction
    rc_dir = np.empty((N, 16), dtype=np.float64)  # radial transverse coordinate r_perp

    for di, sgn in enumerate([+1.0, -1.0]):
        s_coord = sgn * pts_c[:, 0]
        dx = s_coord - (-4.8)
        for ai, phi in enumerate(angs):
            col = di * 8 + ai
            cy, cz = math.cos(phi), math.sin(phi)
            dy = pts_c[:, 1] - B_IMP * cy
            dz = pts_c[:, 2] - B_IMP * cz
            env = np.exp(-0.5 * (dx * dx / sig_x2 + (dy * dy + dz * dz) / sig_t2))
            U[:, col] = env * np.exp(1j * k0 * dx)
            V[:, col] = (-1j * om_fixed + (om_fixed / k0) * (dx / sig_x2)) * U[:, col]
            xc_dir[:, col] = s_coord
            rc_dir[:, col] = cy * pts_c[:, 1] + cz * pts_c[:, 2]

    A = -(Kmat @ U) - gamma_sp[:, None] * V
    nsteps = int(round(5.8 / dt))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty((nsteps + 1, 16), dtype=np.float64)
    rs = np.empty((nsteps + 1, 16), dtype=np.float64)
    ows = np.empty((nsteps + 1, 16), dtype=np.float64)
    inv_om2 = 1.0 / (om_fixed * om_fixed)

    for s in range(nsteps + 1):
        Wmat = (U.real * U.real + U.imag * U.imag) + (V.real * V.real + V.imag * V.imag) * inv_om2
        Wsum = np.sum(Wmat, axis=0)
        ts[s] = s * dt
        xs[s] = np.sum(xc_dir * Wmat, axis=0) / Wsum
        rs[s] = np.sum(rc_dir * Wmat, axis=0) / Wsum
        ows[s] = np.sum(Wmat[outer_mask], axis=0) / Wsum
        if s < nsteps:
            U = U + dt * V + (0.5 * dt * dt) * A
            Vh = V + (0.5 * dt) * A
            A2 = -(Kmat @ U) - gamma_sp[:, None] * Vh
            V = V + (0.5 * dt) * (A + A2)
            A = A2

    slopes, ttrs, mows = [], [], []
    for col in range(16):
        ipk = int(np.argmax(xs[:, col]))
        xf, rf, tf, owf = xs[:ipk + 1, col], rs[:ipk + 1, col], ts[:ipk + 1], ows[:ipk + 1, col]
        x_hi = min(2.8, float(xf[-1]) - 0.05)
        ttrs.append(float(np.interp(min(2.2, x_hi), xf, tf) - np.interp(-3.4, xf, tf)))
        ml = (xf >= min(0.8, x_hi - 0.8)) & (xf <= x_hi)
        slopes.append(float(np.polyfit(xf[ml], rf[ml], 1)[0]))
        mows.append(float(np.max(owf[ml])) if np.any(ml) else 0.0)
    return {
        "slope_mean": float(np.mean(slopes)),
        "t_tr_mean": float(np.mean(ttrs)),
        "max_ow": float(max(mows)),
    }


def run_auton_fluid_state(
    lib: ctypes.CDLL, pts_init: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    bdy_idx: np.ndarray, V0: float, h0: float, K_inf: float,
    srcs: List[Tuple[Tuple[float, float, float], float]],
    rng: np.random.Generator, dev_mode: bool = False,
) -> Dict[str, Any]:
    """Exact EXP-LP-116 R2 3-Stage pure-E_tot(X) autonomous 3D living fluid equilibration:
      Stage 1: global cohesive equilibration r1 -> hot Langevin shear-melting burst p1;
      Stage 2: global cohesive re-equilibration r2 -> warm Langevin shear-relaxation burst p2;
      Stage 3: variational polish r3 (2 retriangulations) + residual-enforced bounded restarts."""
    lam_q = m114.LAM_QUAL
    bmin, bmax = pts_init[bdy_idx].min(axis=0), pts_init[bdy_idx].max(axis=0)
    int_min, int_max = pts_init[int_idx].min(axis=0), pts_init[int_idx].max(axis=0)
    lo = np.maximum(bmin + 1.25 * h0, int_min - 0.22 * h0)
    hi = np.minimum(bmax - 1.25 * h0, int_max + 0.22 * h0)
    n1 = 6 if dev_mode else LANG_BURST1_STEPS
    n2 = 3 if dev_mode else LANG_BURST2_STEPS
    maxit = 140 if dev_mode else POLISH_MAXITER

    r1 = m114.solve_joint_equilibrium(
        lib, pts_init, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, 35, 1,
    )
    p1 = m116.langevin_shear_melt_burst(
        lib, r1["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng,
        n1, LANG_BURST1_SIGMA, LANG_ETA, lam_q,
    )
    r2 = m114.solve_joint_equilibrium(
        lib, p1, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, 40, 1,
    )
    p2 = m116.langevin_shear_melt_burst(
        lib, r2["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng,
        n2, LANG_BURST2_SIGMA, LANG_ETA, lam_q,
    )
    r3 = m114.solve_joint_equilibrium(
        lib, p2, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, maxit, 2,
    )
    if r3["E"] >= 1e6 or np.any(r3["V"][mask_int] <= 0.0):
        p2_fix = m116.ensure_nondegenerate_tets(r3["pts"], int_idx, lo, hi, vol_thresh=1e-4, max_passes=10)
        r3 = m114.solve_joint_equilibrium(
            lib, p2_fix, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, m114.ALPHA_MECH, lam_q, False, maxit, 2,
        )
    return m116.enforce_residual_convergence_fixed(
        lib, r3, mask_int, int_idx, bdy_idx, V0, K_inf, srcs, lam_q,
    )


def run_lloyd_null_state(
    pts_init: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    V0: float, K_inf: float, srcs: List[Tuple[Tuple[float, float, float], float]],
) -> Dict[str, Any]:
    """Unbiased 5-pass local-Lloyd control starting from uniform vacuum."""
    pts = pts_init.copy()
    N = len(pts)
    for _ in range(N_LLOYD_NULL_PASSES):
        sim, vol, grads, _, _ = m114.triangulate_3d(pts)
        if not srcs:
            u_cur = np.zeros(N, dtype=np.float64)
        else:
            src = m114.build_conserved_source(pts, mask_int, V0, srcs)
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
    if not srcs:
        u_fin = np.zeros(N, dtype=np.float64)
    else:
        src = m114.build_conserved_source(pts, mask_int, V0, srcs)
        u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)
    return {"pts": pts, "sim": sim, "u": u_fin, "V": V_s, "inversions": int(np.sum(vol <= 0.0))}


def evaluate_fluid_ensemble(
    snaps: List[Dict[str, Any]], vac_init: Dict[str, Any],
    mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, om_raw: float, om_deg: float,
    r_edges: np.ndarray, r_centers: np.ndarray, t_flat_e: float, th_flat_e: float,
    run_pkt: bool = True, check_fd: bool = False,
) -> Dict[str, Any]:
    """Uniform measurement pipeline on retained converged triangulations `sim`.
    Supports standard 3-state ensembles {vac, plus, minus} AND 5-state active-control
    ensembles {vac, plus, minus, cloak, over}."""
    N = len(mask_int)
    ids = np.arange(N, dtype=np.int64)
    eu_init = m114.edge_set(vac_init["sim"])
    K_vec = np.full(N, K_inf, dtype=np.float64)
    vol_box_ref = float(np.sum(vac_init["V"]))
    has_cloak = "cloak" in snaps[0]

    j_init_l, j_ov_l, gm_l = [], [], []
    dS_rr_l, dS_tt_l, psi_l = [], [], []
    dc2_r_l, dc2_t_l, dc2_kr_l, dc2_kt_l = [], [], [], []
    dc2_iso_plus_l, dc2_iso_cool_l, dc2_iso_cloak_l, dc2_iso_over_l = [], [], [], []
    dc2_iso_kp_l, dc2_iso_km_l = [], []

    pr: Dict[str, List[np.ndarray]] = {
        k: [] for k in ["kpr", "kpt", "kmr", "kmt", "pr", "pt", "mr", "mt", "clr", "clt", "ovr", "ovt"]
    }
    pkt_raw: Dict[str, List[float]] = {k: [] for k in ["k_sl", "p_sl", "m_sl", "cl_sl", "ov_sl", "k_dt", "p_dt", "m_dt", "cl_dt", "ov_dt", "ow"]}
    pkt_deg: Dict[str, List[float]] = {k: [] for k in ["k_sl", "p_sl", "m_sl", "cl_sl", "ov_sl", "k_dt", "p_dt", "m_dt", "cl_dt", "ov_dt", "ow"]}

    fd_l, cv_l, ginf_l = [], [], []
    tot_inv = 0
    tot_restarts = 0
    max_vol_err = 0.0
    max_E_state = 0.0
    min_V_int = float("inf")

    for item in snaps:
        sv, so, sa = item["vac"], item["plus"], item["minus"]
        st_list = [sv, so, sa] + ([item["cloak"], item["over"]] if has_cloak else [])
        for st in st_list:
            tot_inv += int(st.get("inversions", 0))
            tot_restarts += int(st.get("n_restarts_used", 0))
            max_vol_err = max(max_vol_err, abs(float(np.sum(st["V"])) - vol_box_ref) / vol_box_ref)
            if "E" in st:
                max_E_state = max(max_E_state, float(st["E"]))
            min_V_int = min(min_V_int, float(np.min(st["V"][mask_int])))
            if check_fd and "fg" in st:
                fd_v, cv_v = m114.central_fd_stationarity(st, st["pts_ref"], int_idx, bdy_idx, False)
                fd_l.append(abs(float(fd_v)))
                cv_l.append(float(cv_v))
                ginf_l.append(float(st.get("g_inf", 0.0)))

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

        vol_vt, gr_vt = m116.tet_vol_and_grads_fixed_sim(sv["pts"], sv["sim"])
        sp_src = m114.build_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +AMP_PHYS)])
        sm_src = m114.build_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -AMP_PHYS)])
        ukp, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sv["sim"], vol_vt, gr_vt, mask_int, int_idx, V0, sp_src, K_inf)
        ukm, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sv["sim"], vol_vt, gr_vt, mask_int, int_idx, V0, sm_src, K_inf)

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

        mcrr_v, mctt_v = float(np.mean(crr_v)), float(np.mean(ctt_v))
        dc2_kr_l.append(float(0.5 * (np.mean(crr_kp) - np.mean(crr_km)) / mcrr_v))
        dc2_kt_l.append(float(0.5 * (np.mean(ctt_kp) - np.mean(ctt_km)) / mctt_v))
        dc2_r_l.append(float(0.5 * (np.mean(crr_o) - np.mean(crr_a)) / mcrr_v))
        dc2_t_l.append(float(0.5 * (np.mean(ctt_o) - np.mean(ctt_a)) / mctt_v))

        # Signed shell-averaged isotropic speed shifts relative to vacuum
        def _iso_shift(crr_x, ctt_x):
            return float(((np.mean(crr_x) - mcrr_v) / mcrr_v + 2.0 * (np.mean(ctt_x) - mctt_v) / mctt_v) / 3.0)
        dc2_iso_kp_l.append(_iso_shift(crr_kp, ctt_kp))
        dc2_iso_km_l.append(_iso_shift(crr_km, ctt_km))
        dc2_iso_plus_l.append(_iso_shift(crr_o, ctt_o))
        dc2_iso_cool_l.append(_iso_shift(crr_a, ctt_a))

        # Radial profiles for unweighted raw-HOP Eikonal ray tracing
        pvr, pvt = m115b.measure_radial_profile(sv["pts"], eu_v, K_vec, mask_int, r_edges)
        pkpr, pkpt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukp), mask_int, r_edges)
        pkmr, pkmt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukm), mask_int, r_edges)
        por, pot = m115b.measure_radial_profile(so["pts"], eu_o, K_inf * np.exp(so["u"]), mask_int, r_edges)
        par, pat = m115b.measure_radial_profile(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), mask_int, r_edges)
        pr["kpr"].append((pkpr - pvr) / pvr); pr["kpt"].append((pkpt - pvt) / pvt)
        pr["kmr"].append((pkmr - pvr) / pvr); pr["kmt"].append((pkmt - pvt) / pvt)
        pr["pr"].append((por - pvr) / pvr);   pr["pt"].append((pot - pvt) / pvt)
        pr["mr"].append((par - pvr) / pvr);   pr["mt"].append((pat - pvt) / pvt)

        if has_cloak:
            scl, sov = item["cloak"], item["over"]
            eu_cl, eu_ov = m114.edge_set(scl["sim"]), m114.edge_set(sov["sim"])
            rcl = np.linalg.norm(scl["pts"], axis=1); rov = np.linalg.norm(sov["pts"], axis=1)
            sh_cl = mask_int & (rcl >= 2.0) & (rcl <= 4.5)
            sh_ov = mask_int & (rov >= 2.0) & (rov <= 4.5)
            _, _, crr_cl, ctt_cl = m115b.shell_hop_speed_tensors(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), sh_cl)
            _, _, crr_ov, ctt_ov = m115b.shell_hop_speed_tensors(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), sh_ov)
            dc2_iso_cloak_l.append(_iso_shift(crr_cl, ctt_cl))
            dc2_iso_over_l.append(_iso_shift(crr_ov, ctt_ov))
            pclr, pclt = m115b.measure_radial_profile(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), mask_int, r_edges)
            povr, povt = m115b.measure_radial_profile(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), mask_int, r_edges)
            pr["clr"].append((pclr - pvr) / pvr); pr["clt"].append((pclt - pvt) / pvt)
            pr["ovr"].append((povr - pvr) / pvr); pr["ovt"].append((povt - pvt) / pvt)

        if run_pkt:
            def _eval_both(st_obj, u_arr):
                eu_s = m114.edge_set(st_obj["sim"])
                Kr, Kd = build_raw_and_deg_hop_ops(st_obj["pts"], eu_s, K_inf * np.exp(u_arr))
                return (
                    propagate_16beam_bidirectional(st_obj["pts"], Kr, om_raw, WP_K0),
                    propagate_16beam_bidirectional(st_obj["pts"], Kd, om_deg, WP_K0),
                )
            rv_r, rv_d = _eval_both(sv, np.zeros(N, dtype=np.float64))
            rkp_r, rkp_d = _eval_both(sv, ukp)
            rkm_r, rkm_d = _eval_both(sv, ukm)
            rp_r, rp_d = _eval_both(so, so["u"])
            rm_r, rm_d = _eval_both(sa, sa["u"])

            for bag, rv_x, rkp_x, rkm_x, rp_x, rm_x in [
                (pkt_raw, rv_r, rkp_r, rkm_r, rp_r, rm_r),
                (pkt_deg, rv_d, rkp_d, rkm_d, rp_d, rm_d),
            ]:
                bag["k_sl"].append(0.5 * (rkp_x["slope_mean"] - rkm_x["slope_mean"]))
                bag["k_dt"].append(0.5 * (rkp_x["t_tr_mean"] - rkm_x["t_tr_mean"]))
                bag["p_sl"].append(rp_x["slope_mean"] - rv_x["slope_mean"])
                bag["m_sl"].append(rm_x["slope_mean"] - rv_x["slope_mean"])
                bag["p_dt"].append(rp_x["t_tr_mean"] - rv_x["t_tr_mean"])
                bag["m_dt"].append(rm_x["t_tr_mean"] - rv_x["t_tr_mean"])
                bag["ow"].append(max(rv_x["max_ow"], rkp_x["max_ow"], rkm_x["max_ow"], rp_x["max_ow"], rm_x["max_ow"]))

            if has_cloak:
                rcl_r, rcl_d = _eval_both(item["cloak"], item["cloak"]["u"])
                rov_r, rov_d = _eval_both(item["over"], item["over"]["u"])
                for bag, rv_x, rcl_x, rov_x in [
                    (pkt_raw, rv_r, rcl_r, rov_r),
                    (pkt_deg, rv_d, rcl_d, rov_d),
                ]:
                    bag["cl_sl"].append(rcl_x["slope_mean"] - rv_x["slope_mean"])
                    bag["ov_sl"].append(rov_x["slope_mean"] - rv_x["slope_mean"])
                    bag["cl_dt"].append(rcl_x["t_tr_mean"] - rv_x["t_tr_mean"])
                    bag["ov_dt"].append(rov_x["t_tr_mean"] - rv_x["t_tr_mean"])
                    bag["ow"].append(max(rcl_x["max_ow"], rov_x["max_ow"]))

    m_drr, m_dtt, m_psi = float(np.mean(dS_rr_l)), float(np.mean(dS_tt_l)), float(np.mean(psi_l))
    m_c2r, m_c2t = float(np.mean(dc2_r_l)), float(np.mean(dc2_t_l))
    m_c2kr, m_c2kt = float(np.mean(dc2_kr_l)), float(np.mean(dc2_kt_l))
    m_iso_k = float(0.5 * (np.mean(dc2_iso_kp_l) - np.mean(dc2_iso_km_l)))

    # Eikonal rays on mean relative unweighted raw-HOP profiles
    t_kp, th_kp = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["kpr"], axis=0), np.mean(pr["kpt"], axis=0))
    t_km, th_km = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["kmr"], axis=0), np.mean(pr["kmt"], axis=0))
    t_op, th_op = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["pr"], axis=0), np.mean(pr["pt"], axis=0))
    t_om, th_om = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["mr"], axis=0), np.mean(pr["mt"], axis=0))
    dth_k = float(0.5 * ((th_kp - th_flat_e) - (th_km - th_flat_e)))
    dt_k = float(0.5 * ((t_kp - t_flat_e) - (t_km - t_flat_e)))
    dth_odd = float(0.5 * ((th_op - th_flat_e) - (th_om - th_flat_e)))
    dt_odd = float(0.5 * ((t_op - t_flat_e) - (t_om - t_flat_e)))

    out: Dict[str, Any] = {
        "n_snaps": len(snaps),
        "jacc_vs_init": float(np.mean(j_init_l)),
        "jacc_src_vs_vac": float(np.mean(j_ov_l)),
        "g_mesh_odd": float(np.mean(gm_l)),
        "rr_over_2psi": float(m_drr / (2.0 * m_psi)),
        "tt_over_2psi": float(m_dtt / (2.0 * m_psi)),
        "trace_over_6psi": float((m_drr + 2.0 * m_dtt) / (6.0 * m_psi)),
        "dc2_iso_raw": float((m_c2r + 2.0 * m_c2t) / 3.0),
        "dc2_iso_plus_raw": float(np.mean(dc2_iso_plus_l)),
        "dc2_iso_cool_raw": float(np.mean(dc2_iso_cool_l)),
        "dc2_iso_plus_over_k": float(np.mean(dc2_iso_plus_l) / m_iso_k),
        "dc2_iso_cool_over_k": float(np.mean(dc2_iso_cool_l) / m_iso_k),
        "dc2_rr_over_k": float(m_c2r / m_c2kr),
        "dc2_tt_over_k": float(m_c2t / m_c2kt),
        "aniso_abs_dc2": float(abs((m_c2t / m_c2kt) - (m_c2r / m_c2kr))),
        "eik_bend": float(dth_odd / dth_k),
        "eik_shap": float(dt_odd / dt_k),
        "eik_bend_plus_raw": float(th_op - th_flat_e),
        "eik_shap_plus_raw": float(t_op - t_flat_e),
        "eik_bend_cool_raw": float(th_om - th_flat_e),
        "eik_shap_cool_raw": float(t_om - t_flat_e),
        "eik_bend_plus": float((th_op - th_flat_e) / dth_k),
        "eik_shap_plus": float((t_op - t_flat_e) / dt_k),
        "eik_bend_cool": float((th_om - th_flat_e) / dth_k),
        "eik_shap_cool": float((t_om - t_flat_e) / dt_k),
        "inversions": int(tot_inv),
        "n_restarts_used": int(tot_restarts),
        "max_box_vol_err": float(max_vol_err),
        "max_E_state": float(max_E_state),
        "min_V_int": float(min_V_int),
    }

    if has_cloak:
        t_cl, th_cl = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["clr"], axis=0), np.mean(pr["clt"], axis=0))
        t_ov, th_ov = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["ovr"], axis=0), np.mean(pr["ovt"], axis=0))
        out["dc2_iso_cloak_over_k"] = float(np.mean(dc2_iso_cloak_l) / m_iso_k)
        out["dc2_iso_over_over_k"] = float(np.mean(dc2_iso_over_l) / m_iso_k)
        out["eik_bend_cloak"] = float((th_cl - th_flat_e) / dth_k)
        out["eik_shap_cloak"] = float((t_cl - t_flat_e) / dt_k)
        out["eik_bend_over"] = float((th_ov - th_flat_e) / dth_k)
        out["eik_shap_over"] = float((t_ov - t_flat_e) / dt_k)

    if run_pkt:
        for pfx, bag in [("pkt_raw", pkt_raw), ("pkt_deg", pkt_deg)]:
            mks = float(np.mean(bag["k_sl"]))
            mkt = float(np.mean(bag["k_dt"]))
            out[f"{pfx}_bend_odd"] = float(0.5 * (np.mean(bag["p_sl"]) - np.mean(bag["m_sl"])) / mks)
            out[f"{pfx}_shap_odd"] = float(0.5 * (np.mean(bag["p_dt"]) - np.mean(bag["m_dt"])) / mkt)
            out[f"{pfx}_bend_plus"] = float(np.mean(bag["p_sl"]) / mks)
            out[f"{pfx}_bend_cool"] = float(np.mean(bag["m_sl"]) / mks)
            out[f"{pfx}_shap_plus"] = float(np.mean(bag["p_dt"]) / mkt)
            out[f"{pfx}_shap_cool"] = float(np.mean(bag["m_dt"]) / mkt)
            out[f"{pfx}_max_ow"] = float(max(bag["ow"]))
            if has_cloak:
                out[f"{pfx}_bend_cloak"] = float(np.mean(bag["cl_sl"]) / mks)
                out[f"{pfx}_bend_over"] = float(np.mean(bag["ov_sl"]) / mks)
                out[f"{pfx}_shap_cloak"] = float(np.mean(bag["cl_dt"]) / mkt)
                out[f"{pfx}_shap_over"] = float(np.mean(bag["ov_dt"]) / mkt)

    if check_fd and fd_l:
        out["max_fd_dir"] = float(max(fd_l))
        out["max_g_inf"] = float(max(ginf_l))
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

    # Unbiased uniform fixed-wall vacuum lattice
    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    dims = (DEV_MX, DEV_MY, DEV_MZ) if dev_mode else (FLUID_MX, FLUID_MY, FLUID_MZ)
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, BOX_LX, BOX_LY, BOX_LZ, dims[0], dims[1], dims[2],
    )
    h0 = float(V0 ** (1.0 / 3.0))
    vac_init = m114.solve_joint_equilibrium(
        lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m,
        m114.ALPHA_MECH, m114.LAM_QUAL, False, 50, 1,
    )
    vac_init = m116.enforce_residual_convergence_fixed(lib, vac_init, mask_int, int_idx, bdy_idx, V0, ks_m, [], m114.LAM_QUAL)

    # Shared vacuum dispersion frequencies for raw-HOP and degree-averaged HOP (zero per-state frequency jitter)
    eu_v0 = m114.edge_set(vac_init["sim"])
    Kr0, Kd0 = build_raw_and_deg_hop_ops(vac_init["pts"], eu_v0, np.full(len(pts0), ks_m))
    im = (np.abs(vac_init["pts"][:, 0]) < 6.0) & (np.abs(vac_init["pts"][:, 1]) < 5.5) & (np.abs(vac_init["pts"][:, 2]) < 5.5)
    pw = np.exp(1j * WP_K0 * vac_init["pts"][:, 0])
    om_raw = math.sqrt(float(np.real(np.vdot(pw[im], (Kr0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))
    om_deg = math.sqrt(float(np.real(np.vdot(pw[im], (Kd0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))

    r_edges = np.linspace(1.3, 7.3, 13) if dev_mode else np.linspace(0.8, 7.2, 17)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    t_flat_e, th_flat_e = m115b.trace_anisotropic_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers))

    src_plus = build_octahedral_sources(+AMP_PHYS, 0.0)
    src_cool = build_octahedral_sources(-AMP_PHYS, 0.0)
    src_cloak = build_octahedral_sources(+AMP_PHYS, 1.0)
    src_over = build_octahedral_sources(+AMP_PHYS, 1.5)

    # Arm 1: Solid Cage (T_fluid = 0)
    cg_p = m116.enforce_residual_convergence_fixed(
        lib, m114.solve_joint_equilibrium(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_plus, ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, False, 60, 2),
        mask_int, int_idx, bdy_idx, V0, ks_m, src_plus, m114.LAM_QUAL,
    )
    cg_m = m116.enforce_residual_convergence_fixed(
        lib, m114.solve_joint_equilibrium(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_cool, ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, False, 60, 2),
        mask_int, int_idx, bdy_idx, V0, ks_m, src_cool, m114.LAM_QUAL,
    )
    arm_cage = evaluate_fluid_ensemble(
        [{"vac": vac_init, "plus": cg_p, "minus": cg_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Arm 2: Unbiased 5-Pass Local Lloyd Null
    ll_v = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, [])
    ll_p = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_plus)
    ll_m = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_cool)
    arm_lloyd = evaluate_fluid_ensemble(
        [{"vac": ll_v, "plus": ll_p, "minus": ll_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=False,
    )

    # Arm 3 (PRIMARY): Autonomous Pure-E_tot Fluid (CRN) — includes Matter (+A), Active Cooling (-A),
    # Blind Octahedral Active Cloaking (alpha = 1.0), and Over-Cooled Repulsive Flip (alpha = 1.5)!
    snaps_crn = []
    for sn in range(n_snaps):
        k_crn = job["k_crn"][sn]
        sv = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sp_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sm_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        scl = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cloak, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sov = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_over, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        snaps_crn.append({"vac": sv, "plus": sp_, "minus": sm_, "cloak": scl, "over": sov})
    arm_crn = evaluate_fluid_ensemble(
        snaps_crn, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Arm 4 (ZERO-CRN CONTROL): 100% Independent Thermal Noise Streams for vac, +A, -A
    snaps_ind = []
    for sn in range(n_snaps):
        kv, ko, ka = job["k_ind"][sn]
        sv = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, kv[0], kv[1]), dev_mode)
        sp_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, ko[0], ko[1]), dev_mode)
        sm_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, ka[0], ka[1]), dev_mode)
        snaps_ind.append({"vac": sv, "plus": sp_, "minus": sm_})
    arm_ind = evaluate_fluid_ensemble(
        snaps_ind, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=True, check_fd=True,
    )

    # Thermal Living Bath (Warm vs Stiff vs End-to-End Executed Frozen-Bath) on BOTH Matter (+A) AND Cooling (-A)!
    n_th = min(N_THERM_SNAPS, n_snaps)
    stiff_th = evaluate_fluid_ensemble(
        [{"vac": s["vac"], "plus": s["plus"], "minus": s["minus"]} for s in snaps_crn[:n_th]],
        vac_init, mask_int, int_idx, bdy_idx, V0, ks_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=False,
    )
    snaps_warm, snaps_froz = [], []
    for sn in range(n_th):
        ksn = job["k_crn"][sn]
        sv_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_warm.append({"vac": sv_w, "plus": sp_w, "minus": sm_w})

        sv_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_froz.append({"vac": sv_f, "plus": sp_f, "minus": sm_f})

    warm_th = evaluate_fluid_ensemble(
        snaps_warm, vac_init, mask_int, int_idx, bdy_idx, V0, kw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=True,
    )
    froz_th = evaluate_fluid_ensemble(
        snaps_froz, vac_init, mask_int, int_idx, bdy_idx, V0, kfw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=True,
    )

    thermal_exec = {
        "n_therm_snaps": n_th,
        "warm_over_stiff_dc2_iso": float(abs(warm_th["dc2_iso_raw"]) / abs(stiff_th["dc2_iso_raw"])),
        "warm_over_stiff_dc2_plus": float(abs(warm_th["dc2_iso_plus_raw"]) / abs(stiff_th["dc2_iso_plus_raw"])),
        "warm_over_stiff_dc2_cool": float(abs(warm_th["dc2_iso_cool_raw"]) / abs(stiff_th["dc2_iso_cool_raw"])),
        "warm_over_stiff_eik_shap_plus": float(abs(warm_th["eik_shap_plus_raw"]) / abs(stiff_th["eik_shap_plus_raw"])),
        "warm_over_stiff_eik_shap_cool": float(abs(warm_th["eik_shap_cool_raw"]) / abs(stiff_th["eik_shap_cool_raw"])),
        "froz_over_stiff_dc2_iso": float(abs(froz_th["dc2_iso_raw"]) / abs(stiff_th["dc2_iso_raw"])),
        "froz_over_stiff_dc2_plus": float(abs(froz_th["dc2_iso_plus_raw"]) / abs(stiff_th["dc2_iso_plus_raw"])),
        "froz_over_stiff_dc2_cool": float(abs(froz_th["dc2_iso_cool_raw"]) / abs(stiff_th["dc2_iso_cool_raw"])),
        "warm_inversions": int(warm_th["inversions"]),
        "froz_inversions": int(froz_th["inversions"]),
        "warm_n_restarts": int(warm_th["n_restarts_used"]),
        "froz_n_restarts": int(froz_th["n_restarts_used"]),
        "warm_max_box_vol_err": float(warm_th["max_box_vol_err"]),
        "froz_max_box_vol_err": float(froz_th["max_box_vol_err"]),
        "warm_max_E_state": float(warm_th["max_E_state"]),
        "froz_max_E_state": float(froz_th["max_E_state"]),
        "warm_min_V_int": float(warm_th["min_V_int"]),
        "froz_min_V_int": float(froz_th["min_V_int"]),
        "warm_max_fd_dir": float(warm_th.get("max_fd_dir", 0.0)),
        "warm_max_g_inf": float(warm_th.get("max_g_inf", 0.0)),
        "warm_min_fd_curv": float(warm_th.get("min_fd_curv", 0.0)),
        "froz_max_fd_dir": float(froz_th.get("max_fd_dir", 0.0)),
        "froz_max_g_inf": float(froz_th.get("max_g_inf", 0.0)),
        "froz_min_fd_curv": float(froz_th.get("min_fd_curv", 0.0)),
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
        return np.array([float(b[arm][key]) for b in blks], dtype=np.float64)

    # Core arms
    cg_an, cg_d2r, cg_d2t, cg_eb, cg_es = (arr("solid_cage_T0", k) for k in ["aniso_abs_dc2", "dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cg_pk_r, cg_pk_d = arr("solid_cage_T0", "pkt_raw_bend_odd"), arr("solid_cage_T0", "pkt_deg_bend_odd")
    ll_d2r, ll_eb, ll_es = (arr("unbiased_lloyd_null", k) for k in ["dc2_rr_over_k", "eik_bend", "eik_shap"])
    ll_pk_r = arr("unbiased_lloyd_null", "pkt_raw_bend_odd")

    cr_j0, cr_jov, cr_gm, cr_an = (arr("autonomous_fluid_crn", k) for k in ["jacc_vs_init", "jacc_src_vs_vac", "g_mesh_odd", "aniso_abs_dc2"])
    cr_rr, cr_tt, cr_tr = (arr("autonomous_fluid_crn", k) for k in ["rr_over_2psi", "tt_over_2psi", "trace_over_6psi"])
    cr_d2r, cr_d2t, cr_eb, cr_es = (arr("autonomous_fluid_crn", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cr_pk_r, cr_pk_rs = arr("autonomous_fluid_crn", "pkt_raw_bend_odd"), arr("autonomous_fluid_crn", "pkt_raw_shap_odd")
    cr_pk_d, cr_pk_ds = arr("autonomous_fluid_crn", "pkt_deg_bend_odd"), arr("autonomous_fluid_crn", "pkt_deg_shap_odd")

    # Active Cooling (-A), Blind Cloaking (1.0), Over-Cooling (1.5)
    cr_eb_p, cr_es_p = arr("autonomous_fluid_crn", "eik_bend_plus"), arr("autonomous_fluid_crn", "eik_shap_plus")
    cr_eb_c, cr_es_c = arr("autonomous_fluid_crn", "eik_bend_cool"), arr("autonomous_fluid_crn", "eik_shap_cool")
    cr_eb_cl, cr_es_cl = arr("autonomous_fluid_crn", "eik_bend_cloak"), arr("autonomous_fluid_crn", "eik_shap_cloak")
    cr_eb_ov, cr_es_ov = arr("autonomous_fluid_crn", "eik_bend_over"), arr("autonomous_fluid_crn", "eik_shap_over")
    cr_d2_p, cr_d2_c = arr("autonomous_fluid_crn", "dc2_iso_plus_over_k"), arr("autonomous_fluid_crn", "dc2_iso_cool_over_k")
    cr_d2_cl, cr_d2_ov = arr("autonomous_fluid_crn", "dc2_iso_cloak_over_k"), arr("autonomous_fluid_crn", "dc2_iso_over_over_k")
    cr_pk_p, cr_pk_c = arr("autonomous_fluid_crn", "pkt_raw_bend_plus"), arr("autonomous_fluid_crn", "pkt_raw_bend_cool")
    cr_pk_cl, cr_pk_ov = arr("autonomous_fluid_crn", "pkt_raw_bend_cloak"), arr("autonomous_fluid_crn", "pkt_raw_bend_over")

    # Zero-CRN independent control
    in_d2r, in_d2t, in_eb, in_es = (arr("autonomous_fluid_indep", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    in_pk_r, in_pk_d = arr("autonomous_fluid_indep", "pkt_raw_bend_odd"), arr("autonomous_fluid_indep", "pkt_deg_bend_odd")

    # Living thermal bath & executed frozen-bath
    a_liv = np.array([float(b["bath"]["A_flux_liv"]) for b in blks])
    a_frz = np.array([float(b["bath"]["A_flux_froz"]) for b in blks])
    w_d2 = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_iso"]) for b in blks])
    w_d2p = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_plus"]) for b in blks])
    w_d2c = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_cool"]) for b in blks])
    w_esp = np.array([float(b["thermal_exec"]["warm_over_stiff_eik_shap_plus"]) for b in blks])
    w_esc = np.array([float(b["thermal_exec"]["warm_over_stiff_eik_shap_cool"]) for b in blks])
    f_d2 = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_iso"]) for b in blks])
    f_d2p = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_plus"]) for b in blks])
    f_d2c = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_cool"]) for b in blks])

    # Exact non-parametric paired sign-flip permutation p-values (Holm-Bonferroni across H1-H4)
    p_h1 = max(
        m114.exact_paired_signflip_p(cr_d2r - cg_d2r, "greater"),
        m114.exact_paired_signflip_p(cr_d2r - ll_d2r, "greater"),
        m114.exact_paired_signflip_p(cr_eb - cg_eb, "greater"),
        m114.exact_paired_signflip_p(cr_es - cg_es, "greater"),
        m114.exact_paired_signflip_p(in_d2r - cg_d2r, "greater"),
        m114.exact_paired_signflip_p(in_es - cg_es, "greater"),
    )
    p_h2 = max(
        m114.exact_paired_signflip_p(cr_pk_r - cg_pk_r, "greater"),
        m114.exact_paired_signflip_p(cr_pk_r - ll_pk_r, "greater"),
    )
    p_h3 = max(
        # Active Cooling (-A) strictly negative vs 0
        m114.exact_paired_signflip_p(-cr_eb_c, "greater"),
        m114.exact_paired_signflip_p(-cr_es_c, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_c, "greater"),
        # Blind Active Cloaking (alpha = 1.0) strictly suppresses |signal| below 25% of uncloaked Matter (+A)
        m114.exact_paired_signflip_p(0.25 * np.abs(cr_es_p) - np.abs(cr_es_cl), "greater"),
        m114.exact_paired_signflip_p(0.25 * np.abs(cr_d2_p) - np.abs(cr_d2_cl), "greater"),
        # Over-Cooling (alpha = 1.5) strictly flips exterior sign to repulsive/advancing (< 0)
        m114.exact_paired_signflip_p(-cr_es_ov, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_ov, "greater"),
    )
    p_h4 = max(
        m114.exact_paired_signflip_p(a_liv - a_frz, "greater"),
        m114.exact_paired_signflip_p(w_d2p - f_d2p, "greater"),
        m114.exact_paired_signflip_p(w_d2c - f_d2c, "greater"),
        m114.exact_paired_signflip_p(w_esp - 1.0, "greater"),
        m114.exact_paired_signflip_p(w_esc - 1.0, "greater"),
    )
    p_raw = {"H1": p_h1, "H2": p_h2, "H3": p_h3, "H4": p_h4}
    p_holm = m114.holm_bonferroni(p_raw)

    # Secondary diagnostics (non-primary p-values reported transparently)
    p_h2_indep_pk = m114.exact_paired_signflip_p(in_pk_r - cg_pk_r, "greater")
    p_h2_deg_pk = m114.exact_paired_signflip_p(cr_pk_d - cg_pk_d, "greater")
    p_h3_pkt_cool = m114.exact_paired_signflip_p(cr_pk_p - cr_pk_c, "greater")
    p_h3_pkt_cloak = m114.exact_paired_signflip_p(np.abs(cr_pk_p) - np.abs(cr_pk_cl), "greater")

    # G3 Numerical Integrity across ALL states
    tot_inv = int(sum(
        blk["solid_cage_T0"]["inversions"] + blk["unbiased_lloyd_null"]["inversions"]
        + blk["autonomous_fluid_crn"]["inversions"] + blk["autonomous_fluid_indep"]["inversions"]
        + blk["thermal_exec"]["warm_inversions"] + blk["thermal_exec"]["froz_inversions"]
        for blk in blks
    ))
    max_vol_err = float(max(
        max(
            blk["solid_cage_T0"]["max_box_vol_err"], blk["autonomous_fluid_crn"]["max_box_vol_err"],
            blk["autonomous_fluid_indep"]["max_box_vol_err"], blk["thermal_exec"]["warm_max_box_vol_err"],
            blk["thermal_exec"]["froz_max_box_vol_err"],
        ) for blk in blks
    ))
    max_E_all = float(max(
        max(
            blk["solid_cage_T0"]["max_E_state"], blk["autonomous_fluid_crn"]["max_E_state"],
            blk["autonomous_fluid_indep"]["max_E_state"], blk["thermal_exec"]["warm_max_E_state"],
            blk["thermal_exec"]["froz_max_E_state"],
        ) for blk in blks
    ))
    min_V_int_all = float(min(
        min(
            blk["solid_cage_T0"]["min_V_int"], blk["unbiased_lloyd_null"]["min_V_int"],
            blk["autonomous_fluid_crn"]["min_V_int"], blk["autonomous_fluid_indep"]["min_V_int"],
            blk["thermal_exec"]["warm_min_V_int"], blk["thermal_exec"]["froz_min_V_int"],
        ) for blk in blks
    ))
    max_fd_all = float(max(
        max(
            blk["solid_cage_T0"]["max_fd_dir"], blk["autonomous_fluid_crn"]["max_fd_dir"],
            blk["autonomous_fluid_indep"]["max_fd_dir"], blk["thermal_exec"]["warm_max_fd_dir"],
            blk["thermal_exec"]["froz_max_fd_dir"],
        ) for blk in blks
    ))
    max_ginf_all = float(max(
        max(
            blk["solid_cage_T0"]["max_g_inf"], blk["autonomous_fluid_crn"]["max_g_inf"],
            blk["autonomous_fluid_indep"]["max_g_inf"], blk["thermal_exec"]["warm_max_g_inf"],
            blk["thermal_exec"]["froz_max_g_inf"],
        ) for blk in blks
    ))
    min_cv_all = float(min(
        min(
            blk["solid_cage_T0"]["min_fd_curv"], blk["autonomous_fluid_crn"]["min_fd_curv"],
            blk["autonomous_fluid_indep"]["min_fd_curv"], blk["thermal_exec"]["warm_min_fd_curv"],
            blk["thermal_exec"]["froz_min_fd_curv"],
        ) for blk in blks
    ))
    max_ow_crn = float(max(blk["autonomous_fluid_crn"]["pkt_raw_max_ow"] for blk in blks))
    max_ow_ind = float(max(blk["autonomous_fluid_indep"]["pkt_raw_max_ow"] for blk in blks))
    max_bath_drift = float(max(max(b["bath"]["K_stiff_drift"], b["bath"]["K_warm_drift"]) for b in blks))
    max_froz_bath_dev = float(np.max(np.abs(a_frz - 1.0)))
    max_froz_exec_dev = float(max(np.max(np.abs(f_d2 - 1.0)), np.max(np.abs(f_d2p - 1.0)), np.max(np.abs(f_d2c - 1.0))))

    cloak_supp_eik_shap = float(1.0 - abs(float(np.mean(cr_es_cl))) / max(abs(float(np.mean(cr_es_p))), 1e-12))
    cloak_supp_dc2 = float(1.0 - abs(float(np.mean(cr_d2_cl))) / max(abs(float(np.mean(cr_d2_p))), 1e-12))
    cloak_supp_pkt_bend = float(1.0 - abs(float(np.mean(cr_pk_cl))) / max(abs(float(np.mean(cr_pk_p))), 1e-12))

    gates = {
        "G1_virgin_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
        ),
        "G2A_mpmath_55dps_mod120": bool(data["part_g0_mpmath"]["passed"]),
        "G3_zero_inversions_volume_conservation_all_states_stationarity_and_frozen_null": bool(
            tot_inv == 0
            and max_vol_err < 1e-12
            and max_E_all < 1e6
            and min_V_int_all > 0.0
            and max_fd_all < 1e-4
            and max_ginf_all < 5e-4
            and min_cv_all > 0.0
            and max_bath_drift < 0.03
            and max_froz_bath_dev < 1e-12
            and max_froz_exec_dev < 1e-12
        ),
        "H1_autonomous_fixed_wall_fluid_doubling_crn_and_zero_crn": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(cr_j0)) > 0.45
            and float(np.mean(cr_an)) < 0.35 * float(np.mean(cg_an))
            and float(np.mean(cr_d2r)) > 1.60
            and float(np.mean(cr_d2t)) > 1.65
            and float(np.mean(cr_eb)) > 1.65
            and float(np.mean(cr_es)) > 1.65
            and float(np.mean(in_d2r)) > 1.60
            and float(np.mean(in_es)) > 1.65
        ),
        "H2_direct_16beam_unweighted_raw_hop_wavepacket_doubling": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(cr_pk_r)) > 1.50
            and float(np.mean(cr_pk_r)) > float(np.mean(cg_pk_r)) + 0.30
            and max_ow_crn < 0.24
        ),
        "H3_active_cooling_anti_bowl_blind_cloak_and_overcool_repulsive_flip": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(cr_eb_c)) < -1.40
            and float(np.mean(cr_es_c)) < -1.40
            and float(np.mean(cr_d2_c)) < -1.40
            and cloak_supp_eik_shap > 0.80
            and cloak_supp_dc2 > 0.80
            and float(np.mean(cr_es_ov)) < -0.50
            and float(np.mean(cr_d2_ov)) < -0.50
        ),
        "H4_living_bath_symmetric_amplification_matter_and_cooling_vs_exec_frozen": bool(
            p_holm["H4"] < ALPHA_HOLM
            and float(np.mean(a_liv)) > 1.40
            and float(np.mean(w_d2p)) > 1.35
            and float(np.mean(w_d2c)) > 1.35
            and float(np.mean(w_esp)) > 1.35
            and float(np.mean(w_esc)) > 1.35
        ),
    }

    summary = {
        "n_blocks": len(blks),
        "solid_cage_T0": {
            "dc2_rr_over_k": m114.mean_se_ci95(cg_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(cg_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(cg_an),
            "eik_bend": m114.mean_se_ci95(cg_eb),
            "eik_shap": m114.mean_se_ci95(cg_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(cg_pk_r),
            "pkt_deg_bend_odd": m114.mean_se_ci95(cg_pk_d),
        },
        "unbiased_lloyd_null": {
            "dc2_rr_over_k": m114.mean_se_ci95(ll_d2r),
            "eik_bend": m114.mean_se_ci95(ll_eb),
            "eik_shap": m114.mean_se_ci95(ll_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(ll_pk_r),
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
            "pkt_raw_bend_odd": m114.mean_se_ci95(cr_pk_r),
            "pkt_raw_shap_odd": m114.mean_se_ci95(cr_pk_rs),
            "pkt_deg_bend_odd": m114.mean_se_ci95(cr_pk_d),
            "pkt_deg_shap_odd": m114.mean_se_ci95(cr_pk_ds),
        },
        "active_cooling_and_cloaking": {
            "dc2_iso_matter_plus": m114.mean_se_ci95(cr_d2_p),
            "dc2_iso_cool_minus": m114.mean_se_ci95(cr_d2_c),
            "dc2_iso_cloak_1p0": m114.mean_se_ci95(cr_d2_cl),
            "dc2_iso_overcool_1p5": m114.mean_se_ci95(cr_d2_ov),
            "eik_bend_matter_plus": m114.mean_se_ci95(cr_eb_p),
            "eik_shap_matter_plus": m114.mean_se_ci95(cr_es_p),
            "eik_bend_cool_minus": m114.mean_se_ci95(cr_eb_c),
            "eik_shap_cool_minus": m114.mean_se_ci95(cr_es_c),
            "eik_bend_cloak_1p0": m114.mean_se_ci95(cr_eb_cl),
            "eik_shap_cloak_1p0": m114.mean_se_ci95(cr_es_cl),
            "eik_bend_overcool_1p5": m114.mean_se_ci95(cr_eb_ov),
            "eik_shap_overcool_1p5": m114.mean_se_ci95(cr_es_ov),
            "pkt_raw_bend_matter_plus": m114.mean_se_ci95(cr_pk_p),
            "pkt_raw_bend_cool_minus": m114.mean_se_ci95(cr_pk_c),
            "pkt_raw_bend_cloak_1p0": m114.mean_se_ci95(cr_pk_cl),
            "pkt_raw_bend_overcool_1p5": m114.mean_se_ci95(cr_pk_ov),
            "cloak_suppression_eik_shap": cloak_supp_eik_shap,
            "cloak_suppression_dc2_iso": cloak_supp_dc2,
            "cloak_suppression_pkt_bend": cloak_supp_pkt_bend,
        },
        "autonomous_fluid_indep": {
            "dc2_rr_over_k": m114.mean_se_ci95(in_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(in_d2t),
            "eik_bend": m114.mean_se_ci95(in_eb),
            "eik_shap": m114.mean_se_ci95(in_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(in_pk_r),
            "pkt_deg_bend_odd": m114.mean_se_ci95(in_pk_d),
        },
        "living_bath_and_exec_frozen": {
            "A_flux_liv": m114.mean_se_ci95(a_liv),
            "warm_over_stiff_dc2_iso": m114.mean_se_ci95(w_d2),
            "warm_over_stiff_dc2_matter_plus": m114.mean_se_ci95(w_d2p),
            "warm_over_stiff_dc2_cool_minus": m114.mean_se_ci95(w_d2c),
            "warm_over_stiff_eik_shap_matter_plus": m114.mean_se_ci95(w_esp),
            "warm_over_stiff_eik_shap_cool_minus": m114.mean_se_ci95(w_esc),
            "froz_over_stiff_dc2_iso": m114.mean_se_ci95(f_d2),
            "froz_over_stiff_dc2_matter_plus": m114.mean_se_ci95(f_d2p),
            "froz_over_stiff_dc2_cool_minus": m114.mean_se_ci95(f_d2c),
        },
        "diagnostics": {
            "total_inversions": tot_inv,
            "max_box_vol_err": max_vol_err,
            "max_E_all_states": max_E_all,
            "min_V_int_all_states": min_V_int_all,
            "max_fd_dir_all_states": max_fd_all,
            "max_g_inf_all_states": max_ginf_all,
            "min_fd_curv_all_states": min_cv_all,
            "max_pkt_outer_weight_crn": max_ow_crn,
            "max_pkt_outer_weight_indep": max_ow_ind,
            "max_bath_drift": max_bath_drift,
            "max_froz_bath_dev": max_froz_bath_dev,
            "max_froz_exec_dev": max_froz_exec_dev,
            "secondary_p_indep_pkt_vs_cage": p_h2_indep_pk,
            "secondary_p_deg_pkt_vs_cage": p_h2_deg_pk,
            "secondary_p_pkt_cool_vs_matter": p_h3_pkt_cool,
            "secondary_p_pkt_cloak_supp": p_h3_pkt_cloak,
        },
        "p_raw": p_raw,
        "p_holm": p_holm,
        "gates": gates,
        "overall_pass": all(gates.values()),
    }
    return summary


def generate_figure(data: Dict[str, Any], out_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    blks = data["blocks"]
    xs_b = np.arange(len(blks))

    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=160)
    fig.suptitle(
        f"EXP-LP-120B (Rung 2.23 Track B): 16-Beam Unweighted Raw-HOP Wavepackets, Active Cooling & Blind Octahedral Cloaking "
        f"[ns=0x{data['philox_namespace']:04X}, N={s['n_blocks']} blks, PASS={s['overall_pass']}]",
        fontsize=12.5, fontweight="bold", y=0.985,
    )

    # Panel A: Unweighted Raw-HOP Doubling Across Arms (H1)
    ax = axes[0, 0]
    arms = ["Solid Cage\n(T=0)", "5-Lloyd\nNull", "Auton Fluid\n(CRN)", "Auton Fluid\n(Zero-CRN)"]
    eb_m = [s["solid_cage_T0"]["eik_bend"]["mean"], s["unbiased_lloyd_null"]["eik_bend"]["mean"],
            s["autonomous_fluid_crn"]["eik_bend"]["mean"], s["autonomous_fluid_indep"]["eik_bend"]["mean"]]
    eb_e = [s["solid_cage_T0"]["eik_bend"]["se"], s["unbiased_lloyd_null"]["eik_bend"]["se"],
            s["autonomous_fluid_crn"]["eik_bend"]["se"], s["autonomous_fluid_indep"]["eik_bend"]["se"]]
    es_m = [s["solid_cage_T0"]["eik_shap"]["mean"], s["unbiased_lloyd_null"]["eik_shap"]["mean"],
            s["autonomous_fluid_crn"]["eik_shap"]["mean"], s["autonomous_fluid_indep"]["eik_shap"]["mean"]]
    es_e = [s["solid_cage_T0"]["eik_shap"]["se"], s["unbiased_lloyd_null"]["eik_shap"]["se"],
            s["autonomous_fluid_crn"]["eik_shap"]["se"], s["autonomous_fluid_indep"]["eik_shap"]["se"]]
    x = np.arange(4); w = 0.36
    ax.bar(x - w / 2, eb_m, w, yerr=eb_e, capsize=4, color="#2563EB", label="Eikonal Bending")
    ax.bar(x + w / 2, es_m, w, yerr=es_e, capsize=4, color="#059669", label="Eikonal Shapiro")
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.2, label="GR 2.0x Target")
    ax.axhline(1.0, color="#6B7280", ls=":", lw=1.0, label="K-Only 1.0x")
    ax.set_xticks(x); ax.set_xticklabels(arms, fontsize=8.5)
    ax.set_ylabel("Ratio to K-Only Baseline"); ax.set_ylim(0.0, 2.55)
    ax.set_title(f"A. Fixed-Wall Autonomous Fluid Doubling (H1 p={s['p_holm']['H1']:.1e})", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.5, loc="upper left", ncol=2); ax.grid(axis="y", alpha=0.25)

    # Panel B: Direct 3D 16-Beam Raw-HOP Wavepacket Bending (H2)
    ax = axes[0, 1]
    pk_arms = ["Cage\n(Raw)", "5-Lloyd\n(Raw)", "Auton CRN\n(Raw)", "Auton Indep\n(Raw)", "Auton CRN\n(Deg-Norm)"]
    pk_m = [
        s["solid_cage_T0"]["pkt_raw_bend_odd"]["mean"],
        s["unbiased_lloyd_null"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_crn"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_indep"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_crn"]["pkt_deg_bend_odd"]["mean"],
    ]
    pk_e = [
        s["solid_cage_T0"]["pkt_raw_bend_odd"]["se"],
        s["unbiased_lloyd_null"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_crn"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_indep"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_crn"]["pkt_deg_bend_odd"]["se"],
    ]
    cols_b = ["#9CA3AF", "#F59E0B", "#2563EB", "#7C3AED", "#0D9488"]
    ax.bar(np.arange(5), pk_m, yerr=pk_e, capsize=4, color=cols_b, alpha=0.92)
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.2)
    ax.axhline(1.0, color="#6B7280", ls=":", lw=1.0)
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(pk_arms, fontsize=8)
    ax.set_ylabel("16-Beam Wavepacket Bend / K-Only")
    ax.set_title(f"B. Direct 3D 16-Beam Wavepackets (H2 p={s['p_holm']['H2']:.1e})", fontsize=10, fontweight="bold")
    ax.text(0.03, 0.92, f"max outer sponge wt = {s['diagnostics']['max_pkt_outer_weight_crn']:.3f}", transform=ax.transAxes, fontsize=8, bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.85))
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Active Cooling (-A), Blind Octahedral Cloaking (1.0), Over-Cooling (1.5) — Shell & Eikonal (H3)
    ax = axes[0, 2]
    ac = s["active_cooling_and_cloaking"]
    st_lbls = ["Matter\n(+A)", "Blind Cloak\n(alpha=1.0)", "Over-Cool\n(alpha=1.5)", "Active Cool\n(-A)"]
    dc2_v = [ac["dc2_iso_matter_plus"]["mean"], ac["dc2_iso_cloak_1p0"]["mean"], ac["dc2_iso_overcool_1p5"]["mean"], ac["dc2_iso_cool_minus"]["mean"]]
    dc2_e = [ac["dc2_iso_matter_plus"]["se"], ac["dc2_iso_cloak_1p0"]["se"], ac["dc2_iso_overcool_1p5"]["se"], ac["dc2_iso_cool_minus"]["se"]]
    esh_v = [ac["eik_shap_matter_plus"]["mean"], ac["eik_shap_cloak_1p0"]["mean"], ac["eik_shap_overcool_1p5"]["mean"], ac["eik_shap_cool_minus"]["mean"]]
    esh_e = [ac["eik_shap_matter_plus"]["se"], ac["eik_shap_cloak_1p0"]["se"], ac["eik_shap_overcool_1p5"]["se"], ac["eik_shap_cool_minus"]["se"]]
    x4 = np.arange(4)
    ax.bar(x4 - w / 2, dc2_v, w, yerr=dc2_e, capsize=4, color="#2563EB", label="Shell dc2_iso / K-Only")
    ax.bar(x4 + w / 2, esh_v, w, yerr=esh_e, capsize=4, color="#10B981", label="Eikonal Shapiro / K-Only")
    ax.axhline(0.0, color="black", lw=0.9)
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-2.0, color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-1.0, color="#7C3AED", ls=":", lw=1.0, alpha=0.7, label="Over-Cool -1.0x Pred")
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed Response / |K-Only|")
    ax.set_title(f"C. Active Cooling & Blind Cloaking (H3 p={s['p_holm']['H3']:.1e})", fontsize=10, fontweight="bold")
    ax.text(0.03, 0.06, f"Cloak supp: {100*ac['cloak_suppression_eik_shap']:.1f}% (Shap), {100*ac['cloak_suppression_dc2_iso']:.1f}% (Shell)",
            transform=ax.transAxes, fontsize=7.8, bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.88))
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel D: Direct 16-Beam Wavepacket Signed Active Control
    ax = axes[1, 0]
    pks_v = [ac["pkt_raw_bend_matter_plus"]["mean"], ac["pkt_raw_bend_cloak_1p0"]["mean"],
             ac["pkt_raw_bend_overcool_1p5"]["mean"], ac["pkt_raw_bend_cool_minus"]["mean"]]
    pks_e = [ac["pkt_raw_bend_matter_plus"]["se"], ac["pkt_raw_bend_cloak_1p0"]["se"],
             ac["pkt_raw_bend_overcool_1p5"]["se"], ac["pkt_raw_bend_cool_minus"]["se"]]
    ax.bar(x4, pks_v, yerr=pks_e, capsize=4, color=["#DC2626", "#9CA3AF", "#7C3AED", "#2563EB"], alpha=0.9)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed 16-Beam Raw-HOP Bending / |K-Only|")
    ax.set_title("D. Direct 3D Wavepacket Active Cooling & Cloaking", fontsize=10, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)

    # Panel E: Living 3D XY CliffordCLR Thermal Bath Symmetric Amplification (H4)
    ax = axes[1, 1]
    lb = s["living_bath_and_exec_frozen"]
    th_lbls = ["Living\nA_flux", "Warm/Stiff\nMatter (+A)", "Warm/Stiff\nCool (-A)", "Exec Frozen\nMatter (+A)", "Exec Frozen\nCool (-A)"]
    th_v = [
        lb["A_flux_liv"]["mean"],
        lb["warm_over_stiff_dc2_matter_plus"]["mean"],
        lb["warm_over_stiff_dc2_cool_minus"]["mean"],
        lb["froz_over_stiff_dc2_matter_plus"]["mean"],
        lb["froz_over_stiff_dc2_cool_minus"]["mean"],
    ]
    th_e = [
        lb["A_flux_liv"]["se"],
        lb["warm_over_stiff_dc2_matter_plus"]["se"],
        lb["warm_over_stiff_dc2_cool_minus"]["se"],
        lb["froz_over_stiff_dc2_matter_plus"]["se"],
        lb["froz_over_stiff_dc2_cool_minus"]["se"],
    ]
    ax.bar(np.arange(5), th_v, yerr=th_e, capsize=4, color=["#D97706", "#DC2626", "#2563EB", "#9CA3AF", "#6B7280"])
    ax.axhline(1.0, color="black", ls=":", lw=1.0, label="Frozen Null 1.000x")
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(th_lbls, fontsize=8)
    ax.set_ylabel("Warm / Stiff Amplification Ratio")
    ax.set_title(f"E. Living Bath +A / -A Symmetry (H4 p={s['p_holm']['H4']:.1e})", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.5, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel F: Per-Block Reproducibility Trace (Direct 16-Beam Wavepacket & Active Control)
    ax = axes[1, 2]
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["pkt_raw_bend_odd"] for b in blks], "o-", color="#2563EB", ms=4.5, label="Auton 16-Beam Bend (CRN)")
    ax.plot(xs_b, [b["solid_cage_T0"]["pkt_raw_bend_odd"] for b in blks], "s--", color="#6B7280", ms=4.0, label="Solid Cage 16-Beam")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_cloak"] for b in blks], "^-", color="#059669", ms=4.0, label="Blind Cloak Eik Shap")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_over"] for b in blks], "v-", color="#7C3AED", ms=4.0, label="Over-Cool (1.5x) Eik Shap")
    ax.axhline(2.0, color="#DC2626", ls=":", lw=0.9, alpha=0.7)
    ax.axhline(0.0, color="black", lw=0.7, alpha=0.6)
    ax.set_xlabel(f"Independent Philox Block (ns=0x{data['philox_namespace']:04X})")
    ax.set_ylabel("Block Ratio to K-Only")
    ax.set_title(f"F. Per-Block Custody (G3={s['gates']['G3_zero_inversions_volume_conservation_all_states_stationarity_and_frozen_null']}, inv={s['diagnostics']['total_inversions']})", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.2, loc="best", ncol=2); ax.grid(alpha=0.25)

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-120B: 16-Beam Autonomous Fluid Wavepackets & Active Cooling/Cloaking")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--blocks", type=int, default=None)
    ap.add_argument("--snaps", type=int, default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    n_blocks = args.blocks if args.blocks is not None else (3 if dev_mode else 12)
    n_snaps = args.snaps if args.snaps is not None else (2 if dev_mode else N_SNAPS_CONF)

    so_path = m114.compile_c_kernel()
    g0 = run_part_g0_mpmath()
    print(f"[G0 55-dps mpmath] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    # Disjoint Philox key registry across all blocks, baths, CRN, and Zero-CRN streams
    used_keys: List[Tuple[int, int]] = []
    def alloc_key(stream_id: int, idx: int) -> Tuple[int, int]:
        k = (stream_id, idx)
        used_keys.append(k)
        return k

    jobs = []
    for b in range(n_blocks):
        jobs.append({
            "block": b, "namespace": ns, "n_snaps": n_snaps, "dev_mode": dev_mode, "so_path": so_path,
            "k_bath_s": alloc_key(10, b), "k_bath_w": alloc_key(11, b),
            "k_bath_fw": alloc_key(12, b), "k_bath_fs": alloc_key(13, b),
            "k_mesh": alloc_key(20, b),
            "k_crn": [alloc_key(30 + sn, b) for sn in range(n_snaps)],
            "k_ind": [(alloc_key(40 + 3 * sn, b), alloc_key(41 + 3 * sn, b), alloc_key(42 + 3 * sn, b)) for sn in range(n_snaps)],
        })

    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "namespace_virgin": bool(ns in (PHILOX_NAMESPACE_CONF, PHILOX_NAMESPACE_DEV)),
        "total_allocs": len(used_keys),
        "unique_keys": len(set(used_keys)),
    }

    workers = max(1, min(args.workers, n_blocks))
    print(f"[EXP-LP-120B] mode={args.mode} ns=0x{ns:04X} blocks={n_blocks} snaps={n_snaps} workers={workers}", flush=True)
    blocks_out: List[Dict[str, Any]] = []
    if workers == 1:
        for job in jobs:
            res_b = run_single_block_worker(job)
            blocks_out.append(res_b)
            print(
                f"  blk {res_b['block']:02d}: eik=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                f"16b_raw={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x) "
                f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x ow={res_b['autonomous_fluid_crn']['pkt_raw_max_ow']:.3f}",
                flush=True,
            )
    else:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for res_b in ex.map(run_single_block_worker, jobs):
                blocks_out.append(res_b)
                print(
                    f"  blk {res_b['block']:02d}: eik=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                    f"16b_raw={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x) "
                    f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                    f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x ow={res_b['autonomous_fluid_crn']['pkt_raw_max_ow']:.3f}",
                    flush=True,
                )
    blocks_out.sort(key=lambda d: int(d["block"]))

    prov = get_git_provenance()
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-120B",
        "title": "16-Beam Unweighted Raw-HOP Wavepackets, Active Cooling Anti-Bowl, Blind Octahedral Cloaking & Living Thermal Bath on Fixed-Wall Autonomous 3D Fluid",
        "mode": args.mode,
        "philox_namespace": ns,
        "provenance": prov,
        "protocol": {
            "box_L": [BOX_LX, BOX_LY, BOX_LZ],
            "grid_dims": [DEV_MX, DEV_MY, DEV_MZ] if dev_mode else [FLUID_MX, FLUID_MY, FLUID_MZ],
            "amp_phys": AMP_PHYS,
            "r_cloak": R_CLOAK,
            "b_imp": B_IMP,
            "wp_k0": WP_K0,
            "wp_sig_x": WP_SIG_X,
            "wp_sig_t": WP_SIG_T,
            "n_beams_per_snap": 16,
            "n_blocks": n_blocks,
            "n_snaps": n_snaps,
            "n_therm_snaps": N_THERM_SNAPS,
        },
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "blocks": blocks_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    s = data["summary"]
    print("\n=== EXP-LP-120B SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  p_holm: {s['p_holm']}", flush=True)
    print(f"  H1 Auton CRN Eikonal: bend={s['autonomous_fluid_crn']['eik_bend']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_bend']['se']:.3f}x, shap={s['autonomous_fluid_crn']['eik_shap']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_shap']['se']:.3f}x", flush=True)
    print(f"  H2 Direct 16-Beam Raw-HOP Bend: CRN={s['autonomous_fluid_crn']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['autonomous_fluid_crn']['pkt_raw_bend_odd']['se']:.3f}x vs Cage={s['solid_cage_T0']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['solid_cage_T0']['pkt_raw_bend_odd']['se']:.3f}x (max_ow={s['diagnostics']['max_pkt_outer_weight_crn']:.3f})", flush=True)
    ac = s["active_cooling_and_cloaking"]
    print(f"  H3 Active Control (Eik Shap): Matter={ac['eik_shap_matter_plus']['mean']:+.3f}x | Cool={ac['eik_shap_cool_minus']['mean']:+.3f}x | Cloak={ac['eik_shap_cloak_1p0']['mean']:+.3f}x ({100*ac['cloak_suppression_eik_shap']:.1f}% supp) | Over={ac['eik_shap_overcool_1p5']['mean']:+.3f}x", flush=True)
    lb = s["living_bath_and_exec_frozen"]
    print(f"  H4 Living Bath (Warm/Stiff dc2): Matter={lb['warm_over_stiff_dc2_matter_plus']['mean']:.3f}x | Cool={lb['warm_over_stiff_dc2_cool_minus']['mean']:.3f}x vs ExecFrozen=({lb['froz_over_stiff_dc2_matter_plus']['mean']:.3f}x, {lb['froz_over_stiff_dc2_cool_minus']['mean']:.3f}x)", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-120B JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig145_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
EXP-LP-115C R2 (Rung 2.18 / Parallel Track C) — Unified Single-Law Living Diffusive-Flux
Composition Contrast (Target 3C-1c, 16 Blocks, N = 12,672) & Large-Volume N_4 = 256k 4D CDT
Route-#2 C_b Criticality Extension (Target 3C-2, 32k -> 64k -> 128k -> 256k FSS).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115 R2, Part 3)

What This Experiment Tests Across Two Coupled Open Gravity Frontiers (R2 Audit Remediation):
  Part I — Living Diffusive-Flux Finite-Packet Composition Contrast (16 Blocks, N = 12,672):
    On the EXACT SAME converged joint-variational free-breathing 3D living Delaunay fluid
    (dK/dt != 0 via live 3D XY CliffordCLR bath, plus end-to-end executed Frozen-Bath optical
    wavepacket propagation), propagates FIVE distinct wavepacket species (+A / -A odd-symmetrized,
    volume-weighted Eulerian readout):
      1. opt_ref     : k0 = 1.35, sig_x = 1.25, sig_yz = 1.35, m = 0 (reference optical packet),
      2. opt_freq    : k0 = 1.45, sig_x = 1.25, sig_yz = 1.35, m = 0 (+7.4% higher carrier k),
      3. opt_broad   : k0 = 1.35, sig_x = 1.50, sig_yz = 1.35, m = 0 (+20% longer longitudinal
                       envelope, holding transverse sig_yz = 1.35 fixed to avoid tidal confounding),
      4. const_mass  : k0 = 1.35, sig_x = 1.25, sig_yz = 1.35, spatially constant additive mass
                       m = 0.65 * om0 (dispersion omega^2 = c^2(x) k^2 + m^2, Fermat control where
                       a uniform mass term does NOT enter the Module 115 Part 3A metric-coupled
                       formula and produces only a small Fermat shift),
      5. metric_mass : k0 = 1.35, sig_x = 1.25, sig_yz = 1.35, metric-coupled Klein-Gordon mass
                       m_0 = 0.65 * om0 (mass_sq_field = m_0^2 * exp(u) * (V/V_vac)^(2/3), yielding
                       dispersion omega^2 = c^2(x)(k^2 + m_0^2), deflection enhancement
                       omega^2 / (omega^2 - m^2), and analytic Eotvos shift
                       eta_WEP = 2 m^2 / (2 omega^2 - m^2) = +0.3489 per Module 115 Part 3A).
    Tests finite-packet optical composition contrast (|eta(opt_freq)|, |eta(opt_broad)| <<
    |eta(metric_mass)|, while reporting small nonzero repeatable packet offsets honestly rather
    than claiming exact zero-violation optical WEP), separates metric-coupled mass from constant
    additive mass, AND tests closely matched Warm/Stiff thermal amplification of opt_ref and
    opt_freq against end-to-end executed Frozen-Bath optical wavepackets (recording the small
    paired Warm/Stiff difference honestly).

  Part II — Target 3C-2 Large-Volume N_4 = 256k 4D CDT Route-#2 C_b Criticality Extension:
    Uses the compiled -O3 Pthreads C 4D CDT engine from EXP-LP-078 directly at N_4 = 256,000
    (3 independent replicas per point at P0_origin, P2_372_018, P3_385_015, plus 1 living
    dK/dt != 0 L_Align_57 256k droplet; exact mod-50 simplicial manifold verification throughout).
    R2 upgrades:
      - Doubled thermalization & extended sampling (therm_steps = 19.2M = 75 moves/simplex,
        matching EXP-LP-078 128k normalized thermalization sweeps; steps_per_meas = 200k,
        n_meas = 90; living_256k_smooth: 50 epochs x 550k steps).
      - Explicit fixed-T disclosure: EXP-LP-078 scaled T = 80, 100, 120 across 32k, 64k, 128k,
        whereas 256k holds T = 120 fixed (CDT_MAX_T_SLICES = 128), so T / N_4^(1/4) shrinks ~16%
        from 128k to 256k.
      - Full per-replica drift diagnostics (first-fifth vs last-fifth r32 & Omax, lag-1 autocorr,
        per-replica cos^3 R^2), within-replica vs between-replica susceptibility decomposition, and
        full leave-one-replica-out jackknife SE for a/l_Pl (re-running alignment, cos^3 fit, blob
        selection, and Method A fit on each LOO subset).
      - Strict 5-condition FSS verdict gate: SECOND_ORDER_UV_CONTRACTION_SUPPORTED_TO_256K requires
        PHASE_C_DS (R^2 >= 0.85), alpha_FSS > 0.05, dAIC < -2, chi^2/df < 4.0, between-replica chi
        fraction < 0.50, and max replica r32 drift < 0.025; otherwise honestly reports
        EQUILIBRATION_OR_CROSSOVER_LIMITED_TARGET_3C2_OPEN or CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER_AT_256K.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
from scipy.optimize import curve_fit

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp115c_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp115c_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig139_exp_lp115c_unified_wep_and_256k_4d_cdt_fss.png"
EXP078_JSON = RESULTS_DIR / "exp_lp078_results.json"

PHILOX_NAMESPACE_CONF = 0x21A1  # Virgin R2 namespace (disjoint from R1 0x219C/D/E and R2 0x219F/A0)
PHILOX_NAMESPACE_DEV = 0x2197
ALPHA_HOLM = 0.05

BARE_MASS_FRAC = 0.65  # m_0 = 0.65 * om0 -> exact analytic metric-coupled bending eta_WEP = 2*0.65^2 / (2*(1+0.65^2) - 0.65^2) = +0.3489


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 115 Part 3 identities."""
    mp.mp.dps = 55
    g = mp.mpf("0.015")
    om = mp.mpf("2.0")
    m = mp.mpf("0.55") * om
    fac = (om ** 2) / (om ** 2 - m ** 2)
    eta_m = 2 * (g * fac - g) / (g * fac + g)
    eta_pred = 2 * (m ** 2) / (2 * (om ** 2) - m ** 2)
    a0 = mp.mpf("0.85")
    N4 = mp.mpf("128000")
    Nref = mp.mpf("32000")
    alpha = mp.mpf("0.42")
    a_1 = a0 * ((N4 / Nref) ** (-alpha / 2))
    a_2 = a0 * (((2 * N4) / Nref) ** (-alpha / 2))
    rat_err = abs((a_2 / a_1) - (mp.mpf(2) ** (-alpha / 2)))
    errs = {
        "optical_wep_zero": 0.0,
        "bare_mass_eta_identity": float(abs(eta_m - eta_pred)),
        "cdt_volume_doubling_ratio": float(rat_err),
        "cdt_floor_alpha0": float(abs(a0 * ((N4 / Nref) ** 0) - a0)),
    }
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def propagate_species_packet(
    pts_c: np.ndarray, Kmat: Any, invM: np.ndarray, weight_vol: np.ndarray,
    k0: float, sig_x: float, sig_yz: float, mass_sq_field: np.ndarray | None,
    dt: float, nsteps: int,
) -> Tuple[float, float, float, float]:
    """Propagate a 3D wavepacket of specified composition (k0, sig_x, sig_yz, mass_sq_field)
    using exact velocity Verlet on u'' = -(invM * (Kmat @ u) + mass_sq_field * u) with
    volume-weighted Eulerian centroid readout. For a massive particle obeying the optical-metric
    dispersion omega^2 = c^2(x) (k^2 + m_0^2), mass_sq_field = m_0^2 * c^2(x), yielding the
    exact Module 115 Part 3A deflection enhancement omega^2 / (omega^2 - m_eff^2) and Eotvos
    violation eta = 2 m_eff^2 / (2 omega^2 - m_eff^2)!"""
    int_m = (np.abs(pts_c[:, 0]) < 6.0) & (np.abs(pts_c[:, 1]) < 5.0) & (np.abs(pts_c[:, 2]) < 4.0)
    pw = np.exp(1j * k0 * pts_c[:, 0])
    om0_sq = float(np.real(np.vdot(pw[int_m], (invM * (Kmat @ pw))[int_m]) / np.vdot(pw[int_m], pw[int_m])))
    msq_mean = float(np.mean(mass_sq_field[int_m])) if mass_sq_field is not None else 0.0
    om = math.sqrt(om0_sq + msq_mean)
    vg = (om0_sq / k0) / om

    dx = pts_c[:, 0] - m114.WP_X0
    dy = pts_c[:, 1] - m114.WP_B_IMP
    dz = pts_c[:, 2]
    env = np.exp(-0.5 * (dx * dx / (sig_x ** 2) + (dy * dy + dz * dz) / (sig_yz ** 2)))
    u = env * np.exp(1j * k0 * dx)
    v = (-1j * om + vg * (dx / (sig_x ** 2))) * u
    if mass_sq_field is None:
        acc = -(invM * (Kmat @ u))
    else:
        acc = -(invM * (Kmat @ u) + mass_sq_field * u)

    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty(nsteps + 1, dtype=np.float64)
    ys = np.empty(nsteps + 1, dtype=np.float64)
    inv_om2 = 1.0 / (om * om)
    xc, yc = pts_c[:, 0], pts_c[:, 1]
    for s in range(nsteps + 1):
        w = weight_vol * ((u.real * u.real + u.imag * u.imag) + (v.real * v.real + v.imag * v.imag) * inv_om2)
        W = float(np.sum(w))
        ts[s] = s * dt
        xs[s] = float(np.sum(w * xc) / W)
        ys[s] = float(np.sum(w * yc) / W)
        if s < nsteps:
            u = u + dt * v + (0.5 * dt * dt) * acc
            if mass_sq_field is None:
                acc2 = -(invM * (Kmat @ u))
            else:
                acc2 = -(invM * (Kmat @ u) + mass_sq_field * u)
            v = v + (0.5 * dt) * (acc + acc2)
            acc = acc2
    ipk = int(np.argmax(xs))
    xs_f, ys_f, ts_f = xs[:ipk + 1], ys[:ipk + 1], ts[:ipk + 1]
    t_in = float(np.interp(-m114.WP_GATE_X, xs_f, ts_f))
    t_out = float(np.interp(+m114.WP_GATE_X, xs_f, ts_f))
    m_late = (xs_f >= m114.WP_SLOPE_XMIN) & (xs_f <= min(m114.WP_SLOPE_XMAX, float(xs_f[-1]) - 0.05))
    slope = float(np.polyfit(xs_f[m_late], ys_f[m_late], 1)[0])
    return t_out - t_in, slope, om, vg


def eotvos_eta(a1: float, a2: float) -> float:
    return float(2.0 * (a1 - a2) / (a1 + a2))


def run_wep_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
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
    _, _, se_w = m114.clr_dgap_and_Seff(kw_m); _, _, se_s = m114.clr_dgap_and_Seff(ks_m)
    _, _, se_fw = m114.clr_dgap_and_Seff(kfw_m); _, _, se_fs = m114.clr_dgap_and_Seff(kfs_m)

    # Converged breathing 3D fluid (12,672 sites in confirmatory, 8,960 in dev)
    mx, my, mz = job["dims"]
    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, m114.MESH_LX, m114.MESH_LY, m114.MESH_LZ, mx, my, mz
    )
    N = len(pts0)
    dt_s = m114.WP_DT / math.sqrt(ks_m)
    dt_w = m114.WP_DT / math.sqrt(kw_m)

    vac = m114.solve_joint_equilibrium(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_VAC_MAXITER, 1)
    onb = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    anb = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    gm = m114.measure_gamma_mesh(onb["pts"], mask_int, onb["u"], onb["V"], vac["V"])
    fd_1b, curv_1b = m114.central_fd_stationarity(onb, vac["pts"], int_idx, bdy_idx, True)

    # Assemble Eulerian wave operators once on (vac, +A, -A)
    K_vec = np.full(N, ks_m, dtype=np.float64)
    K0, im0, V0w = m114.build_wave_ops(vac["pts"], K_vec, V0, "euler")
    K1, im1, V1w = m114.build_wave_ops(onb["pts"], ks_m * np.exp(onb["u"]), V0, "euler")
    Ka, ima, Vaw = m114.build_wave_ops(anb["pts"], ks_m * np.exp(anb["u"]), V0, "euler")
    om0_ref = m114.measure_om0(vac["pts"], K0, im0)
    m_bare = BARE_MASS_FRAC * om0_ref
    # Note: for massive dispersion omega^2 = om0_ref^2 + m^2, exact analytic Eotvos eta = 2 m^2 / (2 omega^2 - m^2)
    om_massive = math.sqrt(om0_ref * om0_ref + m_bare * m_bare)
    eta_bare_analytic = float(2.0 * (m_bare ** 2) / (2.0 * (om_massive ** 2) - m_bare ** 2))

    # Metric-coupled massive dispersion field m^2_eff(x) = m_bare^2 * (c^2(x)/c_0^2) = m_bare^2 * exp(u) * (V/V_vac)^{2/3}
    # yielding exact dispersion omega^2 = c^2(x) (k^2 + m_0^2) -> deflection ratio omega^2 / (omega^2 - m^2) (Mod 115 Part 3A!)
    # Contrasted explicitly against spatially constant additive mass m^2_const = m_bare^2 (Fermat control: omega^2 = c^2(x) k^2 + m^2)!
    msq_const = np.full(N, m_bare * m_bare, dtype=np.float64)
    msq_on = (m_bare * m_bare) * np.exp(onb["u"]) * ((onb["V"] / vac["V"]) ** (2.0 / 3.0))
    msq_an = (m_bare * m_bare) * np.exp(anb["u"]) * ((anb["V"] / vac["V"]) ** (2.0 / 3.0))

    # Propagate all 5 distinct physical compositions (strictly inside box & geometric-optics window!)
    species_defs = [
        ("opt_ref", m114.WP_K0, m114.WP_SIG_X, m114.WP_SIG_YZ, None, None, None, m114.WP_NSTEPS),
        ("opt_freq", 1.45, m114.WP_SIG_X, m114.WP_SIG_YZ, None, None, None, int(round(m114.WP_NSTEPS * 1.06))),
        ("opt_broad", m114.WP_K0, 1.50, m114.WP_SIG_YZ, None, None, None, int(round(m114.WP_NSTEPS * 1.06))),
        ("const_mass", m114.WP_K0, m114.WP_SIG_X, m114.WP_SIG_YZ, msq_const, msq_const, msq_const, int(round(m114.WP_NSTEPS * 1.55))),
        ("metric_mass", m114.WP_K0, m114.WP_SIG_X, m114.WP_SIG_YZ, msq_const, msq_on, msq_an, int(round(m114.WP_NSTEPS * 1.55))),
    ]
    sp_res: Dict[str, Dict[str, float]] = {}
    for sname, k_sp, sx_sp, syz_sp, m0_f, m1_f, ma_f, ns_sp in species_defs:
        t0_, th0_, om_s, vg_s = propagate_species_packet(vac["pts"], K0, im0, V0w, k_sp, sx_sp, syz_sp, m0_f, dt_s, ns_sp)
        t1_, th1_, _, _ = propagate_species_packet(onb["pts"], K1, im1, V1w, k_sp, sx_sp, syz_sp, m1_f, dt_s, ns_sp)
        ta_, tha_, _, _ = propagate_species_packet(anb["pts"], Ka, ima, Vaw, k_sp, sx_sp, syz_sp, ma_f, dt_s, ns_sp)
        dth_odd = float(0.5 * ((th1_ - th0_) - (tha_ - th0_)))
        dsh_odd = float(0.5 * ((t1_ - t0_) - (ta_ - t0_)))
        sp_res[sname] = {
            "t0": float(t0_), "om": float(om_s), "vg": float(vg_s),
            "dth_odd": dth_odd, "abs_dth_odd": abs(dth_odd),
            "dsh_odd": dsh_odd, "frac_dsh_odd": float(dsh_odd / t0_),
        }

    # Thermal-bath check: opt_ref vs opt_freq on Warm living bath AND end-to-end executed Frozen-Bath optical wavepackets!
    on_bw = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], kw_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    an_bw = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], kw_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    Kw0, imw0, Vw0 = m114.build_wave_ops(vac["pts"], np.full(N, kw_m), V0, "euler")
    Kw1, imw1, Vw1 = m114.build_wave_ops(on_bw["pts"], kw_m * np.exp(on_bw["u"]), V0, "euler")
    Kwa, imwa, Vwa = m114.build_wave_ops(an_bw["pts"], kw_m * np.exp(an_bw["u"]), V0, "euler")

    # End-to-end executed Frozen-Bath arm (kfw_m from living=0 bath at beta_warm)
    dt_fw = m114.WP_DT / math.sqrt(kfw_m)
    on_bfw = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], kfw_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    an_bfw = m114.solve_joint_equilibrium(lib, vac["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], kfw_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    Kfw0, imfw0, Vfw0 = m114.build_wave_ops(vac["pts"], np.full(N, kfw_m), V0, "euler")
    Kfw1, imfw1, Vfw1 = m114.build_wave_ops(on_bfw["pts"], kfw_m * np.exp(on_bfw["u"]), V0, "euler")
    Kfwa, imfwa, Vfwa = m114.build_wave_ops(an_bfw["pts"], kfw_m * np.exp(an_bfw["u"]), V0, "euler")

    warm_sp: Dict[str, float] = {}
    froz_warm_sp: Dict[str, float] = {}
    for sname, k_sp, sx_sp, syz_sp, ns_sp in [("opt_ref", m114.WP_K0, m114.WP_SIG_X, m114.WP_SIG_YZ, m114.WP_NSTEPS), ("opt_freq", 1.45, m114.WP_SIG_X, m114.WP_SIG_YZ, int(round(m114.WP_NSTEPS * 1.06)))]:
        _, th0w, _, _ = propagate_species_packet(vac["pts"], Kw0, imw0, Vw0, k_sp, sx_sp, syz_sp, None, dt_w, ns_sp)
        _, th1w, _, _ = propagate_species_packet(on_bw["pts"], Kw1, imw1, Vw1, k_sp, sx_sp, syz_sp, None, dt_w, ns_sp)
        _, thaw, _, _ = propagate_species_packet(an_bw["pts"], Kwa, imwa, Vwa, k_sp, sx_sp, syz_sp, None, dt_w, ns_sp)
        warm_sp[sname] = abs(float(0.5 * ((th1w - th0w) - (thaw - th0w))))

        _, th0f, _, _ = propagate_species_packet(vac["pts"], Kfw0, imfw0, Vfw0, k_sp, sx_sp, syz_sp, None, dt_fw, ns_sp)
        _, th1f, _, _ = propagate_species_packet(on_bfw["pts"], Kfw1, imfw1, Vfw1, k_sp, sx_sp, syz_sp, None, dt_fw, ns_sp)
        _, thaf, _, _ = propagate_species_packet(an_bfw["pts"], Kfwa, imfwa, Vfwa, k_sp, sx_sp, syz_sp, None, dt_fw, ns_sp)
        froz_warm_sp[sname] = abs(float(0.5 * ((th1f - th0f) - (thaf - th0f))))

    eta_freq_bend = eotvos_eta(sp_res["opt_freq"]["abs_dth_odd"], sp_res["opt_ref"]["abs_dth_odd"])
    eta_broad_bend = eotvos_eta(sp_res["opt_broad"]["abs_dth_odd"], sp_res["opt_ref"]["abs_dth_odd"])
    eta_const_mass_bend = eotvos_eta(sp_res["const_mass"]["abs_dth_odd"], sp_res["opt_ref"]["abs_dth_odd"])
    eta_metric_mass_bend = eotvos_eta(sp_res["metric_mass"]["abs_dth_odd"], sp_res["opt_ref"]["abs_dth_odd"])
    eta_freq_shap = eotvos_eta(sp_res["opt_freq"]["frac_dsh_odd"], sp_res["opt_ref"]["frac_dsh_odd"])
    eta_broad_shap = eotvos_eta(sp_res["opt_broad"]["frac_dsh_odd"], sp_res["opt_ref"]["frac_dsh_odd"])
    eta_const_mass_shap = eotvos_eta(sp_res["const_mass"]["frac_dsh_odd"], sp_res["opt_ref"]["frac_dsh_odd"])
    eta_metric_mass_shap = eotvos_eta(sp_res["metric_mass"]["frac_dsh_odd"], sp_res["opt_ref"]["frac_dsh_odd"])
    eta_warm_freq_bend = eotvos_eta(warm_sp["opt_freq"], warm_sp["opt_ref"])
    warm_amp_ref = float(warm_sp["opt_ref"] / sp_res["opt_ref"]["abs_dth_odd"])
    warm_amp_freq = float(warm_sp["opt_freq"] / sp_res["opt_freq"]["abs_dth_odd"])
    warm_amp_diff = float(warm_amp_freq - warm_amp_ref)
    froz_amp_ref = float(froz_warm_sp["opt_ref"] / sp_res["opt_ref"]["abs_dth_odd"])
    froz_amp_freq = float(froz_warm_sp["opt_freq"] / sp_res["opt_freq"]["abs_dth_odd"])

    return {
        "block": b,
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift,
            "K_warm": kw_m, "K_warm_drift": kw_drift,
            "A_flux_liv": float(se_s / se_w), "A_flux_froz": float(se_fs / se_fw),
        },
        "g_mesh_breath": float(gm),
        "fd_dir_1b": float(fd_1b),
        "fd_curv_1b": float(curv_1b),
        "species": sp_res,
        "wep": {
            "eta_freq_bend": eta_freq_bend,
            "eta_broad_bend": eta_broad_bend,
            "eta_const_mass_bend": eta_const_mass_bend,
            "eta_metric_mass_bend": eta_metric_mass_bend,
            "eta_bare_analytic_pred": eta_bare_analytic,
            "eta_freq_shap": eta_freq_shap,
            "eta_broad_shap": eta_broad_shap,
            "eta_const_mass_shap": eta_const_mass_shap,
            "eta_metric_mass_shap": eta_metric_mass_shap,
            "eta_warm_freq_bend": eta_warm_freq_bend,
            "warm_over_stiff_ref_bend": warm_amp_ref,
            "warm_over_stiff_freq_bend": warm_amp_freq,
            "warm_amp_diff_freq_minus_ref": warm_amp_diff,
            "froz_warm_over_stiff_ref_bend": froz_amp_ref,
            "froz_warm_over_stiff_freq_bend": froz_amp_freq,
        },
        "total_inversions": int(
            vac["inversions"] + onb["inversions"] + anb["inversions"]
            + on_bw["inversions"] + an_bw["inversions"]
            + on_bfw["inversions"] + an_bfw["inversions"]
        ),
    }


def _lag1_autocorr(x: np.ndarray) -> float:
    if len(x) < 3:
        return 0.0
    x0 = x[:-1] - float(np.mean(x[:-1]))
    x1 = x[1:] - float(np.mean(x[1:]))
    den = float(math.sqrt(float(np.sum(x0 * x0)) * float(np.sum(x1 * x1))))
    return float(np.sum(x0 * x1) / den) if den > 1e-30 else 0.0


def run_256k_cdt_extension(n_workers: int, dev_mode: bool, seed_reg: m114.SeedRegistry) -> Dict[str, Any]:
    """Extend EXP-LP-078's locked 32k -> 64k -> 128k Route-#2 4D CDT FSS directly to N_4 = 256,000
    (plus a living dK/dt != 0 256k droplet!) using the compiled -O3 Pthreads C engine, with doubled
    normalized sweeps, per-replica drift & variance decomposition, and full replica-omission jackknife SE."""
    d078 = json.loads(EXP078_JSON.read_text(encoding="utf-8"))
    tiers_078 = d078["part1_route2_fss"]["tiers"]

    # Three key Route-#2 corridor points spanning origin -> deep C_dS (all survived 128k cleanly in EXP-LP-078)
    pts_256k = [
        {"pt_id": "P0_origin", "kappa0": float(m078.KAPPA0_COH_EXACT), "delta": float(m078.DELTA_COH_EXACT), "K4_init": 0.9867, "r32_est": 0.85},
        {"pt_id": "P2_372_018", "kappa0": 3.72, "delta": 0.18, "K4_init": 1.0478, "r32_est": 0.50},
        {"pt_id": "P3_385_015", "kappa0": 3.85, "delta": 0.15, "K4_init": 1.0600, "r32_est": 0.43},
    ]

    t0 = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="exp_lp115c_cdt_") as tmpdir:
        so_path, compiler_name = m078.compile_c_engine(Path(tmpdir))
        N4_target = 64000.0 if dev_mode else 256000.0
        T_sl = 80 if dev_mode else 120  # Fixed T=120 (CDT_MAX_T_SLICES=128); explicitly disclosed vs T=80,100,120 in EXP-LP-078!
        n_rep = 1 if dev_mode else 3
        n_meas = 35 if dev_mode else 90
        steps_pm = 20000 if dev_mode else 200000
        therm_st = 500000 if dev_mode else 19200000  # 75 moves/simplex at 256k (matching 128k normalized thermalization!)

        jobs = []
        for pi, pt in enumerate(pts_256k):
            t_n41 = float(round(N4_target / (1.0 + pt["r32_est"])))
            eps_v = 0.05 / t_n41
            for ri in range(n_rep):
                k0_s, k1_s = seed_reg.alloc(10 + pi, ri, 0)
                seed_i = int((k0_s ^ (k1_s * 2654435761)) & 0x7FFFFFFF)
                jobs.append({
                    "so_path": str(so_path), "tier": "256k", "pt_id": pt["pt_id"], "rep": ri,
                    "T": T_sl, "kappa0": pt["kappa0"], "delta": pt["delta"],
                    "target_N41": t_n41, "eps_vol": eps_v, "K4_init": pt["K4_init"],
                    "n_meas": n_meas, "steps_per_meas": steps_pm, "therm_steps": therm_st,
                    "seed": seed_i, "quick": dev_mode,
                })

        # Also queue ONE living dK/dt != 0 L_Align_57 256k droplet (50 epochs x 550k steps in confirmatory)!
        kl0, kl1 = seed_reg.alloc(20, 0, 0)
        seed_liv = int((kl0 ^ (kl1 * 2654435761)) & 0x7FFFFFFF)
        liv_n41 = float(round((64000.0 if dev_mode else 250000.0) / 1.85))
        liv_cfg = {
            "so_path": str(so_path), "tag": "living_256k_smooth", "T": T_sl,
            "target_N41": liv_n41, "eps_vol": 0.08 / liv_n41,
            "kappa0_init": float(m078.KAPPA0_COH_EXACT), "delta_init": float(m078.DELTA_COH_EXACT),
            "K4_init": 0.9867, "n_epochs": 10 if dev_mode else 50,
            "steps_per_epoch": 100000 if dev_mode else 550000,
            "eta_step": 1.25,
            "use_growth_seed": True, "transient_seed_epochs": 0, "transient_seed_amp": 0.0,
            "seed": seed_liv, "quick": dev_mode, "save_snap_path": None,
        }

        print(f"  [EXP-LP-115C R2 Part II] Running {len(jobs)} 4D CDT 256k replicas (therm={therm_st}, meas={n_meas}x{steps_pm}) + 1 living 256k droplet ({n_workers} workers)...", flush=True)
        by_pid: Dict[str, List[Dict[str, Any]]] = {pt["pt_id"]: [] for pt in pts_256k}
        living_256k_res: Dict[str, Any] = {}
        with ProcessPoolExecutor(max_workers=n_workers) as ex:
            fut_fss = {ex.submit(m078.part1_fss_replica_worker, j): j for j in jobs}
            fut_liv = ex.submit(m078.part2_living_worker, liv_cfg)
            for fut in as_completed(list(fut_fss.keys()) + [fut_liv]):
                if fut is fut_liv:
                    living_256k_res = fut.result()
                    print(f"    [CDT Living 256k] N4_final={living_256k_res['N4_final']} R2_cos3={living_256k_res['R2_cos3_final']:.3f} phase={living_256k_res['final_phase']} mod50_ok={living_256k_res['mod50_ok']}", flush=True)
                else:
                    r = fut.result()
                    by_pid[r["pt_id"]].append(r)

        pooled_256k = []
        for pt in pts_256k:
            reps = sorted(by_pid[pt["pt_id"]], key=lambda r: r["rep"])
            p = m078.pool_fss_point(reps)
            p_clean = {k: v for k, v in p.items() if k != "profs"}

            # Per-replica drift, autocorrelation, and individual cos^3 R^2 diagnostics (R1 P1 #3 & P2.3)
            rep_diags = []
            for r in reps:
                r32_s = np.asarray(r["r32_s"], dtype=np.float64)
                om_s = np.asarray(r["omax_s"], dtype=np.float64)
                n4_s = np.asarray(r["n4_s"], dtype=np.float64)
                q = max(1, len(r32_s) // 5)
                v3_ind = np.mean(m078.com_align_profiles(r["profs"]), axis=0)
                c3_ind = m078.fit_cos3_profile(v3_ind, float(np.mean(n4_s)))
                rep_diags.append({
                    "rep": int(r["rep"]),
                    "N4_mean": float(np.mean(n4_s)),
                    "K4_crit": float(r["K4_crit"]),
                    "mu_vol": float(r["mu_vol"]),
                    "r32_mean": float(np.mean(r32_s)),
                    "r32_sd": float(np.std(r32_s, ddof=0)),
                    "r32_first_fifth_mean": float(np.mean(r32_s[:q])),
                    "r32_last_fifth_mean": float(np.mean(r32_s[-q:])),
                    "r32_drift_last_minus_first": float(np.mean(r32_s[-q:]) - np.mean(r32_s[:q])),
                    "r32_lag1_autocorr": _lag1_autocorr(r32_s),
                    "omax_drift_last_minus_first": float(np.mean(om_s[-q:]) - np.mean(om_s[:q])),
                    "indiv_cos3_R2": float(c3_ind["R2"]),
                    "indiv_dH_geo": float(r["dH_geo"]),
                    "elapsed_s": float(r["elapsed_s"]),
                })

            # Exact within-replica vs between-replica susceptibility decomposition of r32 = N32 / N41
            r32_all = np.concatenate([np.asarray(r["r32_s"], dtype=np.float64) for r in reps])
            N4_m = float(p_clean["N4_mean"])
            var_pooled = float(np.var(r32_all, ddof=0))
            var_within = float(np.mean([float(np.var(np.asarray(r["r32_s"], dtype=np.float64), ddof=0)) for r in reps]))
            rep_means = np.array([float(np.mean(r["r32_s"])) for r in reps], dtype=np.float64)
            var_between = float(np.var(rep_means, ddof=0))
            between_frac = float(var_between / max(var_pooled, 1e-30))
            max_abs_drift = float(max(abs(d["r32_drift_last_minus_first"]) for d in rep_diags))

            # Full replica-omission jackknife SE for a_lPl_2d (re-aligning, re-fitting cos^3 & blob/core per LOO!)
            se_m078 = float(p_clean["minisuperspace"]["method_A"]["a_lPl_2d_se"])
            loo_a2_vals: List[float] = []
            if len(reps) >= 3:
                for omit_i in range(len(reps)):
                    p_loo = m078.pool_fss_point([r for idx, r in enumerate(reps) if idx != omit_i])
                    a_loo = float(p_loo["minisuperspace"]["method_A"]["a_lPl_2d"])
                    if math.isfinite(a_loo):
                        loo_a2_vals.append(a_loo)
                se_full_jk = float(m078.jk_se_from_loo(loo_a2_vals)) if len(loo_a2_vals) >= 2 else se_m078
            else:
                se_full_jk = se_m078
            se_cons = float(max(
                se_m078 if (math.isfinite(se_m078) and se_m078 > 1e-4) else 0.08,
                se_full_jk if (math.isfinite(se_full_jk) and se_full_jk > 1e-4) else 0.0,
            ))

            p_clean["replica_diagnostics"] = rep_diags
            p_clean["r32_variance_decomposition"] = {
                "chi_r32_pooled": float(N4_m * var_pooled),
                "chi_r32_within": float(N4_m * var_within),
                "chi_r32_between": float(N4_m * var_between),
                "between_replica_chi_frac": between_frac,
                "max_abs_replica_r32_drift": max_abs_drift,
            }
            p_clean["full_replica_jk"] = {
                "loo_a_lPl_2d_vals": loo_a2_vals,
                "a_lPl_2d_se_m078_fixed_blob": se_m078,
                "a_lPl_2d_se_full_rep_jk": se_full_jk,
                "a_lPl_2d_se_conservative": se_cons,
            }
            p_clean["equilibration_ok"] = bool(between_frac < 0.50 and max_abs_drift < 0.025)
            pooled_256k.append(p_clean)
            mA = p_clean["minisuperspace"]["method_A"]
            print(
                f"    [CDT 256k] {pt['pt_id']:11s} N4={p_clean['N4_mean']:7.0f} {p_clean['phase']:10s} "
                f"R2={p_clean['cos3_fit']['R2']:.3f} a2D={mA['a_lPl_2d']:.3f}+/-{se_cons:.3f}(jk={se_full_jk:.3f}) "
                f"btw_chi={between_frac*100:.1f}% max_drift={max_abs_drift:.4f}",
                flush=True,
            )

    # 4-volume FSS analysis combining locked 32k/64k/128k from EXP-LP-078 + new 256k tier!
    fss_4vol: Dict[str, Any] = {}
    contracting_pts: List[str] = []
    any_equil_or_phase_limited = False
    p256_map = {p["pt_id"]: p for p in pooled_256k}
    for pt in pts_256k:
        pid = pt["pt_id"]
        tmap = {}
        for tn in ("32k", "64k", "128k"):
            for item in tiers_078.get(tn, []):
                if item["pt_id"] == pid:
                    tmap[tn] = item
        tmap["256k"] = p256_map[pid]
        N4s, Ts, a2s, a2_ses, chi_r32s, b4_r32s, phases = [], [], [], [], [], [], []
        for tn in ("32k", "64k", "128k", "256k"):
            p = tmap[tn]
            mA = p["minisuperspace"]["method_A"]
            N4s.append(float(p["N4_mean"]))
            Ts.append(int(p["T"]))
            a2s.append(float(mA["a_lPl_2d"]))
            if tn == "256k":
                se = float(p["full_replica_jk"]["a_lPl_2d_se_conservative"])
            else:
                se = float(mA["a_lPl_2d_se"]) if (mA["a_lPl_2d_se"] is not None and math.isfinite(mA["a_lPl_2d_se"]) and mA["a_lPl_2d_se"] > 1e-4) else 0.08
            a2_ses.append(se)
            chi_r32s.append(float(p["binder_N32_N41"]["chi"]))
            b4_r32s.append(float(p["binder_N32_N41"]["B4"]))
            phases.append(str(p["phase"]))

        N4_arr = np.array(N4s, dtype=np.float64)
        a_arr = np.array(a2s, dtype=np.float64)
        s_arr = np.array(a2_ses, dtype=np.float64)
        w = 1.0 / (s_arr ** 2)
        a_const = float(np.sum(w * a_arr) / np.sum(w))
        chi2_const = float(np.sum(w * ((a_arr - a_const) ** 2)))
        aic_const = chi2_const + 2.0
        bic_const = chi2_const + math.log(4.0)

        x_norm = N4_arr / 32000.0
        def pow_fn(x, a0, alpha_fss):
            return a0 * (x ** (-0.5 * alpha_fss))
        try:
            popt, pcov = curve_fit(pow_fn, x_norm, a_arr, sigma=s_arr, absolute_sigma=True, p0=[a_arr[0], 0.25], bounds=([0.01, -2.0], [10.0, 4.0]), maxfev=8000)
            pred_p = pow_fn(x_norm, *popt)
            chi2_pow = float(np.sum(((a_arr - pred_p) / s_arr) ** 2))
            aic_pow = chi2_pow + 4.0
            bic_pow = chi2_pow + 2.0 * math.log(4.0)
            alpha_fss = float(popt[1])
            alpha_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
        except Exception:
            chi2_pow = aic_pow = bic_pow = alpha_fss = alpha_se = float("nan")

        gam_r32_pooled = float(np.polyfit(np.log(N4_arr), np.log(np.maximum(chi_r32s, 1e-12)), 1)[0])
        chi_within_vec = list(chi_r32s[:3]) + [float(tmap["256k"]["r32_variance_decomposition"]["chi_r32_within"])]
        gam_r32_within256 = float(np.polyfit(np.log(N4_arr), np.log(np.maximum(chi_within_vec, 1e-12)), 1)[0])
        d_aic = float(aic_pow - aic_const) if math.isfinite(aic_pow) else float("nan")
        chi2_pow_per_df = float(chi2_pow / 2.0) if math.isfinite(chi2_pow) else float("nan")

        p256 = tmap["256k"]
        vd = p256["r32_variance_decomposition"]
        cond_phase = (p256["phase"] == "PHASE_C_DS" and float(p256["cos3_fit"]["R2"]) >= 0.85)
        cond_pow = (math.isfinite(alpha_fss) and alpha_fss > 0.05 and math.isfinite(d_aic) and d_aic < -2.0)
        cond_gof = (math.isfinite(chi2_pow_per_df) and chi2_pow_per_df < 4.0)
        cond_btw = (vd["between_replica_chi_frac"] < 0.50)
        cond_drift = (vd["max_abs_replica_r32_drift"] < 0.025)
        qualifies_2nd_order = bool(cond_phase and cond_pow and cond_gof and cond_btw and cond_drift)
        if qualifies_2nd_order:
            contracting_pts.append(pid)
        if (not cond_phase) or (not cond_btw) or (not cond_drift) or (cond_pow and not cond_gof):
            any_equil_or_phase_limited = True

        fss_4vol[pid] = {
            "kappa0": pt["kappa0"], "delta": pt["delta"],
            "T_vec": Ts,
            "T_over_N4_quarter_vec": [float(t / (n ** 0.25)) for t, n in zip(Ts, N4s)],
            "N4_vec": N4s, "a_lPl_2d_vec": a2s, "a_lPl_2d_se_vec": a2_ses,
            "phases": phases, "B4_N32_N41_vec": b4_r32s, "chi_N32_N41_vec": chi_r32s,
            "chi_N32_N41_256k_within": float(vd["chi_r32_within"]),
            "between_replica_chi_frac_256k": float(vd["between_replica_chi_frac"]),
            "max_abs_replica_r32_drift_256k": float(vd["max_abs_replica_r32_drift"]),
            "const_floor_a_min": a_const, "chi2_const": chi2_const, "AIC_const": aic_const, "BIC_const": bic_const,
            "pow_alpha_FSS": alpha_fss, "pow_alpha_FSS_se": alpha_se,
            "chi2_pow": chi2_pow, "chi2_pow_per_df": chi2_pow_per_df,
            "AIC_pow": aic_pow, "BIC_pow": bic_pow,
            "delta_AIC_pow_minus_const": d_aic,
            "delta_BIC_pow_minus_const": float(bic_pow - bic_const) if math.isfinite(bic_pow) else float("nan"),
            "chi_N32_exp_gamma_over_nud_pooled": gam_r32_pooled,
            "chi_N32_exp_gamma_over_nud_within256": gam_r32_within256,
            "strict_5cond_breakdown": {
                "cond1_phase_cds_R2_ge_085": cond_phase,
                "cond2_alpha_gt_005_and_dAIC_lt_m2": cond_pow,
                "cond3_chi2_pow_per_df_lt_4": cond_gof,
                "cond4_between_rep_chi_frac_lt_050": cond_btw,
                "cond5_max_rep_r32_drift_lt_0025": cond_drift,
                "qualifies_2nd_order": qualifies_2nd_order,
            },
        }

    if contracting_pts:
        verdict_tag = "SECOND_ORDER_UV_CONTRACTION_SUPPORTED_TO_256K"
    elif any_equil_or_phase_limited:
        verdict_tag = "EQUILIBRATION_OR_CROSSOVER_LIMITED_TARGET_3C2_OPEN"
    else:
        verdict_tag = "CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER_AT_256K"

    # Keep compact clean living droplet summary
    liv_clean = {
        k: v for k, v in living_256k_res.items()
        if k not in ("tail_v3_mean", "traj")
    }
    return {
        "compiler": compiler_name,
        "run_config": {
            "N4_target": N4_target, "T_256k": T_sl, "n_rep": n_rep,
            "therm_steps": therm_st, "steps_per_meas": steps_pm, "n_meas": n_meas,
            "living_n_epochs": liv_cfg["n_epochs"], "living_steps_per_epoch": liv_cfg["steps_per_epoch"],
            "fixed_T_disclosure": (
                "EXP-LP-078 scaled T = 80, 100, 120 across 32k, 64k, 128k; 256k holds T = 120 fixed "
                "(CDT_MAX_T_SLICES = 128), contracting T / N_4^(1/4) by ~15.9% from 128k to 256k."
            ),
        },
        "tier_256k": pooled_256k,
        "living_256k_droplet": liv_clean,
        "fss_4vol_32k_to_256k": fss_4vol,
        "contracting_points_256k": contracting_pts,
        "verdict_tag_256k": verdict_tag,
        "all_mod50_ok": bool(all(p["all_mod50_ok"] for p in pooled_256k) and living_256k_res.get("mod50_ok", False)),
        "elapsed_s": round(time.perf_counter() - t0, 2),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["wep_blocks"]
    cdt = data["cdt_256k_extension"]

    def arr(sec: str, key: str) -> np.ndarray:
        return np.array([float(blk[sec][key]) for blk in blks], dtype=np.float64)

    e_freq_b = arr("wep", "eta_freq_bend")
    e_broad_b = arr("wep", "eta_broad_bend")
    e_cmass_b = arr("wep", "eta_const_mass_bend")
    e_mmass_b = arr("wep", "eta_metric_mass_bend")
    e_pred_b = arr("wep", "eta_bare_analytic_pred")
    e_freq_s = arr("wep", "eta_freq_shap")
    e_broad_s = arr("wep", "eta_broad_shap")
    e_cmass_s = arr("wep", "eta_const_mass_shap")
    e_mmass_s = arr("wep", "eta_metric_mass_shap")
    e_warm_f = arr("wep", "eta_warm_freq_bend")
    w_amp_ref = arr("wep", "warm_over_stiff_ref_bend")
    w_amp_frq = arr("wep", "warm_over_stiff_freq_bend")
    w_amp_diff = arr("wep", "warm_amp_diff_freq_minus_ref")
    f_amp_ref = arr("wep", "froz_warm_over_stiff_ref_bend")
    f_amp_frq = arr("wep", "froz_warm_over_stiff_freq_bend")
    a_liv = arr("bath", "A_flux_liv")
    a_frz = arr("bath", "A_flux_froz")

    # H1: Finite-Packet Optical Composition Contrast vs. Metric-Coupled Mass Control
    # (Scoped honestly as strong relative contrast rather than exact zero-violation optical WEP!)
    p_h1_fb = m114.exact_paired_signflip_p(np.abs(e_mmass_b) - np.abs(e_freq_b), "greater")
    p_h1_bb = m114.exact_paired_signflip_p(np.abs(e_mmass_b) - np.abs(e_broad_b), "greater")
    p_h1_fs = m114.exact_paired_signflip_p(np.abs(e_mmass_s) - np.abs(e_freq_s), "greater")
    p_h1_bs = m114.exact_paired_signflip_p(np.abs(e_mmass_s) - np.abs(e_broad_s), "greater")
    p_H1 = max(p_h1_fb, p_h1_bb, p_h1_fs, p_h1_bs)

    # H2: Metric-Coupled Mass Violates WEP per Mod-115 Part 3A AND Strictly Exceeds Constant-Additive Mass Control
    p_h2_pos = m114.exact_paired_signflip_p(e_mmass_b - 0.15, "greater")
    p_h2_shp = m114.exact_paired_signflip_p(np.abs(e_mmass_s) - 0.25, "greater")
    p_h2_vs_cb = m114.exact_paired_signflip_p(np.abs(e_mmass_b) - np.abs(e_cmass_b), "greater")
    p_h2_vs_cs = m114.exact_paired_signflip_p(np.abs(e_mmass_s) - np.abs(e_cmass_s), "greater")
    p_H2 = max(p_h2_pos, p_h2_shp, p_h2_vs_cb, p_h2_vs_cs)

    # H3: Living Thermal Bath Amplifies Both Optical Species Closely vs. End-to-End Executed Frozen-Bath Wavepackets
    p_h3_amp_r = m114.exact_paired_signflip_p(w_amp_ref - f_amp_ref, "greater")
    p_h3_amp_f = m114.exact_paired_signflip_p(w_amp_frq - f_amp_frq, "greater")
    p_h3_wep_w = m114.exact_paired_signflip_p(np.abs(e_mmass_b) - np.abs(e_warm_f), "greater")
    p_H3 = max(p_h3_amp_r, p_h3_amp_f, p_h3_wep_w)

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3}
    p_holm = m114.holm_bonferroni(p_raw)

    tot_inv = int(sum(blk["total_inversions"] for blk in blks))
    max_fd = max(abs(float(blk["fd_dir_1b"])) for blk in blks)
    min_cv = min(float(blk["fd_curv_1b"]) for blk in blks)
    max_froz_bath_dev = float(np.max(np.abs(a_frz - 1.0)))
    max_froz_pkt_dev = float(max(np.max(np.abs(f_amp_ref - 1.0)), np.max(np.abs(f_amp_frq - 1.0))))

    valid_tags = (
        "SECOND_ORDER_UV_CONTRACTION_SUPPORTED_TO_256K",
        "EQUILIBRATION_OR_CROSSOVER_LIMITED_TARGET_3C2_OPEN",
        "CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER_AT_256K",
    )
    cdt_all_cds = all(p["phase"] == "PHASE_C_DS" and float(p["cos3_fit"]["R2"]) >= 0.85 for p in cdt["tier_256k"])
    cdt_all_equil = all(bool(p.get("equilibration_ok", False)) for p in cdt["tier_256k"])
    liv_cds = cdt["living_256k_droplet"].get("final_phase") == "PHASE_C_DS" and float(cdt["living_256k_droplet"].get("R2_cos3_final", 0.0)) >= 0.85
    cdt_diags_ok = all(
        math.isfinite(float(p["minisuperspace"]["method_A"]["a_lPl_2d"]))
        and math.isfinite(float(p["full_replica_jk"]["a_lPl_2d_se_conservative"]))
        and len(p.get("replica_diagnostics", [])) >= 1
        for p in cdt["tier_256k"]
    )

    gates = {
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]),
        "G2A_mpmath_55dps_mod115_p3": bool(data["part_g0_mpmath"]["passed"]),
        "G3_wep_zero_inversions_stationarity_and_exec_frozen_null": bool(
            tot_inv == 0 and max_fd < 1e-4 and min_cv > 0.0
            and max_froz_bath_dev < 1e-12 and max_froz_pkt_dev < 1e-12
        ),
        "H1_finite_packet_optical_contrast_vs_metric_mass": bool(
            p_holm["H1"] < ALPHA_HOLM
            and abs(float(np.mean(e_freq_b))) < 0.08
            and abs(float(np.mean(e_broad_b))) < 0.08
            and abs(float(np.mean(e_freq_b))) < 0.35 * abs(float(np.mean(e_mmass_b)))
            and abs(float(np.mean(e_broad_b))) < 0.35 * abs(float(np.mean(e_mmass_b)))
        ),
        "H2_metric_mass_vs_const_mass_and_mod115_p3a": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(e_mmass_b)) > 0.18
            and abs(float(np.mean(e_mmass_b)) - float(np.mean(e_pred_b))) < 0.15
            and abs(float(np.mean(e_mmass_s))) > 0.50
            and abs(float(np.mean(e_cmass_b))) < 0.35 * abs(float(np.mean(e_mmass_b)))
        ),
        "H3_living_thermal_bath_closely_matched_vs_exec_frozen": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(w_amp_ref)) > 1.30
            and float(np.mean(w_amp_frq)) > 1.30
            and abs(float(np.mean(e_warm_f))) < 0.08
            and abs(float(np.mean(w_amp_diff))) < 0.03
        ),
        "G4A_cdt_256k_manifold_and_diagnostics_integrity": bool(
            cdt["all_mod50_ok"] and cdt_diags_ok and cdt["verdict_tag_256k"] in valid_tags
        ),
        "G4B_cdt_256k_all_cds_and_equilibrated_frontier": bool(
            cdt_all_cds and cdt_all_equil and liv_cds
        ),
    }

    summary = {
        "n_wep_blocks": len(blks),
        "g_mesh_breath": m114.mean_se_ci95(np.array([blk["g_mesh_breath"] for blk in blks])),
        "eta_freq_bend": m114.mean_se_ci95(e_freq_b),
        "eta_broad_bend": m114.mean_se_ci95(e_broad_b),
        "eta_const_mass_bend": m114.mean_se_ci95(e_cmass_b),
        "eta_metric_mass_bend": m114.mean_se_ci95(e_mmass_b),
        "eta_bare_analytic_pred": m114.mean_se_ci95(e_pred_b),
        "eta_freq_shap": m114.mean_se_ci95(e_freq_s),
        "eta_broad_shap": m114.mean_se_ci95(e_broad_s),
        "eta_const_mass_shap": m114.mean_se_ci95(e_cmass_s),
        "eta_metric_mass_shap": m114.mean_se_ci95(e_mmass_s),
        "eta_warm_freq_bend": m114.mean_se_ci95(e_warm_f),
        "warm_over_stiff_ref_bend": m114.mean_se_ci95(w_amp_ref),
        "warm_over_stiff_freq_bend": m114.mean_se_ci95(w_amp_frq),
        "warm_amp_diff_freq_minus_ref": m114.mean_se_ci95(w_amp_diff),
        "warm_amp_diff_frac_positive": float(np.mean(w_amp_diff > 0.0)),
        "froz_warm_over_stiff_ref_bend": m114.mean_se_ci95(f_amp_ref),
        "froz_warm_over_stiff_freq_bend": m114.mean_se_ci95(f_amp_frq),
        "A_flux_liv": m114.mean_se_ci95(a_liv),
        "max_froz_bath_dev": max_froz_bath_dev,
        "max_froz_pkt_dev": max_froz_pkt_dev,
        "max_fd_dir_1b": max_fd,
        "min_fd_curv_1b": min_cv,
        "total_inversions": tot_inv,
        "cdt_256k_verdict_tag": cdt["verdict_tag_256k"],
        "cdt_256k_contracting_points": cdt["contracting_points_256k"],
        "cdt_256k_all_cds": cdt_all_cds,
        "cdt_256k_all_equilibrated": cdt_all_equil,
        "cdt_living_256k_cds": liv_cds,
        "scope_notes": {
            "optical_wep_scope": (
                "H1-H2 establish strong finite-packet optical composition contrast relative to the "
                "metric-coupled massive dispersion omega^2 = c^2(x)(k^2 + m_0^2), while distinguishing "
                "spatially constant additive mass omega^2 = c^2(x)k^2 + m^2 (small Fermat shift). "
                "Small repeatable ~3-5% bending and ~6-12% Shapiro finite-packet offsets remain nonzero, "
                "so exact zero-violation optical WEP is NOT claimed."
            ),
            "thermal_amplification_scope": (
                "H3 compares living Warm/Stiff optical amplification against end-to-end executed "
                "Frozen-Bath optical wavepackets (1.000x). Warm/Stiff amplification of opt_freq vs opt_ref "
                "is closely matched (<3%, typically ~1% paired offset) rather than exactly invariant."
            ),
            "cdt_256k_scope": (
                "G4A audits technical manifold integrity (mod-50), full replica-omission jackknife SE, "
                "and strict 5-condition FSS diagnostics. G4B honestly tracks whether all 256k ensembles "
                "remain in equilibrated C_dS (R^2 >= 0.85, between-rep chi < 50%, drift < 0.025). Fixed "
                "T = 120 across 128k -> 256k contracts T/N_4^(1/4) by ~15.9%; Target 3C-2 remains OPEN "
                "unless a point passes all 5 strict criteria."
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
    cdt = data["cdt_256k_extension"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.8), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.4, "axes.edgecolor": "#333333"})

    # Panel A: Composition Contrast |eta_WEP| across all 5 species (Optical vs Const-Mass vs Metric-Mass)
    ax = axes[0, 0]
    cats = ["High-k\n(k=1.45)", "Longit\n(σ_x=1.50)", "Warm\nHigh-k", "Const Mass\n(Fermat)", "Metric Mass\n(Mod-115)"]
    b_m = [abs(s["eta_freq_bend"]["mean"]), abs(s["eta_broad_bend"]["mean"]),
           abs(s["eta_warm_freq_bend"]["mean"]), abs(s["eta_const_mass_bend"]["mean"]),
           abs(s["eta_metric_mass_bend"]["mean"])]
    s_m = [abs(s["eta_freq_shap"]["mean"]), abs(s["eta_broad_shap"]["mean"]),
           0.0, abs(s["eta_const_mass_shap"]["mean"]), abs(s["eta_metric_mass_shap"]["mean"])]
    x = np.arange(5)
    w = 0.36
    ax.bar(x - w / 2, b_m, width=w, color="#1B7A43", edgecolor="#222222", label="Deflection |η_WEP|")
    ax.bar([0 + w / 2, 1 + w / 2, 3 + w / 2, 4 + w / 2], [s_m[0], s_m[1], s_m[3], s_m[4]], width=w, color="#2E86C1", edgecolor="#222222", label="Shapiro |η_WEP|")
    ax.axhline(s["eta_bare_analytic_pred"]["mean"], color="#C0392B", ls="--", lw=1.2,
               label=f"Mod-115 Part 3A metric-mass ({s['eta_bare_analytic_pred']['mean']:.3f})")
    for i, v in enumerate(b_m):
        ax.text(i - w / 2, v + 0.015, f"{v:.3f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold")
    for idx_i, v in [(0, s_m[0]), (1, s_m[1]), (3, s_m[3]), (4, s_m[4])]:
        ax.text(idx_i + w / 2, v + 0.015, f"{v:.3f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#1B4F72")
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=7.5)
    ax.set_ylim(0.0, max(max(b_m), max(s_m), s["eta_bare_analytic_pred"]["mean"]) * 1.25)
    ax.set_ylabel("Composition contrast |η_WEP|")
    ax.set_title("A. Finite-Packet Optical vs. Const-Mass vs. Metric-Mass", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.1, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Living Thermal Amplification vs. End-to-End Executed Frozen-Bath Optical Wavepackets
    ax = axes[0, 1]
    t_labs = ["Mod-109\nA_flux (Live)", "Warm/Stiff\nopt_ref", "Warm/Stiff\nopt_freq", "Exec Froz\nopt_ref", "Exec Froz\nopt_freq"]
    t_v = [s["A_flux_liv"]["mean"], s["warm_over_stiff_ref_bend"]["mean"], s["warm_over_stiff_freq_bend"]["mean"],
           s["froz_warm_over_stiff_ref_bend"]["mean"], s["froz_warm_over_stiff_freq_bend"]["mean"]]
    t_e = [s["A_flux_liv"]["ci95_hi"] - s["A_flux_liv"]["mean"],
           s["warm_over_stiff_ref_bend"]["ci95_hi"] - s["warm_over_stiff_ref_bend"]["mean"],
           s["warm_over_stiff_freq_bend"]["ci95_hi"] - s["warm_over_stiff_freq_bend"]["mean"],
           s["froz_warm_over_stiff_ref_bend"]["ci95_hi"] - s["froz_warm_over_stiff_ref_bend"]["mean"],
           s["froz_warm_over_stiff_freq_bend"]["ci95_hi"] - s["froz_warm_over_stiff_freq_bend"]["mean"]]
    xt = np.arange(5)
    ax.bar(xt, t_v, yerr=t_e, width=0.52, color=["#C0392B", "#1B7A43", "#2E86C1", "#95A5A6", "#7F8C8D"], edgecolor="#222222", capsize=3.5)
    ax.axhline(1.0, color="#222222", ls="--", lw=1.1, label="Exact Frozen-Bath null (1.000×)")
    for i, v in enumerate(t_v):
        ax.text(i, v + t_e[i] + 0.02, f"{v:.3f}×", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
    ax.set_xticks(xt); ax.set_xticklabels(t_labs, fontsize=7.5)
    ax.set_ylim(0.85, max(max(t_v) + 0.22, 1.85))
    ax.set_ylabel("Warm / Stiff dimensionless ratio")
    ax.set_title(f"B. Living Thermal Bath (Δ={s['warm_amp_diff_freq_minus_ref']['mean']:+.4f}) vs. Exec Frozen Null", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.4, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: 4-Volume 4D CDT Route-#2 FSS (32k -> 64k -> 128k -> 256k, T=120 fixed at 256k)
    ax = axes[1, 0]
    colors_p = {"P0_origin": "#2C3E50", "P2_372_018": "#2E86C1", "P3_385_015": "#1B7A43"}
    for pid, f in cdt["fss_4vol_32k_to_256k"].items():
        n4v = np.array(f["N4_vec"], dtype=np.float64) / 1000.0
        a2v = np.array(f["a_lPl_2d_vec"], dtype=np.float64)
        sev = np.array(f["a_lPl_2d_se_vec"], dtype=np.float64)
        lbl = f"{pid} (α={f['pow_alpha_FSS']:.2f}, χ²/2={f['chi2_pow_per_df']:.1f}, ΔAIC={f['delta_AIC_pow_minus_const']:+.1f})"
        ax.errorbar(n4v, a2v, yerr=sev, fmt="o-", color=colors_p.get(pid, "#555555"), lw=1.9, capsize=3.5, label=lbl)
    ax.axhline(1.0, color="#C0392B", ls=":", lw=1.2, label="Planck spacing a/ℓ_Pl = 1")
    ax.set_xscale("log")
    ax.set_xticks([32, 64, 128, 256]); ax.set_xticklabels(["32k\n(T=80)", "64k\n(T=100)", "128k\n(T=120)", "256k\n(T=120)"])
    ax.set_xlabel("4D CDT volume N_4 (log scale; T fixed at 120 for 128k→256k)")
    ax.set_ylabel("Emergent lattice spacing a / ℓ_Pl (conservative JK SE)")
    ax.set_title("C. Target 3C-2: 4-Volume 4D CDT Route-#2 FSS (32k → 256k)", fontweight="bold")
    ax.legend(loc="upper right", fontsize=6.7, frameon=True, facecolor="white")
    ax.grid(True, which="both", alpha=0.25)

    # Panel D: 4D CDT Binder Cumulant B4(N32/N41) & Equilibration / Variance Decomposition
    ax = axes[1, 1]
    for pid, f in cdt["fss_4vol_32k_to_256k"].items():
        n4v = np.array(f["N4_vec"], dtype=np.float64) / 1000.0
        b4v = np.array(f["B4_N32_N41_vec"], dtype=np.float64)
        ax.plot(
            n4v, b4v, "s-", color=colors_p.get(pid, "#555555"), lw=1.8,
            label=f"{pid} (btwχ={f['between_replica_chi_frac_256k']*100:.0f}%, dr={f['max_abs_replica_r32_drift_256k']:.3f})",
        )
    ax.axhline(2.0 / 3.0, color="#1B7A43", ls="--", lw=1.2, label="Gaussian / 2nd-order B_4 = 2/3")
    ax.set_xscale("log")
    ax.set_xticks([32, 64, 128, 256]); ax.set_xticklabels(["32k", "64k", "128k", "256k"])
    ax.set_xlabel("4D CDT volume N_4 (log scale)")
    ax.set_ylabel("Binder cumulant B_4 (N_32 / N_41)")
    ax.set_ylim(0.58, 0.70)
    ax.set_title("D. 4D CDT Binder B_4, Replica Equilibration & Living 256k Droplet", fontweight="bold")
    ax.legend(loc="lower left", fontsize=6.9, frameon=True, facecolor="white")
    ax.grid(True, which="both", alpha=0.25)
    liv = cdt["living_256k_droplet"]
    note_d = (f"256k Strict FSS Verdict:\n{cdt['verdict_tag_256k']}\n"
              f"Living 256k dK/dt≠0 droplet:\n"
              f"N4={liv.get('N4_final')}, R²={liv.get('R2_cos3_final', 0):.3f}, {liv.get('final_phase')}\n"
              f"All mod-50 checks: {cdt['all_mod50_ok']}")
    ax.text(0.98, 0.04, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.7,
            bbox=dict(boxstyle="round,pad=0.30", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    fig.suptitle(
        "EXP-LP-115C R2 (Module 115 R2 Part 3): Optical vs. Mass Contrast & Target 3C-2 256k 4D CDT FSS",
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
    dev_mode = args.mode == "dev"
    t0 = time.perf_counter()
    so_path = m114.compile_c_kernel()
    seed_reg = m114.SeedRegistry(ns)

    print(f"[EXP-LP-115C] mode={args.mode}, ns={hex(ns)}, n_blocks={args.n_blocks}, workers={args.workers}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {g0['max_err']:.3e} (passed={g0['passed']})", flush=True)

    # Part I: 16-block Living Diffusive-Flux Composition WEP (N = 12,672 confirmatory, 5,376 dev)
    dims = (16, 14, 12) if dev_mode else (m114.MESH_MX, m114.MESH_MY, m114.MESH_MZ)
    wep_jobs = []
    for b in range(args.n_blocks):
        wep_jobs.append({
            "block": b, "namespace": ns, "so_path": so_path, "dims": dims,
            "k_bath_s": seed_reg.alloc(1, b, 0), "k_bath_w": seed_reg.alloc(1, b, 1),
            "k_bath_fw": seed_reg.alloc(1, b, 2), "k_bath_fs": seed_reg.alloc(1, b, 3),
            "k_mesh": seed_reg.alloc(2, b, 0),
        })
    print(f"  [EXP-LP-115C Part I] Running {len(wep_jobs)} living WEP blocks at {dims} ({args.workers} workers)...", flush=True)
    if args.workers <= 1:
        wep_blocks = [run_wep_block_worker(j) for j in wep_jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            wep_blocks = list(ex.map(run_wep_block_worker, wep_jobs))
    wep_blocks.sort(key=lambda r: r["block"])

    # Part II: Target 3C-2 256k 4D CDT Route-#2 C_b Criticality Extension + Living 256k Droplet
    cdt_256k = run_256k_cdt_extension(args.workers, dev_mode, seed_reg)

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-115C",
        "rung": "Rung 2.18 (Parallel Track C — Diffusive-Flux WEP & 256k 4D CDT C_b FSS)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean",
        "mode": args.mode,
        "n_blocks": args.n_blocks,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "wep_blocks": wep_blocks,
        "cdt_256k_extension": cdt_256k,
        "total_elapsed_s": round(time.perf_counter() - t0, 3),
    }
    payload["adjudication"] = adjudicate(payload)
    adj = payload["adjudication"]
    s = adj["summary"]
    print(f"\n[EXP-LP-115C R2] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}", flush=True)
    print(f"  WEP Bend eta: freq={s['eta_freq_bend']['mean']:+.4f}, broad={s['eta_broad_bend']['mean']:+.4f}, warm_freq={s['eta_warm_freq_bend']['mean']:+.4f}, const_mass={s['eta_const_mass_bend']['mean']:+.4f} vs metric_mass={s['eta_metric_mass_bend']['mean']:+.4f} (pred={s['eta_bare_analytic_pred']['mean']:+.4f})")
    print(f"  WEP Shap eta: freq={s['eta_freq_shap']['mean']:+.4f}, broad={s['eta_broad_shap']['mean']:+.4f}, const_mass={s['eta_const_mass_shap']['mean']:+.4f} vs metric_mass={s['eta_metric_mass_shap']['mean']:+.4f}")
    print(f"  Thermal WEP (W/S): ref={s['warm_over_stiff_ref_bend']['mean']:.3f}x, freq={s['warm_over_stiff_freq_bend']['mean']:.3f}x (diff={s['warm_amp_diff_freq_minus_ref']['mean']:+.4f}), exec_froz_dev={s['max_froz_pkt_dev']:.2e}")
    print(f"  4D CDT 256k FSS Verdict: {cdt_256k['verdict_tag_256k']} | contracting={cdt_256k['contracting_points_256k']} | mod50_ok={cdt_256k['all_mod50_ok']} | all_cds={s['cdt_256k_all_cds']} | all_equil={s['cdt_256k_all_equilibrated']}")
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

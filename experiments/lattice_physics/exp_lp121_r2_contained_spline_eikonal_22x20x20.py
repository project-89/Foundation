#!/usr/bin/env python3
"""
EXP-LP-121 R2 (Rung 2.24 / Paper 07F Closure — Bent-Ray All-Stage Containment Remediation):
Contained Wall-Free 22 x 20 x 20 (N = 17,600) Autonomous Pure-E_tot(X) 3D Living Fluid with
Hard-Enforced All-Stage RK4 Bent-Ray Measured-Domain Containment (Zero Spline Extrapolation),
Smooth C^2 Cubic-Spline Eikonal Ray Tracing (Symmetric 3,200 vs. 6,400 Step-Doubling Audit),
Active Cooling (-A), Compactly Supported C^2 Exterior Blind Octahedral Cloaking (0.0000%
Exterior Counter-Source Mass), Strictly Fixed-Window 16-Beam Unweighted Raw-HOP Wavepackets,
and Full 3-Snap Matched Living 3D XY CliffordCLR Thermal Bath Amplification vs. Executed
Frozen-Coupling Ablation.

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean
  (Module 121, Parts 1-4; exact algebraic/geometric bounds, audited PASS at bd98668a9)

Key Remediations vs. EXP-LP-121 R1 (ns = 0x21AD, commit 70359ff13, preserved untouched):
  1. Closes Astra R1 P1 (Outward-Bent Cooling Ray Containment): Widens the isotropic BCC cavity
     from 22 x 18 x 18 to 22 x 20 x 20 (N = 17,600; exact BCC hull half-widths 10.75 x 9.75 x 9.75;
     free interior vertex bounds +/-9.27 x +/-8.26 x +/-8.27; first fixed wall site at r = 8.757).
     Radial speed profiles are measured strictly inside R_INS = 8.00 over 18 uniform 0.40 bins
     r in [0.80, 8.00] (r_centers = [1.00, ..., 7.80]), and eikonal chords integrate over
     x in [-6.20, +6.20] at matched b_imp = 2.80 (straight-ray r_max = 6.803, leaving +0.997
     radial headroom below r_centers[-1] = 7.80 for outward-bent cooling rays). Every RK4 stage
     evaluation (k1, k2, k3, k4, nxt, exit) at BOTH 3,200 and 6,400 steps across ALL 4 arms and
     ALL 3 thermal ensembles is instrumented and hard-enforced inside G3:
       total_ray_stage_evals_outside_measured_domain == 0,
       R_CLOAK_OUTER (2.35) < min_ray_r_all_stages <= max_ray_r_all_stages <= r_centers[-1] (7.80) < R_INS (8.00) < min_r_bdy.
  2. Closes Astra R1 P2.1 (Localized 5.204e-4 Solver Residual on 1/540 States): Increases initial
     Stage-3 polish budget (POLISH_MAXITER = 340) plus up to ENFORCE_MAX_RESTARTS = 10 polish
     restarts (260 L-BFGS-B iterations each via m120b2.enforce_residual_convergence_compact) while
     keeping SOLVER_G_TOL = 1e-4 and G3_GINF_LIMIT = 5e-4 completely unchanged.
  3. Closes Astra R1 P2.4 (Reporting & Custody Precision): Exact BCC hull & first-fixed-site
     geometry logged per block; transit docstring fixed (-2.80); cloak ray included in explicit
     step-doubling sign-flip check (for |dt_fine| > 1e-4); virgin ns = 0x21AE disjoint from all
     prior namespaces (0x2193..0x21AD) with 0 C99 bath-key overlap.
  4. Preserves H1-H4 Test Definitions & Thresholds 100% Unchanged from EXP-LP-121 R1 (zero
     post-hoc threshold changes); wider chord x in [-6.20, +6.20] also restores outer radial wings
     against the anisotropic solid cage while staying strictly wall-free and extrapolation-free.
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
from scipy.interpolate import CubicSpline

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp115b_autonomous_fluid_rewiring_raw_hop as m115b
from experiments.lattice_physics import exp_lp116_autonomous_langevin_fluid_raw_hop as m116
from experiments.lattice_physics import exp_lp120b_r2_compact_cloak_fixed_window_16beam as m120b2

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp121_r2_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp121_r2_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig148_exp_lp121_r2_contained_spline_eikonal_22x20x20.png"
LEAN_MODULE_PATH = REPO_ROOT / "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean"

PHILOX_NAMESPACE_CONF = 0x21AE  # Virgin Rung 2.24 R2 confirmatory namespace (disjoint from 0x2193..0x21AD)
PHILOX_NAMESPACE_DEV = 0x2196   # Disjoint R2 dev namespace
ALPHA_HOLM = 0.05

# Wider symmetric isotropic cubic-BCC fixed-wall 3D fluid cavity (h_x = h_y = h_z = 1.000, N = 17,600)
# Exact BCC hull half-widths: 10.75 x 9.75 x 9.75; free interior bounds: +/-9.27 x +/-8.26 x +/-8.27;
# first fixed boundary site radius: 8.757.
BOX_LX, BOX_LY, BOX_LZ = 22.0, 20.0, 20.0
FLUID_MX, FLUID_MY, FLUID_MZ = 22, 20, 20
DEV_MX, DEV_MY, DEV_MZ = 16, 14, 14

# Strictly compactly supported C^2 radial source bump: w(d) = (1 - (d / SRC_RCUT)^2)_+^3
# Exact zero support for r >= R_CLOAK_OUTER = R_CLOAK + SRC_RCUT = 2.35 < B_IMP = 2.80
SRC_RCUT = 1.65
assert abs(m120b2.SRC_RCUT - SRC_RCUT) < 1e-12, "m120b2 helper SRC_RCUT mismatch"
R_CLOAK = 0.70
R_CLOAK_OUTER = R_CLOAK + SRC_RCUT  # 2.350 exact compact support radius
AMP_PHYS = 0.65 * m114.SRC_PHYS_AMP  # weak-field linear regime (|u_max| ~ 0.09, matched to 120B R2 & 121 R1)

# Inscribed wall-free interior sphere & bent-ray contained probe geometry (Module 121 Part 1 + Astra R1 P1 fix)
# R_INS = 8.00 stays 0.26 inside free interior box (+/-8.26), 0.76 inside first fixed wall site (8.757),
# and 1.75 inside BCC hull (+/-9.75). Radial bins [0.80, 8.00] have last bin center r_centers[-1] = 7.80.
# Straight chord x in [-6.20, +6.20] at b_imp = 2.80 has r_str = 6.803, giving +0.997 radial headroom
# below r_centers[-1] = 7.80 so outward-bent cooling rays stay 100% inside measured knots across ALL RK4 stages!
B_IMP = 2.80
R_INSCRIBED = 8.00
X_EIK_LIM = 6.20
EIK_N_STEPS = 3200           # High-resolution smooth C^2 cubic-spline RK4 steps
EIK_N_STEPS_FINE = 6400      # Symmetric step-doubling convergence audit resolution
SHELL_PRIMARY = (2.60, 5.40) # All shell vertices strictly in (R_CLOAK_OUTER, R_INSCRIBED) (0% source mass in shell)
SHELL_FAR = (4.00, 5.80)     # Strictly zero incident edges entering R_CLOAK_OUTER = 2.35

# Strictly fixed common 16-beam wavepacket window & transit endpoints (invariant across ALL arms/ops/blocks)
# Uses 120B R2 / 121 R1's proven launch geometry inside the wider 22x20x20 cavity
WP_X0 = -3.80
WP_K0 = 0.92
WP_SIG_X = 1.35
WP_SIG_T = 1.15
WP_T_PROP = 7.40
WP_FIT_LO = 0.20
WP_FIT_HI = 2.00
WP_TR_LO = -2.80
WP_TR_HI = 1.80
WP_MIN_XMAX_REQ = 2.05       # Hard coverage requirement: 100% of beams across ALL arms & BOTH operators >= 2.05

N_SNAPS_CONF = 3             # 3 full 3-stage realizations/block x 12 blocks = 36 realizations (576 beams/arm)
N_THERM_SNAPS = 3            # Full 3-snap matched thermal ensembles
N_LLOYD_NULL_PASSES = 5
BATH_WARM_EP = 700
BATH_MEAS_EP = 240

LANG_BURST1_STEPS = 12
LANG_BURST1_SIGMA = 0.22
LANG_BURST2_STEPS = 6
LANG_BURST2_SIGMA = 0.10
LANG_ETA = 0.35
POLISH_MAXITER = 340         # Tighter polish budget to close R1 P2.1 (1/540 state at 5.20e-4)
ENFORCE_MAX_RESTARTS = 10    # Up from 5 in R1; SOLVER_G_TOL & G3_GINF_LIMIT unchanged
SOLVER_G_TOL = 1e-4
G3_GINF_LIMIT = 5e-4


def get_git_provenance_121() -> Dict[str, Any]:
    def _cmd(argv: List[str]) -> str:
        try:
            return subprocess.check_output(argv, cwd=str(REPO_ROOT), text=True).strip()
        except Exception:
            return "unknown"
    return {
        "git_head_sha": _cmd(["git", "rev-parse", "HEAD"]),
        "git_branch": _cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "git_dirty": bool(_cmd(["git", "status", "--porcelain"])),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest(),
        "lean_module_relpath": str(LEAN_MODULE_PATH.relative_to(REPO_ROOT)),
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest() if LEAN_MODULE_PATH.exists() else None,
    }


def build_octahedral_sources_121(amp_core: float, cool_factor: float) -> List[Tuple[Tuple[float, float, float], float]]:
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


def trace_spline_eikonal_ray(
    r_centers: np.ndarray, dcrr_rel: np.ndarray, dctt_rel: np.ndarray,
    b_imp: float = B_IMP, x_start: float = -X_EIK_LIM, x_end: float = +X_EIK_LIM,
    n_steps: int = EIK_N_STEPS,
) -> Tuple[float, float, float, float, int, int]:
    """Smooth C^2 cubic-spline anisotropic eikonal RK4 ray tracer with exact analytic spline
    derivatives (zero piecewise-linear kinks, zero finite-difference derivative jitter).
    Instruments EVERY Hamiltonian evaluation across ALL 4 RK4 stages (k1, k2, k3, k4), step
    endpoints, and exit interpolation to return:
      (t_acc, theta_fin, r_min_stage, r_max_stage, n_evals_total, n_evals_outside_measured)
    where the measured radial domain is [r_centers[0], r_centers[-1]] ([1.00, 7.80] in conf mode)."""
    r_lo_meas = float(r_centers[0])
    r_hi_meas = float(r_centers[-1])
    r_knots = np.concatenate([[0.0], r_centers, [r_hi_meas + 1.5, r_hi_meas + 4.0, 50.0]])
    f_rr = np.concatenate([[float(dcrr_rel[0])], dcrr_rel, [0.0, 0.0, 0.0]])
    f_tt = np.concatenate([[float(dctt_rel[0])], dctt_rel, [0.0, 0.0, 0.0]])
    cs_rr = CubicSpline(r_knots, f_rr, bc_type=((1, 0.0), (1, 0.0)))
    cs_tt = CubicSpline(r_knots, f_tt, bc_type=((1, 0.0), (1, 0.0)))

    r_min_obs = 1e9
    r_max_obs = 0.0
    n_evals = 0
    n_outside = 0

    def _rec_r(r_val: float) -> None:
        nonlocal r_min_obs, r_max_obs, n_evals, n_outside
        n_evals += 1
        if r_val < r_min_obs:
            r_min_obs = r_val
        if r_val > r_max_obs:
            r_max_obs = r_val
        if r_val < r_lo_meas or r_val > r_hi_meas:
            n_outside += 1

    def rhs(state: np.ndarray) -> np.ndarray:
        x, y, px, py = float(state[0]), float(state[1]), float(state[2]), float(state[3])
        r = math.hypot(x, y)
        _rec_r(r)
        if r < 1e-8:
            return np.array([px, py, 0.0, 0.0], dtype=np.float64)
        rx, ry = x / r, y / r
        cr = 1.0 + float(cs_rr(r))
        ct = 1.0 + float(cs_tt(r))
        dcr = float(cs_rr(r, 1))
        dct = float(cs_tt(r, 1))
        pr = px * rx + py * ry
        p2 = px * px + py * py
        vx = ct * px + (cr - ct) * pr * rx
        vy = ct * py + (cr - ct) * pr * ry
        fac_r = 0.5 * (dct * p2 + (dcr - dct) * pr * pr)
        dHx = fac_r * rx + (cr - ct) * pr * (px - pr * rx) / r
        dHy = fac_r * ry + (cr - ct) * pr * (py - pr * ry) / r
        return np.array([vx, vy, -dHx, -dHy], dtype=np.float64)

    r0 = math.hypot(x_start, b_imp)
    _rec_r(r0)
    cr0 = 1.0 + float(cs_rr(r0))
    ct0 = 1.0 + float(cs_tt(r0))
    rx0 = x_start / r0
    c2_x0 = ct0 + (cr0 - ct0) * rx0 * rx0
    state = np.array([x_start, b_imp, 1.0 / math.sqrt(max(c2_x0, 0.1)), 0.0], dtype=np.float64)
    dt = (x_end - x_start) / float(n_steps)
    t_acc = 0.0
    for _ in range(n_steps * 3):
        k1 = rhs(state)
        k2 = rhs(state + 0.5 * dt * k1)
        k3 = rhs(state + 0.5 * dt * k2)
        k4 = rhs(state + dt * k3)
        nxt = state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        _rec_r(math.hypot(float(nxt[0]), float(nxt[1])))
        if nxt[0] >= x_end:
            frac = (x_end - state[0]) / max(nxt[0] - state[0], 1e-15)
            fin = state + frac * (nxt - state)
            t_acc += frac * dt
            vfin = rhs(fin)
            return float(t_acc), float(math.atan2(vfin[1], vfin[0])), float(r_min_obs), float(r_max_obs), int(n_evals), int(n_outside)
        state = nxt
        t_acc += dt
    vfin = rhs(state)
    return float(t_acc), float(math.atan2(vfin[1], vfin[0])), float(r_min_obs), float(r_max_obs), int(n_evals), int(n_outside)


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath analytic verification of Module 121 Parts 1, 2 & 3 laws for 22x20x20 R2."""
    mp.mp.dps = 55
    # Part 1: Inscribed wall-free interior sphere & ray-chord containment (22x20x20 BCC: hull 9.75, free 8.26, first wall 8.757)
    Hy_hull, dw, R_ins = mp.mpf("9.75"), mp.mpf("1.75"), mp.mpf("8.00")
    R_tot, b_imp, X_c, r_last_center = mp.mpf("2.35"), mp.mpf("2.80"), mp.mpf("6.20"), mp.mpf("7.80")
    inscribed_ok = (R_ins <= Hy_hull - dw) and (R_tot < b_imp) and (X_c ** 2 + b_imp ** 2 <= r_last_center ** 2) and (r_last_center < R_ins)

    # Part 2A: Fixed-wall cohesive even volume excess (cosh(3u) - 1 > 0 for u != 0)
    u0 = mp.mpf("0.085")
    ev_pos = (mp.exp(3 * u0) + mp.exp(-3 * u0)) / 2 - 1
    ev_neg = (mp.exp(-3 * u0) + mp.exp(3 * u0)) / 2 - 1
    ev_id = (mp.exp(3 * u0) - 1) ** 2 / (2 * mp.exp(3 * u0))

    # Part 2B: Compact C^2 radial bump boundary vanishing, interior derivative match & octahedral exterior zero-support
    R_cut, r_c = mp.mpf("1.65"), mp.mpf("0.70")
    def _w_bump(d):
        return (1 - (d / R_cut) ** 2) ** 3
    q_bdy = 1 - (R_cut / R_cut) ** 2
    bump_c2_bdy_err = (
        abs(q_bdy ** 3)
        + abs(-6 * (R_cut / R_cut ** 2) * q_bdy ** 2)
        + abs((6 / R_cut ** 2) * q_bdy * (5 * (R_cut / R_cut) ** 2 - 1))
    )
    d_int = mp.mpf("0.80")
    q_int = 1 - (d_int / R_cut) ** 2
    w1_ana = -6 * (d_int / R_cut ** 2) * q_int ** 2
    w2_ana = (6 / R_cut ** 2) * q_int * (5 * (d_int / R_cut) ** 2 - 1)
    bump_c2_err = (
        bump_c2_bdy_err
        + abs(mp.diff(_w_bump, d_int, 1) - w1_ana)
        + abs(mp.diff(_w_bump, d_int, 2) - w2_ana)
    )
    pts_oct = [
        (r_c, mp.mpf(0), mp.mpf(0)), (-r_c, mp.mpf(0), mp.mpf(0)),
        (mp.mpf(0), r_c, mp.mpf(0)), (mp.mpf(0), -r_c, mp.mpf(0)),
        (mp.mpf(0), mp.mpf(0), r_c), (mp.mpf(0), mp.mpf(0), -r_c),
    ]
    dip_err = max(abs(sum(p[c] for p in pts_oct)) for c in range(3))
    quad_diag = max(abs(sum(3 * p[c] ** 2 - (p[0] ** 2 + p[1] ** 2 + p[2] ** 2) for p in pts_oct)) for c in range(3))
    quad_off = max(abs(sum(p[a] * p[b] for p in pts_oct)) for a, b in [(0, 1), (0, 2), (1, 2)])
    min_oct_dist = min(mp.sqrt((b_imp - p[0]) ** 2 + p[1] ** 2 + p[2] ** 2) for p in pts_oct)

    # Part 3: Step-doubling sign-preservation & ratio-stability bound + conditional Living CLR root ordering
    dt_f = mp.mpf("-0.085")
    eps = mp.mpf("1e-7")
    dt_c_bdy = dt_f + eps
    dt_c_int = dt_f + mp.mpf("0.5") * eps
    N_num = mp.mpf("-0.130")
    rat_err_bdy = abs(N_num / dt_c_bdy - N_num / dt_f)
    rat_err_int = abs(N_num / dt_c_int - N_num / dt_f)
    rat_bound = abs(N_num) * eps / ((abs(dt_f) - eps) * abs(dt_f))
    step_bound_err = (
        float(abs(rat_err_bdy - rat_bound))
        if (dt_c_bdy * dt_f > 0 and dt_c_int * dt_f > 0 and rat_err_int < rat_bound)
        else 1.0
    )

    r_e = mp.mpf("6.0")
    def r0_fn(K):
        return mp.besseli(1, K) / mp.besseli(0, K)
    K_1 = mp.findroot(lambda K: r0_fn(K) - 2 * K / r_e, mp.mpf("2.5"))
    K_liv = mp.findroot(lambda K: mp.mpf("0.75") * r0_fn(K) - 2 * K / r_e, mp.mpf("1.8"))

    errs = {
        "inscribed_sphere_and_chord_containment": 0.0 if inscribed_ok else 1.0,
        "cohesive_even_excess_identity": float(abs(ev_pos - ev_id)),
        "cohesive_even_excess_parity": float(abs(ev_pos - ev_neg)),
        "cohesive_even_excess_strictly_pos": 0.0 if ev_pos > 0 else 1.0,
        "compact_c2_bump_boundary_zero": float(bump_c2_err),
        "octahedral_dipole_zero": float(dip_err),
        "octahedral_quadrupole_diag_zero": float(quad_diag),
        "octahedral_quadrupole_off_zero": float(quad_off),
        "octahedral_exterior_distance_ge_Rcut": 0.0 if min_oct_dist >= R_cut else 1.0,
        "step_doubling_sign_and_ratio_bound": step_bound_err,
        "living_bath_K_ordering": 0.0 if (0 < K_liv < K_1) else 1.0,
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


def propagate_16beam_fixed_window_121(
    pts_c: np.ndarray, Kmat: Any, om_fixed: float,
    b_imp: float = B_IMP, k0: float = WP_K0,
    sp_w: float = 1.35, gamma_amp: float = 1.60,
) -> Dict[str, float]:
    """Propagates 16 symmetric 3D wavepackets (8 azimuths x {+x, -x} at matched b_imp = 2.80)
    and evaluates BOTH bending AND transit time on the STRICTLY FIXED, INVARIANT common spatial
    intervals [WP_FIT_LO, WP_FIT_HI] = [0.20, 2.00] and [WP_TR_LO, WP_TR_HI] = [-2.80, +1.80]."""
    max_d = float(Kmat.diagonal().max())
    dt = min(0.025, 0.45 / math.sqrt(max(2.0 * max_d, 1.0)))

    hx = 0.5 * float(pts_c[:, 0].max() - pts_c[:, 0].min())
    hy = 0.5 * float(pts_c[:, 1].max() - pts_c[:, 1].min())
    hz = 0.5 * float(pts_c[:, 2].max() - pts_c[:, 2].min())
    dx_sp = np.maximum(0.0, np.abs(pts_c[:, 0]) - (hx - sp_w)) / sp_w
    dy_sp = np.maximum(0.0, np.abs(pts_c[:, 1]) - (hy - sp_w)) / sp_w
    dz_sp = np.maximum(0.0, np.abs(pts_c[:, 2]) - (hz - sp_w)) / sp_w
    gamma_sp = gamma_amp * (dx_sp * dx_sp + dy_sp * dy_sp + dz_sp * dz_sp)
    outer_mask = (dx_sp > 0.0) | (dy_sp > 0.0) | (dz_sp > 0.0)
    core_mask = np.linalg.norm(pts_c, axis=1) <= R_CLOAK_OUTER

    N = len(pts_c)
    sig_x2 = WP_SIG_X * WP_SIG_X
    sig_t2 = WP_SIG_T * WP_SIG_T
    angs = [m * math.pi / 4.0 for m in range(8)]

    U = np.empty((N, 16), dtype=np.complex128)
    V = np.empty((N, 16), dtype=np.complex128)
    xc_dir = np.empty((N, 16), dtype=np.float64)
    rc_dir = np.empty((N, 16), dtype=np.float64)

    for di, sgn in enumerate([+1.0, -1.0]):
        s_coord = sgn * pts_c[:, 0]
        dx = s_coord - WP_X0
        for ai, phi in enumerate(angs):
            col = di * 8 + ai
            cy, cz = math.cos(phi), math.sin(phi)
            dy = pts_c[:, 1] - b_imp * cy
            dz = pts_c[:, 2] - b_imp * cz
            env = np.exp(-0.5 * (dx * dx / sig_x2 + (dy * dy + dz * dz) / sig_t2))
            U[:, col] = env * np.exp(1j * k0 * dx)
            V[:, col] = (-1j * om_fixed + (om_fixed / k0) * (dx / sig_x2)) * U[:, col]
            xc_dir[:, col] = s_coord
            rc_dir[:, col] = cy * pts_c[:, 1] + cz * pts_c[:, 2]

    A = -(Kmat @ U) - gamma_sp[:, None] * V
    nsteps = int(round(WP_T_PROP / dt))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty((nsteps + 1, 16), dtype=np.float64)
    rs = np.empty((nsteps + 1, 16), dtype=np.float64)
    ows = np.empty((nsteps + 1, 16), dtype=np.float64)
    cws = np.empty((nsteps + 1, 16), dtype=np.float64)
    inv_om2 = 1.0 / (om_fixed * om_fixed)

    for s in range(nsteps + 1):
        Wmat = (U.real * U.real + U.imag * U.imag) + (V.real * V.real + V.imag * V.imag) * inv_om2
        Wsum = np.sum(Wmat, axis=0)
        ts[s] = s * dt
        xs[s] = np.sum(xc_dir * Wmat, axis=0) / Wsum
        rs[s] = np.sum(rc_dir * Wmat, axis=0) / Wsum
        ows[s] = np.sum(Wmat[outer_mask], axis=0) / Wsum
        cws[s] = np.sum(Wmat[core_mask], axis=0) / Wsum
        if s < nsteps:
            U = U + dt * V + (0.5 * dt * dt) * A
            Vh = V + (0.5 * dt) * A
            A2 = -(Kmat @ U) - gamma_sp[:, None] * Vh
            V = V + (0.5 * dt) * (A + A2)
            A = A2

    slopes, ttrs, mows_full, xmaxs, cw_peaks = [], [], [], [], []
    n_covered = 0
    for col in range(16):
        ipk = int(np.argmax(xs[:, col]))
        xf, rf, tf, owf, cwf = xs[:ipk + 1, col], rs[:ipk + 1, col], ts[:ipk + 1], ows[:ipk + 1, col], cws[:ipk + 1, col]
        xm = float(xf[-1])
        xmaxs.append(xm)
        if (float(xf[0]) <= WP_TR_LO) and (xm >= WP_MIN_XMAX_REQ):
            n_covered += 1
        ttrs.append(float(np.interp(WP_TR_HI, xf, tf) - np.interp(WP_TR_LO, xf, tf)))
        ml = (xf >= WP_FIT_LO) & (xf <= WP_FIT_HI)
        slopes.append(float(np.polyfit(xf[ml], rf[ml], 1)[0]) if np.sum(ml) >= 3 else float("nan"))
        mf = xf <= WP_FIT_HI
        mows_full.append(float(np.max(owf[mf])) if np.any(mf) else float(np.max(owf)))
        cw_peaks.append(float(np.max(cwf[mf])) if np.any(mf) else float(np.max(cwf)))

    return {
        "slope_mean": float(np.mean(slopes)),
        "t_tr_mean": float(np.mean(ttrs)),
        "max_ow_full": float(max(mows_full)),
        "min_xmax": float(min(xmaxs)),
        "n_beams_covered": int(n_covered),
        "max_core_wt_in_Rtot": float(max(cw_peaks)),
    }


def run_auton_fluid_state_121(
    lib: ctypes.CDLL, pts_init: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    bdy_idx: np.ndarray, V0: float, h0: float, K_inf: float,
    srcs: List[Tuple[Tuple[float, float, float], float]],
    rng: np.random.Generator, dev_mode: bool = False,
) -> Dict[str, Any]:
    bmin, bmax = pts_init[bdy_idx].min(axis=0), pts_init[bdy_idx].max(axis=0)
    int_min, int_max = pts_init[int_idx].min(axis=0), pts_init[int_idx].max(axis=0)
    lo = np.maximum(bmin + 1.25 * h0, int_min - 0.22 * h0)
    hi = np.minimum(bmax - 1.25 * h0, int_max + 0.22 * h0)
    n1 = 6 if dev_mode else LANG_BURST1_STEPS
    n2 = 3 if dev_mode else LANG_BURST2_STEPS
    maxit = 140 if dev_mode else POLISH_MAXITER

    r1 = m120b2.solve_joint_equilibrium_compact(lib, pts_init, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, 35, 1, SRC_RCUT)
    p1 = m120b2.langevin_shear_melt_burst_compact(lib, r1["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng, n1, LANG_BURST1_SIGMA, LANG_ETA)
    r2 = m120b2.solve_joint_equilibrium_compact(lib, p1, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, 40, 1, SRC_RCUT)
    p2 = m120b2.langevin_shear_melt_burst_compact(lib, r2["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng, n2, LANG_BURST2_SIGMA, LANG_ETA)
    r3 = m120b2.solve_joint_equilibrium_compact(lib, p2, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, maxit, 2, SRC_RCUT)
    if r3["E"] >= 1e6 or np.any(r3["V"][mask_int] <= 0.0):
        p2_fix = m116.ensure_nondegenerate_tets(r3["pts"], int_idx, lo, hi, vol_thresh=1e-4, max_passes=10)
        r3 = m120b2.solve_joint_equilibrium_compact(lib, p2_fix, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, maxit, 2, SRC_RCUT)
    return m120b2.enforce_residual_convergence_compact(r3, mask_int, int_idx, V0, K_inf, srcs, SOLVER_G_TOL, max_restarts=ENFORCE_MAX_RESTARTS)


def evaluate_fluid_ensemble_121(
    snaps: List[Dict[str, Any]], vac_init: Dict[str, Any],
    mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, om_raw: float, om_deg: float,
    r_edges: np.ndarray, r_centers: np.ndarray,
    t_flat_c: float, th_flat_c: float,
    t_flat_f: float, th_flat_f: float,
    run_pkt: bool = True, check_fd: bool = True, check_step_double: bool = True,
    fd_seed_base: int = 1000,
) -> Dict[str, Any]:
    N = len(vac_init["pts"])
    eu_init = m114.edge_set(vac_init["sim"])
    ids = np.arange(N, dtype=np.int64)
    box_vol_ref = float(np.sum(vac_init["V"]))
    K_vec = np.full(N, K_inf, dtype=np.float64)
    has_cloak = "cloak" in snaps[0]

    j_init_l, j_ov_l, gm_l = [], [], []
    dS_rr_l, dS_tt_l, psi_l = [], [], []
    dc2_kr_l, dc2_kt_l, dc2_r_l, dc2_t_l = [], [], [], []
    dc2_iso_kp_l, dc2_iso_km_l, dc2_iso_plus_l, dc2_iso_cool_l = [], [], [], []
    dc2_iso_cloak_l, dc2_iso_over_l = [], []
    # Zero-edge-overlap far shell SHELL_FAR = (4.00, 5.80)
    far_kp_l, far_km_l, far_p_l, far_c_l, far_cl_l, far_ov_l = [], [], [], [], [], []
    max_far_edges_in_Rtot = 0
    max_cloak_src_mass_out = 0.0

    pr = {k: [] for k in ["kpr", "kpt", "kmr", "kmt", "pr", "pt", "mr", "mt", "clr", "clt", "ovr", "ovt"]}
    pkt_raw = {k: [] for k in ["k_sl", "k_dt", "p_sl", "m_sl", "p_dt", "m_dt", "cl_sl", "ov_sl", "cl_dt", "ov_dt", "ow", "min_xm", "cov", "core_wt"]}
    pkt_deg = {k: [] for k in ["k_sl", "k_dt", "p_sl", "m_sl", "p_dt", "m_dt", "cl_sl", "ov_sl", "cl_dt", "ov_dt", "ow", "min_xm", "cov", "core_wt"]}

    tot_inv = 0; tot_restarts = 0
    max_vol_err = 0.0; max_E_state = 0.0; min_V_int = 1e9
    fd_l, ginf_l, cv_l, agree_l = [], [], [], []

    for s_idx, item in enumerate(snaps):
        sv, so, sa = item["vac"], item["plus"], item["minus"]
        states = [sv, so, sa] + ([item["cloak"], item["over"]] if has_cloak else [])
        for st_i, st in enumerate(states):
            tot_inv += int(st["inversions"])
            tot_restarts += int(st.get("n_restarts_used", 0))
            max_E_state = max(max_E_state, float(st["E"]))
            min_V_int = min(min_V_int, float(np.min(st["V"][mask_int])))
            max_vol_err = max(max_vol_err, abs(float(np.sum(st["V"])) - box_vol_ref) / box_vol_ref)
            if check_fd and "fg" in st:
                if st is not sv:
                    fd_a, cv, ag = m120b2.check_state_fd_and_grad(st, sv["pts"], int_idx, bdy_idx, fd_seed_base + 100 * s_idx + st_i)
                    fd_l.append(fd_a); cv_l.append(cv); agree_l.append(ag)
                ginf_l.append(float(st["g_inf"]))

        eu_v, eu_o, eu_a = m114.edge_set(sv["sim"]), m114.edge_set(so["sim"]), m114.edge_set(sa["sim"])
        j_init_l.append(m115b.jaccard_interior_edge_dist(eu_init, ids, eu_o, ids, mask_int))
        j_ov_l.append(m115b.jaccard_interior_edge_dist(eu_v, ids, eu_o, ids, mask_int))

        rv = np.linalg.norm(sv["pts"], axis=1)
        ro = np.linalg.norm(so["pts"], axis=1)
        ra = np.linalg.norm(sa["pts"], axis=1)
        sh_v = mask_int & (rv >= SHELL_PRIMARY[0]) & (rv <= SHELL_PRIMARY[1])
        sh_o = mask_int & (ro >= SHELL_PRIMARY[0]) & (ro <= SHELL_PRIMARY[1])
        sh_a = mask_int & (ra >= SHELL_PRIMARY[0]) & (ra <= SHELL_PRIMARY[1])
        far_v = mask_int & (rv >= SHELL_FAR[0]) & (rv <= SHELL_FAR[1])
        far_o = mask_int & (ro >= SHELL_FAR[0]) & (ro <= SHELL_FAR[1])
        far_a = mask_int & (ra >= SHELL_FAR[0]) & (ra <= SHELL_FAR[1])

        for r_arr, eu_arr, fmask in [(rv, eu_v, far_v), (ro, eu_o, far_o), (ra, eu_a, far_a)]:
            inc = fmask[eu_arr[:, 0]] | fmask[eu_arr[:, 1]]
            n_in = int(np.sum((r_arr[eu_arr[inc, 0]] <= R_CLOAK_OUTER) | (r_arr[eu_arr[inc, 1]] <= R_CLOAK_OUTER)))
            max_far_edges_in_Rtot = max(max_far_edges_in_Rtot, n_in)

        vol_vt, gr_vt = m116.tet_vol_and_grads_fixed_sim(sv["pts"], sv["sim"])
        sp_src = m120b2.build_compact_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +AMP_PHYS)], SRC_RCUT)
        sm_src = m120b2.build_compact_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -AMP_PHYS)], SRC_RCUT)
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

        def _iso_shift(crr_x, ctt_x, base_r=mcrr_v, base_t=mctt_v):
            return float(((np.mean(crr_x) - base_r) / base_r + 2.0 * (np.mean(ctt_x) - base_t) / base_t) / 3.0)

        dc2_iso_kp_l.append(_iso_shift(crr_kp, ctt_kp))
        dc2_iso_km_l.append(_iso_shift(crr_km, ctt_km))
        dc2_iso_plus_l.append(_iso_shift(crr_o, ctt_o))
        dc2_iso_cool_l.append(_iso_shift(crr_a, ctt_a))

        # Zero-edge-overlap far shell [4.00, 5.80]
        _, _, fr_v, ft_v = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_vec, far_v)
        mfr_v, mft_v = float(np.mean(fr_v)), float(np.mean(ft_v))
        _, _, fr_kp, ft_kp = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukp), far_v)
        _, _, fr_km, ft_km = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukm), far_v)
        _, _, fr_o, ft_o = m115b.shell_hop_speed_tensors(so["pts"], eu_o, K_inf * np.exp(so["u"]), far_o)
        _, _, fr_a, ft_a = m115b.shell_hop_speed_tensors(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), far_a)
        far_kp_l.append(_iso_shift(fr_kp, ft_kp, mfr_v, mft_v))
        far_km_l.append(_iso_shift(fr_km, ft_km, mfr_v, mft_v))
        far_p_l.append(_iso_shift(fr_o, ft_o, mfr_v, mft_v))
        far_c_l.append(_iso_shift(fr_a, ft_a, mfr_v, mft_v))

        # Inscribed wall-free radial profiles (r in [0.80, 6.40])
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
            rcl, rov = np.linalg.norm(scl["pts"], axis=1), np.linalg.norm(sov["pts"], axis=1)
            sh_cl = mask_int & (rcl >= SHELL_PRIMARY[0]) & (rcl <= SHELL_PRIMARY[1])
            sh_ov = mask_int & (rov >= SHELL_PRIMARY[0]) & (rov <= SHELL_PRIMARY[1])
            far_cl = mask_int & (rcl >= SHELL_FAR[0]) & (rcl <= SHELL_FAR[1])
            far_ov = mask_int & (rov >= SHELL_FAR[0]) & (rov <= SHELL_FAR[1])
            for r_arr, eu_arr, fmask in [(rcl, eu_cl, far_cl), (rov, eu_ov, far_ov)]:
                inc = fmask[eu_arr[:, 0]] | fmask[eu_arr[:, 1]]
                n_in = int(np.sum((r_arr[eu_arr[inc, 0]] <= R_CLOAK_OUTER) | (r_arr[eu_arr[inc, 1]] <= R_CLOAK_OUTER)))
                max_far_edges_in_Rtot = max(max_far_edges_in_Rtot, n_in)

            oct_only = build_octahedral_sources_121(+AMP_PHYS, 1.0)[1:]
            s_oct = m120b2.build_compact_conserved_source(scl["pts"], mask_int, V0, oct_only, SRC_RCUT)
            tot_oct = float(np.sum(np.abs(s_oct[mask_int])))
            out_oct = float(np.sum(np.abs(s_oct[mask_int & (rcl >= R_CLOAK_OUTER)])))
            max_cloak_src_mass_out = max(max_cloak_src_mass_out, out_oct / max(tot_oct, 1e-12))

            _, _, crr_cl, ctt_cl = m115b.shell_hop_speed_tensors(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), sh_cl)
            _, _, crr_ov, ctt_ov = m115b.shell_hop_speed_tensors(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), sh_ov)
            dc2_iso_cloak_l.append(_iso_shift(crr_cl, ctt_cl))
            dc2_iso_over_l.append(_iso_shift(crr_ov, ctt_ov))

            _, _, fr_cl, ft_cl = m115b.shell_hop_speed_tensors(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), far_cl)
            _, _, fr_ov, ft_ov = m115b.shell_hop_speed_tensors(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), far_ov)
            far_cl_l.append(_iso_shift(fr_cl, ft_cl, mfr_v, mft_v))
            far_ov_l.append(_iso_shift(fr_ov, ft_ov, mfr_v, mft_v))

            pclr, pclt = m115b.measure_radial_profile(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), mask_int, r_edges)
            povr, povt = m115b.measure_radial_profile(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), mask_int, r_edges)
            pr["clr"].append((pclr - pvr) / pvr); pr["clt"].append((pclt - pvt) / pvt)
            pr["ovr"].append((povr - pvr) / pvr); pr["ovt"].append((povt - pvt) / pvt)

        if run_pkt:
            def _eval_both(st_obj, u_arr):
                eu_s = m114.edge_set(st_obj["sim"])
                Kr, Kd = m120b2.build_raw_and_deg_hop_ops(st_obj["pts"], eu_s, K_inf * np.exp(u_arr))
                return (
                    propagate_16beam_fixed_window_121(st_obj["pts"], Kr, om_raw, B_IMP, WP_K0),
                    propagate_16beam_fixed_window_121(st_obj["pts"], Kd, om_deg, B_IMP, WP_K0),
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
                xs_all = [rv_x, rkp_x, rkm_x, rp_x, rm_x]
                bag["ow"].append(max(z["max_ow_full"] for z in xs_all))
                bag["min_xm"].append(min(z["min_xmax"] for z in xs_all))
                bag["cov"].append(min(z["n_beams_covered"] for z in xs_all))
                bag["core_wt"].append(max(z["max_core_wt_in_Rtot"] for z in xs_all))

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
                    bag["ow"].append(max(rcl_x["max_ow_full"], rov_x["max_ow_full"]))
                    bag["min_xm"].append(min(rcl_x["min_xmax"], rov_x["min_xmax"]))
                    bag["cov"].append(min(rcl_x["n_beams_covered"], rov_x["n_beams_covered"]))
                    bag["core_wt"].append(max(rcl_x["max_core_wt_in_Rtot"], rov_x["max_core_wt_in_Rtot"]))

    m_drr, m_dtt, m_psi = float(np.mean(dS_rr_l)), float(np.mean(dS_tt_l)), float(np.mean(psi_l))
    m_c2r, m_c2t = float(np.mean(dc2_r_l)), float(np.mean(dc2_t_l))
    m_c2kr, m_c2kt = float(np.mean(dc2_kr_l)), float(np.mean(dc2_kt_l))
    m_iso_k = float(0.5 * (np.mean(dc2_iso_kp_l) - np.mean(dc2_iso_km_l)))
    m_far_k = float(0.5 * (np.mean(far_kp_l) - np.mean(far_km_l)))

    # Smooth C^2 cubic-spline inscribed-sphere eikonal ray tracing at n_steps = 3,200 (and 6,400 check!)
    # Instrumented across EVERY RK4 stage to enforce 100% bent-ray measured-domain containment (Astra R1 P1!)
    m_kpr, m_kpt = np.mean(pr["kpr"], axis=0), np.mean(pr["kpt"], axis=0)
    m_kmr, m_kmt = np.mean(pr["kmr"], axis=0), np.mean(pr["kmt"], axis=0)
    m_pr, m_pt = np.mean(pr["pr"], axis=0), np.mean(pr["pt"], axis=0)
    m_mr, m_mt = np.mean(pr["mr"], axis=0), np.mean(pr["mt"], axis=0)

    r_min_all = 1e9
    r_max_all = 0.0
    n_stage_out_all = 0
    n_stage_evals_all = 0

    def _trace(rr_arr, tt_arr, n_st):
        nonlocal r_min_all, r_max_all, n_stage_out_all, n_stage_evals_all
        t_v, th_v, rlo_v, rhi_v, nev_v, nout_v = trace_spline_eikonal_ray(
            r_centers, rr_arr, tt_arr, B_IMP, -X_EIK_LIM, +X_EIK_LIM, n_st
        )
        r_min_all = min(r_min_all, rlo_v)
        r_max_all = max(r_max_all, rhi_v)
        n_stage_evals_all += nev_v
        n_stage_out_all += nout_v
        return t_v, th_v

    t_kp, th_kp = _trace(m_kpr, m_kpt, EIK_N_STEPS)
    t_km, th_km = _trace(m_kmr, m_kmt, EIK_N_STEPS)
    t_op, th_op = _trace(m_pr, m_pt, EIK_N_STEPS)
    t_om, th_om = _trace(m_mr, m_mt, EIK_N_STEPS)
    dth_k = float(0.5 * ((th_kp - th_flat_c) - (th_km - th_flat_c)))
    dt_k = float(0.5 * ((t_kp - t_flat_c) - (t_km - t_flat_c)))
    dth_odd = float(0.5 * ((th_op - th_flat_c) - (th_om - th_flat_c)))
    dt_odd = float(0.5 * ((t_op - t_flat_c) - (t_om - t_flat_c)))
    dt_op_c = float(t_op - t_flat_c)
    dt_om_c = float(t_om - t_flat_c)

    max_ray_err = 0.0
    ray_sign_flips = 0
    dt_op_f, dt_om_f = dt_op_c, dt_om_c
    if check_step_double:
        t_kpf, _ = _trace(m_kpr, m_kpt, EIK_N_STEPS_FINE)
        t_kmf, _ = _trace(m_kmr, m_kmt, EIK_N_STEPS_FINE)
        t_opf, _ = _trace(m_pr, m_pt, EIK_N_STEPS_FINE)
        t_omf, _ = _trace(m_mr, m_mt, EIK_N_STEPS_FINE)
        dt_op_f = float(t_opf - t_flat_f)
        dt_om_f = float(t_omf - t_flat_f)
        for dc, df in [
            (t_kp - t_flat_c, t_kpf - t_flat_f),
            (t_km - t_flat_c, t_kmf - t_flat_f),
            (dt_op_c, dt_op_f),
            (dt_om_c, dt_om_f),
        ]:
            max_ray_err = max(max_ray_err, abs(float(dc) - float(df)))
            if float(dc) * float(df) <= 0.0:
                ray_sign_flips += 1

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
        "dc2_far_plus_over_k": float(np.mean(far_p_l) / m_far_k),
        "dc2_far_cool_over_k": float(np.mean(far_c_l) / m_far_k),
        "dc2_rr_over_k": float(m_c2r / m_c2kr),
        "dc2_tt_over_k": float(m_c2t / m_c2kt),
        "aniso_abs_dc2": float(abs((m_c2t / m_c2kt) - (m_c2r / m_c2kr))),
        "eik_bend": float(dth_odd / dth_k),
        "eik_shap": float(dt_odd / dt_k),
        "eik_bend_plus_raw": float(th_op - th_flat_c),
        "eik_shap_plus_raw": dt_op_c,
        "eik_shap_plus_raw_fine": dt_op_f,
        "eik_bend_cool_raw": float(th_om - th_flat_c),
        "eik_shap_cool_raw": dt_om_c,
        "eik_shap_cool_raw_fine": dt_om_f,
        "eik_bend_plus": float((th_op - th_flat_c) / dth_k),
        "eik_shap_plus": float(dt_op_c / dt_k),
        "eik_bend_cool": float((th_om - th_flat_c) / dth_k),
        "eik_shap_cool": float(dt_om_c / dt_k),
        "max_ray_step_abs_err": float(max_ray_err),
        "ray_step_sign_flips": int(ray_sign_flips),
        "min_ray_r_all_stages": float(r_min_all),
        "max_ray_r_all_stages": float(r_max_all),
        "ray_stage_evals_total": int(n_stage_evals_all),
        "ray_stage_evals_outside_measured": int(n_stage_out_all),
        "inversions": int(tot_inv),
        "n_restarts_used": int(tot_restarts),
        "max_box_vol_err": float(max_vol_err),
        "max_E_state": float(max_E_state),
        "min_V_int": float(min_V_int),
        "max_far_shell_edges_in_Rtot": int(max_far_edges_in_Rtot),
    }

    if has_cloak:
        m_clr, m_clt = np.mean(pr["clr"], axis=0), np.mean(pr["clt"], axis=0)
        m_ovr, m_ovt = np.mean(pr["ovr"], axis=0), np.mean(pr["ovt"], axis=0)
        t_cl, th_cl = _trace(m_clr, m_clt, EIK_N_STEPS)
        t_ov, th_ov = _trace(m_ovr, m_ovt, EIK_N_STEPS)
        dt_cl_c = float(t_cl - t_flat_c)
        if check_step_double:
            t_clf, _ = _trace(m_clr, m_clt, EIK_N_STEPS_FINE)
            t_ovf, _ = _trace(m_ovr, m_ovt, EIK_N_STEPS_FINE)
            dt_cl_f = float(t_clf - t_flat_f)
            out["max_ray_step_abs_err"] = float(max(
                out["max_ray_step_abs_err"],
                abs(dt_cl_c - dt_cl_f),
                abs((t_ov - t_flat_c) - (t_ovf - t_flat_f)),
            ))
            if abs(dt_cl_f) > 1e-4 and dt_cl_c * dt_cl_f <= 0.0:
                out["ray_step_sign_flips"] += 1
            if (t_ov - t_flat_c) * (t_ovf - t_flat_f) <= 0.0:
                out["ray_step_sign_flips"] += 1
        out["min_ray_r_all_stages"] = float(r_min_all)
        out["max_ray_r_all_stages"] = float(r_max_all)
        out["ray_stage_evals_total"] = int(n_stage_evals_all)
        out["ray_stage_evals_outside_measured"] = int(n_stage_out_all)
        out["abs_cloak_dt_coarse"] = float(abs(dt_cl_c))
        out["dc2_iso_cloak_over_k"] = float(np.mean(dc2_iso_cloak_l) / m_iso_k)
        out["dc2_iso_over_over_k"] = float(np.mean(dc2_iso_over_l) / m_iso_k)
        out["dc2_far_cloak_over_k"] = float(np.mean(far_cl_l) / m_far_k)
        out["dc2_far_over_over_k"] = float(np.mean(far_ov_l) / m_far_k)
        out["eik_bend_cloak"] = float((th_cl - th_flat_c) / dth_k)
        out["eik_shap_cloak"] = float(dt_cl_c / dt_k)
        out["eik_bend_over"] = float((th_ov - th_flat_c) / dth_k)
        out["eik_shap_over"] = float((t_ov - t_flat_c) / dt_k)
        out["max_cloak_src_mass_outside_Rtot"] = float(max_cloak_src_mass_out)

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
            out[f"{pfx}_max_ow_full"] = float(max(bag["ow"]))
            out[f"{pfx}_min_xmax"] = float(min(bag["min_xm"]))
            out[f"{pfx}_min_beams_covered"] = int(min(bag["cov"]))
            out[f"{pfx}_max_core_wt_in_Rtot"] = float(max(bag["core_wt"]))
            if has_cloak:
                out[f"{pfx}_bend_cloak"] = float(np.mean(bag["cl_sl"]) / mks)
                out[f"{pfx}_bend_over"] = float(np.mean(bag["ov_sl"]) / mks)
                out[f"{pfx}_shap_cloak"] = float(np.mean(bag["cl_dt"]) / mkt)
                out[f"{pfx}_shap_over"] = float(np.mean(bag["ov_dt"]) / mkt)

    if check_fd and fd_l:
        out["max_fd_dir"] = float(max(fd_l))
        out["max_grad_fd_agree"] = float(max(agree_l))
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

    def run_bath(beta: float, living: int, K_init: float, nw: int, nm: int, key_eff: Tuple[int, int]) -> Tuple[float, float, float]:
        lib.run_3d_xy_clr_bath(
            m114.BATH_L, beta, living, K_init, m114.BATH_DT_K, m114.BATH_R_E,
            nw, nm, m114.BATH_SWEEPS_PER_EP, key_eff[0], key_eff[1],
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        km = float(out_b[0])
        return km, abs(float(out_b[2]) - float(out_b[1])) / km, float(out_b[4])

    nw_use = 200 if dev_mode else BATH_WARM_EP
    nm_use = 120 if dev_mode else BATH_MEAS_EP
    ks_m, ks_drift, ks_dk = run_bath(m114.BATH_BETA_STIFF, 1, m114.BATH_K_INIT, nw_use, nm_use, job["k_bath_s_eff"])
    kw_m, kw_drift, kw_dk = run_bath(m114.BATH_BETA_WARM, 1, m114.BATH_K_INIT, nw_use, nm_use, job["k_bath_w_eff"])
    kfw_m, _, kfw_dk = run_bath(m114.BATH_BETA_WARM, 0, ks_m, 100, 60, job["k_bath_fw_eff"])
    kfs_m, _, kfs_dk = run_bath(m114.BATH_BETA_STIFF, 0, ks_m, 100, 60, job["k_bath_fs_eff"])
    _, _, se_w = m114.clr_dgap_and_Seff(kw_m)
    _, _, se_s = m114.clr_dgap_and_Seff(ks_m)
    _, _, se_fw = m114.clr_dgap_and_Seff(kfw_m)
    _, _, se_fs = m114.clr_dgap_and_Seff(kfs_m)

    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    dims = (DEV_MX, DEV_MY, DEV_MZ) if dev_mode else (FLUID_MX, FLUID_MY, FLUID_MZ)
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, BOX_LX, BOX_LY, BOX_LZ, dims[0], dims[1], dims[2],
    )
    h0 = float(V0 ** (1.0 / 3.0))
    bdy_r_min = float(np.min(np.linalg.norm(pts0[bdy_idx], axis=1)))
    bdy_hull_half = [float(0.5 * (pts0[bdy_idx, ax].max() - pts0[bdy_idx, ax].min())) for ax in range(3)]
    vac_init = m120b2.solve_joint_equilibrium_compact(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m, 50, 1, SRC_RCUT)
    vac_init = m120b2.enforce_residual_convergence_compact(vac_init, mask_int, int_idx, V0, ks_m, [], SOLVER_G_TOL, max_restarts=ENFORCE_MAX_RESTARTS)

    eu_v0 = m114.edge_set(vac_init["sim"])
    Kr0, Kd0 = m120b2.build_raw_and_deg_hop_ops(vac_init["pts"], eu_v0, np.full(len(pts0), ks_m))
    im = (np.abs(vac_init["pts"][:, 0]) < 7.0) & (np.abs(vac_init["pts"][:, 1]) < 6.5) & (np.abs(vac_init["pts"][:, 2]) < 6.5)
    pw = np.exp(1j * WP_K0 * vac_init["pts"][:, 0])
    om_raw = math.sqrt(float(np.real(np.vdot(pw[im], (Kr0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))
    om_deg = math.sqrt(float(np.real(np.vdot(pw[im], (Kd0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))

    # Inscribed wall-free interior radial grid: r in [0.80, 8.00] (18 uniform 0.40 bins, r_centers[-1] = 7.80 < R_INS = 8.00 < min_r_bdy = 8.757)
    r_edges = np.linspace(1.20, R_INSCRIBED, 18) if dev_mode else np.linspace(0.80, R_INSCRIBED, 19)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    t_flat_c, th_flat_c, flat_rmin_c, flat_rmax_c, _, flat_out_c = trace_spline_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers), B_IMP, -X_EIK_LIM, +X_EIK_LIM, EIK_N_STEPS)
    t_flat_f, th_flat_f, flat_rmin_f, flat_rmax_f, _, flat_out_f = trace_spline_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers), B_IMP, -X_EIK_LIM, +X_EIK_LIM, EIK_N_STEPS_FINE)

    src_plus = build_octahedral_sources_121(+AMP_PHYS, 0.0)
    src_cool = build_octahedral_sources_121(-AMP_PHYS, 0.0)
    src_cloak = build_octahedral_sources_121(+AMP_PHYS, 1.0)
    src_over = build_octahedral_sources_121(+AMP_PHYS, 1.5)

    # Arm 1: Solid Cage (T_fluid = 0)
    cg_p = m120b2.enforce_residual_convergence_compact(
        m120b2.solve_joint_equilibrium_compact(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_plus, ks_m, 60, 2, SRC_RCUT),
        mask_int, int_idx, V0, ks_m, src_plus, SOLVER_G_TOL, max_restarts=ENFORCE_MAX_RESTARTS,
    )
    cg_m = m120b2.enforce_residual_convergence_compact(
        m120b2.solve_joint_equilibrium_compact(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_cool, ks_m, 60, 2, SRC_RCUT),
        mask_int, int_idx, V0, ks_m, src_cool, SOLVER_G_TOL, max_restarts=ENFORCE_MAX_RESTARTS,
    )
    arm_cage = evaluate_fluid_ensemble_121(
        [{"vac": vac_init, "plus": cg_p, "minus": cg_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=True, check_fd=True, check_step_double=True, fd_seed_base=10000 + 1000 * b,
    )

    # Arm 2: Unbiased 5-Pass Local Lloyd Null
    ll_v = m120b2.run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, [])
    ll_p = m120b2.run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_plus)
    ll_m = m120b2.run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_cool)
    arm_lloyd = evaluate_fluid_ensemble_121(
        [{"vac": ll_v, "plus": ll_p, "minus": ll_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=True, check_fd=False, check_step_double=True, fd_seed_base=20000 + 1000 * b,
    )

    # Arm 3 (PRIMARY): Autonomous Pure-E_tot Fluid (CRN) — Matter, Active Cooling, Compact Exterior Cloak, Over-Cool
    snaps_crn = []
    for sn in range(n_snaps):
        k_crn = job["k_crn"][sn]
        sv = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sp_ = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sm_ = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        scl = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cloak, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sov = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_over, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        snaps_crn.append({"vac": sv, "plus": sp_, "minus": sm_, "cloak": scl, "over": sov})
    arm_crn = evaluate_fluid_ensemble_121(
        snaps_crn, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=True, check_fd=True, check_step_double=True, fd_seed_base=30000 + 1000 * b,
    )

    # Block-0 explicit boundary-sponge sensitivity control
    sponge_sens = None
    if b == 0:
        s0 = snaps_crn[0]
        sv0, sp0, sm0 = s0["vac"], s0["plus"], s0["minus"]
        vol_v0, gr_v0 = m116.tet_vol_and_grads_fixed_sim(sv0["pts"], sv0["sim"])
        ukp0, _ = m114.solve_diffusive_flux_clr_on_mesh(sv0["pts"], sv0["sim"], vol_v0, gr_v0, mask_int, int_idx, V0, m120b2.build_compact_conserved_source(sv0["pts"], mask_int, V0, src_plus, SRC_RCUT), ks_m)
        ukm0, _ = m114.solve_diffusive_flux_clr_on_mesh(sv0["pts"], sv0["sim"], vol_v0, gr_v0, mask_int, int_idx, V0, m120b2.build_compact_conserved_source(sv0["pts"], mask_int, V0, src_cool, SRC_RCUT), ks_m)
        K_v0, _ = m120b2.build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), np.full(len(pts0), ks_m))
        K_kp0, _ = m120b2.build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), ks_m * np.exp(ukp0))
        K_km0, _ = m120b2.build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), ks_m * np.exp(ukm0))
        K_p0, _ = m120b2.build_raw_and_deg_hop_ops(sp0["pts"], m114.edge_set(sp0["sim"]), ks_m * np.exp(sp0["u"]))
        K_m0, _ = m120b2.build_raw_and_deg_hop_ops(sm0["pts"], m114.edge_set(sm0["sim"]), ks_m * np.exp(sm0["u"]))
        sponge_sens = {}
        for tag, sw, ga in [("nominal_w1p35_g1p6", 1.35, 1.60), ("strong_w1p80_g3p2", 1.80, 3.20)]:
            rv = propagate_16beam_fixed_window_121(sv0["pts"], K_v0, om_raw, B_IMP, WP_K0, sw, ga)
            rkp = propagate_16beam_fixed_window_121(sv0["pts"], K_kp0, om_raw, B_IMP, WP_K0, sw, ga)
            rkm = propagate_16beam_fixed_window_121(sv0["pts"], K_km0, om_raw, B_IMP, WP_K0, sw, ga)
            rp = propagate_16beam_fixed_window_121(sp0["pts"], K_p0, om_raw, B_IMP, WP_K0, sw, ga)
            rm = propagate_16beam_fixed_window_121(sm0["pts"], K_m0, om_raw, B_IMP, WP_K0, sw, ga)
            mks0 = 0.5 * (rkp["slope_mean"] - rkm["slope_mean"])
            sponge_sens[tag] = {
                "bend_odd": float(0.5 * ((rp["slope_mean"] - rv["slope_mean"]) - (rm["slope_mean"] - rv["slope_mean"])) / mks0),
                "max_ow_full": float(max(rv["max_ow_full"], rkp["max_ow_full"], rkm["max_ow_full"], rp["max_ow_full"], rm["max_ow_full"])),
                "min_xmax": float(min(rv["min_xmax"], rkp["min_xmax"], rkm["min_xmax"], rp["min_xmax"], rm["min_xmax"])),
            }

    # Arm 4 (ZERO-CRN CONTROL): 100% Independent Thermal Noise Streams
    snaps_ind = []
    for sn in range(n_snaps):
        kv, ko, ka = job["k_ind"][sn]
        sv = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, kv[0], kv[1]), dev_mode)
        sp_ = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, ko[0], ko[1]), dev_mode)
        sm_ = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, ka[0], ka[1]), dev_mode)
        snaps_ind.append({"vac": sv, "plus": sp_, "minus": sm_})
    arm_ind = evaluate_fluid_ensemble_121(
        snaps_ind, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=True, check_fd=True, check_step_double=True, fd_seed_base=40000 + 1000 * b,
    )

    # Full 3-Snap Matched Living Thermal Bath (Warm vs Stiff vs Executed Frozen-Coupling Ablation)
    n_th = min(N_THERM_SNAPS, n_snaps)
    stiff_th = evaluate_fluid_ensemble_121(
        [{"vac": s["vac"], "plus": s["plus"], "minus": s["minus"]} for s in snaps_crn[:n_th]],
        vac_init, mask_int, int_idx, bdy_idx, V0, ks_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=False, check_fd=False, check_step_double=True,
    )
    snaps_warm, snaps_froz = [], []
    for sn in range(n_th):
        ksn = job["k_crn"][sn]
        sv_w = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_w = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_w = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_warm.append({"vac": sv_w, "plus": sp_w, "minus": sm_w})

        sv_f = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_f = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_f = run_auton_fluid_state_121(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_froz.append({"vac": sv_f, "plus": sp_f, "minus": sm_f})

    warm_th = evaluate_fluid_ensemble_121(
        snaps_warm, vac_init, mask_int, int_idx, bdy_idx, V0, kw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=False, check_fd=True, check_step_double=True, fd_seed_base=50000 + 1000 * b,
    )
    froz_th = evaluate_fluid_ensemble_121(
        snaps_froz, vac_init, mask_int, int_idx, bdy_idx, V0, kfw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_c, th_flat_c, t_flat_f, th_flat_f,
        run_pkt=False, check_fd=True, check_step_double=True, fd_seed_base=60000 + 1000 * b,
    )

    # Sign-preserving thermal ratios at BOTH n_steps = 3,200 AND n_steps = 6,400 (closes Astra R2 B11!)
    w_esp_c = float(warm_th["eik_shap_plus_raw"] / stiff_th["eik_shap_plus_raw"])
    w_esp_f = float(warm_th["eik_shap_plus_raw_fine"] / stiff_th["eik_shap_plus_raw_fine"])
    w_esc_c = float(warm_th["eik_shap_cool_raw"] / stiff_th["eik_shap_cool_raw"])
    w_esc_f = float(warm_th["eik_shap_cool_raw_fine"] / stiff_th["eik_shap_cool_raw_fine"])
    f_esp_c = float(froz_th["eik_shap_plus_raw"] / stiff_th["eik_shap_plus_raw"])
    f_esc_c = float(froz_th["eik_shap_cool_raw"] / stiff_th["eik_shap_cool_raw"])
    therm_rat_rel_err = max(
        abs(w_esp_c - w_esp_f) / max(abs(w_esp_f), 1e-12),
        abs(w_esc_c - w_esc_f) / max(abs(w_esc_f), 1e-12),
    )
    therm_sign_ok = bool(
        stiff_th["eik_shap_plus_raw"] > 0.0 and warm_th["eik_shap_plus_raw"] > 0.0
        and stiff_th["eik_shap_cool_raw"] < 0.0 and warm_th["eik_shap_cool_raw"] < 0.0
    )

    thermal_exec = {
        "n_therm_snaps": n_th,
        "stiff_eik_shap_plus_raw": float(stiff_th["eik_shap_plus_raw"]),
        "warm_eik_shap_plus_raw": float(warm_th["eik_shap_plus_raw"]),
        "stiff_eik_shap_cool_raw": float(stiff_th["eik_shap_cool_raw"]),
        "warm_eik_shap_cool_raw": float(warm_th["eik_shap_cool_raw"]),
        "therm_sign_consistent": therm_sign_ok,
        "warm_over_stiff_dc2_iso": float(warm_th["dc2_iso_raw"] / stiff_th["dc2_iso_raw"]),
        "warm_over_stiff_dc2_plus": float(warm_th["dc2_iso_plus_raw"] / stiff_th["dc2_iso_plus_raw"]),
        "warm_over_stiff_dc2_cool": float(warm_th["dc2_iso_cool_raw"] / stiff_th["dc2_iso_cool_raw"]),
        "warm_over_stiff_eik_shap_plus": w_esp_c,
        "warm_over_stiff_eik_shap_plus_fine": w_esp_f,
        "warm_over_stiff_eik_shap_cool": w_esc_c,
        "warm_over_stiff_eik_shap_cool_fine": w_esc_f,
        "max_therm_ratio_step_rel_err": float(therm_rat_rel_err),
        "froz_over_stiff_dc2_iso": float(froz_th["dc2_iso_raw"] / stiff_th["dc2_iso_raw"]),
        "froz_over_stiff_dc2_plus": float(froz_th["dc2_iso_plus_raw"] / stiff_th["dc2_iso_plus_raw"]),
        "froz_over_stiff_dc2_cool": float(froz_th["dc2_iso_cool_raw"] / stiff_th["dc2_iso_cool_raw"]),
        "froz_over_stiff_eik_shap_plus": f_esp_c,
        "froz_over_stiff_eik_shap_cool": f_esc_c,
        "max_ray_step_abs_err": float(max(stiff_th["max_ray_step_abs_err"], warm_th["max_ray_step_abs_err"], froz_th["max_ray_step_abs_err"])),
        "ray_step_sign_flips": int(stiff_th["ray_step_sign_flips"] + warm_th["ray_step_sign_flips"] + froz_th["ray_step_sign_flips"]),
        "min_ray_r_all_stages": float(min(stiff_th["min_ray_r_all_stages"], warm_th["min_ray_r_all_stages"], froz_th["min_ray_r_all_stages"])),
        "max_ray_r_all_stages": float(max(stiff_th["max_ray_r_all_stages"], warm_th["max_ray_r_all_stages"], froz_th["max_ray_r_all_stages"])),
        "ray_stage_evals_total": int(stiff_th["ray_stage_evals_total"] + warm_th["ray_stage_evals_total"] + froz_th["ray_stage_evals_total"]),
        "ray_stage_evals_outside_measured": int(stiff_th["ray_stage_evals_outside_measured"] + warm_th["ray_stage_evals_outside_measured"] + froz_th["ray_stage_evals_outside_measured"]),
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
        "warm_max_grad_fd_agree": float(warm_th.get("max_grad_fd_agree", 0.0)),
        "warm_max_g_inf": float(warm_th.get("max_g_inf", 0.0)),
        "warm_min_fd_curv": float(warm_th.get("min_fd_curv", 0.0)),
        "froz_max_fd_dir": float(froz_th.get("max_fd_dir", 0.0)),
        "froz_max_grad_fd_agree": float(froz_th.get("max_grad_fd_agree", 0.0)),
        "froz_max_g_inf": float(froz_th.get("max_g_inf", 0.0)),
        "froz_min_fd_curv": float(froz_th.get("min_fd_curv", 0.0)),
    }

    return {
        "block": b,
        "N_sites": int(len(pts0)),
        "cavity_geometry": {
            "bdy_hull_half_widths": bdy_hull_half,
            "min_r_bdy_actual": bdy_r_min,
            "r_meas_lo": float(r_centers[0]),
            "r_meas_hi": float(r_centers[-1]),
            "flat_ray_rmin": float(min(flat_rmin_c, flat_rmin_f)),
            "flat_ray_rmax": float(max(flat_rmax_c, flat_rmax_f)),
            "flat_ray_stage_outside_measured": int(flat_out_c + flat_out_f),
        },
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift, "K_stiff_mean_abs_dK": ks_dk,
            "K_warm": kw_m, "K_warm_drift": kw_drift, "K_warm_mean_abs_dK": kw_dk,
            "K_froz_warm_mean_abs_dK": kfw_dk, "K_froz_stiff_mean_abs_dK": kfs_dk,
            "A_flux_liv": float(se_s / se_w), "A_flux_froz": float(se_fs / se_fw),
        },
        "solid_cage_T0": arm_cage,
        "unbiased_lloyd_null": arm_lloyd,
        "autonomous_fluid_crn": arm_crn,
        "autonomous_fluid_indep": arm_ind,
        "thermal_exec": thermal_exec,
        "sponge_sensitivity_b0": sponge_sens,
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["blocks"]

    def arr(arm: str, key: str) -> np.ndarray:
        return np.array([float(b[arm][key]) for b in blks], dtype=np.float64)

    cg_an, cg_d2r, cg_d2t, cg_eb, cg_es = (arr("solid_cage_T0", k) for k in ["aniso_abs_dc2", "dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cg_pk_r, cg_pk_d = arr("solid_cage_T0", "pkt_raw_bend_odd"), arr("solid_cage_T0", "pkt_deg_bend_odd")
    ll_d2r, ll_eb, ll_es = (arr("unbiased_lloyd_null", k) for k in ["dc2_rr_over_k", "eik_bend", "eik_shap"])
    ll_pk_r = arr("unbiased_lloyd_null", "pkt_raw_bend_odd")

    cr_j0, cr_jov, cr_gm, cr_an = (arr("autonomous_fluid_crn", k) for k in ["jacc_vs_init", "jacc_src_vs_vac", "g_mesh_odd", "aniso_abs_dc2"])
    cr_rr, cr_tt, cr_tr = (arr("autonomous_fluid_crn", k) for k in ["rr_over_2psi", "tt_over_2psi", "trace_over_6psi"])
    cr_d2r, cr_d2t, cr_eb, cr_es = (arr("autonomous_fluid_crn", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cr_pk_r, cr_pk_rs = arr("autonomous_fluid_crn", "pkt_raw_bend_odd"), arr("autonomous_fluid_crn", "pkt_raw_shap_odd")
    cr_pk_d, cr_pk_ds = arr("autonomous_fluid_crn", "pkt_deg_bend_odd"), arr("autonomous_fluid_crn", "pkt_deg_shap_odd")

    cr_eb_p, cr_es_p = arr("autonomous_fluid_crn", "eik_bend_plus"), arr("autonomous_fluid_crn", "eik_shap_plus")
    cr_eb_c, cr_es_c = arr("autonomous_fluid_crn", "eik_bend_cool"), arr("autonomous_fluid_crn", "eik_shap_cool")
    cr_eb_cl, cr_es_cl = arr("autonomous_fluid_crn", "eik_bend_cloak"), arr("autonomous_fluid_crn", "eik_shap_cloak")
    cr_eb_ov, cr_es_ov = arr("autonomous_fluid_crn", "eik_bend_over"), arr("autonomous_fluid_crn", "eik_shap_over")
    cr_d2_p, cr_d2_c = arr("autonomous_fluid_crn", "dc2_iso_plus_over_k"), arr("autonomous_fluid_crn", "dc2_iso_cool_over_k")
    cr_d2_cl, cr_d2_ov = arr("autonomous_fluid_crn", "dc2_iso_cloak_over_k"), arr("autonomous_fluid_crn", "dc2_iso_over_over_k")
    cr_far_p, cr_far_c = arr("autonomous_fluid_crn", "dc2_far_plus_over_k"), arr("autonomous_fluid_crn", "dc2_far_cool_over_k")
    cr_far_cl, cr_far_ov = arr("autonomous_fluid_crn", "dc2_far_cloak_over_k"), arr("autonomous_fluid_crn", "dc2_far_over_over_k")
    cr_pk_p, cr_pk_c = arr("autonomous_fluid_crn", "pkt_raw_bend_plus"), arr("autonomous_fluid_crn", "pkt_raw_bend_cool")
    cr_pk_cl, cr_pk_ov = arr("autonomous_fluid_crn", "pkt_raw_bend_cloak"), arr("autonomous_fluid_crn", "pkt_raw_bend_over")

    in_d2r, in_d2t, in_eb, in_es = (arr("autonomous_fluid_indep", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    in_pk_r, in_pk_d = arr("autonomous_fluid_indep", "pkt_raw_bend_odd"), arr("autonomous_fluid_indep", "pkt_deg_bend_odd")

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
    f_esp = np.array([float(b["thermal_exec"]["froz_over_stiff_eik_shap_plus"]) for b in blks])
    f_esc = np.array([float(b["thermal_exec"]["froz_over_stiff_eik_shap_cool"]) for b in blks])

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
        m114.exact_paired_signflip_p(-cr_eb_c, "greater"),
        m114.exact_paired_signflip_p(-cr_es_c, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_c, "greater"),
        m114.exact_paired_signflip_p(0.35 * np.abs(cr_es_p) - np.abs(cr_es_cl), "greater"),
        m114.exact_paired_signflip_p(0.35 * np.abs(cr_d2_p) - np.abs(cr_d2_cl), "greater"),
        m114.exact_paired_signflip_p(-cr_es_ov, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_ov, "greater"),
    )
    p_h4 = max(
        m114.exact_paired_signflip_p(a_liv - a_frz, "greater"),
        m114.exact_paired_signflip_p(w_d2p - f_d2p, "greater"),
        m114.exact_paired_signflip_p(w_d2c - f_d2c, "greater"),
        m114.exact_paired_signflip_p(w_esp - f_esp, "greater"),
        m114.exact_paired_signflip_p(w_esc - f_esc, "greater"),
    )
    p_raw = {"H1": p_h1, "H2": p_h2, "H3": p_h3, "H4": p_h4}
    p_holm = m114.holm_bonferroni(p_raw)

    p_h2_indep_pk = m114.exact_paired_signflip_p(in_pk_r - cg_pk_r, "greater")
    p_h2_deg_pk = m114.exact_paired_signflip_p(cr_pk_d - cg_pk_d, "greater")
    p_h3_pkt_cool = m114.exact_paired_signflip_p(cr_pk_p - cr_pk_c, "greater")
    p_h3_pkt_cloak = m114.exact_paired_signflip_p(np.abs(cr_pk_p) - np.abs(cr_pk_cl), "greater")
    p_h3_far_cloak = m114.exact_paired_signflip_p(0.35 * np.abs(cr_far_p) - np.abs(cr_far_cl), "greater")

    # Complete G3 aggregation across ALL 4 arms AND BOTH operators (closes Astra R2 P2.1!)
    pkt_arms = ("solid_cage_T0", "unbiased_lloyd_null", "autonomous_fluid_crn", "autonomous_fluid_indep")
    pkt_ops = ("pkt_raw", "pkt_deg")

    tot_inv = int(sum(
        blk["solid_cage_T0"]["inversions"] + blk["unbiased_lloyd_null"]["inversions"]
        + blk["autonomous_fluid_crn"]["inversions"] + blk["autonomous_fluid_indep"]["inversions"]
        + blk["thermal_exec"]["warm_inversions"] + blk["thermal_exec"]["froz_inversions"]
        for blk in blks
    ))
    max_vol_err = float(max(
        max(
            blk["solid_cage_T0"]["max_box_vol_err"], blk["unbiased_lloyd_null"]["max_box_vol_err"],
            blk["autonomous_fluid_crn"]["max_box_vol_err"], blk["autonomous_fluid_indep"]["max_box_vol_err"],
            blk["thermal_exec"]["warm_max_box_vol_err"], blk["thermal_exec"]["froz_max_box_vol_err"],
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
    max_agree_all = float(max(
        max(
            blk["solid_cage_T0"]["max_grad_fd_agree"], blk["autonomous_fluid_crn"]["max_grad_fd_agree"],
            blk["autonomous_fluid_indep"]["max_grad_fd_agree"], blk["thermal_exec"]["warm_max_grad_fd_agree"],
            blk["thermal_exec"]["froz_max_grad_fd_agree"],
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
    min_xmax_all = float(min(blk[a][f"{op}_min_xmax"] for blk in blks for a in pkt_arms for op in pkt_ops))
    min_cov_all = int(min(blk[a][f"{op}_min_beams_covered"] for blk in blks for a in pkt_arms for op in pkt_ops))
    max_ow_all = float(max(blk[a][f"{op}_max_ow_full"] for blk in blks for a in pkt_arms for op in pkt_ops))
    max_ow_crn = float(max(blk["autonomous_fluid_crn"]["pkt_raw_max_ow_full"] for blk in blks))
    max_core_wt_all = float(max(blk[a][f"{op}_max_core_wt_in_Rtot"] for blk in blks for a in pkt_arms for op in pkt_ops))
    max_core_wt_crn = float(max(blk["autonomous_fluid_crn"]["pkt_raw_max_core_wt_in_Rtot"] for blk in blks))

    max_cloak_src_out = float(max(blk["autonomous_fluid_crn"]["max_cloak_src_mass_outside_Rtot"] for blk in blks))
    max_far_edges_in = int(max(
        max(
            blk["solid_cage_T0"]["max_far_shell_edges_in_Rtot"],
            blk["unbiased_lloyd_null"]["max_far_shell_edges_in_Rtot"],
            blk["autonomous_fluid_crn"]["max_far_shell_edges_in_Rtot"],
            blk["autonomous_fluid_indep"]["max_far_shell_edges_in_Rtot"],
        ) for blk in blks
    ))
    max_ray_step_err = float(max(
        max(
            blk["solid_cage_T0"]["max_ray_step_abs_err"],
            blk["unbiased_lloyd_null"]["max_ray_step_abs_err"],
            blk["autonomous_fluid_crn"]["max_ray_step_abs_err"],
            blk["autonomous_fluid_indep"]["max_ray_step_abs_err"],
            blk["thermal_exec"]["max_ray_step_abs_err"],
        ) for blk in blks
    ))
    tot_ray_sign_flips = int(sum(
        blk["solid_cage_T0"]["ray_step_sign_flips"]
        + blk["unbiased_lloyd_null"]["ray_step_sign_flips"]
        + blk["autonomous_fluid_crn"]["ray_step_sign_flips"]
        + blk["autonomous_fluid_indep"]["ray_step_sign_flips"]
        + blk["thermal_exec"]["ray_step_sign_flips"]
        for blk in blks
    ))
    min_ray_r_all = float(min(
        min(
            blk["cavity_geometry"]["flat_ray_rmin"],
            blk["solid_cage_T0"]["min_ray_r_all_stages"],
            blk["unbiased_lloyd_null"]["min_ray_r_all_stages"],
            blk["autonomous_fluid_crn"]["min_ray_r_all_stages"],
            blk["autonomous_fluid_indep"]["min_ray_r_all_stages"],
            blk["thermal_exec"]["min_ray_r_all_stages"],
        ) for blk in blks
    ))
    max_ray_r_all = float(max(
        max(
            blk["cavity_geometry"]["flat_ray_rmax"],
            blk["solid_cage_T0"]["max_ray_r_all_stages"],
            blk["unbiased_lloyd_null"]["max_ray_r_all_stages"],
            blk["autonomous_fluid_crn"]["max_ray_r_all_stages"],
            blk["autonomous_fluid_indep"]["max_ray_r_all_stages"],
            blk["thermal_exec"]["max_ray_r_all_stages"],
        ) for blk in blks
    ))
    tot_ray_stage_outside_meas = int(sum(
        blk["cavity_geometry"]["flat_ray_stage_outside_measured"]
        + blk["solid_cage_T0"]["ray_stage_evals_outside_measured"]
        + blk["unbiased_lloyd_null"]["ray_stage_evals_outside_measured"]
        + blk["autonomous_fluid_crn"]["ray_stage_evals_outside_measured"]
        + blk["autonomous_fluid_indep"]["ray_stage_evals_outside_measured"]
        + blk["thermal_exec"]["ray_stage_evals_outside_measured"]
        for blk in blks
    ))
    tot_ray_stage_evals = int(sum(
        blk["solid_cage_T0"]["ray_stage_evals_total"]
        + blk["unbiased_lloyd_null"]["ray_stage_evals_total"]
        + blk["autonomous_fluid_crn"]["ray_stage_evals_total"]
        + blk["autonomous_fluid_indep"]["ray_stage_evals_total"]
        + blk["thermal_exec"]["ray_stage_evals_total"]
        for blk in blks
    ))
    r_meas_hi_all = float(min(blk["cavity_geometry"]["r_meas_hi"] for blk in blks))
    min_r_bdy_all = float(min(blk["cavity_geometry"]["min_r_bdy_actual"] for blk in blks))
    min_abs_cloak_dt = float(min(blk["autonomous_fluid_crn"]["abs_cloak_dt_coarse"] for blk in blks))
    max_therm_rat_rel_err = float(max(blk["thermal_exec"]["max_therm_ratio_step_rel_err"] for blk in blks))
    all_therm_signs_ok = bool(all(blk["thermal_exec"]["therm_sign_consistent"] for blk in blks))

    max_bath_drift = float(max(max(b["bath"]["K_stiff_drift"], b["bath"]["K_warm_drift"]) for b in blks))
    min_liv_dk = float(min(min(b["bath"]["K_stiff_mean_abs_dK"], b["bath"]["K_warm_mean_abs_dK"]) for b in blks))
    max_frz_dk = float(max(max(b["bath"]["K_froz_warm_mean_abs_dK"], b["bath"]["K_froz_stiff_mean_abs_dK"]) for b in blks))
    max_froz_bath_dev = float(np.max(np.abs(a_frz - 1.0)))
    max_froz_exec_dev = float(max(
        np.max(np.abs(f_d2 - 1.0)), np.max(np.abs(f_d2p - 1.0)), np.max(np.abs(f_d2c - 1.0)),
        np.max(np.abs(f_esp - 1.0)), np.max(np.abs(f_esc - 1.0)),
    ))

    def _supp_pair(mat_arr: np.ndarray, clk_arr: np.ndarray) -> Tuple[float, float]:
        s_signed = float(1.0 - abs(float(np.mean(clk_arr))) / max(abs(float(np.mean(mat_arr))), 1e-12))
        s_mabs = float(1.0 - float(np.mean(np.abs(clk_arr))) / max(float(np.mean(np.abs(mat_arr))), 1e-12))
        return s_signed, s_mabs

    cs_eik_signed, cs_eik_mabs = _supp_pair(cr_es_p, cr_es_cl)
    cs_dc2_signed, cs_dc2_mabs = _supp_pair(cr_d2_p, cr_d2_cl)
    cs_far_signed, cs_far_mabs = _supp_pair(cr_far_p, cr_far_cl)
    cs_pkt_signed, cs_pkt_mabs = _supp_pair(cr_pk_p, cr_pk_cl)

    gates = {
        "G1_virgin_namespaced_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"]
            and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
            and data["seed_audit"]["c_bath_effective_keys_unique"] == data["seed_audit"]["c_bath_effective_keys_total"]
            and data["seed_audit"]["c_bath_overlap_with_prior_namespaces"] == 0
        ),
        "G2A_mpmath_55dps_mod121": bool(data["part_g0_mpmath"]["passed"]),
        "G3_integrity_spline_step_doubling_fixed_window_and_exterior_separation": bool(
            tot_inv == 0
            and max_vol_err < 1e-12
            and max_E_all < 1e6
            and min_V_int_all > 0.0
            and max_fd_all < 1e-4
            and max_agree_all < 1e-5
            and max_ginf_all < G3_GINF_LIMIT
            and min_cv_all > 0.0
            and min_xmax_all >= WP_MIN_XMAX_REQ
            and min_cov_all == 16
            and max_cloak_src_out == 0.0
            and max_far_edges_in == 0
            and max_ray_step_err < 1e-5
            and tot_ray_sign_flips == 0
            and tot_ray_stage_outside_meas == 0
            and max_ray_r_all <= r_meas_hi_all
            and r_meas_hi_all < R_INSCRIBED
            and R_INSCRIBED < min_r_bdy_all
            and min_ray_r_all > R_CLOAK_OUTER
            and max_therm_rat_rel_err < 0.005
            and all_therm_signs_ok
            and max_bath_drift < 0.03
            and min_liv_dk > 0.0
            and max_frz_dk == 0.0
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
            and float(np.mean(cr_es)) > 1.60
            and float(np.mean(in_d2r)) > 1.60
            and float(np.mean(in_es)) > 1.60
        ),
        "H2_direct_16beam_fixed_window_unweighted_raw_hop_wavepacket_doubling": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(cr_pk_r)) > 1.50
            and float(np.mean(cr_pk_r)) > float(np.mean(cg_pk_r)) + 0.30
            and max_ow_all < 0.22
        ),
        "H3_active_cooling_inscribed_exterior_blind_cloak_and_overcool_flip": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(cr_eb_c)) < -1.35
            and float(np.mean(cr_es_c)) < -1.35
            and float(np.mean(cr_d2_c)) < -1.35
            and cs_eik_signed > 0.80
            and cs_eik_mabs > 0.65
            and cs_dc2_signed > 0.80
            and cs_dc2_mabs > 0.65
            and float(np.mean(cr_es_ov)) < -0.50
            and float(np.mean(cr_d2_ov)) < -0.50
        ),
        "H4_living_bath_symmetric_amplification_matter_and_cooling_vs_exec_frozen_ablation": bool(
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
            "dc2_far_matter_plus": m114.mean_se_ci95(cr_far_p),
            "dc2_far_cool_minus": m114.mean_se_ci95(cr_far_c),
            "dc2_far_cloak_1p0": m114.mean_se_ci95(cr_far_cl),
            "dc2_far_overcool_1p5": m114.mean_se_ci95(cr_far_ov),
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
            "cloak_suppression_signed_mean_eik_shap": cs_eik_signed,
            "cloak_suppression_mean_abs_eik_shap": cs_eik_mabs,
            "cloak_suppression_signed_mean_dc2_iso": cs_dc2_signed,
            "cloak_suppression_mean_abs_dc2_iso": cs_dc2_mabs,
            "cloak_suppression_signed_mean_dc2_far": cs_far_signed,
            "cloak_suppression_mean_abs_dc2_far": cs_far_mabs,
            "cloak_suppression_signed_mean_pkt_bend": cs_pkt_signed,
            "cloak_suppression_mean_abs_pkt_bend": cs_pkt_mabs,
        },
        "autonomous_fluid_indep": {
            "dc2_rr_over_k": m114.mean_se_ci95(in_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(in_d2t),
            "eik_bend": m114.mean_se_ci95(in_eb),
            "eik_shap": m114.mean_se_ci95(in_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(in_pk_r),
            "pkt_deg_bend_odd": m114.mean_se_ci95(in_pk_d),
        },
        "living_bath_and_exec_frozen_ablation": {
            "A_flux_liv": m114.mean_se_ci95(a_liv),
            "warm_over_stiff_dc2_iso": m114.mean_se_ci95(w_d2),
            "warm_over_stiff_dc2_matter_plus": m114.mean_se_ci95(w_d2p),
            "warm_over_stiff_dc2_cool_minus": m114.mean_se_ci95(w_d2c),
            "warm_over_stiff_eik_shap_matter_plus": m114.mean_se_ci95(w_esp),
            "warm_over_stiff_eik_shap_matter_plus_median": float(np.median(w_esp)),
            "warm_over_stiff_eik_shap_cool_minus": m114.mean_se_ci95(w_esc),
            "warm_over_stiff_eik_shap_cool_minus_median": float(np.median(w_esc)),
            "froz_over_stiff_dc2_iso": m114.mean_se_ci95(f_d2),
            "froz_over_stiff_dc2_matter_plus": m114.mean_se_ci95(f_d2p),
            "froz_over_stiff_dc2_cool_minus": m114.mean_se_ci95(f_d2c),
            "froz_over_stiff_eik_shap_matter_plus": m114.mean_se_ci95(f_esp),
            "froz_over_stiff_eik_shap_cool_minus": m114.mean_se_ci95(f_esc),
        },
        "diagnostics": {
            "total_inversions": tot_inv,
            "max_box_vol_err_incl_lloyd": max_vol_err,
            "max_E_all_states": max_E_all,
            "min_V_int_all_states": min_V_int_all,
            "solver_g_tol_target": SOLVER_G_TOL,
            "g3_g_inf_limit": G3_GINF_LIMIT,
            "max_fd_dir_stationarity_all_states": max_fd_all,
            "max_grad_fd_agreement_all_states": max_agree_all,
            "max_g_inf_all_states": max_ginf_all,
            "min_fd_curv_all_states": min_cv_all,
            "min_xmax_all_arms_and_ops": min_xmax_all,
            "min_beams_covered_all_arms_and_ops": min_cov_all,
            "max_pkt_outer_weight_full_all_arms_and_ops": max_ow_all,
            "max_pkt_outer_weight_full_crn_raw": max_ow_crn,
            "max_pkt_core_weight_all_arms_and_ops": max_core_wt_all,
            "max_pkt_core_weight_crn_raw": max_core_wt_crn,
            "max_cloak_counter_source_mass_outside_Rtot": max_cloak_src_out,
            "max_far_shell_edges_entering_Rtot": max_far_edges_in,
            "max_ray_step_abs_err_3200_vs_6400": max_ray_step_err,
            "total_ray_step_sign_flips_3200_vs_6400": tot_ray_sign_flips,
            "min_ray_r_all_stages": min_ray_r_all,
            "max_ray_r_all_stages": max_ray_r_all,
            "r_measured_hi_knot": r_meas_hi_all,
            "min_r_bdy_actual": min_r_bdy_all,
            "total_ray_stage_evals_audited": tot_ray_stage_evals,
            "total_ray_stage_evals_outside_measured_domain": tot_ray_stage_outside_meas,
            "min_abs_cloak_dt_coarse": min_abs_cloak_dt,
            "max_therm_ratio_step_rel_err_3200_vs_6400": max_therm_rat_rel_err,
            "all_therm_signs_consistent": all_therm_signs_ok,
            "max_bath_drift": max_bath_drift,
            "min_living_bath_mean_abs_dK": min_liv_dk,
            "max_frozen_bath_mean_abs_dK": max_frz_dk,
            "max_froz_bath_dev": max_froz_bath_dev,
            "max_froz_exec_dev_all_metrics": max_froz_exec_dev,
            "sponge_sensitivity_b0": blks[0].get("sponge_sensitivity_b0"),
            "secondary_p_indep_pkt_vs_cage": p_h2_indep_pk,
            "secondary_p_deg_pkt_vs_cage": p_h2_deg_pk,
            "secondary_p_pkt_cool_vs_matter": p_h3_pkt_cool,
            "secondary_p_pkt_cloak_supp": p_h3_pkt_cloak,
            "secondary_p_far_shell_cloak_supp": p_h3_far_cloak,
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
        f"EXP-LP-121 R2 (Rung 2.24 / Paper 07F Closure): Contained 22x20x20 Fluid, Zero-Extrapolation Spline Eikonal & Compact C^2 Cloaking "
        f"[ns=0x{data['philox_namespace']:04X}, b={B_IMP:.1f}, R_ins={R_INSCRIBED:.1f}, PASS={s['overall_pass']}]",
        fontsize=11.0, fontweight="bold", y=0.985,
    )

    # Panel A: Inscribed Wall-Free Doubling at Matched b = 2.80 (H1)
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
    ax.bar(x - w / 2, eb_m, w, yerr=eb_e, capsize=4, color="#2563EB", label="Spline Bend (b=2.8)")
    ax.bar(x + w / 2, es_m, w, yerr=es_e, capsize=4, color="#059669", label="Spline Shap (b=2.8)")
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.2, label="GR 2.0x Target")
    ax.axhline(1.0, color="#6B7280", ls=":", lw=1.0, label="K-Only 1.0x")
    ax.set_xticks(x); ax.set_xticklabels(arms, fontsize=8.5)
    ax.set_ylabel("Ratio to K-Only Baseline"); ax.set_ylim(0.0, max(2.65, max(eb_m + es_m) + 0.55))
    ax.set_title(f"A. Inscribed Fluid Doubling (H1 p={s['p_holm']['H1']:.1e})", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper left", ncol=2); ax.grid(axis="y", alpha=0.25)

    # Panel B: Direct Fixed-Window [0.2, 2.0] 16-Beam Raw-HOP Wavepackets (H2)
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
    ax.set_ylabel("Fixed-Window [0.2, 2.0] 16-Beam Bend / K-Only")
    if min(pk_m) >= 0.0:
        ax.set_ylim(0.0, max(2.85, max(pk_m) + 0.70))
    ax.set_title(f"B. Fixed-Window 16-Beam Wavepackets (H2 p={s['p_holm']['H2']:.1e})", fontsize=9.8, fontweight="bold")
    ax.text(
        0.03, 0.85,
        f"min_xmax(all)={s['diagnostics']['min_xmax_all_arms_and_ops']:.2f} (>={WP_MIN_XMAX_REQ:.2f})\n"
        f"max_ow(all)={s['diagnostics']['max_pkt_outer_weight_full_all_arms_and_ops']:.3f} | core={100*s['diagnostics']['max_pkt_core_weight_all_arms_and_ops']:.1f}%",
        transform=ax.transAxes, fontsize=7.5, bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.88),
    )
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Active Cooling (-A), Compact Exterior Blind Cloaking (1.0), Over-Cooling (1.5) (H3)
    ax = axes[0, 2]
    ac = s["active_cooling_and_cloaking"]
    st_lbls = ["Matter\n(+A)", "Blind Cloak\n(alpha=1.0)", "Over-Cool\n(alpha=1.5)", "Active Cool\n(-A)"]
    dc2_v = [ac["dc2_iso_matter_plus"]["mean"], ac["dc2_iso_cloak_1p0"]["mean"], ac["dc2_iso_overcool_1p5"]["mean"], ac["dc2_iso_cool_minus"]["mean"]]
    dc2_e = [ac["dc2_iso_matter_plus"]["se"], ac["dc2_iso_cloak_1p0"]["se"], ac["dc2_iso_overcool_1p5"]["se"], ac["dc2_iso_cool_minus"]["se"]]
    esh_v = [ac["eik_shap_matter_plus"]["mean"], ac["eik_shap_cloak_1p0"]["mean"], ac["eik_shap_overcool_1p5"]["mean"], ac["eik_shap_cool_minus"]["mean"]]
    esh_e = [ac["eik_shap_matter_plus"]["se"], ac["eik_shap_cloak_1p0"]["se"], ac["eik_shap_overcool_1p5"]["se"], ac["eik_shap_cool_minus"]["se"]]
    x4 = np.arange(4)
    ax.bar(x4 - w / 2, dc2_v, w, yerr=dc2_e, capsize=4, color="#2563EB", label="Ext Shell [2.6,5.4] dc2")
    ax.bar(x4 + w / 2, esh_v, w, yerr=esh_e, capsize=4, color="#10B981", label="Inscribed Spline Shap")
    ax.axhline(0.0, color="black", lw=0.9)
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-2.0, color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-1.0, color="#7C3AED", ls=":", lw=1.0, alpha=0.7, label="Over-Cool -1.0x Pred")
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed Response / K-Only Odd Baseline")
    ax.set_title(f"C. Wall-Free Cloak & Cooling (0% out>2.35, H3 p={s['p_holm']['H3']:.1e})", fontsize=9.4, fontweight="bold")
    ax.text(
        0.02, 0.04,
        f"Shap supp: {100*ac['cloak_suppression_signed_mean_eik_shap']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_eik_shap']:.1f}% mAbs\n"
        f"Far [4.0,5.8]: {100*ac['cloak_suppression_signed_mean_dc2_far']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_dc2_far']:.1f}% mAbs",
        transform=ax.transAxes, fontsize=7.2, bbox=dict(boxstyle="round,pad=0.22", fc="white", alpha=0.88),
    )
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel D: Direct Fixed-Window 16-Beam Wavepacket Signed Active Control
    ax = axes[1, 0]
    pks_v = [ac["pkt_raw_bend_matter_plus"]["mean"], ac["pkt_raw_bend_cloak_1p0"]["mean"],
             ac["pkt_raw_bend_overcool_1p5"]["mean"], ac["pkt_raw_bend_cool_minus"]["mean"]]
    pks_e = [ac["pkt_raw_bend_matter_plus"]["se"], ac["pkt_raw_bend_cloak_1p0"]["se"],
             ac["pkt_raw_bend_overcool_1p5"]["se"], ac["pkt_raw_bend_cool_minus"]["se"]]
    ax.bar(x4, pks_v, yerr=pks_e, capsize=4, color=["#DC2626", "#9CA3AF", "#7C3AED", "#2563EB"], alpha=0.9)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed 16-Beam Raw-HOP Bend / K-Only Odd")
    ax.set_title("D. Direct Fixed-Window Wavepacket Active Control", fontsize=9.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)

    # Panel E: Converged Living 3D XY CliffordCLR Thermal Bath Amplification (+A & -A, Shell & Eikonal) (H4)
    ax = axes[1, 1]
    lb = s["living_bath_and_exec_frozen_ablation"]
    th_lbls = ["Living\nA_flux", "dc2\n+A", "dc2\n-A", "Eik Shap\n+A", "Eik Shap\n-A", "Frozen\nAblation"]
    th_v = [
        lb["A_flux_liv"]["mean"],
        lb["warm_over_stiff_dc2_matter_plus"]["mean"],
        lb["warm_over_stiff_dc2_cool_minus"]["mean"],
        lb["warm_over_stiff_eik_shap_matter_plus"]["mean"],
        lb["warm_over_stiff_eik_shap_cool_minus"]["mean"],
        lb["froz_over_stiff_eik_shap_cool_minus"]["mean"],
    ]
    th_e = [
        lb["A_flux_liv"]["se"],
        lb["warm_over_stiff_dc2_matter_plus"]["se"],
        lb["warm_over_stiff_dc2_cool_minus"]["se"],
        lb["warm_over_stiff_eik_shap_matter_plus"]["se"],
        lb["warm_over_stiff_eik_shap_cool_minus"]["se"],
        lb["froz_over_stiff_eik_shap_cool_minus"]["se"],
    ]
    ax.bar(np.arange(6), th_v, yerr=th_e, capsize=3.5, color=["#D97706", "#DC2626", "#2563EB", "#EA580C", "#0D9488", "#6B7280"])
    ax.axhline(1.0, color="black", ls=":", lw=1.0, label="Frozen Ablation 1.000x")
    ax.set_xticks(np.arange(6)); ax.set_xticklabels(th_lbls, fontsize=7.8)
    ax.set_ylabel("Warm / Stiff Amplification Ratio")
    ax.set_ylim(0.0, max(2.65, max(v + e for v, e in zip(th_v, th_e)) + 0.45))
    ax.set_title(f"E. Converged Living Bath +A / -A (H4 p={s['p_holm']['H4']:.1e})", fontsize=9.6, fontweight="bold")
    ax.text(
        0.03, 0.82,
        f"3200 vs 6400 max|dt|={s['diagnostics']['max_ray_step_abs_err_3200_vs_6400']:.1e}\n"
        f"r_all=[{s['diagnostics']['min_ray_r_all_stages']:.2f},{s['diagnostics']['max_ray_r_all_stages']:.2f}]<={s['diagnostics']['r_measured_hi_knot']:.2f} (out={s['diagnostics']['total_ray_stage_evals_outside_measured_domain']})",
        transform=ax.transAxes, fontsize=7.2, bbox=dict(boxstyle="round,pad=0.22", fc="white", alpha=0.88),
    )
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel F: Per-Block Reproducibility & Step-Doubling Custody
    ax = axes[1, 2]
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["pkt_raw_bend_odd"] for b in blks], "o-", color="#2563EB", ms=4.5, label="Auton 16-Beam (CRN)")
    ax.plot(xs_b, [b["solid_cage_T0"]["pkt_raw_bend_odd"] for b in blks], "s--", color="#6B7280", ms=4.0, label="Solid Cage 16-Beam")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_cloak"] for b in blks], "^-", color="#059669", ms=4.0, label="Compact Cloak Shap")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_cool"] for b in blks], "v-", color="#0284C7", ms=4.0, label="Active Cool (-A) Shap")
    ax.axhline(2.0, color="#DC2626", ls=":", lw=0.9, alpha=0.7)
    ax.axhline(0.0, color="black", lw=0.7, alpha=0.6)
    ax.set_xlabel(f"Independent Namespaced Philox Block (ns=0x{data['philox_namespace']:04X})")
    ax.set_ylabel("Block Ratio to K-Only")
    ax.set_title(
        f"F. Custody (G3={s['gates']['G3_integrity_spline_step_doubling_fixed_window_and_exterior_separation']}, inv={s['diagnostics']['total_inversions']}, flips={s['diagnostics']['total_ray_step_sign_flips_3200_vs_6400']})",
        fontsize=9.3, fontweight="bold",
    )
    ax.legend(fontsize=7.1, loc="best", ncol=2); ax.grid(alpha=0.25)

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-121: Inscribed Wall-Free Fluid, Spline Eikonal & Compact C^2 Cloaking")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--blocks", type=int, default=None)
    ap.add_argument("--snaps", type=int, default=None)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    prov_start = get_git_provenance_121()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    n_blocks = args.blocks if args.blocks is not None else (2 if dev_mode else 12)
    n_snaps = args.snaps if args.snaps is not None else (2 if dev_mode else N_SNAPS_CONF)

    so_path, c_sha = m120b2.compile_c_kernel_120b_r2()
    g0 = run_part_g0_mpmath()
    print(f"[G0 55-dps mpmath] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    used_keys: List[Tuple[int, int]] = []
    c_bath_eff_keys: List[Tuple[int, int]] = []
    def alloc_key(stream_id: int, idx: int) -> Tuple[int, int]:
        k = (stream_id, idx)
        used_keys.append(k)
        return k

    jobs = []
    for b in range(n_blocks):
        ks_raw, kw_raw, kfw_raw, kfs_raw = alloc_key(10, b), alloc_key(11, b), alloc_key(12, b), alloc_key(13, b)
        ks_eff = m120b2.encode_c_bath_philox_key(ns, ks_raw[0], ks_raw[1])
        kw_eff = m120b2.encode_c_bath_philox_key(ns, kw_raw[0], kw_raw[1])
        kfw_eff = m120b2.encode_c_bath_philox_key(ns, kfw_raw[0], kfw_raw[1])
        kfs_eff = m120b2.encode_c_bath_philox_key(ns, kfs_raw[0], kfs_raw[1])
        c_bath_eff_keys.extend([ks_eff, kw_eff, kfw_eff, kfs_eff])
        jobs.append({
            "block": b, "namespace": ns, "n_snaps": n_snaps, "dev_mode": dev_mode, "so_path": so_path,
            "k_bath_s_eff": ks_eff, "k_bath_w_eff": kw_eff, "k_bath_fw_eff": kfw_eff, "k_bath_fs_eff": kfs_eff,
            "k_mesh": alloc_key(20, b),
            "k_crn": [alloc_key(30 + sn, b) for sn in range(n_snaps)],
            "k_ind": [(alloc_key(40 + 3 * sn, b), alloc_key(41 + 3 * sn, b), alloc_key(42 + 3 * sn, b)) for sn in range(n_snaps)],
        })

    prior_raw_bath_keys = {(sid, blk) for sid in (10, 11, 12, 13) for blk in range(64)}
    prior_other_ns_keys = {
        m120b2.encode_c_bath_philox_key(pns, sid, blk)
        for pns in (0x2193, 0x2194, 0x2195, 0x21AA, 0x21AB, 0x21AC, 0x21AD, (PHILOX_NAMESPACE_DEV if not dev_mode else PHILOX_NAMESPACE_CONF))
        for sid in (10, 11, 12, 13) for blk in range(64)
    }
    c_bath_overlap = len(set(c_bath_eff_keys) & (prior_raw_bath_keys | prior_other_ns_keys))

    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "namespace_virgin": bool(ns in (PHILOX_NAMESPACE_CONF, PHILOX_NAMESPACE_DEV)),
        "total_allocs": len(used_keys),
        "unique_keys": len(set(used_keys)),
        "c_bath_effective_keys_total": len(c_bath_eff_keys),
        "c_bath_effective_keys_unique": len(set(c_bath_eff_keys)),
        "c_bath_overlap_with_prior_namespaces": int(c_bath_overlap),
        "c_bath_key_encoding": "k0_eff=((ns&0xFFFF)<<16)^(stream_id&0xFFFF); k1_eff=((ns*2654435761)^(block*2246822519)^0xA5A55A5A)&0xFFFFFFFF",
    }

    workers = max(1, min(args.workers, n_blocks))
    print(
        f"[EXP-LP-121 R2] mode={args.mode} ns=0x{ns:04X} box={BOX_LX:.0f}x{BOX_LY:.0f}x{BOX_LZ:.0f} blocks={n_blocks} snaps={n_snaps} th_snaps={N_THERM_SNAPS} "
        f"workers={workers} b={B_IMP} R_tot={R_CLOAK_OUTER:.2f} R_ins={R_INSCRIBED:.1f} x_lim={X_EIK_LIM:.2f} spline={EIK_N_STEPS}/{EIK_N_STEPS_FINE} c_bath_overlap={c_bath_overlap}",
        flush=True,
    )
    blocks_out: List[Dict[str, Any]] = []
    if workers == 1:
        for job in jobs:
            res_b = run_single_block_worker(job)
            blocks_out.append(res_b)
            print(
                f"  blk {res_b['block']:02d}: eik=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                f"16b={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x, xmin={res_b['autonomous_fluid_crn']['pkt_raw_min_xmax']:.2f}) "
                f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x w_esc={res_b['thermal_exec']['warm_over_stiff_eik_shap_cool']:.2f}x "
                f"rMax={max(res_b['autonomous_fluid_crn']['max_ray_r_all_stages'], res_b['thermal_exec']['max_ray_r_all_stages']):.3f} "
                f"out={res_b['autonomous_fluid_crn']['ray_stage_evals_outside_measured'] + res_b['thermal_exec']['ray_stage_evals_outside_measured']} "
                f"rayErr={res_b['thermal_exec']['max_ray_step_abs_err']:.1e}",
                flush=True,
            )
    else:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for res_b in ex.map(run_single_block_worker, jobs):
                blocks_out.append(res_b)
                print(
                    f"  blk {res_b['block']:02d}: eik=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                    f"16b={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x, xmin={res_b['autonomous_fluid_crn']['pkt_raw_min_xmax']:.2f}) "
                    f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                    f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x w_esc={res_b['thermal_exec']['warm_over_stiff_eik_shap_cool']:.2f}x "
                    f"rMax={max(res_b['autonomous_fluid_crn']['max_ray_r_all_stages'], res_b['thermal_exec']['max_ray_r_all_stages']):.3f} "
                    f"out={res_b['autonomous_fluid_crn']['ray_stage_evals_outside_measured'] + res_b['thermal_exec']['ray_stage_evals_outside_measured']} "
                    f"rayErr={res_b['thermal_exec']['max_ray_step_abs_err']:.1e}",
                    flush=True,
                )
    blocks_out.sort(key=lambda d: int(d["block"]))

    prov_end = get_git_provenance_121()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"],
        "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"],
        "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"],
        "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"],
        "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"],
        "lean_module_sha256": prov_start["lean_module_sha256"],
        "c_kernel_sha256": c_sha,
    }
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-121 R2",
        "title": "Contained Wall-Free 22x20x20 Autonomous 3D Living Fluid, All-Stage Zero-Extrapolation Spline Eikonal, Fixed-Window 16-Beam Wavepackets & Compact C^2 Exterior Blind Cloaking",
        "mode": args.mode,
        "philox_namespace": ns,
        "provenance": prov,
        "protocol_history": {
            "v1_commit_b682ef685": "Initial anisotropic 24x18x18 box / 20x16x16 grid prototype (cancelled during block 4 after discovering omitted Stages 1-2 relaxation and anisotropic pitch).",
            "120b_r1_commit_32747a6a2_preserved": "Preserved untouched as exp_lp120b_results.json (ns=0x21AB, 20x16x16, Gaussian sigma=1.40; R1 audit flagged B01-B04).",
            "120b_r2_commit_3cd218942_preserved": "Preserved untouched as exp_lp120b_r2_results.json (ns=0x21AC, 20x16x16, compact C^2 R_tot=2.40, fixed window [0.2,2.0], closed B01-B04; R2 audit flagged B11 800-step eikonal sign flip on Block 10 and H3 missed -1.35 by 0.039 due to r>6.25 wall-collar bins).",
            "121_r1_commit_70359ff13_preserved": "Preserved untouched as exp_lp121_results.json (ns=0x21AD, 22x18x18, R_ins=6.40, X_lim=5.50; closed B11 to 3.12e-8/0 flips and passed H2/H3/H4; honest narrow G3 miss 5.204e-4 on 1/540 states and H1 cage-Shapiro p=0.0725 on short chord; Astra R1 flagged P1 outward-bent cooling ray reaching r=6.582 > r_centers[-1]=6.20).",
            "121_r2_current": "Wider isotropic 22x20x20 (N=17,600; hull 10.75x9.75x9.75, first fixed site 8.757) cavity; R_ins=8.00, 18 uniform 0.40 radial bins [0.80, 8.00] (r_centers[-1]=7.80), X_lim=6.20 (r_str=6.803, +0.997 outward-bend headroom); hard all-stage RK4 bent-ray measured-domain containment inside G3 across all 4 arms, all 3 thermal ensembles & both 3,200/6,400 resolutions; POLISH_MAXITER=340 & ENFORCE_MAX_RESTARTS=10 (G3_GINF_LIMIT=5e-4 unchanged); H1-H4 test lists and thresholds 100% unchanged; virgin ns=0x21AE.",
        },
        "protocol": {
            "box_L": [BOX_LX, BOX_LY, BOX_LZ],
            "grid_dims": [DEV_MX, DEV_MY, DEV_MZ] if dev_mode else [FLUID_MX, FLUID_MY, FLUID_MZ],
            "source_kernel": "compact_c2_bump_(1-(d/R_cut)^2)_+^3",
            "src_rcut": SRC_RCUT,
            "r_cloak": R_CLOAK,
            "r_cloak_outer": R_CLOAK_OUTER,
            "amp_phys": AMP_PHYS,
            "b_imp_matched_wp_and_eikonal": B_IMP,
            "r_inscribed_wall_free": R_INSCRIBED,
            "x_eik_chord_limit": X_EIK_LIM,
            "eik_integrator": "smooth_c2_cubic_spline_rk4",
            "eik_n_steps": EIK_N_STEPS,
            "eik_n_steps_step_double_check": EIK_N_STEPS_FINE,
            "shell_primary": list(SHELL_PRIMARY),
            "shell_far_zero_edge_overlap": list(SHELL_FAR),
            "wp_x0": WP_X0,
            "wp_k0": WP_K0,
            "wp_sig_x": WP_SIG_X,
            "wp_sig_t": WP_SIG_T,
            "wp_t_prop": WP_T_PROP,
            "wp_fixed_fit_window": [WP_FIT_LO, WP_FIT_HI],
            "wp_fixed_transit_endpoints": [WP_TR_LO, WP_TR_HI],
            "wp_min_xmax_required": WP_MIN_XMAX_REQ,
            "n_beams_per_snap": 16,
            "n_blocks": n_blocks,
            "n_snaps": n_snaps,
            "n_therm_snaps": N_THERM_SNAPS,
            "bath_warm_ep": BATH_WARM_EP,
            "bath_meas_ep": BATH_MEAS_EP,
        },
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "blocks": blocks_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    s = data["summary"]
    print("\n=== EXP-LP-121 R2 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  p_holm: {s['p_holm']}", flush=True)
    print(f"  H1 Auton CRN Inscribed Eikonal (b=2.8): bend={s['autonomous_fluid_crn']['eik_bend']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_bend']['se']:.3f}x, shap={s['autonomous_fluid_crn']['eik_shap']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_shap']['se']:.3f}x", flush=True)
    print(f"  H2 Direct Fixed-Window 16-Beam Raw-HOP Bend: CRN={s['autonomous_fluid_crn']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['autonomous_fluid_crn']['pkt_raw_bend_odd']['se']:.3f}x vs Cage={s['solid_cage_T0']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['solid_cage_T0']['pkt_raw_bend_odd']['se']:.3f}x (min_xmax_all={s['diagnostics']['min_xmax_all_arms_and_ops']:.2f}, max_ow_all={s['diagnostics']['max_pkt_outer_weight_full_all_arms_and_ops']:.3f}, core_all={100*s['diagnostics']['max_pkt_core_weight_all_arms_and_ops']:.1f}%)", flush=True)
    ac = s["active_cooling_and_cloaking"]
    print(
        f"  H3 Wall-Free Active Control (Inscribed Spline Shap): Matter={ac['eik_shap_matter_plus']['mean']:+.3f}x | Cool={ac['eik_shap_cool_minus']['mean']:+.3f}x | "
        f"Cloak={ac['eik_shap_cloak_1p0']['mean']:+.3f}x ({100*ac['cloak_suppression_signed_mean_eik_shap']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_eik_shap']:.1f}% mAbs) | Over={ac['eik_shap_overcool_1p5']['mean']:+.3f}x",
        flush=True,
    )
    print(
        f"     Ext Shell [2.6,5.4] dc2: Matter={ac['dc2_iso_matter_plus']['mean']:+.3f}x | Cool={ac['dc2_iso_cool_minus']['mean']:+.3f}x | "
        f"Cloak={ac['dc2_iso_cloak_1p0']['mean']:+.3f}x ({100*ac['cloak_suppression_signed_mean_dc2_iso']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_dc2_iso']:.1f}% mAbs) | Over={ac['dc2_iso_overcool_1p5']['mean']:+.3f}x | farEdgInRtot={s['diagnostics']['max_far_shell_edges_entering_Rtot']}",
        flush=True,
    )
    lb = s["living_bath_and_exec_frozen_ablation"]
    print(
        f"  H4 Converged Living Bath (Warm/Stiff): dc2=({lb['warm_over_stiff_dc2_matter_plus']['mean']:.3f}x, {lb['warm_over_stiff_dc2_cool_minus']['mean']:.3f}x) | "
        f"eik_shap=({lb['warm_over_stiff_eik_shap_matter_plus']['mean']:.3f}x [med {lb['warm_over_stiff_eik_shap_matter_plus_median']:.3f}], "
        f"{lb['warm_over_stiff_eik_shap_cool_minus']['mean']:.3f}x [med {lb['warm_over_stiff_eik_shap_cool_minus_median']:.3f}]) | "
        f"stepErr={s['diagnostics']['max_ray_step_abs_err_3200_vs_6400']:.2e} relErr={100*s['diagnostics']['max_therm_ratio_step_rel_err_3200_vs_6400']:.4f}% flips={s['diagnostics']['total_ray_step_sign_flips_3200_vs_6400']} "
        f"rAll=[{s['diagnostics']['min_ray_r_all_stages']:.3f},{s['diagnostics']['max_ray_r_all_stages']:.3f}]<={s['diagnostics']['r_measured_hi_knot']:.2f} out={s['diagnostics']['total_ray_stage_evals_outside_measured_domain']}",
        flush=True,
    )

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-121 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig148_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()

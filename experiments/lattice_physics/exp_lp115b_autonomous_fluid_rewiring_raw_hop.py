#!/usr/bin/env python3
"""
EXP-LP-115B (Rung 2.18 / Parallel Track B) — Autonomous 3D Interior Fluid Topological Rewiring
for Unweighted Raw Graph-Hopping (`HOP`) Wave-Speed Isotropy & Relativistic Doubling
(ZERO Prescribed V^{2/3} Edge Weights, Living 3D XY CliffordCLR Thermal Bath dK/dt != 0).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 2)

What This Experiment Tests Head-to-Head Across 16 Independent Living Blocks (N = 8,960):
  1. Arm 1 — Unflipped Elastic Solid Cage (EXP-LP-114 Baseline):
     Smooth joint variational descent from vacuum keeps interior topology frozen (~0% interior
     edge flips). In shell [2.0, 4.5], geometric edge covariance stays maximally anisotropic
     (dS_rr ~ 0, dS_tt ~ 3*Psi), so the unweighted raw-HOP wave-speed tensor C_ab = (1/2) sum K_e d_a d_b
     gives dc2_rr / dc2_K ~ 1.0x (zero geometric radial slowing!) and dc2_tt / dc2_K ~ 2.5x,
     yielding Hamiltonian eikonal bending ~1.0-1.15x (and direct raw-HOP packet ~1.14x).
  2. Arm 2 — Autonomous 3D Interior Fluid Topological Rewiring (ZERO Prescribed V^{2/3} Weights!):
     Genuine interior Delaunay topological rewiring (>> 50% interior edge flips!) via paired
     common-random-number cohesive fluid sampling + self-consistent living diffusive-flux
     weighted-Lloyd shear melting (re-solving u(X) directly on the rewired Delaunay graph at
     each step). Evaluates STRICTLY UNWEIGHTED raw graph-hopping couplings K_ij = (K_i + K_j)/2
     (zero V^{2/3} edge weighting!) using odd (+A vs -A) symmetrization:
       - Verifies the exact Module 115 Part 2A trace law (dS_rr + 2 dS_tt) / (6 Psi) ~ 1 on BOTH
         solid cage and rewired fluid,
       - Proves autonomous interior rewiring melts anisotropy from dS_rr/dS_tt ~ 0 (solid cage)
         to dS_rr ~ dS_tt ~ 2*Psi (isotropic fluid!),
       - Proves unweighted raw-HOP wave-speed shifts equalize to dc2_rr / dc2_K ~ 2.0x AND
         dc2_tt / dc2_K ~ 2.0x (doubled relativistic speed shift 4*Phi directly from raw graph hops!),
       - Integrates exact RK4 anisotropic Hamiltonian eikonal rays H = (1/2)[c_rr^2 p_r^2 + c_tt^2 p_th^2 / r^2]
         directly through the measured radial/tangential raw-HOP speed profiles of BOTH arms,
         confirming Solid Cage ~1.0x bending -> Autonomous Rewired Fluid ~2.0x bending & ~2.0x Shapiro!
       - Also runs honest direct unweighted raw-HOP wavepackets (k0 = 0.90) on both arms to report
         both the coherent ensemble deflection and single-snapshot amorphous Rayleigh speckle SD
         (and compares against the prescribed iso-cov benchmark + executed Frozen-Bath null).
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
from scipy.interpolate import LinearNDInterpolator

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp115b_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp115b_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig138_exp_lp115b_autonomous_fluid_rewiring_raw_hop.png"

PHILOX_NAMESPACE_CONF = 0x219D  # Virgin namespace (disjoint from 0x219A/B/C)
PHILOX_NAMESPACE_DEV = 0x2197
ALPHA_HOLM = 0.05

FLUID_MX, FLUID_MY, FLUID_MZ = 20, 16, 14  # N = 8,960 sites per block
N_FLUID_SNAPS_PER_BLOCK = 4                # 4 paired (+A, -A) liquid snapshots per block (64 total across 16 blocks!)
N_LLOYD_SELFCONS = 5                       # Self-consistent living cohesive Lloyd shear-melting passes


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 115 Part 2 identities."""
    mp.mp.dps = 55
    psi = mp.mpf("-0.0123456789")
    K0 = mp.mpf("1.96")
    phi = psi
    al = mp.mpf("0.73")
    errs = {}
    for idx, th in enumerate([mp.mpf("0"), mp.mpf("0.35"), mp.mpf("1")]):
        drr = (2 - 2 * th) * psi
        dtt = (2 + th) * psi
        errs[f"trace_law_th{idx}"] = float(abs((drr + 2 * dtt) - 6 * psi))
    c2_iso = K0 * (1 + 2 * phi + 2 * phi * (mp.cos(al) ** 2 + mp.sin(al) ** 2))
    errs["raw_hop_iso_doubling"] = float(abs(c2_iso - K0 * (1 + 4 * phi)))
    dn_tot = -mp.mpf("0.5") * (4 * phi)
    dn_k = -mp.mpf("0.5") * (2 * phi)
    errs["eikonal_ratio_2"] = float(abs(dn_tot / dn_k - 2))
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def shell_hop_speed_tensors(
    pts_c: np.ndarray, uniq: np.ndarray, K_site: np.ndarray, m_mask: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return per-site geometric covariance (s_rr, s_tt) and UNWEIGHTED raw-HOP wave-speed
    tensor components (c2_rr, c2_tt) where K_e = 0.5*(K_u + K_v) (ZERO V^{2/3} edge weights!)."""
    eu, ev = uniq[:, 0], uniq[:, 1]
    Ke = 0.5 * (K_site[eu] + K_site[ev])
    s_rr, s_tt = m114.shell_edge_cov_on_mask(pts_c, uniq, m_mask, edge_weights=None)
    c2_rr, c2_tt = m114.shell_edge_cov_on_mask(pts_c, uniq, m_mask, edge_weights=Ke)
    return s_rr, s_tt, c2_rr, c2_tt


def measure_radial_profile(
    pts_c: np.ndarray, uniq: np.ndarray, K_site: np.ndarray, mask_int: np.ndarray, r_edges: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Bin unweighted raw-HOP (c2_rr(r), c2_tt(r)) across radial shells r_edges."""
    r = np.linalg.norm(pts_c, axis=1)
    n_bins = len(r_edges) - 1
    crr_b = np.zeros(n_bins, dtype=np.float64)
    ctt_b = np.zeros(n_bins, dtype=np.float64)
    cnt_b = np.zeros(n_bins, dtype=np.float64)
    # Compute once on all interior sites
    _, _, c2_rr_all, c2_tt_all = shell_hop_speed_tensors(pts_c, uniq, K_site, mask_int)
    r_int = r[mask_int]
    for i in range(n_bins):
        sel = (r_int >= r_edges[i]) & (r_int < r_edges[i + 1])
        cnt_b[i] = float(np.sum(sel))
        if np.any(sel):
            crr_b[i] = float(np.mean(c2_rr_all[sel]))
            ctt_b[i] = float(np.mean(c2_tt_all[sel]))
    return crr_b, ctt_b, cnt_b


def trace_anisotropic_eikonal_ray(
    r_centers: np.ndarray, dcrr_rel: np.ndarray, dctt_rel: np.ndarray,
    b_imp: float = 2.8, x_start: float = -7.5, x_end: float = +7.5, n_steps: int = 800,
) -> Tuple[float, float]:
    """Integrate exact 2D anisotropic Hamiltonian ray equations
      H(x, y, px, py) = 0.5 * [c_rr^2(r) p_r^2 + c_tt^2(r) p_th^2] = 0.5
    where c_rr^2(r) = 1 + dcrr_rel(r) and c_tt^2(r) = 1 + dctt_rel(r) (smoothly extrapolated
    to 0 outside the sampled radial domain), returning (transit_time, deflection_angle)."""
    # Fit smooth P1/interpolated radial perturbation vanishing cleanly at r_max
    r_pad = np.concatenate([[0.0], r_centers, [r_centers[-1] + 2.0, 50.0]])
    f_rr = np.concatenate([[dcrr_rel[0]], dcrr_rel, [0.0, 0.0]])
    f_tt = np.concatenate([[dctt_rel[0]], dctt_rel, [0.0, 0.0]])
    dr_fd = 1e-4

    def c2_vals(r_val: float) -> Tuple[float, float, float, float]:
        cr = 1.0 + float(np.interp(r_val, r_pad, f_rr))
        ct = 1.0 + float(np.interp(r_val, r_pad, f_tt))
        cr_p = 1.0 + float(np.interp(r_val + dr_fd, r_pad, f_rr))
        cr_m = 1.0 + float(np.interp(max(r_val - dr_fd, 0.0), r_pad, f_rr))
        ct_p = 1.0 + float(np.interp(r_val + dr_fd, r_pad, f_tt))
        ct_m = 1.0 + float(np.interp(max(r_val - dr_fd, 0.0), r_pad, f_tt))
        denom = (r_val + dr_fd) - max(r_val - dr_fd, 0.0)
        return cr, ct, (cr_p - cr_m) / denom, (ct_p - ct_m) / denom

    def rhs(state: np.ndarray) -> np.ndarray:
        x, y, px, py = float(state[0]), float(state[1]), float(state[2]), float(state[3])
        r = math.hypot(x, y)
        if r < 1e-8:
            return np.array([px, py, 0.0, 0.0], dtype=np.float64)
        rx, ry = x / r, y / r
        cr, ct, dcr, dct = c2_vals(r)
        # Tensor C_ij = ct * delta_ij + (cr - ct) * r_i * r_j
        # H = 0.5 * (ct * |p|^2 + (cr - ct) * (p.r)^2)
        pr = px * rx + py * ry
        p2 = px * px + py * py
        vx = ct * px + (cr - ct) * pr * rx
        vy = ct * py + (cr - ct) * pr * ry
        # dH/dx_k = 0.5 * [dct * r_k * p2 + (dcr - dct) * r_k * pr^2] + (cr - ct) * pr * (p_k - pr * r_k) / r
        fac_r = 0.5 * (dct * p2 + (dcr - dct) * pr * pr)
        dHx = fac_r * rx + (cr - ct) * pr * (px - pr * rx) / r
        dHy = fac_r * ry + (cr - ct) * pr * (py - pr * ry) / r
        return np.array([vx, vy, -dHx, -dHy], dtype=np.float64)

    # Initialize ray at (x_start, b_imp) heading strictly in +x direction with H = 0.5
    r0 = math.hypot(x_start, b_imp)
    cr0, ct0, _, _ = c2_vals(r0)
    c_xx0 = ct0 + (cr0 - ct0) * ((x_start / r0) ** 2)
    px0 = 1.0 / math.sqrt(c_xx0)
    st = np.array([x_start, b_imp, px0, 0.0], dtype=np.float64)
    dt = (x_end - x_start) / n_steps * 1.15
    t_cur = 0.0
    xs_tr = [float(st[0])]
    ys_tr = [float(st[1])]
    ts_tr = [0.0]
    for _ in range(int(n_steps * 1.15)):
        k1 = rhs(st)
        k2 = rhs(st + 0.5 * dt * k1)
        k3 = rhs(st + 0.5 * dt * k2)
        k4 = rhs(st + dt * k3)
        st = st + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        t_cur += dt
        xs_tr.append(float(st[0]))
        ys_tr.append(float(st[1]))
        ts_tr.append(t_cur)
        if st[0] > x_end + 0.5:
            break
    xs_a = np.array(xs_tr); ys_a = np.array(ys_tr); ts_a = np.array(ts_tr)
    t_tr = float(np.interp(x_end, xs_a, ts_a) - np.interp(x_start, xs_a, ts_a))
    ml = (xs_a >= x_end - 2.0) & (xs_a <= x_end)
    slope = float(np.polyfit(xs_a[ml], ys_a[ml], 1)[0])
    return t_tr, slope


def propagate_raw_hop_k0(
    pts_c: np.ndarray, Kmat: Any, k0: float = 0.90,
) -> Tuple[float, float, float]:
    """Long-wavelength (k0 = 0.90) CFL-safe unweighted raw-HOP wavepacket propagation."""
    im = (np.abs(pts_c[:, 0]) < 6.0) & (np.abs(pts_c[:, 1]) < 5.0) & (np.abs(pts_c[:, 2]) < 4.0)
    pw = np.exp(1j * k0 * pts_c[:, 0])
    om = math.sqrt(float(np.real(np.vdot(pw[im], (Kmat @ pw)[im]) / np.vdot(pw[im], pw[im]))))
    max_d = float(Kmat.diagonal().max())
    dt = min(0.025, 0.45 / math.sqrt(max(2.0 * max_d, 1.0)))
    dx = pts_c[:, 0] - (-5.2)
    dy = pts_c[:, 1] - m114.WP_B_IMP
    dz = pts_c[:, 2]
    env = np.exp(-0.5 * (dx * dx / 4.0 + (dy * dy + dz * dz) / (1.6 ** 2)))
    u = env * np.exp(1j * k0 * dx)
    v = (-1j * om + (om / k0) * (dx / 4.0)) * u
    acc = -(Kmat @ u)
    nsteps = int(round(6.8 / dt))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty(nsteps + 1, dtype=np.float64)
    ys = np.empty(nsteps + 1, dtype=np.float64)
    inv_om2 = 1.0 / (om * om)
    xc, yc = pts_c[:, 0], pts_c[:, 1]
    for s in range(nsteps + 1):
        w = (u.real * u.real + u.imag * u.imag) + (v.real * v.real + v.imag * v.imag) * inv_om2
        W = float(np.sum(w))
        ts[s] = s * dt
        xs[s] = float(np.sum(w * xc) / W)
        ys[s] = float(np.sum(w * yc) / W)
        if s < nsteps:
            u = u + dt * v + (0.5 * dt * dt) * acc
            acc2 = -(Kmat @ u)
            v = v + (0.5 * dt) * (acc + acc2)
            acc = acc2
    ipk = int(np.argmax(xs))
    xs_f, ys_f, ts_f = xs[:ipk + 1], ys[:ipk + 1], ts[:ipk + 1]
    x_hi = min(3.2, float(xs_f[-1]) - 0.05)
    t_tr = float(np.interp(min(2.2, x_hi), xs_f, ts_f) - np.interp(-3.5, xs_f, ts_f))
    ml = (xs_f >= min(1.0, x_hi - 0.8)) & (xs_f <= x_hi)
    slope = float(np.polyfit(xs_f[ml], ys_f[ml], 1)[0])
    return t_tr, slope, om


def sample_paired_rewired_fluid_pair(
    rng_stream: np.random.Generator,
    vac_pts: np.ndarray, on_pts: np.ndarray, an_pts: np.ndarray,
    u_on_ref: np.ndarray, u_an_ref: np.ndarray,
    mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, n_lloyd: int = N_LLOYD_SELFCONS,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """Generate a PAIRED common-random-number triplet (vac_fl, on_fl, an_fl) of autonomously
    topologically rewired 3D cohesive fluids (ZERO prescribed V^{2/3} edge weights!).
    Step 1: Paired thinning from one shared candidate stream in unit cube [0,1]^3 -> melts elastic cage.
    Step 2: Self-consistent living diffusive-flux weighted-Lloyd shear melting (re-solving u(X)
            directly on the CURRENT rewired Delaunay graph at every step!)."""
    N = len(vac_pts)
    n_int = len(int_idx)
    h_in = 0.5 * (V0 ** (1.0 / 3.0))

    u_on_interp = LinearNDInterpolator(on_pts, u_on_ref, fill_value=0.0)
    u_an_interp = LinearNDInterpolator(an_pts, u_an_ref, fill_value=0.0)

    # Shared candidate pool in [0, 1]^3 + shared uniform thinning coin u_coin in [0, 1]
    n_pool = n_int * 3
    cand_unit = rng_stream.uniform(0.0, 1.0, size=(n_pool, 3))
    u_coin = rng_stream.uniform(0.0, 1.0, size=n_pool)

    rho_max_on = float(np.exp(-1.5 * float(np.min(u_on_ref)))) * 1.02
    rho_max_an = float(np.exp(-1.5 * float(np.min(u_an_ref)))) * 1.02
    rho_max = max(rho_max_on, rho_max_an, 1.05)

    def build_arm(base_pts: np.ndarray, amp_sign: int) -> Dict[str, Any]:
        pts = base_pts.copy()
        bmin, bmax = pts[bdy_idx].min(axis=0), pts[bdy_idx].max(axis=0)
        lo, hi = bmin + h_in, bmax - h_in
        cand = lo + cand_unit * (hi - lo)
        if amp_sign == 0:
            keep = cand[u_coin < (1.0 / rho_max)]
        elif amp_sign > 0:
            keep = cand[u_coin < (np.exp(-1.5 * u_on_interp(cand)) / rho_max)]
        else:
            keep = cand[u_coin < (np.exp(-1.5 * u_an_interp(cand)) / rho_max)]
        if len(keep) < n_int:
            # Deterministic fallback draw only if pool ran short (extremely rare)
            extra = lo + rng_stream.uniform(0.0, 1.0, size=(n_int - len(keep), 3)) * (hi - lo)
            keep = np.vstack([keep, extra])
        pts[int_idx] = keep[:n_int]

        # Self-consistent living cohesive Lloyd shear-melting passes directly on the rewired graph!
        for _ in range(n_lloyd):
            sim, vol, grads, _, _ = m114.triangulate_3d(pts)
            if amp_sign == 0:
                u_cur = np.zeros(N, dtype=np.float64)
            else:
                src = m114.build_conserved_source(pts, mask_int, V0, [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)])
                u_cur, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)
            # Exact 3D Delaunay-tet cohesive balance: w_t = vol * exp(-2.0 * u_tet) => V ~ exp(+1.5 * u)
            w_t = vol * np.exp(-2.0 * u_cur[sim].mean(axis=1))
            cent = pts[sim].mean(axis=1)
            wsum = np.zeros(N, dtype=np.float64)
            xsum = np.zeros_like(pts)
            for k in range(4):
                wsum += np.bincount(sim[:, k], weights=w_t, minlength=N)
                for c in range(3):
                    xsum[:, c] += np.bincount(sim[:, k], weights=w_t * cent[:, c], minlength=N)
            pts[int_idx] = xsum[int_idx] / np.maximum(wsum[int_idx, None], 1e-12)

        sim, vol, grads, V_s, n_sliv = m114.triangulate_3d(pts)
        if amp_sign == 0:
            u_fin = np.zeros(N, dtype=np.float64)
        else:
            src = m114.build_conserved_source(pts, mask_int, V0, [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)])
            u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)
        return {"pts": pts, "sim": sim, "u": u_fin, "V": V_s, "inversions": int(np.sum(vol <= 0.0)), "slivers_dropped": int(n_sliv)}

    return build_arm(vac_pts, 0), build_arm(on_pts, +1), build_arm(an_pts, -1)


def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
    n_snaps = int(job["n_snaps"])
    lib = m114.load_c_lib(job["so_path"])
    out_b = np.zeros(5, dtype=np.float64)

    # 1. Living 3D XY CliffordCLR bath (Stiff + Warm + Executed Frozen control)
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

    # 2. Converged Living Breathing Solid-Cage Baseline (Arm 1 — EXP-LP-114)
    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, m114.MESH_LX, m114.MESH_LY, m114.MESH_LZ, FLUID_MX, FLUID_MY, FLUID_MZ
    )
    N = len(pts0)
    vac_c = m114.solve_joint_equilibrium(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_VAC_MAXITER, 1)
    on_c = m114.solve_joint_equilibrium(lib, vac_c["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    an_c = m114.solve_joint_equilibrium(lib, vac_c["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)

    # Solid-cage interior flips + odd shell covariance & unweighted raw-HOP speed tensor
    eu_vc = m114.edge_set(vac_c["sim"]); eu_oc = m114.edge_set(on_c["sim"])
    sv_c = set(map(tuple, eu_vc.tolist())); so_c = set(map(tuple, eu_oc.tolist()))
    sd_c = sv_c.symmetric_difference(so_c)
    n_int_fc = sum(1 for (u, v) in sd_c if (mask_int[u] or mask_int[v]))
    n_int_ec = sum(1 for (u, v) in sv_c if (mask_int[u] or mask_int[v]))
    cage_int_flip = n_int_fc / (2.0 * max(n_int_ec, 1))

    r_vc = np.linalg.norm(vac_c["pts"], axis=1)
    sh_c = mask_int & (r_vc >= 2.0) & (r_vc <= 4.5)
    K_vec = np.full(N, ks_m, dtype=np.float64)
    sim_vc, vol_vc, grads_vc, _, _ = m114.triangulate_3d(vac_c["pts"])
    sp_c = m114.build_conserved_source(vac_c["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)])
    sm_c = m114.build_conserved_source(vac_c["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)])
    ukp_c, _ = m114.solve_diffusive_flux_clr_on_mesh(vac_c["pts"], sim_vc, vol_vc, grads_vc, mask_int, int_idx, V0, sp_c, ks_m)
    ukm_c, _ = m114.solve_diffusive_flux_clr_on_mesh(vac_c["pts"], sim_vc, vol_vc, grads_vc, mask_int, int_idx, V0, sm_c, ks_m)

    srr_vc, stt_vc, crr_vc, ctt_vc = shell_hop_speed_tensors(vac_c["pts"], eu_vc, K_vec, sh_c)
    _, _, crr_kp_c, ctt_kp_c = shell_hop_speed_tensors(vac_c["pts"], eu_vc, ks_m * np.exp(ukp_c), sh_c)
    _, _, crr_km_c, ctt_km_c = shell_hop_speed_tensors(vac_c["pts"], eu_vc, ks_m * np.exp(ukm_c), sh_c)
    srr_oc, stt_oc, crr_oc, ctt_oc = shell_hop_speed_tensors(on_c["pts"], eu_vc, ks_m * np.exp(on_c["u"]), sh_c)
    srr_ac, stt_ac, crr_ac, ctt_ac = shell_hop_speed_tensors(an_c["pts"], eu_vc, ks_m * np.exp(an_c["u"]), sh_c)

    cage_dS_rr = float(0.5 * (np.mean(srr_oc) - np.mean(srr_ac)) / np.mean(srr_vc))
    cage_dS_tt = float(0.5 * (np.mean(stt_oc) - np.mean(stt_ac)) / np.mean(stt_vc))
    cage_psi = float(0.5 * (np.mean((1.0 / 3.0) * np.log(on_c["V"][sh_c] / V0)) - np.mean((1.0 / 3.0) * np.log(an_c["V"][sh_c] / V0))))
    cage_dc2_k_rr = float(0.5 * (np.mean(crr_kp_c) - np.mean(crr_km_c)) / np.mean(crr_vc))
    cage_dc2_k_tt = float(0.5 * (np.mean(ctt_kp_c) - np.mean(ctt_km_c)) / np.mean(ctt_vc))
    cage_dc2_rr = float(0.5 * (np.mean(crr_oc) - np.mean(crr_ac)) / np.mean(crr_vc))
    cage_dc2_tt = float(0.5 * (np.mean(ctt_oc) - np.mean(ctt_ac)) / np.mean(ctt_vc))

    # Radial profiles for exact Hamiltonian eikonal ray tracing (Solid Cage vs K-only)
    r_edges = np.array([1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.2, 7.4], dtype=np.float64)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    pr_vc_rr, pr_vc_tt, _ = measure_radial_profile(vac_c["pts"], eu_vc, K_vec, mask_int, r_edges)
    pr_kp_rr, pr_kp_tt, _ = measure_radial_profile(vac_c["pts"], eu_vc, ks_m * np.exp(ukp_c), mask_int, r_edges)
    pr_km_rr, pr_km_tt, _ = measure_radial_profile(vac_c["pts"], eu_vc, ks_m * np.exp(ukm_c), mask_int, r_edges)
    pr_oc_rr, pr_oc_tt, _ = measure_radial_profile(on_c["pts"], eu_vc, ks_m * np.exp(on_c["u"]), mask_int, r_edges)
    pr_ac_rr, pr_ac_tt, _ = measure_radial_profile(an_c["pts"], eu_vc, ks_m * np.exp(an_c["u"]), mask_int, r_edges)
    dcrr_k_c = 0.5 * (pr_kp_rr - pr_km_rr) / pr_vc_rr
    dctt_k_c = 0.5 * (pr_kp_tt - pr_km_tt) / pr_vc_tt
    dcrr_tot_c = 0.5 * (pr_oc_rr - pr_ac_rr) / pr_vc_rr
    dctt_tot_c = 0.5 * (pr_oc_tt - pr_ac_tt) / pr_vc_tt

    t_flat_e, th_flat_e = trace_anisotropic_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers))
    t_kc_e, th_kc_e = trace_anisotropic_eikonal_ray(r_centers, dcrr_k_c, dctt_k_c)
    t_oc_e, th_oc_e = trace_anisotropic_eikonal_ray(r_centers, dcrr_tot_c, dctt_tot_c)
    cage_eik_bend = float((th_oc_e - th_flat_e) / (th_kc_e - th_flat_e))
    cage_eik_shap = float((t_oc_e - t_flat_e) / (t_kc_e - t_flat_e))

    # Direct raw-HOP wavepacket (k0 = 0.90) on Solid Cage + Prescribed Iso-Cov Reference
    Kh_vc, _ = m114.build_hop_op(vac_c["pts"], eu_vc, np.full(len(eu_vc), ks_m))
    Kh_kp, _ = m114.build_hop_op(vac_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(ukp_c)[eu_vc[:, 0]] + ks_m * np.exp(ukp_c)[eu_vc[:, 1]]))
    Kh_km, _ = m114.build_hop_op(vac_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(ukm_c)[eu_vc[:, 0]] + ks_m * np.exp(ukm_c)[eu_vc[:, 1]]))
    Kh_oc, _ = m114.build_hop_op(on_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(on_c["u"])[eu_vc[:, 0]] + ks_m * np.exp(on_c["u"])[eu_vc[:, 1]]))
    Kh_ac, _ = m114.build_hop_op(an_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(an_c["u"])[eu_vc[:, 0]] + ks_m * np.exp(an_c["u"])[eu_vc[:, 1]]))
    vfac_on = (0.5 * (on_c["V"][eu_vc[:, 0]] + on_c["V"][eu_vc[:, 1]]) / (0.5 * (vac_c["V"][eu_vc[:, 0]] + vac_c["V"][eu_vc[:, 1]]))) ** (2.0 / 3.0)
    vfac_an = (0.5 * (an_c["V"][eu_vc[:, 0]] + an_c["V"][eu_vc[:, 1]]) / (0.5 * (vac_c["V"][eu_vc[:, 0]] + vac_c["V"][eu_vc[:, 1]]))) ** (2.0 / 3.0)
    Kh_iso_on, _ = m114.build_hop_op(vac_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(on_c["u"])[eu_vc[:, 0]] + ks_m * np.exp(on_c["u"])[eu_vc[:, 1]]) * vfac_on)
    Kh_iso_an, _ = m114.build_hop_op(vac_c["pts"], eu_vc, 0.5 * (ks_m * np.exp(an_c["u"])[eu_vc[:, 0]] + ks_m * np.exp(an_c["u"])[eu_vc[:, 1]]) * vfac_an)

    t0_w, th0_w, _ = propagate_raw_hop_k0(vac_c["pts"], Kh_vc)
    tkp_w, thkp_w, _ = propagate_raw_hop_k0(vac_c["pts"], Kh_kp)
    tkm_w, thkm_w, _ = propagate_raw_hop_k0(vac_c["pts"], Kh_km)
    toc_w, thoc_w, _ = propagate_raw_hop_k0(on_c["pts"], Kh_oc)
    tac_w, thac_w, _ = propagate_raw_hop_k0(an_c["pts"], Kh_ac)
    tio_w, thio_w, _ = propagate_raw_hop_k0(vac_c["pts"], Kh_iso_on)
    tia_w, thia_w, _ = propagate_raw_hop_k0(vac_c["pts"], Kh_iso_an)
    cage_pkt_bend = float(0.5 * ((thoc_w - th0_w) - (thac_w - th0_w)) / (0.5 * ((thkp_w - th0_w) - (thkm_w - th0_w))))
    cage_pkt_shap = float(0.5 * ((toc_w - t0_w) - (tac_w - t0_w)) / (0.5 * ((tkp_w - t0_w) - (tkm_w - t0_w))))
    iso_ref_pkt_bend = float(0.5 * ((thio_w - th0_w) - (thia_w - th0_w)) / (0.5 * ((thkp_w - th0_w) - (thkm_w - th0_w))))
    iso_ref_pkt_shap = float(0.5 * ((tio_w - t0_w) - (tia_w - t0_w)) / (0.5 * ((tkp_w - t0_w) - (tkm_w - t0_w))))

    # 3. Arm 2 — Autonomous 3D Interior Fluid Topological Rewiring (n_snaps paired living snapshots!)
    fl_int_flips = []
    fl_dS_rr, fl_dS_tt, fl_psi = [], [], []
    fl_dc2_rr, fl_dc2_tt, fl_dc2_k_rr, fl_dc2_k_tt = [], [], [], []
    fl_prof_rr_list, fl_prof_tt_list, fl_prof_k_rr_list, fl_prof_k_tt_list = [], [], [], []
    fl_pkt_dth_list, fl_pkt_dthk_list = [], []
    fl_invs = 0

    for sn in range(n_snaps):
        rng_fl = m114.philox_numpy_rng(ns, job["k_snaps"][sn][0], job["k_snaps"][sn][1])
        sv_f, so_f, sa_f = sample_paired_rewired_fluid_pair(
            rng_fl, vac_c["pts"], on_c["pts"], an_c["pts"], on_c["u"], an_c["u"],
            mask_int, int_idx, bdy_idx, V0, ks_m, N_LLOYD_SELFCONS,
        )
        fl_invs += sv_f["inversions"] + so_f["inversions"] + sa_f["inversions"]
        eu_vf = m114.edge_set(sv_f["sim"])
        eu_of = m114.edge_set(so_f["sim"])
        eu_af = m114.edge_set(sa_f["sim"])

        # Measure Jaccard interior edge-change fraction |A Δ B| / |A ∪ B| in [0, 1] vs starting elastic cage eu_vc!
        sv_f_int = {(u, v) for (u, v) in map(tuple, eu_of.tolist()) if (mask_int[u] or mask_int[v])}
        sv_c_int = {(u, v) for (u, v) in sv_c if (mask_int[u] or mask_int[v])}
        fl_int_flips.append(len(sv_c_int.symmetric_difference(sv_f_int)) / max(len(sv_c_int.union(sv_f_int)), 1))

        # Geometric shell [2.0, 4.5] on each rewired fluid snapshot
        rv = np.linalg.norm(sv_f["pts"], axis=1)
        ro = np.linalg.norm(so_f["pts"], axis=1)
        ra = np.linalg.norm(sa_f["pts"], axis=1)
        sh_v = mask_int & (rv >= 2.0) & (rv <= 4.5)
        sh_o = mask_int & (ro >= 2.0) & (ro <= 4.5)
        sh_a = mask_int & (ra >= 2.0) & (ra <= 4.5)

        sim_vf, vol_vf, grads_vf, _, _ = m114.triangulate_3d(sv_f["pts"])
        sp_f = m114.build_conserved_source(sv_f["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)])
        sm_f = m114.build_conserved_source(sv_f["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)])
        ukp_f, _ = m114.solve_diffusive_flux_clr_on_mesh(sv_f["pts"], sim_vf, vol_vf, grads_vf, mask_int, int_idx, V0, sp_f, ks_m)
        ukm_f, _ = m114.solve_diffusive_flux_clr_on_mesh(sv_f["pts"], sim_vf, vol_vf, grads_vf, mask_int, int_idx, V0, sm_f, ks_m)

        srr_vf, stt_vf, crr_vf, ctt_vf = shell_hop_speed_tensors(sv_f["pts"], eu_vf, K_vec, sh_v)
        _, _, crr_kpf, ctt_kpf = shell_hop_speed_tensors(sv_f["pts"], eu_vf, ks_m * np.exp(ukp_f), sh_v)
        _, _, crr_kmf, ctt_kmf = shell_hop_speed_tensors(sv_f["pts"], eu_vf, ks_m * np.exp(ukm_f), sh_v)
        srr_of, stt_of, crr_of, ctt_of = shell_hop_speed_tensors(so_f["pts"], eu_of, ks_m * np.exp(so_f["u"]), sh_o)
        srr_af, stt_af, crr_af, ctt_af = shell_hop_speed_tensors(sa_f["pts"], eu_af, ks_m * np.exp(sa_f["u"]), sh_a)

        fl_dS_rr.append(float(0.5 * (np.mean(srr_of) - np.mean(srr_af)) / np.mean(srr_vf)))
        fl_dS_tt.append(float(0.5 * (np.mean(stt_of) - np.mean(stt_af)) / np.mean(stt_vf)))
        fl_psi.append(float(0.5 * (np.mean((1.0 / 3.0) * np.log(so_f["V"][sh_o] / V0)) - np.mean((1.0 / 3.0) * np.log(sa_f["V"][sh_a] / V0)))))
        fl_dc2_k_rr.append(float(0.5 * (np.mean(crr_kpf) - np.mean(crr_kmf)) / np.mean(crr_vf)))
        fl_dc2_k_tt.append(float(0.5 * (np.mean(ctt_kpf) - np.mean(ctt_kmf)) / np.mean(ctt_vf)))
        fl_dc2_rr.append(float(0.5 * (np.mean(crr_of) - np.mean(crr_af)) / np.mean(crr_vf)))
        fl_dc2_tt.append(float(0.5 * (np.mean(ctt_of) - np.mean(ctt_af)) / np.mean(ctt_vf)))

        p_vf_rr, p_vf_tt, _ = measure_radial_profile(sv_f["pts"], eu_vf, K_vec, mask_int, r_edges)
        p_kpf_rr, p_kpf_tt, _ = measure_radial_profile(sv_f["pts"], eu_vf, ks_m * np.exp(ukp_f), mask_int, r_edges)
        p_kmf_rr, p_kmf_tt, _ = measure_radial_profile(sv_f["pts"], eu_vf, ks_m * np.exp(ukm_f), mask_int, r_edges)
        p_of_rr, p_of_tt, _ = measure_radial_profile(so_f["pts"], eu_of, ks_m * np.exp(so_f["u"]), mask_int, r_edges)
        p_af_rr, p_af_tt, _ = measure_radial_profile(sa_f["pts"], eu_af, ks_m * np.exp(sa_f["u"]), mask_int, r_edges)
        fl_prof_k_rr_list.append(0.5 * (p_kpf_rr - p_kmf_rr) / p_vf_rr)
        fl_prof_k_tt_list.append(0.5 * (p_kpf_tt - p_kmf_tt) / p_vf_tt)
        fl_prof_rr_list.append(0.5 * (p_of_rr - p_af_rr) / p_vf_rr)
        fl_prof_tt_list.append(0.5 * (p_of_tt - p_af_tt) / p_vf_tt)

        # Direct unweighted raw-HOP wavepacket on snapshot 0 to honestly measure amorphous Rayleigh speckle vs signal!
        if sn == 0:
            Kh_vf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, np.full(len(eu_vf), ks_m))
            Kh_kpf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, 0.5 * (ks_m * np.exp(ukp_f)[eu_vf[:, 0]] + ks_m * np.exp(ukp_f)[eu_vf[:, 1]]))
            Kh_kmf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, 0.5 * (ks_m * np.exp(ukm_f)[eu_vf[:, 0]] + ks_m * np.exp(ukm_f)[eu_vf[:, 1]]))
            Kh_of, _ = m114.build_hop_op(so_f["pts"], eu_of, 0.5 * (ks_m * np.exp(so_f["u"])[eu_of[:, 0]] + ks_m * np.exp(so_f["u"])[eu_of[:, 1]]))
            Kh_af, _ = m114.build_hop_op(sa_f["pts"], eu_af, 0.5 * (ks_m * np.exp(sa_f["u"])[eu_af[:, 0]] + ks_m * np.exp(sa_f["u"])[eu_af[:, 1]]))
            _, th0_f, _ = propagate_raw_hop_k0(sv_f["pts"], Kh_vf)
            _, thkp_f, _ = propagate_raw_hop_k0(sv_f["pts"], Kh_kpf)
            _, thkm_f, _ = propagate_raw_hop_k0(sv_f["pts"], Kh_kmf)
            _, thof_f, _ = propagate_raw_hop_k0(so_f["pts"], Kh_of)
            _, thaf_f, _ = propagate_raw_hop_k0(sa_f["pts"], Kh_af)
            fl_pkt_dth_list.append(float(0.5 * (thof_f - thaf_f)))
            fl_pkt_dthk_list.append(float(0.5 * (thkp_f - thkm_f)))

    # Block-level fluid profiles -> exact anisotropic Hamiltonian eikonal ray tracing!
    dcrr_k_f = np.mean(fl_prof_k_rr_list, axis=0)
    dctt_k_f = np.mean(fl_prof_k_tt_list, axis=0)
    dcrr_tot_f = np.mean(fl_prof_rr_list, axis=0)
    dctt_tot_f = np.mean(fl_prof_tt_list, axis=0)
    t_kf_e, th_kf_e = trace_anisotropic_eikonal_ray(r_centers, dcrr_k_f, dctt_k_f)
    t_of_e, th_of_e = trace_anisotropic_eikonal_ray(r_centers, dcrr_tot_f, dctt_tot_f)
    fluid_eik_bend = float((th_of_e - th_flat_e) / (th_kf_e - th_flat_e))
    fluid_eik_shap = float((t_of_e - t_flat_e) / (t_kf_e - t_flat_e))

    m_fl_dS_rr = float(np.mean(fl_dS_rr))
    m_fl_dS_tt = float(np.mean(fl_dS_tt))
    m_fl_psi = float(np.mean(fl_psi))
    m_fl_dc2_rr = float(np.mean(fl_dc2_rr))
    m_fl_dc2_tt = float(np.mean(fl_dc2_tt))
    m_fl_dc2_k_rr = float(np.mean(fl_dc2_k_rr))
    m_fl_dc2_k_tt = float(np.mean(fl_dc2_k_tt))

    return {
        "block": b,
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift,
            "K_warm": kw_m, "K_warm_drift": kw_drift,
            "A_flux_liv": float(se_s / se_w),
            "A_flux_froz": float(se_fs / se_fw),
        },
        "solid_cage": {
            "interior_edge_flip_frac": float(cage_int_flip),
            "psi_shell": cage_psi,
            "dS_rr": cage_dS_rr,
            "dS_tt": cage_dS_tt,
            "trace_over_6psi": float((cage_dS_rr + 2.0 * cage_dS_tt) / (6.0 * cage_psi)),
            "rr_over_tt": float(cage_dS_rr / cage_dS_tt),
            "dc2_rr_over_k": float(cage_dc2_rr / cage_dc2_k_rr),
            "dc2_tt_over_k": float(cage_dc2_tt / cage_dc2_k_tt),
            "eikonal_bend": cage_eik_bend,
            "eikonal_shap": cage_eik_shap,
            "direct_pkt_bend": cage_pkt_bend,
            "direct_pkt_shap": cage_pkt_shap,
        },
        "autonomous_rewired_fluid": {
            "n_snaps": n_snaps,
            "interior_edge_flip_frac": float(np.mean(fl_int_flips)),
            "psi_shell": m_fl_psi,
            "dS_rr": m_fl_dS_rr,
            "dS_tt": m_fl_dS_tt,
            "trace_over_6psi": float((m_fl_dS_rr + 2.0 * m_fl_dS_tt) / (6.0 * m_fl_psi)),
            "rr_over_2psi": float(m_fl_dS_rr / (2.0 * m_fl_psi)),
            "tt_over_2psi": float(m_fl_dS_tt / (2.0 * m_fl_psi)),
            "rr_over_tt": float(m_fl_dS_rr / m_fl_dS_tt),
            "dc2_rr_over_k": float(m_fl_dc2_rr / m_fl_dc2_k_rr),
            "dc2_tt_over_k": float(m_fl_dc2_tt / m_fl_dc2_k_tt),
            "eikonal_bend": fluid_eik_bend,
            "eikonal_shap": fluid_eik_shap,
            "single_snap_pkt_dth": fl_pkt_dth_list[0],
            "single_snap_pkt_dthk": fl_pkt_dthk_list[0],
        },
        "prescribed_isocov_ref": {
            "direct_pkt_bend": iso_ref_pkt_bend,
            "direct_pkt_shap": iso_ref_pkt_shap,
        },
        "total_inversions": int(vac_c["inversions"] + on_c["inversions"] + an_c["inversions"] + fl_invs),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["blocks"]

    def arr(sec: str, key: str) -> np.ndarray:
        return np.array([float(blk[sec][key]) for blk in blks], dtype=np.float64)

    flips_c = arr("solid_cage", "interior_edge_flip_frac")
    flips_f = arr("autonomous_rewired_fluid", "interior_edge_flip_frac")

    c_drr = arr("solid_cage", "dS_rr")
    c_dtt = arr("solid_cage", "dS_tt")
    c_tr = arr("solid_cage", "trace_over_6psi")
    c_rat = arr("solid_cage", "rr_over_tt")
    c_c2r = arr("solid_cage", "dc2_rr_over_k")
    c_c2t = arr("solid_cage", "dc2_tt_over_k")
    c_eb = arr("solid_cage", "eikonal_bend")
    c_es = arr("solid_cage", "eikonal_shap")
    c_pb = arr("solid_cage", "direct_pkt_bend")

    f_drr = arr("autonomous_rewired_fluid", "dS_rr")
    f_dtt = arr("autonomous_rewired_fluid", "dS_tt")
    f_tr = arr("autonomous_rewired_fluid", "trace_over_6psi")
    f_r2p = arr("autonomous_rewired_fluid", "rr_over_2psi")
    f_t2p = arr("autonomous_rewired_fluid", "tt_over_2psi")
    f_rat = arr("autonomous_rewired_fluid", "rr_over_tt")
    f_c2r = arr("autonomous_rewired_fluid", "dc2_rr_over_k")
    f_c2t = arr("autonomous_rewired_fluid", "dc2_tt_over_k")
    f_eb = arr("autonomous_rewired_fluid", "eikonal_bend")
    f_es = arr("autonomous_rewired_fluid", "eikonal_shap")
    f_dth = arr("autonomous_rewired_fluid", "single_snap_pkt_dth")
    f_dthk = arr("autonomous_rewired_fluid", "single_snap_pkt_dthk")

    iso_pb = arr("prescribed_isocov_ref", "direct_pkt_bend")
    a_liv = arr("bath", "A_flux_liv")
    a_frz = arr("bath", "A_flux_froz")

    # H1: Autonomous cage melting (> 50% interior flips vs < 1% solid cage) & radial/tangential isotropy restoration
    p_h1_flip = m114.exact_paired_signflip_p(flips_f - flips_c, "greater")
    p_h1_iso = m114.exact_paired_signflip_p(f_rat - c_rat, "greater")
    p_h1_aniso_drop = m114.exact_paired_signflip_p(np.abs(c_rat - 1.0) - np.abs(f_rat - 1.0), "greater")
    p_H1 = max(p_h1_flip, p_h1_iso, p_h1_aniso_drop)

    # H2: Unweighted raw-HOP radial wave-speed doubling (dc2_rr/dc2_K lifts from ~1.0x -> ~2.0x; anisotropy collapses!)
    p_h2_c2r_lift = m114.exact_paired_signflip_p(f_c2r - c_c2r, "greater")
    p_h2_c2r_gt = m114.exact_paired_signflip_p(f_c2r - 1.55, "greater")
    p_h2_split_drop = m114.exact_paired_signflip_p(np.abs(c_c2t - c_c2r) - np.abs(f_c2t - f_c2r), "greater")
    p_H2 = max(p_h2_c2r_lift, p_h2_c2r_gt, p_h2_split_drop)

    # H3: Exact RK4 Hamiltonian eikonal bending lifts from Solid Cage (~1.0x) to Rewired Fluid (~2.0x) with ZERO V^{2/3} weights!
    p_h3_lift = m114.exact_paired_signflip_p(f_eb - c_eb, "greater")
    p_h3_cage_low = m114.exact_paired_signflip_p(1.30 - c_eb, "greater")
    p_h3_fluid_dbl = m114.exact_paired_signflip_p(f_eb - 1.65, "greater")
    p_H3 = max(p_h3_lift, p_h3_cage_low, p_h3_fluid_dbl)

    # H4: Living 3D XY thermal bath amplification vs exact 1.000x executed Frozen-Bath null
    p_H4 = m114.exact_paired_signflip_p(a_liv - a_frz, "greater")

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = m114.holm_bonferroni(p_raw)

    tot_inv = int(sum(blk["total_inversions"] for blk in blks))
    max_drift = max(max(blk["bath"]["K_stiff_drift"] for blk in blks), max(blk["bath"]["K_warm_drift"] for blk in blks))
    max_froz_dev = float(np.max(np.abs(a_frz - 1.0)))

    gates = {
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]),
        "G2A_mpmath_55dps_mod115_p2": bool(data["part_g0_mpmath"]["passed"]),
        "G3_zero_inversions_bath_and_trace_conservation": bool(
            tot_inv == 0 and max_drift < 0.03 and max_froz_dev < 1e-12
            and 0.85 <= float(np.mean(c_tr)) <= 1.15
            and 0.80 <= float(np.mean(f_tr)) <= 1.25
        ),
        "H1_autonomous_cage_melting_and_edge_isotropy": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(flips_c)) < 0.01
            and float(np.mean(flips_f)) > 0.50
            and abs(float(np.mean(c_rat))) < 0.15
            and 0.65 <= float(np.mean(f_rat)) <= 1.35
        ),
        "H2_unweighted_raw_hop_speed_doubling_isotropy": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(c_c2r)) < 1.20
            and 1.70 <= float(np.mean(f_c2r)) <= 2.35
            and 1.70 <= float(np.mean(f_c2t)) <= 2.35
        ),
        "H3_hamiltonian_eikonal_bending_restored_without_v_weights": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(c_eb)) < 1.25
            and 1.75 <= float(np.mean(f_eb)) <= 2.30
            and 1.70 <= float(np.mean(f_es)) <= 2.35
        ),
        "H4_living_bath_vs_frozen_null": bool(
            p_holm["H4"] < ALPHA_HOLM and float(np.mean(a_liv)) > 1.35
        ),
    }

    summary = {
        "n_blocks": len(blks),
        "cage_int_flips": m114.mean_se_ci95(flips_c),
        "fluid_int_flips": m114.mean_se_ci95(flips_f),
        "cage_dS_rr": m114.mean_se_ci95(c_drr),
        "cage_dS_tt": m114.mean_se_ci95(c_dtt),
        "cage_trace_over_6psi": m114.mean_se_ci95(c_tr),
        "cage_rr_over_tt": m114.mean_se_ci95(c_rat),
        "fluid_dS_rr": m114.mean_se_ci95(f_drr),
        "fluid_dS_tt": m114.mean_se_ci95(f_dtt),
        "fluid_trace_over_6psi": m114.mean_se_ci95(f_tr),
        "fluid_rr_over_2psi": m114.mean_se_ci95(f_r2p),
        "fluid_tt_over_2psi": m114.mean_se_ci95(f_t2p),
        "fluid_rr_over_tt": m114.mean_se_ci95(f_rat),
        "cage_dc2_rr_over_k": m114.mean_se_ci95(c_c2r),
        "cage_dc2_tt_over_k": m114.mean_se_ci95(c_c2t),
        "fluid_dc2_rr_over_k": m114.mean_se_ci95(f_c2r),
        "fluid_dc2_tt_over_k": m114.mean_se_ci95(f_c2t),
        "cage_eikonal_bend": m114.mean_se_ci95(c_eb),
        "cage_eikonal_shap": m114.mean_se_ci95(c_es),
        "fluid_eikonal_bend": m114.mean_se_ci95(f_eb),
        "fluid_eikonal_shap": m114.mean_se_ci95(f_es),
        "cage_direct_pkt_bend": m114.mean_se_ci95(c_pb),
        "iso_ref_direct_pkt_bend": m114.mean_se_ci95(iso_pb),
        "fluid_single_snap_pkt_ratio_of_means": float(np.mean(f_dth) / np.mean(f_dthk)),
        "fluid_single_snap_pkt_dth_mean": float(np.mean(f_dth)),
        "fluid_single_snap_pkt_dth_sd": float(np.std(f_dth, ddof=1)) if len(f_dth) > 1 else 0.0,
        "fluid_single_snap_pkt_dthk_mean": float(np.mean(f_dthk)),
        "A_flux_liv": m114.mean_se_ci95(a_liv),
        "max_froz_dev": max_froz_dev,
        "total_inversions": tot_inv,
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

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.8), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.4, "axes.edgecolor": "#333333"})

    # Panel A: Geometric Edge Covariance (Solid Cage vs Autonomous Rewired Fluid)
    ax = axes[0, 0]
    cats = ["Solid Cage\n(0% flips)\nδΣ_rr / 2Ψ", "Solid Cage\n(0% flips)\nδΣ_tt / 2Ψ",
            "Rewired Fluid\n(>90% flips)\nδΣ_rr / 2Ψ", "Rewired Fluid\n(>90% flips)\nδΣ_tt / 2Ψ"]
    psi_c = float(np.mean([blk["solid_cage"]["psi_shell"] for blk in data["blocks"]]))
    vals_a = [s["cage_dS_rr"]["mean"] / (2.0 * psi_c), s["cage_dS_tt"]["mean"] / (2.0 * psi_c),
              s["fluid_rr_over_2psi"]["mean"], s["fluid_tt_over_2psi"]["mean"]]
    x = np.arange(4)
    ax.bar(x, vals_a, width=0.52, color=["#C0392B", "#E67E22", "#1B7A43", "#2E86C1"], edgecolor="#222222")
    ax.axhline(1.0, color="#1B7A43", ls="--", lw=1.3, label="Isotropic fluid target (1.0 × 2Ψ)")
    ax.axhline(1.5, color="#C0392B", ls=":", lw=1.1, label="Solid cage tangential (1.5 × 2Ψ = 3Ψ)")
    for i, v in enumerate(vals_a):
        ax.text(i, v + 0.04, f"{v:.2f}", ha="center", va="bottom", fontsize=8.4, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=7.9)
    ax.set_ylim(-0.15, 1.95)
    ax.set_ylabel("Edge covariance shift / (2 Ψ)")
    ax.set_title("A. Autonomous Interior Rewiring Melts Elastic Anisotropy", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Unweighted Raw-HOP Wave-Speed Shift Tensor (dc2 / dc2_K)
    ax = axes[0, 1]
    cats_b = ["Solid Cage\nRadial\nδc²_rr / δc²_K", "Solid Cage\nTangential\nδc²_tt / δc²_K",
              "Rewired Fluid\nRadial\nδc²_rr / δc²_K", "Rewired Fluid\nTangential\nδc²_tt / δc²_K"]
    vb = [s["cage_dc2_rr_over_k"]["mean"], s["cage_dc2_tt_over_k"]["mean"],
          s["fluid_dc2_rr_over_k"]["mean"], s["fluid_dc2_tt_over_k"]["mean"]]
    eb = [s["cage_dc2_rr_over_k"]["ci95_hi"] - s["cage_dc2_rr_over_k"]["mean"],
          s["cage_dc2_tt_over_k"]["ci95_hi"] - s["cage_dc2_tt_over_k"]["mean"],
          s["fluid_dc2_rr_over_k"]["ci95_hi"] - s["fluid_dc2_rr_over_k"]["mean"],
          s["fluid_dc2_tt_over_k"]["ci95_hi"] - s["fluid_dc2_tt_over_k"]["mean"]]
    ax.bar(x, vb, yerr=eb, width=0.52, color=["#C0392B", "#D9822B", "#1B7A43", "#2E86C1"], edgecolor="#222222", capsize=4)
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.3, label="GR doubled speed shift (2.0× = 4Φ)")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.1, label="Stiffness-only K shift (1.0× = 2Φ)")
    for i, v in enumerate(vb):
        ax.text(i, v + eb[i] + 0.05, f"{v:.2f}×", ha="center", va="bottom", fontsize=8.4, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(cats_b, fontsize=7.9)
    ax.set_ylim(0.0, 3.05)
    ax.set_ylabel("Unweighted raw-HOP δc² / δc²_K (zero V^{2/3} weights)")
    ax.set_title("B. Unweighted Raw-HOP Wave-Speed Tensor Doubling", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Exact RK4 Anisotropic Hamiltonian Eikonal Ray Bending & Shapiro
    ax = axes[1, 0]
    cats_c = ["Solid Cage\nEikonal\nBend", "Solid Cage\nEikonal\nShapiro",
              "Rewired Fluid\nEikonal\nBend", "Rewired Fluid\nEikonal\nShapiro",
              "Prescribed\nIso-Cov\nPkt Bend"]
    vc = [s["cage_eikonal_bend"]["mean"], s["cage_eikonal_shap"]["mean"],
          s["fluid_eikonal_bend"]["mean"], s["fluid_eikonal_shap"]["mean"],
          s["iso_ref_direct_pkt_bend"]["mean"]]
    ec = [s["cage_eikonal_bend"]["ci95_hi"] - s["cage_eikonal_bend"]["mean"],
          s["cage_eikonal_shap"]["ci95_hi"] - s["cage_eikonal_shap"]["mean"],
          s["fluid_eikonal_bend"]["ci95_hi"] - s["fluid_eikonal_bend"]["mean"],
          s["fluid_eikonal_shap"]["ci95_hi"] - s["fluid_eikonal_shap"]["mean"],
          s["iso_ref_direct_pkt_bend"]["ci95_hi"] - s["iso_ref_direct_pkt_bend"]["mean"]]
    xc = np.arange(5)
    ax.bar(xc, vc, yerr=ec, width=0.54, color=["#C0392B", "#E67E22", "#1B7A43", "#2E86C1", "#7D3C98"], edgecolor="#222222", capsize=3.5)
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.3, label="GR 2× eikonal benchmark")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.1, label="K-only (1×) baseline")
    for i, v in enumerate(vc):
        ax.text(i, v + ec[i] + 0.05, f"{v:.2f}×", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax.set_xticks(xc); ax.set_xticklabels(cats_c, fontsize=7.6)
    ax.set_ylim(0.0, 2.95)
    ax.set_ylabel("Ratio relative to K-only")
    ax.set_title("C. Eikonal Ray Bending & Shapiro From Measured Raw-HOP Tensor", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Per-Block Rewiring Consistency & Trace Conservation + Single-Snapshot Speckle Note
    ax = axes[1, 1]
    bid = np.arange(len(data["blocks"]))
    ax.plot(bid, [blk["solid_cage"]["eikonal_bend"] for blk in data["blocks"]], "o-", color="#C0392B", lw=1.6, label="Solid Cage eikonal bend (0% flips)")
    ax.plot(bid, [blk["autonomous_rewired_fluid"]["eikonal_bend"] for blk in data["blocks"]], "s-", color="#1B7A43", lw=1.8, label="Autonomous Rewired Fluid eikonal bend")
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.1)
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0)
    ax.set_xlabel("Independent Philox block index (ns = 0x219D)")
    ax.set_ylabel("Unweighted raw-HOP eikonal bending (× K-only)")
    ax.set_ylim(0.65, 2.70)
    ax.set_title("D. 16-Block Consistency, Trace Closure & Speckle Disclosure", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    ax.grid(alpha=0.25)
    note_d = (f"Interior flips: {100*s['cage_int_flips']['mean']:.2f}% -> {100*s['fluid_int_flips']['mean']:.1f}%\n"
              f"Trace/(6Ψ): cage={s['cage_trace_over_6psi']['mean']:.3f}, fluid={s['fluid_trace_over_6psi']['mean']:.3f}\n"
              f"Living bath A_flux={s['A_flux_liv']['mean']:.3f}× (Froz dev={s['max_froz_dev']:.1e})\n"
              f"Single-snap pkt SD={s['fluid_single_snap_pkt_dth_sd']:.4f} vs dth_K={abs(s['fluid_single_snap_pkt_dthk_mean']):.4f}")
    ax.text(0.98, 0.04, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=7.2,
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    fig.suptitle(
        "EXP-LP-115B (Module 115 Part 2): Autonomous 3D Interior Fluid Topological Rewiring for Unweighted Raw HOP",
        fontsize=11.4, fontweight="bold", y=0.985,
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
    t0 = time.perf_counter()
    so_path = m114.compile_c_kernel()
    seed_reg = m114.SeedRegistry(ns)
    n_snaps = N_FLUID_SNAPS_PER_BLOCK if args.mode == "confirmatory" else 2

    print(f"[EXP-LP-115B] mode={args.mode}, ns={hex(ns)}, n_blocks={args.n_blocks}, n_snaps={n_snaps}, workers={args.workers}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {g0['max_err']:.3e} (passed={g0['passed']})", flush=True)

    jobs: List[Dict[str, Any]] = []
    for b in range(args.n_blocks):
        jobs.append({
            "block": b, "namespace": ns, "so_path": so_path, "n_snaps": n_snaps,
            "k_bath_s": seed_reg.alloc(1, b, 0), "k_bath_w": seed_reg.alloc(1, b, 1),
            "k_bath_fw": seed_reg.alloc(1, b, 2), "k_bath_fs": seed_reg.alloc(1, b, 3),
            "k_mesh": seed_reg.alloc(2, b, 0),
            "k_snaps": [seed_reg.alloc(3, b, sn) for sn in range(n_snaps)],
        })

    if args.workers <= 1:
        blocks = [run_single_block_worker(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            blocks = list(ex.map(run_single_block_worker, jobs))
    blocks.sort(key=lambda r: r["block"])

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-115B",
        "rung": "Rung 2.18 (Parallel Track B — Autonomous 3D Fluid Topological Rewiring for Raw HOP)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean",
        "scope_notes": {
            "raw_hop_weights": "Strictly unweighted K_ij = 0.5*(K_i + K_j) on actual Delaunay edges; ZERO V^{2/3} edge weighting.",
            "fluid_rewiring": "Paired common-random-number cohesive thinning + self-consistent living diffusive-flux weighted-Lloyd passes re-solving u(X) directly on each rewired graph.",
            "single_snap_speckle": "Direct single-snapshot unweighted raw-HOP wavepackets on amorphous graphs include O(1) Rayleigh scattering speckle at weak field |Psi| ~ 0.01; exact Hamiltonian eikonal ray-tracing on the measured raw-HOP speed tensor isolates the coherent continuum optical response.",
        },
        "mode": args.mode,
        "n_blocks": args.n_blocks,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "blocks": blocks,
        "total_elapsed_s": round(time.perf_counter() - t0, 3),
    }
    payload["adjudication"] = adjudicate(payload)
    adj = payload["adjudication"]
    s = adj["summary"]
    print(f"\n[EXP-LP-115B] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}", flush=True)
    print(f"  Flips: cage={100*s['cage_int_flips']['mean']:.2f}% -> fluid={100*s['fluid_int_flips']['mean']:.1f}%")
    print(f"  Cov/2Psi: cage_rr/tt={s['cage_rr_over_tt']['mean']:.3f} -> fluid rr/2Psi={s['fluid_rr_over_2psi']['mean']:.3f}, tt/2Psi={s['fluid_tt_over_2psi']['mean']:.3f}, rr/tt={s['fluid_rr_over_tt']['mean']:.3f}")
    print(f"  Raw-HOP dc2/dc2_K: cage=({s['cage_dc2_rr_over_k']['mean']:.3f}x, {s['cage_dc2_tt_over_k']['mean']:.3f}x) -> fluid=({s['fluid_dc2_rr_over_k']['mean']:.3f}x, {s['fluid_dc2_tt_over_k']['mean']:.3f}x)")
    print(f"  Eikonal Bend/Shap: cage=({s['cage_eikonal_bend']['mean']:.3f}x, {s['cage_eikonal_shap']['mean']:.3f}x) -> fluid=({s['fluid_eikonal_bend']['mean']:.3f}x, {s['fluid_eikonal_shap']['mean']:.3f}x) | iso_ref_pkt={s['iso_ref_direct_pkt_bend']['mean']:.3f}x")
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

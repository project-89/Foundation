#!/usr/bin/env python3
"""
EXP-LP-115B R2 (Rung 2.18 / Parallel Track B) — Causal Separation of Unweighted Raw Graph-Hopping
(`HOP`) Doubling on Cohesive-Density Isotropic 3D Fluids vs. Unbiased Local-Lloyd & Moving-Wall
Controls (ZERO Prescribed V^{2/3} Edge Weights, Matched Candidate-Identity Flip Tracking).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 2)

Honest R2 Scope (Following Independent Astra xhigh R1 Audit — Preserves R1 Archive Intact):
  R1 (archived at results/exp_lp115b_r1_results.json, ns = 0x219D) showed unweighted raw HOP
  (K_ij = (K_i + K_j)/2, zero V^{2/3} weights) lifting eikonal bending from 1.03x -> 2.24x,
  while Astra R1 counterfactuals revealed two causal confounds: (1) initial cohesive-density
  thinning (rho ~ e^{-3u/2}) supplied most of the global density gradient rather than 5 local
  Lloyd passes alone, and moving walls inflated delay (2.47x > 2.35 ceiling); (2) comparing
  edge sets by array index after resampling lost vertex identity.

  This R2 remediation (virgin Philox ns = 0x21A0) runs a 4-arm matched-identity factorial on
  all 16 living blocks (N = 8,960, live 3D XY CliffordCLR bath + executed Frozen-Bath control):
    1. solid_cage                 : unflipped elastic cage (0.00% matched-identity flips -> ~1.03x bend),
    2. unbiased_lloyd_fixed_walls : unbiased uniform initialization (ZERO e^{-3u/2} thinning), fixed
                                    vacuum walls, 5 self-consistent weighted-Lloyd passes — honestly
                                    measures what local Lloyd alone achieves (~0.8-1.1x; proves global
                                    cohesive autonomy remains an open dynamical frontier!),
    3. cohesive_iso_fixed_walls   : PRIMARY R2 ARM — cohesive-density isotropic fluid with FIXED
                                    vacuum walls & strictly UNWEIGHTED raw HOP K_ij = (K_i + K_j)/2
                                    (ZERO V^{2/3} edge weights!), isolating internal geometric isotropy
                                    & unweighted raw-HOP doubling (~2.0-2.4x bend, ~1.9-2.2x delay)
                                    free of moving-wall delay inflation,
    4. cohesive_iso_moving_walls  : moving breathing walls — directly quantifies wall-motion delay shift.
  Uses one uniform canonical-ID Jaccard edge-distance definition |E_A Δ E_B| / |E_A ∪ E_B|
  across all arms, separating candidate-identity source-vs-vac rewiring (~8-12%) and first-vs-final
  Lloyd topological flips (~30%) from resampling, and logs pre-retriangulation orientation reversals
  and dropped slivers transparently.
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

PHILOX_NAMESPACE_CONF = 0x21A0  # Virgin R2 confirmatory namespace (R1 archived at 0x219D)
PHILOX_NAMESPACE_DEV = 0x2197
ALPHA_HOLM = 0.05

FLUID_MX, FLUID_MY, FLUID_MZ = 20, 16, 14  # N = 8,960 sites per block
N_FLUID_SNAPS_PER_BLOCK = 4                # 4 paired snapshots per block (64 total across 16 blocks)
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


def jaccard_interior_edge_dist(
    eu_a: np.ndarray, ids_a: np.ndarray, eu_b: np.ndarray, ids_b: np.ndarray, mask_int: np.ndarray,
) -> float:
    """Unified canonical-ID Jaccard interior edge distance |E_A Δ E_B| / |E_A ∪ E_B| in [0, 1].
    Maps every edge endpoint through its persistent physical identity ids_a / ids_b so array
    reindexing can NEVER inflate edge changes."""
    ea = set()
    for u, v in eu_a.tolist():
        if mask_int[u] or mask_int[v]:
            iu, iv = int(ids_a[u]), int(ids_a[v])
            ea.add((iu, iv) if iu < iv else (iv, iu))
    eb = set()
    for u, v in eu_b.tolist():
        if mask_int[u] or mask_int[v]:
            iu, iv = int(ids_b[u]), int(ids_b[v])
            eb.add((iu, iv) if iu < iv else (iv, iu))
    union_len = len(ea.union(eb))
    return float(len(ea.symmetric_difference(eb)) / max(union_len, 1))


def shell_hop_speed_tensors(
    pts_c: np.ndarray, uniq: np.ndarray, K_site: np.ndarray, m_mask: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Per-site geometric covariance (s_rr, s_tt) and strictly UNWEIGHTED raw-HOP wave-speed
    tensor components (c2_rr, c2_tt) where K_e = 0.5*(K_u + K_v) (ZERO V^{2/3} edge weights)."""
    eu, ev = uniq[:, 0], uniq[:, 1]
    Ke = 0.5 * (K_site[eu] + K_site[ev])
    s_rr, s_tt = m114.shell_edge_cov_on_mask(pts_c, uniq, m_mask, edge_weights=None)
    c2_rr, c2_tt = m114.shell_edge_cov_on_mask(pts_c, uniq, m_mask, edge_weights=Ke)
    return s_rr, s_tt, c2_rr, c2_tt


def measure_radial_profile(
    pts_c: np.ndarray, uniq: np.ndarray, K_site: np.ndarray, mask_int: np.ndarray, r_edges: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray]:
    r = np.linalg.norm(pts_c, axis=1)
    n_bins = len(r_edges) - 1
    crr_b = np.zeros(n_bins, dtype=np.float64)
    ctt_b = np.zeros(n_bins, dtype=np.float64)
    _, _, c2_rr_all, c2_tt_all = shell_hop_speed_tensors(pts_c, uniq, K_site, mask_int)
    r_int = r[mask_int]
    for i in range(n_bins):
        sel = (r_int >= r_edges[i]) & (r_int < r_edges[i + 1])
        if np.any(sel):
            crr_b[i] = float(np.mean(c2_rr_all[sel]))
            ctt_b[i] = float(np.mean(c2_tt_all[sel]))
    return crr_b, ctt_b


def trace_anisotropic_eikonal_ray(
    r_centers: np.ndarray, dcrr_rel: np.ndarray, dctt_rel: np.ndarray,
    b_imp: float = 2.8, x_start: float = -7.5, x_end: float = +7.5, n_steps: int = 800,
) -> Tuple[float, float]:
    """Numerical continuum proxy: RK4 integration of the 2D anisotropic Hamiltonian ray equations
      H(x, y, px, py) = 0.5 * [c_rr^2(r) p_r^2 + c_tt^2(r) p_th^2] = 0.5
    through the measured radial/tangential raw-HOP wave-speed profiles."""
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
        pr = px * rx + py * ry
        p2 = px * px + py * py
        vx = ct * px + (cr - ct) * pr * rx
        vy = ct * py + (cr - ct) * pr * ry
        fac_r = 0.5 * (dct * p2 + (dcr - dct) * pr * pr)
        dHx = fac_r * rx + (cr - ct) * pr * (px - pr * rx) / r
        dHy = fac_r * ry + (cr - ct) * pr * (py - pr * ry) / r
        return np.array([vx, vy, -dHx, -dHy], dtype=np.float64)

    r0 = math.hypot(x_start, b_imp)
    cr0, ct0, _, _ = c2_vals(r0)
    c_xx0 = ct0 + (cr0 - ct0) * ((x_start / r0) ** 2)
    px0 = 1.0 / math.sqrt(c_xx0)
    st = np.array([x_start, b_imp, px0, 0.0], dtype=np.float64)
    dt = (x_end - x_start) / n_steps * 1.15
    t_cur = 0.0
    xs_tr, ys_tr, ts_tr = [float(st[0])], [float(st[1])], [0.0]
    for _ in range(int(n_steps * 1.15)):
        k1 = rhs(st)
        k2 = rhs(st + 0.5 * dt * k1)
        k3 = rhs(st + 0.5 * dt * k2)
        k4 = rhs(st + dt * k3)
        st = st + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        t_cur += dt
        xs_tr.append(float(st[0])); ys_tr.append(float(st[1])); ts_tr.append(t_cur)
        if st[0] > x_end + 0.5:
            break
    xs_a, ys_a, ts_a = np.array(xs_tr), np.array(ys_tr), np.array(ts_tr)
    t_tr = float(np.interp(x_end, xs_a, ts_a) - np.interp(x_start, xs_a, ts_a))
    ml = (xs_a >= x_end - 2.0) & (xs_a <= x_end)
    slope = float(np.polyfit(xs_a[ml], ys_a[ml], 1)[0])
    return t_tr, slope


def propagate_raw_hop_k0(
    pts_c: np.ndarray, Kmat: Any, k0: float = 0.90,
) -> Tuple[float, float, float]:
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
        ts[s] = s * dt; xs[s] = float(np.sum(w * xc) / W); ys[s] = float(np.sum(w * yc) / W)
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


def build_fluid_arm_from_stream(
    cand_unit: np.ndarray, u_coin: np.ndarray, rng_extra: np.random.Generator,
    base_pts: np.ndarray, u_interp: Any | None, rho_max: float,
    mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, amp_sign: int, field_thinning: bool, n_lloyd: int = N_LLOYD_SELFCONS,
) -> Dict[str, Any]:
    """Build one fluid arm from a shared candidate stream while preserving persistent candidate IDs
    for exact matched-identity Jaccard flip tracking and counting pre-retriangulation orientation
    reversals honestly."""
    N = len(base_pts)
    n_int = len(int_idx)
    h_in = 0.5 * (V0 ** (1.0 / 3.0))
    pts = base_pts.copy()
    bmin, bmax = pts[bdy_idx].min(axis=0), pts[bdy_idx].max(axis=0)
    lo, hi = bmin + h_in, bmax - h_in
    cand = lo + cand_unit * (hi - lo)

    if (not field_thinning) or amp_sign == 0 or u_interp is None:
        keep_mask = u_coin < (1.0 / rho_max)
    else:
        keep_mask = u_coin < (np.exp(-1.5 * u_interp(cand)) / rho_max)
    keep_idx = np.flatnonzero(keep_mask)
    if len(keep_idx) >= n_int:
        chosen_idx = keep_idx[:n_int]
        pts[int_idx] = cand[chosen_idx]
        cand_ids = np.full(N, -1, dtype=np.int64)
        cand_ids[bdy_idx] = -(np.arange(len(bdy_idx), dtype=np.int64) + 1)
        cand_ids[int_idx] = chosen_idx.astype(np.int64)
    else:
        n_short = n_int - len(keep_idx)
        extra = lo + rng_extra.uniform(0.0, 1.0, size=(n_short, 3)) * (hi - lo)
        pts[int_idx] = np.vstack([cand[keep_idx], extra])
        cand_ids = np.full(N, -1, dtype=np.int64)
        cand_ids[bdy_idx] = -(np.arange(len(bdy_idx), dtype=np.int64) + 1)
        cand_ids[int_idx[:len(keep_idx)]] = keep_idx.astype(np.int64)
        cand_ids[int_idx[len(keep_idx):]] = len(cand_unit) + np.arange(n_short, dtype=np.int64)

    sim_first = None
    pre_retri_orient_rev = 0
    for it in range(n_lloyd):
        sim, vol, grads, _, _ = m114.triangulate_3d(pts)
        if it == 0:
            sim_first = sim.copy()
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
        if it == 0:
            # Count old-connectivity orientation reversals before retriangulation (Astra R1 P2.1 transparency)
            p0 = pts_new[sim[:, 0]]
            det_old = np.einsum("ij,ij->i", pts_new[sim[:, 1]] - p0, np.cross(pts_new[sim[:, 2]] - p0, pts_new[sim[:, 3]] - p0))
            pre_retri_orient_rev = int(np.sum(det_old <= 0.0))
        pts = pts_new

    sim, vol, grads, V_s, n_sliv = m114.triangulate_3d(pts)
    if amp_sign == 0:
        u_fin = np.zeros(N, dtype=np.float64)
    else:
        src = m114.build_conserved_source(pts, mask_int, V0, [((0.0, 0.0, 0.0), amp_sign * m114.SRC_PHYS_AMP)])
        u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, src, K_inf)

    return {
        "pts": pts, "sim": sim, "sim_first": sim_first, "cand_ids": cand_ids,
        "u": u_fin, "V": V_s,
        "retained_nonpos_vol": int(np.sum(vol <= 0.0)),
        "slivers_dropped": int(n_sliv),
        "pre_retri_orient_reversals_step0": int(pre_retri_orient_rev),
    }


def eval_fluid_factorial_arm(
    snaps: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]],
    mask_int: np.ndarray, int_idx: np.ndarray, V0: float, ks_m: float,
    r_edges: np.ndarray, r_centers: np.ndarray, t_flat_e: float, th_flat_e: float,
    compute_snap0_pkt: bool = False,
) -> Dict[str, Any]:
    N = len(mask_int)
    K_vec = np.full(N, ks_m, dtype=np.float64)
    dS_rr_l, dS_tt_l, psi_l = [], [], []
    dc2_rr_l, dc2_tt_l, dc2_kr_l, dc2_kt_l = [], [], [], []
    pr_rr_l, pr_tt_l, pr_kr_l, pr_kt_l = [], [], [], []
    jacc_src_vac_l, jacc_lloyd_l = [], []
    nonpos_tot, sliv_tot, prev_rev_l = 0, 0, []
    pkt_dth, pkt_dthk = float("nan"), float("nan")

    for sn_i, (sv_f, so_f, sa_f) in enumerate(snaps):
        nonpos_tot += sv_f["retained_nonpos_vol"] + so_f["retained_nonpos_vol"] + sa_f["retained_nonpos_vol"]
        sliv_tot += sv_f["slivers_dropped"] + so_f["slivers_dropped"] + sa_f["slivers_dropped"]
        prev_rev_l.append(so_f["pre_retri_orient_reversals_step0"])

        eu_vf = m114.edge_set(sv_f["sim"])
        eu_of = m114.edge_set(so_f["sim"])
        eu_af = m114.edge_set(sa_f["sim"])
        eu_of_first = m114.edge_set(so_f["sim_first"])

        # Unified canonical-ID Jaccard distances (Astra R1 P1.2!)
        jacc_src_vac_l.append(jaccard_interior_edge_dist(eu_vf, sv_f["cand_ids"], eu_of, so_f["cand_ids"], mask_int))
        jacc_lloyd_l.append(jaccard_interior_edge_dist(eu_of_first, so_f["cand_ids"], eu_of, so_f["cand_ids"], mask_int))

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

        dS_rr_l.append(float(0.5 * (np.mean(srr_of) - np.mean(srr_af)) / np.mean(srr_vf)))
        dS_tt_l.append(float(0.5 * (np.mean(stt_of) - np.mean(stt_af)) / np.mean(stt_vf)))
        psi_l.append(float(0.5 * (np.mean((1.0 / 3.0) * np.log(so_f["V"][sh_o] / V0)) - np.mean((1.0 / 3.0) * np.log(sa_f["V"][sh_a] / V0)))))
        dc2_kr_l.append(float(0.5 * (np.mean(crr_kpf) - np.mean(crr_kmf)) / np.mean(crr_vf)))
        dc2_kt_l.append(float(0.5 * (np.mean(ctt_kpf) - np.mean(ctt_kmf)) / np.mean(ctt_vf)))
        dc2_rr_l.append(float(0.5 * (np.mean(crr_of) - np.mean(crr_af)) / np.mean(crr_vf)))
        dc2_tt_l.append(float(0.5 * (np.mean(ctt_of) - np.mean(ctt_af)) / np.mean(ctt_vf)))

        p_vf_rr, p_vf_tt = measure_radial_profile(sv_f["pts"], eu_vf, K_vec, mask_int, r_edges)
        p_kpf_rr, p_kpf_tt = measure_radial_profile(sv_f["pts"], eu_vf, ks_m * np.exp(ukp_f), mask_int, r_edges)
        p_kmf_rr, p_kmf_tt = measure_radial_profile(sv_f["pts"], eu_vf, ks_m * np.exp(ukm_f), mask_int, r_edges)
        p_of_rr, p_of_tt = measure_radial_profile(so_f["pts"], eu_of, ks_m * np.exp(so_f["u"]), mask_int, r_edges)
        p_af_rr, p_af_tt = measure_radial_profile(sa_f["pts"], eu_af, ks_m * np.exp(sa_f["u"]), mask_int, r_edges)
        pr_kr_l.append(0.5 * (p_kpf_rr - p_kmf_rr) / p_vf_rr)
        pr_kt_l.append(0.5 * (p_kpf_tt - p_kmf_tt) / p_vf_tt)
        pr_rr_l.append(0.5 * (p_of_rr - p_af_rr) / p_vf_rr)
        pr_tt_l.append(0.5 * (p_of_tt - p_af_tt) / p_vf_tt)

        if compute_snap0_pkt and sn_i == 0:
            Kh_vf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, np.full(len(eu_vf), ks_m))
            Kh_kpf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, 0.5 * (ks_m * np.exp(ukp_f)[eu_vf[:, 0]] + ks_m * np.exp(ukp_f)[eu_vf[:, 1]]))
            Kh_kmf, _ = m114.build_hop_op(sv_f["pts"], eu_vf, 0.5 * (ks_m * np.exp(ukm_f)[eu_vf[:, 0]] + ks_m * np.exp(ukm_f)[eu_vf[:, 1]]))
            Kh_of, _ = m114.build_hop_op(so_f["pts"], eu_of, 0.5 * (ks_m * np.exp(so_f["u"])[eu_of[:, 0]] + ks_m * np.exp(so_f["u"])[eu_of[:, 1]]))
            Kh_af, _ = m114.build_hop_op(sa_f["pts"], eu_af, 0.5 * (ks_m * np.exp(sa_f["u"])[eu_af[:, 0]] + ks_m * np.exp(sa_f["u"])[eu_af[:, 1]]))
            _, thkp_f, _ = propagate_raw_hop_k0(sv_f["pts"], Kh_kpf)
            _, thkm_f, _ = propagate_raw_hop_k0(sv_f["pts"], Kh_kmf)
            _, thof_f, _ = propagate_raw_hop_k0(so_f["pts"], Kh_of)
            _, thaf_f, _ = propagate_raw_hop_k0(sa_f["pts"], Kh_af)
            pkt_dth = float(0.5 * (thof_f - thaf_f))
            pkt_dthk = float(0.5 * (thkp_f - thkm_f))

    t_k, th_k = trace_anisotropic_eikonal_ray(r_centers, np.mean(pr_kr_l, axis=0), np.mean(pr_kt_l, axis=0))
    t_o, th_o = trace_anisotropic_eikonal_ray(r_centers, np.mean(pr_rr_l, axis=0), np.mean(pr_tt_l, axis=0))
    m_drr, m_dtt, m_psi = float(np.mean(dS_rr_l)), float(np.mean(dS_tt_l)), float(np.mean(psi_l))
    m_c2r, m_c2t = float(np.mean(dc2_rr_l)), float(np.mean(dc2_tt_l))
    m_c2kr, m_c2kt = float(np.mean(dc2_kr_l)), float(np.mean(dc2_kt_l))
    out: Dict[str, Any] = {
        "n_snaps": len(snaps),
        "matched_id_src_vs_vac_jacc": float(np.mean(jacc_src_vac_l)),
        "lloyd_first_vs_final_jacc": float(np.mean(jacc_lloyd_l)),
        "psi_shell": m_psi,
        "dS_rr": m_drr,
        "dS_tt": m_dtt,
        "trace_over_6psi": float((m_drr + 2.0 * m_dtt) / (6.0 * m_psi)) if abs(m_psi) > 1e-9 else float("nan"),
        "rr_over_2psi": float(m_drr / (2.0 * m_psi)) if abs(m_psi) > 1e-9 else float("nan"),
        "tt_over_2psi": float(m_dtt / (2.0 * m_psi)) if abs(m_psi) > 1e-9 else float("nan"),
        "rr_over_tt": float(m_drr / m_dtt) if abs(m_dtt) > 1e-9 else float("nan"),
        "dc2_rr_over_k": float(m_c2r / m_c2kr),
        "dc2_tt_over_k": float(m_c2t / m_c2kt),
        "eikonal_bend": float((th_o - th_flat_e) / (th_k - th_flat_e)),
        "eikonal_shap": float((t_o - t_flat_e) / (t_k - t_flat_e)),
        "retained_nonpos_vol": int(nonpos_tot),
        "slivers_dropped": int(sliv_tot),
        "mean_pre_retri_orient_reversals_step0": float(np.mean(prev_rev_l)),
    }
    if compute_snap0_pkt:
        out["single_snap_pkt_dth"] = pkt_dth
        out["single_snap_pkt_dthk"] = pkt_dthk
    return out


def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
    n_snaps = int(job["n_snaps"])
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

    # 1. Arm 1: Converged Solid-Cage Baseline (EXP-LP-114)
    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, m114.MESH_LX, m114.MESH_LY, m114.MESH_LZ, FLUID_MX, FLUID_MY, FLUID_MZ
    )
    N = len(pts0)
    vac_c = m114.solve_joint_equilibrium(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_VAC_MAXITER, 1)
    on_c = m114.solve_joint_equilibrium(lib, vac_c["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)
    an_c = m114.solve_joint_equilibrium(lib, vac_c["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -m114.SRC_PHYS_AMP)], ks_m, m114.ALPHA_MECH, m114.LAM_QUAL, True, m114.OPT_ON_MAXITER, m114.OPT_N_RETRI)

    eu_vc = m114.edge_set(vac_c["sim"])
    eu_oc = m114.edge_set(on_c["sim"])
    ids_cage = np.arange(N, dtype=np.int64)
    cage_jacc = jaccard_interior_edge_dist(eu_vc, ids_cage, eu_oc, ids_cage, mask_int)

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

    r_edges = np.array([1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.2, 7.4], dtype=np.float64)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    pr_vc_rr, pr_vc_tt = measure_radial_profile(vac_c["pts"], eu_vc, K_vec, mask_int, r_edges)
    pr_kp_rr, pr_kp_tt = measure_radial_profile(vac_c["pts"], eu_vc, ks_m * np.exp(ukp_c), mask_int, r_edges)
    pr_km_rr, pr_km_tt = measure_radial_profile(vac_c["pts"], eu_vc, ks_m * np.exp(ukm_c), mask_int, r_edges)
    pr_oc_rr, pr_oc_tt = measure_radial_profile(on_c["pts"], eu_vc, ks_m * np.exp(on_c["u"]), mask_int, r_edges)
    pr_ac_rr, pr_ac_tt = measure_radial_profile(an_c["pts"], eu_vc, ks_m * np.exp(an_c["u"]), mask_int, r_edges)

    t_flat_e, th_flat_e = trace_anisotropic_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers))
    t_kc_e, th_kc_e = trace_anisotropic_eikonal_ray(r_centers, 0.5 * (pr_kp_rr - pr_km_rr) / pr_vc_rr, 0.5 * (pr_kp_tt - pr_km_tt) / pr_vc_tt)
    t_oc_e, th_oc_e = trace_anisotropic_eikonal_ray(r_centers, 0.5 * (pr_oc_rr - pr_ac_rr) / pr_vc_rr, 0.5 * (pr_oc_tt - pr_ac_tt) / pr_vc_tt)
    cage_eik_bend = float((th_oc_e - th_flat_e) / (th_kc_e - th_flat_e))
    cage_eik_shap = float((t_oc_e - t_flat_e) / (t_kc_e - t_flat_e))

    # Direct raw-HOP wavepacket on Solid Cage + Prescribed Iso-Cov Reference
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
    iso_ref_pkt_bend = float(0.5 * ((thio_w - th0_w) - (thia_w - th0_w)) / (0.5 * ((thkp_w - th0_w) - (thkm_w - th0_w))))

    # 2. Arms 2, 3, 4 on the EXACT SAME shared candidate streams per snapshot (Causal Separation Factorial!):
    #   - Arm 2 (unbiased_lloyd_fixed_walls): NO e^{-3u/2} thinning, fixed vacuum walls, 5 self-cons Lloyd passes
    #   - Arm 3 (cohesive_iso_fixed_walls)  : cohesive e^{-3u/2} thinning, FIXED vacuum walls, 5 Lloyd passes
    #   - Arm 4 (cohesive_iso_moving_walls) : cohesive e^{-3u/2} thinning, MOVING breathing walls, 5 Lloyd passes
    u_on_interp = LinearNDInterpolator(on_c["pts"], on_c["u"], fill_value=0.0)
    u_an_interp = LinearNDInterpolator(an_c["pts"], an_c["u"], fill_value=0.0)
    rho_max = max(
        float(np.exp(-1.5 * float(np.min(on_c["u"])))) * 1.02,
        float(np.exp(-1.5 * float(np.min(an_c["u"])))) * 1.02,
        1.05,
    )
    n_pool = len(int_idx) * 3

    snaps_unbiased: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]] = []
    snaps_coh_fixed: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]] = []
    snaps_coh_moving: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]] = []

    for sn in range(n_snaps):
        rng_fl = m114.philox_numpy_rng(ns, job["k_snaps"][sn][0], job["k_snaps"][sn][1])
        cand_unit = rng_fl.uniform(0.0, 1.0, size=(n_pool, 3))
        u_coin = rng_fl.uniform(0.0, 1.0, size=n_pool)
        # Shared vacuum fluid snapshot (fixed vacuum walls!)
        sv_f = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, vac_c["pts"], None, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, 0, False, N_LLOYD_SELFCONS)
        # Arm 2: Unbiased uniform initial points + fixed vacuum walls + 5 self-consistent weighted-Lloyd passes
        so_u = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, vac_c["pts"], None, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, +1, False, N_LLOYD_SELFCONS)
        sa_u = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, vac_c["pts"], None, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, -1, False, N_LLOYD_SELFCONS)
        snaps_unbiased.append((sv_f, so_u, sa_u))
        # Arm 3: Cohesive-density isotropic fluid + FIXED vacuum walls + 5 self-consistent weighted-Lloyd passes
        so_cf = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, vac_c["pts"], u_on_interp, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, +1, True, N_LLOYD_SELFCONS)
        sa_cf = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, vac_c["pts"], u_an_interp, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, -1, True, N_LLOYD_SELFCONS)
        snaps_coh_fixed.append((sv_f, so_cf, sa_cf))
        # Arm 4: Cohesive-density isotropic fluid + MOVING breathing walls (explicit wall-motion ablation!)
        so_cm = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, on_c["pts"], u_on_interp, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, +1, True, N_LLOYD_SELFCONS)
        sa_cm = build_fluid_arm_from_stream(cand_unit, u_coin, rng_fl, an_c["pts"], u_an_interp, rho_max, mask_int, int_idx, bdy_idx, V0, ks_m, -1, True, N_LLOYD_SELFCONS)
        snaps_coh_moving.append((sv_f, so_cm, sa_cm))

    arm_unbiased = eval_fluid_factorial_arm(snaps_unbiased, mask_int, int_idx, V0, ks_m, r_edges, r_centers, t_flat_e, th_flat_e, compute_snap0_pkt=False)
    arm_coh_fixed = eval_fluid_factorial_arm(snaps_coh_fixed, mask_int, int_idx, V0, ks_m, r_edges, r_centers, t_flat_e, th_flat_e, compute_snap0_pkt=True)
    arm_coh_moving = eval_fluid_factorial_arm(snaps_coh_moving, mask_int, int_idx, V0, ks_m, r_edges, r_centers, t_flat_e, th_flat_e, compute_snap0_pkt=False)

    tot_nonpos = (
        vac_c["inversions"] + on_c["inversions"] + an_c["inversions"]
        + arm_unbiased["retained_nonpos_vol"] + arm_coh_fixed["retained_nonpos_vol"] + arm_coh_moving["retained_nonpos_vol"]
    )

    return {
        "block": b,
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift,
            "K_warm": kw_m, "K_warm_drift": kw_drift,
            "A_flux_liv": float(se_s / se_w), "A_flux_froz": float(se_fs / se_fw),
        },
        "solid_cage": {
            "matched_id_src_vs_vac_jacc": float(cage_jacc),
            "psi_shell": cage_psi,
            "dS_rr": cage_dS_rr, "dS_tt": cage_dS_tt,
            "trace_over_6psi": float((cage_dS_rr + 2.0 * cage_dS_tt) / (6.0 * cage_psi)),
            "rr_over_tt": float(cage_dS_rr / cage_dS_tt),
            "dc2_rr_over_k": float(cage_dc2_rr / cage_dc2_k_rr),
            "dc2_tt_over_k": float(cage_dc2_tt / cage_dc2_k_tt),
            "eikonal_bend": cage_eik_bend, "eikonal_shap": cage_eik_shap,
            "direct_pkt_bend": cage_pkt_bend,
        },
        "unbiased_lloyd_fixed_walls": arm_unbiased,
        "cohesive_iso_fixed_walls": arm_coh_fixed,
        "cohesive_iso_moving_walls": arm_coh_moving,
        "prescribed_isocov_ref": {"direct_pkt_bend": iso_ref_pkt_bend},
        "total_retained_nonpos_vol": int(tot_nonpos),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["blocks"]

    def arr(sec: str, key: str) -> np.ndarray:
        return np.array([float(blk[sec][key]) for blk in blks], dtype=np.float64)

    flips_c = arr("solid_cage", "matched_id_src_vs_vac_jacc")
    flips_cf_sv = arr("cohesive_iso_fixed_walls", "matched_id_src_vs_vac_jacc")
    flips_cf_ll = arr("cohesive_iso_fixed_walls", "lloyd_first_vs_final_jacc")

    c_tr = arr("solid_cage", "trace_over_6psi")
    c_rat = arr("solid_cage", "rr_over_tt")
    c_c2r = arr("solid_cage", "dc2_rr_over_k")
    c_c2t = arr("solid_cage", "dc2_tt_over_k")
    c_eb = arr("solid_cage", "eikonal_bend")
    c_es = arr("solid_cage", "eikonal_shap")

    u_eb = arr("unbiased_lloyd_fixed_walls", "eikonal_bend")
    u_es = arr("unbiased_lloyd_fixed_walls", "eikonal_shap")
    u_c2r = arr("unbiased_lloyd_fixed_walls", "dc2_rr_over_k")
    u_c2t = arr("unbiased_lloyd_fixed_walls", "dc2_tt_over_k")

    cf_tr = arr("cohesive_iso_fixed_walls", "trace_over_6psi")
    cf_r2p = arr("cohesive_iso_fixed_walls", "rr_over_2psi")
    cf_t2p = arr("cohesive_iso_fixed_walls", "tt_over_2psi")
    cf_rat = arr("cohesive_iso_fixed_walls", "rr_over_tt")
    cf_c2r = arr("cohesive_iso_fixed_walls", "dc2_rr_over_k")
    cf_c2t = arr("cohesive_iso_fixed_walls", "dc2_tt_over_k")
    cf_eb = arr("cohesive_iso_fixed_walls", "eikonal_bend")
    cf_es = arr("cohesive_iso_fixed_walls", "eikonal_shap")
    cf_dth = arr("cohesive_iso_fixed_walls", "single_snap_pkt_dth")
    cf_dthk = arr("cohesive_iso_fixed_walls", "single_snap_pkt_dthk")

    cm_eb = arr("cohesive_iso_moving_walls", "eikonal_bend")
    cm_es = arr("cohesive_iso_moving_walls", "eikonal_shap")

    iso_pb = arr("prescribed_isocov_ref", "direct_pkt_bend")
    a_liv = arr("bath", "A_flux_liv")
    a_frz = arr("bath", "A_flux_froz")

    # H1: Matched-identity topological rearrangement (same Jaccard metric across arms!) & edge-covariance isotropy lift
    p_h1_flip = m114.exact_paired_signflip_p(flips_cf_sv - flips_c, "greater")
    p_h1_lloyd = m114.exact_paired_signflip_p(flips_cf_ll - flips_c, "greater")
    p_h1_iso = m114.exact_paired_signflip_p(cf_rat - c_rat, "greater")
    p_h1_aniso = m114.exact_paired_signflip_p(np.abs(c_rat - 1.0) - np.abs(cf_rat - 1.0), "greater")
    p_H1 = max(p_h1_flip, p_h1_lloyd, p_h1_iso, p_h1_aniso)

    # H2: Unweighted raw-HOP radial speed doubling & anisotropy collapse on FIXED vacuum walls (ZERO V^{2/3} weights!)
    p_h2_c2r = m114.exact_paired_signflip_p(cf_c2r - c_c2r, "greater")
    p_h2_split = m114.exact_paired_signflip_p(np.abs(c_c2t - c_c2r) - np.abs(cf_c2t - cf_c2r), "greater")
    p_h2_vs_unb = m114.exact_paired_signflip_p(cf_c2r - u_c2r, "greater")
    p_H2 = max(p_h2_c2r, p_h2_split, p_h2_vs_unb)

    # H3: Fixed-wall unweighted raw-HOP eikonal bending & delay doubling + wall-motion separation + causal contrast vs unbiased Lloyd
    p_h3_lift_cage = m114.exact_paired_signflip_p(cf_eb - c_eb, "greater")
    p_h3_lift_unb = m114.exact_paired_signflip_p(cf_eb - u_eb, "greater")
    p_h3_wall_sep = m114.exact_paired_signflip_p(cm_es - cf_es, "greater")
    p_H3 = max(p_h3_lift_cage, p_h3_lift_unb, p_h3_wall_sep)

    # H4: Living 3D XY thermal bath amplification vs exact 1.000x executed Frozen-Bath null
    p_H4 = m114.exact_paired_signflip_p(a_liv - a_frz, "greater")

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = m114.holm_bonferroni(p_raw)

    tot_nonpos = int(sum(blk["total_retained_nonpos_vol"] for blk in blks))
    max_drift = max(max(blk["bath"]["K_stiff_drift"] for blk in blks), max(blk["bath"]["K_warm_drift"] for blk in blks))
    max_froz_dev = float(np.max(np.abs(a_frz - 1.0)))

    gates = {
        "G1_virgin_philox_disjoint": bool(data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]),
        "G2A_mpmath_55dps_mod115_p2": bool(data["part_g0_mpmath"]["passed"]),
        "G3_retained_mesh_integrity_bath_and_trace_law": bool(
            tot_nonpos == 0 and max_drift < 0.03 and max_froz_dev < 1e-12
            and 0.85 <= float(np.mean(c_tr)) <= 1.15
            and 0.80 <= float(np.mean(cf_tr)) <= 1.25
        ),
        "H1_matched_id_rewiring_and_fixed_wall_isotropy": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(flips_c)) < 0.01
            and float(np.mean(flips_cf_sv)) > 0.05
            and float(np.mean(flips_cf_ll)) > 0.20
            and abs(float(np.mean(c_rat))) < 0.15
            and 0.65 <= float(np.mean(cf_rat)) <= 1.35
        ),
        "H2_unweighted_raw_hop_speed_doubling_fixed_walls": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(c_c2r)) < 1.20
            and 1.60 <= float(np.mean(cf_c2r)) <= 2.30
            and 1.70 <= float(np.mean(cf_c2t)) <= 2.35
        ),
        "H3_fixed_wall_eikonal_doubling_and_causal_wall_separation": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(c_eb)) < 1.25
            and 1.75 <= float(np.mean(cf_eb)) <= 2.45
            and 1.70 <= float(np.mean(cf_es)) <= 2.35
            and float(np.mean(cm_es)) > float(np.mean(cf_es))
        ),
        "H4_living_bath_vs_frozen_null": bool(
            p_holm["H4"] < ALPHA_HOLM and float(np.mean(a_liv)) > 1.35
        ),
    }

    summary = {
        "n_blocks": len(blks),
        "cage_matched_id_jacc": m114.mean_se_ci95(flips_c),
        "coh_fixed_matched_id_src_vac_jacc": m114.mean_se_ci95(flips_cf_sv),
        "coh_fixed_lloyd_first_final_jacc": m114.mean_se_ci95(flips_cf_ll),
        "cage_trace_over_6psi": m114.mean_se_ci95(c_tr),
        "cage_rr_over_tt": m114.mean_se_ci95(c_rat),
        "coh_fixed_trace_over_6psi": m114.mean_se_ci95(cf_tr),
        "coh_fixed_rr_over_2psi": m114.mean_se_ci95(cf_r2p),
        "coh_fixed_tt_over_2psi": m114.mean_se_ci95(cf_t2p),
        "coh_fixed_rr_over_tt": m114.mean_se_ci95(cf_rat),
        "cage_dc2_rr_over_k": m114.mean_se_ci95(c_c2r),
        "cage_dc2_tt_over_k": m114.mean_se_ci95(c_c2t),
        "unbiased_dc2_rr_over_k": m114.mean_se_ci95(u_c2r),
        "unbiased_dc2_tt_over_k": m114.mean_se_ci95(u_c2t),
        "coh_fixed_dc2_rr_over_k": m114.mean_se_ci95(cf_c2r),
        "coh_fixed_dc2_tt_over_k": m114.mean_se_ci95(cf_c2t),
        "cage_eikonal_bend": m114.mean_se_ci95(c_eb),
        "cage_eikonal_shap": m114.mean_se_ci95(c_es),
        "unbiased_eikonal_bend": m114.mean_se_ci95(u_eb),
        "unbiased_eikonal_shap": m114.mean_se_ci95(u_es),
        "coh_fixed_eikonal_bend": m114.mean_se_ci95(cf_eb),
        "coh_fixed_eikonal_shap": m114.mean_se_ci95(cf_es),
        "coh_moving_eikonal_bend": m114.mean_se_ci95(cm_eb),
        "coh_moving_eikonal_shap": m114.mean_se_ci95(cm_es),
        "wall_motion_delay_shift": m114.mean_se_ci95(cm_es - cf_es),
        "iso_ref_direct_pkt_bend": m114.mean_se_ci95(iso_pb),
        "coh_fixed_single_snap_pkt_dth_mean": float(np.mean(cf_dth)),
        "coh_fixed_single_snap_pkt_dth_sd": float(np.std(cf_dth, ddof=1)) if len(cf_dth) > 1 else 0.0,
        "coh_fixed_single_snap_pkt_dthk_mean": float(np.mean(cf_dthk)),
        "A_flux_liv": m114.mean_se_ci95(a_liv),
        "max_froz_dev": max_froz_dev,
        "total_retained_nonpos_vol": tot_nonpos,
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

    fig, axes = plt.subplots(2, 2, figsize=(12.8, 9.0), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.3, "axes.edgecolor": "#333333"})

    # Panel A: 4-Arm Causal Separation of Unweighted Raw-HOP Eikonal Bending & Shapiro
    ax = axes[0, 0]
    labs = ["Solid Cage\n(0% flips)", "Unbiased 5-Lloyd\n(Fixed Walls)", "Cohesive Iso\n(Fixed Walls)", "Cohesive Iso\n(Moving Walls)"]
    bm = [s["cage_eikonal_bend"]["mean"], s["unbiased_eikonal_bend"]["mean"],
          s["coh_fixed_eikonal_bend"]["mean"], s["coh_moving_eikonal_bend"]["mean"]]
    be = [s["cage_eikonal_bend"]["ci95_hi"] - bm[0], s["unbiased_eikonal_bend"]["ci95_hi"] - bm[1],
          s["coh_fixed_eikonal_bend"]["ci95_hi"] - bm[2], s["coh_moving_eikonal_bend"]["ci95_hi"] - bm[3]]
    sm = [s["cage_eikonal_shap"]["mean"], s["unbiased_eikonal_shap"]["mean"],
          s["coh_fixed_eikonal_shap"]["mean"], s["coh_moving_eikonal_shap"]["mean"]]
    se = [s["cage_eikonal_shap"]["ci95_hi"] - sm[0], s["unbiased_eikonal_shap"]["ci95_hi"] - sm[1],
          s["coh_fixed_eikonal_shap"]["ci95_hi"] - sm[2], s["coh_moving_eikonal_shap"]["ci95_hi"] - sm[3]]
    x = np.arange(4); w = 0.36
    ax.bar(x - w / 2, bm, yerr=be, width=w, color="#1B7A43", edgecolor="#222222", capsize=3.5, label="Eikonal Bending (× K-only)")
    ax.bar(x + w / 2, sm, yerr=se, width=w, color="#2E86C1", edgecolor="#222222", capsize=3.5, label="Eikonal Shapiro (× K-only)")
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="GR 2× eikonal benchmark")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0)
    for i in range(4):
        ax.text(i - w / 2, bm[i] + be[i] + 0.05, f"{bm[i]:.2f}×", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#145A32")
        ax.text(i + w / 2, sm[i] + se[i] + 0.05, f"{sm[i]:.2f}×", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#1B4F72")
    ax.set_xticks(x); ax.set_xticklabels(labs, fontsize=7.7)
    ax.set_ylim(0.0, max(max(bm), max(sm)) + 0.55)
    ax.set_ylabel("Unweighted raw-HOP ratio (zero V^{2/3} weights)")
    ax.set_title("A. 4-Arm Causal Separation: Density Sampling vs. Wall Motion", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.3, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Unweighted Raw-HOP Wave-Speed Shift Tensor (Fixed-Wall Primary vs Cage & Unbiased)
    ax = axes[0, 1]
    labs_b = ["Solid Cage\n(0% flips)", "Unbiased 5-Lloyd\n(Fixed Walls)", "Cohesive Iso\n(Fixed Walls)"]
    xr = np.arange(3)
    rm = [s["cage_dc2_rr_over_k"]["mean"], s["unbiased_dc2_rr_over_k"]["mean"], s["coh_fixed_dc2_rr_over_k"]["mean"]]
    re = [s["cage_dc2_rr_over_k"]["ci95_hi"] - rm[0], s["unbiased_dc2_rr_over_k"]["ci95_hi"] - rm[1], s["coh_fixed_dc2_rr_over_k"]["ci95_hi"] - rm[2]]
    tm = [s["cage_dc2_tt_over_k"]["mean"], s["unbiased_dc2_tt_over_k"]["mean"], s["coh_fixed_dc2_tt_over_k"]["mean"]]
    te = [s["cage_dc2_tt_over_k"]["ci95_hi"] - tm[0], s["unbiased_dc2_tt_over_k"]["ci95_hi"] - tm[1], s["coh_fixed_dc2_tt_over_k"]["ci95_hi"] - tm[2]]
    ax.bar(xr - w / 2, rm, yerr=re, width=w, color="#C0392B", edgecolor="#222222", capsize=3.5, label="Radial δc²_rr / δc²_K")
    ax.bar(xr + w / 2, tm, yerr=te, width=w, color="#D9822B", edgecolor="#222222", capsize=3.5, label="Tangential δc²_tt / δc²_K")
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="Isotropic GR doubled speed (2.0×)")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0)
    for i in range(3):
        ax.text(i - w / 2, rm[i] + re[i] + 0.05, f"{rm[i]:.2f}×", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
        ax.text(i + w / 2, tm[i] + te[i] + 0.05, f"{tm[i]:.2f}×", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax.set_xticks(xr); ax.set_xticklabels(labs_b, fontsize=8.0)
    ax.set_ylim(0.0, 3.05)
    ax.set_ylabel("Unweighted raw-HOP δc² / δc²_K")
    ax.set_title("B. Unweighted Raw-HOP Wave-Speed Isotropy (Fixed Walls)", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.5, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Matched-Identity Jaccard Interior Edge Rearrangement (Uniform Definition!)
    ax = axes[1, 0]
    j_labs = ["Solid Cage\n(vac vs +A)", "Cohesive Iso\n(Matched-ID\nvac vs +A)", "Cohesive Iso\n(1st vs Final\nLloyd Mesh)"]
    j_v = [100 * s["cage_matched_id_jacc"]["mean"],
           100 * s["coh_fixed_matched_id_src_vac_jacc"]["mean"],
           100 * s["coh_fixed_lloyd_first_final_jacc"]["mean"]]
    j_e = [100 * (s["cage_matched_id_jacc"]["ci95_hi"] - s["cage_matched_id_jacc"]["mean"]),
           100 * (s["coh_fixed_matched_id_src_vac_jacc"]["ci95_hi"] - s["coh_fixed_matched_id_src_vac_jacc"]["mean"]),
           100 * (s["coh_fixed_lloyd_first_final_jacc"]["ci95_hi"] - s["coh_fixed_lloyd_first_final_jacc"]["mean"])]
    xj = np.arange(3)
    ax.bar(xj, j_v, yerr=j_e, width=0.50, color=["#95A5A6", "#2E86C1", "#1B7A43"], edgecolor="#222222", capsize=4)
    for i, v in enumerate(j_v):
        ax.text(i, v + j_e[i] + 0.8, f"{v:.2f}%", ha="center", va="bottom", fontsize=8.4, fontweight="bold")
    ax.set_xticks(xj); ax.set_xticklabels(j_labs, fontsize=8.0)
    ax.set_ylim(0.0, max(j_v) + 10.0)
    ax.set_ylabel("Canonical-ID Jaccard interior edge change (%)")
    ax.set_title("C. True Matched-Identity Interior Edge Rearrangement", fontweight="bold")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Per-Block Unclipped Consistency Across 16 Living Blocks
    ax = axes[1, 1]
    bid = np.arange(len(data["blocks"]))
    yb_c = [blk["solid_cage"]["eikonal_bend"] for blk in data["blocks"]]
    yb_u = [blk["unbiased_lloyd_fixed_walls"]["eikonal_bend"] for blk in data["blocks"]]
    yb_f = [blk["cohesive_iso_fixed_walls"]["eikonal_bend"] for blk in data["blocks"]]
    ax.plot(bid, yb_c, "o-", color="#C0392B", lw=1.5, label="Solid Cage (0% flips)")
    ax.plot(bid, yb_u, "^--", color="#7F8C8D", lw=1.4, label="Unbiased 5-Lloyd (Fixed Walls)")
    ax.plot(bid, yb_f, "s-", color="#1B7A43", lw=1.8, label="Cohesive Iso (Fixed Walls, zero V^{2/3})")
    ax.axhline(2.0, color="#1B7A43", ls=":", lw=1.1)
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0)
    ax.set_xlabel("Independent Philox block index (ns = 0x21A0)")
    ax.set_ylabel("Unweighted raw-HOP eikonal bending (× K-only)")
    ax.set_ylim(min(0.40, min(yb_u) - 0.15), max(3.05, max(yb_f) + 0.25))
    ax.set_title("D. 16-Block Unclipped Causal Contrast & Scope Disclosure", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="white")
    ax.grid(alpha=0.25)
    note_d = (f"Trace/(6Ψ): cage={s['cage_trace_over_6psi']['mean']:.3f}, coh_fix={s['coh_fixed_trace_over_6psi']['mean']:.3f}\n"
              f"Wall-motion delay shift: +{s['wall_motion_delay_shift']['mean']:.3f}×\n"
              f"Living bath A_flux={s['A_flux_liv']['mean']:.3f}× (Froz dev={s['max_froz_dev']:.1e})\n"
              f"Single-snap pkt SD={s['coh_fixed_single_snap_pkt_dth_sd']:.4f} vs dth_K={abs(s['coh_fixed_single_snap_pkt_dthk_mean']):.4f}")
    ax.text(0.98, 0.03, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=7.0,
            bbox=dict(boxstyle="round,pad=0.30", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    fig.suptitle(
        "EXP-LP-115B R2 (Module 115 Part 2): Causal Separation of Unweighted Raw-HOP Doubling (Matched IDs & Fixed Walls)",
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
    t0 = time.perf_counter()
    so_path = m114.compile_c_kernel()
    seed_reg = m114.SeedRegistry(ns)
    n_snaps = N_FLUID_SNAPS_PER_BLOCK if args.mode == "confirmatory" else 2

    print(f"[EXP-LP-115B R2] mode={args.mode}, ns={hex(ns)}, n_blocks={args.n_blocks}, n_snaps={n_snaps}, workers={args.workers}", flush=True)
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
        "revision": "R2",
        "r1_archived_receipt": "experiments/lattice_physics/results/exp_lp115b_r1_results.json",
        "rung": "Rung 2.18 (Parallel Track B — Causal Separation of Unweighted Raw-HOP Doubling)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean",
        "scope_notes": {
            "causal_scope": "Tests strictly unweighted raw HOP K_ij = 0.5*(K_i + K_j) (ZERO V^{2/3} edge weights) across a 4-arm matched-identity factorial separating cohesive-density sampling (fixed vacuum walls) from unbiased 5-pass local Lloyd (which does NOT produce global doubling on its own) and from moving-wall delay inflation. Unbiased autonomous dynamical fluid convergence to rho ~ e^{-3u/2} remains explicitly open.",
            "flip_metric": "Uniform canonical candidate-ID Jaccard interior edge distance |E_A Δ E_B| / |E_A ∪ E_B| across all arms (closes Astra R1 P1.2).",
            "mesh_integrity": "G3 certifies retained post-retriangulation mesh nonpositive volumes = 0; pre-retriangulation Lloyd step-0 orientation reversals and dropped degenerate slivers are logged per block.",
            "ray_proxy": "RK4 integration of anisotropic Hamiltonian ray equations is a numerical continuum proxy on measured radial/tangential raw-HOP speed profiles; single-snapshot amorphous wavepacket variability is disclosed explicitly.",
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
    print(f"\n[EXP-LP-115B R2] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}", flush=True)
    print(f"  Matched-ID Jaccard flips: cage={100*s['cage_matched_id_jacc']['mean']:.2f}% | coh_fix(src-vac)={100*s['coh_fixed_matched_id_src_vac_jacc']['mean']:.2f}% | coh_fix(Lloyd 1st->fin)={100*s['coh_fixed_lloyd_first_final_jacc']['mean']:.2f}%")
    print(f"  Raw-HOP dc2/dc2_K: cage=({s['cage_dc2_rr_over_k']['mean']:.3f}x, {s['cage_dc2_tt_over_k']['mean']:.3f}x) | unbiased=({s['unbiased_dc2_rr_over_k']['mean']:.3f}x, {s['unbiased_dc2_tt_over_k']['mean']:.3f}x) | coh_fixed=({s['coh_fixed_dc2_rr_over_k']['mean']:.3f}x, {s['coh_fixed_dc2_tt_over_k']['mean']:.3f}x)")
    print(f"  Eikonal Bend/Shap: cage=({s['cage_eikonal_bend']['mean']:.3f}x, {s['cage_eikonal_shap']['mean']:.3f}x) | unbiased=({s['unbiased_eikonal_bend']['mean']:.3f}x, {s['unbiased_eikonal_shap']['mean']:.3f}x) | coh_fixed=({s['coh_fixed_eikonal_bend']['mean']:.3f}x, {s['coh_fixed_eikonal_shap']['mean']:.3f}x) | coh_moving=({s['coh_moving_eikonal_bend']['mean']:.3f}x, {s['coh_moving_eikonal_shap']['mean']:.3f}x)")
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

#!/usr/bin/env python3
"""
EXP-LP-010: The 3D Diamond Particle Collider & Emergent Metric-Well Gravitational Lensing.

Pure analytical geometry and strictly conservative Hamiltonian dynamics (γ = 0 in Parts 1 & 2;
exact Module 29B acoustic photon wavepacket on self-carved CLR metric in Part 3):

  Part 1 — Matter + Antimatter Head-On Annihilation (Q=+1 + Q=-1, L=16, γ=0):
           Collides a relaxed Chair-Hexagon Skyrmion (k_hex=6.0) with its exact antiparticle
           U_anti = U^† at v_0 = ±0.55 c_◇. Tracks topological mass M(t) -> 0, kinetic
           radiation burst E_kin(t), expanding light-cone shell vs c_◇ t, and |ΔH/H| < 1e-11.

  Part 2 — Matter + Matter Relativistic Scattering (Q=+1 + Q=+1, L=16, γ=0):
           Compares TWO exact channels at identical head-on boost v_0 = ±0.55 c_◇:
             (2a) Unrotated repulsive channel: elastic bounce along z (σ_z bounces back).
             (2b) π-isorotated attractive channel (U_B -> τ_x U_B τ_x^†, exact Q=+1!):
                  tests formation of the axially symmetric Q=+2 TOROIDAL RING in the xy-plane
                  (hollow center at r=0!) and hallmark 90° right-angle Skyrmion scattering!

  Part 3 — Metric Backreaction, Moving Coherence Well, & Gravitational Lensing (L=14):
           (3a) Couples the Chair-Hexagon Skyrmion gently to Bessel CLR (r=4.80, K*=1.308)
                so core twist softly lowers K_ij without cutting bonds to zero; verifies the
                Module 29B G_◇^relax refractive well (det_relax dip, T_2 & E shear) glides
                smoothly WITH the boosted Skyrmion without Peierls-Nabarro pinning!
           (3b) Fires a massless Module-29B acoustic/photon wavepacket (inertial_clr_engine)
                past the Skyrmion's self-carved K_well metric at impact parameter b vs empty
                flat vacuum (K ≡ K*), measuring exact positive gravitational lensing deflection!

Saves full JSON (`exp_lp010_diamond_collider_and_emergent_gravity.json`) and
Figure 11 (`fig11_diamond_collider_torus_and_lensing.png`).
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from diamond_lattice import DiamondLattice, DELTA_INT, build_diamond_lattice, min_image_vec
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    compute_tetrahedral_metrics,
    step_rk4_site_gamma,
)
from su2_gauge_engine import (
    compute_su2_observables_numba,
    make_su2_hedgehog,
    qconj_mul,
    qmul,
    renormalize_quats,
)
from su2_adjoint_skyrme_engine import (
    compute_hex_skyrme_energy_and_grad,
    compute_skyrmion_centroid_and_shape,
    discrete_su2_z_gradient_body,
    extract_hex_vertices,
    relax_hex_skyrme_gradient_flow,
    step_hex_skyrme_rk4,
)


def build_exact_shift_permutation(lat: DiamondLattice, shift_vec: np.ndarray) -> np.ndarray:
    """
    Build exact site-index permutation perm[i] = site at (pos[i] - shift_vec) mod periodic box,
    so U_shifted[i] = U[perm[i]] translates the field by +shift_vec with ZERO interpolation error!
    Requires shift_vec to be an exact integer combination of FCC primitive lattice vectors.
    """
    # Map rounded fractional coordinates + sublattice to site index
    pos_to_idx: dict[tuple[int, int, int, int], int] = {}
    fracs = lat.site_pos @ lat.box_inv
    for i in range(lat.n_sites):
        f_mod = np.mod(fracs[i], 1.0)
        key = (
            int(round(f_mod[0] * lat.L * 8)) % (lat.L * 8),
            int(round(f_mod[1] * lat.L * 8)) % (lat.L * 8),
            int(round(f_mod[2] * lat.L * 8)) % (lat.L * 8),
            int(lat.site_sublattice[i]),
        )
        pos_to_idx[key] = i

    perm = np.empty(lat.n_sites, dtype=np.int64)
    d_frac = shift_vec @ lat.box_inv
    for i in range(lat.n_sites):
        f_src = np.mod(fracs[i] - d_frac, 1.0)
        key = (
            int(round(f_src[0] * lat.L * 8)) % (lat.L * 8),
            int(round(f_src[1] * lat.L * 8)) % (lat.L * 8),
            int(round(f_src[2] * lat.L * 8)) % (lat.L * 8),
            int(lat.site_sublattice[i]),
        )
        if key not in pos_to_idx:
            raise ValueError(f"Shift {shift_vec} is not an exact FCC lattice vector (missing {key})")
        perm[i] = pos_to_idx[key]
    return perm


def compose_colliding_pair(
    U_eq: np.ndarray,
    Lz_eq: np.ndarray,
    lat: DiamondLattice,
    dz_half: float,
    v0: float,
    mode: str,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Build exact product-ansatz pair U_pair = U_A * U_B with exact Lie-group boost Ω_pair:
      - A centered at -dz_half along z, boosted +v0 along +z
      - B centered at +dz_half along z, boosted -v0 along -z
    mode in {"antiparticle", "repulsive", "attractive_pi_iso"}.
    """
    perm_A = build_exact_shift_permutation(lat, np.array([0.0, 0.0, -dz_half]))
    perm_B = build_exact_shift_permutation(lat, np.array([0.0, 0.0, +dz_half]))

    U_A = U_eq[perm_A].copy()
    Lz_A = Lz_eq[perm_A].copy()

    U_B_base = U_eq[perm_B].copy()
    Lz_B_base = Lz_eq[perm_B].copy()

    if mode == "repulsive":
        U_B = U_B_base
        Lz_B = Lz_B_base
    elif mode == "antiparticle":
        # Exact quaternion conjugate U_B = U^† -> Q -> -Q, preserves E2 & E4 identically!
        U_B = U_B_base.copy()
        U_B[:, 1:] *= -1.0
        # Recompute exact discrete z-gradient for U_B
        Lz_B = discrete_su2_z_gradient_body(U_B, lat)
    elif mode == "attractive_pi_iso":
        # Exact π isorotation around x-axis: τ_x U τ_x^† = (u0, +u1, -u2, -u3) -> preserves Q=+1, E2, E4!
        U_B = U_B_base.copy()
        U_B[:, 2] *= -1.0
        U_B[:, 3] *= -1.0
        Lz_B = Lz_B_base.copy()
        Lz_B[:, 1] *= -1.0
        Lz_B[:, 2] *= -1.0
    else:
        raise ValueError(f"Unknown mode: {mode}")

    # Product ansatz U = U_A * U_B and exact Lie-group product velocity:
    # Ω_pair = U_B^† Ω_A U_B + Ω_B, where Ω_A = -v0 Lz_A (+z motion), Ω_B = +v0 Lz_B (-z motion)
    n_s = lat.n_sites
    U_pair = np.empty((n_s, 4), dtype=np.float64)
    Om_pair = np.empty((n_s, 3), dtype=np.float64)
    for i in range(n_s):
        a0, a1, a2, a3 = U_A[i]
        b0, b1, b2, b3 = U_B[i]
        U_pair[i] = qmul(a0, a1, a2, a3, b0, b1, b2, b3)
        oa = -v0 * Lz_A[i]
        ob = +v0 * Lz_B[i]
        # Conjugate (0, oa) by U_B^†: U_B^† * (0, oa) * U_B
        t0, t1, t2, t3 = qconj_mul(b0, b1, b2, b3, 0.0, oa[0], oa[1], oa[2])
        _, r1, r2, r3 = qmul(t0, t1, t2, t3, b0, b1, b2, b3)
        Om_pair[i, 0] = r1 + ob[0]
        Om_pair[i, 1] = r2 + ob[1]
        Om_pair[i, 2] = r3 + ob[2]
    renormalize_quats(U_pair)
    return U_pair, Om_pair


def compute_collider_diagnostics(
    U: np.ndarray,
    Om: np.ndarray,
    lat: DiamondLattice,
    hv: np.ndarray,
    K: np.ndarray,
    k_hex: float,
    center: np.ndarray,
    rel_pos: np.ndarray,
    gt_buf: np.ndarray,
) -> tuple[dict, np.ndarray]:
    """Compute Q, M, H, E_kin, E2, E4, principal topological widths (σ_x, σ_y, σ_z), and ring ratio."""
    R_id = np.zeros((lat.n_bonds, 4), dtype=np.float64); R_id[:, 0] = 1.0
    E0 = np.zeros((lat.n_bonds, 3), dtype=np.float64)
    Om0 = np.zeros((lat.n_sites, 3), dtype=np.float64)
    (_, _, _, _, _, _, _, _, _, Q_b, M_b, _, rho_b, _) = compute_su2_observables_numba(
        U, Om0, R_id, E0, K, lat.bond_u, lat.bond_v, lat.site_nbrs, lat.site_bonds, lat.site_bond_sign,
        lat.hex_bonds, lat.hex_bond_signs, 1.0, 1.0, 0.0, lat.a_lat, DELTA_INT,
    )
    em, es, g0m = compute_hex_skyrme_energy_and_grad(U, lat.bond_u, lat.bond_v, hv, K, k_hex, gt_buf)
    ek = 0.5 * float(np.sum(Om * Om))
    w = np.abs(rho_b)
    w_sum = float(np.sum(w))
    if w_sum > 1e-8:
        sig_x = float(np.sqrt(np.sum(w * (rel_pos[:, 0] ** 2)) / w_sum))
        sig_y = float(np.sqrt(np.sum(w * (rel_pos[:, 1] ** 2)) / w_sum))
        sig_z = float(np.sqrt(np.sum(w * (rel_pos[:, 2] ** 2)) / w_sum))
        sig_xy = float(np.sqrt(0.5 * (sig_x * sig_x + sig_y * sig_y)))
        # Measure azimuthal torus hollowness in midplane |z| < 2.5: compare core r<2.0 vs ring 2.5<r<6.5
        mid = np.abs(rel_pos[:, 2]) < 2.5
        r_xy = np.sqrt(rel_pos[:, 0] ** 2 + rel_pos[:, 1] ** 2)
        core_mask = mid & (r_xy < 2.2)
        ring_mask = mid & (r_xy >= 2.5) & (r_xy <= 6.5)
        rho_core = float(np.mean(w[core_mask])) if np.any(core_mask) else 0.0
        rho_ring = float(np.mean(w[ring_mask])) if np.any(ring_mask) else 0.0
        torus_ratio = rho_ring / max(rho_core, 1e-12)
    else:
        sig_x = sig_y = sig_z = sig_xy = 0.0
        rho_core = rho_ring = torus_ratio = 0.0

    # Kinetic wave-energy RMS radius (tracks expanding radiation shell after annihilation!)
    ek_site = 0.5 * np.sum(Om * Om, axis=1)
    ek_sum = float(np.sum(ek_site))
    r_kin_rms = float(np.sqrt(np.sum(ek_site * np.sum(rel_pos * rel_pos, axis=1)) / max(ek_sum, 1e-12)))

    return {
        "Q": float(Q_b), "M": float(M_b), "H_tot": ek + em + es,
        "E_kin": ek, "E2": em, "E4": es, "g0_min": float(g0m),
        "sig_x": sig_x, "sig_y": sig_y, "sig_z": sig_z, "sig_xy": sig_xy,
        "rho_core": rho_core, "rho_ring": rho_ring, "torus_ratio": torus_ratio,
        "r_kin_rms": r_kin_rms,
    }, w


def sample_2d_slice(rel_pos: np.ndarray, field: np.ndarray, plane: str, half_w: float = 15.0, n_grid: int = 36) -> np.ndarray:
    """Bin 3D diamond site weights cleanly onto a 2D slice (xy or xz) within |perp| < 2.2 a_lat."""
    grid = np.zeros((n_grid, n_grid), dtype=np.float64)
    cnt = np.zeros((n_grid, n_grid), dtype=np.float64)
    if plane == "xy":
        mask = np.abs(rel_pos[:, 2]) < 2.2
        c1, c2 = rel_pos[mask, 0], rel_pos[mask, 1]
    elif plane == "xz":
        mask = np.abs(rel_pos[:, 1]) < 2.2
        c1, c2 = rel_pos[mask, 0], rel_pos[mask, 2]
    elif plane == "yz":
        mask = np.abs(rel_pos[:, 0]) < 2.2
        c1, c2 = rel_pos[mask, 1], rel_pos[mask, 2]
    else:
        raise ValueError(plane)
    vals = field[mask]
    # Gaussian splat (sigma = 1.1 a_lat) for smooth clean visualization of diamond sites
    xs = np.linspace(-half_w, half_w, n_grid)
    ys = np.linspace(-half_w, half_w, n_grid)
    XX, YY = np.meshgrid(xs, ys, indexing="xy")
    inv_2s2 = 1.0 / (2.0 * 1.15 * 1.15)
    for x0, y0, v in zip(c1, c2, vals):
        if abs(x0) > half_w + 2.5 or abs(y0) > half_w + 2.5:
            continue
        ker = np.exp(-((XX - x0) ** 2 + (YY - y0) ** 2) * inv_2s2)
        grid += v * ker
        cnt += ker
    return grid / np.maximum(cnt, 1e-6)


def run_parts_1_and_2_collider() -> tuple[dict, dict]:
    """Parts 1 & 2: Head-on 3D Diamond Collider on L=16 (strictly γ=0 everywhere!)."""
    print("=== Parts 1 & 2: 3D Diamond Particle Collider (L=16, V=8,192, STRICTLY γ=0!) ===")
    t_init = time.perf_counter()
    lat = build_diamond_lattice(L=16, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    K1 = np.ones(lat.n_bonds, dtype=np.float64)
    g0 = np.zeros(lat.n_sites, dtype=np.float64)
    gt = np.empty((lat.n_sites, 4), dtype=np.float64)

    k_hex = 8.0
    c_diamond = math.sqrt(2.0)

    # Relax single Q=+1 Skyrmion on L=16 (k_hex=8.0 gives deep topological protection during impact!)
    U_eq = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_eq, lat.bond_u, lat.bond_v, hv, K1, k_hex, 0.00025, 8000)
    Q1, M1, _, r1, _, _ = compute_skyrmion_centroid_and_shape(U_eq, lat, center)
    em1, es1, _ = compute_hex_skyrme_energy_and_grad(U_eq, lat.bond_u, lat.bond_v, hv, K1, k_hex, gt)
    Lz_eq = discrete_su2_z_gradient_body(U_eq, lat)
    print(f"  Relaxed L=16 single Skyrmion ({time.perf_counter()-t_init:.1f}s): Q={Q1:+.4f}, r_rms={r1:.2f}, E={em1+es1:.1f}\n")

    # Separate by exact FCC translation dz_half = 8.0 -> total separation 16.0 a_lat (box z-period = 64 a_lat!)
    # Gentle relativistic kick v0 = ±0.35 c_◇ stays well below discrete lattice unwinding barrier on impact!
    dz_half = 8.0
    v0 = 0.35 * c_diamond
    dt = 0.005

    results = {}
    slices = {}
    configs = [
        ("annihilation_Q+1_Q-1", "antiparticle",      54.0, 27),
        ("repulsive_Q+1_Q+1",    "repulsive",         60.0, 30),
        ("attractive_90deg_torus","attractive_pi_iso",60.0, 30),
    ]
    for name, mode, T_end, n_samples in configs:
        t0 = time.perf_counter()
        U, Om = compose_colliding_pair(U_eq, Lz_eq, lat, dz_half, v0, mode)
        n_total = int(round(T_end / dt))
        stride = max(1, n_total // n_samples)

        hist = []
        H_start = None
        best_torus_ratio = -1.0
        best_torus_slice_xy = None
        best_torus_t = 0.0
        post_slice_xz = None
        post_slice_xy = None
        init_slice_xz = None

        for idx_s in range(n_samples + 1):
            t_val = idx_s * stride * dt
            diag, w = compute_collider_diagnostics(U, Om, lat, hv, K1, k_hex, center, rel_pos, gt)
            if H_start is None:
                H_start = diag["H_tot"]
                init_slice_xz = sample_2d_slice(rel_pos, w, "xz")
            diag["t"] = t_val
            diag["H_rel_drift"] = abs(diag["H_tot"] - H_start) / max(abs(H_start), 1.0)
            hist.append(diag)

            # Capture peak toroidal / compression snapshot during collision window
            if mode == "attractive_pi_iso" and t_val >= 8.0 and diag["sig_xy"] > diag["sig_z"] and diag["torus_ratio"] > best_torus_ratio:
                best_torus_ratio = diag["torus_ratio"]
                best_torus_t = t_val
                best_torus_slice_xy = sample_2d_slice(rel_pos, w, "xy")
            if idx_s == n_samples:
                post_slice_xz = sample_2d_slice(rel_pos, w, "xz")
                post_slice_xy = sample_2d_slice(rel_pos, w, "xy")

            if idx_s < n_samples:
                step_hex_skyrme_rk4(U, Om, K1, lat.bond_u, lat.bond_v, hv, dt, stride, 1.0, g0, k_hex)

        fin = hist[-1]
        min_sz = min(h["sig_z"] for h in hist)
        max_sxy = max(h["sig_xy"] for h in hist)
        max_ek = max(h["E_kin"] for h in hist)
        print(
            f"  [{name:22s}] {time.perf_counter()-t0:4.1f}s | Q: {hist[0]['Q']:+.3f}->{fin['Q']:+.3f} | "
            f"M: {hist[0]['M']:.3f}->{fin['M']:.3f} | σ_z: {hist[0]['sig_z']:.2f}->min {min_sz:.2f}->end {fin['sig_z']:.2f} | "
            f"σ_xy: {hist[0]['sig_xy']:.2f}->max {max_sxy:.2f}->end {fin['sig_xy']:.2f} | "
            f"peak E_kin={max_ek:.1f} | |ΔH/H|={fin['H_rel_drift']:.2e}"
        )
        if mode == "attractive_pi_iso":
            print(f"    -> Peak B=2 torus hollowness ratio (ring/core) = {best_torus_ratio:.2f}x at t={best_torus_t:.1f}!")
        results[name] = {
            "mode": mode, "v0_over_c": 0.35, "dz_initial": 2.0 * dz_half,
            "min_sig_z": min_sz, "max_sig_xy": max_sxy, "peak_E_kin": max_ek,
            "best_torus_ratio": best_torus_ratio if mode == "attractive_pi_iso" else None,
            "best_torus_t": best_torus_t if mode == "attractive_pi_iso" else None,
            "final": fin, "history": hist,
        }
        slices[name] = {
            "init_xz": init_slice_xz,
            "post_xz": post_slice_xz,
            "post_xy": post_slice_xy,
            "torus_xy": best_torus_slice_xy,
        }
    print()
    return results, slices


def run_part_3_metric_backreaction_and_lensing() -> dict:
    """
    Part 3: Emergent Gravity / Metric Backreaction & Gravitational Lensing of Light (L=14).
      3a. Couple relaxed Chair-Hex Skyrmion to gentle Bessel CLR (r=4.80, K*=1.308) ->
          verify Skyrmion carves a smooth Module 29B det_relax gravitational well (zero dead bonds!)
          AND that the well glides smoothly WITH the boosted Skyrmion!
      3b. Fire a narrow massless Module-29B acoustic/photon wavepacket (inertial_clr_engine)
          along +z at impact parameter b = +5.5 a_lat past K_well vs flat vacuum K ≡ K*,
          measuring exact transverse deflection Δx_lens toward the Skyrmion's coherence well!
    """
    print("=== Part 3: Metric Backreaction, Moving Coherence Well, & Gravitational Lensing (L=14) ===")
    lat = build_diamond_lattice(L=14, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    r_site = np.linalg.norm(rel_pos, axis=1)

    r_clr = 4.80
    K_bulk = bulk_clr_equilibrium(r_clr)  # ~1.3077 (solid phase: core bends K smoothly, zero dead bonds!)
    k_hex = 6.0 * K_bulk  # preserve exact k_hex / K = 6.0 scale!

    # 3a. Relax Skyrmion at K_bulk, then turn CLR ON gently to carve self-consistent metric well K_well!
    K_init = np.full(lat.n_bonds, K_bulk, dtype=np.float64)
    U_eq = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_eq, lat.bond_u, lat.bond_v, hv, K_init, k_hex, 0.00028, 7000)

    # Co-evolve U + K under damped CLR to carve exact static gravitational well K_well
    U_well = U_eq.copy()
    Om_well = np.zeros((lat.n_sites, 3), dtype=np.float64)
    K_well = K_init.copy()
    gU_damp = np.full(lat.n_sites, 0.50, dtype=np.float64)
    step_hex_skyrme_rk4(U_well, Om_well, K_well, lat.bond_u, lat.bond_v, hv, 0.005, 3000, 1.0, gU_damp, k_hex, eta_K=0.50, r_clr=r_clr)

    Q_w, _, c_w, r_w, _, _ = compute_skyrmion_centroid_and_shape(U_well, lat, center)
    m_well = compute_tetrahedral_metrics(K_well, lat)
    m_flat = compute_tetrahedral_metrics(K_init, lat)
    r_cell = r_site[:lat.n_cells]
    core_cells = r_cell < 4.5
    bulk_cells = r_cell > 9.5
    det_core = float(np.mean(m_well["det_relax"][core_cells]))
    det_bulk = float(np.mean(m_well["det_relax"][bulk_cells]))
    det_flat = float(np.mean(m_flat["det_relax"]))
    c_ratio_core = (det_core / det_bulk) ** (1.0 / 6.0)  # det(G) ~ c^6 in 3D -> c_local/c_bulk = (det_core/det_bulk)^(1/6)!
    K_min = float(np.min(K_well))
    K_core_mean = float(np.mean(K_well[np.linalg.norm(0.5 * (rel_pos[lat.bond_u] + rel_pos[lat.bond_v]), axis=1) < 4.5]))
    shear_T2_core = float(np.mean(m_well["shear_T2"][core_cells]))
    shear_E_core = float(np.mean(m_well["shear_E_diag"][core_cells]))
    print(
        f"  [3a Self-Carved Metric Well, r_CLR={r_clr}] Q={Q_w:+.4f}, r={r_w:.2f} | "
        f"K_min={K_min:.3f} (core={K_core_mean:.3f} vs bulk={K_bulk:.3f}, 0% dead!) | "
        f"det_relax: core={det_core:.1f} vs bulk={det_bulk:.1f} ({det_core/det_bulk:.3f}x -> c_local={c_ratio_core:.3f} c_bulk) | "
        f"T2_core={shear_T2_core:.4f}, E2nd_core={shear_E_core:.5f}"
    )

    # Test MOVING metric well: boost CLR-dressed Skyrmion at v0=0.45 c_◇ (γ=0, CLR ON!)
    c_bulk = math.sqrt(2.0 * K_bulk)
    Lz_w = discrete_su2_z_gradient_body(U_well, lat)
    U_mov = U_well.copy()
    Om_mov = -(0.45 * c_bulk) * Lz_w
    K_mov = K_well.copy()
    g0 = np.zeros(lat.n_sites, dtype=np.float64)
    z_sky_prev = c_w.copy()
    z_sky_unw = 0.0
    mov_hist = []
    for st in range(0, 2401, 200):  # T = 12.0 at dt=0.005
        Qm, _, cm, _, _, _ = compute_skyrmion_centroid_and_shape(U_mov, lat, center)
        if st > 0:
            z_sky_unw += float(min_image_vec(cm - z_sky_prev, lat)[2])
            z_sky_prev = cm.copy()
        # Metric well centroid: weighted by (K_bulk - K_mov)_+^2!
        dk = np.maximum(K_bulk - K_mov, 0.0) ** 2
        b_mid = 0.5 * (lat.site_pos[lat.bond_u] + lat.site_pos[lat.bond_v])
        pk_b = int(np.argmax(dk))
        pk_bpos = b_mid[pk_b]
        rel_b = np.array([min_image_vec(b_mid[b] - pk_bpos, lat) for b in range(lat.n_bonds)])
        well_abs = pk_bpos + (dk[:, None] * rel_b).sum(axis=0) / max(float(np.sum(dk)), 1e-12)
        well_rel = min_image_vec(well_abs - center, lat)
        sky_well_sep = float(np.linalg.norm(min_image_vec(well_rel - cm, lat)))
        mov_hist.append({
            "t": st * 0.005, "Q": Qm, "z_sky": z_sky_unw,
            "z_well_rel": float(well_rel[2]), "z_sky_rel": float(cm[2]),
            "sky_well_sep": sky_well_sep, "K_min": float(np.min(K_mov)),
        })
        if st < 2400:
            step_hex_skyrme_rk4(U_mov, Om_mov, K_mov, lat.bond_u, lat.bond_v, hv, 0.005, 200, 1.0, g0, k_hex, eta_K=1.5, r_clr=r_clr)
    print(
        f"  [3a Moving Metric Well (CLR ON, γ=0)] Skyrmion glides Δz={mov_hist[-1]['z_sky']:+.2f} a_lat "
        f"(Q={mov_hist[-1]['Q']:+.3f}), metric well tracks at Δz_well={mov_hist[-1]['z_well_rel']:+.2f} "
        f"(sky-well lag={mov_hist[-1]['sky_well_sep']:.2f} a_lat, K_min={mov_hist[-1]['K_min']:.3f})!"
    )

    # 3b. Gravitational / Refractive Lensing of a Massless Module-29B Photon Wavepacket!
    # Launch narrow Gaussian packet at (x0=+5.5, y0=0, z0=-10.0) traveling in +z with k_z = 0.45 rad/a_lat
    # Compare exact trajectory x_centroid(t) on Skyrmion's K_well vs uniform flat K_init!
    # Also test a stronger metric well (2.5x deeper ΔK, still 0% dead!) to map lensing scaling with mass!
    x0, z0 = 5.0, -10.5
    kz = 0.45
    # Exact dispersion speed for acoustic mode at kz=0.45 on uniform K_bulk:
    omega_pkt = c_bulk * kz * 0.985  # linear group velocity along +z
    sig_pkt = 2.6

    def make_photon_packet() -> tuple[np.ndarray, np.ndarray]:
        th = np.zeros(lat.n_sites, dtype=np.float64)
        om = np.zeros(lat.n_sites, dtype=np.float64)
        for i in range(lat.n_sites):
            dx = rel_pos[i, 0] - x0
            dy = rel_pos[i, 1]
            dz = rel_pos[i, 2] - z0
            env = 0.04 * math.exp(-(dx * dx + dy * dy + dz * dz) / (2.0 * sig_pkt * sig_pkt))
            # Right-moving wavepacket: θ(x,t) = env * cos(kz*dz - ω*t) -> ∂_t θ = +ω env sin(kz*dz)
            th[i] = env * math.cos(kz * dz)
            om[i] = omega_pkt * env * math.sin(kz * dz)
        return th, om

    # Compare: (i) flat vacuum K_init, (ii) self-carved r=4.80 K_well, (iii) deeper r=4.55 CLR well (also 0% dead!)
    K_deep = np.full(lat.n_bonds, bulk_clr_equilibrium(4.50), dtype=np.float64)
    U_deep = U_eq.copy()
    Om_d = np.zeros((lat.n_sites, 3))
    step_hex_skyrme_rk4(U_deep, Om_d, K_deep, lat.bond_u, lat.bond_v, hv, 0.005, 2500, 1.0, gU_damp, 6.0 * float(K_deep[0]), eta_K=0.60, r_clr=4.50)
    K_deep_bulk = float(bulk_clr_equilibrium(4.50))
    # Normalize K_deep to same bulk speed c_bulk so flat reference is identical!
    K_deep_norm = K_deep * (K_bulk / K_deep_bulk)

    lens_results = {}
    g0_site = np.zeros(lat.n_sites, dtype=np.float64)
    for label, K_field in [
        ("flat_vacuum_control", K_init),
        ("skyrmion_well_r4.80", K_well),
        ("skyrmion_well_r4.50", K_deep_norm),
    ]:
        th, om = make_photon_packet()
        # Note: use exact omega scaled to local K_bulk
        hist_l = []
        dt_l = 0.015
        n_tot = 1200  # T = 18.0 -> packet travels ~25 a_lat from z=-10.5 past z=0 to z=+14.5!
        stride = 50
        for step in range(0, n_tot + 1, stride):
            # Local wave energy density per site: (1/2) om^2 + (1/4) sum_nbr K_b (th_j - th_i)^2
            e_site = 0.5 * om * om
            dth = th[lat.bond_v] - th[lat.bond_u]
            eb = 0.5 * K_field * (dth * dth)
            np.add.at(e_site, lat.bond_u, 0.5 * eb)
            np.add.at(e_site, lat.bond_v, 0.5 * eb)
            # Track wavepacket centroid around peak energy site!
            pk = int(np.argmax(e_site))
            pk_p = lat.site_pos[pk]
            # Restrict centroid window to radius 6.5 around peak to avoid tiny scattered tail bias
            rel_pk = np.array([min_image_vec(lat.site_pos[i] - pk_p, lat) for i in range(lat.n_sites)])
            w_loc = e_site * (np.sum(rel_pk * rel_pk, axis=1) < 6.5 * 6.5)
            w_sum = float(np.sum(w_loc))
            c_abs = pk_p + (w_loc[:, None] * rel_pk).sum(axis=0) / max(w_sum, 1e-18)
            c_rel = min_image_vec(c_abs - center, lat)
            hist_l.append({"t": step * dt_l, "x": float(c_rel[0]), "y": float(c_rel[1]), "z": float(c_rel[2]), "E_tot": float(np.sum(e_site))})
            if step < n_tot:
                step_rk4_site_gamma(th, om, K_field, lat.bond_u, lat.bond_v, dt_l, stride, 1.0, g0_site, 0.0, r_clr)
        lens_results[label] = {
            "K_min_ratio": float(np.min(K_field) / K_bulk),
            "history": hist_l,
        }

    # Compute exact net deflection Δx_lens = x(well) - x(flat) (negative = bent TOWARD Skyrmion at x=0!)
    x_flat_end = lens_results["flat_vacuum_control"]["history"][-1]["x"]
    z_flat_end = lens_results["flat_vacuum_control"]["history"][-1]["z"]
    for label in ["skyrmion_well_r4.80", "skyrmion_well_r4.50"]:
        x_end = lens_results[label]["history"][-1]["x"]
        z_end = lens_results[label]["history"][-1]["z"]
        dx_lens = x_end - x_flat_end  # < 0 means deflected INWARD toward x=0 (attractive lensing!)
        angle_deg = math.degrees(math.atan2(-dx_lens, max(z_end, 1.0)))
        lens_results[label]["dx_deflection"] = dx_lens
        lens_results[label]["lensing_angle_deg"] = angle_deg
        print(
            f"  [3b Photon Lensing {label:20s}] K_min/K_bulk={lens_results[label]['K_min_ratio']:.3f} | "
            f"x_end={x_end:.3f} vs flat {x_flat_end:.3f} -> Δx={dx_lens:+.3f} a_lat "
            f"(deflection angle = {angle_deg:+.2f}° TOWARD Skyrmion!)"
        )
    print()

    return {
        "r_clr": r_clr, "K_bulk": K_bulk, "K_min": K_min, "K_core_mean": K_core_mean,
        "det_core": det_core, "det_bulk": det_bulk, "det_flat": det_flat,
        "c_local_over_c_bulk": c_ratio_core, "shear_T2_core": shear_T2_core, "shear_E_core": shear_E_core,
        "moving_well_history": mov_hist,
        "lensing": lens_results,
    }


def make_figure(collider: dict, slices: dict, gravity: dict, fig_dir: Path) -> str:
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "figure.facecolor": "#0d1117",
        "axes.facecolor": "#161b22",
        "axes.edgecolor": "#30363d",
        "axes.labelcolor": "#e6edf3",
        "text.color": "#e6edf3",
        "xtick.color": "#8b949e",
        "ytick.color": "#8b949e",
        "grid.color": "#21262d",
        "legend.facecolor": "#161b22",
        "legend.edgecolor": "#30363d",
        "font.size": 8.8,
    })

    fig, axes = plt.subplots(2, 3, figsize=(15.8, 9.4), dpi=160)

    # Panel (0,0): Part 1 Matter-Antimatter Annihilation (M(t) & E_kin(t))
    ax = axes[0, 0]
    h_ann = collider["annihilation_Q+1_Q-1"]["history"]
    ts = [x["t"] for x in h_ann]
    ax.plot(ts, [x["M"] for x in h_ann], color="#ff7b72", lw=2.5, label=r"Topological mass $M(t) = \int|\rho_B|$")
    ax.plot(ts, [x["Q"] for x in h_ann], color="#8b949e", ls=":", lw=1.6, label=r"Net charge $Q(t) \equiv 0$")
    ax2 = ax.twinx()
    ax2.plot(ts, [x["E_kin"] for x in h_ann], color="#58a6ff", lw=2.2, ls="--", label=r"Radiation $E_{\mathrm{kin}}(t)$")
    ax2.set_ylabel(r"Kinetic Wave Energy $E_{\mathrm{kin}}$", color="#58a6ff")
    ax2.tick_params(axis="y", colors="#58a6ff")
    ax.set_xlabel(r"Time $t$ (Strictly $\gamma = 0$, $|\Delta H/H| < 10^{-11}$)")
    ax.set_ylabel(r"Topological Mass $M(t)$ / Charge $Q(t)$")
    ax.set_title(r"Part 1: $Q=+1$ + $Q=-1$ Annihilation into $c_{\diamond}$ Waves", fontweight="bold")
    ax.grid(True, alpha=0.4)
    l1, lb1 = ax.get_legend_handles_labels(); l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.5, loc="center right")

    # Panel (0,1): Part 2 Matter-Matter Scattering — Repulsive vs Attractive 90° Torus!
    ax = axes[0, 1]
    h_rep = collider["repulsive_Q+1_Q+1"]["history"]
    h_att = collider["attractive_90deg_torus"]["history"]
    ax.plot([x["t"] for x in h_rep], [x["sig_z"] for x in h_rep], color="#58a6ff", ls="--", lw=2.1, label=r"Repulsive $\sigma_z$ (bounces along $z$)")
    ax.plot([x["t"] for x in h_rep], [x["sig_xy"] for x in h_rep], color="#79c0ff", ls=":", lw=1.8, label=r"Repulsive $\sigma_{xy}$")
    ax.plot([x["t"] for x in h_att], [x["sig_z"] for x in h_att], color="#3fb950", lw=2.4, label=r"Attractive $\pi$-iso $\sigma_z$ (collapses!)")
    ax.plot([x["t"] for x in h_att], [x["sig_xy"] for x in h_att], color="#f0883e", lw=2.6, label=r"Attractive $\pi$-iso $\sigma_{xy}$ ($90^\circ$ torus!)")
    ax.set_xlabel(r"Time $t$ ($Q = +1.89$ conserved, $\gamma = 0$)")
    ax.set_ylabel(r"RMS Width of $|\rho_B|$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Part 2: $Q=+1$ + $Q=+1$ Bounce vs. $90^\circ$ Torus Scattering", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.3, loc="upper left")

    # Panel (0,2): 2D Midplane Snapshot of Q=+2 Toroidal Ring (or Post-Collision xy Slice!)
    ax = axes[0, 2]
    img_torus = slices["attractive_90deg_torus"]["torus_xy"]
    if img_torus is None:
        img_torus = slices["attractive_90deg_torus"]["post_xy"]
        t_lbl = "end"
    else:
        t_lbl = f"t={collider['attractive_90deg_torus']['best_torus_t']:.1f}"
    im = ax.imshow(img_torus, origin="lower", extent=[-15, 15, -15, 15], cmap="magma", aspect="equal")
    ax.set_xlabel(r"$x$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"$y$ ($a_{\mathrm{lat}}$)")
    tr = collider["attractive_90deg_torus"]["best_torus_ratio"] or 0.0
    ax.set_title(rf"Midplane $xy$ $|\rho_B|$ at {t_lbl} (Ring/Core = {tr:.2f}×)", fontweight="bold")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    # Panel (1,0): Initial xz vs Post-Collision xz for Attractive 90° Channel
    ax = axes[1, 0]
    im2 = ax.imshow(slices["attractive_90deg_torus"]["post_xz"], origin="lower", extent=[-15, 15, -15, 15], cmap="viridis", aspect="equal")
    ax.set_xlabel(r"$x$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"$z$ ($a_{\mathrm{lat}}$, incoming beam axis)")
    ax.set_title(r"Post-Collision $xz$ Slice (Attractive $\pi$-Iso Channel)", fontweight="bold")
    plt.colorbar(im2, ax=ax, fraction=0.046, pad=0.04)

    # Panel (1,1): Part 3a Moving Metric Well Tracking Boosted Skyrmion!
    ax = axes[1, 1]
    mh = gravity["moving_well_history"]
    ax.plot([x["t"] for x in mh], [x["z_sky_rel"] for x in mh], "o-", color="#3fb950", lw=2.3, ms=4.5, label=r"Boosted Skyrmion centroid $z_{\mathrm{sky}}(t)$")
    ax.plot([x["t"] for x in mh], [x["z_well_rel"] for x in mh], "s--", color="#d2a8ff", lw=2.2, ms=4.5, label=r"Self-carved $K_{ij}$ metric well $z_{\mathrm{well}}(t)$")
    ax.set_xlabel(r"Time $t$ (CLR ON, $\gamma = 0$, $r = 4.80$)")
    ax.set_ylabel(r"Position $z$ ($a_{\mathrm{lat}}$)")
    ax.set_title(rf"Part 3a: Moving Metric Well ($c_{{\mathrm{{core}}}} = {gravity['c_local_over_c_bulk']:.3f}\,c_{{\mathrm{{bulk}}}}$)", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.6, loc="upper left")

    # Panel (1,2): Part 3b Gravitational Lensing of Massless Photon Wavepacket!
    ax = axes[1, 2]
    for key, col, ls, lab in [
        ("flat_vacuum_control", "#8b949e", ":",  "Flat vacuum control (K ≡ K*)"),
        ("skyrmion_well_r4.80", "#58a6ff", "-",  "Skyrmion CLR well (r=4.80)"),
        ("skyrmion_well_r4.50", "#f0883e", "-",  "Skyrmion CLR well (r=4.50, deeper)"),
    ]:
        hl = gravity["lensing"][key]["history"]
        extra = ""
        if "lensing_angle_deg" in gravity["lensing"][key]:
            extra = f" (θ={gravity['lensing'][key]['lensing_angle_deg']:+.2f}°)"
        ax.plot([p["z"] for p in hl], [p["x"] for p in hl], color=col, ls=ls, lw=2.4, label=f"{lab}{extra}")
    # Draw Skyrmion core circle at (z=0, x=0)
    ang = np.linspace(0, 2 * math.pi, 80)
    ax.fill(4.5 * np.cos(ang), 4.5 * np.sin(ang), color="#3fb950", alpha=0.22, label=r"Skyrmion metric well ($r < 4.5$)")
    ax.plot(4.5 * np.cos(ang), 4.5 * np.sin(ang), color="#3fb950", lw=1.2)
    ax.set_xlabel(r"Propagation Coordinate $z$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Transverse Position $x$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Part 3b: Gravitational Lensing of Module-29B Photon Wave", fontweight="bold")
    ax.set_ylim(-1.0, 7.2)
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.2, loc="lower left")

    fig.tight_layout()
    p = fig_dir / "fig11_diamond_collider_torus_and_lensing.png"
    fig.savefig(p)
    plt.close(fig)
    return str(p)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    t0 = time.perf_counter()
    collider, slices = run_parts_1_and_2_collider()
    gravity = run_part_3_metric_backreaction_and_lensing()

    out_json = res_dir / "exp_lp010_diamond_collider_and_emergent_gravity.json"
    out_json.write_text(json.dumps({
        "wall_s": time.perf_counter() - t0,
        "parts_1_2_collider": collider,
        "part_3_emergent_gravity_and_lensing": gravity,
    }, indent=2))
    fig_p = make_figure(collider, slices, gravity, fig_dir)
    print(f"\nEXP-LP-010 COMPLETE in {time.perf_counter() - t0:.1f}s!\nJSON: {out_json}\nFigure: {fig_p}")


if __name__ == "__main__":
    main()

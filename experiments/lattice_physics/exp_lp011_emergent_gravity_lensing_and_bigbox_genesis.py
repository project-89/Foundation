#!/usr/bin/env python3
"""
EXP-LP-011: Emergent Matter-Matter Gravitational Attraction, Weak-Field Einstein Lensing
Curve θ(b), & Big-Box (L=18) Zero-Scaffold Non-Abelian Pair Genesis.

Directly tests the two remaining open bridges from EXP-LP-001..010:
  Part 1 — Emergent Matter-Matter Gravitational Force (L=16, strictly γ=0):
           Places two initially stationary unrotated Q=+1 Chair-Hexagon Skyrmions
           (purely repulsive at fixed K!) at exact FCC separations d_0 = 16 a_lat and
           d_0 = 24 a_lat, comparing:
             - flat_K_control (CLR OFF, fixed K ≡ K_bulk)
             - clr_gravity_r4.80 (CLR ON, pre-equilibrated metric well + live dK/dt)
             - clr_gravity_r4.50 (deeper CLR metric well, matched k_hex / K*(r) ratio!)
           Tracks center-to-center separation d(t) = <z_+> - <z_-> and Δd = d_CLR - d_flat!

  Part 2 — Weak-Field Gravitational Lensing Curve θ_lens(b) & Shapiro Delay (L=18):
           Carves a static self-consistent CLR metric well K_well (r_CLR=4.80, 0% dead!)
           around a Q=+1 Skyrmion on L=18 (V=11,664, 36.1 a_lat half-period), extracts
           the radial metric profile Φ_eff(r) = 1 - c_local(r)/c_bulk, and sweeps a
           massless Module-29B photon wavepacket across 6 impact parameters:
             b in {5.0, 7.0, 9.0, 11.0, 13.0, 16.0} a_lat
           comparing K_well vs flat vacuum control to measure θ_lens(b), Shapiro delay
           Δz_Shapiro(b), and the exterior power-law decay exponent!

  Part 3 — Big-Box Zero-Scaffold Non-Abelian Genesis from U(0) ≡ I (L=18):
           Starts strictly from U(0) ≡ I (Q = M = 0) + deterministic 3-axis wave bath
           (amp=7.5) in a 36.1 a_lat wide box across 3 arms:
             (a) bare σ-model (k_hex=0, CLR OFF)
             (b) Chair-Hexagon Skyrme (k_hex=4.5, CLR OFF)
             (c) Chair-Hexagon Skyrme + BKT-edge CLR (k_hex=4.5, r=4.35, η_K=0.6)
           Honestly tests whether pure oscillation + coherence ascent crystallizes
           surviving non-Abelian matter when the box exceeds a pair diameter.

Saves full JSON (`exp_lp011_emergent_gravity_lensing_and_bigbox_genesis.json`) and
Figure 12 (`fig12_emergent_gravity_weak_lensing_and_bigbox_genesis.png`).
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
    bessel_r0_scalar,
    bulk_clr_equilibrium,
    compute_tetrahedral_metrics,
    step_rk4_site_gamma,
)
from su2_gauge_engine import (
    compute_su2_observables_numba,
    deterministic_su2_zero_topology_bath,
    make_su2_hedgehog,
    qmul,
    renormalize_quats,
)
from su2_adjoint_skyrme_engine import (
    compute_hex_skyrme_energy_and_grad,
    compute_skyrmion_centroid_and_shape,
    extract_hex_vertices,
    relax_hex_skyrme_gradient_flow,
    step_hex_skyrme_rk4,
)
from exp_lp010_diamond_collider_and_emergent_gravity import build_exact_shift_permutation


def solve_static_clr_well_for_U(U: np.ndarray, lat: DiamondLattice, r_clr: float, K_init_val: float) -> np.ndarray:
    """
    Solve exact static Bessel CLR fixed point R_0(K_b) * (2 g_0^2 - 1) = (2/r_clr) K_b
    for every bond b at frozen U, returning equilibrium K_well(b) with zero transient jerk!
    """
    K = np.full(lat.n_bonds, K_init_val, dtype=np.float64)
    g0 = np.sum(U[lat.bond_u] * U[lat.bond_v], axis=1)
    cos_adj = 2.0 * g0 * g0 - 1.0
    two_over_r = 2.0 / r_clr
    for b in range(lat.n_bonds):
        ca = float(cos_adj[b])
        if ca <= 4.0 / r_clr:
            K[b] = 1e-12
            continue
        # Fixed-point / Newton-style iteration on R_0(K) * ca = (2/r) K
        lo, hi = 0.0, 6.0
        for _ in range(55):
            mid = 0.5 * (lo + hi)
            if mid < 1e-12:
                val = 0.5 * ca - two_over_r
            else:
                val = bessel_r0_scalar(mid) * ca - two_over_r * mid
            if val > 0.0:
                lo = mid
            else:
                hi = mid
        K[b] = max(0.5 * (lo + hi), 1e-12)
    return K


def measure_pair_separation_and_charge(
    U: np.ndarray,
    lat: DiamondLattice,
    rel_pos: np.ndarray,
    K: np.ndarray,
) -> tuple[float, float, float, float, float]:
    """Return (Q_tot, M_tot, d_sep = z_plus - z_minus, z_plus, z_minus)."""
    R_id = np.zeros((lat.n_bonds, 4), dtype=np.float64); R_id[:, 0] = 1.0
    Om0 = np.zeros((lat.n_sites, 3), dtype=np.float64)
    E0 = np.zeros((lat.n_bonds, 3), dtype=np.float64)
    (_, _, _, _, _, _, _, _, _, Q_b, M_b, _, rho_b, _) = compute_su2_observables_numba(
        U, Om0, R_id, E0, K, lat.bond_u, lat.bond_v, lat.site_nbrs, lat.site_bonds, lat.site_bond_sign,
        lat.hex_bonds, lat.hex_bond_signs, 1.0, 1.0, 0.0, lat.a_lat, DELTA_INT,
    )
    w = np.abs(rho_b)
    pos_mask = rel_pos[:, 2] > 0.0
    neg_mask = rel_pos[:, 2] < 0.0
    w_p = float(np.sum(w[pos_mask]))
    w_n = float(np.sum(w[neg_mask]))
    z_p = float(np.sum(w[pos_mask] * rel_pos[pos_mask, 2]) / max(w_p, 1e-12))
    z_n = float(np.sum(w[neg_mask] * rel_pos[neg_mask, 2]) / max(w_n, 1e-12))
    return float(Q_b), float(M_b), z_p - z_n, z_p, z_n


def run_part_1_matter_matter_gravity() -> dict:
    """
    Part 1: Test emergent Matter-Matter Gravitational Attraction between two initially
    stationary unrotated Q=+1 Skyrmions on L=16 (strictly γ=0, CLR OFF vs CLR ON)!
    """
    print("=== Part 1: Emergent Matter-Matter Gravitational Attraction (L=16, Strictly γ=0!) ===")
    lat = build_diamond_lattice(L=16, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    g0 = np.zeros(lat.n_sites, dtype=np.float64)
    gt = np.empty((lat.n_sites, 4), dtype=np.float64)

    # Relax unit-K single Q=+1 Skyrmion (k_hex/K = 8.0) -> rescale K_bulk uniformly for each r_CLR!
    K1 = np.ones(lat.n_bonds, dtype=np.float64)
    U_eq = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_eq, lat.bond_u, lat.bond_v, hv, K1, 8.0, 0.00025, 8000)

    out = {}
    for dz_half in [8.0, 12.0]:  # d_0 = 16.0 and 24.0 a_lat (exact FCC z-shifts!)
        perm_A = build_exact_shift_permutation(lat, np.array([0.0, 0.0, -dz_half]))
        perm_B = build_exact_shift_permutation(lat, np.array([0.0, 0.0, +dz_half]))
        U_A = U_eq[perm_A]
        U_B = U_eq[perm_B]
        U_pair_init = np.empty_like(U_eq)
        for i in range(lat.n_sites):
            U_pair_init[i] = qmul(U_A[i, 0], U_A[i, 1], U_A[i, 2], U_A[i, 3], U_B[i, 0], U_B[i, 1], U_B[i, 2], U_B[i, 3])
        renormalize_quats(U_pair_init)

        d_key = f"d0_{int(round(2*dz_half))}"
        out[d_key] = {}

        # Compare at matched bulk wave speed c_bulk:
        # Notice: at r_clr=4.80 -> K_bulk=1.3077; at r_clr=4.50 -> K_bulk=1.0168.
        # To compare identical dynamical clock (same c_bulk = sqrt(2*K_bulk)), measure against
        # a flat control AT THE EXACT SAME K_bulk!
        configs = [
            ("flat_K1.31_ctrl",  4.80, 0.0,  False),
            ("clr_grav_r4.80",   4.80, 0.80, True),
            ("flat_K1.02_ctrl",  4.50, 0.0,  False),
            ("clr_grav_r4.50",   4.50, 0.80, True),
        ]
        for label, r_clr, eta_K, use_clr in configs:
            t0 = time.perf_counter()
            K_bulk = bulk_clr_equilibrium(r_clr)
            k_hex = 8.0 * K_bulk  # exact scale match so bare Skyrmion radius is identical!
            U = U_pair_init.copy()
            Om = np.zeros((lat.n_sites, 3), dtype=np.float64)
            if use_clr:
                # Start from exact pre-carved static CLR metric well of the pair!
                K = solve_static_clr_well_for_U(U, lat, r_clr, K_bulk)
            else:
                K = np.full(lat.n_bonds, K_bulk, dtype=np.float64)

            hist = []
            dt = 0.005
            T_end = 36.0
            n_total = int(round(T_end / dt))
            n_samples = 18
            stride = max(1, n_total // n_samples)

            for idx_s in range(n_samples + 1):
                t_val = idx_s * stride * dt
                Q, M, d_sep, zp, zn = measure_pair_separation_and_charge(U, lat, rel_pos, K)
                em, es, _ = compute_hex_skyrme_energy_and_grad(U, lat.bond_u, lat.bond_v, hv, K, k_hex, gt)
                ek = 0.5 * float(np.sum(Om * Om))
                hist.append({
                    "t": t_val, "Q": Q, "M": M, "d_sep": d_sep,
                    "E_kin": ek, "E2": em, "E4": es, "E_tot": ek + em + es,
                    "K_min": float(np.min(K)), "K_mean": float(np.mean(K)),
                })
                if idx_s < n_samples:
                    step_hex_skyrme_rk4(U, Om, K, lat.bond_u, lat.bond_v, hv, dt, stride, 1.0, g0, k_hex, eta_K=eta_K, r_clr=r_clr)

            dd = hist[-1]["d_sep"] - hist[0]["d_sep"]
            print(
                f"  [{d_key} | {label:16s}] {time.perf_counter()-t0:4.1f}s | d(0)={hist[0]['d_sep']:5.2f} -> d(36)={hist[-1]['d_sep']:5.2f} "
                f"(Δd={dd:+6.2f} a_lat) | Q={hist[-1]['Q']:+.3f} | K_min={hist[-1]['K_min']:.3f} | E_kin={hist[-1]['E_kin']:.1f}"
            )
            out[d_key][label] = {
                "r_clr": r_clr, "K_bulk": K_bulk, "use_clr": use_clr,
                "d_start": hist[0]["d_sep"], "d_end": hist[-1]["d_sep"], "delta_d": dd,
                "history": hist,
            }

        # Print direct CLR-vs-Flat gravitational shift Δd_grav = d_CLR(T) - d_flat(T)
        for r_tag, c_lab, f_lab in [("r4.80", "clr_grav_r4.80", "flat_K1.31_ctrl"), ("r4.50", "clr_grav_r4.50", "flat_K1.02_ctrl")]:
            shift = out[d_key][c_lab]["d_end"] - out[d_key][f_lab]["d_end"]
            print(f"    -> Net Emergent Gravity Shift ({d_key}, {r_tag}): d_CLR - d_flat = {shift:+.3f} a_lat ({'ATTRACTIVE!' if shift < 0 else 'REPULSIVE'})")
    print()
    return out


def run_part_2_weak_field_lensing_curve() -> dict:
    """
    Part 2: Weak-Field Gravitational Lensing Curve θ_lens(b) & Shapiro Delay on L=18!
    Sweeps massless Module-29B photon wavepacket across b in {5, 7, 9, 11, 13, 16} a_lat.
    """
    print("=== Part 2: Weak-Field Gravitational Lensing Curve θ_lens(b) & Radial Metric Profile (L=18) ===")
    t_init = time.perf_counter()
    lat = build_diamond_lattice(L=18, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    r_site = np.linalg.norm(rel_pos, axis=1)

    r_clr = 4.80
    K_bulk = bulk_clr_equilibrium(r_clr)  # 1.3077
    c_bulk = math.sqrt(2.0 * K_bulk)      # 1.6172
    k_hex = 6.0 * K_bulk
    K_flat = np.full(lat.n_bonds, K_bulk, dtype=np.float64)

    # Relax Q=+1 Skyrmion on L=18 and co-evolve exact self-consistent CLR metric well K_well!
    U_well = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_well, lat.bond_u, lat.bond_v, hv, K_flat, k_hex, 0.00028, 6000)
    K_well = solve_static_clr_well_for_U(U_well, lat, r_clr, K_bulk)
    Om_w = np.zeros((lat.n_sites, 3), dtype=np.float64)
    gU_d = np.full(lat.n_sites, 0.50, dtype=np.float64)
    step_hex_skyrme_rk4(U_well, Om_w, K_well, lat.bond_u, lat.bond_v, hv, 0.005, 1600, 1.0, gU_d, k_hex, eta_K=0.60, r_clr=r_clr)
    Q_w, _, _, r_w, _, _ = compute_skyrmion_centroid_and_shape(U_well, lat, center)

    # Extract radial gravitational potential profile Φ_eff(r) = 1 - c_local(r)/c_bulk
    m_well = compute_tetrahedral_metrics(K_well, lat)
    r_cell = r_site[:lat.n_cells]
    det_bulk = float(np.mean(m_well["det_relax"][r_cell > 18.0]))
    radial_profile = []
    for r_bin in range(2, 22, 2):
        mask = (r_cell >= r_bin - 1.0) & (r_cell < r_bin + 1.0)
        if np.any(mask):
            dm = float(np.mean(m_well["det_relax"][mask]))
            c_loc = (max(dm, 0.0) / det_bulk) ** (1.0 / 6.0)
            radial_profile.append({
                "r": float(r_bin),
                "det_ratio": dm / det_bulk,
                "c_local_over_c_bulk": c_loc,
                "phi_eff": 1.0 - c_loc,
            })
    print(
        f"  Carved L=18 Skyrmion CLR Well ({time.perf_counter()-t_init:.1f}s): Q={Q_w:+.4f}, r={r_w:.2f}, "
        f"K_min/K_bulk={np.min(K_well)/K_bulk:.3f}, Φ_eff(r=2)={radial_profile[0]['phi_eff']:.3f}, "
        f"Φ_eff(r=10)={radial_profile[4]['phi_eff']:.4f}, Φ_eff(r=16)={radial_profile[7]['phi_eff']:.5f}"
    )

    # Launch narrow massless Module-29B photon wavepacket at z0 = -15.0 across 6 impact parameters b!
    z0 = -15.0
    kz = 0.55
    omega_pkt = c_bulk * kz * 0.975
    sig_pkt = 2.4
    dt_l = 0.015
    n_tot = 1400  # T = 21.0 -> flat packet travels ~32 a_lat from z=-15 to z=+17!
    stride = 70
    g0_site = np.zeros(lat.n_sites, dtype=np.float64)

    impact_params = [5.0, 7.0, 9.0, 11.0, 13.0, 16.0]
    sweep = []

    def run_photon_ray(K_field: np.ndarray, b_val: float) -> list[dict]:
        th = np.zeros(lat.n_sites, dtype=np.float64)
        om = np.zeros(lat.n_sites, dtype=np.float64)
        dx = rel_pos[:, 0] - b_val
        dy = rel_pos[:, 1]
        dz = rel_pos[:, 2] - z0
        env = 0.04 * np.exp(-(dx * dx + dy * dy + dz * dz) / (2.0 * sig_pkt * sig_pkt))
        th[:] = env * np.cos(kz * dz)
        om[:] = omega_pkt * env * np.sin(kz * dz)

        hist_r = []
        for step in range(0, n_tot + 1, stride):
            e_site = 0.5 * om * om
            dth = th[lat.bond_v] - th[lat.bond_u]
            eb = 0.5 * K_field * (dth * dth)
            np.add.at(e_site, lat.bond_u, 0.5 * eb)
            np.add.at(e_site, lat.bond_v, 0.5 * eb)
            pk = int(np.argmax(e_site))
            pk_p = lat.site_pos[pk]
            rel_pk = np.array([min_image_vec(lat.site_pos[i] - pk_p, lat) for i in range(lat.n_sites)])
            w_loc = e_site * (np.sum(rel_pk * rel_pk, axis=1) < 6.5 * 6.5)
            w_sum = float(np.sum(w_loc))
            c_abs = pk_p + (w_loc[:, None] * rel_pk).sum(axis=0) / max(w_sum, 1e-18)
            c_rel = min_image_vec(c_abs - center, lat)
            hist_r.append({"t": step * dt_l, "x": float(c_rel[0]), "z": float(c_rel[2])})
            if step < n_tot:
                step_rk4_site_gamma(th, om, K_field, lat.bond_u, lat.bond_v, dt_l, stride, 1.0, g0_site, 0.0, r_clr)
        return hist_r

    # Run flat control ONCE at b=9.0 (exact translational invariance in flat vacuum -> shifts x by b-9.0!)
    flat_ref = run_photon_ray(K_flat, 9.0)
    dx_flat_drift = flat_ref[-1]["x"] - 9.0
    z_flat_end = flat_ref[-1]["z"]

    for b_val in impact_params:
        t0 = time.perf_counter()
        hw = run_photon_ray(K_well, b_val)
        x_flat_expected = b_val + dx_flat_drift
        dx_lens = hw[-1]["x"] - x_flat_expected  # negative = bent INWARD toward Skyrmion!
        shapiro_dz = z_flat_end - hw[-1]["z"]    # positive = slowed by metric well!
        # Measure asymptotic exit velocity angle over final 35% of flight (z > 4 -> far outside core!)
        p_a, p_b = hw[-5], hw[-1]
        vx_exit = (p_b["x"] - p_a["x"]) / max(p_b["t"] - p_a["t"], 1e-9)
        vz_exit = (p_b["z"] - p_a["z"]) / max(p_b["t"] - p_a["t"], 1e-9)
        theta_exit_deg = math.degrees(math.atan2(-vx_exit, max(vz_exit, 1e-6)))
        theta_pos_deg = math.degrees(math.atan2(-dx_lens, max(hw[-1]["z"], 1.0)))
        print(
            f"  [b={b_val:4.1f} a_lat] ({time.perf_counter()-t0:4.1f}s) x_end={hw[-1]['x']:+6.3f} (flat {x_flat_expected:+6.3f}) -> "
            f"Δx={dx_lens:+6.3f} | θ_pos={theta_pos_deg:+5.2f}°, θ_exit={theta_exit_deg:+5.2f}° | Shapiro Δz={shapiro_dz:+5.2f} a_lat"
        )
        sweep.append({
            "b": b_val, "x_end": hw[-1]["x"], "z_end": hw[-1]["z"],
            "dx_lens": dx_lens, "shapiro_dz": shapiro_dz,
            "theta_pos_deg": theta_pos_deg, "theta_exit_deg": theta_exit_deg,
            "history": hw,
        })

    # Fit weak-field power law θ_pos(b) ~ A * b^(-alpha) for positive deflections with b >= 7
    wf = [s for s in sweep if s["b"] >= 7.0 and s["theta_pos_deg"] > 0.05]
    if len(wf) >= 3:
        lb = np.log([s["b"] for s in wf])
        lt = np.log([s["theta_pos_deg"] for s in wf])
        slope, ic = np.polyfit(lb, lt, 1)
        alpha_fit = float(-slope)
        r2_pow = float(1.0 - np.sum((lt - (slope * lb + ic)) ** 2) / max(np.sum((lt - np.mean(lt)) ** 2), 1e-12))
    else:
        alpha_fit, r2_pow = float("nan"), 0.0
    print(f"  [Weak-Field Scaling Fit (b >= 7)] θ_lens(b) ∝ b^(-{alpha_fit:.2f}) (log-log R² = {r2_pow:.4f})\n")

    return {
        "L": 18, "r_clr": r_clr, "K_bulk": K_bulk, "c_bulk": c_bulk,
        "Q_well": Q_w, "r_well": r_w, "K_min_ratio": float(np.min(K_well) / K_bulk),
        "radial_profile": radial_profile,
        "flat_ref": flat_ref,
        "sweep": sweep,
        "weak_field_alpha": alpha_fit,
        "weak_field_r2": r2_pow,
    }


def run_part_3_bigbox_zero_scaffold_genesis() -> dict:
    """
    Part 3: Big-Box (L=18, 36.1 a_lat wide!) Zero-Scaffold Non-Abelian Pair Genesis from U(0) ≡ I.
    Honestly tests whether a box wider than a Q=+1/-1 pair diameter allows spontaneous
    crystallization of surviving non-Abelian topological charge under Chair-Hex Skyrme + CLR!
    """
    print("=== Part 3: Big-Box (L=18, 36.1 a_lat) Zero-Scaffold Non-Abelian Genesis from U(0) ≡ I ===")
    lat = build_diamond_lattice(L=18, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    gt = np.empty((lat.n_sites, 4), dtype=np.float64)
    gU = np.full(lat.n_sites, 0.22, dtype=np.float64)
    R_id = np.zeros((lat.n_bonds, 4), dtype=np.float64); R_id[:, 0] = 1.0
    E0 = np.zeros((lat.n_bonds, 3), dtype=np.float64)
    Om0 = np.zeros((lat.n_sites, 3), dtype=np.float64)

    out = {}
    configs = [
        ("bare_sigma_L18",           0.0, 0.0,  4.35, 7.5),
        ("chair_hex_k4.5_fixedK",    4.5, 0.0,  4.35, 7.5),
        ("chair_hex_k4.5_CLR_r4.35", 4.5, 0.60, 4.35, 7.5),
        ("chair_hex_k4.5_CLR_hot",   4.5, 0.60, 4.35, 11.0),
    ]
    for name, k_hex_ratio, eta_K, r_clr, amp in configs:
        t0 = time.perf_counter()
        K_eq = bulk_clr_equilibrium(r_clr) if eta_K > 0 else 1.0
        k_hex = k_hex_ratio * K_eq
        U, Om, _, _ = deterministic_su2_zero_topology_bath(lat, amp_omega=amp, n_modes=24, phase_offset=0.13)
        K = np.full(lat.n_bonds, K_eq, dtype=np.float64)

        dt = 0.005 if k_hex > 0 else 0.012
        T_end = 50.0
        n_total = int(round(T_end / dt))
        n_samples = 20
        stride = max(1, n_total // n_samples)

        hist = []
        for idx_s in range(n_samples + 1):
            t_val = idx_s * stride * dt
            (_, _, _, _, _, _, _, _, _, Q_b, M_b, _, _, _) = compute_su2_observables_numba(
                U, Om0, R_id, E0, K, lat.bond_u, lat.bond_v, lat.site_nbrs, lat.site_bonds, lat.site_bond_sign,
                lat.hex_bonds, lat.hex_bond_signs, 1.0, 1.0, 0.0, lat.a_lat, DELTA_INT,
            )
            em, es, g0m = compute_hex_skyrme_energy_and_grad(U, lat.bond_u, lat.bond_v, hv, K, k_hex, gt)
            hist.append({
                "t": t_val, "Q": float(Q_b), "M": float(M_b),
                "E2": em, "E4": es, "K_dead": float(np.mean(K < 0.05)),
                "max_Om": float(np.max(np.abs(Om))),
            })
            if idx_s < n_samples:
                step_hex_skyrme_rk4(U, Om, K, lat.bond_u, lat.bond_v, hv, dt, stride, 1.0, gU, k_hex, eta_K=eta_K, r_clr=r_clr)
        pk_M = max(h["M"] for h in hist)
        fin = hist[-1]
        print(
            f"  [{name:25s}] {time.perf_counter()-t0:4.1f}s | t=0: M=0 -> peak M={pk_M:5.2f} -> "
            f"t=50: M={fin['M']:5.2f} (Q={fin['Q']:+.3f}), E2={fin['E2']:6.1f}, E4={fin['E4']:6.1f}, "
            f"K_dead={fin['K_dead']*100:4.1f}%, max|Ω|={fin['max_Om']:.2e}"
        )
        out[name] = {"k_hex_ratio": k_hex_ratio, "eta_K": eta_K, "amp": amp, "peak_M": pk_M, "final": fin, "history": hist}
    return out


def make_figure(p1: dict, p2: dict, p3: dict, fig_dir: Path) -> str:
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
        "font.size": 8.9,
    })

    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.6), dpi=160)

    # Panel (0,0): Part 1 Matter-Matter Emergent Gravity Separation Δd(t)
    ax = axes[0, 0]
    for d_key, sty_base in [("d0_16", "-"), ("d0_24", "--")]:
        d0_lbl = "d₀=16" if d_key == "d0_16" else "d₀=24"
        for lab, col, tag in [
            ("flat_K1.31_ctrl", "#8b949e", f"{d0_lbl} Flat K control"),
            ("clr_grav_r4.80",  "#58a6ff", f"{d0_lbl} CLR r=4.80"),
            ("clr_grav_r4.50",  "#3fb950", f"{d0_lbl} CLR r=4.50 (deeper)"),
        ]:
            h = p1[d_key][lab]["history"]
            d0 = h[0]["d_sep"]
            ax.plot([x["t"] for x in h], [x["d_sep"] - d0 for x in h], color=col, ls=sty_base, lw=2.2,
                    label=f"{tag}: Δd={h[-1]['d_sep']-d0:+.2f}")
    ax.axhline(0.0, color="#ffffff", ls=":", lw=1.0, alpha=0.5)
    ax.set_xlabel(r"Time $t$ (Two Unrotated $Q=+1$ Skyrmions From Rest, $\gamma = 0$)")
    ax.set_ylabel(r"Separation Change $d(t) - d(0)$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Part 1: Emergent Matter-Matter Metric Force (CLR vs Flat Control)", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.4, loc="upper left")

    # Panel (0,1): Part 2 Photon Trajectories Across 6 Impact Parameters on L=18
    ax = axes[0, 1]
    cols = ["#ff7b72", "#f0883e", "#e3b341", "#3fb950", "#58a6ff", "#d2a8ff"]
    for col, s in zip(cols, p2["sweep"]):
        h = s["history"]
        ax.plot([p["z"] for p in h], [p["x"] for p in h], color=col, lw=2.1,
                label=f"b={s['b']:.0f}: Δx={s['dx_lens']:+.2f}, θ={s['theta_pos_deg']:+.1f}°, Δz_S={s['shapiro_dz']:+.1f}")
    ang = np.linspace(0, 2 * math.pi, 80)
    ax.fill(5.0 * np.cos(ang), 5.0 * np.sin(ang), color="#3fb950", alpha=0.22, label=r"Skyrmion well ($r<5$)")
    ax.set_xlabel(r"Propagation Coordinate $z$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Transverse Position $x$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Part 2a: Module-29B Photon Trajectories Across Impact Parameters ($L=18$)", fontweight="bold")
    ax.set_ylim(-1.5, 17.5)
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.2, loc="upper left")

    # Panel (1,0): Part 2b Weak-Field Deflection Angle θ(b) & Shapiro Delay vs Impact Parameter b
    ax = axes[1, 0]
    bs = [s["b"] for s in p2["sweep"]]
    ths = [s["theta_pos_deg"] for s in p2["sweep"]]
    shaps = [s["shapiro_dz"] for s in p2["sweep"]]
    ax.plot(bs, ths, "o-", color="#f0883e", lw=2.4, ms=7, label=rf"Deflection $\theta_{{\mathrm{{pos}}}}(b)$ ($\propto b^{{-{p2['weak_field_alpha']:.2f}}}$, $R^2$={p2['weak_field_r2']:.3f})")
    ax2 = ax.twinx()
    ax2.plot(bs, shaps, "s--", color="#58a6ff", lw=2.1, ms=6, label=r"Shapiro delay $\Delta z_{\mathrm{Shapiro}}(b)$")
    ax2.set_ylabel(r"Shapiro Longitudinal Delay $\Delta z$ ($a_{\mathrm{lat}}$)", color="#58a6ff")
    ax2.tick_params(axis="y", colors="#58a6ff")
    ax.set_xlabel(r"Impact Parameter $b$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Inward Lensing Deflection Angle $\theta_{\mathrm{lens}}$ (deg)", color="#f0883e")
    ax.set_title(r"Part 2b: Weak-Field Lensing Decay & Shapiro Delay Curve ($L=18$)", fontweight="bold")
    ax.grid(True, alpha=0.4)
    l1, lb1 = ax.get_legend_handles_labels(); l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.5, loc="upper right")

    # Panel (1,1): Part 3 Big-Box L=18 Zero-Scaffold Non-Abelian Genesis from U(0) ≡ I
    ax = axes[1, 1]
    for key, col, ls, lab in [
        ("bare_sigma_L18",           "#8b949e", ":",  "Bare σ-model (k_hex=0 control)"),
        ("chair_hex_k4.5_fixedK",    "#58a6ff", "--", "Chair-Hex k=4.5, fixed K (amp=7.5)"),
        ("chair_hex_k4.5_CLR_r4.35", "#3fb950", "-",  "Chair-Hex k=4.5 + CLR r=4.35 (amp=7.5)"),
        ("chair_hex_k4.5_CLR_hot",   "#f0883e", "-",  "Chair-Hex k=4.5 + CLR r=4.35 (amp=11.0)"),
    ]:
        h = p3[key]["history"]
        ax.plot([x["t"] for x in h], [x["M"] for x in h], color=col, ls=ls, lw=2.2,
                label=f"{lab}: pk={p3[key]['peak_M']:.1f} → end={h[-1]['M']:.2f}")
    ax.set_xlabel(r"Time $t$ (Strictly $U(0) \equiv I$, $Q(0)=M(0)=0$, $L=18$)")
    ax.set_ylabel(r"Non-Abelian Topological Mass $M(t) = \int |\rho_B|$")
    ax.set_title(r"Part 3: Big-Box ($36.1\,a_{\mathrm{lat}}$) Zero-Scaffold Non-Abelian Genesis", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=7.3, loc="upper right")

    fig.tight_layout()
    p = fig_dir / "fig12_emergent_gravity_weak_lensing_and_bigbox_genesis.png"
    fig.savefig(p)
    plt.close(fig)
    return str(p)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    t0 = time.perf_counter()
    p1 = run_part_1_matter_matter_gravity()
    p2 = run_part_2_weak_field_lensing_curve()
    p3 = run_part_3_bigbox_zero_scaffold_genesis()

    out_json = res_dir / "exp_lp011_emergent_gravity_lensing_and_bigbox_genesis.json"
    out_json.write_text(json.dumps({
        "wall_s": time.perf_counter() - t0,
        "part1_matter_matter_gravity": p1,
        "part2_weak_field_lensing": p2,
        "part3_bigbox_zero_scaffold_genesis": p3,
    }, indent=2))
    fig_p = make_figure(p1, p2, p3, fig_dir)
    print(f"\nEXP-LP-011 COMPLETE in {time.perf_counter() - t0:.1f}s!\nJSON: {out_json}\nFigure: {fig_p}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Deterministic 3D Diamond Inertial Kuramoto + Bessel CLR Nucleation Pilot (EXP-LP-001).

Zero Monte Carlo. Zero runtime noise. Zero planted vortex seed. Zero two-phase scaffold.
Every run starts from strictly ZERO topological charge (θ_i(0) == 0 everywhere,
0 pierced hexagons, 0 vortex loops at t = 0) excited purely by an analytical
incommensurate broadband phase-momentum wave bath ω_i(0).

Experiments:
  A. 6-Arm Deterministic Nucleation & Survival Comparison on L=10 3D diamond
     (N=2,000 sites, E=4,000 bonds, F=4,000 chair hexagons, C=2,000 adamantane cages):
       1. bare_xy_damped         (K fixed = K*(4.8), γ=0.25, η_K=0.0) [Control]
       2. bare_xy_undamped       (K fixed = K*(4.8), γ=0.00, η_K=0.0) [Reversible I=0 control]
       3. clr_bkt_r4.8_damped    (CLR r=4.8,         γ=0.25, η_K=0.6) [Mid BKT window]
       4. clr_bkt_r4.35_damped   (CLR r=4.35,        γ=0.25, η_K=0.6) [Deep paramagnetic BKT edge]
       5. clr_overheal_r6.5      (CLR r=6.5,         γ=0.25, η_K=0.6) [Above BKT window r*]
       6. clr_bkt_r4.8_nodamp    (CLR r=4.8,         γ=0.00, η_K=0.6) [Zero phase damping]
  B. Deterministic Kibble-Zurek Quench-Rate Scaling Sweep (τ_Q in {4,8,16,32,64,128})
     ramping r(t) linearly across r_BKT = 4.18 from r=3.5 -> 5.0 on L=10 diamond.
  C. Large-Volume Confirmation & Live Module-29B Metric / Cleavage / Shear Tomography
     on L=12 3D diamond (N=3,456 sites, E=6,912 bonds, F=6,912 chair hexagons).

All raw time-series, loop catalogs, and final fields are saved to
`results/kz_pilot_2026-12-01/` (never deleted) and diagnostic plots to `figures/`.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
import numpy as np

from diamond_lattice import build_diamond_lattice, DiamondLattice
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    compute_order_parameter,
    compute_site_coherence_and_flux,
    compute_tetrahedral_metrics,
    compute_total_energy,
    deterministic_zero_topology_wave_bath,
    step_rk4,
    step_verlet_undamped,
    trace_vortex_loops,
    VortexLoop,
)


def summarize_snapshot(
    t: float,
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    lat: DiamondLattice,
    I0: float,
) -> tuple[dict, list[VortexLoop], np.ndarray]:
    loops, winding, max_div = trace_vortex_loops(theta, lat)
    rings = [lp for lp in loops if lp.is_ring]
    wraps = [lp for lp in loops if not lp.is_ring]

    e_tot, e_kin, e_pot = compute_total_energy(theta, omega, K, lat, I0)
    R_ord, mean_cos = compute_order_parameter(theta, K, lat)
    m = compute_tetrahedral_metrics(K, lat)

    # Identify "vortex-core" tetrahedra (A-sites belonging to any pierced chair hexagon)
    pierced_hex = np.nonzero(winding)[0]
    core_a_mask = np.zeros(lat.n_cells, dtype=bool)
    if len(pierced_hex) > 0:
        core_sites = lat.hex_sites[pierced_hex].ravel()
        core_a = core_sites[core_sites < lat.n_cells]
        core_a_mask[core_a] = True
    bulk_a_mask = ~core_a_mask

    def masked_mean(arr: np.ndarray, mask: np.ndarray) -> float:
        return float(np.mean(arr[mask])) if np.any(mask) else float("nan")

    # Local kinetic energy on core vs bulk A-sites + RMS local bond coherence current
    _, bond_J, div_J = compute_site_coherence_and_flux(theta, omega, K, lat.bond_u, lat.bond_v, I0)
    kin_a = 0.5 * I0 * (omega[:lat.n_cells] ** 2)

    rec = {
        "t": float(t),
        "n_pierced_hex": int(len(pierced_hex)),
        "vortex_density": float(len(pierced_hex) / lat.n_hex),
        "max_kirchhoff_div": int(max_div),
        "n_loops_total": int(len(loops)),
        "n_rings": int(len(rings)),
        "n_wrapping": int(len(wraps)),
        "max_ring_len": int(max((r.length for r in rings), default=0)),
        "mean_ring_len": float(np.mean([r.length for r in rings])) if rings else 0.0,
        "max_ring_area": float(max((r.area_mag for r in rings), default=0.0)),
        "total_ring_len": int(sum(r.length for r in rings)),
        "total_wrap_len": int(sum(w.length for w in wraps)),
        "R_order": R_ord,
        "mean_cos_dth": mean_cos,
        "E_tot": e_tot,
        "E_kin": e_kin,
        "E_pot": e_pot,
        "K_mean": float(np.mean(K)),
        "K_min": float(np.min(K)),
        "K_dead_frac": float(np.mean(K < 0.05)),
        "cleavage_frac": float(np.mean(m["cleavage_mask"])),
        "det_aff_mean": float(np.mean(m["det_aff"])),
        "det_relax_mean": float(np.mean(m["det_relax"])),
        "norm_det_relax_core": masked_mean(m["norm_det_relax"], core_a_mask),
        "norm_det_relax_bulk": masked_mean(m["norm_det_relax"], bulk_a_mask),
        "det_aff_core": masked_mean(m["det_aff"], core_a_mask),
        "det_relax_core": masked_mean(m["det_relax"], core_a_mask),
        "det_relax_bulk": masked_mean(m["det_relax"], bulk_a_mask),
        "shear_T2_core": masked_mean(m["shear_T2"], core_a_mask),
        "shear_T2_bulk": masked_mean(m["shear_T2"], bulk_a_mask),
        "shear_E_core": masked_mean(m["shear_E_diag"], core_a_mask),
        "shear_E_bulk": masked_mean(m["shear_E_diag"], bulk_a_mask),
        "kin_core": masked_mean(kin_a, core_a_mask),
        "kin_bulk": masked_mean(kin_a, bulk_a_mask),
        "rms_bond_J": float(np.sqrt(np.mean(bond_J * bond_J))),
        "global_div_J_sum": float(np.sum(div_J)),
    }
    return rec, loops, winding


def run_arm(
    name: str,
    lat: DiamondLattice,
    th0: np.ndarray,
    om0: np.ndarray,
    K0_init: float,
    I0: float,
    gamma: float,
    eta_K: float,
    r_clr: float,
    T_total: float = 120.0,
    dt: float = 0.02,
    sample_every: int = 100,
    use_verlet: bool = False,
) -> tuple[dict, np.ndarray, np.ndarray, np.ndarray, list[VortexLoop]]:
    t0_wall = time.perf_counter()
    th = th0.copy()
    om = om0.copy()
    K = np.full(lat.n_bonds, K0_init, dtype=np.float64)

    n_total = int(round(T_total / dt))
    history = []
    rec0, loops_cur, _ = summarize_snapshot(0.0, th, om, K, lat, I0)
    history.append(rec0)

    peak_hex = rec0["n_pierced_hex"]
    peak_rings = rec0["n_rings"]
    peak_t = 0.0

    steps_done = 0
    while steps_done < n_total:
        chunk = min(sample_every, n_total - steps_done)
        if use_verlet and gamma == 0.0 and eta_K == 0.0:
            step_verlet_undamped(th, om, K, lat.bond_u, lat.bond_v, dt, chunk, I0)
        else:
            step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt, chunk, I0, gamma, eta_K, r_clr, K_floor=1e-12)
        steps_done += chunk
        rec, loops_cur, _ = summarize_snapshot(steps_done * dt, th, om, K, lat, I0)
        history.append(rec)
        if rec["n_pierced_hex"] > peak_hex:
            peak_hex = rec["n_pierced_hex"]
            peak_t = rec["t"]
        if rec["n_rings"] > peak_rings:
            peak_rings = rec["n_rings"]

    wall = time.perf_counter() - t0_wall
    final = history[-1]
    c_diamond = lat.a_lat * math.sqrt(2.0 * K0_init / I0)
    print(
        f"  [{name:22s}] {wall:5.2f}s | c_◇={c_diamond:.2f} | "
        f"t=0: hex={rec0['n_pierced_hex']} | peak: hex={peak_hex:4d} (rings={peak_rings:2d}) @ t={peak_t:5.1f} | "
        f"final(t={T_total:.0f}): hex={final['n_pierced_hex']:4d} (rings={final['n_rings']:2d}, wrap={final['n_wrapping']:2d}, "
        f"maxRlen={final['max_ring_len']:2d}) | R={final['R_order']:.3f} | K_dead={final['K_dead_frac']*100:4.1f}% | "
        f"cleav={final['cleavage_frac']*100:4.1f}%"
    )

    arm_summary = {
        "name": name,
        "params": {
            "L": lat.L,
            "I0": I0,
            "gamma": gamma,
            "eta_K": eta_K,
            "r_clr": r_clr,
            "K0_init": K0_init,
            "c_diamond_init": c_diamond,
            "T_total": T_total,
            "dt": dt,
        },
        "wall_seconds": wall,
        "peak_pierced_hex": peak_hex,
        "peak_rings": peak_rings,
        "peak_t": peak_t,
        "final": final,
        "final_loops": [
            {
                "length": lp.length,
                "homology": list(lp.homology),
                "is_ring": lp.is_ring,
                "centroid": lp.centroid.tolist(),
                "radius_gyration": lp.radius_gyration,
                "area_vec": lp.area_vec.tolist(),
                "area_mag": lp.area_mag,
            }
            for lp in loops_cur
        ],
        "history": history,
    }
    return arm_summary, th, om, K, loops_cur


def run_kz_quench_sweep(lat: DiamondLattice, th0: np.ndarray, om0: np.ndarray, I0: float = 1.0) -> dict:
    """
    Experiment B: Deterministic Kibble-Zurek Quench-Rate Scaling Sweep.
    Starts from zero-topology hot wave bath (θ=0, ω broadband, K(0)=0.15) and ramps
    r(t) linearly across r_BKT = 4.18 from r_start=3.6 to r_end=5.0 over τ_Q, then
    holds at r=5.0 for T_hold=60.0 to measure frozen-out vortex density vs τ_Q.
    """
    tau_list = [4.0, 8.0, 16.0, 32.0, 64.0, 128.0]
    r_start = 3.6
    r_end = 5.0
    gamma = 0.20
    eta_K = 0.8
    dt = 0.02
    T_hold = 60.0
    rows = []

    print("\n=== Experiment B: Deterministic Kibble-Zurek Quench-Rate Sweep (r: 3.6 -> 5.0) ===")
    for tau_Q in tau_list:
        t0_wall = time.perf_counter()
        th = th0.copy()
        om = om0.copy()
        K = np.full(lat.n_bonds, 0.15, dtype=np.float64)

        # Ramp in fine piecewise steps (every Δt = 0.2)
        ramp_chunk = 10  # 10 * 0.02 = 0.2
        n_ramp_steps = int(round(tau_Q / dt))
        done = 0
        peak_hex = 0
        while done < n_ramp_steps:
            c = min(ramp_chunk, n_ramp_steps - done)
            t_mid = (done + 0.5 * c) * dt
            r_now = r_start + (r_end - r_start) * min(t_mid / tau_Q, 1.0)
            step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt, c, I0, gamma, eta_K, r_now, K_floor=1e-12)
            done += c
            if done % 50 == 0 or done == n_ramp_steps:
                rec_tmp, _, _ = summarize_snapshot(done * dt, th, om, K, lat, I0)
                if rec_tmp["n_pierced_hex"] > peak_hex:
                    peak_hex = rec_tmp["n_pierced_hex"]

        rec_end_ramp, _, _ = summarize_snapshot(tau_Q, th, om, K, lat, I0)

        # Hold at r_end = 5.0 for T_hold = 60.0
        n_hold = int(round(T_hold / dt))
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt, n_hold, I0, gamma, eta_K, r_end, K_floor=1e-12)
        rec_frozen, _, _ = summarize_snapshot(tau_Q + T_hold, th, om, K, lat, I0)
        wall = time.perf_counter() - t0_wall

        xi_kz_ramp = (1.0 / math.sqrt(rec_end_ramp["vortex_density"])) if rec_end_ramp["vortex_density"] > 0 else float("inf")
        xi_kz_frozen = (1.0 / math.sqrt(rec_frozen["vortex_density"])) if rec_frozen["vortex_density"] > 0 else float("inf")

        row = {
            "tau_Q": tau_Q,
            "wall_s": wall,
            "peak_hex": peak_hex,
            "end_ramp_hex": rec_end_ramp["n_pierced_hex"],
            "end_ramp_density": rec_end_ramp["vortex_density"],
            "end_ramp_rings": rec_end_ramp["n_rings"],
            "frozen_hex": rec_frozen["n_pierced_hex"],
            "frozen_density": rec_frozen["vortex_density"],
            "frozen_rings": rec_frozen["n_rings"],
            "frozen_wrapping": rec_frozen["n_wrapping"],
            "frozen_R_order": rec_frozen["R_order"],
            "frozen_K_dead_frac": rec_frozen["K_dead_frac"],
            "xi_kz_ramp": xi_kz_ramp,
            "xi_kz_frozen": xi_kz_frozen,
        }
        rows.append(row)
        print(
            f"  τ_Q={tau_Q:5.1f} ({wall:4.2f}s) | peak_hex={peak_hex:4d} | "
            f"at t=τ_Q: hex={row['end_ramp_hex']:4d} (rings={row['end_ramp_rings']:2d}, ξ={xi_kz_ramp:5.2f}) | "
            f"frozen(+60): hex={row['frozen_hex']:4d} (rings={row['frozen_rings']:2d}, wrap={row['frozen_wrapping']:2d}, ξ={xi_kz_frozen:5.2f})"
        )

    # Fit log-log power law on nonzero end_ramp and frozen densities
    def fit_power_law(xs: list[float], ys: list[float]) -> dict:
        pts = [(x, y) for x, y in zip(xs, ys) if y > 0]
        if len(pts) < 3:
            return {"n_pts": len(pts), "alpha": None, "r2": None}
        lx = np.log([p[0] for p in pts])
        ly = np.log([p[1] for p in pts])
        slope, intercept = np.polyfit(lx, ly, 1)
        pred = slope * lx + intercept
        ss_res = float(np.sum((ly - pred) ** 2))
        ss_tot = float(np.sum((ly - np.mean(ly)) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
        return {"n_pts": len(pts), "alpha_neg_slope": float(-slope), "intercept": float(intercept), "r2": float(r2)}

    fit_ramp = fit_power_law([r["tau_Q"] for r in rows], [r["end_ramp_density"] for r in rows])
    fit_frozen = fit_power_law([r["tau_Q"] for r in rows], [r["frozen_density"] for r in rows])
    print(f"  KZ power-law fit (end-of-ramp):  n ~ τ_Q^(-α), α={fit_ramp['alpha_neg_slope']}, R²={fit_ramp['r2']}")
    print(f"  KZ power-law fit (frozen +60):   n ~ τ_Q^(-α), α={fit_frozen['alpha_neg_slope']}, R²={fit_frozen['r2']}")
    return {"rows": rows, "fit_end_ramp": fit_ramp, "fit_frozen": fit_frozen}


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    res_dir.mkdir(parents=True, exist_ok=True)

    I0 = 1.0
    a_lat = 1.0

    # ------------------------------------------------------------------
    # Experiment A: 6-Arm Deterministic Nucleation & Survival (L = 10)
    # ------------------------------------------------------------------
    L_A = 10
    lat_A = build_diamond_lattice(L=L_A, a_lat=a_lat)
    th0_A, om0_A = deterministic_zero_topology_wave_bath(lat_A, amp_omega=3.2, n_modes=24, phase_offset=0.13)

    K_eq_48 = bulk_clr_equilibrium(4.8)
    K_eq_435 = bulk_clr_equilibrium(4.35)
    K_eq_65 = bulk_clr_equilibrium(6.5)

    print(
        f"=== Experiment A: 6-Arm Deterministic Nucleation from Zero Topology "
        f"(L={L_A}, N={lat_A.n_sites} sites, E={lat_A.n_bonds} bonds, F={lat_A.n_hex} hexes) ==="
    )
    print(f"  Bulk CLR equilibria: K*(4.35)={K_eq_435:.4f}, K*(4.8)={K_eq_48:.4f}, K*(6.5)={K_eq_65:.4f}")

    arms_cfg = [
        ("bare_xy_damped",       K_eq_48,  0.25, 0.0, 4.8,  False),
        ("bare_xy_undamped",     K_eq_48,  0.00, 0.0, 4.8,  True),
        ("clr_bkt_r4.8_damped",  K_eq_48,  0.25, 0.6, 4.8,  False),
        ("clr_bkt_r4.35_damped", K_eq_435, 0.25, 0.6, 4.35, False),
        ("clr_overheal_r6.5",    K_eq_65,  0.25, 0.6, 6.5,  False),
        ("clr_bkt_r4.8_nodamp",  K_eq_48,  0.00, 0.6, 4.8,  False),
    ]

    arms_results = {}
    saved_arrays = {}
    for name, K_init, gamma, eta_K, r_clr, use_verlet in arms_cfg:
        summary, th_f, om_f, K_f, _ = run_arm(
            name=name,
            lat=lat_A,
            th0=th0_A,
            om0=om0_A,
            K0_init=K_init,
            I0=I0,
            gamma=gamma,
            eta_K=eta_K,
            r_clr=r_clr,
            T_total=120.0,
            dt=0.02,
            sample_every=100,
            use_verlet=use_verlet,
        )
        arms_results[name] = summary
        saved_arrays[f"{name}_theta"] = th_f
        saved_arrays[f"{name}_omega"] = om_f
        saved_arrays[f"{name}_K"] = K_f

    # ------------------------------------------------------------------
    # Experiment B: Kibble-Zurek Quench-Rate Scaling Sweep (L = 10)
    # ------------------------------------------------------------------
    th0_kz, om0_kz = deterministic_zero_topology_wave_bath(lat_A, amp_omega=3.6, n_modes=24, phase_offset=0.27)
    kz_results = run_kz_quench_sweep(lat_A, th0_kz, om0_kz, I0=I0)

    # ------------------------------------------------------------------
    # Experiment C: Large-Volume L=12 Confirmation (Bare XY vs CLR BKT r=4.8)
    # ------------------------------------------------------------------
    L_C = 12
    lat_C = build_diamond_lattice(L=L_C, a_lat=a_lat)
    th0_C, om0_C = deterministic_zero_topology_wave_bath(lat_C, amp_omega=3.2, n_modes=28, phase_offset=0.13)
    print(
        f"\n=== Experiment C: Large-Volume L={L_C} Confirmation & Live Metric Tomography "
        f"(N={lat_C.n_sites} sites, E={lat_C.n_bonds} bonds, F={lat_C.n_hex} hexes) ==="
    )
    l12_bare, th_b12, om_b12, K_b12, _ = run_arm(
        name="L12_bare_xy_damped",
        lat=lat_C, th0=th0_C, om0=om0_C, K0_init=K_eq_48, I0=I0,
        gamma=0.25, eta_K=0.0, r_clr=4.8, T_total=150.0, dt=0.02, sample_every=150,
    )
    l12_clr, th_c12, om_c12, K_c12, loops_c12 = run_arm(
        name="L12_clr_bkt_r4.8",
        lat=lat_C, th0=th0_C, om0=om0_C, K0_init=K_eq_48, I0=I0,
        gamma=0.25, eta_K=0.6, r_clr=4.8, T_total=150.0, dt=0.02, sample_every=150,
    )
    l12_clr_edge, th_e12, om_e12, K_e12, loops_e12 = run_arm(
        name="L12_clr_bkt_r4.35",
        lat=lat_C, th0=th0_C, om0=om0_C, K0_init=K_eq_435, I0=I0,
        gamma=0.25, eta_K=0.6, r_clr=4.35, T_total=150.0, dt=0.02, sample_every=150,
    )

    # Save ALL raw outputs (JSON + NPZ) for permanent reproducibility and plotting
    full_report = {
        "experiment_A_L10_arms": arms_results,
        "experiment_B_L10_kz_sweep": kz_results,
        "experiment_C_L12_confirmation": {
            "L12_bare_xy_damped": l12_bare,
            "L12_clr_bkt_r4.8": l12_clr,
            "L12_clr_bkt_r4.35": l12_clr_edge,
        },
    }
    json_path = res_dir / "kz_pilot_full_results.json"
    json_path.write_text(json.dumps(full_report, indent=2))

    saved_arrays["L12_bare_theta"] = th_b12
    saved_arrays["L12_bare_K"] = K_b12
    saved_arrays["L12_clr48_theta"] = th_c12
    saved_arrays["L12_clr48_omega"] = om_c12
    saved_arrays["L12_clr48_K"] = K_c12
    saved_arrays["L12_clr435_theta"] = th_e12
    saved_arrays["L12_clr435_omega"] = om_e12
    saved_arrays["L12_clr435_K"] = K_e12
    npz_path = res_dir / "kz_pilot_final_fields.npz"
    np.savez_compressed(npz_path, **saved_arrays)

    print(f"\nSaved complete JSON report to: {json_path}")
    print(f"Saved all final fields NPZ to: {npz_path}")


if __name__ == "__main__":
    main()

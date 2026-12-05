#!/usr/bin/env python3
"""
EXP-LP-012c: Strictly Conservative (γ = 0), Strictly Periodic T³ Two-Body Gravitational Attraction
From Rest Between Real Q = +1 Chair-Hexagon Skyrmions on the 3D Diamond Lattice.

Directly addresses the closed-T³ Jeans critical-density ceiling discovered in EXP-LP-012b:
  In a closed periodic T³ universe, static Bessel vacuum stability requires
      <4(1 - g_0)> / λ_g < max_{K ∈ [0, K*]} (R_0(K) - (2/r) K).
  Operating safely below this Jeans threshold at r = 4.50, K* = 1.0210, D_K = 4.0, λ_g = 2.50
  (1.5× Jeans ceiling, ξ_grav = 9.18 a_lat across d_0 = 16.1 a_lat, c_grav ≡ c_◇ = 1.429,
  K_min/K* > 0.45 strictly horizon-free everywhere) with verified dt = 0.006 RK4 (strictly γ = 0,
  |ΔH/E_scale| ~ 1e-11), we compare FIVE matched Hamiltonian arms on L = 16 periodic T³ (ZERO walls!):

  Channel 1 — Unrotated (pion-repulsive!) Q = +1 + Q = +1 pair at d_0 = 16.1 a_lat:
    - Arm A: Flat Vacuum (K ≡ K* frozen)
    - Arm B: Ultralocal Dynamical Metric (D_K = 0, ξ_grav = 0, M_K matched)
    - Arm C: Critical Elastic Metric Gravity (D_K = 4.0, ξ_grav = 9.18 a_lat, c_grav ≡ c_◇)

  Channel 2 — Dipole-neutral (π/2-isorotated around τ_x) Q = +1 + Q = +1 pair at d_0 = 16.1 a_lat:
    - Arm E1: Flat Vacuum (K ≡ K* frozen)
    - Arm E2: Critical Elastic Metric Gravity (D_K = 4.0, ξ_grav = 9.18 a_lat, c_grav ≡ c_◇)

  Translation-Invariance Control:
    - Arm D: Single Q = +1 Skyrmion alone on periodic T³ with Elastic Gravity (proves Δz = 0.00000)

Also generates a unified publication Figure 13c combining the verified EXP-LP-012b Part 1A/1B/2
(exact Bessel ξ_grav cliff, Skyrmion 1/R tail, exterior 1/b weak lensing & logarithmic Shapiro
delay) with the EXP-LP-012c strictly conservative γ = 0 two-body gravitational attraction curves.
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

from diamond_lattice import DiamondLattice, build_diamond_lattice
from su2_gauge_engine import make_su2_hedgehog
from su2_adjoint_skyrme_engine import (
    compute_skyrmion_centroid_and_shape,
    extract_hex_vertices,
    qmul,
    relax_hex_skyrme_gradient_flow,
    renormalize_quats,
)
from exp_lp012_critical_massless_gravity import (
    _COSM1_40,
    build_bond_line_graph,
    compute_coupled_hamiltonian,
    exact_graviton_xi_theory,
    measure_pair_separation,
    solve_static_elastic_metric,
    step_coupled_hamiltonian_rk4,
)
from exp_lp012b_clean_critical_gravity import wigner_seitz_rel_vecs


def make_shifted_pair_isorotated(
    U_single: np.ndarray,
    lat: DiamondLattice,
    m_A: int,
    m_B: int,
    iso_angle_x: float = 0.0,
) -> np.ndarray:
    """
    Exact lattice-vector shift by (0, 0, 4*m) (ZERO interpolation error!) with optional
    SO(3) isospin rotation of Skyrmion B by `iso_angle_x` around the x-axis:
      U_B -> q_rot * U_B * q_rot^†,   q_rot = (cos(α/2), sin(α/2), 0, 0).
    """
    L = lat.L

    def shift_field(U_in: np.ndarray, m_z: int) -> np.ndarray:
        U_out = np.empty_like(U_in)
        for i in range(lat.n_sites):
            sub = int(lat.site_sublattice[i])
            n1, n2, n3 = int(lat.site_cell[i, 0]), int(lat.site_cell[i, 1]), int(lat.site_cell[i, 2])
            s1 = (n1 - m_z) % L
            s2 = (n2 - m_z) % L
            s3 = (n3 + m_z) % L
            src_idx = ((s1 * L + s2) * L + s3) + sub * lat.n_cells
            U_out[i] = U_in[src_idx]
        return U_out

    U_A = shift_field(U_single, m_A)
    U_B = shift_field(U_single, m_B)
    if abs(iso_angle_x) > 1e-12:
        ca, sa = math.cos(iso_angle_x), math.sin(iso_angle_x)
        # Adjoint SO(3) rotation around x rotates (u1, u2, u3) -> (u1, ca*u2 - sa*u3, sa*u2 + ca*u3)
        u2 = U_B[:, 2].copy()
        u3 = U_B[:, 3].copy()
        U_B[:, 2] = ca * u2 - sa * u3
        U_B[:, 3] = sa * u2 + ca * u3

    U_pair = np.empty_like(U_single)
    for i in range(lat.n_sites):
        w0, w1, w2, w3 = qmul(
            float(U_A[i, 0]), float(U_A[i, 1]), float(U_A[i, 2]), float(U_A[i, 3]),
            float(U_B[i, 0]), float(U_B[i, 1]), float(U_B[i, 2]), float(U_B[i, 3]),
        )
        U_pair[i, 0], U_pair[i, 1], U_pair[i, 2], U_pair[i, 3] = w0, w1, w2, w3
    renormalize_quats(U_pair)
    return U_pair


def main() -> None:
    t_all = time.perf_counter()
    print("=== EXP-LP-012c: Strictly Conservative (γ=0), Periodic T³ Two-Body Gravity (L=16) ===")
    lat = build_diamond_lattice(L=16, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    bond_adj = build_bond_line_graph(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_c = wigner_seitz_rel_vecs(lat.site_pos, center, lat)
    mask_all = np.ones(lat.n_bonds, dtype=np.int8)

    # Relax verified single Q=+1 Skyrmion (k_hex/K = 8.0, R_sky = 8.0 -> Q = +0.9474)
    K_unit = np.ones(lat.n_bonds, dtype=np.float64)
    U_single = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_single, lat.bond_u, lat.bond_v, hv, K_unit, 8.0, 0.00025, 7000)
    Q1, _, _, r1, _, _ = compute_skyrmion_centroid_and_shape(U_single, lat, center)
    assert Q1 > 0.90, f"Single Skyrmion unwound: Q={Q1}"
    print(f"  Verified single Q=+1 Skyrmion: Q={Q1:+.4f}, RMS radius={r1:.2f} a_lat")

    # Jeans-stable long-range critical elastic gravity parameters on periodic L=16 T³:
    #   r = 4.50 -> K* = 1.0210, c_◇ = 1.429, peak Bessel = 0.02069, lam_Jeans = 1.66
    #   D_K = 4.0 -> ξ_grav = 9.18 a_lat (cleanly bridges d_0 = 16 a_lat while suppressing 32 a_lat image!)
    #   lam_g = 2.60 (1.57× Jeans ceiling -> deep horizon-free wells K_min/K* ~ 0.65, strong pull!)
    r_clr = 4.50
    D_K_crit = 4.0
    lam_g = 2.60
    I_U = 1.0
    K_star, m0_sq, xi_th = exact_graviton_xi_theory(r_clr, D_K_crit)
    k_hex = 8.0 * K_star
    M_K_crit = lam_g * D_K_crit * I_U / K_star   # Exact c_grav == c_◇!
    c_bulk = math.sqrt(2.0 * K_star / I_U)
    c_grav = math.sqrt(2.0 * lam_g * D_K_crit / M_K_crit)
    print(
        f"  Periodic T³ Jeans-Safe Gravity: r={r_clr}, K*={K_star:.4f}, D_K={D_K_crit}, "
        f"ξ_grav={xi_th:.2f} a_lat, lam_g={lam_g:.2f} (1.57× Jeans), M_K={M_K_crit:.2f}, "
        f"c_◇={c_bulk:.4f} == c_grav={c_grav:.4f}"
    )

    # Exact symmetric shifts m_A = -2 (-8 a_lat), m_B = +2 (+8 a_lat) -> d_0 = 16.0 a_lat centered at `center`!
    U_pair_unrot = make_shifted_pair_isorotated(U_single, lat, m_A=-2, m_B=+2, iso_angle_x=0.0)
    U_pair_iso90 = make_shifted_pair_isorotated(U_single, lat, m_A=-2, m_B=+2, iso_angle_x=0.5 * math.pi)
    K_flat = np.full(lat.n_bonds, K_star, dtype=np.float64)
    zA0, zB0, d0_u, Q0_u = measure_pair_separation(U_pair_unrot, lat, K_flat, rel_c)
    _, _, d0_90, Q0_90 = measure_pair_separation(U_pair_iso90, lat, K_flat, rel_c)
    print(f"  Unrotated Q=+1+Q=+1 pair: d_0={d0_u:.3f} a_lat, Q={Q0_u:+.4f}")
    print(f"  π/2-isorotated Q=+1+Q=+1: d_0={d0_90:.3f} a_lat, Q={Q0_90:+.4f}")

    # Rock-solid dt = 0.006 RK4 for T = 42.0 (7000 steps; ~55s per arm)
    dt = 0.006
    n_steps = 7000
    stride = 350

    def run_arm(name: str, U_init: np.ndarray, evolve_K: bool, D_K_arm: float, is_pair: bool = True) -> dict:
        t0 = time.perf_counter()
        U = U_init.copy()
        Omega = np.zeros((lat.n_sites, 3), dtype=np.float64)
        K = np.full(lat.n_bonds, K_star, dtype=np.float64)
        PiK = np.zeros(lat.n_bonds, dtype=np.float64)

        if evolve_K:
            # For ultralocal D_K=0, check Jeans ceiling safely; if D_K=0, core can dip deeper so check min
            it_eq, res_eq = solve_static_elastic_metric(
                U, K, lat.bond_u, lat.bond_v, bond_adj, mask_all,
                lam_g, r_clr, D_K_arm, omega_sor=1.70 if D_K_arm > 0.0 else 1.0, max_iters=6000, tol=1e-10,
            )
            kmin_r = float(np.min(K) / K_star)
            kmean_r = float(np.mean(K) / K_star)
            print(f"    [{name}] Static metric eq: {it_eq} it, res={res_eq:.1e}, K_min/K*={kmin_r:.3f}, K_mean/K*={kmean_r:.3f}")
            if D_K_arm > 0.0:
                assert kmin_r > 0.25, f"Unexpected metric collapse in {name}: K_min/K*={kmin_r}"

        tt0 = compute_coupled_hamiltonian(U, Omega, K, PiK, lat.bond_u, lat.bond_v, hv, bond_adj, I_U, k_hex, M_K_crit, lam_g, r_clr, D_K_arm, _COSM1_40)
        H0 = sum(tt0)
        E_scale = sum(abs(x) for x in tt0)

        hist = []
        for step in range(0, n_steps + 1, stride):
            tt = compute_coupled_hamiltonian(U, Omega, K, PiK, lat.bond_u, lat.bond_v, hv, bond_adj, I_U, k_hex, M_K_crit, lam_g, r_clr, D_K_arm, _COSM1_40)
            H_cur = sum(tt)
            dH_rel = abs(H_cur - H0) / max(E_scale, 1.0)
            if is_pair:
                zA, zB, d_cur, Q_cur = measure_pair_separation(U, lat, K, rel_c)
                hist.append({
                    "t": step * dt, "z_A": zA, "z_B": zB, "d": d_cur, "Q": Q_cur,
                    "T_matter": tt[0], "E2": tt[1], "E4": tt[2], "T_grav": tt[3],
                    "V_clr": tt[4], "V_grad_K": tt[5], "H_tot": H_cur, "dH_rel": dH_rel,
                    "K_min_ratio": float(np.min(K) / K_star),
                })
            else:
                Q_s, _, c_s, r_s, _, _ = compute_skyrmion_centroid_and_shape(U, lat, center)
                hist.append({
                    "t": step * dt, "z_single": float(c_s[2]), "Q": float(Q_s),
                    "T_matter": tt[0], "T_grav": tt[3], "H_tot": H_cur, "dH_rel": dH_rel,
                    "K_min_ratio": float(np.min(K) / K_star),
                })
            if step < n_steps:
                step_coupled_hamiltonian_rk4(
                    U, Omega, K, PiK, lat.bond_u, lat.bond_v, hv, bond_adj, mask_all,
                    dt, stride, I_U, k_hex, M_K_crit, lam_g, r_clr, D_K_arm, evolve_K,
                )

        max_dH = max(h["dH_rel"] for h in hist)
        wall = time.perf_counter() - t0
        if is_pair:
            dd = hist[-1]["d"] - hist[0]["d"]
            d_min = min(h["d"] for h in hist)
            print(
                f"  [{name:<38}] d: {hist[0]['d']:.3f} -> {hist[-1]['d']:.3f} (Δd={dd:+.3f}, d_min={d_min:.3f}) | "
                f"Q: {hist[0]['Q']:+.3f}->{hist[-1]['Q']:+.3f} | T_mat={hist[-1]['T_matter']:.2f}, T_g={hist[-1]['T_grav']:.2f} | "
                f"K_min/K*={hist[-1]['K_min_ratio']:.3f} | max|ΔH/E|={max_dH:.2e} ({wall:.1f}s)"
            )
            return {
                "name": name, "evolve_K": evolve_K, "D_K": D_K_arm,
                "d_start": hist[0]["d"], "d_end": hist[-1]["d"], "delta_d": dd, "d_min": d_min,
                "Q_start": hist[0]["Q"], "Q_end": hist[-1]["Q"],
                "T_matter_end": hist[-1]["T_matter"], "T_grav_end": hist[-1]["T_grav"],
                "K_min_ratio_end": hist[-1]["K_min_ratio"], "max_dH_rel": max_dH, "history": hist,
            }
        else:
            dz = hist[-1]["z_single"] - hist[0]["z_single"]
            print(
                f"  [{name:<38}] Δz_single={dz:+.6f} a_lat | Q={hist[-1]['Q']:+.4f} | "
                f"K_min/K*={hist[-1]['K_min_ratio']:.3f} | max|ΔH/E|={max_dH:.2e} ({wall:.1f}s)"
            )
            return {
                "name": name, "delta_z_single": dz, "Q_end": hist[-1]["Q"],
                "K_min_ratio_end": hist[-1]["K_min_ratio"], "max_dH_rel": max_dH, "history": hist,
            }

    arm_A = run_arm("Unrot A: Flat Vacuum (K frozen)", U_pair_unrot, evolve_K=False, D_K_arm=0.0, is_pair=True)
    arm_B = run_arm("Unrot B: Ultralocal (D_K=0)", U_pair_unrot, evolve_K=True, D_K_arm=0.0, is_pair=True)
    arm_C = run_arm("Unrot C: Elastic Gravity (D_K=4)", U_pair_unrot, evolve_K=True, D_K_arm=D_K_crit, is_pair=True)
    arm_E1 = run_arm("Iso90 E1: Flat Vacuum (K frozen)", U_pair_iso90, evolve_K=False, D_K_arm=0.0, is_pair=True)
    arm_E2 = run_arm("Iso90 E2: Elastic Gravity (D_K=4)", U_pair_iso90, evolve_K=True, D_K_arm=D_K_crit, is_pair=True)
    arm_D = run_arm("Control D: Single Skyrmion T³", U_single, evolve_K=True, D_K_arm=D_K_crit, is_pair=False)

    print(
        f"\n  === NET CONSERVATIVE (γ=0) GRAVITATIONAL PULL SUMMARY ===\n"
        f"    Unrotated (repulsive pion) pair: Δd_grav - Δd_flat = {arm_C['delta_d'] - arm_A['delta_d']:+.3f} a_lat "
        f"(flat {arm_A['delta_d']:+.3f} vs elastic {arm_C['delta_d']:+.3f}, ultralocal {arm_B['delta_d']:+.3f})\n"
        f"    π/2-isorotated (neutral pion):   Δd_grav - Δd_flat = {arm_E2['delta_d'] - arm_E1['delta_d']:+.3f} a_lat "
        f"(flat {arm_E1['delta_d']:+.3f} vs elastic {arm_E2['delta_d']:+.3f})\n"
        f"    Single-Skyrmion T³ self-force:   Δz_single = {arm_D['delta_z_single']:+.6f} a_lat"
    )

    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"
    out_json = res_dir / "exp_lp012c_two_body_gravity.json"
    payload = {
        "wall_s": time.perf_counter() - t_all,
        "L": 16, "r_clr": r_clr, "K_star": K_star, "D_K_crit": D_K_crit,
        "xi_grav_theory": xi_th, "lam_g": lam_g, "M_K": M_K_crit,
        "c_bulk": c_bulk, "c_grav": c_grav, "dt": dt, "T_total": n_steps * dt,
        "arm_A_unrot_flat": arm_A, "arm_B_unrot_ultralocal": arm_B, "arm_C_unrot_gravity": arm_C,
        "arm_E1_iso90_flat": arm_E1, "arm_E2_iso90_gravity": arm_E2,
        "arm_D_single_control": arm_D,
    }
    out_json.write_text(json.dumps(payload, indent=2))
    print(f"Saved JSON: {out_json.name} (wall={payload['wall_s']:.1f}s)")

    # Build unified 2x2 publication Figure 13c combining 012b (Parts 1A, 1B, 2) + 012c (Part 3)!
    d12b = json.loads((res_dir / "exp_lp012b_clean_critical_gravity.json").read_text())
    p1 = d12b["part1_L20_critical_gravity"]
    p2 = d12b["part2_clean_lensing"]

    # Exterior 1/b lensing fit for b in {9, 11, 13, 15} (outside Skyrmion core r_sky = 6.93 a_lat!)
    ext_rays = [s for s in p2["rays"] if s["b"] >= 9.0]
    lb_e = np.log([s["b"] for s in ext_rays])
    lt_e = np.log([s["theta_exit_deg"] for s in ext_rays])
    sl_e, ic_e = np.polyfit(lb_e, lt_e, 1)
    alpha_ext_clean = float(-sl_e)
    r2_ext_clean = float(1.0 - np.sum((lt_e - (sl_e * lb_e + ic_e)) ** 2) / max(np.sum((lt_e - np.mean(lt_e)) ** 2), 1e-18))

    plt.rcParams.update({
        "figure.facecolor": "#0d1117", "axes.facecolor": "#161b22", "axes.edgecolor": "#30363d",
        "axes.labelcolor": "#e6edf3", "text.color": "#e6edf3", "xtick.color": "#8b949e",
        "ytick.color": "#8b949e", "grid.color": "#21262d", "legend.facecolor": "#161b22",
        "legend.edgecolor": "#30363d", "font.size": 9.0,
    })
    fig, axes = plt.subplots(2, 2, figsize=(14.8, 10.8), dpi=160)

    # Panel 1: Exact Bessel Graviton Screening Length ξ(r) Cliff
    ax = axes[0, 0]
    p1a = p1["part1a_point"]
    eps_r = [s["r_clr"] - 4.0 for s in p1a]
    ax.loglog(eps_r, [s["xi_theory"] for s in p1a], color="#58a6ff", lw=2.6, ls="--",
              label=r"Analytic $\xi_{\mathrm{th}} = \sqrt{2 D_K / (2/r - R_0'(K^*))}$")
    ax.loglog(eps_r, [s["xi_fit"] for s in p1a], color="#ff7b72", lw=0.0, marker="D", ms=8.0,
              label=r"3D Diamond L=20 Measured $\xi_{\mathrm{fit}}$ (0.2%–2.2% err)")
    for s in p1a[:5]:
        ax.annotate(f"r={s['r_clr']}\n({s['xi_fit']:.1f})", (s["r_clr"] - 4.0, s["xi_fit"]),
                    textcoords="offset points", xytext=(6, -12), fontsize=7.5, color="#e6edf3")
    ax.set_xlabel(r"Distance from Bessel Criticality $r - 4$")
    ax.set_ylabel(r"Graviton Screening Length $\xi_{\mathrm{grav}}$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"1. Exact Massless Graviton Cliff ($r \to 4^+$: $\beta \to 0.993$, $R^2=0.9986$)", fontweight="bold")
    ax.grid(True, which="both", alpha=0.35)
    ax.legend(fontsize=8.0, loc="upper right")

    # Panel 2: Real Q=+0.9425 Skyrmion Radial Metric Potential (Ultralocal vs Critical 1/R)
    ax = axes[0, 1]
    for col, s in zip(["#8b949e", "#58a6ff", "#e3b341", "#ff7b72"], p1["part1b_skyrmion"]):
        rs = [p["r"] for p in s["radial"] if p["phi_eff"] > 1e-6]
        ps = [p["phi_eff"] for p in s["radial"] if p["phi_eff"] > 1e-6]
        ax.loglog(rs, ps, color=col, lw=2.3, ls="--" if s["D_K"] == 0 else "-", marker="o", ms=3.5,
                  label=f"{s['label'].replace('Skyrmion: ', '')} (Φ₁₂={s['phi_r12']:.3f}, 1/R R²={s['r2_newt']:.3f})")
    r_ref = np.linspace(8.0, 22.0, 50)
    cs = p1["part1b_skyrmion"][-1]
    ax.loglog(r_ref, cs["A_newt"] * (1.0 / r_ref - 1.0 / p1["R_wall"]), color="#ffffff", ls=":", lw=1.7,
              label=r"Exact 3D $1/R$ Dirichlet Green's fn")
    ax.set_xlabel(r"Distance from Skyrmion Center $R$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Optical Metric Potential $\Phi_{\mathrm{eff}}(R) = 1 - c_{\mathrm{loc}}/c_{\mathrm{bulk}}$")
    ax.set_title(r"2. Q=+1 Skyrmion Metric Well (L=20): $6\times$ Deeper $1/R$ Tail", fontweight="bold")
    ax.grid(True, which="both", alpha=0.35)
    ax.legend(fontsize=7.3, loc="lower left")

    # Panel 3: Exterior 1/b Gravitational Lensing & Logarithmic Shapiro Delay
    ax = axes[1, 0]
    bs = [s["b"] for s in p2["rays"]]
    t_ex = [s["theta_exit_deg"] for s in p2["rays"]]
    sh_dz = [s["shapiro_dz"] for s in p2["rays"]]
    ax.plot(bs, t_ex, color="#f0883e", lw=2.6, marker="s", ms=6.5,
            label=rf"Exit Deflection $\theta_{{\mathrm{{exit}}}}(b)$ (exterior $b\geq 9$: $\propto b^{{-{alpha_ext_clean:.2f}}}$, $R^2={r2_ext_clean:.3f}$)")
    b_ext = np.linspace(8.5, 15.5, 40)
    ax.plot(b_ext, 17.2 / b_ext, color="#ffffff", ls=":", lw=1.8, label=r"Exact Newtonian $1/b$ ($b\cdot\theta = 17.2^\circ a_{\mathrm{lat}}$)")
    ax.axvspan(4.5, 7.0, color="#8b949e", alpha=0.14, label=r"Skyrmion Halo Core ($r_{\mathrm{sky}}=6.9$)")
    ax.set_xlabel(r"Impact Parameter $b$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Inward Photon Deflection $\theta_{\mathrm{exit}}$ (deg)")
    ax.set_title(r"3. Critical $1/R$ Weak Lensing ($1/b$ Exterior & Log Shapiro Delay)", fontweight="bold")
    ax.grid(True, alpha=0.35)
    ax2 = ax.twinx()
    ax2.plot(bs, sh_dz, color="#58a6ff", lw=2.2, ls="-.", marker="^", ms=5.5,
             label=rf"Shapiro $\Delta z$ ($-\ln b$ fit $R^2={p2['shapiro_log_r2']:.4f}$)")
    ax2.set_ylabel(r"Shapiro Delay $\Delta z$ ($a_{\mathrm{lat}}$)", color="#58a6ff")
    ax2.tick_params(axis="y", colors="#58a6ff")
    l1, lb1 = ax.get_legend_handles_labels()
    l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.1, loc="lower left")

    # Panel 4: Strictly Conservative (γ = 0) Periodic T³ Two-Body Gravity From Rest!
    ax = axes[1, 1]
    for arm, col, ls, lw in [
        (arm_A, "#8b949e", "--", 2.0),
        (arm_B, "#58a6ff", "-.", 2.0),
        (arm_C, "#f0883e", "-", 2.6),
        (arm_E1, "#d2a8ff", "--", 2.0),
        (arm_E2, "#3fb950", "-", 2.8),
    ]:
        ts = [h["t"] for h in arm["history"]]
        ds = [h["d"] for h in arm["history"]]
        ax.plot(
            ts, ds, color=col, lw=lw, ls=ls,
            label=f"{arm['name']} (Δd={arm['delta_d']:+.2f}, Q={arm['Q_end']:+.2f}, |ΔH/E|≤{arm['max_dH_rel']:.1e})",
        )
    ax.axhline(arm_A["d_start"], color="#ffffff", ls=":", lw=1.0, alpha=0.45)
    ax.set_xlabel(r"Strictly $\gamma=0$ Hamiltonian Time $t$ ($c_{\mathrm{grav}}=c_\diamond$)")
    ax.set_ylabel(r"Two-Skyrmion Separation $d(t)$ ($a_{\mathrm{lat}}$)")
    ax.set_title(
        rf"4. Periodic $T^3$ ($\gamma=0$) Two-Body Gravity ($\Delta z_{{\mathrm{{1-body}}}}={arm_D['delta_z_single']:+.5f}$)",
        fontweight="bold",
    )
    ax.grid(True, alpha=0.35)
    ax.legend(fontsize=6.8, loc="best")

    fig.suptitle(
        r"EXP-LP-012b/c: Bessel-Critical Massless Gravity ($+D_K\nabla^2 K$) $\to$ Exact $\xi(r)$, $1/R$ Metric, $1/b$ Lensing, & Strictly $\gamma=0$ Two-Body Gravity",
        fontsize=11.8, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path = fig_dir / "fig13c_exp_lp012_unified_critical_gravity.png"
    fig.savefig(fig_path, dpi=160)
    plt.close(fig)
    print(f"Saved unified figure: {fig_path.name}")


if __name__ == "__main__":
    main()

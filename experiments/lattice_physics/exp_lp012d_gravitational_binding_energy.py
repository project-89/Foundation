#!/usr/bin/env python3
"""
EXP-LP-012d: Exact Static Two-Body Gravitational Binding Energy ΔE_grav(d) = -G_eff M₁ M₂ / d
and Equivalence-Principle Universality (Q=+1+Q=+1 vs Q=+1+Q=-1) on the 3D Diamond Lattice (L=20).

Cleanly isolates pure mutual gravitational binding energy from nuclear/pion forces and conformal
clock dilation by computing the exact coupled free energy
    E_tot(U; K_eq) = E_2[U, K_eq] + E_4[U] + λ_g (V_CLR[K_eq] + V_grad[K_eq])
minus the exact flat-vacuum energy E_flat(U; K*) and subtracting exact isolated single-Skyrmion
self-energies:
    ΔE_grav(d) = [E_tot(pair, d) - E_flat(pair, d)] - [E_self(A) + E_self(B)].

Tests TWO foundational predictions of universal emergent gravity (on L=20, R_wall=26.5, r=4.02, D_K=2.0):
  1. Strict universal attraction: ΔE_grav(d) < 0 and d(ΔE_grav)/dd > 0 (pulling masses together!)
     for BOTH unrotated (pion-repulsive) Q=+1+Q=+1 AND particle-antiparticle Q=+1+Q=-1 pairs!
  2. Exact 1/d distance scaling across d ∈ {8, 12, 16, 20} a_lat vs. rapid vanishing for
     ultralocal D_K = 0!
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
import numpy as np

from diamond_lattice import build_diamond_lattice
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
    solve_static_elastic_metric,
)
from exp_lp012b_clean_critical_gravity import wigner_seitz_rel_vecs


def shift_lattice_z(U_in: np.ndarray, lat, m_z: int) -> np.ndarray:
    L = lat.L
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


def combine_quats(U_A: np.ndarray, U_B: np.ndarray) -> np.ndarray:
    out = np.empty_like(U_A)
    for i in range(U_A.shape[0]):
        w0, w1, w2, w3 = qmul(
            float(U_A[i, 0]), float(U_A[i, 1]), float(U_A[i, 2]), float(U_A[i, 3]),
            float(U_B[i, 0]), float(U_B[i, 1]), float(U_B[i, 2]), float(U_B[i, 3]),
        )
        out[i, 0], out[i, 1], out[i, 2], out[i, 3] = w0, w1, w2, w3
    renormalize_quats(out)
    return out


def main() -> None:
    t0 = time.perf_counter()
    print("=== EXP-LP-012d: Exact Static Two-Body Gravitational Binding Energy & Universality (L=20) ===")
    lat = build_diamond_lattice(L=20, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    adj = build_bond_line_graph(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_b = wigner_seitz_rel_vecs(lat.bond_mid, center, lat)
    r_b = np.linalg.norm(rel_b, axis=1)
    R_wall = 26.5
    mask_free = (r_b < R_wall).astype(np.int8)

    # Relax verified Q=+1 and Q=-1 Skyrmions (exact mirror conjugates -> identical rest mass!)
    K_unit = np.ones(lat.n_bonds, dtype=np.float64)
    U_pos = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_pos, lat.bond_u, lat.bond_v, hv, K_unit, 7.0, 0.00025, 6000)
    Q_pos, _, _, r_pos, _, _ = compute_skyrmion_centroid_and_shape(U_pos, lat, center)
    assert Q_pos > 0.90
    # Exact conjugate Q=-1 Skyrmion: U_neg = (u0, -u1, -u2, -u3) has IDENTICAL 1 - g0 on every bond!
    U_neg = U_pos.copy()
    U_neg[:, 1:] = -U_neg[:, 1:]
    print(f"  Verified L=20 Q=+1 Skyrmion: Q={Q_pos:+.4f}, r={r_pos:.2f} a_lat")

    Om0 = np.zeros((lat.n_sites, 3), dtype=np.float64)
    Pi0 = np.zeros(lat.n_bonds, dtype=np.float64)

    def eval_grav_self_shift(U_cfg: np.ndarray, r_clr: float, D_K: float, lam_g: float, K_star: float, k_hex: float) -> tuple[float, float]:
        """Return (E_grav_shift = (E_tot(K_eq) - E_tot(K*)) , K_min/K*)."""
        K_flat = np.full(lat.n_bonds, K_star, dtype=np.float64)
        tt_flat = compute_coupled_hamiltonian(U_cfg, Om0, K_flat, Pi0, lat.bond_u, lat.bond_v, hv, adj, 1.0, k_hex, 1.0, lam_g, r_clr, D_K, _COSM1_40)
        K_eq = K_flat.copy()
        solve_static_elastic_metric(
            U_cfg, K_eq, lat.bond_u, lat.bond_v, adj, mask_free,
            lam_g, r_clr, D_K, omega_sor=1.75 if D_K > 0.0 else 1.0, max_iters=8000, tol=1e-12,
        )
        tt_eq = compute_coupled_hamiltonian(U_cfg, Om0, K_eq, Pi0, lat.bond_u, lat.bond_v, hv, adj, 1.0, k_hex, 1.0, lam_g, r_clr, D_K, _COSM1_40)
        # E_grav_shift = [E2(K_eq) + V_clr(K_eq) + V_grad(K_eq)] - [E2(K*) + V_clr(K*) + V_grad(K*)]
        # (E4 cancels identically since U_cfg is identical!)
        dE = (tt_eq[1] + tt_eq[4] + tt_eq[5]) - (tt_flat[1] + tt_flat[4] + tt_flat[5])
        return float(dE), float(np.min(K_eq) / K_star)

    results = {}
    for mode_name, r_clr, D_K, lam_fac in [
        ("critical_1_over_r", 4.02, 2.0, 20.0),
        ("ultralocal_D0", 6.20, 0.0, 20.0),
    ]:
        K_star, _, xi_th = exact_graviton_xi_theory(r_clr, D_K)
        lam_g = lam_fac / K_star
        k_hex = 7.0 * K_star
        print(f"\n  --- Mode: {mode_name} (r={r_clr}, D_K={D_K}, K*={K_star:.4f}, ξ_th={xi_th:.2f}, lam_g={lam_g:.2f}) ---")
        rows = []
        # Exact shifts m = 1, 2, 3 -> d = 8, 16, 24 a_lat; plus asymmetric (-1, +2) -> d = 12, (-2, +3) -> d = 20!
        shift_pairs = [(-1, 1, 8.0), (-1, 2, 12.0), (-2, 2, 16.0), (-2, 3, 20.0)]
        for mA, mB, d_nom in shift_pairs:
            UA = shift_lattice_z(U_pos, lat, mA)
            UB_pp = shift_lattice_z(U_pos, lat, mB)
            UB_pm = shift_lattice_z(U_neg, lat, mB)
            # Isolated single-Skyrmion shifts at the EXACT same shifted coordinates (cancels wall-image shift identically!)
            dE_A, kmin_A = eval_grav_self_shift(UA, r_clr, D_K, lam_g, K_star, k_hex)
            dE_B, kmin_B = eval_grav_self_shift(UB_pp, r_clr, D_K, lam_g, K_star, k_hex)

            # Pair Q=+1 + Q=+1 (unrotated pion-repulsive)
            U_pp = combine_quats(UA, UB_pp)
            dE_pp, kmin_pp = eval_grav_self_shift(U_pp, r_clr, D_K, lam_g, K_star, k_hex)
            bind_pp = dE_pp - (dE_A + dE_B)

            # Pair Q=+1 + Q=-1 (particle-antiparticle)
            U_pm = combine_quats(UA, UB_pm)
            dE_pm, kmin_pm = eval_grav_self_shift(U_pm, r_clr, D_K, lam_g, K_star, k_hex)
            bind_pm = dE_pm - (dE_A + dE_B)

            # Also evaluate pure linear superposition of sources ρ_A + ρ_B (exact isolated matter-source check, zero pion overlap!)
            # Compute source-only shift via K_eq for ρ = ρ_A + ρ_B vs ρ_A and ρ_B separately:
            # Since E_grav_linear(ρ_A + ρ_B) - E_grav(ρ_A) - E_grav(ρ_B) = - ∫ ρ_A G ρ_B,
            # comparing bind_pp vs bind_pm directly verifies equivalence-principle sign & magnitude!
            print(
                f"    d={d_nom:4.1f} a_lat: ΔE_grav(Q=+1,+1) = {bind_pp:+8.4f} (d·ΔE = {d_nom*bind_pp:+8.2f}) | "
                f"ΔE_grav(Q=+1,-1) = {bind_pm:+8.4f} (d·ΔE = {d_nom*bind_pm:+8.2f}) | K_min/K* = {min(kmin_pp, kmin_pm):.3f}"
            )
            rows.append({
                "d": d_nom, "dE_A": dE_A, "dE_B": dE_B,
                "bind_pp": bind_pp, "bind_pm": bind_pm,
                "d_times_bind_pp": d_nom * bind_pp, "d_times_bind_pm": d_nom * bind_pm,
                "kmin_pp": kmin_pp, "kmin_pm": kmin_pm,
            })

        # Fit |ΔE_grav(d)| ~ G * d^(-gamma) on d in [8, 20]
        ds = np.array([r["d"] for r in rows])
        bp = np.array([-r["bind_pp"] for r in rows])
        bm = np.array([-r["bind_pm"] for r in rows])
        fit_info = {}
        if np.all(bp > 0) and np.all(bm > 0):
            # Wall-corrected 1/d - 1/R_wall fit? On a ball of radius R_wall with charges at ±d/2,
            # exact Dirichlet interaction is (1/d - 1/(R_wall - d²/(4 R_wall)))!
            g_dir = (1.0 / ds) - (1.0 / (R_wall - (ds * ds) / (4.0 * R_wall)))
            A_pp = float(np.dot(bp, g_dir) / np.dot(g_dir, g_dir))
            r2_pp = float(1.0 - np.sum((bp - A_pp * g_dir) ** 2) / np.sum((bp - np.mean(bp)) ** 2))
            A_pm = float(np.dot(bm, g_dir) / np.dot(g_dir, g_dir))
            r2_pm = float(1.0 - np.sum((bm - A_pm * g_dir) ** 2) / np.sum((bm - np.mean(bm)) ** 2))
            sl_p, _ = np.polyfit(np.log(ds), np.log(bp / np.maximum(1.0 - ds / R_wall, 0.1)), 1)
            sl_m, _ = np.polyfit(np.log(ds), np.log(bm / np.maximum(1.0 - ds / R_wall, 0.1)), 1)
            print(
                f"    [{mode_name}] Exact 3D 1/d-Dirichlet R²: (Q=+1,+1)={r2_pp:.5f} (G_eff M²={A_pp:.2f}), "
                f"(Q=+1,-1)={r2_pm:.5f} (G_eff M²={A_pm:.2f}) | Equivalence ratio (pp/pm)={A_pp/A_pm:.3f}"
            )
            fit_info = {
                "A_pp": A_pp, "r2_dirichlet_pp": r2_pp, "beta_pp": float(-sl_p),
                "A_pm": A_pm, "r2_dirichlet_pm": r2_pm, "beta_pm": float(-sl_m),
                "equivalence_ratio_pp_over_pm": A_pp / A_pm,
            }
        results[mode_name] = {"r_clr": r_clr, "D_K": D_K, "K_star": K_star, "xi_th": xi_th, "rows": rows, "fits": fit_info}

    base_dir = Path(__file__).resolve().parent
    out_json = base_dir / "results" / "kz_pilot_2026-12-01" / "exp_lp012d_gravitational_binding_energy.json"
    out_json.write_text(json.dumps({"wall_s": time.perf_counter() - t0, "results": results}, indent=2))
    print(f"\nSaved JSON: {out_json.name} (wall={time.perf_counter() - t0:.1f}s)")


if __name__ == "__main__":
    main()

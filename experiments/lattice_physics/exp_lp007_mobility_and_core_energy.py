#!/usr/bin/env python3
"""
Soft-Core Ring Mobility Test & Exact 3D Diamond Vortex-Core Energy (R0^6 vs R0^4)
(EXP-LP-007).

Part A — Unpinning Test (Can Soft-Core / Fast-Healing CLR Make a Vortex Ring Glide?):
  In EXP-LP-006 Test B, hard dead-bond melting (K_floor = 1e-12, η_K = 0.8) glued the
  ring to the lattice via Peierls-Nabarro pinning (max |Δz| = 2.5 a_lat, then fission).
  Here we sweep soft vacuum-floor couplings K_floor in {1e-12, 0.05, 0.15, 0.30} with
  fast CLR response (η_K = 2.5) and measure whether a Lorentz-boosted ring (v_0 = 0.5 c_◇)
  in the open γ=0 interior vacuum glides smoothly, remains pinned, or shrinks!

Part B — Exact 3D Diamond Vortex-Core Energy & Frustrated-Bond Count (Alpha Paper Route 2):
  Directly measures the per-hexagon energy ΔE / L_loop, exact number of frustrated bonds
  per pierced hexagon, and Boltzmann/character weight exp(-ΔE_hex) vs R_0(2/π)^6 vs R_0(2/π)^4
  on:
    1. Naturally nucleated, permanently locked 10-hexagon rings from EXP-LP-003 (zero scaffold!)
    2. Clean isolated 14-hexagon CLR ring on L=12
    3. Bare uniform-K (K = K_BKT = 2/π) relaxed single vortex line piercing a single chair hexagon
       (direct static diamond single-vortex core energy benchmark!).

All raw data saved to `results/kz_pilot_2026-12-01/exp_lp007_mobility_and_core_energy.json`
and diagnostic plot saved to `figures/fig8_soft_core_mobility_and_core_energy.png`.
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

from diamond_lattice import build_diamond_lattice, DiamondLattice, min_image_vec
from inertial_clr_engine import (
    bessel_r0_scalar,
    bulk_clr_equilibrium,
    compute_total_energy,
    step_rk4,
    step_rk4_site_gamma,
    trace_vortex_loops,
)
from exp_lp006_living_ring_and_trapped_photon import (
    build_relaxed_single_ring,
    discrete_z_gradient,
    make_open_vacuum_gamma,
)


def run_part_A_soft_core_mobility(lat: DiamondLattice, center: np.ndarray, gamma_vac: np.ndarray) -> dict:
    print("=== Part A: Soft-Core / Fast-CLR Mobility Sweep (L=12, γ=0 Interior, v0 = 0.5 c_◇) ===")
    r_clr = 4.30
    K_eq = bulk_clr_equilibrium(r_clr)
    c_diamond = lat.a_lat * math.sqrt(2.0 * K_eq / 1.0)
    v0 = 0.5 * c_diamond

    # Prepare one clean baseline relaxed ring (at soft floor 0.05 so it starts intact)
    th_base, _, K_base_raw, loops0 = build_relaxed_single_ring(lat, center, R_ring=4.2, r_clr=r_clr)
    grad_z = discrete_z_gradient(th_base, lat)
    dists = np.array([float(np.linalg.norm(min_image_vec(lat.site_pos[i] - center, lat))) for i in range(lat.n_sites)])
    env = np.exp(-((dists / 9.0) ** 4))

    configs = [
        ("hard_floor_1e-12_eta0.8", 1e-12, 0.8),
        ("soft_floor_0.05_eta2.5",  0.05,  2.5),
        ("soft_floor_0.15_eta2.5",  0.15,  2.5),
        ("soft_floor_0.30_eta2.5",  0.30,  2.5),
    ]
    out = {}
    for name, k_floor, eta_K in configs:
        th = th_base.copy()
        om = -v0 * grad_z * env
        K = np.maximum(K_base_raw.copy(), k_floor)
        hist = []
        z0 = None
        for step in range(0, 3001, 100):
            t_val = step * 0.02
            loops, _, _ = trace_vortex_loops(th, lat)
            rings = sorted([lp for lp in loops if lp.is_ring], key=lambda x: -x.length)
            if rings:
                rel_c = min_image_vec(rings[0].centroid - center, lat)
                zc = float(rel_c[2])
                if z0 is None:
                    z0 = zc
                dz = zc - z0
                rlen = rings[0].length
                rarea = rings[0].area_mag
            else:
                dz = float("nan")
                rlen = 0
                rarea = 0.0
            hist.append({"t": t_val, "n_rings": len(rings), "ring_len": rlen, "area": rarea, "dz": dz})
            if step < 3000:
                step_rk4_site_gamma(th, om, K, lat.bond_u, lat.bond_v, 0.02, 100, 1.0, gamma_vac, eta_K, r_clr, K_floor=k_floor)

        valid_dz = [h["dz"] for h in hist if not math.isnan(h["dz"])]
        max_disp = max((abs(x) for x in valid_dz), default=0.0)
        fin = hist[-1]
        print(
            f"  [{name:24s}] max |Δz| = {max_disp:5.2f} a_lat | "
            f"t=60: rings={fin['n_rings']}, len={fin['ring_len']:2d}, |A|={fin['area']:5.1f}, Δz={fin['dz']}"
        )
        out[name] = {
            "K_floor": k_floor, "eta_K": eta_K, "v0": v0, "c_diamond": c_diamond,
            "max_abs_dz": max_disp, "history": hist,
        }
    return out


def measure_ring_core_energy(
    name: str,
    th: np.ndarray,
    K: np.ndarray,
    lat: DiamondLattice,
    K_bulk_ref: float,
    r_clr: float,
) -> dict:
    """Measure exact excitation energy per pierced hexagon & core frustrated-bond statistics."""
    loops, w, div = trace_vortex_loops(th, lat)
    rings = [lp for lp in loops if lp.is_ring]
    pierced = np.nonzero(w)[0]
    n_hex = int(len(pierced))

    dth = (th[lat.bond_v] - th[lat.bond_u] + np.pi) % (2.0 * np.pi) - np.pi
    cos_d = np.cos(dth)

    # 1. Fixed-K_BKT XY excitation energy ΔH_XY(K_BKT) = K_BKT * sum_bonds (1 - cos Δθ)
    K_bkt = 2.0 / math.pi
    R0_bkt = float(bessel_r0_scalar(K_bkt))
    dH_bkt_total = K_bkt * float(np.sum(1.0 - cos_d))

    # 2. Local core-only bonds (unique bonds belonging to pierced chair hexagons)
    core_bonds = np.unique(lat.hex_bonds[pierced].ravel()) if n_hex > 0 else np.array([], dtype=np.int32)
    dH_bkt_core_only = K_bkt * float(np.sum(1.0 - cos_d[core_bonds])) if len(core_bonds) > 0 else 0.0
    bonds_per_hex = len(core_bonds) / n_hex if n_hex > 0 else 0.0
    dead_core_bonds = int(np.sum(K[core_bonds] < 0.05)) if len(core_bonds) > 0 else 0
    dead_per_hex = dead_core_bonds / n_hex if n_hex > 0 else 0.0

    # 3. Actual CLR free-energy / Hamiltonian excess relative to uniform aligned bulk K_bulk_ref:
    #    H_eff = sum_b [ -K_b cos(Δθ_b) ] vs H_bulk = -E * K_bulk_ref
    dH_actual = float(np.sum(K_bulk_ref - K * cos_d))
    #    Full von Mises CLR Lyapunov functional V_CLR = sum_b [ -K_b cos(Δθ_b) + ... ] -> report bond potential excess
    #    Also compute exact von Mises character-expansion bond product over core bonds per hex:
    #    mean(1 - cos Δθ) on core bonds and effective K_BKT energy per pierced hexagon
    e_per_hex_bkt_core = dH_bkt_core_only / n_hex if n_hex > 0 else 0.0
    e_per_hex_bkt_total = dH_bkt_total / n_hex if n_hex > 0 else 0.0
    boltz_core = math.exp(-e_per_hex_bkt_core)
    boltz_total = math.exp(-e_per_hex_bkt_total)

    # Effective exponent n_eff such that R0(2/π)^(n_eff) == exp(-e_per_hex_bkt_core)
    n_eff_core = math.log(max(boltz_core, 1e-300)) / math.log(R0_bkt)
    n_eff_total = math.log(max(boltz_total, 1e-300)) / math.log(R0_bkt)

    # Also evaluate exact uniform-K_BKT relaxed core energy per hex (with K fixed = 2/pi!)
    rec = {
        "name": name,
        "n_rings": len(rings),
        "ring_lengths": sorted([lp.length for lp in rings], reverse=True),
        "n_pierced_hex": n_hex,
        "unique_core_bonds": int(len(core_bonds)),
        "core_bonds_per_hex": bonds_per_hex,
        "dead_core_bonds": dead_core_bonds,
        "dead_bonds_per_hex": dead_per_hex,
        "K_BKT": K_bkt,
        "R0_BKT": R0_bkt,
        "R0_pow4": R0_bkt ** 4,
        "R0_pow6": R0_bkt ** 6,
        "dH_bkt_core_only": dH_bkt_core_only,
        "dH_bkt_total": dH_bkt_total,
        "dH_actual_clr": dH_actual,
        "E_per_hex_bkt_core": e_per_hex_bkt_core,
        "E_per_hex_bkt_total": e_per_hex_bkt_total,
        "exp_minus_E_core": boltz_core,
        "exp_minus_E_total": boltz_total,
        "n_eff_R0_core": n_eff_core,
        "n_eff_R0_total": n_eff_total,
    }
    print(
        f"  [{name:26s}] rings={rec['ring_lengths']} (n_hex={n_hex:2d}) | "
        f"core_bonds/hex={bonds_per_hex:.2f}, dead/hex={dead_per_hex:.2f} | "
        f"ΔE_core/hex(K_BKT)={e_per_hex_bkt_core:.3f} -> R0^{n_eff_core:.2f} | "
        f"ΔE_tot/hex(K_BKT)={e_per_hex_bkt_total:.3f} -> R0^{n_eff_total:.2f}"
    )
    return rec


def run_part_B_core_energy(res_dir: Path, lat12: DiamondLattice, center12: np.ndarray) -> dict:
    print("\n=== Part B: Exact 3D Diamond Vortex-Core Energy (R0^6 vs R0^4 — Alpha Route 2) ===")
    K_bkt = 2.0 / math.pi
    R0_bkt = float(bessel_r0_scalar(K_bkt))
    print(f"  Reference at K_BKT = 2/π = {K_bkt:.6f}: R0 = {R0_bkt:.6f}, -ln(R0) = {-math.log(R0_bkt):.4f}")
    print(f"    Target energies: 4*(-ln R0) = {-4*math.log(R0_bkt):.4f} (R0^4={R0_bkt**4:.4e}) | 6*(-ln R0) = {-6*math.log(R0_bkt):.4f} (R0^6={R0_bkt**6:.4e})\n")

    records = {}
    # 1. Naturally nucleated, permanently locked 10-hexagon rings from EXP-LP-003 (zero scaffold!)
    f003 = np.load(res_dir / "exp_lp003_healed_locked_rings.npz")
    lat10 = build_diamond_lattice(10, a_lat=1.0)
    K_eq_435 = bulk_clr_equilibrium(4.35)
    records["exp003_natural_10hex_rings"] = measure_ring_core_energy(
        "exp003_natural_10hex_rings", f003["theta"], f003["K"], lat10, K_eq_435, 4.35
    )

    # 2. Clean isolated 14-hexagon CLR ring on L=12 (zero bulk scars!)
    th12, _, K12, _ = build_relaxed_single_ring(lat12, center12, R_ring=4.2, r_clr=4.30)
    K_eq_430 = bulk_clr_equilibrium(4.30)
    records["L12_clean_clr_14hex_ring"] = measure_ring_core_energy(
        "L12_clean_clr_14hex_ring", th12, K12, lat12, K_eq_430, 4.30
    )

    # 3. Direct bare XY (uniform K = K_BKT = 2/π) static single-hexagon core energy benchmark:
    #    Relax a straight torus-wrapping vortex line along [111] (piercing 1 chair hexagon per layer!)
    #    so it CANNOT shrink (topologically pinned by periodic boundary!), and relax strictly
    #    under uniform K = 2/π Kuramoto gradient flow to exact energy minimum!
    lat8 = build_diamond_lattice(8, a_lat=1.0)
    # A pair of opposite straight vortex lines along [111] separated by half box (exact zero net winding on T^3!)
    # Wait: even cleaner — measure a straight [111] vortex-antivortex dipole pair at separation d_sep = 4 vs 8
    # to isolate exact core energy per hexagon from the 2D logarithmic far-field!
    e_axis = np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0)
    u_perp = np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0)
    v_perp = np.cross(e_axis, u_perp)
    ctr8 = np.mean(lat8.site_pos, axis=0)
    th_pair = np.zeros(lat8.n_sites, dtype=np.float64)
    sep_half = 4.5
    for i in range(lat8.n_sites):
        d = min_image_vec(lat8.site_pos[i] - ctr8, lat8)
        x = float(np.dot(d, u_perp))
        y = float(np.dot(d, v_perp))
        th_pair[i] = math.atan2(y, x - sep_half) - math.atan2(y, x + sep_half)
    om_p = np.zeros(lat8.n_sites, dtype=np.float64)
    K_u = np.full(lat8.n_bonds, K_bkt, dtype=np.float64)
    # Relax gently under uniform K_BKT damped flow (short enough that dipole stays separated, long enough to relax core!)
    step_rk4(th_pair, om_p, K_u, lat8.bond_u, lat8.bond_v, 0.02, 200, 1.0, 2.0, 0.0, 4.30, K_floor=1e-12)
    records["L8_bare_Kbkt_111_vortex_pair"] = measure_ring_core_energy(
        "L8_bare_Kbkt_111_vortex_pair", th_pair, K_u, lat8, K_bkt, 4.30
    )

    # 4. Exact single-plaquette (6-bond) isolated 2π twist energy at K = 2/π:
    #    6 bonds each carrying Δθ = 2π/6 = π/3 -> cos(π/3) = 1/2 -> 1 - cos = 1/2 per bond!
    #    So an exact uniform-twist chair hexagon has ΔE_6hex = 6 * (1/2) * K_BKT = 3 * (2/π) = 6/π = 1.9099!
    #    Compare with 4-bond square plaquette (Δθ = π/2): 4 * 1 * K_BKT = 8/π = 2.5465!
    e_analytic_hex = 6.0 * (1.0 - math.cos(2.0 * math.pi / 6.0)) * K_bkt  # = 6/π = 1.9099
    n_eff_analytic_hex = e_analytic_hex / (-math.log(R0_bkt))
    print(
        f"\n  [Analytic chair-hexagon 6-bond uniform twist @ K=2/π]: "
        f"ΔE = 6*(1 - cos(π/3))*(2/π) = 6/π = {e_analytic_hex:.4f} -> exp(-ΔE) = R0^{n_eff_analytic_hex:.2f}"
    )
    records["analytic_chair_hexagon_twist"] = {
        "dE_exact_6_over_pi": e_analytic_hex,
        "exp_minus_dE": math.exp(-e_analytic_hex),
        "n_eff_R0": n_eff_analytic_hex,
    }
    return records


def make_figure(partA: dict, partB: dict, fig_dir: Path) -> str:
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
        "font.size": 9.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.0), dpi=160)
    styles = [
        ("hard_floor_1e-12_eta0.8", "#ff7b72", "--", "Hard floor 1e-12, η_K=0.8"),
        ("soft_floor_0.05_eta2.5",  "#f0883e", "-",  "Soft floor 0.05, η_K=2.5"),
        ("soft_floor_0.15_eta2.5",  "#58a6ff", "-",  "Soft floor 0.15, η_K=2.5"),
        ("soft_floor_0.30_eta2.5",  "#3fb950", "-",  "Soft floor 0.30, η_K=2.5"),
    ]
    for key, col, ls, lab in styles:
        h = partA[key]["history"]
        ax1.plot([x["t"] for x in h], [x["ring_len"] for x in h], color=col, ls=ls, lw=2.2,
                 label=f"{lab} (max|Δz|={partA[key]['max_abs_dz']:.1f})")
    ax1.set_xlabel("Time $t$")
    ax1.set_ylabel("Closed vortex-ring length (hexagons)")
    ax1.set_title(r"Part A: Soft-Core Mobility & Stability ($v_0 = 0.5 c_\diamond$, $\gamma=0$)", fontweight="bold")
    ax1.grid(True, alpha=0.4); ax1.legend(loc="upper right", fontsize=8.0)

    # Panel 2: Core energy per pierced hexagon vs R0^4 and R0^6 targets
    K_bkt = 2.0 / math.pi
    R0_bkt = float(bessel_r0_scalar(K_bkt))
    labels = ["EXP-003\nNatural 10-hex\n(core / total)", "L=12 Clean\n14-hex CLR\n(core / total)", "L=8 Bare K_BKT\n[111] Pair\n(core / total)", "Analytic\n6-bond twist\n(6/π)"]
    core_vals = [
        partB["exp003_natural_10hex_rings"]["E_per_hex_bkt_core"],
        partB["L12_clean_clr_14hex_ring"]["E_per_hex_bkt_core"],
        partB["L8_bare_Kbkt_111_vortex_pair"]["E_per_hex_bkt_core"],
        partB["analytic_chair_hexagon_twist"]["dE_exact_6_over_pi"],
    ]
    tot_vals = [
        partB["exp003_natural_10hex_rings"]["E_per_hex_bkt_total"],
        partB["L12_clean_clr_14hex_ring"]["E_per_hex_bkt_total"],
        partB["L8_bare_Kbkt_111_vortex_pair"]["E_per_hex_bkt_total"],
        partB["analytic_chair_hexagon_twist"]["dE_exact_6_over_pi"],
    ]
    x = np.arange(len(labels))
    w = 0.34
    ax2.axhline(-4 * math.log(R0_bkt), color="#3fb950", ls="--", lw=1.8, label=rf"$-\ln(R_0^4) = {-4*math.log(R0_bkt):.2f}$ (core-touched $z=4$)")
    ax2.axhline(-6 * math.log(R0_bkt), color="#d2a8ff", ls=":", lw=1.8, label=rf"$-\ln(R_0^6) = {-6*math.log(R0_bkt):.2f}$ (hexagon perimeter $6$)")
    ax2.bar(x - w / 2, core_vals, w, color="#58a6ff", label="Core-bonds ΔE/hex (@ K_BKT)")
    ax2.bar(x + w / 2, tot_vals, w, color="#f0883e", label="Total lattice ΔE/hex (@ K_BKT)")
    ax2.set_xticks(x); ax2.set_xticklabels(labels, fontsize=8.5)
    ax2.set_ylabel(r"Excitation energy per pierced hexagon $\Delta E / L_{\mathrm{hex}}$")
    ax2.set_title(r"Part B: 3D Diamond Core Energy vs $R_0^4$ & $R_0^6$ ($\alpha$ Route 2)", fontweight="bold")
    ax2.grid(True, axis="y", alpha=0.4); ax2.legend(loc="upper right", fontsize=7.8)

    fig.tight_layout()
    p = fig_dir / "fig8_soft_core_mobility_and_core_energy.png"
    fig.savefig(p)
    plt.close(fig)
    return str(p)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    t0 = time.perf_counter()
    lat12 = build_diamond_lattice(L=12, a_lat=1.0)
    center12 = np.mean(lat12.site_pos, axis=0)
    gamma_vac, _ = make_open_vacuum_gamma(lat12, center12)

    partA = run_part_A_soft_core_mobility(lat12, center12, gamma_vac)
    partB = run_part_B_core_energy(res_dir, lat12, center12)

    out_json = res_dir / "exp_lp007_mobility_and_core_energy.json"
    out_json.write_text(json.dumps({"wall_s": time.perf_counter() - t0, "partA_soft_core_mobility": partA, "partB_core_energy": partB}, indent=2))
    fig_p = make_figure(partA, partB, fig_dir)
    print(f"\nEXP-LP-007 finished in {time.perf_counter() - t0:.1f}s! JSON: {out_json}\nFigure: {fig_p}")


if __name__ == "__main__":
    main()

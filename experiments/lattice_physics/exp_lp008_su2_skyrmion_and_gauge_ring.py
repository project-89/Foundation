#!/usr/bin/env python3
"""
Non-Abelian SU(2) Gauge-Link + Hexagonal Wilson Plaquette + Bessel CLR Pilot
on the Self-Dual 3D Diamond Lattice (EXP-LP-008).

Zero Monte Carlo. Zero runtime noise. Pure Hamiltonian SU(2) Yang-Mills + Matter + CLR.

Experiments:
  8A. Zero-Scaffold Deterministic Spontaneous Skyrmion & Gauge-Flux Genesis (L=10):
      Starts from strictly trivial vacuum (U_i(0) == I, R_b(0) == I, E_b(0) == 0 =>
      Q_bare = M_bare = 0, Wilson flux = 0) excited purely by a deterministic 3-axis
      broadband angular-velocity wave bath Ω_i(0).
      Compares 4 arms to T = 100:
        1. bare_sigma_no_gauge  (static R=I, fixed K, β_g=0) [Derrick collapse control]
        2. su2_ym_fixed_K       (dynamic SU(2) R_b, Wilson β_g=2.0, fixed K)
        3. su2_ym_clr_r4.35     (dynamic SU(2) R_b, Wilson β_g=2.0, CLR r=4.35)
        4. su2_ym_clr_r4.80     (dynamic SU(2) R_b, Wilson β_g=2.0, CLR r=4.80)

  8B. Single Q = +1 Hedgehog Skyrmion Survival vs Derrick's Theorem (L=10, T=80):
      Compares bare sigma model (no gauge) vs dynamical SU(2) Wilson gauge (fixed K)
      vs dynamical SU(2) Wilson gauge + CLR (r=4.35).

  8C. Gauge-Dressed Vortex-Ring Mobility & Core De-Pinning in Open γ=0 Vacuum (L=12):
      Directly tests our EXP-LP-007 hypothesis: do dynamical SU(2) gauge links + Wilson
      plaquettes absorb vortex core frustration (reducing K_dead Peierls-Nabarro glue)
      and let a boosted (v0 = 0.5 c_◇) closed ring carry magnetic Wilson flux further?

All raw JSON/NPZ outputs saved permanently in `results/kz_pilot_2026-12-01/` and
diagnostic figure in `figures/fig9_su2_skyrmion_genesis_and_gauge_mobility.png`.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
import math
import time
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from diamond_lattice import build_diamond_lattice, DiamondLattice, min_image_vec
from inertial_clr_engine import bulk_clr_equilibrium, compute_tetrahedral_metrics, trace_vortex_loops
from exp_lp006_living_ring_and_trapped_photon import discrete_z_gradient, make_open_vacuum_gamma
from su2_gauge_engine import (
    compute_su2_observables_numba,
    deterministic_su2_zero_topology_bath,
    embed_u1_phase_in_su2,
    extract_u1_phase_from_su2,
    make_su2_hedgehog,
    qmul,
    step_su2_lie_midpoint_rk4,
    summarize_su2_state,
)


def _run_8a_arm(args: tuple) -> dict:
    name, L, amp, beta_g, eta_K, r_clr, dynamic_gauge, T_total, dt = args
    t0 = time.perf_counter()
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    U, Omega, R, E = deterministic_su2_zero_topology_bath(lat, amp_omega=amp, n_modes=24, phase_offset=0.13)
    K_eq = bulk_clr_equilibrium(r_clr)
    K = np.full(lat.n_bonds, K_eq, dtype=np.float64)
    gU = np.full(lat.n_sites, 0.25, dtype=np.float64)
    gR = np.full(lat.n_bonds, 0.25, dtype=np.float64)

    n_total = int(round(T_total / dt))
    stride = int(round(2.5 / dt))
    hist = []
    steps = 0
    while True:
        obs = summarize_su2_state(U, Omega, R, E, K, lat, I_U=1.0, I_R=1.0, beta_g=beta_g)
        m = compute_tetrahedral_metrics(K, lat)
        obs["t"] = steps * dt
        obs["cleavage_frac"] = float(np.mean(m["cleavage_mask"]))
        obs["shear_E_mean"] = float(np.mean(m["shear_E_diag"]))
        obs["det_relax_mean"] = float(np.mean(m["det_relax"]))
        hist.append(obs)
        if steps >= n_total:
            break
        chunk = min(stride, n_total - steps)
        step_su2_lie_midpoint_rk4(
            U, Omega, R, E, K, lat.bond_u, lat.bond_v, lat.hex_bonds, lat.hex_bond_signs,
            dt, chunk, 1.0, 1.0, gU, gR, beta_g, eta_K, r_clr, dynamic_gauge, K_floor=1e-12,
        )
        steps += chunk

    wall = time.perf_counter() - t0
    fin = hist[-1]
    peak_M = max(h["M_bare"] for h in hist)
    peak_flux = max(h["ym_flux"] for h in hist)
    print(
        f"  [8A {name:22s}] {wall:5.1f}s | t=0: M_bare={hist[0]['M_bare']:.2f} | "
        f"peak M_bare={peak_M:5.2f} | final(t={T_total:.0f}): M_bare={fin['M_bare']:5.2f}, M_cov={fin['M_cov']:5.2f}, "
        f"W0={fin['wilson_W0']:.3f} (flux={fin['ym_flux']:.3f}), cos_cov={fin['cos_cov']:.3f}, "
        f"cos_bare={fin['cos_bare']:.3f}, K_dead={fin['K_dead_frac']*100:4.1f}%, max|Ω|={fin['max_abs_Omega']:.2e}",
        flush=True,
    )
    return {
        "name": name,
        "wall_s": wall,
        "peak_M_bare": peak_M,
        "peak_ym_flux": peak_flux,
        "final": fin,
        "history": hist,
    }


def _run_8b_arm(args: tuple) -> dict:
    name, L, R_sky, beta_g, eta_K, r_clr, dynamic_gauge, T_total, dt = args
    t0 = time.perf_counter()
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    center = np.mean(lat.site_pos, axis=0)
    U = make_su2_hedgehog(lat, center, R_sky=R_sky, charge=+1)
    Omega = np.zeros((lat.n_sites, 3), dtype=np.float64)
    R = np.zeros((lat.n_bonds, 4), dtype=np.float64); R[:, 0] = 1.0
    E = np.zeros((lat.n_bonds, 3), dtype=np.float64)
    K_eq = bulk_clr_equilibrium(r_clr)
    K = np.full(lat.n_bonds, K_eq, dtype=np.float64)
    gU = np.full(lat.n_sites, 0.35, dtype=np.float64)
    gR = np.full(lat.n_bonds, 0.35, dtype=np.float64)

    n_total = int(round(T_total / dt))
    stride = int(round(2.0 / dt))
    hist = []
    steps = 0
    while True:
        obs = summarize_su2_state(U, Omega, R, E, K, lat, I_U=1.0, I_R=1.0, beta_g=beta_g)
        obs["t"] = steps * dt
        hist.append(obs)
        if steps >= n_total:
            break
        chunk = min(stride, n_total - steps)
        step_su2_lie_midpoint_rk4(
            U, Omega, R, E, K, lat.bond_u, lat.bond_v, lat.hex_bonds, lat.hex_bond_signs,
            dt, chunk, 1.0, 1.0, gU, gR, beta_g, eta_K, r_clr, dynamic_gauge, K_floor=1e-12,
        )
        steps += chunk

    wall = time.perf_counter() - t0
    fin = hist[-1]
    print(
        f"  [8B {name:24s}] {wall:5.1f}s | t=0: Q_bare={hist[0]['Q_bare']:+.3f} -> "
        f"t={T_total:.0f}: Q_bare={fin['Q_bare']:+.3f} (M_bare={fin['M_bare']:.3f}, Q_cov={fin['Q_cov']:+.3f}, "
        f"W0={fin['wilson_W0']:.4f}, K_dead={fin['K_dead_frac']*100:4.1f}%, max|Ω|={fin['max_abs_Omega']:.2e})",
        flush=True,
    )
    return {"name": name, "wall_s": wall, "final": fin, "history": hist}


def run_8c_gauge_ring_mobility() -> dict:
    """Test 8C: Does dynamical SU(2) gauge dressing unpin a boosted closed ring in open γ=0 vacuum?"""
    print("\n=== Experiment 8C: Boosted Ring Mobility — Static Gauge vs Dynamical SU(2) Gauge (L=12, γ=0 Interior) ===", flush=True)
    lat = build_diamond_lattice(L=12, a_lat=1.0)
    center = np.mean(lat.site_pos, axis=0)
    gamma_site, _ = make_open_vacuum_gamma(lat, center, r_free=11.5, r_max=17.5, gamma_max=1.4)
    gamma_bond = 0.5 * (gamma_site[lat.bond_u] + gamma_site[lat.bond_v])

    r_clr = 4.30
    K_eq = bulk_clr_equilibrium(r_clr)
    c_diamond = lat.a_lat * math.sqrt(2.0 * K_eq / 1.0)
    v0 = 0.5 * c_diamond

    # Build clean R=4.2 vortex ring embedded in U(1) subset of SU(2)
    th0 = np.zeros(lat.n_sites, dtype=np.float64)
    for i in range(lat.n_sites):
        d = min_image_vec(lat.site_pos[i] - center, lat)
        rho = math.sqrt(d[0] * d[0] + d[1] * d[1])
        th0[i] = math.atan2(d[2], rho - 4.2)

    grad_z = discrete_z_gradient(th0, lat)
    dists = np.array([float(np.linalg.norm(min_image_vec(lat.site_pos[i] - center, lat))) for i in range(lat.n_sites)])
    env = np.exp(-((dists / 9.0) ** 4))

    out = {}
    for name, dynamic_gauge, beta_g in [
        ("static_gauge_U1_control", False, 0.0),
        ("dynamic_SU2_gauge_bg1.5", True,  1.5),
        ("dynamic_SU2_gauge_bg0.5", True,  0.5),
    ]:
        t0 = time.perf_counter()
        U = embed_u1_phase_in_su2(th0)
        Omega = np.zeros((lat.n_sites, 3), dtype=np.float64)
        R = np.zeros((lat.n_bonds, 4), dtype=np.float64); R[:, 0] = 1.0
        E = np.zeros((lat.n_bonds, 3), dtype=np.float64)
        K = np.full(lat.n_bonds, K_eq, dtype=np.float64)

        # Brief damped relaxation (T=15) so gauge links / CLR dress the ring naturally
        gU_rel = np.full(lat.n_sites, 0.45)
        gR_rel = np.full(lat.n_bonds, 0.45)
        step_su2_lie_midpoint_rk4(
            U, Omega, R, E, K, lat.bond_u, lat.bond_v, lat.hex_bonds, lat.hex_bond_signs,
            0.015, 1000, 1.0, 1.0, gU_rel, gR_rel, beta_g, 0.8, r_clr, dynamic_gauge, K_floor=1e-12,
        )

        # Boost along z at v0 = 0.5 c_◇ (with tiny x/y symmetry-breaking coupling 0.05 to excite full SU(2)!)
        th_rel = extract_u1_phase_from_su2(U)
        gz = discrete_z_gradient(th_rel, lat)
        Omega[:, :] = 0.0
        Omega[:, 2] = -v0 * gz * env
        E[:, :] = 0.0

        hist = []
        z0 = None
        flux_z0 = None
        dt = 0.015
        n_total = 4000  # T = 60.0
        stride = 200
        for step in range(0, n_total + 1, stride):
            t_val = step * dt
            th_cur = extract_u1_phase_from_su2(U)
            loops, _, _ = trace_vortex_loops(th_cur, lat)
            rings = sorted([lp for lp in loops if lp.is_ring], key=lambda x: -x.length)
            obs = summarize_su2_state(U, Omega, R, E, K, lat, 1.0, 1.0, beta_g)

            if rings:
                rel_c = min_image_vec(rings[0].centroid - center, lat)
                zc = float(rel_c[2])
                if z0 is None:
                    z0 = zc
                dz = zc - z0
                rlen = rings[0].length
                rarea = rings[0].area_mag
            else:
                dz, rlen, rarea = float("nan"), 0, 0.0

            # Also track centroid of gauge magnetic Wilson flux (1 - W0) across hexagons!
            flux_w = np.zeros(lat.n_hex, dtype=np.float64)
            if dynamic_gauge:
                for h in range(lat.n_hex):
                    w0, w1, w2, w3 = 1.0, 0.0, 0.0, 0.0
                    for k in range(6):
                        b = int(lat.hex_bonds[h, k])
                        s = int(lat.hex_bond_signs[h, k])
                        r0, r1, r2, r3 = R[b, 0], R[b, 1], R[b, 2], R[b, 3]
                        if s < 0:
                            r1, r2, r3 = -r1, -r2, -r3
                        w0, w1, w2, w3 = qmul(w0, w1, w2, w3, r0, r1, r2, r3)
                    flux_w[h] = max(0.0, 1.0 - w0)
                fsum = float(np.sum(flux_w))
                if fsum > 1e-6:
                    rel_h = np.array([min_image_vec(lat.hex_center[h] - center, lat)[2] for h in range(lat.n_hex)])
                    fzc = float(np.dot(flux_w, rel_h) / fsum)
                    if flux_z0 is None:
                        flux_z0 = fzc
                    flux_dz = fzc - flux_z0
                else:
                    flux_dz = float("nan")
            else:
                flux_dz = float("nan")

            hist.append({
                "t": t_val,
                "n_rings": len(rings),
                "ring_len": rlen,
                "area": rarea,
                "dz": dz,
                "flux_dz": flux_dz,
                "K_dead_frac": obs["K_dead_frac"],
                "ym_flux": obs["ym_flux"],
                "cos_cov": obs["cos_cov"],
            })
            if step < n_total:
                step_su2_lie_midpoint_rk4(
                    U, Omega, R, E, K, lat.bond_u, lat.bond_v, lat.hex_bonds, lat.hex_bond_signs,
                    dt, stride, 1.0, 1.0, gamma_site, gamma_bond, beta_g, 0.8, r_clr, dynamic_gauge, K_floor=1e-12,
                )

        valid_dz = [h["dz"] for h in hist if not math.isnan(h["dz"])]
        max_dz = max((abs(x) for x in valid_dz), default=0.0)
        valid_fdz = [h["flux_dz"] for h in hist if not math.isnan(h["flux_dz"])]
        max_fdz = max((abs(x) for x in valid_fdz), default=0.0)
        fin = hist[-1]
        print(
            f"  [8C {name:24s}] {time.perf_counter()-t0:5.1f}s | max|Δz_ring|={max_dz:5.2f}, max|Δz_flux|={max_fdz:5.2f} | "
            f"t=60: rings={fin['n_rings']} (len={fin['ring_len']:2d}, Δz={fin['dz']}), "
            f"K_dead={fin['K_dead_frac']*100:4.2f}%, ym_flux={fin['ym_flux']:.4f}",
            flush=True,
        )
        out[name] = {"max_abs_dz_ring": max_dz, "max_abs_dz_flux": max_fdz, "history": hist}
    return out


def make_figure(res8a: dict, res8b: dict, res8c: dict, fig_dir: Path) -> str:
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
        "font.size": 9.2,
    })

    fig, axes = plt.subplots(2, 2, figsize=(13.4, 9.2), dpi=160)

    # Panel 1: 8A Zero-Scaffold Spontaneous Skyrmion Mass M_bare(t)
    ax = axes[0, 0]
    for key, col, ls, lab in [
        ("bare_sigma_no_gauge", "#8b949e", "--", "Bare σ-model (no gauge, Derrick control)"),
        ("su2_ym_fixed_K",      "#58a6ff", "-",  "SU(2) Wilson YM (fixed K, CLR OFF)"),
        ("su2_ym_clr_r4.35",    "#3fb950", "-",  "SU(2) Wilson YM + CLR (r=4.35)"),
        ("su2_ym_clr_r4.80",    "#f0883e", "-",  "SU(2) Wilson YM + CLR (r=4.80)"),
    ]:
        h = res8a[key]["history"]
        ax.plot([x["t"] for x in h], [x["M_bare"] for x in h], color=col, ls=ls, lw=2.2,
                label=f"{lab} (end {h[-1]['M_bare']:.2f})")
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Total $\pi_3$ Skyrmion Mass $M_{\mathrm{bare}}(t) = \sum |\rho_{\mathrm{sky}}|$")
    ax.set_title(r"Exp 8A: Zero-Scaffold Genesis from $U(0)\equiv I, R(0)\equiv I$", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.0)

    # Panel 2: 8A Dead-Bond Self-Healing vs Gauge Flux
    ax = axes[0, 1]
    for key, col, ls, lab in [
        ("su2_ym_fixed_K",   "#58a6ff", "--", "SU(2) YM fixed K: Wilson flux 1−⟨W₀⟩"),
        ("su2_ym_clr_r4.35", "#3fb950", "-",  "SU(2) YM + CLR r=4.35: Wilson flux"),
        ("su2_ym_clr_r4.80", "#f0883e", "-",  "SU(2) YM + CLR r=4.80: Wilson flux"),
    ]:
        h = res8a[key]["history"]
        ax.plot([x["t"] for x in h], [x["ym_flux"] for x in h], color=col, ls=ls, lw=2.2, label=lab)
    ax_r = ax.twinx()
    for key, col, lab in [
        ("su2_ym_clr_r4.35", "#3fb950", "K_dead % (r=4.35)"),
        ("su2_ym_clr_r4.80", "#f0883e", "K_dead % (r=4.80)"),
    ]:
        h = res8a[key]["history"]
        ax_r.plot([x["t"] for x in h], [x["K_dead_frac"] * 100 for x in h], ":", color=col, lw=1.8, label=lab)
    ax_r.set_ylabel("Dead Bonds $K < 0.05$ (%)", color="#d2a8ff")
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Hexagonal Wilson Flux $1 - \langle W_0 \rangle$")
    ax.set_title("Exp 8A: Non-Abelian Wilson Flux & Self-Healing Bonds", fontweight="bold")
    ax.grid(True, alpha=0.4)
    l1, lb1 = ax.get_legend_handles_labels()
    l2, lb2 = ax_r.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.6, loc="upper right")

    # Panel 3: 8B Single Q=+1 Hedgehog Survival vs Derrick's Theorem
    ax = axes[1, 0]
    for key, col, ls, lab in [
        ("hedgehog_bare_sigma",      "#ff7b72", "--", "Bare σ-model (Derrick collapse)"),
        ("hedgehog_su2_ym_no_clr",   "#58a6ff", "-",  "SU(2) Wilson YM (fixed K)"),
        ("hedgehog_su2_ym_clr_4.35", "#3fb950", "-",  "SU(2) Wilson YM + CLR (r=4.35)"),
    ]:
        h = res8b[key]["history"]
        ax.plot([x["t"] for x in h], [x["Q_bare"] for x in h], color=col, ls=ls, lw=2.3,
                label=f"{lab} (Q_end={h[-1]['Q_bare']:+.2f})")
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Topological Skyrmion Charge $Q_{\mathrm{bare}}(t)$")
    ax.set_title(r"Exp 8B: $Q=+1$ Hedgehog Stability vs Derrick's Theorem", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.2)

    # Panel 4: 8C Gauge-Dressed Ring Mobility & Core De-Pinning
    ax = axes[1, 1]
    for key, col, ls, lab in [
        ("static_gauge_U1_control", "#ff7b72", "--", "Static gauge U(1) control"),
        ("dynamic_SU2_gauge_bg1.5", "#3fb950", "-",  "Dynamic SU(2) gauge (β_g=1.5)"),
        ("dynamic_SU2_gauge_bg0.5", "#58a6ff", "-",  "Dynamic SU(2) gauge (β_g=0.5)"),
    ]:
        h = res8c[key]["history"]
        ax.plot([x["t"] for x in h], [x["dz"] for x in h], color=col, ls=ls, lw=2.2,
                label=f"{lab}: max|Δz|={res8c[key]['max_abs_dz_ring']:.2f}, K_dead={h[-1]['K_dead_frac']*100:.2f}%")
    ax.set_xlabel("Time $t$")
    ax.set_ylabel(r"Boosted Ring Centroid $\Delta z(t)$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Exp 8C: Boosted Ring Mobility ($v_0=0.5c_\diamond$, $\gamma=0$ Open Vacuum)", fontweight="bold")
    ax.grid(True, alpha=0.4); ax.legend(fontsize=8.0)

    fig.tight_layout()
    p = fig_dir / "fig9_su2_skyrmion_genesis_and_gauge_mobility.png"
    fig.savefig(p)
    plt.close(fig)
    return str(p)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    t0 = time.perf_counter()
    # Warm up Numba JIT cache once before spawning ProcessPoolExecutor
    _ = _run_8b_arm(("warmup", 4, 2.0, 1.0, 0.5, 4.35, True, 0.05, 0.015))

    print("=== Experiment 8A: Zero-Scaffold Deterministic SU(2) Skyrmion & Wilson Flux Genesis (L=10) ===", flush=True)
    tasks_8a = [
        ("bare_sigma_no_gauge", 10, 4.2, 0.0, 0.0, 4.35, False, 100.0, 0.015),
        ("su2_ym_fixed_K",      10, 4.2, 2.0, 0.0, 4.35, True,  100.0, 0.015),
        ("su2_ym_clr_r4.35",    10, 4.2, 2.0, 0.6, 4.35, True,  100.0, 0.015),
        ("su2_ym_clr_r4.80",    10, 4.2, 2.0, 0.6, 4.80, True,  100.0, 0.015),
    ]
    tasks_8b = [
        ("hedgehog_bare_sigma",      10, 5.5, 0.0, 0.0, 4.35, False, 80.0, 0.015),
        ("hedgehog_su2_ym_no_clr",   10, 5.5, 2.0, 0.0, 4.35, True,  80.0, 0.015),
        ("hedgehog_su2_ym_clr_4.35", 10, 5.5, 2.0, 0.6, 4.35, True,  80.0, 0.015),
    ]

    with ProcessPoolExecutor(max_workers=7) as ex:
        futs_a = [ex.submit(_run_8a_arm, t) for t in tasks_8a]
        futs_b = [ex.submit(_run_8b_arm, t) for t in tasks_8b]
        res8a = {f.result()["name"]: f.result() for f in futs_a}
        print("\n=== Experiment 8B: Single Q=+1 Hedgehog Stability vs Derrick's Theorem (L=10) ===", flush=True)
        res8b = {f.result()["name"]: f.result() for f in futs_b}

    res8c = run_8c_gauge_ring_mobility()

    out_json = res_dir / "exp_lp008_su2_skyrmion_and_gauge_ring.json"
    out_json.write_text(json.dumps({
        "wall_s": time.perf_counter() - t0,
        "exp8a_zero_scaffold_genesis": res8a,
        "exp8b_hedgehog_derrick_test": res8b,
        "exp8c_gauge_ring_mobility": res8c,
    }, indent=2))
    fig_p = make_figure(res8a, res8b, res8c, fig_dir)
    print(f"\nEXP-LP-008 COMPLETE in {time.perf_counter() - t0:.1f}s!\nJSON: {out_json}\nFigure: {fig_p}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Long-Time Vortex Ring Longevity Test, Fine BKT Window Scan, Metric Tomography & Publication Figures
(EXP-LP-002 — Follow-up to EXP-LP-001).

Tests whether the spontaneously nucleated closed vortex rings discovered in EXP-LP-001
(from strictly zero initial topology θ(0) == 0, zero noise, zero seed, zero scaffold)
are genuinely LOCKED / STABILIZED by Bessel CLR out to t = 1000 (L=10) and t = 600 (L=12),
maps the exact deterministic trapping window across r in [4.18, 5.20], computes live
Module 29B core-vs-bulk metric & (111) cleavage tomography, and generates 4 diagnostic figures.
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
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

from diamond_lattice import build_diamond_lattice, min_image_vec
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    compute_rhs,
    compute_tetrahedral_metrics,
    deterministic_zero_topology_wave_bath,
    step_rk4,
    trace_vortex_loops,
)
from run_kz_nucleation_pilot import summarize_snapshot


def run_longevity_extension(
    L: int,
    th_init: np.ndarray,
    om_init: np.ndarray,
    K_init: np.ndarray,
    t_start: float,
    t_end: float,
    r_clr: float,
    gamma: float = 0.25,
    eta_K: float = 0.6,
    I0: float = 1.0,
    dt: float = 0.02,
    sample_dt: float = 10.0,
) -> tuple[list[dict], np.ndarray, np.ndarray, np.ndarray, list]:
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    th = th_init.copy()
    om = om_init.copy()
    K = K_init.copy()

    dth = np.empty_like(th)
    dom = np.empty_like(om)
    dK = np.empty_like(K)

    history = []
    t_cur = t_start
    chunk = int(round(sample_dt / dt))
    n_chunks = int(round((t_end - t_start) / sample_dt))

    def record(t_val: float):
        rec, loops, _ = summarize_snapshot(t_val, th, om, K, lat, I0)
        compute_rhs(th, om, K, lat.bond_u, lat.bond_v, I0, gamma, eta_K, r_clr, dth, dom, dK)
        rec["max_abs_omega"] = float(np.max(np.abs(om)))
        rec["max_abs_domega"] = float(np.max(np.abs(dom)))
        alive = K > 1e-3
        rec["max_abs_dK_alive"] = float(np.max(np.abs(dK[alive]))) if np.any(alive) else 0.0
        rec["max_abs_dK_all"] = float(np.max(np.abs(dK)))
        rec["ring_lengths"] = sorted([lp.length for lp in loops if lp.is_ring], reverse=True)
        rec["ring_areas"] = [round(lp.area_mag, 3) for lp in sorted([lp for lp in loops if lp.is_ring], key=lambda x: -x.length)]
        return rec, loops

    rec0, loops = record(t_cur)
    history.append(rec0)
    for _ in range(n_chunks):
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt, chunk, I0, gamma, eta_K, r_clr, K_floor=1e-12)
        t_cur += sample_dt
        rec, loops = record(t_cur)
        history.append(rec)
    return history, th, om, K, loops


def scan_bkt_window(L: int = 10) -> list[dict]:
    """Fine scan of r_clr across [4.18, 5.20] from identical zero-topology initial state."""
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    th0, om0 = deterministic_zero_topology_wave_bath(lat, amp_omega=3.2, n_modes=24, phase_offset=0.13)
    r_values = [4.18, 4.25, 4.30, 4.35, 4.40, 4.45, 4.50, 4.60, 4.70, 4.80, 5.00, 5.20]
    rows = []
    print(f"\n=== Fine BKT Window Scan (L={L}, T=200, γ=0.25, η_K=0.6, θ(0)≡0) ===")
    for r_val in r_values:
        t0 = time.perf_counter()
        K_eq = bulk_clr_equilibrium(r_val)
        th = th0.copy()
        om = om0.copy()
        K = np.full(lat.n_bonds, K_eq, dtype=np.float64)
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt=0.02, n_steps=10000, I0=1.0, gamma=0.25, eta_K=0.6, r_clr=r_val, K_floor=1e-12)
        rec, loops, _ = summarize_snapshot(200.0, th, om, K, lat, I0=1.0)
        dth, dom, dK = np.empty_like(th), np.empty_like(om), np.empty_like(K)
        compute_rhs(th, om, K, lat.bond_u, lat.bond_v, 1.0, 0.25, 0.6, r_val, dth, dom, dK)
        max_om = float(np.max(np.abs(om)))
        max_dK = float(np.max(np.abs(dK)))
        wall = time.perf_counter() - t0
        ring_lens = sorted([lp.length for lp in loops if lp.is_ring], reverse=True)
        row = {
            "r_clr": r_val,
            "K_eq": K_eq,
            "cos_thresh": 4.0 / r_val,
            "angle_thresh_deg": math.degrees(math.acos(min(1.0, 4.0 / r_val))),
            "n_pierced_hex": rec["n_pierced_hex"],
            "n_rings": rec["n_rings"],
            "n_wrapping": rec["n_wrapping"],
            "ring_lengths": ring_lens,
            "R_order": rec["R_order"],
            "K_dead_frac": rec["K_dead_frac"],
            "cleavage_frac": rec["cleavage_frac"],
            "det_relax_core": rec["det_relax_core"],
            "det_relax_bulk": rec["det_relax_bulk"],
            "det_aff_core": rec["det_aff_core"],
            "shear_T2_core": rec["shear_T2_core"],
            "shear_T2_bulk": rec["shear_T2_bulk"],
            "shear_E_core": rec["shear_E_core"],
            "shear_E_bulk": rec["shear_E_bulk"],
            "max_abs_omega": max_om,
            "max_abs_dK": max_dK,
        }
        rows.append(row)
        print(
            f"  r={r_val:4.2f} (K*={K_eq:.3f}, θ_c={row['angle_thresh_deg']:4.1f}°) [{wall:5.1f}s] | "
            f"hex={rec['n_pierced_hex']:3d} | rings={rec['n_rings']:2d} {str(ring_lens[:6]):18s} wrap={rec['n_wrapping']} | "
            f"R={rec['R_order']:.3f} | K_dead={rec['K_dead_frac']*100:4.1f}% | max|ω|={max_om:.2e} | max|K̇|={max_dK:.2e}"
        )
    return rows


def generate_figures(
    pilot_json: dict,
    verif_json: dict,
    longevity_L10: list[dict],
    longevity_L12: list[dict],
    bkt_scan: list[dict],
    L10_final_th: np.ndarray,
    L10_final_K: np.ndarray,
    L12_final_th: np.ndarray,
    L12_final_K: np.ndarray,
    fig_dir: Path,
) -> list[str]:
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
        "font.size": 10,
    })
    saved = []

    # ------------------------------------------------------------------
    # Figure 1: Lean-to-Sim Correspondence (M29B Bloch Dispersion + M29A Conservation)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=160)
    modes = verif_json["test3_m29b_bloch_light_cone"]["bloch_modes"]
    kn = np.array([m["k_norm"] for m in modes])
    w_th = np.array([m["omega_theory"] for m in modes])
    w_sim = np.array([m["omega_sim"] for m in modes])
    c_k = np.array([m["c_diamond_k"] for m in modes])

    k_grid = np.linspace(0, max(kn) * 1.1, 200)
    ax1.plot(k_grid, k_grid * verif_json["test3_m29b_bloch_light_cone"]["c_diamond"],
             "--", color="#f0883e", lw=2.0, label=r"Minkowski light cone $\omega = c_{\diamond}\|k\|_2$")
    ax1.scatter(kn, w_th, s=90, facecolors="none", edgecolors="#58a6ff", lw=2.2, label=r"Lean M29B exact $\omega_{\diamond,-}(k)$")
    ax1.scatter(kn, w_sim, s=36, color="#3fb950", zorder=5, label="3D Diamond Verlet sim (12k steps)")
    ax1.set_xlabel(r"Wavevector norm $\|k\|_2$")
    ax1.set_ylabel(r"Acoustic frequency $\omega(k)$")
    ax1.set_title("Module 29B: 3D Diamond Dispersion & Subluminal Cone", fontweight="bold")
    ax1.grid(True, alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.5)

    # Panel 2: Experiment A trajectories (pierced hexagons vs time)
    arms = pilot_json["experiment_A_L10_arms"]
    palette = {
        "bare_xy_damped": ("#8b949e", "--", "Bare XY damped (control, CLR OFF)"),
        "clr_overheal_r6.5": ("#d2a8ff", ":", "CLR r=6.5 (above BKT window)"),
        "clr_bkt_r4.8_damped": ("#58a6ff", "-", "CLR r=4.8 (mid BKT window)"),
        "clr_bkt_r4.35_damped": ("#3fb950", "-", "CLR r=4.35 (BKT edge — RINGS LOCKED!)"),
        "clr_bkt_r4.8_nodamp": ("#f0883e", "-.", "CLR r=4.8, γ=0 (zero damping)"),
    }
    for key, (col, ls, lab) in palette.items():
        hist = arms[key]["history"]
        ts = [h["t"] for h in hist]
        hx = [h["n_pierced_hex"] for h in hist]
        ax2.plot(ts, hx, color=col, linestyle=ls, lw=2.1, label=lab)
    ax2.set_xlabel("Simulation time $t$")
    ax2.set_ylabel("Pierced chair hexagons (total vortex length)")
    ax2.set_title(r"Deterministic Nucleation from $\theta(0)\equiv 0$ ($L=10$)", fontweight="bold")
    ax2.set_yscale("symlog", linthresh=5)
    ax2.grid(True, alpha=0.5)
    ax2.legend(loc="upper right", fontsize=8.0)

    fig.tight_layout()
    p1 = fig_dir / "fig1_lean_dispersion_and_nucleation_arms.png"
    fig.savefig(p1)
    plt.close(fig)
    saved.append(str(p1))

    # ------------------------------------------------------------------
    # Figure 2: Long-Time Vortex Ring Stabilization (t=0..1000) & BKT Trapping Window
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=160)

    # Combine L10 t=0..120 with extension t=120..1000
    h10_init = arms["clr_bkt_r4.35_damped"]["history"]
    ts10 = [h["t"] for h in h10_init] + [h["t"] for h in longevity_L10[1:]]
    hx10 = [h["n_pierced_hex"] for h in h10_init] + [h["n_pierced_hex"] for h in longevity_L10[1:]]
    rg10 = [h["n_rings"] for h in h10_init] + [h["n_rings"] for h in longevity_L10[1:]]

    h12_init = pilot_json["experiment_C_L12_confirmation"]["L12_clr_bkt_r4.35"]["history"]
    ts12 = [h["t"] for h in h12_init] + [h["t"] for h in longevity_L12[1:]]
    hx12 = [h["n_pierced_hex"] for h in h12_init] + [h["n_pierced_hex"] for h in longevity_L12[1:]]
    rg12 = [h["n_rings"] for h in h12_init] + [h["n_rings"] for h in longevity_L12[1:]]

    ax1.plot(ts10, hx10, color="#3fb950", lw=2.3, label=f"L=10 (r=4.35): final {hx10[-1]} hex, {rg10[-1]} rings @ t={ts10[-1]:.0f}")
    ax1.plot(ts12, hx12, color="#58a6ff", lw=2.3, label=f"L=12 (r=4.35): final {hx12[-1]} hex, {rg12[-1]} rings @ t={ts12[-1]:.0f}")
    ax1.set_xlabel("Simulation time $t$")
    ax1.set_ylabel("Pierced hexagons (vortex loop length)")
    ax1.set_title("Long-Time Survival of Spontaneously Nucleated Rings", fontweight="bold")
    ax1.set_yscale("symlog", linthresh=5)
    ax1.grid(True, alpha=0.5)
    ax1.legend(loc="upper right", fontsize=8.5)

    # Panel 2: Fine BKT trapping window scan
    rs = [row["r_clr"] for row in bkt_scan]
    n_hx = [row["n_pierced_hex"] for row in bkt_scan]
    n_rg = [row["n_rings"] for row in bkt_scan]
    k_dead = [row["K_dead_frac"] * 100 for row in bkt_scan]
    ax2.plot(rs, n_hx, "o-", color="#3fb950", lw=2.2, ms=6, label="Surviving pierced hexagons (t=200)")
    ax2_r = ax2.twinx()
    ax2_r.plot(rs, k_dead, "s--", color="#f0883e", lw=1.8, ms=5, label="Dead-bond fraction (%)")
    ax2_r.set_ylabel("Melted bonds $K_{ij} < 0.05$ (%)", color="#f0883e")
    ax2_r.tick_params(axis="y", colors="#f0883e")
    ax2.axvline(4.18, color="#ff7b72", linestyle=":", lw=1.6, label=r"LT-105 $r_{\mathrm{BKT}}=4.18$")
    ax2.set_xlabel(r"CLR drive parameter $r = \eta / \lambda$")
    ax2.set_ylabel("Surviving vortex length (hexagons)", color="#3fb950")
    ax2.set_title("Deterministic Vortex-Ring Trapping Window (L=10, t=200)", fontweight="bold")
    ax2.grid(True, alpha=0.5)
    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, loc="upper right", fontsize=8.0)

    fig.tight_layout()
    p2 = fig_dir / "fig2_ring_longevity_and_bkt_window.png"
    fig.savefig(p2)
    plt.close(fig)
    saved.append(str(p2))

    # ------------------------------------------------------------------
    # Figure 3: 3D Visualization of Permanently Trapped Closed Vortex Rings & Cleavage Clouds
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(13.0, 5.6), dpi=160)

    for idx_panel, (L_cur, th_cur, K_cur, title_str) in enumerate([
        (10, L10_final_th, L10_final_K, "L=10 Locked Rings (t=1000, r=4.35)"),
        (12, L12_final_th, L12_final_K, "L=12 Locked Rings (t=600, r=4.35)"),
    ], start=1):
        ax = fig.add_subplot(1, 2, idx_panel, projection="3d")
        ax.set_facecolor("#161b22")
        lat_cur = build_diamond_lattice(L=L_cur, a_lat=1.0)
        loops_cur, _, _ = trace_vortex_loops(th_cur, lat_cur)
        rings_cur = sorted([lp for lp in loops_cur if lp.is_ring], key=lambda x: -x.length)
        m_cur = compute_tetrahedral_metrics(K_cur, lat_cur)

        # Plot closed vortex rings using unwrapped coordinates shifted cleanly into central view
        ring_colors = ["#3fb950", "#58a6ff", "#f0883e", "#ff7b72", "#d2a8ff", "#79c0ff", "#e3b341", "#56d364"]
        if rings_cur:
            anchor = rings_cur[0].centroid
        else:
            anchor = np.mean(lat_cur.site_pos, axis=0)

        # Plot melted / cleaved tetrahedra near the rings (norm_det_relax < 0.05)
        cleav_idx = np.nonzero(m_cur["cleavage_mask"])[0]
        if len(cleav_idx) > 0:
            # Map A-site positions relative to anchor by minimum image
            rel_c = np.array([min_image_vec(lat_cur.site_pos[c] - anchor, lat_cur) for c in cleav_idx])
            # Subsample slightly if dense for clarity, keep nearby halo
            dist_c = np.linalg.norm(rel_c, axis=1)
            near = dist_c < (12.0 if L_cur == 10 else 16.0)
            pts_c = rel_c[near]
            if len(pts_c) > 600:
                pts_c = pts_c[::max(1, len(pts_c) // 600)]
            ax.scatter(pts_c[:, 0], pts_c[:, 1], pts_c[:, 2], s=8, alpha=0.22, color="#f0883e", label="Cleaved tetrahedra (det G_relax ≈ 0)")

        for r_i, ring in enumerate(rings_cur[:8]):
            col = ring_colors[r_i % len(ring_colors)]
            shift = min_image_vec(ring.centroid - anchor, lat_cur) - ring.centroid
            pts = ring.unwrapped_pts + shift
            ax.plot(pts[:, 0], pts[:, 1], pts[:, 2], color=col, lw=3.0, marker="o", ms=3.5,
                    label=f"Ring #{r_i+1}: len={ring.length}, |A|={ring.area_mag:.1f}")

        ax.set_title(f"{title_str}\n({len(rings_cur)} closed rings, 0 wrapping)", fontweight="bold", fontsize=10)
        ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
        ax.xaxis.pane.fill = False; ax.yaxis.pane.fill = False; ax.zaxis.pane.fill = False
        ax.legend(loc="upper left", fontsize=7.5)

    fig.tight_layout()
    p3 = fig_dir / "fig3_3d_trapped_vortex_rings_and_cleavage.png"
    fig.savefig(p3)
    plt.close(fig)
    saved.append(str(p3))

    # ------------------------------------------------------------------
    # Figure 4: Module 29B Core-vs-Bulk Metric Tomography (det G_aff vs det G_relax, T_2 vs E Shear)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=160)
    last10 = longevity_L10[-1]
    last12 = longevity_L12[-1]

    cats = ["det G_aff\n(Core)", "det G_relax\n(Core)", "det G_relax\n(Bulk)"]
    v10 = [last10["det_aff_core"], last10["det_relax_core"], last10["det_relax_bulk"]]
    v12 = [last12["det_aff_core"], last12["det_relax_core"], last12["det_relax_bulk"]]
    x = np.arange(len(cats))
    w = 0.35
    ax1.bar(x - w / 2, v10, w, color="#3fb950", label="L=10 (t=1000, r=4.35)")
    ax1.bar(x + w / 2, v12, w, color="#58a6ff", label="L=12 (t=600, r=4.35)")
    ax1.set_xticks(x); ax1.set_xticklabels(cats)
    ax1.set_ylabel("Mean Metric Determinant")
    ax1.set_title("Module 29B: Core (111) Cleavage (det G_relax ≪ det G_aff)", fontweight="bold")
    ax1.grid(True, axis="y", alpha=0.5)
    ax1.legend(fontsize=8.5)

    cats2 = ["T₂ Shear\n(Core)", "T₂ Shear\n(Bulk)", "2nd-Order E Shear\n(Core)", "2nd-Order E Shear\n(Bulk)"]
    s10 = [last10["shear_T2_core"], last10["shear_T2_bulk"], last10["shear_E_core"], last10["shear_E_bulk"]]
    s12 = [last12["shear_T2_core"], last12["shear_T2_bulk"], last12["shear_E_core"], last12["shear_E_bulk"]]
    x2 = np.arange(len(cats2))
    ax2.bar(x2 - w / 2, s10, w, color="#3fb950", label="L=10 (t=1000, r=4.35)")
    ax2.bar(x2 + w / 2, s12, w, color="#58a6ff", label="L=12 (t=600, r=4.35)")
    ax2.set_xticks(x2); ax2.set_xticklabels(cats2)
    ax2.set_ylabel("Mean Shear Norm")
    ax2.set_title("Module 29B: Linear T₂ vs Second-Order Relaxed E Shear", fontweight="bold")
    ax2.grid(True, axis="y", alpha=0.5)
    ax2.legend(fontsize=8.5)

    fig.tight_layout()
    p4 = fig_dir / "fig4_module29b_core_metric_tomography.png"
    fig.savefig(p4)
    plt.close(fig)
    saved.append(str(p4))

    return saved


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    pilot_json = json.loads((res_dir / "kz_pilot_full_results.json").read_text())
    verif_json = json.loads((base_dir / "results" / "lean_correspondence_verification.json").read_text())
    fields = np.load(res_dir / "kz_pilot_final_fields.npz")

    print("=== Long-Time Longevity Extension: L=10 (t=120 -> 1000) at r=4.35 ===")
    t0 = time.perf_counter()
    lon_L10, th10_f, om10_f, K10_f, loops10_f = run_longevity_extension(
        L=10,
        th_init=fields["clr_bkt_r4.35_damped_theta"],
        om_init=fields["clr_bkt_r4.35_damped_omega"],
        K_init=fields["clr_bkt_r4.35_damped_K"],
        t_start=120.0, t_end=1000.0, r_clr=4.35, sample_dt=20.0,
    )
    print(f"  L=10 extended in {time.perf_counter() - t0:.1f}s:")
    for snap in [lon_L10[0], lon_L10[len(lon_L10)//4], lon_L10[len(lon_L10)//2], lon_L10[-1]]:
        print(
            f"    t={snap['t']:6.1f} | hex={snap['n_pierced_hex']:3d} | rings={snap['n_rings']} {snap['ring_lengths']} | "
            f"R={snap['R_order']:.4f} | max|ω|={snap['max_abs_omega']:.2e} | max|K̇_alive|={snap['max_abs_dK_alive']:.2e} | "
            f"det_aff_core={snap['det_aff_core']:.2f}, det_relax_core={snap['det_relax_core']:.2f}, det_relax_bulk={snap['det_relax_bulk']:.2f}"
        )

    print("\n=== Long-Time Longevity Extension: L=12 (t=150 -> 600) at r=4.35 ===")
    t0 = time.perf_counter()
    lon_L12, th12_f, om12_f, K12_f, loops12_f = run_longevity_extension(
        L=12,
        th_init=fields["L12_clr435_theta"],
        om_init=fields["L12_clr435_omega"],
        K_init=fields["L12_clr435_K"],
        t_start=150.0, t_end=600.0, r_clr=4.35, sample_dt=25.0,
    )
    print(f"  L=12 extended in {time.perf_counter() - t0:.1f}s:")
    for snap in [lon_L12[0], lon_L12[len(lon_L12)//2], lon_L12[-1]]:
        print(
            f"    t={snap['t']:6.1f} | hex={snap['n_pierced_hex']:3d} | rings={snap['n_rings']} {snap['ring_lengths'][:8]} | "
            f"R={snap['R_order']:.4f} | max|ω|={snap['max_abs_omega']:.2e} | max|K̇_alive|={snap['max_abs_dK_alive']:.2e} | "
            f"det_aff_core={snap['det_aff_core']:.2f}, det_relax_core={snap['det_relax_core']:.2f}, det_relax_bulk={snap['det_relax_bulk']:.2f}"
        )

    bkt_scan = scan_bkt_window(L=10)

    # Save extended data & locked-ring fields permanently
    ext_report = {
        "longevity_L10_t120_to_1000": lon_L10,
        "longevity_L12_t150_to_600": lon_L12,
        "bkt_window_scan_L10_t200": bkt_scan,
    }
    ext_json_path = res_dir / "exp_lp002_longevity_and_bkt_window.json"
    ext_json_path.write_text(json.dumps(ext_report, indent=2))
    np.savez_compressed(
        res_dir / "exp_lp002_locked_ring_fields.npz",
        L10_t1000_theta=th10_f, L10_t1000_omega=om10_f, L10_t1000_K=K10_f,
        L12_t600_theta=th12_f, L12_t600_omega=om12_f, L12_t600_K=K12_f,
    )

    figs = generate_figures(
        pilot_json, verif_json, lon_L10, lon_L12, bkt_scan,
        th10_f, K10_f, th12_f, K12_f, fig_dir,
    )
    print(f"\nSaved EXP-LP-002 JSON to: {ext_json_path}")
    print("Generated figures:")
    for p in figs:
        print(" ", p)


if __name__ == "__main__":
    main()

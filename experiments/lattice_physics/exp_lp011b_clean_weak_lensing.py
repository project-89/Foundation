#!/usr/bin/env python3
"""
EXP-LP-011b: Horizon-Free Weak-Field Gravitational Lensing Curve θ_lens(b) on L=18.

Follow-up to EXP-LP-011 Part 2 (where r_CLR=4.80 carved an exact c_local=0 acoustic
event horizon at r_H ≈ 6 a_lat that captured grazing photon rays onto the horizon shell):
Uses r_CLR = 6.00 (4/6.0 = 0.667 -> strictly K_min > 0 everywhere, ZERO event horizon!)
and tracks the clean forward-propagating transmitted wavepacket centroid across
b in {5, 7, 9, 11, 13, 15} a_lat, directly comparing the measured weak-field deflection
exponent θ_lens(b) ∝ b^(-α) against the Skyrmion's radial metric tail Φ_eff(r)!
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

from diamond_lattice import build_diamond_lattice, min_image_vec
from inertial_clr_engine import bulk_clr_equilibrium, compute_tetrahedral_metrics, step_rk4_site_gamma
from su2_gauge_engine import make_su2_hedgehog
from su2_adjoint_skyrme_engine import (
    compute_skyrmion_centroid_and_shape,
    extract_hex_vertices,
    relax_hex_skyrme_gradient_flow,
)
from exp_lp011_emergent_gravity_lensing_and_bigbox_genesis import solve_static_clr_well_for_U


def main() -> None:
    t_start = time.perf_counter()
    lat = build_diamond_lattice(L=18, a_lat=1.0)
    hv = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = np.array([min_image_vec(lat.site_pos[i] - center, lat) for i in range(lat.n_sites)])
    r_site = np.linalg.norm(rel_pos, axis=1)

    # r_CLR = 6.20 -> K_bulk = 2.47, cos_c = 4/6.2 = 0.645 -> ZERO dead bonds (strictly horizon-free!)
    r_clr = 6.20
    K_bulk = bulk_clr_equilibrium(r_clr)
    c_bulk = math.sqrt(2.0 * K_bulk)
    k_hex = 6.0 * K_bulk
    K_flat = np.full(lat.n_bonds, K_bulk, dtype=np.float64)

    U_eq = make_su2_hedgehog(lat, center, R_sky=8.0, charge=+1)
    relax_hex_skyrme_gradient_flow(U_eq, lat.bond_u, lat.bond_v, hv, K_flat, k_hex, 0.00014, 6000)
    K_well = solve_static_clr_well_for_U(U_eq, lat, r_clr, K_bulk)
    Q_w, _, _, r_w, _, _ = compute_skyrmion_centroid_and_shape(U_eq, lat, center)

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
    K_min_ratio = float(np.min(K_well) / K_bulk)
    print(
        f"=== EXP-LP-011b Horizon-Free Weak-Field Lensing (L=18, r_CLR={r_clr}) ===\n"
        f"  Skyrmion Q={Q_w:+.4f}, r={r_w:.2f} | K_min/K_bulk={K_min_ratio:.3f} (0% dead, HORIZON-FREE!) | "
        f"Φ_eff(r=2)={radial_profile[0]['phi_eff']:.3f}, Φ_eff(r=8)={radial_profile[3]['phi_eff']:.4f}, "
        f"Φ_eff(r=12)={radial_profile[5]['phi_eff']:.5f}"
    )

    # Fit exterior radial tail Φ_eff(r) ~ C * r^(-p) for r in [6, 16]
    rp_ext = [p for p in radial_profile if 6.0 <= p["r"] <= 16.0 and p["phi_eff"] > 1e-4]
    p_tail, r2_tail = float("nan"), 0.0
    if len(rp_ext) >= 3:
        lr = np.log([p["r"] for p in rp_ext])
        lp = np.log([p["phi_eff"] for p in rp_ext])
        sl_p, ic_p = np.polyfit(lr, lp, 1)
        p_tail = float(-sl_p)
        r2_tail = float(1.0 - np.sum((lp - (sl_p * lr + ic_p)) ** 2) / max(np.sum((lp - np.mean(lp)) ** 2), 1e-12))
    print(f"  Radial Metric Potential Tail (r in [6,16]): Φ_eff(r) ∝ r^(-{p_tail:.2f}) (log-log R²={r2_tail:.4f})")

    # Launch narrow photon packet at z0=-14.0 -> travel T=15.0 (c_bulk=2.22 -> travels ~31 a_lat to z=+17!)
    z0 = -14.0
    kz = 0.55
    omega_pkt = c_bulk * kz * 0.975
    sig_pkt = 2.3
    dt_l = 0.012
    n_tot = 1200  # T = 14.4
    stride = 60
    g0_site = np.zeros(lat.n_sites, dtype=np.float64)

    def run_ray(K_field: np.ndarray, b_val: float) -> list[dict]:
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
            # Clean energy-weighted global centroid (using min-image around peak in forward packet!)
            # Wait: restrict only to sites with |y| < 8 and within 10 a_lat of expected forward z!
            z_pred = z0 + (step * dt_l) * c_bulk * 0.92
            mask = (np.abs(rel_pos[:, 2] - z_pred) < 9.0) & (np.abs(rel_pos[:, 1]) < 8.0)
            w_loc = e_site * mask
            w_sum = float(np.sum(w_loc))
            cx = float(np.sum(w_loc * rel_pos[:, 0]) / max(w_sum, 1e-18))
            cz = float(np.sum(w_loc * rel_pos[:, 2]) / max(w_sum, 1e-18))
            hist_r.append({"t": step * dt_l, "x": cx, "z": cz, "E_frac": w_sum / max(float(np.sum(e_site)), 1e-18)})
            if step < n_tot:
                step_rk4_site_gamma(th, om, K_field, lat.bond_u, lat.bond_v, dt_l, stride, 1.0, g0_site, 0.0, r_clr)
        return hist_r

    flat_ref = run_ray(K_flat, 9.0)
    dx_flat_drift = flat_ref[-1]["x"] - 9.0
    z_flat_end = flat_ref[-1]["z"]

    impact_params = [5.0, 7.0, 9.0, 11.0, 13.0, 15.0]
    sweep = []
    for b_val in impact_params:
        hw = run_ray(K_well, b_val)
        x_flat = b_val + dx_flat_drift
        dx_lens = hw[-1]["x"] - x_flat
        shapiro_dz = z_flat_end - hw[-1]["z"]
        # Exit deflection angle from final 4 samples (far outside the well, z > 8!)
        p_a, p_b = hw[-5], hw[-1]
        vx = (p_b["x"] - p_a["x"]) / max(p_b["t"] - p_a["t"], 1e-9)
        vz = (p_b["z"] - p_a["z"]) / max(p_b["t"] - p_a["t"], 1e-9)
        theta_exit = math.degrees(math.atan2(-vx, max(vz, 1e-6)))
        theta_pos = math.degrees(math.atan2(-dx_lens, max(hw[-1]["z"], 1.0)))
        print(
            f"  [b={b_val:4.1f}] x_end={hw[-1]['x']:+6.3f} (flat {x_flat:+6.3f}) -> Δx={dx_lens:+6.3f} | "
            f"θ_pos={theta_pos:+5.2f}°, θ_exit={theta_exit:+5.2f}° | Shapiro Δz={shapiro_dz:+5.3f} | E_fwd={hw[-1]['E_frac']*100:4.1f}%"
        )
        sweep.append({
            "b": b_val, "x_end": hw[-1]["x"], "z_end": hw[-1]["z"],
            "dx_lens": dx_lens, "shapiro_dz": shapiro_dz,
            "theta_pos_deg": theta_pos, "theta_exit_deg": theta_exit,
            "E_fwd_frac": hw[-1]["E_frac"], "history": hw,
        })

    wf = [s for s in sweep if s["theta_pos_deg"] > 0.05]
    alpha_fit, r2_pow = float("nan"), 0.0
    if len(wf) >= 3:
        lb = np.log([s["b"] for s in wf])
        lt = np.log([s["theta_pos_deg"] for s in wf])
        sl, ic = np.polyfit(lb, lt, 1)
        alpha_fit = float(-sl)
        r2_pow = float(1.0 - np.sum((lt - (sl * lb + ic)) ** 2) / max(np.sum((lt - np.mean(lt)) ** 2), 1e-12))
    print(f"  [Clean Horizon-Free Weak-Field Fit] θ_pos(b) ∝ b^(-{alpha_fit:.2f}) (log-log R²={r2_pow:.4f}) in {time.perf_counter()-t_start:.1f}s!")

    # Save JSON + crisp 3-panel Figure 12b
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"
    out_json = res_dir / "exp_lp011b_clean_weak_lensing.json"
    out_json.write_text(json.dumps({
        "wall_s": time.perf_counter() - t_start,
        "r_clr": r_clr, "K_bulk": K_bulk, "K_min_ratio": K_min_ratio,
        "Q_well": Q_w, "r_well": r_w,
        "radial_profile": radial_profile, "phi_tail_exponent": p_tail, "phi_tail_r2": r2_tail,
        "sweep": sweep, "theta_decay_exponent": alpha_fit, "theta_decay_r2": r2_pow,
    }, indent=2))

    plt.rcParams.update({
        "figure.facecolor": "#0d1117", "axes.facecolor": "#161b22", "axes.edgecolor": "#30363d",
        "axes.labelcolor": "#e6edf3", "text.color": "#e6edf3", "xtick.color": "#8b949e",
        "ytick.color": "#8b949e", "grid.color": "#21262d", "legend.facecolor": "#161b22",
        "legend.edgecolor": "#30363d", "font.size": 9.0,
    })
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 4.9), dpi=160)

    # Panel 1: Clean horizon-free photon trajectories
    ax = axes[0]
    cols = ["#ff7b72", "#f0883e", "#e3b341", "#3fb950", "#58a6ff", "#d2a8ff"]
    for col, s in zip(cols, sweep):
        h = s["history"]
        ax.plot([p["z"] for p in h], [p["x"] for p in h], color=col, lw=2.3,
                label=f"b={s['b']:.0f}: Δx={s['dx_lens']:+.2f}, θ={s['theta_pos_deg']:+.1f}°")
        ax.axhline(s["b"], color=col, ls=":", lw=0.8, alpha=0.45)
    ang = np.linspace(0, 2 * math.pi, 80)
    ax.fill(5.0 * np.cos(ang), 5.0 * np.sin(ang), color="#3fb950", alpha=0.22, label=r"Horizon-free well ($K_{\min}/K^*=$" + f"{K_min_ratio:.2f})")
    ax.set_xlabel(r"Propagation $z$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Transverse $x$ ($a_{\mathrm{lat}}$)")
    ax.set_title(r"Clean Horizon-Free Photon Rays ($r_{\mathrm{CLR}}=6.20$)", fontweight="bold")
    ax.set_ylim(0, 16.5); ax.grid(True, alpha=0.4); ax.legend(fontsize=7.4, loc="lower left")

    # Panel 2: Monotonic Deflection Angle θ(b) & Shapiro Delay Δz(b)
    ax = axes[1]
    bs = [s["b"] for s in sweep]
    ax.plot(bs, [s["theta_pos_deg"] for s in sweep], "o-", color="#f0883e", lw=2.4, ms=7,
            label=rf"Deflection $\theta_{{\mathrm{{pos}}}}(b) \propto b^{{-{alpha_fit:.2f}}}$ ($R^2$={r2_pow:.3f})")
    ax2 = ax.twinx()
    ax2.plot(bs, [s["shapiro_dz"] for s in sweep], "s--", color="#58a6ff", lw=2.1, ms=6, label=r"Shapiro delay $\Delta z_S(b)$")
    ax2.set_ylabel(r"Shapiro Delay $\Delta z_S$ ($a_{\mathrm{lat}}$)", color="#58a6ff")
    ax2.tick_params(axis="y", colors="#58a6ff")
    ax.set_xlabel(r"Impact Parameter $b$ ($a_{\mathrm{lat}}$)")
    ax.set_ylabel(r"Inward Deflection $\theta_{\mathrm{lens}}$ (deg)", color="#f0883e")
    ax.set_title(r"Monotonic Weak-Field Lensing & Shapiro Delay", fontweight="bold")
    ax.grid(True, alpha=0.4)
    l1, lb1 = ax.get_legend_handles_labels(); l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.6, loc="upper right")

    # Panel 3: Radial Potential Tail Φ_eff(r) = 1 - c_local(r)/c_bulk (log-log!)
    ax = axes[2]
    rs = [p["r"] for p in radial_profile]
    phis = [max(p["phi_eff"], 1e-6) for p in radial_profile]
    ax.loglog(rs, phis, "o-", color="#3fb950", lw=2.4, ms=7, label=rf"Local CLR $\Phi_{{\mathrm{{eff}}}}(r) \propto r^{{-{p_tail:.2f}}}$ ($R^2$={r2_tail:.3f})")
    r_ref = np.array([6.0, 18.0])
    ax.loglog(r_ref, phis[2] * (r_ref / 6.0) ** (-1.0), "--", color="#8b949e", lw=1.6, label=r"Newtonian $1/r$ reference (needs $\nabla^2 K$!)")
    ax.set_xlabel(r"Radius $r$ ($a_{\mathrm{lat}}$, log scale)")
    ax.set_ylabel(r"Metric Slowdown $\Phi_{\mathrm{eff}}(r) = 1 - c_{\mathrm{loc}}/c_{\mathrm{bulk}}$")
    ax.set_title(r"Why Ultralocal CLR Is Short-Range ($r^{-p}$ vs $1/r$)", fontweight="bold")
    ax.grid(True, which="both", alpha=0.35); ax.legend(fontsize=7.6)

    fig.tight_layout()
    fig_p = fig_dir / "fig12b_horizon_free_weak_lensing.png"
    fig.savefig(fig_p)
    plt.close(fig)
    print(f"JSON: {out_json}\nFigure: {fig_p}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Zero-Free-Knob Dynamical r(t) Self-Regulation Test on 3D Diamond (EXP-LP-004).

Directly tests Michael's critical scientific question:
  "Where are we getting r from? Sweeping over r to find [4.18, 4.40] is a free knob."

Zero hardcoded target r. Zero hardcoded 4.35. Zero hardcoded 0.72/0.85 thresholds.
Zero Monte Carlo, zero runtime noise, zero planted vortex seed, zero scaffold
(every run starts from strictly zero initial topology: θ_i(0) == 0 everywhere).

Part 1 — Parameter-Free Coherence Capital Landscape across r in [3.80, 6.50] (L=10):
  Measures five completely parameter-free, scale-invariant geometric Capital functionals:
    1. C_shear    = R_order * (<shear_T2> / (<S> + eps))   [bulk coherence × linear T_2 shear]
    2. C_Eshear   = R_order * (<shear_E>  / (<S> + eps))   [bulk coherence × 2nd-order E shear]
    3. C_flux     = R_order * <|W_h|>                      [bulk coherence × quantized vortex flux]
    4. C_metric   = M_intact * (1 - M_intact)              [pure M29B spacetime intactness × cleavage]
       where M_intact = mean(det G_◇^relax / (det G_◇^aff + eps)) in [0, 1]
    5. C_phase_p  = R_order^p * (1 - R_order)  (p=1, 2, 3) [symmetric phase liquid-crystal balance]
  Tests objectively where EVERY functional peaks without tuning anything.

Part 2 — Autonomous Two-Sided Dynamical r(t) Convergence (ZERO r target in the ODE!):
  Starts from BOTH extremes:
    * BELOW the crystal-existence cliff: r(0) = 3.0  (melted soup, K -> 0)
    * ABOVE the over-healing cliff:      r(0) = 7.0  (frozen dead vacuum, R -> 1)
  Tests three completely parameter-free feedback laws (all zero-target-r):
    * Law A (Pure M29B Metric Balance):  dr/dt = η_r * (1 - 2 * M_intact)
    * Law B (Phase Capital p=1, R*=1/2): dr/dt = η_r * (1 - 2 * R)
    * Law C (Phase Capital p=2, R*=2/3): dr/dt = η_r * (2*(1 - R) - R)
    * Law D (Phase Capital p=3, R*=3/4): dr/dt = η_r * (3*(1 - R) - R)
  Checks whether r(t) autonomously converges from BOTH r(0)=3.0 and r(0)=7.0 into
  the [4.18, 4.40] critical edge AND spontaneously nucleates & holds closed 3D vortex rings!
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

from diamond_lattice import build_diamond_lattice, DiamondLattice
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    compute_order_parameter,
    compute_tetrahedral_metrics,
    deterministic_zero_topology_wave_bath,
    step_rk4,
    trace_vortex_loops,
)


def compute_parameter_free_capitals(
    theta: np.ndarray,
    K: np.ndarray,
    lat: DiamondLattice,
) -> dict:
    """Compute all parameter-free, scale-invariant Coherence Capital observables."""
    R_ord, mean_cos = compute_order_parameter(theta, K, lat)
    m = compute_tetrahedral_metrics(K, lat)
    loops, w, max_div = trace_vortex_loops(theta, lat)
    rings = [lp for lp in loops if lp.is_ring]
    wraps = [lp for lp in loops if not lp.is_ring]
    vortex_flux = float(np.mean(np.abs(w)))

    # Pure Module 29B scale-free acoustic-metric intactness M_intact in [0, 1]:
    #   det_relax / det_aff = 1 in uniform crystal, 0 on any (111) cleaved tetrahedron or melted crystal
    #   Note: multiply by indicator (det_aff > 1e-6) so melted crystal K->0 gives M_intact = 0 strictly!
    eps = 1e-12
    ratio = np.where(m["det_aff"] > 1e-6, m["det_relax"] / (m["det_aff"] + eps), 0.0)
    M_intact = float(np.mean(ratio))
    # Also compute alive-bond fraction (K > 0.05) and normalized shear
    S_mean = float(np.mean(m["S"]))
    norm_T2 = float(np.mean(m["shear_T2"])) / (S_mean + 1e-6) if S_mean > 1e-4 else 0.0
    norm_E = float(np.mean(m["shear_E_diag"])) / (S_mean + 1e-6) if S_mean > 1e-4 else 0.0

    # Parameter-free Coherence Capital functionals
    C_shear = R_ord * norm_T2
    C_Eshear = R_ord * norm_E
    C_flux = R_ord * vortex_flux
    C_metric = M_intact * (1.0 - M_intact)
    C_p1 = R_ord * (1.0 - R_ord)
    C_p2 = (R_ord ** 2) * (1.0 - R_ord)
    C_p3 = (R_ord ** 3) * (1.0 - R_ord)

    return {
        "R_order": R_ord,
        "mean_cos": mean_cos,
        "M_intact": M_intact,
        "S_mean": S_mean,
        "K_mean": float(np.mean(K)),
        "K_dead_frac": float(np.mean(K < 0.05)),
        "cleavage_frac": float(np.mean(m["cleavage_mask"])),
        "norm_T2": norm_T2,
        "norm_E": norm_E,
        "vortex_flux": vortex_flux,
        "n_pierced_hex": int(np.count_nonzero(w)),
        "n_rings": int(len(rings)),
        "n_wrapping": int(len(wraps)),
        "ring_lengths": sorted([lp.length for lp in rings], reverse=True),
        "max_kirchhoff_div": int(max_div),
        "C_shear": C_shear,
        "C_Eshear": C_Eshear,
        "C_flux": C_flux,
        "C_metric": C_metric,
        "C_p1": C_p1,
        "C_p2": C_p2,
        "C_p3": C_p3,
    }


def run_landscape_scan(lat: DiamondLattice, th0: np.ndarray, om0: np.ndarray) -> list[dict]:
    """Part 1: Evaluate all parameter-free Coherence Capitals across r in [3.80, 6.50]."""
    r_grid = [3.80, 3.95, 4.05, 4.12, 4.18, 4.25, 4.30, 4.35, 4.40, 4.45, 4.55, 4.70, 5.00, 5.50, 6.50]
    rows = []
    print("=== Part 1: Parameter-Free Coherence Capital Landscape across r (L=10, T=200) ===")
    for r_val in r_grid:
        t0 = time.perf_counter()
        K_eq = bulk_clr_equilibrium(r_val)
        K_init = max(K_eq, 0.35)  # start with intact bonds even below r=4 so we see true melting
        th = th0.copy()
        om = om0.copy()
        K = np.full(lat.n_bonds, K_init, dtype=np.float64)
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt=0.02, n_steps=10000, I0=1.0, gamma=0.25, eta_K=0.6, r_clr=r_val, K_floor=1e-12)
        cap = compute_parameter_free_capitals(th, K, lat)
        cap["r_clr"] = r_val
        cap["K_eq"] = K_eq
        rows.append(cap)
        wall = time.perf_counter() - t0
        print(
            f"  r={r_val:4.2f} [{wall:4.1f}s] | rings={cap['n_rings']:2d} hex={cap['n_pierced_hex']:4d} | "
            f"R={cap['R_order']:.3f} M_int={cap['M_intact']:.3f} | "
            f"C_shear={cap['C_shear']:.4f} C_E={cap['C_Eshear']:.4f} C_flux={cap['C_flux']:.4f} "
            f"C_met={cap['C_metric']:.4f} C_p2={cap['C_p2']:.4f}"
        )

    print("\n  PEAK LOCATIONS (zero free parameters!):")
    for cname in ["C_shear", "C_Eshear", "C_flux", "C_metric", "C_p1", "C_p2", "C_p3"]:
        best = max(rows, key=lambda d: d[cname])
        print(f"    argmax {cname:10s} -> r = {best['r_clr']:.2f} (val={best[cname]:.5f}, rings={best['n_rings']}, hex={best['n_pierced_hex']}, R={best['R_order']:.3f})")
    return rows


def run_autonomous_r_trajectory(
    label: str,
    law: str,
    r_init: float,
    lat: DiamondLattice,
    th0: np.ndarray,
    om0: np.ndarray,
    T_total: float = 360.0,
    dt: float = 0.02,
    feedback_dt: float = 0.5,
    eta_r: float = 0.25,
) -> tuple[dict, np.ndarray, np.ndarray, np.ndarray]:
    """
    Integrate coupled (θ, ω, K, r(t)) with ZERO target r anywhere in the equations!
    Uses a tiny physical coupling floor K_floor=1e-4 so bonds that melt when r<4
    can genuinely re-nucleate when autonomous r(t) climbs back above r=4!
    """
    t0 = time.perf_counter()
    th = th0.copy()
    om = om0.copy()
    K_start = max(bulk_clr_equilibrium(r_init), 0.30)
    K = np.full(lat.n_bonds, K_start, dtype=np.float64)
    r_cur = float(r_init)

    n_chunks = int(round(T_total / feedback_dt))
    steps_per_chunk = int(round(feedback_dt / dt))
    sample_stride = 10  # record full loop topology every 5.0 time units

    history = []
    for k in range(n_chunks + 1):
        t_now = k * feedback_dt
        # Fast observables for feedback every feedback_dt = 0.5
        R_ord, _ = compute_order_parameter(th, K, lat)
        m = compute_tetrahedral_metrics(K, lat)
        ratio = np.where(m["det_aff"] > 1e-6, m["det_relax"] / (m["det_aff"] + 1e-12), 0.0)
        M_intact = float(np.mean(ratio))

        if k % sample_stride == 0 or k == n_chunks:
            cap = compute_parameter_free_capitals(th, K, lat)
            cap["t"] = float(t_now)
            cap["r_t"] = float(r_cur)
            history.append(cap)

        if k == n_chunks:
            break

        # Parameter-free feedback drive dr/dt (ZERO target r!)
        if law == "metric_balance":
            # Maximizes M_intact * (1 - M_intact): d/dM = 1 - 2 M_intact
            drive = 1.0 - 2.0 * M_intact
        elif law == "phase_p1":
            # Maximizes R * (1 - R): d/dR = 1 - 2 R
            drive = 1.0 - 2.0 * R_ord
        elif law == "phase_p2":
            # Maximizes R^2 * (1 - R): sign of d/dR = 2*(1 - R) - R
            drive = 2.0 * (1.0 - R_ord) - R_ord
        elif law == "phase_p3":
            # Maximizes R^3 * (1 - R): sign of d/dR = 3*(1 - R) - R
            drive = 3.0 * (1.0 - R_ord) - R_ord
        else:
            raise ValueError(f"Unknown law {law}")

        # Advance coupled crystal at current r_cur, then update r_cur smoothly
        # Note: K_floor = 1e-4 allows melted bonds to re-nucleate cleanly when r crosses 4!
        step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt, steps_per_chunk, 1.0, 0.25, 0.6, r_cur, K_floor=1e-4)
        r_cur = max(1.0, r_cur + eta_r * drive * feedback_dt)

    # Also test locking: freeze r at its self-selected final value and integrate +120 with K_floor=1e-12
    # to check whether the spontaneously formed rings are truly trapped at the self-selected r*!
    r_selected = float(r_cur)
    th_lock, om_lock, K_lock = th.copy(), om.copy(), K.copy()
    step_rk4(th_lock, om_lock, K_lock, lat.bond_u, lat.bond_v, dt, 6000, 1.0, 0.25, 0.6, r_selected, K_floor=1e-12)
    cap_lock = compute_parameter_free_capitals(th_lock, K_lock, lat)
    cap_lock["t"] = T_total + 120.0
    cap_lock["r_t"] = r_selected

    wall = time.perf_counter() - t0
    fin = history[-1]
    # Average r(t) over last 80 time units to measure equilibrium plateau & oscillation amplitude
    tail_r = [h["r_t"] for h in history if h["t"] >= T_total - 80.0]
    r_mean_tail = float(np.mean(tail_r))
    r_std_tail = float(np.std(tail_r))

    print(
        f"  [{label:26s}] {wall:5.1f}s | r: {r_init:.1f} -> {r_mean_tail:.3f}±{r_std_tail:.3f} (end={r_selected:.3f}) | "
        f"end: rings={fin['n_rings']:2d} hex={fin['n_pierced_hex']:3d} R={fin['R_order']:.3f} M={fin['M_intact']:.3f} | "
        f"+120 lock @ r*: rings={cap_lock['n_rings']:2d} {str(cap_lock['ring_lengths'][:5]):18s} hex={cap_lock['n_pierced_hex']:3d}"
    )

    summary = {
        "label": label,
        "law": law,
        "r_init": r_init,
        "r_tail_mean": r_mean_tail,
        "r_tail_std": r_std_tail,
        "r_selected": r_selected,
        "wall_s": wall,
        "final": fin,
        "post_lock_120": cap_lock,
        "history": history,
    }
    return summary, th_lock, om_lock, K_lock


def make_figures(landscape: list[dict], runs: dict[str, dict], fig_dir: Path) -> list[str]:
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

    # Figure 5: Parameter-free Coherence Capital Landscape vs r
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.0), dpi=160)
    rs = [d["r_clr"] for d in landscape]

    def norm01(vals):
        arr = np.array(vals, dtype=float)
        mx = float(np.max(arr))
        return arr / mx if mx > 0 else arr

    ax1.axvspan(4.18, 4.40, color="#3fb950", alpha=0.16, label="Locked-ring edge [4.18, 4.40]")
    ax1.axvline(4.1993, color="#ff7b72", linestyle=":", lw=1.8, label=r"$r_{\mathrm{BKT}} = 4.20$")
    ax1.plot(rs, norm01([d["C_shear"] for d in landscape]), "o-", color="#58a6ff", lw=2.2, label=r"$C_{\mathrm{shear}} = R \cdot \langle T_2 \rangle / \langle S \rangle$")
    ax1.plot(rs, norm01([d["C_Eshear"] for d in landscape]), "s-", color="#d2a8ff", lw=2.0, label=r"$C_{E} = R \cdot \langle E_{\mathrm{2nd}} \rangle / \langle S \rangle$")
    ax1.plot(rs, norm01([d["C_flux"] for d in landscape]), "^-", color="#3fb950", lw=2.0, label=r"$C_{\mathrm{flux}} = R \cdot \langle |W_h| \rangle$")
    ax1.plot(rs, norm01([d["C_metric"] for d in landscape]), "d--", color="#f0883e", lw=2.0, label=r"$C_{\mathrm{metric}} = M(1 - M)$")
    ax1.set_xlabel(r"CLR drive $r = \eta / \lambda$")
    ax1.set_ylabel("Normalized Parameter-Free Coherence Capital")
    ax1.set_title("Where Parameter-Free Geometric Capitals Peak (Zero Tuning)", fontweight="bold")
    ax1.grid(True, alpha=0.4)
    ax1.legend(loc="upper right", fontsize=8.0)

    # Panel 2: Autonomous two-sided r(t) convergence trajectories!
    ax2.axhspan(4.18, 4.40, color="#3fb950", alpha=0.16, label="Ring-trapping band [4.18, 4.40]")
    ax2.axhline(4.1993, color="#ff7b72", linestyle=":", lw=1.6, label=r"$r_{\mathrm{BKT}} = 4.20$")
    styles = [
        ("metric_from_3.0", "#f0883e", "-",  "M29B Metric M(1-M): r(0)=3.0"),
        ("metric_from_7.0", "#f0883e", "--", "M29B Metric M(1-M): r(0)=7.0"),
        ("phase_p2_from_3.0", "#58a6ff", "-",  "Phase R²(1-R): r(0)=3.0"),
        ("phase_p2_from_7.0", "#58a6ff", "--", "Phase R²(1-R): r(0)=7.0"),
        ("phase_p3_from_3.0", "#3fb950", "-",  "Phase R³(1-R): r(0)=3.0"),
        ("phase_p3_from_7.0", "#3fb950", "--", "Phase R³(1-R): r(0)=7.0"),
    ]
    for key, col, ls, lab in styles:
        if key in runs:
            h = runs[key]["history"]
            ax2.plot([x["t"] for x in h], [x["r_t"] for x in h], color=col, linestyle=ls, lw=2.1, label=lab)
    ax2.set_xlabel("Simulation time $t$")
    ax2.set_ylabel("Autonomous $r(t)$ (no target $r$ in ODE)")
    ax2.set_title("Two-Sided Autonomous Self-Regulation of $r(t)$", fontweight="bold")
    ax2.set_ylim(2.8, 7.3)
    ax2.grid(True, alpha=0.4)
    ax2.legend(loc="upper right", fontsize=7.6)

    fig.tight_layout()
    p5 = fig_dir / "fig5_zero_knob_capital_landscape_and_autonomous_r.png"
    fig.savefig(p5)
    plt.close(fig)
    return [str(p5)]


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"

    lat = build_diamond_lattice(L=10, a_lat=1.0)
    th0, om0 = deterministic_zero_topology_wave_bath(lat, amp_omega=3.2, n_modes=24, phase_offset=0.13)

    # Part 1: Static parameter-free Coherence Capital landscape
    landscape = run_landscape_scan(lat, th0, om0)

    # Part 2: Autonomous two-sided dynamical r(t) convergence (ZERO target r!)
    print("\n=== Part 2: Zero-Knob Autonomous r(t) Convergence from Below (r=3.0) & Above (r=7.0) ===")
    run_specs = [
        ("metric_from_3.0",   "metric_balance", 3.0),
        ("metric_from_7.0",   "metric_balance", 7.0),
        ("phase_p1_from_3.0", "phase_p1",       3.0),
        ("phase_p1_from_7.0", "phase_p1",       7.0),
        ("phase_p2_from_3.0", "phase_p2",       3.0),
        ("phase_p2_from_7.0", "phase_p2",       7.0),
        ("phase_p3_from_3.0", "phase_p3",       3.0),
        ("phase_p3_from_7.0", "phase_p3",       7.0),
    ]
    runs = {}
    saved_fields = {}
    for label, law, r_init in run_specs:
        summary, th_f, om_f, K_f = run_autonomous_r_trajectory(label, law, r_init, lat, th0, om0)
        runs[label] = summary
        saved_fields[f"{label}_theta"] = th_f
        saved_fields[f"{label}_K"] = K_f

    out_json = res_dir / "exp_lp004_self_regulating_r.json"
    out_json.write_text(json.dumps({"part1_landscape": landscape, "part2_autonomous_r": runs}, indent=2))
    np.savez_compressed(res_dir / "exp_lp004_autonomous_fields.npz", **saved_fields)
    figs = make_figures(landscape, runs, fig_dir)
    print(f"\nSaved EXP-LP-004 JSON to: {out_json}")
    print("Generated figure:", figs[0])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Universality Stress-Test of the Parameter-Free Coherence Capital Spire (EXP-LP-005).

Truth-serum test: In EXP-LP-004, three independent zero-knob geometric Coherence Capitals
(C_shear, C_Eshear, C_p2) all peaked at r = 4.18 (K* ≈ 0.605, right next to K_BKT = 2/π = 0.637).
Is that peak a genuine universal geometric extremum of 3D diamond + Bessel CLR, OR a
finite-size / parameter coincidence?

Tests 8 independent parameter conditions across r in [4.00, 4.08, 4.14, 4.18, 4.22, 4.28, 4.35, 4.45, 4.65, 5.00]:
  1. baseline_L10      : L=10, amp=3.2, γ=0.25, η_K=0.6, phase=0.13
  2. volume_L8         : L=8,  amp=3.2, γ=0.25, η_K=0.6, phase=0.13
  3. volume_L12        : L=12, amp=3.2, γ=0.25, η_K=0.6, phase=0.13
  4. alt_bath_L10      : L=10, amp=3.2, γ=0.25, η_K=0.6, phase=0.61
  5. colder_amp2.4     : L=10, amp=2.4, γ=0.25, η_K=0.6, phase=0.13
  6. hotter_amp4.4     : L=10, amp=4.4, γ=0.25, η_K=0.6, phase=0.13
  7. weak_damp_g0.12   : L=10, amp=3.2, γ=0.12, η_K=0.6, phase=0.13
  8. strong_damp_g0.50 : L=10, amp=3.2, γ=0.50, η_K=0.6, phase=0.13
  9. slow_clr_eta0.30  : L=10, amp=3.2, γ=0.25, η_K=0.3, phase=0.13

Runs across 6 parallel worker processes on Apple Silicon ($0.00 local).
Saves complete JSON dataset + universality comparison figure (`fig6_capital_spire_universality.png`).
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import math
import time
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from diamond_lattice import build_diamond_lattice
from inertial_clr_engine import (
    bulk_clr_equilibrium,
    deterministic_zero_topology_wave_bath,
    step_rk4,
)
from exp_lp004_self_regulating_r import compute_parameter_free_capitals


R_GRID = [4.00, 4.08, 4.14, 4.18, 4.22, 4.28, 4.35, 4.45, 4.65, 5.00]


def _eval_one_point(task: tuple) -> dict:
    sweep_name, L, amp, gamma, eta_K, phase_offset, r_val, T_total = task
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    th, om = deterministic_zero_topology_wave_bath(lat, amp_omega=amp, n_modes=24, phase_offset=phase_offset)
    K_eq = bulk_clr_equilibrium(r_val)
    K_init = max(K_eq, 0.35)
    K = np.full(lat.n_bonds, K_init, dtype=np.float64)
    n_steps = int(round(T_total / 0.02))
    step_rk4(th, om, K, lat.bond_u, lat.bond_v, dt=0.02, n_steps=n_steps, I0=1.0, gamma=gamma, eta_K=eta_K, r_clr=r_val, K_floor=1e-12)
    cap = compute_parameter_free_capitals(th, K, lat)
    cap["sweep"] = sweep_name
    cap["r_clr"] = r_val
    cap["K_eq"] = K_eq
    return cap


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    res_dir = base_dir / "results" / "kz_pilot_2026-12-01"
    fig_dir = base_dir / "figures"
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    sweeps = [
        ("baseline_L10",      10, 3.2, 0.25, 0.60, 0.13, 180.0),
        ("volume_L8",          8, 3.2, 0.25, 0.60, 0.13, 180.0),
        ("volume_L12",        12, 3.2, 0.25, 0.60, 0.13, 180.0),
        ("alt_bath_L10",      10, 3.2, 0.25, 0.60, 0.61, 180.0),
        ("colder_amp2.4",     10, 2.4, 0.25, 0.60, 0.13, 180.0),
        ("hotter_amp4.4",     10, 4.4, 0.25, 0.60, 0.13, 180.0),
        ("weak_damp_g0.12",   10, 3.2, 0.12, 0.60, 0.13, 180.0),
        ("strong_damp_g0.50", 10, 3.2, 0.50, 0.60, 0.13, 180.0),
        ("slow_clr_eta0.30",  10, 3.2, 0.25, 0.30, 0.13, 180.0),
    ]

    # Warm up Numba cache once in main process before spawning workers
    _ = _eval_one_point(("warmup", 4, 2.0, 0.25, 0.60, 0.13, 4.20, 1.0))

    tasks = []
    for name, L, amp, gamma, eta_K, ph, T_tot in sweeps:
        for r_val in R_GRID:
            tasks.append((name, L, amp, gamma, eta_K, ph, r_val, T_tot))

    t0 = time.perf_counter()
    print(f"=== EXP-LP-005: Running {len(tasks)} points across {len(sweeps)} sweeps (6 workers) ===")
    by_sweep: dict[str, list[dict]] = {s[0]: [] for s in sweeps}

    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(_eval_one_point, t) for t in tasks]
        done_cnt = 0
        for fut in as_completed(futs):
            res = fut.result()
            by_sweep[res["sweep"]].append(res)
            done_cnt += 1
            if done_cnt % 15 == 0 or done_cnt == len(tasks):
                print(f"  Progress: {done_cnt}/{len(tasks)} points ({time.perf_counter() - t0:.1f}s)")

    for name in by_sweep:
        by_sweep[name].sort(key=lambda d: d["r_clr"])

    # Compute peak summary table
    print("\n=== UNIVERSALITY SUMMARY TABLE (Zero-Knob Peak Locations r_peak & Bulk K*(r_peak)) ===")
    print(f"  Reference: r_BKT = 4.1993, K_BKT = 2/π = {2.0/math.pi:.4f}\n")
    cap_names = ["C_shear", "C_Eshear", "C_flux", "C_p2", "C_metric"]
    peak_summary: dict[str, dict] = {}
    for name, L, amp, gamma, eta_K, ph, _ in sweeps:
        rows = by_sweep[name]
        p_info = {}
        line = f"  {name:18s} |"
        for cn in cap_names:
            best = max(rows, key=lambda d: d[cn])
            p_info[cn] = {
                "r_peak": best["r_clr"],
                "K_eq_peak": best["K_eq"],
                "val": best[cn],
                "rings": best["n_rings"],
                "R_order": best["R_order"],
            }
            line += f" {cn}={best['r_clr']:.2f}(K*={best['K_eq']:.2f},nR={best['n_rings']:2d}) |"
        peak_summary[name] = p_info
        print(line)

    # Aggregate universality stats across all 9 sweeps
    agg = {}
    print("\n=== AGGREGATE ACROSS ALL 9 INDEPENDENT SWEEPS ===")
    for cn in cap_names:
        rs_p = [peak_summary[s[0]][cn]["r_peak"] for s in sweeps]
        ks_p = [peak_summary[s[0]][cn]["K_eq_peak"] for s in sweeps]
        r_m, r_s = float(np.mean(rs_p)), float(np.std(rs_p))
        k_m, k_s = float(np.mean(ks_p)), float(np.std(ks_p))
        agg[cn] = {
            "r_mean": r_m, "r_std": r_s, "r_min": min(rs_p), "r_max": max(rs_p),
            "K_mean": k_m, "K_std": k_s,
            "rel_diff_from_2_over_pi": (k_m - 2.0 / math.pi) / (2.0 / math.pi),
        }
        print(
            f"  {cn:10s}: r_peak = {r_m:.3f} ± {r_s:.3f} (range [{min(rs_p):.2f}, {max(rs_p):.2f}]) | "
            f"K*(r_peak) = {k_m:.3f} ± {k_s:.3f}  (vs 2/π = {2/math.pi:.3f}, Δ = {agg[cn]['rel_diff_from_2_over_pi']*100:+.1f}%)"
        )

    out_json = res_dir / "exp_lp005_spire_universality.json"
    out_json.write_text(json.dumps({
        "r_grid": R_GRID,
        "sweeps": by_sweep,
        "peak_summary": peak_summary,
        "aggregate": agg,
    }, indent=2))

    # Plot Figure 6: Universality of C_shear, C_Eshear, and r_peak distribution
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=160)
    colors = ["#58a6ff", "#3fb950", "#f0883e", "#d2a8ff", "#79c0ff", "#ff7b72", "#e3b341", "#56d364", "#bc8cff"]

    ax1.axvline(4.1993, color="#ff7b72", linestyle=":", lw=2.0, label=r"$r_{\mathrm{BKT}} = 4.20$ ($K^*=2/\pi$)")
    for idx, (name, *_rest) in enumerate(sweeps):
        rows = by_sweep[name]
        xs = [d["r_clr"] for d in rows]
        ys = np.array([d["C_shear"] for d in rows], dtype=float)
        if np.max(ys) > 0:
            ys = ys / np.max(ys)
        ax1.plot(xs, ys, "o-", color=colors[idx % len(colors)], lw=1.8, ms=4.5, alpha=0.9, label=name)
    ax1.set_xlabel(r"CLR drive $r = \eta / \lambda$")
    ax1.set_ylabel(r"Normalized $C_{\mathrm{shear}}(r) = R \cdot \langle T_2 \rangle / \langle S \rangle$")
    ax1.set_title("Spire Universality Across L, Energy, Damping, & CLR Speed", fontweight="bold")
    ax1.grid(True, alpha=0.4)
    ax1.legend(loc="upper right", fontsize=7.6, ncol=2)

    # Panel 2: Peak K*(r_peak) vs 2/pi across all 9 sweeps
    y_pos = np.arange(len(sweeps))
    ax2.axvline(2.0 / math.pi, color="#ff7b72", linestyle=":", lw=2.2, label=r"$K_{\mathrm{BKT}} = 2/\pi = 0.637$")
    ax2.scatter([peak_summary[s[0]]["C_shear"]["K_eq_peak"] for s in sweeps], y_pos + 0.14,
                s=65, color="#58a6ff", marker="o", label=r"$K^*(\arg\max C_{\mathrm{shear}})$")
    ax2.scatter([peak_summary[s[0]]["C_Eshear"]["K_eq_peak"] for s in sweeps], y_pos,
                s=65, color="#d2a8ff", marker="s", label=r"$K^*(\arg\max C_{E})$")
    ax2.scatter([peak_summary[s[0]]["C_p2"]["K_eq_peak"] for s in sweeps], y_pos - 0.14,
                s=65, color="#3fb950", marker="^", label=r"$K^*(\arg\max C_{p2})$")
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([s[0] for s in sweeps])
    ax2.set_xlabel(r"Bulk coupling $K^*(r_{\mathrm{peak}})$ at Capital Maximum")
    ax2.set_title(r"Does Capital Maximization Pin $K^*$ Near $2/\pi$ Universally?", fontweight="bold")
    ax2.set_xlim(0.0, 1.35)
    ax2.grid(True, axis="x", alpha=0.4)
    ax2.legend(loc="lower right", fontsize=8.0)

    fig.tight_layout()
    fig_path = fig_dir / "fig6_capital_spire_universality.png"
    fig.savefig(fig_path)
    plt.close(fig)
    print(f"\nSaved EXP-LP-005 JSON: {out_json}")
    print(f"Saved Figure 6: {fig_path}")


if __name__ == "__main__":
    main()

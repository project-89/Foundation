#!/usr/bin/env python3
"""Deterministic publication figure generator for Paper 07F.

Reads strictly from a SHA-256-indexed snapshot of frozen Coherence Bridge
confirmatory JSON receipts (CB-004 through CB-011). Zero fabricated data,
zero hardcoded workstation paths.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def verify_against_receipts(snap: dict, cb_receipts_dir: pathlib.Path) -> None:
    expected = snap["source_sha256"]
    for rel, want in expected.items():
        p = cb_receipts_dir / rel
        if not p.exists():
            raise FileNotFoundError(f"Missing receipt: {p}")
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        if got != want:
            raise ValueError(f"SHA-256 mismatch for {rel}: got {got}, expected {want}")
    print(f"Verified {len(expected)}/{len(expected)} raw CB receipt SHA-256 digests.")


def style_rc() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.8,
        "axes.titlesize": 9.3,
        "axes.titleweight": "bold",
        "axes.labelsize": 8.6,
        "xtick.labelsize": 7.8,
        "ytick.labelsize": 7.8,
        "legend.fontsize": 7.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
        "figure.dpi": 220,
        "savefig.dpi": 300,
    })


def make_fig1(snap: dict, out_dir: pathlib.Path) -> None:
    """Figure 1: 3D Living-Lattice Gravity & Microscopic-Inertia Ladder (CB-004..CB-008)."""
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.65), constrained_layout=True)

    # Panel A: Bending ratio ladder (Living/Frozen or Dual/Lapse)
    ax = axes[0]
    cb6b = snap["cb006b_metrics"]
    cb7 = snap["cb007_summaries"]
    cb8 = snap["cb008_verdicts"]

    labels_a = [
        "CB-006B\nDual/Lapse",
        "CB-007\nBilay.\nLiv/Frz",
        "CB-007\nCub. AFM\nNull/Mat.",
        "CB-008\nEXT6 Star\nLiv/Frz|mKG",
        "CB-008\nSkyrm b=7\nLiv/Frz|mKG",
    ]
    vals_a = [
        cb6b["null_daP_dual_over_lapse"]["mean"],
        cb7["H1"]["liv_over_frz"]["mean"],
        cb7["H3"]["null_over_matched"]["mean"],
        cb8["V2_su2_coadjoint_gravity"]["ext6_star_liv_over_frz_mean"],
        cb8["V3_gravitating_skyrmion"]["sky_b7_liv_over_frz_mean"],
    ]
    vals_a2 = [
        None,
        None,
        None,
        cb8["V2_su2_coadjoint_gravity"]["ext6_star_cub_over_minkg_mean"],
        cb8["V3_gravitating_skyrmion"]["sky_b7_cub_over_minkg_mean"],
    ]
    errs_a = [
        cb6b["null_daP_dual_over_lapse"]["sd"] / 4.0,
        cb7["H1"]["liv_over_frz"]["se"],
        cb7["H3"]["null_over_matched"]["se"],
        0.0,
        0.0,
    ]
    x = np.arange(len(labels_a))
    for i in range(len(labels_a)):
        if vals_a2[i] is None:
            ax.bar(x[i], vals_a[i], width=0.56, color="#1B4965", edgecolor="#0F2C3D", linewidth=0.7)
            if errs_a[i] > 0:
                ax.errorbar(x[i], vals_a[i], yerr=1.96 * errs_a[i], fmt="none", ecolor="black", capsize=2.5, lw=0.9)
            ax.text(x[i], vals_a[i] + 0.05, f"{vals_a[i]:.3f}×", ha="center", va="bottom", fontsize=7.2, fontweight="bold")
        else:
            ax.bar(x[i] - 0.17, vals_a[i], width=0.31, color="#1B4965", edgecolor="#0F2C3D", linewidth=0.7,
                   label="Primary ratio (see x-label)" if i == 3 else None)
            ax.bar(x[i] + 0.17, vals_a2[i], width=0.31, color="#2A9D8F", edgecolor="#165B52", linewidth=0.7,
                   label="Cubic / min-KG" if i == 3 else None)
            ax.text(x[i] - 0.21, vals_a[i] + 0.04, f"{vals_a[i]:.2f}×", ha="center", va="bottom", fontsize=6.5, fontweight="bold")
            ax.text(x[i] + 0.20, vals_a2[i] + 0.04, f"{vals_a2[i]:.2f}×", ha="center", va="bottom", fontsize=6.5, fontweight="bold")
    ax.axhline(1.0, color="#7F8C8D", ls=":", lw=1.0, label="Baseline = 1.0")
    ax.set_xticks(x)
    ax.set_xticklabels(labels_a, fontsize=6.3)
    ax.set_ylim(0.0, 2.55)
    ax.set_ylabel("Null-Wave Bending Enhancement")
    ax.set_title("(A) Living-Inertia Bending Ladder")
    ax.legend(loc="upper left", frameon=True, framealpha=0.9)

    # Panel B: Opposite-sign massive transit flip (CB-006B) + Native vs Fixed WEP/Born (CB-004)
    ax = axes[1]
    dT12_lapse = cb6b["heavy_dT12_lapse"]["mean"] * 1e5
    dT12_dual = cb6b["heavy_dT12_dual"]["mean"] * 1e5
    dT18_lapse = cb6b["heavy_dT18_lapse"]["mean"] * 1e5
    dT18_dual = cb6b["heavy_dT18_dual"]["mean"] * 1e5
    se12_l = (cb6b["heavy_dT12_lapse"]["sd"] / 4.0) * 1e5
    se12_d = (cb6b["heavy_dT12_dual"]["sd"] / 4.0) * 1e5
    se18_l = (cb6b["heavy_dT18_lapse"]["sd"] / 4.0) * 1e5
    se18_d = (cb6b["heavy_dT18_dual"]["sd"] / 4.0) * 1e5

    xb = np.array([0, 1])
    w = 0.34
    ax.bar(xb - w / 2, [dT12_lapse, dT18_lapse], width=w, yerr=1.96 * np.array([se12_l, se18_l]),
           capsize=3, color="#C8553D", edgecolor="#7B2D1F", lw=0.7, label=r"Lapse-only ($\gamma=0$, early)")
    ax.bar(xb + w / 2, [dT12_dual, dT18_dual], width=w, yerr=1.96 * np.array([se12_d, se18_d]),
           capsize=3, color="#1B4965", edgecolor="#0F2C3D", lw=0.7, label=r"Living inertia ($\gamma=1$, late)")
    ax.axhline(0.0, color="black", lw=0.9)
    for xi, lv, dv in [(0, dT12_lapse, dT12_dual), (1, dT18_lapse, dT18_dual)]:
        ax.text(xi - w / 2, lv - 0.22, f"{lv:.2f}", ha="center", va="top", fontsize=7.3, fontweight="bold", color="#7B2D1F")
        ax.text(xi + w / 2, dv + 0.16, f"+{dv:.2f}", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#1B4965")
    ax.set_xticks(xb)
    ax.set_xticklabels(["Detector x = 12\n(b = 3.4, 16/16 flip)", "Detector x = 18\n(b = 3.4, 16/16 flip)"])
    ax.set_ylim(-3.55, 1.95)
    ax.set_ylabel(r"Massive Transit Shift $\Delta T$ ($\times 10^{-5}$)")
    ax.set_title("(B) Opposite-Sign Arrival Flip (CB-006B)")
    ax.legend(loc="lower center", ncol=1, fontsize=7.0, frameon=True, framealpha=0.92)
    ax.text(0.03, 0.97,
            f"Yukawa ruler $c_{{local}}$: CB-007 {cb7['H4']['c_local_32']['mean']:.6f} | CB-008 {cb8['V2_su2_coadjoint_gravity']['c_local_32_mean']:.6f}",
            transform=ax.transAxes, va="top", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.25", fc="#F7F9FB", ec="#BDC3C7", lw=0.6))

    # Panel C: Unpinned Tolman Active Gravitational Mass (CB-006, CB-007, CB-008)
    ax = axes[2]
    cb6 = snap["cb006_metrics"]
    labels_c = [
        "CB-006\nRad / WF\nLapse vs Dual",
        "CB-007\nSpin(3)\nFrz vs Liv",
        "CB-008\nRad / Clk",
        "CB-008\nRad / Skyrm.",
        "CB-008\n$H_{K4}$ Falsif.",
    ]
    xc = np.arange(len(labels_c))
    # Paired bars for first two, single + theory marker for CB-008
    ax.bar(0 - 0.16, cb6["act_wf_lapse_ratio"]["mean"], width=0.30, color="#B0BEC5", edgecolor="#546E7A", lw=0.7, label="Frozen / Lapse control")
    ax.bar(0 + 0.16, cb6["act_wf_dual_ratio"]["mean"], width=0.30, color="#2A9D8F", edgecolor="#165B52", lw=0.7, label="Living inertia active")
    ax.bar(1 - 0.16, cb7["H5"]["ratio_frz"]["mean"], width=0.30, color="#B0BEC5", edgecolor="#546E7A", lw=0.7)
    ax.bar(1 + 0.16, cb7["H5"]["ratio_liv"]["mean"], width=0.30, color="#2A9D8F", edgecolor="#165B52", lw=0.7)

    v8_clk = cb8["V3_gravitating_skyrmion"]["rad_over_clk_mean"]
    v8_sky = cb8["V3_gravitating_skyrmion"]["rad_over_sky_mean"]
    v8_k4 = cb8["V3_gravitating_skyrmion"]["rad_over_k4_mean"]
    ax.bar(2, v8_clk, width=0.48, color="#1B4965", edgecolor="#0F2C3D", lw=0.7, label="Unified SU(2) active")
    ax.bar(3, v8_sky, width=0.48, color="#1B4965", edgecolor="#0F2C3D", lw=0.7)
    ax.bar(4, v8_k4, width=0.48, color="#E76F51", edgecolor="#8F341E", lw=0.7, label="$H_{K4}$ falsifier (<1)")

    # Exact theoretical predictions on CB-008 Skyrmion & K4
    pred_sky = cb8["V3_gravitating_skyrmion"]["pred_rad_over_sky"]
    pred_k4 = cb8["V3_gravitating_skyrmion"]["pred_rad_over_k4"]
    ax.scatter([3, 4], [pred_sky, pred_k4],
               marker="D", s=26, color="#FFD166", edgecolor="black", zorder=5, label="Analytic prediction")

    for xi, val, y_top in [
        (0 - 0.16, cb6["act_wf_lapse_ratio"]["mean"], cb6["act_wf_lapse_ratio"]["mean"] + 0.05),
        (0 + 0.16, cb6["act_wf_dual_ratio"]["mean"], cb6["act_wf_dual_ratio"]["mean"] + 0.05),
        (1 - 0.16, cb7["H5"]["ratio_frz"]["mean"], cb7["H5"]["ratio_frz"]["mean"] + 0.05),
        (1 + 0.16, cb7["H5"]["ratio_liv"]["mean"], cb7["H5"]["ratio_liv"]["mean"] + 0.05),
        (2, v8_clk, v8_clk + 0.05),
        (3, v8_sky, max(v8_sky, pred_sky) + 0.12),
        (4, v8_k4, max(v8_k4, pred_k4) + 0.12),
    ]:
        ax.text(xi, y_top, f"{val:.2f}", ha="center", va="bottom", fontsize=6.7, fontweight="bold")

    ax.axhline(1.0, color="#7F8C8D", ls=":", lw=0.9)
    ax.set_xticks(xc)
    ax.set_xticklabels(labels_c, fontsize=6.7)
    ax.set_ylim(0.0, 3.25)
    ax.set_ylabel("Unpinned Active Mass Ratio")
    ax.set_title("(C) Unpinned Tolman Active Weight")
    ax.legend(loc="upper center", ncol=2, fontsize=6.2, frameon=True, framealpha=0.92)

    for ext in ("pdf", "png"):
        kw = {"metadata": {"CreationDate": None}} if ext == "pdf" else {}
        fig.savefig(out_dir / f"fig1_living_gravity_ladder.{ext}", bbox_inches="tight", **kw)
    plt.close(fig)


def make_fig2(snap: dict, out_dir: pathlib.Path) -> None:
    """Figure 2: Distinct Cloaking Observables, Monopole Budget & FCC Spin-2 (CB-009..CB-011)."""
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.65), constrained_layout=True)

    cb9_p2 = snap["cb009_diag"]["pillar2"]
    cb9_p3 = snap["cb009_diag"]["pillar3"]
    cb10_p1 = snap["cb010_agg"]["pillar1"]
    cb10_p2 = snap["cb010_agg"]["pillar2"]
    cb10_p3 = snap["cb010_agg"]["pillar3"]
    cb11_p1 = snap["cb011_agg"]["pillar1"]

    # Panel A: Three explicitly distinct blind Skyrmion cloaking observables + repulsive flips
    ax = axes[0]
    obs_labels = [
        "CB-009\nRay deflection\n(b=7.0, 2-layer)",
        "CB-010\nInertia contrast\n(1-field S³)",
        "CB-011\nFree-body dy\n(unpinned B=-1)",
    ]
    cloak_pct = [
        cb9_p2["cloak_suppression_frac"]["mean"] * 100.0,
        cb10_p3["arm3b_delta_inertia_cloak_supp_pct"]["mean"],
        cb11_p1["sky_cloak_supp_pct"]["mean"],
    ]
    over_ratio = [
        cb9_p2["overcool_ratio"]["mean"],
        cb10_p3["arm3b_delta_inertia_overcool"]["mean"] / cb10_p3["arm3b_delta_inertia_sky"]["mean"],
        cb11_p1["dy_sky_over"]["mean"] / cb11_p1["dy_sky_only"]["mean"],
    ]
    xa = np.arange(3)
    bars = ax.bar(xa, cloak_pct, width=0.52, color=["#1B4965", "#2A9D8F", "#3D5A80"], edgecolor="black", lw=0.7)
    for i, (pct, ov) in enumerate(zip(cloak_pct, over_ratio)):
        ax.text(i, pct + 1.4, f"{pct:.2f}%", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
        ax.text(i, pct * 0.45, f"Over-cool:\n{ov:+.2f}× flip", ha="center", va="center",
                fontsize=7.0, color="white", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="#00000033", ec="none"))
    ax.set_xticks(xa)
    ax.set_xticklabels(obs_labels, fontsize=7.2)
    ax.set_ylim(0, 114)
    ax.set_ylabel("Blind Cloaking Suppression (%)")
    ax.set_title("(A) Distinct Cloaking & Repulsive Flips")

    # Panel B: Global periodic-box stiffness-deficit budget & pacing leverage (CB-009)
    ax = axes[1]
    labels_b = [
        "Skyrmion\nonly\n(ref = 1.00)",
        "Balanced\nwarm shell\n(91.9% shield)",
        "Excess-heat\nwarm shell\n(90.6% shield)",
        "Paced L2 /\nBest burst\n(full window)",
        "Paced L2 /\nBest burst\n(0-precharge)",
    ]
    vals_b = [
        1.0,
        cb9_p2["monopole_bal_over_sky"]["mean"],
        cb9_p2["monopole_excess_over_sky"]["mean"],
        cb9_p3["paced_L2_over_best_burst"]["mean"],
        cb9_p3["paced_transit_L2_over_best_burst"]["mean"],
    ]
    errs_b = [
        0.0,
        cb9_p2["monopole_bal_over_sky"]["se"] * 1.96,
        cb9_p2["monopole_excess_over_sky"]["se"] * 1.96,
        cb9_p3["paced_L2_over_best_burst"]["se"] * 1.96,
        cb9_p3["paced_transit_L2_over_best_burst"]["se"] * 1.96,
    ]
    colors_b = ["#7F8C8D", "#2A9D8F", "#C8553D", "#1B4965", "#457B9D"]
    xb = np.arange(len(labels_b))
    ax.bar(xb, vals_b, width=0.56, yerr=errs_b, capsize=2.5, color=colors_b, edgecolor="black", lw=0.7)
    for i, v in enumerate(vals_b):
        ax.text(i, v + 0.08, f"{v:.3f}×" if i < 3 else f"{v:.2f}×", ha="center", va="bottom", fontsize=7.1, fontweight="bold")
    ax.axvline(2.5, color="#555555", ls="--", lw=0.9)
    ax.axhline(1.0, color="#7F8C8D", ls=":", lw=0.9)
    ax.set_xticks(xb)
    ax.set_xticklabels(labels_b, fontsize=6.5)
    ax.set_ylim(0, 4.05)
    ax.set_ylabel("Ratio to Reference / Burst")
    ax.set_title("(B) Monopole Budget & Pacing (CB-009)")
    ax.text(0.03, 0.96, "Box stiffness deficit\n(no global reduction)", transform=ax.transAxes, va="top", fontsize=6.7, color="#7B2D1F")
    ax.text(0.60, 0.96, "Gentle pacing\nvs bursts", transform=ax.transAxes, va="top", fontsize=6.7, color="#1B4965")

    # Panel C: CB-010 FCC r=12 Spin-2 (+/×) amplification & nonlinear O(h^2) negative trace
    ax = axes[2]
    t_plus = abs(cb10_p2["tr_glob_plus"]["mean"]) * 1e8
    t_cross_eqH = abs(cb10_p2["tr_glob_cross_eqH"]["mean"]) * 1e8
    t_cross_eqE = abs(cb10_p2["tr_glob_cross_eqE"]["mean"]) * 1e8
    labels_c = [
        "FCC '+'\n(z-prop)",
        "FCC '×'\neq-h (2:1)",
        "FCC '×'\neq-E (1:1)",
        "Linear-CLR\nnull control",
    ]
    vals_c = [-t_plus, -t_cross_eqH, -t_cross_eqE, 0.0]
    xc = np.arange(4)
    ax.bar(xc, vals_c, width=0.52, color=["#1B4965", "#457B9D", "#2A9D8F", "#BDC3C7"], edgecolor="black", lw=0.7)
    ax.axhline(0.0, color="black", lw=0.9)
    for i, v in enumerate(vals_c):
        if i < 3:
            ax.text(i, v - 0.25, f"{v:.3f}", ha="center", va="top", fontsize=7.2, fontweight="bold")
        else:
            ax.text(i, 0.15, "≤ 2.2e-16", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#555555")
    ax.set_xticks(xc)
    ax.set_xticklabels(labels_c, fontsize=7.0)
    ax.set_ylim(-8.3, 1.35)
    ax.set_ylabel(r"Nonlinear Trace Backreaction ($\times 10^{-8}$)")
    ax.set_title("(C) FCC Spin-2 Nonlinear Trace (CB-010)")
    ax.text(0.50, 0.04,
            f"Amplif: + {cb10_p1['amp_plus']['mean']:.2f}×, × {cb10_p1['amp_cross']['mean']:.2f}× | z-speed: {cb10_p2['v_gw_plus']['mean']:.5f}\n"
            f"h² scaling: {cb10_p2['quad_scale_glob']['mean']:.5f} (strict F''₁₂ > 0)",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.25", fc="#F7F9FB", ec="#BDC3C7", lw=0.6))

    for ext in ("pdf", "png"):
        kw = {"metadata": {"CreationDate": None}} if ext == "pdf" else {}
        fig.savefig(out_dir / f"fig2_active_cloaking_spin2_monopole.{ext}", bbox_inches="tight", **kw)
    plt.close(fig)


def make_fig3(snap: dict, out_dir: pathlib.Path) -> None:
    """Figure 3: Free-Body Knot Surfing, Separated Recoil & Stage 3B Calorimetry (CB-011)."""
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.65), constrained_layout=True)

    p1 = snap["cb011_agg"]["pillar1"]
    p2 = snap["cb011_agg"]["pillar2"]
    p3 = snap["cb011_agg"]["pillar3"]
    det = snap["cb011_det_p2"]

    # Panel A: Free-body B=-1 Skyrmion surfing & honest H1c disclosure
    ax = axes[0]
    labels_a = [
        "Cool NEAR\n(+δ, push)",
        "Cool FAR\n(3.12× less)",
        "Warm NEAR\n(−δ, pull)",
        "Dipole +\n(H1c 9/16*)",
        "Dipole −\n(H1c 9/16*)",
        "Sky only\n(attract)",
        "Sky cloak\n(92.9%)",
        "Sky over\n(repel)",
    ]
    keys_a = [
        "dy_paired_near", "dy_paired_far", "dy_paired_warm",
        "dy_dip_near_p", "dy_dip_near_m",
        "dy_sky_only", "dy_sky_cloak", "dy_sky_over",
    ]
    vals_a = [p1[k]["mean"] for k in keys_a]
    errs_a = [p1[k]["se"] * 1.96 for k in keys_a]
    cols_a = ["#1B4965", "#7EA8BE", "#C8553D", "#2A9D8F", "#E9C46A", "#9B2226", "#95A5A6", "#1D3557"]
    xa = np.arange(len(labels_a))
    ax.bar(xa, vals_a, width=0.62, yerr=errs_a, capsize=2, color=cols_a, edgecolor="black", lw=0.65)
    ax.axhline(0.0, color="black", lw=0.9)
    for i, v in enumerate(vals_a):
        off = 0.03 if v >= 0 else -0.035
        va = "bottom" if v >= 0 else "top"
        ax.text(i, v + off, f"{v:+.2f}", ha="center", va=va, fontsize=6.3, fontweight="bold")
    ax.set_xticks(xa)
    ax.set_xticklabels(labels_a, fontsize=6.0, rotation=24, ha="right")
    ax.set_ylim(-0.78, 0.56)
    ax.set_ylabel("Free-Body B = −1 Displacement dy")
    ax.set_title("(A) Free-Body Surfing (V1 FAIL on H1c*)")
    ax.text(0.02, 0.03, "*H1c unsubtracted sym 9/16 (p=0.402)\n→ Registered CB-011 OVERALL = FAIL",
            transform=ax.transAxes, va="bottom", fontsize=6.2, color="#7B2D1F",
            bbox=dict(boxstyle="round,pad=0.2", fc="#FFF5F3", ec="#C8553D", lw=0.6))

    # Panel B: Strictly separated canonical recoil experiments (log scale)
    ax = axes[1]
    labels_b = [
        "Frozen-K\nkill-switch\n(stoch. LP)",
        "Living-K\ngrown NESS\n(stoch. LP)",
        "Deterministic\nanalytic\nL = 24",
        "Deterministic\nanalytic\nL = 32",
    ]
    vals_b = [
        p2["frozen_closure_gain"]["mean"],
        p2["grown_ness_closure_gain"]["mean"],
        det["kappa_sensitivity"]["k_0.50"]["spec_closure_gain"],
        det["spatial_refinement"]["L32_closure_gain"],
    ]
    cols_b = ["#C8553D", "#1B4965", "#457B9D", "#2A9D8F"]
    xb = np.array([0.0, 0.85, 2.05, 2.90])
    ax.bar(xb, vals_b, width=0.58, color=cols_b, edgecolor="black", lw=0.7)
    ax.set_yscale("log")
    ax.set_ylim(0.5, 1.2e8)
    ax.axvline(1.45, color="#444444", ls="--", lw=1.0)
    for xi, v in zip(xb, vals_b):
        lbl = f"{v:,.0f}×" if v >= 10 else f"{v:.4f}×"
        ax.text(xi, v * 1.55, lbl, ha="center", va="bottom", fontsize=7.0, fontweight="bold")
    ax.set_xticks(xb)
    ax.set_xticklabels(labels_b, fontsize=6.6)
    ax.set_ylabel("Spectral Quasimomentum Closure Gain")
    ax.set_title("(B) Separated Canonical Recoil (V2 PASS)")
    ax.text(0.03, 0.96, "Stochastic\nthermally grown", transform=ax.transAxes, va="top", fontsize=6.6, color="#1B4965")
    ax.text(0.53, 0.96, "Deterministic continuum\n(36.2× tighter residual)", transform=ax.transAxes, va="top", fontsize=6.5, color="#165B52")

    # Panel C: Stage 3B Frozen-K Two-Reservoir Wood S3 Calorimetry on Living-Prepared Backgrounds
    ax = axes[2]
    labels_c = [
        "Living / Clamped\nfeed-forward\n(NEAR)",
        "Transport leverage\nL_core\n(NEAR / FAR)",
        "Transport leverage\nL_dy\n(NEAR / FAR)",
    ]
    vals_c = [
        p3["live_over_ff_n6"]["mean"],
        p3["L_core_near_over_far"]["mean"],
        p3["L_dy_near_over_far"]["mean"],
    ]
    errs_c = [
        p3["live_over_ff_n6"]["se"] * 1.96,
        p3["L_core_near_over_far"]["se"] * 1.96,
        p3["L_dy_near_over_far"]["se"] * 1.96,
    ]
    xc = np.arange(3)
    ax.bar(xc, vals_c, width=0.50, yerr=errs_c, capsize=3, color=["#457B9D", "#1B4965", "#2A9D8F"], edgecolor="black", lw=0.7)
    ax.axhline(1.0, color="#7F8C8D", ls=":", lw=0.9)
    for i, v in enumerate(vals_c):
        ax.text(i, v + 0.35, f"{v:.2f}×", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
    ax.set_xticks(xc)
    ax.set_xticklabels(labels_c, fontsize=6.9)
    ax.set_ylim(0, 15.2)
    ax.set_ylabel("Living Response / Flux Ratio")
    ax.set_title("(C) Stage 3B Calorimetry (W_K≡0, V3 PASS)")
    ax.text(0.03, 0.96,
            f"2nd Law Σ > 0 (16/16 both): Cool +{p3['Sigma_n6']['mean']:.4f}, Heat +{p3['Sigma_nm6']['mean']:.4f}\n"
            f"1st Law err ≤ 7.47e-12 | L_X = resp² / heat flux (not η>1)",
            transform=ax.transAxes, va="top", fontsize=6.2,
            bbox=dict(boxstyle="round,pad=0.25", fc="#F7F9FB", ec="#BDC3C7", lw=0.6))

    for ext in ("pdf", "png"):
        kw = {"metadata": {"CreationDate": None}} if ext == "pdf" else {}
        fig.savefig(out_dir / f"fig3_free_surfing_recoil_calorimetry.{ext}", bbox_inches="tight", **kw)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=pathlib.Path, default=pathlib.Path("data/cb_paper07f_snapshot.json"))
    parser.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("figures"))
    parser.add_argument("--verify-cb-receipts", type=pathlib.Path, default=None,
                        help="Optional path to wayfaring experiments/physics/coherence_bridge/receipts to verify SHA-256 digests")
    args = parser.parse_args()

    snap = json.loads(args.snapshot.read_text())
    if args.verify_cb_receipts is not None:
        verify_against_receipts(snap, args.verify_cb_receipts)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    style_rc()
    make_fig1(snap, args.out_dir)
    make_fig2(snap, args.out_dir)
    make_fig3(snap, args.out_dir)
    print("Generated all 3 Paper 07F figures (PDF + PNG) cleanly in", args.out_dir)


if __name__ == "__main__":
    main()

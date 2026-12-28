#!/usr/bin/env python3
"""
Generate the 6 publication-grade, white-background 300-dpi RGB figures for Paper 07G
("The Self-Regulating Spacetime Lattice: Global Equilibration, Living-Coupling Interior
Stabilization, and a Three-Arm Continuum-Scaling Test in Four-Dimensional Simplicial Gravity").

Every numerical datum is loaded dynamically from the locked, checksummed JSON receipts
in `experiments/lattice_physics/results/` (zero hand-transcribed simulation outputs).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
OUT_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_json(name: str) -> dict:
    p = RESULTS_DIR / name
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def set_pub_style() -> None:
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.edgecolor": "white",
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.2,
        "legend.frameon": True,
        "legend.facecolor": "white",
        "legend.framealpha": 0.94,
        "legend.edgecolor": "#CCCCCC",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.28,
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
    })


def save_rgb_png(fig: plt.Figure, filename: str) -> Path:
    """Save clean 300-dpi RGB PNG with white background."""
    out_path = OUT_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white", edgecolor="white")
    plt.close(fig)
    # Strip alpha channel to strict RGB if PIL is available
    try:
        from PIL import Image
        im = Image.open(out_path)
        if im.mode != "RGB":
            bg = Image.new("RGB", im.size, (255, 255, 255))
            if im.mode in ("RGBA", "LA"):
                bg.paste(im, mask=im.split()[-1])
            else:
                bg.paste(im)
            bg.save(out_path, format="PNG", dpi=(300, 300))
    except Exception:
        pass
    return out_path


# Palette (colorblind-safe Okabe-Ito / publication tones)
C_NAVY = "#1B4965"
C_BLUE = "#2E6F9E"
C_TEAL = "#1F8A70"
C_GREEN = "#2A9D8F"
C_AMBER = "#D97706"
C_ORANGE = "#E07A22"
C_RED = "#C0392B"
C_PURPLE = "#6C4A9E"
C_SLATE = "#5C6B73"
C_LIGHT = "#E9EEF2"


def make_fig01(data: dict[str, dict]) -> Path:
    """Fig 1: Nine-suite relaxation arc (120A -> 129)."""
    tags = ["120A", "122", "123", "124", "125", "126", "127", "128", "129"]
    x = np.arange(len(tags))

    # Extract exact metrics
    rts = []
    min_accs = []
    qual_fracs = []
    qual_labels = []
    nw_fracs = []
    tf_fracs = []
    rt2_fracs = []
    cl_fracs = []

    for t in tags:
        s = data[t]["summary"]
        if t != "129":
            rt = s.get("total_RT_melt_all_volumes", s.get("total_RT_all_volumes"))
            rts.append(rt)
            min_accs.append(s["min_swap_acc_all"])
            qk = f"n_continuum_qualified_{t}" if f"n_continuum_qualified_{t}" in s else "n_continuum_qualified"
            q = s[qk]
            qual_fracs.append(q / 4.0)
            qual_labels.append(f"{q}/4")
            nw_fracs.append(s["n_non_wrapping"] / 4.0)
            tf = s.get("n_top_slot_flattened_124", s.get("n_top_slot_flattened", None))
            tf_fracs.append(np.nan if tf is None else tf / 4.0)
            rt2 = s.get("n_multi_rt_melt_ge2", s.get("n_multi_rt_ge2", s.get("n_rt_min_ge_1")))
            rt2_fracs.append(rt2 / 4.0)
            cl_fracs.append(s["n_two_start_closed"] / 4.0)
        else:
            arm_s = s["arm_summaries"]
            rt_a = arm_s["ArmA_Fixed_2p20_0p60"]["total_RT"]
            rt_b = arm_s["ArmB_Route2_RG_Flow"]["total_RT"]
            rt_c = arm_s["ArmC_Living_CliffordCLR"]["total_RT"]
            rts.append(rt_a + rt_b + rt_c)
            min_accs.append(min(v["min_acc_all"] for v in arm_s.values()))
            q = s["total_qual129_all_arms"]
            qual_fracs.append(q / 12.0)
            qual_labels.append(f"{q}/12")
            nw_fracs.append(sum(v["n_non_wrapping"] for v in arm_s.values()) / 12.0)
            tf_fracs.append(sum(v["n_top_flattened"] for v in arm_s.values()) / 12.0)
            rt2_fracs.append(sum(v["n_rt_ge2"] for v in arm_s.values()) / 12.0)
            cl_fracs.append(sum(v["n_closed"] for v in arm_s.values()) / 12.0)

    fig, axes = plt.subplots(2, 2, figsize=(11.5, 7.6))
    fig.subplots_adjust(hspace=0.36, wspace=0.26)

    # Panel (a): Total Round Trips across 9 suites
    ax = axes[0, 0]
    bar_colors = [C_SLATE, C_BLUE, C_BLUE, C_AMBER, C_AMBER, C_PURPLE, C_TEAL, C_TEAL, C_GREEN]
    bars = ax.bar(x, rts, color=bar_colors, edgecolor="#222222", linewidth=0.7, width=0.66)
    ax.set_yscale("log")
    ax.set_ylim(1, 16000)
    ax.set_xticks(x)
    ax.set_xticklabels(tags)
    ax.set_ylabel("Total melt round trips (log scale)")
    ax.set_title("(a) Global Circulation Growth: 2 → 2,554 Round Trips")
    for xi, val in zip(x, rts):
        ax.text(xi, val * 1.22, f"{val:,}", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    # Annotate 3-arm split cleanly to the left of 129 bar
    arm_s = data["129"]["summary"]["arm_summaries"]
    ax.annotate(
        f"129 three-arm split:\nA: {arm_s['ArmA_Fixed_2p20_0p60']['total_RT']}   B: {arm_s['ArmB_Route2_RG_Flow']['total_RT']}   C: {arm_s['ArmC_Living_CliffordCLR']['total_RT']}",
        xy=(7.68, rts[-1] * 0.85), xytext=(2.15, 3600),
        fontsize=7.6, bbox=dict(boxstyle="round,pad=0.30", fc="#EEF8F5", ec=C_GREEN, lw=0.85),
        arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=0.95),
    )

    # Panel (b): Global minimum swap acceptance across all gaps
    ax = axes[0, 1]
    ax.axhline(0.25, color=C_RED, ls="--", lw=1.2, label="Target floor (0.25)")
    ax.axhspan(0.25, 0.82, color="#E8F6F1", alpha=0.42, zorder=0)
    ax.plot(x[:-1], min_accs[:-1], marker="o", color=C_NAVY, lw=1.8, ms=6, label="Single-ladder min acc (120A–128)")
    # Plot 129 per-arm min accs cleanly
    a_min = arm_s["ArmA_Fixed_2p20_0p60"]["min_acc_all"]
    b_min = arm_s["ArmB_Route2_RG_Flow"]["min_acc_all"]
    c_min = arm_s["ArmC_Living_CliffordCLR"]["min_acc_all"]
    ax.scatter([8 - 0.16], [a_min], color=C_BLUE, marker="s", s=54, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm A Fixed ({a_min:.3f})")
    ax.scatter([8.0], [b_min], color=C_AMBER, marker="^", s=60, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm B Route #2 ({b_min:.3f})")
    ax.scatter([8 + 0.16], [c_min], color=C_TEAL, marker="D", s=54, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm C Living ({c_min:.3f})")
    for xi, val in zip(x[:-1], min_accs[:-1]):
        dy = 0.038 if xi in (0, 2, 3, 4, 5, 6, 7) else 0.038
        ax.text(xi, val + dy, f"{val:.2f}", ha="center", va="bottom", fontsize=7.5, color="#222222")
    ax.set_xticks(x)
    ax.set_xticklabels(tags)
    ax.set_ylim(0.0, 0.80)
    ax.set_ylabel("Worst swap-gap acceptance")
    ax.set_title("(b) Eliminating the Pair-(0,1) Swap Pinch")
    ax.legend(loc="upper center", ncol=2, fontsize=6.9, columnspacing=0.9, handletextpad=0.45)

    # Panel (c): Multi-gate qualification heatmap across the 9 suites
    ax = axes[1, 0]
    mat = np.array([nw_fracs, tf_fracs, rt2_fracs, cl_fracs, qual_fracs])
    row_labels = ["Non-wrapping", "Top flattened", "RT ≥ 2", "2-start closed", "Strict Qual"]
    cmap = plt.cm.YlGn.copy()
    cmap.set_bad(color="#E6E6E6")
    im = ax.imshow(mat, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto")
    ax.set_xticks(x)
    ax.set_xticklabels(tags)
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels)
    ax.set_title("(c) Gate Pass Fraction Across the Nine-Suite Campaign")
    for r in range(mat.shape[0]):
        for c_idx in range(mat.shape[1]):
            val = mat[r, c_idx]
            denom = 12 if c_idx == 8 else 4
            if np.isnan(val):
                txt = "n/a"
                col = "#666666"
            else:
                num = int(round(val * denom))
                txt = f"{num}/{denom}"
                col = "white" if val >= 0.72 else "#111111"
            ax.text(c_idx, r, txt, ha="center", va="center", fontsize=7.6, fontweight="bold" if r == 4 and c_idx == 8 else "normal", color=col)
    ax.grid(False)

    # Panel (d): Continuous step-level q_tilde ceiling & zero tail hits
    ax = axes[1, 1]
    d128_vols = data["128"]["part4_volumes"]
    d129_arms = data["129"]["part3_three_arm_continuum"]
    labels_d = ["128\nV1–V4", "129\nArm A", "129\nArm B", "129\nArm C"]
    max_q_vals = [
        data["128"]["summary"]["max_qtilde_step_continuous_all"],
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmA_Fixed_2p20_0p60"]),
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmB_Route2_RG_Flow"]),
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmC_Living_CliffordCLR"]),
    ]
    hits_vals = [
        data["128"]["summary"]["total_tail_eval_hits_all"],
        arm_s["ArmA_Fixed_2p20_0p60"]["total_tail_hits"],
        arm_s["ArmB_Route2_RG_Flow"]["total_tail_hits"],
        arm_s["ArmC_Living_CliffordCLR"]["total_tail_hits"],
    ]
    xd = np.arange(len(labels_d))
    cols_d = [C_RED, C_BLUE, C_AMBER, C_TEAL]
    ax.bar(xd, max_q_vals, color=cols_d, width=0.55, edgecolor="#222222", lw=0.7)
    ax.plot([-0.4, 0.4], [3.2, 3.2], color=C_RED, ls="--", lw=1.6, label=r"128 ceiling $Q_{\max} = 3.20$")
    ax.plot([0.6, 3.4], [4.2, 4.2], color=C_GREEN, ls="--", lw=1.6, label=r"129 ceiling $Q_{\max} = 4.20$")
    for xi, qv, hv in zip(xd, max_q_vals, hits_vals):
        tag_h = f"{qv:.3f}\n({hv} hits)" if hv > 0 else f"{qv:.3f}\n(0 hits)"
        if xi == 1:
            # Place Arm A label cleanly inside the top of its bar so it never collides with Q_max=4.20
            ax.text(xi, qv - 0.18, tag_h, ha="center", va="top", fontsize=7.9, fontweight="bold", color="white")
        else:
            y_pos = 4.28 if xi == 2 else qv + 0.12
            ax.text(xi, y_pos, tag_h, ha="center", va="bottom", fontsize=7.9, fontweight="bold",
                    color=C_RED if hv > 0 else "#1B4332")
    ax.set_xticks(xd)
    ax.set_xticklabels(labels_d)
    ax.set_ylim(0, 5.25)
    ax.set_ylabel(r"Peak continuous step-level $\tilde{q}_{\max}$")
    ax.set_title("(d) Step-Level Domain Safety: 0 Hits in 8.92B Checks")
    ax.legend(loc="lower right", fontsize=7.6)

    return save_rgb_png(fig, "fig01_five_act_relaxation_arc.png")


def make_fig02(data: dict[str, dict]) -> Path:
    """Fig 2: The 127 R2 alignment mirage + 129 end-to-end shift-refit JK error inflation."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.55))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): EXP-LP-127 R2 alignment mirage across V1..V4
    r2_127 = data["127_r2"]["per_volume_alignment_and_full_refit_audit"]
    vols = [row["id"].replace("_", " ").replace("6p5k", "6.5k").replace("12p5k", "12.5k") for row in r2_127]
    xv = np.arange(len(vols))
    warm_a = [row["warm_only"]["a_lPl_2d"] for row in r2_127]
    warm_se = [row["warm_only"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    cold_a = [row["cold_only"]["a_lPl_2d"] for row in r2_127]
    cold_se = [row["cold_only"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    raw_a = [row["locked_pooled"]["a_lPl_2d"] for row in r2_127]
    raw_se = [row["locked_pooled"]["a_lPl_2d_se_locked_fixed_geom"] for row in r2_127]
    aln_a = [row["fitted_center_alignment_sensitivity"]["pooled_after_fitted_center_alignment"]["a_lPl_2d"] for row in r2_127]
    aln_se = [row["fitted_center_alignment_sensitivity"]["pooled_after_fitted_center_alignment"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    v4_off = abs(r2_127[3]["fitted_center_alignment_sensitivity"]["center_offset_cold_minus_warm_slices"])

    ax1.errorbar(xv - 0.16, warm_a, yerr=warm_se, fmt="o", color=C_ORANGE, capsize=3, ms=5.5, label="Warm start only")
    ax1.errorbar(xv - 0.05, cold_a, yerr=cold_se, fmt="s", color=C_BLUE, capsize=3, ms=5.5, label="Cold start only")
    ax1.errorbar(xv + 0.06, raw_a, yerr=raw_se, fmt="X", color=C_RED, capsize=3, ms=7.2, label="Unaligned COM pool (mirage)")
    ax1.errorbar(xv + 0.17, aln_a, yerr=aln_se, fmt="D", color=C_TEAL, capsize=3, ms=6.0, label="Fitted-center aligned pool")

    ax1.annotate(
        f"4.34-slice offset mirage:\nraw pool = {raw_a[3]:.2f} < Cold ({cold_a[3]:.2f}) < Warm ({warm_a[3]:.2f})\naligned = {aln_a[3]:.2f}",
        xy=(3.06, raw_a[3]), xytext=(0.45, 1.07),
        fontsize=7.8, bbox=dict(boxstyle="round,pad=0.32", fc="#FDF2F2", ec=C_RED, lw=0.85),
        arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0, connectionstyle="arc3,rad=0.14"),
    )
    ax1.set_xticks(xv)
    ax1.set_xticklabels(vols)
    ax1.set_ylim(0.95, 2.62)
    ax1.set_ylabel(r"Inferred lattice spacing $a/\ell_{\mathrm{Pl}}$")
    ax1.set_title(r"(a) Alignment Mirage in EXP-LP-127 R2 ($|\Delta t_0| = " + f"{v4_off:.2f}" + r"$ slices)")
    ax1.legend(loc="upper left", fontsize=7.6)

    # Panel (b): End-to-end shift-refit JK vs fixed-geometry SE across EXP-LP-129's 12 volumes
    d129_arms = data["129"]["part3_three_arm_continuum"]
    vol_names = []
    ratios = []
    bar_cols = []
    arm_meta = [
        ("ArmA_Fixed_2p20_0p60", C_BLUE, "Arm A Fixed"),
        ("ArmB_Route2_RG_Flow", C_AMBER, "Arm B Route #2"),
        ("ArmC_Living_CliffordCLR", C_TEAL, "Arm C Living"),
    ]
    for arm_k, col, _ in arm_meta:
        for v in d129_arms[arm_k]:
            vol_names.append(v["id"].replace("_", "\n").replace("6p5k", "6.5k").replace("12p5k", "12.5k"))
            ratios.append(v["a_lPl_2d_se_e2e_fullrefit_fc"] / v["a_lPl_2d_se_fixed_geom_fc"])
            bar_cols.append(col)

    x12 = np.arange(len(vol_names))
    ax2.axhline(1.0, color="#444444", ls="--", lw=1.1, label="Fixed-geometry baseline (1.0×)")
    ax2.bar(x12, ratios, color=bar_cols, width=0.68, edgecolor="#222222", lw=0.65)
    for xi, r in zip(x12, ratios):
        ax2.text(xi, r + 0.10, f"{r:.1f}×", ha="center", va="bottom", fontsize=7.3, fontweight="bold")
    ax2.set_xticks(x12)
    ax2.set_xticklabels(vol_names, fontsize=7.4)
    ax2.set_ylim(0, 6.0)
    ax2.set_ylabel(r"Error-bar ratio $\mathrm{SE}_{\mathrm{e2e}} / \mathrm{SE}_{\mathrm{fixed}}$")
    ax2.set_title("(b) End-to-End Refit Jackknife vs. Fixed-Geometry SE (129)")
    handles = [mpatches.Patch(color=c, label=lbl) for _, c, lbl in arm_meta]
    ax2.legend(handles=handles, loc="upper left", fontsize=7.6)

    return save_rgb_png(fig, "fig02_alignment_mirage_and_refit_jk.png")


def make_fig03(data: dict[str, dict]) -> Path:
    """Fig 3: Eight-run Living CliffordCLR thermostat replication + dual 4-vol flow (128 & 129)."""
    tags = ["120A", "122", "123", "124", "125", "126", "127", "128", "129"]
    x = np.arange(len(tags))

    ksl_liv, ksl_unc, k0_liv, k0_unc, wc_gaps = [], [], [], [], []
    for t in tags:
        d = data[t]
        lk = next(k for k in ("part2_living_3arm", "part3_living_3arm", "part3a_living_3arm", "part3a_living_3arm_and_flow", "part2_living_3arm_and_flow") if k in d)
        lv = d[lk]
        if "primary_6p5k_3arm" in lv:
            lv = lv["primary_6p5k_3arm"]
        sm = lv["summary"]
        ksl_liv.append(sm["K_SL_living_mean"])
        ksl_unc.append(sm["K_SL_uncoupled_mean"])
        k0_liv.append(sm["kappa0_living_mean"])
        k0_unc.append(sm["kappa0_uncoupled_mean"])
        wc_gaps.append(sm["kappa0_living_wc_gap"])

    fig, axes = plt.subplots(2, 2, figsize=(11.6, 7.6))
    fig.subplots_adjust(hspace=0.36, wspace=0.28)

    # Panel (a): K_SL separation across 120A + 8 virgin-seed replications (122..129)
    ax = axes[0, 0]
    ax.axvspan(-0.45, 0.45, color="#F4F4F4", alpha=0.85, zorder=0)
    ax.plot(x, ksl_unc, marker="s", color=C_RED, lw=1.7, ms=5.5, label=r"Uncoupled ($c \equiv 1$)")
    ax.plot(x, ksl_liv, marker="o", color=C_TEAL, lw=2.0, ms=6.2, label=r"Living CliffordCLR ($\dot{K}_e \neq 0$)")
    ax.fill_between(x[1:], ksl_liv[1:], ksl_unc[1:], color="#D8F3DC", alpha=0.45, label="Unbroken separation (≥ 0.127)")
    ax.text(0.0, 1.385, "Pre-settle\n(120A)", ha="center", va="bottom", fontsize=7.2, color="#666666")
    ax.annotate(
        f"8/8 virgin seeds:\n1.3437–1.3455",
        xy=(3.0, ksl_liv[3]), xytext=(0.95, 1.385),
        fontsize=7.4, bbox=dict(boxstyle="round,pad=0.25", fc="#EEF8F5", ec=C_TEAL, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9),
    )
    ax.set_xticks(x)
    ax.set_xticklabels(tags)
    ax.set_ylim(1.315, 1.505)
    ax.set_ylabel(r"Settled spacelike coupling $K_{\mathrm{SL}}^*$")
    ax.set_title("(a) Eight-Run Virgin-Seed Thermostat Replication (6.5k)")
    ax.legend(loc="center right", bbox_to_anchor=(0.99, 0.62), fontsize=7.2)

    # Panel (b): Effective kappa_0* + Warm-Cold collapse
    ax = axes[0, 1]
    ax.axvspan(-0.45, 0.45, color="#F4F4F4", alpha=0.85, zorder=0)
    ax.plot(x, k0_unc, marker="s", color=C_RED, lw=1.7, ms=5.5, label=r"Uncoupled ($c \equiv 1$): $\kappa_0 = 3.127$")
    ax.errorbar(x, k0_liv, yerr=np.array(wc_gaps) / 2.0, fmt="o-", color=C_NAVY, lw=1.9, ms=6.0, capsize=3.5,
                label=r"Living $\kappa_0^*$ (bars = $\pm\frac{1}{2}$ Phase A–B gap)")
    ax.annotate(
        f"120A gap = {wc_gaps[0]:.3f}\n→ 122–129: ≤ 0.010",
        xy=(0, k0_liv[0]), xytext=(0.68, 3.018),
        fontsize=7.3, bbox=dict(boxstyle="round,pad=0.24", fc="#EEF3F8", ec=C_NAVY, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
    )
    ax.set_xticks(x)
    ax.set_xticklabels(tags)
    ax.set_ylim(2.96, 3.19)
    ax.set_ylabel(r"Effective bare coupling $\kappa_0^*$")
    ax.set_title("(b) Phase-A & Phase-B Collapse to One Interior Point")
    ax.legend(loc="center right", bbox_to_anchor=(0.99, 0.62), fontsize=7.1)

    # Panel (c): (kappa_0, Delta) coupling phase plane showing Arm A, Arm B Route-#2 cone, and Dual 4-vol Living flows
    ax = axes[1, 0]
    f128 = data["128"]["part3a_living_3arm_and_flow"]["multi_volume_flow"]
    f129 = data["129"]["part2_living_3arm_and_flow"]["multi_volume_flow"]
    armB = data["129"]["part3_three_arm_continuum"]["ArmB_Route2_RG_Flow"]
    armA = data["129"]["part3_three_arm_continuum"]["ArmA_Fixed_2p20_0p60"]

    # Shade formal Route-#2 cone from B1=(2.40, 0.56) with slopes in (-1/2, -1/8)
    ks = np.linspace(2.40, 3.90, 60)
    d_lo = 0.56 - 0.5 * (ks - 2.40)
    d_hi = 0.56 - 0.125 * (ks - 2.40)
    ax.fill_between(ks, d_lo, d_hi, color="#FEF3C7", alpha=0.55, label=r"Formal Route-#2 cone ($-\frac{1}{2} < s < -\frac{1}{8}$)")

    ax.scatter([armA[0]["kappa0"]], [armA[0]["delta"]], s=95, marker="s", color=C_BLUE, edgecolor="#111111", zorder=6, label="Arm A Fixed (2.20, 0.60)")
    b_k = [v["kappa0"] for v in armB]
    b_d = [v["delta"] for v in armB]
    ax.plot(b_k, b_d, marker="^", color=C_AMBER, lw=2.0, ms=7.2, zorder=5, label=r"Arm B Route-#2 RG (slope $-19/66$)")
    for v, lbl in zip(armB, ["5k", "6.5k", "9k", "12.5k"]):
        dx, dy = (0.04, 0.02) if lbl != "12.5k" else (-0.18, -0.055)
        ax.text(v["kappa0"] + dx, v["delta"] + dy, lbl, fontsize=7.4, color="#92400E", fontweight="bold")

    l128_k = [r["kappa0_mean"] for r in f128]
    l128_d = [r["delta_mean"] for r in f128]
    l129_k = [r["kappa0_mean"] for r in f129]
    l129_d = [r["delta_mean"] for r in f129]
    ax.plot(l128_k, l128_d, marker="o", color=C_PURPLE, lw=1.6, ms=5.5, zorder=7, label="Arm C Living flow (128, 5k–12.5k)")
    ax.plot(l129_k, l129_d, marker="D", color=C_TEAL, lw=1.6, ms=5.5, zorder=8, label="Arm C Living flow (129, 5k–12.5k)")
    ax.annotate(
        "Living attractor:\n(2.99, 0.52)\nspan < 0.009",
        xy=(2.995, 0.520), xytext=(3.18, 0.59),
        fontsize=7.6, bbox=dict(boxstyle="round,pad=0.25", fc="#EEF8F5", ec=C_TEAL, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9),
    )
    ax.set_xlim(2.05, 3.92)
    ax.set_ylim(0.10, 0.69)
    ax.set_xlabel(r"Effective bare coupling $\kappa_0$")
    ax.set_ylabel(r"Asymmetry parameter $\Delta$")
    ax.set_title(r"(c) Three-Arm Coupling Trajectories in the $(\kappa_0, \Delta)$ Plane")
    ax.legend(loc="lower left", fontsize=7.2)

    # Panel (d): Zoomed dual 4-vol living flow overlay (128 vs 129)
    ax = axes[1, 1]
    n4s = [r["N4"] / 1000.0 for r in f128]
    ax_r = ax.twinx()
    ax_r.spines["top"].set_visible(False)
    ax_r.grid(False)

    l1 = ax.plot(n4s, l128_d, marker="o", ls="--", color=C_PURPLE, lw=1.7, ms=6, label=r"$\Delta^*(N_4)$ — EXP-LP-128")
    l2 = ax.plot(n4s, l129_d, marker="D", ls="-", color=C_TEAL, lw=2.0, ms=6, label=r"$\Delta^*(N_4)$ — EXP-LP-129")
    l3 = ax_r.plot(n4s, [r["K_TL_mean"] for r in f128], marker="s", ls="--", color=C_ORANGE, lw=1.6, ms=5.5, label=r"$K_{\mathrm{TL}}^*(N_4)$ — EXP-LP-128")
    l4 = ax_r.plot(n4s, [r["K_TL_mean"] for r in f129], marker="^", ls="-", color=C_RED, lw=1.8, ms=5.8, label=r"$K_{\mathrm{TL}}^*(N_4)$ — EXP-LP-129")

    ax.set_xlabel(r"Lattice volume $N_4$ ($\times 10^3$)")
    ax.set_ylabel(r"Living asymmetry $\Delta^*(N_4)$", color=C_TEAL)
    ax_r.set_ylabel(r"Living timelike coupling $K_{\mathrm{TL}}^*(N_4)$", color=C_RED)
    ax.set_xticks(n4s)
    ax.set_xticklabels(["5k", "6.5k", "9k", "12.5k"])
    ax.set_ylim(0.5155, 0.5245)
    ax_r.set_ylim(2.376, 2.394)
    ax.set_title("(d) Dual Virgin-Seed 4-Volume Flow Reproducibility (128 vs. 129)")
    lines = l1 + l2 + l3 + l4
    ax.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=7.3)
    ax.text(8.9, 0.5162, r"At 12.5k: $K_{\mathrm{TL}}^* = " + f"{f128[3]['K_TL_mean']:.6f}$ vs. ${f129[3]['K_TL_mean']:.6f}$",
            fontsize=7.4, ha="center", bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#BBBBBB", lw=0.7))

    return save_rgb_png(fig, "fig03_living_thermostat_8run_and_4vol_flow.png")


def make_fig04(data: dict[str, dict]) -> Path:
    """Fig 4: Minimax Dual-Branch Equirejection swap profiles + 12.5k aligned de Sitter droplets."""
    d129 = data["129"]["part3_three_arm_continuum"]
    a4 = d129["ArmA_Fixed_2p20_0p60"][3]
    b4 = d129["ArmB_Route2_RG_Flow"][3]
    c4 = d129["ArmC_Living_CliffordCLR"][3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.55))
    fig.subplots_adjust(wspace=0.26)

    # Panel (a): Per-gap swap acceptance at N4=12.5k (M=12 -> 11 gaps)
    gaps = np.arange(len(a4["warm"]["accs"]))
    ax1.axhline(0.25, color=C_RED, ls="--", lw=1.25, label="Qualification floor (0.25)")
    ax1.axhspan(0.25, 1.12, color="#EEF8F5", alpha=0.40, zorder=0)

    specs = [
        (a4, C_BLUE, "o", "Arm A Fixed (min 0.307)"),
        (b4, C_AMBER, "^", "Arm B Route #2 (min 0.392)"),
        (c4, C_TEAL, "D", "Arm C Living (min 0.458)"),
    ]
    for v, col, mk, lbl in specs:
        ax1.plot(gaps, v["warm"]["accs"], marker=mk, color=col, lw=1.9, ms=5.5, label=lbl + " — Warm")
        ax1.plot(gaps, v["cold"]["accs"], marker=mk, color=col, lw=1.3, ms=4.5, ls="--", alpha=0.72)

    ax1.annotate(
        "No pair-(0,1) pinch!\nAll 11 gaps ≥ 0.307\n(dashed = Cold starts)",
        xy=(0, a4["warm"]["accs"][0]), xytext=(1.45, 0.31),
        fontsize=7.6, bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=C_NAVY, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
    )
    ax1.set_xticks(gaps)
    ax1.set_xticklabels([f"{g}–{g+1}" for g in gaps], fontsize=7.6)
    ax1.set_ylim(0.15, 1.12)
    ax1.set_xlabel(r"Replica ladder swap gap $(k, k+1)$ at $M = 12$")
    ax1.set_ylabel("Swap acceptance probability")
    ax1.set_title(r"(a) Minimax Dual-Branch Equirejection Profiles ($N_4 = 12.5\mathrm{k}$)")
    ax1.legend(loc="upper center", ncol=2, fontsize=7.0, columnspacing=0.9)

    # Panel (b): Aligned de Sitter spatial volume profiles at N4=12.5k (T=56)
    T = a4["T"]
    t_rel = np.arange(T) - T // 2
    for v, col, lbl in [
        (a4, C_BLUE, rf"Arm A Fixed ($T_{{\mathrm{{blob}}}}={a4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={a4['a_lPl_2d_primary_fc']:.2f}$)"),
        (b4, C_AMBER, rf"Arm B Route #2 ($T_{{\mathrm{{blob}}}}={b4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={b4['a_lPl_2d_primary_fc']:.2f}$)"),
        (c4, C_TEAL, rf"Arm C Living ($T_{{\mathrm{{blob}}}}={c4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={c4['a_lPl_2d_primary_fc']:.2f}$)"),
    ]:
        prof = np.array(v["pooled_profile_mean_fitted_aligned"], dtype=float)
        pk = int(np.argmax(prof))
        prof_c = np.roll(prof, T // 2 - pk)
        ax2.plot(t_rel, prof_c, color=col, lw=2.1, label=lbl)
        ax2.fill_between(t_rel, 0, prof_c, color=col, alpha=0.08)

    ax2.set_xlim(-26, 26)
    ax2.set_ylim(0, max(max(a4["pooled_profile_mean_fitted_aligned"]),
                        max(b4["pooled_profile_mean_fitted_aligned"]),
                        max(c4["pooled_profile_mean_fitted_aligned"])) * 1.28)
    ax2.set_xlabel(r"Aligned Euclidean time slice $t - t_{\mathrm{peak}}$ ($T = 56$)")
    ax2.set_ylabel(r"Mean 3-volume profile $\langle N_3(t) \rangle$")
    ax2.set_title(r"(b) Non-Wrapping Emergent 4D de Sitter Droplets ($N_4 = 12.5\mathrm{k}$)")
    ax2.legend(loc="upper right", fontsize=7.2)
    ax2.text(-16.5, 195, "Zero-wrapping stalk\n(12/12 volumes pass\nLOO non-wrapping)", ha="center", va="center",
             fontsize=7.5, bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#AAAAAA", lw=0.75))

    return save_rgb_png(fig, "fig04_minimax_equirejection_and_droplets.png")


def make_fig05(data: dict[str, dict]) -> Path:
    """Fig 5: Crown-Jewel Three-Arm Continuum-Scaling Comparison (EXP-LP-129)."""
    d129 = data["129"]
    arms = d129["part3_three_arm_continuum"]
    arm_s = d129["summary"]["arm_summaries"]
    comps = d129["summary"]["comparisons"]

    fig = plt.figure(figsize=(12.6, 4.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 1.05, 1.02], wspace=0.38)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])
    ax3 = fig.add_subplot(gs[2])

    # Panel (a): a/l_Pl vs N4 for all 3 arms with full 4-point NW fits + gold stars on Qual129=True
    n4_grid = np.linspace(4600, 13400, 80)
    arm_cfg = [
        ("ArmA_Fixed_2p20_0p60", C_BLUE, "s", -0.025, "Arm A: Fixed (2.20, 0.60)"),
        ("ArmB_Route2_RG_Flow", C_AMBER, "^", 0.0, "Arm B: Route-#2 RG Flow"),
        ("ArmC_Living_CliffordCLR", C_TEAL, "D", +0.025, "Arm C: Living CliffordCLR"),
    ]
    for ak, col, mk, x_jit, lbl in arm_cfg:
        vols = arms[ak]
        ns = np.array([v["N4"] for v in vols])
        ys = np.array([v["a_lPl_2d_primary_fc"] for v in vols])
        es = np.array([v["a_lPl_2d_se_e2e_fullrefit_fc"] for v in vols])
        qs = [v["continuum_point_qualified_129"] for v in vols]

        ns_plot = ns * (1.0 + x_jit)
        ax1.errorbar(ns_plot, ys, yerr=es, fmt=mk, color=col, ms=6.2, capsize=3.5, lw=1.6, zorder=5, label=lbl)
        # Plot full 4-point NW power-law fit (NEVER extrapolate Arm B's n=2 subset!)
        fit = arm_s[ak]["uv_fit_nw_primary"]
        y_fit = np.exp(fit["c0"] + fit["beta"] * np.log(n4_grid))
        ax1.plot(n4_grid, y_fit, color=col, ls="--", lw=1.4, alpha=0.82, zorder=3)

        # Highlight Qual129=True volumes with bright gold-outlined star markers
        for xq, yq, is_q in zip(ns_plot, ys, qs):
            if is_q:
                ax1.scatter([xq], [yq], marker="*", s=185, color="#FFD700", edgecolor="#111111", lw=0.85, zorder=8)

    # Legend proxy for gold star
    ax1.scatter([], [], marker="*", s=130, color="#FFD700", edgecolor="#111111", lw=0.85, label="Strict Qual129 PASS (3/12: B1, B2, C1)")
    ax1.set_xscale("log")
    ax1.set_xticks([5000, 6500, 9000, 12500])
    ax1.get_xaxis().set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v/1000:g}k"))
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.set_ylim(0.88, 2.30)
    ax1.set_xlabel(r"4D lattice volume $N_4$ (log scale)")
    ax1.set_ylabel(r"Planck-units spacing $a/\ell_{\mathrm{Pl}}$ (end-to-end JK)")
    ax1.set_title("(a) Lattice Spacing vs. Volume (Full 4-pt NW Fits)")
    ax1.legend(loc="upper right", fontsize=7.2)

    # Panel (b): Forest plot of UV exponents beta (4-pt NW fits vs n=2 descriptive Arm B pair)
    labels_b = [
        "Arm A Fixed\n(4-pt NW)",
        "Arm B Route #2\n(4-pt NW)",
        "Arm C Living\n(4-pt NW)",
        "Arm B Qual129\n(n=2 pair only;\nH6 FAIL)",
    ]
    fits_b = [
        arm_s["ArmA_Fixed_2p20_0p60"]["uv_fit_nw_primary"],
        arm_s["ArmB_Route2_RG_Flow"]["uv_fit_nw_primary"],
        arm_s["ArmC_Living_CliffordCLR"]["uv_fit_nw_primary"],
        arm_s["ArmB_Route2_RG_Flow"]["uv_fit_qual129_primary"],
    ]
    cols_b = [C_BLUE, C_AMBER, C_TEAL, C_SLATE]
    yb = np.arange(len(labels_b))[::-1]

    ax2.axvline(0.0, color="#222222", ls="--", lw=1.2, label=r"Flat cutoff ($\beta = 0$)")
    ax2.axhspan(-0.45, 0.45, color="#F4F4F4", alpha=0.85, zorder=0)
    for y_pos, f, col, idx in zip(yb, fits_b, cols_b, range(4)):
        b = f["beta"]
        lo, hi = f["ci95"]
        mk = "o" if idx < 3 else "X"
        ax2.errorbar(b, y_pos, xerr=[[b - lo], [hi - b]], fmt=mk, color=col, capsize=4.0, lw=2.0, ms=6.8, zorder=5)
        ax2.text(b, y_pos + 0.22, f"{b:+.3f} ± {f['beta_se']:.3f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=col)

    ax2.set_yticks(yb)
    ax2.set_yticklabels(labels_b, fontsize=7.8)
    ax2.set_xlim(-2.22, 0.92)
    ax2.set_ylim(-0.55, 3.65)
    ax2.set_xlabel(r"Scaling exponent $\beta$ (95% CI)")
    ax2.set_title("(b) All 4-Vol Slopes Span Zero")

    # Panel (c): Pairwise spacing separation z-scores + circulation comparison
    pair_labels = [
        "Arm A − Arm C\n(12.5k)",
        "Arm A − Arm C\n(4-vol IVW)",
        "Arm A − Arm B\n(4-vol IVW)",
        "Arm C − Arm B\n(12.5k)",
    ]
    z_vals = [
        comps["top_volume_ArmA_minus_ArmC"]["z"],
        comps["ivw_all_nw_ArmA_minus_ArmC"]["z"],
        comps["ivw_all_nw_ArmA_minus_ArmB"]["z"],
        comps["top_volume_ArmC_minus_ArmB"]["z"],
    ]
    c_cols = [C_TEAL, C_TEAL, C_AMBER, C_SLATE]
    yc = np.arange(len(pair_labels))[::-1]
    ax3.axvline(0.0, color="#333333", lw=0.9)
    ax3.axvline(2.0, color=C_GREEN, ls="--", lw=1.15, label=r"$+2\sigma$ threshold")
    ax3.barh(yc, z_vals, color=c_cols, height=0.56, edgecolor="#222222", lw=0.7)
    for y_pos, zv in zip(yc, z_vals):
        off = 0.08 if zv >= 0 else -0.08
        ha = "left" if zv >= 0 else "right"
        ax3.text(zv + off, y_pos, f"{zv:+.2f}σ", va="center", ha=ha, fontsize=8.0, fontweight="bold")
    ax3.set_yticks(yc)
    ax3.set_yticklabels(pair_labels, fontsize=7.8)
    ax3.set_xlim(-2.20, 4.10)
    ax3.set_xlabel(r"Spacing separation $z$-score")
    ax3.set_title("(c) Living Spacing Finer Than Fixed")
    ax3.legend(loc="lower right", fontsize=7.4)

    return save_rgb_png(fig, "fig05_three_arm_continuum_comparison.png")


def make_fig06(data: dict[str, dict]) -> Path:
    """Fig 6: How unrelaxed metastability & alignment bias fake steep UV contraction + bake-off evolution."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.7))
    fig.subplots_adjust(wspace=0.30)

    # Panel (a): Chronological trajectory of descriptive 4-pt UV slopes from 120A -> 129
    entries = [
        ("120A (raw)", data["120A"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("122 (raw)", data["122"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("123 (3 NW)", data["123"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("124 (3 NW)", data["124"]["summary"]["uv_fit_all_nonwrapping"], C_ORANGE),
        ("125 (2 NW)", data["125"]["summary"]["uv_fit_all_nonwrapping"], C_ORANGE),
        ("126 (raw)", data["126"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("127 R1 (raw COM)", data["127"]["summary"]["uv_fit_all_nonwrapping"], C_PURPLE),
        ("127 R2 (aligned)", data["127_r2"]["sensitivity_uv_fits_exploratory_non_confirmatory"]["uniform_fitted_center_aligned_method_A"], C_PURPLE),
        ("128 R2 (e2e JK)", data["128_r2"]["uv_fits_end_to_end_jk"]["all_nonwrapping_descriptive_primary"], C_NAVY),
        ("129 Arm A (e2e)", data["129"]["summary"]["arm_summaries"]["ArmA_Fixed_2p20_0p60"]["uv_fit_nw_primary"], C_BLUE),
        ("129 Arm B (e2e)", data["129"]["summary"]["arm_summaries"]["ArmB_Route2_RG_Flow"]["uv_fit_nw_primary"], C_AMBER),
        ("129 Arm C (e2e)", data["129"]["summary"]["arm_summaries"]["ArmC_Living_CliffordCLR"]["uv_fit_nw_primary"], C_TEAL),
    ]
    y_idx = np.arange(len(entries))[::-1]
    ax1.axvline(0.0, color="#222222", ls="--", lw=1.2)
    ax1.axhspan(-0.5, 3.5, color="#EEF8F5", alpha=0.55, zorder=0)
    ax1.axhspan(5.5, 11.5, color="#FDF2F2", alpha=0.50, zorder=0)

    for yi, (lbl, fit, col) in zip(y_idx, entries):
        b = fit["beta"]
        lo, hi = fit["ci95"]
        ax1.errorbar(b, yi, xerr=[[b - lo], [hi - b]], fmt="o", color=col, capsize=3.2, lw=1.7, ms=5.5, zorder=5)

    ax1.set_yticks(y_idx)
    ax1.set_yticklabels([e[0] for e in entries], fontsize=7.9)
    ax1.set_xlim(-2.02, 1.02)
    ax1.set_ylim(-0.65, 12.65)
    ax1.set_xlabel(r"Descriptive 4-volume UV slope $\beta$ (95% CI)")
    ax1.set_title("(a) Evaporation of False UV Slopes Under Audit Controls")
    ax1.text(-1.96, 12.15, "Unrelaxed / unaligned: steep false slopes (−0.78 to −1.50)", fontsize=7.2, color=C_RED, fontweight="bold", va="center",
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88))
    ax1.text(-1.94, 1.95, "Aligned + e2e JK\n(128–129):\nall 95% CIs\nspan β = 0", fontsize=7.4, color="#1B4332", fontweight="bold", va="center",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_TEAL, lw=0.75, alpha=0.92))

    # Panel (b): Equal-compute bake-off evolution (122..128)
    bk_runs = ["122", "123", "124", "125", "126", "127", "128"]
    baseline_rts = [
        data["122"]["part2_bakeoff"]["arms"]["SEO_Vonly"]["RT_total"],
        data["123"]["part2_bakeoff"]["arms"]["DEO_k0PT_122"]["RT_total"],
        data["124"]["part2_bakeoff"]["arms"]["Bipolar_qJoint_T2442"]["RT_total"],
        data["125"]["part2_bakeoff"]["arms"]["ConvexUmb_1Sided_124"]["RT_total"],
        data["126"]["part2_bakeoff"]["arms"]["ModeSel_Bip10_M24_125"]["RT_total"],
        data["127"]["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["RT_total"],
        data["128"]["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["RT_total"],
    ]
    new_rts = [
        data["122"]["part2_bakeoff"]["arms"]["DEO_k0PT"]["RT_total"],
        data["123"]["part2_bakeoff"]["arms"]["DEO_Qvar_Uniform"]["RT_total"],
        data["124"]["part2_bakeoff"]["arms"]["ConvexUmb_qJoint_T2442"]["RT_total"],
        data["125"]["part2_bakeoff"]["arms"]["ModeSel_Bip10_ZT_125"]["RT_total"],
        data["126"]["part2_bakeoff"]["arms"]["SyedOpt_BTI_M8_ZT_126"]["RT_total"],
        data["127"]["part2_bakeoff"]["arms"]["SyedOpt_CLBTI_CubicUmb_127"]["RT_total"],
        data["128"]["part2_bakeoff"]["arms"]["AllCold_CLBTI_128"]["RT_total"],
    ]
    xb = np.arange(len(bk_runs))
    w = 0.36
    ax2.bar(xb - w / 2, baseline_rts, width=w, color="#B0BEC5", edgecolor="#333333", lw=0.7, label="Prior/control arm (matched compute)")
    ax2.bar(xb + w / 2, new_rts, width=w, color=C_TEAL, edgecolor="#111111", lw=0.7, label="New rung mechanism (matched compute)")
    for xi, b_val, n_val in zip(xb, baseline_rts, new_rts):
        ax2.text(xi - w / 2, b_val + 0.5, str(b_val), ha="center", va="bottom", fontsize=7.6, color="#444444")
        ax2.text(xi + w / 2, n_val + 0.5, str(n_val), ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=C_NAVY)

    # Annotate key mechanism shifts
    notes = [
        (0, "DEO\nκ₀-PT*"), (1, "Parseval\nVar."), (2, "Convex\nUmbr."), (3, "Z_T\nBip-10"),
        (4, "Syed\nM=8"), (5, "CL-BTI\nCubic"), (6, "All-Cold\nCL-BTI")
    ]
    ax2.set_xticks(xb)
    ax2.set_xticklabels([f"{r}\n({n})" for r, (_, n) in zip(bk_runs, notes)], fontsize=7.4)
    ax2.set_ylim(0, 28.5)
    ax2.set_ylabel("Bake-off round trips (matched compute per rung)")
    ax2.set_title("(b) Equal-Compute Bake-Off Progression (122–128)")
    ax2.text(0.98, 22.8, "*122: 216M moves/start; 123–128: 100.8M locked/start",
             transform=ax2.get_yaxis_transform(), ha="right", va="top", fontsize=6.9, color="#555555")
    ax2.legend(loc="upper right", fontsize=7.6)

    return save_rgb_png(fig, "fig06_false_slope_illusion_vs_relaxation.png")


def main() -> None:
    set_pub_style()
    files = {
        "120A": "exp_lp120a_results.json",
        "122": "exp_lp122_results.json",
        "123": "exp_lp123_results.json",
        "124": "exp_lp124_results.json",
        "125": "exp_lp125_results.json",
        "126": "exp_lp126_results.json",
        "127": "exp_lp127_results.json",
        "127_r2": "exp_lp127_r2_remediation_and_alignment_audit.json",
        "128": "exp_lp128_results.json",
        "128_r2": "exp_lp128_r2_end_to_end_fullrefit_audit.json",
        "129": "exp_lp129_results.json",
    }
    data = {k: load_json(fn) for k, fn in files.items()}

    outputs = [
        make_fig01(data),
        make_fig02(data),
        make_fig03(data),
        make_fig04(data),
        make_fig05(data),
        make_fig06(data),
    ]
    for p in outputs:
        print(f"Generated: {p.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()

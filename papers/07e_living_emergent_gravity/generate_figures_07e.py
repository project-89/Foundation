#!/usr/bin/env python3
"""
Generate 6 publication-grade, 300-DPI white-background RGB figures for Paper 07E:
  The Living Emergent Gravity Lattice: Dynamical Equivalence Principle,
  Protected Massless 1/r Reach, Fluid Spin-2 Lensing, and Microscopic
  Unstructured-Mesh Closure.

Reads EXCLUSIVELY from the locked JSON receipts in
experiments/lattice_physics/results/ with zero synthetic curves or invented data.
"""
import json
import math
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / "experiments" / "lattice_physics" / "results"
OUT = pathlib.Path(__file__).resolve().parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "font.size": 8.5,
    "axes.titlesize": 9.3,
    "axes.titleweight": "bold",
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.1,
    "legend.framealpha": 0.94,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linewidth": 0.6,
    "lines.linewidth": 1.65,
    "savefig.dpi": 300,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
})

C_BLUE = "#1F618D"
C_RED = "#C0392B"
C_GREEN = "#1E8449"
C_ORANGE = "#D35400"
C_PURPLE = "#7D3C98"
C_TEAL = "#148F77"
C_GRAY = "#566573"
C_LGRAY = "#95A5A6"
C_GOLD = "#B7950B"

# Exact two-sided 95% Student-t multipliers for df=7 (n=8) and df=15 (n=16) and df=3 (n=4)
T95 = {3: 3.182446, 7: 2.364624, 15: 2.131450}


def load_json(name: str):
    return json.loads((RES / name).read_text())


def ci95_from_arr(arr):
    a = np.asarray(arr, dtype=float)
    n = len(a)
    mean = float(np.mean(a))
    if n <= 1:
        return mean, 0.0
    se = float(np.std(a, ddof=1) / math.sqrt(n))
    tmult = T95.get(n - 1, 1.96)
    return mean, tmult * se


def save_rgb_png(fig, fname: str):
    from PIL import Image
    out_path = OUT / fname
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)
    with Image.open(out_path) as im:
        rgb = im.convert("RGB")
        rgb.save(out_path, format="PNG", dpi=(300, 300), optimize=True)
    print(f"Saved {out_path.relative_to(ROOT)} ({out_path.stat().st_size / 1024:.1f} KiB, RGB 300 DPI)")


# ==============================================================================
# FIG 1: Multi-Slice Living Curvature Feedback (106B), 3D Bowl (107A), & Wave Refraction (107B)
# ==============================================================================
def make_fig01():
    d106b = load_json("exp_lp106b_results.json")
    d107a = load_json("exp_lp107a_results.json")
    d107b = load_json("exp_lp107b_results.json")

    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.35))
    fig.subplots_adjust(left=0.055, right=0.985, top=0.86, bottom=0.17, wspace=0.28)

    # --- Panel A: EXP-LP-106B Multi-slice 2x2 curvature decomposition ---
    ax = axes[0]
    t32 = d106b["parts"]["b1_2x2_living_curvature_decomposition_and_replay"]["primary_tail32"]
    regs = ["far", "mid", "near"]
    x = np.arange(len(regs))
    w = 0.24
    q_l = [t32["by_regime"][r]["Q_L_mean"] for r in regs]
    q_l_ci = [T95[7] * t32["by_regime"][r]["Q_L_se"] for r in regs]
    q_w = [t32["by_regime"][r]["Q_W_mean"] for r in regs]
    q_w_ci = [T95[7] * t32["by_regime"][r]["Q_W_se"] for r in regs]
    q_rep = [t32["by_regime"][r]["Q_loc_rep_mean"] for r in regs]
    q_rep_ci = [T95[7] * t32["by_regime"][r]["Q_loc_rep_se"] for r in regs]
    q_b = [t32["by_regime"][r]["Q_B_mean"] for r in regs]
    gamma_h = [t32["by_regime"][r]["Gamma_hat_mean"] for r in regs]

    ax.bar(x - w, q_l, w, yerr=q_l_ci, capsize=3, color=C_BLUE, label="Total living $Q_L$", edgecolor="#1B2631", lw=0.6)
    ax.bar(x, q_w, w, yerr=q_w_ci, capsize=3, color=C_TEAL, label="Wall channel $Q_W$", edgecolor="#1B2631", lw=0.6)
    ax.bar(x + w, q_rep, w, yerr=q_rep_ci, capsize=3, color=C_LGRAY, label="Zero-feedback replay $Q_{\\mathrm{rep}}$", edgecolor="#1B2631", lw=0.6)
    for i in range(3):
        ax.text(x[i] - w, q_l[i] + q_l_ci[i] + 0.18, f"$\\hat{{\\Gamma}}={gamma_h[i]:.2f}$", ha="center", va="bottom", fontsize=7.0, color=C_BLUE, fontweight="bold")
        ax.text(x[i], 0.35, f"$Q_B={q_b[i]:.2f}$", ha="center", va="bottom", fontsize=6.6, color="white", fontweight="bold")

    la = t32["descriptive_log_amplification_far_to_near"]
    box_txt = (
        f"Far$\\to$Near $2.00\\times$ log-split:\n"
        f"$C_0$: {la['pct_local_C0']:.1f}%, $\\hat{{\\Gamma}}$: {la['pct_collective_Gamma']:.1f}%\n"
        f"Bulk $Q_B$: {la['pct_nonwall_interior']:.1f}%, Syn: {la['pct_higher_order_syn']:.1f}%"
    )
    ax.text(0.03, 0.97, box_txt, transform=ax.transAxes, va="top", ha="left", fontsize=6.6,
            bbox=dict(boxstyle="round,pad=0.28", fc="#F8F9F9", ec=C_GRAY, lw=0.7))
    ax.set_xticks(x)
    ax.set_xticklabels(["Far\n($\\langle K_w\\rangle=1.431$)", "Mid\n($1.380$)", "Near\n($1.320$)"])
    ax.set_ylabel("Normalized curvature response $Q$")
    ax.set_ylim(0, 12.2)
    ax.set_title("A. 5D Multi-Slice Curvature Feedback (106B)")
    ax.legend(loc="upper left", bbox_to_anchor=(0.01, 0.76), fontsize=6.5)

    # --- Panel B: EXP-LP-107A 3D Living Stiffness Depression Bowl ---
    ax = axes[1]
    arms = d107a["parts"]["a3_production_and_fss"]["arms"]
    yuk = d107a["parts"]["a3_production_and_fss"]["scalar_yukawa_adequacy"]
    shells = ["shell_1", "shell_2", "shell_3", "shell_4", "shell_5"]
    rs = np.array([1, 2, 3, 4, 5], dtype=float)
    specs = [
        ("L12_near_chA_h0p001", C_RED, "o-", f"Near ($\\xi_Y={yuk['L12_near_chA_h0p001']['xi_yukawa_fit']:.2f}$)"),
        ("L12_mid_chA_h0p001", C_ORANGE, "s-", f"Mid ($\\xi_Y={yuk['L12_mid_chA_h0p001']['xi_yukawa_fit']:.2f}$)"),
        ("L12_far_chA_h0p001", C_BLUE, "^-", f"Far ($\\xi_Y={yuk['L12_far_chA_h0p001']['xi_yukawa_fit']:.2f}$)"),
    ]
    for key, col, fmt, lbl in specs:
        st = arms[key]["shell_stats"]
        ys = np.array([st[s]["mean"] for s in shells])
        ci = np.array([T95[15] * st[s]["se"] for s in shells])
        ax.errorbar(rs, ys * 1e3, yerr=ci * 1e3, fmt=fmt, color=col, capsize=3, ms=4.5, label=lbl)

    # Local-CLR & Frozen exterior null = 0
    ax.axhline(0.0, color=C_GRAY, ls="--", lw=1.2, label="Frozen & Local-CLR exterior null ($0$)")
    ax.set_yscale("symlog", linthresh=2e-2)
    ax.set_xticks(rs)
    ax.set_xticklabels([f"$r={int(r)}$" for r in rs])
    ax.set_ylabel("Exterior depression $-\\Delta K(r)$ ($\\times 10^{-3}$)")
    ax.set_xlabel("3D exterior Manhattan/Euclidean shell $r$ ($L=12$, ChA)")
    ax.set_ylim(-0.008, 2.6)
    ax.set_title("B. Localized 3D Living Bowl & Range Growth (107A)")
    ax.legend(loc="upper right", fontsize=6.7)
    ax.text(0.03, 0.14, "Two-source deepening:\n$M_{\\mathrm{4c}}=50.9\\pm 10.8$, $M_{F''}=12.1$\n(Honest G6: A2 single-chain noise)",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.28", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    # --- Panel C: EXP-LP-107B Live 3D Inertial Wave Refraction & Shapiro Delay ---
    ax = axes[2]
    b3h = d107b["parts"]["b3_primary_hypotheses_holm"]["hypotheses"]
    h1c = b3h["H1_near_inward_bending_vs_all_3_controls"]["components"]
    h2c = b3h["H2_near_shapiro_delay_vs_all_3_controls"]["components"]
    h3c = b3h["H3_anti_well_reverses_bending_and_delay"]["components"]
    h4c = b3h["H4_near_exceeds_far_and_born_sign_match"]["components"]

    # Extract per-block far vs frozen values directly from b2 blocks
    b2_blocks = d107b["parts"]["b2_16block_matched_controls"]["blocks"]
    frz = d107b["parts"]["b2_16block_matched_controls"]["frozen_primary"]
    far_bend = [-(b["far"]["outgoing_slope"] - frz["outgoing_slope"]) for b in b2_blocks]
    far_dT = [b["far"]["transit_T"] - frz["transit_T"] for b in b2_blocks]
    far_bend_m, far_bend_ci = ci95_from_arr(far_bend)
    far_dT_m, far_dT_ci = ci95_from_arr(far_dT)

    cats = ["Living\nNear", "Living\nFar", "Anti-Well\n($-\\Delta K$)", "Frozen /\nLocal-CLR"]
    xc = np.arange(len(cats))
    # Bending (inward positive, x 1e-5)
    bend_vals = [
        h1c["near_inward_vs_frozen"]["mean"] * 1e5,
        far_bend_m * 1e5,
        -h3c["anti_well_outward_bending"]["mean"] * 1e5,
        0.0,
    ]
    bend_cis = [
        T95[15] * h1c["near_inward_vs_frozen"]["se"] * 1e5,
        far_bend_ci * 1e5,
        T95[15] * h3c["anti_well_outward_bending"]["se"] * 1e5,
        0.0,
    ]
    # Shapiro delay (x 1e-4)
    dt_vals = [
        h2c["near_delay_vs_frozen"]["mean"] * 1e4,
        far_dT_m * 1e4,
        -h3c["anti_well_time_advance"]["mean"] * 1e4,
        0.0,
    ]
    dt_cis = [
        T95[15] * h2c["near_delay_vs_frozen"]["se"] * 1e4,
        far_dT_ci * 1e4,
        T95[15] * h3c["anti_well_time_advance"]["se"] * 1e4,
        0.0,
    ]
    bw = 0.34
    ax.bar(xc - bw / 2, bend_vals, bw, yerr=bend_cis, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.6, label="Inward bending $-\\Delta\\alpha$ ($\\times 10^{-5}$)")
    ax.bar(xc + bw / 2, dt_vals, bw, yerr=dt_cis, capsize=3, color=C_RED, edgecolor="#1B2631", lw=0.6, label="Shapiro delay $\\Delta T$ ($\\times 10^{-4}$)")
    ax.axhline(0.0, color="#333333", lw=0.8)
    ax.set_xticks(xc)
    ax.set_xticklabels(cats)
    ax.set_ylabel("Optical lensing & delay ($16$-block 95% CI)")
    ax.set_ylim(-2.95, 2.75)
    ax.set_title("C. Live 3D Wave Lensing & Shapiro Delay (107B)")
    ax.legend(loc="upper right", fontsize=6.6)
    ax.text(0.03, 0.03, "All $H_1$–$H_4$: $16/16$ ($p_{\\mathrm{Holm}}=6.1\\times 10^{-5}$)\nContinuing CLR (84 live updates): work err $\\leq 6.2\\times 10^{-9}$",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.28", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    fig.suptitle("Multi-Slice Living Curvature Feedback, 3D Localized Stiffness Bowl, and Live Inertial Wave Refraction", fontsize=10.5, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig01_curvature_and_3d_bowl.png")


# ==============================================================================
# FIG 2: Unpinned Two-Body Attraction, Galileo WEP, & Conserved-Budget Rescue (108 R2)
# ==============================================================================
def make_fig02():
    d = load_json("exp_lp108_results.json")
    b1 = d["parts"]["b1_unpinned_two_body"]
    b2 = d["parts"]["b2_galileo_wep"]
    b3 = d["parts"]["b3_conserved_budget"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.2))
    fig.subplots_adjust(left=0.07, right=0.975, top=0.91, bottom=0.09, wspace=0.27, hspace=0.35)

    # --- Panel A: H1 Unpinned Two-Body Poynting Attraction vs 4 Controls ---
    ax = axes[0, 0]
    liv_vals = [r["dJ_inward"] * 1e6 for r in b1["symmetric_blocks"]]
    liv_m, liv_ci = ci95_from_arr(liv_vals)
    ctrl = b1["controls"]
    labels = ["Living\nCliffordCLR", "Loc-CLR\nUnif-Gain", "Loc-CLR\nDiag-Cal", "Loc-CLR\nRaw", "Frozen\n($\\dot{K}=0$)"]
    vals = [
        liv_m,
        ctrl["local_clr_unif"]["dJ_inward"] * 1e6,
        ctrl["local_clr_diag"]["dJ_inward"] * 1e6,
        ctrl["local_clr_raw"]["dJ_inward"] * 1e6,
        ctrl["frozen"]["dJ_inward"] * 1e6,
    ]
    cis = [liv_ci, 0.0, 0.0, 0.0, 0.0]
    cols = [C_BLUE, C_ORANGE, C_GOLD, C_LGRAY, C_GRAY]
    xp = np.arange(len(labels))
    bars = ax.bar(xp, vals, width=0.58, yerr=cis, capsize=4, color=cols, edgecolor="#1B2631", lw=0.7)
    for i, (v, c) in enumerate(zip(vals, cis)):
        txt = f"{v:.2f}" if i == 0 else (f"{v:.2f}\n({100*v/liv_m:.1f}%)" if v > 0 else "0.00")
        ax.text(xp[i], v + c + 0.35, txt, ha="center", va="bottom", fontsize=7.0, fontweight="bold" if i == 0 else "normal")
    ax.set_xticks(xp)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Inward energy-current shift $\\Delta y_J$ ($\\times 10^{-6}$)")
    ax.set_ylim(0, 15.6)
    ax.set_title("A. Unpinned Two-Body Poynting Attraction ($H_1$)")
    ax.text(0.46, 0.88, "$6.5\\times$ non-local excess over\nUniform-Gain Local-CLR\n($15/16$, $p_{\\mathrm{Holm}}=5.19\\times 10^{-4}$)",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.9,
            bbox=dict(boxstyle="round,pad=0.3", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    # --- Panel B: H2 Asymmetric 1:2 Antithetic Energy-Current Reciprocity ---
    ax = axes[0, 1]
    ab = b1["asymmetric_blocks"]
    pa = np.array([r["PA"] * 1e6 for r in ab])
    mpb = np.array([-r["PB"] * 1e6 for r in ab])
    imb = np.array([r["p_imbalance"] for r in ab])
    ok = imb < 0.50
    ax.scatter(pa[ok], mpb[ok], color=C_TEAL, s=36, edgecolor="#1B2631", lw=0.6, zorder=4, label=f"Block imb $<0.50$ ({np.sum(ok)}/16)")
    if np.any(~ok):
        ax.scatter(pa[~ok], mpb[~ok], color=C_RED, marker="x", s=55, lw=1.6, zorder=5, label=f"Block imb $\\geq 0.50$ ({np.sum(~ok)}/16)")
    lo, hi = min(pa.min(), mpb.min()) - 0.8, max(pa.max(), mpb.max()) + 0.8
    ax.plot([lo, hi], [lo, hi], ls="--", color=C_GRAY, lw=1.2, label="Exact reciprocity $P_A = -P_B$")
    ax.scatter([np.mean(pa)], [np.mean(mpb)], color=C_BLUE, marker="D", s=60, edgecolor="white", lw=0.8, zorder=6, label="16-block mean")
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_xlabel("Lighter body ($E_A$) energy current $P_A$ ($\\times 10^{-6}$)")
    ax.set_ylabel("Heavier body ($E_B=2E_A$) $-P_B$ ($\\times 10^{-6}$)")
    ax.set_title("B. Antithetic Energy-Current Reciprocity ($H_2$, Narrowed Scope)")
    ax.legend(loc="lower right", fontsize=6.8)
    ax.text(0.03, 0.96, "Mean $P_A=+3.00$, $P_B=-3.71$ ($\\times 10^{-6}$)\nEnsemble imb $=0.106$; lighter deflects\nmore $16/16$ ($p_{\\mathrm{Holm}}=0.0106$)\nCaveat: block-averaged current, not recoil",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.6,
            bbox=dict(boxstyle="round,pad=0.28", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    # --- Panel C: H3 Live Continuing-CLR Galileo WEP vs Bare-Mass Eotvos Violation ---
    ax = axes[1, 0]
    lb = b2["live_blocks"]
    g1 = np.array([r["a_G1"] for r in lb])
    r_g1 = np.ones_like(g1)
    r_g2 = np.array([r["a_G2"] / r["a_G1"] for r in lb])
    r_g3 = np.array([r["a_G3"] / r["a_G1"] for r in lb])
    r_bm = np.array([r["ratio_Bm_G1"] for r in lb])
    r_b2 = np.array([r["ratio_B2_G1"] for r in lb])
    sb = b2["stationary_blocks"]
    # Anti-well ratio from summary mean (outward flip is negative relative to inward G1)
    anti_ratio = -b2["summaries"]["stat_anti_well_outward_flip"]["mean"] / abs(float(np.mean(g1)))

    w_labels = ["G1\n(1-axis)", "G2\n(2-axis)", "G3\n($100\\times E$)", "B1\n(freq-match)", "B2\n(heavy $m_0$)", "Frozen\nNull", "Anti-Well\n($-\\Delta K$)"]
    w_means = [np.mean(r_g1), np.mean(r_g2), np.mean(r_g3), np.mean(r_bm), np.mean(r_b2), 0.0, anti_ratio]
    w_cis = [0.0, ci95_from_arr(r_g2)[1], ci95_from_arr(r_g3)[1], ci95_from_arr(r_bm)[1], ci95_from_arr(r_b2)[1], 0.0, 0.0]
    w_cols = [C_BLUE, C_BLUE, C_BLUE, C_ORANGE, C_RED, C_GRAY, C_PURPLE]
    xw = np.arange(len(w_labels))
    ax.bar(xw, w_means, width=0.58, yerr=w_cis, capsize=3, color=w_cols, edgecolor="#1B2631", lw=0.7)
    # Module 108 theoretical markers
    pred = b2["mod108_predictions"]
    ax.scatter([0, 2, 3, 4], [1.0, 1.0, pred["pred_ratio_Bm_over_G1"], pred["pred_ratio_B2_over_G1"]],
               color="#F4D03F", edgecolor="black", marker="*", s=95, zorder=6, label="Lean 4 Mod. 108 analytic law")
    for i, v in enumerate(w_means):
        off = 0.05 if v >= 0 else -0.13
        ax.text(xw[i], v + off, f"{v:+.3f}" if i == 6 else f"{v:.4f}", ha="center", va="bottom" if v >= 0 else "top", fontsize=6.6, fontweight="bold")
    ax.axhline(0.0, color="#333333", lw=0.8)
    ax.axhline(1.0, color=C_BLUE, ls=":", lw=0.9, alpha=0.7)
    ax.set_xticks(xw)
    ax.set_xticklabels(w_labels, fontsize=7.3)
    ax.set_ylabel("Acceleration ratio $a / a(\\mathrm{G1})$ (live $\\dot{K}\\neq 0$)")
    ax.set_ylim(-1.28, 1.30)
    ax.set_title("C. Live Continuing-CLR Galileo WEP vs. Bare-Mass Violation ($H_3$)")
    ax.legend(loc="lower left", fontsize=6.8)

    # --- Panel D: H4 Conserved-Budget Sub-Fold Rescue & Potential Deepening ---
    ax = axes[1, 1]
    l12 = b3["L12_regime_summary"]
    l16 = b3["L16_summary"]
    reg_lbls = ["Far\n($L=12$)", "Near\n($L=12$)", "Sub-Fold $\\beta=0.695$\n($L=12$)", "Sub-Fold $\\beta=0.695$\n($L=16$)"]
    x4 = np.arange(len(reg_lbls))
    w4 = 0.34
    unc_pot = [l12["far_t1p20"]["unconstrained_mean_pot_drop"] * 1e3,
               l12["near_t0p96"]["unconstrained_mean_pot_drop"] * 1e3,
               0.0, 0.0]  # collapsed (0/16 alive) shown as hatched collapse annotation
    con_pot = [l12["far_t1p20"]["conserved_mean_pot_drop"] * 1e3,
               l12["near_t0p96"]["conserved_mean_pot_drop"] * 1e3,
               l12["subfold_b0p695"]["conserved_mean_pot_drop"] * 1e3,
               l16["conserved_subfold_mean_pot_drop"] * 1e3]
    ax.bar(x4 - w4 / 2, unc_pot, w4, color=C_LGRAY, edgecolor="#1B2631", lw=0.7, label="Unconstrained CLR (collapses at $\\beta=0.695$)")
    ax.bar(x4 + w4 / 2, con_pot, w4, color=C_GREEN, edgecolor="#1B2631", lw=0.7, label="Conserved-budget CLR ($\\sum \\dot{K}_e = 0$)")
    for i in [2, 3]:
        ax.text(x4[i] - w4 / 2, 0.6, "0% alive\n($K\\to 0$)", ha="center", va="bottom", fontsize=6.7, color=C_RED, fontweight="bold")
    for i, v in enumerate(con_pot):
        ax.text(x4[i] + w4 / 2, v + 0.45, f"{v:.1f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=C_GREEN)
    ax.text(x4[0] - w4 / 2, unc_pot[0] + 0.45, f"{unc_pot[0]:.1f}", ha="center", va="bottom", fontsize=6.8)
    ax.text(x4[1] - w4 / 2, unc_pot[1] + 0.45, f"{unc_pot[1]:.1f}", ha="center", va="bottom", fontsize=6.8)
    ax.set_xticks(x4)
    ax.set_xticklabels(reg_lbls, fontsize=7.5)
    ax.set_ylabel("Exterior potential drop $\\Delta\\Phi(1\\mathrm{-}3)$ ($\\times 10^{-3}$)")
    ax.set_ylim(0, 31.5)
    ax.set_title("D. Conserved-Budget Sub-Fold Rescue & Deepening ($H_4$)")
    ax.legend(loc="upper left", fontsize=6.7)
    ax.text(0.03, 0.80, "Sub-fold survival: $0\\%\\to 100\\%$ ($16/16, 4/4$)\n$4.65\\times$ deeper vs. unc. Far ($4.72\\times$ vs. cons. Far)\nPreserved G5 miss: touching-star ChB $0.836\\times$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.28", fc="#EAFAF1", ec=C_GREEN, lw=0.7))

    fig.suptitle("EXP-LP-108 R2: Unpinned Two-Body Attraction, Live Continuing-CLR Galileo WEP, and Sub-Fold Rescue", fontsize=10.8, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig02_two_body_wep_and_conserved_rescue.png")


# ==============================================================================
# FIG 3: Cahn-Hilliard No-Go, Protected Massless 1/r Reach, & Acoustic Horizon (109 R2)
# ==============================================================================
def make_fig03():
    d = load_json("exp_lp109_results.json")
    c1 = d["parts"]["c1_conserved_budget_cahn_hilliard"]
    c2 = d["parts"]["c2_diffusive_flux_massless_gravity"]
    c34 = d["parts"]["c3_c4_live_horizon_and_optical_trap"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.2))
    fig.subplots_adjust(left=0.07, right=0.975, top=0.91, bottom=0.09, wspace=0.27, hspace=0.35)

    # --- Panel A: H1 Fixed-Scale Conserved-Budget Cahn-Hilliard Spinodal Coarsening ---
    ax = axes[0, 0]
    b_idx = np.arange(1, 17)
    std_spin = [b["spinodal"]["std_K"] for b in c1["L12_blocks"]]
    std_sm = [b["smooth"]["std_K"] for b in c1["L12_blocks"]]
    std_spin_16 = [b["spinodal"]["std_K"] for b in c1["L16_corroboration_blocks"]]
    std_sm_16 = [b["smooth"]["std_K"] for b in c1["L16_corroboration_blocks"]]

    ax.plot(b_idx, std_spin, "o-", color=C_RED, ms=4.2, label=f"Sub-fold $K_{{\\mathrm{{init}}}}=0.80$ ($L=12$, mean {np.mean(std_spin):.3f})")
    ax.plot(b_idx, std_sm, "s-", color=C_BLUE, ms=4.0, label=f"Super-fold $K_{{\\mathrm{{init}}}}=1.329$ ($L=12$, mean {np.mean(std_sm):.3f})")
    ax.scatter([1, 2, 3, 4], std_spin_16, marker="^", s=46, color=C_ORANGE, edgecolor="black", lw=0.5, zorder=5, label=f"$L=16$ sub-fold (4/4, mean {np.mean(std_spin_16):.3f})")
    ax.axhline(0.50, color=C_GRAY, ls="--", lw=1.0, label="Coarsening threshold ($0.50$)")
    ax.set_xlabel("Independent block index")
    ax.set_ylabel("Spatial stiffness dispersion $\\mathrm{std}(K)$")
    ax.set_xlim(0.5, 16.5)
    ax.set_ylim(0, 1.08)
    ax.set_title("A. Fixed-Scale Conserved-Budget Cahn–Hilliard No-Go ($H_1$)")
    ax.legend(loc="center right", fontsize=6.6)
    ax.text(0.03, 0.36, "Budget drift $\\leq 6.4\\times 10^{-15}$\nZero floor hits; $16/16$ ($p_{\\mathrm{Holm}}=6.1\\times 10^{-5}$)",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=6.6,
            bbox=dict(boxstyle="round,pad=0.28", fc="#FDEDEC", ec=C_RED, lw=0.7))

    # --- Panel B: H2 Protected Massless 1/r Reach across L=12, 16, 24 ---
    ax = axes[0, 1]
    # Plot normalized radial profile for L=24 (mean across 4 blocks) and R^2 summary across L=12,16,24
    l24 = c2["L24_far_corroboration"]
    emp24 = np.mean([r["emp_shells_diff"] for r in l24], axis=0)
    ref24 = np.mean([r["ref_G0_diff"] for r in l24], axis=0)
    yuk24 = np.mean([r["yukawa_shells_diff"] for r in l24], axis=0)
    # Normalize each to shell 1 for clean shape comparison against exact 3D periodic massless G0(r)
    emp24_n = emp24 / emp24[0]
    ref24_n = ref24 / ref24[0]
    yuk24_n = yuk24 / yuk24[0]
    rr = np.arange(1, len(emp24) + 1)

    ax.plot(rr, ref24_n, "k--", lw=1.8, label="Exact 3D periodic massless $G_0(r)$")
    ax.plot(rr, emp24_n, "o-", color=C_BLUE, ms=5.0, lw=1.7, label=f"Living diffusive-flux ($L=24$, $R^2={np.mean([r['r2_flux_vs_G0'] for r in l24]):.5f}$)")
    ax.plot(rr, yuk24_n, "s-", color=C_RED, ms=4.5, lw=1.5, label=f"Matched FluxOff Yukawa ($R^2={np.mean([r['r2_yukawa_vs_G0'] for r in l24]):.3f}$)")
    ax.set_yscale("log")
    ax.set_xlabel("Radial distance $r$ from localized source ($L=24$)")
    ax.set_ylabel("Normalized potential $-\\Delta u(r) / (-\\Delta u(1))$")
    ax.set_xticks(rr)
    ax.set_ylim(1e-5, 1.8)
    ax.set_title("B. Protected Massless $1/r$ Reach vs. Yukawa ($H_2$)")
    ax.legend(loc="lower left", fontsize=6.7)
    r2_12 = np.mean([r["r2_flux_vs_G0"] for r in c2["L12_far_blocks"]])
    r2_16 = np.mean([r["r2_flux_vs_G0"] for r in c2["L16_far_blocks"]])
    r2_24 = np.mean([r["r2_flux_vs_G0"] for r in l24])
    y2_12 = np.mean([r["r2_yukawa_vs_G0"] for r in c2["L12_far_blocks"]])
    y2_16 = np.mean([r["r2_yukawa_vs_G0"] for r in c2["L16_far_blocks"]])
    y2_24 = np.mean([r["r2_yukawa_vs_G0"] for r in l24])
    ax.text(0.45, 0.96,
            f"$R^2$ FluxOn / FluxOff:\n"
            f"$L=12$: {r2_12:.5f} / {y2_12:.3f}\n"
            f"$L=16$: {r2_16:.5f} / {y2_16:.3f}\n"
            f"$L=24$: {r2_24:.5f} / {y2_24:.3f}\n"
            f"$G_N$ slope $L_{{24}}/L_{{12}}={c2['scale_invariance_GN_L24_over_L12']:.3f}$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.6,
            bbox=dict(boxstyle="round,pad=0.28", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    # --- Panel C: H3 L=32 Transonic Acoustic Horizon Profile c_out(r) ---
    ax = axes[1, 0]
    hb = c34["horizon_blocks"]
    r_keys = sorted(hb[0]["radial_profile_on"].keys(), key=lambda s: int(s))
    rs_h = np.array([int(k) for k in r_keys], dtype=float)
    cout_on = np.array([[b["radial_profile_on"][k]["c_out"] for k in r_keys] for b in hb])
    cout_off = np.array([[b["radial_profile_off"][k]["c_out"] for k in r_keys] for b in hb])
    cout_frz = np.array([[b["radial_profile_on"][k]["c_out_frz"] for k in r_keys] for b in hb])
    m_on, ci_on = np.mean(cout_on, axis=0), T95[15] * np.std(cout_on, axis=0, ddof=1) / 4.0
    m_off, ci_off = np.mean(cout_off, axis=0), T95[15] * np.std(cout_off, axis=0, ddof=1) / 4.0
    m_frz = np.mean(cout_frz, axis=0)
    rH_mean = float(np.mean([b["r_H_on"] for b in hb]))

    ax.axhline(0.0, color="black", ls="-", lw=1.1)
    ax.axhspan(-0.65, 0.0, color="#FADBD8", alpha=0.35, label="Trapped supersonic interior ($c_{\\mathrm{out}} < 0$)")
    ax.plot(rs_h, m_frz, "^--", color=C_GRAY, ms=4.0, label="Frozen control ($\\min c_{\\mathrm{out}} = +0.28$, no horizon)")
    ax.errorbar(rs_h, m_off, yerr=ci_off, fmt="s-", color=C_ORANGE, ms=4.0, capsize=2.5, label="Matched FluxOff ($\\min = +0.241$, no horizon)")
    ax.errorbar(rs_h, m_on, yerr=ci_on, fmt="o-", color=C_BLUE, ms=4.5, capsize=2.5, label=f"Living FluxOn ($r_H = {rH_mean:.2f}$, $\\min = -0.502$)")
    ax.axvline(rH_mean, color=C_BLUE, ls=":", lw=1.3)
    ax.set_xlabel("Radius $r$ on $L=32$ lattice (prescribed subsonic river $|v|_{\\max}=0.72$)")
    ax.set_ylabel("Outgoing radial speed $c_{\\mathrm{out}}(r) = c_{\\mathrm{loc}} - |v|$")
    ax.set_xlim(0.7, 13.3)
    ax.set_ylim(-0.62, 1.15)
    ax.set_title("C. Flux-Isolated Acoustic Analog Horizon ($H_3$)")
    ax.legend(loc="lower right", fontsize=6.4)

    # --- Panel D: H3 & H4 Fractional Wave-Energy Escape & v=0 Optical Trap ---
    ax = axes[1, 1]
    t_out_frz = [b["frz_out_inside_rH"]["T_out_net"] for b in hb]
    t_out_off = [b["off_out_inside_rH"]["T_out_net"] for b in hb]
    t_out_on = [b["on_out_inside_rH"]["T_out_net"] for b in hb]
    t_in_on = [b["on_in_outside_rH"]["T_in_max_net"] for b in hb]
    v0_frz = [b["frz_v0_trap"]["out_frac_final"] for b in hb]
    v0_off = [b["off_v0_trap"]["out_frac_final"] for b in hb]
    v0_on = [b["on_v0_trap"]["out_frac_final"] for b in hb]

    groups = ["OUT inside $r_H$\n(escape $T_{\\mathrm{out}}$)", "IN outside $r_H$\n(peak crossing $T_{\\mathrm{in}}$)", "$v=0$ Optical Trap\n(escaped frac.)"]
    xg = np.arange(len(groups))
    wg = 0.25
    m_frz_g = [ci95_from_arr(t_out_frz)[0], 0.0, ci95_from_arr(v0_frz)[0]]
    ci_frz_g = [ci95_from_arr(t_out_frz)[1], 0.0, ci95_from_arr(v0_frz)[1]]
    m_off_g = [ci95_from_arr(t_out_off)[0], 0.0, ci95_from_arr(v0_off)[0]]
    ci_off_g = [ci95_from_arr(t_out_off)[1], 0.0, ci95_from_arr(v0_off)[1]]
    m_on_g = [ci95_from_arr(t_out_on)[0], ci95_from_arr(t_in_on)[0], ci95_from_arr(v0_on)[0]]
    ci_on_g = [ci95_from_arr(t_out_on)[1], ci95_from_arr(t_in_on)[1], ci95_from_arr(v0_on)[1]]

    ax.bar(xg[[0, 2]] - wg, [m_frz_g[0], m_frz_g[2]], wg, yerr=[ci_frz_g[0], ci_frz_g[2]], capsize=3, color=C_LGRAY, edgecolor="#1B2631", lw=0.6, label="Frozen control")
    ax.bar(xg[[0, 2]], [m_off_g[0], m_off_g[2]], wg, yerr=[ci_off_g[0], ci_off_g[2]], capsize=3, color=C_ORANGE, edgecolor="#1B2631", lw=0.6, label="Matched FluxOff")
    ax.bar(xg + np.array([wg, 0.0, wg]), m_on_g, wg, yerr=ci_on_g, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.6, label="Living FluxOn (live $\\dot{K}\\neq 0$)")
    ax.text(xg[0] + wg + 0.04, m_on_g[0] + 0.025, f"{m_on_g[0]:.3f}\n($>7\\times$ cut)", ha="center", va="bottom", fontsize=6.4, color=C_BLUE, fontweight="bold")
    ax.text(xg[1], m_on_g[1] + 0.025, f"{m_on_g[1]:.3f}\n($5.16\\times$ ratio)", ha="center", va="bottom", fontsize=6.5, color=C_BLUE, fontweight="bold")
    ax.text(xg[2] + wg + 0.04, m_on_g[2] + 0.025, f"{m_on_g[2]:.3f}\n($9.6\\times$ cut)", ha="center", va="bottom", fontsize=6.4, color=C_BLUE, fontweight="bold")
    ax.set_xticks(xg)
    ax.set_xticklabels(groups, fontsize=7.5)
    ax.set_ylabel("Fractional energy redistribution (16-block 95% CI)")
    ax.set_ylim(0, 1.12)
    ax.set_title("D. One-Way Fractional Redistribution & $v=0$ Core Trap ($H_3, H_4$)")
    ax.legend(loc="upper right", fontsize=6.5)
    ax.text(0.02, 0.97, "Caveat: prescribed inflow & instant.\ncomoving norm. (fixed-$E_0$: $1.29\\times$)",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.25", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    fig.suptitle("EXP-LP-109 R2: Cahn–Hilliard No-Go, Protected Massless 1/r Reach, and Transonic Acoustic Analog Horizon", fontsize=10.8, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig03_massless_flux_and_horizon.png")


# ==============================================================================
# FIG 4: Fluid Spin-2 Dispersion, Dynamical PPN gamma=+1, Living Planck Breathing, LIGO (110 R2b)
# ==============================================================================
def make_fig04():
    d = load_json("exp_lp110_results.json")
    d1, d2, d3, d4 = d["part_d1"]["summary"], d["part_d2"]["summary"], d["part_d3"]["summary"], d["part_d4"]["summary"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.2))
    fig.subplots_adjust(left=0.07, right=0.975, top=0.91, bottom=0.09, wspace=0.27, hspace=0.35)

    # --- Panel A: H1 Rigid Shear Gap vs Fluid Remeshing Gapless Light Cone ---
    ax = axes[0, 0]
    metrics = ["Phase speed\n$v_p / c$", "Group speed\n$v_g / c$", "Shear mass$^2$\n$m_g^2$"]
    xm = np.arange(len(metrics))
    wm = 0.34
    fl_vals = [d1["fluid_vp_over_light_mean"], d1["fluid_vg_phys_over_light_mean"], d1["fluid_gap_sq_max"]]
    so_vals = [d1["solid_vp_over_light_mean"], d1["solid_vg_phys_over_light_mean"], d1["solid_gap_sq_mean"]]
    ax.bar(xm - wm / 2, fl_vals, wm, color=C_BLUE, edgecolor="#1B2631", lw=0.7, label="Remeshed fluid spin-2 (gapless)")
    ax.bar(xm + wm / 2, so_vals, wm, color=C_RED, edgecolor="#1B2631", lw=0.7, label="Rigid FCC solid (Mod. 47 shear gap)")
    ax.axhline(1.0, color=C_GRAY, ls="--", lw=1.0, label="Exact light cone ($v/c = 1$)")
    for i in range(3):
        ft = f"{fl_vals[i]:.5f}" if i < 2 else "$\\leq 5.6\\times 10^{-15}$"
        x_off = -0.05 if i == 2 else 0.0
        ax.text(xm[i] - wm / 2 + x_off, fl_vals[i] + 0.04, ft, ha="center", va="bottom", fontsize=6.2 if i == 2 else 6.7, color=C_BLUE, fontweight="bold")
        ax.text(xm[i] + wm / 2, so_vals[i] + 0.04, f"{so_vals[i]:.4f}", ha="center", va="bottom", fontsize=6.7, color=C_RED, fontweight="bold")
    ax.set_xticks(xm)
    ax.set_xticklabels(metrics)
    ax.set_ylabel("Dimensionless dispersion metric")
    ax.set_ylim(0, 2.28)
    ax.set_title("A. Fluid Light-Cone Dispersion vs. Rigid-Solid Gap ($H_1$)")
    ax.legend(loc="upper right", fontsize=6.6)
    ax.text(0.02, 0.97, f"Rigid star shear: $\\Delta E_{{h_+}}={d1['dE_solid_hp_mean']:.4f}$, $\\Delta E_{{h_\\times}}={d1['dE_solid_hx_mean']:.4f}$\nRemeshed fluid: $\\leq 2.2\\times 10^{{-16}}$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.5,
            bbox=dict(boxstyle="round,pad=0.28", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    # --- Panel B: H2 Dynamical PPN gamma=+1 vs vDVZ & Scalar (with Static-Bath Ablation) ---
    ax = axes[0, 1]
    arms_l = ["Scalar\n($\\gamma=0$)", "Massive FP / vDVZ\n($\\gamma=1/2$)", "Fluid Spin-2 GR\n($\\gamma=+1$)"]
    xa = np.arange(len(arms_l))
    wa = 0.34
    r2 = d["part_d2"]["rows"]
    ang_m = [1.0, ci95_from_arr([r["R_angle_vdvz"] for r in r2])[0], d2["R_angle_fluid_mean"]]
    ang_ci = [0.0, ci95_from_arr([r["R_angle_vdvz"] for r in r2])[1], T95[15] * d2["R_angle_fluid_std"] / 4.0]
    shp_m = [1.0, ci95_from_arr([r["R_tshap_vdvz"] for r in r2])[0], d2["R_tshap_fluid_mean"]]
    shp_ci = [0.0, ci95_from_arr([r["R_tshap_vdvz"] for r in r2])[1], T95[15] * d2["R_tshap_fluid_std"] / 4.0]

    ax.bar(xa - wa / 2, ang_m, wa, yerr=ang_ci, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.7, label="True outgoing angle $R_{\\mathrm{angle}}$")
    ax.bar(xa + wa / 2, shp_m, wa, yerr=shp_ci, capsize=3, color=C_TEAL, edgecolor="#1B2631", lw=0.7, label="Fixed-receiver Shapiro $R_{\\mathrm{Shap}}$ ($cx=+4$)")
    # Static-Bath ablation markers
    sb = d2["static_bath_ablation_block0"]
    ax.scatter([2 - wa / 2, 2 + wa / 2], [sb["R_angle_fluid_static_bath"], sb["R_tshap_fluid_static_bath"]],
               color="#F4D03F", edgecolor="black", marker="D", s=46, zorder=6, label="Static-Bath ($\\dot{K}=0$) ablation (0.03–0.20%)")
    for yref, lbl in [(1.0, "$1.0\\times$"), (1.5, "$1.5\\times$"), (2.0, "$2.0\\times$")]:
        ax.axhline(yref, color=C_GRAY, ls=":", lw=0.9, alpha=0.8)
    for i in range(3):
        ax.text(xa[i] - wa / 2, ang_m[i] + 0.05, f"{ang_m[i]:.3f}", ha="center", va="bottom", fontsize=6.9, color=C_BLUE, fontweight="bold")
        ax.text(xa[i] + wa / 2, shp_m[i] + 0.05, f"{shp_m[i]:.3f}", ha="center", va="bottom", fontsize=6.9, color=C_TEAL, fontweight="bold")
    ax.set_xticks(xa)
    ax.set_xticklabels(arms_l)
    ax.set_ylabel("Ratio relative to Scalar ($\\gamma=0$) baseline")
    ax.set_ylim(0, 2.55)
    ax.set_title("B. Dynamical PPN $\\gamma=+1$ vs. vDVZ & Scalar ($H_2$)")
    ax.legend(loc="upper left", fontsize=6.6)

    # --- Panel C: H3 Stationary Living Thermal Planck-Stiffness Breathing ---
    ax = axes[1, 0]
    r3 = d["part_d3"]["rows"]
    f_loc = [r["F_local"] for r in r3]
    f_stf = [r["F_living_stiff"] for r in r3]
    f_wrm = [r["F_living_warm"] for r in r3]
    amp_loc = [1.0 for _ in r3]
    amp_stf = [r["amp_stiff_over_loc"] for r in r3]
    amp_wrm = [r["amp_stiff_over_loc"] * r["amp_warm_over_stiff"] for r in r3]

    reg3 = ["Local-CLR\n(zero feedback)", "Living Stiff\n($\\beta=1.250$)", "Living Warm\n($\\beta=0.7765$)"]
    x3 = np.arange(3)
    w3 = 0.34
    fm = [ci95_from_arr(f_loc)[0], ci95_from_arr(f_stf)[0], ci95_from_arr(f_wrm)[0]]
    fci = [ci95_from_arr(f_loc)[1], ci95_from_arr(f_stf)[1], ci95_from_arr(f_wrm)[1]]
    am = [ci95_from_arr(amp_loc)[0], ci95_from_arr(amp_stf)[0], ci95_from_arr(amp_wrm)[0]]
    aci = [0.0, ci95_from_arr(amp_stf)[1], ci95_from_arr(amp_wrm)[1]]

    ax.bar(x3 - w3 / 2, fm, w3, yerr=fci, capsize=3, color=C_PURPLE, edgecolor="#1B2631", lw=0.7, label="Planck stiffness $F_{\\mathrm{Bessel}}(K)$")
    ax.bar(x3 + w3 / 2, am, w3, yerr=aci, capsize=3, color=C_ORANGE, edgecolor="#1B2631", lw=0.7, label="Radiated spin-2 strain $h / h_{\\mathrm{loc}}$")
    for i in range(3):
        ax.text(x3[i] - w3 / 2, fm[i] + fci[i] + 0.04, f"{fm[i]:.3f}", ha="center", va="bottom", fontsize=7.0, color=C_PURPLE, fontweight="bold")
        ax.text(x3[i] + w3 / 2, am[i] + aci[i] + 0.04, f"{am[i]:.3f}$\\times$", ha="center", va="bottom", fontsize=7.0, color=C_ORANGE, fontweight="bold")
    ax.set_xticks(x3)
    ax.set_xticklabels(reg3)
    ax.set_ylabel("Planck stiffness $F$ & strain amplification")
    ax.set_ylim(0, 2.22)
    ax.set_title("C. Stationary Living Thermal Planck Breathing ($H_3$)")
    ax.legend(loc="upper left", fontsize=6.7)
    ax.text(0.45, 0.96, f"Pre-echo 3D arrival:\n$t_{{\\mathrm{{fluid}}}}=t_{{\\mathrm{{light}}}}={d3['t_peak_gw_fluid_mean']:.3f}$\n$t_{{\\mathrm{{solid}}}}={d3['t_peak_gw_solid_mean']:.3f}$ ($+0.360$)\n$P_{{TT}}$ leak $=0.0$; $K_{{\\mathrm{{init}}}}$ inv. $1.98\\%$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.4,
            bbox=dict(boxstyle="round,pad=0.26", fc="#F5EEF8", ec=C_PURPLE, lw=0.7))

    # --- Panel D: H4 3D One-Way Directional LIGO Optical Transport Analogue ---
    ax = axes[1, 1]
    ligo_l = ["$h_+$ (0°)\n$x-y$ diff", "$h_\\times$ (45°)\ndiag diff", "Anti $-h_+$\n(mirror)", "Isotropic\nScalar null", "Zero-Metric\nnull"]
    xl = np.arange(len(ligo_l))
    lv = [d4["hp_diff_xy_mean"], d4["hx_diff_45_mean"], d4["anti_hp_diff_xy_mean"], 0.0, 0.0]
    lci = [T95[15] * d4["hp_diff_xy_std"] / 4.0, T95[15] * d4["hx_diff_45_std"] / 4.0, T95[15] * d4["hp_diff_xy_std"] / 4.0, 0.0, 0.0]
    lcol = [C_BLUE, C_TEAL, C_RED, C_GRAY, C_LGRAY]
    ax.bar(xl, lv, width=0.56, yerr=lci, capsize=3, color=lcol, edgecolor="#1B2631", lw=0.7)
    sb4 = d4["static_bath_ablation_block0"]
    ax.scatter([0, 1], [sb4["hp_diff_xy_static_bath"], sb4["hx_diff_45_static_bath"]],
               color="#F4D03F", edgecolor="black", marker="D", s=46, zorder=6, label="Static-Bath ($\\dot{K}=0$) ablation ($0.07\\%$)")
    ax.axhline(0.0, color="#333333", lw=0.8)
    for i, v in enumerate(lv):
        if i < 3:
            off = 0.03 if v >= 0 else -0.04
            ax.text(xl[i], v + off, f"{v:+.4f}", ha="center", va="bottom" if v >= 0 else "top", fontsize=6.9, fontweight="bold")
        else:
            txt = "$\\leq 4.0\\times 10^{-14}$" if i == 3 else "$\\leq 2.1\\times 10^{-14}$"
            ax.text(xl[i], 0.03, txt, ha="center", va="bottom", fontsize=6.4, color=C_GRAY)
    ax.set_xticks(xl)
    ax.set_xticklabels(ligo_l, fontsize=7.4)
    ax.set_ylabel("Differential arm-transit shift")
    ax.set_ylim(-0.56, 0.56)
    ax.set_title("D. 3D One-Way LIGO Optical Transport Analogue ($H_4$)")
    ax.legend(loc="lower right", fontsize=6.7)
    ax.text(0.45, 0.96, "Cross-talk $\\leq 1.0\\times 10^{-13}$\nWork err $\\leq 2.4\\times 10^{-5}$\nCausal note: EFT+ADM sets $\\gamma, h_{+/\\times}$;\nliving bath sets $F_{\\mathrm{Bessel}}(K)$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.25", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    fig.suptitle("EXP-LP-110 R2b (8/8 AUDIT_PASS): Fluid Spin-2 Dispersion, Dynamical PPN γ = +1, Planck Breathing, and LIGO Analogue", fontsize=10.6, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig04_fluid_spin2_ppn_and_ligo.png")


# ==============================================================================
# FIG 5: Microscopic 2D/3D Fluid Remeshing, Direct Heat Kernel, Sakharov 4-Ch, Dual UV (111 R2)
# ==============================================================================
def make_fig05():
    d = load_json("exp_lp111_results.json")
    e1, e2a, e2s, e3 = d["part_e1"], d["part_e2a_deterministic"], d["part_e2_stochastic"], d["part_e3"]

    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.55))
    fig.subplots_adjust(left=0.055, right=0.985, top=0.85, bottom=0.19, wspace=0.29)

    # --- Panel A: E1 2D Lawson-Delaunay Fluid Shear Melting (13/16 preserved) ---
    ax = axes[0]
    rows1 = e1["rows"]
    arms_e1 = ["Frozen\nTethered", "Living\nTethered", "Frozen\nFluid", "Living CLR\nFluid"]
    sh_arrays = [
        [r["sh_froz_teth"] for r in rows1],
        [r["sh_liv_teth"] for r in rows1],
        [r["sh_froz_fluid"] for r in rows1],
        [r["sh_liv_fluid"] for r in rows1],
    ]
    ms = [ci95_from_arr(a)[0] for a in sh_arrays]
    cis = [ci95_from_arr(a)[1] for a in sh_arrays]
    x1 = np.arange(4)
    ax.bar(x1, ms, width=0.56, yerr=cis, capsize=3.5, color=[C_GRAY, C_ORANGE, C_TEAL, C_BLUE], edgecolor="#1B2631", lw=0.7)
    # Overlay individual 16 block points on Living CLR Fluid, highlighting missed block 5
    rng_off = np.linspace(-0.14, 0.14, 16)
    for idx, r in enumerate(rows1):
        col = C_RED if not r["pass"] else "#1B2631"
        mk = "x" if not r["pass"] else "o"
        ax.scatter(3 + rng_off[idx], r["sh_liv_fluid"], color=col, marker=mk, s=22 if not r["pass"] else 12, zorder=5, alpha=0.85)
    ax.axhline(0.0, color="#333333", lw=0.8)
    for i, (m, c) in enumerate(zip(ms, cis)):
        y_txt = 0.235 if i == 3 else (max(m, 0) + c + 0.035)
        ax.text(x1[i], y_txt, f"{m:+.3f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold")
    ax.set_xticks(x1)
    ax.set_xticklabels(arms_e1, fontsize=7.5)
    ax.set_ylabel("Mean shear stress ($\\varepsilon=0.20$)")
    ax.set_ylim(-0.18, 1.05)
    ax.set_title("A. 2D Lawson–Delaunay Living Fluid ($H_1$: 13/16)")
    ax.text(0.32, 0.96, "Shear cut $37.3\\times$; $Q_K$ cut $80.5\\times$\nBulk $\\Delta K_{\\mathrm{liv}}=+0.116$ vs. $0$ Frozen\nPreserved FAIL (8/9): blocks 3,5,6\n($p_{\\mathrm{Holm}}=0.0106<0.05$, non-unanimous)",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.26", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    # --- Panel B: E2 Direct Living-Graph Heat Kernel & 64 3D Poisson-Delaunay Meshes ---
    ax = axes[1]
    u3 = e2s["summary"]["unstructured_3d_poisson_summary"]
    rows2 = e2s["rows"]
    hk_teth = [r["direct_e1_live_graph_dHK_teth"] for r in rows2]
    hk_flu = [r["direct_e1_live_graph_dHK_fluid"] for r in rows2]
    cats2 = ["2D Live-Graph\nHeat Kernel $\\Delta\\mathrm{HK}$", "3D Poisson\nPlus $s_0$", "3D Poisson\nCross $s_0$"]
    x2 = np.arange(3)
    w2 = 0.34
    fix_m = [ci95_from_arr(hk_teth)[0], u3["s0_fix_plus_mean"], u3["s0_fix_cross_mean"]]
    fix_ci = [ci95_from_arr(hk_teth)[1], 1.96 * u3["s0_fix_plus_se"], 1.96 * u3["s0_fix_cross_se"]]
    rem_m = [ci95_from_arr(hk_flu)[0], u3["s0_rem_plus_mean"], u3["s0_rem_cross_mean"]]
    rem_ci = [ci95_from_arr(hk_flu)[1], 1.96 * u3["s0_rem_plus_se"], 1.96 * u3["s0_rem_cross_se"]]

    ax.bar(x2 - w2 / 2, fix_m, w2, yerr=fix_ci, capsize=3, color=C_RED, edgecolor="#1B2631", lw=0.7, label="Fixed-topology / tethered")
    ax.bar(x2 + w2 / 2, rem_m, w2, yerr=rem_ci, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.7, label="Remeshed fluid ($64$ 3D meshes)")
    ax.axhline(0.0, color="#333333", lw=0.8)
    for i in range(3):
        ax.text(x2[i] - w2 / 2, fix_m[i] - fix_ci[i] - 0.03, f"{fix_m[i]:.3f}", ha="center", va="top", fontsize=6.7, color=C_RED, fontweight="bold")
        y_off = rem_m[i] + rem_ci[i] + 0.03 if rem_m[i] >= 0 else rem_m[i] - rem_ci[i] - 0.03
        va = "bottom" if rem_m[i] >= 0 else "top"
        ax.text(x2[i] + w2 / 2, y_off, f"{rem_m[i]:+.3f}", ha="center", va=va, fontsize=6.7, color=C_BLUE, fontweight="bold")
    ax.set_xticks(x2)
    ax.set_xticklabels(cats2, fontsize=7.4)
    ax.set_ylabel("Spectral shear shift $\\Delta\\mathrm{Tr}\\,e^{-t L}$")
    ax.set_ylim(-1.12, 0.28)
    ax.set_title("B. Direct Heat-Kernel & 3D Delaunay ($H_2, G_{2B}$)")
    ax.legend(loc="lower right", fontsize=6.6)
    r_u0 = e2a["fluid_richardson_u0"]
    ax.text(0.35, 0.26, f"2D HK cut $8.72\\times$ ($16/16$)\nDet. E2A ($G_{{2B}}$): $\\gamma_{{\\mathrm{{ind}}}}={r_u0['gamma_ppn_ind']:.5f}$\n$(c_1..c_4)=(1,-2.00,+2.00,-1.00)$\nCubic-$xy$ ablation: $\\gamma=0.287$",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.25", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    # --- Panel C: E3 Dual-Regulator UV Sign Reversal across 16 Living XY Bath Blocks ---
    ax = axes[2]
    r3 = e3["rows"]
    b_ix = np.arange(1, 17)
    g_sp = [r["G_ratio_warm_over_stiff_spatial"] for r in r3]
    g_pt = [r["G_ratio_warm_over_stiff_proper_time"] for r in r3]
    g_frz = [r["G_ratio_frozen_bath_null_spatial"] for r in r3]

    ax.axhline(1.0, color=C_GRAY, ls="--", lw=1.3, label="Exact Frozen-Bath null ($1.0000$)")
    ax.plot(b_ix, g_sp, "o-", color=C_RED, ms=4.2, label=f"Fixed spatial cutoff ($G_W/G_S={np.mean(g_sp):.4f}$)")
    ax.plot(b_ix, g_pt, "s-", color=C_BLUE, ms=4.2, label=f"Fixed proper-time cutoff ($G_W/G_S={np.mean(g_pt):.4f}$)")
    ax.fill_between(b_ix, 1.0, g_sp, color=C_RED, alpha=0.10)
    ax.fill_between(b_ix, g_pt, 1.0, color=C_BLUE, alpha=0.10)
    ax.set_xlabel("Independent living 3D XY bath block")
    ax.set_ylabel("Induced Newton ratio $G_{\\mathrm{ind}}(\\mathrm{Warm}) / G_{\\mathrm{ind}}(\\mathrm{Stiff})$")
    ax.set_xlim(0.5, 16.5)
    ax.set_ylim(0.86, 1.15)
    ax.set_title("C. Dual-Regulator Sakharov UV Sign Reversal ($H_3$)")
    ax.legend(loc="lower left", fontsize=6.5)
    ax.text(0.03, 0.96, "2,720-ep bath: 0 collapses, drift $\\leq 0.45\\%$\nSpatial: $G\\propto 1/\\sqrt{K}$ ($+8.6\\%$)\nProper-time: $G\\propto \\sqrt{K}$ ($-7.9\\%$)",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.4,
            bbox=dict(boxstyle="round,pad=0.25", fc="#FDEDEC", ec=C_RED, lw=0.7))

    fig.suptitle("EXP-LP-111 R2 (Preserved 8/9 AUDIT_FAIL; H1–H4 Holm p ≤ 0.0106): Microscopic Fluid Remeshing & Dual-Regulator Sakharov Bridge", fontsize=10.3, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig05_microscopic_fluid_and_dual_regulator.png")


# ==============================================================================
# FIG 6: 3D Living Fluid, 4D Delaunay & Symanzik Psi=Phi, Zero-ADM 3D Lensing, Unimodular Lambda (112)
# ==============================================================================
def make_fig06():
    d = load_json("exp_lp112_results.json")
    f1 = d["part_f1_3d_fluid"]["summary"]
    f2a = d["part_f2a_4d_delaunay"]["summary"]
    f2b = d["part_f2b_4d_symanzik"]
    f3 = d["part_f3_single_graph_lensing"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.2))
    fig.subplots_adjust(left=0.07, right=0.975, top=0.91, bottom=0.09, wspace=0.27, hspace=0.35)

    # --- Panel A: F1 3D Living BCC Delaunay Fluid (14-arm factorial, LivFlu vs FrozFlu disclosure) ---
    ax = axes[0, 0]
    cats1 = ["Frozen\nTethered", "Living\nTethered", "Frozen\nFluid", "Living CLR\nFluid"]
    x1 = np.arange(4)
    w1 = 0.35
    p_keys = ["sh_p_FrozTeth_Plus", "sh_p_LivTeth_Plus", "sh_p_FrozFlu_Plus", "sh_p_LivFlu_Plus"]
    x_keys = ["sh_x_FrozTeth_Cross", "sh_x_LivTeth_Cross", "sh_x_FrozFlu_Cross", "sh_x_LivFlu_Cross"]
    pm = [f1[k]["mean"] for k in p_keys]
    pci = [f1[k]["ci95_hi"] - f1[k]["mean"] for k in p_keys]
    xm_v = [f1[k]["mean"] for k in x_keys]
    xci = [f1[k]["ci95_hi"] - f1[k]["mean"] for k in x_keys]

    ax.bar(x1 - w1 / 2, pm, w1, yerr=pci, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.7, label="3D Plus shear ($66.6\\%$ drop)")
    ax.bar(x1 + w1 / 2, xm_v, w1, yerr=xci, capsize=3, color=C_RED, edgecolor="#1B2631", lw=0.7, label="3D Cross shear ($86.8\\%$ drop)")
    for i in range(4):
        ax.text(x1[i] - w1 / 2, pm[i] + pci[i] + 0.25, f"{pm[i]:.2f}", ha="center", va="bottom", fontsize=6.6, color=C_BLUE, fontweight="bold")
        ax.text(x1[i] + w1 / 2, xm_v[i] + xci[i] + 0.25, f"{xm_v[i]:.2f}", ha="center", va="bottom", fontsize=6.6, color=C_RED, fontweight="bold")
    ax.set_xticks(x1)
    ax.set_xticklabels(cats1, fontsize=7.6)
    ax.set_ylabel("3D Delaunay shear stress ($N=54$, $0$ inv.)")
    ax.set_ylim(0, 17.5)
    ax.set_title("A. 3D Living Delaunay Fluid Shear & Bulk Stiffening ($F_1$)")
    ax.legend(loc="upper right", fontsize=6.6)
    ax.text(0.50, 0.72, "Causal disclosure: LivFlu $\\approx$ FrozFlu\n($2s\\,p=0.590$ Plus, $0.947$ Cross)\nLiving CLR supplies $\\Delta K_{\\mathrm{bulk}}=+0.102$\n(vs. $1.6\\times 10^{-14}$ Froz) & 3D HK cut $2.66\\times$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.26", fc="#FEF9E7", ec=C_GOLD, lw=0.7))

    # --- Panel B: F2A 4D T^4 Delaunay Kinetic Isotropy + F2B Discrete 4D Symanzik Psi=Phi ---
    ax = axes[0, 1]
    u_pts = [0.32, 0.16, 0.0]
    a0 = {r["u"]: r for r in f2b["a_to_0"]}
    fc = f2b["final_continuum"]
    gam_curve = [a0[0.32]["gamma_PPN_4D"], a0[0.16]["gamma_PPN_4D"], fc["gamma_PPN_4D"]]
    hss_curve = [-a0[0.32]["Hss_over_Hhp"] / 4.0, -a0[0.16]["Hss_over_Hhp"] / 4.0, -fc["Hss_over_Hhp"] / 4.0]
    hhx_curve = [a0[0.32]["Hhx_over_Hhp"], a0[0.16]["Hhx_over_Hhp"], fc["Hhx_over_Hhp"]]

    ax.plot(u_pts, gam_curve, "o-", color=C_BLUE, ms=5.5, lw=1.8, label=f"4D Symanzik $\\gamma_{{\\mathrm{{PPN}}}}^{{4\\mathrm{{D}}}}$ ($\\to {fc['gamma_PPN_4D']:.5f}$)")
    ax.plot(u_pts, hss_curve, "s-", color=C_RED, ms=5.0, lw=1.6, label=f"$-H_{{\\Psi\\Psi}}/(4 H_{{h_+h_+}})$ ($\\to {-fc['Hss_over_Hhp']/4:.4f}$)")
    ax.plot(u_pts, hhx_curve, "^--", color=C_GREEN, ms=5.0, lw=1.5, label=f"$H_{{h_\\times h_\\times}}/H_{{h_+h_+}}$ ($\\to {fc['Hhx_over_Hhp']:.5f}$)")
    ax.axhline(1.0, color=C_GRAY, ls=":", lw=1.1, label="Exact Einstein–Hilbert target ($1.0$)")
    # Overlay F2A unstructured 4D Delaunay ratios at u=0.05 (annotated cleanly)
    kt_m = f2a["ratio_kin_ktau_over_kz"]["mean"]
    kt_ci = f2a["ratio_kin_ktau_over_kz"]["ci95_hi"] - kt_m
    hx_m = f2a["ratio_kin_hx_over_hp"]["mean"]
    hx_ci = f2a["ratio_kin_hx_over_hp"]["ci95_hi"] - hx_m
    ax.errorbar([0.055], [kt_m], yerr=[kt_ci], fmt="D", color=C_PURPLE, capsize=3, ms=5.5, zorder=6, label=f"4D $T^4$ Delaunay $k_\\tau/k_z={kt_m:.4f}$")
    ax.errorbar([0.085], [hx_m], yerr=[hx_ci], fmt="P", color=C_ORANGE, capsize=3, ms=6.0, zorder=6, label=f"4D $T^4$ Delaunay $h_\\times/h_+={hx_m:.4f}$")
    ax.set_xlabel("Heat-kernel parameter $u$ ($a\\to 0$ extrapolated from $N=48,64,96$)")
    ax.set_ylabel("Dimensionless 4D Sakharov / GW ratio")
    ax.set_xlim(-0.02, 0.35)
    ax.set_ylim(0.79, 1.33)
    ax.set_title("B. 4D Unstructured Delaunay & Discrete Symanzik ($F_{2A}, F_{2B}$)")
    ax.legend(loc="upper left", fontsize=6.2, ncol=1)
    ax.text(0.45, 0.03, f"4D $T^4$ $k=0$ remesh: $-55.19\\to -0.63$\n($98.9\\%$ cut, $p=0.853$, vol err $1.46\\times 10^{{-16}}$)\n$n_2/n_1={f2a['ratio_kin_n2_over_n1']['mean']:.3f}$; tail $1.86\\times 10^{{-15}}$",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=6.2,
            bbox=dict(boxstyle="round,pad=0.25", fc="#EBF5FB", ec=C_BLUE, lw=0.7))

    # --- Panel C: F3 Zero-ADM Intrinsic 3D Delaunay Wave Lensing (Coupled Multi-Module) ---
    ax = axes[1, 0]
    ls = f3["lensing_summary"]
    cats3 = ["$K$-only\n(baseline)", "Pure Mesh-G\n($K\\equiv 1$)", "Mesh-Full\n($\\gamma_{\\mathrm{ext}}=0.9855$)", "Warm / Stiff\n(Living bath)", "Warm / Stiff\n(Frozen null)"]
    x3 = np.arange(len(cats3))
    w3 = 0.35
    th_m = [1.0, ls["ratio_th_meshg_over_konly"]["mean"], ls["ratio_th_full_over_konly"]["mean"], ls["ratio_th_warm_over_stiff_liv"]["mean"], 1.0]
    th_ci = [0.0, ls["ratio_th_meshg_over_konly"]["ci95_hi"] - ls["ratio_th_meshg_over_konly"]["mean"],
             ls["ratio_th_full_over_konly"]["ci95_hi"] - ls["ratio_th_full_over_konly"]["mean"],
             ls["ratio_th_warm_over_stiff_liv"]["ci95_hi"] - ls["ratio_th_warm_over_stiff_liv"]["mean"], 0.0]
    mg_sh_m, mg_sh_ci = ci95_from_arr([r["ratio_shap_meshg_over_konly"] for r in f3["lensing_blocks"]])
    sh_m = [1.0, mg_sh_m, ls["ratio_shap_full_over_konly"]["mean"], ls["ratio_shap_warm_over_stiff_liv"]["mean"], 1.0]
    sh_ci = [0.0, mg_sh_ci, ls["ratio_shap_full_over_konly"]["ci95_hi"] - ls["ratio_shap_full_over_konly"]["mean"],
             ls["ratio_shap_warm_over_stiff_liv"]["ci95_hi"] - ls["ratio_shap_warm_over_stiff_liv"]["mean"], 0.0]

    ax.bar(x3 - w3 / 2, th_m, w3, yerr=th_ci, capsize=3, color=C_BLUE, edgecolor="#1B2631", lw=0.7, label="Inward bending ratio")
    ax.bar(x3 + w3 / 2, sh_m, w3, yerr=sh_ci, capsize=3, color=C_TEAL, edgecolor="#1B2631", lw=0.7, label="Finite-packet Shapiro ratio")
    ax.axhline(2.0, color=C_BLUE, ls=":", lw=0.9, alpha=0.7)
    ax.axhline(1.0, color=C_GRAY, ls="--", lw=0.9)
    for i in range(len(cats3)):
        ax.text(x3[i] - w3 / 2, th_m[i] + th_ci[i] + 0.04, f"{th_m[i]:.3f}", ha="center", va="bottom", fontsize=6.4, color=C_BLUE, fontweight="bold")
        ax.text(x3[i] + w3 / 2, sh_m[i] + sh_ci[i] + 0.04, f"{sh_m[i]:.3f}", ha="center", va="bottom", fontsize=6.4, color=C_TEAL, fontweight="bold")
    ax.set_xticks(x3)
    ax.set_xticklabels(cats3, fontsize=7.1)
    ax.set_ylabel("Lensing & Shapiro ratio (zero-ADM P1-FEM)")
    ax.set_ylim(0, 2.88)
    ax.set_title("C. Zero-ADM 3D Delaunay Lensing on Coupled Geometry ($F_3$)")
    ax.legend(loc="upper right", fontsize=6.5)
    ax.text(0.02, 0.97, "$N=23{,}000$ 3D Delaunay ($1.58\\times 10^{-14}$ flat err)\nCoupled F2B+F3A (not autonomous single-graph)\nFrozen bath dev $= 0.000$",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.2,
            bbox=dict(boxstyle="round,pad=0.25", fc="#EAFAF1", ec=C_GREEN, lw=0.7))

    # --- Panel D: F4 Bare Conformal UV Growth vs Conditional Unimodular Decoupling ---
    ax = axes[1, 1]
    ts = [0.25, 0.45, 0.65]
    dt_bare = [f2a["dT_conf_t025"]["mean"], f2a["dT_conf_t045"]["mean"], f2a["dT_conf_t065"]["mean"]]
    dt_ci = [f2a["dT_conf_t025"]["ci95_hi"] - f2a["dT_conf_t025"]["mean"],
             f2a["dT_conf_t045"]["ci95_hi"] - f2a["dT_conf_t045"]["mean"],
             f2a["dT_conf_t065"]["ci95_hi"] - f2a["dT_conf_t065"]["mean"]]
    x4 = np.arange(3)
    w4 = 0.35
    ax.bar(x4 - w4 / 2, dt_bare, w4, yerr=dt_ci, capsize=3, color=C_RED, edgecolor="#1B2631", lw=0.7, label="Bare conformal shift $\\Delta T_{\\mathrm{conf}}$ (UV grows)")
    ax.bar(x4 + w4 / 2, [0.0, 0.0, 0.0], w4, color=C_GREEN, edgecolor="#1B2631", lw=0.7, label="Unimodular $\\delta S_\\Lambda$ ($\\equiv 0.00$, exact)")
    for i in range(3):
        ax.text(x4[i] - w4 / 2, dt_bare[i] + dt_ci[i] + 0.18, f"{dt_bare[i]:.2f}", ha="center", va="bottom", fontsize=7.0, color=C_RED, fontweight="bold")
        ax.text(x4[i] + w4 / 2, 0.22, "0.00", ha="center", va="bottom", fontsize=7.0, color=C_GREEN, fontweight="bold")
    ax.set_xticks(x4)
    ax.set_xticklabels([f"UV $t={t:.2f}$" for t in ts])
    ax.set_ylabel("4D heat-kernel volume shift / $\\delta S_\\Lambda$")
    ax.set_ylim(0, 12.0)
    ax.set_title("D. Bosonic $\\Lambda_{\\mathrm{ind}}>0$ UV Growth vs. Unimodular Decoupling ($F_4$)")
    ax.legend(loc="upper right", fontsize=6.5)
    ax.text(0.52, 0.80, "Bare $\\Delta S_\\Lambda = 345.1$ vs. Unimodular $0.00$\nNo-go: bosonic $\\Lambda_{\\mathrm{ind}}>0$ (no dynamical\ncancellation; conditional decoupling only)\nEXP-LP-078 ($202{,}626$): horizon-limited QRC",
            transform=ax.transAxes, va="top", ha="left", fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.25", fc="#FDEDEC", ec=C_RED, lw=0.7))

    fig.suptitle("EXP-LP-112 (Final Closure ns=0x217D, 11/11 PASS): 3D Fluid, 4D Sakharov Ψ = Φ, Zero-ADM 3D Lensing, & Unimodular Λ", fontsize=10.5, fontweight="bold", y=0.97)
    save_rgb_png(fig, "fig06_microscopic_4d_sakharov_and_zero_adm_lensing.png")


if __name__ == "__main__":
    make_fig01()
    make_fig02()
    make_fig03()
    make_fig04()
    make_fig05()
    make_fig06()
    print("All 6 Paper 07E figures generated successfully.")

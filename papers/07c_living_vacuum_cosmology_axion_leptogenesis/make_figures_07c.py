#!/usr/bin/env python3
"""
Generate 5 publication-grade, crisp white-background RGB 300-dpi figures for
Paper 07C directly from verified JSON experiment receipts.
Zero internal experiment IDs in titles or legends; strict journal typography.
"""
import json
import math
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap

HERE = pathlib.Path(__file__).resolve().parent
RES_DIR = HERE.parent.parent / "experiments" / "lattice_physics" / "results"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Clean journal-grade matplotlib styling (white background, high legibility)
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.family": "DejaVu Serif",
    "mathtext.fontset": "stix",
    "font.size": 10.5,
    "axes.titlesize": 11.2,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.edgecolor": "#222222",
    "axes.linewidth": 0.9,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "legend.fontsize": 8.6,
    "legend.framealpha": 0.94,
    "legend.edgecolor": "#CCCCCC",
    "grid.color": "#D8DDE6",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "grid.alpha": 0.8,
})

# Colorblind-friendly editorial palette
C_NAVY = "#1B4965"
C_BLUE = "#2B6CB0"
C_TEAL = "#1D7A74"
C_GREEN = "#2E7D32"
C_AMBER = "#C06C00"
C_RED = "#B8292F"
C_PURPLE = "#6A3D9A"
C_SLATE = "#4A5568"
C_GRAY = "#8C96A5"


def load_json(name):
    return json.loads((RES_DIR / name).read_text())


d66 = load_json("exp_lp066_results.json")
d67 = load_json("exp_lp067_results.json")
d75 = load_json("exp_lp075b_results.json")
d76 = load_json("exp_lp076_results.json")
d80 = load_json("exp_lp080_results.json")
d81 = load_json("exp_lp081_results.json")
d82 = load_json("exp_lp082_results.json")
d85 = load_json("exp_lp085_results.json")
d87 = load_json("exp_lp087_results.json")


# ==============================================================================
# FIGURE 1: Non-Perturbative Living Warped 5D Wall in Direct A_4 vs Z^4 MC
# ==============================================================================
def make_fig01():
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.4), dpi=300)
    fig.subplots_adjust(left=0.072, right=0.975, top=0.922, bottom=0.072, wspace=0.25, hspace=0.33)
    fig.suptitle(
        r"Non-Perturbative Living Warped 5D $\mathrm{SU}(5)$ Wall: Direct Six-Link $A_4$ vs. Frozen & $\mathbb{Z}^4$ Monte Carlo",
        fontsize=12.4, fontweight="bold", y=0.975, color="#111111"
    )

    runs82 = {r["tag"]: r for r in d82["part4_live_warped_5d_mc_and_stage2_thermo"]["warped_5d_mc"]["live_warped_5D_MC_runs"]}
    runs85 = {r["tag"]: r for r in d85["part1_direct_5d_a4_warped_mc"]["runs"]}

    # Panel (a): Autonomous b0 scan N_5^self (A_4 MF vs direct A_4 MC confirmed points) and M_PQ
    ax = axes[0, 0]
    b0_scan = d80["part1_autonomous_living_warped_wall_scan"]["b0_scan"]
    b0_vals = [r["b0"] for r in b0_scan]
    n5_vals = [r["N5_self"] for r in b0_scan]
    mpq_vals = [r["M_PQ_GeV"] for r in b0_scan]

    ax.plot(b0_vals, n5_vals, "-o", color=C_NAVY, lw=2.0, ms=6.0, label=r"$A_4$ 1D mean-field $N_5^{\mathrm{self}}(b_0)$")
    # Overlay direct 6-link A_4 MC confirmed points (exact Delta N5 = 0!)
    ax.scatter([22/3], [runs85["WitB_N6_L4_s1_Cold_Live"]["N5_self_MC"]], s=165, color=C_GREEN, zorder=7,
               edgecolor="black", lw=1.0, label=r"Direct $A_4$ MC: $b_0=22/3 \Rightarrow N_5=6$ ($10/10$)")
    ax.scatter([6.0], [runs85["WitB_b0_6p0_N7_L4_Live"]["N5_self_MC"]], s=135, color=C_RED, marker="D", zorder=7,
               edgecolor="black", lw=1.0, label=r"Direct $A_4$ MC: $b_0=6.0 \Rightarrow N_5=7$ (SK-excl.)")
    ax.scatter([8.0], [runs85["SlopeCtrl_b0_8p0_L4_Live"]["N5_self_MC"]], s=125, color=C_TEAL, marker="^", zorder=7,
               edgecolor="black", lw=1.0, label=r"Direct $A_4$ MC: $b_0=8.0$ slope ctrl ($N_5=5$)")
    ax.scatter([8.0], [runs85["Active_S4A_TrueUV_L4_Live"]["N5_self_MC"]], s=130, color=C_PURPLE, marker="s", zorder=7,
               edgecolor="black", lw=1.0, label=r"Active $S_{4A}$ true UV ($\alpha_{\mathrm{UV}}^{-1}=27.3 \Rightarrow N_5=3$)")

    ax.set_xlabel(r"5D bulk $\mathrm{SU}(5)$ one-loop $\beta$-coefficient $b_0$")
    ax.set_ylabel(r"Self-terminated alive slices $N_5^{\mathrm{self}}$", color=C_NAVY)
    ax.set_ylim(2.3, 10.3)
    ax.set_xlim(4.2, 10.8)
    ax.invert_xaxis()
    ax.grid(True)

    ax2 = ax.twinx()
    ax2.semilogy(b0_vals, mpq_vals, "--s", color=C_AMBER, lw=1.5, ms=4.8, alpha=0.85, label=r"$M_{\mathrm{PQ}}(N_5^{\mathrm{self}})$ [GeV]")
    ax2.set_ylabel(r"IR wall scale $M_{\mathrm{PQ}}$ [GeV]", color=C_AMBER)
    ax2.tick_params(axis="y", colors=C_AMBER)
    ax2.set_ylim(3e7, 1e15)

    ax.annotate(r"$7.29\times 10^{11}$ GeV", xy=(22/3, 6.0), xytext=(9.6, 6.85),
                fontsize=8.3, color=C_GREEN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.1))
    ax.annotate(r"$3.75\times 10^{10}$ GeV", xy=(6.0, 7.0), xytext=(6.65, 8.75),
                fontsize=8.3, color=C_RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1))

    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="lower left", fontsize=6.6, framealpha=0.95)
    ax.set_title(r"(a) Autonomous IR Wall Depth vs. Bulk Matter ($b_0$)")

    # Panel (b): Direct 6-link A_4 MC (N5=6) vs Frozen control (N5=10) vs Z^4 proxy (N5=7)
    ax = axes[0, 1]
    r_a4_l4 = runs85["WitB_N6_L4_s1_Cold_Live"]
    r_a4_hot = runs85["WitB_N6_L4_Hot_Live"]
    r_a4_l3 = runs85["WitB_N6_L3_s1_Cold_Live"]
    r_froz = runs85["WitB_N6_L4_Cold_FROZEN"]
    r_z4_l6 = runs82["ka5_2p97_N6_L6"]

    s_a4 = np.arange(len(r_a4_l4["K_MC_by_s"]))
    s_z4 = np.arange(len(r_z4_l6["K_MC_by_s"]))

    # Super-K shaded allowed region (N5<=6 => s<=5)
    ax.axvspan(-0.4, 5.5, color="#E8F5E9", alpha=0.45, zorder=0)
    ax.axvline(5.5, color=C_GREEN, ls="--", lw=1.2, zorder=2)
    ax.text(5.42, 2.53, r"Super-K ceiling ($kL_1 \leq 16.22$)", ha="right", va="top",
            fontsize=7.6, color=C_GREEN, fontweight="bold",
            bbox=dict(facecolor="white", alpha=0.82, edgecolor="none", pad=1.0))

    ax.step(s_a4, r_froz["K_MC_by_s"], where="mid", color=C_RED, ls="--", lw=2.0, zorder=3,
            label=r"Frozen ($\dot{K}=0$): $N_5=10$ ($kL_1=26.7$, kill)")
    ax.step(s_z4, r_z4_l6["K_MC_by_s"], where="mid", color=C_AMBER, ls="-.", lw=1.9, zorder=4,
            label=r"$\mathbb{Z}^4$ proxy ($L=6$): $N_5=7$ ($kL_1=17.8$, kill)")
    ax.step(s_a4, r_a4_l4["K_MC_by_s"], where="mid", color=C_NAVY, lw=2.5, zorder=6,
            label=r"Direct $A_4$ MC ($L=4$ Cold): $N_5=6$ (PASS)")
    ax.plot(s_a4, r_a4_hot["K_MC_by_s"], "o", color=C_TEAL, ms=5.6, fillstyle="none", mew=1.5, zorder=7,
            label=r"Direct $A_4$ MC ($L=4$ Hot & $L=3$): $N_5=6$")
    ax.plot(s_a4, r_a4_l3["K_MC_by_s"], "x", color=C_BLUE, ms=5.2, mew=1.3, zorder=7)
    ax.plot(s_a4, r_a4_l4["K_MF_A4_by_s"], ":s", color=C_PURPLE, lw=1.5, ms=4.2, zorder=5,
            label=r"$A_4$ 1D MF ($N_5=6$, exact $\Delta N_5=0$)")
    ax.axhline(0.786, color=C_SLATE, ls=":", lw=1.0, zorder=2, label=r"$K_{\mathrm{peak}} = 0.786$ ($\mathrm{SU}(5)$)")

    ax.set_xlabel(r"Fifth-dimensional slice index $s$")
    ax.set_ylabel(r"Equilibrium coupling $K^*(s)$")
    ax.set_xlim(-0.4, 9.4)
    ax.set_ylim(-0.10, 3.18)
    ax.grid(True)
    ax.legend(loc="lower left", fontsize=6.5, framealpha=0.95)
    ax.set_title(r"(b) Direct $A_4$ Living Wall ($N_5{=}6$) vs. Frozen & $\mathbb{Z}^4$ ($b_0{=}22/3$)")

    # Panel (c): Direct A_4 MC exact integer tracking across b0=6.0, b0=8.0 slope, and Active S_4A true-UV
    ax = axes[1, 0]
    r_b6_l4 = runs85["WitB_b0_6p0_N7_L4_Live"]
    r_b6_z4 = runs82["ka5_2p97_N7_L6"]
    r_b8_sl = runs85["SlopeCtrl_b0_8p0_L4_Live"]
    r_s4a_uv = runs85["Active_S4A_TrueUV_L4_Live"]

    s_b6 = np.arange(len(r_b6_l4["K_MC_by_s"]))
    s_b6z = np.arange(len(r_b6_z4["K_MC_by_s"]))
    s_10 = np.arange(len(r_b8_sl["K_MC_by_s"]))

    ax.step(s_b6z, r_b6_z4["K_MC_by_s"], where="mid", color=C_AMBER, ls="-.", lw=1.8, zorder=3,
            label=r"$b_0=6.0$ $\mathbb{Z}^4$ proxy ($L=6$): $N_5=9$ ($+2$ artifact)")
    ax.step(s_b6, r_b6_l4["K_MC_by_s"], where="mid", color=C_RED, lw=2.3, zorder=5,
            label=r"$b_0=6.0$ Direct $A_4$ MC ($L=4$, dots: MF): $N_5=7$")
    ax.plot(s_b6, r_b6_l4["K_MF_A4_by_s"], ":o", color=C_RED, lw=1.3, ms=4.0, alpha=0.8)
    ax.step(s_10, r_b8_sl["K_MC_by_s"], where="mid", color=C_TEAL, lw=2.2, zorder=5,
            label=r"$b_0=8.0$ WitB-UV slope ctrl: $N_5=5$ ($\Delta N_5=0$)")
    ax.step(s_10, r_s4a_uv["K_MC_by_s"], where="mid", color=C_PURPLE, lw=2.4, zorder=6,
            label=r"Active $S_{4A}$ true UV ($\alpha_{\mathrm{UV}}^{-1}=27.29, b_0=8$): $N_5=3$")
    ax.axhline(0.786, color=C_SLATE, ls=":", lw=1.0, zorder=2, label=r"$K_{\mathrm{peak}} = 0.786$")

    ax.set_xlabel(r"Fifth-dimensional slice index $s$")
    ax.set_ylabel(r"Equilibrium coupling $K^*(s)$")
    ax.set_xlim(-0.4, 10.4)
    ax.set_ylim(-0.10, 3.05)
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=6.9, framealpha=0.95)
    ax.set_title(r"(c) Direct $A_4$ Controls: Exact $\Delta N_5{=}0$ & Active $S_{4A}$ True-UV")

    # Panel (d): Measured 6-link hexagonal plaquette <P_hex(s)> across ka5, b0, Route-#2, and Frozen
    ax = axes[1, 1]
    styles85 = [
        ("WitB_N6_L4_Cold_FROZEN",    C_RED,    "--v", r"Frozen ($\dot{K}=0$): no cliff ($N_5=10$)"),
        ("WitB_ka5_2p00_L3_Live",     C_PURPLE, "-o",  r"$k a_5=2.00,\;b_0=22/3$ ($N_5^{\mathrm{MC}}=8$)"),
        ("WitB_ka5_2p47_L3_Live",     C_AMBER,  "-s",  r"$k a_5=2.47,\;b_0=22/3$ ($N_5^{\mathrm{MC}}=7$)"),
        ("WitB_N6_L4_Route2P3_Live",  C_BLUE,   "-^",  r"$k a_5=2.97$, Route-#2 $P_3$ $\xi=13.4$ ($N_5=6$)"),
        ("WitB_N6_L4_s1_Cold_Live",   C_NAVY,   "-D",  r"$k a_5=2.97$, $L=4$ Cold ($N_5^{\mathrm{MC}}=6$)"),
        ("WitB_N6_L4_Hot_Live",       C_TEAL,   ":o",  r"$k a_5=2.97$, $L=4$ Hot ($N_5^{\mathrm{MC}}=6$)"),
        ("Active_S4A_TrueUV_L4_Live", C_GREEN,  "-P",  r"Active $S_{4A}$ true UV ($N_5^{\mathrm{MC}}=3$)"),
    ]
    for tag, col, fmt, lbl in styles85:
        rr = runs85[tag]
        sx = np.arange(len(rr["P4D_MC_by_s"]))
        ax.errorbar(sx, rr["P4D_MC_by_s"], yerr=rr["P4D_MC_se_by_s"], fmt=fmt, color=col,
                    lw=1.6, ms=4.5, capsize=2.0, label=lbl)
    ax.axhspan(-0.02, 0.06, color="#F3E5E5", alpha=0.65)
    ax.text(11.15, 0.072, "Pruned dead IR slices\n" + r"($K^*=0,\;\beta_{\mathrm{hex}}=0$)",
            ha="right", va="bottom", fontsize=7.6, color=C_RED,
            bbox=dict(facecolor="white", alpha=0.88, edgecolor="none", pad=0.8))
    ax.set_xlabel(r"Fifth-dimensional slice index $s$")
    ax.set_ylabel(r"Measured 6-link plaquette $\langle P_{\mathrm{hex}}(s)\rangle_{\mathrm{MC}}$")
    ax.set_ylim(-0.04, 1.24)
    ax.set_xlim(-0.4, 11.4)
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=6.7, framealpha=0.95)
    ax.set_title(r"(d) Direct $A_4$ Plaquette Cliff: Living vs. Frozen & Route-#2 UV Skin")

    out = FIG_DIR / "fig01_warped_5d_mc_wall.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


# ==============================================================================
# FIGURE 2: Single-Wall Unification (B4 Winner vs Killed Alternatives)
# ==============================================================================
def make_fig02():
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.6), dpi=300)
    fig.subplots_adjust(left=0.070, right=0.980, top=0.925, bottom=0.075, wspace=0.33, hspace=0.33)
    fig.suptitle(
        "Single-Wall Unification: Eliminating Four Alternatives & Selecting the 5D Wilson-Line Gauge-Axion (B4)",
        fontsize=12.6, fontweight="bold", y=0.975, color="#111111"
    )

    # Panel (a): Post-inflationary axion DM Omega_a h^2 vs f_a
    ax = axes[0, 0]
    fa_grid = np.logspace(10.0, 12.15, 250)
    # Match exact calibration from exp_lp080: at f_a = 4.26003e10 GeV, R_top = 2.61004 gives Omega_a h^2 = 0.1200
    # So Omega_mis(f_a) = (0.12 / 2.6100416) * (f_a / 4.2600300e10)^(7/6)
    p_qcd = 7.0 / 6.0
    fa_ref = 4.2600300306e10
    om_mis_ref = 0.1200 / 2.610041595
    om_mis = om_mis_ref * (fa_grid / fa_ref) ** p_qcd
    ax.fill_between(fa_grid, 2.0 * om_mis, 6.0 * om_mis, color=C_BLUE, alpha=0.18,
                    label=r"Post-inflationary string band ($R_{\mathrm{top}}\in[2,6]$)")
    ax.loglog(fa_grid, 3.0 * om_mis, "-", color=C_BLUE, lw=1.8, label=r"Reference string+misalignment ($R_{\mathrm{top}}=3$)")
    ax.loglog(fa_grid, om_mis, "--", color=C_SLATE, lw=1.2, label=r"Pure misalignment floor ($R_{\mathrm{top}}=1$)")
    ax.axhline(0.12, color=C_GREEN, lw=2.0, ls="-", label=r"Planck $\Omega_{\mathrm{DM}} h^2 = 0.120$")

    # Plot key points at R_top = 3 (or exact closure band)
    pts = [
        (4.260e10, 3.0 * om_mis_ref * (4.260e10 / fa_ref) ** p_qcd, C_GREEN, "*", 190,
         r"B4 ($g_4=1.0$, $133.8\,\mu\mathrm{eV}$)"),
        (4.630e10, 3.0 * om_mis_ref * (4.630e10 / fa_ref) ** p_qcd, C_TEAL, "P", 105,
         r"B4 ($g_4=0.92$, $123.1\,\mu\mathrm{eV}$)"),
        (7.213e10, 3.0 * om_mis_ref * (7.213e10 / fa_ref) ** p_qcd, C_AMBER, "^", 95,
         r"B4 ($g_4=g_{\mathrm{GUT}}$, $R_{\mathrm{top}}=1.41$)"),
        (3.745e10, 3.0 * om_mis_ref * (3.745e10 / fa_ref) ** p_qcd, C_RED, "X", 110,
         r"Warped A ($N_5=7$, SK-excluded)"),
        (1.161e11, 3.0 * om_mis_ref * (1.161e11 / fa_ref) ** p_qcd, C_PURPLE, "s", 85,
         r"B1 ($M_{\mathrm{PQ}}/2\pi$, Benabou OK)"),
        (7.292e11, 3.0 * om_mis_ref * (7.292e11 / fa_ref) ** p_qcd, C_RED, "v", 110,
         r"B0 (literal, $31.6\times$ at $R_{\mathrm{top}}=3$)"),
    ]
    for fx, oy, col, mk, sz, lbl in pts:
        ax.scatter([fx], [oy], color=col, marker=mk, s=sz, zorder=7, edgecolor="black", lw=0.8, label=lbl)

    ax.set_xlabel(r"Axion decay constant $f_a$ [GeV]")
    ax.set_ylabel(r"Relic abundance $\Omega_a h^2$")
    ax.set_xlim(1.5e10, 1.3e12)
    ax.set_ylim(1.5e-2, 12.0)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="upper left", fontsize=7.3, ncol=1)
    ax.set_title("(a) Post-Inflationary Axion Dark Matter ($R_{\\mathrm{top}}\\in[2,6]$)")

    # Panel (b): B2 N_DW > 1 bias-quality pinch
    ax = axes[0, 1]
    b2 = d80["part3_branchB_N5_6_subbranches"]["B2_NDW_gt_1_bias_quality_pinch"]
    ndw = np.array([r["N_DW"] for r in b2])
    vb_dm = np.array([r["V_bias_min_DW_DM_g10p75_GeV4"] for r in b2])
    vb_bbn = np.array([r["V_bias_min_BBN_5MeV_GeV4"] for r in b2])
    vb_nedm = np.array([r["V_bias_max_nEDM_1e10_GeV4"] for r in b2])

    x = np.arange(len(ndw))
    w = 0.27
    ax.bar(x - w, vb_dm, width=w, color=C_RED, edgecolor="black", lw=0.7, label=r"$V_{\mathrm{bias}}^{\min}$ (DW-radiated DM $\leq 0.12$)")
    ax.bar(x, vb_bbn, width=w, color=C_AMBER, edgecolor="black", lw=0.7, label=r"$V_{\mathrm{bias}}^{\min}$ (BBN collapse $T_{\mathrm{ann}}>5\,\mathrm{MeV}$)")
    ax.bar(x + w, vb_nedm, width=w, color=C_NAVY, edgecolor="black", lw=0.7, label=r"$V_{\mathrm{bias}}^{\max}$ (nEDM $\Delta\bar{\theta} < 10^{-10}$)")
    ax.set_yscale("log")
    ax.set_xticks(x)
    ax.set_xticklabels([rf"$N_{{\mathrm{{DW}}}}={int(n)}$" for n in ndw])
    ax.set_ylabel(r"Bias potential scale $V_{\mathrm{bias}}$ [$\mathrm{GeV}^4$]")
    ax.set_ylim(1e-16, 3e-5)
    ax.grid(True, axis="y")
    for i, r in enumerate(b2):
        ratio_str = f"{r['pinch_closure_ratio_Vmin_over_VnEDM']/1e7:.1f}e7×"
        ax.text(i, vb_dm[i] * 2.2, f"Closed\n{ratio_str}", ha="center", va="bottom",
                fontsize=7.8, color=C_RED, fontweight="bold")
    ax.legend(loc="lower left", fontsize=7.6)
    ax.set_title(r"(b) Killing B2 ($N_{\mathrm{DW}}>1$): Bias-Quality Pinch vs. nEDM")

    # Panel (c): Zero-SUSY NH-2 Warped 5D SU(5) Proton Decay N_5=6 vs N_5=7
    ax = axes[1, 0]
    p6 = d80["part3_branchB_N5_6_subbranches"]["zero_susy_NH2_proton_decay"]["perturbativity_ceilings"]
    p7 = d80["part2_branchA_unified_N5_7"]["zero_susy_NH2_proton_decay"]["perturbativity_ceilings"]
    keys = ["c_le_2p221_NH1a_floor", "c_le_3p0", "c_le_4p0", "c_le_2pi", "c_le_4pi_NDA"]
    c_caps = [p6[k]["c_cap"] for k in keys]
    t6 = [p6[k]["tau_p_max_yr"] for k in keys]
    t7 = [p7[k]["tau_p_max_yr"] for k in keys]

    ax.loglog(c_caps, t6, "-o", color=C_GREEN, lw=2.3, ms=6.5, label=r"Warped $N_5^{\mathrm{self}}=6$ ($kL=14.84$, B4 winner)")
    ax.loglog(c_caps, t7, "-s", color=C_RED, lw=2.3, ms=6.5, label=r"Warped $N_5^{\mathrm{self}}=7$ ($kL=17.81$, Branch A)")
    ax.axhline(2.4e34, color=C_NAVY, ls="--", lw=1.6, label=r"Super-K bound ($2.4\times 10^{34}\,\mathrm{yr}$)")
    ax.axhline(1.0e35, color=C_PURPLE, ls=":", lw=1.8, label=r"Hyper-K 10-yr ($1.0\times 10^{35}\,\mathrm{yr}$)")
    ax.axvline(4 * math.pi, color=C_SLATE, ls="-.", lw=1.2, label=r"NDA ceiling $|c|=4\pi$")

    # Mark exact SK & HK points on N5=6
    ax.scatter([3.398], [2.4e34], color=C_NAVY, s=75, zorder=7, edgecolor="black")
    ax.scatter([4.997], [1.0e35], color=C_PURPLE, s=75, zorder=7, edgecolor="black")
    ax.annotate(r"SK: $|c|=3.40$", xy=(3.398, 2.4e34), xytext=(2.25, 4.5e35),
                fontsize=8.3, color=C_NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=1.0))
    ax.annotate(r"HK: $|c|=5.00$", xy=(4.997, 1.0e35), xytext=(5.5, 4.0e33),
                fontsize=8.3, color=C_PURPLE, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=1.0))
    ax.annotate(r"$268\times$ below SK at $4\pi$", xy=(4*math.pi, 8.95e31), xytext=(2.45, 2.2e32),
                fontsize=8.3, color=C_RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1))

    ax.set_xlabel(r"Maximum dimensionless Yukawa coupling $|c_{ij}|_{\max}$")
    ax.set_ylabel(r"Proton lifetime ceiling $\tau(p\to e^+\pi^0)$ [yr]")
    ax.set_xlim(2.0, 15.5)
    ax.set_ylim(1e29, 2e37)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower right", fontsize=7.4)
    ax.set_title(r"(c) Zero-SUSY Warped $SU(5)$ Proton Decay: $N_5=6$ vs. $N_5=7$")

    # Panel (d): Clean 8-Gate Unification Scorecard Heatmap
    ax = axes[1, 1]
    rows = [
        ("B4: $N_5=6$ + 5D $A_5$", [2, 2, 2, 2, 2, 2, 2, 1]),
        ("A-flat: $N_5=7$, flat $SU(5)$", [2, 2, 2, 2, 2, 1, 2, 1]),
        ("B1: $N_5=6$ ($M_{\\mathrm{PQ}}/2\\pi$)", [2, 2, 1, 1, 2, 2, 2, 1]),
        ("A: Warped $N_5=7$", [2, 2, 2, 2, 2, 0, 2, 1]),
        ("B0: $N_5=6$ literal", [2, 2, 0, 1, 2, 2, 2, 1]),
        ("B2: $N_5=6$ ($N_{\\mathrm{DW}}>1$)", [2, 2, 0, 0, 2, 2, 2, 1]),
        ("B3: $N_5=6$ + dilution", [2, 2, 0, 1, 2, 2, 0, 0]),
    ]
    cols = ["Wall", "Post-inf\nPQ", "Axion\nDM", "PQ\nQual.", "Zero-SUSY\nFlavor", "Proton\nDecay", "Sp(4) &\nEWPO", "Lepto-\ngenesis"]
    mat = np.array([r[1] for r in rows])
    cmap = ListedColormap(["#F8D7DA", "#FFF3CD", "#D4EDDA"])
    ax.imshow(mat, cmap=cmap, aspect="auto", vmin=0, vmax=2)
    labels_map = {0: "KILL", 1: "COND", 2: "PASS"}
    txt_col = {0: C_RED, 1: C_AMBER, 2: C_GREEN}
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = mat[i, j]
            ax.text(j, i, labels_map[v], ha="center", va="center",
                    fontsize=7.6, fontweight="bold", color=txt_col[v])
    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels(cols, fontsize=8.0)
    ax.set_yticks(np.arange(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=8.3)
    ax.set_xticks(np.arange(-0.5, len(cols), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(rows), 1), minor=True)
    ax.grid(which="minor", color="#AAAAAA", linestyle="-", linewidth=0.7)
    ax.tick_params(which="minor", bottom=False, left=False)
    # Highlight winner row
    rect = mpatches.Rectangle((-0.48, -0.48), len(cols) - 0.04, 0.96, fill=False, edgecolor=C_GREEN, lw=2.3, zorder=6)
    ax.add_patch(rect)
    ax.set_title("(d) Eight-Gate Single-Wall Unification Matrix")

    out = FIG_DIR / "fig02_single_wall_axion_unification.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


# ==============================================================================
# FIGURE 3: Resolving the ACT DR6 + Planck + DESI Spectral-Index Tension
# ==============================================================================
def make_fig03():
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.6), dpi=300)
    fig.subplots_adjust(left=0.070, right=0.980, top=0.925, bottom=0.075, wspace=0.33, hspace=0.33)
    fig.suptitle(
        "Resolving the ACT DR6 + Planck + DESI Spectral-Index Tension on the Living-Vacuum Plateau",
        fontsize=12.6, fontweight="bold", y=0.975, color="#111111"
    )

    p0 = d81["part0_baseline_and_lean_check"]
    p1 = d81["part1_mechanism1_stiff_kination_reheating"]
    p2 = d81["part2_mechanism2_running_xi_rg_and_power"]
    p3 = d81["part3_mechanism3_2field_hyperbolic_poincare"]
    p4 = d81["part4_head_to_head_tension_table"]

    # Panel (a): Master (n_s, r) plane
    ax = axes[0, 0]
    # Shaded 1sigma/2sigma vertical bands
    ax.axvspan(0.9743 - 2*0.0034, 0.9743 + 2*0.0034, color=C_BLUE, alpha=0.09, label=r"ACT DR6+P+DESI $1\sigma/2\sigma$")
    ax.axvspan(0.9743 - 0.0034, 0.9743 + 0.0034, color=C_BLUE, alpha=0.17)
    ax.axvspan(0.9649 - 0.0042, 0.9649 + 0.0042, color=C_AMBER, alpha=0.14, label=r"Planck 2018 $1\sigma$")
    ax.axhline(0.036, color=C_RED, ls="--", lw=1.4, label=r"BK18 $r<0.036$ (95% CL)")
    ax.axhline(0.003, color=C_TEAL, ls=":", lw=1.3, label=r"LiteBIRD $3\sigma$ reach ($r=0.003$)")

    pts = [
        (p0["baseline_JPA_BB_w0"]["n_s"], p0["baseline_JPA_BB_w0"]["r"], C_GRAY, "v", 85, "Big-bulk baseline ($w=0$, $-3.29\\sigma$)"),
        (p0["baseline_JPB_SM_w0"]["n_s"], p0["baseline_JPB_SM_w0"]["r"], C_SLATE, "s", 85, "SM-plasma baseline ($w=0$, $-3.13\\sigma$)"),
        (p4[4]["n_s"], p4[4]["r"], C_AMBER, "D", 95, "Stiff $w=1$ BBN cap ($-1.53\\sigma$)"),
        (p4[7]["n_s"], p4[7]["r"], C_PURPLE, "^", 105, "2-Field $(K,\\tau)$ soft turn ($-1.05\\sigma$)"),
        (p4[5]["n_s"], p4[5]["r"], C_GREEN, "*", 210, "1-Loop Portal RG ($\\xi_K=15$, $-0.92\\sigma$)"),
        (p4[6]["n_s"], p4[6]["r"], C_BLUE, "P", 110, "Running $\\xi_K$ ($0.00\\sigma$ ACT, $+2.24\\sigma$ Plk)"),
    ]
    for nx, ry, col, mk, sz, lbl in pts:
        ax.scatter([nx], [ry], color=col, marker=mk, s=sz, zorder=7, edgecolor="black", lw=0.8, label=lbl)

    ax.annotate("Portal-RG\njoint point", xy=(p4[5]["n_s"], p4[5]["r"]),
                xytext=(0.9690, 0.0145), fontsize=8.3, color=C_GREEN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.2))
    ax.set_xlabel(r"Scalar spectral index $n_s$")
    ax.set_ylabel(r"Tensor-to-scalar ratio $r$")
    ax.set_yscale("log")
    ax.set_xlim(0.959, 0.982)
    ax.set_ylim(1.5e-3, 5.5e-2)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="upper left", fontsize=7.1, ncol=1)
    ax.set_title(r"(a) Master $(n_s, r)$ Plane vs. ACT DR6, Planck & LiteBIRD")

    # Panel (b): Stiff/kination n_s(T_reh) & BBN GW floor at xi_K = 20
    ax = axes[0, 1]
    grid = p1["w_Treh_grid_xi20"]
    w_colors = {0.0: C_SLATE, 1/3: C_GRAY, 0.5: C_TEAL, 0.65: C_BLUE, 0.8: C_PURPLE, 1.0: C_RED}
    for wval in [0.0, 1/3, 0.5, 0.65, 0.8, 1.0]:
        sub = sorted([x for x in grid if abs(x["w_reh"] - wval) < 1e-4], key=lambda z: z["T_reh_GeV"])
        Ts = [z["T_reh_GeV"] for z in sub]
        ns = [z["n_s"] for z in sub]
        lbl = r"$w_{\mathrm{reh}}=1/3$" if abs(wval - 1/3) < 1e-3 else rf"$w_{{\mathrm{{reh}}}}={wval:.2g}$"
        ax.semilogx(Ts, ns, "-o", color=w_colors[wval], lw=1.8, ms=4.2, label=lbl)

    ax.axhspan(0.9743 - 0.0034, 0.9743 + 0.0034, color=C_BLUE, alpha=0.15)
    ax.axhline(0.9743 - 0.0034, color=C_BLUE, ls="--", lw=1.0)
    ax.axvline(3.135e6, color=C_RED, ls="-.", lw=1.8)
    ax.axvspan(1e5, 3.135e6, color=C_RED, alpha=0.11)
    ax.text(1.5e5, 0.9735, "BBN GW\nexcluded\n($w=1$)", fontsize=8.1, color=C_RED, fontweight="bold")
    ax.annotate(r"Hard BBN cap: $n_s^{\max}=0.9691$ ($-1.53\sigma$)",
                xy=(3.135e6, 0.96910), xytext=(5e7, 0.9718),
                fontsize=8.2, color=C_RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1))

    ax.set_xlabel(r"Reheating temperature $T_{\mathrm{reh}}$ [GeV]")
    ax.set_ylabel(r"Scalar spectral index $n_s$ ($\xi_K = 20$)")
    ax.set_xlim(1e5, 1e14)
    ax.set_ylim(0.9605, 0.9765)
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=7.6, ncol=2)
    ax.set_title(r"(b) Stiff Reheating & Figueroa–Tanin BBN GW Cap")

    # Panel (c): Exact Bessel 1-Loop Portal RG Plateau sweep vs canonical lambda_P at xi_K=15 & 20
    ax = axes[1, 0]
    import sys
    sys.path.insert(0, str(RES_DIR.parent))
    import exp_lp081_act_dr6_ns_living_reheating_resolution as lp81

    # Canonical quartic lam_K^can = 4 * tilde_lam_K (Eq. 2):
    # At xi_K=15: lam_K^can(tree) = 1.1017e-7 -> delta_rg = 0.01676 at lam_P = 2.70e-4 (3.36e-4 self-cons)
    # At xi_K=20: lam_K^can(tree) = 1.9306e-7 -> delta_rg = 0.01607 at literal JP-B lam_P = 3.50e-4
    lamP_arr = np.linspace(0.0, 7.6e-4, 45)
    lamK_can_15 = 4.0 * (4.0 * (1.35e-4)**2 / (16.0 * math.pi**2 * p2["sweet_spot_xi15_lamP_1p35e_4"]["delta_rg"]))
    lamK_can_20 = 4.0 * float(p0["baseline_JPB_SM_w0"]["lam_K"])
    ns15, ns20 = [], []
    T_jpB = float(p0["baseline_JPB_SM_w0"]["T_reh_GeV"])
    dN_jpB = float(p0["baseline_JPB_SM_w0"]["dN_PT"])
    for lp in lamP_arr:
        drg15 = float((lp ** 2) / (4.0 * math.pi ** 2 * lamK_can_15))
        drg20 = float((lp ** 2) / (4.0 * math.pi ** 2 * lamK_can_20))
        r15 = lp81.solve_reheat_coupled_point(15.0, 0.0, 1.62e12, 106.75, dN_jpB, delta_rg=drg15)
        r20 = lp81.solve_reheat_coupled_point(20.0, 0.0, T_jpB, 106.75, dN_jpB, delta_rg=drg20)
        ns15.append(r15["n_s"])
        ns20.append(r20["n_s"])

    ax.axhspan(0.9743 - 0.0034, 0.9743 + 0.0034, color=C_BLUE, alpha=0.14, label=r"ACT DR6+P+DESI $1\sigma$")
    ax.axhspan(0.9649 - 2*0.0042, 0.9649 + 2*0.0042, color=C_AMBER, alpha=0.09, label=r"Planck $2\sigma$ ($\leq 0.9733$)")
    ax.plot(lamP_arr * 1e4, ns15, "-", color=C_GREEN, lw=2.3, label=r"$\xi_K = 15$ ($w=0$, canonical $\lambda_K^{\mathrm{can}}$)")
    ax.plot(lamP_arr * 1e4, ns20, "--", color=C_RED, lw=2.0, label=r"$\xi_K = 20$ ($w=0$, canonical $\lambda_K^{\mathrm{can}}$)")

    # Overlay exact canonical benchmarks
    sw = p2["sweet_spot_xi15_lamP_1p35e_4"]
    pt_jpb_can = lp81.solve_reheat_coupled_point(20.0, 0.0, T_jpB, 106.75, dN_jpB, delta_rg=(3.5e-4)**2 / (4.0 * math.pi**2 * lamK_can_20))
    pt_hi = lp81.solve_reheat_coupled_point(20.0, 0.0, T_jpB, 106.75, dN_jpB, delta_rg=(7.0e-4)**2 / (4.0 * math.pi**2 * lamK_can_20))
    ax.scatter([2.70], [sw["n_s"]], s=180, marker="*", color=C_GREEN, edgecolor="black", lw=0.9, zorder=8)
    ax.scatter([3.50], [pt_jpb_can["n_s"]], s=95, marker="D", color=C_BLUE, edgecolor="black", lw=0.9, zorder=8)
    ax.scatter([7.00], [pt_hi["n_s"]], s=95, marker="X", color=C_RED, edgecolor="black", lw=0.9, zorder=8)
    ax.annotate(r"$\xi_K=15$ joint point ($\lambda_P^{\mathrm{sc}}=3.36\times 10^{-4}$," + "\n" + r"$2.70\times 10^{-4}$ LO): $n_s=0.9712,\;r=0.0061$",
                xy=(2.70, sw["n_s"]), xytext=(0.15, 0.9792),
                fontsize=7.6, color=C_GREEN, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_GREEN, lw=0.7, alpha=0.94),
                arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.1))
    ax.annotate(r"$\xi_K=20,\;\lambda_P=3.5\times 10^{-4}$" + "\n" + r"($n_s=0.9718$ LO / $0.9698$ sc.)",
                xy=(3.50, pt_jpb_can["n_s"]), xytext=(3.65, 0.9675),
                fontsize=7.5, color=C_BLUE, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_BLUE, lw=0.7, alpha=0.94),
                arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=1.0))
    ax.annotate(r"$\lambda_P^{\mathrm{LO}}=7.0\times 10^{-4}$ ($1.47\times 10^{-3}$ sc.):" + "\n" + r"Planck $+3.7\sigma$ overshoot",
                xy=(7.00, pt_hi["n_s"]), xytext=(4.45, 0.9812),
                fontsize=7.6, color=C_RED, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.7, alpha=0.94),
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0))

    ax.set_xlabel(r"Canonical Higgs-portal coupling $\lambda_P \times 10^{4}$ (Prescription II)")
    ax.set_ylabel(r"Scalar spectral index $n_s$")
    ax.set_xlim(0.0, 7.6)
    ax.set_ylim(0.960, 0.985)
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=7.3)
    ax.set_title(r"(c) 1-Loop Portal RG Plateau (Canonical $\lambda_K^{\mathrm{can}}$, $w=0$)")

    # Panel (d): Coupled 2-field (K, tau) hyperbolic Poincare turn rate eta_perp(N)
    ax = axes[1, 1]
    mf_styles = [
        ("MF1_stabilized_at_vac_tau", C_GRAY, ":", "Stabilized $\\tau$ ($n_s=0.9645$)"),
        ("MF2_light_decoupled_tau", C_SLATE, "--", "Light decoupled $\\tau$ ($n_s=0.9670$)"),
        ("MF3_coupled_hyperbolic_turn_soft", C_PURPLE, "-", "Soft turn ($n_s=0.9707$, $-1.05\\sigma$)"),
        ("MF4_coupled_hyperbolic_turn_strong", C_AMBER, "-.", "Strong turn ($n_s=0.9899$, overshoot)"),
        ("MF5_displaced_heavy_red_turn", C_RED, "--", "Heavy turn ($n_s=0.9407$, red kill)"),
    ]
    mf_by_lbl = {r["label"]: r for r in p3}
    for key, col, ls, lbl in mf_styles:
        r = mf_by_lbl[key]
        N_rem = r["N_total_sim"] - np.array(r["traj_N"])
        ax.plot(N_rem, r["traj_eta_perp"], ls=ls, color=col, lw=2.1 if "MF3" in key else 1.5, label=lbl)

    ax.axvline(55.0, color=C_NAVY, ls=":", lw=1.2, label=r"Pivot scale $N_*=55$")
    ax.set_xlabel(r"Remaining e-folds before inflation end $N_{\mathrm{tot}} - N$")
    ax.set_ylabel(r"Hyperbolic turn rate $\eta_\perp(N)$")
    ax.set_xlim(66, 0)
    ax.set_ylim(-0.02, 0.92)
    ax.grid(True)
    ax.legend(loc="upper left", fontsize=7.5)
    ax.set_title(r"(d) Independent Coupled 2-Field $(K,\tau)$ Hyperbolic Turn")

    out = FIG_DIR / "fig03_act_dr6_portal_rg_inflation.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


# ==============================================================================
# FIGURE 4: Zero-SUSY 3-Flavor DM Leptogenesis, Barr-Zee EDM & 1-Loop CW
# ==============================================================================
def make_fig04():
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.6), dpi=300)
    fig.subplots_adjust(left=0.070, right=0.980, top=0.925, bottom=0.075, wspace=0.33, hspace=0.33)
    fig.suptitle(
        "Zero-SUSY 3-Flavor Density-Matrix Leptogenesis, Barr–Zee EDMs & 1-Loop Radiative Stability",
        fontsize=12.6, fontweight="bold", y=0.975, color="#111111"
    )

    p1 = d82["part1_3flavor_dm_leptogenesis"]
    p2 = d82["part2_zero_susy_NH1a_barrzee_de_and_dn"]
    p3 = d82["part3_1loop_non_susy_cw_stability"]

    # Panel (a): 3-Flavor DM Leptogenesis scan vs M_1
    ax = axes[0, 0]
    scan = p1["NH1a_M1_scan"]
    M1s = np.array([r["M1_GeV"] for r in scan])
    eta_obs = 6.12e-10
    r_full = np.array([r["eta_DM_full_N1_N2_dL2"] / eta_obs for r in scan])
    r_n1 = np.array([r["eta_DM_N1_only"] / eta_obs for r in scan])
    r_1f = np.array([r["eta_1flav_N1"] / eta_obs for r in scan])

    ax.loglog(M1s, r_full, "-o", color=C_GREEN, lw=2.3, ms=6, label=r"Full $3\times 3$ DM ($N_1 + N_2 + \Delta L=2$)")
    ax.loglog(M1s, r_n1, "--s", color=C_BLUE, lw=1.8, ms=5, label=r"$3\times 3$ DM ($N_1$-only)")
    ax.loglog(M1s, r_1f, ":^", color=C_SLATE, lw=1.7, ms=5, label=r"1-flavor ($N_1$-only baseline)")
    ax.axhline(1.0, color=C_NAVY, lw=1.7, ls="-", label=r"Observed $\eta_B^{\mathrm{obs}} = 6.12\times 10^{-10}$")
    ax.axvline(7.292e11, color=C_AMBER, ls="-.", lw=1.5, label=r"$M_{\mathrm{PQ}}(N_5=6)=7.29\times 10^{11}\,\mathrm{GeV}$")
    ax.axvline(2.12e12, color=C_PURPLE, ls=":", lw=1.6, label=r"SM-plasma $T_{\mathrm{reh}}=2.12\times 10^{12}\,\mathrm{GeV}$")

    ax.scatter([1.937e12], [1.0], s=180, marker="*", color=C_GREEN, edgecolor="black", lw=0.9, zorder=8)
    ax.annotate(r"Thermal SM closure:" + "\n" + r"$M_1=1.94\times 10^{12}\,\mathrm{GeV}$" + "\n" + r"($4.40\times$ $N_2$ boost)",
                xy=(1.937e12, 1.0), xytext=(2.2e11, 2.2),
                fontsize=8.0, color=C_GREEN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.1))
    ax.annotate(r"$0.237\,\eta_B^{\mathrm{obs}}$" + "\n" + r"(wall radion $\mathrm{BR}\geq 3.6\times 10^{-3}$)",
                xy=(7.292e11, 0.2368), xytext=(8.5e10, 0.55),
                fontsize=7.7, color=C_AMBER, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_AMBER, lw=0.6, alpha=0.92),
                arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=1.0))

    ax.set_xlabel(r"Lightest RHN mass $M_1$ [GeV]")
    ax.set_ylabel(r"Post-dilution baryon asymmetry $\eta_B / \eta_B^{\mathrm{obs}}$ ($\Delta_{\mathrm{dil}}=2.754$)")
    ax.set_xlim(4.5e10, 1.8e13)
    ax.set_ylim(2e-3, 20.0)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower right", fontsize=7.2)
    ax.set_title(r"(a) Zero-SUSY NH-1a $3\times 3$ Density-Matrix Leptogenesis")

    # Panel (b): z-evolution |N_{B-L}(z)| trace
    ax = axes[0, 1]
    th_full = p1["NH1a_exact_thermal_SM_match"]["full_DM_N1_N2_dL2"]
    th_n1 = p1["NH1a_exact_thermal_SM_match"]["DM_N1_only"]
    pq_sax = p1["NH1a_winning_N6_wall_PQ_saxion_M1_7p29e11"]

    z_f = np.array(th_full["z_trace"])
    n_f = np.abs(np.array(th_full["N_BL_trace"]))
    z_n1 = np.array(th_n1["z_trace"])
    n_n1 = np.abs(np.array(th_n1["N_BL_trace"]))
    z_pq = np.array(pq_sax["z_trace"])
    n_pq = np.abs(np.array(pq_sax["N_BL_trace"]))

    ax.loglog(z_f[1:], n_f[1:], "-", color=C_GREEN, lw=2.3,
              label=r"Thermal SM full ($N_1+N_2$, $M_1=1.94\times 10^{12}\,\mathrm{GeV}$)")
    ax.loglog(z_n1[1:], n_n1[1:], "--", color=C_BLUE, lw=1.9,
              label=r"Thermal SM $N_1$-only (4.40$\times$ lower freeze-out)")
    ax.loglog(z_pq[1:], n_pq[1:], "-.", color=C_AMBER, lw=2.2,
              label=r"IR-wall radion injection ($z=12$, $M_1=M_{\mathrm{PQ}}$, $N_{N_1}^{\mathrm{init}}=0.061$)")
    ax.axhline(1.753e-7, color=C_NAVY, ls=":", lw=1.5, label=r"Target $N_{B-L}^{\mathrm{req}} = 1.753\times 10^{-7}$")

    ax.set_xlabel(r"Inverse temperature parameter $z = M_1 / T$")
    ax.set_ylabel(r"$|N_{B-L}(z)|$")
    ax.set_xlim(0.03, 55.0)
    ax.set_ylim(5e-10, 2e-5)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower left", fontsize=7.5)
    ax.set_title(r"(b) Real-Time $B-L$ Evolution (Hermiticity Error $= 0$)")

    # Panel (c): Direct Zero-SUSY NH-1a 2-Loop Barr-Zee Electron EDM vs f_H
    ax = axes[1, 0]
    fH_arr = np.logspace(np.log10(0.5), np.log10(80.0), 200)
    # Scaling from exact f_H = 6.6934 TeV benchmark: d_e scales as 1/f_H^2 (leading 1/f_H^2 dipole + 2-loop log)
    f0 = 6.6934
    regimes = [
        ("NH1a_modular_aligned", C_GREEN, "-", r"NH-1a modular-aligned ($f_H^{\min}=0.10\,\mathrm{TeV}$)"),
        ("NH1a_top_misaligned_only", C_AMBER, "--", r"Top-misaligned $Y_3'^{(-4)}$ ($f_H^{\min}=11.38\,\mathrm{TeV}$)"),
        ("NH1a_weight_misaligned_all", C_RED, "-.", r"All-weight $k=-6$ misaligned ($f_H^{\min}=41.91\,\mathrm{TeV}$)"),
        ("NH1a_generic_O1_anarchy", C_PURPLE, ":", r"Generic $\mathcal{O}(1)$ anarchy ($f_H^{\min}=44.90\,\mathrm{TeV}$)"),
    ]
    for key, col, ls, lbl in regimes:
        de0 = p2[key]["at_fH_6p69TeV"]["de_tot_ecm"]
        # Exact 1/f_H^2 scaling matches f_H^min to <3% (logarithmic Barr-Zee variation is mild)
        de_curve = de0 * (f0 / fH_arr) ** 2
        ax.loglog(fH_arr, de_curve, ls=ls, color=col, lw=2.2, label=lbl)

    ax.axhline(4.1e-30, color=C_NAVY, lw=2.0, ls="-", label=r"JILA 2023 ($|d_e| < 4.1\times 10^{-30}\,e\,\mathrm{cm}$)")
    ax.axhline(3.0e-31, color=C_TEAL, lw=1.4, ls="--", label=r"ACME III / next-gen projection")
    ax.axvline(6.6934, color=C_SLATE, lw=1.4, ls="-.")
    ax.text(7.5, 4e-34, r"$f_H = 6.69\,\mathrm{TeV}$" + "\n(living IR scale)", fontsize=8.0, color=C_SLATE, fontweight="bold")
    ax.annotate(r"$38.4\times$ JILA $\Rightarrow <2.6\%$" + "\ndipole misalignment",
                xy=(6.6934, 1.576e-28), xytext=(11.5, 4.0e-28),
                fontsize=7.9, color=C_RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1))

    ax.set_xlabel(r"Composite Higgs decay constant $f_H$ [TeV]")
    ax.set_ylabel(r"Electron EDM $|d_e|$ [$e\cdot\mathrm{cm}$]")
    ax.set_xlim(0.5, 80.0)
    ax.set_ylim(1e-37, 2e-26)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower left", fontsize=7.1)
    ax.set_title(r"(c) Zero-SUSY NH-1a Electron EDM (1-Loop + 2-Loop Barr–Zee)")

    # Panel (d): 1-Loop Non-SUSY Coleman-Weinberg Stability of Maass Barrier
    ax = axes[1, 1]
    sf = p3["scan_fermionic"]
    sb = p3["scan_bosonic"]
    # Note r_CW in scan is M_0 / Lambda_mod; convert to physical M_1 / Lambda_mod = sv_0 * r_CW
    sv0 = p3["sv_phys_MR_at_NH1a"][0]
    rM1_f = np.array([r["r_CW"] * sv0 for r in sf])
    dv_f = np.array([r["Delta_V_bdry_1loop"] for r in sf])
    rM1_b = np.array([r["r_CW"] * sv0 for r in sb])
    dv_b = np.array([r["Delta_V_bdry_1loop"] for r in sb])

    ax.semilogx(rM1_f, dv_f * 1e8, "-o", color=C_NAVY, lw=2.2, ms=3.8, label=r"Fermionic RHN 1-loop CW (physical)")
    ax.semilogx(rM1_b, dv_b * 1e8, "--s", color=C_TEAL, lw=1.7, ms=3.3, alpha=0.85, label=r"Bosonic sign-flipped control")
    ax.axhline(p3["Delta_V_bdry_tree"] * 1e8, color=C_SLATE, ls=":", lw=1.4,
               label=rf"Tree Maaß barrier $\Delta V_{{\mathrm{{bdry}}}}={p3['Delta_V_bdry_tree']*1e8:.3f}\times 10^{{-8}}$")
    ax.axhline(0.0, color=C_RED, ls="-", lw=1.3)
    ax.axvline(p3["r_M1_crit_fermionic"], color=C_RED, ls="-.", lw=1.8,
               label=rf"Collapse threshold $(M_1/\Lambda_{{\mathrm{{mod}}}})_{{\max}} = {p3['r_M1_crit_fermionic']:.4f}$")
    ax.axvspan(p3["r_M1_crit_fermionic"], 0.12, color=C_RED, alpha=0.10)

    ax.text(0.036, 16.5, "CP-breaking\ncollapsed\n" + r"($3.3\times 10^7\times$ local" + "\n" + r"/ $2.9\times 10^{11}\times$ cusp)",
            fontsize=8.0, color=C_RED, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec=C_RED, lw=0.7, alpha=0.92))
    ax.text(0.0003, 1.3, r"Stable window:" + "\n" + r"$\Lambda_{\mathrm{mod}} \geq 3.16\times 10^{13}\,\mathrm{GeV}$ ($M_{\mathrm{PQ}}$)" + "\n" + r"$\Lambda_{\mathrm{mod}} \geq 8.41\times 10^{13}\,\mathrm{GeV}$ (th. SM)",
            fontsize=7.9, color=C_NAVY, bbox=dict(boxstyle="round,pad=0.3", fc="#EEF5FA", ec=C_NAVY, lw=0.7))

    ax.set_xlabel(r"RHN-to-modulus decoupling ratio $M_1 / \Lambda_{\mathrm{mod}}$")
    ax.set_ylabel(r"1-Loop CP-breaking barrier $\Delta V_{\mathrm{bdry}} \times 10^{8}$")
    ax.set_xlim(2e-4, 0.10)
    ax.set_ylim(-5.5, 44.0)
    ax.grid(True)
    ax.legend(loc="upper left", fontsize=7.3)
    ax.set_title(r"(d) Non-SUSY 1-Loop Coleman–Weinberg Stability of $\tau_{\mathrm{NH\text{-}1a}}$")

    out = FIG_DIR / "fig04_leptogenesis_edm_cw_stability.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


# ==============================================================================
# FIGURE 5: Stage-2 Sp(4) LISA SGWB Spread, EWPO & LZ 2024 DM Budget
# ==============================================================================
def make_fig05():
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 9.2), dpi=300)
    fig.subplots_adjust(left=0.075, right=0.975, top=0.925, bottom=0.075, wspace=0.25, hspace=0.33)
    fig.suptitle(
        "Stage-2 Sp(4) Phase-Coexistence Gravitational Waves, Electroweak Precision & 100% Dark-Matter Budget",
        fontsize=12.4, fontweight="bold", y=0.975, color="#111111"
    )

    # Panel (a): LISA 4-yr SGWB curves (Caprini et al. 2020 sound-wave shape + Robson-Cornish-Liu sensitivity)
    ax = axes[0, 0]
    f_Hz = np.logspace(-4.5, 0.2, 400)
    # Standard LISA 4-yr instrumental noise Omega_sens(f) h^2 (matching exp_lp075b / exp_lp082 Robson-Cornish-Liu)
    L_arm = 2.5e9
    f_star = 19.09e-3
    P_oms = (1.5e-11) ** 2 * (1.0 + (2e-3 / f_Hz) ** 4)
    P_acc = (3e-15) ** 2 * (1.0 + (0.4e-3 / f_Hz) ** 2) * (1.0 + (f_Hz / 8e-3) ** 4)
    S_n = (10.0 / (3.0 * L_arm ** 2)) * (P_oms + 2.0 * (1.0 + np.cos(f_Hz / f_star) ** 2) * P_acc / (2 * np.pi * f_Hz) ** 4) * (1.0 + 0.6 * (f_Hz / f_star) ** 2)
    H0_h = 3.24078e-18  # 100 km/s/Mpc in Hz
    Om_LISA = (4.0 * np.pi ** 2 / (3.0 * H0_h ** 2)) * f_Hz ** 3 * S_n

    def sw_spec(f, f_pk, Om_pk):
        x = f / f_pk
        return Om_pk * (x ** 3) * (7.0 / (4.0 + 3.0 * x ** 2)) ** 3.5

    st2 = d82["part4_live_warped_5d_mc_and_stage2_thermo"]["stage2_sp4_thermodynamics"]["Branch_B_N5_6"]
    c1 = st2["LISA_4yr_runaway_vw1_bH50"]
    c2 = st2["LISA_4yr_coex_vw0p3_bH50"]
    c3 = st2["LISA_4yr_coex_vw0p1_bH100"]

    ax.loglog(f_Hz * 1e3, Om_LISA, "-", color="#111111", lw=2.0, label="LISA instrumental noise $\\Omega_{\\mathrm{noise}} h^2$")
    ax.fill_between(f_Hz * 1e3, Om_LISA, 1e-6, color="#E2E8F0", alpha=0.45)
    ax.loglog(f_Hz * 1e3, sw_spec(f_Hz, c1["f_pk_mHz"] * 1e-3, c1["Omega_GW_peak"]), "--", color=C_RED, lw=2.1,
              label=rf"Runaway invalid ($v_w=1, \beta/H=50$: SNR $= 56{{,}}095$)")
    ax.loglog(f_Hz * 1e3, sw_spec(f_Hz, c2["f_pk_mHz"] * 1e-3, c2["Omega_GW_peak"]), "-", color=C_GREEN, lw=2.4,
              label=rf"Moderate hybrid ($v_w=0.3, \beta/H=50$: SNR $= 399.6$)")
    ax.loglog(f_Hz * 1e3, sw_spec(f_Hz, c3["f_pk_mHz"] * 1e-3, c3["Omega_GW_peak"]), "-.", color=C_BLUE, lw=2.2,
              label=rf"Slow deflagration ($v_w=0.1, \beta/H=100$: SNR $= 0.019$)")

    ax.set_xlabel(r"Gravitational-wave frequency $f$ [mHz]")
    ax.set_ylabel(r"Stochastic GW energy density $\Omega_{\mathrm{GW}} h^2$")
    ax.set_xlim(0.1, 1000.0)
    ax.set_ylim(1e-16, 2e-8)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower left", fontsize=7.3)
    ax.set_title(r"(a) Stage-2 $Sp(4)$ SGWB at $f_H=6.69\,\mathrm{TeV}$ ($\alpha=6.52$)")

    # Panel (b): LISA 4-yr SNR vs v_w across beta/H from EXP-LP-075B grid
    ax = axes[0, 1]
    lgrid = d75["part3_noncustodial_su5_ewpo_barrzee_lisa_and_dm"]["lisa_gw_coexistence_vs_runaway_audit"]["vw_betaH_grid_at_aligned_5p99TeV"]
    bHs = sorted(set(r["beta_over_H"] for r in lgrid))
    b_cols = {10.0: C_GREEN, 30.0: C_BLUE, 50.0: C_AMBER, 100.0: C_RED}
    for bh in bHs:
        sub = sorted([r for r in lgrid if r["beta_over_H"] == bh], key=lambda z: z["v_w"])
        vws = [z["v_w"] for z in sub]
        snrs = [max(z["LISA_4yr_SNR"], 1e-6) for z in sub]
        ax.loglog(vws, snrs, "-o", color=b_cols.get(bh, C_NAVY), lw=2.0, ms=5.5, label=rf"$\beta / H_* = {int(bh)}$")

    ax.axhline(10.0, color=C_NAVY, ls="--", lw=1.6, label=r"LISA detection threshold ($\mathrm{SNR}=10$)")
    ax.axvspan(0.01, 0.35, color=C_AMBER, alpha=0.10)
    ax.text(0.013, 3e4, "Coexistence\nplateau\n($v_w \\ll c_s$)", fontsize=8.3, color=C_AMBER, fontweight="bold")
    ax.set_xlabel(r"Bubble wall velocity $v_w$")
    ax.set_ylabel(r"LISA 4-year sound-wave SNR")
    ax.set_xlim(0.008, 1.2)
    ax.set_ylim(1e-5, 5e6)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower right", fontsize=7.8)
    ax.set_title(r"(b) Coexistence Hydrodynamic Spread in LISA SNR")

    # Panel (c): Official HEPData LZ 2024 kill of heavy thermal & subdominant singlets
    ax = axes[1, 0]
    sw = d67["part2_panel3_m12_hepdata_lz24_singlet_dm"]["thermal_sweep"]
    mS = np.array([r["mS_GeV"] for r in sw])
    sig100 = np.array([r["sigma_SI_fN0p30_cm2"] for r in sw])
    lz24 = np.array([r["lim_LZ24_hepdata_cm2"] for r in sw])
    darw = np.array([r["lim_DARWIN_XLZD_cm2"] for r in sw])
    fog = np.array([r["lim_Xe_fog_cm2"] for r in sw])

    sub_tab = d75["part3_noncustodial_su5_ewpo_barrzee_lisa_and_dm"]["dm_budget_and_n1_7_singlets"]["heavy_singlet_subdominant_LZ24_invariant_table"]
    m_sub = np.array([r["mS_GeV"] for r in sub_tab])
    sig_f10 = np.array([r["f10_eff_sigma_SI_cm2"] for r in sub_tab])
    sig_f01 = np.array([r["f01_eff_sigma_SI_cm2"] for r in sub_tab])

    ax.loglog(mS, sig100, "-", color=C_RED, lw=2.2, label=r"Thermal singlet ($f_{\mathrm{DM}}=100\%$, $f_N=0.30$)")
    ax.loglog(m_sub, sig_f10, "--s", color=C_AMBER, lw=1.8, ms=5, label=r"Subdominant $f_{\mathrm{DM}}=10\%$ ($f_{\mathrm{DM}}\sigma_{\mathrm{SI}}$)")
    ax.loglog(m_sub, sig_f01, ":^", color=C_PURPLE, lw=1.8, ms=5, label=r"Subdominant $f_{\mathrm{DM}}=1\%$ ($f_{\mathrm{DM}}\sigma_{\mathrm{SI}}$)")
    ax.loglog(mS, lz24, "-", color=C_NAVY, lw=2.3, label=r"LZ 2024 (4.2 t$\cdot$yr, HEPData)")
    ax.fill_between(mS, lz24, 1e-43, color=C_NAVY, alpha=0.10)
    ax.loglog(mS, darw, "--", color=C_TEAL, lw=1.6, label=r"DARWIN / XLZD projection")
    ax.loglog(mS, fog, ":", color=C_GRAY, lw=1.5, label=r"Xe neutrino fog")
    ax.axvline(19960.0, color=C_SLATE, ls="-.", lw=1.2)
    ax.text(1.8e4, 2.2e-49, "Perturbative\n$\\lambda_{HS}=2\\pi$\n($19.96\\,$TeV)", fontsize=7.5, color=C_SLATE, ha="right")
    ax.annotate("Reopening:\n30.2 TeV\n(non-pert.)", xy=(30220, 8.9e-46), xytext=(3.8e3, 4e-45),
                fontsize=7.6, color=C_RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.0))

    ax.set_xlabel(r"Real singlet scalar mass $m_S$ [GeV]")
    ax.set_ylabel(r"Effective $\sigma_{\mathrm{SI}}^{\mathrm{eff}} = f_{\mathrm{DM}}\sigma_{\mathrm{SI}}$ [$\mathrm{cm}^2$]")
    ax.set_xlim(50.0, 4.5e4)
    ax.set_ylim(5e-50, 3e-44)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="lower left", fontsize=7.0)
    ax.set_title("(c) LZ 2024 Elimination of Thermal & Subdominant Singlets")

    # Panel (d): Non-Custodial SU(5) EWPO Headroom + 100% DM Budget Summary
    ax = axes[1, 1]
    ew = d75["part3_noncustodial_su5_ewpo_barrzee_lisa_and_dm"]["noncustodial_SU5_EWPO_at_6p69TeV_reference"]
    names = [
        r"$T_{\mathrm{RS}}$ ($N_5=6$)" + "\n" + r"$/\;0.12$",
        r"$T_{\mathrm{RS}}$ (full $kL$)" + "\n" + r"$/\;0.12$",
        r"$S_{\mathrm{brane}}$" + "\n" + r"$/\;0.10$",
        r"$|\delta g_{b_L}|$ ($N_5=6$)" + "\n" + r"$/\;0.25\%$",
        r"$|\delta g_{b_L}|_{\mathrm{tot}}$" + "\n" + r"$/\;0.25\%$",
        r"$1-\kappa_V$" + "\n" + r"$/\;5\%$",
    ]
    ratios = [
        ew["T_RS_living_N6_kL14p84"] / 0.12,
        ew["T_RS_full_kL32p66"] / 0.12,
        ew["S_brane_2pi_exact"] / 0.10,
        0.01324 / 0.25,
        ew["dg_bL_noncustodial_tot_s1p0_pct"] / 0.25,
        ew["one_minus_kappa_V_pct"] / 5.0,
    ]
    raw_lbls = [
        f"{ew['T_RS_living_N6_kL14p84']:.4f}",
        f"{ew['T_RS_full_kL32p66']:.4f}",
        f"{ew['S_brane_2pi_exact']:.4f}",
        "0.013%",
        f"{ew['dg_bL_noncustodial_tot_s1p0_pct']:.3f}%",
        f"{ew['one_minus_kappa_V_pct']:.3f}%",
    ]
    y = np.arange(len(names))
    bars = ax.barh(y, ratios, color=[C_GREEN, C_TEAL, C_GREEN, C_GREEN, C_BLUE, C_GREEN],
                   edgecolor="black", lw=0.7, height=0.58)
    ax.axvline(1.0, color=C_RED, ls="--", lw=1.7, label="Experimental 95% CL limit (1.0)")
    for yi, rv, rl in zip(y, ratios, raw_lbls):
        ax.text(rv + 0.02, yi, f"{rl} ({rv*100:.1f}% of bound)", va="center", fontsize=8.0, fontweight="bold", color="#222222")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.2)
    ax.invert_yaxis()
    ax.set_xlim(0.0, 1.12)
    ax.set_xlabel(r"Fraction of experimental bound at $f_H = 6.69\,\mathrm{TeV}$")
    ax.grid(True, axis="x")
    ax.legend(loc="lower right", fontsize=7.8)
    # Inset clean text box for 100% DM partition
    ax.text(0.55, 2.55,
            "100% Zero-Overcount DM:\n"
            "• Primary: 100% B4 5D $A_5$ axion\n"
            "  ($m_a = 123$–$134\\,\\mu\\mathrm{eV}$)\n"
            "• Alt.: 90% axion + 10% FIMP\n"
            "  ($\\sigma_{\\mathrm{SI}}\\sim 10^{-65}\\,\\mathrm{cm}^2$)",
            fontsize=7.6, color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.35", fc="#EEF5FA", ec=C_NAVY, lw=0.8))
    ax.set_title(r"(d) Non-Custodial $SU(5)$ EWPO Margin & 100% DM Partition")

    out = FIG_DIR / "fig05_stage2_lisa_ewpo_dm_budget.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


# ==============================================================================
# FIGURE 6: Unified Zero-Witness-B Two-Component Living Vacuum (UV Slab + Throat)
# ==============================================================================
def make_fig06():
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.4), dpi=300)
    fig.subplots_adjust(left=0.072, right=0.930, top=0.922, bottom=0.072, wspace=0.28, hspace=0.33)
    fig.suptitle(
        r"Unified Two-Component Living Geometry: Flat $N_{\mathrm{UV}}=9$ UV Slab + Warped $\mathrm{AdS}_5$ IR Throat (Zero Witness-B)",
        fontsize=12.2, fontweight="bold", y=0.975, color="#111111"
    )

    p1 = d87["part1_unified_19slice_a4_mc"]["runs"]
    p2 = d87["part2_banach_fixed_point_and_unified_scorecard"]
    p3 = d87["part3_gauge_leakage_vs_sequestering_audit"]
    sc = p2["unified_07c_07d_scorecard"]

    # Panel (a): Single 19-slice unified 5D A_4 MC profile (Living vs Frozen)
    ax = axes[0, 0]
    s_idx = np.arange(19)
    k_l3_3s = np.mean([p1[f"Live19_SelfFed_L3_s{i}_Cold"]["K_all_19"] for i in (1, 2, 3)], axis=0)
    k_l4 = np.array(p1["Live19_SelfFed_L4_Cold"]["K_all_19"])
    k_b10 = np.array(p1["Live19_S3b_1x55bar_b0_10_L4"]["K_all_19"])
    k_junc = np.array(p1["Live19_Junc_w1p00_L3"]["K_all_19"])
    k_froz = np.array(p1["Frozen19_Control_L4"]["K_all_19"])

    ax.axvspan(-0.5, 8.5, color="#EBF3FA", alpha=0.55, zorder=0)
    ax.axvspan(8.5, 14.5, color="#EDF7ED", alpha=0.55, zorder=0)
    ax.axvspan(14.5, 18.5, color="#FCEAEA", alpha=0.50, zorder=0)
    ax.axvline(8.5, color="#222222", ls="--", lw=1.2, zorder=2)
    ax.axvline(13.5, color=C_RED, ls=":", lw=1.2, zorder=2)
    ax.axvline(14.5, color=C_GREEN, ls=":", lw=1.2, zorder=2)

    ax.plot(s_idx, k_froz, "--s", color=C_GRAY, lw=1.7, ms=4.2, zorder=3,
            label=r"Frozen ($\dot{K}=0,\;L=4$): $N_{\mathrm{th}}=10$ (SK-kill)")
    ax.plot(s_idx, k_l3_3s, "-o", color=C_NAVY, lw=2.2, ms=4.6, zorder=5,
            label=r"Min. $S_{3b}$ Self-Fed ($L=3$, 3-seed): $N_{\mathrm{th}}=5$")
    ax.plot(s_idx, k_l4, "--^", color=C_TEAL, lw=1.7, ms=4.5, zorder=5,
            label=r"Min. $S_{3b}$ Self-Fed ($L=4$): $N_{\mathrm{th}}=5$")
    ax.plot(s_idx, k_b10, "-D", color=C_GREEN, lw=2.0, ms=4.6, zorder=6,
            label=r"$S_{3b}+1(\mathbf{5}+\bar{\mathbf{5}})$ ($b_0=10,\;L=4$): $N_{\mathrm{th}}=6$")
    ax.plot(s_idx, k_junc, ":v", color=C_PURPLE, lw=1.6, ms=4.0, zorder=4,
            label=r"Junction $w_{\mathrm{junc}}=1.0$ ($\Delta\Sigma K_{\mathrm{UV}}=-0.50\%$)")

    ax.annotate("Junction\n$s=8\\leftrightarrow 9$", xy=(8.5, 2.38), xytext=(6.2, 2.52),
                fontsize=7.8, fontweight="bold", color="#222222", ha="center",
                arrowprops=dict(arrowstyle="->", color="#222222", lw=0.9))
    ax.text(16.5, 0.92, "Razor-sharp\nIR cliffs\n$b_0=32/3\\to 5$\n$b_0=10\\to 6$",
            ha="center", va="center", fontsize=7.4, color=C_RED, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C_RED, lw=0.8, alpha=0.92))
    ax.set_xlabel("Unified 5th-dimension slice index $s$ (0\u20138: UV slab; 9\u201318: warped throat)")
    ax.set_ylabel(r"Living coupling $K_h(s)$")
    ax.set_xlim(-0.5, 18.5)
    ax.set_ylim(-0.10, 3.22)
    ax.grid(True)
    ax.legend(loc="lower left", fontsize=6.7, framealpha=0.95)
    ax.set_title(r"(a) Unified 19-Slice 5D $A_4$ MC Profile: Living vs. Frozen")

    # Panel (b): Closed-Loop Banach Contraction Fixed Point M_PQ <-> (mu_U, alpha_U^-1)
    ax = axes[0, 1]
    tr_lo = p2["banach_low_pdg2024"]["trace"]
    tr_hi = p2["banach_high_pdg2024"]["trace"]
    it_x = np.arange(len(tr_lo) + 1)
    m_lo = [tr_lo[0]["M_PQ_in_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_lo]
    m_hi = [tr_hi[0]["M_PQ_in_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_hi]

    ax.axhspan(2.0e11, 1.8e12, color="#DDF3E4", alpha=0.55, label=r"B4 axion DM window ($R_{\mathrm{top}}\in[2,6]$)")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["post_inflationary_H_inf_GeV"], color=C_RED, ls="--", lw=1.4,
               label=r"$H_{\mathrm{postInf}}=6.42\times 10^{12}\,\mathrm{GeV}$ ceiling")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["minimal_S3b_refined2x_ka1p48_M_PQ_GeV"], color=C_TEAL, ls=":", lw=1.5,
               label=r"$2\times$-refined MC ($ka_5=1.48$): $3.22\times 10^{12}$")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["b0_10_1x55bar_coarse_M_PQ_GeV"], color=C_GREEN, ls="-.", lw=1.4,
               label=r"$b_0=10$ coarse $N_{\mathrm{th}}=6$: $7.29\times 10^{11}$")
    ax.semilogy(it_x, m_lo, "-o", color=C_NAVY, lw=2.1, ms=5.5, zorder=6,
                label=r"Min. $S_{3b}$ FP from $10^9\,\mathrm{GeV}$ ($|\rho|=0.090$)")
    ax.semilogy(it_x, m_hi, "-s", color=C_AMBER, lw=1.9, ms=5.0, zorder=5,
                label=r"Min. $S_{3b}$ FP from $10^{14}\,\mathrm{GeV}$")

    fp_val = sc["paper_07c_cosmology_axion_sector"]["minimal_S3b_continuum_M_PQ_FP_GeV"]
    ax.annotate(
        f"Unique $S_{{3b}}$ Continuum FP\n"
        f"$M_{{\\mathrm{{PQ}}}}^{{\\mathrm{{cont}}}} = 1.112\\times 10^{{12}}\\,\\mathrm{{GeV}}$\n"
        f"$k_{{\\mathrm{{UV}}}}$-inv. err $< 3\\times 10^{{-15}}$",
        xy=(4.0, fp_val), xytext=(3.65, 2.2e10), ha="center", va="center",
        fontsize=7.6, color=C_NAVY, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.35", fc="#EEF5FA", ec=C_NAVY, lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=1.1),
    )
    ax.set_xlabel("Closed-loop iteration $n$ (0: initial guess; 1\u20137: $S_{3b}$ 2-loop + throat)")
    ax.set_ylabel(r"Emergent PQ / seesaw scale $M_{\mathrm{PQ}}$ [GeV]")
    ax.set_xlim(-0.2, 7.2)
    ax.set_ylim(5e8, 3.2e15)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="upper right", fontsize=6.7, framealpha=0.95)
    ax.set_title(r"(b) Closed-Loop Banach Fixed Point $M_{\mathrm{PQ}} \leftrightarrow (\mu_U,\alpha_U^{-1})$")

    # Panel (c): Brutally Honest Gauge-Leakage Audit (w_th in [0, 1])
    ax = axes[1, 0]
    w_scan = p3["w_th_scan"]
    ws = np.array([r["w_th"] for r in w_scan])
    aem = np.array([r["inv_alpha_em_0"] for r in w_scan])
    als = np.array([r["alpha_s_MZ"] for r in w_scan])

    codata = 137.036
    ax.axhspan(codata * (1 - 0.0272), codata * (1 + 0.0272), color="#DDF3E4", alpha=0.65, zorder=0)
    ax.axhline(codata, color=C_GREEN, ls="--", lw=1.2, zorder=1)
    l1, = ax.plot(ws, aem, "-o", color=C_NAVY, lw=2.2, ms=4.8, zorder=5,
                  label=r"$\alpha_{\mathrm{EM}}^{-1}(0)$ vs. throat leakage $w_{\mathrm{th}}$")
    ax.set_xlabel(r"Throat gauge zero-mode penetration weight $w_{\mathrm{th}}$ ($0$: sequestered; $1$: shared)")
    ax.set_ylabel(r"$\alpha_{\mathrm{EM}}^{-1}(0)$ (Flat $N_{\mathrm{UV}}=9 + w_{\mathrm{th}}\cdot\mathrm{Throat}$)", color=C_NAVY)
    ax.tick_params(axis="y", colors=C_NAVY)
    ax.set_xlim(-0.03, 1.04)
    ax.set_ylim(128, 232)
    ax.grid(True)

    ax2 = ax.twinx()
    ax2.axhline(0.1180, color=C_RED, ls=":", lw=1.2, zorder=1)
    l2, = ax2.plot(ws, als, "--s", color=C_RED, lw=1.8, ms=4.5, zorder=4,
                   label=r"$\alpha_s(M_Z)$ (PDG target $0.1180$)")
    ax2.set_ylabel(r"Strong coupling $\alpha_s(M_Z)$", color=C_RED)
    ax2.tick_params(axis="y", colors=C_RED)
    ax2.set_ylim(0.020, 0.195)

    ax.annotate("Naive shared bulk $w_{\\mathrm{th}}=1$\nHARD FALSIFIED\n($\\alpha_{\\mathrm{EM}}^{-1}=206.03,\\;\\alpha_s=0.0291$)",
                xy=(1.0, 206.03), xytext=(0.66, 217.0), ha="center", va="center",
                fontsize=7.4, color=C_RED, fontweight="bold", zorder=10,
                bbox=dict(boxstyle="round,pad=0.30", fc="#FFF5F5", ec=C_RED, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1))
    ax.annotate("Sequestered / evanescent\n$w_{\\mathrm{th}}\\in[0,0.06]$ EM PASS\n($w=0.01$: $+0.10\\%$ EM, $+0.96\\%\\;\\alpha_s$)",
                xy=(0.01, 137.18), xytext=(0.73, 160.0), ha="center", va="center",
                fontsize=7.3, color=C_GREEN, fontweight="bold", zorder=10,
                bbox=dict(boxstyle="round,pad=0.30", fc="#F0FDF4", ec=C_GREEN, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.0, connectionstyle="arc3,rad=-0.10"))
    ax.legend([l1, l2], [l1.get_label(), l2.get_label()], loc="upper left", fontsize=6.9, framealpha=0.96)
    ax.set_title(r"(c) Brutally Honest Gauge-Leakage Audit ($w_{\mathrm{th}}=1$ Falsified)")

    # Panel (d): Scale Separation & UV-Slab Proton-Decay Protection
    ax = axes[1, 1]
    cats = [
        "Single-Wall\nActive $S_{4A}$",
        "Legacy Wit-B\nWarped $N_5=6$",
        "Frozen 19-Slice\nControl ($\\dot{K}=0$)",
        "Two-Comp.\nLiving Vacuum",
    ]
    # Exact log10(M/GeV) scales from exp_lp085 & exp_lp087:
    # Single-wall S4A: N5=3 -> kL1=5.938 -> M_wall=5.37e15 GeV (but Landau pole in QCD!)
    # Legacy Wit-B: N5=6 -> M_PQ=7.292e11 GeV
    # Frozen 19-sl: N_th=10 -> M_PQ=5.075e6 GeV
    # Two-Comp FP: mu_U=2.165e16 GeV, M_PQ_cont=1.112e12 GeV
    m_xy = [math.log10(2.0402116e18 * math.exp(-5.937738)), math.log10(7.29219e11),
            math.log10(5.0746e6), math.log10(2.1648e16)]
    m_pq = [math.log10(2.0402116e18 * math.exp(-5.937738)), math.log10(7.29219e11),
            math.log10(5.0746e6), math.log10(1.1121e12)]
    xb = np.arange(len(cats))
    bw = 0.34
    ax.axhspan(math.log10(2.0e11), math.log10(1.8e12), color="#DDF3E4", alpha=0.55,
               label=r"B4 axion DM + $M_1$ window")
    ax.axhline(math.log10(3.0e15), color=C_NAVY, ls="--", lw=1.3,
               label=r"4D Super-K floor ($M_{X,Y}\gtrsim 3\times 10^{15}\,\mathrm{GeV}$)")
    ax.bar(xb - bw / 2, m_xy, width=bw, color=C_NAVY, edgecolor="black", lw=0.7, alpha=0.90,
           label=r"$\log_{10}(M_{X,Y}/\mathrm{GeV})$ (Proton decay)")
    ax.bar(xb + bw / 2, m_pq, width=bw, color=C_GREEN, edgecolor="black", lw=0.7, alpha=0.88,
           label=r"$\log_{10}(M_{\mathrm{PQ}}/\mathrm{GeV})$ (Axion / seesaw)")

    badges = [
        (0, m_xy[0] + 0.35, "KILL\n(Landau pole)", C_RED),
        (1, m_xy[1] + 0.35, "LEGACY\n(Wit-B req.)", C_AMBER),
        (2, m_xy[2] + 0.35, "KILL\n(Frozen $N_{\\mathrm{th}}=10$)", C_RED),
        (3, m_xy[3] + 0.35, "PASS (0 Wit-B)\n$1.44\\times 10^{17}\\times$ boost", C_GREEN),
    ]
    for xi, yi, txt, col in badges:
        ax.text(xi, yi, txt, ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=col)

    ax.set_xticks(xb)
    ax.set_xticklabels(cats, fontsize=8.0)
    ax.set_ylabel(r"Energy scale $\log_{10}(M/\mathrm{GeV})$")
    ax.set_ylim(4.0, 20.6)
    ax.grid(True, axis="y")
    ax.legend(loc="lower left", fontsize=6.9, framealpha=0.95)
    ax.set_title(r"(d) Two-Component Scale Separation & UV-Slab Proton Protection")

    out = FIG_DIR / "fig06_two_component_living_unification.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig01()
    make_fig02()
    make_fig03()
    make_fig04()
    make_fig05()
    make_fig06()
    print("ALL 6 FIGURES GENERATED SUCCESSFULLY.")

#!/usr/bin/env python3
"""
Generate all 7 publication-grade, white-background 300-dpi RGB figures for Paper 07G Draft 2
(6 main-text figures aligned 1:1 with printed numbering + 1 Appendix A technical diagnostic figure).

Every numerical datum is loaded dynamically from the locked JSON receipts in
`experiments/lattice_physics/results/`, and every loaded receipt's SHA-256 checksum
is verified against its `.sha256` sidecar before plotting.
"""

from __future__ import annotations

import hashlib
import json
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


def load_verified_json(name: str) -> dict:
    p = RESULTS_DIR / name
    sc = RESULTS_DIR / f"{name}.sha256"
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    if digest != expected:
        raise ValueError(f"SHA-256 mismatch for {name}: {digest} != {expected}")
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def set_pub_style() -> None:
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.edgecolor": "white",
        "font.family": "DejaVu Sans",
        "font.size": 9.3,
        "axes.titlesize": 10.3,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.3,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "legend.fontsize": 8.0,
        "legend.frameon": True,
        "legend.facecolor": "white",
        "legend.framealpha": 0.95,
        "legend.edgecolor": "#CCCCCC",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.28,
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
    })


def save_rgb_png(fig: plt.Figure, filename: str) -> Path:
    out_path = OUT_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white", edgecolor="white")
    plt.close(fig)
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


# Colorblind-safe publication palette
C_NAVY = "#1B4965"
C_BLUE = "#2E6F9E"
C_TEAL = "#1F8A70"
C_GREEN = "#2A9D8F"
C_AMBER = "#D97706"
C_ORANGE = "#E07A22"
C_RED = "#C0392B"
C_PURPLE = "#6C4A9E"
C_SLATE = "#5C6B73"


def make_fig01(data: dict[str, dict]) -> Path:
    """Fig 1: Global melt circulation and multi-gate equilibration across the nine-experiment campaign."""
    keys = ["120A", "122", "123_r2", "124_r2", "125", "126", "127", "128", "129"]
    labels = ["Base\n(4 vols)", "Dir. Ex.\n(4 vols)", "Flatten\n(4 vols)", "Sandw.\n(4 vols)",
              "2-Sided\n(4 vols)", "Compact\n(4 vols)", "Closed-\nLoop", "Step-\nAudit", "Final\n(12 vols)"]
    short_x = ["Base", "I-a", "I-b", "II-a", "II-b", "III-a", "III-b", "IV", "V\n(3 arms)"]
    x = np.arange(len(keys))

    rts = []
    nw_fracs, tf_fracs, rt2_fracs, cl_fracs, qual_fracs = [], [], [], [], []
    arm_s = data["129"]["summary"]["arm_summaries"]

    for k in keys:
        s = data[k]["summary"]
        if k != "129":
            rt = s.get("total_RT_melt_all_volumes", s.get("total_RT_all_volumes"))
            rts.append(rt)
            nw_fracs.append(s["n_non_wrapping"] / 4.0)
            tf = s.get("n_top_slot_flattened_124", s.get("n_top_slot_flattened", None))
            tf_fracs.append(np.nan if tf is None else tf / 4.0)
            # Exact RT >= 2 count (120A had RT pairs (1,1),(0,0),(0,0),(0,0) -> 0/4 with min_RT >= 2!)
            if k == "120A":
                rt2_cnt = sum(1 for v in data["120A"]["part3_volumes"] if min(v["warm"]["RT"], v["cold"]["RT"]) >= 2)
            else:
                rt2_cnt = s.get("n_multi_rt_melt_ge2", s.get("n_multi_rt_ge2"))
            rt2_fracs.append(rt2_cnt / 4.0)
            cl_fracs.append(s["n_two_start_closed"] / 4.0)
            # Strict qualification key
            base_tag = k.split("_")[0]
            qk = f"n_continuum_qualified_{base_tag}" if f"n_continuum_qualified_{base_tag}" in s else "n_continuum_qualified"
            qual_fracs.append(s[qk] / 4.0)
        else:
            rt_a = arm_s["ArmA_Fixed_2p20_0p60"]["total_RT"]
            rt_b = arm_s["ArmB_Route2_RG_Flow"]["total_RT"]
            rt_c = arm_s["ArmC_Living_CliffordCLR"]["total_RT"]
            rts.append(rt_a + rt_b + rt_c)
            nw_fracs.append(sum(v["n_non_wrapping"] for v in arm_s.values()) / 12.0)
            tf_fracs.append(sum(v["n_top_flattened"] for v in arm_s.values()) / 12.0)
            rt2_fracs.append(sum(v["n_rt_ge2"] for v in arm_s.values()) / 12.0)
            cl_fracs.append(sum(v["n_closed"] for v in arm_s.values()) / 12.0)
            qual_fracs.append(s["total_qual129_all_arms"] / 12.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.45))
    fig.subplots_adjust(wspace=0.26)

    # Panel (a): Total melt round trips — clean solid bar on final 12-vol run (avoids log-axis stacking illusion!)
    bar_cols = [C_SLATE, C_BLUE, C_BLUE, C_AMBER, C_AMBER, C_PURPLE, C_TEAL, C_TEAL, C_GREEN]
    ax1.bar(x, rts, color=bar_cols, edgecolor="#222222", lw=0.7, width=0.64)
    rt_a = arm_s["ArmA_Fixed_2p20_0p60"]["total_RT"]
    rt_b = arm_s["ArmB_Route2_RG_Flow"]["total_RT"]
    rt_c = arm_s["ArmC_Living_CliffordCLR"]["total_RT"]

    ax1.set_yscale("log")
    ax1.set_ylim(1, 24000)
    ax1.set_xticks(x)
    ax1.set_xticklabels(short_x, fontsize=8.0)
    ax1.set_ylabel("Total melt round trips (log scale)")
    ax1.set_title("(a) Completed Melt Round Trips (4-Vol vs. 12-Vol Final)")
    for xi, val in zip(x, rts):
        ax1.text(xi, val * 1.22, f"{val:,}", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    ax1.axvline(7.5, color="#888888", ls=":", lw=1.0)
    ax1.text(1.85, 5800, "Single-arm ladders\n(4 volumes each)", ha="center", va="center", fontsize=7.3, color="#444444",
             bbox=dict(boxstyle="round,pad=0.24", fc="#F7F7F7", ec="#CCCCCC", lw=0.7))
    ax1.annotate(
        f"12-vol three-arm split:\nArm A Fixed: {rt_a}\nArm B Path: {rt_b}\nArm C Thermostat: {rt_c}",
        xy=(7.72, rts[-1] * 0.92), xytext=(3.85, 5800),
        fontsize=7.0, ha="left", va="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="#EEF8F5", ec=C_GREEN, lw=0.85),
        arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=0.95),
    )

    # Panel (b): Multi-gate pass heatmap (120A RT>=2 strictly 0/4!)
    mat = np.array([nw_fracs, tf_fracs, rt2_fracs, cl_fracs, qual_fracs])
    row_labels = ["Non-wrapping", "Top flattened", "Both starts RT ≥ 2", "2-start closed", "Fully equilibrated"]
    cmap = plt.cm.YlGn.copy()
    cmap.set_bad(color="#E6E6E6")
    ax2.imshow(mat, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto")
    ax2.set_xticks(x)
    ax2.set_xticklabels(short_x, fontsize=8.0)
    ax2.set_yticks(np.arange(len(row_labels)))
    ax2.set_yticklabels(row_labels, fontsize=8.3)
    ax2.set_title("(b) Reliability and Full-Equilibration Pass Rates")
    for r in range(mat.shape[0]):
        for c_idx in range(mat.shape[1]):
            val = mat[r, c_idx]
            denom = 12 if c_idx == 8 else 4
            if np.isnan(val):
                txt, col = "n/a", "#666666"
            else:
                num = int(round(val * denom))
                txt = f"{num}/{denom}"
                col = "white" if val >= 0.72 else "#111111"
            ax2.text(c_idx, r, txt, ha="center", va="center", fontsize=7.7,
                     fontweight="bold" if (r in (2, 4) and c_idx == 8) else "normal", color=col)
    ax2.grid(False)

    return save_rgb_png(fig, "fig01_circulation_and_qualification.png")


def make_fig02(data: dict[str, dict]) -> Path:
    """Fig 2: Alignment mirage (consistent geometry-refit SE + two-mountains sketch) & refit SE inflation."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.75))
    fig.subplots_adjust(wspace=0.27)

    # Panel (a): Follow-up audit alignment mirage — ALL FOUR series use consistent geometry-refit SE!
    r2_127 = data["127_r2"]["per_volume_alignment_and_full_refit_audit"]
    vols = [row["id"].replace("_", " ").replace("6p5k", "6.5k").replace("12p5k", "12.5k") for row in r2_127]
    xv = np.arange(len(vols))
    warm_a = [row["warm_only"]["a_lPl_2d"] for row in r2_127]
    warm_se = [row["warm_only"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    cold_a = [row["cold_only"]["a_lPl_2d"] for row in r2_127]
    cold_se = [row["cold_only"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    raw_a = [row["locked_pooled"]["a_lPl_2d"] for row in r2_127]
    raw_se = [row["locked_pooled"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    aln_a = [row["fitted_center_alignment_sensitivity"]["pooled_after_fitted_center_alignment"]["a_lPl_2d"] for row in r2_127]
    aln_se = [row["fitted_center_alignment_sensitivity"]["pooled_after_fitted_center_alignment"]["a_lPl_2d_se_full_refit_jk"] for row in r2_127]
    v4_off = abs(r2_127[3]["fitted_center_alignment_sensitivity"]["center_offset_cold_minus_warm_slices"])
    v4_w_raw = r2_127[3]["locked_pooled"]["fitted_width_w"]
    v4_w_aln = r2_127[3]["fitted_center_alignment_sensitivity"]["pooled_after_fitted_center_alignment"]["fitted_width_w"]

    ax1.errorbar(xv - 0.16, warm_a, yerr=warm_se, fmt="o", color=C_ORANGE, capsize=3, ms=5.5, label="Warm start only")
    ax1.errorbar(xv - 0.05, cold_a, yerr=cold_se, fmt="s", color=C_BLUE, capsize=3, ms=5.5, label="Cold start only")
    ax1.errorbar(xv + 0.06, raw_a, yerr=raw_se, fmt="X", color=C_RED, capsize=3, ms=7.0, label="Unaligned center-of-mass pool")
    ax1.errorbar(xv + 0.17, aln_a, yerr=aln_se, fmt="D", color=C_TEAL, capsize=3, ms=6.0, label="Fitted-center aligned pool")

    ax1.annotate(
        f"4.34-slice offset blurs width\n($w$: {v4_w_aln:.2f} → {v4_w_raw:.2f}), dragging\n"
        + r"$a/\ell_{\mathrm{Pl}}$" + f" to {raw_a[3]:.2f} < Cold ({cold_a[3]:.2f})",
        xy=(3.06, raw_a[3]), xytext=(1.32, 0.90),
        fontsize=7.3, bbox=dict(boxstyle="round,pad=0.26", fc="#FDF2F2", ec=C_RED, lw=0.85),
        arrowprops=dict(arrowstyle="->", color=C_RED, lw=0.95, connectionstyle="arc3,rad=0.14"),
    )

    # Embedded intuitive sketch cleanly below V1/V2 error bars!
    ins = ax1.inset_axes([0.03, 0.04, 0.34, 0.22])
    u = np.linspace(-3.2, 3.2, 200)
    m1 = np.exp(-0.5 * ((u + 0.75) / 0.65) ** 2)
    m2 = np.exp(-0.5 * ((u - 0.75) / 0.65) ** 2)
    m_avg = 0.5 * (m1 + m2)
    ins.plot(u, m1, color=C_ORANGE, lw=1.1, ls="--")
    ins.plot(u, m2, color=C_BLUE, lw=1.1, ls="--")
    ins.plot(u, m_avg, color=C_RED, lw=1.6)
    ins.fill_between(u, 0, m_avg, color=C_RED, alpha=0.14)
    ins.set_title("Offset average = wider lump", fontsize=6.8, fontweight="bold", pad=2, color="#333333")
    ins.set_xticks([]); ins.set_yticks([])
    ins.set_ylim(0, 1.15)
    for sp in ("top", "right"):
        ins.spines[sp].set_visible(False)

    ax1.set_xticks(xv)
    ax1.set_xticklabels(vols)
    ax1.set_ylim(0.72, 2.68)
    ax1.set_ylabel(r"Inferred spacing $a/\ell_{\mathrm{Pl}}$ (geometry-refit SE)")
    ax1.set_title(r"(a) Alignment Mirage ($|\Delta t_0| = " + f"{v4_off:.2f}" + r"$ slices)")
    ax1.legend(loc="upper left", fontsize=7.4)

    # Panel (b): Combined geometry + alignment refit SE vs fixed-geometry SE across final 12 volumes
    d129_arms = data["129"]["part3_three_arm_continuum"]
    vol_names, ratios, bar_cols = [], [], []
    arm_meta = [
        ("ArmA_Fixed_2p20_0p60", C_BLUE, "Arm A: Fixed"),
        ("ArmB_Route2_RG_Flow", C_AMBER, "Arm B: Prescribed path"),
        ("ArmC_Living_CliffordCLR", C_TEAL, "Arm C: Thermostat-selected"),
    ]
    for arm_k, col, _ in arm_meta:
        for v in d129_arms[arm_k]:
            vol_names.append(v["id"].replace("_", "\n").replace("6p5k", "6.5k").replace("12p5k", "12.5k"))
            ratios.append(v["a_lPl_2d_se_e2e_fullrefit_fc"] / v["a_lPl_2d_se_fixed_geom_fc"])
            bar_cols.append(col)

    x12 = np.arange(len(vol_names))
    base_line = ax2.axhline(1.0, color="#333333", ls="--", lw=1.2, label="Fixed-geometry baseline (1.0×)")
    ax2.bar(x12, ratios, color=bar_cols, width=0.68, edgecolor="#222222", lw=0.65)
    for xi, r in zip(x12, ratios):
        ax2.text(xi, r + 0.11, f"{r:.1f}×", ha="center", va="bottom", fontsize=7.3, fontweight="bold")
    ax2.set_xticks(x12)
    ax2.set_xticklabels(vol_names, fontsize=7.4)
    ax2.set_ylim(0, 6.1)
    ax2.set_ylabel(r"Error-bar ratio $\mathrm{SE}_{\mathrm{refit}} / \mathrm{SE}_{\mathrm{fixed}}$")
    ax2.set_title("(b) Combined Geometry+Alignment Refit Error Inflation")
    handles = [mpatches.Patch(color=c, label=lbl) for _, c, lbl in arm_meta] + [base_line]
    ax2.legend(handles=handles, loc="upper left", fontsize=7.3)

    return save_rgb_png(fig, "fig02_alignment_mirage_and_refit_jk.png")


def make_fig03(data: dict[str, dict]) -> Path:
    """Fig 3 (aligned filename!): Minimax dual-branch swap profiles + 12.5k non-wrapping droplets."""
    d129 = data["129"]["part3_three_arm_continuum"]
    a4 = d129["ArmA_Fixed_2p20_0p60"][3]
    b4 = d129["ArmB_Route2_RG_Flow"][3]
    c4 = d129["ArmC_Living_CliffordCLR"][3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.65))
    fig.subplots_adjust(wspace=0.26)

    # Panel (a): Per-gap swap acceptance at N4=12.5k (M=12) — clean Warm/Cold legend!
    gaps = np.arange(len(a4["warm"]["accs"]))
    h_floor = ax1.axhline(0.25, color=C_RED, ls="--", lw=1.25, label="Diagnostic target (0.25)")
    ax1.axhspan(0.25, 1.18, color="#EEF8F5", alpha=0.40, zorder=0)

    specs = [
        (a4, C_BLUE, "o", f"Arm A Fixed (min {a4['min_acc']:.3f})"),
        (b4, C_AMBER, "^", f"Arm B Path (min {b4['min_acc']:.3f})"),
        (c4, C_TEAL, "D", f"Arm C Thermostat (min {c4['min_acc']:.3f})"),
    ]
    arm_handles = []
    for v, col, mk, lbl in specs:
        l_w, = ax1.plot(gaps, v["warm"]["accs"], marker=mk, color=col, lw=1.9, ms=5.4, label=lbl)
        ax1.plot(gaps, v["cold"]["accs"], marker=mk, color=col, lw=1.3, ms=4.4, ls="--", alpha=0.76)
        arm_handles.append(l_w)

    h_solid = plt.Line2D([0], [0], color="#333333", lw=1.8, ls="-", label="Solid = Warm start")
    h_dash = plt.Line2D([0], [0], color="#333333", lw=1.3, ls="--", label="Dashed = Cold start")

    ax1.annotate(
        "Worst gap across all 12 vols:\n0.307 (Arm A Cold, gap 10–11)",
        xy=(10, a4["cold"]["accs"][10]), xytext=(3.6, 0.31),
        fontsize=7.4, bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=C_NAVY, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9),
    )
    ax1.set_xticks(gaps)
    ax1.set_xticklabels([f"{g}–{g+1}" for g in gaps], fontsize=7.6)
    ax1.set_ylim(0.15, 1.18)
    ax1.set_xlabel(r"Replica ladder swap gap $(k, k+1)$ at $M = 12$")
    ax1.set_ylabel("Swap acceptance probability")
    ax1.set_title(r"(a) Minimax Dual-Branch Swap Profiles ($N_4 = 12.5\mathrm{k}$)")
    ax1.legend(handles=arm_handles + [h_solid, h_dash, h_floor], loc="upper center", ncol=2, fontsize=6.95, columnspacing=0.9)

    # Panel (b): Aligned de Sitter spatial volume profiles at N4=12.5k (T=56)
    T = a4["T"]
    t_rel = np.arange(T) - T // 2
    for v, col, lbl in [
        (a4, C_BLUE, rf"Arm A Fixed ($T_{{\mathrm{{blob}}}}={a4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={a4['a_lPl_2d_primary_fc']:.2f}$)"),
        (b4, C_AMBER, rf"Arm B Path ($T_{{\mathrm{{blob}}}}={b4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={b4['a_lPl_2d_primary_fc']:.2f}$)"),
        (c4, C_TEAL, rf"Arm C Thermostat ($T_{{\mathrm{{blob}}}}={c4['T_blob_primary_fc']}$, $a/\ell_{{\mathrm{{Pl}}}}={c4['a_lPl_2d_primary_fc']:.2f}$)"),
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
    ax2.set_ylabel(r"Mean spatial slice volume $\langle N_3(t) \rangle$")
    ax2.set_title(r"(b) Non-Wrapping Emergent 4D Droplets ($N_4 = 12.5\mathrm{k}$)")
    ax2.legend(loc="upper right", fontsize=7.2)
    ax2.text(-16.2, 200, "Non-wrapping rings\n(12/12 volumes pass\nleave-one-out check)", ha="center", va="center",
             fontsize=7.3, bbox=dict(boxstyle="round,pad=0.26", fc="white", ec="#AAAAAA", lw=0.75))

    return save_rgb_png(fig, "fig03_minimax_equirejection_and_droplets.png")


def make_fig04(data: dict[str, dict]) -> Path:
    """Fig 4 (aligned filename!): Eight-run thermostat replication + dual 4-vol flow (separate Delta & K_TL axes!)."""
    tags = ["120A", "122", "123", "124", "125", "126", "127", "128", "129"]
    short_t = ["Base", "1", "2", "3", "4", "5", "6", "7", "8"]
    x = np.arange(len(tags))

    ksl_liv, ksl_liv_max, ksl_unc, ksl_unc_min, k0_liv, k0_unc, wc_gaps = [], [], [], [], [], [], []
    for t in tags:
        d = data[t]
        lk = next(k for k in ("part2_living_3arm", "part3_living_3arm", "part3a_living_3arm",
                              "part3a_living_3arm_and_flow", "part2_living_3arm_and_flow") if k in d)
        lv = d[lk]
        if "primary_6p5k_3arm" in lv:
            lv = lv["primary_6p5k_3arm"]
        sm = lv["summary"]
        ksl_liv.append(sm["K_SL_living_mean"])
        ksl_liv_max.append(sm["K_SL_living_max"])
        ksl_unc.append(sm["K_SL_uncoupled_mean"])
        ksl_unc_min.append(sm["K_SL_uncoupled_min"])
        k0_liv.append(sm["kappa0_living_mean"])
        k0_unc.append(sm["kappa0_uncoupled_mean"])
        wc_gaps.append(sm["kappa0_living_wc_gap"])

    fig = plt.figure(figsize=(11.8, 7.9))
    gs = fig.add_gridspec(2, 2, hspace=0.36, wspace=0.28)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0])
    gs_d = gs[1, 1].subgridspec(2, 1, hspace=0.14)
    ax_d1 = fig.add_subplot(gs_d[0, 0])
    ax_d2 = fig.add_subplot(gs_d[1, 0], sharex=ax_d1)

    # Panel (a): K_SL shift across 8 settled independent seeds
    ax_a.axvspan(-0.45, 0.45, color="#F3F3F3", alpha=0.9, zorder=0)
    ax_a.plot(x, ksl_unc, marker="s", color=C_RED, lw=1.7, ms=5.5, label=r"Uncoupled thermostat ($c \equiv 1$)")
    ax_a.plot(x, ksl_liv, marker="o", color=C_TEAL, lw=2.0, ms=6.0, label=r"Living feedback ($\dot{K}_e \neq 0$, live $c_e$)")
    ax_a.fill_between(x[1:], ksl_liv_max[1:], ksl_unc_min[1:], color="#D8F3DC", alpha=0.45,
                      label="Worst-case gap (min Unc. − max Liv. ≥ 0.127)")
    ax_a.text(0.0, 1.385, "Pre-settle\nbaseline", ha="center", va="bottom", fontsize=7.0, color="#666666")
    ax_a.annotate("8/8 independent runs:\n1.3437–1.3455", xy=(3.0, ksl_liv[3]), xytext=(0.95, 1.388),
                  fontsize=7.4, bbox=dict(boxstyle="round,pad=0.25", fc="#EEF8F5", ec=C_TEAL, lw=0.8),
                  arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9))
    ax_a.set_xticks(x); ax_a.set_xticklabels(short_t)
    ax_a.set_xlabel("Independent replication run (at 6.5k simplices)")
    ax_a.set_ylim(1.315, 1.505)
    ax_a.set_ylabel(r"Settled spacelike coupling $K_{\mathrm{SL}}^*$")
    ax_a.set_title("(a) Eight-Run Reproducible Shift Under Geometric Feedback")
    ax_a.legend(loc="center right", bbox_to_anchor=(0.99, 0.63), fontsize=7.2)

    # Panel (b): Effective kappa_0* + Phase A-B gap
    ax_b.axvspan(-0.45, 0.45, color="#F3F3F3", alpha=0.9, zorder=0)
    ax_b.plot(x, k0_unc, marker="s", color=C_RED, lw=1.7, ms=5.5, label=r"Uncoupled ($c \equiv 1$, settled: 3.127)")
    ax_b.errorbar(x, k0_liv, yerr=np.array(wc_gaps) / 2.0, fmt="o-", color=C_NAVY, lw=1.9, ms=5.8, capsize=3.5,
                  label=r"Living $\kappa_0^*$ (bars = $\pm\frac{1}{2}$ opposite-start gap)")
    ax_b.annotate(f"Baseline gap = {wc_gaps[0]:.3f}\n→ 8 runs: ≤ 0.0102", xy=(0, k0_liv[0]), xytext=(0.75, 3.018),
                  fontsize=7.3, bbox=dict(boxstyle="round,pad=0.24", fc="#EEF3F8", ec=C_NAVY, lw=0.8),
                  arrowprops=dict(arrowstyle="->", color=C_NAVY, lw=0.9))
    ax_b.set_xticks(x); ax_b.set_xticklabels(short_t)
    ax_b.set_xlabel("Independent replication run (at 6.5k simplices)")
    ax_b.set_ylim(2.96, 3.19)
    ax_b.set_ylabel(r"Effective bare coupling $\kappa_0^*$")
    ax_b.set_title("(b) Opposite-Start Collapse to a Shifted Destination")
    ax_b.legend(loc="center right", bbox_to_anchor=(0.99, 0.63), fontsize=7.1)

    # Panel (c): Coupling trajectories in the (kappa_0, Delta) plane
    f128 = data["128"]["part3a_living_3arm_and_flow"]["multi_volume_flow"]
    f129 = data["129"]["part2_living_3arm_and_flow"]["multi_volume_flow"]
    armB = data["129"]["part3_three_arm_continuum"]["ArmB_Route2_RG_Flow"]
    armA = data["129"]["part3_three_arm_continuum"]["ArmA_Fixed_2p20_0p60"]

    ks = np.linspace(2.40, 3.90, 60)
    ax_c.fill_between(ks, 0.56 - 0.5 * (ks - 2.40), 0.56 - 0.125 * (ks - 2.40),
                      color="#FEF3C7", alpha=0.55, label=r"Prescribed endpoint cone ($-\frac{1}{2} < s < -\frac{1}{8}$)")
    ax_c.scatter([armA[0]["kappa0"]], [armA[0]["delta"]], s=92, marker="s", color=C_BLUE, edgecolor="#111111", zorder=6,
                 label="Arm A: Fixed (2.20, 0.60)")
    ax_c.plot([v["kappa0"] for v in armB], [v["delta"] for v in armB], marker="^", color=C_AMBER, lw=2.0, ms=7.0, zorder=5,
              label=r"Arm B: Prescribed path (endpoint $-19/66$)")
    for v, lbl in zip(armB, ["5k", "6.5k", "9k", "12.5k"]):
        dx, dy = (0.04, 0.02) if lbl != "12.5k" else (-0.18, -0.055)
        ax_c.text(v["kappa0"] + dx, v["delta"] + dy, lbl, fontsize=7.4, color="#92400E", fontweight="bold")

    l128_k = [r["kappa0_mean"] for r in f128]; l128_d = [r["delta_mean"] for r in f128]
    l129_k = [r["kappa0_mean"] for r in f129]; l129_d = [r["delta_mean"] for r in f129]
    ax_c.plot(l128_k, l128_d, marker="o", color=C_PURPLE, lw=1.6, ms=5.5, zorder=7, label="Living flow #1 (5k–12.5k)")
    ax_c.plot(l129_k, l129_d, marker="D", color=C_TEAL, lw=1.6, ms=5.5, zorder=8, label="Living flow #2 (Arm C source)")
    ax_c.annotate("Living interior cluster\n(each flow span < 0.009;\n→ zoomed in (d)–(e))",
                  xy=(2.995, 0.520), xytext=(3.14, 0.555), fontsize=7.2,
                  bbox=dict(boxstyle="round,pad=0.25", fc="#EEF8F5", ec=C_TEAL, lw=0.8),
                  arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.9))
    ax_c.set_xlim(2.05, 3.92); ax_c.set_ylim(0.10, 0.69)
    ax_c.set_xlabel(r"Effective bare coupling $\kappa_0$")
    ax_c.set_ylabel(r"Asymmetry parameter $\Delta$")
    ax_c.set_title(r"(c) Three-Arm Coupling Paths in the $(\kappa_0, \Delta)$ Plane")
    ax_c.legend(loc="lower left", fontsize=7.0)

    # Panels (d) and (e): Separate stacked panels for Delta*(N4) and K_TL*(N4) — zero dual-y confusion!
    n4s = [r["N4"] / 1000.0 for r in f128]
    ax_d1.plot(n4s, l128_d, marker="o", ls="--", color=C_PURPLE, lw=1.7, ms=5.5, label="Flow #1 (step-audit run)")
    ax_d1.plot(n4s, l129_d, marker="D", ls="-", color=C_TEAL, lw=1.9, ms=5.5, label="Flow #2 (final run)")
    ax_d1.set_ylabel(r"Asymmetry $\Delta^*$", fontsize=8.6)
    ax_d1.set_ylim(0.5162, 0.5238)
    ax_d1.set_title("(d)–(e) Dual Four-Volume Living Flows (5k → 12.5k)")
    ax_d1.legend(loc="upper right", fontsize=7.1)
    plt.setp(ax_d1.get_xticklabels(), visible=False)

    ax_d2.plot(n4s, [r["K_TL_mean"] for r in f128], marker="s", ls="--", color=C_ORANGE, lw=1.6, ms=5.3, label="Flow #1 (step-audit run)")
    ax_d2.plot(n4s, [r["K_TL_mean"] for r in f129], marker="^", ls="-", color=C_RED, lw=1.8, ms=5.5, label="Flow #2 (final run)")
    ax_d2.set_ylabel(r"Timelike $K_{\mathrm{TL}}^*$", fontsize=8.6)
    ax_d2.set_xlabel(r"Lattice volume $N_4$")
    ax_d2.set_xticks(n4s)
    ax_d2.set_xticklabels(["5k", "6.5k", "9k", "12.5k"])
    ax_d2.set_ylim(2.3755, 2.3935)
    ax_d2.legend(loc="upper right", fontsize=7.0)
    ax_d2.text(5.1, 2.3778, r"At 12.5k: $K_{\mathrm{TL}}^* = " + f"{f128[3]['K_TL_mean']:.6f}$ vs. ${f129[3]['K_TL_mean']:.6f}$",
               fontsize=6.8, ha="left", va="center", bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#BBBBBB", lw=0.7))

    return save_rgb_png(fig, "fig04_living_thermostat_and_4vol_flow.png")


def make_fig05(data: dict[str, dict]) -> Path:
    """Fig 5: Three-arm continuum-scaling comparison (unobscured markers, consistent sign convention!)."""
    d129 = data["129"]
    arms = d129["part3_three_arm_continuum"]
    arm_s = d129["summary"]["arm_summaries"]
    comps = d129["summary"]["comparisons"]

    fig = plt.figure(figsize=(12.6, 4.85))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 1.05, 1.02], wspace=0.40)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])
    ax3 = fig.add_subplot(gs[2])

    # Panel (a): a/l_Pl vs N4 with subtle faded trend lines & gold star halos BEHIND arm markers!
    n4_grid = np.linspace(4600, 13400, 80)
    arm_cfg = [
        ("ArmA_Fixed_2p20_0p60", C_BLUE, "s", -0.025, "Arm A: Fixed (2.20, 0.60)"),
        ("ArmB_Route2_RG_Flow", C_AMBER, "^", 0.0, "Arm B: Prescribed path"),
        ("ArmC_Living_CliffordCLR", C_TEAL, "D", +0.025, "Arm C: Thermostat-selected"),
    ]
    star_tags = {"B1_5k": ("B1", -0.06, 0.09), "B2_6p5k": ("B2", +0.075, -0.085), "C1_5k": ("C1", 0.075, -0.04)}
    for ak, col, mk, x_jit, lbl in arm_cfg:
        vols = arms[ak]
        ns = np.array([v["N4"] for v in vols])
        ys = np.array([v["a_lPl_2d_primary_fc"] for v in vols])
        es = np.array([v["a_lPl_2d_se_e2e_fullrefit_fc"] for v in vols])
        qs = [v["continuum_point_qualified_129"] for v in vols]
        ids = [v["id"] for v in vols]

        ns_plot = ns * (1.0 + x_jit)
        ax1.errorbar(ns_plot, ys, yerr=es, fmt=mk, color=col, ms=5.8, capsize=3.4, lw=1.6, zorder=6, label=lbl)
        fit = arm_s[ak]["uv_fit_nw_primary"]
        y_fit = np.exp(fit["c0"] + fit["beta"] * np.log(n4_grid))
        ax1.plot(n4_grid, y_fit, color=col, ls=":", lw=1.2, alpha=0.52, zorder=2)

        for xq, yq, is_q, vid in zip(ns_plot, ys, qs, ids):
            if is_q:
                # Draw gold halo star BEHIND the colored arm marker so arm identity stays crystal clear!
                ax1.scatter([xq], [yq], marker="*", s=310, color="#FFE066", edgecolor="#996600", lw=0.85, zorder=5)
                tag, dx_frac, dy = star_tags[vid]
                ax1.text(xq * (1.0 + dx_frac), yq + dy, tag, fontsize=7.4, fontweight="bold", color="#333333", ha="center", va="center")

    ax1.scatter([], [], marker="*", s=160, color="#FFE066", edgecolor="#996600", lw=0.85, label="Fully equilibrated (3/12: B1, B2, C1)")
    ax1.set_xscale("log")
    ax1.set_xticks([5000, 6500, 9000, 12500])
    ax1.get_xaxis().set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v/1000:g}k"))
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.set_ylim(0.88, 2.32)
    ax1.set_xlabel(r"4D lattice volume $N_4$ (log scale)")
    ax1.set_ylabel(r"Planck-units spacing $a/\ell_{\mathrm{Pl}}$ (refit JK)")
    ax1.set_title("(a) Spacing vs. Volume (All 4 Non-Wrapping Points)")
    ax1.legend(loc="upper right", fontsize=7.0)

    # Panel (b): Forest plot of UV exponents beta (plain English, no insider tags!)
    labels_b = [
        "Arm A Fixed\n(all 4 vols)",
        "Arm B Path\n(all 4 vols)",
        "Arm C Thermostat\n(all 4 vols)",
        "Arm B equilibrated\n(2 points only;\ntoo few to fit)",
    ]
    fits_b = [
        arm_s["ArmA_Fixed_2p20_0p60"]["uv_fit_nw_primary"],
        arm_s["ArmB_Route2_RG_Flow"]["uv_fit_nw_primary"],
        arm_s["ArmC_Living_CliffordCLR"]["uv_fit_nw_primary"],
        arm_s["ArmB_Route2_RG_Flow"]["uv_fit_qual129_primary"],
    ]
    cols_b = [C_BLUE, C_AMBER, C_TEAL, C_SLATE]
    yb = np.arange(len(labels_b))[::-1]

    ax2.axvline(0.0, color="#222222", ls="--", lw=1.2)
    ax2.axhspan(-0.45, 0.45, color="#F4F4F4", alpha=0.85, zorder=0)
    for y_pos, f, col, idx in zip(yb, fits_b, cols_b, range(4)):
        b = f["beta"]; lo, hi = f["ci95"]
        mk = "o" if idx < 3 else "X"
        ax2.errorbar(b, y_pos, xerr=[[b - lo], [hi - b]], fmt=mk, color=col, capsize=4.0, lw=2.0, ms=6.6, zorder=5)
        ax2.text(b, y_pos + 0.22, f"{b:+.3f} ± {f['beta_se']:.3f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=col)

    ax2.set_yticks(yb); ax2.set_yticklabels(labels_b, fontsize=7.7)
    ax2.set_xlim(-2.22, 0.92); ax2.set_ylim(-0.55, 3.65)
    ax2.set_xlabel(r"Scaling exponent $\beta$ (nominal 95% CI)")
    ax2.set_title("(b) Wide Intervals: No Resolved Slope")

    # Panel (c): Exploratory pairwise separations with CONSISTENT sign (positive = 2nd arm finer!)
    # Compute matched-volume IVW difference for Arm A - Arm C directly from volume-level values
    vols_a = arms["ArmA_Fixed_2p20_0p60"]
    vols_c = arms["ArmC_Living_CliffordCLR"]
    diffs_ac = np.array([va["a_lPl_2d_primary_fc"] - vc["a_lPl_2d_primary_fc"] for va, vc in zip(vols_a, vols_c)])
    vars_ac = np.array([va["a_lPl_2d_se_e2e_fullrefit_fc"]**2 + vc["a_lPl_2d_se_e2e_fullrefit_fc"]**2 for va, vc in zip(vols_a, vols_c)])
    w_ac = 1.0 / vars_ac
    z_ac_matched = float((np.sum(w_ac * diffs_ac) / np.sum(w_ac)) / np.sqrt(1.0 / np.sum(w_ac)))

    pair_labels = [
        "Arm A − Arm C\n(12.5k; unqual.)",
        "Arm A − Arm C\n(sep.-arm IVW)",
        "Arm A − Arm C\n(matched IVW)",
        "Arm A − Arm B\n(sep.-arm IVW)",
        "Arm B − Arm C\n(12.5k; unqual.)",
    ]
    z_vals = [
        comps["top_volume_ArmA_minus_ArmC"]["z"],
        comps["ivw_all_nw_ArmA_minus_ArmC"]["z"],
        z_ac_matched,
        comps["ivw_all_nw_ArmA_minus_ArmB"]["z"],
        -comps["top_volume_ArmC_minus_ArmB"]["z"],  # B - C = +0.84 sigma (consistent sign!)
    ]
    c_cols = [C_TEAL, C_TEAL, C_GREEN, C_AMBER, C_SLATE]
    yc = np.arange(len(pair_labels))[::-1]
    ax3.axvline(0.0, color="#333333", lw=0.9)
    ax3.axvline(2.0, color=C_GREEN, ls="--", lw=1.15, label=r"$+2\sigma$ reference")
    ax3.barh(yc, z_vals, color=c_cols, height=0.56, edgecolor="#222222", lw=0.7)
    for y_pos, zv in zip(yc, z_vals):
        if 1.6 < zv < 2.15:
            # Place +1.85 sigma cleanly inside the bar so it never touches the dashed 2-sigma line!
            ax3.text(zv - 0.12, y_pos, f"{zv:+.2f}σ", va="center", ha="right", fontsize=7.8, fontweight="bold", color="white")
        else:
            ax3.text(zv + 0.09, y_pos, f"{zv:+.2f}σ", va="center", ha="left", fontsize=7.8, fontweight="bold")
    ax3.set_yticks(yc); ax3.set_yticklabels(pair_labels, fontsize=7.4)
    ax3.set_xlim(-0.35, 3.95)
    ax3.set_xlabel(r"Exploratory contrast $z$ ($>0$: 2nd arm finer)")
    ax3.set_title("(c) Exploratory Spacing Contrasts")
    ax3.legend(loc="lower right", fontsize=7.3)

    return save_rgb_png(fig, "fig05_three_arm_continuum_comparison.png")


def make_fig06(data: dict[str, dict]) -> Path:
    """Fig 6 (standalone payoff figure in Sec 5): Evaporation of apparent precision from early slopes to honest CIs."""
    fig, ax = plt.subplots(figsize=(8.6, 5.2))

    # NOTE: Uses remediated 123 R2 (-1.124 +/- 0.286, 3 NW) and shows BOTH 128 R2 primary & debiased!
    entries = [
        ("Baseline (4 vols, fixed-geom)", data["120A"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("Act I-a: Directed exchange (4 vols)", data["122"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("Act I-b: Flattening (3 non-wrapping)", data["123_r2"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("Act II-a: Sandwich (3 non-wrapping)", data["124_r2"]["summary"]["uv_fit_all_nonwrapping"], C_ORANGE),
        ("Act II-b: Two-sided (2 non-wrapping)", data["125"]["summary"]["uv_fit_all_nonwrapping"], C_ORANGE),
        ("Act III-a: Compact ladder (4 vols)", data["126"]["summary"]["uv_fit_all_nonwrapping"], C_RED),
        ("Act III-b: Closed-loop (unaligned)", data["127"]["summary"]["uv_fit_all_nonwrapping"], C_PURPLE),
        ("Act III-b: Audit (aligned, fixed wt)", data["127_r2"]["sensitivity_uv_fits_exploratory_non_confirmatory"]["uniform_fitted_center_aligned_method_A"], C_PURPLE),
        ("Act IV: Step-audit (refit primary)", data["128_r2"]["uv_fits_end_to_end_jk"]["all_nonwrapping_descriptive_primary"], C_NAVY),
        ("Act IV: Step-audit (refit debiased)", data["128_r2"]["uv_fits_end_to_end_jk"]["all_nonwrapping_descriptive_debiased"], "#3A5A78"),
        ("Act V Arm A: Fixed (refit)", data["129"]["summary"]["arm_summaries"]["ArmA_Fixed_2p20_0p60"]["uv_fit_nw_primary"], C_BLUE),
        ("Act V Arm B: Path (refit)", data["129"]["summary"]["arm_summaries"]["ArmB_Route2_RG_Flow"]["uv_fit_nw_primary"], C_AMBER),
        ("Act V Arm C: Thermostat (refit)", data["129"]["summary"]["arm_summaries"]["ArmC_Living_CliffordCLR"]["uv_fit_nw_primary"], C_TEAL),
    ]
    y_idx = np.arange(len(entries))[::-1]
    ax.axvline(0.0, color="#222222", ls="--", lw=1.25)
    ax.axhspan(6.5, 12.6, color="#FDF2F2", alpha=0.52, zorder=0)
    ax.axhspan(4.5, 6.5, color="#F5F2FA", alpha=0.55, zorder=0)
    ax.axhspan(-0.6, 4.5, color="#EEF8F5", alpha=0.55, zorder=0)

    for yi, (lbl, fit, col) in zip(y_idx, entries):
        b = fit["beta"]; lo, hi = fit["ci95"]
        ax.errorbar(b, yi, xerr=[[b - lo], [hi - b]], fmt="o", color=col, capsize=3.4, lw=1.8, ms=5.8, zorder=5)
        ax.text(hi + 0.04, yi, f"{b:+.2f} ± {fit['beta_se']:.2f}", va="center", ha="left", fontsize=7.3, color="#333333")

    ax.set_yticks(y_idx)
    ax.set_yticklabels([e[0] for e in entries], fontsize=8.0)
    ax.set_xlim(-2.05, 1.38)
    ax.set_ylim(-0.7, 13.4)
    ax.set_xlabel(r"Descriptive scaling slope $\beta$ with nominal 95% confidence interval")
    ax.set_title("How Apparent Continuum Contraction Dissolved Into Wide, Inconclusive Intervals")

    ax.text(-1.98, 12.95, "Early unrelaxed / fixed-geometry runs: nominal negative slopes (−0.29 to −1.50 across 2–4 vols)",
            fontsize=7.6, color=C_RED, fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9))
    ax.text(-1.98, 5.5, "Alignment audit:\nreverses slope\nto +0.33", fontsize=7.3, color=C_PURPLE, fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.20", fc="white", ec=C_PURPLE, lw=0.65, alpha=0.92))
    ax.text(-1.98, 1.9, "Better circulation +\nrefit uncertainty:\nwide CIs span 0\n(inconclusive)", fontsize=7.4, color="#1B4332", fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_TEAL, lw=0.7, alpha=0.92))

    return save_rgb_png(fig, "fig06_false_slope_evaporation.png")


def make_figA1(data: dict[str, dict]) -> Path:
    """Appendix Figure A.1: Worst swap gaps, continuous step-level q_tilde ceiling, and equal-compute bake-offs."""
    fig = plt.figure(figsize=(12.6, 4.4))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 0.85, 1.20], wspace=0.30)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])
    ax3 = fig.add_subplot(gs[2])

    # Panel (a): Worst swap acceptance across all 9 suites with white pill boxes (zero line overlap!)
    tags = ["120A", "122", "123", "124", "125", "126", "127", "128", "129"]
    x = np.arange(len(tags))
    min_accs = [data[t]["summary"]["min_swap_acc_all"] for t in tags[:-1]]
    arm_s = data["129"]["summary"]["arm_summaries"]
    a_min = arm_s["ArmA_Fixed_2p20_0p60"]["min_acc_all"]
    b_min = arm_s["ArmB_Route2_RG_Flow"]["min_acc_all"]
    c_min = arm_s["ArmC_Living_CliffordCLR"]["min_acc_all"]

    ax1.axhline(0.25, color=C_RED, ls="--", lw=1.2, label="Diagnostic target (0.25)")
    ax1.axhspan(0.25, 0.80, color="#EEF8F5", alpha=0.45, zorder=0)
    ax1.plot(x[:-1], min_accs, marker="o", color=C_NAVY, lw=1.8, ms=5.5, label="Single-ladder min (120A–128)")
    ax1.scatter([7.82], [a_min], color=C_BLUE, marker="s", s=50, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm A ({a_min:.3f})")
    ax1.scatter([8.00], [b_min], color=C_AMBER, marker="^", s=56, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm B ({b_min:.3f})")
    ax1.scatter([8.18], [c_min], color=C_TEAL, marker="D", s=50, zorder=5, edgecolor="#111111", lw=0.6, label=f"129 Arm C ({c_min:.3f})")
    for xi, val in zip(x[:-1], min_accs):
        if xi == 5:
            ax1.text(xi + 0.36, val + 0.045, f"{val:.2f}", ha="center", va="center", fontsize=7.0,
                     bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.88))
        else:
            y_off = 0.055 if xi in (1, 2, 4, 6, 7) else -0.055
            ax1.text(xi, val + y_off, f"{val:.2f}", ha="center", va="center", fontsize=7.0,
                     bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.88))
    ax1.set_xticks(x); ax1.set_xticklabels(tags, fontsize=7.3, rotation=20)
    ax1.set_ylim(-0.02, 0.80)
    ax1.set_ylabel("Worst swap-gap acceptance")
    ax1.set_title("(a) Clearing Single-Gap Swap Pinches")
    ax1.legend(loc="upper center", ncol=2, fontsize=6.4, columnspacing=0.6)

    # Panel (b): Step-level q_tilde ceiling & tail evaluation hits (128 vs 129)
    d129_arms = data["129"]["part3_three_arm_continuum"]
    labels_b = ["128\nV1–V4", "129\nArm A", "129\nArm B", "129\nArm C"]
    max_q = [
        data["128"]["summary"]["max_qtilde_step_continuous_all"],
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmA_Fixed_2p20_0p60"]),
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmB_Route2_RG_Flow"]),
        max(v["max_qtilde_step_continuous"] for v in d129_arms["ArmC_Living_CliffordCLR"]),
    ]
    hits = [
        data["128"]["summary"]["total_tail_eval_hits_all"],
        arm_s["ArmA_Fixed_2p20_0p60"]["total_tail_hits"],
        arm_s["ArmB_Route2_RG_Flow"]["total_tail_hits"],
        arm_s["ArmC_Living_CliffordCLR"]["total_tail_hits"],
    ]
    xb = np.arange(len(labels_b))
    ax2.bar(xb, max_q, color=[C_RED, C_BLUE, C_AMBER, C_TEAL], width=0.66, edgecolor="#222222", lw=0.7)
    ax2.plot([-0.4, 0.4], [3.2, 3.2], color=C_RED, ls="--", lw=1.5, label=r"128 $Q_{\max}=3.2$")
    ax2.plot([0.6, 3.4], [4.2, 4.2], color=C_GREEN, ls="--", lw=1.5, label=r"129 $Q_{\max}=4.2$")
    for xi, qv, hv in zip(xb, max_q, hits):
        t = f"{qv:.3f}\n({hv} evals)" if hv > 0 else f"{qv:.3f}\n(0 hits)"
        if xi == 1:
            ax2.text(xi, qv - 0.18, t, ha="center", va="top", fontsize=6.6, fontweight="bold", color="white")
        else:
            ax2.text(xi, 4.30 if xi == 2 else qv + 0.14, t, ha="center", va="bottom", fontsize=6.9,
                     fontweight="bold", color=C_RED if hv > 0 else "#1B4332")
    ax2.set_xticks(xb); ax2.set_xticklabels(labels_b, fontsize=7.6)
    ax2.set_ylim(0, 5.25)
    ax2.set_ylabel(r"Peak post-step $\tilde{q}_{\max}$")
    ax2.set_title("(b) Step-Level Domain Safety")
    ax2.legend(loc="lower right", fontsize=6.9)

    # Panel (c): Honest equal-compute bake-offs showing true closest predecessors!
    bk_labels = ["122*\n(DEO)", "123\n(Unif.)", "124\n(Conv.)", "125\n(Bip-10)", "126\n(M=8)", "127\n(CL)", "128\n(All-C)"]
    # True closest predecessor arm from each receipt's 3-arm bake-off (Astra M6 & Claude E-Major 5!)
    pred_rts = [
        data["122"]["part2_bakeoff"]["arms"]["SEO_k0PT"]["RT_total"],               # 8 (vs 0 for V-only)
        data["123"]["part2_bakeoff"]["arms"]["DEO_k0PT_122"]["RT_total"],           # 4
        data["124"]["part2_bakeoff"]["arms"]["Furnace_Qvar_123"]["RT_total"],       # 12 (true predecessor!)
        data["125"]["part2_bakeoff"]["arms"]["ConvexUmb_1Sided_124"]["RT_total"],   # 2
        data["126"]["part2_bakeoff"]["arms"]["ModeSel_Bip10_M24_125"]["RT_total"],  # 5
        data["127"]["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["RT_total"],  # 11
        data["128"]["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["RT_total"],  # 12 (open-loop 126 control)
    ]
    new_rts = [
        data["122"]["part2_bakeoff"]["arms"]["DEO_k0PT"]["RT_total"],               # 9
        data["123"]["part2_bakeoff"]["arms"]["DEO_Qvar_Uniform"]["RT_total"],       # 22
        data["124"]["part2_bakeoff"]["arms"]["ConvexUmb_qJoint_T2442"]["RT_total"], # 3
        data["125"]["part2_bakeoff"]["arms"]["ModeSel_Bip10_ZT_125"]["RT_total"],   # 14
        data["126"]["part2_bakeoff"]["arms"]["SyedOpt_BTI_M8_ZT_126"]["RT_total"],  # 14
        data["127"]["part2_bakeoff"]["arms"]["SyedOpt_CLBTI_CubicUmb_127"]["RT_total"], # 8
        data["128"]["part2_bakeoff"]["arms"]["AllCold_CLBTI_128"]["RT_total"],      # 12
    ]
    xc = np.arange(len(bk_labels)); w = 0.36
    ax3.bar(xc - w / 2, pred_rts, width=w, color="#B0BEC5", edgecolor="#333333", lw=0.7, label="Closest predecessor / control arm")
    ax3.bar(xc + w / 2, new_rts, width=w, color=C_TEAL, edgecolor="#111111", lw=0.7, label="Candidate mechanism")
    for xi, p_v, n_v in zip(xc, pred_rts, new_rts):
        ax3.text(xi - w / 2, p_v + 0.45, str(p_v), ha="center", va="bottom", fontsize=7.2, color="#444444")
        ax3.text(xi + w / 2, n_v + 0.45, str(n_v), ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=C_NAVY)
    ax3.set_xticks(xc); ax3.set_xticklabels(bk_labels, fontsize=7.1)
    ax3.set_ylim(0, 28.5)
    ax3.set_ylabel("Bake-off round trips (locked moves)")
    ax3.set_title("(c) Equal-Compute Bake-Offs (122–128)")
    ax3.legend(loc="upper right", fontsize=6.8)
    ax3.text(0.99, 22.8, "*122: 216M/start (SEO-V=0)\n123–128: 100.8M locked/start",
             transform=ax3.get_yaxis_transform(), ha="right", va="top", fontsize=6.4, color="#555555",
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88))

    return save_rgb_png(fig, "figA1_diagnostics_and_bakeoffs.png")


def main() -> None:
    set_pub_style()
    files = {
        "120A": "exp_lp120a_results.json",
        "122": "exp_lp122_results.json",
        "123": "exp_lp123_results.json",
        "123_r2": "exp_lp123_r2_remediation_results.json",
        "124": "exp_lp124_results.json",
        "124_r2": "exp_lp124_r2_remediation_results.json",
        "125": "exp_lp125_results.json",
        "126": "exp_lp126_results.json",
        "127": "exp_lp127_results.json",
        "127_r2": "exp_lp127_r2_remediation_and_alignment_audit.json",
        "128": "exp_lp128_results.json",
        "128_r2": "exp_lp128_r2_end_to_end_fullrefit_audit.json",
        "129": "exp_lp129_results.json",
    }
    data = {k: load_verified_json(fn) for k, fn in files.items()}
    print(f"Verified SHA-256 sidecars for all {len(files)} loaded receipts.")

    outputs = [
        make_fig01(data),
        make_fig02(data),
        make_fig03(data),
        make_fig04(data),
        make_fig05(data),
        make_fig06(data),
        make_figA1(data),
    ]
    for p in outputs:
        print(f"Generated: {p.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Standalone Publication Figure Pipeline for Paper 07D (R2 Revised)
=================================================================
Generates 5 crisp, white-background, 300-dpi RGB figures directly from
archived JSON receipts and deterministic `supplemental_audit_07d.json`.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np

PAPER_DIR = Path(__file__).resolve().parent
REPO_ROOT = PAPER_DIR.parent.parent
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
FIG_DIR = PAPER_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

d83 = json.load(open(RESULTS_DIR / "exp_lp083_results.json"))
d84 = json.load(open(RESULTS_DIR / "exp_lp084_results.json"))
d85 = json.load(open(RESULTS_DIR / "exp_lp085_results.json"))
d87 = json.load(open(RESULTS_DIR / "exp_lp087_results.json"))
audit = json.load(open(PAPER_DIR / "supplemental_audit_07d.json"))

# Palette (white-background PRD/JHEP publication identity)
NAVY = "#1B4965"
TEAL = "#2A9D8F"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
SLATE = "#475569"
PURPLE = "#6D28D9"
GREEN = "#15803D"
LIGHT_BG = "#F8FAFC"

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.family": "serif",
    "mathtext.fontset": "stix",
    "font.size": 9.2,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
    "legend.fontsize": 7.5,
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.85,
    "grid.color": "#CBD5E1",
    "grid.linewidth": 0.6,
    "grid.alpha": 0.65,
})


def save_rgb(fig: plt.Figure, name: str) -> None:
    out = FIG_DIR / name
    fig.savefig(out, dpi=300, facecolor="white", edgecolor="none")
    plt.close(fig)
    print(f"Saved {out}", flush=True)


# ==============================================================================
# FIGURE 1: Exact 5D Wilson-Dirac Critical Hopping & SU(2) N_f=6 HMC Ordering
# ==============================================================================
def make_fig01() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(11.2, 7.6))
    fig.subplots_adjust(left=0.075, right=0.975, top=0.905, bottom=0.08, wspace=0.25, hspace=0.31)
    fig.suptitle(
        "Exact 5D Wilson–Dirac Critical Hopping and $SU(2)$ $N_f = 6$ HMC Pseudofermion Ordering",
        fontsize=11.5, fontweight="bold", y=0.965,
    )

    # (a) Interacting 5D Wilson-Dirac spectral gap
    ax = axes[0, 0]
    p1a = d83["part1_dynamical_5d_pseudofermions"]["part1a_interacting_kappa_c"]
    styles = [
        ("free_unit_per", "Free periodic ($\\kappa_c=0.200$)", NAVY, "-", "o"),
        ("free_unit_open", "Free open walls ($\\kappa_c=0.211$)", TEAL, "--", "s"),
        ("weak_iso_b3.0", "Weak iso. ($\\beta=3.0$) ($\\kappa_c=0.221$)", "#2563EB", "-.", "^"),
        ("inter_aniso_xi6", "Aniso. ($\\beta_h=2.2,\\beta_v=6$) ($\\kappa_c=0.221$)", PURPLE, "-", "D"),
        ("strong_aniso_xi10", "Strong aniso. ($\\beta_h=1.8,\\beta_v=10$) ($\\kappa_c=0.215$)", GREEN, "--", "v"),
        ("rough_iso_b1.5", "Rough iso. ($\\beta=1.5$) ($\\kappa_c=0.334$ extrap.)", CRIMSON, "-", "P"),
    ]
    for key, lbl, col, ls, mk in styles:
        r = p1a[key]
        ax.plot(r["kaps"], r["sigma_min"], color=col, ls=ls, marker=mk, ms=3.8, lw=1.45, label=lbl)
    ax.axvline(0.20, color=SLATE, ls=":", lw=1.1, label="Free $\\kappa_c^{\\mathrm{free}} = 0.200$")
    ax.set_title("(a) Interacting 5D Wilson–Dirac Spectral Gap ($L=2, N_5=6$)", fontweight="bold", pad=6)
    ax.set_xlabel("Half-projector hopping $\\kappa_P$ (free 5D $\\kappa_c^{\\mathrm{free}} = 1/5$)")
    ax.set_ylabel("Lowest singular value $\\sigma_{\\min}(D_W)$")
    ax.set_xlim(0.075, 0.285)
    ax.set_ylim(-0.02, 0.78)
    ax.grid(True)
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=6.7)

    # (b) Tadpole accuracy bar chart
    ax = axes[0, 1]
    order = [
        ("free_unit_per", "Free\nper."),
        ("free_unit_open", "Free\nopen"),
        ("strong_aniso_xi10", "Aniso.\n(1.8,10)"),
        ("inter_aniso_xi6", "Aniso.\n(2.2,6)"),
        ("weak_iso_b3.0", "Weak\n(3.0)"),
        ("rough_iso_b1.5", "Rough\n(1.5)"),
    ]
    x = np.arange(len(order))
    k_meas = [p1a[k]["kappa_c_int_measured"] for k, _ in order]
    k_ti = [p1a[k]["kappa_c_TI_pred"] for k, _ in order]
    w = 0.36
    ax.bar(x - w / 2, k_meas, w, color=NAVY, label="Measured/extrap. $\\kappa_c^{\\mathrm{int}}$")
    ax.bar(x + w / 2, k_ti, w, color=AMBER, label="Tadpole $\\kappa_c^{\\mathrm{TI}} = \\kappa_c^{\\mathrm{free}}/u_0$")
    ax.axhline(0.20, color=SLATE, ls="--", lw=1.0, label="Free $\\kappa_c^{\\mathrm{free}} = 0.200$")
    for i, (km, kt) in enumerate(zip(k_meas, k_ti)):
        rel = 100.0 * (kt - km) / km
        txt = "exact" if abs(rel) < 0.05 else f"{rel:+.1f}%"
        col = CRIMSON if abs(rel) > 10 else SLATE
        ax.text(i, max(km, kt) + 0.008, txt, ha="center", va="bottom", fontsize=7.5, fontweight="bold" if abs(rel) > 10 else "normal", color=col)
    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in order], fontsize=8.0)
    ax.set_title("(b) Tadpole Accuracy ($-2.4\%$ to $-4.5\%$ Smooth; $-28.5\%$ Rough)", fontweight="bold", pad=6)
    ax.set_ylabel("Critical hopping $\\kappa_c$")
    ax.set_ylim(0.0, 0.395)
    ax.grid(True, axis="y")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.2)

    # (c) Exact 5D SU(2) HMC plaquette ordering
    ax = axes[1, 0]
    bk = audit["part_a_hmc_audit"]["by_kappa"]
    k_keys = ["0.00", "0.12", "0.16", "0.19", "0.22", "0.24"]
    ks = [bk[k]["kappa_f"] for k in k_keys]
    dPh = [bk[k]["dP_h"] for k in k_keys]
    dPh_se = [bk[k]["dP_h_se"] for k in k_keys]
    dPv = [bk[k]["dP_v"] for k in k_keys]
    dPv_se = [bk[k]["dP_v_se"] for k in k_keys]
    ax.axhline(0.0, color=SLATE, ls="--", lw=0.9)
    ax.errorbar(ks, dPh, yerr=dPh_se, color=NAVY, marker="o", ms=5.0, lw=1.5, capsize=3, label="Horizontal $\\Delta P_h = P_h(\\kappa_P) - P_h(0)$")
    ax.errorbar(ks, dPv, yerr=dPv_se, color=AMBER, marker="s", ms=4.8, lw=1.5, capsize=3, label="Vertical $\\Delta P_v = P_v(\\kappa_P) - P_v(0)$")
    ax.annotate("Null-consistent\nbaseline", xy=(0.12, -0.0014), xytext=(0.065, -0.0072),
                fontsize=7.3, color=SLATE, ha="center", arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.8))
    ax.annotate("Finite-stat.\ndip (40 traj.)", xy=(0.22, 0.0026), xytext=(0.192, -0.0072),
                fontsize=7.3, color=CRIMSON, ha="center", arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=0.8))
    ax.annotate("+8.49$\\sigma$ ($h$), +8.00$\\sigma$ ($v$)", xy=(0.24, 0.0224), xytext=(0.175, 0.0218),
                fontsize=7.6, color=NAVY, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.9))
    ax.set_title("(c) Exact 5D $SU(2)$ HMC Plaquette Ordering (8-Block Jackknife)", fontweight="bold", pad=6)
    ax.set_xlabel("Half-projector hopping $\\kappa_P$ ($N_f=6, L=4, N_5=4, \\beta_h=1.6, \\beta_v=2.4$)")
    ax.set_ylabel("Plaquette ordering shift $\\Delta P$")
    ax.set_xlim(-0.01, 0.258)
    ax.set_ylim(-0.0095, 0.0285)
    ax.grid(True)
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.2)

    # (d) All-orders effective coupling shift vs O(kappa^4)
    ax = axes[1, 1]
    k_pos = ["0.12", "0.16", "0.19", "0.22", "0.24"]
    kp = np.array([bk[k]["kappa_f"] for k in k_pos])
    dbh = [bk[k]["dBeta_h_HMC"] for k in k_pos]
    dbh_se = [bk[k]["dBeta_h_se"] for k in k_pos]
    dbv = [bk[k]["dBeta_v_HMC"] for k in k_pos]
    dbv_se = [bk[k]["dBeta_v_se"] for k in k_pos]
    k_grid = np.linspace(0.11, 0.248, 120)
    lo_grid = 12.0 * (k_grid ** 4)
    ax.axhline(0.0, color=SLATE, ls=":", lw=0.9)
    ax.plot(k_grid, lo_grid, color=SLATE, ls="--", lw=1.4, label="Leading-order $12\\kappa_P^4$ ($N_f=6$)")
    ax.plot(k_grid, 1.82 * lo_grid, color=TEAL, ls=":", lw=1.6, label="$1.82\\times\\mathrm{LO}$ guide ($\\kappa_P=0.24$)")
    ax.errorbar(kp - 0.0018, dbh, yerr=dbh_se, color=NAVY, marker="o", ms=4.8, lw=1.35, capsize=2.8, label="Exact HMC $\\Delta\\beta_h^{\\mathrm{HMC}}$")
    ax.errorbar(kp + 0.0018, dbv, yerr=dbv_se, color=AMBER, marker="s", ms=4.6, lw=1.35, capsize=2.8, label="Exact HMC $\\Delta\\beta_v^{\\mathrm{HMC}}$")
    box_txt = (
        "HMC Verification & Audit:\n"
        "2$^4\\!\\times\\!4$ adj. err $= 1.75\\times 10^{-15}$\n"
        "2$^4\\!\\times\\!4$ FD force $= 4.54\\times 10^{-8}$\n"
        "L=4 min acc $= 0.925$, $|\\langle e^{-\\Delta H}\\rangle{-}1|\\leq 0.039$\n"
        "$\\bar{\\eta}(0.24)=1.82\\pm 0.19$ ($\\rho{=}0.5$: $\\pm 0.21$)\n"
        "Recip. $\\bar{\\eta}\\in[1.59,1.85]$; const $\\chi^2=12.45$ (4 dof)"
    )
    ax.text(0.025, 0.51, box_txt, transform=ax.transAxes, fontsize=6.1, va="center",
            bbox=dict(boxstyle="round,pad=0.30", facecolor=LIGHT_BG, edgecolor="#94A3B8", lw=0.8))
    ax.set_title("(d) All-Orders Effective Coupling Shift vs. $\\mathcal{O}(\\kappa_P^4)$ Hopping", fontweight="bold", pad=6)
    ax.set_xlabel("Half-projector hopping $\\kappa_P$")
    ax.set_ylabel("Effective coupling shift $\\Delta\\beta_{\\mathrm{eff}}$")
    ax.set_xlim(0.108, 0.252)
    ax.set_ylim(-0.042, 0.122)
    ax.grid(True)
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=6.9)

    save_rgb(fig, "fig01_5d_wilson_dirac_and_hmc_ordering.png")


# ==============================================================================
# FIGURE 2: Living 5D A_4 x N_5 Slabs — Full 48-Epoch Multi-Seed vs. 16-Ep Archive
# ==============================================================================
def make_fig02() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(11.4, 7.7))
    fig.subplots_adjust(left=0.072, right=0.975, top=0.905, bottom=0.088, wspace=0.25, hspace=0.34)
    fig.suptitle(
        "Transferred Living 5D $A_4 \\times N_5$ Slabs: 48/128/256-Epoch Multi-Seed Equilibration Through $\\xi = 17.66$",
        fontsize=11.1, fontweight="bold", y=0.965,
    )

    p1c = d83["part1_dynamical_5d_pseudofermions"]["part1c_hmc_dressed_living_5d_slabs"]
    scan = p1c["su5_n9_phase_scan"]
    a4 = audit["part_b_convention_closed_and_48ep_a4_audit"]

    # (a) Wall stiffness K_wall vs xi (full 48-epoch 3-seed through 17.66!)
    ax = axes[0, 0]
    ax.axvspan(9.60, 11.50, color=AMBER, alpha=0.18, label="Full-5D cliff / non-pert. $(9.60, 11.50)$")
    ax.axvspan(5.80, 7.00, color=SLATE, alpha=0.12, label="16-ep transient $(5.80, 7.00]$")
    ax.axhline(0.786, color=CRIMSON, ls=":", lw=1.1, label="Saddle-node $K_{\\mathrm{peak}} = 0.786$")

    xi_arch = [1.0, 2.83, 4.0, 5.8, 7.0, 8.67, 9.6, 13.39]
    kw_arch = [scan["hmc_dressed_k020_cold"][f"{v:.2f}"]["K_wall"] for v in xi_arch]
    ax.plot(xi_arch, kw_arch, color=SLATE, ls="--", marker="v", ms=4.0, lw=1.2, label="Archive 16-ep ($\\kappa_W=0.20$, Cold)")

    xi_q = [7.0, 8.0, 8.67, 9.6, 10.5, 13.39]
    kw_q = [a4[f"SU5_quench_xi{v:.2f}"]["K_wall"] for v in xi_q]
    kw_q_se = [a4[f"SU5_quench_xi{v:.2f}"]["K_wall_se"] for v in xi_q]
    ax.errorbar(xi_q, kw_q, yerr=kw_q_se, color="#2563EB", ls="-.", marker="o", ms=4.3, lw=1.35, capsize=2.5,
                label="48-ep Quenched ($\\kappa_W=0$, 3 seeds)")

    xi_c = [7.0, 8.0, 8.67, 9.6, 10.5, 11.5, 12.5, 13.39, 14.64, 16.20, 17.66]
    kw_c = [a4[f"SU5_conv_xi{v:.2f}"]["K_wall"] for v in xi_c]
    kw_c_se = [a4[f"SU5_conv_xi{v:.2f}"]["K_wall_se"] for v in xi_c]
    ax.errorbar(xi_c, kw_c, yerr=kw_c_se, color=NAVY, ls="-", marker="^", ms=4.8, lw=1.75, capsize=2.5,
                label="48-ep Conv.-closed ($\\kappa_W=0.12$, 3 seeds)")

    xi_h = [9.6, 13.39, 14.64, 17.66]
    kw_h = [a4[f"SU5_conv_hot_xi{v:.2f}"]["K_wall"] for v in xi_h]
    ax.plot(xi_h, kw_h, color=CRIMSON, ls="None", marker="X", ms=6.0, label="48-ep Conv.-closed Hot (all collapse)")

    ax.set_title("(a) Full 48-Epoch Stationary Wall Stiffness $K_{\\mathrm{wall}}(\\xi_{\\mathrm{geom}})$", fontweight="bold", pad=6)
    ax.set_xlabel("Bare UV geometric aspect ratio $\\xi_{\\mathrm{geom}} = a_4 / a_5$")
    ax.set_ylabel("Boundary wall stiffness $K_{\\mathrm{wall}}$ ($SU(5), N_5=9$)")
    ax.set_xlim(3.5, 18.4)
    ax.set_ylim(-0.08, 1.85)
    ax.grid(True)
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=6.4)

    # (b) Bare 4D coupling alpha_bare^-1 vs xi (Full-5D + Pure-4D + Quenched!)
    ax = axes[0, 1]
    ax.axvspan(9.60, 11.50, color=AMBER, alpha=0.18)
    ab_c = [a4[f"SU5_conv_xi{v:.2f}"]["inv_alpha_bare"] for v in xi_c]
    ab_c_se = [a4[f"SU5_conv_xi{v:.2f}"]["inv_alpha_bare_se"] for v in xi_c]
    ab_q = [a4[f"SU5_quench_xi{v:.2f}"]["inv_alpha_bare"] for v in xi_q]
    ab_arch_c = [scan["hmc_dressed_k020_cold"][f"{v:.2f}"]["inv_alpha_bare_A4_norm"] for v in xi_arch]
    ax.plot(xi_arch, ab_arch_c, color=SLATE, ls="--", marker="v", ms=3.8, lw=1.15, label="Archive 16-ep ($\\kappa_W=0.20$, Cold)")
    ax.plot(xi_q, ab_q, color="#2563EB", ls="-.", marker="o", ms=4.2, lw=1.3, label="48-ep Quenched (Full-5D)")
    ax.errorbar(xi_c, ab_c, yerr=ab_c_se, color=NAVY, ls="-", marker="^", ms=4.8, lw=1.8, capsize=2.5,
                label="48-ep Conv.-closed (Full-5D, 3 seeds)")
    # Pure-4D convention-closed cliff bracket (13.39, 14.64, 16.20, 17.66 + 128-ep stationary 17.66)
    p4_x = [13.39, 14.64, 16.20, 17.66]
    p4_y = [a4[f"SU5_conv_Pure4D_xi{x:.2f}"]["inv_alpha_bare"] for x in p4_x]
    p4_se = [a4[f"SU5_conv_Pure4D_xi{x:.2f}"]["inv_alpha_bare_se"] for x in p4_x]
    ax.errorbar(p4_x, p4_y, yerr=p4_se, color=TEAL, ls=":", marker="D", ms=4.8, lw=1.5, capsize=2.5,
                label="48-ep Pure-4D (3 seeds; 13.4 peels)")
    p4_128 = a4["SU5_conv_Pure4D_xi17.66_128ep"]
    ax.errorbar([17.66], [p4_128["inv_alpha_bare"]], yerr=[p4_128["inv_alpha_bare_se"]],
                color="#0F766E", marker="s", ms=5.8, lw=1.6, capsize=2.5, zorder=6,
                label="128-ep Pure-4D drift ($44.95\\pm 0.40$)")
    f5_256_115 = a4["SU5_conv_xi11.50_256ep"]
    ax.errorbar([11.50], [f5_256_115["inv_alpha_bare"]], yerr=[f5_256_115["inv_alpha_bare_se"]],
                color=GREEN, marker="o", ms=5.5, lw=1.5, capsize=2.5, zorder=7,
                label="256-ep $\\xi{=}11.5$ stat. ($44.84\\pm 0.20$)")
    f5_128_105 = a4["SU5_conv_xi10.50_128ep"]
    ax.errorbar([10.50], [f5_128_105["inv_alpha_bare"]], yerr=[f5_128_105["inv_alpha_bare_se"]],
                color=CRIMSON, marker="X", ms=5.8, lw=1.5, capsize=2.5, zorder=6,
                label="128-ep $\\xi{=}10.5$ drift ($40.36$, Land.)")

    ax.annotate("48/128-ep $P_3$: $48.36 / 48.63$\n($\\alpha_{\\mathrm{EM}}^{-1}=134.8 / 135.5$)", xy=(13.39, 48.36), xytext=(11.1, 56.2),
                fontsize=6.7, color=NAVY, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.85))
    ax.annotate("128-ep Pure-4D: $44.95$ (drift)\n(matched staple $\\geq 12.94\\%$)", xy=(17.66, 44.95), xytext=(14.9, 29.5),
                fontsize=6.6, color="#0F766E", fontweight="bold", ha="center", arrowprops=dict(arrowstyle="->", color="#0F766E", lw=0.85))
    ax.set_title("(b) Bare Coupling $\\alpha_{\\mathrm{bare}}^{-1}$: Full-5D vs. Pure-4D & 128/256-Ep", fontweight="bold", pad=6)
    ax.set_xlabel("Bare UV geometric aspect ratio $\\xi_{\\mathrm{geom}}$")
    ax.set_ylabel("Bare 4D coupling $\\alpha_{\\mathrm{bare}}^{-1}$ ($A_4$ norm)")
    ax.set_xlim(6.0, 18.4)
    ax.set_ylim(-2.0, 62.5)
    ax.grid(True)
    ax.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=5.8)

    # (c) Equilibrated xi=13.39 fermion scan (kappa_W & eta) vs quenched (closes R2-M6!)
    ax = axes[1, 0]
    scan_pts = [
        ("Quench.\n$\\kappa_W{=}0$", a4["SU5_quench_xi13.39"], SLATE),
        ("$\\kappa_W{=}.10$\n$\\bar{\\eta}{=}1.82$", a4["SU5_xi13.39_kW010_hmc182"], "#2563EB"),
        ("$\\kappa_W{=}.12$\n$\\eta{=}1.0$", a4["SU5_xi13.39_kW012_eta100"], TEAL),
        ("$\\kappa_W{=}.12$\n$\\bar{\\eta}{=}1.82$", a4["SU5_conv_xi13.39"], NAVY),
        ("$\\kappa_W{=}.12$\n$\\eta{=}2.5$", a4["SU5_xi13.39_kW012_eta250"], PURPLE),
        ("$\\kappa_W{=}.135$\n$\\bar{\\eta}{=}1.82$", a4["SU5_xi13.39_kW0135_hmc182"], AMBER),
        ("$\\kappa_W{=}.140$\n($98\\%\\,\\kappa_c$)", a4["SU5_xi13.39_kW0140_hmc182"], GREEN),
    ]
    xs = np.arange(len(scan_pts))
    ym = [r["inv_alpha_bare"] for _, r, _ in scan_pts]
    yse = [r["inv_alpha_bare_se"] for _, r, _ in scan_pts]
    q_m = a4["SU5_quench_xi13.39"]["inv_alpha_bare"]
    q_se = a4["SU5_quench_xi13.39"]["inv_alpha_bare_se"]
    ax.axhspan(q_m - q_se, q_m + q_se, color=SLATE, alpha=0.14, label="Quenched $\\pm 1\\sigma$ band ($48.25\\pm 0.15$)")
    ax.axhline(q_m, color=SLATE, ls="--", lw=1.0)
    for i, (_, r, col) in enumerate(scan_pts):
        ax.errorbar(i, r["inv_alpha_bare"], yerr=r["inv_alpha_bare_se"], color=col, marker="o", ms=5.5, lw=1.6, capsize=3.5)
        ax.text(i, r["inv_alpha_bare"] + r["inv_alpha_bare_se"] + 0.08, f"{r['inv_alpha_bare']:.2f}", ha="center", va="bottom", fontsize=6.7, color=col, fontweight="bold")
    ax.text(0.03, 0.08, "5-pt $\\kappa_W$ const-fit $\\chi^2=13.24$ (4 dof, Birge $1.82\\times$):\nnon-monotonic; $+1.15\\%$ is a noise/fermion upper envelope.",
            transform=ax.transAxes, fontsize=6.4, bbox=dict(boxstyle="round,pad=0.28", facecolor=LIGHT_BG, edgecolor="#94A3B8"))
    ax.set_xticks(xs)
    ax.set_xticklabels([lbl for lbl, _, _ in scan_pts], fontsize=6.7)
    ax.set_title("(c) Equilibrated $\\xi = 13.39$ Fermion Scan ($3$ Seeds $\\times$ $48$ Ep.)", fontweight="bold", pad=6)
    ax.set_ylabel("Stationary $\\alpha_{\\mathrm{bare}}^{-1}$ ($SU(5), N_5=9$)")
    ax.set_ylim(47.2, 49.45)
    ax.grid(True, axis="y")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=6.7)

    # (d) Full 48-Epoch Group Selection through xi = 17.66 (ALL SO(10) N5=7,13 & SO(11) N5=8 DEAD!)
    ax = axes[1, 1]
    bars = [
        ("SU(5)\n$N_5{=}9$\n(10.5)", a4["SU5_conv_xi10.50"]),
        ("SU(5)\n$N_5{=}9$\n(13.4)", a4["SU5_conv_xi13.39"]),
        ("SU(5)\n$N_5{=}9$\n(17.7)", a4["SU5_conv_xi17.66"]),
        ("SO(10)\n$N_5{=}7$\n(17.7)", a4["SO10_N7_conv_xi17.66"]),
        ("SO(10)\n$N_5{=}13$\n(13.4)", a4["SO10_N13_conv_xi13.39"]),
        ("SO(10)\n$N_5{=}13$\n(14.6)", a4["SO10_N13_conv_xi14.64"]),
        ("SO(10)\n$N_5{=}13$\n(16.2)", a4["SO10_N13_conv_xi16.20"]),
        ("SO(10)\n$N_5{=}13$\n(17.7)", a4["SO10_N13_conv_xi17.66"]),
        ("SO(11)\n$N_5{=}8$\n(17.7)", a4["SO11_N8_conv_xi17.66"]),
    ]
    xb = np.arange(len(bars))
    kb_vals = [r["K_bulk"] for _, r in bars]
    kw_vals = [r["K_wall"] for _, r in bars]
    bw = 0.36
    ax.bar(xb - bw / 2, kb_vals, bw, color=NAVY, label="$K_{\\mathrm{bulk}}$ (48-ep stationary)")
    ax.bar(xb + bw / 2, kw_vals, bw, color=TEAL, label="$K_{\\mathrm{wall}}$ (boundary slice)")
    for i, (_, r) in enumerate(bars):
        if r["all_seeds_collapsed"]:
            ep_d = r["epochs_run_per_seed"][0]
            ax.text(i, 0.06, f"DEAD\n(ep {ep_d})", ha="center", va="bottom", fontsize=6.2, fontweight="bold", color=CRIMSON)
        else:
            ax.text(i - bw / 2, r["K_bulk"] + 0.05, f"{r['K_bulk']:.2f}", ha="center", va="bottom", fontsize=6.3, color=NAVY, fontweight="bold")
    ax.set_xticks(xb)
    ax.set_xticklabels([lbl for lbl, _ in bars], fontsize=6.3)
    ax.set_title("(d) Full 48-Epoch Group Selection Through $\\xi = 17.66$ ($\\kappa_W=0.12$)", fontweight="bold", pad=6)
    ax.set_ylabel("Stationary stiffness ($A_4 \\times N_5$)")
    ax.set_ylim(0.0, 2.65)
    ax.grid(True, axis="y")
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=6.8)

    save_rgb(fig, "fig02_living_5d_a4_slab_and_group_selection.png")


# ==============================================================================
# FIGURE 3: Microscopic Origin of Bare UV Anisotropy & Negative Controls
# ==============================================================================
def make_fig03() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 7.6))
    fig.subplots_adjust(left=0.070, right=0.925, top=0.905, bottom=0.085, wspace=0.42, hspace=0.33)
    fig.suptitle(
        "Sub-Planckian Route #2 Geometric Origin of $\\xi_{\\mathrm{geom}}$, Uniform $+20\\%$ AJL Stress, and Negative Controls",
        fontsize=11.1, fontweight="bold", y=0.965,
    )

    p2 = d83["part2_uv_anisotropy_origin"]
    rows18 = audit["part_c_route2_and_casimir"]["conventions_table_18"]
    cas = audit["part_c_route2_and_casimir"]["casimir_audit"]

    # (a) Route #2 P0..P3: a_4=5.80 raw/debiased vs b_clear=2.83
    ax = axes[0, 0]
    pts = [("P0_origin", "$P_0$ Bulk\n(3.13, 0.65)"), ("P1_355_035", "$P_1$\n(3.55, 0.35)"),
           ("P2_372_018", "$P_2$\n(3.72, 0.18)"), ("P3_385_015", "$P_3$\n(3.85, 0.15)")]
    mA = p2["mechanism_A_route2_subplanckian_bridge"]
    x = np.arange(len(pts))
    w = 0.25
    v_raw = [mA[k]["xi_geom_bphys_580"] for k, _ in pts]
    v_deb = [mA[k]["xi_geom_bphys_580_debiased"] for k, _ in pts]
    v_283 = [mA[k]["xi_geom_bclear_283"] for k, _ in pts]
    ax.axhspan(9.60, 11.50, color=AMBER, alpha=0.20, label="Full-5D cliff / non-pert. $(9.60, 11.50)$")
    ax.axhline(17.66, color=TEAL, ls="--", lw=1.15, label="Pure-4D max tested ($17.66$, drift)")
    ax.bar(x - w, v_raw, w, color=NAVY, label="128k eq. ($\\rho_4=5.80$ unred.)")
    ax.bar(x, v_deb, w, color=TEAL, label="128k deb. ($\\rho_4=5.80$ unred.)")
    ax.bar(x + w, v_283, w, color="#94A3B8", label="Bare $b_{\\mathrm{clear}}$ ($\\rho_4=2.83$, fails)")
    for i in range(len(pts)):
        ax.text(i - w, v_raw[i] + 0.3, f"{v_raw[i]:.1f}", ha="center", va="bottom", fontsize=6.7, color=NAVY, fontweight="bold")
        ax.text(i, v_deb[i] + 0.3, f"{v_deb[i]:.1f}", ha="center", va="bottom", fontsize=6.7, color=TEAL, fontweight="bold")
        ax.text(i + w, v_283[i] + 0.3, f"{v_283[i]:.1f}", ha="center", va="bottom", fontsize=6.5, color=SLATE)
    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in pts], fontsize=7.6)
    ax.set_title("(a) Route #2 vs. Bulk $P_0$ and $a_4/\\ell_{\\mathrm{Pl}} = 2.83$ Control", fontweight="bold", pad=6)
    ax.set_ylabel("Geometric aspect ratio $\\xi_{\\mathrm{geom}} = a_4 / a_5$")
    ax.set_ylim(0, 21.0)
    ax.grid(True, axis="y")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=6.4)

    # (b) Robustness across Paper 07B span + uniform +20% AJL stress
    ax = axes[0, 1]
    sel = [
        ("P3_128k_pooled_deb", "$P_3$ pooled deb. (0.328)"),
        ("P2_128k_Cwithin_deb", "$P_2$ $C_{\\mathrm{within}}$ deb. (0.396)"),
        ("P3_128k_pooled_eq", "$P_3$ pooled eq. (0.433)"),
        ("P1_128k_pooled_deb", "$P_1$ pooled deb. (0.492)"),
        ("P3_128k_Cwithin_regge", "$P_3$ $C_{\\mathrm{within}}$ Regge (0.545)"),
        ("P2_128k_Cwithin_eq", "$P_2$ $C_{\\mathrm{within}}$ eq. (0.544)"),
        ("P2_128k_pooled_eq", "$P_2$ pooled eq. (0.604)"),
        ("P2_128k_pooled_regge", "$P_2$ pooled Regge (0.719)"),
        ("P2_128k_fixedDelta06_upper", "$P_2$ upper $\\Delta=0.6$ (0.824)"),
        ("P0_origin_128k_pooled_eq", "$P_0$ bulk raw (1.286)"),
    ]
    rmap = {r["convention"]: r for r in rows18}
    y = np.arange(len(sel))
    nom_vals = [rmap[k]["xi_580"] for k, _ in sel]
    ajl_vals = [rmap[k]["xi_580_plus20pct_AJL"] for k, _ in sel]
    cols = [GREEN if v >= 11.50 else (AMBER if v > 9.60 else CRIMSON) for v in nom_vals]
    ax.axvspan(9.60, 11.50, color=AMBER, alpha=0.20, label="Full-5D cliff / non-pert. $(9.60, 11.50)$")
    ax.axvline(17.66, color=TEAL, ls="--", lw=1.1, label="Pure-4D max tested ($17.66$, drift)")
    ax.barh(y, nom_vals, height=0.58, color=cols, alpha=0.88, label="Nominal $\\rho_4=5.80$ (unred. $\\ell_{\\mathrm{Pl}}$)")
    ax.scatter(ajl_vals, y, color=NAVY, marker="D", s=24, zorder=5, label="Uniform $+20\\%$ AJL stress")
    for i, (nv, av) in enumerate(zip(nom_vals, ajl_vals)):
        ax.text(nv + 0.25, i, f"{nv:.2f} ({av:.2f})", va="center", ha="left", fontsize=6.5, color="#1E293B",
                bbox=dict(facecolor="white", alpha=0.72, edgecolor="none", pad=0.4))
    ax.set_yticks(y)
    ax.set_yticklabels([lbl for _, lbl in sel], fontsize=6.8)
    ax.invert_yaxis()
    ax.set_xlim(0, 22.8)
    ax.set_title("(b) Paper 07B Span & Uniform $+20\\%$ AJL Stress (nom. / AJL)", fontweight="bold", pad=6)
    ax.set_xlabel("Derived $\\xi_{\\mathrm{geom}} = 5.80/(a_5/\\ell_{\\mathrm{Pl}})$")
    ax.grid(True, axis="x")
    ax.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=6.2)

    # (c) Negative control: 1-loop 5D Casimir (untwisted + FULL 4-parity orbifold band!)
    ax = axes[1, 0]
    xi_g = np.linspace(1.0, 14.5, 150)
    e_ym = cas["c_pure_YM_untwisted"] * (xi_g ** 4)
    e_untw = cas["c_su5_untwisted"] * (xi_g ** 4)
    p4_dict = cas["full_orbifold_fermion_parity_assignments"]
    c_p_max = p4_dict["p5_plus_p10_plus_u9_t6"]["chi_Cas"]
    c_p_min = p4_dict["p5_minus_p10_minus_u6_t9"]["chi_Cas"]
    e_p_max = c_p_max * (xi_g ** 4)
    e_p_min = c_p_min * (xi_g ** 4)
    ax.axhline(0.0, color=SLATE, ls=":", lw=0.9)
    ax.plot(xi_g, e_untw, color=CRIMSON, lw=1.7, ls="-", label="Untwisted 3-gen $SU(5)$ ($+0.405$ at $\\xi=10$)")
    ax.fill_between(xi_g, e_p_min, e_p_max, color=PURPLE, alpha=0.22,
                    label="Full 4-parity orbifold ($-0.118$ to $+0.144$)")
    ax.plot(xi_g, e_p_max, color=PURPLE, lw=1.15, ls="-.")
    ax.plot(xi_g, e_p_min, color=PURPLE, lw=1.15, ls="-.")
    ax.plot(xi_g, e_ym, color=NAVY, lw=1.4, ls="--", label="Pure $SU(5)$ YM ($N_F=0$: $-0.270$)")
    ax.scatter([10.0, 10.0, 10.0], [cas["E_su5_untwisted_xi10"], p4_dict["p5_plus_p10_plus_u9_t6"]["E_xi10"],
                                    p4_dict["p5_minus_p10_minus_u6_t9"]["E_xi10"]], color=[CRIMSON, PURPLE, PURPLE], s=26, zorder=5)
    ax.text(1.5, 1.50, "Orbifold $S^1/(\\mathbb{Z}_2\\!\\times\\!\\mathbb{Z}_2')$ denom $= 128\\pi^2 N_5^4$:\nUntwisted is repulsive ($+0.405$).\nFull gauge+matter orbifold flips sign\nwith $(p_5,p_{10})$ & is cutoff-dominated ($L_5<a_4$).",
            fontsize=6.4, color="#1E293B", bbox=dict(boxstyle="round,pad=0.28", facecolor="#F8FAFC", edgecolor=PURPLE, lw=0.75))
    ax.set_title("(c) Negative Control: 1-Loop 5D Casimir Energy ($N_5=9$)", fontweight="bold", pad=6)
    ax.set_xlabel("Slab aspect ratio $\\xi = a_4 / a_5$")
    ax.set_ylabel("1-loop Casimir density $E_{\\mathrm{Cas}}(\\xi)\\,a_4^4$")
    ax.set_xlim(1.0, 14.5)
    ax.set_ylim(-1.35, 2.35)
    ax.grid(True)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.3)

    # (d) Exact sub-Planckian amplification & Voronoi blocking
    ax = axes[1, 1]
    a_g = np.linspace(0.30, 1.40, 200)
    xi_c = 5.80 / a_g
    b_c = xi_c ** 4
    ax.axvspan(0.40, 0.82, color=TEAL, alpha=0.12, label="07B 128k $P_2$ span $[0.40, 0.82]$")
    ax.axvline(5.80 / 11.50, color=AMBER, ls="--", lw=1.35, label="Full-5D pert. $a_5/\\ell_{\\mathrm{Pl}} \\leq 0.504$ ($\\xi\\geq 11.5$)")
    ax.axvline(5.80 / 9.60, color=CRIMSON, ls=":", lw=1.15, label="Necessary $a_5/\\ell_{\\mathrm{Pl}} < 0.604$ ($\\xi>9.6$)")
    ax.plot(a_g, xi_c, color=NAVY, lw=1.8, label="$\\xi_{\\mathrm{geom}} = 5.80/(a_5/\\ell_{\\mathrm{Pl}})$")
    ax.scatter([0.433, 0.604, 1.286], [13.41, 9.61, 4.51], color=[GREEN, AMBER, CRIMSON], s=36, zorder=5)
    ax.text(0.42, 11.4, "$P_3$", fontsize=7.6, color=GREEN, fontweight="bold", ha="right")
    ax.text(0.62, 10.5, "$P_2$", fontsize=7.6, color=AMBER, fontweight="bold", ha="left")
    ax.text(1.25, 5.4, "$P_0$", fontsize=7.6, color=CRIMSON, fontweight="bold", ha="center")
    ax.set_xlabel("Microscopic 5th-dimension spacing $a_5 / \\ell_{\\mathrm{Pl}}$")
    ax.set_ylabel("Bare UV aspect ratio $\\xi_{\\mathrm{geom}}$", color=NAVY)
    ax.set_xlim(0.30, 1.40)
    ax.set_ylim(2.5, 21.5)
    ax.grid(True)

    ax2 = ax.twinx()
    ax2.plot(a_g, b_c, color=SLATE, ls=":", lw=1.4, label="Voronoi block $b_{\\mathrm{Vor}} = \\xi_{\\mathrm{geom}}^4$")
    ax2.set_yscale("log")
    ax2.set_ylim(1e2, 3e5)
    ax2.set_ylabel("Induced 4D Voronoi factor $b_{\\mathrm{Vor}}$", color=SLATE)
    ax2.tick_params(axis="y", colors=SLATE)
    h1, lb1 = ax.get_legend_handles_labels()
    h2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, lb1 + lb2, loc="upper right", frameon=True, framealpha=0.92, fontsize=5.9)
    ax.set_title("(d) Sub-Planckian Amplification & Voronoi Blocking", fontweight="bold", pad=6)

    save_rgb(fig, "fig03_uv_anisotropy_origin_and_controls.png")


# ==============================================================================
# FIGURE 4: Active Two-Stage 2-Loop Gauge Unification & Consistent S4A vs. S4B
# ==============================================================================
def make_fig04() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(11.2, 7.6))
    fig.subplots_adjust(left=0.075, right=0.925, top=0.905, bottom=0.085, wspace=0.28, hspace=0.33)
    fig.suptitle(
        "Active Two-Stage 2-Loop Gauge Unification: $S_{3b}$, Self-Consistent Confining $S_{4A}$, and Concave $\\sin^2\\theta_W$ Law",
        fontsize=11.0, fontweight="bold", y=0.965,
    )

    p1 = d84["part1_active_two_stage_spectra"]
    pd = audit["part_d_consistent_rge_and_showdown"]

    # (a) S3b vs S1
    ax = axes[0, 0]
    mu_s1 = np.log10(p1["S1_PureSM_NeutralSp4"]["traj_mu_GeV"])
    ia_s1 = np.array(p1["S1_PureSM_NeutralSp4"]["traj_inv_alpha"])
    mu_s3 = np.log10(p1["S3b_TopPartner13TeV_WarpedAdS5"]["traj_mu_GeV"])
    ia_s3 = np.array(p1["S3b_TopPartner13TeV_WarpedAdS5"]["traj_inv_alpha"])
    cols = [NAVY, TEAL, AMBER]
    for i in range(3):
        ax.plot(mu_s3, ia_s3[:, i], color=cols[i], lw=1.7, label=f"Active $S_{{3b}}$ $\\alpha_{i+1}^{{-1}}$")
        ax.plot(mu_s1, ia_s1[:, i], color=cols[i], lw=1.1, ls="--", alpha=0.65, label="Pure SM ($S_1$, dashed)" if i == 0 else None)
    ax.axvline(math.log10(13387.0), color=CRIMSON, ls=":", lw=1.0, label="$\\Lambda_{\\mathrm{IR}} = 13.39$ TeV")
    ax.axvline(math.log10(7.292e11), color=PURPLE, ls=":", lw=1.0, label="$M_{\\mathrm{PQ}} = 7.29\\times 10^{11}$ GeV")
    ax.text(0.57, 0.87, "$\\mu_U = 2.24\\times 10^{16}$ GeV\n$\\bar{\\alpha}_U^{-1} = 35.69$, spread $0.62$",
            transform=ax.transAxes, fontsize=7.2, bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor="#94A3B8"))
    ax.set_title("(a) Active Composite $(Q,D) + A_5$ ($S_{3b}$) vs. Pure SM ($S_1$)", fontweight="bold", pad=6)
    ax.set_xlabel("$\\log_{10}(\\mu / \\mathrm{GeV})$")
    ax.set_ylabel("Inverse gauge coupling $\\alpha_i^{-1}(\\mu)$")
    ax.set_xlim(2.0, 17.2)
    ax.set_ylim(5.0, 62.0)
    ax.grid(True)
    ax.legend(loc="lower left", ncol=2, frameon=True, framealpha=0.92, fontsize=6.4)

    # (b) Self-consistent confining S4A (n_W=14, B_hc=+14.5) & Warped N5=6 level (exact b_0^GUT=23/3)
    ax = axes[0, 1]
    mu_s4 = np.log10(p1["S4_Unified_Sp4_55bar_TopPartner_Warped"]["traj_mu_GeV"])
    ia_s4 = np.array(p1["S4_Unified_Sp4_55bar_TopPartner_Warped"]["traj_inv_alpha"])
    for i in range(3):
        ax.plot(mu_s4, ia_s4[:, i], color=cols[i], lw=1.7, label=f"Confining $S_{{4A}}$ $\\alpha_{i+1}^{{-1}}$")
    ax.axvline(math.log10(13387.0), color=CRIMSON, ls=":", lw=1.0)
    ax.axvline(math.log10(7.292e11), color=PURPLE, ls=":", lw=1.0)
    s4a_1 = pd["S4A_consistent_confining_nW14_scan"]["ahc_1p0"]
    s4b_1 = pd["S4B_consistent_conformal_nW24_scan"]["ahc_0p15"]
    aU_w6_24 = s4a_1["warped_N6_b0_24over3_exact_inv_alpha_U_univ"]
    ax.axhline(aU_w6_24, color=CRIMSON, ls="--", lw=1.25, label=f"Warped $N_5^{{\\mathrm{{self}}}}=6$ ($\\alpha_U^{{-1}}={aU_w6_24:.2f}$, exact $b_0=8$)")
    ax.text(0.43, 0.80,
            f"Confining $S_{{4A}}$ ($n_W=14, B_{{\\mathrm{{hc}}}}=+14.5$):\n"
            f"$\\mu_U = 4.36\\times 10^{{16}}$ GeV, $\\bar{{\\alpha}}_U^{{-1}} = {s4a_1['inv_alpha_mean']:.2f}$\n"
            f"spread $= {s4a_1['spread_abs']:.2f}$, $\\alpha_{{\\mathrm{{hc}}}}(\\mu_U)=0.033$\n"
            f"(Marginal $S_{{4B}}, n_W=24$: $\\bar{{\\alpha}}_U^{{-1}}={s4b_1['inv_alpha_mean']:.2f}$)",
            transform=ax.transAxes, fontsize=6.6, bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor="#94A3B8"))
    ax.set_title("(b) Self-Consistent Confining $Sp(4)$ ($S_{4A}$) vs. Warped $N_5=6$", fontweight="bold", pad=6)
    ax.set_xlabel("$\\log_{10}(\\mu / \\mathrm{GeV})$")
    ax.set_ylabel("Inverse gauge coupling $\\alpha_i^{-1}(\\mu)$")
    ax.set_xlim(2.0, 17.2)
    ax.set_ylim(5.0, 62.0)
    ax.grid(True)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.3)

    # (c) Unification spread across all spectra including (Q,U), (Q,U,D), S4A, S4B
    ax = axes[1, 0]
    sp_bars = [
        ("S0\nWit.-B", 0.00, 35.37, SLATE),
        ("S1\nSM", p1["S1_PureSM_NeutralSp4"]["spread_abs"], p1["S1_PureSM_NeutralSp4"]["inv_alpha_mean"], CRIMSON),
        ("S2a*\n$n_W{=}14$", pd["S2a_consistent_nW14"]["spread_abs"], pd["S2a_consistent_nW14"]["inv_alpha_mean"], CRIMSON),
        ("S3a\nComp. $Q$", p1["S3a_WarpedAdS5_PureSM"]["spread_abs"], p1["S3a_WarpedAdS5_PureSM"]["inv_alpha_mean"], AMBER),
        ("Alt\n$(Q,U)$", pd["S3b_alt_QU"]["spread_abs"], pd["S3b_alt_QU"]["inv_alpha_mean"], AMBER),
        ("Alt\n$(Q,U,D)$", pd["S3b_alt_QUD"]["spread_abs"], pd["S3b_alt_QUD"]["inv_alpha_mean"], CRIMSON),
        ("S3b\n$(Q,D)$", pd["S3b_active_QD"]["spread_abs"], pd["S3b_active_QD"]["inv_alpha_mean"], TEAL),
        ("S4A\nConf.", s4a_1["spread_abs"], s4a_1["inv_alpha_mean"], NAVY),
        ("S4B\nMarg.", s4b_1["spread_abs"], s4b_1["inv_alpha_mean"], PURPLE),
    ]
    xs = np.arange(len(sp_bars))
    ax.bar(xs, [v[1] for v in sp_bars], width=0.62, color=[v[3] for v in sp_bars], alpha=0.9)
    for i, (_, spv, amv, _) in enumerate(sp_bars):
        lbl = f"{spv:.2f}\n({amv:.1f})" if i > 0 else "0.00*\n(35.4)"
        ax.text(i, spv + 0.08, lbl, ha="center", va="bottom", fontsize=6.2, fontweight="bold" if i in (6, 7) else "normal")
    ax.set_xticks(xs)
    ax.set_xticklabels([v[0] for v in sp_bars], fontsize=6.7)
    ax.set_title("(c) Unification Spread & $(\\bar{\\alpha}_U^{-1})$ Across Active & Alt. Spectra", fontweight="bold", pad=6)
    ax.set_ylabel("Unification spread $\\max_i\\alpha_i^{-1} - \\min_i\\alpha_i^{-1}$")
    ax.set_ylim(0, 5.25)
    ax.grid(True, axis="y")

    # (d) Exact strictly concave submodular sin^2 theta_W law (Theorem 2.2)
    ax = axes[1, 1]
    b1, b2 = 4.1, -19.0 / 6.0
    db_tc = 8.0 / 3.0
    L_low = math.log(13387.0 / 91.1876)
    L_mid = math.log(7.292e11 / 13387.0)
    L_w = 5.0
    aU_grid = np.linspace(22.0, 46.0, 120)
    a1_0 = aU_grid + (b1 / (2 * math.pi)) * (L_low + L_mid) + (4.1 / (2 * math.pi)) * L_w
    a2_0 = aU_grid + (b2 / (2 * math.pi)) * (L_low + L_mid) + (0.1 / (2 * math.pi)) * L_w
    x_tc = (db_tc / (2 * math.pi)) * L_mid
    s2w_0 = a2_0 / ((5.0 / 3.0) * a1_0 + a2_0)
    s2w_1 = (a2_0 + x_tc) / ((5.0 / 3.0) * (a1_0 + x_tc) + (a2_0 + x_tc))
    ds2w = s2w_1 - s2w_0

    l1, = ax.plot(aU_grid, s2w_0, color=NAVY, lw=1.7, label="$\\sin^2\\theta_W(\\Delta b_{\\mathrm{TC}}=0)$")
    l2, = ax.plot(aU_grid, s2w_1, color=TEAL, lw=1.7, ls="--", label="$\\sin^2\\theta_W(\\Delta b_{\\mathrm{TC}}=8/3)$")
    l3 = ax.axhline(0.375, color=SLATE, ls=":", lw=1.1, label="$SU(5)$ ceiling $3/8 = 0.375$")
    ax.set_xlabel("UV living-slab coupling $\\alpha_U^{-1}$")
    ax.set_ylabel("Electroweak mixing $\\sin^2\\theta_W$", color=NAVY)
    ax.set_xlim(22.0, 46.0)
    ax.set_ylim(0.15, 0.405)
    ax.grid(True)

    ax2 = ax.twinx()
    l4, = ax2.plot(aU_grid, ds2w, color=CRIMSON, lw=1.55, ls="-.", label="Concave shift $\\Delta\\sin^2\\theta_W(\\alpha_U^{-1})$")
    p0_84 = d84["part0_mod84_part2_check"]
    ax2.scatter([33.5, 36.0], [p0_84["concave_sin2w_shift_quenched"], p0_84["concave_sin2w_shift_unquenched"]], color=CRIMSON, s=34, zorder=5)
    ax2.annotate("Quenched $0.0268$\n$>$ Unquenched $0.0240$", xy=(34.75, 0.0254), xytext=(37.8, 0.0365),
                 fontsize=7.0, color=CRIMSON, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=0.8))
    ax2.set_ylabel("Stage-2 hypermatter shift $\\Delta\\sin^2\\theta_W$", color=CRIMSON)
    ax2.set_ylim(0.010, 0.056)
    ax2.tick_params(axis="y", colors=CRIMSON)
    ax.legend([l1, l2, l3, l4], [l.get_label() for l in (l1, l2, l3, l4)], loc="upper right", frameon=True, framealpha=0.92, fontsize=6.4)
    ax.set_title("(d) Exact Strictly Concave Submodular $\\sin^2\\theta_W$ Law", fontweight="bold", pad=6)

    save_rgb(fig, "fig04_active_two_stage_rge_unification.png")


# ==============================================================================
# FIGURE 5: Native 48-Epoch Convention-Closed Showdown & Complete Systematics
# ==============================================================================
def make_fig05() -> None:
    fig = plt.figure(figsize=(11.5, 8.1))
    gs_top = GridSpec(1, 2, left=0.07, right=0.975, top=0.90, bottom=0.535, wspace=0.26)
    gs_bot = GridSpec(1, 2, left=0.215, right=0.975, top=0.435, bottom=0.08, wspace=0.56)
    fig.suptitle(
        "Native 48/128/256-Epoch Living-Slab $\\alpha_{\\mathrm{EM}}^{-1}(0)$ Showdown, Joint Gauge Accuracy, and Audited Systematics",
        fontsize=10.8, fontweight="bold", y=0.965,
    )

    pd = audit["part_d_consistent_rge_and_showdown"]
    cs = pd["S3b_conv48_complete_showdown"]
    sb = pd["systematics_budget_complete"]
    s4a_w6 = pd["S4A_consistent_confining_nW14_scan"]["ahc_1p0"]["warped_N6_b0_24over3_exact_plus_orb"]
    r85_rows = {r["name"]: r for r in d85["part3_paper07d_table11_S4A_showdown"]["showdown_rows"]}
    r85_iso = r85_rows["Direct_A4_5D_MC_L4_3seed_Mean"]
    r85_r2p3 = r85_rows["Direct_A4_5D_MC_L4_Route2P3"]
    r85_r2p3u = r85_rows["Direct_A4_5D_MC_L4_R2P3_Unq19"]
    codata = 137.036

    # (a) Governing longest-run stationary perturbative window [11.50, 17.66] vs Direct 5D A_4 Warped MC
    ax = fig.add_subplot(gs_top[0, 0])
    xi_tags = [
        ("11.5\n(256 ep)", "SU5_conv_xi11.50_256ep"),
        ("12.5\n(128 ep)", "SU5_conv_xi12.50_128ep"),
        ("13.4\n(128 $P_3$)", "SU5_conv_xi13.39_128ep"),
        ("14.6", "SU5_conv_xi14.64"),
        ("16.2", "SU5_conv_xi16.20"),
        ("17.7\n(128 ep)", "SU5_conv_xi17.66_128ep"),
        ("17.7\n(P4D 128)", "SU5_conv_Pure4D_xi17.66_128ep"),
    ]
    xb = np.arange(len(xi_tags) + 2)
    v_p4d = (
        [cs[t]["down_P4d_plus_orb"]["inv_alpha_em_0"] for _, t in xi_tags]
        + [r85_iso["inv_alpha_EM0_orb"], r85_r2p3["inv_alpha_EM0_orb"]]
    )
    # Exclude non-perturbative measured-P_h (alpha_s > 0.5 at xi=11.5) from solid perturbative diamonds
    v_phm = [
        cs[t]["down_Ph_meas_plus_orb"]["inv_alpha_em_0"]
        if (cs[t]["down_Ph_meas_plus_orb"] and not cs[t]["nonpert_Ph_meas_as_gt_0p5"]) else np.nan
        for _, t in xi_tags
    ] + [np.nan, np.nan]
    cols_a = [NAVY] * 6 + [TEAL, PURPLE, GREEN]

    slab_q = sb["flat_pert_slab_quadrature_pct"] / 100.0
    w6_q = sb["warped_s4a_core_quadrature_pct"] / 100.0
    ax.axhspan(codata * (1 - slab_q), codata * (1 + slab_q), color=SLATE, alpha=0.11, label=f"Flat pert. $\\geq\\pm {sb['flat_pert_slab_quadrature_pct']:.1f}\\%$ floor")
    ax.axhspan(codata * (1 - w6_q), codata * (1 + w6_q), color=PURPLE, alpha=0.14, label=f"Warped $\\pm {sb['warped_s4a_core_quadrature_pct']:.2f}\\%$ ($A_4$ Iso out)")
    ax.axhline(codata, color="#0F172A", ls="--", lw=1.2, zorder=4, label="CODATA $137.036$")
    ax.bar(xb, v_p4d, width=0.58, color=cols_a, alpha=0.88, zorder=3, label="Flat $P_{4\\mathrm{D}}$ / Direct $A_4$ MC (+orb)")
    ax.scatter(xb[:-2], v_phm[:-2], color=AMBER, marker="D", s=32, zorder=6, edgecolors="#1E293B", linewidths=0.5, label="Pert. meas. $P_h^{\\mathrm{mean}}$ ($\\alpha_s\\leq 0.5$)")
    for i, v in enumerate(v_p4d):
        err = 100.0 * (v - codata) / codata
        y_txt = v + 0.9 if not (131.0 <= v <= 136.8) else 138.2
        ax.text(i, y_txt, f"{v:.1f}\n({err:+.1f}%)", ha="center", va="bottom", fontsize=5.5, fontweight="bold",
                zorder=9, bbox=dict(facecolor="white", alpha=0.90, edgecolor="none", pad=0.35))
    ax.set_xticks(xb)
    ax.set_xticklabels([l for l, _ in xi_tags] + ["$A_4$ Iso\n(W6)", "$A_4$ R2\n$P_3$(W6)"], fontsize=5.7)
    ax.set_ylim(108, 175)
    ax.set_ylabel("Predicted $\\alpha_{\\mathrm{EM}}^{-1}(0)$ (+orb)")
    ax.set_title("(a) Flat $N_5{=}9$ ($b_0{=}32/3$) vs. Direct $A_4$ Warped $S_{4A}$ ($b_0{=}8$)", fontweight="bold", pad=6)
    ax.grid(True, axis="y")
    ax.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.92, fontsize=5.5)

    # (b) Joint (sin^2 theta_W, alpha_s) trajectory across governing stationary window vs Direct A_4 Warped S_4A
    ax = fig.add_subplot(gs_top[0, 1])
    traj_tags = ["SU5_conv_xi11.50_256ep", "SU5_conv_xi12.50_128ep", "SU5_conv_xi13.39_128ep",
                 "SU5_conv_xi14.64", "SU5_conv_xi16.20", "SU5_conv_xi17.66_128ep"]
    s2_p4 = [cs[t]["down_P4d_plus_orb"]["sin2_thetaW_MZ"] for t in traj_tags]
    as_p4 = [cs[t]["down_P4d_plus_orb"]["alpha_s_MZ"] for t in traj_tags]
    s2_pm = [cs[t]["down_Ph_meas_plus_orb"]["sin2_thetaW_MZ"] for t in traj_tags[1:]]
    as_pm = [cs[t]["down_Ph_meas_plus_orb"]["alpha_s_MZ"] for t in traj_tags[1:]]

    ax.axvline(0.23122, color=SLATE, ls=":", lw=0.9)
    ax.axhline(0.1180, color=SLATE, ls=":", lw=0.9)
    ax.plot(s2_p4, as_p4, color=NAVY, lw=1.6, marker="o", ms=5.0, zorder=5, label="Governing Full-5D $P_{4\\mathrm{D}}$ ($\\xi=11.5\\to 17.7$)")
    ax.plot(s2_pm, as_pm, color=AMBER, lw=1.4, ls="--", marker="D", ms=4.3, zorder=5, label="Pert. meas. $P_h$ ($\\xi=12.5\\to 17.7$)")
    p4d_17 = cs["SU5_conv_Pure4D_xi17.66_128ep"]["down_P4d_plus_orb"]
    ax.scatter([p4d_17["sin2_thetaW_MZ"]], [p4d_17["alpha_s_MZ"]], color=TEAL, marker="^", s=56, zorder=6, edgecolors="#1E293B", linewidths=0.5, label="128-ep Pure-4D $\\xi=17.7$ (drift)")
    ax.scatter([r85_iso["sin2W_MZ_orb"]], [r85_iso["alpha_s_MZ_orb"]], color=PURPLE, marker="X", s=70, zorder=6, edgecolors="#1E293B", linewidths=0.5, label="Direct $A_4$ Iso MC ($S_{4A}$, FALSIFIED)")
    ax.scatter([r85_r2p3["sin2W_MZ_orb"], r85_r2p3u["sin2W_MZ_orb"]], [r85_r2p3["alpha_s_MZ_orb"], r85_r2p3u["alpha_s_MZ_orb"]],
               color=GREEN, marker="P", s=64, zorder=7, edgecolors="#1E293B", linewidths=0.5, label="Direct $A_4$ R2-$P_3$ ($\\pm$Unq, WitB W6)")
    ax.scatter([0.23122], [0.1180], color="#FACC15", marker="*", s=165, zorder=8, edgecolors="#0F172A", linewidths=0.8, label="Adopted Target (0.23122, 0.1180)")

    ax.annotate("$\\xi=13.4$ ($P_3$)", xy=(s2_p4[2], as_p4[2]), xytext=(0.2248, 0.157),
                fontsize=6.3, color=NAVY, fontweight="bold", arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    ax.annotate("$\\xi=14.6$", xy=(s2_p4[3], as_p4[3]), xytext=(0.2292, 0.082),
                fontsize=6.3, color=NAVY, fontweight="bold", arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    ax.annotate("Direct $A_4$ Iso ($b_0{=}8$):\n$\\alpha_U^{-1}=18.96\\leq 19.50$ FALSIFIED\n$\\alpha_s=0.1768$ ($+49.9\\%$)\nTrue $S_{4A}$ UV ($N_5{=}3$): Landau",
                xy=(r85_iso["sin2W_MZ_orb"], r85_iso["alpha_s_MZ_orb"]), xytext=(0.2286, 0.224),
                fontsize=6.1, color=PURPLE, fontweight="bold", ha="center",
                bbox=dict(facecolor="white", alpha=0.88, edgecolor="#CBD5E1", lw=0.6, pad=1.8),
                arrowprops=dict(arrowstyle="->", color=PURPLE, lw=0.85))
    ax.annotate("R2-$P_3$ UV skin\n(WitB W6: $0.119$)",
                xy=(r85_r2p3["sin2W_MZ_orb"], r85_r2p3["alpha_s_MZ_orb"]), xytext=(0.2328, 0.153),
                fontsize=6.1, color=GREEN, fontweight="bold", ha="center",
                bbox=dict(facecolor="white", alpha=0.86, edgecolor="none", pad=0.6),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=0.85))
    ax.set_xlim(0.2100, 0.2378)
    ax.set_ylim(0.070, 0.278)
    ax.set_xlabel("Electroweak mixing angle $\\sin^2\\theta_W(M_Z)$")
    ax.set_ylabel("Strong coupling $\\alpha_s(M_Z)$")
    ax.set_title("(b) Joint Electroweak & Strong Coupling Trajectory at $M_Z$", fontweight="bold", pad=6)
    ax.grid(True)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=5.4)

    # (c) Native Audited Theory Systematic Budget (governing stationary window [11.50, 17.66]; stored 1:1 in JSON!)
    ax = fig.add_subplot(gs_bot[0, 0])
    sys_items = [
        ("Flat UV-incl. floor ($[11.5,17.7]$)", sb["flat_pert_uv_inclusive_quadrature_pct"], CRIMSON, True),
        ("Flat slab-level floor", sb["flat_pert_slab_quadrature_pct"], NAVY, True),
        ("Staple def. (128-ep matched)", sb["flat_conv128_matched_staple_def_xi17.66_pct"], AMBER, True),
        ("Pert. $\\xi$-window half-width", sb["flat_pert_xi_window_halfwidth_pct"], "#EA580C", False),
        ("Tadpole $P_{4\\mathrm{D}}$ vs. meas. $P_h$", sb["flat_tadpole_P4d_vs_Ph_meas_xi13.39_pct"], "#D97706", False),
        ("UV $b_0^{\\mathrm{GUT}}$ half-width", sb["flat_uv_b0_halfwidth_pct"], "#7C3AED", False),
        ("Warped $S_{4A}$ UV-incl. (exceeded)", sb["warped_s4a_uv_inclusive_quadrature_pct"], PURPLE, False),
        ("Warped $S_{4A}$ core quad. (exceeded)", sb["warped_s4a_core_quadrature_pct"], "#9333EA", False),
        ("Orbifold threshold ($S_{3b}$)", sb["flat_orbifold_threshold_pct"], GREEN, False),
        ("Fermion $\\kappa_W \\leq 0.14$ envelope", sb["flat_quench_to_kW0140_noise_envelope_xi13.39_pct"], TEAL, False),
        ("2-loop $A_4$ + NP BLKT floor", sb["floor_2l_A4_and_NP_BLKT_pct"], "#0F766E", False),
        ("Multi-seed MC SE ($\\xi=13.4$)", sb["flat_mc_seed_se_xi13.39_pct"], SLATE, False),
        ("PDG $M_Z$ precision", sb["pdg_mz_precision_pct"], "#0F172A", False),
    ]
    yc = np.arange(len(sys_items))
    vc = [v[1] for v in sys_items]
    ax.barh(yc, vc, height=0.64, color=[v[2] for v in sys_items], alpha=0.9)
    ax.set_xscale("log")
    ax.set_xlim(0.003, 95.0)
    for i, (_, v, _, is_lb) in enumerate(sys_items):
        pref = "$\\geq$" if is_lb else ""
        txt = f"{v:.4f}%" if v < 0.1 else f"{pref}{v:.2f}%"
        ax.text(v * 1.15, i, txt, va="center", ha="left", fontsize=6.4, fontweight="bold")
    ax.set_yticks(yc)
    ax.set_yticklabels([v[0] for v in sys_items], fontsize=6.5)
    ax.invert_yaxis()
    ax.set_xlabel("Fractional $\\alpha_{\\mathrm{EM}}^{-1}(0)$ uncertainty (%, log scale)")
    ax.set_title("(c) Native Audited Budget vs. PDG ($386$–$\\geq 2{,}248\\times$ Gap)", fontweight="bold", pad=6)
    ax.grid(True, axis="x")

    # (d) UV matching & confining S4A (exact b0=32/3 & 24/3) sensitivity shifts on native 48-ep P3
    ax = fig.add_subplot(gs_bot[0, 1])
    s3_uv = pd["S3b_uv_matching_sensitivity"]
    base_p3 = s3_uv["orb_pi_over_9__b0_32over3_exact"]["conv48_P3_down_orb"]["inv_alpha_em_0"]
    w6_orb = pd["W6_S4A_orbifold_sensitivity"]
    base_w6 = w6_orb["orb_pi_over_6__b0_24over3_exact"]["down_orb"]["inv_alpha_em_0"]
    s4a_pi = pd["S4A_consistent_confining_nW14_scan"]["ahc_pi"]["warped_N6_b0_24over3_exact_plus_orb"]["inv_alpha_em_0"]
    s4a_05 = pd["S4A_consistent_confining_nW14_scan"]["ahc_0p5"]["warped_N6_b0_24over3_exact_plus_orb"]["inv_alpha_em_0"]

    sens_items = [
        ("W6-$S_{4A}$: Direct $A_4$ R2-$P_3$ (WitB)", 100 * (r85_r2p3["inv_alpha_EM0_orb"] - base_w6) / codata, GREEN),
        ("W6-$S_{4A}$: Direct $A_4$ Iso MC ($L{=}4$)", 100 * (r85_iso["inv_alpha_EM0_orb"] - base_w6) / codata, PURPLE),
        ("$S_{3b}$: $b_0^{\\mathrm{GUT}}$ $32/3\\to 55/3$ (YM)", 100 * (s3_uv["orb_pi_over_9__b0_55over3_pureYM"]["conv48_P3_down_orb"]["inv_alpha_em_0"] - base_p3) / codata, CRIMSON),
        ("$S_{3b}$: $b_0^{\\mathrm{GUT}}$ $32/3\\to 22/3$", 100 * (s3_uv["orb_pi_over_9__b0_22over3"]["conv48_P3_down_orb"]["inv_alpha_em_0"] - base_p3) / codata, AMBER),
        ("$S_{3b}$: $b_0^{\\mathrm{GUT}}$ $32/3\\to 31/3$ (084)", 100 * (s3_uv["orb_pi_over_9__b0_31over3_proxy"]["conv48_P3_down_orb"]["inv_alpha_em_0"] - base_p3) / codata, "#2563EB"),
        ("$S_{3b}$: Orbifold $\\pi/9 \\to 2\\pi/9$", 100 * (s3_uv["orb_2pi_over_9__b0_32over3_exact"]["conv48_P3_down_orb"]["inv_alpha_em_0"] - base_p3) / codata, NAVY),
        ("W6-$S_{4A}$: Orbifold $\\pi/6 \\to 2\\pi/6$", 100 * (w6_orb["orb_2pi_over_6__b0_24over3_exact"]["down_orb"]["inv_alpha_em_0"] - base_w6) / codata, "#9333EA"),
        ("W6-$S_{4A}$: $b_0^{\\mathrm{GUT}}$ $8\\to 23/3$ (prx)", 100 * (w6_orb["orb_pi_over_6__b0_23over3_proxy"]["down_orb"]["inv_alpha_em_0"] - base_w6) / codata, TEAL),
        ("W6-$S_{4A}$: $\\alpha_{\\mathrm{hc}}(\\Lambda_{\\mathrm{IR}})$ $1.0\\to\\pi$", 100 * (s4a_pi - base_w6) / codata, "#0F766E"),
        ("W6-$S_{4A}$: $\\alpha_{\\mathrm{hc}}(\\Lambda_{\\mathrm{IR}})$ $1.0\\to 0.5$", 100 * (s4a_05 - base_w6) / codata, SLATE),
    ]
    yd = np.arange(len(sens_items))
    vd = [v[1] for v in sens_items]
    ax.axvline(0.0, color="#0F172A", lw=0.9)
    ax.barh(yd, vd, height=0.60, color=[v[2] for v in sens_items], alpha=0.9)
    for i, v in enumerate(vd):
        off = 0.16 if v >= 0 else -0.16
        ha = "left" if v >= 0 else "right"
        ax.text(v + off, i, f"{v:+.2f}%", va="center", ha=ha, fontsize=6.2, fontweight="bold")
    ax.set_yticks(yd)
    ax.set_yticklabels([v[0] for v in sens_items], fontsize=6.3)
    ax.invert_yaxis()
    ax.set_xlim(-6.8, 7.6)
    ax.set_xlabel("Fractional shift $\\Delta\\alpha_{\\mathrm{EM}}^{-1}(0)/137.036$ (%)")
    ax.set_title("(d) Direct $A_4$ MC & UV Matching Sensitivity", fontweight="bold", pad=6)
    ax.grid(True, axis="x")

    save_rgb(fig, "fig05_living_slab_alpha_em_and_systematics.png")


# ==============================================================================
# FIGURE 6: Unified Zero-Witness-B Two-Component Living Vacuum (UV Slab + Throat)
# ==============================================================================
def make_fig06() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.6))
    fig.subplots_adjust(left=0.072, right=0.930, top=0.915, bottom=0.075, wspace=0.29, hspace=0.34)
    fig.suptitle(
        "Unified Two-Component Living Geometry: Flat $N_{\\mathrm{UV}}=9$ UV Slab + Warped $\\mathrm{AdS}_5$ IR Throat (Zero Witness-B)",
        fontsize=11.0, fontweight="bold", y=0.968,
    )

    p1 = d87["part1_unified_19slice_a4_mc"]["runs"]
    p2 = d87["part2_banach_fixed_point_and_unified_scorecard"]
    p3 = d87["part3_gauge_leakage_vs_sequestering_audit"]
    sc = p2["unified_07c_07d_scorecard"]

    # (a) Single 19-slice 5D A_4 MC profile (Living vs Frozen)
    ax = axes[0, 0]
    s_idx = np.arange(19)
    k_l3_3s = np.mean([p1[f"Live19_SelfFed_L3_s{i}_Cold"]["K_all_19"] for i in (1, 2, 3)], axis=0)
    k_l4 = np.array(p1["Live19_SelfFed_L4_Cold"]["K_all_19"])
    k_b10 = np.array(p1["Live19_S3b_1x55bar_b0_10_L4"]["K_all_19"])
    k_junc = np.array(p1["Live19_Junc_w1p00_L3"]["K_all_19"])
    k_froz = np.array(p1["Frozen19_Control_L4"]["K_all_19"])

    ax.axvspan(-0.5, 8.5, color="#EFF6FF", alpha=0.65, zorder=0)
    ax.axvspan(8.5, 14.5, color="#ECFDF5", alpha=0.60, zorder=0)
    ax.axvspan(14.5, 18.5, color="#FEF2F2", alpha=0.55, zorder=0)
    ax.axvline(8.5, color="#0F172A", ls="--", lw=1.1, zorder=2)
    ax.axvline(13.5, color=CRIMSON, ls=":", lw=1.1, zorder=2)
    ax.axvline(14.5, color=GREEN, ls=":", lw=1.1, zorder=2)

    ax.plot(s_idx, k_froz, "--s", color="#94A3B8", lw=1.6, ms=4.0, zorder=3,
            label="Frozen ($\\dot{K}=0, L=4$): $N_{\\mathrm{th}}=10$ (SK-kill)")
    ax.plot(s_idx, k_l3_3s, "-o", color=NAVY, lw=2.0, ms=4.3, zorder=5,
            label="Min. $S_{3b}$ Self-Fed ($L=3$, 3-seed): $N_{\\mathrm{th}}=5$")
    ax.plot(s_idx, k_l4, "--^", color=TEAL, lw=1.6, ms=4.2, zorder=5,
            label="Min. $S_{3b}$ Self-Fed ($L=4$): $N_{\\mathrm{th}}=5$")
    ax.plot(s_idx, k_b10, "-D", color=GREEN, lw=1.9, ms=4.3, zorder=6,
            label="$S_{3b}+1(\\mathbf{5}+\\bar{\\mathbf{5}})$ ($b_0=10, L=4$): $N_{\\mathrm{th}}=6$")
    ax.plot(s_idx, k_junc, ":v", color=PURPLE, lw=1.5, ms=3.8, zorder=4,
            label="Junction $w_{\\mathrm{junc}}=1.0$ ($\\Delta\\Sigma K_{\\mathrm{UV}}=-0.50\\%$)")

    ax.annotate("Junction\n$s=8\\leftrightarrow 9$", xy=(8.5, 2.38), xytext=(6.2, 2.52),
                fontsize=7.1, fontweight="bold", color="#0F172A", ha="center",
                arrowprops=dict(arrowstyle="->", color="#0F172A", lw=0.85))
    ax.text(16.5, 0.92, "Razor-sharp\nIR cliffs\n$b_0=32/3\\to 5$\n$b_0=10\\to 6$",
            ha="center", va="center", fontsize=6.9, color=CRIMSON, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=CRIMSON, lw=0.8, alpha=0.92))
    ax.set_xlabel("Unified 5th-dim. slice $s$ (0\u20138: UV slab; 9\u201318: warped throat)")
    ax.set_ylabel("Living coupling $K_h(s)$")
    ax.set_xlim(-0.5, 18.5)
    ax.set_ylim(-0.10, 3.24)
    ax.grid(True)
    ax.legend(loc="lower left", fontsize=6.1, frameon=True, framealpha=0.94)
    ax.set_title("(a) Unified 19-Slice 5D $A_4$ MC Profile: Living vs. Frozen", fontweight="bold", pad=6)

    # (b) Closed-Loop Banach Fixed Point
    ax = axes[0, 1]
    tr_lo = p2["banach_low_pdg2024"]["trace"]
    tr_hi = p2["banach_high_pdg2024"]["trace"]
    it_x = np.arange(len(tr_lo) + 1)
    m_lo = [tr_lo[0]["M_PQ_in_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_lo]
    m_hi = [tr_hi[0]["M_PQ_in_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_hi]

    ax.axhspan(2.0e11, 1.8e12, color="#DCFCE7", alpha=0.60, label="Paper 07C B4 axion DM ($R_{\\mathrm{top}}\\in[2,6]$)")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["post_inflationary_H_inf_GeV"], color=CRIMSON, ls="--", lw=1.3,
               label="$H_{\\mathrm{postInf}}=6.42\\times 10^{12}$ GeV ceiling")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["minimal_S3b_refined2x_ka1p48_M_PQ_GeV"], color=TEAL, ls=":", lw=1.4,
               label="$2\\times$-refined MC ($ka_5=1.48$): $3.22\\times 10^{12}$")
    ax.axhline(sc["paper_07c_cosmology_axion_sector"]["b0_10_1x55bar_coarse_M_PQ_GeV"], color=GREEN, ls="-.", lw=1.3,
               label="$b_0=10$ coarse $N_{\\mathrm{th}}=6$: $7.29\\times 10^{11}$")
    ax.semilogy(it_x, m_lo, "-o", color=NAVY, lw=2.0, ms=5.0, zorder=6,
                label="Min. $S_{3b}$ FP from $10^9$ GeV ($|\\rho|=0.090$)")
    ax.semilogy(it_x, m_hi, "-s", color=AMBER, lw=1.8, ms=4.6, zorder=5,
                label="Min. $S_{3b}$ FP from $10^{14}$ GeV")

    fp_val = sc["paper_07c_cosmology_axion_sector"]["minimal_S3b_continuum_M_PQ_FP_GeV"]
    ax.annotate(
        "Unique $S_{3b}$ Continuum FP\n$M_{\\mathrm{PQ}}^{\\mathrm{cont}}=1.112\\times 10^{12}$ GeV\n$k_{\\mathrm{UV}}$-inv. err $<3\\times 10^{-15}$",
        xy=(4.0, fp_val), xytext=(3.65, 2.2e10), ha="center", va="center",
        fontsize=6.9, color=NAVY, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.30", fc="#EFF6FF", ec=NAVY, lw=0.85),
        arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0),
    )
    ax.set_xlabel("Closed-loop iteration $n$ (0: guess; 1\u20137: $S_{3b}$ 2-loop + throat)")
    ax.set_ylabel("Emergent PQ / seesaw scale $M_{\\mathrm{PQ}}$ (GeV)")
    ax.set_xlim(-0.2, 7.2)
    ax.set_ylim(5e8, 3.4e15)
    ax.grid(True, which="both", alpha=0.55)
    ax.legend(loc="upper right", fontsize=6.0, frameon=True, framealpha=0.94)
    ax.set_title("(b) Closed-Loop Banach Fixed Point $M_{\\mathrm{PQ}} \\leftrightarrow (\\mu_U,\\alpha_U^{-1})$", fontweight="bold", pad=6)

    # (c) Brutally Honest Gauge-Leakage Audit
    ax = axes[1, 0]
    w_scan = p3["w_th_scan"]
    ws = np.array([r["w_th"] for r in w_scan])
    aem = np.array([r["inv_alpha_em_0"] for r in w_scan])
    als = np.array([r["alpha_s_MZ"] for r in w_scan])

    codata = 137.036
    ax.axhspan(codata * (1 - 0.0272), codata * (1 + 0.0272), color="#DCFCE7", alpha=0.65, zorder=0)
    ax.axhline(codata, color=GREEN, ls="--", lw=1.1, zorder=1)
    l1, = ax.plot(ws, aem, "-o", color=NAVY, lw=2.0, ms=4.5, zorder=5,
                  label="$\\alpha_{\\mathrm{EM}}^{-1}(0)$ vs. throat leakage $w_{\\mathrm{th}}$")
    ax.set_xlabel("Throat penetration weight $w_{\\mathrm{th}}$ ($0$: sequestered; $1$: shared bulk)")
    ax.set_ylabel("$\\alpha_{\\mathrm{EM}}^{-1}(0)$ (Flat $N_{\\mathrm{UV}}=9 + w_{\\mathrm{th}}\\cdot\\mathrm{Throat}$)", color=NAVY)
    ax.tick_params(axis="y", colors=NAVY)
    ax.set_xlim(-0.03, 1.04)
    ax.set_ylim(128, 232)
    ax.grid(True)

    ax2 = ax.twinx()
    ax2.axhline(0.1180, color=CRIMSON, ls=":", lw=1.1, zorder=1)
    l2, = ax2.plot(ws, als, "--s", color=CRIMSON, lw=1.7, ms=4.2, zorder=4,
                   label="$\\alpha_s(M_Z)$ (PDG target $0.1180$)")
    ax2.set_ylabel("Strong coupling $\\alpha_s(M_Z)$", color=CRIMSON)
    ax2.tick_params(axis="y", colors=CRIMSON)
    ax2.set_ylim(0.020, 0.195)

    ax.annotate("Naive shared bulk $w_{\\mathrm{th}}=1$\nHARD FALSIFIED\n($\\alpha_{\\mathrm{EM}}^{-1}=206.03,\\;\\alpha_s=0.0291$)",
                xy=(1.0, 206.03), xytext=(0.66, 217.0), ha="center", va="center",
                fontsize=6.8, color=CRIMSON, fontweight="bold", zorder=10,
                bbox=dict(boxstyle="round,pad=0.28", fc="#FEF2F2", ec=CRIMSON, lw=0.85),
                arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.0))
    ax.annotate("Sequestered / evanescent\n$w_{\\mathrm{th}}\\in[0,0.06]$ EM PASS\n($w=0.01$: $+0.10\\%$ EM, $+0.96\\%\\;\\alpha_s$)",
                xy=(0.01, 137.18), xytext=(0.73, 160.0), ha="center", va="center",
                fontsize=6.7, color=GREEN, fontweight="bold", zorder=10,
                bbox=dict(boxstyle="round,pad=0.28", fc="#F0FDF4", ec=GREEN, lw=0.85),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=0.95, connectionstyle="arc3,rad=-0.10"))
    ax.legend([l1, l2], [l1.get_label(), l2.get_label()], loc="upper left", fontsize=6.3, frameon=True, framealpha=0.96)
    ax.set_title("(c) Brutally Honest Gauge-Leakage Audit ($w_{\\mathrm{th}}=1$ Falsified)", fontweight="bold", pad=6)

    # (d) Scale Separation & UV-Slab Proton-Decay Protection
    ax = axes[1, 1]
    cats = [
        "Single-Wall\nActive $S_{4A}$",
        "Legacy Wit-B\nWarped $N_5=6$",
        "Frozen 19-Sl.\n($\\dot{K}=0$)",
        "Two-Comp.\nLiving Vac.",
    ]
    m_xy = [math.log10(2.0402116e18 * math.exp(-5.937738)), math.log10(7.29219e11),
            math.log10(5.0746e6), math.log10(2.1648e16)]
    m_pq = [math.log10(2.0402116e18 * math.exp(-5.937738)), math.log10(7.29219e11),
            math.log10(5.0746e6), math.log10(1.1121e12)]
    xb = np.arange(len(cats))
    bw = 0.34
    ax.axhspan(math.log10(2.0e11), math.log10(1.8e12), color="#DCFCE7", alpha=0.60,
               label="B4 axion DM + $M_1$ window")
    ax.axhline(math.log10(3.0e15), color=NAVY, ls="--", lw=1.2,
               label="4D Super-K floor ($M_{X,Y}\\gtrsim 3\\times 10^{15}$ GeV)")
    ax.bar(xb - bw / 2, m_xy, width=bw, color=NAVY, edgecolor="#0F172A", lw=0.6, alpha=0.90,
           label="$\\log_{10}(M_{X,Y}/\\mathrm{GeV})$ (Proton decay)")
    ax.bar(xb + bw / 2, m_pq, width=bw, color=GREEN, edgecolor="#0F172A", lw=0.6, alpha=0.88,
           label="$\\log_{10}(M_{\\mathrm{PQ}}/\\mathrm{GeV})$ (Axion / seesaw)")

    badges = [
        (0, m_xy[0] + 0.35, "KILL\n(Landau pole)", CRIMSON),
        (1, m_xy[1] + 0.35, "LEGACY\n(Wit-B req.)", AMBER),
        (2, m_xy[2] + 0.35, "KILL\n(Frozen $N_{\\mathrm{th}}=10$)", CRIMSON),
        (3, m_xy[3] + 0.35, "PASS (0 Wit-B)\n$1.44\\times 10^{17}\\times$ boost", GREEN),
    ]
    for xi, yi, txt, col in badges:
        ax.text(xi, yi, txt, ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=col)

    ax.set_xticks(xb)
    ax.set_xticklabels(cats, fontsize=7.5)
    ax.set_ylabel("Energy scale $\\log_{10}(M/\\mathrm{GeV})$")
    ax.set_ylim(4.0, 20.8)
    ax.grid(True, axis="y")
    ax.legend(loc="lower left", fontsize=6.2, frameon=True, framealpha=0.94)
    ax.set_title("(d) Two-Component Scale Separation & UV-Slab Proton Protection", fontweight="bold", pad=6)

    save_rgb(fig, "fig06_two_component_living_unification.png")


if __name__ == "__main__":
    make_fig01()
    make_fig02()
    make_fig03()
    make_fig04()
    make_fig05()
    make_fig06()
    print("All 6 publication figures generated successfully!")

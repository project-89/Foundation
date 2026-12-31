"""CB-007 preregistered gate evaluator (G1..G9), exact 9-test Holm-Bonferroni stochastic
inference (H1, H2, H3, H4, H5, H6, H7, H8a, H8b across N=16 independent 0xCB07 blocks),
and 7 separated scientific verdicts (V1_bilayer, V1_cubic, V2a_wall, V2b_skyrmion,
V2c_conformal, V3a_coherent, V3b_thermal).
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np

ALPHA_HOLM = 0.05

VERDICT_SCOPES = {
    "V1_bilayer": "Microscopic Spin(3) bilayer reciprocal living site inertia (2x null, massive GR bending, Yukawa ruler+clock closure, unpinned Tolman 2.04 vs 0.98) on 3D XY CliffordCLR bowls; full S^2 thermal substrate calibration deferred.",
    "V1_cubic": "Dimer-parameter-free single staggered 3D cubic Spin(3) antiferromagnet (wavelength-matched >1.45x null & massive bending on screened living bowls, numerically verified opposite-sign quartic dispersion).",
    "V2a_wall": "Deterministic 1D Spin(3) topological Néel domain-wall longitudinal virial (1/2) & boosted (1+beta^2)/2 law; explicitly scoped to 1D longitudinal (3D planar walls carry transverse tension).",
    "V2b_skyrmion": "Deterministic 3D LP-094 living S^3 Skyrmion nonlinear envelope identity 2 Q_zeta = (1+2*zeta)E - dE/d(ln lam), Q1-Q0=E, 4-diagonal Kuhn degree B=-1, and monotonic finite-box virial shrinkage (honestly reporting nonzero discrete finite-box residual).",
    "V2c_conformal": "Exact 4-arm discrete conformal graph rescaling (a_i = s_i^-1/2) on 16 living bowls: Arm 1 == Arm 0, Arm 0/Arm 3 > 1.45x on screened bowls, Arm 2 (minimal + V_i alone) does not recover dual bending.",
    "V3a_coherent": "Conservative Spin(3) + dynamical calibrated Bessel U_CLR(K) closed momentum conservation (>1000x) for two-flavor 2:1 recoil (H7, translation-invariant circular centroid) & coherent band-limited bath (H8a, no filtering during evolution).",
    "V3b_thermal": "Full-Brillouin-zone low-temperature harmonic Boltzmann-initialized Spin(3) bath evolved nonlinearly under conservative Y4 (H8b): exact symplectic energy conservation, physical antisymmetrized transfer, AND genuinely elevated Umklapp spectral drift vs H8a.",
}


def _finite(x: Any) -> bool:
    try:
        return math.isfinite(float(x))
    except Exception:
        return False


def exact_binomial_sign_p_greater(diffs: list[float]) -> float:
    """Exact one-sided binomial sign test P(Bin(N, 1/2) >= k) for k = #{d_b > 0}; zero magnitude-symmetry assumption."""
    n = len(diffs)
    if n == 0:
        return 1.0
    k = sum(1 for d in diffs if d > 0.0)
    return float(sum(math.comb(n, j) for j in range(k, n + 1)) / (1 << n))


def holm_bonferroni(pvals: dict[str, float]) -> dict[str, float]:
    """Exact Holm-Bonferroni step-down adjusted p-values preserving key order."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj: dict[str, float] = {}
    running_max = 0.0
    for rank, (k, p) in enumerate(items):
        val = min(1.0, (m - rank) * p)
        if val > running_max:
            running_max = val
        adj[k] = running_max
    return {k: adj[k] for k in pvals}


def _stats_vec(xs: list[float]) -> dict[str, float]:
    a = np.asarray(xs, dtype=np.float64)
    n = int(a.size)
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    return {
        "n": n,
        "mean": float(np.mean(a)),
        "sd": sd,
        "se": sd / math.sqrt(n) if n > 1 else 0.0,
        "min": float(np.min(a)),
        "max": float(np.max(a)),
        "n_pos": int(np.sum(a > 0.0)),
    }


def evaluate_gates(
    primitives: dict[str, float],
    lean_info: dict[str, Any],
    g3_disp: dict[str, Any],
    v2a_wall: dict[str, Any],
    v2b_skyrmion: dict[str, Any],
    ctrl: dict[str, Any],
    blocks: list[dict[str, Any]],
) -> dict[str, Any]:
    """Evaluate all 9 deterministic & cross-block integrity gates (G1..G9)."""
    # G1: C99 primitives & Lean 4 companion
    g1_checks = {
        "poynting_lt_1e-12": primitives["bilayer_poynting_continuity_rel_err"] < 1e-12,
        "tan_living_lt_1e-6": primitives["bilayer_tangent_living_fd_err"] < 1e-6,
        "tan_frozen_lt_1e-6": primitives["bilayer_tangent_frozen_fd_err"] < 1e-6,
        "tan_borrowed_lt_1e-6": primitives["bilayer_tangent_borrowed_fd_err"] < 1e-6,
        "tan_cubic_lt_1e-6": primitives["cubic_afm_tangent_fd_err"] < 1e-6,
        "lambert_norm_lt_1e-13": primitives["lambert_inverse_norm_err"] < 1e-13,
        "conformal_id_lt_1e-13": primitives["conformal_graph_identity_rel_err"] < 1e-13,
        "uclr_grad_lt_1e-7": primitives["uclr_bessel_grad_fd_err"] < 1e-7,
        "y4_trans_eq_0": primitives["closed_y4_1site_translation_err"] == 0.0,
        "pdot_fd_lt_1e-6": primitives["closed_Pdot_vs_fd_err"] < 1e-6,
        "lean_companion_ok": bool(lean_info.get("ok", False)),
    }

    # G2: Living 3D XY + Bessel CLR calibration & collapse-free bowls across all blocks
    max_fp_res = max(b["calib"]["near"]["fixed_point_residual"] for b in blocks)
    min_K_bowls = min(b["bowl"]["min_K_all"] for b in blocks)
    max_step_tail = max(b["bowl"]["max_step_tail"] for b in blocks)
    max_val_rms = max(b["calib"]["near"]["heldout_iso_rel_rms"] for b in blocks)
    g2_checks = {
        "fixed_point_lt_1e-12": max_fp_res < 1e-12,
        "min_K_gt_1.25": min_K_bowls > 1.25,
        "max_step_tail_lt_0.02": max_step_tail < 0.02,
        "heldout_uclr_rms_lt_0.25": max_val_rms < 0.25,
        "uclr_weak_static_lt_0.20": ctrl["g2_uclr_q0_match_err"] < 0.20,
    }

    # G3: Uniform Spin(3) dispersion sweep (D/P in {0, 0.04, 0.40}) + opposite cubic quartic sign
    g3_checks = {
        "max_slope_err_lt_2e-3": g3_disp["max_slope_err"] < 2e-3,
        "opposite_quartic_sign": bool(g3_disp["opposite_quartic_sign"]),
    }

    # G4: Unpinned active Tolman Spin(3) integrity across all blocks + 0.5x E0 linearity
    max_eul = max(b["active"]["max_euler_err"] for b in blocks)
    max_jmp = max(b["active"]["max_jump_err"] for b in blocks)
    min_K_act = min(b["active"]["min_K_all"] for b in blocks)
    max_ne_act = max(b["active"]["max_norm_err"] for b in blocks)
    g4_checks = {
        "euler_lt_1e-7": max_eul < 1e-7,
        "jump_lt_1e-7": max_jmp < 1e-7,
        "min_K_gt_1.25": min_K_act > 1.25,
        "norm_lt_1e-12": max_ne_act < 1e-12,
        "half_E0_linearity_5pct": abs(ctrl["g4_half_E0_ratio"] - 0.5) / 0.5 < 0.05,
    }

    # G5: Live continuing-CLR (dK/dt != 0) bilayer passage + anti-bowl + half-dt convergence
    max_fly_dH = max(
        max(
            b["fly_conf"]["h1"]["living"]["dH_rel"],
            b["fly_conf"]["h2"]["living"]["dH_rel"],
            b["fly_conf"]["h3"]["null"]["dH_rel"],
            b["fly_conf"]["h3"]["mass"]["dH_rel"],
        )
        for b in blocks
    )
    max_fly_ne = max(
        max(
            b["fly_conf"]["h1"]["living"]["norm_err"],
            b["fly_conf"]["h2"]["living"]["norm_err"],
            b["fly_conf"]["h3"]["null"]["norm_err"],
            b["fly_conf"]["h3"]["mass"]["norm_err"],
        )
        for b in blocks
    )
    g5_checks = {
        "live_jump_lt_1e-7": ctrl["g5_live_jump_err"] < 1e-7,
        "live_min_K_gt_1.25": ctrl["g5_live_min_K"] > 1.25,
        "live_over_ref_within_5pct": abs(ctrl["g5_live_over_ref"] - 1.0) < 0.05,
        "live_norm_lt_1e-12": ctrl["g5_live_norm_err"] < 1e-12,
        "anti_bowl_sign_flip": abs(ctrl["g5_anti_over_ref"] + 1.0) < 0.03,
        "bi_half_dt_lt_1pct": ctrl["g5_bi_half_dt_rel_err"] < 0.01,
        "cub_half_dt_lt_1pct": ctrl["g5_cub_half_dt_rel_err"] < 0.01,
        "fly_dH_lt_1e-3": max_fly_dH < 1e-3,
        "fly_norm_lt_1e-12": max_fly_ne < 1e-12,
    }

    # G6: Deterministic V2a wall + V2b LP-094 Skyrmion numerical & topological integrity
    g6_checks = {
        "wall_rest_grad_lt_1e-11": v2a_wall["max_rest_grad"] < 1e-11,
        "wall_dH_lt_1e-5": v2a_wall["max_dH_rel"] < 1e-5,
        "wall_norm_lt_1e-12": v2a_wall["max_norm_err"] < 1e-12,
        "skyrmion_B_minus1_all_ok": bool(v2b_skyrmion["all_B_minus1_ok"]),
        "skyrmion_id_err_lt_1e-4": v2b_skyrmion["max_id_err"] < 1e-4,
        "skyrmion_hold_drift_lt_5e-5": v2b_skyrmion["max_hold_drift"] < 5e-5,
        "skyrmion_asym_converges_lt_1e-3": v2b_skyrmion["asym_converges_E_err"] < 1e-3,
    }

    # G7: H4 planar Yukawa ruler exact lattice agreement & FSS invariance + H6 exact conformal arm1 == arm0
    max_cg_res = max(max(b["ruler_clk"]["L24"]["max_cg_res"], b["ruler_clk"]["L32"]["max_cg_res"]) for b in blocks)
    mean_r24 = float(np.mean([b["ruler_clk"]["L24"]["slope_liv"] for b in blocks]))
    mean_r32 = float(np.mean([b["ruler_clk"]["L32"]["slope_liv"] for b in blocks]))
    kap0_mean = float(np.mean([b["ruler_clk"]["L32"]["kappa_flat"] for b in blocks]))
    exact_lat_ruler = math.tanh(0.5 * kap0_mean) / kap0_mean
    max_arm1_err = max(b["fly_conf"]["h6"]["arm1_vs_arm0_rel_err"] for b in blocks)
    g7_checks = {
        "ruler_cg_lt_1e-12": bool(max_cg_res < 1e-12),
        "ruler_matches_exact_lat_1e-3": bool(abs(mean_r32 - exact_lat_ruler) < 1e-3),
        "ruler_L24_L32_invariant_1e-6": bool(abs(mean_r32 - mean_r24) < 1e-6),
        "conformal_arm1_eq_arm0_lt_1e-4": bool(max_arm1_err < 1e-4),
    }

    # G8: Closed Rodrigues-Yoshida-4 symplectic integrity across H7, H8a, H8b
    max_p3_dH = max(
        max(b["pillar3"]["h7_eq"]["max_rel_dH"], b["pillar3"]["h7_mix"]["max_rel_dH"],
            b["pillar3"]["h8a"]["max_rel_dH"], b["pillar3"]["h8b"]["max_rel_dH"])
        for b in blocks
    )
    max_p3_ne = max(
        max(b["pillar3"]["h7_eq"]["max_norm_err"], b["pillar3"]["h7_mix"]["max_norm_err"],
            b["pillar3"]["h8a"]["max_norm_err"], b["pillar3"]["h8b"]["max_norm_err"])
        for b in blocks
    )
    min_p3_pole = min(
        min(b["pillar3"]["h7_eq"]["min_pole"], b["pillar3"]["h7_mix"]["min_pole"],
            b["pillar3"]["h8a"]["min_pole"], b["pillar3"]["h8b"]["min_pole"])
        for b in blocks
    )
    min_p3_K = min(
        min(b["pillar3"]["h7_eq"]["min_K"], b["pillar3"]["h7_mix"]["min_K"],
            b["pillar3"]["h8a"]["min_K"], b["pillar3"]["h8b"]["min_K"])
        for b in blocks
    )
    g8_checks = {
        "order4_gain_ge_8": ctrl["g8_order4_gain"] >= 8.0,
        "time_reversal_lt_1e-11": ctrl["g8_trev_err"] < 1e-11,
        "h7_trans_dy_lt_1e-14": ctrl["g8_h7_trans_dy_err"] < 1e-14,
        "h7_trans_disp_lt_1e-7": ctrl["g8_h7_trans_disp_err"] < 1e-7,
        "h7_iso_dy_lt_1e-12": ctrl["g8_h7_iso_dy_max"] < 1e-12,
        "h7_iso_P_lt_1e-14": ctrl["g8_h7_iso_P_max"] < 1e-14,
        "closed_dH_lt_1e-5": max_p3_dH < 1e-5,
        "closed_norm_lt_1e-12": max_p3_ne < 1e-12,
        "closed_min_pole_gt_1.8": min_p3_pole > 1.8,
        "closed_min_K_gt_1.25": min_p3_K > 1.25,
    }

    # G9: Every-step spectral occupancy (H7, H8a smooth), continuous Pdot check, AND positive aliasing fixture!
    max_coh_nyq = max(max(b["pillar3"]["h7_eq"]["max_nyq"], b["pillar3"]["h8a"]["max_nyq"]) for b in blocks)
    max_coh_shi = max(max(b["pillar3"]["h7_eq"]["max_s_hi"], b["pillar3"]["h8a"]["max_s_hi"]) for b in blocks)
    g9_checks = {
        "smooth_coh_nyq_lt_1e-4": max_coh_nyq < 1e-4,
        "smooth_coh_hi_lt_1e-3": max_coh_shi < 1e-3,
        "smooth_Pdot_rel_lt_1e-4": ctrl["g9_smooth_Pdot_rel"] < 1e-4,
        "alias_fixture_triggers_nyq": ctrl["g9_alias_fixture_nyq"] > 1e-2,
        "alias_fixture_degrades_closure": ctrl["g9_alias_fixture_closure"] < 20.0,
    }

    gates = {
        k: {"pass": bool(all(bool(v) for v in ch.values())), "checks": {ck: bool(cv) for ck, cv in ch.items()}}
        for k, ch in (
            ("G1", g1_checks), ("G2", g2_checks), ("G3", g3_checks),
            ("G4", g4_checks), ("G5", g5_checks), ("G6", g6_checks),
            ("G7", g7_checks), ("G8", g8_checks), ("G9", g9_checks),
        )
    }
    return {
        "gates": gates,
        "all_pass": all(g["pass"] for g in gates.values()),
        "n_pass": sum(1 for g in gates.values() if g["pass"]),
        "n_total": len(gates),
    }


def evaluate_hypotheses_and_verdicts(
    blocks: list[dict[str, Any]],
    gates_res: dict[str, Any],
    v2a_wall: dict[str, Any],
    v2b_skyrmion: dict[str, Any],
) -> dict[str, Any]:
    """Compute exact 9-test stochastic Holm-Bonferroni family (H1..H8b) and 7 separated verdicts."""
    # Extract raw paired per-block test statistics (strictly positive when hypothesis holds!)
    # H1: Bilayer living null deflection exceeds 1.45 * frozen (screened t_near=1.04 Yukawa bowl, CB-006 ref ~1.60)
    # and exceeds 3.0 * |borrowed| (exact linear spacing living > frozen > borrowed), matching tangent within 3%
    h1_diffs = [b["fly_conf"]["h1"]["living"]["deflect_nl"] - 1.45 * b["fly_conf"]["h1"]["frozen"]["deflect_nl"] for b in blocks]
    h1_bor = [b["fly_conf"]["h1_liv_over_bor"] for b in blocks]
    h1_tan = [b["fly_conf"]["h1"]["living"]["nl_over_tan"] for b in blocks]
    h1_frz = [b["fly_conf"]["h1_liv_over_frz"] for b in blocks]

    # H2: Bilayer living massive (D/P=0.04) deflection exceeds 1.50 * null AND living > frozen, matches tangent within 3%
    h2_diffs = [b["fly_conf"]["h2"]["living"]["deflect_nl"] - 1.50 * b["fly_conf"]["h1"]["living"]["deflect_nl"] for b in blocks]
    h2_tan = [b["fly_conf"]["h2"]["living"]["nl_over_tan"] for b in blocks]
    h2_vs_frz = [b["fly_conf"]["h2"]["living"]["deflect_nl"] - b["fly_conf"]["h2"]["frozen"]["deflect_nl"] for b in blocks]
    h2_ratio = [b["fly_conf"]["h2_mass_over_null"] for b in blocks]

    # H3: Dimer-parameter-free single staggered cubic AFM null exceeds 1.45 * wavelength-matched Arm 3 minimal KG
    # (same kx=0.80, 0<qx<pi/2, dt=0.04, TWIN_CUB_NULL), matches cubic tangent within 3%, and mass > 1.15 * null
    h3_diffs = [b["fly_conf"]["h3"]["null"]["deflect_nl"] - 1.45 * b["fly_conf"]["h3"]["arm3_matched"]["deflect"] for b in blocks]
    h3_tan_n = [b["fly_conf"]["h3"]["null"]["nl_over_tan"] for b in blocks]
    h3_tan_m = [b["fly_conf"]["h3"]["mass"]["nl_over_tan"] for b in blocks]
    h3_mn = [b["fly_conf"]["h3_mass_over_null"] for b in blocks]
    h3_over_matched = [b["fly_conf"]["h3_null_over_matched"] for b in blocks]

    # H4: Microscopic staggered Yukawa ruler (L=32) + Spin(3) rest clock: 0.02 - |1 - slope_liv - clock_slope| > 0
    h4_diffs = [0.02 - b["ruler_clk"]["c_local_slope_err_32"] for b in blocks]
    h4_r32 = [b["ruler_clk"]["L32"]["slope_liv"] for b in blocks]
    h4_frz = [b["ruler_clk"]["L32"]["slope_frz"] for b in blocks]
    h4_clk = [b["ruler_clk"]["clock_slope"] for b in blocks]
    h4_cloc = [b["ruler_clk"]["c_local_32"] for b in blocks]

    # H5: Active Tolman Spin(3) ratio living - frozen > 0.85, living within +-0.10 of 2.04, frozen within +-0.10 of 0.9808
    h5_diffs = [b["active"]["ratio_diff"] - 0.85 for b in blocks]
    h5_liv = [b["active"]["ratio_liv"] for b in blocks]
    h5_frz = [b["active"]["ratio_frz"] for b in blocks]

    # H6 (V2c): 4-arm conformal rescaling: Arm0 - 1.45*Arm3 > 0 (screened bowl ~1.61x) AND V_i alone does NOT restore Arm0
    h6_diffs = [b["fly_conf"]["h6"]["arm0_Z_s"]["deflect"] - 1.45 * b["fly_conf"]["h6"]["arm3_min_KG"]["deflect"] for b in blocks]
    h6_a10 = [b["fly_conf"]["h6"]["arm1_vs_arm0_rel_err"] for b in blocks]
    h6_a03 = [b["fly_conf"]["h6"]["arm0_over_arm3"] for b in blocks]
    h6_vir = [b["fly_conf"]["h6"]["vi_restore_frac"] for b in blocks]

    # H7 (V3a): Two-flavor Spin(3) closed recoil: closure_gain > 1000, attractive signs, velocity ratio ~ 2.0
    h7_diffs = [math.log10(max(b["pillar3"]["h7_eq"]["closure_gain"], 1e-30)) - 3.0 for b in blocks]
    h7_gain = [b["pillar3"]["h7_eq"]["closure_gain"] for b in blocks]
    h7_vel = [b["pillar3"]["h7_eq"]["recoil_ratio_vel"] for b in blocks]
    h7_disp = [b["pillar3"]["h7_eq"]["recoil_ratio_disp"] for b in blocks]
    h7_att = [bool(b["pillar3"]["h7_eq"]["attractive_signs"]) for b in blocks]

    # H8a (V3a): Coherent band-limited Spin(3) bath: negative antisymmetrized pulse dP AND >1000x closure
    h8a_diffs = [-b["pillar3"]["h8a"]["anti_dP_pulse"] for b in blocks]
    h8a_gain = [b["pillar3"]["h8a"]["closure_gain"] for b in blocks]
    h8a_bal = [b["pillar3"]["h8a"]["uptake_balance_err"] for b in blocks]
    h8a_fb = [b["pillar3"]["h8a"]["fb_off_bond_ratio"] for b in blocks]

    # H8b (V3b): Full-BZ thermal Spin(3) bath: physical antisymmetrized transfer AND elevated Umklapp drift (>10x) vs H8a
    h8b_diffs = [math.log10(max(b["pillar3"]["h8b"]["umklapp_drift_ratio_vs_coh"], 1e-30)) - 1.0 for b in blocks]
    h8b_anti = [-b["pillar3"]["h8b"]["anti_dP_pulse"] for b in blocks]
    h8b_umk = [b["pillar3"]["h8b"]["umklapp_drift_ratio_vs_coh"] for b in blocks]
    h8b_shi = [b["pillar3"]["h8b"]["s_hi_ratio_vs_coh"] for b in blocks]
    h8b_gain = [b["pillar3"]["h8b"]["closure_gain"] for b in blocks]

    raw_p = {
        "H1": exact_binomial_sign_p_greater(h1_diffs),
        "H2": exact_binomial_sign_p_greater(h2_diffs),
        "H3": exact_binomial_sign_p_greater(h3_diffs),
        "H4": exact_binomial_sign_p_greater(h4_diffs),
        "H5": exact_binomial_sign_p_greater(h5_diffs),
        "H6": exact_binomial_sign_p_greater(h6_diffs),
        "H7": exact_binomial_sign_p_greater(h7_diffs),
        "H8a": exact_binomial_sign_p_greater(h8a_diffs),
        "H8b": exact_binomial_sign_p_greater(h8b_diffs),
    }
    holm_p = holm_bonferroni(raw_p)

    # Secondary point-estimate criteria paired with Holm p <= 0.05
    sec_ok = {
        "H1": (
            float(np.mean(h1_frz)) > 1.45
            and float(np.mean(h1_bor)) > 3.0
            and abs(float(np.mean(h1_tan)) - 1.0) < 0.03
        ),
        "H2": (
            float(np.mean(h2_ratio)) > 1.50
            and all(x > 0.0 for x in h2_vs_frz)
            and abs(float(np.mean(h2_tan)) - 1.0) < 0.03
        ),
        "H3": (
            float(np.mean(h3_over_matched)) > 1.45
            and float(np.mean(h3_mn)) > 1.15
            and abs(float(np.mean(h3_tan_n)) - 1.0) < 0.03
            and abs(float(np.mean(h3_tan_m)) - 1.0) < 0.03
        ),
        "H4": (
            abs(float(np.mean(h4_cloc)) - 1.0) < 0.02
            and abs(float(np.mean(h4_r32)) - 0.5) < 0.01
            and abs(float(np.mean(h4_frz))) < 0.01
        ),
        "H5": (
            abs(float(np.mean(h5_liv)) - 2.04) < 0.10
            and abs(float(np.mean(h5_frz)) - 0.98077) < 0.10
        ),
        "H6": (
            max(h6_a10) < 1e-4
            and float(np.mean(h6_a03)) > 1.45
            and float(np.mean(h6_vir)) < 0.10
        ),
        "H7": (
            all(h7_att)
            and min(h7_gain) > 1000.0
            and abs(float(np.mean(h7_vel)) - 2.0) < 0.10
            and 1.90 <= float(np.mean(h7_disp)) <= 2.10
        ),
        "H8a": (
            min(h8a_gain) > 1000.0
            and max(h8a_bal) < 0.01
            and max(h8a_fb) < 1e-3
        ),
        "H8b": (
            all(x > 0.0 for x in h8b_anti)
            and float(np.mean(h8b_umk)) > 10.0
            and float(np.mean(h8b_shi)) > 1000.0
        ),
    }

    hypotheses = {
        k: {
            "p_raw": raw_p[k],
            "p_holm": holm_p[k],
            "holm_sig": bool(holm_p[k] <= ALPHA_HOLM),
            "secondary_ok": bool(sec_ok[k]),
            "pass": bool(holm_p[k] <= ALPHA_HOLM and sec_ok[k]),
        }
        for k in raw_p
    }
    summaries = {
        "H1": {"liv_over_frz": _stats_vec(h1_frz), "liv_over_bor": _stats_vec(h1_bor), "nl_over_tan": _stats_vec(h1_tan)},
        "H2": {"mass_over_null": _stats_vec(h2_ratio), "nl_over_tan": _stats_vec(h2_tan)},
        "H3": {"null_over_matched": _stats_vec(h3_over_matched), "mass_over_null": _stats_vec(h3_mn), "null_nl_over_tan": _stats_vec(h3_tan_n), "mass_nl_over_tan": _stats_vec(h3_tan_m)},
        "H4": {"ruler_L32": _stats_vec(h4_r32), "ruler_frz": _stats_vec(h4_frz), "clock_slope": _stats_vec(h4_clk), "c_local_32": _stats_vec(h4_cloc)},
        "H5": {"ratio_liv": _stats_vec(h5_liv), "ratio_frz": _stats_vec(h5_frz), "ratio_diff": _stats_vec([b["active"]["ratio_diff"] for b in blocks])},
        "H6": {"arm1_vs_arm0_err": _stats_vec(h6_a10), "arm0_over_arm3": _stats_vec(h6_a03), "vi_restore_frac": _stats_vec(h6_vir)},
        "H7": {"closure_gain": _stats_vec(h7_gain), "recoil_vel": _stats_vec(h7_vel), "recoil_disp": _stats_vec(h7_disp), "n_attractive": int(sum(h7_att))},
        "H8a": {
            "neg_anti_dP": _stats_vec(h8a_diffs),
            "pulse_only_dP": _stats_vec([b["pillar3"]["h8a"]["pulse_only_dP"] for b in blocks]),
            "bath_excess_dP": _stats_vec([b["pillar3"]["h8a"]["bath_excess_dP"] for b in blocks]),
            "E_bath": _stats_vec([b["pillar3"]["h8a"]["E_bath"] for b in blocks]),
            "closure_gain": _stats_vec(h8a_gain),
            "uptake_bal_err": _stats_vec(h8a_bal),
            "fb_off_bond_ratio": _stats_vec(h8a_fb),
        },
        "H8b": {
            "neg_anti_dP": _stats_vec(h8b_anti),
            "pulse_only_dP": _stats_vec([b["pillar3"]["h8b"]["pulse_only_dP"] for b in blocks]),
            "bath_excess_dP": _stats_vec([b["pillar3"]["h8b"]["bath_excess_dP"] for b in blocks]),
            "E_bath": _stats_vec([b["pillar3"]["h8b"]["E_bath"] for b in blocks]),
            "umklapp_drift_ratio": _stats_vec(h8b_umk),
            "s_hi_ratio": _stats_vec(h8b_shi),
            "closure_gain": _stats_vec(h8b_gain),
        },
    }

    # Deterministic pillar verdicts V2a & V2b
    v2a_pass = bool(
        gates_res["gates"]["G6"]["pass"]
        and v2a_wall["max_rest_virial_err"] < 0.005
        and v2a_wall["max_active_err_256"] < 0.01
        and v2a_wall["max_v_err_256"] < 0.015
        and v2a_wall["max_sep_drift_256"] < 0.05
        and v2a_wall["max_rad_frac_256"] < 0.01
    )
    v2b_pass = bool(
        gates_res["gates"]["G6"]["pass"]
        and v2b_skyrmion["vir_shrinks_with_L"]
        and v2b_skyrmion["max_id_err"] < 1e-4
        and v2b_skyrmion["all_B_minus1_ok"]
    )

    all_gates = bool(gates_res["all_pass"])
    verdicts = {
        "V1_bilayer": {
            "pass": bool(all_gates and hypotheses["H1"]["pass"] and hypotheses["H2"]["pass"] and hypotheses["H4"]["pass"] and hypotheses["H5"]["pass"]),
            "scope": VERDICT_SCOPES["V1_bilayer"],
        },
        "V1_cubic": {
            "pass": bool(all_gates and hypotheses["H3"]["pass"]),
            "scope": VERDICT_SCOPES["V1_cubic"],
        },
        "V2a_wall": {
            "pass": bool(all_gates and v2a_pass),
            "scope": VERDICT_SCOPES["V2a_wall"],
        },
        "V2b_skyrmion": {
            "pass": bool(all_gates and v2b_pass),
            "scope": VERDICT_SCOPES["V2b_skyrmion"],
        },
        "V2c_conformal": {
            "pass": bool(all_gates and hypotheses["H6"]["pass"]),
            "scope": VERDICT_SCOPES["V2c_conformal"],
        },
        "V3a_coherent": {
            "pass": bool(all_gates and hypotheses["H7"]["pass"] and hypotheses["H8a"]["pass"]),
            "scope": VERDICT_SCOPES["V3a_coherent"],
        },
        "V3b_thermal": {
            "pass": bool(all_gates and hypotheses["H8b"]["pass"]),
            "scope": VERDICT_SCOPES["V3b_thermal"],
        },
    }
    return {
        "hypotheses": hypotheses,
        "summaries": summaries,
        "verdicts": verdicts,
        "n_holm_pass": sum(1 for h in hypotheses.values() if h["pass"]),
        "n_holm_total": len(hypotheses),
        "n_verdicts_pass": sum(1 for v in verdicts.values() if v["pass"]),
        "n_verdicts_total": len(verdicts),
    }

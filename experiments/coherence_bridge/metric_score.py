"""CB-006 per-block hypothesis metrics, single 10-test Holm-Bonferroni family (H1-H10),
and three separated gate-coupled verdicts with explicit honest scope labels."""
from __future__ import annotations

import math
from typing import Any

import numpy as np

ALPHA = 0.05

SCOPE_LABELS = {
    "constitutive_inertia_scope": "CONSTITUTIVE_DUAL_SUFFICIENT_UNIQUE_WITH_FIXED_RUNG_AND_LINEAR_BOND_MICROSCOPIC_ORIGIN_OPEN",
    "wave_operator_scope": "LOCAL_DISPERSION_METRIC_EQUIVALENT_WEIGHTED_KG_Z_EQ_S_MINIMAL_COUPLING_OPEN",
    "active_mass_scope": "TOLMAN_LIKE_MATTER_SECTOR_ACTIVE_COUPLING_SELF_BOUND_LAUE_STRESS_OPEN",
    "momentum_scope": "LOW_UMKLAPP_SPECTRAL_CLOSURE_INCLUDING_KINETIC_FLOW_B_RESIDUAL",
    "microscopic_hamiltonian_spin_bath_closure": "EFFECTIVE_FREE_ENERGY_CLOSED_MICROSCOPIC_SPIN_INERTIA_OPEN",
}


def binom_upper_tail(k: int, n: int) -> float:
    """Exact one-sided sign-test p-value P(Bin(n, 0.5) >= k)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    total = sum(math.comb(n, i) for i in range(k, n + 1))
    return float(total) / float(2 ** n)


def holm_adjust(pvals: dict[str, float]) -> dict[str, float]:
    """Exact step-down Holm-Bonferroni adjusted p-values preserving keys."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, float] = {}
    running_max = 0.0
    for idx, (k, p) in enumerate(items):
        adj = min(1.0, (m - idx) * p)
        running_max = max(running_max, adj)
        out[k] = float(running_max)
    return out


def _stat_summary(vals: list[float]) -> dict[str, float]:
    arr = np.array(vals, dtype=np.float64)
    return {
        "mean": float(np.mean(arr)),
        "sd": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def compute_block_metrics(block: dict[str, Any], clk_exact_ratio: float) -> dict[str, Any]:
    """Compute exact per-block observables and boolean win flags for H1-H10."""
    cal = block["calib"]
    fly = block["flying"]
    ff = block["freefall"]
    clk = block["clocks"]
    rul = block["ruler"]
    act = block["active_tolman"]
    cl = block["closed_recoil"]

    # H1: Intrinsic fixed-beta microscopic 3D XY thermal helicity exponent 0.10 < delta_XY_fixed_beta < 0.60
    delta_xy = float(cal["delta_XY_fixed_beta"])
    delta_xy_eq = float(cal["delta_XY_eq_path"])
    h1_win = bool(0.10 < delta_xy < 0.60)

    # H2: Null dual enhanced bending (> 1.50x lapse) & exact discrete Born_dual match (< 3%)
    fn = fly["null"]
    null_daP_dual = float(fn["dual"]["daP"])
    null_daP_lapse = float(fn["lapse"]["daP"])
    null_daP_bd = float(fn["born_dual"]["daP"])
    null_ratio_daP = float(null_daP_dual / null_daP_lapse) if abs(null_daP_lapse) > 1e-30 else 0.0
    null_bd_err = float(abs(null_daP_dual - null_daP_bd) / max(abs(null_daP_bd), 1e-30))
    null_dT18_ratio = float(fn["dual"]["dT18"] / fn["lapse"]["dT18"]) if abs(fn["lapse"]["dT18"]) > 1e-30 else 0.0
    h2_win = bool(null_daP_dual < 0.0 and null_ratio_daP > 1.50 and null_bd_err < 0.03 and fn["dual"]["dT18"] > 0.0)

    # H3: Flying massive matched-speed WEP (< 5%) + exact Born_dual match (< 3%) + > 1.20x Born_lapse
    fl = fly["mass_light"]
    fh = fly["mass_heavy"]
    ml_d, mh_d = float(fl["dual"]["daP"]), float(fh["dual"]["daP"])
    ml_bd, mh_bd = float(fl["born_dual"]["daP"]), float(fh["born_dual"]["daP"])
    ml_bl, mh_bl = float(fl["born_lapse"]["daP"]), float(fh["born_lapse"]["daP"])
    wep_fly_diff = float(abs(ml_d - mh_d) / max(abs(0.5 * (ml_d + mh_d)), 1e-30))
    mass_bd_err = max(
        abs(ml_d - ml_bd) / max(abs(ml_bd), 1e-30),
        abs(mh_d - mh_bd) / max(abs(mh_bd), 1e-30),
    )
    mass_over_lapse = min(ml_d / ml_bl, mh_d / mh_bl) if (abs(ml_bl) > 1e-30 and abs(mh_bl) > 1e-30) else 0.0
    h3_win = bool(wep_fly_diff < 0.05 and mass_bd_err < 0.03 and mass_over_lapse > 1.20)

    # H4: Opposite-sign massive transit flip (mass_heavy): lapse strictly EARLY (<0), dual strictly LATE (>0) at BOTH +12 & +18
    h_l12, h_l18 = float(fh["lapse"]["dT12"]), float(fh["lapse"]["dT18"])
    h_d12, h_d18 = float(fh["dual"]["dT12"]), float(fh["dual"]["dT18"])
    h4_win = bool(h_l12 < 0.0 and h_l18 < 0.0 and h_d12 > 0.0 and h_d18 > 0.0)

    # H5: Resting free-fall WEP (< 2%) & universal lapse match on BOTH light & heavy drops (< 3%)
    ff_d, ff_l = ff["dual"], ff["lapse"]
    ff_err_m1 = float(abs(ff_d["a_m1"] - ff_l["a_m1"]) / max(abs(ff_l["a_m1"]), 1e-30))
    ff_err_m2 = float(abs(ff_d["a_m2"] - ff_l["a_m2"]) / max(abs(ff_l["a_m2"]), 1e-30))
    ff_dual_vs_lapse = max(ff_err_m1, ff_err_m2)
    h5_win = bool(ff_d["a_m1"] < 0.0 and ff_d["a_m2"] < 0.0 and ff_d["wep_rel_diff"] < 0.02 and ff_dual_vs_lapse < 0.03)

    # H6: Fixed-coordinate 11^3 cavity clocks split to (1+fA)/(1+fB) = 1.3992 in dual (< 3%) vs 1.000 in lapse (< 6%)
    clk_d_rat = float(clk["dual"]["split_ratio"])
    clk_l_rat = float(clk["lapse"]["split_ratio"])
    clk_d_err = abs(clk_d_rat - clk_exact_ratio) / clk_exact_ratio
    clk_l_err = abs(clk_l_rat - 1.0)
    h6_win = bool(clk_d_err < 0.03 and clk_l_err < 0.06 and (clk_d_rat - clk_l_rat) > 0.30)

    # H7: Independent physical Yukawa-screening ruler contracts in dual (slope ~ exact lattice 0.496 vs 0 in lapse)
    #     AND dividing c_coord by (ell_ruler * w_rest) restores c_local = 1.000 (residual < 2% of fixed-coord shift!)
    rd, rl = rul["dual"], rul["lapse"]
    ruler_slope_d = float(rd["slope_ruler"])
    ruler_slope_l = float(rl["slope_ruler"])
    ruler_exact_d = float(rd["exact_lat_ruler_slope"])
    c_fixed_slope_d = float(rd["slope_c_fixed"])
    c_local_slope_d = float(rd["slope_c_local"])
    local_restoration_frac = abs(c_local_slope_d) / max(abs(c_fixed_slope_d), 1e-30)
    bowl_ruler_d = float(rul["bowl_local_ruler"]["dual"]["frac_contraction"])
    bowl_ruler_l = float(rul["bowl_local_ruler"]["lapse"]["frac_contraction"])
    h7_win = bool(
        abs(ruler_slope_d - ruler_exact_d) / ruler_exact_d < 0.03
        and abs(ruler_slope_l) < 0.01
        and abs(c_fixed_slope_d - 0.5) < 0.03
        and local_restoration_frac < 0.02
        and bowl_ruler_d < bowl_ruler_l < 0.0
    )

    # H8: Unpinned Tolman-like active coupling in live 3D XY + CLR (bound clocks A/B + wall-free rad/heavy!)
    clk_act_d = float(act["clk_dual_ratio_total"])
    clk_act_l = float(act["clk_lapse_ratio_total"])
    wf_act_d = float(act["wf_dual_ratio"])
    wf_act_l = float(act["wf_lapse_ratio"])
    h8_win = bool(
        clk_act_d > 1.25 and abs(clk_act_d - clk_exact_ratio) / clk_exact_ratio < 0.12
        and abs(clk_act_l - 1.0) < 0.12
        and wf_act_d > 1.55 and abs(wf_act_l - 1.0) < 0.15
    )

    # H9: Collapse-free living susceptibility amplification (t_near=1.04 vs t_far=1.25, > 1.50x, zero collapse!)
    amp_nf = float(act["near_over_far_amp_total"])
    amp_nf_loc = float(act["near_over_far_amp_loc"])
    h9_win = bool(amp_nf > 1.50 and act["clkA_dual"]["min_K_live"] > 1.25 and act["clkA_far"]["min_K_live"] > 1.25)

    # H10: Autonomous closed 3-flow Yoshida-4 2:1 recoil + field-momentum closure (> 1000x, < 1e-4)
    #      AND independent mixed-composition closure (> 1000x, < 1e-4) above explicit non-trivial denominator guards
    ceq, cmx = cl["equal_comp"], cl["mixed_comp"]
    h10_win = bool(
        ceq["attractive_signs"]
        and abs(ceq["recoil_ratio_abs"] - 2.0) < 0.03
        and abs(ceq["vel_recoil_ratio_abs"] - 2.0) < 0.02
        and ceq["max_P_individual"] > 2e-8
        and ceq["max_P_mat_imbalance"] > 1e-11
        and ceq["closure_gain"] > 1000.0
        and ceq["norm_closed_residual"] < 1e-4
        and cmx["attractive_signs"]
        and cmx["max_P_individual"] > 2e-8
        and cmx["max_P_mat_imbalance"] > 5e-9
        and cmx["closure_gain"] > 1000.0
        and cmx["norm_closed_residual"] < 1e-4
    )

    return {
        "block": int(block["block"]),
        "metrics": {
            "delta_XY_fixed_beta": delta_xy,
            "delta_XY_eq_path": delta_xy_eq,
            "null_daP_dual": null_daP_dual,
            "null_daP_lapse": null_daP_lapse,
            "null_daP_dual_over_lapse": null_ratio_daP,
            "null_daP_born_dual_err": null_bd_err,
            "null_dT18_dual_over_lapse": null_dT18_ratio,
            "wep_fly_rel_diff": wep_fly_diff,
            "mass_born_dual_err": float(mass_bd_err),
            "mass_dual_over_born_lapse": float(mass_over_lapse),
            "heavy_dT12_lapse": h_l12,
            "heavy_dT18_lapse": h_l18,
            "heavy_dT12_dual": h_d12,
            "heavy_dT18_dual": h_d18,
            "ff_wep_rel_diff_dual": float(ff_d["wep_rel_diff"]),
            "ff_dual_vs_lapse_err": ff_dual_vs_lapse,
            "clk_dual_split_ratio": clk_d_rat,
            "clk_lapse_split_ratio": clk_l_rat,
            "ruler_slope_dual": ruler_slope_d,
            "ruler_slope_lapse": ruler_slope_l,
            "ruler_c_fixed_slope_dual": c_fixed_slope_d,
            "ruler_c_local_slope_dual": c_local_slope_d,
            "ruler_bowl_contraction_dual": bowl_ruler_d,
            "ruler_bowl_contraction_lapse": bowl_ruler_l,
            "act_clk_dual_ratio": clk_act_d,
            "act_clk_lapse_ratio": clk_act_l,
            "act_wf_dual_ratio": wf_act_d,
            "act_wf_lapse_ratio": wf_act_l,
            "act_wf_dual_Kg_ratio": float(act["wf_dual_Kg_ratio"]),
            "near_over_far_amp_total": amp_nf,
            "near_over_far_amp_loc": amp_nf_loc,
            "closed_eq_recoil_ratio": float(ceq["recoil_ratio_abs"]),
            "closed_eq_closure_gain": float(ceq["closure_gain"]),
            "closed_eq_norm_res": float(ceq["norm_closed_residual"]),
            "closed_mix_closure_gain": float(cmx["closure_gain"]),
            "closed_mix_norm_res": float(cmx["norm_closed_residual"]),
        },
        "wins": {
            "H1_helicity_partial_gamma": h1_win,
            "H2_null_dual_bending_and_tangent": h2_win,
            "H3_flying_massive_wep_and_dual_tangent": h3_win,
            "H4_opposite_sign_massive_transit_flip": h4_win,
            "H5_resting_freefall_wep_and_lapse": h5_win,
            "H6_coord_cavity_clock_split": h6_win,
            "H7_physical_yukawa_ruler_and_local_c": h7_win,
            "H8_tolman_active_coupling_bound_and_free": h8_win,
            "H9_collapse_free_living_amplification": h9_win,
            "H10_closed_3flow_recoil_and_closure": h10_win,
        },
    }


def summarize_study(
    block_scores: list[dict[str, Any]],
    gates: dict[str, bool],
) -> dict[str, Any]:
    """Aggregate all blocks into exact 10-test Holm family and three gate-coupled verdicts."""
    n = len(block_scores)
    h_keys = list(block_scores[0]["wins"].keys())
    wins = {k: sum(1 for b in block_scores if b["wins"][k]) for k in h_keys}
    raw_p = {k: binom_upper_tail(wins[k], n) for k in h_keys}
    holm_p = holm_adjust(raw_p)
    holm_pass = {k: bool(holm_p[k] < ALPHA) for k in h_keys}

    metric_keys = list(block_scores[0]["metrics"].keys())
    metric_stats = {mk: _stat_summary([b["metrics"][mk] for b in block_scores]) for mk in metric_keys}

    # Three strictly separated verdicts gated only by relevant gates (shared G1, G2, G3 + pillar-specific)
    g_shared = bool(gates["G1_engine_and_primitives"] and gates["G2_living_fixed_points_and_stability"] and gates["G3_calibration_and_helicity"])
    v1_gates = g_shared
    v2_gates = bool(g_shared and gates["G5_flying_probe_controls"] and gates["G6_clock_and_ruler_controls"])
    v3_gates = bool(g_shared and gates["G4_active_euler_and_jump_work"] and gates["G7_active_ablation_and_scaling"]
                    and gates["G8_closed_yoshida4_integrity"] and gates["G9_kinetic_and_potential_momentum_closure"])

    v1_h = holm_pass["H1_helicity_partial_gamma"]
    v2_h = all(holm_pass[k] for k in (
        "H2_null_dual_bending_and_tangent",
        "H3_flying_massive_wep_and_dual_tangent",
        "H4_opposite_sign_massive_transit_flip",
        "H5_resting_freefall_wep_and_lapse",
        "H6_coord_cavity_clock_split",
        "H7_physical_yukawa_ruler_and_local_c",
    ))
    v3_h = all(holm_pass[k] for k in (
        "H8_tolman_active_coupling_bound_and_free",
        "H9_collapse_free_living_amplification",
        "H10_closed_3flow_recoil_and_closure",
    ))

    def _verdict_str(g_ok: bool, h_ok: bool) -> str:
        if not g_ok:
            return "PRE_ADMISSION_HOLD"
        return "PASS" if h_ok else "FAIL"

    return {
        "n_blocks": n,
        "alpha": ALPHA,
        "gates": gates,
        "all_gates_pass": all(gates.values()),
        "wins": wins,
        "raw_p": raw_p,
        "holm_p": holm_p,
        "holm_pass": holm_pass,
        "n_holm_pass": sum(1 for v in holm_pass.values() if v),
        "verdicts": {
            "V1_microscopic_xy_helicity_audit": _verdict_str(v1_gates, v1_h),
            "V2_constitutive_living_inertia_geometry_and_rulers": _verdict_str(v2_gates, v2_h),
            "V3_unpinned_tolman_active_and_closed_3flow_closure": _verdict_str(v3_gates, v3_h),
        },
        "scope_labels": SCOPE_LABELS,
        "metric_stats": metric_stats,
    }

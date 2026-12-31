"""CB-009 decoupled gate evaluation, per-pillar exact binomial sign tests, and Holm-Bonferroni verdicts.

Decoupled Gate Architecture (learned from CB-008):
  - `G0_global`: Bessel accuracy, ALL sampler calls' slice-solver integrity (`bad_bracket == 0`,
    `iter_cap == 0`, `max_root_err < 1e-10`), `ActiveGravityControl.lean` verification, finite fields.
  - `G1_antibowl`      -> gates ONLY `V1_thermal_antibowl` (H1, H2a, H2b, H3)
  - `G2_shield_steer`  -> gates ONLY `V2_skyrmion_shield_steer` (H4a, H4b, H5, H6)
  - `G3_live_pacing`   -> gates ONLY `V3_live_3d_pacing` (H7a, H7b, H8)

Each pillar family uses exact one-sided binomial sign tests (ties counted as non-successes) with
Holm-Bonferroni adjustment at `α = 0.05` separately per pillar family (explicitly reported as
per-pillar family-wise error control, NOT experiment-wide pooling across unrelated discoveries).
"""
from __future__ import annotations

import math
from typing import Any

import numpy as np

from ctrl_controls import PACE_B_L2, PACE_M_TOT, PACE_N_TRANS, PACE_TOTAL_STEPS, PACE_U_BURST

ALPHA = 0.05


def _exact_binom_ge(k: int, n: int) -> float:
    """Exact one-sided p-value P(Bin(n, 0.5) >= k)."""
    if n <= 0:
        return 1.0
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    tot = 0
    for j in range(k, n + 1):
        tot += math.comb(n, j)
    return float(tot / (2 ** n))


def _holm_adjust(pvals: dict[str, float]) -> dict[str, float]:
    """Step-down Holm-Bonferroni adjusted p-values for a named hypothesis family."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, float] = {}
    running_max = 0.0
    for idx, (name, pv) in enumerate(items):
        adj = min(1.0, pv * float(m - idx))
        running_max = max(running_max, adj)
        out[name] = float(running_max)
    return out


def _is_finite_tree(obj: Any) -> bool:
    if isinstance(obj, bool):
        return True
    if isinstance(obj, (int, str)) or obj is None:
        return True
    if isinstance(obj, float):
        return math.isfinite(obj)
    if isinstance(obj, dict):
        return all(_is_finite_tree(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return all(_is_finite_tree(v) for v in obj)
    return True


def _stats_arr(vals: list[float | None]) -> dict[str, float | int | None]:
    clean = [float(v) for v in vals if v is not None and math.isfinite(float(v))]
    n = len(clean)
    if n == 0:
        return {"mean": None, "sd": None, "se": None, "min": None, "max": None, "n_valid": 0}
    arr = np.asarray(clean, dtype=np.float64)
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    return {
        "mean": mean,
        "sd": sd,
        "se": float(sd / math.sqrt(n)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "n_valid": n,
    }


def _score_family(
    n_blocks: int,
    hyp_defs: list[tuple[str, list[bool], list[float]]],
    alpha: float = ALPHA,
) -> dict[str, Any]:
    raw_p = {}
    rows = {}
    for name, flags, margins in hyp_defs:
        # Strict sign test: ties or non-finite values count as non-successes
        k = int(sum(1 for f in flags if bool(f)))
        pv = _exact_binom_ge(k, n_blocks)
        raw_p[name] = pv
        rows[name] = {
            "k": k,
            "n": n_blocks,
            "p_raw": pv,
            "margin_stats": _stats_arr(margins),
        }
    holm_p = _holm_adjust(raw_p)
    for name in rows:
        rows[name]["p_holm"] = holm_p[name]
        rows[name]["pass_holm"] = bool(holm_p[name] < alpha)
    return rows


def evaluate_cb009(
    blocks: list[dict[str, Any]],
    deterministic: dict[str, Any],
    lean_info: dict[str, Any],
) -> dict[str, Any]:
    """Recompute all decoupled gates, per-pillar Holm-adjusted sign tests, and verdicts from raw blocks."""
    n = len(blocks)

    # ------------------------------------------------------------------
    # G0_global: Core numerical, slice-solver (ALL calls), Lean & finiteness
    # ------------------------------------------------------------------
    all_slice_diags = [deterministic["slice_diag"]]
    for b in blocks:
        all_slice_diags.append(b["calib"]["slice_diag"])
        all_slice_diags.append(b["pillar1_antibowl"]["slice_diag"])
        all_slice_diags.append(b["pillar2_skyrmion_control"]["slice_diag"])
        all_slice_diags.append(b["pillar3_live_pacing"]["slice_diag"])

    total_slice_calls = int(sum(int(d["n_calls"]) for d in all_slice_diags))
    total_bad_bracket = int(sum(int(d["n_bad_bracket"]) for d in all_slice_diags))
    total_iter_cap = int(sum(int(d["n_iter_cap"]) for d in all_slice_diags))
    max_root_err = float(max((float(d["max_root_err"]) for d in all_slice_diags), default=0.0))
    max_slice_w_err = float(max(float(t["abs_err_w"]) for t in deterministic["slice_tests"]))
    max_slice_w2_err = float(max(float(t["abs_err_w2"]) for t in deterministic["slice_tests"]))
    max_fp_res = float(max(
        max(b["calib"]["near"]["fixed_point_residual"], b["calib"]["far"]["fixed_point_residual"])
        for b in blocks
    ))
    all_finite = _is_finite_tree(deterministic) and all(
        _is_finite_tree(b["calib"])
        and _is_finite_tree(b["pillar1_antibowl"])
        and _is_finite_tree(b["pillar2_skyrmion_control"])
        and _is_finite_tree(b["pillar3_live_pacing"])
        for b in blocks
    )

    G0_checks = {
        "bessel_R_ok": bool(deterministic["bessel_max_R_err"] < 1e-13),
        "bessel_F_ok": bool(deterministic["bessel_max_F_err"] < 1e-13),
        "slice_moments_ok": bool(max_slice_w_err < 1.5e-2 and max_slice_w2_err < 1.5e-2),
        "slice_all_calls_zero_bad": bool(total_bad_bracket == 0 and total_iter_cap == 0 and max_root_err < 1e-10),
        "calib_fixed_point_ok": bool(max_fp_res < 1e-12),
        "lean_companion_ok": bool(lean_info.get("ok", False)),
        "all_finite": bool(all_finite),
    }
    G0_global = bool(all(G0_checks.values()))

    # ------------------------------------------------------------------
    # G1_antibowl: Pillar 1 integrity + ensemble-mean stationarity
    # ------------------------------------------------------------------
    p1_near_dK = [b["pillar1_antibowl"]["near"]["dK_tot"] for b in blocks]
    p1_far_dK = [b["pillar1_antibowl"]["far"]["dK_tot"] for b in blocks]
    p1_near_h1 = [b["pillar1_antibowl"]["near"]["dK_h1"] for b in blocks]
    p1_near_h2 = [b["pillar1_antibowl"]["near"]["dK_h2"] for b in blocks]
    p1_far_h1 = [b["pillar1_antibowl"]["far"]["dK_h1"] for b in blocks]
    p1_far_h2 = [b["pillar1_antibowl"]["far"]["dK_h2"] for b in blocks]
    p1_core_h1 = [b["pillar1_antibowl"]["near"]["dK_core_h1"] for b in blocks]
    p1_core_h2 = [b["pillar1_antibowl"]["near"]["dK_core_h2"] for b in blocks]
    p1_core_m = [b["pillar1_antibowl"]["near"]["dK_core"] for b in blocks]

    p1_stat_near = float(abs(np.mean(p1_near_h2) - np.mean(p1_near_h1)) / max(abs(np.mean(p1_near_dK)), 0.1))
    p1_stat_far = float(abs(np.mean(p1_far_h2) - np.mean(p1_far_h1)) / max(abs(np.mean(p1_far_dK)), 0.05))
    p1_stat_core = float(abs(np.mean(p1_core_h2) - np.mean(p1_core_h1)) / max(abs(np.mean(p1_core_m)), 0.1))
    p1_min_K = float(min(min(b["pillar1_antibowl"]["near"]["min_K_ratio"], b["pillar1_antibowl"]["far"]["min_K_ratio"]) for b in blocks))
    p1_max_K = float(max(b["pillar1_antibowl"]["near"]["max_K_ratio"] for b in blocks))
    p1_min_s_center = float(min(b["pillar1_antibowl"]["s_center_mean"] for b in blocks))
    p1_max_dH = float(max(
        max(b["pillar1_antibowl"]["bending_full"]["max_dH"], b["pillar1_antibowl"]["bending_ext6"]["max_dH"])
        for b in blocks
    ))
    p1_max_ne = float(max(
        max(b["pillar1_antibowl"]["bending_full"]["max_norm_err"], b["pillar1_antibowl"]["bending_ext6"]["max_norm_err"])
        for b in blocks
    ))
    p1_max_cg = float(max(
        max(b["pillar1_antibowl"]["constitutive_clock_rod"]["L24"]["max_cg_res"],
            b["pillar1_antibowl"]["constitutive_clock_rod"]["L32"]["max_cg_res"])
        for b in blocks
    ))

    G1_checks = {
        "collapse_free_stiffening": bool(p1_min_K > 0.90 and p1_max_K > 1.02 and p1_max_K < 1.25 and p1_min_s_center > 1.015),
        "ensemble_stationarity_ok": bool(p1_stat_near < 0.15 and p1_stat_far < 0.15 and p1_stat_core < 0.15),
        "wavepacket_energy_norm_ok": bool(p1_max_dH < 1e-4 and p1_max_ne < 1e-10),
        "ruler_cg_ok": bool(p1_max_cg < 1e-10),
    }
    G1_antibowl = bool(all(G1_checks.values()))

    # ------------------------------------------------------------------
    # G2_shield_steer: Pillar 2 integrity + non-cancelling-scale stationarity
    # ------------------------------------------------------------------
    sky_B_ok = bool(deterministic["skyrmion_canonical"].get("all_B_minus_one", False)) and (
        abs(float(deterministic["skyrmion_canonical"]["B_num"]) + 1.0) < 1e-12
    )
    p2_arm_names = ("sky_only", "cooler_only", "sink_only", "sky_cloak", "sky_overcool", "sky_bal", "sky_excess", "dip_plus", "dip_minus")
    p2_min_K = float(min(b["pillar2_skyrmion_control"]["arms"][a]["min_K_ratio"] for b in blocks for a in p2_arm_names))
    p2_max_K = float(max(b["pillar2_skyrmion_control"]["arms"][a]["max_K_ratio"] for b in blocks for a in p2_arm_names))
    p2_max_dH = float(max(b["pillar2_skyrmion_control"]["max_dH"] for b in blocks))
    p2_max_ne = float(max(b["pillar2_skyrmion_control"]["max_norm_err"] for b in blocks))
    p2_min_sky_b7 = float(min(b["pillar2_skyrmion_control"]["b7_primary"]["sky_only"] for b in blocks))

    # Prespecified non-cancelling scales for ensemble-mean half-window stationarity
    sky_dK_scale = max(abs(float(np.mean([b["pillar2_skyrmion_control"]["arms"]["sky_only"]["dK_tot"] for b in blocks]))), 0.1)
    dip_odd_scale = max(abs(float(np.mean([b["pillar2_skyrmion_control"]["arms"]["dip_plus"]["dK_dip_odd"] for b in blocks]))), 0.5)
    p2_stat_by_arm: dict[str, dict[str, float]] = {}
    p2_stat_max = 0.0
    for a in ("sky_only", "cooler_only", "sink_only", "sky_cloak", "sky_overcool", "sky_bal", "sky_excess"):
        h1 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_h1"] for b in blocks]))
        h2 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_h2"] for b in blocks]))
        c1 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_core_h1"] for b in blocks]))
        c2 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_core_h2"] for b in blocks]))
        s1 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_shell_h1"] for b in blocks]))
        s2 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_shell_h2"] for b in blocks]))
        r_tot = abs(h2 - h1) / sky_dK_scale
        r_core = abs(c2 - c1) / sky_dK_scale
        r_shell = abs(s2 - s1) / sky_dK_scale
        p2_stat_by_arm[a] = {"dK_tot_rel": r_tot, "dK_core_rel": r_core, "dK_shell_rel": r_shell}
        p2_stat_max = max(p2_stat_max, r_tot, r_core, r_shell)
    for a in ("dip_plus", "dip_minus"):
        dh1 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_dip_odd_h1"] for b in blocks]))
        dh2 = float(np.mean([b["pillar2_skyrmion_control"]["arms"][a]["dK_dip_odd_h2"] for b in blocks]))
        r_odd = abs(dh2 - dh1) / dip_odd_scale
        p2_stat_by_arm[a] = {"dK_dip_odd_rel": r_odd}
        p2_stat_max = max(p2_stat_max, r_odd)

    pc = deterministic["profile_checks"]
    G2_checks = {
        "skyrmion_baryon_ok": sky_B_ok,
        "collapse_free_all_arms": bool(p2_min_K > 0.85 and p2_max_K < 1.15),
        "ensemble_stationarity_ok": bool(p2_stat_max < 0.15),
        "zero_monopole_dipole_and_bal_ok": bool(abs(pc["dip_sum"]) < 1e-12 and abs(pc["bal_sum_dbeta"]) < 1e-12),
        "excess_gamma_gt_Th_over_Tc": bool(pc["Th_over_Tc_excess"] < 1.15),
        "resolved_attractive_sky_b7": bool(p2_min_sky_b7 > 1e-5),
        "wavepacket_energy_norm_ok": bool(p2_max_dH < 1e-4 and p2_max_ne < 1e-10),
    }
    G2_shield_steer = bool(all(G2_checks.values()))

    # ------------------------------------------------------------------
    # G3_live_pacing: Pillar 3 integrity (exact 700 steps, replay, work closure, both layers)
    # ------------------------------------------------------------------
    p3_sched_names = ("zero", "burst_early", "burst_launch", "burst_mid", "paced_L2", "paced_transit_L2", "paced_L1")
    p3_driven_names = ("burst_early", "burst_launch", "burst_mid", "paced_L2", "paced_transit_L2", "paced_L1")
    p3_min_K = float(min(b["pillar3_live_pacing"]["schedules"][s]["min_K_ratio"] for b in blocks for s in p3_sched_names))
    p3_max_K = float(max(b["pillar3_live_pacing"]["schedules"][s]["max_K_ratio"] for b in blocks for s in p3_sched_names))
    p3_max_rep_err = float(max(b["pillar3_live_pacing"]["schedules"][s]["replay_abs_err"] for b in blocks for s in p3_sched_names))
    p3_max_dH_int = float(max(b["pillar3_live_pacing"]["schedules"][s]["max_dH_int"] for b in blocks for s in p3_sched_names))
    p3_max_work_err = float(max(b["pillar3_live_pacing"]["schedules"][s]["work_closure_rel"] for b in blocks for s in p3_sched_names))
    p3_max_dH_avg = float(max(b["pillar3_live_pacing"]["schedules"][s]["dH_avg"] for b in blocks for s in p3_sched_names))
    p3_max_ne_A = float(max(b["pillar3_live_pacing"]["schedules"][s]["max_ne_A"] for b in blocks for s in p3_sched_names))
    p3_max_ne_B = float(max(b["pillar3_live_pacing"]["schedules"][s]["max_ne_B"] for b in blocks for s in p3_sched_names))
    p3_min_driven_dK = float(min(b["pillar3_live_pacing"]["schedules"][s]["max_abs_dK_live"] for b in blocks for s in p3_driven_names))
    p3_max_zero_defl = float(max(abs(b["pillar3_live_pacing"]["schedules"]["zero"]["defl_live"]) for b in blocks))
    p3_steps_ok = all(
        b["pillar3_live_pacing"]["schedules"][s]["total_steps"] == PACE_TOTAL_STEPS
        for b in blocks for s in p3_sched_names
    )
    sb = deterministic["schedule_budgets"]
    p3_budgets_ok = (
        abs(sb["zero"]["L2"]) < 1e-15
        and all(abs(sb[s]["L2"] - PACE_B_L2) < 1e-12 for s in ("burst_early", "burst_launch", "burst_mid", "paced_L2", "paced_transit_L2"))
        and all(abs(sb[s]["L1"] - PACE_U_BURST) < 1e-12 for s in ("burst_early", "burst_launch", "burst_mid", "paced_L1"))
        and abs(sb["paced_L2"]["L1"] - math.sqrt(PACE_M_TOT) * PACE_U_BURST) < 1e-12
        and abs(sb["paced_transit_L2"]["L1"] - math.sqrt(PACE_N_TRANS) * PACE_U_BURST) < 1e-12
    )

    G3_checks = {
        "collapse_free_live_clr": bool(p3_min_K > 0.85 and p3_max_K < 1.15),
        "exact_700_steps": bool(p3_steps_ok),
        "exact_history_replay_ok": bool(p3_max_rep_err < 1e-12),
        "within_interval_and_work_closure_ok": bool(p3_max_dH_int < 1e-4 and p3_max_work_err < 1e-4 and p3_max_dH_avg < 1e-4),
        "both_spin_layers_unit_norm_ok": bool(p3_max_ne_A < 1e-10 and p3_max_ne_B < 1e-10),
        "schedule_budgets_exact": bool(p3_budgets_ok),
        "nontrivial_driven_K_evolution": bool(p3_min_driven_dK > 1e-3),
        "zero_drive_baseline_bounded": bool(p3_max_zero_defl < 1e-3),
    }
    G3_live_pacing = bool(all(G3_checks.values()))

    # ------------------------------------------------------------------
    # Pillar 1 Hypothesis Family (`V1_thermal_antibowl`: H1, H2a, H2b, H3)
    # ------------------------------------------------------------------
    h1_flags, h1_m = [], []
    h2a_flags, h2a_m = [], []
    h2b_flags, h2b_m = [], []
    h3_flags, h3_m = [], []

    for b in blocks:
        p1 = b["pillar1_antibowl"]
        amp = p1["amp_near_over_far"]
        ok_h1 = (p1["near"]["dK_tot"] < 0.0) and (p1["far"]["dK_tot"] < 0.0) and (amp is not None) and math.isfinite(amp) and (amp > 2.0)
        h1_flags.append(ok_h1)
        h1_m.append(float(amp - 2.0) if (amp is not None and math.isfinite(amp)) else -1.0)

        bf, be = p1["bending_full"], p1["bending_ext6"]
        ok_h2a = (
            bf["bi_liv"] < 0.0 and bf["bi_frz"] < 0.0 and be["bi_liv"] < 0.0 and be["bi_frz"] < 0.0
            and bf["bi_outward_ratio"] is not None and be["bi_outward_ratio"] is not None
            and math.isfinite(bf["bi_outward_ratio"]) and math.isfinite(be["bi_outward_ratio"])
            and bf["bi_outward_ratio"] > 1.40 and be["bi_outward_ratio"] > 1.40
        )
        h2a_flags.append(ok_h2a)
        h2a_m.append(float(min(bf["bi_outward_ratio"], be["bi_outward_ratio"]) - 1.40) if ok_h2a else -1.0)

        ok_h2b = (
            bf["cub_liv"] < 0.0 and bf["minkg"] < 0.0 and be["cub_liv"] < 0.0 and be["minkg"] < 0.0
            and bf["cub_outward_ratio"] is not None and be["cub_outward_ratio"] is not None
            and math.isfinite(bf["cub_outward_ratio"]) and math.isfinite(be["cub_outward_ratio"])
            and bf["cub_outward_ratio"] > 1.40 and be["cub_outward_ratio"] > 1.40
        )
        h2b_flags.append(ok_h2b)
        h2b_m.append(float(min(bf["cub_outward_ratio"], be["cub_outward_ratio"]) - 1.40) if ok_h2b else -1.0)

        rc = p1["constitutive_clock_rod"]
        c_err = abs(rc["c_local_32"] - 1.0)
        s_err = rc["c_local_slope_err_32"]
        ok_h3 = (
            rc["s_center"] > 1.015
            and rc["om_ratio"] > 1.005
            and rc["L_phys_ratio_32"] > 1.005
            and abs(rc["L32"]["slope_frz"]) < 0.01
            and c_err < 0.02
            and s_err < 0.02
        )
        h3_flags.append(ok_h3)
        h3_m.append(0.02 - max(c_err, s_err))

    p1_hyps = _score_family(n, [
        ("H1_antibowl_living_amp", h1_flags, h1_m),
        ("H2a_repulsive_bilayer_full_ext6", h2a_flags, h2a_m),
        ("H2b_repulsive_cubic_full_ext6", h2b_flags, h2b_m),
        ("H3_constitutive_blueshift_rod_c_local", h3_flags, h3_m),
    ])
    V1_pass = bool(G0_global and G1_antibowl and all(v["pass_holm"] for v in p1_hyps.values()))

    # ------------------------------------------------------------------
    # Pillar 2 Hypothesis Family (`V2_skyrmion_shield_steer`: H4a, H4b, H5, H6)
    # ------------------------------------------------------------------
    h4a_flags, h4a_m = [], []
    h4b_flags, h4b_m = [], []
    h5_flags, h5_m = [], []
    h6_flags, h6_m = [], []

    for b in blocks:
        p2 = b["pillar2_skyrmion_control"]
        b7 = p2["b7_primary"]
        d_sky = b7["sky_only"]
        # H4a: Blind cloaking (> 80% suppression) with resolved attractive baseline
        m4a = 0.20 * abs(d_sky) - abs(b7["sky_cloak"])
        h4a_flags.append((d_sky > 0.0) and (m4a > 0.0))
        h4a_m.append(m4a)

        # H4b: Active repulsive inversion (signed outward > 25% of unshielded pull)
        m4b = (-b7["sky_overcool"]) - 0.25 * d_sky
        h4b_flags.append((d_sky > 0.0) and (b7["sky_overcool"] < 0.0) and (m4b > 0.0))
        h4b_m.append(m4b)

        # H5: Zero-monopole transverse dipole steerer (signed + / -, < 5% antisymmetry err, L/F > 1.50 both signs)
        dp = p2["dipole_steerer"]
        ok_h5 = (
            dp["plus_liv"] > 0.0 and dp["minus_liv"] < 0.0
            and dp["antisymmetry_err"] is not None and math.isfinite(dp["antisymmetry_err"]) and dp["antisymmetry_err"] < 0.05
            and dp["plus_L_over_F"] is not None and math.isfinite(dp["plus_L_over_F"]) and dp["plus_L_over_F"] > 1.50
            and dp["minus_L_over_F"] is not None and math.isfinite(dp["minus_L_over_F"]) and dp["minus_L_over_F"] > 1.50
        )
        h5_flags.append(ok_h5)
        h5_m.append(float(min(dp["plus_L_over_F"], dp["minus_L_over_F"]) - 1.50) if ok_h5 else -1.0)

        # H6: Excess-warming shell preserves > 75% corridor shielding AND strictly raises taper-independent dK_tot
        m6_corridor = 0.25 * abs(d_sky) - abs(b7["sky_excess"])
        m6_monopole = p2["monopole_taper_independent"]["excess_minus_sky"]
        ok_h6 = (d_sky > 0.0) and (m6_corridor > 0.0) and (m6_monopole > 0.0)
        h6_flags.append(ok_h6)
        h6_m.append(m6_monopole if ok_h6 else min(m6_monopole, -1e-6))

    p2_hyps = _score_family(n, [
        ("H4a_blind_skyrmion_cloaking", h4a_flags, h4a_m),
        ("H4b_overcool_repulsive_inversion", h4b_flags, h4b_m),
        ("H5_zero_monopole_dipole_steerer", h5_flags, h5_m),
        ("H6_shell_corridor_and_monopole_excess", h6_flags, h6_m),
    ])
    V2_pass = bool(G0_global and G2_shield_steer and all(v["pass_holm"] for v in p2_hyps.values()))

    # ------------------------------------------------------------------
    # Pillar 3 Hypothesis Family (`V3_live_3d_pacing`: H7a, H7b, H8)
    # ------------------------------------------------------------------
    h7a_flags, h7a_m = [], []
    h7b_flags, h7b_m = [], []
    h8_flags, h8_m = [], []

    for b in blocks:
        cmp = b["pillar3_live_pacing"]["comparisons"]
        r7a = cmp["paced_L2_over_best_burst"]
        h7a_flags.append(math.isfinite(r7a) and r7a > 2.0)
        h7a_m.append(r7a - 2.0)

        r7b = cmp["paced_transit_L2_over_best_burst"]
        h7b_flags.append(math.isfinite(r7b) and r7b > 1.5)
        h7b_m.append(r7b - 1.5)

        r_l1_early = cmp["paced_L1_over_burst_early"]
        r_l1_launch = cmp["paced_L1_over_burst_launch"]
        r_timing = cmp["burst_mid_live_over_avg"]
        ok_h8 = (
            math.isfinite(r_l1_early) and r_l1_early > 1.0
            and math.isfinite(r_l1_launch) and r_l1_launch < 1.0
            and math.isfinite(r_timing) and r_timing > 1.15
        )
        h8_flags.append(ok_h8)
        h8_m.append(min(r_l1_early - 1.0, 1.0 - r_l1_launch, r_timing - 1.15))

    p3_hyps = _score_family(n, [
        ("H7a_paced_L2_vs_best_burst", h7a_flags, h7a_m),
        ("H7b_paced_transit_L2_vs_best_burst", h7b_flags, h7b_m),
        ("H8_mechanism_discriminator_and_timing", h8_flags, h8_m),
    ])
    V3_pass = bool(G0_global and G3_live_pacing and all(v["pass_holm"] for v in p3_hyps.values()))

    # ------------------------------------------------------------------
    # Ensemble Diagnostics Summary (transparent reporting across all 3 pillars)
    # ------------------------------------------------------------------
    diagnostics = {
        "slice_totals": {
            "total_calls": total_slice_calls,
            "total_bad_bracket": total_bad_bracket,
            "total_iter_cap": total_iter_cap,
            "max_root_err": max_root_err,
            "max_calib_fp_res": max_fp_res,
        },
        "pillar1": {
            "dK_near": _stats_arr(p1_near_dK),
            "dK_far": _stats_arr(p1_far_dK),
            "amp_near_over_far": _stats_arr([b["pillar1_antibowl"]["amp_near_over_far"] for b in blocks]),
            "s_center_mean": _stats_arr([b["pillar1_antibowl"]["s_center_mean"] for b in blocks]),
            "bi_liv_full": _stats_arr([b["pillar1_antibowl"]["bending_full"]["bi_liv"] for b in blocks]),
            "bi_ratio_full": _stats_arr([b["pillar1_antibowl"]["bending_full"]["bi_outward_ratio"] for b in blocks]),
            "bi_ratio_ext6": _stats_arr([b["pillar1_antibowl"]["bending_ext6"]["bi_outward_ratio"] for b in blocks]),
            "cub_ratio_full": _stats_arr([b["pillar1_antibowl"]["bending_full"]["cub_outward_ratio"] for b in blocks]),
            "cub_ratio_ext6": _stats_arr([b["pillar1_antibowl"]["bending_ext6"]["cub_outward_ratio"] for b in blocks]),
            "ext6_overlap_bi": _stats_arr([b["pillar1_antibowl"]["ext6_overlap_frac_bi"] for b in blocks]),
            "om_ratio": _stats_arr([b["pillar1_antibowl"]["constitutive_clock_rod"]["om_ratio"] for b in blocks]),
            "L_phys_ratio_32": _stats_arr([b["pillar1_antibowl"]["constitutive_clock_rod"]["L_phys_ratio_32"] for b in blocks]),
            "c_local_32": _stats_arr([b["pillar1_antibowl"]["constitutive_clock_rod"]["c_local_32"] for b in blocks]),
            "stationarity_rel": {"near": p1_stat_near, "far": p1_stat_far, "core": p1_stat_core},
        },
        "pillar2": {
            "b7_sky_only": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sky_only"] for b in blocks]),
            "b7_cooler_only": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["cooler_only"] for b in blocks]),
            "b7_sink_only": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sink_only"] for b in blocks]),
            "b7_sky_cloak": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sky_cloak"] for b in blocks]),
            "b7_sky_overcool": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sky_overcool"] for b in blocks]),
            "b7_sky_bal": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sky_bal"] for b in blocks]),
            "b7_sky_excess": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["sky_excess"] for b in blocks]),
            "cloak_suppression_frac": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["cloak_suppression_frac"] for b in blocks]),
            "overcool_ratio": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["overcool_ratio"] for b in blocks]),
            "bal_suppression_frac": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["bal_suppression_frac"] for b in blocks]),
            "excess_suppression_frac": _stats_arr([b["pillar2_skyrmion_control"]["b7_primary"]["excess_suppression_frac"] for b in blocks]),
            "taper_sensitivity": {
                rc: {
                    "cloak_suppression": _stats_arr([b["pillar2_skyrmion_control"]["taper_sensitivity_diagnostic"][rc]["cloak_suppression_frac"] for b in blocks]),
                    "excess_suppression": _stats_arr([b["pillar2_skyrmion_control"]["taper_sensitivity_diagnostic"][rc]["excess_suppression_frac"] for b in blocks]),
                }
                for rc in ("11.0", "11.5", "11.95")
            },
            "monopole_dK_sky": _stats_arr([b["pillar2_skyrmion_control"]["monopole_taper_independent"]["dK_sky_only"] for b in blocks]),
            "monopole_dK_bal": _stats_arr([b["pillar2_skyrmion_control"]["monopole_taper_independent"]["dK_sky_bal"] for b in blocks]),
            "monopole_dK_excess": _stats_arr([b["pillar2_skyrmion_control"]["monopole_taper_independent"]["dK_sky_excess"] for b in blocks]),
            "monopole_bal_over_sky": _stats_arr([b["pillar2_skyrmion_control"]["monopole_taper_independent"]["bal_over_sky_ratio"] for b in blocks]),
            "monopole_excess_over_sky": _stats_arr([b["pillar2_skyrmion_control"]["monopole_taper_independent"]["excess_over_sky_ratio"] for b in blocks]),
            "b10_outer_excess_over_sky_diag": _stats_arr([b["pillar2_skyrmion_control"]["b10_outer_diagnostic"]["excess_over_sky_ratio"] for b in blocks]),
            "dipole_plus_liv": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["plus_liv"] for b in blocks]),
            "dipole_minus_liv": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["minus_liv"] for b in blocks]),
            "dipole_plus_L_over_F": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["plus_L_over_F"] for b in blocks]),
            "dipole_minus_L_over_F": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["minus_L_over_F"] for b in blocks]),
            "dipole_antisymm_err": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["antisymmetry_err"] for b in blocks]),
            "dipole_even_monopole_dK": _stats_arr([b["pillar2_skyrmion_control"]["dipole_steerer"]["even_monopole_dK_mean"] for b in blocks]),
            "stationarity_by_arm": p2_stat_by_arm,
            "stationarity_max_rel": p2_stat_max,
        },
        "pillar3": {
            "net_defl_live": {
                s: _stats_arr([b["pillar3_live_pacing"]["schedules"][s]["net_defl_live"] for b in blocks])
                for s in p3_sched_names
            },
            "drive_response_proxy": {
                s: _stats_arr([b["pillar3_live_pacing"]["schedules"][s]["sum_drive_response_proxy"] for b in blocks])
                for s in p3_sched_names
            },
            "paced_L2_over_best_burst": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["paced_L2_over_best_burst"] for b in blocks]),
            "paced_transit_L2_over_best_burst": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["paced_transit_L2_over_best_burst"] for b in blocks]),
            "paced_L1_over_burst_early": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["paced_L1_over_burst_early"] for b in blocks]),
            "paced_L1_over_burst_launch": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["paced_L1_over_burst_launch"] for b in blocks]),
            "paced_L2_over_sqrtM_paced_L1": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["paced_L2_over_sqrtM_paced_L1"] for b in blocks]),
            "burst_mid_live_over_avg": _stats_arr([b["pillar3_live_pacing"]["comparisons"]["burst_mid_live_over_avg"] for b in blocks]),
            "max_replay_err": p3_max_rep_err,
            "max_work_closure_rel": p3_max_work_err,
            "max_dH_int": p3_max_dH_int,
            "max_ne_A": p3_max_ne_A,
            "max_ne_B": p3_max_ne_B,
        },
    }

    return {
        "n_blocks": n,
        "alpha_per_pillar": ALPHA,
        "gates": {
            "G0_global": {"pass": G0_global, "checks": G0_checks},
            "G1_antibowl": {"pass": G1_antibowl, "checks": G1_checks},
            "G2_shield_steer": {"pass": G2_shield_steer, "checks": G2_checks},
            "G3_live_pacing": {"pass": G3_live_pacing, "checks": G3_checks},
        },
        "hypotheses": {
            "pillar1_antibowl": p1_hyps,
            "pillar2_skyrmion_control": p2_hyps,
            "pillar3_live_pacing": p3_hyps,
        },
        "verdicts": {
            "V1_thermal_antibowl": V1_pass,
            "V2_skyrmion_shield_steer": V2_pass,
            "V3_live_3d_pacing": V3_pass,
        },
        "diagnostics": diagnostics,
    }

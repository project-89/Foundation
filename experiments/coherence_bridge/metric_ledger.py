"""CB-006 per-block integrity ledger aggregator feeding shared production gates G2-G9."""
from __future__ import annotations

import math
from typing import Any


def _all_finite(obj: Any) -> bool:
    if isinstance(obj, bool):
        return True
    if isinstance(obj, (int, float)):
        return math.isfinite(float(obj))
    if isinstance(obj, dict):
        return all(_all_finite(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return all(_all_finite(v) for v in obj)
    return True


def check_block_ledger(block: dict[str, Any]) -> dict[str, Any]:
    """Extract worst-case numerical, stability, Euler/jump-work, and spectral ledger stats for ONE block."""
    cal = block["calib"]
    cn, cf, clo, chi = cal["near"], cal["far"], cal["helicity_lo"], cal["helicity_hi"]
    bowl = block["bowl_meta"]
    fly = block["flying"]
    clk = block["clocks"]
    rul = block["ruler"]
    act = block["active_tolman"]
    cl = block["closed_recoil"]

    # G2: Living fixed points & collapse-free stability (zero collapses across EVERY trajectory!)
    fp_ok = bool(
        cn["K_eq"] > 0.5 and cf["K_eq"] > 0.5
        and cn["fixed_point_residual"] < 1e-13 and cf["fixed_point_residual"] < 1e-13
        and cn["drift_gap_q0"] > 0.0 and cf["drift_gap_q0"] > 0.0
        and bowl["max_step_tail"] > 1e-6
    )
    active_branches = [
        act["clkA_dual"], act["clkB_dual"], act["clkA_lapse"], act["clkB_lapse"], act["clkA_far"],
        act["wf_null"], act["wf_rad_dual"], act["wf_hvy_dual"], act["wf_rad_lapse"], act["wf_hvy_lapse"],
    ]
    min_K_all = min(
        [float(bowl["min_K_all"]), float(cl["equal_comp"]["min_K"]), float(cl["mixed_comp"]["min_K"])]
        + [float(b["min_K_live"]) for b in active_branches]
    )

    # G3: Calibration held-out validation & directional helicity isotropy
    val_iso = float(cn["heldout_band_stats"]["iso_rel_rms"])
    val_aniso = float(cn["heldout_band_stats"]["aniso_rel_rms"])
    max_hel_iso = max(
        float(cn["ups_isotropy_rel_err"]),
        float(clo["ups_isotropy_rel_err"]),
        float(chi["ups_isotropy_rel_err"]),
        float(cf["ups_isotropy_rel_err"]),
    )

    # G4: Exact actual-K Euler & instantaneous jump-work residuals across all active-source runs
    max_euler = max(float(b["euler_rel_err_max"]) for b in active_branches)
    max_jump = max(float(b["jump_work_rel_err_max"]) for b in active_branches)
    max_act_stat_mis = max(
        float(act["clkA_dual"]["stationarity_rel_mismatch"]),
        float(act["clkB_dual"]["stationarity_rel_mismatch"]),
        float(act["clkA_lapse"]["stationarity_rel_mismatch"]),
        float(act["clkB_lapse"]["stationarity_rel_mismatch"]),
        float(act["clkA_far"]["stationarity_rel_mismatch"]),
    )

    # G5: Flying probe energy conservation & transmitted flux across all 3 species x 2 models
    fly_H, fly_Hmod, fly_fl = [], [], []
    for sp_d in fly.values():
        for tag in ("dual", "lapse"):
            fly_H.append(float(sp_d[tag]["max_rel_H_drift"]))
            fly_Hmod.append(float(sp_d[tag]["max_rel_Hmod_drift"]))
            fly_fl.append(float(sp_d[tag]["flux_ratio"]))

    # G6: Clock Rayleigh consistency & Yukawa ruler CG convergence
    max_ray_err = max(float(clk["dual"]["rayleigh_rel_err"]), float(clk["lapse"]["rayleigh_rel_err"]))
    max_cg_res = float(rul["max_cg_rel_residual"])

    # G8 & G9: Closed 3-flow Yoshida-4 energy drift, signed-stage (R_V + R_B) exactness, & 4-field occupancy
    c_eq, c_mx = cl["equal_comp"], cl["mixed_comp"]
    max_y4_dH = max(float(c_eq["max_rel_dH"]), float(c_mx["max_rel_dH"]))
    max_stage_res = max(float(c_eq["exact_stage_residual_err"]), float(c_mx["exact_stage_residual_err"]))
    max_nyq = max(
        float(c_eq["occ_q_nyq"]), float(c_eq["occ_p_nyq"]), float(c_eq["occ_dK_nyq"]), float(c_eq["occ_Pi_nyq"]),
        float(c_mx["occ_q_nyq"]), float(c_mx["occ_p_nyq"]), float(c_mx["occ_dK_nyq"]), float(c_mx["occ_Pi_nyq"]),
    )
    max_q_hi = max(float(c_eq["occ_q_hi"]), float(c_mx["occ_q_hi"]))
    max_p_hi = max(float(c_eq["occ_p_hi"]), float(c_mx["occ_p_hi"]))
    max_dK_hi = max(float(c_eq["occ_dK_hi"]), float(c_mx["occ_dK_hi"]))
    max_Pi_hi = max(float(c_eq["occ_Pi_hi"]), float(c_mx["occ_Pi_hi"]))

    return {
        "block": int(block["block"]),
        "all_finite": _all_finite(block),
        "fp_ok": fp_ok,
        "min_K_all": float(min_K_all),
        "any_collapse_lt_1p25": bool(min_K_all < 1.25),
        "bowl_site_mean_err": float(bowl["site_mean_preservation_err"]),
        "bowl_stationarity_mis": float(bowl["stationarity_rel_mismatch"]),
        "val_iso_rel_rms": val_iso,
        "val_aniso_rel_rms": val_aniso,
        "m_0": float(cn["m_0"]),
        "max_helicity_isotropy_err": max_hel_iso,
        "max_active_euler_err": max_euler,
        "max_active_jump_err": max_jump,
        "max_active_stationarity_mis": max_act_stat_mis,
        "max_fly_H_drift": max(fly_H),
        "max_fly_Hmod_drift": max(fly_Hmod),
        "min_fly_flux": min(fly_fl),
        "max_fly_flux": max(fly_fl),
        "max_clock_rayleigh_err": max_ray_err,
        "max_ruler_cg_res": max_cg_res,
        "max_y4_rel_dH": max_y4_dH,
        "max_stage_momentum_res_err": max_stage_res,
        "max_nyq_occ": max_nyq,
        "max_q_hi_occ": max_q_hi,
        "max_p_hi_occ": max_p_hi,
        "max_dK_hi_occ": max_dK_hi,
        "max_Pi_hi_occ": max_Pi_hi,
    }

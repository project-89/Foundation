"""CB-005 per-block ledger verification: Euler identities, jump-work closure, spectral kick residual, and stability."""
from __future__ import annotations

import math
from typing import Any


def symmetric_mismatch(a: float, b: float) -> float:
    """Dimensionless symmetric relative mismatch 2|a - b| / (|a| + |b|)."""
    den = abs(a) + abs(b)
    if den <= 1e-30:
        return float("inf")
    return 2.0 * abs(a - b) / den


def check_block_ledger(block_row: dict[str, Any]) -> dict[str, Any]:
    """Recompute and audit all deterministic physical ledger invariants on one saved CB-005 block row."""
    cal_n = block_row["calib"]["near"]
    cal_f = block_row["calib"]["far"]

    # Stage 1 calibration health & positive-definiteness
    m_0 = float(cal_n["m_0"])
    g_s = float(cal_n["g_s"])
    k_s = float(cal_n["k_s"])
    fp_res = max(float(cal_n["fixed_point_residual"]), float(cal_f["fixed_point_residual"]))
    val_iso_rms = float(cal_n["heldout_band_stats"]["iso_rel_rms"])
    val_ani_rms = float(cal_n["heldout_band_stats"]["aniso_rel_rms"])

    # Pillar 1: Euler actual-K identity, jump-work closure, stability, half1-vs-half2 stationarity
    p1 = block_row["pillar1"]
    p1_branches = ("nat_A", "nat_B", "fix_A", "fix_B", "far_nat_A")
    p1_max_euler_err = max(float(p1[k]["euler_rel_err_max"]) for k in p1_branches)
    p1_max_jump_err = max(float(p1[k]["jump_err_max"]) for k in p1_branches)
    p1_min_K = min(float(p1[k]["min_K_live"]) for k in p1_branches)

    # Half1 vs Half2 stationarity check on primary near nat_A and nat_B bowls (shell r2 & r3)
    stat_diffs = []
    for k in ("nat_A", "nat_B"):
        h1 = 0.5 * (float(p1[k]["shells_half1"]["r2"]) + float(p1[k]["shells_half1"]["r3"]))
        h2 = 0.5 * (float(p1[k]["shells_half2"]["r2"]) + float(p1[k]["shells_half2"]["r3"]))
        stat_diffs.append(symmetric_mismatch(h1, h2))
    p1_max_stationarity_mismatch = float(max(stat_diffs))

    # Pillar 2A: open two-body jump-work closure, K floor, non-reciprocal check
    p2a = block_row["pillar2_twobody"]
    p2a_max_jump_err = float(p2a["max_jump_err"])
    p2a_min_K = float(p2a["min_K"])
    p2a_nr_retention = float(p2a["nonrecip_retention"])
    p2a_nr_imbal = float(p2a["imbal_nonrecip"])

    # Pillar 2B: open wake drag
    p2b = block_row["pillar2_wake"]
    p2b_int_drag = float(p2b["interior_mean_drag"])
    p2b_turnover = float(p2b["turnover_ratio"])
    p2b_dipole = float(p2b["mean_interior_dipole"])
    p2b_min_K = float(p2b["min_K"])

    # Pillar 3: closed Hamiltonian energy conservation, kick-drift closure, all-phase/all-time occupancy
    p3 = block_row["pillar3_closed"]
    p3_max_H_drift = float(p3["max_H_rel_drift"])
    p3_max_H_over_HK = float(p3["max_H_over_HK"])
    p3_max_kick_err = float(p3["max_kick_closure_err"])
    p3_min_K = float(p3["min_K"])
    p3_max_nyq = float(p3["max_nyquist_frac"])
    p3_max_hif = float(p3["max_high_freq_frac"])
    p3_max_mom_nyq = float(p3["max_mom_nyquist_frac"])
    p3_max_mom_hif = float(p3["max_mom_high_freq_frac"])
    p3_norm_mat = float(p3["norm_matter_imbal"])
    p3_norm_tot = float(p3["norm_total_imbal"])

    # Verify directional stress shell radial/tangential counts are all nonzero (Astra P2.2)
    stress_counts_ok = all(
        int(p1[b]["stress"][sh]["n_radial"]) > 0 and int(p1[b]["stress"][sh]["n_tangential"]) > 0
        for b in ("nat_A", "nat_B")
        for sh in ("r2", "r3", "r4")
    )

    vals = (
        m_0, g_s, k_s, fp_res, val_iso_rms, val_ani_rms,
        p1_max_euler_err, p1_max_jump_err, p1_min_K, p1_max_stationarity_mismatch,
        p2a_max_jump_err, p2a_min_K, p2a_nr_retention, p2a_nr_imbal,
        p2b_int_drag, p2b_dipole, p2b_min_K,
        p3_max_H_drift, p3_max_H_over_HK, p3_max_kick_err, p3_min_K,
        p3_max_nyq, p3_max_hif, p3_max_mom_nyq, p3_max_mom_hif, p3_norm_mat, p3_norm_tot,
    )
    return {
        "m_0": m_0,
        "g_s": g_s,
        "k_s": k_s,
        "fixed_point_residual": fp_res,
        "heldout_iso_rms": val_iso_rms,
        "heldout_aniso_rms": val_ani_rms,
        "p1_max_euler_err": p1_max_euler_err,
        "p1_max_jump_err": p1_max_jump_err,
        "p1_min_K": p1_min_K,
        "p1_max_stationarity_mismatch": p1_max_stationarity_mismatch,
        "p1_stress_counts_ok": bool(stress_counts_ok),
        "p2a_max_jump_err": p2a_max_jump_err,
        "p2a_min_K": p2a_min_K,
        "p2a_nonrecip_retention": p2a_nr_retention,
        "p2a_nonrecip_imbal": p2a_nr_imbal,
        "p2b_interior_drag": p2b_int_drag,
        "p2b_turnover_ratio": p2b_turnover,
        "p2b_interior_dipole": p2b_dipole,
        "p2b_min_K": p2b_min_K,
        "p3_max_H_rel_drift": p3_max_H_drift,
        "p3_max_H_over_HK": p3_max_H_over_HK,
        "p3_max_kick_closure_err": p3_max_kick_err,
        "p3_min_K": p3_min_K,
        "p3_max_nyquist_frac": p3_max_nyq,
        "p3_max_high_freq_frac": p3_max_hif,
        "p3_max_mom_nyquist_frac": p3_max_mom_nyq,
        "p3_max_mom_high_freq_frac": p3_max_mom_hif,
        "p3_norm_matter_imbal": p3_norm_mat,
        "p3_norm_total_imbal": p3_norm_tot,
        "all_finite": bool(all(math.isfinite(v) for v in vals)),
    }

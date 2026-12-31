"""CB-008 preregistered integrity gates (G1..G9), exact one-sided binomial sign test +
Holm-Bonferroni 9-test family (H1, H2a, H2b, H3, H5, H6a, H6b, H7, H8), and 4 independent
pillar verdicts (`V1_su2_substrate`, `V2_su2_coadjoint_gravity`, `V3_gravitating_skyrmion`,
`V4_su2_closed_recoil`)."""
from __future__ import annotations

import math
from typing import Any

import numpy as np

from spin_controls import D_RULER, J_PAR

ALPHA_HOLM = 0.05


def exact_binomial_sign_test(diffs: list[float]) -> dict[str, Any]:
    """Exact one-sided sign test P(Bin(N, 0.5) >= k) for k = #{d_b > 0}."""
    n = len(diffs)
    k = sum(1 for d in diffs if float(d) > 0.0)
    p_raw = sum(math.comb(n, j) for j in range(k, n + 1)) * (0.5 ** n) if n > 0 else 1.0
    arr = np.array(diffs, dtype=np.float64)
    return {
        "n": int(n),
        "k_pos": int(k),
        "p_raw": float(p_raw),
        "mean": float(np.mean(arr)) if n > 0 else 0.0,
        "std": float(np.std(arr, ddof=1)) if n > 1 else 0.0,
        "min": float(np.min(arr)) if n > 0 else 0.0,
        "max": float(np.max(arr)) if n > 0 else 0.0,
        "diffs": [float(x) for x in diffs],
    }


def holm_bonferroni(tests: dict[str, dict[str, Any]], alpha: float = ALPHA_HOLM) -> dict[str, dict[str, Any]]:
    names = list(tests.keys())
    m = len(names)
    order = sorted(names, key=lambda nm: (tests[nm]["p_raw"], nm))
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    for rank, nm in enumerate(order):
        p_adj = min(1.0, max(running_max, (m - rank) * tests[nm]["p_raw"]))
        running_max = p_adj
        rec = dict(tests[nm])
        rec["holm_rank"] = int(rank + 1)
        rec["p_holm"] = float(p_adj)
        rec["reject_holm"] = bool(p_adj < alpha)
        out[nm] = rec
    return {nm: out[nm] for nm in names}


def _finite_all(vals: list[float]) -> bool:
    return all(math.isfinite(float(v)) for v in vals)


def evaluate_cb008(
    blocks: list[dict[str, Any]],
    det: dict[str, Any],
    lean_info: dict[str, Any],
) -> dict[str, Any]:
    """Compute all 9 preregistered gates (G1..G9), 9 stochastic Holm-Bonferroni tests,
    and 4 independent pillar verdicts strictly from raw per-block & deterministic records."""
    n_blk = len(blocks)

    # ---- Gather per-block vectors ----
    K_eqs = [b["calib"]["near"]["K_eq"] for b in blocks]
    fp_res = [b["calib"]["near"]["fixed_point_residual"] for b in blocks]
    delta_su2s = [b["calib"]["delta_SU2_fixed_beta"] for b in blocks]
    val_rms = [b["calib"]["near"]["heldout_band_stats"]["iso_rel_rms"] for b in blocks]
    uclr_vs_th = [b["star_bowls"]["uclr_vs_thermal_rel"] for b in blocks]

    min_K_ratios = []
    max_step_tails = []
    stat_rels = []
    g4_aux_sd = det["g4_active_ctrl"]["aux_slice_diag"]
    g6_aux_sd = det["g6_skyrmion"]["aux_slice_diag"]
    slice_bad_all = (
        int(det["g1_primitives"]["slice_bad_bracket_tot"])
        + int(det["g5_live_passage"]["slice_bad_bracket"])
        + int(g4_aux_sd["n_bad_bracket"])
        + int(g6_aux_sd["n_bad_bracket"])
    )
    slice_cap_all = (
        int(det["g1_primitives"]["slice_iter_cap_tot"])
        + int(det["g5_live_passage"]["slice_iter_cap"])
        + int(g4_aux_sd["n_iter_cap"])
        + int(g6_aux_sd["n_iter_cap"])
    )
    slice_rerr_all = max(
        float(det["g1_primitives"]["slice_max_root_err"]),
        float(det["g5_live_passage"]["slice_max_root_err"]),
        float(g4_aux_sd["max_root_err"]),
        float(g6_aux_sd["max_root_err"]),
    )

    for b in blocks:
        keq = b["calib"]["near"]["K_eq"]
        keq_far = b["calib"]["far"]["K_eq"]
        min_K_ratios.extend([
            b["star_bowls"]["near"]["min_K"] / keq,
            b["star_bowls"]["far"]["min_K"] / keq_far,
            b["skyrmion_block"]["active"]["rad"]["min_K"] / keq,
            b["skyrmion_block"]["active"]["clk"]["min_K"] / keq,
            b["skyrmion_block"]["active"]["sky"]["min_K"] / keq,
            b["skyrmion_block"]["active"]["k4_ctrl"]["min_K"] / keq,
            b["pillar4"]["h7_equal_comp"]["min_K"] / keq,
            b["pillar4"]["h8_coherent"]["min_K"] / keq,
        ])
        max_step_tails.extend([
            b["star_bowls"]["near"]["max_step_tail"],
            b["star_bowls"]["far"]["max_step_tail"],
            b["skyrmion_block"]["active"]["rad"]["max_step_tail"],
            b["skyrmion_block"]["active"]["clk"]["max_step_tail"],
            b["skyrmion_block"]["active"]["sky"]["max_step_tail"],
            b["skyrmion_block"]["active"]["k4_ctrl"]["max_step_tail"],
        ])
        stat_rels.extend([
            b["star_bowls"]["near"]["stationarity_rel"],
            b["star_bowls"]["far"]["stationarity_rel"],
            b["skyrmion_block"]["active"]["rad"]["stationarity_rel"],
            b["skyrmion_block"]["active"]["clk"]["stationarity_rel"],
            b["skyrmion_block"]["active"]["sky"]["stationarity_rel"],
            b["skyrmion_block"]["active"]["k4_ctrl"]["stationarity_rel"],
        ])
        for sd in (
            b["calib"]["near"]["slice_diag"],
            b["star_bowls"]["near"]["slice_diag"],
            b["star_bowls"]["far"]["slice_diag"],
            b["skyrmion_block"]["active"]["rad"]["slice_diag"],
            b["skyrmion_block"]["active"]["clk"]["slice_diag"],
            b["skyrmion_block"]["active"]["sky"]["slice_diag"],
            b["skyrmion_block"]["active"]["k4_ctrl"]["slice_diag"],
            b["skyrmion_block"]["active"]["fb_off"]["slice_diag"],
        ):
            slice_bad_all += int(sd["n_bad_bracket"])
            slice_cap_all += int(sd["n_iter_cap"])
            slice_rerr_all = max(slice_rerr_all, float(sd["max_root_err"]))

    # ---- G1: Primitives, Certified-Coordinate Slice Sampler & Lean ----
    g1d = det["g1_primitives"]
    max_tan_fd_all = max(
        float(g1d["bilayer_tangent_fd_err"]),
        float(g1d["bilayer_mass_tangent_fd_err"]),
        float(g1d["cubic_tangent_fd_err"]),
        float(g1d["cubic_mass_tangent_fd_err"]),
    )
    g1_pass = bool(
        g1d["bessel_max_err"] < 1e-13
        and slice_bad_all == 0
        and slice_cap_all == 0
        and slice_rerr_all < 1e-12
        and g1d["slice_max_z"] < 4.0
        and g1d["uclr_grad_fd_err"] < 1e-7
        and g1d["lambert_norm_err"] < 1e-13
        and max_tan_fd_all < 1e-6
        and g1d["y4_1site_trans_equiv"] == 0.0
        and g1d["pdot_fd_err"] < 1e-6
        and bool(lean_info.get("ok", False))
    )

    # ---- G2: SU(2) Calibration, Collapse-Free Living Guard & Equilibration (all 6 bowls) ----
    delta_mean = float(np.mean(delta_su2s))

    def _ens_stat(getter: Any) -> float:
        diffs = [getter(b)["dK_second_half"] - getter(b)["dK_first_half"] for b in blocks]
        tots = [getter(b)["dK_tot"] for b in blocks]
        return abs(float(np.mean(diffs)) / max(abs(float(np.mean(tots))), 1e-30))

    ens_stat_max = max(
        _ens_stat(lambda b: b["star_bowls"]["near"]),
        _ens_stat(lambda b: b["star_bowls"]["far"]),
        _ens_stat(lambda b: b["skyrmion_block"]["active"]["rad"]),
        _ens_stat(lambda b: b["skyrmion_block"]["active"]["clk"]),
        _ens_stat(lambda b: b["skyrmion_block"]["active"]["sky"]),
        _ens_stat(lambda b: b["skyrmion_block"]["active"]["k4_ctrl"]),
    )
    g2_pass = bool(
        max(fp_res) < 1e-12
        and min(min_K_ratios) > 0.85
        and max(max_step_tails) < 0.02
        and ens_stat_max < 0.03
        and max(stat_rels) < 0.08
        and (0.05 < delta_mean < 0.95)
        and max(val_rms) < 0.25
        and max(uclr_vs_th) < 0.20
    )

    # ---- G3: Uniform Dispersion & Opposite Quartic Sign ----
    g3d = det["g3_dispersion"]
    g3_pass = bool(
        g3d["max_slope_err"] < 2e-3
        and g3d["bilayer_quartic_delta"] > 0.0
        and g3d["cubic_quartic_delta"] < 0.0
        and g3d["max_quartic_rel_err"] < 1e-3
        and bool(g3d["opposite_quartic_sign"])
    )

    # ---- G4: Active Tolman & Directional Source-Derivative Integrity ----
    g4d = det["g4_active_ctrl"]
    max_eul_all = max(
        max(b["skyrmion_block"]["active"]["rad"]["euler_err_max"] for b in blocks),
        max(b["skyrmion_block"]["active"]["clk"]["euler_err_max"] for b in blocks),
        max(b["skyrmion_block"]["sky_source_diag"]["euler_err_phys"] for b in blocks),
        max(b["skyrmion_block"]["sky_source_diag"]["euler_err_k4"] for b in blocks),
    )
    max_jmp_all = max(
        max(b["skyrmion_block"]["active"]["rad"]["jump_err_max"] for b in blocks),
        max(b["skyrmion_block"]["active"]["clk"]["jump_err_max"] for b in blocks),
    )
    max_act_norm = max(
        max(b["skyrmion_block"]["active"]["rad"]["norm_err"] for b in blocks),
        max(b["skyrmion_block"]["active"]["clk"]["norm_err"] for b in blocks),
    )
    g4_pass = bool(
        max_eul_all < 1e-12
        and g4d["sky_g_dir_fd_err"] < 1e-6
        and g4d["k4_g_dir_fd_err"] < 1e-6
        and g4d["rad_g_dir_fd_err"] < 1e-6
        and g4d["clk_g_dir_fd_err"] < 1e-6
        and g4d["k4_equal_energy_rel_err"] < 1e-14
        and max_jmp_all < 1e-7
        and max_act_norm < 1e-12
        and g4d["half_E0_rel_err"] < 0.05
    )

    # ---- G5: Matched 3-Arm Live Continuing-CLR Passage + Anti-Bowl + Half-dt + All Flying Trajectories ----
    g5d = det["g5_live_passage"]
    keq0 = blocks[0]["calib"]["near"]["K_eq"]
    fly_records = []
    for b in blocks:
        sg = b["star_gravity"]
        sge = sg["exterior_6bond_excluded"]
        sb = b["skyrmion_block"]["bending_b7"]
        fly_records.extend([
            sg["bilayer_null_living"], sg["bilayer_null_frozen"], sg["bilayer_null_borrowed"],
            sg["bilayer_mass_living"], sg["bilayer_mass_frozen"],
            sg["cubic_null"], sg["cubic_mass"],
            sge["bilayer_null_living"], sge["bilayer_null_frozen"], sge["bilayer_null_borrowed"], sge["cubic_null"],
            sb["bilayer_null_living"], sb["bilayer_null_frozen"], sb["bilayer_null_borrowed"],
            sb["bilayer_mass_living"], sb["cubic_null"],
        ])
    max_fly_dH = max(float(r["dH_rel"]) for r in fly_records)
    max_fly_norm = max(float(r["norm_err"]) for r in fly_records)
    g5_pass = bool(
        g5d["max_replay_rel_err"] < 1e-11
        and g5d["ens_live_vs_frozen_avg_rel_err"] < 0.05
        and g5d["min_K_live"] > 0.85 * keq0
        and g5d["jump_err_fb_on_D"] < 1e-7
        and g5d["norm_err_live"] < 1e-12
        and abs(g5d["anti_bowl_ratio"] + 1.0) < 0.03
        and g5d["bilayer_half_dt_rel_err"] < 0.01
        and g5d["cubic_half_dt_rel_err"] < 0.01
        and max_fly_dH < 1e-3
        and max_fly_norm < 1e-12
    )

    # ---- G6: 3D Skyrmion 3-Mesh Topology, Two-Way Mutual Co-Relaxation, & Decomposition ----
    g6d = det["g6_skyrmion"]
    meshes_ok = bool(
        all(
            all(x == -1 for x in g6d[m]["B_t1_diags"])
            and all(x == -1 for x in g6d[m]["B_t2_diags"])
            and g6d[m]["min_adm"] > 0.50
            for m in ("mesh_L24_a100", "mesh_L32_a100_fv", "mesh_L32_a075_cont")
        )
        and g6d["mesh_L32_a075_cont"]["min_adm"] > 0.70
    )
    cr = g6d["two_way_corelax"]
    dc = g6d["source_decomposition_b7"]
    ts = g6d["taper_and_box_sensitivity"]
    g6_pass = bool(
        meshes_ok
        and g6d["cont_vir_shrink_ratio"] < 0.65
        and g6d["asym_E_rel_err"] < 1e-3
        and all(x == -1 for x in g6d["asym_B_t1"])
        and cr["E_step12_rel_diff"] < 1e-4
        and cr["dK_step12_rel_diff"] < 5e-3
        and cr["defl_step12_rel_diff"] < 5e-3
        and cr["com_norm_it2"] < 0.02
        and all(x == -1 for x in cr["B_t1_it2"])
        and all(x == -1 for x in cr["B_t2_it2"])
        and cr["min_adm_it2"] > 0.50
        and dc["superposition_dK_rel_err"] < 0.03
        and dc["superposition_defl_rel_err"] < 0.03
        and ts["taper_105_vs_115_rel"] < 0.05
        and ts["box_112_vs_96_rel"] < 0.05
        and ts["taper_135_vs_115_big_rel"] < 0.05
    )

    # ---- G7: Ruler (with explicit analytic cosh slope check) & 4-Arm Conformal Mechanism Diagnostic ----
    kap1_an = 2.0 * math.asinh(0.5 * math.sqrt(D_RULER / J_PAR))
    slope_an_lim = math.tanh(0.5 * kap1_an) / kap1_an
    max_cg_res = max(
        max(b["star_gravity"]["ruler_clock"]["L24"]["max_cg_res"] for b in blocks),
        max(b["star_gravity"]["ruler_clock"]["L32"]["max_cg_res"] for b in blocks),
    )
    max_r_l24_l32 = max(
        abs(b["star_gravity"]["ruler_clock"]["L32"]["slope_liv"] - b["star_gravity"]["ruler_clock"]["L24"]["slope_liv"])
        for b in blocks
    )
    max_ruler_an_err = max(
        abs(b["star_gravity"]["ruler_clock"]["L32"]["slope_liv"] - slope_an_lim)
        for b in blocks
    )
    g7_pass = bool(
        max_cg_res < 1e-12
        and max_ruler_an_err < 1e-3
        and max_r_l24_l32 < 1e-6
        and det["g7_conformal_skyrmion"]["arm1_vs_arm0_rel_err"] < 1e-4
    )

    # ---- G8: Closed SU(2) Y4 Symplectic & Centroid Integrity ----
    g8d = det["g8_closed_y4"]
    max_closed_dH = max(
        max(b["pillar4"]["h7_equal_comp"]["max_rel_dH"] for b in blocks),
        max(b["pillar4"]["h8_coherent"]["max_rel_dH"] for b in blocks),
    )
    max_closed_norm = max(
        max(b["pillar4"]["h7_equal_comp"]["max_norm_err"] for b in blocks),
        max(b["pillar4"]["h8_coherent"]["max_norm_err"] for b in blocks),
    )
    min_closed_pole = min(
        min(b["pillar4"]["h7_equal_comp"]["min_pole"] for b in blocks),
        min(b["pillar4"]["h8_coherent"]["min_pole"] for b in blocks),
    )
    g8_pass = bool(
        g8d["order4_step_halving_gain"] >= 8.0
        and g8d["time_reversal_err"] < 1e-11
        and g8d["shift12_dy_err"] < 1e-14
        and g8d["shift12_ratio_err"] < 1e-7
        and g8d["isolated_single_P_drift"] < 1e-12
        and max_closed_dH < 1e-5
        and max_closed_norm < 1e-12
        and min_closed_pole > 1.8
    )

    # ---- G9: Spectral Occupancy, H7+H8 Continuous Pdot Residual & Positive Aliasing Fixture ----
    g9d = det["g9_aliasing_fixture"]
    max_smooth_nyq = max(
        max(b["pillar4"]["h7_equal_comp"]["max_nyq"] for b in blocks),
        max(b["pillar4"]["h8_coherent"]["max_nyq"] for b in blocks),
    )
    max_smooth_shi = max(
        max(b["pillar4"]["h7_equal_comp"]["max_s_hi"] for b in blocks),
        max(b["pillar4"]["h8_coherent"]["max_s_hi"] for b in blocks),
    )
    max_pdot_res_h7 = max(b["pillar4"]["h7_equal_comp"]["pdot_rel_res"] for b in blocks)
    max_pdot_res_h8 = max(b["pillar4"]["h8_coherent"]["max_pdot_res"] for b in blocks)
    max_pdot_res = max(max_pdot_res_h7, max_pdot_res_h8)
    g9_pass = bool(
        max_smooth_nyq < 1e-4
        and max_smooth_shi < 1e-3
        and max_pdot_res < 1e-4
        and g9d["max_dP_mat"] > 1e-5
        and g9d["nyq_occ"] > 1e-2
        and g9d["closure_gain"] < 20.0
    )

    gates = {
        "G1_primitives_slice_lean": {"pass": g1_pass, "bessel_max_err": g1d["bessel_max_err"], "slice_bad": slice_bad_all, "slice_cap": slice_cap_all, "slice_max_rerr": slice_rerr_all, "slice_max_z": g1d["slice_max_z"], "uclr_grad_fd_err": g1d["uclr_grad_fd_err"], "max_tan_fd_all": max_tan_fd_all, "y4_equiv": g1d["y4_1site_trans_equiv"], "pdot_fd_err": g1d["pdot_fd_err"]},
        "G2_su2_calib_equilib": {"pass": g2_pass, "max_fp_res": max(fp_res), "min_K_over_Keq": min(min_K_ratios), "max_step_tail": max(max_step_tails), "ens_stat_max": ens_stat_max, "max_stat_rel": max(stat_rels), "delta_SU2_mean": delta_mean, "max_val_rms": max(val_rms), "max_uclr_vs_th": max(uclr_vs_th)},
        "G3_dispersion_quartic": {"pass": g3_pass, "max_slope_err": g3d["max_slope_err"], "bilayer_q": g3d["bilayer_quartic_delta"], "cubic_q": g3d["cubic_quartic_delta"], "max_q_err": g3d["max_quartic_rel_err"]},
        "G4_active_tolman_ctrl": {"pass": g4_pass, "max_euler": max_eul_all, "sky_fd": g4d["sky_g_dir_fd_err"], "k4_fd": g4d["k4_g_dir_fd_err"], "rad_fd": g4d["rad_g_dir_fd_err"], "clk_fd": g4d["clk_g_dir_fd_err"], "k4_eqE": g4d["k4_equal_energy_rel_err"], "max_jump": max_jmp_all, "half_E0_ratio": g4d["half_E0_ratio"]},
        "G5_live_passage_3arm": {"pass": g5_pass, "max_replay_err": g5d["max_replay_rel_err"], "ens_live_vs_avg_err": g5d["ens_live_vs_frozen_avg_rel_err"], "per_seed_scatter": g5d["per_seed_scatter_rel"], "anti_bowl": g5d["anti_bowl_ratio"], "bi_hdt": g5d["bilayer_half_dt_rel_err"], "cub_hdt": g5d["cubic_half_dt_rel_err"], "max_fly_dH": max_fly_dH, "max_fly_norm": max_fly_norm},
        "G6_skyrmion_corelax_ref": {"pass": g6_pass, "meshes_ok": meshes_ok, "cont_shrink": g6d["cont_vir_shrink_ratio"], "asym_err": g6d["asym_E_rel_err"], "corelax_dE_step": cr["E_step12_rel_diff"], "corelax_dK_step": cr["dK_step12_rel_diff"], "corelax_defl_step": cr["defl_step12_rel_diff"], "sup_defl_err": dc["superposition_defl_rel_err"], "taper_105_rel": ts["taper_105_vs_115_rel"], "box_rel": ts["box_112_vs_96_rel"], "taper_135_rel": ts["taper_135_vs_115_big_rel"]},
        "G7_ruler_conformal": {"pass": g7_pass, "max_cg_res": max_cg_res, "max_ruler_an_err": max_ruler_an_err, "max_l24_l32": max_r_l24_l32, "conformal_sky_err": det["g7_conformal_skyrmion"]["arm1_vs_arm0_rel_err"]},
        "G8_closed_y4_symplectic": {"pass": g8_pass, "order4_gain": g8d["order4_step_halving_gain"], "time_rev_err": g8d["time_reversal_err"], "shift12_dy": g8d["shift12_dy_err"], "iso_P_drift": g8d["isolated_single_P_drift"], "max_dH": max_closed_dH},
        "G9_spectral_aliasing": {"pass": g9_pass, "max_nyq": max_smooth_nyq, "max_s_hi": max_smooth_shi, "max_pdot_res_h7": max_pdot_res_h7, "max_pdot_res_h8": max_pdot_res_h8, "max_pdot_res": max_pdot_res, "alias_dP_mat": g9d["max_dP_mat"], "alias_nyq": g9d["nyq_occ"], "alias_gain": g9d["closure_gain"]},
    }
    all_gates = all(v["pass"] for v in gates.values())

    # ---- 9 Stochastic Holm-Bonferroni Primary Tests ----
    raw_tests = {
        "H1": exact_binomial_sign_test([b["star_bowls"]["near"]["dK_tot"] - 2.0 * b["star_bowls"]["far"]["dK_tot"] for b in blocks]),
        "H2a": exact_binomial_sign_test([b["star_gravity"]["bilayer_null_living"]["deflect_nl"] - 1.40 * b["star_gravity"]["bilayer_null_frozen"]["deflect_nl"] for b in blocks]),
        "H2b": exact_binomial_sign_test([b["star_gravity"]["cubic_null"]["deflect_nl"] - 1.40 * b["star_gravity"]["minkg_matched_null"] for b in blocks]),
        "H3": exact_binomial_sign_test([0.02 - b["star_gravity"]["ruler_clock"]["c_local_slope_err_32"] for b in blocks]),
        "H5": exact_binomial_sign_test([
            ((b["skyrmion_block"]["active"]["rad_over_sky"] - b["skyrmion_block"]["active"]["rad_over_k4"]) - 0.85)
            if b["skyrmion_block"]["active"]["all_four_positive"] else -1.0
            for b in blocks
        ]),
        "H6a": exact_binomial_sign_test([b["skyrmion_block"]["bending_b7"]["bilayer_null_living"]["deflect_nl"] - 1.50 * b["skyrmion_block"]["bending_b7"]["bilayer_null_frozen"]["deflect_nl"] for b in blocks]),
        "H6b": exact_binomial_sign_test([b["skyrmion_block"]["bending_b7"]["cubic_null"]["deflect_nl"] - 1.50 * b["skyrmion_block"]["bending_b7"]["minkg_matched_null"] for b in blocks]),
        "H7": exact_binomial_sign_test([math.log10(max(b["pillar4"]["h7_equal_comp"]["closure_gain"], 1e-30)) - 3.0 for b in blocks]),
        "H8": exact_binomial_sign_test([-b["pillar4"]["h8_coherent"]["anti_dP_pulse"] for b in blocks]),
    }
    holm_tests = holm_bonferroni(raw_tests, alpha=ALPHA_HOLM)

    # ---- Secondary Point-Estimate Criteria & 4 Independent Pillar Verdicts ----
    amp_mean = float(np.mean([b["star_bowls"]["amp_near_over_far"] for b in blocks]))
    v1_sec = bool(amp_mean > 2.0 and (0.05 < delta_mean < 0.95) and min(min_K_ratios) > 0.85)

    star_lf = float(np.mean([b["star_gravity"]["liv_over_frz"] for b in blocks]))
    star_lb = float(np.mean([b["star_gravity"]["liv_over_abs_bor"] for b in blocks]))
    star_mn_bi = float(np.mean([b["star_gravity"]["mass_over_null_bi"] for b in blocks]))
    star_cm = float(np.mean([b["star_gravity"]["cub_over_minkg"] for b in blocks]))
    star_mn_cub = float(np.mean([b["star_gravity"]["mass_over_null_cub"] for b in blocks]))
    ext6_star_lf = float(np.mean([b["star_gravity"]["exterior_6bond_excluded"]["liv_over_frz"] for b in blocks]))
    ext6_star_cm = float(np.mean([b["star_gravity"]["exterior_6bond_excluded"]["cub_over_minkg"] for b in blocks]))
    ext6_ov_bi = float(np.mean([b["star_gravity"]["exterior_6bond_excluded"]["source_overlap_frac_bi_liv"] for b in blocks]))
    ext6_ov_cub = float(np.mean([b["star_gravity"]["exterior_6bond_excluded"]["source_overlap_frac_cub"] for b in blocks]))
    star_nltan_max = max(
        max(abs(b["star_gravity"]["bilayer_null_living"]["nl_over_tan"] - 1.0) for b in blocks),
        max(abs(b["star_gravity"]["cubic_null"]["nl_over_tan"] - 1.0) for b in blocks),
    )
    c_loc_mean = float(np.mean([b["star_gravity"]["ruler_clock"]["c_local_32"] for b in blocks]))
    sl_l32_mean = float(np.mean([b["star_gravity"]["ruler_clock"]["L32"]["slope_liv"] for b in blocks]))
    sl_frz_mean = float(np.mean([b["star_gravity"]["ruler_clock"]["L32"]["slope_frz"] for b in blocks]))
    v2_sec = bool(
        star_lf > 1.40 and star_lb > 2.5 and star_mn_bi > 1.50
        and star_cm > 1.40 and star_mn_cub > 1.15 and star_nltan_max < 0.03
        and ext6_star_lf > 1.50 and ext6_star_cm > 1.50
        and abs(c_loc_mean - 1.0) < 0.02 and abs(sl_l32_mean - 0.5) < 0.01 and abs(sl_frz_mean) < 0.01
    )

    rad_sky_mean = float(np.mean([b["skyrmion_block"]["active"]["rad_over_sky"] for b in blocks]))
    rad_clk_mean = float(np.mean([b["skyrmion_block"]["active"]["rad_over_clk"] for b in blocks]))
    rad_k4_mean = float(np.mean([b["skyrmion_block"]["active"]["rad_over_k4"] for b in blocks]))
    pred_rad_sky = float(blocks[0]["skyrmion_block"]["active"]["pred_rad_over_sky"])
    pred_rad_k4 = float(blocks[0]["skyrmion_block"]["active"]["pred_rad_over_k4"])
    all4_pos = all(b["skyrmion_block"]["active"]["all_four_positive"] for b in blocks)
    sky_lf = float(np.mean([b["skyrmion_block"]["bending_b7"]["liv_over_frz"] for b in blocks]))
    sky_lb = float(np.mean([b["skyrmion_block"]["bending_b7"]["liv_over_abs_bor"] for b in blocks]))
    sky_mn = float(np.mean([b["skyrmion_block"]["bending_b7"]["mass_over_null_bi"] for b in blocks]))
    sky_cm = float(np.mean([b["skyrmion_block"]["bending_b7"]["cub_over_minkg"] for b in blocks]))
    sky_nltan_max = max(
        max(abs(b["skyrmion_block"]["bending_b7"]["bilayer_null_living"]["nl_over_tan"] - 1.0) for b in blocks),
        max(abs(b["skyrmion_block"]["bending_b7"]["cubic_null"]["nl_over_tan"] - 1.0) for b in blocks),
    )
    v3_sec = bool(
        all4_pos
        and abs(rad_sky_mean - pred_rad_sky) < 0.12
        and abs(rad_clk_mean - 2.04) < 0.12
        and abs(rad_k4_mean - pred_rad_k4) < 0.12
        and sky_lf > 1.50 and sky_lb > 10.0 and sky_mn > 1.50 and sky_cm > 1.50
        and sky_nltan_max < 0.03
    )

    h7_attr_all = all(
        b["pillar4"]["h7_equal_comp"]["attractive_mom_signs"]
        and b["pillar4"]["h7_equal_comp"]["attractive_pos_signs"]
        for b in blocks
    )
    h7_min_gain = min(b["pillar4"]["h7_equal_comp"]["closure_gain"] for b in blocks)
    h7_p_over_E0_mean = float(np.mean([b["pillar4"]["h7_equal_comp"]["recoil_ratio_p_over_E0"] for b in blocks]))
    h7_pos_mean = float(np.mean([b["pillar4"]["h7_equal_comp"]["recoil_ratio_pos"] for b in blocks]))
    h7_live_E_ratio_mean = float(np.mean([b["pillar4"]["h7_equal_comp"]["recoil_ratio_live_E"] for b in blocks]))
    h8_min_gain = min(b["pillar4"]["h8_coherent"]["closure_gain"] for b in blocks)
    h8_max_bal = max(b["pillar4"]["h8_coherent"]["uptake_balance"] for b in blocks)
    h8_max_fb = max(b["pillar4"]["h8_coherent"]["fb_off_bond_ratio"] for b in blocks)
    v4_sec = bool(
        h7_attr_all and h7_min_gain > 1000.0
        and (1.90 <= h7_p_over_E0_mean <= 2.10) and (1.90 <= h7_pos_mean <= 2.10)
        and h8_min_gain > 1000.0 and h8_max_bal < 0.01 and h8_max_fb < 1e-3
    )

    verdicts = {
        "V1_su2_substrate": {
            "pass": bool(all_gates and holm_tests["H1"]["reject_holm"] and v1_sec),
            "secondary_pass": v1_sec,
            "amp_near_over_far_mean": amp_mean,
            "delta_SU2_fixed_beta_mean": delta_mean,
            "K_eq_near_mean": float(np.mean(K_eqs)),
        },
        "V2_su2_coadjoint_gravity": {
            "pass": bool(all_gates and holm_tests["H2a"]["reject_holm"] and holm_tests["H2b"]["reject_holm"] and holm_tests["H3"]["reject_holm"] and v2_sec),
            "secondary_pass": v2_sec,
            "star_liv_over_frz_mean": star_lf,
            "star_liv_over_abs_bor_mean": star_lb,
            "star_mass_over_null_bi_mean": star_mn_bi,
            "star_cub_over_minkg_mean": star_cm,
            "star_mass_over_null_cub_mean": star_mn_cub,
            "ext6_star_liv_over_frz_mean": ext6_star_lf,
            "ext6_star_cub_over_minkg_mean": ext6_star_cm,
            "source_overlap_frac_bi_mean": ext6_ov_bi,
            "source_overlap_frac_cub_mean": ext6_ov_cub,
            "c_local_32_mean": c_loc_mean,
            "slope_ruler_L32_mean": sl_l32_mean,
            "slope_ruler_frz_mean": sl_frz_mean,
        },
        "V3_gravitating_skyrmion": {
            "pass": bool(all_gates and holm_tests["H5"]["reject_holm"] and holm_tests["H6a"]["reject_holm"] and holm_tests["H6b"]["reject_holm"] and v3_sec),
            "secondary_pass": v3_sec,
            "rad_over_sky_mean": rad_sky_mean,
            "pred_rad_over_sky": pred_rad_sky,
            "rad_over_clk_mean": rad_clk_mean,
            "rad_over_k4_mean": rad_k4_mean,
            "pred_rad_over_k4": pred_rad_k4,
            "sky_b7_liv_over_frz_mean": sky_lf,
            "sky_b7_liv_over_abs_bor_mean": sky_lb,
            "sky_b7_mass_over_null_bi_mean": sky_mn,
            "sky_b7_cub_over_minkg_mean": sky_cm,
        },
        "V4_su2_closed_recoil": {
            "pass": bool(all_gates and holm_tests["H7"]["reject_holm"] and holm_tests["H8"]["reject_holm"] and v4_sec),
            "secondary_pass": v4_sec,
            "h7_min_gain": float(h7_min_gain),
            "h7_p_over_E0_ratio_mean": h7_p_over_E0_mean,
            "h7_pos_ratio_mean": h7_pos_mean,
            "h7_live_E_ratio_mean": h7_live_E_ratio_mean,
            "h7_dyA_pos_mean": float(np.mean([b["pillar4"]["h7_equal_comp"]["dyA_pos"] for b in blocks])),
            "h7_dyB_pos_mean": float(np.mean([b["pillar4"]["h7_equal_comp"]["dyB_pos"] for b in blocks])),
            "h7_dyA_live_E_mean": float(np.mean([b["pillar4"]["h7_equal_comp"]["dyA_live_E"] for b in blocks])),
            "h7_dyB_live_E_mean": float(np.mean([b["pillar4"]["h7_equal_comp"]["dyB_live_E"] for b in blocks])),
            "h8_min_gain": float(h8_min_gain),
            "h8_max_pdot_res": float(max_pdot_res_h8),
            "h8_anti_dP_pulse_mean": float(np.mean([b["pillar4"]["h8_coherent"]["anti_dP_pulse"] for b in blocks])),
            "h8_pulse_only_dP_mean": float(np.mean([b["pillar4"]["h8_coherent"]["pulse_only_dP"] for b in blocks])),
            "h8_bath_excess_dP_mean": float(np.mean([b["pillar4"]["h8_coherent"]["bath_excess_dP"] for b in blocks])),
            "h8_max_uptake_balance": float(h8_max_bal),
            "h8_max_fb_off_ratio": float(h8_max_fb),
        },
    }

    return {
        "n_blocks": int(n_blk),
        "all_gates": bool(all_gates),
        "gates": gates,
        "holm_tests": holm_tests,
        "verdicts": verdicts,
        "all_verdicts_pass": bool(all(v["pass"] for v in verdicts.values())),
        "all_secondary_pass": bool(all(v["secondary_pass"] for v in verdicts.values())),
    }

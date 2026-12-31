"""CB-004 exact confirmatory scoring: 10-test Holm-Bonferroni sign family (H1-H10) and three separated verdicts."""
from __future__ import annotations

import math
from typing import Any

import numpy as np
from scipy.stats import binomtest

from probe_ledger import symmetric_mismatch

ALPHA_FWER = 0.05
TRANSIT_FLOOR = 1e-6
DEFLECT_FLOOR = 1e-6
CLOCK_FLOOR = 1e-7

TEST_ORDER = (
    "H1_flying_native_wep",
    "H2_flying_fixed_separation",
    "H3_opposite_sign_transit",
    "H4_scalar_lapse_vs_discrete_gr",
    "H5_resting_freefall_wep",
    "H6_native_clock_redshift_lpi",
    "H7_fixed_clock_lpi_failure",
    "H8_directional_bond_stress",
    "H9_living_regime_near_gt_far",
    "H10_live_continuing_clr_passage",
)


def exact_sign_test(scores: list[float]) -> dict[str, Any]:
    """Exact one-sided sign test H0: P(S_b > 0) <= 1/2. Ties, NaN, or non-finite values count as non-wins."""
    n = len(scores)
    clean = [float(s) if (s is not None and math.isfinite(s)) else float("-inf") for s in scores]
    wins = int(sum(1 for s in clean if s > 0.0))
    p_exact = float(binomtest(wins, n, 0.5, alternative="greater").pvalue) if n > 0 else 1.0
    finite_vals = [s for s in clean if math.isfinite(s)]
    return {
        "n": n,
        "wins": wins,
        "p_exact_one_sided": p_exact,
        "mean_margin": float(np.mean(finite_vals)) if finite_vals else float("nan"),
        "median_margin": float(np.median(finite_vals)) if finite_vals else float("nan"),
        "min_margin": float(np.min(finite_vals)) if finite_vals else float("nan"),
        "max_margin": float(np.max(finite_vals)) if finite_vals else float("nan"),
        "per_block_margins": [float(s) for s in clean],
    }


def holm_bonferroni(tests: dict[str, dict[str, Any]], alpha: float = ALPHA_FWER) -> dict[str, dict[str, Any]]:
    """Step-down Holm-Bonferroni FWER adjustment across all m tests."""
    names = list(tests.keys())
    m = len(names)
    order = sorted(range(m), key=lambda i: (tests[names[i]]["p_exact_one_sided"], names[i]))
    p_adj = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * tests[names[idx]]["p_exact_one_sided"])
        running_max = max(running_max, val)
        p_adj[idx] = running_max
    out: dict[str, dict[str, Any]] = {}
    for i, name in enumerate(names):
        rec = dict(tests[name])
        rec["p_holm"] = float(p_adj[i])
        rec["passed_holm"] = bool(p_adj[i] < alpha)
        out[name] = rec
    return out


def compute_block_metrics(block_row: dict[str, Any], flat_ref: dict[str, Any],
                          species_meta: dict[str, Any]) -> dict[str, Any]:
    """Derive all paired block observables, PPN diagnostics, and H1-H10 signed block margins from raw rows."""
    fly_n = block_row["flying_near"]
    fly_f = block_row["flying_far"]
    flat_fly = flat_ref["flying"]

    daP = {sp: fly_n[sp]["daP"] - flat_fly[sp]["daP"] for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")}
    daY = {sp: fly_n[sp]["daY"] - flat_fly[sp]["daY"] for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")}
    dT = {sp: fly_n[sp]["transit_T"] - flat_fly[sp]["transit_T"] for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")}
    daP_null_far = fly_f["null"]["daP"] - flat_fly["null"]["daP"]
    dT_null_far = fly_f["null"]["transit_T"] - flat_fly["null"]["transit_T"]

    v0 = flat_fly["null"]["vg_eff"]
    beta1 = flat_fly["mass_light"]["vg_eff"] / v0
    beta2 = flat_fly["mass_heavy"]["vg_eff"] / v0
    fm1 = species_meta["mass_light"]["kinetic_fraction_fm"]
    fm2 = species_meta["mass_heavy"]["kinetic_fraction_fm"]

    R_P = {sp: daP[sp] / daP["null"] for sp in ("mass_light", "mass_heavy", "fix_light", "fix_heavy")}

    def _g_cont(R: float, b: float) -> float:
        den = b * b * (R - 1.0)
        return (1.0 - b * b * R) / den if abs(den) > 1e-12 else float("nan")

    def _g_disc(R: float, b: float, fm: float) -> float:
        den = b * b * R - fm
        return (1.0 - b * b * R) / den if abs(den) > 1e-12 else float("nan")

    # Exact 3D finite-packet Born forward ratios evaluated strictly on canonical scalar-projected K_scalar
    born0 = block_row["born_scalar"]
    born1 = block_row["born_gr"]
    born_full = block_row.get("born_full_scalar")
    R_born0 = {sp: born0[sp]["daP_born"] / born0["null"]["daP_born"] for sp in ("mass_light", "mass_heavy")}
    R_born1 = {sp: born1[sp]["daP_born"] / born1["null"]["daP_born"] for sp in ("mass_light", "mass_heavy")}
    R_born_full = (
        {sp: born_full[sp]["daP_born"] / born_full["null"]["daP_born"] for sp in ("mass_light", "mass_heavy")}
        if born_full is not None else None
    )
    e0_m1 = abs(R_P["mass_light"] - R_born0["mass_light"]) / max(abs(R_born0["mass_light"]), 1e-12)
    e0_m2 = abs(R_P["mass_heavy"] - R_born0["mass_heavy"]) / max(abs(R_born0["mass_heavy"]), 1e-12)
    e1_m1 = abs(R_P["mass_light"] - R_born1["mass_light"]) / max(abs(R_born1["mass_light"]), 1e-12)
    e1_m2 = abs(R_P["mass_heavy"] - R_born1["mass_heavy"]) / max(abs(R_born1["mass_heavy"]), 1e-12)

    # H1: Flying native WEP equivalence (< 5% symmetric mismatch, both inward)
    wep_fly_mismatch = symmetric_mismatch(daP["mass_light"], daP["mass_heavy"])
    s_H1 = min(0.05 - wep_fly_mismatch, -daP["mass_light"] / DEFLECT_FLOOR - 1.0, -daP["mass_heavy"] / DEFLECT_FLOOR - 1.0)

    # H2: Both native inward deflections > 2x respective fixed controls
    s_H2 = min(
        (-daP["mass_light"]) - 2.0 * (-daP["fix_light"]),
        (-daP["mass_heavy"]) - 2.0 * (-daP["fix_heavy"]),
    )

    # H3: Opposite-sign transit time (native massive early; null & fixed late beyond floor)
    s_H3 = min(
        -dT["mass_light"], -dT["mass_heavy"],
        dT["null"], dT["fix_light"], dT["fix_heavy"],
    ) - TRANSIT_FLOOR

    # H4: Exact 3D finite-packet scalar-lapse vs discrete GR comparator
    s_H4 = min(0.05 - e0_m1, 0.05 - e0_m2, (e1_m1 - e0_m1) - 0.15, (e1_m2 - e0_m2) - 0.15)

    # H5: Resting free-fall WEP (quadrature-averaged T=5.5, mu=1.60 vs 2.80)
    ff = block_row["resting_freefall"]
    ff_flat = flat_ref["resting_freefall"]
    dy_n1 = ff["nat_m1"]["dy"] - ff_flat["nat_m1"]["dy"]
    dy_n2 = ff["nat_m2"]["dy"] - ff_flat["nat_m2"]["dy"]
    dy_f1 = ff["fix_m1"]["dy"] - ff_flat["fix_m1"]["dy"]
    dy_f2 = ff["fix_m2"]["dy"] - ff_flat["fix_m2"]["dy"]
    ff_nat_mis = symmetric_mismatch(dy_n1, dy_n2)
    ff_fix_mis = symmetric_mismatch(dy_f1, dy_f2)
    s_H5 = min(0.10 - ff_nat_mis, (ff_fix_mis - ff_nat_mis) - 0.20, -dy_n1 / DEFLECT_FLOOR - 1.0, -dy_n2 / DEFLECT_FLOOR - 1.0)

    # H6 & H7: Identical-eigenvector bound material clocks (Verlet-inverted!)
    clk = block_row["clocks"]
    clk_flat = flat_ref["clocks"]
    dnu = {k: (clk[k]["w_true"] - clk_flat[k]["w_true"]) / clk_flat[k]["w_true"] for k in ("nat_A", "nat_B", "fix_A", "fix_B")}
    ray = {k: clk[k]["rayleigh_pred"] for k in ("nat_A", "nat_B", "fix_A", "fix_B")}
    clk_err_A = abs(dnu["nat_A"] - ray["nat_A"]) / max(abs(ray["nat_A"]), 1e-12)
    clk_err_B = abs(dnu["nat_B"] - ray["nat_B"]) / max(abs(ray["nat_B"]), 1e-12)
    clk_nat_mis = symmetric_mismatch(dnu["nat_A"], dnu["nat_B"])
    clk_fix_mis = symmetric_mismatch(dnu["fix_A"], dnu["fix_B"])
    s_H6 = min(
        0.03 - clk_err_A, 0.03 - clk_err_B, 0.02 - clk_nat_mis,
        -dnu["nat_A"] / CLOCK_FLOOR - 1.0, -dnu["nat_B"] / CLOCK_FLOOR - 1.0,
    )
    s_H7 = (clk_fix_mis - clk_nat_mis) - 0.20

    # H8: Genuine microscopic non-scalar directional bond stress Q_aniso_residual < 0
    Q_res = float(block_row["bowl_near_meta"]["stress_sym"]["Q_aniso_residual"])
    s_H8 = -Q_res

    # H9: Living-regime enhancement (near inward null > 1.10 * far inward null)
    s_H9 = (-daP["null"]) - 1.10 * (-daP_null_far)

    # H10: Continuing live dK/dt != 0 CLR passage with exact B^T backreaction
    live = block_row["live_clr"]
    daP_live_null = live["null"]["src_on_fb_on"]["daP"] - live["null"]["src_off_fb_on"]["daP"]
    dT_live_null = live["null"]["src_on_fb_on"]["transit_T"] - live["null"]["src_off_fb_on"]["transit_T"]
    daP_live_m2 = live["mass_heavy"]["src_on_fb_on"]["daP"] - live["mass_heavy"]["src_off_fb_on"]["daP"]
    dT_live_m2 = live["mass_heavy"]["src_on_fb_on"]["transit_T"] - live["mass_heavy"]["src_off_fb_on"]["transit_T"]

    r_live_da_null = daP_live_null / daP["null"] if abs(daP["null"]) > 1e-15 else float("-inf")
    r_live_dT_null = dT_live_null / dT["null"] if abs(dT["null"]) > 1e-15 else float("-inf")
    r_live_da_m2 = daP_live_m2 / daP["mass_heavy"] if abs(daP["mass_heavy"]) > 1e-15 else float("-inf")
    r_live_dT_m2 = dT_live_m2 / dT["mass_heavy"] if abs(dT["mass_heavy"]) > 1e-15 else float("-inf")
    s_H10 = min(r_live_da_null, r_live_dT_null, r_live_da_m2, r_live_dT_m2) - 0.50

    return {
        "block": int(block_row["block"]),
        "daP": daP,
        "daY": daY,
        "dT": dT,
        "daP_null_far": float(daP_null_far),
        "dT_null_far": float(dT_null_far),
        "R_P": R_P,
        "R_born_scalar": R_born0,
        "R_born_gr": R_born1,
        "R_born_full_scalar": R_born_full,
        "born_rel_err_scalar": {"mass_light": float(e0_m1), "mass_heavy": float(e0_m2)},
        "born_rel_err_gr": {"mass_light": float(e1_m1), "mass_heavy": float(e1_m2)},
        "gamma_cont": {"mass_light": float(_g_cont(R_P["mass_light"], beta1)), "mass_heavy": float(_g_cont(R_P["mass_heavy"], beta2))},
        "gamma_disc": {"mass_light": float(_g_disc(R_P["mass_light"], beta1, fm1)), "mass_heavy": float(_g_disc(R_P["mass_heavy"], beta2, fm2))},
        "wep_fly_mismatch": float(wep_fly_mismatch),
        "ff_dy": {"nat_m1": float(dy_n1), "nat_m2": float(dy_n2), "fix_m1": float(dy_f1), "fix_m2": float(dy_f2)},
        "ff_a_ehren": {k: float(ff[k]["a_ehren"] - ff_flat[k]["a_ehren"]) for k in ("nat_m1", "nat_m2", "fix_m1", "fix_m2")},
        "ff_nat_mismatch": float(ff_nat_mis),
        "ff_fix_mismatch": float(ff_fix_mis),
        "clock_dnu": dnu,
        "clock_rayleigh": ray,
        "clock_nat_mismatch": float(clk_nat_mis),
        "clock_fix_mismatch": float(clk_fix_mis),
        "clock_fix_ratio_A_over_B": float(dnu["fix_A"] / dnu["fix_B"]) if abs(dnu["fix_B"]) > 1e-18 else float("nan"),
        "Q_aniso_residual": Q_res,
        "ext_non_scalar_l2_frac": float(block_row["bowl_near_meta"]["stress_sym"]["ext_non_scalar_l2_frac"]),
        "live_subtracted": {
            "daP_null": float(daP_live_null), "dT_null": float(dT_live_null),
            "daP_mass_heavy": float(daP_live_m2), "dT_mass_heavy": float(dT_live_m2),
            "ratios_vs_snapshot": {
                "daP_null": float(r_live_da_null), "dT_null": float(r_live_dT_null),
                "daP_mass_heavy": float(r_live_da_m2), "dT_mass_heavy": float(r_live_dT_m2),
            },
        },
        "margins": {
            "H1_flying_native_wep": float(s_H1),
            "H2_flying_fixed_separation": float(s_H2),
            "H3_opposite_sign_transit": float(s_H3),
            "H4_scalar_lapse_vs_discrete_gr": float(s_H4),
            "H5_resting_freefall_wep": float(s_H5),
            "H6_native_clock_redshift_lpi": float(s_H6),
            "H7_fixed_clock_lpi_failure": float(s_H7),
            "H8_directional_bond_stress": float(s_H8),
            "H9_living_regime_near_gt_far": float(s_H9),
            "H10_live_continuing_clr_passage": float(s_H10),
        },
    }


def summarize_study(block_metrics: list[dict[str, Any]], gates: dict[str, bool]) -> dict[str, Any]:
    """Aggregate per-block metrics, run exact Holm-Bonferroni family, and emit three separated verdicts."""
    raw_tests = {
        h: exact_sign_test([bm["margins"][h] for bm in block_metrics])
        for h in TEST_ORDER
    }
    holm = holm_bonferroni(raw_tests, alpha=ALPHA_FWER)

    def _mean_se(vals: list[float]) -> dict[str, float]:
        arr = np.array(vals, dtype=np.float64)
        se = float(np.std(arr, ddof=1) / math.sqrt(len(arr))) if len(arr) > 1 else 0.0
        return {"mean": float(np.mean(arr)), "se": se, "min": float(np.min(arr)), "max": float(np.max(arr))}

    aggregates = {
        "daP": {sp: _mean_se([bm["daP"][sp] for bm in block_metrics]) for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")},
        "daY": {sp: _mean_se([bm["daY"][sp] for bm in block_metrics]) for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")},
        "dT": {sp: _mean_se([bm["dT"][sp] for bm in block_metrics]) for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")},
        "daP_null_far": _mean_se([bm["daP_null_far"] for bm in block_metrics]),
        "R_P": {sp: _mean_se([bm["R_P"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy", "fix_light", "fix_heavy")},
        "R_born_scalar": {sp: _mean_se([bm["R_born_scalar"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "R_born_gr": {sp: _mean_se([bm["R_born_gr"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "born_rel_err_scalar": {sp: _mean_se([bm["born_rel_err_scalar"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "born_rel_err_gr": {sp: _mean_se([bm["born_rel_err_gr"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "gamma_cont": {sp: _mean_se([bm["gamma_cont"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "gamma_disc": {sp: _mean_se([bm["gamma_disc"][sp] for bm in block_metrics]) for sp in ("mass_light", "mass_heavy")},
        "wep_fly_mismatch": _mean_se([bm["wep_fly_mismatch"] for bm in block_metrics]),
        "ff_dy": {k: _mean_se([bm["ff_dy"][k] for bm in block_metrics]) for k in ("nat_m1", "nat_m2", "fix_m1", "fix_m2")},
        "ff_nat_mismatch": _mean_se([bm["ff_nat_mismatch"] for bm in block_metrics]),
        "ff_fix_mismatch": _mean_se([bm["ff_fix_mismatch"] for bm in block_metrics]),
        "clock_dnu": {k: _mean_se([bm["clock_dnu"][k] for bm in block_metrics]) for k in ("nat_A", "nat_B", "fix_A", "fix_B")},
        "clock_nat_mismatch": _mean_se([bm["clock_nat_mismatch"] for bm in block_metrics]),
        "clock_fix_mismatch": _mean_se([bm["clock_fix_mismatch"] for bm in block_metrics]),
        "clock_fix_ratio_A_over_B": _mean_se([bm["clock_fix_ratio_A_over_B"] for bm in block_metrics]),
        "Q_aniso_residual": _mean_se([bm["Q_aniso_residual"] for bm in block_metrics]),
        "ext_non_scalar_l2_frac": _mean_se([bm["ext_non_scalar_l2_frac"] for bm in block_metrics]),
        "live_ratios_vs_snapshot": {
            k: _mean_se([bm["live_subtracted"]["ratios_vs_snapshot"][k] for bm in block_metrics])
            for k in ("daP_null", "dT_null", "daP_mass_heavy", "dT_mass_heavy")
        },
    }

    all_gates = all(gates.values())
    mat_univ_ids = ("H1_flying_native_wep", "H2_flying_fixed_separation", "H3_opposite_sign_transit",
                    "H5_resting_freefall_wep", "H6_native_clock_redshift_lpi", "H7_fixed_clock_lpi_failure")
    geom_ids = ("H4_scalar_lapse_vs_discrete_gr", "H8_directional_bond_stress", "H9_living_regime_near_gt_far")
    live_ids = ("H10_live_continuing_clr_passage",)

    verdicts = {
        "all_integrity_gates_pass": bool(all_gates),
        "n_holm_passed": int(sum(1 for h in TEST_ORDER if holm[h]["passed_holm"])),
        "n_holm_total": len(TEST_ORDER),
        "material_universality": bool(all_gates and all(holm[h]["passed_holm"] for h in mat_univ_ids)),
        "effective_geometry_and_directional_stress": bool(all_gates and all(holm[h]["passed_holm"] for h in geom_ids)),
        "open_system_live_clr_exchange": bool(all_gates and all(holm[h]["passed_holm"] for h in live_ids)),
        "closed_system_total_energy_momentum_conservation": "OPEN_DEFERRED_TO_DYNAMICAL_SOURCE_AND_RECOIL_STAGE",
    }
    return {
        "n_blocks": len(block_metrics),
        "gates": gates,
        "tests": holm,
        "aggregates": aggregates,
        "verdicts": verdicts,
    }

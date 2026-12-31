"""CB-005 exact confirmatory scoring: 10-test Holm-Bonferroni sign family (H1-H10) and three separated verdicts."""
from __future__ import annotations

import math
from typing import Any

import numpy as np
from scipy.stats import binomtest

from recoil_ledger import symmetric_mismatch

ALPHA_FWER = 0.05

TEST_ORDER = (
    "H1_unpinned_active_bowl",
    "H2_active_mass_universality_vs_fixed",
    "H3_living_near_gt_far_source",
    "H4_passive_probe_live_history",
    "H5_open_two_body_mutual_attraction",
    "H6_open_unequal_centroid_ratio",
    "H7_open_action_reaction_vs_controls",
    "H8_open_retarded_wake_turnover",
    "H9_closed_unequal_recoil_and_fixB",
    "H10_closed_field_radiation_closure",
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


def compute_block_metrics(block_row: dict[str, Any]) -> dict[str, Any]:
    """Derive all paired per-block observables and H1-H10 signed margins from raw block rows."""
    p1 = block_row["pillar1"]
    b_nA = float(p1["nat_A"]["bowl_r23"])
    b_nB = float(p1["nat_B"]["bowl_r23"])
    b_fA = float(p1["fix_A"]["bowl_r23"])
    b_fB = float(p1["fix_B"]["bowl_r23"])
    b_far = float(p1["far_nat_A"]["bowl_r23"])

    p1_nat_mis = symmetric_mismatch(b_nA, b_nB)
    p1_fix_mis = symmetric_mismatch(b_fA, b_fB)
    p1_nat_ratio = b_nA / b_nB if abs(b_nB) > 1e-18 else float("nan")
    p1_fix_ratio = b_fA / b_fB if abs(b_fB) > 1e-18 else float("nan")
    p1_near_far_ratio = b_nA / b_far if abs(b_far) > 1e-18 else float("nan")

    pr_nA = float(p1["nat_A"]["probe_live_inward_dy"])
    pr_nB = float(p1["nat_B"]["probe_live_inward_dy"])
    pr_fA = float(p1["fix_A"]["probe_live_inward_dy"])
    pr_fB = float(p1["fix_B"]["probe_live_inward_dy"])
    pr_nat_mis = symmetric_mismatch(pr_nA, pr_nB)
    pr_fix_mis = symmetric_mismatch(pr_fA, pr_fB)
    pr_nat_ratio = pr_nA / pr_nB if abs(pr_nB) > 1e-18 else float("nan")
    pr_fix_ratio = pr_fA / pr_fB if abs(pr_fB) > 1e-18 else float("nan")

    # H1: Unpinned living active-source exterior bowl (both nat_A and nat_B > 1e-4)
    s_H1 = min(b_nA, b_nB) - 1e-4

    # H2: Active-mass universality (< 15% mismatch) vs fixed-mass > 2x breakdown
    s_H2 = min(0.15 - p1_nat_mis, (p1_fix_mis - p1_nat_mis) - 0.50, p1_fix_ratio - 2.0)

    # H3: Living near-critical amplification (near > 1.25 * far)
    s_H3 = b_nA - 1.25 * b_far

    # H4: Passive test probe on recorded live bond histories K(t)
    s_H4 = min(
        0.15 - pr_nat_mis,
        (pr_fix_mis - pr_nat_mis) - 0.50,
        pr_fix_ratio - 2.0,
        pr_nA / 1e-5 - 1.0,
        pr_nB / 1e-5 - 1.0,
    )

    # Pillar 2A: Live open two-body recoil
    p2a = block_row["pillar2_twobody"]
    dyA_o = float(p2a["dyA"])
    dyB_o = float(p2a["dyB"])
    dPA_o = float(p2a["dPA"])
    dPB_o = float(p2a["dPB"])
    rat_o = float(p2a["abs_dyA_over_dyB"])
    imb_o = float(p2a["imbal_open"])
    imb_nr = float(p2a["imbal_nonrecip"])
    nr_ret = float(p2a["nonrecip_retention"])
    fixB_o = float(p2a["fixB_dPA_ratio"])
    # True time-integrated effective inertia ratio m_B^eff / m_A^eff = |(dyA / J_A) / (dyB / J_B)| (Astra P1.1)
    time_int_inertia_o = float(p2a["time_int_inertia_ratio"])

    # H5: Unpinned mutual inward attraction in BOTH independent centroid (>5e-6) and spectral momentum (>1e-7)
    s_H5 = min(dyA_o / 5e-6 - 1.0, (-dyB_o) / 5e-6 - 1.0, dPA_o / 1e-7 - 1.0, (-dPB_o) / 1e-7 - 1.0)

    # H6: Open unequal-body inertial scaling: raw lighter Body A moves >1.6x farther than heavier Body B,
    # AND exact time-integrated momentum-normalized inertia ratio lies within [1.50, 2.50] around E_B/E_A = 2.0
    s_H6 = min(rat_o - 1.60, 0.50 - abs(time_int_inertia_o - 2.0))

    # H7: Open action-reaction symmetry (<0.30) vs 100% non-reciprocal violation and >80% fixed-B magnitude collapse
    s_H7 = min(0.30 - imb_o, (imb_nr - imb_o) - 0.50, nr_ret - 0.50, 0.20 - abs(fixB_o))

    # Pillar 2B: Open retarded wake drag turnover
    p2b = block_row["pillar2_wake"]
    w_int = float(p2b["interior_mean_drag"])
    w_end = float(p2b["endpoint_max_drag"])
    # H8: Strictly positive retarding wake drag (>1e-5) AND broad non-monotonic turnover (> 1.25x endpoints)
    s_H8 = min(w_int - 1.25 * max(w_end, 0.0), w_int - 1e-5)

    # Pillar 3: Closed autonomous Hamiltonian H_closed
    p3 = block_row["pillar3_closed"]
    dyA_c = float(p3["dyA"])
    dyB_c = float(p3["dyB"])
    rat_c = float(p3["abs_dyA_over_dyB"])
    fixB_c = float(p3["fixB_dPA_ratio"])
    n_mat = float(p3["norm_matter_imbal"])
    n_tot = float(p3["norm_total_imbal"])

    # H9: Closed unequal recoil (raw |dyA/dyB| within +/-12.5% of 2.0) + >80% fixed-B magnitude collapse + >1e-5 drop
    s_H9 = min(0.25 - abs(rat_c - 2.0), 0.20 - abs(fixB_c), dyA_c / 1e-5 - 1.0, (-dyB_c) / 1e-5 - 1.0)

    # H10: Closed field radiation closure (matter-only > 1% non-conserved, total < 1e-4)
    s_H10 = min(n_mat - 0.01, 1e-4 - n_tot)

    return {
        "block": int(block_row["block"]),
        "p1_bowl_r23": {"nat_A": b_nA, "nat_B": b_nB, "fix_A": b_fA, "fix_B": b_fB, "far_nat_A": b_far},
        "p1_nat_ratio": float(p1_nat_ratio),
        "p1_fix_ratio": float(p1_fix_ratio),
        "p1_nat_mismatch": float(p1_nat_mis),
        "p1_fix_mismatch": float(p1_fix_mis),
        "p1_near_far_ratio": float(p1_near_far_ratio),
        "p1_probe_live_dy": {"nat_A": pr_nA, "nat_B": pr_nB, "fix_A": pr_fA, "fix_B": pr_fB},
        "p1_probe_nat_ratio": float(pr_nat_ratio),
        "p1_probe_fix_ratio": float(pr_fix_ratio),
        "p2_open": {
            "dyA": dyA_o, "dyB": dyB_o, "dPA": dPA_o, "dPB": dPB_o,
            "int_PA": float(p2a["int_PA"]), "int_PB": float(p2a["int_PB"]),
            "tau_eff_A": float(p2a["tau_eff_A"]), "tau_eff_B": float(p2a["tau_eff_B"]),
            "abs_dyA_over_dyB": rat_o, "time_int_inertia_ratio": time_int_inertia_o,
            "imbal_open": imb_o, "nonrecip_retention": nr_ret, "fixB_dPA_ratio": fixB_o,
        },
        "p2_wake": {
            "interior_mean_drag": w_int, "endpoint_max_drag": w_end,
            "turnover_ratio": float(p2b["turnover_ratio"]),
            "peak_eta": float(p2b["peak_eta"]),
            "interior_dipole": float(p2b["mean_interior_dipole"]),
        },
        "p3_closed": {
            "dyA": dyA_c, "dyB": dyB_c, "abs_dyA_over_dyB": rat_c,
            "fixB_dPA_ratio": fixB_c,
            "norm_matter_imbal": n_mat, "norm_total_imbal": n_tot,
            "closure_gain_factor": float(p3["closure_gain_factor"]),
            "max_H_rel_drift": float(p3["max_H_rel_drift"]),
            "max_H_over_HK": float(p3["max_H_over_HK"]),
            "max_kick_closure_err": float(p3["max_kick_closure_err"]),
        },
        "margins": {
            "H1_unpinned_active_bowl": float(s_H1),
            "H2_active_mass_universality_vs_fixed": float(s_H2),
            "H3_living_near_gt_far_source": float(s_H3),
            "H4_passive_probe_live_history": float(s_H4),
            "H5_open_two_body_mutual_attraction": float(s_H5),
            "H6_open_unequal_centroid_ratio": float(s_H6),
            "H7_open_action_reaction_vs_controls": float(s_H7),
            "H8_open_retarded_wake_turnover": float(s_H8),
            "H9_closed_unequal_recoil_and_fixB": float(s_H9),
            "H10_closed_field_radiation_closure": float(s_H10),
        },
    }


def summarize_study(block_metrics: list[dict[str, Any]], gates: dict[str, bool]) -> dict[str, Any]:
    """Compute exact 10-test Holm-Bonferroni sign family and three separated CB-005 verdicts."""
    raw_tests = {
        h: exact_sign_test([bm["margins"][h] for bm in block_metrics])
        for h in TEST_ORDER
    }
    holm_tests = holm_bonferroni(raw_tests, alpha=ALPHA_FWER)

    def _agg(fn) -> dict[str, float]:
        vals = [float(fn(bm)) for bm in block_metrics]
        arr = np.array(vals, dtype=np.float64)
        se = float(np.std(arr, ddof=1) / math.sqrt(len(arr))) if len(arr) > 1 else 0.0
        return {
            "mean": float(np.mean(arr)),
            "se": se,
            "min": float(np.min(arr)),
            "max": float(np.max(arr)),
        }

    agg = {
        "p1_nat_ratio": _agg(lambda bm: bm["p1_nat_ratio"]),
        "p1_fix_ratio": _agg(lambda bm: bm["p1_fix_ratio"]),
        "p1_near_far_ratio": _agg(lambda bm: bm["p1_near_far_ratio"]),
        "p1_probe_nat_ratio": _agg(lambda bm: bm["p1_probe_nat_ratio"]),
        "p1_probe_fix_ratio": _agg(lambda bm: bm["p1_probe_fix_ratio"]),
        "p2_open_dyA": _agg(lambda bm: bm["p2_open"]["dyA"]),
        "p2_open_dyB": _agg(lambda bm: bm["p2_open"]["dyB"]),
        "p2_open_abs_dyA_over_dyB": _agg(lambda bm: bm["p2_open"]["abs_dyA_over_dyB"]),
        "p2_open_time_int_inertia_ratio": _agg(lambda bm: bm["p2_open"]["time_int_inertia_ratio"]),
        "p2_open_imbal": _agg(lambda bm: bm["p2_open"]["imbal_open"]),
        "p2_open_fixB_dPA_ratio": _agg(lambda bm: bm["p2_open"]["fixB_dPA_ratio"]),
        "p2_wake_interior_drag": _agg(lambda bm: bm["p2_wake"]["interior_mean_drag"]),
        "p2_wake_turnover_ratio": _agg(lambda bm: bm["p2_wake"]["turnover_ratio"]),
        "p3_closed_dyA": _agg(lambda bm: bm["p3_closed"]["dyA"]),
        "p3_closed_dyB": _agg(lambda bm: bm["p3_closed"]["dyB"]),
        "p3_closed_abs_dyA_over_dyB": _agg(lambda bm: bm["p3_closed"]["abs_dyA_over_dyB"]),
        "p3_closed_fixB_dPA_ratio": _agg(lambda bm: bm["p3_closed"]["fixB_dPA_ratio"]),
        "p3_norm_matter_imbal": _agg(lambda bm: bm["p3_closed"]["norm_matter_imbal"]),
        "p3_norm_total_imbal": _agg(lambda bm: bm["p3_closed"]["norm_total_imbal"]),
        "p3_closure_gain_factor": _agg(lambda bm: bm["p3_closed"]["closure_gain_factor"]),
    }

    all_gates = all(gates.values())
    p1_pass = all_gates and all(holm_tests[h]["passed_holm"] for h in TEST_ORDER[0:4])
    p2_pass = all_gates and all(holm_tests[h]["passed_holm"] for h in TEST_ORDER[4:8])
    p3_pass = all_gates and all(holm_tests[h]["passed_holm"] for h in TEST_ORDER[8:10])

    verdicts = {
        "all_integrity_gates_passed": bool(all_gates),
        "active_mass_universality_open_clr": bool(p1_pass),
        "two_body_recoil_and_wake_open_clr": bool(p2_pass),
        "closed_effective_clr_energy_momentum_conservation": bool(p3_pass),
        "momentum_scope": "LOW_UMKLAPP_SPECTRAL_CLOSURE",
        "microscopic_hamiltonian_spin_bath_closure": "EFFECTIVE_FREE_ENERGY_CLOSED_MICROSCOPIC_SPIN_INERTIA_OPEN",
    }
    return {
        "n_blocks": len(block_metrics),
        "alpha_fwer": ALPHA_FWER,
        "gates": dict(gates),
        "holm_tests": holm_tests,
        "aggregates": agg,
        "verdicts": verdicts,
    }

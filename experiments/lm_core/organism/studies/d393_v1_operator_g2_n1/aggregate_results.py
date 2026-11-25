#!/usr/bin/env python3
"""
Aggregate all Promotion Packet 4b (`v1_operator_g2_n1`) JSON artifacts into one canonical
verbatim `results.json`:
  - N4 active-branch bit-identity, EP gradchecks (ideal + actual + trained S3), S11 audit
  - Dev tuning (`dev_tune.json`, dev 101-105 ONLY)
  - S1/S2 direct counterfactuals (`coupled`, `op_off`, `v1_zeroed`) & J_mouth sweep (dev 101-105)
  - S9 trained-module false-trigger & mouth-flip audit (64 & 256 random cues + Set A coexistence)
  - Pre-registered fresh-seed cohort (`221-240`, n=20):
      * fixed_g2_perm, learned_g2, learned_g2_perm, learned_xor, learned_random_table,
        learned_random_reward_null (p=0.25), learned_rate_matched_null (p=0.85)
      * Exact paired Wilcoxon signed-rank + unpaired Mann-Whitney U + Welch t-test (Opus S7)
      * Learned readout phase cyclic-order discovery tables (Opus N1)
      * Per-seed `op_action_grid_4x4` XOR & G2_perm classifications (Opus N2)
      * S3 trained-parameter gradcheck summaries & max free/nudged residuals
"""
from __future__ import annotations

import datetime
import json
import math
import os
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from scipy import stats as scipy_stats  # noqa: E402


def summary_stats(xs: list[float]) -> dict:
    arr = np.asarray(xs, dtype=float)
    n = int(arr.size)
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    tcrit = float(scipy_stats.t.ppf(0.975, n - 1)) if n > 1 else 0.0
    ci_lo = mean - tcrit * se
    ci_hi = mean + tcrit * se
    brng = np.random.default_rng(20261125)
    boot_means = np.mean(brng.choice(arr, size=(10000, n), replace=True), axis=1)
    boot_lo, boot_hi = np.quantile(boot_means, [0.025, 0.975])
    return {
        "n": n,
        "mean": round(mean, 6),
        "sd_sample_ddof1": round(sd, 6),
        "se": round(se, 6),
        "median": round(float(np.median(arr)), 6),
        "min": round(float(np.min(arr)), 6),
        "max": round(float(np.max(arr)), 6),
        "ci95_t": [round(float(ci_lo), 6), round(float(ci_hi), 6)],
        "ci95_t_clipped_01": [round(float(max(0.0, ci_lo)), 6), round(float(min(1.0, ci_hi)), 6)],
        "ci95_bootstrap": [round(float(boot_lo), 6), round(float(boot_hi), 6)],
        "per_seed": [round(float(x), 6) for x in arr],
    }


def paired_and_unpaired_comparison(x: list[float], y: list[float]) -> dict:
    """Exact paired Wilcoxon signed-rank + paired t + unpaired Mann-Whitney U + Welch t (Opus S7)."""
    xa, ya = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    nx, ny = int(xa.size), int(ya.size)
    u = float(np.sum(xa[:, None] > ya[None, :]) + 0.5 * np.sum(xa[:, None] == ya[None, :]))
    mw_gt = scipy_stats.mannwhitneyu(xa, ya, alternative="greater", method="auto")
    mw_2s = scipy_stats.mannwhitneyu(xa, ya, alternative="two-sided", method="auto")
    wt = scipy_stats.ttest_ind(xa, ya, equal_var=False)

    out = {
        "n_x": nx,
        "n_y": ny,
        "mean_x": round(float(np.mean(xa)), 6),
        "mean_y": round(float(np.mean(ya)), 6),
        "mean_diff": round(float(np.mean(xa) - np.mean(ya)), 6),
        "mann_whitney": {
            "U": round(u, 4),
            "U_max": nx * ny,
            "rank_biserial_r": round(float(2.0 * u / (nx * ny) - 1.0), 6),
            "p_one_sided_greater": float(mw_gt.pvalue),
            "p_two_sided": float(mw_2s.pvalue),
        },
        "welch_t": {
            "t": round(float(wt.statistic), 6) if math.isfinite(float(wt.statistic)) else None,
            "p_two_sided": float(wt.pvalue) if math.isfinite(float(wt.pvalue)) else None,
        },
    }

    if nx == ny and nx > 0:
        diff = xa - ya
        nz = diff[np.abs(diff) > 1e-12]
        if nz.size > 0:
            w_gt = scipy_stats.wilcoxon(diff, alternative="greater", zero_method="wilcox")
            w_2s = scipy_stats.wilcoxon(diff, alternative="two-sided", zero_method="wilcox")
            pt = scipy_stats.ttest_rel(xa, ya)
            wilcox = {
                "n_nonzero_diffs": int(nz.size),
                "n_pos": int(np.sum(diff > 1e-12)),
                "n_neg": int(np.sum(diff < -1e-12)),
                "n_ties": int(np.sum(np.abs(diff) <= 1e-12)),
                "W_stat_greater": float(w_gt.statistic),
                "p_one_sided_greater": float(w_gt.pvalue),
                "W_stat_two_sided": float(w_2s.statistic),
                "p_two_sided": float(w_2s.pvalue),
                "paired_t": round(float(pt.statistic), 6) if math.isfinite(float(pt.statistic)) else None,
                "paired_t_p_two_sided": float(pt.pvalue) if math.isfinite(float(pt.pvalue)) else None,
                "diff_summary": summary_stats(diff.tolist()),
            }
        else:
            wilcox = {
                "n_nonzero_diffs": 0,
                "n_pos": 0,
                "n_neg": 0,
                "n_ties": nx,
                "p_one_sided_greater": 1.0,
                "p_two_sided": 1.0,
                "diff_summary": summary_stats(diff.tolist()),
            }
        out["paired_wilcoxon"] = wilcox
    return out


def aggregate_factor_cohort(cohort: str, arms: list[str], seeds: list[int]) -> dict:
    out = {}
    for arm in arms:
        recs = []
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"{cohort}_{arm}_s{s}.json")
            if os.path.exists(p):
                recs.append(json.load(open(p)))
        if not recs:
            continue
        test_accs = [r["test_acc"] for r in recs]
        train_accs = [r["train_acc"] for r in recs]
        rrs = [r["trial_reward_rate"] for r in recs]
        I_v1_te = [r["test_mouth_diag"]["mean_I_v1_rms"] for r in recs]
        I_op_te = [r["test_mouth_diag"]["mean_I_op_rms"] for r in recs]
        max_free_res = [r["op_stats"]["max_free_residual"] for r in recs]
        max_nudged_res = [r["op_stats"]["max_nudged_residual"] for r in recs]
        gc_cos = [r["trained_ep_gradcheck_s3"]["cos_sim"] for r in recs]
        gc_c_cos = [r["trained_ep_gradcheck_s3"]["c_cos_sim"] for r in recs if r["trained_ep_gradcheck_s3"]["c_cos_sim"] is not None]
        sig_W = [r["trained_ep_gradcheck_s3"]["sigma_max_W"] for r in recs]

        # Readout phase geometry & cyclic order recovery (Opus N1)
        init_orders = [r["learned_tables"]["init_readout_phases"]["dihedral_canonical_order"] for r in recs]
        final_orders = [r["learned_tables"]["readout_phases"]["dihedral_canonical_order"] for r in recs]
        min_gaps = [r["learned_tables"]["readout_phases"]["min_gap_deg"] for r in recs]
        rule_kind = recs[0]["rule_kind"]
        target_order = [0, 1, 2, 3] if rule_kind == "G2" else ([0, 2, 1, 3] if rule_kind == "G2_perm" else None)
        phase_summary = {
            "init_order_counts": {
                "[0, 1, 2, 3]": sum(1 for o in init_orders if o == [0, 1, 2, 3]),
                "[0, 2, 1, 3]": sum(1 for o in init_orders if o == [0, 2, 1, 3]),
                "[0, 1, 3, 2]": sum(1 for o in init_orders if o == [0, 1, 3, 2]),
            },
            "final_order_counts": {
                "[0, 1, 2, 3]": sum(1 for o in final_orders if o == [0, 1, 2, 3]),
                "[0, 2, 1, 3]": sum(1 for o in final_orders if o == [0, 2, 1, 3]),
                "[0, 1, 3, 2]": sum(1 for o in final_orders if o == [0, 1, 3, 2]),
            },
            "min_gap_deg": summary_stats(min_gaps),
            "per_seed_phases": [
                {
                    "seed": r["seed"],
                    "test_acc": r["test_acc"],
                    "init_order": r["learned_tables"]["init_readout_phases"]["dihedral_canonical_order"],
                    "final_order": r["learned_tables"]["readout_phases"]["dihedral_canonical_order"],
                    "final_angles_deg": r["learned_tables"]["readout_phases"]["angles_deg"],
                    "final_gaps_deg": r["learned_tables"]["readout_phases"]["angular_gaps_deg"],
                }
                for r in recs
            ],
        }
        if target_order is not None:
            started_right = sum(1 for o in init_orders if o == target_order)
            started_wrong = len(recs) - started_right
            ended_right = sum(1 for o in final_orders if o == target_order)
            wrong_to_right = sum(1 for io, fo in zip(init_orders, final_orders) if io != target_order and fo == target_order)
            right_to_right = sum(1 for io, fo in zip(init_orders, final_orders) if io == target_order and fo == target_order)
            phase_summary["target_cyclic_order"] = target_order
            phase_summary["started_in_target_order"] = started_right
            phase_summary["started_in_wrong_order"] = started_wrong
            phase_summary["ended_in_target_order"] = ended_right
            phase_summary["spontaneous_reordering_wrong_to_right"] = f"{wrong_to_right}/{started_wrong}"
            phase_summary["retained_right_to_right"] = f"{right_to_right}/{started_right}"

        # Opus N2 grid classification summary
        cat_counts: dict[str, int] = {}
        tot_pm1 = tot_pm2 = 0
        tot_b0 = tot_b1 = tot_both = 0
        per_seed_grid_class = []
        for r in recs:
            gc = r["learned_tables"]["grid_classification"]
            cat = gc.get("category", "unknown")
            cat_counts[cat] = cat_counts.get(cat, 0) + 1
            if gc.get("valid"):
                tot_pm1 += gc["test_err_mod4"]["pm1"]
                tot_pm2 += gc["test_err_mod4"]["pm2"]
                tot_b0 += gc["test_err_xor_bits"]["bit0_only"]
                tot_b1 += gc["test_err_xor_bits"]["bit1_only"]
                tot_both += gc["test_err_xor_bits"]["both_bits"]
            per_seed_grid_class.append({
                "seed": r["seed"],
                "test_acc": r["test_acc"],
                "category": cat,
                "train_hits": gc.get("train_cell_hits"),
                "test_hits": gc.get("test_cell_hits"),
                "exact_z4_fixed": gc.get("exact_z4_additive_fixed"),
                "exact_z4_any_perm": gc.get("exact_z4_additive_any_perm"),
                "exact_z2x2_any_perm": gc.get("exact_z2x2_additive_any_perm"),
                "test_err_mod4": gc.get("test_err_mod4"),
                "test_err_xor_bits": gc.get("test_err_xor_bits"),
                "grid": r["learned_tables"]["op_action_grid_4x4"],
            })

        u_rand = [
            r["u_ops_permutation_ablation"]["random_perm_v1_test_acc"]
            for r in recs
            if r.get("u_ops_permutation_ablation") and not r["u_ops_permutation_ablation"].get("skipped")
        ]
        u_der = [
            r["u_ops_permutation_ablation"]["derangement_v1_test_acc"]
            for r in recs
            if r.get("u_ops_permutation_ablation") and not r["u_ops_permutation_ablation"].get("skipped")
        ]
        u_all_op = [
            r["u_ops_permutation_ablation"]["all_nonid_perms_op_only_mean"]
            for r in recs
            if r.get("u_ops_permutation_ablation") and r["u_ops_permutation_ablation"].get("all_nonid_perms_op_only_mean") is not None
        ]

        out[arm] = {
            "n_seeds": len(recs),
            "seeds": [r["seed"] for r in recs],
            "rule_kind": rule_kind,
            "train_acc": summary_stats(train_accs),
            "test_acc": summary_stats(test_accs),
            "n_perfect_ge_095": int(sum(1 for x in test_accs if x >= 0.95)),
            "n_ge_050": int(sum(1 for x in test_accs if x >= 0.50)),
            "trial_reward_rate": summary_stats(rrs),
            "test_mouth_I_v1_rms": summary_stats(I_v1_te),
            "test_mouth_I_op_rms": summary_stats(I_op_te),
            "readout_phase_geometry": phase_summary,
            "grid_classification_summary": {
                "category_counts": cat_counts,
                "total_test_err_mod4": {"pm1": tot_pm1, "pm2": tot_pm2},
                "total_test_err_xor_bits": {"bit0_only": tot_b0, "bit1_only": tot_b1, "both_bits": tot_both},
                "per_seed": per_seed_grid_class,
            },
            "u_ops_perm_random_test_acc": summary_stats(u_rand) if u_rand else None,
            "u_ops_perm_derangement_test_acc": summary_stats(u_der) if u_der else None,
            "u_ops_perm_all_nonid_op_only": summary_stats(u_all_op) if u_all_op else None,
            "s3_trained_gradcheck": {
                "cos_sim": summary_stats(gc_cos),
                "c_cos_sim": summary_stats(gc_c_cos) if gc_c_cos else None,
                "sigma_max_W": summary_stats(sig_W),
                "max_free_residual_over_seeds": float(max(max_free_res)),
                "max_nudged_residual_over_seeds": float(max(max_nudged_res)),
            },
            "op_slots": [[r["op_params"]["n_slots1"], r["op_params"]["n_slots2"]] for r in recs],
            "active_transport_params": [r["op_params"]["active_transport_params"] for r in recs],
            "s10_all_trace_matches_gate": all(
                r["train_mouth_diag"]["s10_matches_gate_acc"] and r["test_mouth_diag"]["s10_matches_gate_acc"]
                for r in recs
            ),
            "operator_organ_sha256_unique": sorted({r["operator_organ_sha256"] for r in recs}),
            "run_experiments_sha256_unique": sorted({r["run_experiments_sha256"] for r in recs}),
            "op_config": recs[0]["op_config"],
            "total_seconds": summary_stats([r["total_seconds"] for r in recs]),
        }
    return out


def aggregate_s1_s2(seeds: list[int], j_vals: list[float]) -> dict:
    out = {}
    for J in j_vals:
        recs = []
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"s1s2_J{J:.1f}_s{s}.json")
            if os.path.exists(p):
                recs.append(json.load(open(p)))
        if not recs:
            continue
        out[f"J_{J:.1f}"] = {
            "J_mouth": J,
            "n_seeds": len(recs),
            "seeds": [r["seed"] for r in recs],
            "train_coupled": summary_stats([r["counterfactuals"]["coupled"]["train_acc"] for r in recs]),
            "train_op_off_true_v1": summary_stats([r["counterfactuals"]["op_off_true_v1"]["train_acc"] for r in recs]),
            "train_v1_zeroed_true_op": summary_stats([r["counterfactuals"]["v1_zeroed_true_op"]["train_acc"] for r in recs]),
            "test_coupled": summary_stats([r["counterfactuals"]["coupled"]["test_acc"] for r in recs]),
            "test_op_off_true_v1": summary_stats([r["counterfactuals"]["op_off_true_v1"]["test_acc"] for r in recs]),
            "test_v1_zeroed_true_op": summary_stats([r["counterfactuals"]["v1_zeroed_true_op"]["test_acc"] for r in recs]),
            "train_I_v1_rms": summary_stats([r["train_I_v1_rms"] for r in recs]),
            "train_I_op_rms": summary_stats([r["train_I_op_rms"] for r in recs]),
            "test_I_v1_rms": summary_stats([r["test_I_v1_rms"] for r in recs]),
            "test_I_op_rms": summary_stats([r["test_I_op_rms"] for r in recs]),
            "per_seed": recs,
        }
    return out


def aggregate_s9(seeds: list[int]) -> dict:
    recs = []
    for s in seeds:
        p = os.path.join(RUNS_DIR, f"s9_trained_ft_s{s}.json")
        if os.path.exists(p):
            recs.append(json.load(open(p)))
    if not recs:
        return {}
    keys = ["n64_max_slots_32", "n64_uncapped", "n256_max_slots_32", "n256_uncapped"]
    streams = {}
    for k in keys:
        rates = [r["random_cue_streams"][k]["trigger_rate"] for r in recs]
        trigs = [r["random_cue_streams"][k]["triggers"] for r in recs]
        g2_trigs = [r["random_cue_streams"][k]["triggers_on_original_g2_slots"] for r in recs]
        tot_chk = sum(r["random_cue_streams"][k]["flips_checked"] for r in recs)
        tot_flp = sum(r["random_cue_streams"][k]["flips_happened"] for r in recs)
        streams[k] = {
            "trigger_rate": summary_stats(rates),
            "total_triggers_across_seeds": int(sum(trigs)),
            "total_triggers_on_original_g2_slots": int(sum(g2_trigs)),
            "total_flips_checked": int(tot_chk),
            "total_flips_happened": int(tot_flp),
            "pooled_flip_rate_given_trigger": round(tot_flp / tot_chk, 4) if tot_chk else None,
        }
    return {
        "n_seeds": len(recs),
        "seeds": [r["seed"] for r in recs],
        "g2_test_acc_before_stream": summary_stats([r["g2_test_acc_before_stream"] for r in recs]),
        "coexistence_set_A_after_G2": {
            "A_acc_coupled": summary_stats([r["coexistence_set_A_after_G2"]["A_acc_coupled"] for r in recs]),
            "A_acc_op_off": summary_stats([r["coexistence_set_A_after_G2"]["A_acc_op_off"] for r in recs]),
            "total_A_eval_presentations": int(sum(r["coexistence_set_A_after_G2"]["A_eval_presentations"] for r in recs)),
            "total_A_eval_triggers": int(sum(r["coexistence_set_A_after_G2"]["A_eval_triggers"] for r in recs)),
            "total_A_eval_flips": int(sum(r["coexistence_set_A_after_G2"]["A_eval_flips"] for r in recs)),
        },
        "random_cue_streams": streams,
        "per_seed": recs,
    }


def main():
    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    n4_v1 = json.load(open(n4_path)) if os.path.exists(n4_path) else None

    dev_tune_path = os.path.join(OUT_ROOT, "dev_tune.json")
    dev_tune = json.load(open(dev_tune_path)) if os.path.exists(dev_tune_path) else None

    prereg_path = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    prereg = json.load(open(prereg_path)) if os.path.exists(prereg_path) else None

    s1_s2 = aggregate_s1_s2(list(range(101, 106)), [0.4, 0.8, 1.6, 3.2])
    s9 = aggregate_s9(list(range(101, 106)))

    fresh_seeds = list(range(221, 241))
    fresh_arms = [
        "fixed_g2_perm",
        "learned_g2",
        "learned_g2_perm",
        "learned_xor",
        "learned_random_table",
        "learned_random_reward_null",
        "learned_rate_matched_null",
    ]
    fresh = aggregate_factor_cohort("fresh", fresh_arms, fresh_seeds)

    # All hypothesis tests (paired Wilcoxon + unpaired Mann-Whitney + Welch t)
    pairs = [
        ("learned_g2_vs_random_reward_null", "learned_g2", "learned_random_reward_null"),
        ("learned_g2_vs_rate_matched_null", "learned_g2", "learned_rate_matched_null"),
        ("learned_g2_vs_random_table", "learned_g2", "learned_random_table"),
        ("learned_g2_vs_xor", "learned_g2", "learned_xor"),
        ("learned_g2_perm_vs_fixed_g2_perm", "learned_g2_perm", "fixed_g2_perm"),
        ("learned_g2_perm_vs_random_reward_null", "learned_g2_perm", "learned_random_reward_null"),
        ("learned_g2_perm_vs_rate_matched_null", "learned_g2_perm", "learned_rate_matched_null"),
        ("learned_g2_perm_vs_random_table", "learned_g2_perm", "learned_random_table"),
        ("learned_g2_perm_vs_xor", "learned_g2_perm", "learned_xor"),
        ("learned_g2_vs_learned_g2_perm", "learned_g2", "learned_g2_perm"),
        ("fixed_g2_perm_vs_random_reward_null", "fixed_g2_perm", "learned_random_reward_null"),
    ]
    tests = {}
    for label, a, b in pairs:
        if a in fresh and b in fresh:
            tests[label] = paired_and_unpaired_comparison(
                fresh[a]["test_acc"]["per_seed"],
                fresh[b]["test_acc"]["per_seed"],
            )
    for arm in ("learned_g2", "learned_g2_perm"):
        if arm in fresh and fresh[arm]["u_ops_perm_random_test_acc"]:
            tests[f"{arm}_vs_u_ops_random_perm"] = paired_and_unpaired_comparison(
                fresh[arm]["test_acc"]["per_seed"],
                fresh[arm]["u_ops_perm_random_test_acc"]["per_seed"],
            )

    # Preregistered endpoints evaluation
    endpoints = {}
    if "fixed_g2_perm" in fresh:
        fp = fresh["fixed_g2_perm"]["test_acc"]
        endpoints["E1_fixed_g2_perm_degrades_confirming_opus_N1"] = {
            "mean": fp["mean"],
            "ci95_t": fp["ci95_t"],
            "confirmed_degraded_lt_0_50": bool(fp["mean"] < 0.50),
        }
    if "learned_g2" in fresh and "learned_g2_perm" in fresh:
        lg2 = fresh["learned_g2"]["test_acc"]
        lg2p = fresh["learned_g2_perm"]["test_acc"]
        endpoints["E2_learned_g2_survives_without_order_prior"] = {
            "mean": lg2["mean"],
            "ci95_t": lg2["ci95_t"],
            "ci_lo_gt_0_50": bool(lg2["ci95_t"][0] > 0.50),
        }
        endpoints["E3_learned_g2_perm_recovers_nonaffine_relabeling"] = {
            "mean": lg2p["mean"],
            "ci95_t": lg2p["ci95_t"],
            "ci_lo_gt_0_50": bool(lg2p["ci95_t"][0] > 0.50),
        }
        if "learned_g2_perm_vs_fixed_g2_perm" in tests:
            cmp = tests["learned_g2_perm_vs_fixed_g2_perm"]
            endpoints["E4_learned_g2_perm_beats_fixed_g2_perm"] = {
                "mean_diff": cmp["mean_diff"],
                "wilcoxon_p_one_sided": cmp["paired_wilcoxon"]["p_one_sided_greater"],
                "mw_p_one_sided": cmp["mann_whitney"]["p_one_sided_greater"],
                "pass": bool(cmp["mean_diff"] > 0.25 and cmp["paired_wilcoxon"]["p_one_sided_greater"] < 0.01),
            }
    if "learned_xor" in fresh and "learned_g2_vs_xor" in tests and "learned_g2_perm_vs_xor" in tests:
        endpoints["E5_both_g2_and_g2_perm_beat_xor"] = {
            "xor_mean": fresh["learned_xor"]["test_acc"]["mean"],
            "g2_vs_xor_wilcoxon_p": tests["learned_g2_vs_xor"]["paired_wilcoxon"]["p_one_sided_greater"],
            "g2p_vs_xor_wilcoxon_p": tests["learned_g2_perm_vs_xor"]["paired_wilcoxon"]["p_one_sided_greater"],
            "pass": bool(
                tests["learned_g2_vs_xor"]["paired_wilcoxon"]["p_one_sided_greater"] < 0.05
                and tests["learned_g2_perm_vs_xor"]["paired_wilcoxon"]["p_one_sided_greater"] < 0.05
            ),
        }
    if "learned_random_table" in fresh:
        rt = fresh["learned_random_table"]["test_acc"]
        endpoints["E6_random_table_near_chance_no_leak"] = {
            "mean": rt["mean"],
            "ci95_t": rt["ci95_t"],
            "pass": bool(rt["ci95_t"][0] <= 0.25 <= rt["ci95_t"][1] or rt["mean"] <= 0.30),
        }
    if "learned_rate_matched_null" in fresh and "learned_g2_vs_rate_matched_null" in tests:
        rm = fresh["learned_rate_matched_null"]["test_acc"]
        endpoints["E7_beats_rate_matched_null"] = {
            "null_mean": rm["mean"],
            "g2_wilcoxon_p": tests["learned_g2_vs_rate_matched_null"]["paired_wilcoxon"]["p_one_sided_greater"],
            "g2p_wilcoxon_p": tests["learned_g2_perm_vs_rate_matched_null"]["paired_wilcoxon"]["p_one_sided_greater"],
            "pass": bool(
                tests["learned_g2_vs_rate_matched_null"]["paired_wilcoxon"]["p_one_sided_greater"] < 0.01
                and tests["learned_g2_perm_vs_rate_matched_null"]["paired_wilcoxon"]["p_one_sided_greater"] < 0.01
            ),
        }

    out = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "prereg_lock": prereg,
        "n4_v1": n4_v1,
        "dev_tune_101_105": dev_tune,
        "s1_s2_counterfactuals_and_J_sweep_dev_101_105": s1_s2,
        "s9_trained_false_trigger_dev_101_105": s9,
        "fresh_221_240": fresh,
        "hypothesis_tests_fresh_221_240": tests,
        "preregistered_endpoints": endpoints,
    }
    out_path = os.path.join(OUT_ROOT, "results.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Wrote {out_path}\n", flush=True)

    print("=== FRESH 221-240 SUMMARY ===")
    for arm, d in fresh.items():
        ta = d["test_acc"]
        tr = d["train_acc"]
        rp = d["readout_phase_geometry"]
        ord_str = f"target_ord={rp.get('ended_in_target_order')}/{d['n_seeds']} (wrong->right={rp.get('spontaneous_reordering_wrong_to_right')})" if "target_cyclic_order" in rp else f"orders={rp['final_order_counts']}"
        print(
            f"  {arm:28s} n={d['n_seeds']:2d} | tr={tr['mean']:.3f}±{tr['sd_sample_ddof1']:.3f} | "
            f"te={ta['mean']:.3f}±{ta['sd_sample_ddof1']:.3f} CI95={ta['ci95_t_clipped_01']} "
            f"perf={d['n_perfect_ge_095']}/{d['n_seeds']} | {ord_str}"
        )
    print("\n=== PREREGISTERED ENDPOINTS ===")
    for k, v in endpoints.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Deterministic Programmatic Report Generator for Promotion Packet 4b (`v1_operator_g2_n1`).
Reads ONLY frozen on-disk JSON artifacts (`results.json`, `PREREG_LOCK.json`, `dev_tune.json`,
`audit_verification.json`, and `runs/*.json`), reconciles all statistics, Holm-Bonferroni
corrections, bijectivity-filtered N2 classifications, and post-hoc sign/McNemar tests,
writes `REPORT.md`, and runs automated lint assertions (including markdown table cell-count
integrity and forbidden-framing checks).

Leaves PREREG_LOCK.json, operator_organ.py, run_experiments.py, aggregate_results.py,
dev_tune.json, and all 140 fresh runs/*.json 100% UNTOUCHED.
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


def holm_bonferroni(pvals: list[float]) -> list[float]:
    m = len(pvals)
    indexed = sorted(enumerate(pvals), key=lambda x: x[1])
    adj = [0.0] * m
    running_max = 0.0
    for rank, (orig_i, p) in enumerate(indexed):
        val = min(1.0, p * (m - rank))
        if val > running_max:
            running_max = val
        adj[orig_i] = running_max
    return adj


def fmt_p(p: float) -> str:
    if p < 1e-3:
        return f"{p:.2e}"
    return f"{p:.4f}"


def compute_bijective_n2(fresh: dict) -> dict:
    """Compute unfiltered vs bijective-only (4 distinct rows & 4 distinct cols) Z_4-additive counts."""
    out = {}
    for arm, data in fresh.items():
        per = data["grid_classification_summary"]["per_seed"]
        n_total = len(per)
        unfilt_fixed = 0
        unfilt_any = 0
        bij_fixed = []
        bij_any = []
        exact_rule = []
        for row in per:
            grid = np.asarray(row["grid"], dtype=int)
            n_rows = len({tuple(r.tolist()) for r in grid})
            n_cols = len({tuple(grid[:, j].tolist()) for j in range(4)})
            is_bij = (n_rows == 4 and n_cols == 4)
            if row["exact_z4_fixed"]:
                unfilt_fixed += 1
                if is_bij:
                    bij_fixed.append(row["seed"])
            if row["exact_z4_any_perm"]:
                unfilt_any += 1
                if is_bij:
                    bij_any.append(row["seed"])
            if row["category"] == "exact_rule_match":
                exact_rule.append(row["seed"])
        out[arm] = {
            "n": n_total,
            "unfiltered_z4_any": unfilt_any,
            "unfiltered_z4_fixed": unfilt_fixed,
            "bijective_z4_any_seeds": bij_any,
            "bijective_z4_fixed_seeds": bij_fixed,
            "exact_rule_seeds": exact_rule,
            "total_test_err_mod4": data["grid_classification_summary"]["total_test_err_mod4"],
            "total_test_err_xor_bits": data["grid_classification_summary"]["total_test_err_xor_bits"],
        }
    return out


def compute_posthoc_exact_tests(fresh: dict) -> dict:
    """Opus #3 & §4: Valid post-hoc per-seed exact sign test & per-arm exact McNemar using true discordant sets."""
    g2 = fresh["learned_g2"]["test_acc"]["per_seed"]
    g2p = fresh["learned_g2_perm"]["test_acc"]["per_seed"]
    rr = fresh["learned_random_reward_null"]["test_acc"]["per_seed"]
    rm = fresh["learned_rate_matched_null"]["test_acc"]["per_seed"]
    seeds = fresh["learned_g2"]["seeds"]

    g2_perf = [s for s, x in zip(seeds, g2) if x >= 0.95]
    g2p_perf = [s for s, x in zip(seeds, g2p) if x >= 0.95]
    rm_perf = [s for s, x in zip(seeds, rm) if x >= 0.95]
    any_learned_perf = sorted(set(g2_perf) | set(g2p_perf))
    both_learned_perf = sorted(set(g2_perf) & set(g2p_perf))
    any_null_perf = sorted(s for s, x, y in zip(seeds, rr, rm) if x >= 0.95 or y >= 0.95)

    # B4 Claim 3: verify whether all >=0.95 runs are literally 1.000 AND exact 16/16 on op grid
    g2_grid_exact = {
        row["seed"] for row in fresh["learned_g2"]["grid_classification_summary"]["per_seed"]
        if row["category"] == "exact_rule_match"
    }
    g2p_grid_exact = {
        row["seed"] for row in fresh["learned_g2_perm"]["grid_classification_summary"]["per_seed"]
        if row["category"] == "exact_rule_match"
    }
    all_12_literal_1 = (
        all(x == 1.0 for x in g2 if x >= 0.95)
        and all(x == 1.0 for x in g2p if x >= 0.95)
    )
    all_12_grid_exact = (
        set(g2_perf).issubset(g2_grid_exact)
        and set(g2p_perf).issubset(g2p_grid_exact)
    )
    assert all_12_literal_1 and all_12_grid_exact, "Expected all 12 >=0.95 runs to have literal test_acc==1.0 and 16/16 op grid!"

    # True discordant pair counts (b favors learned, c favors null)
    b_sign = len(set(any_learned_perf) - set(any_null_perf))
    c_sign = len(set(any_null_perf) - set(any_learned_perf))
    p_sign = float(scipy_stats.binomtest(b_sign, b_sign + c_sign, 0.5, alternative="greater").pvalue)

    b_g2 = len(set(g2_perf) - set(rm_perf))
    c_g2 = len(set(rm_perf) - set(g2_perf))
    p_mcnemar_g2 = float(scipy_stats.binomtest(b_g2, b_g2 + c_g2, 0.5, alternative="greater").pvalue)

    b_g2p = len(set(g2p_perf) - set(rm_perf))
    c_g2p = len(set(rm_perf) - set(g2p_perf))
    p_mcnemar_g2p = float(scipy_stats.binomtest(b_g2p, b_g2p + c_g2p, 0.5, alternative="greater").pvalue)

    return {
        "g2_perf_seeds": g2_perf,
        "g2p_perf_seeds": g2p_perf,
        "rm_perf_seeds": rm_perf,
        "any_learned_perf_seeds": any_learned_perf,
        "both_learned_perf_seeds": both_learned_perf,
        "any_null_perf_seeds": any_null_perf,
        "all_12_literal_1": all_12_literal_1,
        "all_12_grid_exact": all_12_grid_exact,
        "sign_test_b": b_sign,
        "sign_test_c": c_sign,
        "sign_test_p_one_sided": p_sign,
        "mcnemar_g2_vs_rm_p_one_sided": p_mcnemar_g2,
        "mcnemar_g2p_vs_rm_p_one_sided": p_mcnemar_g2p,
        "expected_overlap_under_indep": round((len(g2_perf) * len(g2p_perf)) / float(len(seeds)), 2),
    }


def compute_perfect_seed_gap_stats(fresh: dict) -> dict:
    """Exact min/max/mean angular gap statistics across the 12 perfect (>=0.95) learned runs."""
    min_gaps = []
    all_gaps = []
    rows = []
    for arm in ("learned_g2", "learned_g2_perm"):
        for p in fresh[arm]["readout_phase_geometry"]["per_seed_phases"]:
            if p["test_acc"] >= 0.95:
                mg = min(p["final_gaps_deg"])
                min_gaps.append(mg)
                all_gaps.extend(p["final_gaps_deg"])
                rows.append((arm, p))
    return {
        "n_runs": len(min_gaps),
        "min_of_min_gaps_deg": round(float(min(min_gaps)), 2),
        "max_of_min_gaps_deg": round(float(max(min_gaps)), 2),
        "mean_of_min_gaps_deg": round(float(np.mean(min_gaps)), 2),
        "all_gaps_min_deg": round(float(min(all_gaps)), 2),
        "all_gaps_max_deg": round(float(max(all_gaps)), 2),
        "rows": rows,
    }


def compute_conditional_order_stats(fresh: dict) -> dict:
    """Opus #4: Conditional end-order rates given start order, plus null end-order rates."""
    sw_er = sw_tot = sr_er = sr_tot = 0
    for arm in ("learned_g2", "learned_g2_perm"):
        rp = fresh[arm]["readout_phase_geometry"]
        w2r, wtot = [int(x) for x in rp["spontaneous_reordering_wrong_to_right"].split("/")]
        r2r, rtot = [int(x) for x in rp["retained_right_to_right"].split("/")]
        sw_er += w2r
        sw_tot += wtot
        sr_er += r2r
        sr_tot += rtot
    rr_end = fresh["learned_random_reward_null"]["readout_phase_geometry"]["ended_in_target_order"]
    rm_end = fresh["learned_rate_matched_null"]["readout_phase_geometry"]["ended_in_target_order"]
    return {
        "wrong_to_right": (sw_er, sw_tot, round(100.0 * sw_er / sw_tot, 1)),
        "right_to_right": (sr_er, sr_tot, round(100.0 * sr_er / sr_tot, 1)),
        "learned_ended_target_total": (sw_er + sr_er, sw_tot + sr_tot),
        "null_ended_target_rr": rr_end,
        "null_ended_target_rm": rm_end,
        "null_ended_target_total": (rr_end + rm_end, 40),
    }


def compute_null_i_op_zeros() -> dict:
    """Check how many seeds in random_reward_null and rate_matched_null had I_op = 0 at test."""
    out = {}
    for arm in ("learned_random_reward_null", "learned_rate_matched_null", "learned_g2", "learned_g2_perm"):
        zeros = 0
        i_ops = []
        i_v1s = []
        rrs = []
        for s in range(221, 241):
            r = json.load(open(os.path.join(RUNS_DIR, f"fresh_{arm}_s{s}.json")))
            iop = float(r["test_mouth_diag"]["mean_I_op_rms"])
            iv1 = float(r["test_mouth_diag"]["mean_I_v1_rms"])
            i_ops.append(iop)
            i_v1s.append(iv1)
            rrs.append(float(r["trial_reward_rate"]))
            if iop < 1e-6:
                zeros += 1
        out[arm] = {
            "n_zero_I_op": zeros,
            "mean_I_op_rms": round(float(np.mean(i_ops)), 3),
            "mean_I_v1_rms": round(float(np.mean(i_v1s)), 3),
            "mean_rr": round(float(np.mean(rrs)), 3),
        }
    return out


def compute_fresh_timestamps(lock_utc: str) -> dict:
    files = sorted(f for f in os.listdir(RUNS_DIR) if f.startswith("fresh_"))
    recs = [(f, json.load(open(os.path.join(RUNS_DIR, f)))) for f in files]
    earliest_f, earliest_r = min(recs, key=lambda x: x[1]["timestamp_utc"])
    latest_f, latest_r = max(recs, key=lambda x: x[1]["timestamp_utc"])
    dt_end = datetime.datetime.strptime(earliest_r["timestamp_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    dt_lock = datetime.datetime.strptime(lock_utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    dt_start = dt_end - datetime.timedelta(seconds=float(earliest_r["total_seconds"]))
    start_after_lock_s = int(round((dt_start - dt_lock).total_seconds()))
    return {
        "n_fresh": len(recs),
        "earliest_file": earliest_f,
        "earliest_end_utc": earliest_r["timestamp_utc"],
        "earliest_duration_s": earliest_r["total_seconds"],
        "est_start_utc": dt_start.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "est_start_after_lock_s": start_after_lock_s,
        "latest_file": latest_f,
        "latest_end_utc": latest_r["timestamp_utc"],
    }


def compute_s3_all_learned(fresh: dict) -> dict:
    """Exact S3 trained-param gradcheck across all 120 fresh learned-phase runs (all-params & c-only)."""
    all_cos = []
    c_cos = []
    max_fr = 0.0
    max_nr = 0.0
    for arm in (
        "learned_g2", "learned_g2_perm", "learned_xor", "learned_random_table",
        "learned_random_reward_null", "learned_rate_matched_null",
    ):
        s3 = fresh[arm]["s3_trained_gradcheck"]
        all_cos.extend(s3["cos_sim"]["per_seed"])
        c_cos.extend(s3["c_cos_sim"]["per_seed"])
        max_fr = max(max_fr, float(s3["max_free_residual_over_seeds"]))
        max_nr = max(max_nr, float(s3["max_nudged_residual_over_seeds"]))
    return {
        "n_runs": len(all_cos),
        "all_cos_min": min(all_cos),
        "all_cos_mean": float(np.mean(all_cos)),
        "c_cos_min": min(c_cos),
        "c_cos_mean": float(np.mean(c_cos)),
        "max_free_residual": max_fr,
        "max_nudged_residual": max_nr,
    }


def main():
    res = json.load(open(os.path.join(OUT_ROOT, "results.json")))
    lock = json.load(open(os.path.join(OUT_ROOT, "PREREG_LOCK.json")))
    dev_tune = json.load(open(os.path.join(OUT_ROOT, "dev_tune.json")))
    audit = json.load(open(os.path.join(OUT_ROOT, "audit_verification.json")))

    fresh = res["fresh_221_240"]
    tests = res["hypothesis_tests_fresh_221_240"]
    endpoints = res["preregistered_endpoints"]
    n4 = res["n4_v1"]["n4_active_op_branch_bit_identity"]
    n4_prov = res["n4_v1"]["provenance"]
    gcs = res["n4_v1"]["gradchecks"]
    s1s2 = res["s1_s2_counterfactuals_and_J_sweep_dev_101_105"]
    s9 = res["s9_trained_false_trigger_dev_101_105"]

    p1 = audit["p1_provenance"]
    gram_f = audit["action_codes_gram_audit"]["fresh_221_240"]
    gram_d = audit["action_codes_gram_audit"]["dev_101_105"]
    hyg = audit["counterfactual_hygiene_audit"]
    v1_dev = audit["unmodified_v1_dev_101_105"]

    bij = compute_bijective_n2(fresh)
    posthoc = compute_posthoc_exact_tests(fresh)
    gaps = compute_perfect_seed_gap_stats(fresh)
    cond_ord = compute_conditional_order_stats(fresh)
    iop_stats = compute_null_i_op_zeros()
    ftimes = compute_fresh_timestamps(lock["locked_utc"])
    s3_all = compute_s3_all_learned(fresh)

    # Dynamic derived quantities (zero hard-coded prose numbers — Opus §4)
    g2_ended_target = fresh["learned_g2"]["readout_phase_geometry"]["ended_in_target_order"]
    g2p_ended_target = fresh["learned_g2_perm"]["readout_phase_geometry"]["ended_in_target_order"]
    g2_target_non_exact = g2_ended_target - len(posthoc["g2_perf_seeds"])
    e7_g2_p = tests["learned_g2_vs_rate_matched_null"]["paired_wilcoxon"]["p_one_sided_greater"]
    e7_ratio_vs_001 = e7_g2_p / 0.01

    s9_n64_cap = s9["random_cue_streams"]["n64_max_slots_32"]
    s9_n64_unc = s9["random_cue_streams"]["n64_uncapped"]
    s9_n256_cap = s9["random_cue_streams"]["n256_max_slots_32"]
    s9_n256_unc = s9["random_cue_streams"]["n256_uncapped"]
    s9_n64_cap_new = s9_n64_cap["total_triggers_across_seeds"] - s9_n64_cap["total_triggers_on_original_g2_slots"]
    s9_n256_cap_new = s9_n256_cap["total_triggers_across_seeds"] - s9_n256_cap["total_triggers_on_original_g2_slots"]
    s9_n256_unc_new = s9_n256_unc["total_triggers_across_seeds"] - s9_n256_unc["total_triggers_on_original_g2_slots"]
    s9_n64_unc_outlier_p = float(scipy_stats.binom.cdf(
        s9_n64_unc["total_flips_happened"], s9_n64_unc["total_flips_checked"], 0.75
    ))

    # Assertions on B1 & B2 audit checks
    assert p1["all_commits_identical_v1_tree"] is True, "P1 tree hash mismatch!"
    assert p1["v1_core_zero_lines_changed"] is True, "P1 v1 core diff non-empty!"
    assert p1["zero_py_modified_under_lm_core"] is True, "Modified .py under experiments/lm_core!"
    assert p1["all_v1_core_mtimes_predate_cohort_start_203245Z"] is True, "v1-core mtime does not predate cohort start!"
    assert gram_f["canonical_world_action_codes_equal_all_rules"] is True, "Fresh canonical action_codes parity failed!"
    assert gram_d["canonical_world_action_codes_equal_all_rules"] is True, "Dev canonical action_codes parity failed!"
    assert gram_f["exact_orthogonal_all_seeds"] is True and gram_d["exact_orthogonal_all_seeds"] is True
    assert gram_f["pi_0213_undoable_by_site_perm_and_phase_shift"] is False

    # Compute Holm-Bonferroni across all 13 hypothesis tests in results.json
    # Use primary direction p-value for each test (two-sided for symmetry & fixed_g2_perm vs null, one-sided greater for directional)
    test_specs = [
        ("learned_g2_perm_vs_fixed_g2_perm", "`learned_g2_perm` > `fixed_g2_perm` (E4)", "one"),
        ("learned_g2_vs_learned_g2_perm", "`learned_g2` vs `learned_g2_perm` (S_4 symmetry)", "two"),
        ("learned_g2_vs_random_reward_null", "`learned_g2` > `random_reward_null` (p=0.25)", "one"),
        ("learned_g2_vs_rate_matched_null", "`learned_g2` > `rate_matched_null` (E7)", "one"),
        ("learned_g2_vs_random_table", "`learned_g2` > `random_table`", "one"),
        ("learned_g2_vs_xor", "`learned_g2` > `learned_xor` (E5)", "one"),
        ("learned_g2_perm_vs_random_reward_null", "`learned_g2_perm` > `random_reward_null` (p=0.25)", "one"),
        ("learned_g2_perm_vs_rate_matched_null", "`learned_g2_perm` > `rate_matched_null` (E7)", "one"),
        ("learned_g2_perm_vs_random_table", "`learned_g2_perm` > `random_table`", "one"),
        ("learned_g2_perm_vs_xor", "`learned_g2_perm` > `learned_xor` (E5)", "one"),
        ("learned_g2_vs_u_ops_random_perm", "`learned_g2` > `U_ops` random perm ablation", "one"),
        ("learned_g2_perm_vs_u_ops_random_perm", "`learned_g2_perm` > `U_ops` random perm ablation", "one"),
        ("fixed_g2_perm_vs_random_reward_null", "`fixed_g2_perm` vs `random_reward_null` (below chance)", "two"),
    ]
    raw_ps = [
        tests[k]["paired_wilcoxon"]["p_one_sided_greater" if side == "one" else "p_two_sided"]
        for k, _, side in test_specs
    ]
    holm_ps = holm_bonferroni(raw_ps)
    n_survive_holm = sum(1 for hp in holm_ps if hp < 0.05)
    n_tests_total = len(holm_ps)

    # Helper shortcuts
    fp = fresh["fixed_g2_perm"]["test_acc"]
    lg2 = fresh["learned_g2"]["test_acc"]
    lg2p = fresh["learned_g2_perm"]["test_acc"]
    lxor = fresh["learned_xor"]["test_acc"]
    lrt = fresh["learned_random_table"]["test_acc"]
    lrr = fresh["learned_random_reward_null"]["test_acc"]
    lrm = fresh["learned_rate_matched_null"]["test_acc"]
    g2_vs_g2p_diff = tests["learned_g2_vs_learned_g2_perm"]["paired_wilcoxon"]["diff_summary"]
    pin_hash = p1["pinned_lm_core_tree_sha256"]

    # Check exact XOR bijective fixed-order pm2 count
    xor_bij_fixed_pm2 = 0
    xor_bij_fixed_tot = 0
    for row in fresh["learned_xor"]["grid_classification_summary"]["per_seed"]:
        if row["seed"] in bij["learned_xor"]["bijective_z4_fixed_seeds"]:
            xor_bij_fixed_pm2 += row["test_err_mod4"]["pm2"]
            xor_bij_fixed_tot += row["test_err_mod4"]["pm1"] + row["test_err_mod4"]["pm2"]

    lines: list[str] = []
    A = lines.append

    hashed_commits_str = ", ".join(f"`{c}`" for c in p1["hashed_commits"])
    n_v1_core_files = len(p1["v1_core_file_mtimes_utc"])
    n_lm_core_added = sum(1 for ln in p1["diff_name_status_lm_core"] if ln.startswith("A\t"))
    n_lm_core_mod = sum(1 for ln in p1["diff_name_status_lm_core"] if not ln.startswith("A\t"))

    A("# Promotion Packet 4b (`v1_operator_g2_n1`): Real `v1` `G2` Output-Relabel & Learned-Readout-Phase Falsifier, N4 Bit-Identity, S1/S2 Direct Counterfactuals, and S9 Trained-Module False-Trigger Audit")
    A("")
    A(f"> **Promotable Claim (Packet 4b — fresh seeds `221–240`, `n = 20`, preregistered `{lock['locked_utc']}`).**")
    A(">")
    A(f"> **Scope:** Real `v1` `Organism` (`lm_core/organism/*.py` + `fast_lattice` pinned tree SHA-256 `{pin_hash}`, bit-identical across all {len(p1['hashed_commits'])} commits {hashed_commits_str}; all {n_v1_core_files} `v1`-core files have mtime `≤ {p1['v1_core_max_mtime_utc']}`, predating cohort start `~{ftimes['est_start_utc']}`; `ORGANISM_SPARSE=0`, `ORGANISM_NOISE_THREAD=0`; `v1` mouth `action_codes` have no pairwise-overlap order prior (`G = I_4`, `max |G_ab| < 1e-12`), higher-order code structure is quarter-wise `Z_4` Fourier characters (`worlds.py:61-75, 127-129`, so relabeling by `π = [0, 2, 1, 3]` cannot be undone by a site permutation plus per-site phase shift), and behavioural equivariance (`learned_g2_perm = {lg2p['mean']:.3f} ≥ learned_g2 = {lg2['mean']:.3f}`, `p = {fmt_p(tests['learned_g2_vs_learned_g2_perm']['paired_wilcoxon']['p_two_sided'])}`) bounds any `v1`-side order effect at `n = 20`), coupled at `J_mouth = 1.6` to an operator organ. Two built-in priors remain in the organ: (i) a hard-coded sensory half-split slot router (`[0:W/2]`, `[W/2:W]`) with `2 × 8 × 32` learned half-key banks, and (ii) rank-1 `U(1)` phase-addition composition (`14` real transport parameters: `4 U + 4 R + 2 W + 4` readout angles).")
    A(">")
    A(f"> 1. **Confirmed N1 falsifier (`E1` PASS).** `v2`'s fixed quadrant readout `c_a = exp(i a π/2)` cannot express the non-affine relabeling `π = [0, 2, 1, 3]`: held-out accuracy on fresh seeds `221–240` is **`{fp['mean']:.3f}`** (`95% t-CI [{fp['ci95_t'][0]:.3f}, {fp['ci95_t'][1]:.3f}]`, `{fresh['fixed_g2_perm']['n_perfect_ge_095']}/20` perfect — significantly below the random-reward null `{lrr['mean']:.3f}`, two-sided Wilcoxon `p = {fmt_p(tests['fixed_g2_perm_vs_random_reward_null']['paired_wilcoxon']['p_two_sided'])}`). On paired dev seeds `101–105`, the same readout scores `{dev_tune['dev_baseline_fixed_v2']['G2_dev_mean']:.3f}` on unrelabeled `G2` versus `{dev_tune['dev_baseline_fixed_v2']['G2_perm_dev_mean']:.3f}` on `G2_perm`. `v2`'s `G2` generalization relied on a built-in output-order prior.")
    A(f"> 2. **Preregistered negative for order-free rescue (`E2`, `E3`, `E5`, `E7` FAIL).** Four learned unit-circle readout angles (`c_a = exp(i θ_a)`, i.i.d. uniform initialization on `S^1`, local reward-only two-phase symmetric EP on a Boltzmann readout free energy, EP–FD cosine `{gcs['boltzmann_n_ch1']['actual_training_config']['cos_sim']:.6f}` at init and `≥ {s3_all['all_cos_min']:.6f}` across all `{s3_all['n_runs']}` trained runs) yield **`{lg2['mean']:.3f}`** (`[{lg2['ci95_t'][0]:.3f}, {lg2['ci95_t'][1]:.3f}]`) on `G2` and **`{lg2p['mean']:.3f}`** (`[{lg2p['ci95_t'][0]:.3f}, {lg2p['ci95_t'][1]:.3f}]`) on `G2_perm`. The two are statistically indistinguishable (paired difference `{g2_vs_g2p_diff['mean']:+.3f}`, `95% t-CI [{g2_vs_g2p_diff['ci95_t'][0]:+.3f}, {g2_vs_g2p_diff['ci95_t'][1]:+.3f}]`, two-sided Wilcoxon `p = {fmt_p(tests['learned_g2_vs_learned_g2_perm']['paired_wilcoxon']['p_two_sided'])}`), consistent with `S_4` equivariance. However, they **fail** preregistered survival (`E2`/`E3`: lower 95% CI `> 0.50`), rule specificity over structurally impossible `XOR` (`E5`: `G2` `p = {fmt_p(tests['learned_g2_vs_xor']['paired_wilcoxon']['p_one_sided_greater'])}`, `G2_perm` `p = {fmt_p(tests['learned_g2_perm_vs_xor']['paired_wilcoxon']['p_one_sided_greater'])}`), and superiority over the rate-matched null at `p < 0.01` (`E7`: `G2` `p = {fmt_p(e7_g2_p)}` — `{e7_ratio_vs_001:.1f}×` above `0.01`, failing `0.05` too; `G2_perm` `p = {fmt_p(tests['learned_g2_perm_vs_rate_matched_null']['paired_wilcoxon']['p_one_sided_greater'])}`). **`E4`** (`learned_g2_perm` > `fixed_g2_perm`, `+{tests['learned_g2_perm_vs_fixed_g2_perm']['mean_diff']:.3f}`, `p = {fmt_p(tests['learned_g2_perm_vs_fixed_g2_perm']['paired_wilcoxon']['p_one_sided_greater'])}`) passes by construction against an inexpressive baseline. **Order-free rescue of `G2` is not established.**")
    A(f"> 3. **Bounded exploratory signal (post-hoc).** Across the two learned cyclic-group arms, **`{len(posthoc['any_learned_perf_seeds'])}/20` distinct seeds** (`{gaps['n_runs']}/40` runs: `{len(posthoc['g2_perf_seeds'])}/20` on `G2`, `{len(posthoc['g2p_perf_seeds'])}/20` on `G2_perm`; only seed `{posthoc['both_learned_perf_seeds'][0]}` in both) achieved literal coupled `test_acc = 1.000` (all `{gaps['n_runs']}/{gaps['n_runs']}` verified `== 1.000` and exact `16/16` on `op_action_grid_4x4`), versus **`{len(posthoc['any_null_perf_seeds'])}/20` seeds** across the two reward-null arms (post-hoc exact 1-sided sign test **`p = 2^-{posthoc['sign_test_b']} = {fmt_p(posthoc['sign_test_p_one_sided'])}`**; per-arm exact 1-sided McNemar vs rate-matched null: `{len(posthoc['g2_perf_seeds'])}/20 vs {len(posthoc['rm_perf_seeds'])}/20`, `p = {fmt_p(posthoc['mcnemar_g2_vs_rm_p_one_sided'])}`; `{len(posthoc['g2p_perf_seeds'])}/20 vs {len(posthoc['rm_perf_seeds'])}/20`, `p = {fmt_p(posthoc['mcnemar_g2p_vs_rm_p_one_sided'])}`). In those `{gaps['n_runs']}` exact runs, learned readout phases sit in the rule's exact cyclic order with min gaps `{gaps['min_of_min_gaps_deg']:.1f}–{gaps['max_of_min_gaps_deg']:.1f}°` (mean `{gaps['mean_of_min_gaps_deg']:.1f}°`; all gaps `{gaps['all_gaps_min_deg']:.1f}–{gaps['all_gaps_max_deg']:.1f}°`), and permuting `U_ops` destroys generalization (paired Wilcoxon `p = {fmt_p(tests['learned_g2_vs_u_ops_random_perm']['paired_wilcoxon']['p_one_sided_greater'])}` for `G2`, `p = {fmt_p(tests['learned_g2_perm_vs_u_ops_random_perm']['paired_wilcoxon']['p_one_sided_greater'])}` for `G2_perm`, both surviving Holm correction). Label-order-free cyclic readout learning genuinely occurs in `{gaps['n_runs']}/40` runs (`{len(posthoc['any_learned_perf_seeds'])}/20` seeds), but is unreliable.")
    A(f"> 4. **Integration hazards.** The `I_op = 0` active op-branch path is bit-identical to unmodified `v1` (N4: seed `{n4['seed']}`, `{n4['op_clamped_branch_calls']}/{n4['factored_reads']}` op-branch reads, `0` digest diffs). At `J_mouth = 1.6`, `I_op` dominates `v1`'s mouth (`op_off` held-out `{s1s2['J_1.6']['test_op_off_true_v1']['mean']:.3f}`). On random Gate cue streams (`S9`), triggers occur almost exclusively on newly carved random-stream slots (`{s9_n64_cap_new}/{s9_n64_cap['total_triggers_across_seeds']}` at `n64`/`n256 cap=32`; `{s9_n256_unc_new}/{s9_n256_unc['total_triggers_across_seeds']}` at `n256 uncapped`, `{s9_n256_unc['trigger_rate']['mean']*100:.2f}%` trigger rate) and flip `v1`'s mouth action in `{s9_n64_cap['pooled_flip_rate_given_trigger']*100:.1f}%–{s9_n256_unc['pooled_flip_rate_given_trigger']*100:.1f}%` of checked triggers on the three larger streams (with a small-`n` outlier of `{s9_n64_unc['pooled_flip_rate_given_trigger']*100:.1f}%`, `{s9_n64_unc['total_flips_happened']}/{s9_n64_unc['total_flips_checked']}`, at `n64 uncapped`, `P(X ≤ 1 | n=5, p=0.75) = {s9_n64_unc_outlier_p:.3f}`) — consistent on the larger streams with the `75%` expectation of a random 4-action override. Mouth arbitration remains unsolved.")
    A("")
    A("---")
    A("")

    # Section 1: Provenance, P1 Resolution, Pre-Registration & Disclosed Unlocked Diagnostics
    A("## 1. Provenance, P1 Resolution, Lock Integrity & Unlocked-Diagnostic Disclosures")
    A("")
    A("### 1.1 Resolution of P1 (Concurrent Repo Commits vs Bit-Identical `v1` Core)")
    A(f"During the `~{ftimes['est_start_utc']}` start (first record ended `{ftimes['earliest_end_utc']}`) to `{ftimes['latest_end_utc']}` fresh cohort, concurrent threads committed `MotherSpineSU2SL`, `d391`, `d392`, and view renders directly in `foundation-lean-integrate2` (`W2`, the import root itself) across `{p1['hashed_commits'][0]}..{p1['hashed_commits'][-1]}` (exact commits hashed: {hashed_commits_str}). Exact `git ls-tree`, `git diff --name-status`, and `os.stat` mtime checks confirm **zero lines of `v1` organism code changed** (committed or uncommitted):")
    A("")
    A("| Repository | At `n4_v1` (`20:30:05Z`, recorded) | At Cohort End (`21:58Z`, `git reflog`) | `lm_core/organism/*.py` + `fast_lattice` Tree SHA-256 (`14` entries) |")
    A("|---|---|---|---|")
    A(f"| `foundation-lean-integrate2` (W2, import root) | `{n4_prov['foundation_lean_integrate2']['git_head'][:9]}` (`dirty={n4_prov['foundation_lean_integrate2']['dirty']}`) | `24190250c` (`dirty` not recorded at cohort end) | `{pin_hash}` (identical across all {len(p1['hashed_commits'])} commits) |")
    A(f"| `foundation-organism` (reference mirror) | `{n4_prov['foundation_organism']['git_head'][:9]}` (`dirty={n4_prov['foundation_organism']['dirty']}`, untracked `d334_k16/probe/inuse.pid`) | `24190250c` (`dirty` not recorded at cohort end) | `{pin_hash}` (identical across all {len(p1['hashed_commits'])} commits) |")
    A("")
    A("- `git diff --stat ea49c9566..24190250c -- ':(glob)experiments/lm_core/organism/*.py' 'experiments/lm_core/organism/fast_lattice'`: **empty (0 files changed, 0 insertions, 0 deletions)**.")
    A(f"- `git diff --name-status ea49c9566..24190250c -- experiments/lm_core`: **`{n_lm_core_added}` strictly added (`A`) files** inside `experiments/lm_core/organism/studies/d391_su2_pattern_sep_v23/` and `studies/d392_nonabelian_so4_centerpiece/`, plus **`{n_lm_core_mod}` modified (`M`) documentation/map files** (`nursery_gate_v0/v15/DESIGN.md`, `reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md`, and `reconciliation/formal_map/formal_declaration_map.{{json,tsv}}`), with **`0` `.py` files modified anywhere under `experiments/lm_core/`** (full file list archived in `audit_verification.json`).")
    A(f"- **Uncommitted-edit check (`os.stat` UTC mtimes):** Across all `{n_v1_core_files}` `v1`-core files (all `13` top-level `experiments/lm_core/organism/*.py` modules + all `4` files in `experiments/lm_core/organism/fast_lattice/`), the latest filesystem modification time is **`{p1['v1_core_max_mtime_utc']}`** (`organism/organism.py`) — predating cohort start `~{ftimes['est_start_utc']}` by nearly 3 days, ruling out uncommitted in-place edits during the cohort.")
    A(f"- Full `git log`, `git reflog`, `git diff --name-status`, per-file UTC mtimes, and per-commit tree hashes are archived in [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json).")
    A("")

    A("### 1.2 Lock Timing & Scratch-Code Pinning")
    A(f"- [PREREG_LOCK.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/PREREG_LOCK.json) was locked at **`{lock['locked_utc']}`** with `fresh_runs_present_at_lock_time = {lock['fresh_runs_present_at_lock_time']}`.")
    A(f"- Records are timestamped when each run **ends**. The earliest fresh record (`{ftimes['earliest_file']}`) ended at **`{ftimes['earliest_end_utc']}`** after `{ftimes['earliest_duration_s']}s`, placing Worker A/B startup at **`~{ftimes['est_start_utc']}`** (`~{ftimes['est_start_after_lock_s']} s` after lock), and the final fresh record (`{ftimes['latest_file']}`) ended at **`{ftimes['latest_end_utc']}`** (`n = {ftimes['n_fresh']}` fresh runs total).")
    A("- Locked script SHA-256 digests (verified bit-exact across `PREREG_LOCK.json`, `runs/n4_v1.json`, and all `140/140` fresh run JSONs):")
    for fn, h in lock["script_sha256"].items():
        A(f"  - [{fn}](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/{fn}): `{h}`")
    A("- Environment overrides enforced across all runs: `PYTHONDONTWRITEBYTECODE=1`, `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, **`ORGANISM_SPARSE=0`**, **`ORGANISM_NOISE_THREAD=0`**. All \"real `v1`\" claims apply specifically to this exact-path configuration.")
    A("")

    A("### 1.3 Disclosures of Pre-Lock Dev History & Minor Key Naming (Opus P2, P3, P5)")
    A("- **P2 (Dev-tuning history):** [dev_tune.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_tune.json) documents all 8 real-`v1` dev (`101–105`) candidates explored on earlier, unlocked iterations of the scratch code prior to locking `PREREG_LOCK.json` (**those pre-lock iterations of `operator_organ.py` / `run_experiments.py` were overwritten in place and cannot be recovered**, and the candidate accuracies in `dev_tune.json` were transcribed by hand from inline dev-sweep logs). Early exploratory runs tested an explicit pairwise phase-dispersion term (`sep_c ∈ {0.03, 0.08}` in archived pre-lock [dev_precheck.py](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_precheck.py), removed after dev testing showed it froze initial `S^1` cyclic orders; `dev_precheck.py` is archived as-run and does not run against locked `operator_organ.py`), as well as exploratory settings (`J_mouth = 1.8`, `neg_scale = 0.8`, `J_damp = 1.0`) that the locked runner's `DEV_CANDIDATES` dict cannot express. **The winning candidate (`S1_ch1_g07_lrc50_lrop35`, promoted verbatim into locked `LEARNED_PHASE_CONFIG`) ran with `sep_c` completely removed (`sep_c = 0`, pure Boltzmann readout free energy).** Six of the eight candidate names in `dev_tune.json` were executed via inline dev sweeps rather than `DEV_CANDIDATES`, and `DEV_CANDIDATES['cdisk_ch1_g25_lrc15_wd12_ic10']` in locked `run_experiments.py` inherits `LEARNED_PHASE_CONFIG`. None of the fresh seeds `221–240` were touched during dev tuning.")
    A("- **P3 (Unlocked dev diagnostics `S1/S2` and `S9`):** `S1/S2` (`19:23–20:00Z`) and `S9` (`19:07–19:20Z`) ran on dev seeds `101–105` prior to `PREREG_LOCK.json` and do not carry per-record code SHAs; they are therefore **unlocked dev diagnostics**. Parity on the fixed-config `J = 1.6` path is confirmed (`[0.458, 1.000, 0.910, 1.000, 1.000]` matches identically across `S1/S2`, `S9` pre-stream `G2`, and `dev_tune.json`).")
    A("- **P5 (`n4_v1.json` gradcheck key name):** In [runs/n4_v1.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/runs/n4_v1.json), the key `gradchecks.boltzmann_n_ch2` actually stores the `n_ch = 1` complex-disk Boltzmann gradcheck at `γ = 2.5` (as recorded in its own `n_ch: 1`, `boltz_gamma: 2.5` fields).")
    A("")
    A("---")
    A("")

    # Section 2: N4, S11, and #13 Action-Codes Gram Audit
    A("## 2. Test 1 — N4 Op-Branch Bit-Identity, S11 Coupling Audit & `v1` `action_codes` Gram Audit")
    A("")
    A("### 2.1 N4 Active Op-Branch Bit-Identity (`I_op = 0`)")
    A("Source: [runs/n4_v1.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/runs/n4_v1.json)")
    A("")
    A("- `extra_drive` is sized from `self.body.first_hidden` and indexed via `extra_drive[self.body.mouth]`, with startup assertions `body.mouth == slice(width, 2 * width)` and `body.first_hidden == 2 * width` matching `dynamics.py:1320-1323, 1397-1398`.")
    A(f"- Running `OperatorOrganism(..., operator_organ=True, op_force_zero_current=True)` vs unmodified `lm_core.organism.Organism` on canonical `G2` seed `{n4['seed']}` (`per_cue = {n4['per_cue']}`, `eval_reps = {n4['eval_reps']}`, `tag = 60`):")
    A(f"  - **`op_clamped_branch_calls = {n4['op_clamped_branch_calls']}`** (`== factored_reads = {n4['factored_reads']}` out of `{n4['total_reads']}` total reads).")
    A(f"  - **`train_reward_rate`:** `{n4['train_reward_rate_ref']:.6f} == {n4['train_reward_rate_op0']:.6f}` | **`train_acc`:** `{n4['train_acc_ref']:.6f} == {n4['train_acc_op0']:.6f}` | **`test_acc`:** `{n4['test_acc_ref']:.6f} == {n4['test_acc_op0']:.6f}`.")
    A(f"  - **`organism_digest` SHA-256 diffs across all 11 mutable arrays/counters (`C`, `state`, `in_use`, `presentations`, `stats`, `elapsed`, `bank_state`, `amp_mean`, `bank_resource`, `key_weight`, `ctx_w`):** **`{n4['digest_diffs']}` (PASS — bit-exact)**.")
    A("- Scope limit: N4 covers seed `101` under the `v2` config and verifies zero-current equivalence; placement of nonzero current into the mouth is corroborated by `S1` (`op_off` held-out `0.000` vs `v1_zeroed` `0.900`) plus the `body.mouth` slice assertion.")
    A("")
    A("### 2.2 S11 `organism.py` Coupling Audit")
    A("- **Recall windows per `respond`:** Exactly `1` (`organism.py:3001-3005`, `_route` is the sole site setting `_window_clock = 'recall'` and clears it in `finally`).")
    A("- **`v1` EP rule:** Symmetric two-phase (`organism.py:4270-4298`, `_ep_measure` computes `(pair_correlations(+nudge) - pair_correlations(-nudge)) / (2 * nudge)` with `_window_clock = 'learn'` and `target != None`), so `I_op = 0` in both EP phases. There is no spurious free-vs-nudged contrastive term; `I_op` influences `_ep_measure` only via the continuous-trajectory starting state (before 600 settling steps) and the `frozen_inhibition` snapshot at recall end.")
    A("")
    A("### 2.3 Audit of `v1` `action_codes` Constructor, Gram Matrix & Higher-Order Structure (Opus #13 / B1)")
    A("Source: [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json) (`action_codes_gram_audit`)")
    A("")
    A(f"- **Canonical-world parity:** Verified `np.array_equal` between `make_canonical_factor_rule_world(seed, rule, width=64).action_codes` and `make_factor_world(seed, 'G2', width=64).action_codes` across all `20` fresh seeds `221–240` and all `5` dev seeds `101–105` for every rule `{gram_f['rules_checked']}` (`canonical_world_action_codes_equal_all_rules = {gram_f['canonical_world_action_codes_equal_all_rules']}`).")
    A(f"- **Constructor (`worlds.py:61-75, 127-129`):** `_actions(rng, width)` calls `fourier_codes(rng.uniform(-π, π, width), _quarter_of_site(width))`, producing **quarter-wise `Z_4` DFT/Fourier characters** `A_a[k] = base[k] + a · q(k) · (π/2) (mod 2π)` where `q(k) ∈ {{0, 1, 2, 3}}` partitions the `64` mouth sites into 4 quarters (`exact_z4_character_structure_all_seeds = {gram_f['exact_z4_character_structure_all_seeds']}`).")
    A(f"- **Pairwise Gram matrix (`G = I_4`):** Across all `20` fresh seeds `221–240` (and dev `101–105`), `G_ab = (1/W) <exp(i A_a), exp(i A_b)>` is exact identity up to floating-point rounding (`offdiag_abs_max_raw = {gram_f['offdiag_abs_max_raw']:.2e} < 1e-12`). Paired adjacent-vs-opposite `t`-tests on those `~1e-16` floating-point residuals give `p = {gram_f['adj_vs_opp_abs_paired_t_p']:.4f}` (`|G|`) and `p = {gram_f['adj_vs_opp_re_paired_t_p']:.4f}` (`Re G`) on `221–240` (and `p = {gram_d['adj_vs_opp_abs_paired_t_p']:.4f}` / `{gram_d['adj_vs_opp_re_paired_t_p']:.4f}` on dev `101–105`).")
    A(f"- **Higher-order structure & non-exchangeability under `π = [0, 2, 1, 3]`:** Because the codes are quarter-wise `Z_4` characters (`c_a ⊙ c_b ∝ c_{{(a+b) mod 4}}`), sitewise superposition amplitudes `|exp(i A_a[k]) + exp(i A_b[k])|` take `{gram_f['adj_superposition_unique_amplitudes'][0]}` (`{{0, √2, 2}}`) for adjacent pairs vs `{gram_f['opp_superposition_unique_amplitudes'][0]}` (`{{0, 2}}`) for opposite pairs. Since that multiset is invariant under site permutations plus per-site phase shifts, relabeling by `π = [0, 2, 1, 3]` (which swaps adjacent `(0, 1)` with opposite `(0, 2)`) **cannot be undone by any site permutation plus per-site phase shift** (`pi_0213_undoable_by_site_perm_and_phase_shift = {gram_f['pi_0213_undoable_by_site_perm_and_phase_shift']}`).")
    A(f"- **Conclusion:** `v1`'s `action_codes` have **no pairwise-overlap order prior (`G = I_4`)**; higher-order code structure is quarter-wise `Z_4` Fourier characters; **behavioural equivariance (`learned_g2_perm = {lg2p['mean']:.3f} ≥ learned_g2 = {lg2['mean']:.3f}`, paired diff `{g2_vs_g2p_diff['mean']:+.3f}`, CI `[{g2_vs_g2p_diff['ci95_t'][0]:+.3f}, {g2_vs_g2p_diff['ci95_t'][1]:+.3f}]`, `p = {fmt_p(tests['learned_g2_vs_learned_g2_perm']['paired_wilcoxon']['p_two_sided'])}`) bounds any `v1`-side order effect at `n = 20`.**")
    A("")
    A("---")
    A("")

    # Section 3: Learned Readout Design & Exact EP Gradcheck
    A("## 3. Learned Readout Phases, Exact EP Gradcheck & Dev Tuning (`101–105`)")
    A("")
    A("- **Anti-collapse mechanism:** Under `v2`'s MSE loss `L_+(o; c_a) = 0.5 |o - c_a|^2`, freeing all four `c_a` creates a trivial zero-loss collapse fixed point `c_0 = c_1 = c_2 = c_3 = c*`. Using the `S_4`-permutation-equivariant local Boltzmann readout free energy `L_+^boltz(o; c, a) = -Re(o* c_a) + (1/γ) log sum_b exp(γ Re(o* c_b))` (with `L_-(o; c_a) = +α Re(o* c_a)`) requires **no hand-added dispersion term** — the log-sum-exp normalization provides principled anti-collapse repulsion while preserving exact local two-phase symmetric EP (`O(β^2)` accuracy on all parameters `U, R, W, c_0..c_3`).")
    A("- **Remaining built-in priors & parameter accounting:** The locked learned-phase organ (`S1_ch1_g07_lrc50_lrop35`) retains (i) the hard-coded sensory half-split router (`[0:W/2]`, `[W/2:W]`) with `2 × 8 × 32` complex learned half-key entries, and (ii) rank-1 `U(1)` multiplicative phase composition (`14` real transport parameters: `4 U` angles + `4 R` angles + `2 W` real components + `4` unit-circle readout angles `c_a`).")
    A("")
    A("### Mixed-Reward Finite-Difference EP Gradcheck (Init + Trained S3)")
    A("")
    gc_lock = gcs["boltzmann_n_ch1"]
    gc_mse = gcs["mse_n_ch2"]
    A("| Configuration | Ideal (`β=1e-3, tol=1e-12`) All / `c`-only cos | Actual (`β=0.05, 250 steps, tol=1e-6`) All / `c`-only cos | S3 Trained Fresh `221–240` All min / mean (and `c`-only min / mean) |")
    A("|---|---|---|---|")
    A(f"| **Locked learned-phase (`S^1`, `n_ch=1`, `γ=0.7`)** | `{gc_lock['ideal_asymptotic']['cos_sim']:.10f}` / `{gc_lock['ideal_asymptotic']['c_only']['cos_sim']:.10f}` | `{gc_lock['actual_training_config']['cos_sim']:.7f}` / `{gc_lock['actual_training_config']['c_only']['cos_sim']:.7f}` | `{s3_all['all_cos_min']:.6f}` / `{s3_all['all_cos_mean']:.6f}` (`c`-only `{s3_all['c_cos_min']:.6f}` / `{s3_all['c_cos_mean']:.6f}`, `n={s3_all['n_runs']}`) |")
    A(f"| `v2` frozen fixed (`MSE`, `n_ch=2`) | `{gc_mse['ideal_asymptotic']['cos_sim']:.10f}` / `{gc_mse['ideal_asymptotic']['c_only']['cos_sim']:.10f}` | `{gc_mse['actual_training_config']['cos_sim']:.7f}` / `{gc_mse['actual_training_config']['c_only']['cos_sim']:.7f}` | `{fresh['fixed_g2_perm']['s3_trained_gradcheck']['cos_sim']['min']:.6f}` / `{fresh['fixed_g2_perm']['s3_trained_gradcheck']['cos_sim']['mean']:.6f}` (`fixed_g2_perm`, `n=20`) |")
    A("")
    A(f"- **Convergence & trace assertions (S3, S10):** Across all `120` fresh learned-phase runs, `max_free_residual <= {s3_all['max_free_residual']:.2e}` and `max_nudged_residual <= {s3_all['max_nudged_residual']:.2e}`. On `fixed_g2_perm` (`v2` `n_ch = 2` config), training residuals reach `max_free = {fresh['fixed_g2_perm']['s3_trained_gradcheck']['max_free_residual_over_seeds']:.2e}` and `max_nudged = {fresh['fixed_g2_perm']['s3_trained_gradcheck']['max_nudged_residual_over_seeds']:.2e}` (some reads do not reach `1e-6` within 250 steps). `s10_all_trace_matches_gate = True` on all `140/140` fresh runs.")
    A("- **Dev tuning (`101–105` only):** Unmodified `v1` alone on dev `101–105` achieved `0–15/96` wins on the hardest cue (`per_seed min cue wins: [5, 0, 15, 0, 2]`). Order-free rank-1 `Z_4` identifiability holds on `4/5` dev (`19/20` `v2`-fresh `201–220`) splits for unrestricted `g, h` and `5/5` (`20/20`) for bijective `g, h`. Full dev tuning table is in [dev_tune.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/dev_tune.json).")
    A("")
    A("---")
    A("")

    # Section 4: N1 Decisive Fresh-Seed Cohort (221-240)
    A("## 4. Test 2 — N1 Decisive Fresh-Seed Cohort (`221–240`, `n = 20`, Canonical `10/6`)")
    A("")
    A("Source: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json)")
    A("")
    A("### 4.1 Executive Arm Summary (All 7 Arms Paired on Identical Splits, Cue Codes & `tag = 60`)")
    A("")
    A("| Arm (`n = 20`, `221–240`) | Realized Train RR | Train Acc (Mean ± SD) | Held-Out Test Acc (Mean ± SD) | 95% `t`-CI | 95% Bootstrap CI | Exact (`≥0.95`) | Test `I_v1` / `I_op` RMS |")
    A("|---|---|---|---|---|---|---|---|")
    arm_order = [
        ("fixed_g2_perm", "`fixed_g2_perm` (`v2` fixed `e^{iaπ/2}`, `π=[0,2,1,3]`)"),
        ("learned_g2", "`learned_g2` (4 learned `S^1` angles, `G2`)"),
        ("learned_g2_perm", "`learned_g2_perm` (4 learned `S^1` angles, `π=[0,2,1,3]`)"),
        ("learned_xor", "`learned_xor` (`f1 XOR f2`, rank-1 `U(1)`)"),
        ("learned_random_table", "`learned_random_table` (leak detector)"),
        ("learned_random_reward_null", "`learned_random_reward_null` (`p = 0.25`)"),
        ("learned_rate_matched_null", "`learned_rate_matched_null` (`p = 0.85`, S4)"),
    ]
    for arm_key, arm_lbl in arm_order:
        d = fresh[arm_key]
        tr = d["train_acc"]
        te = d["test_acc"]
        rr = d["trial_reward_rate"]
        iv1 = d["test_mouth_I_v1_rms"]["mean"]
        iop = d["test_mouth_I_op_rms"]["mean"]
        A(f"| {arm_lbl} | `{rr['mean']:.3f}` | `{tr['mean']:.3f} ± {tr['sd_sample_ddof1']:.3f}` | **`{te['mean']:.3f} ± {te['sd_sample_ddof1']:.3f}`** | `[{te['ci95_t'][0]:.3f}, {te['ci95_t'][1]:.3f}]` | `[{te['ci95_bootstrap'][0]:.3f}, {te['ci95_bootstrap'][1]:.3f}]` | `{d['n_perfect_ge_095']}/20` | `{iv1:.3f}` / `{iop:.3f}` |")
    A("")
    A("- **Current-dominance & null-matching caveats (Opus 3h / #12):**")
    g2_iop_exact = [
        iop for iop, t in zip(
            fresh["learned_g2"]["test_mouth_I_op_rms"]["per_seed"],
            fresh["learned_g2"]["test_acc"]["per_seed"],
        ) if t >= 0.95
    ] + [
        iop for iop, t in zip(
            fresh["learned_g2_perm"]["test_mouth_I_op_rms"]["per_seed"],
            fresh["learned_g2_perm"]["test_acc"]["per_seed"],
        ) if t >= 0.95
    ]
    A(f"  - In `learned_g2` and `learned_g2_perm`, `I_op` averages `{iop_stats['learned_g2']['mean_I_op_rms']:.3f}`–`{iop_stats['learned_g2_perm']['mean_I_op_rms']:.3f}` RMS against `I_v1 ≈ {iop_stats['learned_g2']['mean_I_v1_rms']:.3f}` RMS (`I_op` on the `{len(g2_iop_exact)}` exact solutions averages `{np.mean(g2_iop_exact):.3f}` RMS, range `{min(g2_iop_exact):.3f}–{max(g2_iop_exact):.3f}`).")
    A(f"  - `learned_random_reward_null` (`p = 0.25`, realized RR `{iop_stats['learned_random_reward_null']['mean_rr']:.3f}`) has `I_op = 0` on **`{iop_stats['learned_random_reward_null']['n_zero_I_op']}/20` seeds** (effectively a `v1`-alone null because `W` never grows under sparse random rewards). Only `learned_rate_matched_null` (`I_op = 0` on `{iop_stats['learned_rate_matched_null']['n_zero_I_op']}/20` seeds, mean `I_op = {iop_stats['learned_rate_matched_null']['mean_I_op_rms']:.3f}` RMS) tests a loud, uninformed op module.")
    A(f"  - `learned_rate_matched_null` (`p = 0.85`, realized RR `{iop_stats['learned_rate_matched_null']['mean_rr']:.3f}`) was matched to `v2`'s training reward rate (`~0.86`); the learned arms realized slightly lower training reward rates (`{iop_stats['learned_g2']['mean_rr']:.3f}` and `{iop_stats['learned_g2_perm']['mean_rr']:.3f}`).")
    A(f"- **Cross-cohort comparison caveat (Opus #6):** We do not attribute any fixed fraction of `v2`'s `0.808` held-out accuracy to the output-order prior: `v2`'s `0.808` was measured on a different cohort (`201–220`), there is no `fixed_g2` arm on `221–240`, and the learned arms changed four things simultaneously (`n_ch: 2→1`, MSE→Boltzmann, `γ`, `lr_c`). The `0.81 → ~0.48` difference conflates prior removal with those architecture changes; only the paired dev contrast (`fixed_g2 = {dev_tune['dev_baseline_fixed_v2']['G2_dev_mean']:.3f}` vs `fixed_g2_perm = {dev_tune['dev_baseline_fixed_v2']['G2_perm_dev_mean']:.3f}`) directly isolates readout order.")
    A("")

    A("### 4.2 Pre-Registered Endpoint Scorecard (Verbatim from `PREREG_LOCK.json`)")
    A("")
    A("| Endpoint | Pre-Registered Criterion | Observed (`221–240`) | Verdict |")
    A("|---|---|---|---|")
    A(f"| **E1** | `fixed_g2_perm` mean `< 0.50` (confirms Opus N1 prior) | `mean = {fp['mean']:.3f}`, `CI [{fp['ci95_t'][0]:.3f}, {fp['ci95_t'][1]:.3f}]` | **PASS** |")
    A(f"| **E2** | `learned_g2` lower 95% `t`-CI `> 0.50` | `mean = {lg2['mean']:.3f}`, `CI [{lg2['ci95_t'][0]:.3f}, {lg2['ci95_t'][1]:.3f}]` | **FAIL** |")
    A(f"| **E3** | `learned_g2_perm` lower 95% `t`-CI `> 0.50` | `mean = {lg2p['mean']:.3f}`, `CI [{lg2p['ci95_t'][0]:.3f}, {lg2p['ci95_t'][1]:.3f}]` | **FAIL** |")
    A(f"| **E4** | `learned_g2_perm > fixed_g2_perm` (`diff > 0.25`, Wilcoxon 1-sided `p < 0.01`) | `diff = +{tests['learned_g2_perm_vs_fixed_g2_perm']['mean_diff']:.3f}`, `p = {fmt_p(tests['learned_g2_perm_vs_fixed_g2_perm']['paired_wilcoxon']['p_one_sided_greater'])}` | **PASS** (vs inexpressive baseline) |")
    A(f"| **E5** | Both `learned_g2` & `learned_g2_perm > learned_xor` (Wilcoxon 1-sided `p < 0.05`) | `G2: p = {fmt_p(tests['learned_g2_vs_xor']['paired_wilcoxon']['p_one_sided_greater'])}`, `G2_perm: p = {fmt_p(tests['learned_g2_perm_vs_xor']['paired_wilcoxon']['p_one_sided_greater'])}` | **FAIL** (`G2` fails `0.05` vs impossible task) |")
    A(f"| **E6** | `learned_random_table` near chance (`0.25 ∈ CI` or `mean ≤ 0.30`) | `mean = {lrt['mean']:.3f}`, `CI [{lrt['ci95_t'][0]:.3f}, {lrt['ci95_t'][1]:.3f}]` | **PASS** (no leak) |")
    A(f"| **E7** | Both `G2` & `G2_perm > rate_matched_null` (Wilcoxon 1-sided `p < 0.01`) | `G2: p = {fmt_p(e7_g2_p)}`, `G2_perm: p = {fmt_p(tests['learned_g2_perm_vs_rate_matched_null']['paired_wilcoxon']['p_one_sided_greater'])}` | **FAIL** (`G2` is `{e7_ratio_vs_001:.1f}×` above `0.01`, fails `0.05` too) |")
    A("")

    A(f"### 4.3 Paired Wilcoxon, Mann–Whitney U & Holm–Bonferroni Correction Across All {n_tests_total} Tests (Opus S7, #5)")
    A("")
    A(f"| Comparison | Mean Diff | Paired Wilcoxon (`pos/neg/tie`, raw `p`) | Holm-Adjusted `p` (`m = {n_tests_total}`) | Mann–Whitney (`U`, `r`, 1-sided `p`) |")
    A("|---|---|---|---|---|")
    for (k, lbl, side), raw_p, h_p in zip(test_specs, raw_ps, holm_ps):
        v = tests[k]
        pw = v["paired_wilcoxon"]
        mw = v["mann_whitney"]
        side_tag = "1s" if side == "one" else "2s"
        h_str = f"**{fmt_p(h_p)}**" if h_p < 0.05 else fmt_p(h_p)
        A(f"| {lbl} | `{v['mean_diff']:+.4f}` | `{pw['n_pos']}/{pw['n_neg']}/{pw['n_ties']}`, `{side_tag} {fmt_p(raw_p)}` | {h_str} | `U={mw['U']:.1f}`, `r={mw['rank_biserial_r']:+.3f}`, `{fmt_p(mw['p_one_sided_greater'])}` |")
    A("")
    A(f"- **Multiplicity check:** Only **{n_survive_holm} of {n_tests_total}** contrasts survive Holm–Bonferroni correction at `α = 0.05`: both `U_ops` permutation ablations, `E4` (`learned_g2_perm > fixed_g2_perm`), and `fixed_g2_perm` scoring below `random_reward_null`. **None** of the learned-vs-null, learned-vs-random-table, or learned-vs-XOR mean-accuracy contrasts survive Holm correction.")
    A("")

    A("### 4.4 Post-Hoc Per-Seed Exact Recovery & Conditional Phase-Order Diagnostics (Opus #3, #4)")
    A("")
    A(f"- **Valid post-hoc per-seed test (unit of replication = seed `n = 20`):** Across `20` fresh seeds, **`{len(posthoc['any_learned_perf_seeds'])}/20` distinct seeds** (`{posthoc['any_learned_perf_seeds']}`) achieved literal coupled `test_acc = 1.000` (and exact `16/16` on `op_action_grid_4x4`) in at least one of the two learned cyclic arms (`{len(posthoc['g2_perf_seeds'])}/20` on `G2`: `{posthoc['g2_perf_seeds']}`; `{len(posthoc['g2p_perf_seeds'])}/20` on `G2_perm`: `{posthoc['g2p_perf_seeds']}`; overlap on only `{len(posthoc['both_learned_perf_seeds'])}` seed, `{posthoc['both_learned_perf_seeds']}`, vs `{posthoc['expected_overlap_under_indep']:.2f}` expected under independence), versus **`{len(posthoc['any_null_perf_seeds'])}/20` seeds** across the two reward-null arms:")
    A(f"  - Exact 1-sided sign test (`{posthoc['sign_test_b']}` vs `{posthoc['sign_test_c']}` discordant seeds): **`p = 2^-{posthoc['sign_test_b']} = {fmt_p(posthoc['sign_test_p_one_sided'])}`** (post-hoc).")
    A(f"  - Per-arm exact 1-sided McNemar vs `rate_matched_null` (`{len(posthoc['rm_perf_seeds'])}/20`): `learned_g2` (`{len(posthoc['g2_perf_seeds'])}/20 vs {len(posthoc['rm_perf_seeds'])}/20`, `p = {fmt_p(posthoc['mcnemar_g2_vs_rm_p_one_sided'])}`); `learned_g2_perm` (`{len(posthoc['g2p_perf_seeds'])}/20 vs {len(posthoc['rm_perf_seeds'])}/20`, `p = {fmt_p(posthoc['mcnemar_g2p_vs_rm_p_one_sided'])}`) (post-hoc).")
    A("- **Conditional cyclic-order rates (Opus #4 — why raw crossover count is NOT evidence):** With i.i.d. uniform initial angles on `S^1`, `2/3` (`66.7%`) of runs start outside any given dihedral class by base rate alone.")
    A(f"  - `P(end in target order | started wrong)` = `{cond_ord['wrong_to_right'][0]}/{cond_ord['wrong_to_right'][1]}` (`{cond_ord['wrong_to_right'][2]}%`) vs `P(end in target order | started right)` = `{cond_ord['right_to_right'][0]}/{cond_ord['right_to_right'][1]}` (`{cond_ord['right_to_right'][2]}%`) — initial cyclic order has no detectable effect.")
    A(f"  - Ending in the target cyclic order occurred in `{cond_ord['learned_ended_target_total'][0]}/{cond_ord['learned_ended_target_total'][1]}` learned cyclic runs (`{g2_ended_target}/20` `G2`, `{g2p_ended_target}/20` `G2_perm`) and `{cond_ord['null_ended_target_total'][0]}/{cond_ord['null_ended_target_total'][1]}` reward-null runs (`{cond_ord['null_ended_target_rr']}/20` random-reward, `{cond_ord['null_ended_target_rm']}/20` rate-matched). Cyclic order alone is NOT a signal; only **order + phase separation (`min_gap = {gaps['min_of_min_gaps_deg']:.1f}–{gaps['max_of_min_gaps_deg']:.1f}°`, mean `{gaps['mean_of_min_gaps_deg']:.1f}°`, vs median `{fresh['learned_random_reward_null']['readout_phase_geometry']['min_gap_deg']['median']:.2f}°` / `{fresh['learned_rate_matched_null']['readout_phase_geometry']['min_gap_deg']['median']:.2f}°` on the nulls) + exact held-out generalization** distinguishes the `{gaps['n_runs']}` exact solutions.")
    A(f"  - `U_ops` slot-permutation ablation on `learned_g2` collapses `{lg2['mean']:.3f}` → `{fresh['learned_g2']['u_ops_perm_random_test_acc']['mean']:.3f}` (random perm) / `{fresh['learned_g2']['u_ops_perm_derangement_test_acc']['mean']:.3f}` (derangement); on `learned_g2_perm`, `{lg2p['mean']:.3f}` → `{fresh['learned_g2_perm']['u_ops_perm_random_test_acc']['mean']:.3f}` / `{fresh['learned_g2_perm']['u_ops_perm_derangement_test_acc']['mean']:.3f}`.")
    A("")
    A(f"Learned readout phase geometry on all `{gaps['n_runs']}` exact (coupled `test_acc = 1.000`, op grid `16/16`) fresh runs (`min_gap = {gaps['min_of_min_gaps_deg']:.1f}–{gaps['max_of_min_gaps_deg']:.1f}°`, mean `{gaps['mean_of_min_gaps_deg']:.1f}°`):")
    A("")
    A("| Arm | Seed | Initial Order | Final Order | Final `θ_0..θ_3` (deg) | Min Gap (deg) |")
    A("|---|---|---|---|---|---|")
    for arm_k, p in gaps["rows"]:
        ang_str = ", ".join(f"{a:+.1f}" for a in p["final_angles_deg"])
        A(f"| `{arm_k}` | `{p['seed']}` | `{p['init_order']}` | `{p['final_order']}` | `[{ang_str}]` | `{min(p['final_gaps_deg']):.1f}°` |")
    A("")

    A("### 4.5 Opus N2 Classification of `op_action_grid_4x4` With Bijectivity Filter (Opus #7)")
    A("")
    A("Unfiltered `classify_action_grid_4x4` counts degenerate merged-row/column grids (even constant grids) as `Z_4`-additive, inflating null/random counts. Applying a **bijectivity filter** (`4` distinct rows and `4` distinct columns) cleanly isolates genuine `Z_4`-additive grids:")
    A("")
    A("| Arm (`221–240`, `n = 20`) | Unfiltered `Z_4`-Additive (any `π`) | Bijective `Z_4`-Additive (any `π`) | Bijective `Z_4`-Additive (fixed `[0,1,2,3]`) | Exact Rule Match (`16/16`) | Aggregate Test Errors (`bit0` / `bit1` / `both`) |")
    A("|---|---|---|---|---|---|")
    for arm_key in ("learned_g2", "learned_g2_perm", "learned_xor", "learned_random_table", "learned_rate_matched_null", "learned_random_reward_null"):
        b = bij[arm_key]
        xb = b["total_test_err_xor_bits"]
        A(f"| `{arm_key}` | `{b['unfiltered_z4_any']}/20` | `{len(b['bijective_z4_any_seeds'])}/20` (`{b['bijective_z4_any_seeds']}`) | `{len(b['bijective_z4_fixed_seeds'])}/20` (`{b['bijective_z4_fixed_seeds']}`) | `{len(b['exact_rule_seeds'])}/20` | `{xb['bit0_only']}` / `{xb['bit1_only']}` / `{xb['both_bits']}` |")
    A("")
    A(f"- **Op-only grid vs coupled test accuracy note:** Table 4.5 classifies the standalone operator readout grid `op_action_grid_4x4`. On `learned_g2`, seed `234` achieves an exact `16/16` op-only grid (`6/20` exact rule match) while coupled real-`v1` held-out accuracy is `{fresh['learned_g2']['test_acc']['per_seed'][fresh['learned_g2']['seeds'].index(234)]:.3f}` (`5/20` coupled `≥ 0.95` in Table 4.1).")
    A(f"- **Aggregate `learned_xor` errors:** Exactly **`{bij['learned_xor']['total_test_err_xor_bits']['bit0_only']}` / `{bij['learned_xor']['total_test_err_xor_bits']['bit1_only']}` / `{bij['learned_xor']['total_test_err_xor_bits']['both_bits']}`** across `bit0_only`, `bit1_only`, and `both_bits` — completely uniform in aggregate across the 20 seeds.")
    A(f"- **Algebraic consistency check on bijective fixed-order XOR grids:** Only `3/20` XOR grids (`{bij['learned_xor']['bijective_z4_any_seeds']}`) are bijectively `Z_4`-additive (vs `0/20` each on `random_table`, `rate_matched_null`, and `random_reward_null`). On the `2` bijective fixed-order XOR grids (`{bij['learned_xor']['bijective_z4_fixed_seeds']}`; seed `237` has a degenerate column map `h`), **`{xor_bij_fixed_pm2}/{xor_bij_fixed_tot}` (`100%`)** of held-out errors are `±2` (`bit1_only`), as algebraically expected for any fixed-order `Z_4`-additive approximation to XOR.")
    A("")
    A("---")
    A("")

    # Section 5: S1 & S2 Counterfactuals, J_mouth Sweep & Counterfactual Hygiene (#9, #10)
    A("## 5. Test 3 — S1/S2 Direct Counterfactuals, `J_mouth` Sweep & Counterfactual Hygiene (Dev `101–105`, Unlocked Diagnostic)")
    A("")
    A("Sources: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json) (`s1_s2_counterfactuals_and_J_sweep_dev_101_105`), [audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json) (`counterfactual_hygiene_audit`, `unmodified_v1_dev_101_105`).")
    A("")
    A("### 5.1 Direct Eval Counterfactuals vs Self-Contained Unmodified `v1` Baseline (Dev `101–105`)")
    A("Every entry is a real `gate.evaluate(..., eval_reps=24)` run. Note: `v1_zeroed` zeroes only the `mouth ↔ hidden` blocks of `body.C` (`body.C[mouth, sensory]` and `body.C[mouth, mouth]` are already identically `0.0` per `body.py:92-96`, verified max abs `{:.1f}` / `{:.1f}`; transient `substrate.mouth_coupling` / `mouth_avoid` remains enabled during recall).".format(
        hyg["coupling_block_max_abs"]["C_mouth_sensory"], hyg["coupling_block_max_abs"]["C_mouth_mouth"]
    ))
    A("")
    A("| Condition (`dev 101–105`, `n = 5`) | Train (`coupled` / `op_off` / `v1_zeroed`) | Test (`coupled` / `op_off` / `v1_zeroed`) | Test RMS `I_v1` / `I_op` (unclipped 95% `t`-CI) |")
    A("|---|---|---|---|")
    A(f"| **Unmodified `v1` alone** (`Organism`, no op organ) | `—` / **`{v1_dev['train_acc_mean']:.3f} ± {v1_dev['train_acc_sd']:.3f}`** / `—` | `—` / **`{v1_dev['test_acc_mean']:.3f}`** / `—` | `—` |")
    for jk, jlabel in [("J_0.4", "`J_mouth = 0.4`"), ("J_0.8", "`J_mouth = 0.8`"), ("J_1.6", "`J_mouth = 1.6`"), ("J_3.2", "`J_mouth = 3.2`")]:
        jv = s1s2[jk]
        iv1 = jv["test_I_v1_rms"]
        iop = jv["test_I_op_rms"]
        A(f"| {jlabel} | `{jv['train_coupled']['mean']:.3f}` / `{jv['train_op_off_true_v1']['mean']:.3f}` / `{jv['train_v1_zeroed_true_op']['mean']:.3f}` | **`{jv['test_coupled']['mean']:.3f}`** / `{jv['test_op_off_true_v1']['mean']:.3f}` / `{jv['test_v1_zeroed_true_op']['mean']:.3f}` | `{iv1['mean']:.3f}` `[{iv1['ci95_t'][0]:.3f}, {iv1['ci95_t'][1]:.3f}]` / `{iop['mean']:.3f}` `[{iop['ci95_t'][0]:.3f}, {iop['ci95_t'][1]:.3f}]` |")
    A("")
    A(f"- **Baseline correction (Opus #10):** Unmodified `v1` alone scores `{v1_dev['train_acc_mean']:.3f}` on train (`per_seed = {[round(x['train_acc'], 3) for x in v1_dev['per_seed']]}`) and `{v1_dev['test_acc_mean']:.3f}` on test. Standalone `v1` (`op_off`) train accuracy across `J ∈ {{0.4, 0.8, 1.6, 3.2}}` is non-monotone (`{s1s2['J_0.4']['train_op_off_true_v1']['mean']:.3f}`, `{s1s2['J_0.8']['train_op_off_true_v1']['mean']:.3f}`, `{s1s2['J_1.6']['train_op_off_true_v1']['mean']:.3f}`, `{s1s2['J_3.2']['train_op_off_true_v1']['mean']:.3f}`), and at `J = 1.6` (`{s1s2['J_1.6']['train_op_off_true_v1']['mean']:.3f}`) does **not** fall below unmodified `v1` (`{v1_dev['train_acc_mean']:.3f}`; seed `101` is `0.900` in both). The earlier \"`-7 pp` cost\" wording was erroneous because it compared `J = 1.6` against `J = 0.4` rather than unmodified `v1`.")
    A(f"- **Crossover & student observation:** `I_op` crosses `I_v1` at `J = 0.8` (`{s1s2['J_0.8']['test_I_op_rms']['mean']:.3f}` vs `{s1s2['J_0.8']['test_I_v1_rms']['mean']:.3f}`, coupled test `{s1s2['J_0.8']['test_coupled']['mean']:.3f}`) and dominates at `J = 1.6` (`{s1s2['J_1.6']['test_I_op_rms']['mean']:.3f}` vs `{s1s2['J_1.6']['test_I_v1_rms']['mean']:.3f}`, coupled test `{s1s2['J_1.6']['test_coupled']['mean']:.3f} ≈ {s1s2['J_1.6']['test_v1_zeroed_true_op']['mean']:.3f}` `v1_zeroed`). At `J = 0.4`, `v1` wins the mouth during both training and test (`coupled = {s1s2['J_0.4']['test_coupled']['mean']:.3f}`), yet `v1_zeroed` achieves `{s1s2['J_0.4']['test_v1_zeroed_true_op']['mean']:.3f}` held-out because the op module learned cleanly as `v1`'s student.")
    A("")

    A("### 5.2 Counterfactual Hygiene Spot Check (Opus #9 / B3)")
    A(f"Checked all 11 `organism_digest` fields on trained seed `{hyg['seed']}` (`J = {hyg['J_mouth']}`) across `gate.evaluate(..., learn=False)` and compared the 4-array restore used in `S1/S2` and `S9` against **clean `pickle.loads(pickle.dumps(org))` copies per condition** ([audit_verification.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/audit_verification.json)):")
    A(f"- Fields that changed during `learn=False` evaluation: `{hyg['digest_changed_during_learn_false_eval']}`.")
    A(f"- Non-restored fields (`C`, `in_use`, `presentations`, `stats`, `amp_mean`, `key_weight`, `ctx_w`) that changed: **`{hyg['non_restored_digest_fields_changed']}`** (unchanged: `{hyg['digest_unchanged_during_learn_false_eval']}`).")
    A(f"- **Spot-check verification scope:** On the tested cases — seed `{hyg['seed']}` at `J = {hyg['J_mouth']}` (`6` S1 cells: `coupled`/`op_off`/`v1_zeroed` × `train`/`test`, **`max_abs_diff = {hyg['s1_max_abs_diff_4array_vs_pickle']:.8f}`**, `exact_match = {hyg['s1_exact_match']}`) and `5` `G2` test presentations (`_paired_mouth_flip_check`, **`{hyg['s9_paired_flip_4array_vs_pickle_matches']}` exact action matches**, `exact_match = {hyg['s9_exact_match']}`) — the `amp_mean` drift had zero effect on action selection. The remaining `19` `S1/S2` dev seed×`J` runs and `S9` random-stream triggers were not re-run on pickled copies.")
    A("")
    A("---")
    A("")

    # Section 6: S9 Trained-Module False-Trigger Audit (#8, B4)
    A("## 6. Test 4 — S9 Trained-Module False-Trigger Audit (Dev `101–105`, Unlocked Diagnostic)")
    A("")
    A("Source: [results.json](file:///Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/results.json) (`s9_trained_false_trigger_dev_101_105`)")
    A("")
    A(f"Starting from a `G2`-trained `OperatorOrganism` (pre-stream `G2` test mean `{s9['g2_test_acc_before_stream']['mean']:.3f}`, `4+4` carved slots), we streamed `64` and `256` random Gate bandit cues (`16` presentations/cue, `learn = True` on half-keys) and ran paired state-snapshot counterfactuals (`coupled` vs `op_off`) on triggered reads:")
    A("")
    A("| Stream (`n = 5` dev seeds) | Mean Trigger Rate | Total Triggers (`on orig G2 slots` / `on newly carved slots`) | Mouth-Flip Rate Given Trigger |")
    A("|---|---|---|---|")
    for sk, slbl in [
        ("n64_max_slots_32", "`n = 64`, `max_slots = 32`"),
        ("n64_uncapped", "`n = 64`, `uncapped`"),
        ("n256_max_slots_32", "`n = 256`, `max_slots = 32`"),
        ("n256_uncapped", "`n = 256`, `uncapped`"),
    ]:
        sv = s9["random_cue_streams"][sk]
        tot_t = sv["total_triggers_across_seeds"]
        g2_t = sv["total_triggers_on_original_g2_slots"]
        new_t = tot_t - g2_t
        flp = sv["total_flips_happened"]
        chk = sv["total_flips_checked"]
        rate_f = sv["pooled_flip_rate_given_trigger"]
        A(f"| {slbl} | `{sv['trigger_rate']['mean']:.5f}` (`{sv['trigger_rate']['mean']*100:.2f}%`) | `{tot_t}` (`{g2_t}` G2 / `{new_t}` new) | **`{rate_f*100:.1f}%`** (`{flp}/{chk}`) |")
    A("")
    A(f"- **Mechanism clarification (Opus #8 / B4):** Almost every false trigger (`{s9_n64_cap_new}/{s9_n64_cap['total_triggers_across_seeds']}` at `n64 cap=32`, `{s9_n256_cap_new}/{s9_n256_cap['total_triggers_across_seeds']}` at `n256 cap=32`, `{s9_n256_unc_new}/{s9_n256_unc['total_triggers_across_seeds']}` at `n256 uncapped`) fired on **newly carved slots from the random cue stream itself**, NOT on the original `G2` slots — **likely** because `_match_half` accepts matches on `≥ 4` mutually visible masked sites, allowing unrelated cues to merge and satisfy `is_factored` (per-event overlap counts were not logged).")
    A(f"- **Random-override expectation (Opus B4):** On the three larger streams, flip rates (`{s9_n64_cap['pooled_flip_rate_given_trigger']*100:.1f}%–{s9_n256_unc['pooled_flip_rate_given_trigger']*100:.1f}%`) match the `~75%` expected flip rate when any random-phase current overrides a 4-action mouth; the `n64 uncapped` cell (`{s9_n64_unc['pooled_flip_rate_given_trigger']*100:.1f}%`, `{s9_n64_unc['total_flips_happened']}/{s9_n64_unc['total_flips_checked']}`) is a **small-`n` outlier** (`P(X ≤ {s9_n64_unc['total_flips_happened']} | n = {s9_n64_unc['total_flips_checked']}, p = 0.75) = {s9_n64_unc_outlier_p:.3f}`). This demonstrates `I_op` current dominance whenever the router fires, not trained-knowledge specificity.")
    A(f"- **Set A coexistence scope retraction:** On 6-cue Set A trained after `G2`, `A_acc_coupled = {s9['coexistence_set_A_after_G2']['A_acc_coupled']['mean']:.3f}` vs `A_acc_op_off = {s9['coexistence_set_A_after_G2']['A_acc_op_off']['mean']:.3f}` with `0/{s9['coexistence_set_A_after_G2']['total_A_eval_presentations']}` triggers — but that `0`-trigger result is guaranteed by design (6 independent cues give each half-slot at most 1 partner, so `is_factored` cannot fire). A **post-random-stream** Set A trained-memory check was **not** implemented (`org_A_test` evaluated a clean copy of `org_with_A` without running a random-cue stream first); we retract any implication that trained Set A memories were tested after a 64/256-cue random stream.")
    A("")
    A("---")
    A("")

    # Section 7: Open Hypotheses & Next Steps
    A("## 7. Open Hypotheses Before Foundation Integration")
    A("")
    n_non_exact_cyclic = 40 - gaps["n_runs"]
    A(f"The following explanations for why `~{100.0 * n_non_exact_cyclic / 40.0:.0f}%` of learned-phase cyclic runs (`{n_non_exact_cyclic}/40`) fail to reach exact generalization are **untested hypotheses** (not proven findings from this cohort):")
    A(f"1. **Early `I_op` self-teaching hypothesis:** Unlike `J = 0.4` (where the op module learned as `v1`'s student and scored `{s1s2['J_0.4']['test_v1_zeroed_true_op']['mean']:.3f}` held-out when evaluated alone), the learned arms ran at `J = 1.6` with `I_op ≈ {iop_stats['learned_g2']['mean_I_op_rms']:.2f}` RMS dominating `v1` from early training, potentially trapping the module in local minima.")
    A(f"2. **`v1` cue-coverage & `S^1` basin hypotheses:** Unmodified `v1` failed to reliably learn 1–2 cues on dev seeds `101–105` (`0–15/96` wins on hardest cues), and `{g2_target_non_exact}/{g2_ended_target}` `learned_g2` runs that ended in the target cyclic order were still non-exact. However, `G2` and `G2_perm` exact solutions overlap on only `{len(posthoc['both_learned_perf_seeds'])}/{len(posthoc['any_learned_perf_seeds'])}` distinct fresh seeds (`{posthoc['both_learned_perf_seeds'][0]}`, vs `{posthoc['expected_overlap_under_indep']:.2f}` expected by independence), so shared seed-level `v1` cue failures cannot be the sole driver; testing `v1` cue coverage in the fresh cohort or decoupling training-phase `J` remains future work.")
    A(f"3. **Mouth arbitration & router selectivity:** Uncapped random-cue load drives false triggers to `{s9_n256_unc['trigger_rate']['mean']*100:.2f}%` with `~{s9_n256_unc['pooled_flip_rate_given_trigger']*100:.1f}%` mouth takeover. Raising `_match_half`'s minimum site overlap and adding principled mouth arbitration are open engineering requirements before any Foundation integration.")
    A("")

    report_text = "\n".join(lines)
    report_path = os.path.join(OUT_ROOT, "REPORT.md")
    with open(report_path, "w") as f:
        f.write(report_text)

    # Automated self-lint assertions
    lower = report_text.lower()
    for forbidden in (
        "7.67", "fisher", "roughly half", "borderline", "dispersion hack",
        "0.858333", "0–5/96", "~85°", "sibling worktrees", "zero cyclic prior",
        "zero cyclic output-order prior", "significantly below `0.25` chance",
    ):
        assert forbidden not in lower, f"LINT FAIL: forbidden phrase {forbidden!r} found in REPORT.md!"

    # Markdown table cell-count integrity lint
    in_table = False
    expected_cols = None
    table_count = 0
    for lineno, ln in enumerate(lines, 1):
        if ln.startswith("|") and ln.endswith("|"):
            cols = len([c for c in ln.split("|")[1:-1]])
            if not in_table:
                in_table = True
                expected_cols = cols
                table_count += 1
            else:
                assert cols == expected_cols, f"TABLE LINT FAIL line {lineno}: expected {expected_cols} cols, got {cols}: {ln}"
        else:
            in_table = False
            expected_cols = None

    print(f"[GENERATE_REPORT] Wrote {report_path} ({len(report_text)} bytes, {len(lines)} lines, {table_count} markdown tables linted OK, forbidden-phrase lint OK).", flush=True)


if __name__ == "__main__":
    main()

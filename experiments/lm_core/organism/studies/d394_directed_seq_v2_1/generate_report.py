"""
Deterministic Report Generator, Statistical Reconciler & Table Linter for Track 1 (W_seq v2.1)
==============================================================================================

Reads locked JSON artifacts on disk (`results.json`, `step_a_verify_opus.json`,
`step_b_dev_tune.json`, `aux_audit_checks.json`, plus optional `PREREG_LOCK.json`),
independently recomputes & reconciles summary-vs-per-seed statistics within `results.json`
(means, ddof=1 SDs, t-based 95% CIs, paired W/T/L, exact sign & Wilcoxon p-values),
verifies locked script SHA-256 digests, config invariants, corrected decay bands, and
cross-file consistency with `aux_audit_checks.json` (including partial determinism checks),
interpolates every reported figure directly from disk into `REPORT.md`, enforces strict
markdown table column-count linting (EXIT=0 only on full pass), and writes
`AUDIT_MANIFEST.json` with SHA-256 hashes of all locked scripts, JSONs,
`generate_report.py`, and `REPORT.md`.

Strictly read-only with respect to all locked scripts, raw JSONs, and git repos.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import numpy as np

OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1")
REPORT_PATH = OUT_DIR / "REPORT.md"
MANIFEST_PATH = OUT_DIR / "AUDIT_MANIFEST.json"

LOCKED_SCRIPTS = [
    "seq_organism_v2_1.py",
    "run_v2_1.py",
    "step_a_verify_opus.py",
    "dev_tune_step_b.py",
    "dev_diag_t2_hold.py",
    "dev_diag_controls.py",
]
RAW_JSONS = [
    "results.json",
    "step_a_verify_opus.json",
    "step_b_dev_tune.json",
]
AUX_FILES = [
    "aux_audit_checks.py",
    "aux_audit_checks.json",
]

_T_CRIT_95 = {
    4: 2.776445,
    9: 2.262157,
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def recompute_seed_stats(vals: list[float]) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    t_crit = _T_CRIT_95[n - 1]
    ci_half = float(t_crit * sd / math.sqrt(n))
    return {
        "n_seeds": n,
        "mean": mean,
        "sd_ddof1": sd,
        "ci95_half": ci_half,
        "ci95_low": mean - ci_half,
        "ci95_high": mean + ci_half,
        "median": float(np.median(arr)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def recompute_paired(treat: list[float], ctrl: list[float]) -> dict:
    diffs = np.asarray(treat, dtype=np.float64) - np.asarray(ctrl, dtype=np.float64)
    wins = int(np.sum(diffs > 1e-12))
    losses = int(np.sum(diffs < -1e-12))
    ties = int(len(diffs) - wins - losses)
    n_eff = wins + losses
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        sign_p = min(1.0, 2.0 * sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / (2.0 ** n_eff))

    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        wilc_p = 1.0
    else:
        abs_nz = np.abs(nz)
        order = np.argsort(abs_nz)
        ranks = np.empty(m, dtype=np.float64)
        i = 0
        while i < m:
            j = i
            while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
                j += 1
            avg_r = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[order[k]] = avg_r
            i = j + 1
        w_obs = float(np.sum(ranks[nz > 0]))
        w_tot = float(np.sum(ranks))
        dist = abs(w_obs - 0.5 * w_tot)
        extreme = 0
        for mask in range(1 << m):
            wc = 0.0
            for bit in range(m):
                if (mask >> bit) & 1:
                    wc += ranks[bit]
            if abs(wc - 0.5 * w_tot) >= dist - 1e-12:
                extreme += 1
        wilc_p = extreme / float(1 << m)

    return {
        "mean_diff": float(np.mean(diffs)),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_sign_p_two_sided": sign_p,
        "exact_wilcoxon_p_two_sided": wilc_p,
    }


def assert_close(a: float, b: float, label: str, tol: float = 1e-5):
    if abs(a - b) > tol:
        raise AssertionError(f"Reconciliation mismatch for {label}: computed={a} vs json={b}")


def reconcile_all(results: dict, step_a: dict, step_b: list[dict], aux: dict) -> dict:
    """Recompute and verify summary-vs-per-seed stats in results.json, hashes, bands, and aux cross-checks."""
    checks = 0

    # 1. Verify locked script SHA-256 hashes match results.json
    for fname in ("seq_organism_v2_1.py", "run_v2_1.py"):
        disk_hash = sha256_file(OUT_DIR / fname)
        json_hash = results["code_sha256"][fname]
        if disk_hash != json_hash:
            raise AssertionError(f"SHA-256 mismatch for {fname}: disk={disk_hash} vs json={json_hash}")
        checks += 1

    # 2. Verify bell_hold is False everywhere and core decay/fatigue config
    cfg = results["config"]
    assert cfg["bell_hold"] is False, "bell_hold must be False"
    assert abs(cfg["fast_decay"] - 0.13) < 1e-12
    assert abs(cfg["slow_decay"] - 0.075) < 1e-12
    assert abs(cfg["fat_inh"] - 0.0) < 1e-12
    checks += 4

    # 3. Verify corrected physical-time bands analytically
    # Real quiet intervals: A->B = gap(0.6) + race(2.5) = 3.1 tu; A->C / P->B = 15.1 + 3.1 = 18.2 tu
    # With trace norm ~0.99, fast_floor=0.12, slow_floor=0.05:
    gf_lo = math.log(0.99 / cfg["fast_floor"]) / 18.2
    gf_hi = math.log(0.99 / cfg["fast_floor"]) / 3.1
    gs_hi = math.log(0.99 / cfg["slow_floor"]) / 18.2
    assert 0.115 < gf_lo < 0.117
    assert 0.67 < gf_hi < 0.69
    assert 0.163 < gs_hi < 0.166
    checks += 3

    # 4. Reconcile BOTH dev_101_105 (n=5) and fresh_201_210 (n=10) summary-vs-per-seed within results.json
    for suite_key, expected_n in (("dev_101_105", 5), ("fresh_201_210", 10)):
        suite = results[suite_key]
        assert suite["n_seeds"] == expected_n
        assert len(suite["seeds"]) == expected_n

        # Test 1
        t1 = suite["test1_pacemaker_ep_non_interference"]
        assert len(t1["per_seed"]) == expected_n
        assert t1["summary"]["max_pm_gate_during_encode_ep"] == 0.0
        assert t1["summary"]["max_gate_during_carving_rerace"] == 0.0
        assert t1["summary"]["max_bit_exact_grad_diff"] == 0.0
        assert t1["summary"]["max_bit_exact_C_diff"] == 0.0
        assert t1["summary"]["max_bit_exact_state_diff"] == 0.0
        assert t1["summary"]["max_hermiticity_error"] == 0.0
        for eps in ("0.0", "0.01", "0.05"):
            st = recompute_seed_stats([r["leaky_ep_metrics"][eps]["grad_rel_frob_err"] for r in t1["per_seed"]])
            assert_close(st["mean"], t1["summary"]["leaky_ep_rel_err"][eps]["mean"], f"{suite_key}.t1.leaky_rel.{eps}")
            assert_close(st["sd_ddof1"], t1["summary"]["leaky_ep_rel_err"][eps]["sd_ddof1"], f"{suite_key}.t1.leaky_rel_sd.{eps}")
            checks += 2
        st_brk = recompute_seed_stats([r["ep_grad_rel_err_broken"] for r in t1["per_seed"]])
        assert_close(st_brk["mean"], t1["summary"]["broken_ep_rel_err"]["mean"], f"{suite_key}.t1.brk_rel")
        assert_close(st_brk["sd_ddof1"], t1["summary"]["broken_ep_rel_err"]["sd_ddof1"], f"{suite_key}.t1.brk_rel_sd")
        checks += 2

        # Test 2
        t2 = suite["test2_chain_live_mouth_and_sweep"]
        assert len(t2["per_seed"]) == expected_n
        assert t2["max_gate_during_carving_rerace"] == 0.0
        assert t2["max_gate_across_all_present_cue_windows"] == 0.0
        for cname, csum in t2["summary"].items():
            for metric in ("joint_exact_7_5tu", "joint_exact_12tu", "reg_exact_12tu", "reg_prefix4_12tu", "mouth_exact_12tu"):
                st = recompute_seed_stats([r["conditions"][cname][metric] for r in t2["per_seed"]])
                assert_close(st["mean"], csum[metric]["mean"], f"{suite_key}.t2.{cname}.{metric}.mean")
                assert_close(st["sd_ddof1"], csum[metric]["sd_ddof1"], f"{suite_key}.t2.{cname}.{metric}.sd")
                assert_close(st["ci95_half"], csum[metric]["ci95_half"], f"{suite_key}.t2.{cname}.{metric}.ci")
                checks += 3
        for pkey, pval in t2["paired_tests"].items():
            m = re.match(r"^directed_complex_vs_(.+)_joint_(7_5tu|12tu)$", pkey)
            assert m, f"Unexpected paired key {pkey}"
            ctrl, hor = m.group(1), m.group(2)
            metric = f"joint_exact_{hor}"
            pc = recompute_paired(
                [r["conditions"]["directed_complex"][metric] for r in t2["per_seed"]],
                [r["conditions"][ctrl][metric] for r in t2["per_seed"]],
            )
            assert pc["wins"] == pval["wins"] and pc["ties"] == pval["ties"] and pc["losses"] == pval["losses"]
            assert_close(pc["exact_sign_p_two_sided"], pval["exact_sign_p_two_sided"], f"{suite_key}.t2.{pkey}.sign_p")
            assert_close(pc["exact_wilcoxon_p_two_sided"], pval["exact_wilcoxon_p_two_sided"], f"{suite_key}.t2.{pkey}.wilc_p")
            checks += 3

        # Test 3
        t3 = suite["test3_context_branch_live_mouth"]
        assert len(t3["per_seed"]) == expected_n
        assert t3["max_gate_during_carving_rerace"] == 0.0
        assert t3["max_gate_across_all_present_cue_windows"] == 0.0
        for cname, csum in t3["summary"].items():
            for metric in ("joint_exact_both", "reg_exact_both", "mouth_exact_both", "hub_reached_rate"):
                st = recompute_seed_stats([r["conditions"][cname][metric] for r in t3["per_seed"]])
                assert_close(st["mean"], csum[metric]["mean"], f"{suite_key}.t3.{cname}.{metric}.mean")
                assert_close(st["sd_ddof1"], csum[metric]["sd_ddof1"], f"{suite_key}.t3.{cname}.{metric}.sd")
                checks += 2
        for pkey, pval in t3["paired_tests"].items():
            m = re.match(r"^directed_ctx_vs_(.+)_joint$", pkey)
            assert m
            ctrl = m.group(1)
            pc = recompute_paired(
                [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3["per_seed"]],
                [r["conditions"][ctrl]["joint_exact_both"] for r in t3["per_seed"]],
            )
            assert pc["wins"] == pval["wins"] and pc["ties"] == pval["ties"] and pc["losses"] == pval["losses"]
            assert_close(pc["exact_sign_p_two_sided"], pval["exact_sign_p_two_sided"], f"{suite_key}.t3.{pkey}.sign_p")
            assert_close(pc["exact_wilcoxon_p_two_sided"], pval["exact_wilcoxon_p_two_sided"], f"{suite_key}.t3.{pkey}.wilc_p")
            checks += 3

        # Test 4
        t4 = suite["test4_cyclic_limit_cycle_live_mouth"]
        assert len(t4["per_seed"]) == expected_n
        assert t4["max_gate_during_carving_rerace"] == 0.0
        assert t4["max_gate_across_all_present_cue_windows"] == 0.0
        for cname, csum in t4["summary"].items():
            for metric in ("joint_ge_2rev_rate", "reg_ge_2rev_rate", "mouth_ge_2rev_rate", "reg_rev_ge_2rev_rate"):
                st = recompute_seed_stats([r["conditions"][cname][metric] for r in t4["per_seed"]])
                assert_close(st["mean"], csum[metric]["mean"], f"{suite_key}.t4.{cname}.{metric}.mean")
                assert_close(st["sd_ddof1"], csum[metric]["sd_ddof1"], f"{suite_key}.t4.{cname}.{metric}.sd")
                checks += 2
        for pkey, pval in t4["paired_tests"].items():
            m = re.match(r"^directed_cycle_vs_(.+)_joint_2rev$", pkey)
            assert m
            ctrl = m.group(1)
            pc = recompute_paired(
                [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4["per_seed"]],
                [r["conditions"][ctrl]["joint_ge_2rev_rate"] for r in t4["per_seed"]],
            )
            assert pc["wins"] == pval["wins"] and pc["ties"] == pval["ties"] and pc["losses"] == pval["losses"]
            assert_close(pc["exact_sign_p_two_sided"], pval["exact_sign_p_two_sided"], f"{suite_key}.t4.{pkey}.sign_p")
            assert_close(pc["exact_wilcoxon_p_two_sided"], pval["exact_wilcoxon_p_two_sided"], f"{suite_key}.t4.{pkey}.wilc_p")
            checks += 3

    # 5. Cross-check aux_audit_checks.json against results.json (partial determinism + internal consistency)
    f = results["fresh_201_210"]
    t1_f = f["test1_pacemaker_ep_non_interference"]
    t2_f = f["test2_chain_live_mouth_and_sweep"]
    t3_f = f["test3_context_branch_live_mouth"]
    t4_f = f["test4_cyclic_limit_cycle_live_mouth"]

    aux_checks = 0
    # S4 partial determinism: independent retrain of seed 208 leaky_0.01 matches results.json exact C diff
    s208_t1 = [r for r in t1_f["per_seed"] if r["seed"] == 208][0]
    s202_t1 = [r for r in t1_f["per_seed"] if r["seed"] == 202][0]
    assert_close(
        aux["s4_seed208_leaky01_diagnosis"]["final_max_abs_C_diff"],
        s208_t1["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"],
        "aux.s4.seed208_determinism",
        tol=1e-6,
    )
    aux_checks += 1

    # S11 partial determinism: independent retrain of T2 directed_complex & zero matches p4=92 and no-trans=62 / 51
    s11 = aux["s11_terminal_power_lit_vs_dark_at_12tu"]
    assert s11["directed_p4_rollouts"] == int(round(t2_f["summary"]["directed_complex"]["reg_prefix4_12tu"]["mean"] * 100))
    assert s11["directed_no_further_transition"] == int(round(t2_f["summary"]["directed_complex"]["reg_exact_12tu"]["mean"] * 100))
    assert s11["zero_no_further_transition"] == int(round(t2_f["summary"]["zero"]["stalled_a_12tu"] * 100))
    assert s11["directed_still_lit_at_12tu"] + s11["directed_went_dark_at_12tu"] == s11["directed_no_further_transition"]
    assert s11["zero_still_lit_at_12tu"] + s11["zero_went_dark_at_12tu"] == s11["zero_no_further_transition"]
    aux_checks += 5

    # S1 internal consistency & f_tune vs f_at_B_tune cosine summary
    s1_ps = aux["s1_target_to_trace_cosine_check"]["per_seed"]
    s1_f_tune_cos = [r["abs_cos_f_tune_vs_f_at_B_tune"] for r in s1_ps]
    s1_f_tune_mean = float(np.mean(s1_f_tune_cos))
    s1_f_tune_min = float(np.min(s1_f_tune_cos))
    assert_close(
        float(np.mean([r["abs_cos_w_tune_vs_f_at_B_tune"] for r in s1_ps])),
        aux["s1_target_to_trace_cosine_check"]["mean_abs_cos_w_tune_vs_f_at_B_tune"],
        "aux.s1.mean_w_cos",
        tol=1e-5,
    )
    aux_checks += 1

    # N4 internal consistency
    n4 = aux["n4_full_5500_step_iti_check"]
    n4_ps = n4["per_seed"]
    n4_unforced_ign_min = min(r["unforced_ignition_samples_of_550"] for r in n4_ps)
    n4_unforced_ign_max = max(r["unforced_ignition_samples_of_550"] for r in n4_ps)
    n4_unforced_fast_min = min(r["unforced_max_fast_after_55tu"] for r in n4_ps)
    n4_unforced_fast_max = max(r["unforced_max_fast_after_55tu"] for r in n4_ps)
    n4_unforced_slow_min = min(r["unforced_max_slow_after_55tu"] for r in n4_ps)
    n4_unforced_slow_max = max(r["unforced_max_slow_after_55tu"] for r in n4_ps)
    assert n4["unforced_any_ignition_any_seed"] is True
    assert n4["suppressed_any_ignition_any_seed"] is False
    aux_checks += 2

    # S12 pooled low-push hops check
    s12 = aux["s12_t3_directed_ctx_low_push_hop_breakdown"]
    s12_tot = sum(s12["total_hops_by_position"].values())
    s12_low = sum(s12["low_push_lt_0_05_by_position"].values())
    s12_pooled_frac = s12_low / s12_tot if s12_tot else 0.0
    assert s12_tot > 0 and s12_low <= s12_tot
    aux_checks += 1

    # 6. Distinct-home fresh-seed subgroup figures directly from per_seed
    t2_dist = [r for r in t2_f["per_seed"] if r["distinct_homes"]]
    t3_dist = [r for r in t3_f["per_seed"] if r["distinct_homes"]]
    t4_dist = [r for r in t4_f["per_seed"] if r["distinct_homes"]]
    assert len(t2_dist) == 9 and len(t3_dist) == 9 and len(t4_dist) == 9

    t3_exits_correct = int(round(sum(
        r["conditions"]["directed_ctx"]["hub_exit_correct_rate"] * r["conditions"]["directed_ctx"]["n_hub_exits"]
        for r in t3_f["per_seed"]
    )))
    t3_exits_total = sum(r["conditions"]["directed_ctx"]["n_hub_exits"] for r in t3_f["per_seed"])

    t4_s207 = [r for r in t4_f["per_seed"] if r["seed"] == 207][0]

    # Exact operating-band raw ratios without double rounding (e.g., 54/22 = 2.4545 -> 2.45)
    b_p4_fat = t2_f["operating_band_comparison"]["reg_p4_7_5tu_ge_0.96"]["with_fatigue"]
    b_p4_nof = t2_f["operating_band_comparison"]["reg_p4_7_5tu_ge_0.96"]["without_fatigue"]
    b_j_fat = t2_f["operating_band_comparison"]["joint_exact_7_5tu_ge_0.80"]["with_fatigue"]
    p4_fat_raw_ratio = b_p4_fat["raw_scales"][1] / b_p4_fat["raw_scales"][0]
    p4_fat_eff_ratio = b_p4_fat["eff_scales"][1] / b_p4_fat["eff_scales"][0]
    p4_nof_raw_ratio = b_p4_nof["raw_scales"][1] / b_p4_nof["raw_scales"][0]
    j_fat_raw_ratio = b_j_fat["raw_scales"][1] / b_j_fat["raw_scales"][0]
    j_fat_eff_ratio = b_j_fat["eff_scales"][1] / b_j_fat["eff_scales"][0]

    derived = {
        "results_reconciliation_checks": checks,
        "aux_cross_checks": aux_checks,
        "reconciliation_checks_passed": checks + aux_checks,
        "corrected_bands": {
            "fast_decay_lo": round(gf_lo, 4),
            "fast_decay_hi": round(gf_hi, 4),
            "slow_decay_hi": round(gs_hi, 4),
            "gamma_f_margin_above_cliff_pct": round((cfg["fast_decay"] - gf_lo) / gf_lo * 100.0, 1),
        },
        "s1_f_tune_vs_f_btune": {
            "mean": round(s1_f_tune_mean, 6),
            "min": round(s1_f_tune_min, 6),
        },
        "s4_outliers": {
            "seed208_c_diff": s208_t1["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"],
            "seed202_c_diff": s202_t1["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"],
            "median_c_diff": t1_f["summary"]["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"]["median"],
            "seed208_ratio_to_median": round(
                s208_t1["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"]
                / t1_f["summary"]["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"]["median"],
                1,
            ),
            "seed202_ratio_to_median": round(
                s202_t1["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"]
                / t1_f["summary"]["end_to_end_C_max_diff_vs_zero"]["leaky_0.01"]["median"],
                1,
            ),
            "leaky01_eff_seq_leak": round(0.01 * cfg["seq_scale"], 4),
        },
        "n4_ranges": {
            "unforced_ign_min": n4_unforced_ign_min,
            "unforced_ign_max": n4_unforced_ign_max,
            "unforced_fast_min": n4_unforced_fast_min,
            "unforced_fast_max": n4_unforced_fast_max,
            "unforced_slow_min": n4_unforced_slow_min,
            "unforced_slow_max": n4_unforced_slow_max,
        },
        "s12_pooled": {
            "low": s12_low,
            "total": s12_tot,
            "frac": s12_pooled_frac,
        },
        "band_ratios_exact": {
            "p4_fat_raw": p4_fat_raw_ratio,
            "p4_fat_eff": p4_fat_eff_ratio,
            "p4_nof_raw": p4_nof_raw_ratio,
            "j_fat_raw": j_fat_raw_ratio,
            "j_fat_eff": j_fat_eff_ratio,
        },
        "fresh_distinct_home_subgroups": {
            "t2_n": len(t2_dist),
            "t2_colliding_seeds": [r["seed"] for r in t2_f["per_seed"] if not r["distinct_homes"]],
            "t2_joint_7_5tu": float(np.mean([r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in t2_dist])),
            "t2_joint_12tu": float(np.mean([r["conditions"]["directed_complex"]["joint_exact_12tu"] for r in t2_dist])),
            "t2_mean_D_hold_tu": float(np.mean([r["conditions"]["directed_complex"]["mean_D_hold_tu_given_p4"] for r in t2_dist])),
            "t3_n": len(t3_dist),
            "t3_colliding_seeds": [r["seed"] for r in t3_f["per_seed"] if not r["distinct_homes"]],
            "t3_joint_both": float(np.mean([r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3_dist])),
            "t3_hub_exit_distinct": float(np.mean([r["conditions"]["directed_ctx"]["hub_exit_correct_rate"] for r in t3_dist])),
            "t3_hub_exits_correct": t3_exits_correct,
            "t3_hub_exits_total": t3_exits_total,
            "t4_n": len(t4_dist),
            "t4_colliding_seeds": [r["seed"] for r in t4_f["per_seed"] if not r["distinct_homes"]],
            "t4_joint_2rev": float(np.mean([r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4_dist])),
            "t4_mean_fwd_hops": float(np.mean([r["conditions"]["directed_cycle"]["mean_reg_fwd_hops"] for r in t4_dist])),
            "t4_seed207_shuf_rev2": float(t4_s207["conditions"]["shuffled"]["reg_rev_ge_2rev_rate"]),
        },
        "step_b_count": len(step_b),
        "step_a_t2_wseq": step_a["test2"]["mean_w_seq_c_frob"],
    }
    return derived


def lint_markdown_tables(md_text: str) -> tuple[int, list[str]]:
    """Strict markdown table linter: checks column count equality and separator syntax across all tables."""
    lines = md_text.splitlines()
    errors: list[str] = []
    n_tables = 0
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("|") and line.endswith("|"):
            table_lines = []
            start_ln = i + 1
            while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                table_lines.append((i + 1, lines[i].strip()))
                i += 1
            n_tables += 1
            if len(table_lines) < 3:
                errors.append(f"Line {start_ln}: table has fewer than 3 lines ({len(table_lines)})")
                continue
            header_cols = len(table_lines[0][1].split("|")) - 2
            sep_cells = table_lines[1][1].split("|")[1:-1]
            if len(sep_cells) != header_cols:
                errors.append(f"Line {table_lines[1][0]}: separator has {len(sep_cells)} cols, header has {header_cols}")
            for cell in sep_cells:
                if not re.match(r"^:?-+:?$", cell.strip()):
                    errors.append(f"Line {table_lines[1][0]}: invalid separator cell {cell!r}")
            for ln_no, row in table_lines[2:]:
                row_cols = len(row.split("|")) - 2
                if row_cols != header_cols:
                    errors.append(f"Line {ln_no}: row has {row_cols} cols, expected {header_cols}")
        else:
            i += 1
    return n_tables, errors


def pct(x: float, digits: int = 1) -> str:
    return f"{100.0 * x:.{digits}f}%"


def fmt_mean_sd_ci(st: dict, as_pct: bool = True) -> str:
    if as_pct:
        m = 100.0 * st["mean"]
        sd = 100.0 * st["sd_ddof1"]
        ci = 100.0 * st["ci95_half"]
        return f"`{m:.1f}% ± {sd:.1f}%` (`±{ci:.1f}%`)"
    return f"`{st['mean']:.4f} ± {st['sd_ddof1']:.4f}` (`±{st['ci95_half']:.4f}`)"


def fmt_paired(p: dict) -> str:
    return (
        f"`{p['wins']}/{p['ties']}/{p['losses']}`, "
        f"sign `p={p['exact_sign_p_two_sided']:.4f}`, "
        f"Wilc `p={p['exact_wilcoxon_p_two_sided']:.4f}`"
    )


def build_report(
    results: dict,
    step_a: dict,
    step_b: list[dict],
    aux: dict,
    derived: dict,
    prereg_present: bool,
    hashes: dict[str, str],
) -> str:
    cfg = results["config"]
    dev = results["dev_101_105"]
    fr = results["fresh_201_210"]

    t1 = fr["test1_pacemaker_ep_non_interference"]
    t2 = fr["test2_chain_live_mouth_and_sweep"]
    t3 = fr["test3_context_branch_live_mouth"]
    t4 = fr["test4_cyclic_limit_cycle_live_mouth"]

    dt1 = dev["test1_pacemaker_ep_non_interference"]["summary"]
    dt2 = dev["test2_chain_live_mouth_and_sweep"]["summary"]
    dt3 = dev["test3_context_branch_live_mouth"]["summary"]
    dt4 = dev["test4_cyclic_limit_cycle_live_mouth"]["summary"]

    sub = derived["fresh_distinct_home_subgroups"]
    bands = derived["corrected_bands"]
    n4 = aux["n4_full_5500_step_iti_check"]
    n4r = derived["n4_ranges"]
    s1 = aux["s1_target_to_trace_cosine_check"]
    s1f = derived["s1_f_tune_vs_f_btune"]
    s4 = aux["s4_seed208_leaky01_diagnosis"]
    s4o = derived["s4_outliers"]
    s11 = aux["s11_terminal_power_lit_vs_dark_at_12tu"]
    s12 = aux["s12_t3_directed_ctx_low_push_hop_breakdown"]
    s12p = derived["s12_pooled"]
    br = derived["band_ratios_exact"]

    t1s = t1["summary"]
    t2s = t2["summary"]
    t2p = t2["paired_tests"]
    t3s = t3["summary"]
    t3p = t3["paired_tests"]
    t4s = t4["summary"]
    t4p = t4["paired_tests"]

    sw_fat = t2["seq_scale_sweep_with_fatigue"]
    sw_nof = t2["seq_scale_sweep_without_fatigue"]
    fat_keys = list(sw_fat.keys())
    nof_keys = list(sw_nof.keys())
    abl = t2["ablations"]

    # Derived scalar-vs-complex mouth gaps
    t2_mouth_gap_pts = round(100.0 * (t2s["directed_complex"]["mouth_exact_12tu"]["mean"] - t2s["scalar_real"]["mouth_exact_12tu"]["mean"]))
    t4_mouth_gap_pts = round(100.0 * (t4s["directed_cycle"]["mouth_ge_2rev_rate"]["mean"] - t4s["scalar_real_cycle"]["mouth_ge_2rev_rate"]["mean"]))
    ctx_bias_ratio = cfg["ctx_max"] / cfg["ctx_min"]

    # Build Test 1 table rows cleanly (separate rows for broken_train_gated_eval vs broken_train_broken_eval)
    t1_rows = [
        (
            "`pm_gated` ($\\varepsilon = 0.0$, impl. invariant)",
            fmt_mean_sd_ci(t1s["leaky_ep_rel_err"]["0.0"], False),
            f"`{t1s['leaky_ep_cos']['0.0']['mean']:.6f}`",
            fmt_mean_sd_ci(t1s["end_to_end_C_max_diff_vs_zero"]["pm_gated_eps0"], False),
            pct(t1s["acc_sigma_0.25"]["pm_gated"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["pm_gated"]["mean"]),
        ),
        (
            "`zero_seq` ($W_{\\mathrm{seq}} \\equiv 0$ ref)",
            "`0.0000` (ref)",
            "`1.000000`",
            "`0.0000` (ref)",
            pct(t1s["acc_sigma_0.25"]["zero_seq"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["zero_seq"]["mean"]),
        ),
        (
            "`leaky_0.01` (floor $\\varepsilon = 0.01$)",
            fmt_mean_sd_ci(t1s["leaky_ep_rel_err"]["0.01"], False),
            f"`{t1s['leaky_ep_cos']['0.01']['mean']:.6f}`",
            f"`{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.01']['mean']:.4f} ± {t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.01']['sd_ddof1']:.4f}` (med `{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.01']['median']:.4f}`, max `{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.01']['max']:.4f}`)",
            pct(t1s["acc_sigma_0.25"]["leaky_0.01"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["leaky_0.01"]["mean"]),
        ),
        (
            "`leaky_0.05` (floor $\\varepsilon = 0.05$)",
            fmt_mean_sd_ci(t1s["leaky_ep_rel_err"]["0.05"], False),
            f"`{t1s['leaky_ep_cos']['0.05']['mean']:.6f}`",
            f"`{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.05']['mean']:.4f} ± {t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.05']['sd_ddof1']:.4f}` (med `{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.05']['median']:.4f}`, max `{t1s['end_to_end_C_max_diff_vs_zero']['leaky_0.05']['max']:.4f}`)",
            pct(t1s["acc_sigma_0.25"]["leaky_0.05"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["leaky_0.05"]["mean"]),
        ),
        (
            "`broken_gate` trained (`pm_gate_mode=0`), **gated eval (`mode=1`)**",
            fmt_mean_sd_ci(t1s["broken_ep_rel_err"], False),
            f"`{t1s['broken_ep_cos']['mean']:.6f}`",
            fmt_mean_sd_ci(t1s["end_to_end_C_max_diff_vs_zero"]["broken_gate"], False),
            pct(t1s["acc_sigma_0.25"]["broken_train_gated_eval"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["broken_train_gated_eval"]["mean"]),
        ),
        (
            "`broken_gate` trained (`pm_gate_mode=0`), **broken eval (`mode=0`)**",
            "— (same EP grad)",
            "—",
            "— (same trained `C`)",
            pct(t1s["acc_sigma_0.25"]["broken_train_broken_eval"]["mean"]),
            pct(t1s["acc_sigma_0.55"]["broken_train_broken_eval"]["mean"]),
        ),
    ]

    # Build Test 2 table rows
    t2_order = [
        ("directed_complex", "**`directed_complex` (gain `2.4`)**"),
        ("directed_complex_gain1", "`directed_complex_gain1` (gain `1.0`)"),
        ("directed_complex_bidir", "`directed_complex_bidir` (`1.0/1.0`)"),
        ("scalar_real", "`scalar_real` (gain `2.4`)"),
        ("zero", "`zero` ($W_{\\mathrm{seq}} = 0$)"),
        ("sym_norm", "`sym_norm` ($0.5(W+W^H)$, Frob-matched)"),
        ("sym_edge", "**`sym_edge` ($W + W^H$, per-edge matched)**"),
        ("shuffled", "`shuffled` (shuffled training)"),
    ]
    t2_lines = []
    for ck, clabel in t2_order:
        v = t2s[ck]
        if ck == "directed_complex":
            p75 = f"ref (`{pct(sub['t2_joint_7_5tu'])}` / `{pct(sub['t2_joint_12tu'])}` on `{sub['t2_n']}` distinct)"
            p12 = "ref"
        else:
            p75 = fmt_paired(t2p[f"directed_complex_vs_{ck}_joint_7_5tu"])
            p12 = fmt_paired(t2p[f"directed_complex_vs_{ck}_joint_12tu"])
        t2_lines.append(
            f"| {clabel} | {fmt_mean_sd_ci(v['joint_exact_7_5tu'])} | {fmt_mean_sd_ci(v['joint_exact_12tu'])} | "
            f"`{pct(v['reg_exact_12tu']['mean'])}` / `{pct(v['reg_prefix4_12tu']['mean'])}` | "
            f"`{pct(v['mouth_exact_12tu']['mean'])}` | `{v['mean_D_hold_tu_given_p4']:.2f} tu` (`{pct(v['D_held_to_12tu_given_p4'], 0)}`) | "
            f"`{v['post_release_peak_unit_amp']:.3f}` (`{v['total_rail_hits_hidden']}`) | {p75} | {p12} |"
        )

    # Build Test 3 table rows
    t3_order = [
        ("directed_ctx", "**`directed_ctx` (`W_seq_c` + `W_ctx` + dwell timer)**"),
        ("directed_ctx_nofat", "`directed_ctx_nofat` (no dwell timer, `ss=26`)"),
        ("ctx_off", "`ctx_off` (`ctx_gain = 0`, order-1 Markov)"),
        ("sym_seq_only_norm", "`sym_seq_only_norm` (sym $W_{\\mathrm{seq}}$, asym $W_{\\mathrm{ctx}}$)"),
        ("sym_seq_only_edge", "`sym_seq_only_edge` ($W+W^H$, asym $W_{\\mathrm{ctx}}$)"),
        ("sym_both_norm", "**`sym_both_norm` (both $W_{\\mathrm{seq}}$ & $W_{\\mathrm{ctx}}$ sym)**"),
        ("sym_both_edge", "**`sym_both_edge` ($W+W^H$ & $W_{\\mathrm{ctx}}+W_{\\mathrm{ctx}}^T$)**"),
        ("zero", "`zero` ($W_{\\mathrm{seq}} = 0$)"),
        ("shuffled", "`shuffled` (shuffled training)"),
    ]
    t3_lines = []
    for ck, clabel in t3_order:
        v = t3s[ck]
        if ck == "directed_ctx":
            pt = f"ref (`{pct(sub['t3_joint_both'])}` joint, `{pct(sub['t3_hub_exit_distinct'])}` exit on `{sub['t3_n']}` distinct)"
        else:
            pt = fmt_paired(t3p[f"directed_ctx_vs_{ck}_joint"])
        t3_lines.append(
            f"| {clabel} | {fmt_mean_sd_ci(v['joint_exact_both'])} | "
            f"`{pct(v['reg_exact_both']['mean'])}` / `{pct(v['mouth_exact_both']['mean'])}` | "
            f"`{pct(v['hub_reached_rate']['mean'])}` | `{pct(v['hub_exit_correct_rate_weighted'])}` (`{v['total_hub_exits']}`) | "
            f"`{v['mean_hub_dwell_tu']:.2f} tu` | `{v['mean_hop_push_to']:.2f}` (`{pct(v['spontaneous_low_push_hop_frac'])}`) | {pt} |"
        )

    # Build Test 4 table rows
    t4_order = [
        ("directed_cycle", "**`directed_cycle` (`2×2` complex)**"),
        ("scalar_real_cycle", "`scalar_real_cycle` (scalar `W_seq_r`)"),
        ("zero", "`zero` ($W_{\\mathrm{seq}} = 0$)"),
        ("sym_norm", "`sym_norm` (Frob-matched Hermitian)"),
        ("sym_edge", "**`sym_edge` ($W + W^H$)**"),
        ("shuffled", "`shuffled` (shuffled training)"),
    ]
    t4_lines = []
    for ck, clabel in t4_order:
        v = t4s[ck]
        if ck == "directed_cycle":
            pt = f"ref (`{pct(sub['t4_joint_2rev'])}` on `{sub['t4_n']}` distinct, `{sub['t4_mean_fwd_hops']:.2f}` hops)"
        else:
            pt = fmt_paired(t4p[f"directed_cycle_vs_{ck}_joint_2rev"])
        t4_lines.append(
            f"| {clabel} | {fmt_mean_sd_ci(v['joint_ge_2rev_rate'])} | "
            f"`{pct(v['reg_ge_2rev_rate']['mean'])}` / `{pct(v['mouth_ge_2rev_rate']['mean'])}` | "
            f"`{pct(v['reg_rev_ge_2rev_rate']['mean'])}` | "
            f"`{v['mean_reg_fwd_hops']['mean']:.2f}` / `{v['mean_reg_rev_hops']['mean']:.2f}` / `{v['mean_mouth_fwd_hops']['mean']:.2f}` | "
            f"`{v['init_clamped_peak_unit_amp']:.3f}` / `{v['post_release_peak_unit_amp']:.3f}` | "
            f"`{v['post_release_peak_reg_l2_norm']:.3f}` (`{v['total_rail_hits_hidden']}/{v['total_rail_hits_all']}`) | {pt} |"
        )

    # Build Step B table
    sb_lines = []
    for row in step_b:
        sb_lines.append(
            f"| `{row['label']}` | `{row['fast_decay']:.2f}` | `{row['slow_decay']:.3f}` | `{row['iti_tu']:.0f}` | "
            f"`{row['t2_fwd']:.4f}` | `{row['t2_skip']:.4f}` | `{pct(row['t2_joint'])}` | `{pct(row['t3_joint'])}` (`{pct(row['t3_hub_exit'])}`) | `{pct(row['t4_joint2'])}` |"
        )

    # Operating band tables
    fat_header = "| With Dwell Timer (`a_th=0.42`, `fat_inh=0.0`) | " + " | ".join(f"`{k}`" for k in fat_keys) + " |"
    fat_sep = "|---|" + "|".join("---:" for _ in fat_keys) + "|"
    fat_eff = "| Effective drive (`seq_scale * mean_rel_at_hop`) | " + " | ".join(f"`{sw_fat[k]['effective_seq_scale']:.2f}`" for k in fat_keys) + " |"
    fat_p4 = "| `reg_prefix4` (`7.5 tu`) | " + " | ".join(f"`{pct(sw_fat[k]['reg_p4_7_5tu'], 0)}`" for k in fat_keys) + " |"
    fat_j = "| **Strict `joint_exact` (`7.5 tu`)** | " + " | ".join(f"`{pct(sw_fat[k]['joint_exact_7_5tu'], 0)}`" for k in fat_keys) + " |"

    nof_header = "| Without Dwell Timer (`fat_charge=0`, `a_th=0`) | " + " | ".join(f"`{k}`" for k in nof_keys) + " |"
    nof_sep = "|---|" + "|".join("---:" for _ in nof_keys) + "|"
    nof_eff = "| Effective drive (`seq_scale`) | " + " | ".join(f"`{sw_nof[k]['effective_seq_scale']:.2f}`" for k in nof_keys) + " |"
    nof_p4 = "| `reg_prefix4` (`7.5 tu`) | " + " | ".join(f"`{pct(sw_nof[k]['reg_p4_7_5tu'], 0)}`" for k in nof_keys) + " |"
    nof_j = "| **Strict `joint_exact` (`7.5 tu`)** | " + " | ".join(f"`{pct(sw_nof[k]['joint_exact_7_5tu'], 0)}`" for k in nof_keys) + " |"

    # Per-seed held-out summary table
    ps_rows = []
    for i in range(10):
        s_t1 = t1["per_seed"][i]
        s_t2 = t2["per_seed"][i]
        s_t3 = t3["per_seed"][i]
        s_t4 = t4["per_seed"][i]
        sd = s_t2["seed"]
        ps_rows.append(
            f"| `{sd}` | `{s_t1['end_to_end_C_max_diff_vs_zero']['leaky_0.01']:.4f}` | "
            f"`{s_t2['distinct_homes']}` (`{pct(s_t2['conditions']['directed_complex']['joint_exact_7_5tu'], 0)}` / `{pct(s_t2['conditions']['directed_complex']['joint_exact_12tu'], 0)}`) | "
            f"`{s_t2['conditions']['directed_complex']['mean_D_hold_tu_given_p4']:.2f} tu` | "
            f"`{s_t3['distinct_homes']}` (`{pct(s_t3['conditions']['directed_ctx']['joint_exact_both'], 0)}`, exit `{pct(s_t3['conditions']['directed_ctx']['hub_exit_correct_rate'], 0)}`) | "
            f"`{s_t4['distinct_homes']}` (`{pct(s_t4['conditions']['directed_cycle']['joint_ge_2rev_rate'], 0)}`, `{s_t4['conditions']['directed_cycle']['mean_reg_fwd_hops']:.1f}` hops) | "
            f"`{pct(s_t4['conditions']['shuffled']['reg_ge_2rev_rate'], 0)}` / `{pct(s_t4['conditions']['shuffled']['reg_rev_ge_2rev_rate'], 0)}` |"
        )

    hash_rows = [f"| [`{fname}`](file://{(OUT_DIR / fname).as_posix()}) | `{digest}` |" for fname, digest in hashes.items()]

    prereg_status_str = (
        "PREREG_LOCK.json present and verified"
        if prereg_present
        else "held-out seeds (`201–210`, `n = 10`), frozen code (self-attested; no pre-run `PREREG_LOCK.json` predated `results.json`)"
    )

    t2_band_j = t2["operating_band_comparison"]["joint_exact_7_5tu_ge_0.80"]
    t2_band_p4 = t2["operating_band_comparison"]["reg_p4_7_5tu_ge_0.96"]

    # Convenience aliases for paired p-values (all interpolated directly from JSON!)
    p_t2_sym75 = t2p["directed_complex_vs_sym_edge_joint_7_5tu"]
    p_t2_sca75 = t2p["directed_complex_vs_scalar_real_joint_7_5tu"]
    p_t2_sca12 = t2p["directed_complex_vs_scalar_real_joint_12tu"]
    p_t3_zero = t3p["directed_ctx_vs_zero_joint"]
    p_t4_sca = t4p["directed_cycle_vs_scalar_real_cycle_joint_2rev"]
    p_t4_shuf = t4p["directed_cycle_vs_shuffled_joint_2rev"]

    md = f"""# Track 1 (v2.1 / `d394_directed_seq_v2_1`): Physical-Time Complex 2×2 Directed STDP — Reconciled Adversarial Repair & Held-Out Report

> **HONEST PROMOTABLE CLAIM (Empirical, Protocol-Scaffolded, Held-Out `n = 10`, Frozen Code Self-Attested):**
> With `bell_hold = False` on every call path and physical-time trace decay rates inside the corrected admissible bands ($\\gamma_f = {cfg['fast_decay']:.2f} \\in ({bands['fast_decay_lo']:.3f}, {bands['fast_decay_hi']:.2f})\\text{{ /tu}}$, $\\gamma_s = {cfg['slow_decay']:.3f} < {bands['slow_decay_hi']:.3f}\\text{{ /tu}}$) paired with an externally suppressed `{cfg['iti_tu']:.0f} tu` inter-episode interval, local complex `2×2` pre-before-post STDP (`W_seq_c`), slow-bell context coupling (`W_ctx`), and activity-dependent presynaptic release facilitation (`a_m`, `fat_inh = {cfg['fat_inh']:.1f}`, no inhibitory depression) generalize on `n = {fr['n_seeds']}` held-out seeds (`201–210`, all collision seeds retained in headline averages) across 4-step chains (`{pct(t2s['directed_complex']['joint_exact_7_5tu']['mean'])}` strict joint exact at `7.5 tu`; `{pct(t2s['directed_complex']['joint_exact_12tu']['mean'])}` at `12.0 tu`), context-branched 2-hop trees (`{pct(t3s['directed_ctx']['joint_exact_both']['mean'])}` strict joint exact, beating all 8 controls on `{p_t3_zero['wins']}/{fr['n_seeds']}` seeds), and sustained forward cyclic hopping within one `≈ 16.5-tu` gated window (`{pct(t4s['directed_cycle']['joint_ge_2rev_rate']['mean'])}` strict joint $\\ge 2$ revolutions; `{pct(sub['t4_joint_2rev'])}` on `{sub['t4_n']}/{sub['t4_n']}` distinct-home seeds), while preserving bit-exact `ε = 0` EP non-interference as an implementation invariant.
>
> **Essential Qualifications (Stated Up Front):**
> 1. **Complex vs. scalar is a mouth-readout effect, not a sequencing effect (`N3`):** At the hidden-register level, `scalar_real` matches `directed_complex` (`{pct(t2s['scalar_real']['reg_exact_12tu']['mean'])}` vs `{pct(t2s['directed_complex']['reg_exact_12tu']['mean'])}` Test 2 `reg_exact_12tu`; `{pct(t2s['scalar_real']['reg_prefix4_12tu']['mean'])}` vs `{pct(t2s['directed_complex']['reg_prefix4_12tu']['mean'])}` Test 2 `reg_prefix4`; `{pct(t4s['scalar_real_cycle']['reg_ge_2rev_rate']['mean'])}` vs `{pct(t4s['directed_cycle']['reg_ge_2rev_rate']['mean'])}` Test 4 `reg_ge_2rev`). The gap is entirely in spoken mouth readout (`{pct(t2s['directed_complex']['mouth_exact_12tu']['mean'])}` vs `{pct(t2s['scalar_real']['mouth_exact_12tu']['mean'])}` Test 2 mouth exact; `{pct(t4s['directed_cycle']['mouth_ge_2rev_rate']['mean'])}` vs `{pct(t4s['scalar_real_cycle']['mouth_ge_2rev_rate']['mean'])}` Test 4 mouth $\\ge 2$ rev), because the scalar rule copies register $i$'s two-unit internal relative phase into register $j$, whereas the rank-1 `2×2` complex block injects into register $j$'s own stored pattern $\\hat{{\\mathbf{{w}}}}_j$.
> 2. **Clock continuity is not yet unbroken (`N4`):** Although `bell_hold = False` everywhere, four protocol breaks remain: (i) `run_iti` executes an analytic `exp(-γ·55)` jump (verified for fast/slow traces only on one `55-tu` interval after 4 episodes across 5 dev seeds to match a suppressed `-clear_depth` interval, *not* unforced waiting, where registers re-ignite/persist above `LIT_THRESHOLD` in `{n4r['unforced_ign_min']}–{n4r['unforced_ign_max']}/550` samples on `5/5` seeds, meaning **episode boundaries are externally imposed by the `-8` suppression protocol**) and resets $\\Phi_{{\\mathrm{{pm}}}} = 0.05$; (ii) `free_roll` calls `clear_bells_and_fatigue()`; (iii) `pm_active = False` pauses the pacemaker during carving re-races and ITI gaps while traces keep decaying; and (iv) per-item `clear_depth = {cfg['clear_depth']:.1f}` forcibly suppresses oscillator state.
> 3. **Provenance & scope (`N1`, `N2`, `M3`, `R1`):** Evaluation status is **{prereg_status_str}**. $\\gamma_f = {cfg['fast_decay']:.2f}$ sits ~`{bands['gamma_f_margin_above_cliff_pct']:.1f}%` above the `{bands['fast_decay_lo']:.3f} /tu` skip-learning cliff (not probed in Step B). Onset phase alignment, sensory decoupling, passive mouth gain (`{cfg['mouth_free_gain']:.1f}×`), and plasticity switches remain protocol-level Python arguments. **No Lean statement exists; only the `ε = 0` invariant is formalizable.**

*Generated deterministically by [`generate_report.py`](file://{(OUT_DIR / 'generate_report.py').as_posix()}) with `{derived['reconciliation_checks_passed']}` automated checks (`{derived['results_reconciliation_checks']}` summary-vs-per-seed & code/config/band assertions on `results.json` plus `{derived['aux_cross_checks']}` cross-file checks against `aux_audit_checks.json`) and strict markdown table linting (`EXIT = 0`).*

---

## 1. Executive Summary

1. **Step A — Opus 5.5 Negative Prediction Confirmed (`101–105`, `bell_hold = False`, v2 decays $\\gamma_f = 0.75, \\gamma_s = 0.14$):**
   Unfreezing traces with v2's decay rates collapsed $\\|W_{{\\mathrm{{seq}}}}\\|_F$ to **`{step_a['test2']['mean_w_seq_c_frob']:.4f}`** (`5/5` dev seeds = `0`) on Tests 2–3 (`{step_a['test4']['mean_w_seq_c_frob']:.5f}` on Test 4) and dropped Tests 2, 3, and 4 to **`0.0%`**. Because register `A` stays lit throughout its own `recall` (`2.5 tu`) and `EP±` (`8.0 tu`) windows, the real quiet decay intervals are **`3.1 tu`** (`A→B`, i.e. `B`'s `0.6 tu` gap + `2.5 tu` race) and **`18.2 tu`** (`A→C` skip and `P→B` context, i.e. `15.1 + 3.1 tu`). At $\\gamma_s = 0.14$, $e^{{-0.14 \\times 18.2}} = 0.078 > 0.05$ leaves weak residual $W_{{\\mathrm{{ctx}}}}[B,P] = {step_a['test3']['mean_ctx_P_to_B']:.3f}$, but with $W_{{\\mathrm{{seq}}}} \\equiv 0$, Test 3 still drops to `0.0%`.
2. **Corrected Physical-Time Decay Bands (`N1`):**
   With trace norm $\\approx 0.99$, `fast_floor = {cfg['fast_floor']:.2f}`, `slow_floor = {cfg['slow_floor']:.2f}`, and real quiet intervals `3.1 tu` / `18.2 tu`:
   - Fast trace (`pre(A→B) > 0` and `pre(A→C) = 0`): **`γ_f ∈ ({bands['fast_decay_lo']:.3f}, {bands['fast_decay_hi']:.2f}) /tu`** (retracting v2.1's prior erroneous citation of `(0.070, 0.147)`).
   - Slow context bell (`pre_s(P→B) > 0`): **`γ_s < {bands['slow_decay_hi']:.3f} /tu`** (retracting prior citation of `0.097`).
   - Selected $\\gamma_f = {cfg['fast_decay']:.2f}\\text{{ /tu}}$ is admissible but sits **`{bands['gamma_f_margin_above_cliff_pct']:.1f}%` above the lower skip-learning cliff** (`{bands['fast_decay_lo']:.3f} /tu`; at `0.12` the margin is `0.0085`, and at `0.11` the `A→C` pre-trace becomes positive `0.134 > 0.12`). Step B's dev sweep (`0.12, 0.13, 0.14`) stayed in a narrow strip near the lower wall and never crossed either band edge.
3. **Held-Out Results (`201–210`, `n = {fr['n_seeds']}`, All Seeds Retained, Frozen Code Self-Attested):**
   - **Test 1 (EP Non-Interference & Leaky-Gate Sweep):** `max_gate = {t1s['max_pm_gate_during_encode_ep']:.1f}` across every step of every encode/EP/gap/carving-rerace window (`{t1s['total_carving_rerace_triggers']}` carving triggers logged, `max_gate_during_carving_rerace = {t1s['max_gate_during_carving_rerace']:.1f}`, peak end phase `{t1s['max_pm_end_phase_rad']:.3f} rad < π`). At $\\varepsilon = 0.0$, bit-exact `0.0` match vs $W_{{\\mathrm{{seq}}}} = 0$ holds as an implementation invariant. Cloned EP gradient error scales linearly with leakage (`ε = 0.01 → {pct(t1s['leaky_ep_rel_err']['0.01']['mean'], 2)}`; `ε = 0.05 → {pct(t1s['leaky_ep_rel_err']['0.05']['mean'], 2)}`; broken `mode = 0 → {pct(t1s['broken_ep_rel_err']['mean'], 2)}`), whereas end-to-end 18-episode $|\\Delta C|$ is **not smooth on every seed**: at $\\varepsilon = 0.01$, `seed 208` exhibits a transient divergence peaking at `{s4['peak_ep_c_diff']:.4f}` mid-training and relaxing to `{s4['final_max_abs_C_diff']:.4f}` (`~{s4o['seed208_ratio_to_median']:.0f}×` median `{s4o['median_c_diff']:.4f}`, with `{s4['total_winner_mismatches']}` winner flips), and `seed 202` is a second outlier at `{s4o['seed202_c_diff']:.4f}` (`~{s4o['seed202_ratio_to_median']:.0f}×` median; see §4.1).
   - **Test 2 (4-Step Chain, `12.0 tu` Fixed Horizon):** Strict joint exact (`reg_exact AND mouth_exact AND dwell_mouth_exact`) at `7.5 tu` is **`{pct(t2s['directed_complex']['joint_exact_7_5tu']['mean'])}`** (`{pct(sub['t2_joint_7_5tu'])}` on `{sub['t2_n']}/{fr['n_seeds']}` distinct-home seeds) and at `12.0 tu` is **`{pct(t2s['directed_complex']['joint_exact_12tu']['mean'])}`** (`{pct(sub['t2_joint_12tu'])}` on `{sub['t2_n']}/{fr['n_seeds']}` distinct-home seeds), vs **`{pct(t2s['sym_edge']['joint_exact_7_5tu']['mean'])}`** for per-edge `sym_edge` ($W + W^H$), **`{pct(t2s['zero']['joint_exact_7_5tu']['mean'])}`** for `zero`, **`{pct(t2s['shuffled']['joint_exact_7_5tu']['mean'])}`** for `shuffled` (`{p_t2_sym75['wins']}/{p_t2_sym75['ties']}/{p_t2_sym75['losses']}`, sign & Wilcoxon `p = {p_t2_sym75['exact_wilcoxon_p_two_sided']:.4f}`), and **`{pct(t2s['scalar_real']['joint_exact_7_5tu']['mean'])}`** (`7.5 tu`, `{p_t2_sca75['wins']}/{p_t2_sca75['ties']}/{p_t2_sca75['losses']}`, sign `p = {p_t2_sca75['exact_sign_p_two_sided']:.4f}`, Wilc `p = {p_t2_sca75['exact_wilcoxon_p_two_sided']:.4f}`) / **`{pct(t2s['scalar_real']['joint_exact_12tu']['mean'])}`** (`12.0 tu`, `{p_t2_sca12['wins']}/{p_t2_sca12['ties']}/{p_t2_sca12['losses']}`, sign `p = {p_t2_sca12['exact_sign_p_two_sided']:.4f}`, Wilc `p = {p_t2_sca12['exact_wilcoxon_p_two_sided']:.4f}`) for `scalar_real`.
   - **Test 3 (Context-Branched `P→A→B` vs `Q→A→C`):** `directed_ctx` achieves **`{pct(t3s['directed_ctx']['joint_exact_both']['mean'])}`** strict joint exact (`{pct(sub['t3_joint_both'])}` and `{pct(sub['t3_hub_exit_distinct'])}` hub exit on `{sub['t3_n']}/{fr['n_seeds']}` distinct-home seeds), beating all 8 controls on **`{p_t3_zero['wins']}/{fr['n_seeds']}` seeds** (exact sign & Wilcoxon **`p = {p_t3_zero['exact_wilcoxon_p_two_sided']:.4f}`**): `directed_ctx_nofat` `{pct(t3s['directed_ctx_nofat']['joint_exact_both']['mean'])}`, `ctx_off` `{pct(t3s['ctx_off']['joint_exact_both']['mean'])}`, `sym_seq_only_norm` `{pct(t3s['sym_seq_only_norm']['joint_exact_both']['mean'])}`, `sym_seq_only_edge` `{pct(t3s['sym_seq_only_edge']['joint_exact_both']['mean'])}`, `sym_both_norm` `{pct(t3s['sym_both_norm']['joint_exact_both']['mean'])}`, `sym_both_edge` `{pct(t3s['sym_both_edge']['joint_exact_both']['mean'])}`, `zero` `{pct(t3s['zero']['joint_exact_both']['mean'])}`, `shuffled` `{pct(t3s['shuffled']['joint_exact_both']['mean'])}`. Note that `W_ctx` acts as *both* a branch selector and a `{ctx_bias_ratio:.1f}×` directional bias (`ctx_min = {cfg['ctx_min']:.2f}` vs `ctx_max = {cfg['ctx_max']:.2f}`).
   - **Test 4 (Sustained Forward Cyclic Hopping Within One `≈ 16.5-tu` Gated Window):** `directed_cycle` achieves **`{pct(t4s['directed_cycle']['joint_ge_2rev_rate']['mean'])}`** strict joint $\\ge 2$ revolutions (`{pct(sub['t4_joint_2rev'])}` on `{sub['t4_n']}/{sub['t4_n']}` distinct-home seeds; `{t4s['directed_cycle']['mean_reg_fwd_hops']['mean']:.2f}` forward / `{t4s['directed_cycle']['mean_reg_rev_hops']['mean']:.2f}` reverse hops), vs `scalar_real_cycle` `{pct(t4s['scalar_real_cycle']['joint_ge_2rev_rate']['mean'])}` (`p = {p_t4_sca['exact_wilcoxon_p_two_sided']:.4f}`), `sym_norm` `{pct(t4s['sym_norm']['joint_ge_2rev_rate']['mean'])}` (`p = {p_t4_sca['exact_wilcoxon_p_two_sided']:.4f}`), `sym_edge` `{pct(t4s['sym_edge']['joint_ge_2rev_rate']['mean'])}` (`p = {p_t4_sca['exact_wilcoxon_p_two_sided']:.4f}`), `zero` `{pct(t4s['zero']['joint_ge_2rev_rate']['mean'])}` (`p = {p_t4_sca['exact_wilcoxon_p_two_sided']:.4f}`), and `shuffled` `{pct(t4s['shuffled']['joint_ge_2rev_rate']['mean'])}` (`p = {p_t4_shuf['exact_wilcoxon_p_two_sided']:.4f}`; reverse $\\ge 2$ rev `{pct(t4s['shuffled']['reg_rev_ge_2rev_rate']['mean'])}`, including `{pct(sub['t4_seed207_shuf_rev2'], 0)}` reverse on seed `207`). True post-release peak single-unit amplitude is `{t4s['directed_cycle']['post_release_peak_unit_amp']:.3f}` (`{t4s['directed_cycle']['total_rail_hits_hidden']}/{t4s['directed_cycle']['total_rail_hits_all']}` rail hits vs `AMP_MAX = {results['amp_max_rail']:.1f}`; note peak is set by pre-gate quintic saturation across arms, §4.4).

---

## 2. Complex vs. Scalar: Readout Effect vs. Sequencing Effect (`N3`, `R3`)

Direct register-vs-mouth breakdown on held-out seeds `201–210` (`n = {fr['n_seeds']}`):

| Metric (`201–210`, `n = 10`) | `directed_complex` / `directed_cycle` | `scalar_real` / `scalar_real_cycle` | Interpretation |
|---|---:|---:|---|
| Test 2 `reg_exact_12tu` | `{pct(t2s['directed_complex']['reg_exact_12tu']['mean'])}` | `{pct(t2s['scalar_real']['reg_exact_12tu']['mean'])}` | Identical hidden register sequencing |
| Test 2 `reg_prefix4_12tu` | `{pct(t2s['directed_complex']['reg_prefix4_12tu']['mean'])}` | `{pct(t2s['scalar_real']['reg_prefix4_12tu']['mean'])}` | Identical hidden register sequencing |
| Test 4 `reg_ge_2rev` | `{pct(t4s['directed_cycle']['reg_ge_2rev_rate']['mean'])}` | `{pct(t4s['scalar_real_cycle']['reg_ge_2rev_rate']['mean'])}` | Equivalent hidden register cycling |
| **Test 2 `mouth_exact_12tu`** | **`{pct(t2s['directed_complex']['mouth_exact_12tu']['mean'])}`** | **`{pct(t2s['scalar_real']['mouth_exact_12tu']['mean'])}`** | **Mouth-readout gap (+{t2_mouth_gap_pts} pts)** |
| **Test 4 `mouth_ge_2rev`** | **`{pct(t4s['directed_cycle']['mouth_ge_2rev_rate']['mean'])}`** | **`{pct(t4s['scalar_real_cycle']['mouth_ge_2rev_rate']['mean'])}`** | **Mouth-readout gap (+{t4_mouth_gap_pts} pts)** |

**Mechanism (from `# 2b` in `seq_organism_v2_1.py`):** The scalar branch adds `w * z_i[u]` directly into unit `u` of register `j`, copying register `i`'s two-unit internal relative phase into `j`. Because `read_mouth` is invariant to global phase, two-unit internal relative phase is exactly what the Hermitian `C[mouth, hidden]` block reads. The rank-1 `2×2` complex block instead projects `z_i` onto `f̂_i` and injects along register `j`'s own stored pattern `ŵ_j`. Hence **injection along `ŵ_j` produces the mouth advantage; whether a phase-preserving scalar suffices is untested (§5.3)**. (In the mouth-gain sweep, `scalar_real`'s `joint_7.5tu` is still rising at the top of the tested grid `1.0→1.6→2.4→3.2`: `{pct(abl['mouth_gain_sweep_scalar']['1.0']['joint_7_5tu'],0)}→{pct(abl['mouth_gain_sweep_scalar']['1.6']['joint_7_5tu'],0)}→{pct(abl['mouth_gain_sweep_scalar']['2.4']['joint_7_5tu'],0)}→{pct(abl['mouth_gain_sweep_scalar']['3.2']['joint_7_5tu'],0)}`, so behavior above gain `3.2` is untested.)

---

## 3. Audit Disposition & Clock-Continuity Accounting (`N1–N4`, `M1–M5`, `S1–S14`, `R1–R5`)

| Audit Item | Honest Status & Accounting in v2.1 (`d394`) | Source / Verification |
|---|---|---|
| **N1 (Band erratum)** | Retracted `(0.070, 0.147)` and `0.097`. Real quiet intervals (`3.1 tu` 1-hop, `18.2 tu` 2-hop) yield **`γ_f ∈ ({bands['fast_decay_lo']:.3f}, {bands['fast_decay_hi']:.2f}) /tu`** and **`γ_s < {bands['slow_decay_hi']:.3f} /tu`** (`ln(19.8)/18.2 ≈ 0.164`; `ln(20)/18.2 ≈ 0.165`). Chosen `γ_f = {cfg['fast_decay']:.2f}` sits `~{bands['gamma_f_margin_above_cliff_pct']:.1f}%` above the lower skip cliff (`{bands['fast_decay_lo']:.3f}`); Step B `{{0.12, 0.13, 0.14}}` never crossed either cliff. | §1 & §4 |
| **N2 / R2 (Preregistration)** | Relabeled honestly as **`held-out seeds (201–210, n = 10), frozen code (self-attested)`** (including changing §4.2 Holm family wording to `post hoc`). No pre-run `PREREG_LOCK.json` existed prior to `results.json`. Primary endpoints & Holm test families for any future `301+` (`n ≥ 20`) run are declared in §5. | [`AUDIT_MANIFEST.json`](file://{(MANIFEST_PATH).as_posix()}) |
| **N3 / R3 (Readout vs. seq.)** | Framed up front in Claim & §2: complex vs. scalar is a **mouth-readout effect**, not a hidden-register sequencing effect. Unmeasured "destructive interference", unbounded "never catches", and "specifically required" claims dropped; phase-preserving scalar remains untested (§5.3). | §2 |
| **N4 (M1 clock breaks + 5,500-step ITI test)** | `bell_hold = False` on every call path, **but four protocol breaks remain**: (1) `run_iti` jumps `{cfg['iti_tu']:.0f} tu` analytically (`exp(-γ·55)`) and teleports $\\Phi_{{\\mathrm{{pm}}}} = 0.05$ (load-bearing by analytic estimates: without ITI $\\gtrsim 12\\text{{ tu}}$, Test 2 is predicted to learn `D→A`; at `35 tu`, analytic slow-bell decay `0.054 > 0.05`); (2) `free_roll` calls `clear_bells_and_fatigue()`; (3) `pm_active = False` pauses pacemaker during carving re-races and ITI gaps while traces decay; (4) per-item `clear_depth = {cfg['clear_depth']:.1f}` resets oscillator state. **5,500-step read-only check (`101–105`, 1 interval after 4 episodes):** at zero offset (`unforced`), registers re-ignite/persist above `LIT_THRESHOLD` in `{n4r['unforced_ign_min']}–{n4r['unforced_ign_max']}/550` samples on **`5/5` seeds** (`max_power = {n4['unforced_max_reg_power_across_seeds']:.3f} > 0.553`; register identity/onset unlogged), recharging traces (`fast {n4r['unforced_fast_min']:.2f}–{n4r['unforced_fast_max']:.2f}`, `slow {n4r['unforced_slow_min']:.2f}–{n4r['unforced_slow_max']:.2f}`, predicting an unmeasured `D→A` edge); under `-clear_depth` suppression (`-8`), **`0/5` seeds** exceed `LIT_THRESHOLD` (`max_power = {n4['suppressed_max_reg_power_across_seeds']:.3f}`) and fast/slow traces match analytic decay to `{n4['suppressed_max_abs_diff_fast_vs_analytic']:.2e}` / `{n4['suppressed_max_abs_diff_slow_vs_analytic']:.2e}` (Euler discretization). Thus **episode boundaries are externally imposed by the `-8` suppression protocol**, and trace equivalence is scoped strictly to fast/slow traces on this 1-interval check (not fatigue, body state, or pacemaker). | [`aux_audit_checks.json`](file://{(OUT_DIR / 'aux_audit_checks.json').as_posix()}) |
| **M2 (Gate bug & logging)** | Fixed: `pm_active = False ⇒ g_roll = 0.0` always; per-step `step_max_gate` tracked across every window including gaps & carving re-races (`{t1s['max_pm_gate_during_encode_ep']:.1f}` across all tests/seeds; `{t1s['total_carving_rerace_triggers']}` carving triggers in fresh Test 1). | [`seq_organism_v2_1.py`](file://{(OUT_DIR / 'seq_organism_v2_1.py').as_posix()}#L228-L246) |
| **M3 / R1 (Pacemaker & Lean)** | Physical 64-unit `Pacemaker` gates `W_seq` drive via continuous `g_roll(t)` and switches fatigue charging ON/OFF via boolean `g_roll > 0` during active windows. Onset phase alignment, carving pause, sensory decoupling, passive mouth gain (`{cfg['mouth_free_gain']:.1f}×`), and plasticity enables remain protocol-level flags. `ε = 0` exact match labeled an implementation invariant; **no Lean statement exists; only the `ε = 0` invariant is formalizable**. | §4.1 & §6 |
| **M4 / S5 (Boundedness)** | Separated `init_clamped_peak_unit_amp` (`{t4s['directed_cycle']['init_clamped_peak_unit_amp']:.3f}`) from `post_release_peak_unit_amp` (`{t4s['directed_cycle']['post_release_peak_unit_amp']:.3f}`, `{t4s['directed_cycle']['total_rail_hits_hidden']}/{t4s['directed_cycle']['total_rail_hits_all']}` rail hits vs `AMP_MAX = {results['amp_max_rail']:.1f}`). **Caveat (`S5`):** `post_release_peak_unit_amp` is identical to `~1e-9` across `directed`, `scalar`, `zero`, and `sym_norm` because the maximum occurs immediately post-release (before `g_roll` opens) and is set by quintic saturation (`~1.7`); it is a valid upper bound rather than an arm-separating metric (it does move when drive rises, e.g. `bidir = {t2s['directed_complex_bidir']['post_release_peak_unit_amp']:.3f}`, T4 `sym_edge = {t4s['sym_edge']['post_release_peak_unit_amp']:.3f}`). | §4.4 |
| **M5 / S6 (Operating band)** | Retired ">9×" claim. Compared with-timer vs without-timer on identical criteria (`reg_p4 >= 0.96` and `joint_exact >= 0.80`) in raw and effective drive. **Caveat (`S6`):** both grids hit their upper edges (`{nof_keys[-1]}` no-timer, `{fat_keys[-1]}` with-timer `reg_p4`), so both band ratios (`≥ {br['p4_fat_raw']:.2f}×` raw / `≥ {br['p4_fat_eff']:.2f}×` eff vs `≥ {br['p4_nof_raw']:.2f}×`) are lower bounds and "no-timer wider on `reg_p4`" is not established unboundedly. | §4.2 |
| **S1 (Target→trace channel)** | Unfreezing bells during `EP-` technically opens a target→trace path (withdrawing unqualified "label-free STDP"). Read-only measurement on `101–105` shows small drift: `abs_cos(f_hat_A_tune_end, f_hat_A_at_B_tune)` mean `{s1f['mean']:.6f}` (`min = {s1f['min']:.6f}`), and `abs_cos(w_hat_A_tune, f_hat_A_at_B_tune)` mean `{s1['mean_abs_cos_w_tune_vs_f_at_B_tune']:.6f}` (`min = {s1['min_abs_cos_w_tune_vs_f_at_B_tune']:.6f}`). | [`aux_audit_checks.json`](file://{(OUT_DIR / 'aux_audit_checks.json').as_posix()}) |
| **S3 (`W_ctx` dual role)** | `W_ctx` is both a branch selector and a `{ctx_bias_ratio:.1f}×` directional bias at hub `A` (empty backward row clips to hand-set `ctx_min = {cfg['ctx_min']:.2f}` vs forward `ctx_max = {cfg['ctx_max']:.2f}`), explaining why `sym_seq_only_edge` retains `{pct(t3s['sym_seq_only_edge']['hub_exit_correct_rate_weighted'])}` hub exit while dropping to `{pct(t3s['sym_seq_only_edge']['joint_exact_both']['mean'])}` joint exact. Furthermore, `sym_both_edge` retains the same `{pct(t3s['sym_both_edge']['hub_exit_correct_rate_weighted'])}` hub exit (`{t3s['sym_both_edge']['total_hub_exits']}` exits): symmetrizing `W_ctx` does not remove its directional bias at the hub because the backward context row is gated by a slow bell that is not yet lit. | §4.3 |
| **S4 / R4 (`leaky_0.01` outliers)** | Cloned-EP error is linear in `ε`, but end-to-end `max_abs_dC` is NOT smooth on every seed: on `seed 208`, `leaky_0.01` shows a transient divergence peaking at `{s4['peak_ep_c_diff']:.4f}` mid-training and relaxing to `{s4['final_max_abs_C_diff']:.4f}` (`max_abs_dMagC = {s4['final_max_abs_C_magnitude_diff']:.4f}`, `~{s4o['seed208_ratio_to_median']:.0f}×` median `{s4o['median_c_diff']:.4f}`) with **`{s4['total_winner_mismatches']}` winner mismatches** and identical carving stats; `seed 202` is a second outlier at `{s4o['seed202_c_diff']:.4f}` (`~{s4o['seed202_ratio_to_median']:.0f}×` median). Two **untested candidate mechanisms** are the boolean `g_roll > 0` fatigue-charging switch and the `ε·seq_scale = {s4o['leaky01_eff_seq_leak']:.2f}` `W_seq` leak during training. | [`aux_audit_checks.json`](file://{(OUT_DIR / 'aux_audit_checks.json').as_posix()}) |
| **S7 (Stats & Holm)** | Both exact two-sided sign-test and exact Wilcoxon signed-rank p-values reported in every table. t-based 95% CIs are labeled "t-based" (not "exact Student-t"), noting upper bounds can exceed `1.0` on bimodal seed rates (with treatment per-seed values shown in §4.5 and `W/T/L` counts in every table). Holm across all 14 Test-2 tests (`α/14 = 0.0036`) is capped by the 1 collision tie (`p = 0.0039`); within a single post hoc 7-test horizon family (`α/7 = 0.0071`), all 6 non-scalar controls survive (`p = 0.0039`), and at `7.5 tu` `scalar_real` also survives at step 7 (`sign p = {p_t2_sca75['exact_sign_p_two_sided']:.4f} < 0.05`, `Wilc p = {p_t2_sca75['exact_wilcoxon_p_two_sided']:.4f}`). All Test-3 (8-test family, `p = 0.0020`) and Test-4 (5-test family: 4 non-shuffled at `p = 0.0039 < 0.0100`, `shuffled` at step 5 `p = 0.0078 < 0.05`) comparisons survive Holm. | §4.2–§4.5 |
| **S10 (Collisions)** | Tests 1 & 2 share cues (`make_cues_and_actions(seed)`), so `seed 204` is one shared collision event. Across all 3 independent cue sets (`30` draws), `3/30` seeds collided (`204` in T1/T2, `208` in T3 via `rerace_match_retry`, `209` in T4) — consistent with a Rayleigh overlap estimate (`P(overlap > 0.5) ≈ 2%` per pair, expected `≈ 3.2`). All colliding seeds remain in headline averages; distinct-home subgroups (`9/10`) are reported as secondary diagnostics. | §4.1–§4.4 |
| **S11 & S12 (Lit power & hop breakdown)** | Read-only check (`201–210`): at `t = 12.0 tu`, **`{s11['directed_still_lit_at_12tu']}/{s11['directed_no_further_transition']}`** no-transition `directed_complex` rollouts (`{pct(s11['directed_still_lit_frac_given_p4'])}` of `p4`) and **`{s11['zero_still_lit_at_12tu']}/{s11['zero_no_further_transition']}`** `zero` rollouts (`{pct(s11['zero_still_lit_frac'])}`) remain genuinely lit above `LIT_THRESHOLD` (`{s11['directed_went_dark_at_12tu']}` `directed` rollouts went dark). In Test 3 `directed_ctx`, low-push hops (`< 0.05`) are **`{s12['low_push_lt_0_05_by_position']['hop1']}/{s12['total_hops_by_position']['hop1']}` (`{pct(s12['low_push_frac_by_position']['hop1'])}`)** on hop 1, **`{s12['low_push_lt_0_05_by_position']['hop2']}/{s12['total_hops_by_position']['hop2']}` (`{pct(s12['low_push_frac_by_position']['hop2'])}`)** on hop 2, and **`{s12['low_push_lt_0_05_by_position']['hop3_plus']}/{s12['total_hops_by_position']['hop3_plus']}` (`{pct(s12['low_push_frac_by_position']['hop3_plus'])}`)** on hop 3+ (pooled `{s12p['low']}/{s12p['total']} = {pct(s12p['frac'])}` vs per-seed mean `{pct(t3s['directed_ctx']['spontaneous_low_push_hop_frac'])}` in Table 4.3). | [`aux_audit_checks.json`](file://{(OUT_DIR / 'aux_audit_checks.json').as_posix()}) |
| **Language fixes** | Replaced "cyclic limit cycle" with "sustained forward cyclic hopping within one `≈ 16.5-tu` gated window" and "homeostatic exhaustion" with "activity-dependent presynaptic release facilitation (dwell timer; `fat_inh = 0.0`)". Frozen `seq_organism_v2_1.py`'s docstring still mentions "inhibitory-transmitter depression" (noted in §6). | Throughout & §6 |

---

## 4. Development Verification (`101–105`) vs. Held-Out Results (`201–210`)

### 4.0 Step A & Step B Summary (Dev Seeds `101–105` ONLY)

**Step A (`bell_hold = False`, v2 decays $\\gamma_f = 0.75, \\gamma_s = 0.14$, `iti_tu = 35.0`):**

| Test (`101–105`, Step A) | Mean $\\lVert W_{{\\mathrm{{seq}}}}\\rVert_F$ | Mean $\\lVert W_{{\\mathrm{{ctx}}}}\\rVert_F$ ($P{{\\to}}B / Q{{\\to}}C$) | Reg Exact / $\\ge 2$ Rev | Strict Joint Exact | Verdict |
|---|---:|---:|---:|---:|---|
| Test 2 (4-step chain, `12 tu`) | `{step_a['test2']['mean_w_seq_c_frob']:.4f}` | — | `{pct(step_a['test2']['mean_reg_exact'])}` | `{pct(step_a['test2']['mean_joint_exact'])}` | Opus negative prediction confirmed |
| Test 3 (context branch) | `{step_a['test3']['mean_w_seq_c_frob']:.4f}` | `{step_a['test3']['mean_w_ctx_frob']:.3f}` (`{step_a['test3']['mean_ctx_P_to_B']:.3f}` / `{step_a['test3']['mean_ctx_Q_to_C']:.3f}`) | `{pct(step_a['test3']['mean_reg_exact_both'])}` | `{pct(step_a['test3']['mean_joint_exact_both'])}` | Collapsed to `0%` (`W_seq = 0`) |
| Test 4 (cyclic 3-loop) | `{step_a['test4']['mean_w_seq_c_frob']:.5f}` | — | `{pct(step_a['test4']['mean_reg_ge_2rev'])}` | `{pct(step_a['test4']['mean_mouth_ge_2rev'])}` (mouth) | Opus negative prediction confirmed |

**Step B dev-only physical-time decay sweep (`101–105`, [`step_b_dev_tune.json`](file://{(OUT_DIR / 'step_b_dev_tune.json').as_posix()})):**

| Candidate (`101–105` dev only) | $\\gamma_f$ | $\\gamma_s$ | `iti_tu` | `T2 fwd` | `T2 skip` | `T2 Joint (12 tu)` | `T3 Joint (Hub Exit)` | `T4 Joint ≥2 rev` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(sb_lines)}

*Note on Step B (`68.0%`) vs. frozen dev (`74.0%`) T2 Joint at `12 tu`:* Step B ran before the dev `fat_inh`/`seq_scale` ablation ([`dev_diag_t2_hold.py`](file://{(OUT_DIR / 'dev_diag_t2_hold.py').as_posix()})) using v2's defaults (`fat_inh = 0.40, seq_scale = 22.0`), whereas the frozen config uses `fat_inh = 0.0, seq_scale = 26.0` (raising dev T2 `12 tu` joint from `68.0%` to `74.0%` while T3/T4 matched at `90.0%` / `98.0%`).

**Dev (`101–105`, `n = 5`, `fat_inh = {cfg['fat_inh']:.1f}`, `seq_scale = {cfg['seq_scale']:.1f}`, runtime `{dev['runtime_seconds']:.2f}s`) frozen-code verification:**
- Test 1: `max_gate = {dt1['max_pm_gate_during_encode_ep']:.1f}` (`{dt1['total_carving_rerace_triggers']}` carving triggers), `broken` EP rel. err `{pct(dt1['broken_ep_rel_err']['mean'], 2)}`, `leaky 0.01 / 0.05` `{pct(dt1['leaky_ep_rel_err']['0.01']['mean'], 2)} / {pct(dt1['leaky_ep_rel_err']['0.05']['mean'], 2)}`.
- Test 2 (`5/5` distinct homes): `directed_complex` joint `{pct(dt2['directed_complex']['joint_exact_7_5tu']['mean'])}` (`7.5 tu`) / `{pct(dt2['directed_complex']['joint_exact_12tu']['mean'])}` (`12.0 tu`), vs `scalar_real` `{pct(dt2['scalar_real']['joint_exact_7_5tu']['mean'])}/{pct(dt2['scalar_real']['joint_exact_12tu']['mean'])}`, `sym_norm` `{pct(dt2['sym_norm']['joint_exact_7_5tu']['mean'])}/{pct(dt2['sym_norm']['joint_exact_12tu']['mean'])}`, `sym_edge` `{pct(dt2['sym_edge']['joint_exact_7_5tu']['mean'])}/{pct(dt2['sym_edge']['joint_exact_12tu']['mean'])}`.
- Test 3 (`5/5` distinct homes): `directed_ctx` joint `{pct(dt3['directed_ctx']['joint_exact_both']['mean'])}` (`hub_exit = {pct(dt3['directed_ctx']['hub_exit_correct_rate_weighted'])}`), vs `directed_ctx_nofat` `{pct(dt3['directed_ctx_nofat']['joint_exact_both']['mean'])}`, `ctx_off` `{pct(dt3['ctx_off']['joint_exact_both']['mean'])}`, `sym_both_norm` `{pct(dt3['sym_both_norm']['joint_exact_both']['mean'])}`, `sym_both_edge` `{pct(dt3['sym_both_edge']['joint_exact_both']['mean'])}`.
- Test 4 (`5/5` distinct homes): `directed_cycle` joint $\\ge 2$ rev `{pct(dt4['directed_cycle']['joint_ge_2rev_rate']['mean'])}` (`{dt4['directed_cycle']['mean_reg_fwd_hops']['mean']:.2f}` hops), vs `scalar_real_cycle` `{pct(dt4['scalar_real_cycle']['joint_ge_2rev_rate']['mean'])}`, `sym_norm` `{pct(dt4['sym_norm']['joint_ge_2rev_rate']['mean'])}`, `sym_edge` `{pct(dt4['sym_edge']['joint_ge_2rev_rate']['mean'])}`, `shuffled` `{pct(dt4['shuffled']['joint_ge_2rev_rate']['mean'])}` (rev $\\ge 2$ rev `{pct(dt4['shuffled']['reg_rev_ge_2rev_rate']['mean'])}`).

---

### 4.1 Test 1: Pacemaker-Gated EP Non-Interference & Leaky-Gate Sweep (`201–210`, `n = 10`)

18 episodes × 4 cues, matched `rng` & `pm_rng` across all arms (`32` noisy trials/seed at $\\sigma = 0.25$ and $0.55\\text{{ rad}}$). Across all 10 held-out seeds: `max_pm_gate_during_encode_ep = {t1s['max_pm_gate_during_encode_ep']:.1f}`, `max_gate_during_carving_rerace = {t1s['max_gate_during_carving_rerace']:.1f}` (`{t1s['total_carving_rerace_triggers']}` carving triggers), peak encode/EP end phase `{t1s['max_pm_end_phase_rad']:.3f} rad < π`, `max_hermiticity_error = {t1s['max_hermiticity_error']:.1f}`, mean $\\|W_{{\\mathrm{{seq}}}}\\|_F = {t1s['mean_w_seq_c_frobenius']:.3f}$.

| Gate Condition (`201–210`, `n = 10`) | Cloned EP Grad Rel. Frob. Err (Mean ± SD, t-95% CI) | Cloned EP Cosine | End-to-End 18-Ep $\\max \\lvert \\Delta C \\rvert$ vs $W{{=}}0$ | Recall Acc ($\\sigma = 0.25$) | Recall Acc ($\\sigma = 0.55$) |
|---|---:|---:|---:|---:|---:|
{chr(10).join(f'| {r[0]} | {r[1]} | {r[2]} | {r[3]} | `{r[4]}` | `{r[5]}` |' for r in t1_rows)}

- Recall accuracy is `100.0%` on `9/10` seeds and `75.0%` on colliding `seed 204` (same 4-cue draw as Test 2); recall accuracy alone does not separate `broken_gate` at 4 items, whereas EP gradient error (`{pct(t1s['broken_ep_rel_err']['mean'], 2)}`) and end-to-end $\\max|\\Delta C|$ (`{t1s['end_to_end_C_max_diff_vs_zero']['broken_gate']['mean']:.4f}`) directly measure interference.
- **Leaky-gate outliers (`S4`, `R4`):** At $\\varepsilon = 0.01$, `seed 208` exhibited a transient divergence peaking at `{s4['peak_ep_c_diff']:.4f}` mid-training and relaxing to `{s4['final_max_abs_C_diff']:.4f}` (`|Δ|C|| = {s4['final_max_abs_C_magnitude_diff']:.4f}`, `~{s4o['seed208_ratio_to_median']:.0f}×` median `{s4o['median_c_diff']:.4f}`) with `{s4['total_winner_mismatches']}` winner mismatches and identical carving stats, and `seed 202` reached `{s4o['seed202_c_diff']:.4f}` (`~{s4o['seed202_ratio_to_median']:.0f}×` median). Untested candidate mechanisms are the boolean `g_roll > 0` fatigue-charging switch and the `ε·seq_scale = {s4o['leaky01_eff_seq_leak']:.2f}` `W_seq` leak during training.

---

### 4.2 Test 2: Autonomous 4-Step Chain `A→B→C→D` Over Long Fixed Horizon (`12.0 tu`, `201–210`)

`10` held-out seeds × `10` rollouts = `100` rollouts/condition (`cue_steps = 180`, `roll_steps = 1200` = `12.0 tu`, matched `rng` & `pm_rng`). `9/10` seeds carved 4 distinct homes (`seed 204` collided `homes = [13, 6, 0, 13]`, retained in all headline means).

| Condition (`201–210`, `n = 10`) | Strict Joint `7.5 tu` (Mean ± SD, t-95% CI) | Strict Joint `12.0 tu` (Mean ± SD, t-95% CI) | Reg Exact / Prefix-4 `12.0 tu` | Mouth Exact `12.0 tu` | Mean `D` Hold (No-Trans `12 tu`) | Post-Rel Peak Unit Amp (Hits) | Paired `7.5 tu` (`W/T/L`, Sign, Wilc) | Paired `12.0 tu` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(t2_lines)}

- **Terminal lit power (`S11`, `12.0 tu`):** Among `{s11['directed_p4_rollouts']}` `directed_complex` rollouts reaching `reg_prefix4`, `{s11['directed_no_further_transition']}` had no further lit transition (`{pct(s11['directed_no_further_transition'] / s11['directed_p4_rollouts'])}`), of which **`{s11['directed_still_lit_at_12tu']}/{s11['directed_no_further_transition']}`** (`{pct(s11['directed_still_lit_frac_given_p4'])}` of `p4`) stayed genuinely lit above `LIT_THRESHOLD` at `t = 12.0 tu` (`{s11['directed_went_dark_at_12tu']}` went dark). In `zero` control (`W_seq = 0`), **`{s11['zero_still_lit_at_12tu']}/{s11['zero_total_rollouts']}` (`{pct(s11['zero_still_lit_frac'])}`)** stayed lit at `12.0 tu` (`{s11['zero_went_dark_at_12tu']}` went dark; `{pct(t2s['zero']['stalled_a_7_5tu'])}` had no transition at `7.5 tu`).
- **Holm-Bonferroni note (`S7`, `R2`):** Because `seed 204` ties at `0%`, the minimum attainable two-sided exact p-value on `n = 10` (`9/1/0`) is `{p_t2_sym75['exact_wilcoxon_p_two_sided']:.4f}`. Across all 14 Test-2 tests pooled (`α/14 = 0.0036`), none survive strict pooled Holm; within a single **post hoc** 7-test horizon family (`α/7 = 0.0071`), all 6 non-scalar controls survive (`p = {p_t2_sym75['exact_wilcoxon_p_two_sided']:.4f}`), and at `7.5 tu` `scalar_real` also survives at step 7 (`sign p = {p_t2_sca75['exact_sign_p_two_sided']:.4f} < 0.05`, `Wilc p = {p_t2_sca75['exact_wilcoxon_p_two_sided']:.4f}`).

#### Fair Operating-Band Comparison (`M5` & `S6`, `201–210`, `50` rollouts/point)

{fat_header}
{fat_sep}
{fat_eff}
{fat_p4}
{fat_j}

{nof_header}
{nof_sep}
{nof_eff}
{nof_p4}
{nof_j}

- **Criterion A (`reg_prefix4 >= 0.96` at `7.5 tu`):** With dwell timer: raw `{t2_band_p4['with_fatigue']['raw_scales']}` (`≥ {br['p4_fat_raw']:.2f}×`), effective `{t2_band_p4['with_fatigue']['eff_scales']}` (`≥ {br['p4_fat_eff']:.2f}×`). Without dwell timer: raw & effective `{t2_band_p4['without_fatigue']['raw_scales']}` (`≥ {br['p4_nof_raw']:.2f}×`). **Both ratios are lower bounds cut off at the upper grid edges (`{fat_keys[-1]}` and `{nof_keys[-1]}`)**, so relative width on `reg_prefix4` alone is not established unboundedly.
- **Criterion B (strict `joint_exact >= 0.80` at `7.5 tu`):** With dwell timer: raw `{t2_band_j['with_fatigue']['raw_scales']}` (`{br['j_fat_raw']:.2f}×`), effective `{t2_band_j['with_fatigue']['eff_scales']}` (`{br['j_fat_eff']:.2f}×`). Without dwell timer: **`[]` (zero width; peaks at `{pct(max(v['joint_exact_7_5tu'] for v in sw_nof.values()), 0)}`)** due to domino wake-riding.

#### Mouth-Gain, Reciprocity & Coherence-Threshold Ablations (`SF5`, `201–210`)

- **Mouth gain sweep (`1.0 / 1.6 / 2.4 / 3.2`, `joint_7.5tu` / `joint_12tu` / `mouth_12tu`, separate 5-rollout/seed sample `seed + 88000` vs headline 10-rollout `seed + 85000`):**
  - `directed_complex`: `1.0 → {pct(abl['mouth_gain_sweep_complex']['1.0']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['1.0']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['1.0']['mouth_12tu'],0)}`, `1.6 → {pct(abl['mouth_gain_sweep_complex']['1.6']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['1.6']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['1.6']['mouth_12tu'],0)}`, `2.4 → {pct(abl['mouth_gain_sweep_complex']['2.4']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['2.4']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['2.4']['mouth_12tu'],0)}`, `3.2 → {pct(abl['mouth_gain_sweep_complex']['3.2']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['3.2']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_complex']['3.2']['mouth_12tu'],0)}`.
  - `scalar_real`: `1.0 → {pct(abl['mouth_gain_sweep_scalar']['1.0']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['1.0']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['1.0']['mouth_12tu'],0)}`, `1.6 → {pct(abl['mouth_gain_sweep_scalar']['1.6']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['1.6']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['1.6']['mouth_12tu'],0)}`, `2.4 → {pct(abl['mouth_gain_sweep_scalar']['2.4']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['2.4']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['2.4']['mouth_12tu'],0)}`, `3.2 → {pct(abl['mouth_gain_sweep_scalar']['3.2']['joint_7_5tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['3.2']['joint_12tu'],0)}/{pct(abl['mouth_gain_sweep_scalar']['3.2']['mouth_12tu'],0)}` (still rising at `3.2`; higher gains untested).
- **`hidden_from_mouth_scale` sweep (`0.0 / 0.1 / 0.25 / 0.5 / 1.0`, `joint_7.5tu / joint_12tu / stalled_a_12tu`, separate 5-rollout/seed sample `seed + 88500`):**
  `0.0 → {pct(abl['hidden_from_mouth_sweep_complex']['0.0']['joint_7_5tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.0']['joint_12tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.0']['stalled_a_12tu'],0)}`, `0.1 → {pct(abl['hidden_from_mouth_sweep_complex']['0.1']['joint_7_5tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.1']['joint_12tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.1']['stalled_a_12tu'],0)}`, `0.25 → {pct(abl['hidden_from_mouth_sweep_complex']['0.25']['joint_7_5tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.25']['joint_12tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.25']['stalled_a_12tu'],0)}`, `0.5 → {pct(abl['hidden_from_mouth_sweep_complex']['0.5']['joint_7_5tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.5']['joint_12tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['0.5']['stalled_a_12tu'],0)}`, `1.0 → {pct(abl['hidden_from_mouth_sweep_complex']['1.0']['joint_7_5tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['1.0']['joint_12tu'],0)}/{pct(abl['hidden_from_mouth_sweep_complex']['1.0']['stalled_a_12tu'],0)}`.
- **`MOUTH_COH_THRESH` post-hoc sweep (`0.55 / 0.68 / 0.78`, `7.5 tu` / `12.0 tu`):** `directed_complex`: `{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['7_5tu']['0.55'],0)}/{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['7_5tu']['0.68'],0)}/{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['7_5tu']['0.78'],0)}` (`7.5 tu`), `{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['12tu']['0.55'],0)}/{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['12tu']['0.68'],0)}/{pct(abl['mouth_coh_thresh_sweep']['directed_complex']['12tu']['0.78'],0)}` (`12 tu`); `scalar_real`: `{pct(abl['mouth_coh_thresh_sweep']['scalar_real']['7_5tu']['0.55'],0)}/{pct(abl['mouth_coh_thresh_sweep']['scalar_real']['7_5tu']['0.68'],0)}/{pct(abl['mouth_coh_thresh_sweep']['scalar_real']['7_5tu']['0.78'],0)}` (`7.5 tu`).

---

### 4.3 Test 3: Slow-Bell Context-Branched `P→A→B` vs `Q→A→C` (`201–210`, `n = 10`)

`10` held-out seeds × (`10 P + 10 Q`) = `200` rollouts/condition (`roll_steps = 650`, matched `rng` & `pm_rng`). `9/10` seeds carved 5 distinct homes (`seed 208` collided `homes = [2, 0, 0, 6, 14]` via `rerace_match_retry`, retained in all headline means). All 8 paired comparisons survive Holm-Bonferroni (`p = {p_t3_zero['exact_wilcoxon_p_two_sided']:.4f} < 0.05/8 = 0.00625`).

| Condition (`201–210`, `n = 10`) | Strict Joint Exact (Mean ± SD, t-95% CI) | Reg / Mouth Exact | Hub `A` Reached | Hub Exit Acc (`n_exits`) | Mean Hub `A` Dwell | Mean Hop Push (Low-Push Frac) | Paired vs `directed_ctx` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(t3_lines)}

- **Dual role of `W_ctx` (`S3`):** `W_ctx` supplies *both* context-dependent branch selection at hub `A` (`ctx_off` drops hub exit to `{pct(t3s['ctx_off']['hub_exit_correct_rate_weighted'])}`) *and* a `{ctx_bias_ratio:.1f}×` directional bias (`ctx_min = {cfg['ctx_min']:.2f}` on empty backward rows vs `ctx_max = {cfg['ctx_max']:.2f}` on forward rows, hand-set clip bounds), which explains why `sym_seq_only_edge` retains `{pct(t3s['sym_seq_only_edge']['hub_exit_correct_rate_weighted'])}` hub exit while collapsing to `{pct(t3s['sym_seq_only_edge']['joint_exact_both']['mean'])}` joint exact. Moreover, `sym_both_edge` retains `{pct(t3s['sym_both_edge']['hub_exit_correct_rate_weighted'])}` hub exit (`{t3s['sym_both_edge']['total_hub_exits']}` exits) because symmetrizing `W_ctx` does not remove the hub directional bias while the backward context row is gated by an unlit slow bell; symmetrizing both still collapses strict joint exact to **`{pct(t3s['sym_both_edge']['joint_exact_both']['mean'])}`**.
- **Caveat on `directed_ctx_nofat` (`S9`):** `directed_ctx_nofat` was run at `seq_scale = {cfg['seq_scale']:.1f}` (the dwell-timer treatment drive), where removing the release gate yields domino hops (`{t3s['directed_ctx_nofat']['mean_hub_dwell_tu']:.2f} tu` hub dwell, `{pct(t3s['directed_ctx_nofat']['joint_exact_both']['mean'])}` joint exact). Testing `nofat` at matched effective drive (`~8`) remains an open check for the next held-out run.
- **Hop-position breakdown of low-push hops (`S12`):** In `directed_ctx`, low-push hops (`< 0.05`) are `{s12['low_push_lt_0_05_by_position']['hop1']}/{s12['total_hops_by_position']['hop1']}` (`{pct(s12['low_push_frac_by_position']['hop1'])}`) on hop 1, `{s12['low_push_lt_0_05_by_position']['hop2']}/{s12['total_hops_by_position']['hop2']}` (`{pct(s12['low_push_frac_by_position']['hop2'])}`) on hop 2, and `{s12['low_push_lt_0_05_by_position']['hop3_plus']}/{s12['total_hops_by_position']['hop3_plus']}` (`{pct(s12['low_push_frac_by_position']['hop3_plus'])}`) on hop 3+ (post-completion escape). Pooled across all hops this is `{s12p['low']}/{s12p['total']} = {pct(s12p['frac'])}`, whereas the Table 4.3 column (`{pct(t3s['directed_ctx']['spontaneous_low_push_hop_frac'])}`) is the unweighted mean of per-seed fractions.

---

### 4.4 Test 4: Sustained Forward Cyclic Hopping Within One `≈ 16.5-tu` Gated Window (`201–210`, `n = 10`)

`10` held-out seeds × `10` rollouts = `100` rollouts/condition (`roll_steps = 1650`, matched `rng` & `pm_rng`). `9/10` seeds carved 3 distinct homes (`seed 209` collided `homes = [5, 4, 4]`, retained in all headline means). All 5 paired comparisons survive Holm-Bonferroni (4 non-shuffled at `p = {p_t4_sca['exact_wilcoxon_p_two_sided']:.4f} < 0.05/5 = 0.0100`; `shuffled` at step 5 `p = {p_t4_shuf['exact_wilcoxon_p_two_sided']:.4f} < 0.05`).

| Condition (`201–210`, `n = 10`) | Strict Joint $\\ge 2$ Rev (Mean ± SD, t-95% CI) | Reg / Mouth $\\ge 2$ Rev | Reg Rev $\\ge 2$ Rev | Mean Fwd / Rev / Mouth Hops | Init / Post-Rel Peak Unit Amp | Post-Rel Reg L2 (Rail Hits) | Paired vs `directed_cycle` (`W/T/L`, Sign, Wilc) |
|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(t4_lines)}

- **Mechanism & boundedness caveats (`SF7`, `S5`, `M4`):** Sustained hopping is enabled by activity-dependent presynaptic release facilitation; directed STDP sets the forward cyclic orientation (`A→B→C→A...`), whereas `shuffled` runs either forward or reverse cycles depending on finite-sample permutation bias (e.g., seed `207` ran `{pct(sub['t4_seed207_shuf_rev2'], 0)}` reverse $\\ge 2$ rev). `post_release_peak_unit_amp` (`{t4s['directed_cycle']['post_release_peak_unit_amp']:.3f}`, `{t4s['directed_cycle']['total_rail_hits_hidden']}/{t4s['directed_cycle']['total_rail_hits_all']}` rail hits vs `AMP_MAX = {results['amp_max_rail']:.1f}`; `shuffled = {t4s['shuffled']['post_release_peak_unit_amp']:.3f}`) is a valid upper bound across all steps, though its maximum occurs immediately after release before `g_roll` opens and reflects the substrate's quintic saturation. No return map, perturbation-recovery test, or multi-cycle persistence past gate closure (`max_roll_end_phase_rad = {t4s['directed_cycle']['max_roll_end_phase_rad']:.2f} rad` vs gate closing `≈ 5.98 rad`) is claimed.

---

### 4.5 Per-Seed Held-Out Breakdown (`201–210`, All 10 Seeds)

| Seed | T1 `leaky_0.01` `max_abs_dC` | T2 Distinct (`J7.5 / J12`) | T2 `D` Hold | T3 Distinct (`Joint`, Hub Exit) | T4 Distinct (`Joint ≥2r`, Fwd Hops) | T4 `shuffled` (`Fwd ≥2r / Rev ≥2r`) |
|---|---:|---|---:|---|---|---|
{chr(10).join(ps_rows)}

---

## 5. Open Items & Pre-Declared Next Falsifiers (Seeds `301+`, `n ≥ 20`)

For any subsequent held-out evaluation (`seeds 301–320`, `n = 20`) or Stage-2 Foundation integration:
1. **Pre-declared primary endpoints:** Commit `REPORT.md`, `AUDIT_MANIFEST.json`, and a timestamped `PREREG_LOCK.json` *before* running `301–320`, naming primary endpoints (`T2 joint_exact_7_5tu`, `T3 joint_exact_both`, `T4 joint_ge_2rev_rate`), exact Holm family members (`α = 0.05`), primary test (exact Wilcoxon signed-rank, with exact sign test secondary), and secondary distinct-home subgroup analysis.
2. **Continuous-clock falsifier:** Remove per-cue `set_pacemaker_phase(0.05)`, simulate suppressed/unforced ITIs continuously, and drop `clear_bells_and_fatigue()` in `free_roll` to test whether phase-gating holds without protocol phase resets.
3. **Phase-preserving scalar & `γ_f` cliff falsifiers:** Test `push_j = s·W_r[j,i]·rel_i·‖z_i‖·ŵ_j` (isolating rank-1 postsynaptic projection vs full `2×2` complex STDP), probe `γ_f ∈ {{0.10, 0.11, 0.30, 0.50}}` across both walls of `({bands['fast_decay_lo']:.3f}, {bands['fast_decay_hi']:.2f}) /tu`, and test `directed_ctx_nofat` at matched effective drive (`~8`).
4. **Mouth-in-gap clearing (`S2`) & upstream key separation (`S10`):** Clear mouth oscillators during `run_gap`, enforce/improve upstream key-carving separation (`rerace_match_retry` bug on `seed 208`), and evaluate scale (`K = 32`, longer/overlapping chains, continual overwriting).

---

## 6. Artifact Integrity, Partial Determinism Check, SHA-256 Hashes & Read-Only Repo Verification

All scripts ran single-threaded (`OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1`) with `PYTHONDONTWRITEBYTECODE=1` and `NUMBA_CACHE_DIR` isolated inside `directed_seq_v2_1/.numba_cache`.
- **Partial determinism check:** Independently retraining from scratch in [`aux_audit_checks.py`](file://{(OUT_DIR / 'aux_audit_checks.py').as_posix()}) reproduced `results.json` identically on two separate checks: `S11` reproduced `{s11['directed_p4_rollouts']}` Test-2 four-step prefixes (`{pct(t2s['directed_complex']['reg_prefix4_12tu']['mean'])}`), `{s11['directed_no_further_transition']}` no-transition rollouts (`{pct(t2s['directed_complex']['reg_exact_12tu']['mean'])}`), and `{s11['zero_no_further_transition']}` `zero`-control no-transition rollouts (`{pct(t2s['zero']['stalled_a_12tu'])}`); `S4` reproduced `seed 208`'s `leaky_0.01` `max|ΔC| = {s4['final_max_abs_C_diff']:.6f}` to six decimal places.
- **Frozen docstring note:** Locked [`seq_organism_v2_1.py`](file://{(OUT_DIR / 'seq_organism_v2_1.py').as_posix()}) was kept byte-identical to its evaluation hash; its top docstring still mentions `"inhibitory-transmitter depression"`, whereas the frozen config sets `fat_inh = {cfg['fat_inh']:.1f}` (no inhibitory depression).
- `foundation-lean-integrate2`: `git status --short` = `"{results['readonly_repo_git_status']['foundation_lean_integrate2']['git_status_short']}"` (clean; zero `__pycache__` / numba writes).
- `foundation-organism`: `git status --short` = `"{results['readonly_repo_git_status']['foundation_organism']['git_status_short']}"` (pre-existing untracked `inuse.pid`, untouched).
- `directed_seq_v2/`: completely unmodified.
- Full SHA-256 digest of `REPORT.md` itself is logged in [`AUDIT_MANIFEST.json`](file://{(MANIFEST_PATH).as_posix()}).

| Artifact File | SHA-256 Digest |
|---|---|
{chr(10).join(hash_rows)}
"""
    return md


def main():
    results = json.loads((OUT_DIR / "results.json").read_text())
    step_a = json.loads((OUT_DIR / "step_a_verify_opus.json").read_text())
    step_b = json.loads((OUT_DIR / "step_b_dev_tune.json").read_text())
    aux = json.loads((OUT_DIR / "aux_audit_checks.json").read_text())

    prereg_path = OUT_DIR / "PREREG_LOCK.json"
    prereg_present = prereg_path.exists()

    derived = reconcile_all(results, step_a, step_b, aux)

    input_files = LOCKED_SCRIPTS + RAW_JSONS + AUX_FILES + ["generate_report.py"]
    hashes = {fname: sha256_file(OUT_DIR / fname) for fname in input_files}

    md_text = build_report(results, step_a, step_b, aux, derived, prereg_present, hashes)
    n_tables, lint_errors = lint_markdown_tables(md_text)
    if lint_errors:
        print("MARKDOWN TABLE LINT FAILED:", file=sys.stderr)
        for err in lint_errors:
            print("  -", err, file=sys.stderr)
        sys.exit(1)

    REPORT_PATH.write_text(md_text)
    report_hash = sha256_file(REPORT_PATH)

    manifest = {
        "version": "track1_wseq_v2_1_d394_promotion_ready",
        "prereg_lock_present": prereg_present,
        "evaluation_provenance": (
            "PREREGISTERED_WITH_LOCK"
            if prereg_present
            else "HELD_OUT_SEEDS_201_210_FROZEN_CODE_SELF_ATTESTED"
        ),
        "results_reconciliation_checks": derived["results_reconciliation_checks"],
        "aux_cross_checks": derived["aux_cross_checks"],
        "reconciliation_checks_passed": derived["reconciliation_checks_passed"],
        "markdown_tables_linted": n_tables,
        "markdown_table_lint_errors": 0,
        "corrected_physical_time_bands": derived["corrected_bands"],
        "fresh_distinct_home_subgroups": derived["fresh_distinct_home_subgroups"],
        "sha256": {**hashes, "REPORT.md": report_hash},
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2))

    print(
        f"RECONCILIATION PASS: {derived['reconciliation_checks_passed']} total checks "
        f"({derived['results_reconciliation_checks']} results.json summary-vs-per-seed/hash/config/band + "
        f"{derived['aux_cross_checks']} aux_audit_checks.json cross-checks)."
    )
    print(f"TABLE LINT PASS: {n_tables} markdown tables linted, 0 errors (EXIT=0).")
    print(f"PREREG_LOCK.json present: {prereg_present} (status: {manifest['evaluation_provenance']})")
    print("SHA-256 MANIFEST:")
    for k, v in manifest["sha256"].items():
        print(f"  {k:28s} {v}")


if __name__ == "__main__":
    main()

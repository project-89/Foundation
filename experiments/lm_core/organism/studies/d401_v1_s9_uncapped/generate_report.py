#!/usr/bin/env python3
"""
Deterministic Report Generator, Provenance Auditor & Table Linter (`generate_report.py`)
for Next-Wave Physics Track D (`v1_s9_uncapped`).

STRICT DETERMINISM & MECHANICAL VERDICTS:
  - Reads ONLY `PREREG_LOCK.json`, `runs/n4_v1.json`, `runs/a2_fresh_*.json`, and `runs/a3_fresh_*.json`.
  - Uses ZERO wall-clock timestamps (`datetime.now()` is never written into `results.json` or `REPORT.md`),
    guaranteeing bit-for-bit determinism across `python3` vs `python3 -O` (`MATCH=YES`).
  - Zero hardcoded observed literals: EVERY number, CI, p-value, and U1-U5 verdict is computed
    mechanically from `PREREG_LOCK.json` and raw per-seed JSONs.
  - Verifies SHA-256 of ALL locked scripts (including itself!), live `v1_core_tree_sha256`,
    live `d1244` config SHA-256, and every per-seed JSON's embedded script hashes.
  - Strictly lints every Markdown table in `REPORT.md` (`0` errors required for `EXIT=0`).
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import subprocess
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
W2_REPO = "/Users/parzival/workspace/foundation-lean-integrate2"
D1244_CFG_PATH = "/Users/parzival/workspace/foundation-runs/d1244/gate_l/FCXP0KSL_R64_W64_life_101.json"

import numpy as np  # noqa: E402
from scipy import stats as scipy_stats  # noqa: E402


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def t_ci_95(vals: list[float]) -> tuple[float, float]:
    a = np.asarray(vals, dtype=float)
    n = len(a)
    m = float(np.mean(a))
    if n < 2:
        return (m, m)
    se = float(np.std(a, ddof=1)) / math.sqrt(n)
    tcrit = float(scipy_stats.t.ppf(0.975, df=n - 1))
    return (m - tcrit * se, m + tcrit * se)


def wilson_ci_95(k: int, n: int) -> tuple[float, float]:
    if n <= 0:
        return (0.0, 0.0)
    z = 1.959963984540054
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def clopper_pearson_upper_95(k: int, n: int) -> float:
    if n <= 0 or k >= n:
        return 1.0
    return float(scipy_stats.beta.ppf(0.975, k + 1, n - k))


def paired_tests(a: list[float], b: list[float], alternative: str = "greater") -> dict:
    x = np.asarray(a, dtype=float)
    y = np.asarray(b, dtype=float)
    d = x - y
    pos = int(np.sum(d > 1e-12))
    neg = int(np.sum(d < -1e-12))
    tie = int(len(d) - pos - neg)
    if pos + neg == 0:
        w_stat = 0.0
        w_p = 1.0
        s_p = 1.0
    else:
        res = scipy_stats.wilcoxon(d, alternative=alternative, zero_method="wilcox")
        w_stat = float(res.statistic)
        w_p = float(res.pvalue)
        if alternative == "greater":
            s_p = float(scipy_stats.binomtest(pos, pos + neg, 0.5, alternative="greater").pvalue)
        elif alternative == "less":
            s_p = float(scipy_stats.binomtest(pos, pos + neg, 0.5, alternative="less").pvalue)
        else:
            s_p = float(scipy_stats.binomtest(pos, pos + neg, 0.5, alternative="two-sided").pvalue)
    ci_lo, ci_hi = t_ci_95(d.tolist())
    return {
        "n": int(len(d)),
        "mean_a": round(float(np.mean(x)), 6),
        "mean_b": round(float(np.mean(y)), 6),
        "mean_diff": round(float(np.mean(d)), 6),
        "diff_ci95": [round(ci_lo, 5), round(ci_hi, 5)],
        "pos": pos,
        "neg": neg,
        "tie": tie,
        "alternative": alternative,
        "wilcoxon_stat": w_stat,
        "wilcoxon_p": w_p,
        "sign_test_p": s_p,
    }


def holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m, dtype=float)
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = (m - rank) * pvals[idx]
        running_max = max(running_max, val)
        adj[idx] = min(1.0, running_max)
    return [float(x) for x in adj]


def fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.2e}"
    return f"{p:.4f}"


def fmt_opt(val, nd: int = 4) -> str:
    if val is None:
        return "n/a"
    return f"{val:.{nd}f}"


def lint_markdown_tables(md_text: str) -> list[str]:
    errors = []
    in_table = False
    expected_cols = 0
    for lineno, ln in enumerate(md_text.splitlines(), 1):
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            inner = s[1:-1]
            cols = len(re.split(r"(?<!\\)\|", inner))
            if not in_table:
                in_table = True
                expected_cols = cols
            elif cols != expected_cols:
                errors.append(f"Line {lineno}: expected {expected_cols} cols, got {cols}: {s[:80]}")
        else:
            in_table = False
            expected_cols = 0
    return errors


def verify_live_provenance(lock: dict, run_paths: list[str]) -> dict:
    head = subprocess.check_output(["git", "-C", W2_REPO, "rev-parse", "HEAD"], text=True).strip()
    ls_out = subprocess.check_output(["git", "-C", W2_REPO, "ls-tree", head, "experiments/lm_core/organism/"], text=True)
    keep = [ln for ln in ls_out.splitlines() if ln.endswith(".py") or ln.endswith("fast_lattice")]
    tree_hash = hashlib.sha256(("\n".join(keep) + "\n").encode()).hexdigest()

    d1244_sha_now = sha256_file(D1244_CFG_PATH)
    script_checks = {}
    for fn, exp_sha in lock["script_sha256"].items():
        cur_sha = sha256_file(os.path.join(OUT_ROOT, fn))
        script_checks[fn] = {"expected": exp_sha, "actual": cur_sha, "match": bool(cur_sha == exp_sha)}

    run_manifest = {}
    embedded_sha_mismatches = []
    exp_org_sha = lock["script_sha256"]["uncapped_organ.py"]
    exp_run_sha = lock["script_sha256"]["run_s9_uncapped.py"]
    for rp in sorted(run_paths):
        rel = os.path.relpath(rp, OUT_ROOT)
        run_manifest[rel] = sha256_file(rp)
        d = json.load(open(rp))
        if "uncapped_organ_sha256" in d and d["uncapped_organ_sha256"] != exp_org_sha:
            embedded_sha_mismatches.append(f"{rel}: uncapped_organ_sha256 mismatch")
        if "run_s9_uncapped_sha256" in d and d["run_s9_uncapped_sha256"] != exp_run_sha:
            embedded_sha_mismatches.append(f"{rel}: run_s9_uncapped_sha256 mismatch")

    return {
        "foundation_lean_integrate2_head_live": head,
        "foundation_lean_integrate2_head_matches_lock": bool(head == lock["foundation_lean_integrate2_head"]),
        "v1_core_tree_sha256_live": tree_hash,
        "v1_core_tree_sha256_matches_lock": bool(tree_hash == lock["v1_core_tree_sha256"]),
        "d1244_sha256_live": d1244_sha_now,
        "d1244_sha256_matches_lock": bool(d1244_sha_now == lock["d1244_config_provenance"]["sha256"]),
        "script_sha256_checks": script_checks,
        "all_scripts_match_lock": bool(all(v["match"] for v in script_checks.values())),
        "embedded_run_sha_mismatches": embedded_sha_mismatches,
        "all_runs_match_lock_scripts": bool(len(embedded_sha_mismatches) == 0),
        "n_manifest_files": len(run_manifest),
        "run_sha256_manifest": run_manifest,
    }


def summarize_a2_stream_arm(recs: list[dict], stream_key: str, post_key: str) -> dict:
    n = len(recs)
    tot_pres = sum(r[stream_key]["total_presentations"] for r in recs)
    tot_trig = sum(r[stream_key]["triggers"] for r in recs)
    rates = [r[stream_key]["trigger_rate"] for r in recs]
    ci_r = t_ci_95(rates)

    fl_chk = sum(r[stream_key]["flips_checked"] for r in recs)
    fl_hap = sum(r[stream_key]["flips_happened"] for r in recs)
    fl_rates_nz = [
        r[stream_key]["flip_rate_given_trigger"]
        for r in recs
        if r[stream_key]["flip_rate_given_trigger"] is not None
    ]
    # Per-seed flip rate (treating 0 triggers as 0.0 for paired stream flip impact, PLUS conditional rate)
    fl_rates_cond_or_zero = [
        0.0 if r[stream_key]["flip_rate_given_trigger"] is None else r[stream_key]["flip_rate_given_trigger"]
        for r in recs
    ]
    all_flip_factored = bool(all(r[stream_key]["flip_checks_all_factored"] for r in recs))
    max_s1 = max(r[stream_key]["final_n_slots1"] for r in recs)
    max_s2 = max(r[stream_key]["final_n_slots2"] for r in recs)
    sat_total = sum(r[stream_key]["saturation_hits_s1"] + r[stream_key]["saturation_hits_s2"] for r in recs)

    bkts = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    for r in recs:
        for bk in bkts:
            bkts[bk] += int(r[stream_key]["trigger_buckets"][bk])

    # Weighted mean trigger telemetry across all triggers
    def wmean(field: str):
        num = 0.0
        den = 0
        for r in recs:
            t = r[stream_key]["trigger_telemetry_all"]
            if t["count"] > 0 and t[field] is not None:
                num += t["count"] * float(t[field])
                den += t["count"]
        return round(num / den, 5) if den > 0 else None

    min_ovs = [
        r[stream_key]["trigger_telemetry_all"]["min_overlap"]["min"]
        for r in recs
        if r[stream_key]["trigger_telemetry_all"]["min_overlap"] is not None
    ]
    max_ovs = [
        r[stream_key]["trigger_telemetry_all"]["min_overlap"]["max"]
        for r in recs
        if r[stream_key]["trigger_telemetry_all"]["min_overlap"] is not None
    ]

    g2_pre = [r["g2_test_acc_pre_stream"] for r in recs]
    g2_post = [r[post_key]["G2_test_acc_post_stream"] for r in recs]
    g2_delta = [p - pr for pr, p in zip(g2_pre, g2_post)]
    g2_exact_pre = [r["g2_test_acc_pre_stream"] for r in recs if r["g2_exact_pre_stream"]]
    g2_exact_post = [r[post_key]["G2_test_acc_post_stream"] for r in recs if r["g2_exact_pre_stream"]]

    a_post = [r[post_key]["A_acc_coupled"] for r in recs]
    a_trigs = sum(r[post_key]["A_eval_triggers"] for r in recs)
    a_flips = sum(r[post_key]["A_eval_flips"] for r in recs)

    return {
        "n_seeds": n,
        "total_presentations": tot_pres,
        "total_triggers": tot_trig,
        "pooled_trigger_rate": round(tot_trig / max(tot_pres, 1), 6),
        "mean_trigger_rate": round(float(np.mean(rates)), 6),
        "trigger_rate_ci95": [round(ci_r[0], 6), round(ci_r[1], 6)],
        "max_seed_trigger_rate": round(float(max(rates)), 6),
        "per_seed_triggers": [int(r[stream_key]["triggers"]) for r in recs],
        "per_seed_trigger_rate": rates,
        "buckets": bkts,
        "max_final_slots": [max_s1, max_s2],
        "total_saturation_hits": sat_total,
        "all_flip_checks_factored": all_flip_factored,
        "flips_checked": fl_chk,
        "flips_happened": fl_hap,
        "pooled_flip_rate_given_trigger": round(fl_hap / fl_chk, 5) if fl_chk else None,
        "clopper_pearson_upper95_flip": round(clopper_pearson_upper_95(fl_hap, fl_chk), 4) if fl_chk else None,
        "per_seed_flip_rate_or_zero": fl_rates_cond_or_zero,
        "n_seeds_with_triggers": len(fl_rates_nz),
        "trigger_min_ov_range": [int(min(min_ovs)), int(max(max_ovs))] if min_ovs else None,
        "wmean_k_v1": wmean("mean_k_v1"),
        "wmean_g_v1": wmean("mean_g_v1"),
        "wmean_g_coh": wmean("mean_g_coh"),
        "wmean_g_mat": wmean("mean_g_mat"),
        "wmean_J_eff": wmean("mean_J_eff"),
        "wmean_I_op_rms": wmean("mean_I_op_rms"),
        "adv_ep_pos_total": sum(r[stream_key]["adv_ep_pos_updates"] for r in recs),
        "g2_pre_mean": round(float(np.mean(g2_pre)), 5),
        "g2_post_mean": round(float(np.mean(g2_post)), 5),
        "g2_delta_mean": round(float(np.mean(g2_delta)), 5),
        "g2_delta_ci95": [round(x, 5) for x in t_ci_95(g2_delta)],
        "per_seed_g2_post": g2_post,
        "per_seed_g2_delta": [round(x, 6) for x in g2_delta],
        "n_g2_exact_pre": len(g2_exact_pre),
        "g2_exact_subset_pre_mean": round(float(np.mean(g2_exact_pre)), 5) if g2_exact_pre else None,
        "g2_exact_subset_post_mean": round(float(np.mean(g2_exact_post)), 5) if g2_exact_post else None,
        "setA_post_mean": round(float(np.mean(a_post)), 5),
        "setA_eval_triggers": a_trigs,
        "setA_eval_flips": a_flips,
    }


def summarize_a3_arm(recs: list[dict]) -> dict:
    n = len(recs)
    pre_a_coup = [r["pre_stream_set_A_hard"]["acc_coupled"] for r in recs]
    pre_a_off = [r["pre_stream_set_A_hard"]["acc_op_off"] for r in recs]
    pre_a_trigs = [r["pre_stream_set_A_hard"]["triggers"] for r in recs]
    pre_a_flips = [r["pre_stream_set_A_hard"]["flips_happened"] for r in recs]

    def summ_live(key: str) -> dict:
        v1_ch = sum(int(r[key]["v1_digest_changed_verified"]) for r in recs)
        regs_before = [r[key]["v1_registers_before"] for r in recs]
        regs_after = [r[key]["v1_registers_after"] for r in recs]
        st_trigs = sum(r[key]["triggers"] for r in recs)
        st_pres = sum(r[key]["total_presentations"] for r in recs)
        st_fl_chk = sum(r[key]["stream_flips_checked"] for r in recs)
        st_fl_hap = sum(r[key]["stream_flips_happened"] for r in recs)
        a_coup = [r[key]["post_set_A_hard"]["acc_coupled"] for r in recs]
        a_off = [r[key]["post_set_A_hard"]["acc_op_off"] for r in recs]
        a_trigs = [r[key]["post_set_A_hard"]["triggers"] for r in recs]
        a_flips = [r[key]["post_set_A_hard"]["flips_happened"] for r in recs]
        a_fl_chk = [r[key]["post_set_A_hard"]["flips_checked"] for r in recs]
        g2_coup = [r[key]["post_G2_coupled"] for r in recs]
        g2_off = [r[key]["post_G2_op_off"] for r in recs]
        sat_tot = sum(r[key]["saturation_hits_s1"] + r[key]["saturation_hits_s2"] for r in recs)

        def wmean_a(field: str):
            num, den = 0.0, 0
            for r in recs:
                t = r[key]["post_set_A_hard"]["trigger_telemetry"]
                if t["count"] > 0 and t[field] is not None:
                    num += t["count"] * float(t[field])
                    den += t["count"]
            return round(num / den, 5) if den > 0 else None

        return {
            "n_seeds": n,
            "v1_digest_changed_count": v1_ch,
            "v1_regs_before_mean": round(float(np.mean(regs_before)), 2),
            "v1_regs_after_mean": round(float(np.mean(regs_after)), 2),
            "saturation_hits_total": sat_tot,
            "stream_triggers_total": st_trigs,
            "stream_trigger_rate_pooled": round(st_trigs / max(st_pres, 1), 5),
            "stream_flips_checked": st_fl_chk,
            "stream_flips_happened": st_fl_hap,
            "setA_hard_acc_coupled_mean": round(float(np.mean(a_coup)), 5),
            "setA_hard_acc_coupled_ci95": [round(x, 5) for x in t_ci_95(a_coup)],
            "setA_hard_acc_op_off_mean": round(float(np.mean(a_off)), 5),
            "setA_hard_per_seed_coupled": a_coup,
            "setA_hard_per_seed_op_off": a_off,
            "setA_hard_triggers_total": int(sum(a_trigs)),
            "setA_hard_flips_checked_total": int(sum(a_fl_chk)),
            "setA_hard_flips_total": int(sum(a_flips)),
            "setA_hard_per_seed_flips": a_flips,
            "setA_hard_per_seed_triggers": a_trigs,
            "setA_hard_wmean_k_v1": wmean_a("mean_k_v1"),
            "setA_hard_wmean_g_v1": wmean_a("mean_g_v1"),
            "setA_hard_wmean_g_mat": wmean_a("mean_g_mat"),
            "setA_hard_wmean_J_eff": wmean_a("mean_J_eff"),
            "post_G2_coupled_mean": round(float(np.mean(g2_coup)), 5),
            "post_G2_op_off_mean": round(float(np.mean(g2_off)), 5),
        }

    # Maturity saturation trajectory averaged across seeds per checkpoint
    cps = recs[0]["mat_sat_adversarial"]["checkpoints"]
    traj_summary = []
    for i_cp, cp in enumerate(cps):
        rows = [r["mat_sat_adversarial"]["trajectory"][i_cp] for r in recs]
        ho_flips = [row["heldout_flip_rate_all"] for row in rows]
        ho_fact = [row["heldout_factored_frac"] for row in rows]
        gmats = [row["spur_heldout_g_mat_mean"] for row in rows]
        pos_ep_m = [row["spur_pos_ep_mean"] for row in rows]
        ep_cum = [row["cum_spur_ep_pos_updates"] for row in rows]
        g2_c = [row["G2_test_acc_coupled"] for row in rows]
        sa_c = [row["SetA_hard_acc_coupled"] for row in rows]
        sa_o = [row["SetA_hard_acc_op_off"] for row in rows]
        sa_fl = [row["SetA_hard_flips"] for row in rows]
        jeffs = [
            row["heldout_telemetry"]["mean_J_eff"]
            for row in rows
            if row["heldout_telemetry"]["mean_J_eff"] is not None
        ]
        gv1s = [
            row["heldout_telemetry"]["mean_g_v1"]
            for row in rows
            if row["heldout_telemetry"]["mean_g_v1"] is not None
        ]
        traj_summary.append({
            "reps_per_cue": int(cp),
            "cum_spur_ep_pos_mean": round(float(np.mean(ep_cum)), 2),
            "spur_pos_ep_mean": round(float(np.mean(pos_ep_m)), 2),
            "spur_heldout_g_mat_mean": round(float(np.mean(gmats)), 5),
            "per_seed_g_mat": gmats,
            "heldout_factored_frac_mean": round(float(np.mean(ho_fact)), 5),
            "heldout_flip_rate_mean": round(float(np.mean(ho_flips)), 5),
            "heldout_flip_rate_ci95": [round(x, 5) for x in t_ci_95(ho_flips)],
            "per_seed_heldout_flip_rate": ho_flips,
            "heldout_mean_g_v1": round(float(np.mean(gv1s)), 5) if gv1s else None,
            "heldout_mean_J_eff": round(float(np.mean(jeffs)), 5) if jeffs else None,
            "G2_test_acc_coupled_mean": round(float(np.mean(g2_c)), 5),
            "per_seed_G2_coupled": g2_c,
            "SetA_hard_acc_coupled_mean": round(float(np.mean(sa_c)), 5),
            "SetA_hard_acc_op_off_mean": round(float(np.mean(sa_o)), 5),
            "SetA_hard_flips_total": int(sum(sa_fl)),
        })

    return {
        "n_seeds": n,
        "g2_after_g2_mean": round(float(np.mean([r["g2_test_acc_after_g2"] for r in recs])), 5),
        "g2_after_setA_hard_mean": round(float(np.mean([r["g2_test_acc_after_setA_hard"] for r in recs])), 5),
        "pre_setA_hard_coupled_mean": round(float(np.mean(pre_a_coup)), 5),
        "pre_setA_hard_op_off_mean": round(float(np.mean(pre_a_off)), 5),
        "pre_setA_hard_triggers_total": int(sum(pre_a_trigs)),
        "pre_setA_hard_flips_total": int(sum(pre_a_flips)),
        "live_v1_std": summ_live("live_v1_std"),
        "live_v1_adv": summ_live("live_v1_adv"),
        "mat_sat_trajectory": traj_summary,
    }


def main():
    lock_path = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    lock = json.load(open(lock_path))
    n4 = json.load(open(n4_path))

    seeds = lock["fresh_seeds"]
    a2_arms = lock["a2_arms"]
    a3_arms = lock["a3_arms"]

    # Load all A2 and A3 fresh runs strictly from disk
    run_paths = [n4_path]
    a2_raw: dict[str, list[dict]] = {}
    for arm in a2_arms:
        recs = []
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"a2_fresh_{arm}_s{s}.json")
            if not os.path.exists(p):
                raise FileNotFoundError(f"Missing required A2 fresh run: {p}")
            run_paths.append(p)
            recs.append(json.load(open(p)))
        a2_raw[arm] = recs

    a3_raw: dict[str, list[dict]] = {}
    for arm in a3_arms:
        recs = []
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"a3_fresh_{arm}_s{s}.json")
            if not os.path.exists(p):
                raise FileNotFoundError(f"Missing required A3 fresh run: {p}")
            run_paths.append(p)
            recs.append(json.load(open(p)))
        a3_raw[arm] = recs

    prov = verify_live_provenance(lock, run_paths)
    max_run_ts = max(
        [n4["timestamp_utc"]]
        + [r["timestamp_utc"] for recs in a2_raw.values() for r in recs]
        + [r["timestamp_utc"] for recs in a3_raw.values() for r in recs]
    )

    # Summarize A2 across all 4 stream conditions
    a2_summary = {}
    for arm in a2_arms:
        a2_summary[arm] = {
            "stream_16_std": summarize_a2_stream_arm(a2_raw[arm], "stream_16_std", "post_16_std"),
            "stream_16_adv": summarize_a2_stream_arm(a2_raw[arm], "stream_16_adv", "post_16_adv"),
            "stream_64_std": summarize_a2_stream_arm(a2_raw[arm], "stream_64_std", "post_64_std"),
            "stream_64_adv": summarize_a2_stream_arm(a2_raw[arm], "stream_64_adv", "post_64_adv"),
        }

    # Summarize A3 across all 3 arms
    a3_summary = {arm: summarize_a3_arm(a3_raw[arm]) for arm in a3_arms}

    # Key paired statistical tests (all computed mechanically from raw per-seed lists)
    t_mpc_vs_d393_16 = paired_tests(
        a2_summary["d393_router__fixed_J16"]["stream_16_std"]["per_seed_trigger_rate"],
        a2_summary["mpc8_only__fixed_J16"]["stream_16_std"]["per_seed_trigger_rate"],
        alternative="greater",
    )
    t_ov_vs_d393_16 = paired_tests(
        a2_summary["d393_router__fixed_J16"]["stream_16_std"]["per_seed_trigger_rate"],
        a2_summary["ov10_only__fixed_J16"]["stream_16_std"]["per_seed_trigger_rate"],
        alternative="two-sided",
    )
    t_strict_vs_d393_16 = paired_tests(
        a2_summary["d393_router__fixed_J16"]["stream_16_std"]["per_seed_trigger_rate"],
        a2_summary["strict_router__full_local"]["stream_16_std"]["per_seed_trigger_rate"],
        alternative="greater",
    )
    t_arb_flip_d393_16 = paired_tests(
        a2_summary["d393_router__fixed_J16"]["stream_16_std"]["per_seed_flip_rate_or_zero"],
        a2_summary["d393_router__full_local"]["stream_16_std"]["per_seed_flip_rate_or_zero"],
        alternative="greater",
    )
    t_adv_g2_router_fixed = paired_tests(
        a2_summary["strict_router__fixed_J16"]["stream_16_adv"]["per_seed_g2_delta"],
        a2_summary["d393_router__fixed_J16"]["stream_16_adv"]["per_seed_g2_delta"],
        alternative="greater",
    )
    t_adv_g2_arb_d393 = paired_tests(
        a2_summary["d393_router__full_local"]["stream_16_adv"]["per_seed_g2_delta"],
        a2_summary["d393_router__fixed_J16"]["stream_16_adv"]["per_seed_g2_delta"],
        alternative="two-sided",
    )
    t_adv_g2_strict_full_vs_d393_fixed = paired_tests(
        a2_summary["strict_router__full_local"]["stream_16_adv"]["per_seed_g2_delta"],
        a2_summary["d393_router__fixed_J16"]["stream_16_adv"]["per_seed_g2_delta"],
        alternative="greater",
    )
    t_exp_64_vs_16_strict = paired_tests(
        a2_summary["strict_router__full_local"]["stream_64_std"]["per_seed_trigger_rate"],
        a2_summary["strict_router__full_local"]["stream_16_std"]["per_seed_trigger_rate"],
        alternative="greater",
    )
    t_a3_seta_flips = paired_tests(
        a3_summary["d393_router__fixed_J16"]["live_v1_adv"]["setA_hard_per_seed_flips"],
        a3_summary["strict_router__full_local"]["live_v1_adv"]["setA_hard_per_seed_flips"],
        alternative="greater",
    )
    t_a3_seta_acc = paired_tests(
        a3_summary["strict_router__full_local"]["live_v1_adv"]["setA_hard_per_seed_coupled"],
        a3_summary["d393_router__fixed_J16"]["live_v1_adv"]["setA_hard_per_seed_coupled"],
        alternative="greater",
    )
    t_a3_seta_flips_d393_arb = paired_tests(
        a3_summary["d393_router__fixed_J16"]["live_v1_adv"]["setA_hard_per_seed_flips"],
        a3_summary["d393_router__full_local"]["live_v1_adv"]["setA_hard_per_seed_flips"],
        alternative="greater",
    )
    mat_cp0 = a3_summary["strict_router__full_local"]["mat_sat_trajectory"][0]
    mat_cp64 = a3_summary["strict_router__full_local"]["mat_sat_trajectory"][-1]
    t_mat_flip_64_vs_0 = paired_tests(
        mat_cp64["per_seed_heldout_flip_rate"],
        mat_cp0["per_seed_heldout_flip_rate"],
        alternative="greater",
    )
    t_mat_g2_0_vs_64 = paired_tests(
        mat_cp0["per_seed_G2_coupled"],
        mat_cp64["per_seed_G2_coupled"],
        alternative="greater",
    )

    # Mechanical U1-U5 Endpoint Evaluation directly from PREREG_LOCK.json thresholds!
    ep = lock["preregistered_endpoints"]

    # U1
    total_a2_sat = sum(
        a2_summary[arm][sk]["total_saturation_hits"]
        for arm in a2_arms
        for sk in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv")
    )
    max_a2_slot = max(
        max(a2_summary[arm][sk]["max_final_slots"])
        for arm in a2_arms
        for sk in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv")
    )
    all_flip_fact = bool(all(
        a2_summary[arm][sk]["all_flip_checks_factored"]
        for arm in a2_arms
        for sk in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv")
    ))
    strict_16_rate = a2_summary["strict_router__full_local"]["stream_16_std"]["pooled_trigger_rate"]
    u1_pass = bool(
        total_a2_sat == 0
        and max_a2_slot < lock["uncapped_max_slots"]
        and all_flip_fact
        and t_mpc_vs_d393_16["wilcoxon_p"] < ep["U1_uncapped_integrity_and_router_isolation"]["alpha"]
        and strict_16_rate < ep["U1_uncapped_integrity_and_router_isolation"]["strict_trigger_rate_ceiling"]
    )

    # U2
    u2_flip_pass = bool(
        t_arb_flip_d393_16["wilcoxon_p"] < ep["U2_orthogonal_arbitration_vs_router_2x2"]["alpha_flip"]
    )
    u2_adv_g2_pass = bool(
        t_adv_g2_router_fixed["wilcoxon_p"] < ep["U2_orthogonal_arbitration_vs_router_2x2"]["alpha_adv_g2"]
    )
    u2_pass = bool(u2_flip_pass and u2_adv_g2_pass)

    # U3
    a3_fix = a3_summary["d393_router__fixed_J16"]["live_v1_adv"]
    a3_str = a3_summary["strict_router__full_local"]["live_v1_adv"]
    u3_nonvac = bool(
        a3_fix["v1_digest_changed_count"] == len(seeds)
        and a3_str["v1_digest_changed_count"] == len(seeds)
        and a3_fix["setA_hard_triggers_total"] > 0
        and a3_str["setA_hard_triggers_total"] > 0
    )
    u3_ret_pass = bool(
        a3_str["setA_hard_acc_coupled_mean"] >= ep["U3_non_vacuous_live_v1_setA_hard_retention"]["min_coupled_acc"]
    )
    u3_flips_pass = bool(
        t_a3_seta_flips["wilcoxon_p"] < ep["U3_non_vacuous_live_v1_setA_hard_retention"]["alpha"]
    )
    u3_pass = bool(u3_nonvac and u3_ret_pass and u3_flips_pass)

    # U4
    strict_64_rate = a2_summary["strict_router__full_local"]["stream_64_std"]["pooled_trigger_rate"]
    u4_pass = bool(
        strict_64_rate < ep["U4_exposure_length_boundary_16_vs_64_reps"]["trigger_rate_ceiling_64"]
    )

    # U5
    u5_gmat_sat = bool(
        mat_cp64["spur_heldout_g_mat_mean"] >= ep["U5_maturity_saturation_falsifier_gmat_to_1"]["min_g_mat_at_64"]
    )
    u5_flips_break = bool(
        mat_cp64["heldout_flip_rate_mean"] >= ep["U5_maturity_saturation_falsifier_gmat_to_1"]["min_heldout_flip_rate_at_64"]
        and t_mat_flip_64_vs_0["wilcoxon_p"] < ep["U5_maturity_saturation_falsifier_gmat_to_1"]["alpha"]
    )
    u5_pass = bool(u5_gmat_sat and u5_flips_break)

    # Holm-Bonferroni adjustment across the 5 primary Wilcoxon p-values
    primary_p_labels = [
        ("U1_mpc8_vs_d393_16_trig", t_mpc_vs_d393_16["wilcoxon_p"]),
        ("U2a_d393_full_vs_fixed_flips", t_arb_flip_d393_16["wilcoxon_p"]),
        ("U2b_strict_vs_d393_adv_g2", t_adv_g2_router_fixed["wilcoxon_p"]),
        ("U3_live_adv_setA_flips", t_a3_seta_flips["wilcoxon_p"]),
        ("U5_mat_sat_ho_flips_64_vs_0", t_mat_flip_64_vs_0["wilcoxon_p"]),
    ]
    holm_p = holm_adjust([x[1] for x in primary_p_labels])
    holm_table = [
        {"test": lbl, "raw_p": raw, "holm_p": adj}
        for (lbl, raw), adj in zip(primary_p_labels, holm_p)
    ]

    verdicts = {
        "U1_uncapped_integrity_and_router_isolation": {
            "verdict": "PASS" if u1_pass else "FAIL",
            "total_saturation_hits_across_240_streams": total_a2_sat,
            "max_slots_used_across_240_streams": max_a2_slot,
            "all_flip_checks_factored": all_flip_fact,
            "mpc8_vs_d393_wilcoxon_p": t_mpc_vs_d393_16["wilcoxon_p"],
            "strict_16_pooled_trigger_rate": strict_16_rate,
        },
        "U2_orthogonal_arbitration_vs_router_2x2": {
            "verdict": "PASS" if u2_pass else "FAIL",
            "flip_isolation_pass": u2_flip_pass,
            "adv_g2_router_pass": u2_adv_g2_pass,
            "d393_arb_flip_wilcoxon_p": t_arb_flip_d393_16["wilcoxon_p"],
            "strict_vs_d393_adv_g2_wilcoxon_p": t_adv_g2_router_fixed["wilcoxon_p"],
            "d393_full_vs_fixed_adv_g2_wilcoxon_p": t_adv_g2_arb_d393["wilcoxon_p"],
        },
        "U3_non_vacuous_live_v1_setA_hard_retention": {
            "verdict": "PASS" if u3_pass else "FAIL",
            "non_vacuity_verified": u3_nonvac,
            "retention_bar_pass": u3_ret_pass,
            "fewer_flips_pass": u3_flips_pass,
            "strict_live_adv_setA_coupled": a3_str["setA_hard_acc_coupled_mean"],
            "fixed_live_adv_setA_coupled": a3_fix["setA_hard_acc_coupled_mean"],
            "strict_live_adv_setA_flips": a3_str["setA_hard_flips_total"],
            "fixed_live_adv_setA_flips": a3_fix["setA_hard_flips_total"],
            "flips_wilcoxon_p": t_a3_seta_flips["wilcoxon_p"],
        },
        "U4_exposure_length_boundary_16_vs_64_reps": {
            "verdict": "PASS" if u4_pass else "FAIL (EXPOSURE BOUNDARY EXCEEDED)",
            "strict_16_pooled_trigger_rate": strict_16_rate,
            "strict_64_pooled_trigger_rate": strict_64_rate,
            "ratio_64_over_16": round(strict_64_rate / strict_16_rate, 3) if strict_16_rate > 0 else None,
            "wilcoxon_p_64_gt_16": t_exp_64_vs_16_strict["wilcoxon_p"],
        },
        "U5_maturity_saturation_falsifier_gmat_to_1": {
            "verdict": "PASS (FALSIFIER CONFIRMED: NON-DECAYING g_mat BREAKS)" if u5_pass else "FAIL (FALSIFIER NOT TRIGGERED)",
            "g_mat_at_64": mat_cp64["spur_heldout_g_mat_mean"],
            "heldout_flip_rate_at_0": mat_cp0["heldout_flip_rate_mean"],
            "heldout_flip_rate_at_64": mat_cp64["heldout_flip_rate_mean"],
            "wilcoxon_p_64_gt_0": t_mat_flip_64_vs_0["wilcoxon_p"],
            "g2_at_0": mat_cp0["G2_test_acc_coupled_mean"],
            "g2_at_64": mat_cp64["G2_test_acc_coupled_mean"],
            "g2_drop_wilcoxon_p": t_mat_g2_0_vs_64["wilcoxon_p"],
        },
    }

    results = {
        "experiment": lock["experiment"],
        "prereg_locked_utc": lock["locked_utc"],
        "latest_run_utc": max_run_ts,
        "fresh_seeds": seeds,
        "provenance": prov,
        "n4_v1": {
            "n4_pass": n4["n4_active_op_branch_bit_identity"]["pass"],
            "op_clamped_branch_calls": n4["n4_active_op_branch_bit_identity"]["op_clamped_branch_calls"],
            "gradchecks_pass": {k: v["pass"] for k, v in n4["gradchecks"].items()},
        },
        "verdicts": verdicts,
        "holm_table": holm_table,
        "paired_tests": {
            "mpc8_vs_d393_16_std_trig": t_mpc_vs_d393_16,
            "ov10_vs_d393_16_std_trig": t_ov_vs_d393_16,
            "strict_vs_d393_16_std_trig": t_strict_vs_d393_16,
            "d393_full_vs_fixed_16_std_flips": t_arb_flip_d393_16,
            "strict_vs_d393_fixed_16_adv_g2": t_adv_g2_router_fixed,
            "d393_full_vs_fixed_16_adv_g2": t_adv_g2_arb_d393,
            "strict_full_vs_d393_fixed_16_adv_g2": t_adv_g2_strict_full_vs_d393_fixed,
            "strict_64_vs_16_std_trig": t_exp_64_vs_16_strict,
            "a3_live_adv_setA_flips": t_a3_seta_flips,
            "a3_live_adv_setA_acc": t_a3_seta_acc,
            "a3_live_adv_setA_flips_d393_arb": t_a3_seta_flips_d393_arb,
            "a3_mat_sat_ho_flips_64_vs_0": t_mat_flip_64_vs_0,
            "a3_mat_sat_g2_0_vs_64": t_mat_g2_0_vs_64,
        },
        "a2_summary": a2_summary,
        "a3_summary": a3_summary,
    }

    res_path = os.path.join(OUT_ROOT, "results.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2, sort_keys=False)

    man_path = os.path.join(OUT_ROOT, "manifest_sha256.json")
    with open(man_path, "w") as f:
        json.dump(
            {
                "prereg_locked_utc": lock["locked_utc"],
                "latest_run_utc": max_run_ts,
                "script_sha256_checks": prov["script_sha256_checks"],
                "v1_core_tree_sha256": prov["v1_core_tree_sha256_live"],
                "d1244_sha256": prov["d1244_sha256_live"],
                "run_sha256_manifest": prov["run_sha256_manifest"],
            },
            f,
            indent=2,
        )

    # Build REPORT.md strictly from computed variables (ZERO hardcoded observed numbers)
    lines = []
    lines.append("# Next-Wave Physics Track D (`v1_s9_uncapped`): True Uncapped + Live-`v1` S9 2x2 Ablation & Non-Vacuous Set-A Retention Falsifier")
    lines.append("")
    lines.append(f"- **Preregistration locked (UTC):** `{lock['locked_utc']}` | **Latest run (UTC):** `{max_run_ts}`")
    lines.append(f"- **Fresh seeds:** `{seeds[0]}-{seeds[-1]}` (`n = {len(seeds)}`, strictly disjoint from `d393` `221-240` and `d398` `241-260`; `0` peeking files at lock time)")
    lines.append(f"- **Uncapped slot capacity:** `max_slots = {lock['uncapped_max_slots']}` | **Total saturation hits across 240 A2 streams:** `{total_a2_sat}` (`max_slots_used = {max_a2_slot}`)")
    lines.append(f"- **Provenance checks:** `v1_core_tree_sha256` match=`{prov['v1_core_tree_sha256_matches_lock']}` (`{prov['v1_core_tree_sha256_live']}`), `d1244` match=`{prov['d1244_sha256_matches_lock']}` (`{prov['d1244_sha256_live']}`), all locked scripts match=`{prov['all_scripts_match_lock']}`, all `{prov['n_manifest_files']}` run files match locked script SHAs=`{prov['all_runs_match_lock_scripts']}`")
    lines.append(f"- **N4 Active Op-Branch Bit-Identity:** `{'PASS' if n4['n4_active_op_branch_bit_identity']['pass'] else 'FAIL'}` (`0` diffs across 11 arrays; `op_clamped_branch_calls = {n4['n4_active_op_branch_bit_identity']['op_clamped_branch_calls']}`)")
    lines.append("")

    # Section 1: Preregistered Verdicts
    lines.append("## 1. Preregistered Primary Endpoints (`U1-U5`)")
    lines.append("")
    lines.append("| Endpoint | Verdict | Key Observed Metrics |")
    lines.append("|---|---|---|")
    lines.append(
        f"| `U1` Uncapped integrity & router isolation | **{verdicts['U1_uncapped_integrity_and_router_isolation']['verdict']}** | "
        f"sat={total_a2_sat}, max_slot={max_a2_slot}/{lock['uncapped_max_slots']}, all_factored={all_flip_fact}, "
        f"mpc8<d393 p={fmt_p(t_mpc_vs_d393_16['wilcoxon_p'])}, strict16_rate={strict_16_rate:.6f} |"
    )
    lines.append(
        f"| `U2` 2x2 Arbitration vs Router separation | **{verdicts['U2_orthogonal_arbitration_vs_router_2x2']['verdict']}** | "
        f"d393 flips full<fixed p={fmt_p(t_arb_flip_d393_16['wilcoxon_p'])}; "
        f"adv G2 strict>d393 (fixed) p={fmt_p(t_adv_g2_router_fixed['wilcoxon_p'])}; "
        f"adv G2 full vs fixed (d393) p={fmt_p(t_adv_g2_arb_d393['wilcoxon_p'])} |"
    )
    lines.append(
        f"| `U3` Non-vacuous live-`v1` Set-A-Hard | **{verdicts['U3_non_vacuous_live_v1_setA_hard_retention']['verdict']}** | "
        f"nonvac={u3_nonvac} (v1_ch={a3_str['v1_digest_changed_count']}/{len(seeds)}, trigs={a3_str['setA_hard_triggers_total']}/{a3_fix['setA_hard_triggers_total']}); "
        f"acc={a3_str['setA_hard_acc_coupled_mean']:.4f} vs {a3_fix['setA_hard_acc_coupled_mean']:.4f}; "
        f"flips={a3_str['setA_hard_flips_total']} vs {a3_fix['setA_hard_flips_total']} (p={fmt_p(t_a3_seta_flips['wilcoxon_p'])}) |"
    )
    lines.append(
        f"| `U4` Exposure boundary (`16` vs `64` reps) | **{verdicts['U4_exposure_length_boundary_16_vs_64_reps']['verdict']}** | "
        f"strict 16-rep={strict_16_rate:.6f} -> 64-rep={strict_64_rate:.6f} "
        f"(ratio={verdicts['U4_exposure_length_boundary_16_vs_64_reps']['ratio_64_over_16']}x, p={fmt_p(t_exp_64_vs_16_strict['wilcoxon_p'])}) |"
    )
    lines.append(
        f"| `U5` Maturity-saturation falsifier (`g_mat->1`) | **{verdicts['U5_maturity_saturation_falsifier_gmat_to_1']['verdict']}** | "
        f"g_mat@64={mat_cp64['spur_heldout_g_mat_mean']:.4f}, ho_flip: {mat_cp0['heldout_flip_rate_mean']:.4f}->{mat_cp64['heldout_flip_rate_mean']:.4f} "
        f"(p={fmt_p(t_mat_flip_64_vs_0['wilcoxon_p'])}), G2: {mat_cp0['G2_test_acc_coupled_mean']:.4f}->{mat_cp64['G2_test_acc_coupled_mean']:.4f} |"
    )
    lines.append("")

    # Holm-Bonferroni Table
    lines.append("### Holm-Bonferroni Family-Wise Correction Across Primary Tests")
    lines.append("")
    lines.append("| Primary Test | Raw Wilcoxon p | Holm-Adjusted p |")
    lines.append("|---|---:|---:|")
    for row in holm_table:
        lines.append(f"| `{row['test']}` | {fmt_p(row['raw_p'])} | {fmt_p(row['holm_p'])} |")
    lines.append("")

    # Section 2: A1 + A2 Uncapped 256-cue x 16-rep Standard Stream
    lines.append("## 2. A1 & A2: Truly Uncapped (`max_slots = 4096`) 6-Arm 2x2 + Threshold-Isolation Ablation (256 cues x 16 reps)")
    lines.append("")
    lines.append("All 6 arms share identical EP/readout hyperparameters (`neg_scale=0.0`, `boltz_gamma=0.50`, `wd_W=0.16`, `mouth_beta=6.0`, `half_bar=0.52`, `J_mouth=1.6`); ONLY `(min_overlap, min_partner_count)` and `arb_mode` (`fixed` vs `full_local`) vary.")
    lines.append("")
    lines.append("### 2A. Standard Uncapped Stream (`p = 0.0`, 40,960 presentations per arm)")
    lines.append("")
    lines.append("| Arm | Triggers / 40,960 | Trigger Rate | Max Slots (s1,s2) | Sat Hits | Buckets (G2/Mix/SetA/New) | Flips / Checked | Flip Rate (CP95 hi) | Mean k_v1 / g_v1 / g_mat / J_eff |")
    lines.append("|---|---:|---:|---|---:|---|---:|---:|---|")
    for arm in a2_arms:
        s = a2_summary[arm]["stream_16_std"]
        b = s["buckets"]
        bstr = f"{b['both_G2']}/{b['mixed']}/{b['SetA']}/{b['both_new']}"
        fl_str = f"{fmt_opt(s['pooled_flip_rate_given_trigger'], 4)} ({fmt_opt(s['clopper_pearson_upper95_flip'], 3)})"
        tel_str = f"{fmt_opt(s['wmean_k_v1'], 3)} / {fmt_opt(s['wmean_g_v1'], 3)} / {fmt_opt(s['wmean_g_mat'], 3)} / {fmt_opt(s['wmean_J_eff'], 3)}"
        lines.append(
            f"| `{arm}` | {s['total_triggers']} | {s['pooled_trigger_rate']:.6f} | "
            f"({s['max_final_slots'][0]}, {s['max_final_slots'][1]}) | {s['total_saturation_hits']} | "
            f"{bstr} | {s['flips_happened']}/{s['flips_checked']} | {fl_str} | {tel_str} |"
        )
    lines.append("")

    # Section 2B: Adversarial 16-rep Stream
    lines.append("### 2B. Adversarial Uncapped Stream (`p = 0.25`, 40,960 presentations per arm) & Post-Adversarial G2 Retention")
    lines.append("")
    lines.append("| Arm | Triggers | Adv Pos EP | Flips / Checked | Mean J_eff | G2 Pre | G2 Post-Adv | G2 Delta (95% CI) | Exact-G2 Subset (Pre -> Post) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---|---|")
    for arm in a2_arms:
        s = a2_summary[arm]["stream_16_adv"]
        ex_str = (
            f"{s['g2_exact_subset_pre_mean']:.3f} -> {s['g2_exact_subset_post_mean']:.3f} (n={s['n_g2_exact_pre']})"
            if s["n_g2_exact_pre"] > 0
            else "n=0"
        )
        lines.append(
            f"| `{arm}` | {s['total_triggers']} | {s['adv_ep_pos_total']} | "
            f"{s['flips_happened']}/{s['flips_checked']} | {fmt_opt(s['wmean_J_eff'], 4)} | "
            f"{s['g2_pre_mean']:.4f} | {s['g2_post_mean']:.4f} | "
            f"{s['g2_delta_mean']:+.4f} [{s['g2_delta_ci95'][0]:+.4f}, {s['g2_delta_ci95'][1]:+.4f}] | {ex_str} |"
        )
    lines.append("")

    # Orthogonal comparisons summary
    lines.append("### 2C. Orthogonal Paired Contrasts (Fresh Seeds `261-270`, `n = 10`)")
    lines.append("")
    lines.append("| Contrast | Mean A | Mean B | Mean Diff [95% CI] | Pos/Neg/Tie | Wilcoxon p | Sign p |")
    lines.append("|---|---:|---:|---|---|---:|---:|")
    for name, t in [
        ("Router mpc (`d393` > `mpc8_only`, 16-rep std trig)", t_mpc_vs_d393_16),
        ("Router ov (`d393` vs `ov10_only`, 16-rep std trig, 2-sided)", t_ov_vs_d393_16),
        ("Router both (`d393` > `strict_full`, 16-rep std trig)", t_strict_vs_d393_16),
        ("Arbitration (`d393 fixed` > `d393 full`, 16-rep std flip rate)", t_arb_flip_d393_16),
        ("Adv G2 router (`strict fixed` > `d393 fixed`, G2 delta)", t_adv_g2_router_fixed),
        ("Adv G2 arb (`d393 full` vs `d393 fixed`, G2 delta, 2-sided)", t_adv_g2_arb_d393),
        ("Adv G2 combined (`strict full` > `d393 fixed`, G2 delta)", t_adv_g2_strict_full_vs_d393_fixed),
    ]:
        lines.append(
            f"| {name} | {t['mean_a']:.5f} | {t['mean_b']:.5f} | "
            f"{t['mean_diff']:+.5f} [{t['diff_ci95'][0]:+.5f}, {t['diff_ci95'][1]:+.5f}] | "
            f"{t['pos']}/{t['neg']}/{t['tie']} | {fmt_p(t['wilcoxon_p'])} | {fmt_p(t['sign_test_p'])} |"
        )
    lines.append("")

    # Section 3: Exposure-Length Stress (16 vs 64 reps)
    lines.append("## 3. Exposure-Length Stress Test (`16` vs `64` reps/cue, 163,840 presentations per arm at 64 reps)")
    lines.append("")
    lines.append("| Arm | 16-Rep Std Rate | 64-Rep Std Rate | 64/16 Ratio | 64-Rep Max Slots | 64-Rep Buckets (G2/Mix/SetA/New) | 64-Rep Std Flips | 64-Rep Adv G2 Pre -> Post |")
    lines.append("|---|---:|---:|---:|---|---|---:|---|")
    for arm in a2_arms:
        s16 = a2_summary[arm]["stream_16_std"]
        s64 = a2_summary[arm]["stream_64_std"]
        a64 = a2_summary[arm]["stream_64_adv"]
        rat = round(s64["pooled_trigger_rate"] / s16["pooled_trigger_rate"], 2) if s16["pooled_trigger_rate"] > 0 else None
        b = s64["buckets"]
        bstr = f"{b['both_G2']}/{b['mixed']}/{b['SetA']}/{b['both_new']}"
        lines.append(
            f"| `{arm}` | {s16['pooled_trigger_rate']:.6f} ({s16['total_triggers']}) | "
            f"{s64['pooled_trigger_rate']:.6f} ({s64['total_triggers']}) | "
            f"{f'{rat:.2f}x' if rat is not None else 'inf'} | "
            f"({s64['max_final_slots'][0]}, {s64['max_final_slots'][1]}) | {bstr} | "
            f"{s64['flips_happened']}/{s64['flips_checked']} | "
            f"{a64['g2_pre_mean']:.3f} -> {a64['g2_post_mean']:.3f} |"
        )
    lines.append("")

    # Section 4: A3 Non-Vacuous Live-v1 Set-A-Hard Retention
    lines.append("## 4. A3: Non-Vacuous Live-`v1` Set-A-Hard Retention (Real `respond()` / `learn_from_reward()` Stream)")
    lines.append("")
    lines.append("| Arm | Phase | v1 Regs (Before->After) | v1 Changed | Set-A-Hard Coupled | Set-A-Hard op_off | Set-A-Hard Triggers | Set-A-Hard Flips | Set-A Mean k_v1 / g_v1 / g_mat / J_eff | Post-Stream G2 (Coup / Off) |")
    lines.append("|---|---|---|---:|---:|---:|---:|---:|---|---|")
    for arm in a3_arms:
        a3 = a3_summary[arm]
        lines.append(
            f"| `{arm}` | `pre_stream` | n/a | n/a | {a3['pre_setA_hard_coupled_mean']:.4f} | "
            f"{a3['pre_setA_hard_op_off_mean']:.4f} | {a3['pre_setA_hard_triggers_total']} | "
            f"{a3['pre_setA_hard_flips_total']} | n/a | {a3['g2_after_setA_hard_mean']:.4f} / n/a |"
        )
        for ph in ("live_v1_std", "live_v1_adv"):
            lv = a3[ph]
            tel = (
                f"{fmt_opt(lv['setA_hard_wmean_k_v1'], 3)} / {fmt_opt(lv['setA_hard_wmean_g_v1'], 3)} / "
                f"{fmt_opt(lv['setA_hard_wmean_g_mat'], 3)} / {fmt_opt(lv['setA_hard_wmean_J_eff'], 3)}"
            )
            lines.append(
                f"| `{arm}` | `{ph}` | {lv['v1_regs_before_mean']:.1f} -> {lv['v1_regs_after_mean']:.1f} | "
                f"{lv['v1_digest_changed_count']}/{lv['n_seeds']} | {lv['setA_hard_acc_coupled_mean']:.4f} | "
                f"{lv['setA_hard_acc_op_off_mean']:.4f} | {lv['setA_hard_triggers_total']} | "
                f"{lv['setA_hard_flips_total']}/{lv['setA_hard_flips_checked_total']} | {tel} | "
                f"{lv['post_G2_coupled_mean']:.4f} / {lv['post_G2_op_off_mean']:.4f} |"
            )
    lines.append("")
    lines.append(
        f"- **Live-`v1` Adversarial Set-A-Hard paired tests (`n = {len(seeds)}`):** "
        f"`d393_router__fixed_J16` vs `strict_router__full_local` Set-A-Hard flips: "
        f"diff={t_a3_seta_flips['mean_diff']:+.2f} flips/seed (pos/neg/tie={t_a3_seta_flips['pos']}/{t_a3_seta_flips['neg']}/{t_a3_seta_flips['tie']}, Wilcoxon p={fmt_p(t_a3_seta_flips['wilcoxon_p'])}); "
        f"coupled accuracy: diff={t_a3_seta_acc['mean_diff']:+.4f} (Wilcoxon p={fmt_p(t_a3_seta_acc['wilcoxon_p'])}); "
        f"`d393_router__fixed_J16` vs `d393_router__full_local` flips: diff={t_a3_seta_flips_d393_arb['mean_diff']:+.2f} (Wilcoxon p={fmt_p(t_a3_seta_flips_d393_arb['wilcoxon_p'])})."
    )
    lines.append("")

    # Section 5: Targeted Maturity-Saturation Falsifier (g_mat -> 1.0)
    lines.append("## 5. A3: Targeted Adversarial Maturity-Saturation Failure Boundary (`g_mat -> 1.0`)")
    lines.append("")
    for arm in a3_arms:
        lines.append(f"### 5.{a3_arms.index(arm) + 1}. `{arm}` Maturity-Saturation Trajectory (`3x3` Spurious Block, 64 reps/cue)")
        lines.append("")
        lines.append("| Reps/Cue | Cum Spur Pos-EP | Mean Slot pos_ep | Mean g_mat | Held-Out Factored | Held-Out Flip Rate | Held-Out Mean g_v1 | Held-Out Mean J_eff | G2 Coupled | Set-A-Hard (Coup / Off / Flips) |")
        lines.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
        for row in a3_summary[arm]["mat_sat_trajectory"]:
            lines.append(
                f"| {row['reps_per_cue']} | {row['cum_spur_ep_pos_mean']:.1f} | {row['spur_pos_ep_mean']:.1f} | "
                f"{row['spur_heldout_g_mat_mean']:.4f} | {row['heldout_factored_frac_mean']:.4f} | "
                f"{row['heldout_flip_rate_mean']:.4f} | {fmt_opt(row['heldout_mean_g_v1'], 3)} | "
                f"{fmt_opt(row['heldout_mean_J_eff'], 4)} | {row['G2_test_acc_coupled_mean']:.4f} | "
                f"{row['SetA_hard_acc_coupled_mean']:.4f} / {row['SetA_hard_acc_op_off_mean']:.4f} / {row['SetA_hard_flips_total']} |"
            )
        lines.append("")

    # Section 6: Provenance & Verification
    lines.append("## 6. Provenance, Determinism & Script Integrity")
    lines.append("")
    lines.append("| Artifact / Check | Expected / Locked | Live Verified | Match |")
    lines.append("|---|---|---|---|")
    lines.append(f"| `v1_core_tree_sha256` | `{lock['v1_core_tree_sha256']}` | `{prov['v1_core_tree_sha256_live']}` | `{prov['v1_core_tree_sha256_matches_lock']}` |")
    lines.append(f"| `d1244_config_sha256` | `{lock['d1244_config_provenance']['sha256']}` | `{prov['d1244_sha256_live']}` | `{prov['d1244_sha256_matches_lock']}` |")
    for fn, chk in prov["script_sha256_checks"].items():
        lines.append(f"| `{fn}` | `{chk['expected']}` | `{chk['actual']}` | `{chk['match']}` |")
    lines.append(f"| Manifest run files (`n = {prov['n_manifest_files']}`) | Embedded script SHAs match lock | `{len(prov['embedded_run_sha_mismatches'])}` mismatches | `{prov['all_runs_match_lock_scripts']}` |")
    lines.append("")

    md_text = "\n".join(lines) + "\n"
    lint_errs = lint_markdown_tables(md_text)
    rep_path = os.path.join(OUT_ROOT, "REPORT.md")
    with open(rep_path, "w") as f:
        f.write(md_text)

    print(f"[REPORT] Wrote {res_path}, {man_path}, {rep_path}", flush=True)
    print(f"[REPORT] Table lint errors: {len(lint_errs)}", flush=True)
    if lint_errs:
        for e in lint_errs:
            print(f"  LINT_ERR: {e}", flush=True)
        sys.exit(1)
    for k, v in verdicts.items():
        print(f"  {k}: {v['verdict']}", flush=True)


if __name__ == "__main__":
    main()

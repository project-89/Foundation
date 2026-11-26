#!/usr/bin/env python3
"""
Deterministic Report Generator, Provenance Auditor & Table Linter (`generate_report.py`)
for Wave 4 Track 4B (`d403_v1_pair_consistency`, Fresh Seeds 271-285, n=15).

STRICT DETERMINISM & MECHANICAL VERDICTS:
  - Reads ONLY `PREREG_LOCK.json`, `runs/n4_v1.json`, and `runs/d403_fresh_s271..285.json`.
  - Uses ZERO wall-clock timestamps (`datetime.now()` is never written into `results.json`,
    `REPORT.md`, or `manifest_sha256.json`), guaranteeing bit-for-bit determinism across
    `python3` vs `python3 -O` (`MATCH=YES`).
  - Zero hardcoded observed literals: EVERY statistic, exact integerized Wilcoxon W & p,
    sign-test p, Holm-Bonferroni p_holm, conditional-Poisson 95% CI, verification gate G1-G6,
    and P1-P5 verdict is computed mechanically from disk.
  - Strictly lints every Markdown table in `REPORT.md` (`0` errors required for `EXIT=0`).
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
import os
import re
import subprocess
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
W2_REPO = "/Users/parzival/workspace/foundation-lean-integrate2"
D1244_CFG_PATH = "/Users/parzival/workspace/foundation-runs/d1244/gate_l/FCXP0KSL_R64_W64_life_101.json"

import numpy as np  # noqa: E402
from scipy import stats as scipy_stats  # noqa: E402


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def mtime_utc(path: str) -> str:
    return datetime.datetime.fromtimestamp(
        os.stat(path).st_mtime, datetime.timezone.utc
    ).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(ts: str) -> datetime.datetime:
    return datetime.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def t_ci_95(vals: list[float]) -> tuple[float, float]:
    a = np.asarray(vals, dtype=float)
    n = len(a)
    m = float(np.mean(a))
    if n < 2:
        return (m, m)
    se = float(np.std(a, ddof=1)) / math.sqrt(n)
    tcrit = float(scipy_stats.t.ppf(0.975, df=n - 1))
    return (m - tcrit * se, m + tcrit * se)


def paired_wilcoxon_exact(
    a: list[float],
    b: list[float],
    alternative: str = "greater",
    integer_scale: int | None = None,
) -> dict:
    """Exact integerized paired Wilcoxon signed-rank test + exact binomial sign test."""
    x = np.asarray(a, dtype=float)
    y = np.asarray(b, dtype=float)
    d_float = x - y
    if integer_scale is not None:
        d_rank = np.array(
            [int(round(xi * integer_scale)) - int(round(yi * integer_scale)) for xi, yi in zip(x, y)],
            dtype=np.int64,
        )
        pos = int(np.sum(d_rank > 0))
        neg = int(np.sum(d_rank < 0))
        tie = int(len(d_rank) - pos - neg)
    else:
        d_rank = np.round(d_float, 9)
        pos = int(np.sum(d_rank > 0.0))
        neg = int(np.sum(d_rank < 0.0))
        tie = int(len(d_rank) - pos - neg)

    if pos + neg == 0:
        w_stat, w_p, s_p = 0.0, 1.0, 1.0
    else:
        res = scipy_stats.wilcoxon(d_rank, alternative=alternative, zero_method="wilcox")
        w_stat = float(res.statistic)
        w_p = float(res.pvalue)
        s_p = float(scipy_stats.binomtest(pos, pos + neg, 0.5, alternative=alternative).pvalue)
    ci_lo, ci_hi = t_ci_95(d_float.tolist())
    return {
        "n": int(len(d_float)),
        "integer_scale": integer_scale,
        "mean_a": round(float(np.mean(x)), 6),
        "mean_b": round(float(np.mean(y)), 6),
        "mean_diff": round(float(np.mean(d_float)), 6),
        "diff_ci95": [round(ci_lo, 5), round(ci_hi, 5)],
        "pos": pos,
        "neg": neg,
        "tie": tie,
        "alternative": alternative,
        "wilcoxon_stat": w_stat,
        "wilcoxon_p": w_p,
        "sign_test_p": s_p,
    }


def poisson_rate_ratio_ci_95(k1: int, t1: int, k2: int, t2: int) -> dict:
    r_point = (k1 / t1) / (k2 / t2) if k2 > 0 else None
    if k1 == 0 and k2 == 0:
        return {"k1": k1, "t1": t1, "k2": k2, "t2": t2, "ratio": None, "ci95": [0.0, None]}
    p_lo = 0.0 if k1 == 0 else float(scipy_stats.beta.ppf(0.025, k1, k2 + 1))
    p_hi = 1.0 if k2 == 0 else float(scipy_stats.beta.ppf(0.975, k1 + 1, k2))
    r_lo = (p_lo / (1.0 - p_lo)) * (t2 / t1) if p_lo < 1.0 else None
    r_hi = (p_hi / (1.0 - p_hi)) * (t2 / t1) if p_hi < 1.0 else None
    return {
        "k1": int(k1),
        "t1": int(t1),
        "k2": int(k2),
        "t2": int(t2),
        "ratio": round(r_point, 6) if r_point is not None else None,
        "ci95": [
            round(r_lo, 4) if r_lo is not None else None,
            round(r_hi, 4) if r_hi is not None else None,
        ],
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


def verify_gates_and_provenance(lock: dict, n4: dict, fresh_recs: list[dict], fresh_paths: list[str]) -> dict:
    # G1: Fresh run timeline (timestamp_utc > locked_utc AND mtime > locked_utc)
    lock_dt = parse_utc(lock["locked_utc"])
    g1_ts_ok = 0
    g1_mt_ok = 0
    earliest_ts = None
    latest_ts = None
    for rec, rp in zip(fresh_recs, fresh_paths):
        ts = rec["timestamp_utc"]
        mt = mtime_utc(rp)
        if parse_utc(ts) > lock_dt:
            g1_ts_ok += 1
        if parse_utc(mt) > lock_dt:
            g1_mt_ok += 1
        if earliest_ts is None or ts < earliest_ts:
            earliest_ts = ts
        if latest_ts is None or ts > latest_ts:
            latest_ts = ts
    n_fresh = len(fresh_recs)
    g1_pass = bool(n_fresh == lock["n_fresh_seeds"] and g1_ts_ok == n_fresh and g1_mt_ok == n_fresh)

    # G2: Locked script SHAs + embedded SHAs across n4_v1 + all fresh runs
    script_checks = {}
    for fn, exp_sha in lock["script_sha256"].items():
        cur_sha = sha256_file(os.path.join(OUT_ROOT, fn))
        script_checks[fn] = {"expected": exp_sha, "actual": cur_sha, "match": bool(cur_sha == exp_sha)}
    exp_org = lock["script_sha256"]["pair_consistency_organ.py"]
    exp_run = lock["script_sha256"]["run_d403.py"]
    exp_v1 = lock["v1_core_tree_sha256"]
    n4_sha_ok = bool(
        sha256_file(os.path.join(RUNS_DIR, "n4_v1.json")) == lock["n4_v1_sha256"]
        and n4["provenance"]["pair_consistency_organ_sha256"] == exp_org
        and n4["provenance"]["run_d403_sha256"] == exp_run
        and n4["provenance"]["v1_core_tree_sha256"] == exp_v1
    )
    emb_mismatches = []
    for rec, rp in zip(fresh_recs, fresh_paths):
        rel = os.path.relpath(rp, OUT_ROOT)
        if rec.get("pair_consistency_organ_sha256") != exp_org:
            emb_mismatches.append(f"{rel}: organ sha mismatch")
        if rec.get("run_d403_sha256") != exp_run:
            emb_mismatches.append(f"{rel}: runner sha mismatch")
        if rec.get("v1_core_tree_sha256") != exp_v1:
            emb_mismatches.append(f"{rel}: v1 tree sha mismatch")
    d1244_ok = bool(sha256_file(D1244_CFG_PATH) == lock["d1244_config_provenance"]["sha256"])
    g2_pass = bool(all(v["match"] for v in script_checks.values()) and n4_sha_ok and not emb_mismatches and d1244_ok)

    # G3: Pre-stream max_slots=32 non-saturation across all 15 runs
    max_pre_slot = 0
    for rec in fresh_recs:
        for b in rec["pre_stream_slot_bounds_all"].values():
            max_pre_slot = max(max_pre_slot, int(b[0]), int(b[1]))
    g3_pass = bool(max_pre_slot < int(lock["pre_stream_max_slots"]))

    # G4: Live v1 working-tree organism/ files vs locked git tree
    head = subprocess.check_output(["git", "-C", W2_REPO, "rev-parse", "HEAD"], text=True).strip()
    status_org = subprocess.check_output(
        ["git", "-C", W2_REPO, "status", "--short", "experiments/lm_core/organism/"], text=True
    ).strip()
    ls_out = subprocess.check_output(["git", "-C", W2_REPO, "ls-tree", head, "experiments/lm_core/organism/"], text=True)
    keep = [ln for ln in ls_out.splitlines() if ln.endswith(".py") or ln.endswith("fast_lattice")]
    tree_hash_live = hashlib.sha256(("\n".join(keep) + "\n").encode()).hexdigest()
    g4_pass = bool(tree_hash_live == exp_v1 and status_org == "")

    # G5: N4 active-branch, _force_op_off & cross-commit d401 bit-identity + Bank-0/1 gradchecks
    n4_op0 = n4["n4_active_op_branch_bit_identity"]
    n4_off = n4["n4_force_op_off_bit_identity"]
    n4_d401 = n4["n4_vs_archived_d401_tree_bit_identity"]
    gc_b0 = n4["gradchecks"]["pos_only_bank0_g05_ns00"]
    gc_b1 = n4["gradchecks"]["pos_only_bank1_g05_ns00_isolation"]
    g5_pass = bool(
        n4_op0["pass"]
        and len(n4_op0["digest_diffs"]) == 0
        and n4_op0["op_clamped_branch_calls"] == n4_op0["factored_reads"] > 0
        and n4_off["pass"]
        and len(n4_off["digest_diffs"]) == 0
        and n4_d401["pass"]
        and len(n4_d401["digest_diffs"]) == 0
        and gc_b0["pass"]
        and gc_b1["pass"]
        and gc_b1.get("bank0_zero_cross_leakage_verified", False)
    )

    # G6: Per-run seed/cohort/op_config integrity vs lock
    g6_mismatches = []
    seen_seeds = []
    for rec in fresh_recs:
        seen_seeds.append(int(rec["seed"]))
        if rec.get("cohort") != "fresh":
            g6_mismatches.append(f"s{rec['seed']}: cohort={rec.get('cohort')}")
        for arm_name, lock_cfg in lock["arm_configs"].items():
            run_cfg = rec["op_configs"][arm_name]
            for k, v in lock_cfg.items():
                k_short = k[3:] if k.startswith("op_") else k
                if run_cfg.get(k_short) != v:
                    g6_mismatches.append(f"s{rec['seed']} {arm_name}.{k_short}: {run_cfg.get(k_short)} != {v}")
    g6_pass = bool(sorted(seen_seeds) == sorted(lock["fresh_seeds"]) and not g6_mismatches)

    # Manifest of locked files + runs
    manifest = {}
    for fn in sorted(lock["script_sha256"].keys()):
        manifest[fn] = sha256_file(os.path.join(OUT_ROOT, fn))
    manifest["PREREG_LOCK.json"] = sha256_file(os.path.join(OUT_ROOT, "PREREG_LOCK.json"))
    manifest["runs/n4_v1.json"] = sha256_file(os.path.join(RUNS_DIR, "n4_v1.json"))
    for rp in sorted(fresh_paths):
        manifest[os.path.relpath(rp, OUT_ROOT)] = sha256_file(rp)

    return {
        "G1_timeline": {
            "pass": g1_pass,
            "locked_utc": lock["locked_utc"],
            "earliest_ts": earliest_ts,
            "latest_ts": latest_ts,
            "ts_after_lock": f"{g1_ts_ok}/{n_fresh}",
            "mtime_after_lock": f"{g1_mt_ok}/{n_fresh}",
        },
        "G2_script_and_embedded_shas": {
            "pass": g2_pass,
            "script_checks": script_checks,
            "n4_sha_ok": n4_sha_ok,
            "d1244_ok": d1244_ok,
            "embedded_mismatches": emb_mismatches,
        },
        "G3_pre_stream_non_saturation": {
            "pass": g3_pass,
            "max_pre_stream_slot": max_pre_slot,
            "pre_stream_cap": int(lock["pre_stream_max_slots"]),
        },
        "G4_v1_working_tree": {
            "pass": g4_pass,
            "head_live": head,
            "head_matches_lock": bool(head == lock["foundation_lean_integrate2_head"]),
            "v1_core_tree_sha256_live": tree_hash_live,
            "organism_status_short": status_org,
        },
        "G5_n4_and_gradchecks": {
            "pass": g5_pass,
            "op0_diffs": f"{len(n4_op0['digest_diffs'])}/{n4_op0['n_digest_fields']}",
            "op0_branch_eq_factored": f"{n4_op0['op_clamped_branch_calls']}=={n4_op0['factored_reads']}",
            "force_off_diffs": f"{len(n4_off['digest_diffs'])}/{n4_off['n_digest_fields']}",
            "bank0_actual_cos": round(float(gc_b0["actual_training_config"]["cos_sim"]), 8),
            "bank1_actual_cos": round(float(gc_b1["actual_training_config"]["cos_sim"]), 8),
            "bank1_zero_leak": bool(gc_b1.get("bank0_zero_cross_leakage_verified", False)),
        },
        "G6_config_and_seed_integrity": {
            "pass": g6_pass,
            "n_seeds": len(seen_seeds),
            "mismatches": g6_mismatches,
        },
        "all_gates_pass": bool(g1_pass and g2_pass and g3_pass and g4_pass and g5_pass and g6_pass),
        "manifest_sha256": manifest,
    }


def main():
    lock_path = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    lock = json.load(open(lock_path))
    n4 = json.load(open(n4_path))

    fresh_seeds = list(lock["fresh_seeds"])
    fresh_paths = [os.path.join(RUNS_DIR, f"d403_fresh_s{s}.json") for s in fresh_seeds]
    missing = [p for p in fresh_paths if not os.path.exists(p)]
    if missing:
        raise RuntimeError(f"Missing {len(missing)} fresh run files: {missing[:5]}")
    fresh_recs = [json.load(open(p)) for p in fresh_paths]
    n = len(fresh_recs)

    gates = verify_gates_and_provenance(lock, n4, fresh_recs, fresh_paths)

    # Extract paired per-seed arrays
    g2_A_pre = [r["base_A_baseline_single"]["g2_test_acc_pre"] for r in fresh_recs]
    g2_A1_unfr = [r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["G2_test_acc_post"] for r in fresh_recs]
    g2_A1_delta = [r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["G2_delta"] for r in fresh_recs]
    g2_A2_frz = [r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["G2_test_acc_post"] for r in fresh_recs]
    g2_A2_delta = [r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["G2_delta"] for r in fresh_recs]
    sa_A1_acc = [r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["SetA_hard"]["acc_coupled"] for r in fresh_recs]
    sa_A2_acc = [r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["SetA_hard"]["acc_coupled"] for r in fresh_recs]

    g2_A3_post_b = [r["base_A_baseline_single"]["P2_fork_A3_G2B_single"]["G2_test_acc_post"] for r in fresh_recs]
    g2_A3_delta_b = [r["base_A_baseline_single"]["P2_fork_A3_G2B_single"]["G2_delta"] for r in fresh_recs]
    g2b_A3_acc = [r["base_A_baseline_single"]["P2_fork_A3_G2B_single"]["G2B_perm_test_acc"] for r in fresh_recs]

    g2_B_pre = [r["base_B_pair_consistency_multi"]["g2_test_acc_pre"] for r in fresh_recs]
    g2_B1_post_sa = [r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_test_acc_post"] for r in fresh_recs]
    g2_B1_delta_sa = [r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_delta"] for r in fresh_recs]
    g2_B2_post_b = [r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2_test_acc_post"] for r in fresh_recs]
    g2_B2_delta_b = [r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2_delta"] for r in fresh_recs]
    g2b_B2_acc = [r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2B_perm_test_acc"] for r in fresh_recs]

    # P3 streams
    a4_16_std_tr = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_16_std"]["triggers"] for r in fresh_recs]
    a4_64_std_tr = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_64_std"]["triggers"] for r in fresh_recs]
    a4_64_adv_g2 = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_64_adv"]["G2_test_acc_post_stream"] for r in fresh_recs]
    a4_64_adv_delta = [p - pr for pr, p in zip(g2_A_pre, a4_64_adv_g2)]
    a4_m1_64_std_tr = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["common_base_M1M2_64_std"]["triggers"] for r in fresh_recs]
    a4_m1_64_adv_g2 = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["common_base_M1M2_64_adv"]["G2_test_acc_post_stream"] for r in fresh_recs]
    a4_m1_64_adv_delta = [p - pr for pr, p in zip(g2_A_pre, a4_m1_64_adv_g2)]

    b3_16_std_tr = [r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_16_std"]["triggers"] for r in fresh_recs]
    b3_64_std_tr = [r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_64_std"]["triggers"] for r in fresh_recs]
    b3_64_adv_g2 = [r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_64_adv"]["G2_test_acc_post_stream"] for r in fresh_recs]
    b3_64_adv_delta = [p - pr for pr, p in zip(g2_B_pre, b3_64_adv_g2)]

    # Verify uncapped zero saturation across ALL streams
    uncapped_sat_total = 0
    all_flip_factored = True
    for r in fresh_recs:
        for k in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv", "common_base_M1M2_64_std", "common_base_M1M2_64_adv"):
            st = r["base_A_baseline_single"]["P3_fork_A4_streams"][k]
            uncapped_sat_total += st["saturation_hits_s1"] + st["saturation_hits_s2"]
            all_flip_factored = all_flip_factored and bool(st["flip_checks_all_factored"])
        for k in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv"):
            st = r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"][k]
            uncapped_sat_total += st["saturation_hits_s1"] + st["saturation_hits_s2"]
            all_flip_factored = all_flip_factored and bool(st["flip_checks_all_factored"])

    # P4 U5 & U5b
    a5_u5_fl = [r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5_6cycle_64"]["heldout_flips"] for r in fresh_recs]
    a5_u5_tot = sum(r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5_6cycle_64"]["heldout_presentations"] for r in fresh_recs)
    b4_u5_fl = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]["heldout_flips"] for r in fresh_recs]
    b4_u5_tot = sum(r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]["heldout_presentations"] for r in fresh_recs)
    b4_u5_g2 = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]["G2_test_acc_post"] for r in fresh_recs]

    a5_u5b_fl = [r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5b_frustrated7_64"]["heldout_flips"] for r in fresh_recs]
    a5_u5b_tot = sum(r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5b_frustrated7_64"]["heldout_presentations"] for r in fresh_recs)
    b4_u5b_fl = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["heldout_flips"] for r in fresh_recs]
    b4_u5b_tot = sum(r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["heldout_presentations"] for r in fresh_recs)
    b4_u5b_fact = sum(r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["heldout_factored_count"] for r in fresh_recs)
    b4_u5b_g2 = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["G2_test_acc_post"] for r in fresh_recs]

    # P5 live_v1_adv (common-base forked on Base B)
    p5_v1_changed = sum(int(r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["v1_digest_changed_verified"]) for r in fresh_recs)
    p5_sa_trigs = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["triggers"] for r in fresh_recs]
    p5_sa_coup = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["acc_coupled"] for r in fresh_recs]
    p5_sa_off = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["acc_op_off"] for r in fresh_recs]
    p5_sa_gap = [c - o for c, o in zip(p5_sa_coup, p5_sa_off)]
    p5_sa_flips = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["flips_happened"] for r in fresh_recs]
    p5_g2_live = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_G2_coupled"] for r in fresh_recs]

    p5_fix_coup = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]["acc_coupled"] for r in fresh_recs]
    p5_fix_flips = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]["flips_happened"] for r in fresh_recs]

    # =========================================================================
    # Primary Preregistered Statistical Tests (P1-P5) + Holm-Bonferroni (m=5)
    # =========================================================================
    t_P1 = paired_wilcoxon_exact(g2_A2_frz, g2_A1_unfr, alternative="greater", integer_scale=144)
    t_P2a = paired_wilcoxon_exact(g2_B1_delta_sa, g2_A1_delta, alternative="greater", integer_scale=144)
    t_P2b = paired_wilcoxon_exact(g2_B2_delta_b, g2_A3_delta_b, alternative="greater", integer_scale=144)
    p_P2_raw = max(t_P2a["wilcoxon_p"], t_P2b["wilcoxon_p"])

    t_P3a_tr = paired_wilcoxon_exact(a4_64_std_tr, b3_64_std_tr, alternative="greater", integer_scale=1)
    t_P3b_g2 = paired_wilcoxon_exact(b3_64_adv_delta, a4_64_adv_delta, alternative="greater", integer_scale=144)
    t_P3_cb_tr = paired_wilcoxon_exact(a4_64_std_tr, a4_m1_64_std_tr, alternative="greater", integer_scale=1)
    t_P3_cb_g2 = paired_wilcoxon_exact(a4_m1_64_adv_delta, a4_64_adv_delta, alternative="greater", integer_scale=144)
    p_P3_raw = max(t_P3a_tr["wilcoxon_p"], t_P3b_g2["wilcoxon_p"])

    t_P4a_u5 = paired_wilcoxon_exact(a5_u5_fl, b4_u5_fl, alternative="greater", integer_scale=1)
    t_P4b_u5b = paired_wilcoxon_exact(a5_u5b_fl, b4_u5b_fl, alternative="greater", integer_scale=1)
    t_P4c_g2 = paired_wilcoxon_exact(g2_B_pre, [0.25] * n, alternative="greater", integer_scale=144)
    p_P4_raw = max(t_P4a_u5["wilcoxon_p"], t_P4b_u5b["wilcoxon_p"], t_P4c_g2["wilcoxon_p"])

    t_P5_acc = paired_wilcoxon_exact(p5_sa_coup, p5_fix_coup, alternative="greater", integer_scale=144)
    t_P5_flips = paired_wilcoxon_exact(p5_fix_flips, p5_sa_flips, alternative="greater", integer_scale=1)
    p_P5_raw = t_P5_acc["wilcoxon_p"]

    raw_ps = [t_P1["wilcoxon_p"], p_P2_raw, p_P3_raw, p_P4_raw, p_P5_raw]
    holm_ps = holm_adjust(raw_ps)

    # Exposure ratios (64-rep vs 16-rep std) with conditional-Poisson 95% CIs
    pres_16 = 256 * 16 * n
    pres_64 = 256 * 64 * n
    rr_A4_64_vs_16 = poisson_rate_ratio_ci_95(sum(a4_64_std_tr), pres_64, sum(a4_16_std_tr), pres_16)
    rr_B3_64_vs_16 = poisson_rate_ratio_ci_95(sum(b3_64_std_tr), pres_64, sum(b3_16_std_tr), pres_16)
    rr_A4_vs_B3_64 = poisson_rate_ratio_ci_95(sum(a4_64_std_tr), pres_64, sum(b3_64_std_tr), pres_64)

    # Mechanical Verdicts against exact PREREG_LOCK thresholds
    ep_lock = lock["preregistered_endpoints"]
    p1_pass = bool(
        holm_ps[0] < ep_lock["P1_Wc_freeze_causal_proof"]["alpha_holm"]
        and abs(float(np.mean(g2_A2_delta))) <= ep_lock["P1_Wc_freeze_causal_proof"]["max_abs_frozen_g2_delta"]
    )
    p2_pass = bool(
        holm_ps[1] < ep_lock["P2_multi_readout_coexistence"]["alpha_holm"]
        and float(np.mean(g2_B1_delta_sa)) >= ep_lock["P2_multi_readout_coexistence"]["min_g2_delta_after_setA"]
        and float(np.mean(g2b_B2_acc)) >= ep_lock["P2_multi_readout_coexistence"]["min_g2b_perm_mean"]
    )
    b3_64_rate = sum(b3_64_std_tr) / pres_64
    p3_pass = bool(
        uncapped_sat_total == 0
        and all_flip_factored
        and holm_ps[2] < ep_lock["P3_64rep_exposure_invariant_s9_protection"]["alpha_holm"]
        and b3_64_rate < ep_lock["P3_64rep_exposure_invariant_s9_protection"]["trigger_rate_ceiling_64"]
        and abs(float(np.mean(b3_64_adv_delta))) <= ep_lock["P3_64rep_exposure_invariant_s9_protection"]["max_abs_64adv_g2_delta"]
    )
    b4_u5_rate = sum(b4_u5_fl) / max(b4_u5_tot, 1)
    b4_u5b_rate = sum(b4_u5b_fl) / max(b4_u5b_tot, 1)
    p4_pass = bool(
        holm_ps[3] < ep_lock["P4_U5_and_U5b_non_compositional_rejection_vs_G2"]["alpha_holm"]
        and b4_u5_rate < ep_lock["P4_U5_and_U5b_non_compositional_rejection_vs_G2"]["max_u5_pooled_flip_rate"]
        and b4_u5b_rate < ep_lock["P4_U5_and_U5b_non_compositional_rejection_vs_G2"]["max_u5b_pooled_flip_rate"]
        and float(np.mean(g2_B_pre)) >= ep_lock["P4_U5_and_U5b_non_compositional_rejection_vs_G2"]["min_g2_pre_mean"]
    )
    p5_nonvac = bool(p5_v1_changed == n and all(tr > 0 for tr in p5_sa_trigs))
    p5_pass = bool(
        p5_nonvac
        and holm_ps[4] < ep_lock["P5_non_vacuous_live_v1_setA_hard_retention"]["alpha_holm"]
        and float(np.mean(p5_sa_gap)) >= ep_lock["P5_non_vacuous_live_v1_setA_hard_retention"]["min_coupled_minus_off_gap"]
    )

    results = {
        "experiment": "d403_v1_pair_consistency",
        "locked_utc": lock["locked_utc"],
        "fresh_seeds": fresh_seeds,
        "n_fresh_seeds": n,
        "verification_gates": gates,
        "endpoints": {
            "P1": {
                "verdict": "PASS" if p1_pass else "FAIL",
                "p_raw": raw_ps[0],
                "p_holm": holm_ps[0],
                "g2_pre_mean": round(float(np.mean(g2_A_pre)), 5),
                "g2_unfrozen_post_mean": round(float(np.mean(g2_A1_unfr)), 5),
                "g2_frozen_post_mean": round(float(np.mean(g2_A2_frz)), 5),
                "g2_unfrozen_delta_mean": round(float(np.mean(g2_A1_delta)), 5),
                "g2_frozen_delta_mean": round(float(np.mean(g2_A2_delta)), 5),
                "setA_unfrozen_mean": round(float(np.mean(sa_A1_acc)), 5),
                "setA_frozen_mean": round(float(np.mean(sa_A2_acc)), 5),
                "wilcoxon_frozen_gt_unfrozen": t_P1,
            },
            "P2": {
                "verdict": "PASS" if p2_pass else "FAIL",
                "p_raw_iut": raw_ps[1],
                "p_holm": holm_ps[1],
                "baseA_g2_pre_mean": round(float(np.mean(g2_A_pre)), 5),
                "baseB_g2_pre_mean": round(float(np.mean(g2_B_pre)), 5),
                "P2a_setA": {
                    "baseA_g2_post_mean": round(float(np.mean(g2_A1_unfr)), 5),
                    "baseA_g2_delta_mean": round(float(np.mean(g2_A1_delta)), 5),
                    "baseB_g2_post_mean": round(float(np.mean(g2_B1_post_sa)), 5),
                    "baseB_g2_delta_mean": round(float(np.mean(g2_B1_delta_sa)), 5),
                    "wilcoxon_B_gt_A": t_P2a,
                },
                "P2b_G2B_perm": {
                    "baseA_g2_post_mean": round(float(np.mean(g2_A3_post_b)), 5),
                    "baseA_g2_delta_mean": round(float(np.mean(g2_A3_delta_b)), 5),
                    "baseA_g2b_mean": round(float(np.mean(g2b_A3_acc)), 5),
                    "baseB_g2_post_mean": round(float(np.mean(g2_B2_post_b)), 5),
                    "baseB_g2_delta_mean": round(float(np.mean(g2_B2_delta_b)), 5),
                    "baseB_g2b_mean": round(float(np.mean(g2b_B2_acc)), 5),
                    "baseB_g2b_ci95": [round(x, 5) for x in t_ci_95(g2b_B2_acc)],
                    "baseB_distinct_banks_count": sum(
                        int(r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2_banks_after"] == [0]
                            and r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2B_banks"] == [1])
                        for r in fresh_recs
                    ),
                    "wilcoxon_B_gt_A_g2_retention": t_P2b,
                },
            },
            "P3": {
                "verdict": "PASS" if p3_pass else "FAIL",
                "p_raw_iut": raw_ps[2],
                "p_holm": holm_ps[2],
                "uncapped_sat_total": uncapped_sat_total,
                "all_flip_factored": all_flip_factored,
                "baseA_16_std_triggers": sum(a4_16_std_tr),
                "baseA_64_std_triggers": sum(a4_64_std_tr),
                "baseA_64_std_rate": round(sum(a4_64_std_tr) / pres_64, 6),
                "baseB_16_std_triggers": sum(b3_16_std_tr),
                "baseB_64_std_triggers": sum(b3_64_std_tr),
                "baseB_64_std_rate": round(b3_64_rate, 6),
                "common_base_M1M2_64_std_triggers": sum(a4_m1_64_std_tr),
                "baseA_64_adv_g2_post_mean": round(float(np.mean(a4_64_adv_g2)), 5),
                "baseA_64_adv_g2_delta_mean": round(float(np.mean(a4_64_adv_delta)), 5),
                "baseB_64_adv_g2_post_mean": round(float(np.mean(b3_64_adv_g2)), 5),
                "baseB_64_adv_g2_delta_mean": round(float(np.mean(b3_64_adv_delta)), 5),
                "common_base_M1M2_64_adv_g2_post_mean": round(float(np.mean(a4_m1_64_adv_g2)), 5),
                "common_base_M1M2_64_adv_g2_delta_mean": round(float(np.mean(a4_m1_64_adv_delta)), 5),
                "rr_baseA_64_vs_16": rr_A4_64_vs_16,
                "rr_baseB_64_vs_16": rr_B3_64_vs_16,
                "rr_baseA_vs_baseB_64": rr_A4_vs_B3_64,
                "wilcoxon_P3a_triggers": t_P3a_tr,
                "wilcoxon_P3b_g2_adv": t_P3b_g2,
                "wilcoxon_common_base_triggers": t_P3_cb_tr,
                "wilcoxon_common_base_g2_adv": t_P3_cb_g2,
            },
            "P4": {
                "verdict": "PASS" if p4_pass else "FAIL",
                "p_raw_iut": raw_ps[3],
                "p_holm": holm_ps[3],
                "baseA_U5_flips": f"{sum(a5_u5_fl)}/{a5_u5_tot}",
                "baseA_U5_rate": round(sum(a5_u5_fl) / max(a5_u5_tot, 1), 5),
                "baseB_U5_flips": f"{sum(b4_u5_fl)}/{b4_u5_tot}",
                "baseB_U5_rate": round(b4_u5_rate, 5),
                "baseB_U5_g2_post_mean": round(float(np.mean(b4_u5_g2)), 5),
                "baseA_U5b_flips": f"{sum(a5_u5b_fl)}/{a5_u5b_tot}",
                "baseA_U5b_rate": round(sum(a5_u5b_fl) / max(a5_u5b_tot, 1), 5),
                "baseB_U5b_flips": f"{sum(b4_u5b_fl)}/{b4_u5b_tot}",
                "baseB_U5b_rate": round(b4_u5b_rate, 5),
                "baseB_U5b_factored_count": f"{b4_u5b_fact}/{b4_u5b_tot}",
                "baseB_U5b_g2_post_mean": round(float(np.mean(b4_u5b_g2)), 5),
                "baseB_G2_pre_mean": round(float(np.mean(g2_B_pre)), 5),
                "baseB_G2_pre_ci95": [round(x, 5) for x in t_ci_95(g2_B_pre)],
                "baseB_G2_exact_seeds": sum(int(r["base_B_pair_consistency_multi"]["g2_exact_pre"]) for r in fresh_recs),
                "wilcoxon_P4a_U5": t_P4a_u5,
                "wilcoxon_P4b_U5b": t_P4b_u5b,
                "wilcoxon_P4c_G2_gt_chance": t_P4c_g2,
            },
            "P5": {
                "verdict": "PASS" if p5_pass else "FAIL",
                "p_raw": raw_ps[4],
                "p_holm": holm_ps[4],
                "non_vacuous_verified": p5_nonvac,
                "v1_digest_changed": f"{p5_v1_changed}/{n}",
                "setA_triggers_min_max": [int(min(p5_sa_trigs)), int(max(p5_sa_trigs))],
                "setA_coupled_mean": round(float(np.mean(p5_sa_coup)), 5),
                "setA_op_off_mean": round(float(np.mean(p5_sa_off)), 5),
                "setA_gap_mean": round(float(np.mean(p5_sa_gap)), 5),
                "setA_gap_ci95": [round(x, 5) for x in t_ci_95(p5_sa_gap)],
                "setA_flips_total": int(sum(p5_sa_flips)),
                "fixed_J16_coupled_mean": round(float(np.mean(p5_fix_coup)), 5),
                "fixed_J16_flips_total": int(sum(p5_fix_flips)),
                "post_live_adv_G2_mean": round(float(np.mean(p5_g2_live)), 5),
                "wilcoxon_P5_acc_gt_fixed": t_P5_acc,
                "wilcoxon_P5_flips_lt_fixed": t_P5_flips,
            },
        },
        "per_seed_summary": [
            {
                "seed": int(r["seed"]),
                "A_G2_pre": r["base_A_baseline_single"]["g2_test_acc_pre"],
                "A1_G2_unfr": r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["G2_test_acc_post"],
                "A2_G2_frz": r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["G2_test_acc_post"],
                "A3_G2_postB": r["base_A_baseline_single"]["P2_fork_A3_G2B_single"]["G2_test_acc_post"],
                "A4_64std_tr": r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_64_std"]["triggers"],
                "A4_64adv_G2": r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_64_adv"]["G2_test_acc_post_stream"],
                "A5_U5_fl": r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5_6cycle_64"]["heldout_flips"],
                "A5_U5b_fl": r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5b_frustrated7_64"]["heldout_flips"],
                "B_G2_pre": r["base_B_pair_consistency_multi"]["g2_test_acc_pre"],
                "B1_G2_postSA": r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_test_acc_post"],
                "B2_G2_postB": r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2_test_acc_post"],
                "B2_G2B": r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2B_perm_test_acc"],
                "B3_64std_tr": r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_64_std"]["triggers"],
                "B3_64adv_G2": r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_64_adv"]["G2_test_acc_post_stream"],
                "B4_U5_fl": r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]["heldout_flips"],
                "B4_U5b_fl": r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["heldout_flips"],
                "P5_SA_coup": r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["acc_coupled"],
                "P5_SA_off": r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["acc_op_off"],
                "P5_SA_fix": r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]["acc_coupled"],
            }
            for r in fresh_recs
        ],
    }

    ep = results["endpoints"]
    lines = [
        "# Wave 4 Track 4B (`d403_v1_pair_consistency`) — Confirmatory Report",
        "",
        f"> **Preregistered confirmatory study (`n = {n}` fresh seeds `{fresh_seeds[0]}-{fresh_seeds[-1]}`)**, strictly disjoint from `d393` (`221-240`), `d398` (`241-260`), and `d401` (`261-270`). Locked at `{lock['locked_utc']}` against unmodified `v1` core (`{lock['v1_core_tree_sha256']}`). All statistics, exact integerized Wilcoxon ranks, Holm-Bonferroni adjustments (`m = 5`), conditional-Poisson 95% CIs, and verdicts are computed mechanically from disk with zero hardcoded observed strings.",
        "",
        "## 1. Executive Summary (`P1-P5`, Holm-Bonferroni `m = 5` Family)",
        "",
        "| Endpoint | Physical Mechanism Tested | Verdict | Key Observed Result (Mechanically Computed) | Exact Raw p | Holm p |",
        "|---|---|---|---|---:|---:|",
        f"| `P1` | `W/c`-freeze causal proof (common-base Fork A2 vs A1) | **{ep['P1']['verdict']}** | G2 pre=`{ep['P1']['g2_pre_mean']:.4f}` -> unfrozen=`{ep['P1']['g2_unfrozen_post_mean']:.4f}` (Δ=`{ep['P1']['g2_unfrozen_delta_mean']:+.4f}`) vs `W/c`-frozen=`{ep['P1']['g2_frozen_post_mean']:.4f}` (Δ=`{ep['P1']['g2_frozen_delta_mean']:+.4f}`); Set-A=`{ep['P1']['setA_unfrozen_mean']:.4f}` vs `{ep['P1']['setA_frozen_mean']:.4f}` | `{fmt_p(ep['P1']['p_raw'])}` | `{fmt_p(ep['P1']['p_holm'])}` |",
        f"| `P2` | Cluster-routed multi-readout coexistence (`M2`, zero task IDs) | **{ep['P2']['verdict']}** | Set-A ΔG2: `{ep['P2']['P2a_setA']['baseB_g2_delta_mean']:+.4f}` vs `{ep['P2']['P2a_setA']['baseA_g2_delta_mean']:+.4f}`; G2+`G2_B_perm` ΔG2: `{ep['P2']['P2b_G2B_perm']['baseB_g2_delta_mean']:+.4f}` vs `{ep['P2']['P2b_G2B_perm']['baseA_g2_delta_mean']:+.4f}`, `G2_B_perm`=`{ep['P2']['P2b_G2B_perm']['baseB_g2b_mean']:.4f}` (distinct banks `{ep['P2']['P2b_G2B_perm']['baseB_distinct_banks_count']}/{n}`) | `{fmt_p(ep['P2']['p_raw_iut'])}` | `{fmt_p(ep['P2']['p_holm'])}` |",
        f"| `P3` | `64`-rep uncapped `S9` protection (`M1+M2` vs `baseline_single`) | **{ep['P3']['verdict']}** | 64-rep std triggers: `{ep['P3']['baseB_64_std_triggers']}` (`{ep['P3']['baseB_64_std_rate']:.6f}`) vs `{ep['P3']['baseA_64_std_triggers']}` (`{ep['P3']['baseA_64_std_rate']:.6f}`); 64-rep adv ΔG2: `{ep['P3']['baseB_64_adv_g2_delta_mean']:+.4f}` vs `{ep['P3']['baseA_64_adv_g2_delta_mean']:+.4f}` (sat=`{ep['P3']['uncapped_sat_total']}`) | `{fmt_p(ep['P3']['p_raw_iut'])}` | `{fmt_p(ep['P3']['p_holm'])}` |",
        f"| `P4` | `U5` (6-cycle) + `U5b` (7-edge frustrated `3x3`) rejection vs `G2` | **{ep['P4']['verdict']}** | `U5` flips: `{ep['P4']['baseB_U5_flips']}` (`{ep['P4']['baseB_U5_rate']:.4f}`) vs `{ep['P4']['baseA_U5_flips']}` (`{ep['P4']['baseA_U5_rate']:.4f}`); `U5b` flips: `{ep['P4']['baseB_U5b_flips']}` (`{ep['P4']['baseB_U5b_rate']:.4f}`, fact=`{ep['P4']['baseB_U5b_factored_count']}`) vs `{ep['P4']['baseA_U5b_flips']}` (`{ep['P4']['baseA_U5b_rate']:.4f}`); `G2`=`{ep['P4']['baseB_G2_pre_mean']:.4f}` (`{ep['P4']['baseB_G2_exact_seeds']}/{n}` exact) | `{fmt_p(ep['P4']['p_raw_iut'])}` | `{fmt_p(ep['P4']['p_holm'])}` |",
        f"| `P5` | Non-vacuous live-`v1` `Set-A-Hard` retention (`live_v1_adv`) | **{ep['P5']['verdict']}** | `v1` changed `{ep['P5']['v1_digest_changed']}`, trigs `[min,max]={ep['P5']['setA_triggers_min_max']}`; Set-A coupled=`{ep['P5']['setA_coupled_mean']:.4f}` vs `op_off`=`{ep['P5']['setA_op_off_mean']:.4f}` (gap=`{ep['P5']['setA_gap_mean']:+.4f}`, flips=`{ep['P5']['setA_flips_total']}`) vs common-base `fixed_J16`=`{ep['P5']['fixed_J16_coupled_mean']:.4f}` (flips=`{ep['P5']['fixed_J16_flips_total']}`); post-live `G2`=`{ep['P5']['post_live_adv_G2_mean']:.4f}` | `{fmt_p(ep['P5']['p_raw'])}` | `{fmt_p(ep['P5']['p_holm'])}` |",
        "",
        "## 2. Provenance & Verification Gates (`G1-G6`)",
        "",
        "| Gate | Verdict | Observed Evidence |",
        "|---|---|---|",
        f"| `G1` Fresh run timeline (`ts` & `mtime` > `locked_utc`) | **{'PASS' if gates['G1_timeline']['pass'] else 'FAIL'}** | lock=`{gates['G1_timeline']['locked_utc']}`, earliest=`{gates['G1_timeline']['earliest_ts']}`, latest=`{gates['G1_timeline']['latest_ts']}`, ts=`{gates['G1_timeline']['ts_after_lock']}`, mtime=`{gates['G1_timeline']['mtime_after_lock']}` |",
        f"| `G2` Locked script & embedded run SHAs + `d1244` | **{'PASS' if gates['G2_script_and_embedded_shas']['pass'] else 'FAIL'}** | all_scripts=`{all(v['match'] for v in gates['G2_script_and_embedded_shas']['script_checks'].values())}`, n4_match=`{gates['G2_script_and_embedded_shas']['n4_sha_ok']}`, d1244_match=`{gates['G2_script_and_embedded_shas']['d1244_ok']}`, emb_mismatches=`{len(gates['G2_script_and_embedded_shas']['embedded_mismatches'])}` |",
        f"| `G3` Pre-stream `max_slots=32` non-saturation | **{'PASS' if gates['G3_pre_stream_non_saturation']['pass'] else 'FAIL'}** | max pre-stream slot bound = `{gates['G3_pre_stream_non_saturation']['max_pre_stream_slot']} < {gates['G3_pre_stream_non_saturation']['pre_stream_cap']}` |",
        f"| `G4` Unmodified `v1` working tree (`organism/`) | **{'PASS' if gates['G4_v1_working_tree']['pass'] else 'FAIL'}** | tree=`{gates['G4_v1_working_tree']['v1_core_tree_sha256_live']}`, status=`'{gates['G4_v1_working_tree']['organism_status_short']}'`, head_match=`{gates['G4_v1_working_tree']['head_matches_lock']}` |",
        f"| `G5` `N4` bit-identity (`I_op=0` & `_force_op_off`) + Bank-0/1 gradchecks | **{'PASS' if gates['G5_n4_and_gradchecks']['pass'] else 'FAIL'}** | `I_op=0`: `{gates['G5_n4_and_gradchecks']['op0_diffs']}` (`{gates['G5_n4_and_gradchecks']['op0_branch_eq_factored']}`); `_force_op_off`: `{gates['G5_n4_and_gradchecks']['force_off_diffs']}`; gradcheck Bank-0 cos=`{gates['G5_n4_and_gradchecks']['bank0_actual_cos']}`, Bank-1 cos=`{gates['G5_n4_and_gradchecks']['bank1_actual_cos']}` (`zero_leak={gates['G5_n4_and_gradchecks']['bank1_zero_leak']}`) |",
        f"| `G6` Per-run seed, cohort & config integrity | **{'PASS' if gates['G6_config_and_seed_integrity']['pass'] else 'FAIL'}** | `{gates['G6_config_and_seed_integrity']['n_seeds']}/{n}` seeds matched, mismatches=`{len(gates['G6_config_and_seed_integrity']['mismatches'])}` |",
        "",
        "## 3. Exact Statistical Contrasts (Integerized Paired Wilcoxon, Sign Test & Common-Base Sensitivity)",
        "",
        "| Contrast | Scale | Mean A | Mean B | Mean Diff [95% CI] | Pos/Neg/Tie | W | Wilcoxon p | Sign p |",
        "|---|---:|---:|---:|---|---|---:|---:|---:|",
    ]

    contrast_rows = [
        ("P1: `W/c`-frozen > unfrozen G2 post-Set-A (common-base A2 vs A1)", t_P1),
        ("P2a: Multi-readout > baseline ΔG2 after Set-A-Hard (B1 vs A1)", t_P2a),
        ("P2b: Multi-readout > baseline ΔG2 after `G2_B_perm` (B2 vs A3)", t_P2b),
        ("P3a: Baseline > `M1+M2` 64-rep std triggers (A4 vs B3)", t_P3a_tr),
        ("P3b: `M1+M2` > baseline 64-rep adv ΔG2 (B3 vs A4)", t_P3b_g2),
        ("P3 sensitivity (common-base A4): baseline > M1M2 64-rep std triggers", t_P3_cb_tr),
        ("P3 sensitivity (common-base A4): M1M2 > baseline 64-rep adv ΔG2", t_P3_cb_g2),
        ("P4a: Baseline > `M1+M2` `U5` (6-cycle) held-out flips (A5 vs B4)", t_P4a_u5),
        ("P4b: Baseline > `M1+M2` `U5b` (7-edge frustrated) flips (A5 vs B4)", t_P4b_u5b),
        ("P4c: `M1+M2` `G2` pre > 0.25 chance (Base B)", t_P4c_g2),
        ("P5: `M1+M2` > common-base `fixed_J16` Set-A-Hard acc (`live_v1_adv`)", t_P5_acc),
        ("P5: Common-base `fixed_J16` > `M1+M2` Set-A-Hard flips (`live_v1_adv`)", t_P5_flips),
    ]
    for label, ct in contrast_rows:
        sc_str = f"×{ct['integer_scale']}" if ct["integer_scale"] is not None else "raw"
        lines.append(
            f"| {label} | {sc_str} | {ct['mean_a']:.5f} | {ct['mean_b']:.5f} | "
            f"{ct['mean_diff']:+.5f} [{ct['diff_ci95'][0]:+.5f}, {ct['diff_ci95'][1]:+.5f}] | "
            f"{ct['pos']}/{ct['neg']}/{ct['tie']} | {ct['wilcoxon_stat']:.1f} | "
            f"`{fmt_p(ct['wilcoxon_p'])}` | `{fmt_p(ct['sign_test_p'])}` |"
        )

    lines += [
        "",
        "## 4. Exposure Ratios & Conditional-Poisson 95% CIs (`P3`, Unclustered Caveat)",
        "",
        "| Comparison | Count 1 / Pres 1 | Count 2 / Pres 2 | Rate Ratio | Cond-Poisson 95% CI |",
        "|---|---:|---:|---:|---|",
        f"| `baseline_single` 64-rep vs 16-rep std | `{rr_A4_64_vs_16['k1']}/{rr_A4_64_vs_16['t1']}` | `{rr_A4_64_vs_16['k2']}/{rr_A4_64_vs_16['t2']}` | `{rr_A4_64_vs_16['ratio']}` | `{rr_A4_64_vs_16['ci95']}` |",
        f"| `pair_consistency_multi` 64-rep vs 16-rep std | `{rr_B3_64_vs_16['k1']}/{rr_B3_64_vs_16['t1']}` | `{rr_B3_64_vs_16['k2']}/{rr_B3_64_vs_16['t2']}` | `{rr_B3_64_vs_16['ratio']}` | `{rr_B3_64_vs_16['ci95']}` |",
        f"| `baseline_single` vs `pair_consistency_multi` (64-rep std) | `{rr_A4_vs_B3_64['k1']}/{rr_A4_vs_B3_64['t1']}` | `{rr_A4_vs_B3_64['k2']}/{rr_A4_vs_B3_64['t2']}` | `{rr_A4_vs_B3_64['ratio']}` | `{rr_A4_vs_B3_64['ci95']}` |",
        "",
        "## 5. Per-Seed Table (`271-285`, All `n = 15` Fresh Seeds)",
        "",
        "| Seed | A:G2 pre | A1:unfr | A2:frz | A4:64tr | A4:64advG2 | A5:U5/U5b | B:G2 pre | B1:postSA | B2:G2/G2B | B3:64tr | B3:64advG2 | B4:U5/U5b | P5:Coup/Off/Fix |",
        "|---:|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---:|---|---|",
    ]
    for row in results["per_seed_summary"]:
        lines.append(
            f"| {row['seed']} | {row['A_G2_pre']:.3f} | {row['A1_G2_unfr']:.3f} | {row['A2_G2_frz']:.3f} | "
            f"{row['A4_64std_tr']} | {row['A4_64adv_G2']:.3f} | {row['A5_U5_fl']}/{row['A5_U5b_fl']} | "
            f"{row['B_G2_pre']:.3f} | {row['B1_G2_postSA']:.3f} | {row['B2_G2_postB']:.3f}/{row['B2_G2B']:.3f} | "
            f"{row['B3_64std_tr']} | {row['B3_64adv_G2']:.3f} | {row['B4_U5_fl']}/{row['B4_U5b_fl']} | "
            f"{row['P5_SA_coup']:.3f}/{row['P5_SA_off']:.3f}/{row['P5_SA_fix']:.3f} |"
        )

    md_text = "\n".join(lines) + "\n"
    lint_errs = lint_markdown_tables(md_text)
    if lint_errs:
        raise RuntimeError(f"Markdown table lint failed with {len(lint_errs)} errors: {lint_errs[:5]}")

    res_path = os.path.join(OUT_ROOT, "results.json")
    rep_path = os.path.join(OUT_ROOT, "REPORT.md")
    man_path = os.path.join(OUT_ROOT, "manifest_sha256.json")

    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    with open(rep_path, "w") as f:
        f.write(md_text)

    manifest_full = dict(gates["manifest_sha256"])
    manifest_full["results.json"] = sha256_file(res_path)
    manifest_full["REPORT.md"] = sha256_file(rep_path)
    with open(man_path, "w") as f:
        json.dump(manifest_full, f, indent=2, sort_keys=True)

    print(f"[REPORT] Generated {rep_path}, {res_path}, {man_path} | table_lint_errors=0 | all_gates={gates['all_gates_pass']}", flush=True)
    for k in ("P1", "P2", "P3", "P4", "P5"):
        print(f"  {k}: {ep[k]['verdict']} (p_holm={fmt_p(ep[k]['p_holm'])})", flush=True)
    if not gates["all_gates_pass"]:
        sys.exit(3)


if __name__ == "__main__":
    main()

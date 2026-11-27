#!/usr/bin/env python3
"""
Deterministic Report Generator, Provenance Auditor & Table Linter (`generate_report.py`)
for Wave 5 Track 5D (`d407_v1_true_holonomy`, Fresh Seeds 286-300, n=15).

STRICT DETERMINISM, EXACT 2^m SIGN-FLIP P-VALUES & ZERO BARE ASSERTS:
  - Reads ONLY `PREREG_LOCK.json`, `runs/n4_v1.json`, and `runs/d407_fresh_s286..300.json`.
  - Uses ZERO wall-clock timestamps in outputs -> bit-for-bit identical under `python3` vs `python3 -O`.
  - Computes EVERY Wilcoxon p-value via exact brute-force 2^m conditional sign-flip enumeration over
    doubled integer midranks (zeros dropped) — ZERO asymptotic fallback!
  - Enforces verification gates G1-G6 (including min(start_utc) > locked_utc, git_status_organism == "",
    zero bare asserts, multi-seed N4, Bank-0/1 shared-slot gradchecks, and 0 Markdown table lint errors).
"""
from __future__ import annotations

import ast
import datetime
import hashlib
import json
import math
import os
import re
import subprocess
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_true_holonomy"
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
    m = float(np.mean(a)) if n > 0 else 0.0
    if n < 2:
        return (m, m)
    se = float(np.std(a, ddof=1)) / math.sqrt(n)
    tcrit = float(scipy_stats.t.ppf(0.975, df=n - 1))
    return (m - tcrit * se, m + tcrit * se)


def exact_wilcoxon_signflip_greater(
    a: list[float],
    b: list[float],
    integer_scale: int = 1,
) -> dict:
    """
    Exact conditional 1-sided ('greater') Wilcoxon signed-rank test via brute-force 2^m enumeration
    over exact doubled integer midranks (zeros dropped). Zero asymptotic fallback!
    """
    x = np.asarray(a, dtype=float)
    y = np.asarray(b, dtype=float)
    d_float = x - y
    diffs = [int(round(xi * integer_scale)) - int(round(yi * integer_scale)) for xi, yi in zip(a, b)]
    nz = [d for d in diffs if d != 0]
    m = len(nz)
    pos = sum(1 for d in diffs if d > 0)
    neg = sum(1 for d in diffs if d < 0)
    tie = sum(1 for d in diffs if d == 0)
    ci_lo, ci_hi = t_ci_95(d_float.tolist()) if len(d_float) > 0 else (0.0, 0.0)

    if m == 0:
        return {
            "n": len(diffs),
            "n_nonzero": 0,
            "integer_scale": integer_scale,
            "mean_a": round(float(np.mean(x)), 6) if len(x) else 0.0,
            "mean_b": round(float(np.mean(y)), 6) if len(y) else 0.0,
            "mean_diff": round(float(np.mean(d_float)), 6) if len(d_float) else 0.0,
            "diff_ci95": [round(ci_lo, 5), round(ci_hi, 5)],
            "pos": 0,
            "neg": 0,
            "tie": tie,
            "W_plus": 0.0,
            "exact_num": 1,
            "exact_den": 1,
            "exact_p": 1.0,
            "exact_fraction": "1/1",
            "sign_test_p": 1.0,
        }

    abs_nz = np.array([abs(d) for d in nz], dtype=np.int64)
    ranks = scipy_stats.rankdata(abs_nz, method="average")
    ranks_2x = np.rint(ranks * 2.0).astype(np.int64)
    if not bool(np.allclose(ranks * 2.0, ranks_2x, atol=1e-12)):
        raise RuntimeError(f"Non-half-integer midranks encountered: {ranks}")

    pos_mask = np.array([d > 0 for d in nz], dtype=bool)
    w_obs_2x = int(np.sum(ranks_2x[pos_mask]))
    w_obs = float(w_obs_2x) / 2.0

    if m > 20:
        raise RuntimeError(f"Refusing brute-force 2^m enumeration for m={m} > 20")
    total_assign = 1 << m
    sums = np.zeros(1, dtype=np.int64)
    for r2 in ranks_2x:
        sums = np.concatenate([sums, sums + r2])
    if len(sums) != total_assign:
        raise RuntimeError("Exact enumeration length mismatch")
    ge_count = int(np.sum(sums >= w_obs_2x))
    exact_p = float(ge_count) / float(total_assign)
    sign_p = float(scipy_stats.binomtest(pos, m, 0.5, alternative="greater").pvalue)

    return {
        "n": len(diffs),
        "n_nonzero": m,
        "integer_scale": integer_scale,
        "mean_a": round(float(np.mean(x)), 6),
        "mean_b": round(float(np.mean(y)), 6),
        "mean_diff": round(float(np.mean(d_float)), 6),
        "diff_ci95": [round(ci_lo, 5), round(ci_hi, 5)],
        "pos": pos,
        "neg": neg,
        "tie": tie,
        "W_plus": w_obs,
        "exact_num": ge_count,
        "exact_den": total_assign,
        "exact_p": exact_p,
        "exact_fraction": f"{ge_count}/{total_assign}",
        "sign_test_p": sign_p,
    }


def poisson_rate_ratio_ci_95(k1: int, t1: int, k2: int, t2: int) -> dict:
    """Conditional-Poisson 95% CI (exact Clopper-Pearson; treats presentations as i.i.d., see clustering caveat)."""
    r_point = (k1 / t1) / (k2 / t2) if k2 > 0 else None
    if k1 == 0 and k2 == 0:
        return {"k1": int(k1), "t1": int(t1), "k2": int(k2), "t2": int(t2), "ratio": None, "ci95": [0.0, None]}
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


def verify_gates(lock: dict, n4: dict, fresh_recs: list[dict], fresh_paths: list[str]) -> dict:
    # G1: Start time, finish time, and mtime ALL strictly > locked_utc!
    lock_dt = parse_utc(lock["locked_utc"])
    g1_start_ok = 0
    g1_fin_ok = 0
    g1_mt_ok = 0
    min_start = None
    max_fin = None
    for rec, rp in zip(fresh_recs, fresh_paths):
        st = rec["start_utc"]
        fn = rec["finish_utc"]
        mt = mtime_utc(rp)
        if parse_utc(st) > lock_dt:
            g1_start_ok += 1
        if parse_utc(fn) > lock_dt:
            g1_fin_ok += 1
        if parse_utc(mt) > lock_dt:
            g1_mt_ok += 1
        if min_start is None or st < min_start:
            min_start = st
        if max_fin is None or fn > max_fin:
            max_fin = fn
    n_f = len(fresh_recs)
    g1_pass = bool(n_f == lock["n_fresh_seeds"] and g1_start_ok == n_f and g1_fin_ok == n_f and g1_mt_ok == n_f)

    # G2: Locked script SHAs, 0 bare asserts, n4_v1 SHA, d1244 SHA, and embedded SHAs
    script_checks = {}
    assert_counts = {}
    for fn, exp_sha in lock["script_sha256"].items():
        fp = os.path.join(OUT_ROOT, fn)
        cur_sha = sha256_file(fp)
        script_checks[fn] = {"expected": exp_sha, "actual": cur_sha, "match": bool(cur_sha == exp_sha)}
        tree = ast.parse(open(fp).read(), fp)
        assert_counts[fn] = sum(isinstance(node, ast.Assert) for node in ast.walk(tree))
    exp_org = lock["script_sha256"]["true_holonomy_organ.py"]
    exp_run = lock["script_sha256"]["run_d407.py"]
    exp_v1 = lock["v1_core_tree_sha256"]
    n4_ok = bool(
        sha256_file(os.path.join(RUNS_DIR, "n4_v1.json")) == lock["n4_v1_sha256"]
        and n4["provenance"]["true_holonomy_organ_sha256"] == exp_org
        and n4["provenance"]["run_d407_sha256"] == exp_run
        and n4["provenance"]["v1_core_tree_sha256"] == exp_v1
    )
    emb_bad = []
    for rec, rp in zip(fresh_recs, fresh_paths):
        rel = os.path.relpath(rp, OUT_ROOT)
        if rec.get("true_holonomy_organ_sha256") != exp_org:
            emb_bad.append(f"{rel}: organ sha mismatch")
        if rec.get("run_d407_sha256") != exp_run:
            emb_bad.append(f"{rel}: runner sha mismatch")
        if rec.get("v1_core_tree_sha256") != exp_v1:
            emb_bad.append(f"{rel}: v1 tree sha mismatch")
    d1244_ok = bool(sha256_file(D1244_CFG_PATH) == lock["d1244_config_provenance"]["sha256"])
    g2_pass = bool(
        all(v["match"] for v in script_checks.values())
        and all(v == 0 for v in assert_counts.values())
        and n4_ok and not emb_bad and d1244_ok
    )

    # G3: Pre-stream max_slots=32 non-saturation + uncapped zero-saturation across all streams & spurious
    max_pre = 0
    sat_total = 0
    for rec in fresh_recs:
        for b in rec["pre_stream_slot_bounds_all"].values():
            max_pre = max(max_pre, int(b[0]), int(b[1]))
        a4 = rec["base_A_baseline_single"]["H4_fork_A4_streams"]
        for k in ("baseline_16_std", "baseline_16_adv", "baseline_64_std", "baseline_64_adv",
                  "common_base_M1M2prime_64_std", "common_base_M1M2prime_64_adv"):
            sat_total += int(a4[k]["saturation_hits_s1"]) + int(a4[k]["saturation_hits_s2"])
        b5 = rec["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]
        for k in ("stream_16_std", "stream_16_adv", "stream_64_std", "stream_64_adv"):
            sat_total += int(b5[k]["saturation_hits_s1"]) + int(b5[k]["saturation_hits_s2"])
        for sp in rec["base_B_true_holonomy_settled"]["H1_spurious_64"].values():
            sat_total += int(sp["saturation_hits_total"])
        for k in ("H1_U5b_64", "H1_U5c_64"):
            sat_total += int(rec["base_D_d403_comparator"][k]["saturation_hits_total"])
        for k in ("F1_full_hol", "F2_full_none", "F3_fixed_hol", "F4_fixed_none"):
            sat_total += int(rec["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][k]["saturation_hits_total"])
    g3_pass = bool(max_pre < int(lock["pre_stream_max_slots"]) and sat_total == 0)

    # G4: Live v1 working tree clean & matches lock + every run recorded clean organism/ status
    head = subprocess.check_output(["git", "-C", W2_REPO, "rev-parse", "HEAD"], text=True).strip()
    status_org = subprocess.check_output(
        ["git", "-C", W2_REPO, "status", "--short", "experiments/lm_core/organism/"], text=True
    ).strip()
    ls_out = subprocess.check_output(["git", "-C", W2_REPO, "ls-tree", head, "experiments/lm_core/organism/"], text=True)
    keep = [ln for ln in ls_out.splitlines() if ln.endswith(".py") or ln.endswith("fast_lattice")]
    tree_hash_live = hashlib.sha256(("\n".join(keep) + "\n").encode()).hexdigest()
    runs_clean = all(rec.get("git_status_organism", "DIRTY") == "" for rec in fresh_recs)
    g4_pass = bool(tree_hash_live == exp_v1 and status_org == "" and runs_clean)

    # G5: Multi-seed N4 (101, 102), cross-commit d401, and Bank-0/Bank-1 shared-slot gradchecks
    g5_pass = bool(
        n4.get("all_pass", False)
        and n4["n4_seeds"]["101"]["n4_active_op_branch"]["pass"]
        and n4["n4_seeds"]["102"]["n4_active_op_branch"]["pass"]
        and n4["n4_vs_archived_d401_tree_bit_identity"]["pass"]
        and n4["gradchecks"]["pos_only_bank0_g05_ns00"]["pass"]
        and n4["gradchecks"]["pos_only_bank1_shared_slot_isolation"]["pass"]
        and n4["gradchecks"]["pos_only_bank1_shared_slot_isolation"].get("shared_slot_bank0_zero_leak_verified", False)
    )

    # G6: Non-vacuity of H2 (v1 digest changed 15/15 on all 4 cells & eval triggers > 0 on 15/15)
    h2_v1_ok = True
    h2_trig_ok = True
    for rec in fresh_recs:
        h2 = rec["base_B_true_holonomy_settled"]["H2_P5prime_factorial"]
        for cell in ("F1_full_hol", "F2_full_none", "F3_fixed_hol", "F4_fixed_none"):
            if not h2[cell]["v1_digest_changed"]:
                h2_v1_ok = False
            if int(h2[cell]["post_set_A_hard"]["triggers"]) <= 0:
                h2_trig_ok = False
    g6_pass = bool(h2_v1_ok and h2_trig_ok)

    return {
        "G1_post_lock_start_finish_mtime": {
            "pass": g1_pass,
            "locked_utc": lock["locked_utc"],
            "min_start_utc": min_start,
            "max_finish_utc": max_fin,
            "start_after_lock_count": g1_start_ok,
            "finish_after_lock_count": g1_fin_ok,
            "mtime_after_lock_count": g1_mt_ok,
        },
        "G2_script_n4_d1244_hashes_and_zero_asserts": {
            "pass": g2_pass,
            "script_checks": script_checks,
            "bare_assert_counts": assert_counts,
            "n4_sha_match": n4_ok,
            "d1244_sha_match": d1244_ok,
            "embedded_mismatches": emb_bad,
        },
        "G3_slot_bounds_and_zero_saturation": {
            "pass": g3_pass,
            "max_pre_stream_slot": max_pre,
            "pre_stream_limit": int(lock["pre_stream_max_slots"]),
            "total_uncapped_saturation_hits": sat_total,
        },
        "G4_v1_core_unmodified_and_clean": {
            "pass": g4_pass,
            "live_head": head,
            "live_tree_sha256": tree_hash_live,
            "organism_status_short": status_org,
            "all_runs_recorded_clean_organism": runs_clean,
        },
        "G5_n4_multiseed_and_shared_slot_gradchecks": {
            "pass": g5_pass,
        },
        "G6_H2_non_vacuity": {
            "pass": g6_pass,
            "all_cells_v1_changed": h2_v1_ok,
            "all_cells_eval_triggers_gt_0": h2_trig_ok,
        },
        "all_gates_pass": bool(g1_pass and g2_pass and g3_pass and g4_pass and g5_pass and g6_pass),
    }


def main():
    lock = json.load(open(os.path.join(OUT_ROOT, "PREREG_LOCK.json")))
    n4 = json.load(open(os.path.join(RUNS_DIR, "n4_v1.json")))
    fresh_seeds = [int(s) for s in lock["fresh_seeds"]]
    fresh_paths = [os.path.join(RUNS_DIR, f"d407_fresh_s{s}.json") for s in fresh_seeds]
    missing = [p for p in fresh_paths if not os.path.exists(p)]
    if missing:
        raise RuntimeError(f"Missing {len(missing)} fresh run files: {missing[:5]}")
    recs = [json.load(open(p)) for p in fresh_paths]
    gates = verify_gates(lock, n4, recs, fresh_paths)

    # =========================================================================
    # H1: True Holonomy Rejection (U5b, U5c, U5) + FN Control (U5_add6) + G2/G2B
    # =========================================================================
    u5b_B_flips = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5b_frustrated7_64"]["heldout_flips"]) for r in recs]
    u5b_D_flips = [int(r["base_D_d403_comparator"]["H1_U5b_64"]["heldout_flips"]) for r in recs]
    u5b_tot = sum(int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5b_frustrated7_64"]["heldout_presentations"]) for r in recs)

    u5c_B_flips = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5c_impossible_holonomy_64"]["heldout_flips"]) for r in recs]
    u5c_D_flips = [int(r["base_D_d403_comparator"]["H1_U5c_64"]["heldout_flips"]) for r in recs]
    u5c_tot = sum(int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5c_impossible_holonomy_64"]["heldout_presentations"]) for r in recs)

    u5_B_flips = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_6cycle_64"]["heldout_flips"]) for r in recs]
    u5_B_fact = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_6cycle_64"]["heldout_factored_count"]) for r in recs]
    u5_tot = sum(int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_6cycle_64"]["heldout_presentations"]) for r in recs)

    u5_add6_fact = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_add6_fn_control_64"]["heldout_factored_count"]) for r in recs]
    u5_add6_flips = [int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_add6_fn_control_64"]["heldout_flips"]) for r in recs]
    u5_add6_tot = sum(int(r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5_add6_fn_control_64"]["heldout_presentations"]) for r in recs)

    g2_B_pre = [float(r["base_B_true_holonomy_settled"]["G2_pre_test_acc"]) for r in recs]
    g2b_B_disj = [float(r["base_B_true_holonomy_settled"]["G2B_disjoint"]["G2B_disjoint_test_acc"]) for r in recs]
    g2_B_after_disj = [float(r["base_B_true_holonomy_settled"]["G2B_disjoint"]["G2_post_test_acc"]) for r in recs]

    h1a_w = exact_wilcoxon_signflip_greater(u5b_D_flips, u5b_B_flips, integer_scale=1)
    h1b_w = exact_wilcoxon_signflip_greater(g2_B_pre, [0.25] * len(recs), integer_scale=144)
    u5b_B_rate = sum(u5b_B_flips) / max(u5b_tot, 1)
    u5b_D_rate = sum(u5b_D_flips) / max(u5b_tot, 1)
    u5c_B_rate = sum(u5c_B_flips) / max(u5c_tot, 1)
    u5c_D_rate = sum(u5c_D_flips) / max(u5c_tot, 1)
    u5_B_rate = sum(u5_B_flips) / max(u5_tot, 1)
    u5_add6_fn_rate = 1.0 - (sum(u5_add6_fact) / max(u5_add6_tot, 1))
    p_H1_raw = max(h1a_w["exact_p"], h1b_w["exact_p"])

    # =========================================================================
    # H2: P5' Unconfounded 2x2 Common-Base Factorial on o_B1 under live_v1_adv
    # =========================================================================
    cells = ("F1_full_hol", "F2_full_none", "F3_fixed_hol", "F4_fixed_none")
    h2_acc = {c: [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["acc_coupled"]) for r in recs] for c in cells}
    h2_off = {c: [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["acc_op_off"]) for r in recs] for c in cells}
    h2_gap = {c: [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["gap_coupled_minus_off"]) for r in recs] for c in cells}
    h2_gv1 = {c: [r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["trigger_telemetry"]["mean_g_v1"] for r in recs] for c in cells}
    h2_gc = {c: [r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["trigger_telemetry"]["mean_g_comp"] for r in recs] for c in cells}
    h2_J = {c: [r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["trigger_telemetry"]["mean_J_eff"] for r in recs] for c in cells}
    h2_flips = {c: sum(int(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["flips_happened"]) for r in recs) for c in cells}
    h2_fchk = {c: sum(int(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["flips_checked"]) for r in recs) for c in cells}
    h2_dirs = {
        c: {
            dk: sum(int(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["flip_direction_counts"][dk]) for r in recs)
            for dk in ("flip_helped", "flip_hurt", "flip_neutral_wrong_to_wrong", "no_flip_both_correct", "no_flip_both_wrong")
        }
        for c in cells
    }
    h2_cue_trigs = {
        c: {
            str(ci): sum(int(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["post_set_A_hard"]["per_cue_triggers"].get(str(ci), 0)) for r in recs)
            for ci in range(6)
        }
        for c in cells
    }

    h2a_pure_hol_w = exact_wilcoxon_signflip_greater(h2_acc["F3_fixed_hol"], h2_acc["F4_fixed_none"], integer_scale=144)
    h2b_full_w = exact_wilcoxon_signflip_greater(h2_acc["F1_full_hol"], h2_acc["F4_fixed_none"], integer_scale=144)
    h2_gv1_main_w = exact_wilcoxon_signflip_greater(h2_acc["F2_full_none"], h2_acc["F4_fixed_none"], integer_scale=144)
    h2_incr_hol_w = exact_wilcoxon_signflip_greater(h2_acc["F1_full_hol"], h2_acc["F2_full_none"], integer_scale=144)
    p_H2_raw = max(h2a_pure_hol_w["exact_p"], h2b_full_w["exact_p"])

    # =========================================================================
    # H3: M2' Shared-Factor (G2_B_shared) + Multi-Bridge (SetA_bridge2) vs d403 M2
    # =========================================================================
    h3a_B_delta = [float(r["base_B_true_holonomy_settled"]["H3a_G2B_shared"]["G2_delta"]) for r in recs]
    h3a_D_delta = [float(r["base_D_d403_comparator"]["H3a_G2B_shared"]["G2_delta"]) for r in recs]
    h3a_B_sh_acc = [float(r["base_B_true_holonomy_settled"]["H3a_G2B_shared"]["G2B_shared_test_acc"]) for r in recs]
    h3a_D_sh_acc = [float(r["base_D_d403_comparator"]["H3a_G2B_shared"]["G2B_shared_test_acc"]) for r in recs]
    h3a_B_distinct = sum(
        1 for r in recs
        if set(r["base_B_true_holonomy_settled"]["H3a_G2B_shared"]["G2_banks_after"]).isdisjoint(
            set(r["base_B_true_holonomy_settled"]["H3a_G2B_shared"]["G2B_shared_banks"])
        ) and len(r["base_B_true_holonomy_settled"]["H3a_G2B_shared"]["G2B_shared_banks"]) > 0
    )
    h3a_D_distinct = sum(
        1 for r in recs
        if set(r["base_D_d403_comparator"]["H3a_G2B_shared"]["G2_banks_after"]).isdisjoint(
            set(r["base_D_d403_comparator"]["H3a_G2B_shared"]["G2B_shared_banks"])
        ) and len(r["base_D_d403_comparator"]["H3a_G2B_shared"]["G2B_shared_banks"]) > 0
    )

    h3b_B_delta = [float(r["base_B_true_holonomy_settled"]["H3b_SetA_bridge2"]["G2_delta"]) for r in recs]
    h3b_D_delta = [float(r["base_D_d403_comparator"]["H3b_SetA_bridge2"]["G2_delta"]) for r in recs]

    h3a_w = exact_wilcoxon_signflip_greater(h3a_B_delta, h3a_D_delta, integer_scale=144)
    h3b_w = exact_wilcoxon_signflip_greater(h3b_B_delta, h3b_D_delta, integer_scale=144)
    p_H3_raw = max(h3a_w["exact_p"], h3b_w["exact_p"])

    # =========================================================================
    # H4: P3b' Clean Common-Base Stream Protection on Base A
    # =========================================================================
    thr = float(lock["preregistered_endpoints"]["H4_P3bprime_clean_common_base_stream_protection"]["learned_g2_threshold"])
    a4_pre_all = [float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["G2_pre_stream_baseline"]) for r in recs]
    a4_sw_pre_all = [float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["G2_post_switch_pre_stream_M1M2prime"]) for r in recs]
    a4_base_loss_all = [
        max(0.0, -(float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_64_adv"]["G2_test_acc_post_stream"])
                   - float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_64_std"]["G2_test_acc_post_stream"])))
        for r in recs
    ]
    a4_new_loss_all = [
        max(0.0, -(float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_adv"]["G2_test_acc_post_stream"])
                   - float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_std"]["G2_test_acc_post_stream"])))
        for r in recs
    ]
    learned_idx = [i for i, v in enumerate(a4_pre_all) if v >= thr]
    learned_seeds = [fresh_seeds[i] for i in learned_idx]
    h4_learned_w = exact_wilcoxon_signflip_greater(
        [a4_base_loss_all[i] for i in learned_idx],
        [a4_new_loss_all[i] for i in learned_idx],
        integer_scale=144,
    )
    h4_all15_w = exact_wilcoxon_signflip_greater(a4_base_loss_all, a4_new_loss_all, integer_scale=144)
    p_H4_raw = h4_learned_w["exact_p"]

    # =========================================================================
    # H5: Uncapped 64-rep Trigger Reduction & Exposure-Invariance
    # =========================================================================
    a4_tr16 = [int(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_16_std"]["triggers"]) for r in recs]
    a4_tr64 = [int(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_64_std"]["triggers"]) for r in recs]
    cb_tr64 = [int(r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_std"]["triggers"]) for r in recs]
    b5_tr16 = [int(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_16_std"]["triggers"]) for r in recs]
    b5_tr64 = [int(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_std"]["triggers"]) for r in recs]
    pres64_tot = sum(int(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_std"]["total_presentations"]) for r in recs)
    pres16_tot = sum(int(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_16_std"]["total_presentations"]) for r in recs)

    b5_g2_64adv_delta = [
        float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]["G2_test_acc_post_stream"])
        - float(r["base_B_true_holonomy_settled"]["G2_pre_test_acc"])
        for r in recs
    ]

    h5a_cb_w = exact_wilcoxon_signflip_greater(a4_tr64, cb_tr64, integer_scale=1)
    h5b_e2e_w = exact_wilcoxon_signflip_greater(a4_tr64, b5_tr64, integer_scale=1)
    cb_rate64 = sum(cb_tr64) / max(pres64_tot, 1)
    b5_rate64 = sum(b5_tr64) / max(pres64_tot, 1)
    a4_rate64 = sum(a4_tr64) / max(pres64_tot, 1)
    rr_a4_vs_b5 = poisson_rate_ratio_ci_95(sum(a4_tr64), pres64_tot, sum(b5_tr64), pres64_tot)
    rr_a4_vs_cb = poisson_rate_ratio_ci_95(sum(a4_tr64), pres64_tot, sum(cb_tr64), pres64_tot)
    p_H5_raw = max(h5a_cb_w["exact_p"], h5b_e2e_w["exact_p"])

    # Trigger buckets on 64-rep adversarial streams
    bkt_keys = ("both_G2", "mixed", "SetA", "both_new")
    bkt_a4_adv = {k: sum(int(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_64_adv"]["trigger_buckets"][k]) for r in recs) for k in bkt_keys}
    bkt_cb_adv = {k: sum(int(r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_adv"]["trigger_buckets"][k]) for r in recs) for k in bkt_keys}
    bkt_b5_adv = {k: sum(int(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]["trigger_buckets"][k]) for r in recs) for k in bkt_keys}

    # Extra per-seed telemetry & 64std-subset check for full transparency
    a4_64std_all = [float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["baseline_64_std"]["G2_test_acc_post_stream"]) for r in recs]
    learned_64std_idx = [i for i, v in enumerate(a4_64std_all) if v >= thr]
    h4_64std_subset_w = exact_wilcoxon_signflip_greater(
        [a4_base_loss_all[i] for i in learned_64std_idx],
        [a4_new_loss_all[i] for i in learned_64std_idx],
        integer_scale=144,
    )
    per_seed_rows = []
    for i, (s, r) in enumerate(zip(fresh_seeds, recs)):
        b = r["base_B_true_holonomy_settled"]
        d = r["base_D_d403_comparator"]
        a = r["base_A_baseline_single"]["H4_fork_A4_streams"]
        per_seed_rows.append({
            "seed": s,
            "start_utc": r["start_utc"],
            "seconds": r["seconds"],
            "G2_B_pre": b["G2_pre_test_acc"],
            "G2B_disj": b["G2B_disjoint"]["G2B_disjoint_test_acc"],
            "U5b_B_flips": b["H1_spurious_64"]["U5b_frustrated7_64"]["heldout_flips"],
            "U5b_D_flips": d["H1_U5b_64"]["heldout_flips"],
            "U5c_B_flips": b["H1_spurious_64"]["U5c_impossible_holonomy_64"]["heldout_flips"],
            "U5c_D_flips": d["H1_U5c_64"]["heldout_flips"],
            "H2_F1": b["H2_P5prime_factorial"]["F1_full_hol"]["post_set_A_hard"]["acc_coupled"],
            "H2_F2": b["H2_P5prime_factorial"]["F2_full_none"]["post_set_A_hard"]["acc_coupled"],
            "H2_F3": b["H2_P5prime_factorial"]["F3_fixed_hol"]["post_set_A_hard"]["acc_coupled"],
            "H2_F4": b["H2_P5prime_factorial"]["F4_fixed_none"]["post_set_A_hard"]["acc_coupled"],
            "H3a_B_dG2": b["H3a_G2B_shared"]["G2_delta"],
            "H3a_D_dG2": d["H3a_G2B_shared"]["G2_delta"],
            "H3b_B_dG2": b["H3b_SetA_bridge2"]["G2_delta"],
            "H3b_D_dG2": d["H3b_SetA_bridge2"]["G2_delta"],
            "H4_A_pre": a["G2_pre_stream_baseline"],
            "H4_A_loss": round(a4_base_loss_all[i], 6),
            "H4_CB_loss": round(a4_new_loss_all[i], 6),
            "H5_A_tr64": a["baseline_64_std"]["triggers"],
            "H5_CB_tr64": a["common_base_M1M2prime_64_std"]["triggers"],
            "H5_B_tr64": b["H5_fork_B5_streams"]["stream_64_std"]["triggers"],
        })

    # =========================================================================
    # Holm-Bonferroni (m = 5) & Mechanical Verdicts
    # =========================================================================
    raw_ps = [p_H1_raw, p_H2_raw, p_H3_raw, p_H4_raw, p_H5_raw]
    holm_ps = holm_adjust(raw_ps)

    ep = lock["preregistered_endpoints"]
    h1_pass = bool(
        holm_ps[0] < 0.05
        and u5b_B_rate < ep["H1_true_holonomy_rejection_vs_d403_and_G2"]["max_u5b_pooled_flip_rate"]
        and u5c_B_rate < ep["H1_true_holonomy_rejection_vs_d403_and_G2"]["max_u5c_pooled_flip_rate"]
        and u5_B_rate < ep["H1_true_holonomy_rejection_vs_d403_and_G2"]["max_u5_pooled_flip_rate"]
        and float(np.mean(g2_B_pre)) >= ep["H1_true_holonomy_rejection_vs_d403_and_G2"]["min_g2_pre_mean"]
        and float(np.mean(g2b_B_disj)) >= ep["H1_true_holonomy_rejection_vs_d403_and_G2"]["min_g2b_disj_mean"]
    )
    h2_pass = bool(
        holm_ps[1] < 0.05
        and gates["G6_H2_non_vacuity"]["pass"]
        and float(np.mean(h2_gap["F3_fixed_hol"])) >= ep["H2_P5prime_unconfounded_2x2_factorial"]["min_coupled_minus_off_gap"]
        and float(np.mean(h2_gap["F1_full_hol"])) >= ep["H2_P5prime_unconfounded_2x2_factorial"]["min_coupled_minus_off_gap"]
    )
    h3_pass = bool(
        holm_ps[2] < 0.05
        and float(np.mean(h3a_B_delta)) >= ep["H3_M2prime_shared_factor_and_bridge2_merge_stress"]["min_g2_delta_m2prime"]
        and float(np.mean(h3b_B_delta)) >= ep["H3_M2prime_shared_factor_and_bridge2_merge_stress"]["min_g2_delta_m2prime"]
    )
    h4_pass = bool(
        holm_ps[3] < 0.05
        and len(learned_idx) > 0
        and float(np.mean([a4_new_loss_all[i] for i in learned_idx])) <= ep["H4_P3bprime_clean_common_base_stream_protection"]["max_m1m2prime_loss"]
    )
    h5_pass = bool(
        holm_ps[4] < 0.05
        and cb_rate64 < ep["H5_64rep_uncapped_trigger_reduction_and_drift"]["trigger_rate_ceiling_64"]
        and b5_rate64 < ep["H5_64rep_uncapped_trigger_reduction_and_drift"]["trigger_rate_ceiling_64"]
        and abs(float(np.mean(b5_g2_64adv_delta))) <= ep["H5_64rep_uncapped_trigger_reduction_and_drift"]["max_abs_64adv_g2_delta"]
    )

    results = {
        "experiment": "d407_v1_true_holonomy",
        "fresh_seeds": fresh_seeds,
        "n_fresh": len(fresh_seeds),
        "locked_utc": lock["locked_utc"],
        "verification_gates": gates,
        "holm_summary": {
            "H1": {"raw_p": raw_ps[0], "holm_p": holm_ps[0], "verdict": "PASS" if h1_pass else "FAIL"},
            "H2": {"raw_p": raw_ps[1], "holm_p": holm_ps[1], "verdict": "PASS" if h2_pass else "FAIL"},
            "H3": {"raw_p": raw_ps[2], "holm_p": holm_ps[2], "verdict": "PASS" if h3_pass else "FAIL"},
            "H4": {"raw_p": raw_ps[3], "holm_p": holm_ps[3], "verdict": "PASS" if h4_pass else "FAIL"},
            "H5": {"raw_p": raw_ps[4], "holm_p": holm_ps[4], "verdict": "PASS" if h5_pass else "FAIL"},
        },
        "H1": {
            "H1a_U5b_d403_gt_M1prime": h1a_w,
            "H1b_G2_pre_gt_chance": h1b_w,
            "U5b_M1prime_flips": sum(u5b_B_flips), "U5b_d403_flips": sum(u5b_D_flips), "U5b_presentations": u5b_tot,
            "U5b_M1prime_rate": round(u5b_B_rate, 6), "U5b_d403_rate": round(u5b_D_rate, 6),
            "U5c_M1prime_flips": sum(u5c_B_flips), "U5c_d403_flips": sum(u5c_D_flips), "U5c_presentations": u5c_tot,
            "U5c_M1prime_rate": round(u5c_B_rate, 6), "U5c_d403_rate": round(u5c_D_rate, 6),
            "U5_M1prime_flips": sum(u5_B_flips), "U5_M1prime_factored": sum(u5_B_fact), "U5_presentations": u5_tot,
            "U5_M1prime_rate": round(u5_B_rate, 6),
            "U5_add6_FN_control": {
                "factored_count": sum(u5_add6_fact), "flips": sum(u5_add6_flips),
                "presentations": u5_add6_tot, "false_negative_rate": round(u5_add6_fn_rate, 6),
            },
            "G2_pre_mean": round(float(np.mean(g2_B_pre)), 6),
            "G2B_disjoint_mean": round(float(np.mean(g2b_B_disj)), 6),
            "G2_after_disjoint_mean": round(float(np.mean(g2_B_after_disj)), 6),
            "verdict": "PASS" if h1_pass else "FAIL",
        },
        "H2": {
            "H2a_pure_holonomy_F3_gt_F4": h2a_pure_hol_w,
            "H2b_full_F1_gt_F4": h2b_full_w,
            "gv1_main_effect_F2_gt_F4": h2_gv1_main_w,
            "incremental_holonomy_F1_gt_F2": h2_incr_hol_w,
            "cells": {
                c: {
                    "acc_coupled_mean": round(float(np.mean(h2_acc[c])), 6),
                    "acc_op_off_mean": round(float(np.mean(h2_off[c])), 6),
                    "gap_mean": round(float(np.mean(h2_gap[c])), 6),
                    "mean_g_v1": round(float(np.mean([v for v in h2_gv1[c] if v is not None])), 5),
                    "mean_g_comp": round(float(np.mean([v for v in h2_gc[c] if v is not None])), 5),
                    "mean_J_eff": round(float(np.mean([v for v in h2_J[c] if v is not None])), 5),
                    "flips_happened": h2_flips[c],
                    "flips_checked": h2_fchk[c],
                    "flip_directions": h2_dirs[c],
                    "per_cue_triggers": h2_cue_trigs[c],
                }
                for c in cells
            },
            "verdict": "PASS" if h2_pass else "FAIL",
        },
        "H3": {
            "H3a_G2B_shared_M2prime_gt_d403": h3a_w,
            "H3a_M2prime_shared_acc_mean": round(float(np.mean(h3a_B_sh_acc)), 6),
            "H3a_d403_shared_acc_mean": round(float(np.mean(h3a_D_sh_acc)), 6),
            "H3a_M2prime_distinct_banks_count": h3a_B_distinct,
            "H3a_d403_distinct_banks_count": h3a_D_distinct,
            "H3b_SetA_bridge2_M2prime_gt_d403": h3b_w,
            "verdict": "PASS" if h3_pass else "FAIL",
        },
        "H4": {
            "learned_g2_threshold": thr,
            "n_learned_pre_stream": len(learned_idx),
            "learned_seeds": learned_seeds,
            "H4_learned_subset_loss_test": h4_learned_w,
            "H4_64std_subset_loss_test": h4_64std_subset_w,
            "H4_all15_loss_test": h4_all15_w,
            "mean_G2_pre_stream_baseline": round(float(np.mean(a4_pre_all)), 6),
            "mean_G2_post_switch_pre_stream_M1M2prime": round(float(np.mean(a4_sw_pre_all)), 6),
            "verdict": "PASS" if h4_pass else "FAIL",
        },
        "per_seed_summary": per_seed_rows,
        "H5": {
            "H5a_common_base_tr64_test": h5a_cb_w,
            "H5b_end_to_end_tr64_test": h5b_e2e_w,
            "A4_tr16_sum": sum(a4_tr16), "A4_tr64_sum": sum(a4_tr64), "A4_rate64": round(a4_rate64, 6),
            "CB_tr64_sum": sum(cb_tr64), "CB_rate64": round(cb_rate64, 6),
            "B5_tr16_sum": sum(b5_tr16), "B5_tr64_sum": sum(b5_tr64), "B5_rate64": round(b5_rate64, 6),
            "pres16_total": pres16_tot, "pres64_total": pres64_tot,
            "poisson_rr_A4_vs_B5_64": rr_a4_vs_b5,
            "poisson_rr_A4_vs_CB_64": rr_a4_vs_cb,
            "B5_64adv_G2_delta_mean": round(float(np.mean(b5_g2_64adv_delta)), 6),
            "adv64_trigger_buckets": {"A4_baseline": bkt_a4_adv, "A4_cb_M1M2prime": bkt_cb_adv, "B5_M1M2prime": bkt_b5_adv},
            "verdict": "PASS" if h5_pass else "FAIL",
        },
    }

    # Build Markdown REPORT.md purely from computed fields
    md = [
        "# Wave 5 Track 5D (`d407_v1_true_holonomy`) — Confirmatory Report",
        "",
        f"**Preregistered Lock:** `{lock['locked_utc']}` | **Fresh Seeds:** `{fresh_seeds[0]}–{fresh_seeds[-1]}` (`n = {len(fresh_seeds)}`, disjoint from `221–285`) | **v1 Core Tree:** `{lock['v1_core_tree_sha256'][:16]}...`",
        "",
        "All statistics use exact brute-force $2^m$ conditional sign-flip Wilcoxon p-values over doubled integer midranks (zeros dropped; zero asymptotic fallback) with Holm-Bonferroni FWER control (`m = 5`, $\\alpha = 0.05$) and IUT conjunctions.",
        "",
        "## 1. Verification & Provenance Gates (`G1–G6`)",
        "",
        "| Gate | Check | Status | Key Evidence |",
        "|---|---|---|---|",
        f"| G1 | Post-lock timeline (`start_utc`, `finish_utc`, `mtime > locked_utc`) | {'PASS' if gates['G1_post_lock_start_finish_mtime']['pass'] else 'FAIL'} | min start `{gates['G1_post_lock_start_finish_mtime']['min_start_utc']}`, {gates['G1_post_lock_start_finish_mtime']['start_after_lock_count']}/{len(fresh_seeds)} after lock |",
        f"| G2 | Locked script/N4/d1244 SHA-256 + 0 bare asserts | {'PASS' if gates['G2_script_n4_d1244_hashes_and_zero_asserts']['pass'] else 'FAIL'} | asserts={gates['G2_script_n4_d1244_hashes_and_zero_asserts']['bare_assert_counts']}, emb_bad={len(gates['G2_script_n4_d1244_hashes_and_zero_asserts']['embedded_mismatches'])} |",
        f"| G3 | Pre-stream `< 32` & uncapped (`4096`) 0 saturation | {'PASS' if gates['G3_slot_bounds_and_zero_saturation']['pass'] else 'FAIL'} | max pre-stream={gates['G3_slot_bounds_and_zero_saturation']['max_pre_stream_slot']}, uncapped sat={gates['G3_slot_bounds_and_zero_saturation']['total_uncapped_saturation_hits']} |",
        f"| G4 | Live `v1` core unmodified & clean across all runs | {'PASS' if gates['G4_v1_core_unmodified_and_clean']['pass'] else 'FAIL'} | tree=`{gates['G4_v1_core_unmodified_and_clean']['live_tree_sha256'][:12]}`, clean={gates['G4_v1_core_unmodified_and_clean']['all_runs_recorded_clean_organism']} |",
        f"| G5 | Multi-seed N4 (`101`,`102`), cross-commit d401 & Bank-0/1 shared-slot gradchecks | {'PASS' if gates['G5_n4_multiseed_and_shared_slot_gradchecks']['pass'] else 'FAIL'} | bank0 cos={n4['gradchecks']['pos_only_bank0_g05_ns00']['actual_training_config']['cos_sim']:.6f}, bank1_shared zero_leak={n4['gradchecks']['pos_only_bank1_shared_slot_isolation']['shared_slot_bank0_zero_leak_verified']} |",
        f"| G6 | H2 non-vacuity (`v1` digest changed & triggers `> 0` on 15/15 all 4 cells) | {'PASS' if gates['G6_H2_non_vacuity']['pass'] else 'FAIL'} | v1_chg={gates['G6_H2_non_vacuity']['all_cells_v1_changed']}, trigs_gt0={gates['G6_H2_non_vacuity']['all_cells_eval_triggers_gt_0']} |",
        "",
        "## 2. Preregistered Confirmatory Summary (`H1–H5`, Holm `m = 5`)",
        "",
        "| Endpoint | Description | Raw Exact $p$ | Holm $p$ | Verdict |",
        "|---|---|---|---|---|",
        f"| **H1** | True holonomy (`U5b`, `U5c`, `U5`) vs `d403` + `G2`/`G2B` | `{fmt_p(raw_ps[0])}` | `{fmt_p(holm_ps[0])}` | **{results['holm_summary']['H1']['verdict']}** |",
        f"| **H2** | `P5'` unconfounded 2x2 factorial (`F3>F4` & `F1>F4`) | `{fmt_p(raw_ps[1])}` | `{fmt_p(holm_ps[1])}` | **{results['holm_summary']['H2']['verdict']}** |",
        f"| **H3** | `M2'` shared-factor (`G2_B_shared`) & `SetA_bridge2` vs `d403` | `{fmt_p(raw_ps[2])}` | `{fmt_p(holm_ps[2])}` | **{results['holm_summary']['H3']['verdict']}** |",
        f"| **H4** | `P3b'` common-base 64-rep stream loss (learned `G2 >= 0.90`) | `{fmt_p(raw_ps[3])}` | `{fmt_p(holm_ps[3])}` | **{results['holm_summary']['H4']['verdict']}** |",
        f"| **H5** | 64-rep uncapped false-trigger reduction (CB & E2E) + drift | `{fmt_p(raw_ps[4])}` | `{fmt_p(holm_ps[4])}` | **{results['holm_summary']['H5']['verdict']}** |",
        "",
        "## 3. H1 — True Label-Free Plaquette Holonomy (`M1'`) & `U5_add6` FN Control",
        "",
        "| Benchmark (64 reps/cue) | `M1'` (`plaquette_holonomy`) | `d403` (`plaquette_flatness`) | Exact Sign-Flip $p$ |",
        "|---|---|---|---|",
        f"| `U5b` (7-edge frustrated) | `{sum(u5b_B_flips)}/{u5b_tot}` (`{u5b_B_rate:.4f}`) | `{sum(u5b_D_flips)}/{u5b_tot}` (`{u5b_D_rate:.4f}`) | `{fmt_p(h1a_w['exact_p'])}` (`{h1a_w['exact_fraction']}`, pos/neg/tie={h1a_w['pos']}/{h1a_w['neg']}/{h1a_w['tie']}) |",
        f"| `U5c` (impossible, `cancel==1`) | `{sum(u5c_B_flips)}/{u5c_tot}` (`{u5c_B_rate:.4f}`) | `{sum(u5c_D_flips)}/{u5c_tot}` (`{u5c_D_rate:.4f}`) | — |",
        f"| `U5` (6-cycle arbitrary) | `{sum(u5_B_flips)}/{u5_tot}` (`{u5_B_rate:.4f}`, fact=`{sum(u5_B_fact)}`) | — | — |",
        f"| `U5_add6` (FN control, `C4`-free $Z_4$) | factored `{sum(u5_add6_fact)}/{u5_add6_tot}`, flips `{sum(u5_add6_flips)}/{u5_add6_tot}` (FN=`{u5_add6_fn_rate:.4f}`) | — | Specificity trade-off documented |",
        f"| `G2` pre-test / `G2_B_perm` disjoint | `G2={np.mean(g2_B_pre):.4f}`, `G2B={np.mean(g2b_B_disj):.4f}` (`G2_post={np.mean(g2_B_after_disj):.4f}`) | — | `G2 > 0.25`: `{fmt_p(h1b_w['exact_p'])}` (`{h1b_w['exact_fraction']}`) |",
        "",
        "## 4. H2 — `P5'` Unconfounded 2x2 Common-Base Factorial (`live_v1_adv`)",
        "",
        "| Cell (`arb_mode`, `comp_gate`) | `acc_coupled` | `acc_op_off` | `gap` | `mean g_v1` | `mean g_comp` | `mean J_eff` | Flips (help/hurt/neut) | Bridge/Block Trigs |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for c in cells:
        cd = results["H2"]["cells"][c]
        dd = cd["flip_directions"]
        ct = cd["per_cue_triggers"]
        br_t = ct["0"] + ct["1"]
        bl_t = ct["2"] + ct["3"] + ct["4"] + ct["5"]
        md.append(
            f"| `{c}` | `{cd['acc_coupled_mean']:.4f}` | `{cd['acc_op_off_mean']:.4f}` | `{cd['gap_mean']:+.4f}` | "
            f"`{cd['mean_g_v1']:.4f}` | `{cd['mean_g_comp']:.4f}` | `{cd['mean_J_eff']:.4f}` | "
            f"`{cd['flips_happened']}/{cd['flips_checked']}` (`{dd['flip_helped']}/{dd['flip_hurt']}/{dd['flip_neutral_wrong_to_wrong']}`) | `{br_t}/{bl_t}` |"
        )
    md.extend([
        "",
        f"- **Unconfounded pure `M1'` holonomy main effect (`F3_fixed_hol > F4_fixed_none`, `g_v1 == 1.0`):** `diff = {h2a_pure_hol_w['mean_diff']:+.4f}`, pos/neg/tie = `{h2a_pure_hol_w['pos']}/{h2a_pure_hol_w['neg']}/{h2a_pure_hol_w['tie']}`, exact `p = {fmt_p(h2a_pure_hol_w['exact_p'])}` (`{h2a_pure_hol_w['exact_fraction']}`).",
        f"- **Full `M1' + g_v1` (`F1_full_hol > F4_fixed_none`):** `diff = {h2b_full_w['mean_diff']:+.4f}`, pos/neg/tie = `{h2b_full_w['pos']}/{h2b_full_w['neg']}/{h2b_full_w['tie']}`, exact `p = {fmt_p(h2b_full_w['exact_p'])}` (`{h2b_full_w['exact_fraction']}`).",
        f"- **Pure `g_v1` main effect (`F2_full_none > F4_fixed_none`):** `diff = {h2_gv1_main_w['mean_diff']:+.4f}`, exact `p = {fmt_p(h2_gv1_main_w['exact_p'])}` (`{h2_gv1_main_w['exact_fraction']}`).",
        f"- **Incremental `M1'` over `g_v1` (`F1_full_hol > F2_full_none`):** `diff = {h2_incr_hol_w['mean_diff']:+.4f}`, exact `p = {fmt_p(h2_incr_hol_w['exact_p'])}` (`{h2_incr_hol_w['exact_fraction']}`).",
        "",
        "## 5. H3 — `M2'` Shared-Factor (`G2_B_shared`) & Multi-Bridge (`SetA_bridge2`) Merge Stress Tests",
        "",
        "| Stress Test | `M2'` (`settled_edge_multi`) `ΔG2` | `d403 M2` (`cluster_multi`) `ΔG2` | pos/neg/tie | Exact $p$ | Extra |",
        "|---|---|---|---|---|---|",
        f"| `H3a`: `G2_B_shared` (`f1=0` shared) | `{h3a_w['mean_a']:+.4f}` | `{h3a_w['mean_b']:+.4f}` | `{h3a_w['pos']}/{h3a_w['neg']}/{h3a_w['tie']}` | `{fmt_p(h3a_w['exact_p'])}` (`{h3a_w['exact_fraction']}`) | distinct banks `M2'={h3a_B_distinct}/15` vs `d403={h3a_D_distinct}/15`; `SH_acc={np.mean(h3a_B_sh_acc):.3f}/{np.mean(h3a_D_sh_acc):.3f}` |",
        f"| `H3b`: `SetA_bridge2` (2 core partners/half) | `{h3b_w['mean_a']:+.4f}` | `{h3b_w['mean_b']:+.4f}` | `{h3b_w['pos']}/{h3b_w['neg']}/{h3b_w['tie']}` | `{fmt_p(h3b_w['exact_p'])}` (`{h3b_w['exact_fraction']}`) | 8-cue double-bridge stress |",
        "",
        "## 6. H4 & H5 — Clean Common-Base `P3b'` Stream Protection & 64-Rep Uncapped Trigger Reduction",
        "",
        f"- **H4 (`P3b'` pre-treatment learned-`G2 >= {thr:.2f}` subset, `n = {len(learned_idx)}` seeds `{learned_seeds}`):** `mean loss(A4_baseline) = {h4_learned_w['mean_a']:.4f}` vs `mean loss(A4_M1M2prime) = {h4_learned_w['mean_b']:.4f}`, pos/neg/tie = `{h4_learned_w['pos']}/{h4_learned_w['neg']}/{h4_learned_w['tie']}`, exact `p = {fmt_p(h4_learned_w['exact_p'])}` (`{h4_learned_w['exact_fraction']}`).",
        f"- **H4 (all `n = 15` seeds):** `mean loss(A4_baseline) = {h4_all15_w['mean_a']:.4f}` vs `mean loss(A4_M1M2prime) = {h4_all15_w['mean_b']:.4f}`, pos/neg/tie = `{h4_all15_w['pos']}/{h4_all15_w['neg']}/{h4_all15_w['tie']}`, exact `p = {fmt_p(h4_all15_w['exact_p'])}` (`{h4_all15_w['exact_fraction']}`). Pre-stream `G2` baseline=`{np.mean(a4_pre_all):.4f}`, post-switch `M1'+M2'`=`{np.mean(a4_sw_pre_all):.4f}`.",
        f"- **H5 (64-rep std triggers, `total presentations = {pres64_tot}`):** `A4_baseline = {sum(a4_tr64)}` (`{a4_rate64:.6f}`) vs `A4_cb_M1M2prime = {sum(cb_tr64)}` (`{cb_rate64:.6f}`, exact `p = {fmt_p(h5a_cb_w['exact_p'])}`, cond-Poisson RR=`{rr_a4_vs_cb['ratio']}` CI95 `{rr_a4_vs_cb['ci95']}`) vs `B5_M1M2prime = {sum(b5_tr64)}` (`{b5_rate64:.6f}`, exact `p = {fmt_p(h5b_e2e_w['exact_p'])}`, cond-Poisson RR=`{rr_a4_vs_b5['ratio']}` CI95 `{rr_a4_vs_b5['ci95']}`). *(Note: conditional-Poisson CIs treat presentations as i.i.d. and understate uncertainty under within-seed clustering; paired per-seed exact sign-flip tests govern inference.)*",
        f"- **H5 (`B5` 64-rep adv `ΔG2`):** `{float(np.mean(b5_g2_64adv_delta)):+.5f}`; adv-64 trigger buckets: `A4={bkt_a4_adv}`, `CB={bkt_cb_adv}`, `B5={bkt_b5_adv}`.",
        "",
        "## 7. Full Per-Seed Audit Table (`s286–s300`)",
        "",
        "| Seed | `G2_pre` | `U5b B/D` | `U5c B/D` | `H2 F1/F2/F3/F4` | `H3a ΔG2 B/D` | `H3b ΔG2 B/D` | `H4 A_pre / loss A/CB` | `H5 tr64 A/CB/B` |",
        "|---|---|---|---|---|---|---|---|---|",
    ])
    for row in per_seed_rows:
        md.append(
            f"| `{row['seed']}` | `{row['G2_B_pre']:.3f}` | `{row['U5b_B_flips']}/{row['U5b_D_flips']}` | `{row['U5c_B_flips']}/{row['U5c_D_flips']}` | "
            f"`{row['H2_F1']:.3f}/{row['H2_F2']:.3f}/{row['H2_F3']:.3f}/{row['H2_F4']:.3f}` | "
            f"`{row['H3a_B_dG2']:+.3f}/{row['H3a_D_dG2']:+.3f}` | `{row['H3b_B_dG2']:+.3f}/{row['H3b_D_dG2']:+.3f}` | "
            f"`{row['H4_A_pre']:.3f}` / `{row['H4_A_loss']:.3f}/{row['H4_CB_loss']:.3f}` | "
            f"`{row['H5_A_tr64']}/{row['H5_CB_tr64']}/{row['H5_B_tr64']}` |"
        )
    md.append("")

    md_text = "\n".join(md)
    lint_errs = lint_markdown_tables(md_text)
    if lint_errs:
        raise RuntimeError(f"Markdown table lint failed ({len(lint_errs)} errors): {lint_errs[:5]}")

    res_path = os.path.join(OUT_ROOT, "results.json")
    rep_path = os.path.join(OUT_ROOT, "REPORT.md")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    with open(rep_path, "w") as f:
        f.write(md_text)

    # Write deterministic manifest_sha256.json (zero timestamps!)
    man_files = [
        "PREREG_LOCK.json",
        "true_holonomy_organ.py",
        "run_d407.py",
        "lock_prereg.py",
        "generate_report.py",
        "runs/n4_v1.json",
        "results.json",
        "REPORT.md",
    ] + [f"runs/d407_fresh_s{s}.json" for s in fresh_seeds]
    manifest = {
        "experiment": "d407_v1_true_holonomy",
        "n_files": len(man_files),
        "files": {rel: sha256_file(os.path.join(OUT_ROOT, rel)) for rel in man_files},
    }
    man_path = os.path.join(OUT_ROOT, "manifest_sha256.json")
    with open(man_path, "w") as f:
        json.dump(manifest, f, indent=2)

    verdict_str = ", ".join(f"{k}:{v['verdict']}" for k, v in results["holm_summary"].items())
    print(
        f"[REPORT] Generated {res_path}, {rep_path}, {man_path} | "
        f"all_gates_pass={gates['all_gates_pass']} | table_lint_errors=0 | "
        f"verdicts={{ {verdict_str} }}",
        flush=True,
    )
    if not gates["all_gates_pass"]:
        sys.exit(2)


if __name__ == "__main__":
    main()

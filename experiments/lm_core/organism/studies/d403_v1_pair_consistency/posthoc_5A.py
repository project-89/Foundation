#!/usr/bin/env python3
"""
POST-HOC Round-1 Adversarial Audit Script (`posthoc_5A.py`) for `d403_v1_pair_consistency`.

STRICT ISOLATION & IMMUTABILITY:
  - Read-only over all locked artifacts (`PREREG_LOCK.json`, `REPORT.md`, `results.json`,
    `manifest_sha256.json`, `pair_consistency_organ.py`, `run_d403.py`, `lock_prereg.py`,
    `generate_report.py`, `runs/n4_v1.json`, `runs/d403_fresh_s271..285.json`).
  - Zero new simulations; zero `assert` statements (all checks use explicit `if ...: raise RuntimeError(...)`).
  - Deterministic (zero wall-clock timestamps in outputs); byte-identical under `python3` vs `python3 -O`.
  - Writes ONLY unlocked post-hoc files:
      * `posthoc_5A_results.json`
      * `ADDENDUM_5A_POSTHOC_AUDIT.md`
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")

import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy import stats as scipy_stats  # noqa: E402


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parse_utc(ts: str) -> datetime.datetime:
    return datetime.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def fmt_utc(dt: datetime.datetime) -> str:
    return dt.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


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


def exact_wilcoxon_signflip_greater(
    a: list[float],
    b: list[float],
    integer_scale: int = 1,
) -> dict:
    """
    Exact conditional 1-sided ('greater') Wilcoxon signed-rank p-value via brute-force 2^m
    enumeration over observed midranks (zeros dropped).
    Uses exact integerized doubled midranks (2 * midrank is always an exact integer) to
    eliminate floating-point boundary ambiguity.
    """
    diffs = [int(round(xi * integer_scale)) - int(round(yi * integer_scale)) for xi, yi in zip(a, b)]
    nz = [d for d in diffs if d != 0]
    m = len(nz)
    pos = sum(1 for d in diffs if d > 0)
    neg = sum(1 for d in diffs if d < 0)
    tie = sum(1 for d in diffs if d == 0)

    if m == 0:
        return {
            "n_total": len(diffs),
            "n_nonzero": 0,
            "pos": 0,
            "neg": 0,
            "tie": tie,
            "integer_scale": integer_scale,
            "W_plus": 0.0,
            "asymptotic_p": 1.0,
            "exact_num": 1,
            "exact_den": 1,
            "exact_p": 1.0,
            "exact_fraction": "1/1",
        }

    abs_nz = np.array([abs(d) for d in nz], dtype=np.int64)
    ranks = scipy_stats.rankdata(abs_nz, method="average")
    # 2 * midrank is always exact integer (ranks are integers or half-integers)
    ranks_2x = np.rint(ranks * 2.0).astype(np.int64)
    if not bool(np.allclose(ranks * 2.0, ranks_2x, atol=1e-12)):
        raise RuntimeError(f"Non-half-integer midranks encountered: {ranks}")

    pos_mask = np.array([d > 0 for d in nz], dtype=bool)
    w_obs_2x = int(np.sum(ranks_2x[pos_mask]))
    w_obs = float(w_obs_2x) / 2.0

    # Exact brute-force enumeration over all 2^m sign assignments via Gray/bitmask array
    if m > 20:
        raise RuntimeError(f"Refusing brute-force 2^m enumeration for m={m} > 20")
    total_assign = 1 << m
    # Vectorized exact sum computation: build sums iteratively in O(2^m) integer additions
    sums = np.zeros(1, dtype=np.int64)
    for r2 in ranks_2x:
        sums = np.concatenate([sums, sums + r2])
    if len(sums) != total_assign:
        raise RuntimeError("Enumeration length mismatch")
    ge_count = int(np.sum(sums >= w_obs_2x))
    exact_p = float(ge_count) / float(total_assign)

    # Also record scipy.stats.wilcoxon output on the exact integer differences for direct comparison
    asym_res = scipy_stats.wilcoxon(np.array(diffs, dtype=np.int64), alternative="greater", zero_method="wilcox")

    return {
        "n_total": len(diffs),
        "n_nonzero": m,
        "pos": pos,
        "neg": neg,
        "tie": tie,
        "integer_scale": integer_scale,
        "W_plus": w_obs,
        "asymptotic_p": float(asym_res.pvalue),
        "exact_num": ge_count,
        "exact_den": total_assign,
        "exact_p": exact_p,
        "exact_fraction": f"{ge_count}/{total_assign}",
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


def summarize_vec(vals: list[float]) -> dict:
    a = np.asarray(vals, dtype=float)
    return {
        "n": int(len(a)),
        "mean": round(float(np.mean(a)), 5),
        "median": round(float(np.median(a)), 5),
        "min": round(float(np.min(a)), 5),
        "max": round(float(np.max(a)), 5),
    }


def main():
    # -------------------------------------------------------------------------
    # 0. Strict verification of ALL locked files in manifest_sha256.json
    # -------------------------------------------------------------------------
    manifest_path = os.path.join(OUT_ROOT, "manifest_sha256.json")
    lock_path = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    res_path = os.path.join(OUT_ROOT, "results.json")

    manifest = json.load(open(manifest_path))
    lock = json.load(open(lock_path))
    results = json.load(open(res_path))

    mismatches = []
    for rel, exp_sha in sorted(manifest.items()):
        fp = os.path.join(OUT_ROOT, rel)
        if not os.path.exists(fp):
            mismatches.append(f"MISSING: {rel}")
            continue
        act_sha = sha256_file(fp)
        if act_sha != exp_sha:
            mismatches.append(f"MISMATCH: {rel} expected={exp_sha} actual={act_sha}")
    if mismatches:
        raise RuntimeError(f"LOCKED MANIFEST INTEGRITY VIOLATION: {mismatches}")

    fresh_seeds = list(lock["fresh_seeds"])
    recs = [json.load(open(os.path.join(RUNS_DIR, f"d403_fresh_s{s}.json"))) for s in fresh_seeds]
    n = len(recs)
    if n != 15:
        raise RuntimeError(f"Expected 15 fresh runs, found {n}")

    # -------------------------------------------------------------------------
    # BLOCKING #1: Exact Run Start Times (`start_utc = timestamp_utc - seconds`)
    # -------------------------------------------------------------------------
    lock_dt = parse_utc(lock["locked_utc"])
    start_rows = []
    for r in recs:
        end_dt = parse_utc(r["timestamp_utc"])
        sec = float(r["seconds"])
        start_dt = end_dt - datetime.timedelta(seconds=sec)
        delta_after_lock = (start_dt - lock_dt).total_seconds()
        start_rows.append({
            "seed": int(r["seed"]),
            "start_utc": fmt_utc(start_dt),
            "finish_utc": r["timestamp_utc"],
            "seconds": round(sec, 2),
            "start_minus_lock_sec": round(delta_after_lock, 2),
            "started_after_lock": bool(delta_after_lock > 0.0),
        })
    min_start_row = min(start_rows, key=lambda x: x["start_minus_lock_sec"])
    max_start_row = max(start_rows, key=lambda x: x["start_minus_lock_sec"])
    n_started_after_lock = sum(int(x["started_after_lock"]) for x in start_rows)
    blocking1_pass = bool(n_started_after_lock == n)

    # -------------------------------------------------------------------------
    # BLOCKING #2: P5 Gate Telemetry + Baseline Set-A-Hard + §3 Decision Rule
    # -------------------------------------------------------------------------
    p5_post_rows = []
    p5_pre_rows = []
    base_A1_rows = []
    base_A2_rows = []
    for r in recs:
        s = int(r["seed"])
        post_sa = r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]
        pre_sa = r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["SetA_hard_pre_live"]
        a1_sa = r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["SetA_hard"]
        a2_sa = r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["SetA_hard"]

        def extract_tel(sa_dict: dict) -> dict:
            t = sa_dict["trigger_telemetry"]
            return {
                "seed": s,
                "triggers": int(sa_dict["triggers"]),
                "acc_coupled": sa_dict["acc_coupled"],
                "acc_op_off": sa_dict["acc_op_off"],
                "gap_coupled_minus_off": sa_dict["gap_coupled_minus_off"],
                "flips_checked": int(sa_dict["flips_checked"]),
                "flips_happened": int(sa_dict["flips_happened"]),
                "mean_k_v1": t["mean_k_v1"],
                "mean_g_v1": t["mean_g_v1"],
                "mean_g_comp": t["mean_g_comp"],
                "mean_F_comp": t["mean_F_comp"],
                "mean_g_mat": t["mean_g_mat"],
                "mean_g_coh": t["mean_g_coh"],
                "mean_J_eff": t["mean_J_eff"],
                "max_J_eff": t["max_J_eff"],
            }

        p5_post_rows.append(extract_tel(post_sa))
        p5_pre_rows.append(extract_tel(pre_sa))
        base_A1_rows.append(extract_tel(a1_sa))
        base_A2_rows.append(extract_tel(a2_sa))

    def summ_tel_rows(rows: list[dict]) -> dict:
        keys = ["mean_k_v1", "mean_g_v1", "mean_g_comp", "mean_F_comp", "mean_g_mat", "mean_g_coh", "mean_J_eff", "max_J_eff"]
        out = {k: summarize_vec([r[k] for r in rows]) for k in keys}
        out["total_flips"] = int(sum(r["flips_happened"] for r in rows))
        out["total_flips_checked"] = int(sum(r["flips_checked"] for r in rows))
        out["gap_mean"] = round(float(np.mean([r["gap_coupled_minus_off"] for r in rows])), 6)
        out["gap_min_max"] = [
            round(float(min(r["gap_coupled_minus_off"] for r in rows)), 6),
            round(float(max(r["gap_coupled_minus_off"] for r in rows)), 6),
        ]
        out["n_seeds_g_comp_eq_0"] = sum(int(r["mean_g_comp"] == 0.0) for r in rows)
        out["n_seeds_F_comp_eq_0"] = sum(int(r["mean_F_comp"] == 0.0) for r in rows)
        return out

    p5_post_summ = summ_tel_rows(p5_post_rows)
    p5_pre_summ = summ_tel_rows(p5_pre_rows)
    base_A1_summ = summ_tel_rows(base_A1_rows)
    base_A2_summ = summ_tel_rows(base_A2_rows)

    # Apply Opus 5.5 §3 P5 decision rule honestly
    mgv1 = p5_post_summ["mean_g_v1"]["mean"]
    mgc = p5_post_summ["mean_g_comp"]["mean"]
    mfc = p5_post_summ["mean_F_comp"]["mean"]
    n_gc0 = p5_post_summ["n_seeds_g_comp_eq_0"]
    if mgc == 0.0 and mfc == 0.0:
        p5_mech_verdict = "SHAPE_BASED_BY_CONSTRUCTION (mean_g_comp == mean_F_comp == 0)"
    elif mgv1 < 0.10 and mgc < 0.25:
        p5_mech_verdict = (
            f"CONFOUNDED_DOUBLE_SILENCE: BOTH d401 g_v1 (mean={mgv1:.5f}) AND low/zero g_comp "
            f"(mean={mgc:.5f}, exactly 0 on {n_gc0}/{n} seeds, mean F_comp={mfc:.5f}) suppress J_eff "
            f"(mean max_J_eff={p5_post_summ['max_J_eff']['mean']:.5f}); furthermore baseline_single "
            f"(no M1, g_comp=1.0) ALREADY has gap={base_A1_summ['gap_mean']:+.6f} and "
            f"flips={base_A1_summ['total_flips']}/{base_A1_summ['total_flips_checked']} pre-live. "
            f"Therefore M1 cannot be credited for P5 without a factorial separation."
        )
    elif mgv1 < 0.10 and mgc >= 0.50:
        p5_mech_verdict = (
            f"D401_GV1_DID_IT (mean_g_v1={mgv1:.5f} << 1 while mean_g_comp={mgc:.5f} high; M1 gets no credit)"
        )
    elif mgc < 0.25 and mgv1 >= 0.25:
        p5_mech_verdict = f"GENUINE_M1_PROTECTION (mean_g_comp={mgc:.5f} << 1 while mean_g_v1={mgv1:.5f})"
    else:
        p5_mech_verdict = f"MIXED_UNATTRIBUTED (mean_g_v1={mgv1:.5f}, mean_g_comp={mgc:.5f}, mean_F_comp={mfc:.5f})"

    # -------------------------------------------------------------------------
    # REQUIRED #3: P4 Reads (U5 heldout_factored_count + U5b heldout_telemetry)
    # -------------------------------------------------------------------------
    u5_fact_per_seed = []
    u5b_rows = []
    for r in recs:
        s = int(r["seed"])
        u5 = r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]
        u5b = r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]
        u5_tel = u5["heldout_telemetry"]
        u5_fact_per_seed.append({
            "seed": s,
            "heldout_factored_count": int(u5["heldout_factored_count"]),
            "heldout_presentations": int(u5["heldout_presentations"]),
            "heldout_flips": int(u5["heldout_flips"]),
            "mean_g_comp": u5_tel["mean_g_comp"],
            "mean_F_comp": u5_tel["mean_F_comp"],
            "mean_J_eff": u5_tel["mean_J_eff"],
            "max_J_eff": u5_tel["max_J_eff"],
        })
        t = u5b["heldout_telemetry"]
        u5b_rows.append({
            "seed": s,
            "heldout_flips": int(u5b["heldout_flips"]),
            "heldout_presentations": int(u5b["heldout_presentations"]),
            "heldout_factored_count": int(u5b["heldout_factored_count"]),
            "leaked": bool(int(u5b["heldout_flips"]) > 0),
            "mean_g_comp": t["mean_g_comp"],
            "mean_F_comp": t["mean_F_comp"],
            "mean_g_v1": t["mean_g_v1"],
            "mean_g_coh": t["mean_g_coh"],
            "mean_J_eff": t["mean_J_eff"],
            "max_J_eff": t["max_J_eff"],
        })
    u5b_leaked = [x for x in u5b_rows if x["leaked"]]
    u5b_clean = [x for x in u5b_rows if not x["leaked"]]

    # -------------------------------------------------------------------------
    # REQUIRED #4: P3 Reads (seed-by-seed triggers, buckets, exploratory adv-std)
    # -------------------------------------------------------------------------
    p3_eq_rows = []
    buckets_A4_64_adv = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    buckets_A4_cb_64_adv = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    buckets_B3_64_adv = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    buckets_A4_16_adv = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    buckets_B3_16_adv = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}

    a4_g2_64std, a4_g2_64adv = [], []
    a4_cb_g2_64std, a4_cb_g2_64adv = [], []
    b3_g2_64std, b3_g2_64adv = [], []

    for r in recs:
        s = int(r["seed"])
        stA = r["base_A_baseline_single"]["P3_fork_A4_streams"]
        stB = r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]
        tr_cb = int(stA["common_base_M1M2_64_std"]["triggers"])
        tr_b3 = int(stB["stream_64_std"]["triggers"])
        tr_cb_adv = int(stA["common_base_M1M2_64_adv"]["triggers"])
        tr_b3_adv = int(stB["stream_64_adv"]["triggers"])
        p3_eq_rows.append({
            "seed": s,
            "A4_64_std_triggers": int(stA["stream_64_std"]["triggers"]),
            "A4_cb_M1M2_64_std_triggers": tr_cb,
            "B3_64_std_triggers": tr_b3,
            "std_equal": bool(tr_cb == tr_b3),
            "A4_64_adv_triggers": int(stA["stream_64_adv"]["triggers"]),
            "A4_cb_M1M2_64_adv_triggers": tr_cb_adv,
            "B3_64_adv_triggers": tr_b3_adv,
            "adv_equal": bool(tr_cb_adv == tr_b3_adv),
        })
        for bk in buckets_A4_64_adv:
            buckets_A4_64_adv[bk] += int(stA["stream_64_adv"]["trigger_buckets"][bk])
            buckets_A4_cb_64_adv[bk] += int(stA["common_base_M1M2_64_adv"]["trigger_buckets"][bk])
            buckets_B3_64_adv[bk] += int(stB["stream_64_adv"]["trigger_buckets"][bk])
            buckets_A4_16_adv[bk] += int(stA["stream_16_adv"]["trigger_buckets"][bk])
            buckets_B3_16_adv[bk] += int(stB["stream_16_adv"]["trigger_buckets"][bk])

        a4_g2_64std.append(stA["stream_64_std"]["G2_test_acc_post_stream"])
        a4_g2_64adv.append(stA["stream_64_adv"]["G2_test_acc_post_stream"])
        a4_cb_g2_64std.append(stA["common_base_M1M2_64_std"]["G2_test_acc_post_stream"])
        a4_cb_g2_64adv.append(stA["common_base_M1M2_64_adv"]["G2_test_acc_post_stream"])
        b3_g2_64std.append(stB["stream_64_std"]["G2_test_acc_post_stream"])
        b3_g2_64adv.append(stB["stream_64_adv"]["G2_test_acc_post_stream"])

    a4_adv_minus_std = [adv - std for adv, std in zip(a4_g2_64adv, a4_g2_64std)]
    a4_cb_adv_minus_std = [adv - std for adv, std in zip(a4_cb_g2_64adv, a4_cb_g2_64std)]
    b3_adv_minus_std = [adv - std for adv, std in zip(b3_g2_64adv, b3_g2_64std)]

    expl_p3_cb_vs_a4 = exact_wilcoxon_signflip_greater(a4_cb_adv_minus_std, a4_adv_minus_std, integer_scale=144)
    expl_p3_b3_vs_a4 = exact_wilcoxon_signflip_greater(b3_adv_minus_std, a4_adv_minus_std, integer_scale=144)
    expl_p3_a4_drop = exact_wilcoxon_signflip_greater(a4_g2_64std, a4_g2_64adv, integer_scale=144)

    # -------------------------------------------------------------------------
    # EXACT CONDITIONAL WILCOXON SIGN-FLIP P-VALUES (2^m) + HOLM (m=5)
    # -------------------------------------------------------------------------
    g2_A_pre = [r["base_A_baseline_single"]["g2_test_acc_pre"] for r in recs]
    g2_A1_unfr = [r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["G2_test_acc_post"] for r in recs]
    g2_A1_delta = [r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["G2_delta"] for r in recs]
    g2_A2_frz = [r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["G2_test_acc_post"] for r in recs]
    g2_A3_delta_b = [r["base_A_baseline_single"]["P2_fork_A3_G2B_single"]["G2_delta"] for r in recs]

    g2_B_pre = [r["base_B_pair_consistency_multi"]["g2_test_acc_pre"] for r in recs]
    g2_B1_delta_sa = [r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_delta"] for r in recs]
    g2_B2_delta_b = [r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]["G2_delta"] for r in recs]

    a4_64_std_tr = [r["base_A_baseline_single"]["P3_fork_A4_streams"]["stream_64_std"]["triggers"] for r in recs]
    b3_64_std_tr = [r["base_B_pair_consistency_multi"]["P3_fork_B3_streams"]["stream_64_std"]["triggers"] for r in recs]
    a4_64_adv_delta = [p - pr for pr, p in zip(g2_A_pre, a4_g2_64adv)]
    a4_cb_64_adv_delta = [p - pr for pr, p in zip(g2_A_pre, a4_cb_g2_64adv)]
    b3_64_adv_delta = [p - pr for pr, p in zip(g2_B_pre, b3_g2_64adv)]

    a5_u5_fl = [r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5_6cycle_64"]["heldout_flips"] for r in recs]
    b4_u5_fl = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5_6cycle_64"]["heldout_flips"] for r in recs]
    a5_u5b_fl = [r["base_A_baseline_single"]["P4_fork_A5_spurious"]["U5b_frustrated7_64"]["heldout_flips"] for r in recs]
    b4_u5b_fl = [r["base_B_pair_consistency_multi"]["P4_fork_B4_spurious"]["U5b_frustrated7_64"]["heldout_flips"] for r in recs]

    p5_sa_coup = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["acc_coupled"] for r in recs]
    p5_fix_coup = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]["acc_coupled"] for r in recs]
    p5_sa_flips = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["flips_happened"] for r in recs]
    p5_fix_flips = [r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]["flips_happened"] for r in recs]

    ex_P1 = exact_wilcoxon_signflip_greater(g2_A2_frz, g2_A1_unfr, integer_scale=144)
    ex_P2a = exact_wilcoxon_signflip_greater(g2_B1_delta_sa, g2_A1_delta, integer_scale=144)
    ex_P2b = exact_wilcoxon_signflip_greater(g2_B2_delta_b, g2_A3_delta_b, integer_scale=144)
    ex_P3a = exact_wilcoxon_signflip_greater(a4_64_std_tr, b3_64_std_tr, integer_scale=1)
    ex_P3b = exact_wilcoxon_signflip_greater(b3_64_adv_delta, a4_64_adv_delta, integer_scale=144)
    ex_P3_cb_g2 = exact_wilcoxon_signflip_greater(a4_cb_64_adv_delta, a4_64_adv_delta, integer_scale=144)
    ex_P4a = exact_wilcoxon_signflip_greater(a5_u5_fl, b4_u5_fl, integer_scale=1)
    ex_P4b = exact_wilcoxon_signflip_greater(a5_u5b_fl, b4_u5b_fl, integer_scale=1)
    ex_P4c = exact_wilcoxon_signflip_greater(g2_B_pre, [0.25] * n, integer_scale=144)
    ex_P5_acc = exact_wilcoxon_signflip_greater(p5_sa_coup, p5_fix_coup, integer_scale=144)
    ex_P5_flips = exact_wilcoxon_signflip_greater(p5_fix_flips, p5_sa_flips, integer_scale=1)

    ex_iu_raw = [
        ex_P1["exact_p"],
        max(ex_P2a["exact_p"], ex_P2b["exact_p"]),
        max(ex_P3a["exact_p"], ex_P3b["exact_p"]),
        max(ex_P4a["exact_p"], ex_P4b["exact_p"], ex_P4c["exact_p"]),
        ex_P5_acc["exact_p"],
    ]
    ex_holm = holm_adjust(ex_iu_raw)

    # -------------------------------------------------------------------------
    # NOT-BLOCKING DIAGNOSTICS (All 4)
    # -------------------------------------------------------------------------
    # D1: Seed 272 slot bounds (and all 15 seeds) + B1 banks_allocated
    slot_delta_rows = []
    for r in recs:
        sb = r["pre_stream_slot_bounds_all"]
        dA = [sb["ForkA1_SetA_unfrozen"][0] - sb["BaseA_G2"][0], sb["ForkA1_SetA_unfrozen"][1] - sb["BaseA_G2"][1]]
        dB = [sb["ForkB1_SetA_multi"][0] - sb["BaseB_G2"][0], sb["ForkB1_SetA_multi"][1] - sb["BaseB_G2"][1]]
        slot_delta_rows.append({
            "seed": int(r["seed"]),
            "BaseA_G2": sb["BaseA_G2"],
            "ForkA1_SetA_unfrozen": sb["ForkA1_SetA_unfrozen"],
            "delta_A1_minus_BaseA": dA,
            "BaseB_G2": sb["BaseB_G2"],
            "ForkB1_SetA_multi": sb["ForkB1_SetA_multi"],
            "delta_B1_minus_BaseB": dB,
            "B1_banks_allocated": int(r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["banks_allocated"]),
            "A2_G2_delta": r["base_A_baseline_single"]["P1_fork_A2_setA_Wc_frozen"]["G2_delta"],
            "B1_G2_delta": r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_delta"],
        })
    s272_diag = [x for x in slot_delta_rows if x["seed"] == 272][0]

    # D2: The 1 seed without distinct banks in P2_fork_B2_G2B_multi
    nondistinct_bank_seeds = []
    for r in recs:
        b2 = r["base_B_pair_consistency_multi"]["P2_fork_B2_G2B_multi"]
        if not (b2["G2_banks_after"] == [0] and b2["G2B_banks"] == [1]):
            nondistinct_bank_seeds.append({
                "seed": int(r["seed"]),
                "G2_banks_pre": r["base_B_pair_consistency_multi"]["g2_banks_pre"],
                "G2_banks_after": b2["G2_banks_after"],
                "G2B_banks": b2["G2B_banks"],
                "banks_allocated": int(b2["banks_allocated"]),
                "G2_test_acc_pre": r["base_B_pair_consistency_multi"]["g2_test_acc_pre"],
                "G2_test_acc_post": b2["G2_test_acc_post"],
                "G2B_perm_test_acc": b2["G2B_perm_test_acc"],
                "BaseB_G2_bounds": r["pre_stream_slot_bounds_all"]["BaseB_G2"],
                "ForkB2_G2B_bounds": r["pre_stream_slot_bounds_all"]["ForkB2_G2B_multi"],
            })

    # D3: P5 excess triggers above 96 block presentations (bridge-cue trigger proxy)
    p5_bridge_proxy = []
    for r in recs:
        s = int(r["seed"])
        pre_tr = int(r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["SetA_hard_pre_live"]["triggers"])
        post_tr = int(r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]["triggers"])
        a1_tr = int(r["base_A_baseline_single"]["P1_fork_A1_setA_unfrozen"]["SetA_hard"]["triggers"])
        p5_bridge_proxy.append({
            "seed": s,
            "A1_pre_triggers": a1_tr,
            "B1_pre_triggers": pre_tr,
            "B1_post_live_adv_triggers": post_tr,
            "excess_over_96_block_pre": pre_tr - 96,
            "excess_over_96_block_post": post_tr - 96,
        })

    # D4: The 5 seeds where fixed_J16 fork ties live_v1_adv in coupled accuracy
    fixed_tie_seeds = []
    for r in recs:
        s = int(r["seed"])
        adv = r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_set_A_hard"]
        fix = r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv_common_base_fixed_J16"]["post_set_A_hard"]
        diff_int = int(round(adv["acc_coupled"] * 144)) - int(round(fix["acc_coupled"] * 144))
        if diff_int == 0:
            fixed_tie_seeds.append({
                "seed": s,
                "adv_acc_coupled": adv["acc_coupled"],
                "adv_acc_op_off": adv["acc_op_off"],
                "fix_acc_coupled": fix["acc_coupled"],
                "fix_acc_op_off": fix["acc_op_off"],
                "fix_gap_coupled_minus_off": fix["gap_coupled_minus_off"],
                "fix_flips_happened": int(fix["flips_happened"]),
                "fix_flips_checked": int(fix["flips_checked"]),
                "fix_triggers": int(fix["triggers"]),
                "note": "Individual presentation-level flip-direction rows were not serialized in evaluate_set_with_flips; net accuracy impact is captured by fix_gap_coupled_minus_off and (fix_acc_coupled - adv_acc_coupled) == 0.",
            })

    # Assemble complete machine-readable posthoc_5A_results.json
    out = {
        "audit_type": "POST-HOC Round-1 Adversarial Audit (§5A, read-only over locked files, zero new runs)",
        "experiment": "d403_v1_pair_consistency",
        "locked_utc": lock["locked_utc"],
        "software_versions": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "scipy": scipy.__version__,
        },
        "locked_manifest_verification": {
            "n_files_verified": len(manifest),
            "mismatches": 0,
            "all_locked_files_intact": True,
        },
        "blocking_1_start_times": {
            "all_started_after_lock": blocking1_pass,
            "n_started_after_lock": f"{n_started_after_lock}/{n}",
            "locked_utc": lock["locked_utc"],
            "min_start_utc": min_start_row["start_utc"],
            "min_start_seed": min_start_row["seed"],
            "min_start_minus_lock_sec": min_start_row["start_minus_lock_sec"],
            "max_start_utc": max_start_row["start_utc"],
            "max_start_seed": max_start_row["seed"],
            "per_seed": start_rows,
        },
        "blocking_2_p5_gate_telemetry": {
            "decision_rule_verdict": p5_mech_verdict,
            "B1_live_v1_adv_post_setA_summary": p5_post_summ,
            "B1_pre_live_setA_summary": p5_pre_summ,
            "A1_baseline_unfrozen_setA_summary": base_A1_summ,
            "A2_baseline_Wc_frozen_setA_summary": base_A2_summ,
            "B1_live_v1_adv_post_setA_per_seed": p5_post_rows,
            "B1_pre_live_setA_per_seed": p5_pre_rows,
            "A1_baseline_unfrozen_setA_per_seed": base_A1_rows,
            "A2_baseline_Wc_frozen_setA_per_seed": base_A2_rows,
        },
        "required_3_p4_reads": {
            "U5_total_heldout_factored_count": int(sum(x["heldout_factored_count"] for x in u5_fact_per_seed)),
            "U5_total_heldout_presentations": int(sum(x["heldout_presentations"] for x in u5_fact_per_seed)),
            "U5_per_seed": u5_fact_per_seed,
            "U5b_n_leaked_seeds": len(u5b_leaked),
            "U5b_n_clean_seeds": len(u5b_clean),
            "U5b_leaked_mean_g_comp": summarize_vec([x["mean_g_comp"] for x in u5b_leaked]),
            "U5b_leaked_mean_F_comp": summarize_vec([x["mean_F_comp"] for x in u5b_leaked]),
            "U5b_leaked_mean_J_eff": summarize_vec([x["mean_J_eff"] for x in u5b_leaked]),
            "U5b_clean_mean_g_comp": summarize_vec([x["mean_g_comp"] for x in u5b_clean]),
            "U5b_clean_mean_F_comp": summarize_vec([x["mean_F_comp"] for x in u5b_clean]),
            "U5b_all_per_seed": u5b_rows,
        },
        "required_4_p3_reads": {
            "all_15_seeds_cb_std_eq_B3_std": bool(all(x["std_equal"] for x in p3_eq_rows)),
            "all_15_seeds_cb_adv_eq_B3_adv": bool(all(x["adv_equal"] for x in p3_eq_rows)),
            "per_seed_trigger_equality": p3_eq_rows,
            "trigger_buckets_pooled": {
                "A4_16_adv": buckets_A4_16_adv,
                "A4_64_adv": buckets_A4_64_adv,
                "A4_common_base_M1M2_64_adv": buckets_A4_cb_64_adv,
                "B3_16_adv": buckets_B3_16_adv,
                "B3_64_adv": buckets_B3_64_adv,
            },
            "exploratory_g2_64adv_minus_64std": {
                "A4_baseline_mean": round(float(np.mean(a4_adv_minus_std)), 6),
                "A4_cb_M1M2_mean": round(float(np.mean(a4_cb_adv_minus_std)), 6),
                "B3_M1M2_mean": round(float(np.mean(b3_adv_minus_std)), 6),
                "A4_64std_gt_64adv_exact": expl_p3_a4_drop,
                "cb_M1M2_gt_A4_exact": expl_p3_cb_vs_a4,
                "B3_M1M2_gt_A4_exact": expl_p3_b3_vs_a4,
                "per_seed": [
                    {
                        "seed": int(r["seed"]),
                        "A4_64std": a4_g2_64std[i],
                        "A4_64adv": a4_g2_64adv[i],
                        "A4_diff": round(a4_adv_minus_std[i], 6),
                        "cb_64std": a4_cb_g2_64std[i],
                        "cb_64adv": a4_cb_g2_64adv[i],
                        "cb_diff": round(a4_cb_adv_minus_std[i], 6),
                        "B3_64std": b3_g2_64std[i],
                        "B3_64adv": b3_g2_64adv[i],
                        "B3_diff": round(b3_adv_minus_std[i], 6),
                    }
                    for i, r in enumerate(recs)
                ],
            },
        },
        "exact_conditional_wilcoxon_and_holm": {
            "contrasts": {
                "P1": ex_P1,
                "P2a": ex_P2a,
                "P2b": ex_P2b,
                "P3a": ex_P3a,
                "P3b": ex_P3b,
                "P3_cb_g2": ex_P3_cb_g2,
                "P4a": ex_P4a,
                "P4b": ex_P4b,
                "P4c": ex_P4c,
                "P5_acc": ex_P5_acc,
                "P5_flips": ex_P5_flips,
            },
            "endpoints_iu_and_holm": {
                "P1": {"exact_raw_p": ex_iu_raw[0], "exact_holm_p": ex_holm[0]},
                "P2": {"exact_raw_p": ex_iu_raw[1], "exact_holm_p": ex_holm[1]},
                "P3": {"exact_raw_p": ex_iu_raw[2], "exact_holm_p": ex_holm[2]},
                "P4": {"exact_raw_p": ex_iu_raw[3], "exact_holm_p": ex_holm[3]},
                "P5": {"exact_raw_p": ex_iu_raw[4], "exact_holm_p": ex_holm[4]},
            },
        },
        "not_blocking_diagnostics": {
            "seed_272_slot_bounds_and_banks": s272_diag,
            "all_seeds_slot_deltas_and_B1_banks": slot_delta_rows,
            "nondistinct_bank_seeds_P2b": nondistinct_bank_seeds,
            "p5_excess_triggers_over_96_block_proxy": {
                "serialization_note": "Per-cue trigger arrays were not serialized by evaluate_set_with_flips; excess_over_96 = triggers - 96 measures bridge-cue triggers.",
                "n_seeds_with_excess_pre": sum(int(x["excess_over_96_block_pre"] > 0) for x in p5_bridge_proxy),
                "n_seeds_with_excess_post": sum(int(x["excess_over_96_block_post"] > 0) for x in p5_bridge_proxy),
                "per_seed": p5_bridge_proxy,
            },
            "p5_fixed_J16_tie_seeds": {
                "count": len(fixed_tie_seeds),
                "serialization_note": "Individual presentation-level flip-direction rows were not serialized by evaluate_set_with_flips; aggregate fix_gap_coupled_minus_off and flip counts are reported.",
                "rows": fixed_tie_seeds,
            },
        },
    }

    out_json_path = os.path.join(OUT_ROOT, "posthoc_5A_results.json")
    with open(out_json_path, "w") as f:
        json.dump(out, f, indent=2)

    # -------------------------------------------------------------------------
    # Generate ADDENDUM_5A_POSTHOC_AUDIT.md (computed fields + values transcribed from REPORT.md / R1)
    # -------------------------------------------------------------------------
    b1 = out["blocking_1_start_times"]
    b2 = out["blocking_2_p5_gate_telemetry"]
    r3 = out["required_3_p4_reads"]
    r4 = out["required_4_p3_reads"]
    ex_ep = out["exact_conditional_wilcoxon_and_holm"]["endpoints_iu_and_holm"]

    # Compute R1/R3/R4/R5/R6 quantities directly from loaded JSONs
    g2_B_pre_mean = float(np.mean(g2_B_pre))
    g2_B1_post_sa_mean = float(np.mean([
        r["base_B_pair_consistency_multi"]["P2_fork_B1_setA_multi"]["G2_test_acc_post"] for r in recs
    ]))
    g2_B1_post_live_mean = float(np.mean([
        r["base_B_pair_consistency_multi"]["P5_fork_B1_live_v1"]["live_v1_adv"]["post_G2_coupled"] for r in recs
    ]))
    live_stream_delta = g2_B1_post_live_mean - g2_B1_post_sa_mean
    post_live_vs_base_delta = g2_B1_post_live_mean - g2_B_pre_mean
    s272_b1_loss = abs(float(s272_diag["B1_G2_delta"]))
    s272_mean_contrib = float(s272_diag["B1_G2_delta"]) / float(n)
    b1_mean_loss = abs(float(results["endpoints"]["P2"]["P2a_setA"]["baseB_g2_delta_mean"]))

    # Verify R3/R5/R6 exact set identities on the loaded JSONs
    seeds_4_3 = [x["seed"] for x in slot_delta_rows if x["delta_A1_minus_BaseA"] == [4, 3]]
    if seeds_4_3 != [272, 279]:
        raise RuntimeError(f"Expected [4, 3] delta seeds [272, 279], got {seeds_4_3}")
    tie_seed_set = sorted(x["seed"] for x in fixed_tie_seeds)
    gc0_seed_set = sorted(x["seed"] for x in p5_post_rows if x["mean_g_comp"] == 0.0)
    if tie_seed_set != gc0_seed_set:
        raise RuntimeError(f"fixed_J16 tie seeds {tie_seed_set} != g_comp==0 seeds {gc0_seed_set}")
    n_b3_zero_trigs = sum(int(tr == 0) for tr in b3_64_std_tr)
    b3_nz_seeds = [int(r["seed"]) for r, tr in zip(recs, b3_64_std_tr) if tr > 0]
    b3_nz_str = "/".join(str(s) for s in b3_nz_seeds)
    s272_post_tr = [x for x in p5_post_rows if x["seed"] == 272][0]

    # Concise §5A.5 gate summary string
    p5_gate_line = (
        f"mean_g_v1={p5_post_summ['mean_g_v1']['mean']:.5f} "
        f"[{p5_post_summ['mean_g_v1']['min']:.5f}, {p5_post_summ['mean_g_v1']['max']:.5f}], "
        f"mean_g_comp={p5_post_summ['mean_g_comp']['mean']:.5f} "
        f"[{p5_post_summ['mean_g_comp']['min']:.5f}, {p5_post_summ['mean_g_comp']['max']:.5f}] "
        f"(exactly 0 on {p5_post_summ['n_seeds_g_comp_eq_0']}/{n} seeds), "
        f"mean_F_comp={p5_post_summ['mean_F_comp']['mean']:.5f}, "
        f"mean_g_mat={p5_post_summ['mean_g_mat']['mean']:.5f}, "
        f"mean_g_coh={p5_post_summ['mean_g_coh']['mean']:.5f}, "
        f"max_J_eff mean={p5_post_summ['max_J_eff']['mean']:.5f} "
        f"[{p5_post_summ['max_J_eff']['min']:.5f}, {p5_post_summ['max_J_eff']['max']:.5f}]"
    )
    base_sa_line = (
        f"A1 unfrozen gap={base_A1_summ['gap_mean']:+.6f} (flips={base_A1_summ['total_flips']}/{base_A1_summ['total_flips_checked']}, "
        f"mean_g_v1={base_A1_summ['mean_g_v1']['mean']:.5f}, mean_g_comp={base_A1_summ['mean_g_comp']['mean']:.5f}); "
        f"A2 W/c-frozen gap={base_A2_summ['gap_mean']:+.6f} (flips={base_A2_summ['total_flips']}/{base_A2_summ['total_flips_checked']})"
    )

    nd_str = ", ".join(
        f"s{x['seed']} (G2_banks_after={x['G2_banks_after']}, G2B_banks={x['G2B_banks']}, banks_allocated={x['banks_allocated']}, G2_pre={x['G2_test_acc_pre']:.3f}, G2B={x['G2B_perm_test_acc']:.3f})"
        for x in nondistinct_bank_seeds
    )

    u5_fact_seeds = [x for x in u5_fact_per_seed if x["heldout_factored_count"] > 0]
    u5_fact_desc = ", ".join(
        f"s{x['seed']} ({x['heldout_factored_count']}/{x['heldout_presentations']}, g_comp={x['mean_g_comp']}, F_comp={x['mean_F_comp']}, max_J_eff={x['max_J_eff']})"
        for x in u5_fact_seeds
    )
    n_u5_zero_fact = n - len(u5_fact_seeds)

    md_lines = [
        "# §5A Post-Hoc Audit Addendum — `d403_v1_pair_consistency`",
        "",
        f"> **Post-hoc and unlocked.** Generated read-only by `posthoc_5A.py` following Opus 5.5's Round-1 adversarial audit (`PASS-WITH-REPAIRS`) and Round-2 sign-off (`PASS-WITH-MINOR-POLISH`, R1–R6 + O1–O2 applied). Zero new simulations were run; zero preregistered verdicts were changed; all `{len(manifest)}/{len(manifest)}` locked files in `manifest_sha256.json` were re-hashed and verified bit-identical (`0` mismatches). `[EXPLORATORY]` = not preregistered.",
        "",
        "## §5A Required Audit Items (`5A.1–5A.9`)",
        "",
        f"- **5A.1 p-values.** `REPORT.md`'s \"exact\" Wilcoxon p-values are tie-corrected normal approximations without continuity correction (`scipy` `{scipy.__version__}`, `numpy` `{np.__version__}`, Python `{sys.version.split()[0]}` fell back because of ties/zeros). Ranks are exactly integerized. Exact conditional sign-flip p-values (brute-force `2^m` enumeration over exact doubled observed midranks, zeros dropped): `P1` `{fmt_p(ex_ep['P1']['exact_raw_p'])}` · `P2` `{fmt_p(ex_ep['P2']['exact_raw_p'])}` · `P3` `{fmt_p(ex_ep['P3']['exact_raw_p'])}` · `P4` `{fmt_p(ex_ep['P4']['exact_raw_p'])}` · `P5` `{fmt_p(ex_ep['P5']['exact_raw_p'])}`; Holm (`m=5`): `P1` `{fmt_p(ex_ep['P1']['exact_holm_p'])}` / `P2` `{fmt_p(ex_ep['P2']['exact_holm_p'])}` / `P3` `{fmt_p(ex_ep['P3']['exact_holm_p'])}` / `P4` `{fmt_p(ex_ep['P4']['exact_holm_p'])}` / `P5` `{fmt_p(ex_ep['P5']['exact_holm_p'])}`. No verdict changes.",
        "- **5A.2 Design.** Common-base: `P1`, `P5`. Arm-level (separately trained bases; `G2_pre` differs on seeds `277`, `278`, `281`): `P2a`, `P2b`, `P3a`, `P3b`, `P4a`, `P4b`. Read \"fork\" in `REPORT.md` §1/§3 for these arm-level contrasts as \"arm\".",
        f"- **5A.3 P1.** The shared readout `(W, c)` is the dominant channel (96% of mean loss), not the exclusive cause: seed `272` `ΔG2 = {s272_diag['A2_G2_delta']:+.3f}` with `W/c` frozen (ForkA1 − BaseA = `[4, 3]` on s272 and s279, `[3, 3]` elsewhere; s279 lost nothing. Only s272 had a split base-G2 slot (`{s272_diag['BaseA_G2']}`) and a factored bridge cue ({s272_post_tr['triggers']} triggers, {s272_post_tr['flips_checked']} flip checks) [inferred mechanism]).",
        f"- **5A.4 P2.** Retention shown only for slot-disjoint or 2-core-peeled blocks; merging components untested. `G2_B_perm` bimodal (`9` seeds `>= 0.99`, `6` seeds `<= 0.19`); both blocks `>= 0.99` on `4/15`. `REPORT.md` counted `14/15` seeds matching `[0]`/`[1]` (not enforced by verdict); the 15th seed ({nd_str}) still assigned disjoint banks (`[0]` vs `[2]`, so `15/15` had disjoint banks). Seed `272` fork `B1` `ΔG2 = {s272_diag['B1_G2_delta']:+.3f}` (`banks_allocated = {s272_diag['B1_banks_allocated']}`, `M2` did not protect).",
        f"- **5A.5 P5.** Before the live stream, the Set-A block has `β1_topo = 1` (except `s272` where a bridge half joined [inferred]), so `g_comp = 0` on `{p5_pre_summ['n_seeds_g_comp_eq_0']}/{n}` seeds pre-live (`mean_g_comp={p5_pre_summ['mean_g_comp']['mean']:.5f}`, `mean_g_v1={p5_pre_summ['mean_g_v1']['mean']:.5f}`). The `fixed_J16` comparator removes `g_v1`, `g_coh`, `g_mat`, and `g_comp` together; `P5` does not isolate `M1`. Gate decomposition from `post_set_A_hard.trigger_telemetry`: {p5_gate_line} (`5/15` seeds silenced by `g_comp == 0` / `F_comp == 0`; `10/15` seeds had `g_comp > 0` up to `0.9388` while `d401` `g_v1 ≈ 0.020–0.024` silenced `J_eff`). Baseline Set-A-Hard gap/flips: {base_sa_line}. Decision-rule verdict: **{b2['decision_rule_verdict']}** Post-live `G2` = `{g2_B1_post_live_mean:.4f}` vs `{g2_B1_post_sa_mean:.4f}` after Set-A training (live-stream Δ ≈ `{live_stream_delta:+.4f}`); the `{post_live_vs_base_delta:+.4f}` vs base `{g2_B_pre_mean:.4f}` is Set-A training, `{s272_mean_contrib:+.3f}` of it s272.",
        f"- **5A.6 P3.** `P3a` robust (`14/0/1`, exact `p = {fmt_p(ex_P3a['exact_p'])}`, seed-by-seed `common_base_M1M2_64_std == B3_64_std` verified `{r4['all_15_seeds_cb_std_eq_B3_std']}` on `15/15` seeds). Not exposure-invariant: `0 -> 34` triggers, rate-ratio lower bound `2.18` (unclustered; `3/15` seeds). `P3b` marginal: exact `{fmt_p(ex_P3b['exact_p'])}`, sign `0.2744`, t-CI crosses `0`; `2/7` positives are floor seeds (`B G2_pre = 0`); common-base `p = {fmt_p(ex_P3_cb_g2['exact_p'])}` (exact). `[EXPLORATORY]` `G2(64_adv - 64_std)`: `A4` mean `{r4['exploratory_g2_64adv_minus_64std']['A4_baseline_mean']:+.5f}` vs common-base `M1M2` `{r4['exploratory_g2_64adv_minus_64std']['A4_cb_M1M2_mean']:+.5f}` (exact `p = {fmt_p(expl_p3_cb_vs_a4['exact_p'])}`, `{expl_p3_cb_vs_a4['pos']}/{expl_p3_cb_vs_a4['neg']}/{expl_p3_cb_vs_a4['tie']}`) vs end-to-end `B3` `{r4['exploratory_g2_64adv_minus_64std']['B3_M1M2_mean']:+.5f}` (exact `p = {fmt_p(expl_p3_b3_vs_a4['exact_p'])}`). No causal claim for stream-time protection.",
        f"- **5A.7 P4.** `U5` `0/540` is primarily structural (`C4`-free 6-cycle: router never fired on `{n_u5_zero_fact}/{n}` seeds; on `{len(u5_fact_seeds)}/{n}` seeds, noise-split pseudo-plaquettes [inferred] produced `{r3['U5_total_heldout_factored_count']}/{r3['U5_total_heldout_presentations']}` factored held-out presentations — {u5_fact_desc} — still `0` flips) and carries no reliable evidence of compositional rejection. `U5b` **FAIL** (`95/360 = 0.2639` > `0.10` bar): `F_comp` measures operator fit on reward-selected trials, not plaquette holonomy; on the `{r3['U5b_n_leaked_seeds']}` leaking seeds, `mean_g_comp` = `{r3['U5b_leaked_mean_g_comp']['mean']:.5f}` (median `{r3['U5b_leaked_mean_g_comp']['median']:.5f}`, range `[{r3['U5b_leaked_mean_g_comp']['min']:.5f}, {r3['U5b_leaked_mean_g_comp']['max']:.5f}]`) and `mean_F_comp` = `{r3['U5b_leaked_mean_F_comp']['mean']:.5f}`, vs g_comp `{r3['U5b_clean_mean_g_comp']['mean']:.5f}` / F_comp `{r3['U5b_clean_mean_F_comp']['mean']:.5f}` on the `{r3['U5b_n_clean_seeds']}` clean seeds.",
        f"- **5A.8 Provenance.** Self-attested local hashes and clocks. `G1` checks finish times only; reconstructed `start_utc = timestamp_utc - seconds`: **all `{b1['n_started_after_lock']}` runs started strictly AFTER lock** (`locked_utc = {b1['locked_utc']}`, `min_start = {b1['min_start_utc']}` on seed `{b1['min_start_seed']}`, `+{b1['min_start_minus_lock_sec']:.2f}s` after lock; `max_start = {b1['max_start_utc']}` on seed `{b1['max_start_seed']}`). Per-run `organism/` git status not recorded; runner has no lock interlock.",
        "- **5A.9 Code notes.** Telemetry `n_plaq` = `β1_rew`. The `β1 >= 2` / `C4` thresholds were designed knowing the `U5` and `Set-A-Hard` geometry. No strong-edge decay. Reward-selected and stale `F_comp`. Merge rule: bank with most positive EP wins.",
        "",
        "## §6 Promotable Claim Block (Finalized with §5A.5, §5A.8 & Round-2 Polishes R1–R6)",
        "",
        "```text",
        f"d403_v1_pair_consistency — prereg-locked {lock['locked_utc']}; fresh seeds 271-285 (n=15); all 15/15 started after lock (min start {b1['min_start_utc']}, +{b1['min_start_minus_lock_sec']:.0f}s); Holm m=5; P1,P2,P3,P5 PASS, P4 FAIL.",
        "",
        f"C1 [P1, common-base] In the shared-readout baseline, freezing (W, c_a) during Set-A-Hard training preserves G2 (ΔG2 -0.019 vs -0.514; 13/2; Holm 0.0044, exact {fmt_p(ex_ep['P1']['exact_holm_p'])}). Dominant, not exclusive, interference channel.",
        f"C2 [P2, arm-level] Topology-assigned per-component readout banks (no task labels) retain G2 after Set-A-Hard (-0.040 vs -0.514) and after a slot-disjoint second Z4 block (+0.0005 vs -0.386; Holm 0.0044, exact {fmt_p(ex_ep['P2']['exact_holm_p'])}). Second block 0.62, bimodal; both >= 0.99 on 4/15; disjoint banks on 15/15 (14/15 [0]/[1], s284 [0]/[2]). Shared-factor merging not deliberately tested; its one unplanned instance (s272, factored bridge cue) lost {s272_b1_loss:.3f}, i.e. {abs(s272_mean_contrib):.3f} of the {b1_mean_loss:.3f} mean.",
        "C3 [P3a] A closed-plaquette-in-2-core requirement cuts 64-rep uncapped random-stream false triggers 746 -> 34 (14/0/1; rate 1.4e-4). Triggers still grow with exposure.",
        f"C3b [P3b, marginal, arm-level] End-to-end M1+M2 lost no G2 under a 64-rep adversarial stream (ΔG2 0.000, 15/15) vs -0.203 for the baseline (7/4/4; p 0.0453 asymptotic, {fmt_p(ex_P3b['exact_p'])} exact; sign-test p 0.27; t-CI crosses 0). The common-base stream-time contrast is not significant (exact p {fmt_p(ex_P3_cb_g2['exact_p'])}; exploratory 64adv-64std exact p {fmt_p(expl_p3_cb_vs_a4['exact_p'])}). No causal claim. M1+M2 fired 0 triggers on {n_b3_zero_trigs}/{n} seeds (adv ≡ std there); its {sum(b3_64_std_tr)} triggers (s{b3_nz_str}) all hit both-new cues. The cb and B3 exploratory rows are one test (both diffs ≡ 0).",
        f"N1 [P4, FAIL] The plaquette-flatness gate does not reject a non-compositional 3x3 table that contains closed plaquettes (U5b: 95/360 held-out flips; bar 0.10; leaking seeds mean g_comp={r3['U5b_leaked_mean_g_comp']['mean']:.3f}). U5's 0/540 is primarily structural (C4-free 6-cycle: 0/36 factored on {n_u5_zero_fact}/15 seeds; {len(u5_fact_seeds)}/15 noise-split [inferred] seeds had {r3['U5_total_heldout_factored_count']}/540 factored with 0 flips) and is not evidence of compositional rejection.",
        f"C5 [P5, common-base, reframed] After 512 live v1 trials, the M1+M2 arbitration stack injected near-zero effective current on v1-familiar Set-A-Hard cues (coupled = op_off exactly, 0 flips, 15/15), while the same organ with every gate removed (fixed J = 1.6) lost accuracy (0.897 vs 0.737; 9/1/5; Holm 0.0101, exact {fmt_p(ex_ep['P5']['exact_holm_p'])}). The 5 fixed_J16 tie seeds are exactly the 5 g_comp = 0 seeds, so the 9/1/5 accuracy contrast rests entirely on seeds with g_v1 ≈ 0.020–0.024; on s282/s285 g_comp ≥ 0.78. Why g_comp = 0 on the other 5 is not serialized. baseline_single matched the silence pre-live only (gap 0, {base_A1_summ['total_flips']}/{base_A1_summ['total_flips_checked']}); no post-live baseline exists. No attribution to M1.",
        "```",
        "",
        "**Qualifications that go with every claim:**",
        f"1. Provenance is local and self-attested. `G1` checks finish times only; post-hoc `timestamp_utc - seconds` confirms `15/15` started after lock (min start `{b1['min_start_utc']}`, `+{b1['min_start_minus_lock_sec']:.2f}s`).",
        "2. `n = 15` with bimodal `G2` learning (Base A: `5/15` seeds with `G2_pre < 0.35`; Base B: `3/15` at `0.000`). The retention endpoints include seeds where there was nothing to retain.",
        "3. `P2–P4` are arm-level comparisons, not forks of a common base.",
        "4. The `M1` thresholds were designed knowing the `U5` and `Set-A-Hard` geometry.",
        "5. `F_comp` measures how well the operator fits rewarded trials. It is not a holonomy measure, it is biased by reward selection, and it can go stale.",
        f"6. Exact values are smaller for every preregistered contrast except `P3b` (`{ex_P3b['exact_p']:.5f}` vs `{ex_P3b['asymptotic_p']:.5f}`); for post-hoc rows they are larger (common-base `{ex_P3_cb_g2['exact_p']:.4f}` vs `{ex_P3_cb_g2['asymptotic_p']:.4f}`; exploratory `{expl_p3_cb_vs_a4['exact_p']:.4f}` vs `{expl_p3_cb_vs_a4['asymptotic_p']:.4f}`).",
        "7. The conditional-Poisson CIs ignore clustering by seed.",
        "8. The `v1` cross-commit bit-identity (`12e1fb54` vs `3e7b7ef5`) rests on one seed (`101`) and one config (`FCXP0KSL_R64_W64`).",
        "",
        "## Exact Conditional Sign-Flip Wilcoxon Table (`2^m` Brute-Force Enumeration, Cross-Checking §4)",
        "",
        "| Contrast | Scale | W+ (n≠0) | Pos/Neg/Tie | Reported Asymp p | Exact Fraction | Exact Conditional p |",
        "|---|---:|---:|---|---:|---:|---:|",
    ]

    ex_table_rows = [
        ("P1 (`W/c`-frozen > unfrozen, A2 vs A1)", ex_P1),
        ("P2a (Multi-readout > baseline ΔG2 Set-A)", ex_P2a),
        ("P2b (Multi-readout > baseline ΔG2 `G2_B_perm`)", ex_P2b),
        ("P3a (Baseline > `M1+M2` 64-rep std triggers)", ex_P3a),
        ("P3b (`M1+M2` > baseline 64-rep adv ΔG2)", ex_P3b),
        ("P3 common-base sensitivity (`M1M2` > baseline 64-rep adv ΔG2)", ex_P3_cb_g2),
        ("P4a (Baseline > `M1+M2` `U5` flips)", ex_P4a),
        ("P4b (Baseline > `M1+M2` `U5b` flips)", ex_P4b),
        ("P4c (`M1+M2` `G2` pre > 0.25 chance)", ex_P4c),
        ("P5 (`M1+M2` > `fixed_J16` Set-A acc)", ex_P5_acc),
        ("P5 (`fixed_J16` > `M1+M2` Set-A flips)", ex_P5_flips),
        ("[EXPLORATORY] P3 common-base `M1M2` > `A4` `G2(64adv-64std)`", expl_p3_cb_vs_a4),
        ("[EXPLORATORY] P3 end-to-end `B3` > `A4` `G2(64adv-64std)`", expl_p3_b3_vs_a4),
    ]
    for lbl, e in ex_table_rows:
        md_lines.append(
            f"| {lbl} | ×{e['integer_scale']} | {e['W_plus']:.1f} ({e['n_nonzero']}) | "
            f"{e['pos']}/{e['neg']}/{e['tie']} | `{fmt_p(e['asymptotic_p'])}` | "
            f"`{e['exact_fraction']}` | `{fmt_p(e['exact_p'])}` |"
        )

    md_lines += [
        "",
        "## Detailed Blocking & Required Readout Tables",
        "",
        "### Blocking #1: Per-Seed Reconstructed Start Times (`start_utc = timestamp_utc - seconds`)",
        "",
        "| Seed | Start UTC | Finish UTC | Elapsed (s) | Start - Lock (s) | After Lock |",
        "|---:|---|---|---:|---:|---|",
    ]
    for sr in start_rows:
        md_lines.append(
            f"| {sr['seed']} | `{sr['start_utc']}` | `{sr['finish_utc']}` | {sr['seconds']:.2f} | {sr['start_minus_lock_sec']:+.2f} | `{sr['started_after_lock']}` |"
        )

    md_lines += [
        "",
        "### Blocking #2: Per-Seed P5 Gate Telemetry (`live_v1_adv.post_set_A_hard`) & Baseline Set-A-Hard",
        "",
        "| Seed | Trigs | mean `g_v1` | mean `g_comp` | mean `F_comp` | mean `g_mat` | mean `g_coh` | max `J_eff` | Pre `g_comp` | Base A1 gap/flips | Base A2 gap/flips |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for i in range(n):
        pr = p5_post_rows[i]
        pre_r = p5_pre_rows[i]
        a1r = base_A1_rows[i]
        a2r = base_A2_rows[i]
        md_lines.append(
            f"| {pr['seed']} | {pr['triggers']} | {pr['mean_g_v1']:.5f} | {pr['mean_g_comp']:.5f} | "
            f"{pr['mean_F_comp']:.5f} | {pr['mean_g_mat']:.5f} | {pr['mean_g_coh']:.5f} | {pr['max_J_eff']:.5f} | "
            f"{pre_r['mean_g_comp']:.5f} | {a1r['gap_coupled_minus_off']:+.4f} / {a1r['flips_happened']}/{a1r['flips_checked']} | "
            f"{a2r['gap_coupled_minus_off']:+.4f} / {a2r['flips_happened']}/{a2r['flips_checked']} |"
        )

    md_lines += [
        "",
        "### Required #3: P4 `U5` Factored Counts & `U5b` Per-Seed Gate Telemetry",
        "",
        "| Seed | U5 Factored / 36 | U5b Flips / 24 | Leaked | U5b `mean_g_comp` | U5b `mean_F_comp` | U5b `mean_g_v1` | U5b `mean_J_eff` | U5b `max_J_eff` |",
        "|---:|---:|---:|---|---:|---:|---:|---:|---:|",
    ]
    for i in range(n):
        u5r = u5_fact_per_seed[i]
        u5br = u5b_rows[i]
        md_lines.append(
            f"| {u5r['seed']} | {u5r['heldout_factored_count']}/{u5r['heldout_presentations']} | "
            f"{u5br['heldout_flips']}/{u5br['heldout_presentations']} | `{u5br['leaked']}` | "
            f"{u5br['mean_g_comp']:.5f} | {u5br['mean_F_comp']:.5f} | {u5br['mean_g_v1']:.5f} | "
            f"{u5br['mean_J_eff']:.5f} | {u5br['max_J_eff']:.5f} |"
        )

    md_lines += [
        "",
        "### Required #4: P3 Trigger Equality, Adversarial `trigger_buckets` & `[EXPLORATORY]` `64_adv - 64_std`",
        "",
        f"- **Seed-by-seed trigger equality:** `common_base_M1M2_64_std == B3_64_std` on `{sum(int(x['std_equal']) for x in p3_eq_rows)}/{n}` seeds (`{r4['all_15_seeds_cb_std_eq_B3_std']}`); `common_base_M1M2_64_adv == B3_64_adv` on `{sum(int(x['adv_equal']) for x in p3_eq_rows)}/{n}` seeds (`{r4['all_15_seeds_cb_adv_eq_B3_adv']}`).",
        "",
        "| Stream | `both_G2` | `mixed` | `SetA` | `both_new` | Total |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for sname, bdict in r4["trigger_buckets_pooled"].items():
        tot_b = sum(bdict.values())
        md_lines.append(
            f"| `{sname}` | {bdict['both_G2']} | {bdict['mixed']} | {bdict['SetA']} | {bdict['both_new']} | {tot_b} |"
        )

    md_lines += [
        "",
        "### Not-Blocking Diagnostics Summary",
        "",
        f"1. **Seed 272 slot bounds & B1 banks:** `BaseA_G2 = {s272_diag['BaseA_G2']}`, `ForkA1_SetA_unfrozen = {s272_diag['ForkA1_SetA_unfrozen']}`, delta = `{s272_diag['delta_A1_minus_BaseA']}` (same for `BaseB -> ForkB1 = {s272_diag['delta_B1_minus_BaseB']}`; `B1 banks_allocated = {s272_diag['B1_banks_allocated']}`). The extra `+1` left slot + `119` triggers (`96 + 23`) are consistent with a Set-A-Hard bridge half interacting with G2's slot space / bank.",
        f"2. **Non-distinct bank seed in `P2b`:** {nd_str}.",
        f"3. **P5 bridge-cue trigger proxy (`triggers - 96`):** `{out['not_blocking_diagnostics']['p5_excess_triggers_over_96_block_proxy']['n_seeds_with_excess_pre']}/{n}` seeds pre-live and `{out['not_blocking_diagnostics']['p5_excess_triggers_over_96_block_proxy']['n_seeds_with_excess_post']}/{n}` seeds post-live had `triggers > 96` (specifically seeds `{[x['seed'] for x in p5_bridge_proxy if x['excess_over_96_block_post'] > 0]}` with counts `{[x['B1_post_live_adv_triggers'] for x in p5_bridge_proxy if x['excess_over_96_block_post'] > 0]}`). Per-cue trigger lists were not serialized in the locked JSONs.",
        f"4. **The `{len(fixed_tie_seeds)}` seeds where `fixed_J16` ties `M1+M2` in coupled accuracy (`live_v1_adv`):** seeds `{[x['seed'] for x in fixed_tie_seeds]}` — `fix_flips_happened` = `{[x['fix_flips_happened'] for x in fixed_tie_seeds]}` (out of `{[x['fix_flips_checked'] for x in fixed_tie_seeds]}` checked), with `fix_gap_coupled_minus_off` = `{[round(x['fix_gap_coupled_minus_off'], 4) for x in fixed_tie_seeds]}`. Presentation-level flip-direction rows were not serialized in the locked JSONs.",
    ]

    md_text = "\n".join(md_lines) + "\n"
    lint_errs = lint_markdown_tables(md_text)
    if lint_errs:
        raise RuntimeError(f"ADDENDUM Markdown table lint failed: {lint_errs[:5]}")

    addendum_path = os.path.join(OUT_ROOT, "ADDENDUM_5A_POSTHOC_AUDIT.md")
    with open(addendum_path, "w") as f:
        f.write(md_text)

    print(f"[POSTHOC_5A] Locked manifest: {len(manifest)}/{len(manifest)} intact (0 mismatches)", flush=True)
    print(f"[POSTHOC_5A] Blocking #1 start times: {b1['n_started_after_lock']} after lock | min_start={b1['min_start_utc']} (s{b1['min_start_seed']}, +{b1['min_start_minus_lock_sec']:.2f}s)", flush=True)
    print(f"[POSTHOC_5A] Blocking #2 P5 telemetry: {p5_gate_line}", flush=True)
    print(f"[POSTHOC_5A] Blocking #2 Baseline Set-A: {base_sa_line}", flush=True)
    print(f"[POSTHOC_5A] Blocking #2 Decision rule: {b2['decision_rule_verdict']}", flush=True)
    print(f"[POSTHOC_5A] Required #3 P4: U5 factored={r3['U5_total_heldout_factored_count']}/{r3['U5_total_heldout_presentations']} | U5b leaked ({r3['U5b_n_leaked_seeds']}) mean g_comp={r3['U5b_leaked_mean_g_comp']['mean']:.5f} vs clean ({r3['U5b_n_clean_seeds']}) {r3['U5b_clean_mean_g_comp']['mean']:.5f}", flush=True)
    print(f"[POSTHOC_5A] Required #4 P3: cb_std==B3_std {r4['all_15_seeds_cb_std_eq_B3_std']} | buckets_A4_64_adv={buckets_A4_64_adv} | buckets_B3_64_adv={buckets_B3_64_adv}", flush=True)
    print(f"[POSTHOC_5A] Exact conditional p (Holm): P1={fmt_p(ex_ep['P1']['exact_raw_p'])}({fmt_p(ex_ep['P1']['exact_holm_p'])}) P2={fmt_p(ex_ep['P2']['exact_raw_p'])}({fmt_p(ex_ep['P2']['exact_holm_p'])}) P3={fmt_p(ex_ep['P3']['exact_raw_p'])}({fmt_p(ex_ep['P3']['exact_holm_p'])}) P4={fmt_p(ex_ep['P4']['exact_raw_p'])}({fmt_p(ex_ep['P4']['exact_holm_p'])}) P5={fmt_p(ex_ep['P5']['exact_raw_p'])}({fmt_p(ex_ep['P5']['exact_holm_p'])})", flush=True)
    print(f"[POSTHOC_5A] Exact P4b={ex_P4b['exact_fraction']} ({ex_P4b['exact_p']:.6f}) | Exact P4c={ex_P4c['exact_fraction']} ({ex_P4c['exact_p']:.6f})", flush=True)
    print(f"[POSTHOC_5A] Saved {out_json_path} and {addendum_path} | table_lint_errors=0", flush=True)


if __name__ == "__main__":
    main()

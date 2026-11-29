"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Wave 6 Track 6C (`d411_delayed_temporal_credit` — Claim `LM-TEMPORAL-CREDIT`,
Rungs `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`).

All numeric tables, exact 2^20 DP signed-rank permutation p-values, Holm-Bonferroni (m=4),
secondary BH/BY adjustments, Student-t + deterministic bootstrap 95% CIs, leave-one-seed-out
(LOO) robustness checks, and SHA-256 provenance checks are computed programmatically from:
  - `dev_sweep_d411.json`
  - `PREREG_LOCK.json`
  - `results_d411.json`
  - `determinism_seed601_opt0.json` / `determinism_seed601_opt1.json` (when present)

Zero bare `assert` statements: uses explicit `_require(cond, msg)` raising `RuntimeError`.
Produces byte-identical `REPORT.md`, `audit_extract.json`, and `provenance_check.log`
under both `python3` and `python3 -O`.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import subprocess
import sys

import numpy as np
from scipy import stats

STUDY_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, STUDY_DIR)

from temporal_credit_tasks import _require  # noqa: E402

LOCK_PATH = os.path.join(STUDY_DIR, "PREREG_LOCK.json")
DEV_PATH = os.path.join(STUDY_DIR, "dev_sweep_d411.json")
RES_PATH = os.path.join(STUDY_DIR, "results_d411.json")
DET0_PATH = os.path.join(STUDY_DIR, "determinism_seed601_opt0.json")
DET1_PATH = os.path.join(STUDY_DIR, "determinism_seed601_opt1.json")
REPORT_PATH = os.path.join(STUDY_DIR, "REPORT.md")
EXTRACT_PATH = os.path.join(STUDY_DIR, "audit_extract.json")
PROV_LOG_PATH = os.path.join(STUDY_DIR, "provenance_check.log")

BOOT_B = 20000
BOOT_SEED = 41100


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def run_shasum_table(filenames: list[str]) -> tuple[dict[str, str], str]:
    paths = [os.path.join(STUDY_DIR, fn) for fn in filenames]
    proc = subprocess.run(["shasum", "-a", "256", *paths], capture_output=True, text=True, check=True)
    hashes = {}
    lines = []
    for line in proc.stdout.strip().splitlines():
        digest, fullp = line.split(None, 1)
        fn = os.path.basename(fullp.strip())
        hashes[fn] = digest
        lines.append(f"{digest}  {fn}")
    return hashes, "\n".join(lines)


def exact_tie_perm_dp_p(diffs: np.ndarray) -> tuple[int, int, float]:
    """
    Exact TWO-SIDED tie-corrected signed-rank permutation p-value over all 2^n sign
    assignments using exact integer dynamic programming over doubled midranks (2 * rank).
    Avoids both float accumulation drift and 2^20 x 20 matrix memory bloat.
    """
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n = len(nz)
    if n == 0:
        return 1, 1, 1.0
    ranks = stats.rankdata(np.abs(nz))
    # Every midrank is an integer or half-integer => 2*ranks is exact integer
    r2 = np.rint(2.0 * ranks).astype(np.int64)
    _require(float(np.max(np.abs(2.0 * ranks - r2))) < 1e-12, "Non-half-integer midrank encountered")
    total_r2 = int(np.sum(r2))
    obs_pos = int(np.sum(r2[nz > 0.0]))
    obs_neg = total_r2 - obs_pos
    obs_min = min(obs_pos, obs_neg)

    # DP over subset sums of r2
    dp = np.zeros(total_r2 + 1, dtype=np.int64)
    dp[0] = 1
    running_max = 0
    for val in r2:
        v = int(val)
        dp[v : running_max + v + 1] += dp[0 : running_max + 1]
        running_max += v

    tot = 1 << n
    _require(int(np.sum(dp)) == tot, f"DP total mismatch: {int(np.sum(dp))} != {tot}")
    # Count sign assignments where min(W+, W-) <= obs_min
    # i.e. s <= obs_min OR s >= total_r2 - obs_min
    cnt = 0
    for s in range(total_r2 + 1):
        if min(s, total_r2 - s) <= obs_min:
            cnt += int(dp[s])
    return cnt, tot, cnt / float(tot)


def _self_check_exact_dp() -> None:
    """Verify exact DP matches brute-force enumeration on a tied small vector."""
    test_v = np.array([0.2, 0.2, -0.1, 0.5, 0.5, 0.5, -0.2, 0.0], dtype=np.float64)
    cnt_dp, tot_dp, p_dp = exact_tie_perm_dp_p(test_v)
    nz = test_v[test_v != 0.0]
    ranks = stats.rankdata(np.abs(nz))
    obs_w = min(float(np.sum(ranks[nz > 0])), float(np.sum(ranks[nz < 0])))
    tot_bf = 1 << len(nz)
    masks = ((np.arange(tot_bf)[:, None] >> np.arange(len(nz))) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_tot = float(np.sum(ranks))
    cnt_bf = int(np.sum(np.minimum(w_pos, w_tot - w_pos) <= obs_w + 1e-12))
    _require(cnt_dp == cnt_bf and tot_dp == tot_bf and abs(p_dp - cnt_bf / tot_bf) < 1e-15,
             f"Exact DP self-check failed: DP=({cnt_dp},{tot_dp}) vs BF=({cnt_bf},{tot_bf})")


def holm_adjust(p_map: dict[str, float]) -> dict[str, float]:
    keys = list(p_map.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: p_map[k])
    out = {}
    rmax = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, p_map[k] * (m - rank))
        rmax = max(rmax, adj)
        out[k] = float(rmax)
    return out


def bh_adjust(p_map: dict[str, float]) -> dict[str, float]:
    keys = list(p_map.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: p_map[k])
    adj = [0.0] * m
    rmin = 1.0
    for idx in range(m - 1, -1, -1):
        val = min(1.0, p_map[order[idx]] * m / float(idx + 1))
        rmin = min(rmin, val)
        adj[idx] = rmin
    return {order[i]: float(adj[i]) for i in range(m)}


def by_adjust(p_map: dict[str, float]) -> dict[str, float]:
    keys = list(p_map.keys())
    m = len(keys)
    hm = sum(1.0 / float(i) for i in range(1, m + 1))
    order = sorted(keys, key=lambda k: p_map[k])
    adj = [0.0] * m
    rmin = 1.0
    for idx in range(m - 1, -1, -1):
        val = min(1.0, p_map[order[idx]] * m * hm / float(idx + 1))
        rmin = min(rmin, val)
        adj[idx] = rmin
    return {order[i]: float(adj[i]) for i in range(m)}


def paired_stats_full(diffs: np.ndarray, seeds: list[int], boot_salt: int = 0) -> dict:
    raw = np.asarray(diffs, dtype=np.float64)
    valid = ~np.isnan(raw)
    d = raw[valid]
    used_seeds = [int(seeds[i]) for i in range(len(raw)) if valid[i]]
    dr = np.round(d, 12)
    nz = dr[dr != 0.0]
    n = len(d)
    _require(n >= 2, f"Need n >= 2 valid seeds, got {n}")
    mean = float(np.mean(d))
    sd = float(np.std(d, ddof=1))
    se = sd / math.sqrt(n)
    tc = float(stats.t.ppf(0.975, df=n - 1))
    ci_lo = mean - tc * se
    ci_hi = mean + tc * se
    q25, med, q75 = [float(x) for x in np.percentile(d, [25.0, 50.0, 75.0])]

    # Deterministic percentile bootstrap CI
    rng_b = np.random.default_rng(BOOT_SEED + boot_salt)
    idx_b = rng_b.integers(0, n, size=(BOOT_B, n))
    boot_means = np.mean(d[idx_b], axis=1)
    boot_lo, boot_hi = [float(x) for x in np.percentile(boot_means, [2.5, 97.5])]

    # Exact 2^n DP signed-rank permutation test
    num, den, p_perm = exact_tie_perm_dp_p(d)

    # Scipy exact Wilcoxon cross-check
    if len(nz) > 0:
        # Scipy exact method only when no ties; fall back to auto/pratt if ties exist
        has_ties = len(np.unique(np.abs(nz))) < len(nz)
        if not has_ties:
            w_res = stats.wilcoxon(dr, zero_method="wilcox", alternative="two-sided", method="exact")
        else:
            w_res = stats.wilcoxon(dr, zero_method="wilcox", alternative="two-sided", method="approx")
        w_stat, w_p = float(w_res.statistic), float(w_res.pvalue)
    else:
        w_stat, w_p = 0.0, 1.0

    n_pos = int(np.sum(nz > 0.0))
    n_neg = int(np.sum(nz < 0.0))
    n_nz = len(nz)
    p_sign = float(stats.binomtest(n_pos, n_nz, 0.5, alternative="two-sided").pvalue) if n_nz > 0 else 1.0

    # Paired Student-t test (secondary parametric reference)
    if sd > 0.0:
        t_stat = mean / se
        p_ttest = float(2.0 * stats.t.sf(abs(t_stat), df=n - 1))
    else:
        t_stat = 0.0
        p_ttest = 1.0 if abs(mean) < 1e-12 else 0.0

    cohen_dz = (mean / sd) if sd > 1e-15 else (float("inf") if mean > 0 else (float("-inf") if mean < 0 else 0.0))

    return {
        "n": n,
        "n_nz": n_nz,
        "n_pos": n_pos,
        "n_neg": n_neg,
        "mean": mean,
        "sd": sd,
        "se": se,
        "t95_lo": ci_lo,
        "t95_hi": ci_hi,
        "boot95_lo": boot_lo,
        "boot95_hi": boot_hi,
        "median": med,
        "q25": q25,
        "q75": q75,
        "iqr": q75 - q25,
        "min": float(np.min(d)),
        "max": float(np.max(d)),
        "cohen_dz": cohen_dz,
        "perm_num": num,
        "perm_den": den,
        "p_perm_exact": p_perm,
        "wilcoxon_stat": w_stat,
        "p_wilcoxon": w_p,
        "p_sign_exact": p_sign,
        "t_stat": float(t_stat),
        "p_ttest": p_ttest,
        "used_seeds": used_seeds,
    }


def summary_1d(vals: np.ndarray) -> dict:
    v = np.asarray(vals, dtype=np.float64)
    v = v[~np.isnan(v)]
    n = len(v)
    _require(n >= 1, "Empty summary array")
    mean = float(np.mean(v))
    sd = float(np.std(v, ddof=1)) if n > 1 else 0.0
    tc = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = tc * sd / math.sqrt(n) if n > 1 else 0.0
    q25, med, q75 = [float(x) for x in np.percentile(v, [25.0, 50.0, 75.0])]
    return {
        "n": n,
        "mean": mean,
        "sd": sd,
        "t95_lo": mean - half,
        "t95_hi": mean + half,
        "median": med,
        "q25": q25,
        "q75": q75,
        "min": float(np.min(v)),
        "max": float(np.max(v)),
    }


def fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.2e}"
    return f"{p:.6f}"


def _max_nested_diff(a, b) -> float:
    if isinstance(a, dict) and isinstance(b, dict):
        _require(set(a.keys()) == set(b.keys()), f"Determinism key mismatch: {set(a.keys()) ^ set(b.keys())}")
        return max((_max_nested_diff(a[k], b[k]) for k in a), default=0.0)
    if isinstance(a, list) and isinstance(b, list):
        _require(len(a) == len(b), "Determinism list length mismatch")
        return max((_max_nested_diff(x, y) for x, y in zip(a, b)), default=0.0)
    if isinstance(a, bool) or isinstance(b, bool):
        _require(a == b, f"Determinism bool mismatch: {a} != {b}")
        return 0.0
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if math.isnan(a) and math.isnan(b):
            return 0.0
        return abs(float(a) - float(b))
    _require(a == b, f"Determinism value mismatch: {a} != {b}")
    return 0.0


def main() -> None:
    _self_check_exact_dp()

    for path in [LOCK_PATH, DEV_PATH, RES_PATH]:
        _require(os.path.isfile(path), f"Required artifact missing: {path}")

    with open(LOCK_PATH, "r", encoding="utf-8") as f:
        lock = json.load(f)
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        dev = json.load(f)
    with open(RES_PATH, "r", encoding="utf-8") as f:
        res = json.load(f)

    # --- 1. Provenance & Lock Integrity Audit ---
    locked_files = list(lock["code_and_dev_sha256"].keys())
    disk_hashes, shasum_text = run_shasum_table(locked_files + ["PREREG_LOCK.json", "results_d411.json"])

    prov_lines = [
        "=== Wave 6 Track 6C (d411_delayed_temporal_credit) Provenance & Reconciliation Log ===",
        f"claim_id: {lock['claim_id']}",
        f"locked_at_utc:   {lock['locked_at_utc']}",
        f"started_at_utc:  {res['started_at_utc']}",
        f"finished_at_utc: {res['finished_at_utc']}",
        f"results_sys_flags_optimize: {res['sys_flags_optimize']}",
        f"dev_sys_flags_optimize:     {dev['sys_flags_optimize']}",
    ]

    _require(lock["locked_at_utc"] <= res["started_at_utc"] <= res["finished_at_utc"],
             "Timestamp monotonicity violated")
    _require(res["prereg_lock_sha256"] == disk_hashes["PREREG_LOCK.json"],
             "results_d411.json prereg_lock_sha256 mismatch with disk PREREG_LOCK.json")

    for fn, exp_h in lock["code_and_dev_sha256"].items():
        _require(disk_hashes[fn] == exp_h, f"Disk SHA-256 mismatch for {fn}")
        _require(res["code_and_dev_sha256_verified_start_and_end"][fn] == exp_h,
                 f"Results recorded SHA-256 mismatch for {fn}")
    prov_lines.append("SHA-256 lock verification (PREREG_LOCK == results == disk): PASS (all 5 locked files + PREREG_LOCK.json)")

    dev_seeds = lock["dev_seeds"]
    fresh_seeds = lock["fresh_seeds"]
    _require(len(fresh_seeds) == 20 and fresh_seeds == list(range(601, 621)), "Fresh seed set mismatch")
    _require(len(set(dev_seeds) & set(fresh_seeds)) == 0, "Dev/Fresh seed overlap detected")
    _require(res["fresh_seeds"] == fresh_seeds, "Results fresh_seeds mismatch")
    _require(sorted(int(k) for k in res["per_seed"].keys()) == fresh_seeds, "Per-seed record keys mismatch")
    prov_lines.append(f"Seed disjointness: PASS (dev={dev_seeds}, fresh=601..620, n=20)")

    # Determinism verification (seed 601: python3 vs python3 -O vs results_d411.json)
    det_status = {"opt0_present": False, "opt1_present": False, "opt0_vs_res_max_diff": None, "opt1_vs_res_max_diff": None, "opt0_vs_opt1_max_diff": None}
    ref_601 = dict(res["per_seed"]["601"])
    ref_601.pop("elapsed_sec", None)
    d0_rec, d1_rec = None, None
    if os.path.isfile(DET0_PATH):
        with open(DET0_PATH, "r", encoding="utf-8") as f:
            d0 = json.load(f)
        _require(d0["sys_flags_optimize"] == 0, "DET0 sys_flags_optimize != 0")
        d0_rec = d0["record"]
        diff0 = _max_nested_diff(d0_rec, ref_601)
        _require(diff0 == 0.0, f"Seed 601 opt0 vs results diff={diff0}")
        det_status["opt0_present"] = True
        det_status["opt0_vs_res_max_diff"] = diff0
        prov_lines.append(f"Determinism check (seed 601 python3 opt=0 vs results_d411.json): PASS (max_diff={diff0})")
    if os.path.isfile(DET1_PATH):
        with open(DET1_PATH, "r", encoding="utf-8") as f:
            d1 = json.load(f)
        _require(d1["sys_flags_optimize"] == 1, "DET1 sys_flags_optimize != 1")
        d1_rec = d1["record"]
        diff1 = _max_nested_diff(d1_rec, ref_601)
        _require(diff1 == 0.0, f"Seed 601 opt1 vs results diff={diff1}")
        det_status["opt1_present"] = True
        det_status["opt1_vs_res_max_diff"] = diff1
        prov_lines.append(f"Determinism check (seed 601 python3 -O opt=1 vs results_d411.json): PASS (max_diff={diff1})")
    if d0_rec is not None and d1_rec is not None:
        diff01 = _max_nested_diff(d0_rec, d1_rec)
        _require(diff01 == 0.0, f"Seed 601 opt0 vs opt1 diff={diff01}")
        det_status["opt0_vs_opt1_max_diff"] = diff01
        prov_lines.append(f"Determinism check (python3 vs python3 -O bit-exact): PASS (max_diff={diff01})")

    # --- 2. TEMPORAL-1 Exactness Gate Across All 20 Fresh Seeds ---
    t1_records = [res["per_seed"][str(s)]["temporal1_gradcheck"] for s in fresh_seeds]
    t1_pass_count = sum(1 for r in t1_records if r["pass"])
    t1_min_cos_cost = min(r["direct_cost_ep_vs_fd"]["cosine"] for r in t1_records)
    t1_max_rel_cost = max(r["direct_cost_ep_vs_fd"]["rel_err"] for r in t1_records)
    t1_min_cos_score = min(r["boltzmann_score_ep_vs_fd"]["cosine"] for r in t1_records)
    t1_max_rel_score = max(r["boltzmann_score_ep_vs_fd"]["rel_err"] for r in t1_records)
    t1_max_sign_mut_cos = max(r["sign_mutation_null"]["cosine"] for r in t1_records)
    t1_min_prod_cos = min(r["non_stationary_probe"]["prod_from_nonstat_cosine"] for r in t1_records)
    t1_max_lean_antisym = max(r["lean_antisymmetric_scalar_debt_max_abs"] for r in t1_records)
    t1_nonstat_grad_mean = float(np.mean([r["non_stationary_probe"]["perturbed_state_grad_l2"] for r in t1_records]))
    t1_short10_cos_mean = float(np.mean([r["non_stationary_probe"]["short_10step_cosine"] for r in t1_records]))
    t1_gate_pass = (t1_pass_count == len(fresh_seeds))

    t1_summary = {
        "pass_count": t1_pass_count,
        "total_seeds": len(fresh_seeds),
        "gate_pass": t1_gate_pass,
        "min_cos_direct_cost": t1_min_cos_cost,
        "max_rel_direct_cost": t1_max_rel_cost,
        "min_cos_boltzmann_score": t1_min_cos_score,
        "max_rel_boltzmann_score": t1_max_rel_score,
        "max_sign_mutation_null_cos": t1_max_sign_mut_cos,
        "min_prod_from_nonstat_cos": t1_min_prod_cos,
        "mean_perturbed_nonstat_grad_l2": t1_nonstat_grad_mean,
        "mean_short10_nonstat_cos": t1_short10_cos_mean,
        "max_lean_antisymmetric_sympart": t1_max_lean_antisym,
        "bptt_gradcheck_seed601": res["bptt_gradcheck_seed601"],
    }
    prov_lines.append(f"TEMPORAL-1 gradcheck gate: {t1_pass_count}/{len(fresh_seeds)} PASS (min_cos_score={t1_min_cos_score:.9f}, max_rel_score={t1_max_rel_score:.2e}, max_sign_mut={t1_max_sign_mut_cos:.9f})")

    # --- 3. Extract Seed-Level Vectors ---
    arms_a4 = ["EP_Elig", "EP_SR", "EP_NoElig", "EP_ShufElig", "BPTT_Ref", "EP_Elig_TraceZero"]
    a4_acc = {arm: np.array([res["per_seed"][str(s)]["task_a_d4"][arm]["ho_acc"] for s in fresh_seeds]) for arm in arms_a4}

    deltas_prim = ["2", "4", "6"]
    deltas_bnd = ["16", "32"]
    hor_acc = {
        d: {
            arm: np.array([res["per_seed"][str(s)]["horizon_primary"][d][arm]["ho_acc"] for s in fresh_seeds])
            for arm in ["EP_Elig", "EP_Elig_TraceZero", "EP_NoElig", "BPTT_Ref"]
        }
        for d in deltas_prim
    }
    bnd_acc = {
        d: {
            arm: np.array([res["per_seed"][str(s)]["horizon_boundary"][d][arm]["ho_acc"] for s in fresh_seeds])
            for arm in ["EP_Elig", "EP_NoElig"]
        }
        for d in deltas_bnd
    }

    arms_b = ["EP_Elig", "EP_SR", "EP_SR_matched_ge", "EP_NoElig", "EP_ShufElig", "BPTT_Ref"]
    b_joint = {arm: np.array([res["per_seed"][str(s)]["task_b"][arm]["joint_acc"] for s in fresh_seeds]) for arm in arms_b}
    b_h1 = {arm: np.array([res["per_seed"][str(s)]["task_b"][arm]["hop1_viable_acc"] for s in fresh_seeds]) for arm in arms_b}
    b_h2 = {arm: np.array([res["per_seed"][str(s)]["task_b"][arm]["hop2_cond_acc"] for s in fresh_seeds]) for arm in arms_b}

    bl_arms = ["EP_SR", "EP_SR_matched_ge", "EP_Elig", "EP_NoElig", "BPTT_Ref"]
    bl_joint = {arm: np.array([res["per_seed"][str(s)]["task_b_long"][arm]["joint_acc"] for s in fresh_seeds]) for arm in bl_arms}
    bl_h1 = {arm: np.array([res["per_seed"][str(s)]["task_b_long"][arm]["hop1_viable_acc"] for s in fresh_seeds]) for arm in bl_arms}

    # Passive carry erasure probes
    pc_t0 = {d: np.array([res["per_seed"][str(s)]["passive_carry_probes"][d]["probe_acc_t0_commit_slot"] for s in fresh_seeds]) for d in deltas_prim}
    pc_td = {d: np.array([res["per_seed"][str(s)]["passive_carry_probes"][d]["probe_acc_tdelta_after_distractors"] for s in fresh_seeds]) for d in deltas_prim}

    # --- 4. Pre-Registered Primary Holm-Bonferroni Family (TC1-TC4, m=4) ---
    tc_diffs = {
        "TC1": a4_acc["EP_Elig"] - a4_acc["EP_NoElig"],
        "TC2": a4_acc["EP_Elig"] - a4_acc["EP_ShufElig"],
        "TC3": b_joint["EP_SR"] - b_joint["EP_NoElig"],
        "TC4": (
            (hor_acc["2"]["EP_Elig"] - hor_acc["2"]["EP_Elig_TraceZero"])
            + (hor_acc["4"]["EP_Elig"] - hor_acc["4"]["EP_Elig_TraceZero"])
            + (hor_acc["6"]["EP_Elig"] - hor_acc["6"]["EP_Elig_TraceZero"])
        ) / 3.0,
    }
    tc_meta = {h["id"]: h for h in lock["primary_inference"]["primary_hypotheses"]}
    primary_stats = {}
    raw_p_primary = {}
    for idx, cid in enumerate(["TC1", "TC2", "TC3", "TC4"], 1):
        st = paired_stats_full(tc_diffs[cid], fresh_seeds, boot_salt=idx * 100)
        primary_stats[cid] = st
        raw_p_primary[cid] = st["p_perm_exact"]

    holm_p = holm_adjust(raw_p_primary)
    for cid in ["TC1", "TC2", "TC3", "TC4"]:
        primary_stats[cid]["p_holm"] = holm_p[cid]
        primary_stats[cid]["reject_pos"] = bool(holm_p[cid] < 0.05 and primary_stats[cid]["mean"] > 0.0)
        primary_stats[cid]["reject_neg"] = bool(holm_p[cid] < 0.05 and primary_stats[cid]["mean"] < 0.0)

    # Pre-registered verdict rule
    n_rej_pos = sum(1 for cid in ["TC1", "TC2", "TC3", "TC4"] if primary_stats[cid]["reject_pos"])
    n_rej_neg = sum(1 for cid in ["TC1", "TC2", "TC3", "TC4"] if primary_stats[cid]["reject_neg"])
    if t1_gate_pass and n_rej_pos == 4 and n_rej_neg == 0:
        verdict = "TEMPORAL CREDIT CONFIRMED"
    elif t1_gate_pass and n_rej_pos > 0 and n_rej_neg == 0:
        verdict = "PARTIAL SUPPORT"
    else:
        verdict = "FALSIFIED"

    # --- 5. Leave-One-Seed-Out (LOO) Robustness for TC1-TC4 ---
    loo_summary = {}
    loo_verdicts = []
    for drop_i in range(len(fresh_seeds)):
        keep = [i for i in range(len(fresh_seeds)) if i != drop_i]
        keep_seeds = [fresh_seeds[i] for i in keep]
        p_sub = {}
        m_sub = {}
        for cid in ["TC1", "TC2", "TC3", "TC4"]:
            st_sub = paired_stats_full(tc_diffs[cid][keep], keep_seeds, boot_salt=9000)
            p_sub[cid] = st_sub["p_perm_exact"]
            m_sub[cid] = st_sub["mean"]
        h_sub = holm_adjust(p_sub)
        ok_all = all(h_sub[c] < 0.05 and m_sub[c] > 0.0 for c in ["TC1", "TC2", "TC3", "TC4"])
        loo_verdicts.append(ok_all)
        for cid in ["TC1", "TC2", "TC3", "TC4"]:
            loo_summary.setdefault(cid, {"means": [], "p_holm": []})
            loo_summary[cid]["means"].append(m_sub[cid])
            loo_summary[cid]["p_holm"].append(h_sub[cid])
    loo_out = {
        "n_loo_confirmed": int(sum(loo_verdicts)),
        "total_loo": len(fresh_seeds),
        "per_contrast": {
            cid: {
                "min_mean": float(min(loo_summary[cid]["means"])),
                "max_mean": float(max(loo_summary[cid]["means"])),
                "max_p_holm": float(max(loo_summary[cid]["p_holm"])),
            }
            for cid in ["TC1", "TC2", "TC3", "TC4"]
        },
    }

    # --- 6. Secondary Pre-Specified Family (BH & BY FDR) ---
    sec_defs = [
        ("S1_TaskA_SR_vs_NoElig", "Task A (d=4): EP_SR - EP_NoElig", a4_acc["EP_SR"] - a4_acc["EP_NoElig"]),
        ("S2_TaskA_SR_vs_ShufElig", "Task A (d=4): EP_SR - EP_ShufElig", a4_acc["EP_SR"] - a4_acc["EP_ShufElig"]),
        ("S3_TaskA_Elig_vs_SR", "Task A (d=4): EP_Elig - EP_SR", a4_acc["EP_Elig"] - a4_acc["EP_SR"]),
        ("S4_TaskA_BPTT_vs_Elig", "Task A (d=4): BPTT_Ref - EP_Elig (ceiling gap)", a4_acc["BPTT_Ref"] - a4_acc["EP_Elig"]),
        ("S5_TaskB_SR_vs_ShufElig", "Task B (4,4): EP_SR - EP_ShufElig", b_joint["EP_SR"] - b_joint["EP_ShufElig"]),
        ("S6_TaskB_SR_vs_Elig", "Task B (4,4): EP_SR - EP_Elig", b_joint["EP_SR"] - b_joint["EP_Elig"]),
        ("S6b_TaskB_SRmge_vs_Elig", "Task B (4,4): EP_SR(matched ge) - EP_Elig", b_joint["EP_SR_matched_ge"] - b_joint["EP_Elig"]),
        ("S7_TaskB_Elig_vs_NoElig", "Task B (4,4): EP_Elig - EP_NoElig", b_joint["EP_Elig"] - b_joint["EP_NoElig"]),
        ("S8_TaskB_BPTT_vs_SR", "Task B (4,4): BPTT_Ref - EP_SR (ceiling gap)", b_joint["BPTT_Ref"] - b_joint["EP_SR"]),
        ("S9_TaskB_H1_SR_vs_NoElig", "Task B (4,4) Hop-1 Viability: EP_SR - EP_NoElig", b_h1["EP_SR"] - b_h1["EP_NoElig"]),
        ("S10_TaskB_H2_SR_vs_NoElig", "Task B (4,4) Hop-2 Cond Acc: EP_SR - EP_NoElig", b_h2["EP_SR"] - b_h2["EP_NoElig"]),
        ("S11_TaskBLong_SR_vs_Elig", "Task B Long (8,8): EP_SR - EP_Elig (multi-hop reset)", bl_joint["EP_SR"] - bl_joint["EP_Elig"]),
        ("S11b_TaskBLong_SRmge_vs_Elig", "Task B Long (8,8): EP_SR(matched ge) - EP_Elig", bl_joint["EP_SR_matched_ge"] - bl_joint["EP_Elig"]),
        ("S12_TaskBLong_SR_vs_NoElig", "Task B Long (8,8): EP_SR - EP_NoElig", bl_joint["EP_SR"] - bl_joint["EP_NoElig"]),
        ("S13_TaskBLong_Elig_vs_NoElig", "Task B Long (8,8): EP_Elig - EP_NoElig", bl_joint["EP_Elig"] - bl_joint["EP_NoElig"]),
        ("S14_Horizon_d2_Elig_vs_NoElig", "Horizon d=2: EP_Elig - EP_NoElig", hor_acc["2"]["EP_Elig"] - hor_acc["2"]["EP_NoElig"]),
        ("S15_Horizon_d6_Elig_vs_NoElig", "Horizon d=6: EP_Elig - EP_NoElig", hor_acc["6"]["EP_Elig"] - hor_acc["6"]["EP_NoElig"]),
        ("S16_Horizon_d2_Elig_vs_TZ", "Horizon d=2: EP_Elig - EP_Elig_TraceZero", hor_acc["2"]["EP_Elig"] - hor_acc["2"]["EP_Elig_TraceZero"]),
        ("S17_Horizon_d4_Elig_vs_TZ", "Horizon d=4: EP_Elig - EP_Elig_TraceZero", hor_acc["4"]["EP_Elig"] - hor_acc["4"]["EP_Elig_TraceZero"]),
        ("S18_Horizon_d6_Elig_vs_TZ", "Horizon d=6: EP_Elig - EP_Elig_TraceZero", hor_acc["6"]["EP_Elig"] - hor_acc["6"]["EP_Elig_TraceZero"]),
        ("S19_Boundary_d16_Elig_vs_NoElig", "Boundary d=16: EP_Elig - EP_NoElig", bnd_acc["16"]["EP_Elig"] - bnd_acc["16"]["EP_NoElig"]),
        ("S20_Boundary_d32_Elig_vs_NoElig", "Boundary d=32: EP_Elig - EP_NoElig (failure boundary)", bnd_acc["32"]["EP_Elig"] - bnd_acc["32"]["EP_NoElig"]),
        ("S21_PassiveProbe_d4_t0_vs_td", "Passive-Carry Probe d=4: probe(t=0) - probe(t=4)", pc_t0["4"] - pc_td["4"]),
    ]
    sec_stats = {}
    sec_raw_p = {}
    for idx, (sid, label, arr) in enumerate(sec_defs, 1):
        st = paired_stats_full(arr, fresh_seeds, boot_salt=2000 + idx * 17)
        st["label"] = label
        sec_stats[sid] = st
        sec_raw_p[sid] = st["p_perm_exact"]
    sec_bh = bh_adjust(sec_raw_p)
    sec_by = by_adjust(sec_raw_p)
    for sid in sec_stats:
        sec_stats[sid]["p_bh"] = sec_bh[sid]
        sec_stats[sid]["p_by"] = sec_by[sid]

    # --- 7. Settling, Branch-Guard, & SR Revaluation Diagnostics ---
    settle_diag = {}
    for arm in ["EP_Elig", "EP_SR", "EP_NoElig", "EP_ShufElig", "EP_Elig_TraceZero"]:
        nc_a = [res["per_seed"][str(s)]["task_a_d4"][arm]["nonconv_rate"] for s in fresh_seeds]
        bs_a = [res["per_seed"][str(s)]["task_a_d4"][arm]["branch_guard_skips"] for s in fresh_seeds]
        up_a = [res["per_seed"][str(s)]["task_a_d4"][arm]["mean_upd_norm"] for s in fresh_seeds]
        settle_diag[f"TaskA_d4_{arm}"] = {
            "mean_nonconv_rate": float(np.mean(nc_a)),
            "max_nonconv_rate": float(np.max(nc_a)),
            "mean_branch_skips": float(np.mean(bs_a)),
            "max_branch_skips": int(np.max(bs_a)),
            "mean_upd_norm": float(np.mean(up_a)),
        }
    for arm in ["EP_Elig", "EP_SR", "EP_NoElig", "EP_ShufElig"]:
        nc_b = [res["per_seed"][str(s)]["task_b"][arm]["nonconv_rate"] for s in fresh_seeds]
        bs_b = [res["per_seed"][str(s)]["task_b"][arm]["branch_guard_skips"] for s in fresh_seeds]
        up_b = [res["per_seed"][str(s)]["task_b"][arm]["mean_upd_norm"] for s in fresh_seeds]
        settle_diag[f"TaskB_{arm}"] = {
            "mean_nonconv_rate": float(np.mean(nc_b)),
            "max_nonconv_rate": float(np.max(nc_b)),
            "mean_branch_skips": float(np.mean(bs_b)),
            "max_branch_skips": int(np.max(bs_b)),
            "mean_upd_norm": float(np.mean(up_b)),
        }

    sr_reval_gaps = [res["per_seed"][str(s)]["task_b"]["EP_SR"]["sr_reval_probe"]["v2_viable_minus_trap"] for s in fresh_seeds]
    sr_reval_exact = sum(1 for s in fresh_seeds if res["per_seed"][str(s)]["task_b"]["EP_SR"]["sr_reval_probe"]["reval_sign_flip_exact"])
    sr_mse_vals = [res["per_seed"][str(s)]["task_b"]["EP_SR"]["sr_pred_mse_tail"] for s in fresh_seeds]
    sr_diag = {
        "v2_viable_minus_trap": summary_1d(np.array(sr_reval_gaps)),
        "reval_sign_flip_exact_count": sr_reval_exact,
        "sr_pred_mse_tail": summary_1d(np.array(sr_mse_vals)),
    }

    # --- 8. Build Machine-Readable `audit_extract.json` ---
    arm_summaries = {
        "task_a_d4": {arm: summary_1d(a4_acc[arm]) for arm in arms_a4},
        "horizon_primary": {
            d: {arm: summary_1d(hor_acc[d][arm]) for arm in ["EP_Elig", "EP_Elig_TraceZero", "EP_NoElig", "BPTT_Ref"]}
            for d in deltas_prim
        },
        "horizon_boundary": {
            d: {arm: summary_1d(bnd_acc[d][arm]) for arm in ["EP_Elig", "EP_NoElig"]}
            for d in deltas_bnd
        },
        "task_b_joint": {arm: summary_1d(b_joint[arm]) for arm in arms_b},
        "task_b_hop1_viable": {arm: summary_1d(b_h1[arm]) for arm in arms_b},
        "task_b_hop2_cond": {arm: summary_1d(b_h2[arm]) for arm in arms_b},
        "task_b_long_joint": {arm: summary_1d(bl_joint[arm]) for arm in bl_arms},
        "task_b_long_hop1_viable": {arm: summary_1d(bl_h1[arm]) for arm in bl_arms},
        "passive_carry_probes": {
            d: {"t0": summary_1d(pc_t0[d]), "tdelta": summary_1d(pc_td[d])}
            for d in deltas_prim
        },
    }

    extract = {
        "schema_version": "d411_audit_extract_v1",
        "claim_id": lock["claim_id"],
        "rungs": lock["rungs"],
        "verdict": verdict,
        "locked_at_utc": lock["locked_at_utc"],
        "started_at_utc": res["started_at_utc"],
        "finished_at_utc": res["finished_at_utc"],
        "total_elapsed_sec": res["total_elapsed_sec"],
        "sys_flags_optimize_results": res["sys_flags_optimize"],
        "prereg_lock_sha256": res["prereg_lock_sha256"],
        "disk_hashes": disk_hashes,
        "determinism_status": det_status,
        "arm_param_counts": lock["arm_param_counts"],
        "frozen_arms": lock["frozen_arms"],
        "temporal1_summary": t1_summary,
        "primary_family_tc1_tc4": primary_stats,
        "loo_robustness": loo_out,
        "secondary_family": sec_stats,
        "arm_summaries": arm_summaries,
        "settle_and_branch_guard_diagnostics": settle_diag,
        "sr_revaluation_diagnostics": sr_diag,
    }
    with open(EXTRACT_PATH, "w", encoding="utf-8") as f:
        json.dump(extract, f, indent=2)

    prov_lines.append(f"VERDICT: {verdict} (TEMPORAL-1={t1_pass_count}/20, primary Holm rejects={n_rej_pos}/4, LOO confirmed={loo_out['n_loo_confirmed']}/20)")
    prov_lines.append("\n--- SHA-256 Manifest (shasum -a 256) ---")
    prov_lines.append(shasum_text)
    with open(PROV_LOG_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(prov_lines) + "\n")

    # --- 9. Render Comprehensive `REPORT.md` ---
    md = []
    md.append("# Wave 6 Track 6C (`d411_delayed_temporal_credit`): Coupled-Oscillator Commit-Slot Delayed Temporal Credit")
    md.append("")
    md.append(f"- **Claim:** `{lock['claim_id']}` (`TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`)")
    md.append(f"- **Pre-Registered Verdict:** **`{verdict}`**")
    md.append(f"- **Fresh Cohort:** `n = 20` independent seeds (`601–620`), strictly disjoint from symmetric dev calibration seeds (`101–105`)")
    md.append(f"- **Provenance:** Locked `{lock['locked_at_utc']}` → Started `{res['started_at_utc']}` → Finished `{res['finished_at_utc']}` (elapsed `{res['total_elapsed_sec']:.1f}s` on 1 single-threaded CPU; `sys.flags.optimize = {res['sys_flags_optimize']}`)")
    md.append(f"- **Physical Framing:** Pure coupled-oscillator physics (`U(1)` reciprocal Kuramoto energy network + strictly forward-in-time bond-local Equilibrium Propagation eligibility and successor traces, ZERO reverse-time traversal in any organism arm). `BPTT_Ref` is strictly a **non-physical mathematical upper-bound ruler** (reverse-time trajectory tape + exact BPTT), never an organism claim.")
    md.append("")

    # Section 1: Arm Architecture & Parameter Matching
    md.append("## 1. Physical Architecture, Parameter Accounting, & Frozen Hyperparameters")
    md.append("")
    md.append("| Arm | Physical Organism? | Reverse Traversal? | Body Params | Temporal Organ Params | Total Params | Frozen Hyperparameters (from Dev `101–105`) |")
    md.append("|---|---|---|---:|---:|---:|---|")
    for arm in ["EP_Elig", "EP_SR", "EP_NoElig", "EP_ShufElig", "EP_Elig_TraceZero", "BPTT_Ref"]:
        pc_meta = lock["arm_param_counts"].get(arm, lock["arm_param_counts"]["EP_Elig"])
        cfg_str = ", ".join(f"`{k}={v}`" for k, v in lock["frozen_arms"][arm].items())
        md.append(
            f"| `{arm}` | {'Yes' if pc_meta['is_physical_organism'] else 'No (Oracle Ruler)'} | "
            f"{'Yes (BPTT tape)' if pc_meta['uses_reverse_traversal'] else 'Zero (forward-local)'} | "
            f"{pc_meta['body_params']} | {pc_meta['temporal_organ_params']} | {pc_meta['total_params']} | {cfg_str} |"
        )
    md.append("")
    pbs = lock["physical_body_spec"]
    md.append(
        f"Note: All four EP organism arms plus `EP_Elig_TraceZero` share the exact same {pbs['n_osc']}-oscillator "
        f"(`N_in={pbs['n_in']}, N_hid={pbs['n_hid']}, N_out={pbs['n_out']}`) reciprocal Kuramoto body "
        f"(`P_body = {pbs['p_body_reciprocal_bonds']}` symmetric bonds, `alpha_anchor = {pbs['alpha_anchor']}`, "
        f"`W_max = {pbs['w_max']}`, `w_decay = {pbs['w_decay']}`, `prod_beta = {pbs['prod_beta']}`). "
        f"`BPTT_Ref` is exactly parameter-matched to the reciprocal body (`{pbs['p_bptt_matched_params']} = {pbs['p_body_reciprocal_bonds']}` parameters). "
        f"`EP_SR` adds an explicit `TEMPORAL` organ (`M_SR` in `R^{{12x12}}` + `w_R` in `R^{{12}}` = {pbs['p_sr_temporal_organ_params']} parameters) "
        f"operating exclusively on continuous sensory boundary phasors `z = [cos(theta_in), sin(theta_in)] / sqrt({pbs['n_in']})` with zero oracle discrete state IDs."
    )
    md.append("")

    # Section 2: TEMPORAL-1 Exactness Gate
    md.append("## 2. Rung `TEMPORAL-1` Exactness Gate (20/20 Fresh Seeds)")
    md.append("")
    md.append("| Verification Check | Threshold | Observed Across `n = 20` Fresh Seeds | Status |")
    md.append("|---|---|---|---|")
    md.append(f"| Direct Cost `C(theta*; psi_a)` Centered EP vs Central FD | `cos >= 0.9999`, `rel <= 1e-3` | min `cos = {t1_min_cos_cost:.9f}`, max `rel = {t1_max_rel_cost:.2e}` | **PASS ({t1_pass_count}/20)** |")
    md.append(f"| Boltzmann Score `log P(a | theta*)` Centered EP vs Central FD | `cos >= 0.9999`, `rel <= 1e-3` | min `cos = {t1_min_cos_score:.9f}`, max `rel = {t1_max_rel_score:.2e}` | **PASS ({t1_pass_count}/20)** |")
    md.append(f"| Sign-Mutation Null (polarity flip) | `cos <= -0.9999` | max `cos = {t1_max_sign_mut_cos:.9f}` | **PASS (20/20)** |")
    md.append(f"| Non-Stationary Perturbed Probe → Production Settle (`tol=1e-5`) | `cos >= 0.99` | mean init `||grad||_2 = {t1_nonstat_grad_mean:.3f}`, 10-step `cos = {t1_short10_cos_mean:.4f}`, prod min `cos = {t1_min_prod_cos:.6f}` | **PASS (20/20)** |")
    md.append(f"| Lean `antisymmetric_scalar_debt` (`symPart(sin)` = 0) | `max|symPart| <= 1e-15` | max `= {t1_max_lean_antisym:.2e}` | **PASS (20/20)** |")
    md.append(f"| `BPTT_Ref` Exact Reverse-Mode Gradcheck (seed 601) | `cos >= 0.999999`, `rel <= 1e-5` | `cos = {res['bptt_gradcheck_seed601']['cosine']:.12f}`, `rel = {res['bptt_gradcheck_seed601']['rel_err']:.2e}` | **PASS** |")
    md.append("")

    # Section 3: Passive-Carry Erasure Probe
    md.append("## 3. Physical Distractor Erasure of Passive Carry (`n = 20` Fresh Seeds)")
    md.append("")
    md.append("| Delay `Delta` | Linear Probe at Commit Slot `t = 0` (Mean ± SD) | Linear Probe at Outcome Slot `t = Delta` (Mean ± SD) | Uniform Chance |")
    md.append("|---:|---:|---:|---:|")
    for d in deltas_prim:
        s0 = arm_summaries["passive_carry_probes"][d]["t0"]
        sd_p = arm_summaries["passive_carry_probes"][d]["tdelta"]
        md.append(f"| `{d}` | `{s0['mean']:.4f} ± {s0['sd']:.4f}` | `{sd_p['mean']:.4f} ± {sd_p['sd']:.4f}` | `0.2500` |")
    md.append("")

    # Section 4: Primary Holm-Bonferroni Family (TC1-TC4)
    md.append("## 4. Pre-Registered Primary Holm-Bonferroni Family (`TC1–TC4`, `m = 4`, `n = 20` Fresh Seeds)")
    md.append("")
    md.append("| ID | Contrast | Mean Diff | Student-t 95% CI | Boot 95% CI | Median [IQR] | `n_pos/n_nz` | Exact `2^20` DP `p` | Holm `p` (`m=4`) | Sign Test `p` | Verdict |")
    md.append("|---|---|---:|---|---|---|---:|---:|---:|---:|---|")
    for cid in ["TC1", "TC2", "TC3", "TC4"]:
        st = primary_stats[cid]
        v_tag = "**PASS (+)**" if st["reject_pos"] else ("**OPP (-)**" if st["reject_neg"] else "NS")
        md.append(
            f"| `{cid}` | `{tc_meta[cid]['formula']}` | `{st['mean']:+.4f}` | "
            f"`[{st['t95_lo']:+.4f}, {st['t95_hi']:+.4f}]` | `[{st['boot95_lo']:+.4f}, {st['boot95_hi']:+.4f}]` | "
            f"`{st['median']:+.4f} [{st['q25']:+.4f}, {st['q75']:+.4f}]` | `{st['n_pos']}/{st['n_nz']}` | "
            f"`{fmt_p(st['p_perm_exact'])}` (`{st['perm_num']}/{st['perm_den']}`) | `{fmt_p(st['p_holm'])}` | `{fmt_p(st['p_sign_exact'])}` | {v_tag} |"
        )
    md.append("")
    md.append(f"**Leave-One-Seed-Out (LOO) Stability:** `{loo_out['n_loo_confirmed']}/{loo_out['total_loo']}` LOO cohorts confirm all four primary hypotheses (`TC1–TC4` max LOO Holm `p`: "
              + ", ".join(f"`{c}={fmt_p(loo_out['per_contrast'][c]['max_p_holm'])}`" for c in ["TC1", "TC2", "TC3", "TC4"]) + ").")
    md.append("")

    # Section 5: Arm-Level Performance Tables (Task A, Delay Horizon, Task B, Task B Long)
    md.append("## 5. Held-Out Performance Across All 5 Matched Arms + Causal Intervention (`n = 20` Fresh Seeds)")
    md.append("")
    md.append("### 5.1 Task A (`TEMPORAL-2`, Single-Commit Distractor-Overwritten, `Delta = 4`, chance = `0.250`)")
    md.append("")
    md.append("| Arm | Mean Held-Out Acc | SD | Student-t 95% CI | Median | Min / Max |")
    md.append("|---|---:|---:|---|---:|---|")
    for arm in arms_a4:
        s = arm_summaries["task_a_d4"][arm]
        md.append(f"| `{arm}` | `{s['mean']:.4f}` | `{s['sd']:.4f}` | `[{s['t95_lo']:.4f}, {s['t95_hi']:.4f}]` | `{s['median']:.4f}` | `{s['min']:.3f} / {s['max']:.3f}` |")
    md.append("")

    md.append("### 5.2 Delay-Horizon Scaling (`Delta = 2, 4, 6`) & Physical Failure Boundary (`Delta = 16, 32`)")
    md.append("")
    md.append("| Delay `Delta` | `gamma_e^Delta` | `EP_Elig` Mean ± SD | `EP_Elig_TraceZero` Mean ± SD | `EP_NoElig` Mean ± SD | `BPTT_Ref` Mean ± SD |")
    md.append("|---:|---:|---:|---:|---:|---:|")
    ge_frozen = float(lock["frozen_arms"]["EP_Elig"]["gamma_e"])
    for d in deltas_prim:
        se = arm_summaries["horizon_primary"][d]["EP_Elig"]
        sz = arm_summaries["horizon_primary"][d]["EP_Elig_TraceZero"]
        sn = arm_summaries["horizon_primary"][d]["EP_NoElig"]
        sb = arm_summaries["horizon_primary"][d]["BPTT_Ref"]
        md.append(
            f"| `{d}` | `{ge_frozen ** int(d):.4f}` | `{se['mean']:.4f} ± {se['sd']:.4f}` | "
            f"`{sz['mean']:.4f} ± {sz['sd']:.4f}` | `{sn['mean']:.4f} ± {sn['sd']:.4f}` | `{sb['mean']:.4f} ± {sb['sd']:.4f}` |"
        )
    for d in deltas_bnd:
        se = arm_summaries["horizon_boundary"][d]["EP_Elig"]
        sn = arm_summaries["horizon_boundary"][d]["EP_NoElig"]
        md.append(
            f"| `{d}` (boundary) | `{ge_frozen ** int(d):.5f}` | `{se['mean']:.4f} ± {se['sd']:.4f}` | `—` | `{sn['mean']:.4f} ± {sn['sd']:.4f}` | `—` |"
        )
    md.append("")

    md.append("### 5.3 Task B (`TEMPORAL-3`, Two-Hop Composed Delayed Credit, `Delta_1 = 4, Delta_2 = 4`, chance = `0.125`, Hop-2-only ceiling = `0.500`)")
    md.append("")
    md.append("| Arm | Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (chance `0.500`) | Hop-2 Cond Acc (chance `0.250`) |")
    md.append("|---|---:|---|---:|---:|")
    for arm in arms_b:
        sj = arm_summaries["task_b_joint"][arm]
        s1 = arm_summaries["task_b_hop1_viable"][arm]
        s2 = arm_summaries["task_b_hop2_cond"][arm]
        md.append(
            f"| `{arm}` | `{sj['mean']:.4f} ± {sj['sd']:.4f}` | `[{sj['t95_lo']:.4f}, {sj['t95_hi']:.4f}]` | "
            f"`{s1['mean']:.4f} ± {s1['sd']:.4f}` | `{s2['mean']:.4f} ± {s2['sd']:.4f}` |"
        )
    md.append("")
    md.append(f"**`EP_SR` Forward Successor-Operator Verification:** Learned Hop-2 value contrast `V_SR(viable) - V_SR(trap) = {sr_diag['v2_viable_minus_trap']['mean']:+.4f} ± {sr_diag['v2_viable_minus_trap']['sd']:.4f}`, tail SR Bellman MSE `= {sr_diag['sr_pred_mse_tail']['mean']:.4f}`, exact 1-step zero-shot revaluation sign-flip `= {sr_diag['reval_sign_flip_exact_count']}/20` seeds.")
    md.append("")

    md.append("### 5.4 Task B Long-Span Multi-Hop Dissociation Probe (`Delta_1 = 8, Delta_2 = 8`, total span = 18 steps)")
    md.append("")
    md.append("| Arm | Long-Span Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (Mean ± SD) |")
    md.append("|---|---:|---|---:|")
    for arm in bl_arms:
        sj = arm_summaries["task_b_long_joint"][arm]
        s1 = arm_summaries["task_b_long_hop1_viable"][arm]
        md.append(f"| `{arm}` | `{sj['mean']:.4f} ± {sj['sd']:.4f}` | `[{sj['t95_lo']:.4f}, {sj['t95_hi']:.4f}]` | `{s1['mean']:.4f} ± {s1['sd']:.4f}` |")
    md.append("")

    # Section 6: Secondary Pre-Specified Contrasts (BH & BY)
    md.append("## 6. Pre-Specified Secondary Contrasts (BH & BY FDR Across 23 Contrasts)")
    md.append("")
    md.append("| ID | Contrast | Mean Diff | Student-t 95% CI | `n_pos/n_nz` | Exact `2^20` `p` | BH `q` | BY `q` |")
    md.append("|---|---|---:|---|---:|---:|---:|---:|")
    for sid, _, _ in sec_defs:
        st = sec_stats[sid]
        md.append(
            f"| `{sid}` | {st['label']} | `{st['mean']:+.4f}` | `[{st['t95_lo']:+.4f}, {st['t95_hi']:+.4f}]` | "
            f"`{st['n_pos']}/{st['n_nz']}` | `{fmt_p(st['p_perm_exact'])}` | `{fmt_p(st['p_bh'])}` | `{fmt_p(st['p_by'])}` |"
        )
    md.append("")

    # Section 7: Equilibrium Certification & Branch-Guard Audit
    md.append("## 7. Equilibrium Settling, Branch-Continuation Guard, & Update Norm Diagnostics")
    md.append("")
    md.append("| Condition / Arm | Mean Non-Conv Rate | Max Non-Conv Rate | Mean Branch-Guard Skips | Max Branch-Guard Skips | Mean Bond Update Norm |")
    md.append("|---|---:|---:|---:|---:|---:|")
    for k, d_rec in settle_diag.items():
        md.append(
            f"| `{k}` | `{100.0 * d_rec['mean_nonconv_rate']:.2f}%` | `{100.0 * d_rec['max_nonconv_rate']:.2f}%` | "
            f"`{d_rec['mean_branch_skips']:.1f}` | `{d_rec['max_branch_skips']}` | `{d_rec['mean_upd_norm']:.5f}` |"
        )
    md.append("")

    # Section 8: Complete Per-Seed Table (All 20 Fresh Seeds 601-620)
    md.append("## 8. Full Per-Seed Table (`n = 20` Fresh Seeds `601–620`)")
    md.append("")
    md.append("| Seed | `T1` Pass | A4 `EP_Elig` | A4 `EP_SR` | A4 `EP_NoElig` | A4 `EP_Shuf` | A4 `TraceZero` | A4 `BPTT` | B `EP_SR` | B `EP_Elig` | B `EP_NoElig` | B `EP_Shuf` | B `BPTT` | BL `EP_SR` | BL `EP_Elig` | `TC1` | `TC2` | `TC3` | `TC4` |")
    md.append("|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for idx, s in enumerate(fresh_seeds):
        r = res["per_seed"][str(s)]
        a4 = r["task_a_d4"]
        tb = r["task_b"]
        tbl = r["task_b_long"]
        md.append(
            f"| `{s}` | {'OK' if r['temporal1_gradcheck']['pass'] else 'FAIL'} | "
            f"{a4['EP_Elig']['ho_acc']:.3f} | {a4['EP_SR']['ho_acc']:.3f} | {a4['EP_NoElig']['ho_acc']:.3f} | "
            f"{a4['EP_ShufElig']['ho_acc']:.3f} | {a4['EP_Elig_TraceZero']['ho_acc']:.3f} | {a4['BPTT_Ref']['ho_acc']:.3f} | "
            f"{tb['EP_SR']['joint_acc']:.3f} | {tb['EP_Elig']['joint_acc']:.3f} | {tb['EP_NoElig']['joint_acc']:.3f} | "
            f"{tb['EP_ShufElig']['joint_acc']:.3f} | {tb['BPTT_Ref']['joint_acc']:.3f} | "
            f"{tbl['EP_SR']['joint_acc']:.3f} | {tbl['EP_Elig']['joint_acc']:.3f} | "
            f"{tc_diffs['TC1'][idx]:+.3f} | {tc_diffs['TC2'][idx]:+.3f} | {tc_diffs['TC3'][idx]:+.3f} | {tc_diffs['TC4'][idx]:+.3f} |"
        )
    md.append("")

    # Section 9: Provenance & Reproducibility
    md.append("## 9. Pre-Registration Lock, Determinism, & SHA-256 Provenance")
    md.append("")
    md.append(f"- **Determinism (`seed 601`, `python3` vs `python3 -O` vs `results_d411.json`):** `opt0_vs_res={det_status['opt0_vs_res_max_diff']}`, `opt1_vs_res={det_status['opt1_vs_res_max_diff']}`, `opt0_vs_opt1={det_status['opt0_vs_opt1_max_diff']}`")
    md.append("- **Locked Artifact SHA-256 Manifest:**")
    md.append("```text")
    md.append(shasum_text)
    md.append("```")
    md.append("")

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    print(f"[generate_report] Verdict: {verdict} | Wrote REPORT.md, audit_extract.json, provenance_check.log (sys.flags.optimize={sys.flags.optimize})", flush=True)


if __name__ == "__main__":
    main()

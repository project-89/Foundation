"""
Deterministic Report Generator, Automated Provenance/Reconciliation Verifier,
and Markdown Table Linter for Living Mind Physics Experiment 1 (`nonabelian_rank_control/`).

Implements ALL 12 Opus 5.5 audit repairs (T1-T12) without modifying ANY locked file
(`group_tasks.py`, `ep_rank_control.py`, `dev_sweep.py`, `run_rank_control.py`,
`dev_sweep.json`, `PREREG_LOCK.json`, or `results.json`).

Note on post-hoc scope:
  This script, the BH-FDR adjustment across the substantive secondary family (m=28),
  the primary sensitivity suite, the z-partner exclusion table, the width-matched
  exploratory contrast (SU2_ch4 vs SO4_ch4), and the 8-pair element-accuracy crossover
  are post-hoc reporting/diagnostic analyses built strictly from the locked `results.json`
  and `dev_sweep.json` on disk (they are NOT locked in `PREREG_LOCK.json`).

Scope of automated reconciliation (same codebase/libraries — reconciliation, not independent verification):
  - Deletes any stale `provenance_check.log` at start so a failed run never leaves a stale PASS log.
  - Verifies external `shasum -a 256` against Python hashlib and against `PREREG_LOCK.json`
    for ALL 5 locked files, plus logs SHA-256 for `PREREG_LOCK.json`, `results.json`,
    and `generate_report.py`.
  - Reconciles R1-R4 from `raw_runs` -> `summary` -> `seed_diffs` -> mean, SD, median, IQR,
    t95-CI, exact paired Wilcoxon W & p, exact tie-corrected permutation p (with `round(12)`
    rational tie-rounding), and Holm-Bonferroni adjusted p-values (`< 1e-12`).
  - Cross-checks exact 64-bit split masks (`mask_uint64`) bit-for-bit against `raw_runs`,
    asserts 12-pair transpose-pair masks (`unique_masks==2`, `per_seed_unique_set==[2]`),
    asserts 100% Latin coset determination on 12-pair Q8 & D4, and computes Latin/memorizer baselines.
  - Writes `REPORT.md` via temp file + atomic rename, re-reads it from disk, runs a strict
    markdown table column-count linter across EVERY table, reconciles the subsets listed in
    `provenance_check.log` against disk artifacts, and only then writes `provenance_check.log`.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_rank_control"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

sys.path.insert(0, OUT_ROOT)

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

from group_tasks import (  # noqa: E402
    decode_mask_uint64,
    make_d4_table,
    make_q8_table,
    make_stratified_nonabelian_splits,
    quotient_coset_id,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_PATH = os.path.join(OUT_ROOT, "dev_sweep.json")
RES_PATH = os.path.join(OUT_ROOT, "results.json")
REPORT_PATH = os.path.join(OUT_ROOT, "REPORT.md")
PROV_LOG_PATH = os.path.join(OUT_ROOT, "provenance_check.log")

PRIMARY_KEYS = [
    ("R1", "R1_rank4_Q8_12p_comm_SO4_ch2_vs_SU2_ch4", "Rank-4 Transport Contrast: `comm(SO4_ch2) - comm(SU2_ch4)` (12-pair Q8)"),
    ("R2", "R2_rank8_Q8_12p_comm_SO4_ch4_vs_SU2_ch8", "Rank-8 Transport Contrast: `comm(SO4_ch4) - comm(SU2_ch8)` (12-pair Q8)"),
    ("R3", "R3_rank4_8p_sgc_crossover_SU2_ch4_vs_SO4_ch2", "Rank-4 Crossover: `[(SU2_ch4 - SO4_ch2)_Q8] - [(SU2_ch4 - SO4_ch2)_D4]` (8-pair sign-given-coset)"),
    ("R4", "R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4", "Capacity Scaling in SU(2) (all internal dims x2): `comm(SU2_ch8) - comm(SU2_ch4)` (12-pair Q8)*"),
]

# Readable display names renaming "pure_rank" / "rank_*" within-family keys to capacity scaling (T2, N11)
SECONDARY_LABELS = {
    "rank_SO4_Q8_12p_comm_ch4_vs_ch2": "Capacity scaling (all internal dims x2) in SO(4): Q8 12p comm `ch4 - ch2`",
    "rank_U1_Q8_12p_comm_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in U(1): Q8 12p comm `ch8 - ch4`",
    "rank_SU2_Q8_12p_ho_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in SU(2): Q8 12p elem acc `ch8 - ch4`",
    "rank_SO4_Q8_12p_ho_ch4_vs_ch2": "Capacity scaling (all internal dims x2) in SO(4): Q8 12p elem acc `ch4 - ch2`",
    "rank_U1_Q8_12p_ho_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in U(1): Q8 12p elem acc `ch8 - ch4`",
    "rank_SU2_Q8_12p_coset_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in SU(2): Q8 12p coset acc `ch8 - ch4`",
    "rank_U1_Q8_12p_coset_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in U(1): Q8 12p coset acc `ch8 - ch4`",
    "rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4": "Rank-8 8p sign-given-coset crossover: `SU2_ch8 vs SO4_ch4` (Q8 vs D4)",
    "R3_arm_Q8_8p_sgc_SU2_ch4_vs_SO4_ch2": "R3 arm Q8 8p sign-given-coset: `SU2_ch4 - SO4_ch2`",
    "R3_arm_D4_8p_sgc_SU2_ch4_vs_SO4_ch2": "R3 arm D4 8p sign-given-coset: `SU2_ch4 - SO4_ch2`",
    "rank8_arm_Q8_8p_sgc_SU2_ch8_vs_SO4_ch4": "Rank-8 arm Q8 8p sign-given-coset: `SU2_ch8 - SO4_ch4`",
    "rank8_arm_D4_8p_sgc_SU2_ch8_vs_SO4_ch4": "Rank-8 arm D4 8p sign-given-coset: `SU2_ch8 - SO4_ch4`",
    "rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2": "Rank-4 overall element-acc crossover: `SU2_ch4 vs SO4_ch2` (Q8 vs D4)",
    "rank8_overall_ho_crossover_SU2_ch8_vs_SO4_ch4": "Rank-8 overall element-acc crossover: `SU2_ch8 vs SO4_ch4` (Q8 vs D4)",
    "rank4_Q8_12p_ho_SU2_ch4_vs_SO4_ch2": "Rank-4 Q8 12p element accuracy: `SU2_ch4 - SO4_ch2`",
    "rank8_Q8_12p_ho_SU2_ch8_vs_SO4_ch4": "Rank-8 Q8 12p element accuracy: `SU2_ch8 - SO4_ch4`",
    "rank4_Q8_12p_comm_U1_ch4_vs_SU2_ch4": "Rank-4 Q8 12p comm: `U1_ch4 - SU2_ch4`",
    "rank8_Q8_12p_comm_U1_ch8_vs_SU2_ch8": "Rank-8 Q8 12p comm: `U1_ch8 - SU2_ch8`",
    "antipodality_bcos_rank4_SO4_ch2_vs_SU2_ch4": "Readout-coupled `b_cos` Q8 12p: `SO4_ch2 - SU2_ch4`",
    "antipodality_bcos_rank8_SO4_ch4_vs_SU2_ch8": "Readout-coupled `b_cos` Q8 12p: `SO4_ch4 - SU2_ch8`",
    "antipodality_bcos_pure_rank_SU2_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in SU(2): Q8 12p `b_cos` `ch8 - ch4`",
    "antipodality_bcos_pure_rank_U1_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in U(1): Q8 12p `b_cos` `ch8 - ch4`",
    "Abelian_rank4_SO4_ch2_vs_SU2_ch4": "Abelian Z4xZ2 Rank-4: `SO4_ch2 - SU2_ch4`",
    "Abelian_rank8_SO4_ch4_vs_SU2_ch8": "Abelian Z4xZ2 Rank-8: `SO4_ch4 - SU2_ch8`",
    "Abelian_pure_rank_SU2_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in SU(2): Z4xZ2 `ch8 - ch4`",
    "Abelian_pure_rank_U1_ch8_vs_ch4": "Capacity scaling (all internal dims x2) in U(1): Z4xZ2 `ch8 - ch4`",
    "Abelian_rank4_U1_ch4_vs_SU2_ch4": "Abelian Z4xZ2 Rank-4: `U1_ch4 - SU2_ch4`",
    "Abelian_rank8_U1_ch8_vs_SU2_ch8": "Abelian Z4xZ2 Rank-8: `U1_ch8 - SU2_ch8`",
}


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_shasum_table(files: list[str]) -> tuple[dict[str, str], str]:
    cmd = ["shasum", "-a", "256"] + [os.path.join(OUT_ROOT, fn) for fn in files]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    parsed: dict[str, str] = {}
    for line in proc.stdout.strip().splitlines():
        digest, path = line.split(None, 1)
        fn = os.path.basename(path.strip())
        assert digest == sha256_file(path.strip()), f"shasum mismatch on {fn}"
        parsed[fn] = digest
    assert set(parsed.keys()) == set(files)
    return parsed, proc.stdout.strip()


def exact_tie_corrected_perm_p(diffs: np.ndarray, round_decimals: int = 12) -> tuple[int, int, float]:
    """
    Exact 2-sided permutation p-value on the tied signed-rank vector (all 2^n_nz sign flips).
    Applies `np.round(..., round_decimals)` before `rankdata` so rational rate steps (e.g. 1/24)
    are not split by IEEE-754 float noise (Opus T11).
    """
    d = np.asarray(diffs, dtype=np.float64)
    d = d[~np.isnan(d)]
    if round_decimals is not None:
        d = np.round(d, round_decimals)
    nz = d[d != 0]
    n = len(nz)
    if n == 0:
        return 1, 1, 1.0
    ranks = stats.rankdata(np.abs(nz))
    obs_w = min(float(np.sum(ranks[nz > 0])), float(np.sum(ranks[nz < 0])))
    tot = 1 << n
    masks = ((np.arange(tot)[:, None] >> np.arange(n)) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_tot = float(np.sum(ranks))
    w_min = np.minimum(w_pos, w_tot - w_pos)
    cnt = int(np.sum(w_min <= obs_w + 1e-12))
    return cnt, tot, cnt / float(tot)


def paired_contrast_posthoc(diffs: np.ndarray) -> dict:
    """Compute exact paired statistics for post-hoc exploratory contrasts (T9, T10)."""
    d = np.asarray(diffs, dtype=np.float64)
    d = d[~np.isnan(d)]
    n = len(d)
    mean = float(np.mean(d))
    sd = float(np.std(d, ddof=1)) if n > 1 else 0.0
    half = float(stats.t.ppf(0.975, df=n - 1)) * sd / np.sqrt(n) if n > 1 else 0.0
    n_pos = int(np.sum(d > 0))
    n_neg = int(np.sum(d < 0))
    n_zero = int(np.sum(d == 0))
    nz = d[d != 0]
    if len(nz) == 0:
        w_stat, p_w = 0.0, 1.0
    else:
        wr = stats.wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="exact")
        w_stat, p_w = float(wr.statistic), float(wr.pvalue)
    pnum, pden, p_perm = exact_tie_corrected_perm_p(d, round_decimals=12)
    return {
        "n_seeds": n,
        "mean_diff": mean,
        "sd_diff": sd,
        "t95_ci": [mean - half, mean + half],
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_zero": n_zero,
        "wilcoxon_W": w_stat,
        "wilcoxon_p_two_sided": p_w,
        "tie_perm_num": pnum,
        "tie_perm_den": pden,
        "tie_perm_p_two_sided": p_perm,
        "seed_diffs": [float(v) for v in d],
    }


def reconcile_primary_from_raw(R: dict) -> tuple[list[str], dict[str, np.ndarray]]:
    """
    Reconcile R1-R4 from `raw_runs` -> `summary` -> `seed_diffs` -> mean, SD, median, IQR,
    Student-t 95% CI, exact paired Wilcoxon W & p, exact tie-corrected permutation p (with
    round(12) tie-rounding), and Holm-Bonferroni adjusted p-values (`< 1e-12`).
    (Same codebase/libraries: reconciliation, not independent verification — Opus T11.)
    """
    seeds = R["prereg_lock"]["fresh_seeds"]
    arms = R["prereg_lock"]["arms"]

    def raw_seed_comm12(arm: str) -> np.ndarray:
        runs = [r for r in R["raw_runs"]["Q8"][arm] if r["split_type"] == "12-pair"]
        arr = np.array([float(np.mean([r["rev_nc_comm_pred_rate"] for r in runs if r["seed"] == s])) for s in seeds], dtype=np.float64)
        stored_vec = np.array(R["summary"]["Q8"]["12-pair"][arm]["rev_nc_comm_pred_rate"]["seed_values"], dtype=np.float64)
        assert np.allclose(arr, stored_vec, atol=1e-12), f"raw vs summary comm12 mismatch on {arm}"
        return arr

    def raw_seed_sgc8(grp: str, arm: str) -> np.ndarray:
        runs = [r for r in R["raw_runs"][grp][arm] if r["split_type"] == "8-pair"]
        vals = []
        for s in seeds:
            sr = [r for r in runs if r["seed"] == s]
            ec = sum(int(r["ho_correct"]) for r in sr)
            cc = sum(int(r["ho_coset_correct"]) for r in sr)
            vals.append((ec / float(cc)) if cc > 0 else float("nan"))
        arr = np.array(vals, dtype=np.float64)
        valid = arr[~np.isnan(arr)]
        stored_vec = np.array(R["summary"][grp]["8-pair"][arm]["ho_sign_given_coset"]["seed_values"], dtype=np.float64)
        assert np.allclose(valid, stored_vec, atol=1e-12), f"raw vs summary sgc8 mismatch on {grp}/{arm}"
        return arr

    comm12 = {a: raw_seed_comm12(a) for a in arms}
    q8_sgc8 = {a: raw_seed_sgc8("Q8", a) for a in arms}
    d4_sgc8 = {a: raw_seed_sgc8("D4", a) for a in arms}

    # Verify floor/ceiling structural identities explicitly (T5)
    assert np.all(comm12["SU2_ch4__R_lin"] == 0.0), "Expected SU2_ch4 comm12 == 0 on all 15 seeds"
    assert np.all(comm12["SO4_ch4__R_lin"] == 1.0), "Expected SO4_ch4 comm12 == 1 on all 15 seeds"

    rebuilt_diffs = {
        "R1_rank4_Q8_12p_comm_SO4_ch2_vs_SU2_ch4": comm12["SO4_ch2__R_lin"] - comm12["SU2_ch4__R_lin"],
        "R2_rank8_Q8_12p_comm_SO4_ch4_vs_SU2_ch8": comm12["SO4_ch4__R_lin"] - comm12["SU2_ch8__R_lin"],
        "R3_rank4_8p_sgc_crossover_SU2_ch4_vs_SO4_ch2": (
            (q8_sgc8["SU2_ch4__R_lin"] - q8_sgc8["SO4_ch2__R_lin"])
            - (d4_sgc8["SU2_ch4__R_lin"] - d4_sgc8["SO4_ch2__R_lin"])
        ),
        "R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4": comm12["SU2_ch8__R_lin"] - comm12["SU2_ch4__R_lin"],
    }

    assert np.allclose(
        rebuilt_diffs["R2_rank8_Q8_12p_comm_SO4_ch4_vs_SU2_ch8"],
        1.0 - rebuilt_diffs["R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4"],
        atol=1e-12,
    ), "Expected exact R2 == 1 - R4 seed-by-seed"

    p_wilcox = {}
    p_perm = {}
    for k, d_raw in rebuilt_diffs.items():
        d = d_raw[~np.isnan(d_raw)]
        stored = R["primary_tests_holm4"][k]
        assert np.allclose(d, np.array(stored["seed_diffs"]), atol=1e-12), f"seed_diffs mismatch on {k}"
        n = len(d)
        mean = float(np.mean(d))
        sd = float(np.std(d, ddof=1)) if n > 1 else 0.0
        med = float(np.median(d))
        q25, q75 = [float(x) for x in np.percentile(d, [25.0, 75.0])]
        half = float(stats.t.ppf(0.975, df=n - 1)) * sd / np.sqrt(n) if n > 1 else 0.0
        t_ci = [mean - half, mean + half]
        nz = d[d != 0]
        if len(nz) == 0:
            w_stat, p_val = 0.0, 1.0
        else:
            w_res = stats.wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="exact")
            w_stat, p_val = float(w_res.statistic), float(w_res.pvalue)
        pnum, pden, pp = exact_tie_corrected_perm_p(d, round_decimals=12)

        assert abs(mean - stored["mean_diff"]) < 1e-12
        assert abs(sd - stored["sd_diff"]) < 1e-12
        assert abs(med - stored["median_diff"]) < 1e-12
        assert abs(q25 - stored["iqr_diff"][0]) < 1e-12 and abs(q75 - stored["iqr_diff"][1]) < 1e-12
        assert abs(t_ci[0] - stored["t95_ci"][0]) < 1e-12 and abs(t_ci[1] - stored["t95_ci"][1]) < 1e-12
        assert int(np.sum(d > 0)) == stored["n_pos"]
        assert int(np.sum(d < 0)) == stored["n_neg"]
        assert int(np.sum(d == 0)) == stored["n_zero"]
        assert abs(w_stat - stored["wilcoxon_W"]) < 1e-12
        assert abs(p_val - stored["wilcoxon_p_two_sided"]) < 1e-12
        assert pnum == stored["tie_perm_num"] and pden == stored["tie_perm_den"]
        assert abs(pp - stored["tie_perm_p_two_sided"]) < 1e-12
        p_wilcox[k] = p_val
        p_perm[k] = pp

    for pmap, prefix in ((p_wilcox, "holm_wilcoxon"), (p_perm, "holm_tie_perm")):
        order = sorted(pmap.keys(), key=lambda k: pmap[k])
        m = len(order)
        rmax = 0.0
        for rank, k in enumerate(order):
            adj = min(1.0, pmap[k] * (m - rank))
            rmax = max(rmax, adj)
            stored = R["primary_tests_holm4"][k]
            assert abs(rmax - stored[f"{prefix}_p_two_sided"]) < 1e-12
            assert bool(rmax < 0.05) == stored[f"{prefix}_reject_005"]

    return [
        "PASS [primary_reconciliation]: R1-R4 reconciled from raw_runs -> summary -> seed_diffs -> mean, SD, median, IQR, t95-CI, exact Wilcoxon W/p, round(12) tie-corrected perm p, both Holm step-downs, and R2==1-R4 identity (< 1e-12)"
    ], rebuilt_diffs


def primary_sensitivity_suite(raw_diffs_by_seed: np.ndarray, fresh_seeds: list[int]) -> dict:
    """
    [POST-HOC] Complete sensitivity suite for a primary paired contrast.
    Filters `(seed, diff)` pairs together so NaN drops never mislabel LOO seeds (Opus T11).
    """
    arr = np.asarray(raw_diffs_by_seed, dtype=np.float64)
    assert len(arr) == len(fresh_seeds), "raw_diffs_by_seed length must match fresh_seeds"
    pairs = [(int(s), float(v)) for s, v in zip(fresh_seeds, arr) if not np.isnan(v)]
    used_seeds = [s for s, _ in pairs]
    d = np.array([v for _, v in pairs], dtype=np.float64)
    d_rnd = np.round(d, 12)
    nz = d_rnd[d_rnd != 0]
    n_pos = int(np.sum(nz > 0))
    n_nz = int(len(nz))
    sign_p = float(stats.binomtest(n_pos, n_nz, 0.5, alternative="two-sided").pvalue) if n_nz > 0 else 1.0
    cnt, tot, tie_perm_p = exact_tie_corrected_perm_p(d, round_decimals=12)
    pratt_p = float(stats.wilcoxon(d_rnd, zero_method="pratt", alternative="two-sided").pvalue) if n_nz > 0 else 1.0
    t_p = float(stats.ttest_1samp(d, 0.0).pvalue) if np.std(d) > 0 else (1.0 if np.mean(d) == 0 else 0.0)

    loo = {}
    for i, s in enumerate(used_seeds):
        sub = np.delete(d, i)
        _, _, p_loo_perm = exact_tie_corrected_perm_p(sub, round_decimals=12)
        if np.any(np.round(sub, 12) != 0):
            p_loo_w = float(stats.wilcoxon(sub, zero_method="wilcox", alternative="two-sided", method="exact").pvalue)
        else:
            p_loo_w = 1.0
        loo[s] = {"dropped_diff": float(d[i]), "exact_wilcoxon_p": p_loo_w, "tie_perm_p": p_loo_perm}

    worst_p = max(v["tie_perm_p"] for v in loo.values())
    tied_worst = [s for s in used_seeds if abs(loo[s]["tie_perm_p"] - worst_p) < 1e-12]
    return {
        "n_valid_seeds": len(used_seeds),
        "sign_test_p": sign_p,
        "tie_perm_num": cnt,
        "tie_perm_den": tot,
        "tie_perm_p": tie_perm_p,
        "pratt_p": pratt_p,
        "paired_t_p": t_p,
        "loo_worst_p": worst_p,
        "loo_worst_seeds": tied_worst,
    }


def benjamini_hochberg_fdr(pvals: dict[str, float]) -> dict[str, float]:
    keys = list(pvals.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: pvals[k])
    q_raw = [pvals[k] * m / float(idx + 1) for idx, k in enumerate(order)]
    q_adj = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        running_min = min(running_min, q_raw[idx])
        q_adj[idx] = min(1.0, running_min)
    return {order[idx]: float(q_adj[idx]) for idx in range(m)}


def latin_square_baselines(R: dict, table: np.ndarray, group_name: str, seeds: list[int]) -> dict:
    """
    Exact deterministic baselines on the actual fresh splits, verifying bit-for-bit exact
    64-bit split masks (`mask_uint64`) against ALL 6 arms in `raw_runs`.
    """
    arms = R["prereg_lock"]["arms"]
    meta_by_arm = {
        a: {(int(r["seed"]), int(r["split_idx"])): r for r in R["raw_runs"][group_name][a]}
        for a in arms
    }

    out = {}
    for st in ("8-pair", "12-pair"):
        forced_accs, latin_exp_accs = [], []
        seen_masks: dict[bytes, np.ndarray] = {}
        per_seed_unique = []
        n_splits = 0
        coset_100_all = True
        for s in seeds:
            seed_masks = set()
            for sp in make_stratified_nonabelian_splits(table, group_name, s, 2, 2):
                for a in arms:
                    rec = meta_by_arm[a][(int(s), int(sp["split_idx"]))]
                    assert int(rec["mask_uint64"]) == int(sp["mask_uint64"])
                    assert np.array_equal(decode_mask_uint64(rec["mask_uint64"]), sp["mask"])
                    assert rec["split_type"] == sp["split_type"]
                    assert int(rec["rev_nc_total"]) == int(sp["n_rev_noncomm"])
                    assert int(rec["center_x_center_held"]) == int(sp["center_x_center_held"])
                    assert int(rec["ho_total"]) == int(len(sp["heldout_pairs"]))
                    assert int(rec["train_total"]) == int(len(sp["train_pairs"]))

                if sp["split_type"] != st:
                    continue
                n_splits += 1
                mask = sp["mask"]
                b = mask.tobytes()
                if b not in seen_masks:
                    seen_masks[b] = mask.copy()
                seed_masks.add(b)
                known = table.copy()
                known[mask] = -1
                changed = True
                while changed:
                    changed = False
                    for r in range(8):
                        for c in range(8):
                            if known[r, c] == -1:
                                used = set(known[r, known[r] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                                cand = [v for v in range(8) if v not in used]
                                if len(cand) == 1:
                                    known[r, c] = cand[0]
                                    changed = True
                held_coords = np.argwhere(mask)
                n_held = float(len(held_coords))
                f_c, e_c = 0.0, 0.0
                for r, c in held_coords:
                    tr_row_vals = set(table[r, ~mask[r]].tolist())
                    tr_col_vals = set(table[~mask[:, c], c].tolist())
                    assert int(table[r, c]) not in tr_row_vals and int(table[r, c]) not in tr_col_vals
                    if known[r, c] != -1:
                        assert known[r, c] == table[r, c]
                        f_c += 1.0
                        e_c += 1.0
                    else:
                        used = set(known[r, known[r] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                        cand = [v for v in range(8) if v not in used]
                        assert int(table[r, c]) in cand
                        if st == "12-pair":
                            cosets = set(quotient_coset_id(group_name, np.array(cand, dtype=np.int64)).tolist())
                            if len(cosets) != 1:
                                coset_100_all = False
                        e_c += 1.0 / float(len(cand))
                forced_accs.append(f_c / n_held)
                latin_exp_accs.append(e_c / n_held)
            per_seed_unique.append(len(seed_masks))
        are_transposes = False
        if st == "12-pair":
            assert coset_100_all, f"Latin constraints did not fix 100% of cosets on {group_name} 12-pair!"
            assert len(seen_masks) == 2, f"Expected 2 unique 12-pair masks on {group_name}, got {len(seen_masks)}"
            assert sorted(set(per_seed_unique)) == [2], f"Expected per_seed_unique==[2] on {group_name}, got {sorted(set(per_seed_unique))}"
            m_pair = list(seen_masks.values())
            are_transposes = bool(np.array_equal(m_pair[0], m_pair[1].T))
            assert are_transposes, f"The two 12-pair masks on {group_name} are not transposes of each other!"
        out[st] = {
            "n_splits": n_splits,
            "unique_masks": len(seen_masks),
            "per_seed_unique_set": sorted(set(per_seed_unique)),
            "masks_are_transposes": are_transposes,
            "latin_fixes_100pct_cosets": coset_100_all,
            "row_col_memorizer_acc": 0.0,
            "latin_uniquely_forced_mean": float(np.mean(forced_accs)),
            "latin_uniquely_forced_min": float(np.min(forced_accs)),
            "latin_uniquely_forced_max": float(np.max(forced_accs)),
            "latin_uniform_cand_mean": float(np.mean(latin_exp_accs)),
        }
    return out


def compute_z_partner_table(R: dict) -> dict:
    """
    [POST-HOC] Exact z-partner exclusion table computed directly from `confusion_matrices` (Opus T4).
    z is the unique non-identity central element (-1 in Q8, r2 in D4); z-partner of y is z*y.
    """
    arms = R["prereg_lock"]["arms"]
    z_maps = {
        "Q8": {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6},
        "D4": {0: 2, 2: 0, 1: 3, 3: 1, 4: 6, 6: 4, 5: 7, 7: 5},
    }
    out = {}
    for grp in ("Q8", "D4"):
        zm = z_maps[grp]
        out[grp] = {}
        for st in ("12-pair", "8-pair", "overall"):
            out[grp][st] = {}
            for a in arms:
                cm = R["confusion_matrices"][grp][a]
                c8 = (
                    np.array(cm["8-pair_8x8"]) + np.array(cm["12-pair_8x8"])
                    if st == "overall"
                    else np.array(cm[f"{st}_8x8"])
                )
                c4 = (
                    np.array(cm["8-pair_coset_4x4"]) + np.array(cm["12-pair_coset_4x4"])
                    if st == "overall"
                    else np.array(cm[f"{st}_coset_4x4"])
                )
                tot = int(np.sum(c8))
                true_c = int(np.trace(c8))
                z_c = int(sum(c8[i, zm[i]] for i in range(8)))
                oth_c = tot - true_c - z_c
                assert true_c + z_c + oth_c == tot
                assert true_c + z_c == int(np.trace(c4)), (
                    f"z-map/coset trace mismatch on {grp}/{st}/{a}: {true_c}+{z_c} != {int(np.trace(c4))}"
                )
                out[grp][st][a] = {
                    "true": true_c,
                    "z_partner": z_c,
                    "other": oth_c,
                    "total": tot,
                    "z_rate": z_c / float(tot),
                    "true_rate": true_c / float(tot),
                }
    return out


def compute_decomp(R: dict, grp: str, arm: str, st: str) -> dict:
    seeds = R["prereg_lock"]["fresh_seeds"]
    s_sum = R["summary"][grp][st][arm]
    runs = [r for r in R["raw_runs"][grp][arm] if (st == "overall" or r["split_type"] == st)]

    tot_items = sum(int(r["ho_total"]) for r in runs)
    tot_elem_corr = sum(int(r["ho_correct"]) for r in runs)
    tot_coset_corr = sum(int(r["ho_coset_correct"]) for r in runs)
    pooled_sgc = (tot_elem_corr / float(tot_coset_corr)) if tot_coset_corr > 0 else float("nan")

    seed_sgc = []
    seed_coset_cnts = []
    for s in seeds:
        sr = [r for r in runs if r["seed"] == s]
        ec = sum(int(r["ho_correct"]) for r in sr)
        cc = sum(int(r["ho_coset_correct"]) for r in sr)
        seed_coset_cnts.append(cc)
        if cc > 0:
            seed_sgc.append(ec / float(cc))
    seed_sgc_mean = float(np.mean(seed_sgc)) if seed_sgc else float("nan")

    if st == "overall":
        c8 = np.array(R["confusion_matrices"][grp][arm]["8-pair_8x8"]) + np.array(R["confusion_matrices"][grp][arm]["12-pair_8x8"])
        c4 = np.array(R["confusion_matrices"][grp][arm]["8-pair_coset_4x4"]) + np.array(R["confusion_matrices"][grp][arm]["12-pair_coset_4x4"])
    else:
        c8 = np.array(R["confusion_matrices"][grp][arm][f"{st}_8x8"])
        c4 = np.array(R["confusion_matrices"][grp][arm][f"{st}_coset_4x4"])

    assert int(np.sum(c8)) == tot_items
    assert int(np.trace(c8)) == tot_elem_corr
    assert int(np.trace(c4)) == tot_coset_corr

    z0, z1 = (0, 1) if grp == "Q8" else (0, 2)
    center_tot = int(np.sum(c8[z0, :]) + np.sum(c8[z1, :]))
    center_corr = int(c8[z0, z0] + c8[z1, z1])
    center_flip = int(c8[z0, z1] + c8[z1, z0])

    tot_nc = sum(int(r["rev_nc_total"]) for r in runs)
    nc_corr = sum(int(r["rev_nc_correct"]) for r in runs)
    nc_swap = sum(int(r["rev_nc_swapped_count"]) for r in runs)
    nc_comm = sum(int(r["rev_nc_comm_count"]) for r in runs)
    nc_other = sum(int(r["rev_nc_other_coset_count"]) for r in runs)
    assert nc_corr + nc_swap + nc_other == tot_nc, f"NC 3-way partition mismatch on {grp}/{arm}/{st}"

    has_opt = all(r["homomorphism"]["opt_gauge_rel_anti_res_mean"] is not None for r in runs)
    opt_anti_mean = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in runs])) if has_opt else None
    opt_anti_minch = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in runs])) if has_opt else None
    opt_comm_mean = float(np.mean([r["homomorphism"]["opt_gauge_rel_comm_mean"] for r in runs]))
    orth_anti_mean = float(np.mean([r["homomorphism"]["orth_gauge_anti_res_mean"] for r in runs]))
    ztr_mean = float(np.mean([r["homomorphism"]["center_trace_mean"] for r in runs]))

    b_cos_rev = float(np.mean([r["antipodality"]["b_cos_rev_nc_mean"] for r in runs]))
    o_cos_rev = float(np.mean([r["antipodality"]["o_cos_rev_nc_mean"] for r in runs]))
    b_cos_all_nc = float(np.mean([r["antipodality"]["b_cos_all_nc_mean"] for r in runs]))
    b_cos_comm = float(np.mean([r["antipodality"]["b_cos_comm_offdiag_mean"] for r in runs]))
    frac_anti = float(np.mean([r["antipodality"]["b_cos_rev_nc_frac_antipodal"] for r in runs]))
    frac_align = float(np.mean([r["antipodality"]["b_cos_rev_nc_frac_aligned"] for r in runs]))

    return {
        "train_acc": s_sum["train"]["mean"],
        "train_seed_min": s_sum["train"]["min"],
        "train_ep_min": float(min(r["train_acc"] for r in runs)),
        "ho_300_mean": s_sum["ho_300_mean"],
        "ho_mean": s_sum["ho"]["mean"],
        "ho_t95": s_sum["ho"]["t95_ci"],
        "coset_mean": s_sum["ho_axis"]["mean"],
        "coset_t95": s_sum["ho_axis"]["t95_ci"],
        "comm_mean": s_sum["rev_nc_comm_pred_rate"]["mean"],
        "comm_t95": s_sum["rev_nc_comm_pred_rate"]["t95_ci"],
        "tot_items": tot_items,
        "tot_elem_corr": tot_elem_corr,
        "tot_coset_corr": tot_coset_corr,
        "pooled_sgc": pooled_sgc,
        "seed_sgc_mean": seed_sgc_mean,
        "seed_sgc_n": len(seed_sgc),
        "seed_coset_min": int(min(seed_coset_cnts)),
        "seed_coset_med": float(np.median(seed_coset_cnts)),
        "seed_coset_max": int(max(seed_coset_cnts)),
        "seed_coset_zero_cnt": int(sum(1 for c in seed_coset_cnts if c == 0)),
        "center_tot": center_tot,
        "center_corr": center_corr,
        "center_flip": center_flip,
        "tot_nc": tot_nc,
        "nc_corr": nc_corr,
        "nc_swap": nc_swap,
        "nc_comm": nc_comm,
        "nc_other": nc_other,
        "opt_anti_mean": opt_anti_mean,
        "opt_anti_minch": opt_anti_minch,
        "opt_comm_mean": opt_comm_mean,
        "orth_anti_mean": orth_anti_mean,
        "ztr_mean": ztr_mean,
        "b_cos_rev": b_cos_rev,
        "o_cos_rev": o_cos_rev,
        "b_cos_all_nc": b_cos_all_nc,
        "b_cos_comm": b_cos_comm,
        "frac_anti": frac_anti,
        "frac_align": frac_align,
    }


def fmt_ci(ci: list[float], digits: int = 3) -> str:
    return f"[{ci[0]:.{digits}f}, {ci[1]:.{digits}f}]"


def fmt_opt(val: float | None, digits: int = 3) -> str:
    return f"{val:.{digits}f}" if val is not None else "n/a"


def lint_markdown_tables(text: str) -> int:
    """Lint EVERY markdown table in REPORT.md for exact column-count consistency."""
    lines = text.splitlines()
    n_tables = 0
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and lines[i].rstrip().endswith("|"):
            block = []
            start_ln = i + 1
            while i < len(lines) and lines[i].lstrip().startswith("|") and lines[i].rstrip().endswith("|"):
                block.append((i + 1, lines[i]))
                i += 1
            assert len(block) >= 2, f"Malformed table at line {start_ln}"
            expected_cols = block[0][1].count("|") - 1
            for ln, row in block:
                cols = row.count("|") - 1
                assert cols == expected_cols, (
                    f"Markdown table column mismatch at line {ln}: expected {expected_cols} cols, got {cols} -> {row}"
                )
            sep_cells = [c.strip() for c in block[1][1].strip("|").split("|")]
            for sc in sep_cells:
                assert re.fullmatch(r":?-{3,}:?", sc), f"Invalid table separator cell '{sc}' at line {block[1][0]}"
            n_tables += 1
        else:
            i += 1
    assert n_tables >= 12, f"Expected >= 12 markdown tables, found {n_tables}"
    return n_tables


def build_report(
    R: dict,
    D: dict,
    L: dict,
    rebuilt_primary_diffs: dict[str, np.ndarray],
    hashes: dict[str, str],
    shasum_raw: str,
) -> tuple[str, dict]:
    arms = L["arms"]
    seeds = L["fresh_seeds"]
    pt = R["primary_tests_holm4"]
    st_exp = R["secondary_tests_exploratory"]
    sens = {k: primary_sensitivity_suite(rebuilt_primary_diffs[k], seeds) for _, k, _ in PRIMARY_KEYS}

    q8_tab = make_q8_table()
    d4_tab = make_d4_table()
    latin_q8 = latin_square_baselines(R, q8_tab, "Q8", seeds)
    latin_d4 = latin_square_baselines(R, d4_tab, "D4", seeds)
    z_table = compute_z_partner_table(R)

    decomp = {
        grp: {st: {a: compute_decomp(R, grp, a, st) for a in arms} for st in ("overall", "8-pair", "12-pair")}
        for grp in ("Q8", "D4")
    }

    # Verify b_cos vs o_cos tight coupling across all 24 rows (T6)
    max_bo_gap = max(
        abs(decomp[grp][st][a]["b_cos_rev"] - decomp[grp][st][a]["o_cos_rev"])
        for grp in ("Q8", "D4")
        for st in ("12-pair", "8-pair")
        for a in arms
    )
    assert max_bo_gap < 0.075, f"Expected |b_cos - o_cos| <= 0.07, got {max_bo_gap}"
    # Verify rev_nc == all_nc on 12-pair splits (T6)
    for grp in ("Q8", "D4"):
        for a in arms:
            assert abs(decomp[grp]["12-pair"][a]["b_cos_rev"] - decomp[grp]["12-pair"][a]["b_cos_all_nc"]) < 1e-12

    # Split 6 leak-detector null tests OUT of the substantive secondary BH-FDR family (T11)
    substantive_keys = [k for k in st_exp.keys() if not k.startswith("random_table_")]
    leak_keys = [k for k in st_exp.keys() if k.startswith("random_table_")]
    assert len(substantive_keys) == 28 and len(leak_keys) == 6

    subst_perm_p = {
        k: exact_tie_corrected_perm_p(np.array(st_exp[k]["seed_diffs"]), round_decimals=12)
        for k in substantive_keys
    }
    subst_bh_q = benjamini_hochberg_fdr({k: subst_perm_p[k][2] for k in substantive_keys})
    leak_perm_p = {
        k: exact_tie_corrected_perm_p(np.array(st_exp[k]["seed_diffs"]), round_decimals=12)
        for k in leak_keys
    }

    # Post-hoc exploratory additions requested by Opus 5.5 (T9 & T10)
    comm12_su2_ch4 = np.array(R["summary"]["Q8"]["12-pair"]["SU2_ch4__R_lin"]["rev_nc_comm_pred_rate"]["seed_values"])
    comm12_so4_ch4 = np.array(R["summary"]["Q8"]["12-pair"]["SO4_ch4__R_lin"]["rev_nc_comm_pred_rate"]["seed_values"])
    width_matched_t9 = paired_contrast_posthoc(comm12_so4_ch4 - comm12_su2_ch4)

    q8_8p_ho_su4 = np.array(R["summary"]["Q8"]["8-pair"]["SU2_ch4__R_lin"]["ho"]["seed_values"])
    q8_8p_ho_so2 = np.array(R["summary"]["Q8"]["8-pair"]["SO4_ch2__R_lin"]["ho"]["seed_values"])
    d4_8p_ho_su4 = np.array(R["summary"]["D4"]["8-pair"]["SU2_ch4__R_lin"]["ho"]["seed_values"])
    d4_8p_ho_so2 = np.array(R["summary"]["D4"]["8-pair"]["SO4_ch2__R_lin"]["ho"]["seed_values"])
    elem_8p_xover_t10 = paired_contrast_posthoc((q8_8p_ho_su4 - q8_8p_ho_so2) - (d4_8p_ho_su4 - d4_8p_ho_so2))

    # Gradcheck summary & SO4_ch2 soft-mode ratio (T8)
    prod_gcs = [g for g in R["gradchecks"] if g["regime"] == "finite_beta_prod"]
    ideal_gcs = [g for g in R["gradchecks"] if g["regime"] == "ideal"]
    min_prod_cos_all = min(min(b["cosine"] for b in g["blocks"].values()) for g in prod_gcs)
    max_prod_rel_all = max(max(b["rel_err"] for b in g["blocks"].values()) for g in prod_gcs)
    min_ideal_cos_all = min(min(b["cosine"] for b in g["blocks"].values()) for g in ideal_gcs)
    max_ideal_rel_all = max(max(b["rel_err"] for b in g["blocks"].values()) for g in ideal_gcs)
    assert min_prod_cos_all >= 0.99

    gc_so4_2_id = [g for g in ideal_gcs if g["arm"] == "SO4_ch2__R_lin" and "q8_12p_s326_sw600" in g["checkpoint"]][0]
    gc_so4_2_pr = [g for g in prod_gcs if g["arm"] == "SO4_ch2__R_lin" and "q8_12p_s326_sw600" in g["checkpoint"]][0]
    so4_2_ratios = {
        blk: gc_so4_2_pr["blocks"][blk]["rel_err"] / gc_so4_2_id["blocks"][blk]["rel_err"]
        for blk in ("W", "U_tan", "R_tan")
    }
    so4_2_ratio_min = min(so4_2_ratios.values())
    so4_2_ratio_max = max(so4_2_ratios.values())

    # Cap-hit stats across all 180 episodes (108,000 sweeps) per arm
    cap_stats = {}
    for a in arms:
        all_eps = R["raw_runs"]["Q8"][a] + R["raw_runs"]["D4"][a] + R["raw_runs"]["Z4xZ2"][a] + R["raw_runs"]["random_table"][a]
        n_sw = len(all_eps) * 600
        cap_stats[a] = {
            "n_eps": len(all_eps),
            "n_sweeps": n_sw,
            "med_free_steps": float(np.median([r["med_free_steps"] for r in all_eps])),
            "med_nudge_steps": float(np.median([r["med_nudge_steps"] for r in all_eps])),
            "max_free_res": float(np.max([r["max_free_res"] for r in all_eps])),
            "max_nudge_res": float(np.max([r["max_nudge_res"] for r in all_eps])),
            "free_cap_hits": int(sum(r["free_cap_hits"] for r in all_eps)),
            "nudge_cap_hits": int(sum(r["nudge_cap_hits"] for r in all_eps)),
            "nudge_cap_pct": 100.0 * sum(r["nudge_cap_hits"] for r in all_eps) / float(n_sw),
            "eval_res_max": float(np.max([r["eval_res_max"] for r in all_eps])),
            "eval_steps_max": int(np.max([r["eval_steps_max"] for r in all_eps])),
        }

    # Shorthand references for Executive Summary
    r1 = pt["R1_rank4_Q8_12p_comm_SO4_ch2_vs_SU2_ch4"]
    r2 = pt["R2_rank8_Q8_12p_comm_SO4_ch4_vs_SU2_ch8"]
    r3 = pt["R3_rank4_8p_sgc_crossover_SU2_ch4_vs_SO4_ch2"]
    r4 = pt["R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4"]
    r4_sens = sens["R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4"]

    d_q12 = decomp["Q8"]["12-pair"]
    d_q8 = decomp["Q8"]["8-pair"]
    d_qall = decomp["Q8"]["overall"]
    d_d12 = decomp["D4"]["12-pair"]
    d_d8 = decomp["D4"]["8-pair"]

    r1_ho = st_exp["rank4_Q8_12p_ho_SU2_ch4_vs_SO4_ch2"]
    r2_ho = st_exp["rank8_Q8_12p_ho_SU2_ch8_vs_SO4_ch4"]
    u1_cap = st_exp["rank_U1_Q8_12p_comm_ch8_vs_ch4"]
    so4_cap = st_exp["rank_SO4_Q8_12p_comm_ch4_vs_ch2"]
    r3_elem_all = st_exp["rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2"]
    r8_sgc_xover = st_exp["rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4"]

    z_q8_all = z_table["Q8"]["overall"]
    z_q8_12 = z_table["Q8"]["12-pair"]
    z_d4_12 = z_table["D4"]["12-pair"]

    opt_anti_vals = [
        decomp[grp][st][a]["opt_anti_mean"]
        for grp in ("Q8", "D4")
        for st in ("12-pair", "8-pair")
        for a in arms
        if decomp[grp][st][a]["opt_anti_mean"] is not None
    ]
    opt_anti_lo, opt_anti_hi = min(opt_anti_vals), max(opt_anti_vals)

    su2_q8_ztr_vals = [
        decomp["Q8"][st][a]["ztr_mean"]
        for st in ("12-pair", "8-pair")
        for a in arms
        if a.startswith("SU2")
    ]
    su2_q8_ztr_lo, su2_q8_ztr_hi = min(su2_q8_ztr_vals), max(su2_q8_ztr_vals)

    lines: list[str] = []
    lines.append("# Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)")
    lines.append("")
    lines.append(
        "> **Provenance & Reconciliation Scope:** All tables, headline numbers, sensitivity statistics, z-partner exclusion "
        "counts, Latin-square baselines, and antipodality metrics are generated programmatically by `generate_report.py` "
        "from the locked fresh-cohort artifacts (`results.json`, `dev_sweep.json`, `PREREG_LOCK.json`), with the subsets "
        "listed in `provenance_check.log` reconciled from `raw_runs` against `REPORT.md` on disk (same codebase/libraries — "
        "reconciliation, not independent verification). `generate_report.py`, the BH-FDR adjustment (`m = 28`), the sensitivity "
        "suite, the z-partner table, the width-matched contrast, and the 8-pair element-accuracy crossover are post-hoc "
        "diagnostic/reporting analyses and are not locked in `PREREG_LOCK.json`."
    )
    lines.append("")

    # Executive Summary (T1, T2, T3, T5, T6, T7, T8, T9, T10, T12)
    lines.append("## Executive Verdict & Promotable Claim")
    lines.append("")
    lines.append(
        "**Verdict:** **Rank does not explain the SU(2)/SO(4) difference; transport-group identity "
        "(specifically SU(2) transport) does, with mechanism open.**"
    )
    lines.append("")
    lines.append(
        "*(Disclosure — T1: The prior automated verdict rule in `generate_report.py` that promoted any `R4` rejection to a "
        "co-equal headline finding was not preregistered and has been replaced with this scoped verdict.)*"
    )
    lines.append("")
    lines.append(
        "### Promotable Claim (`project-89/Foundation`, `d395`)"
    )
    lines.append("")
    lines.append(
        f"> **d395 — rank-matched transport control (prereg Holm `m = 4`, `n = {len(seeds)}` fresh seeds `{seeds[0]}-{seeds[-1]}`).** "
        f"In a binary-reward EP transport learner on 8x8 group-completion tasks, the SU(2)-vs-SO(4) difference in held-out "
        f"swapped-order behaviour (`d392`) is **not explained by maximal-torus rank**. On the 12-pair Q8 held-out design, "
        f"SO(4) transport predicts the trained twin's label on `{100*d_q12['SO4_ch2__R_lin']['comm_mean']:.1f}%` (rank 4) and "
        f"`{100*d_q12['SO4_ch4__R_lin']['comm_mean']:.1f}%` (rank 8) of held-out non-commuting cells, versus "
        f"`{100*d_q12['SU2_ch4__R_lin']['comm_mean']:.1f}%` and `{100*d_q12['SU2_ch8__R_lin']['comm_mean']:.1f}%` for SU(2) "
        f"at the same rank and right-transport Lie dimension (`R1`, `R2`: `15/15` seeds, Holm `p = {r1['holm_tie_perm_p_two_sided']:.4g}`). "
        f"Abelian U(1) at rank 4 behaves like SO(4) (`{100*d_q12['U1_ch4']['comm_mean']:.1f}%`). The distinguishing factor is therefore "
        f"SU(2) transport specifically, not rank and not non-commutativity. On 8-pair splits at rank 4, SU(2) vs SO(4) shows a "
        f"Q8/D4 crossover in sign-given-coset accuracy (`R3`: `{r3['mean_diff']:+.2f}`, `14/15`, Holm `p = {r3['holm_tie_perm_p_two_sided']:.4g}`) "
        f"and in element accuracy (overall `{r3_elem_all['mean_diff']:+.2f}`, `15/15`, exploratory; 8-pair `{elem_8p_xover_t10['mean_diff']:+.2f}`, "
        f"`14/15`, post-hoc exploratory; rank-8 sign-given-coset replication `{r8_sgc_xover['mean_diff']:+.2f}`, `15/15`). "
        f"The direction matches Q8 subset SU(2) and D4 having no faithful image in SU(2)."
    )
    lines.append("")
    lines.append("**Seven Required Qualifications (must accompany any citation of `d395`):**")
    lines.append("")
    lines.append(
        f"1. **Difference in how arms fail, not in how well they generalize (T3, T4):** "
        f"On 12-pair Q8 at rank 4, **element accuracy is tied**: `SU2_ch4` = `{d_q12['SU2_ch4__R_lin']['ho_mean']:.3f}` vs "
        f"`SO4_ch2` = `{d_q12['SO4_ch2__R_lin']['ho_mean']:.3f}` (`Delta = {r1_ho['mean_diff']:+.3f}`, exact tie-perm `p = {subst_perm_p['rank4_Q8_12p_ho_SU2_ch4_vs_SO4_ch2'][2]:.3f}`, "
        f"Wilcoxon `p = {r1_ho['wilcoxon_p_two_sided']:.3f}`), and **all 6 arms fall below the `0.500` Latin-completion baseline**. "
        f"`SU2_ch4` predicts the central z-partner (`-y`) on **`{z_q8_all['SU2_ch4__R_lin']['z_partner']}/{z_q8_all['SU2_ch4__R_lin']['total']}`** held-out Q8 items "
        f"(vs `{z_q8_all['SO4_ch2__R_lin']['z_partner']}/{z_q8_all['SO4_ch2__R_lin']['total']}` for `SO4_ch2`); that single exclusion mechanically produces `comm = 0.000`, "
        f"12-pair `sign|coset = {d_q12['SU2_ch4__R_lin']['pooled_sgc']:.3f}` (`{d_q12['SU2_ch4__R_lin']['tot_elem_corr']}/{d_q12['SU2_ch4__R_lin']['tot_coset_corr']}`, "
        f"resting on only `{d_q12['SU2_ch4__R_lin']['seed_sgc_n']}/15` seeds because `{d_q12['SU2_ch4__R_lin']['seed_coset_zero_cnt']}/15` seeds have zero coset-correct items), "
        f"and the Q8 half of `R3` (`1.000`). Its 12-pair Q8 coset accuracy (`{d_q12['SU2_ch4__R_lin']['coset_mean']:.3f}`, t95 `{fmt_ci(d_q12['SU2_ch4__R_lin']['coset_t95'])}`) is **not above `0.25` quotient chance** "
        f"(matching `1/7 = 0.143` from excluding `z*y` and guessing among the other 7 labels), and on D4 12-pair it predicts the true label **`{z_d4_12['SU2_ch4__R_lin']['true']}/{z_d4_12['SU2_ch4__R_lin']['total']}`** times. "
        f"At rank 8, `SU2_ch8` has a real 12-pair Q8 element-accuracy edge over `SO4_ch4` (`{d_q12['SU2_ch8__R_lin']['ho_mean']:.3f}` vs `{d_q12['SO4_ch4__R_lin']['ho_mean']:.3f}`, "
        f"`15/0/0`, `p = {subst_perm_p['rank8_Q8_12p_ho_SU2_ch8_vs_SO4_ch4'][2]:.4g}`), still far below `0.500`. "
        f"*(Notable exploratory finding: on D4 12-pair, `SO4_ch4` scores **`{d_d12['SO4_ch4__R_lin']['ho_mean']:.3f}` {fmt_ci(d_d12['SO4_ch4__R_lin']['ho_t95'])}**, "
        f"the only 12-pair cell whose t95 CI exceeds the `0.500` Latin uniform-candidate baseline. `SO4_ch4` mostly adopts the group completion on D4 "
        f"(`{z_d4_12['SO4_ch4__R_lin']['true']}` correct vs `{z_d4_12['SO4_ch4__R_lin']['z_partner']}` z-partner of `{z_d4_12['SO4_ch4__R_lin']['total']}`) "
        f"and the z-twisted completion on Q8 (`{z_q8_12['SO4_ch4__R_lin']['z_partner']}/{z_q8_12['SO4_ch4__R_lin']['total']}` z-partner).)*"
    )
    lines.append(
        f"2. **Single 12-pair combinatorial design, no two-orientation NC witnesses on 12-pair, and coherent global z-twist (T7):** "
        f"`R1`, `R2`, and `R4` rest on **one combinatorial design** (exact `2` transposed masks on both Q8 and D4, verified bit-for-bit via `mask_uint64`). "
        f"Dev tuning used the exact same two 12-pair masks (`fresh` means fresh initialization and codebook, not fresh held-out design), "
        f"and on the 12-pair design training never contains any non-commuting pair in both orientations (8-pair splits hold out 8 of 12 unordered NC pairs, so training can include both orientations for the remaining 4). "
        f"The **non-tautological corroboration** is the held-out `2x2` center block "
        f"(no trained twin): center flips are `SO4_ch4 = {d_q12['SO4_ch4__R_lin']['center_flip']}/120`, `U1_ch8 = {d_q12['U1_ch8']['center_flip']}/120`, "
        f"`U1_ch4 = {d_q12['U1_ch4']['center_flip']}/120`, `SO4_ch2 = {d_q12['SO4_ch2__R_lin']['center_flip']}/120` vs "
        f"`SU2_ch4 = {d_q12['SU2_ch4__R_lin']['center_flip']}/120`, `SU2_ch8 = {d_q12['SU2_ch8__R_lin']['center_flip']}/120`, "
        f"demonstrating that SO(4) and U(1) adopt a coherent globally z-twisted Latin completion (no identity row, not a group table), rather than merely copying each twin."
    )
    lines.append(
        f"3. **Capacity scaling (all internal dims x2), floor/ceiling coupling, and R4 fragility (T2, T5):** "
        f"Doubling channels within a family doubles **rank, R Lie-dim, D_T2, U DOF, and W together** (all internal dims x2; mouth dim stays 32 — capacity scaling, not isolated rank). "
        f"It substantially increases twin-matched collapse in `SO(4)` (`{so4_cap['mean_diff']:+.3f}`, `13/0/2`, BH `q = {subst_bh_q['rank_SO4_Q8_12p_comm_ch4_vs_ch2']:.4g}`) "
        f"and `U(1)` (`{u1_cap['mean_diff']:+.3f}`, `13/0/2`, BH `q = {subst_bh_q['rank_U1_Q8_12p_comm_ch8_vs_ch4']:.4g}`), "
        f"but barely moves `SU(2)` (`R4 = {r4['mean_diff']:+.4f}`, `{d_q12['SU2_ch8__R_lin']['nc_comm']}/{d_q12['SU2_ch8__R_lin']['tot_nc']}` items, "
        f"`9/15` zero ties -> `6` effective seeds, nominal Holm `p = {r4['holm_tie_perm_p_two_sided']:.5f}` which is the floor for `n=6`, "
        f"**fragile leave-one-out worst `p = {r4_sens['loo_worst_p']:.4f}`** across any of `{len(r4_sens['loo_worst_seeds'])}` non-zero seeds). "
        f"Because `SU2_ch4 comm = 0.000` on `15/15` seeds and `SO4_ch4 comm = 1.000` on `15/15` seeds, `R1` is identically `SO4_ch2`'s comm vector "
        f"and **`R2 = 1 - R4` seed-by-seed** (identical `SD = {r2['sd_diff']:.4f}`)."
    )
    lines.append(
        f"4. **Mechanism is unidentified (T6):** "
        f"No arm learned a group representation or anti-representation: optimal-gauge relative residuals are `{opt_anti_lo:.2f}-{opt_anti_hi:.2f}` across all SU(2)/SO(4) rows, "
        f"and `SU(2)` center traces on Q8 are `~0` (`{su2_q8_ztr_lo:+.3f}` to `{su2_q8_ztr_hi:+.3f}`) "
        f"rather than `-1` (required for the faithful spin representation of Q8). Hidden-state `cos(b(g,h), b(h,g))` is a **readout-coupled correlate** "
        f"(`f_b` contains `W^T o`; `b_cos` and `o_cos` agree within `<= {max_bo_gap:.3f}` across all 24 rows; `rev_nc == all_nc` identically on 12-pair splits; "
        f"commuting-pair cosine is trivially high). 8-pair Q8 shows perfect z-partner exclusion with only weak mean antipodality "
        f"(`b_cos = {d_q8['SU2_ch4__R_lin']['b_cos_rev']:+.3f}`; `{100.0*d_q8['SU2_ch4__R_lin']['frac_anti']:.0f}%` of channels `< -0.5`). "
        f"Because the mean is dominated by correctly answered items, this argues against antipodality being necessary but does not settle it (`C1`/`C2`)."
    )
    lines.append(
        f"5. **2x width/readout/U-DOF difference at matched rank, bracketed by width-matched pair & monotonicity (T9), plus dev-grid / underfitting caveats (T7):** "
        f"At matched rank, `D_T2`, `U DOF`, and `W` differ 2x; however, within-family capacity scaling monotonically increases collapse "
        f"(`SO(4) ch2->ch4: {so4_cap['mean_diff']:+.3f}`, `U(1) ch4->ch8: {u1_cap['mean_diff']:+.3f}`), so `SO4_ch2`'s smaller width cannot cause its higher collapse, "
        f"and the **width-matched exploratory pair** `SU2_ch4` vs `SO4_ch4` (both `D_T2 = 16`, `W = 512`) gives `0.000` vs `1.000` "
        f"(`Delta = {width_matched_t9['mean_diff']:+.4f}`, `15/0/0`, exact tie-perm `p = {width_matched_t9['tie_perm_p_two_sided']:.4g}`, `[POST-HOC EXPLORATORY]`; "
        f"trades rank matching for width matching — rank 4 vs 8, R Lie dim 12 vs 24, operator DOF 192 vs 288; the rank change within SU(2) is bracketed by `R4 = {r4['mean_diff']:+.3f}`; "
        f"floor vs ceiling, so the test is degenerate, `p =` the `n = 15` floor). "
        f"Dev grids were 1-D diagonals (`SO4_ch2` selected at min edge `cfg 0`, its least-collapsing config `0.667`; `SO4_ch4`/`U1_ch4` at max edge); "
        f"`SO4_ch2` underfits (`Q8` mean train `{d_qall['SO4_ch2__R_lin']['train_acc']:.3f}`, 12-pair seed min `{d_q12['SO4_ch2__R_lin']['train_seed_min']:.3f}`, "
        f"ep min `{d_q12['SO4_ch2__R_lin']['train_ep_min']:.3f}`, Q8 held-out rising from `{d_qall['SO4_ch2__R_lin']['ho_300_mean']:.3f}` at sw300 to `{d_qall['SO4_ch2__R_lin']['ho_mean']:.3f}` at sw600); "
        f"and `U(1)` uses 2-dim rather than 4-dim mouth quartic blocks."
    )
    lines.append(
        f"6. **EP gradcheck scope & cap-hit disclosure (T8):** "
        f"EP gradchecks were run on **seed `326` only, one batch per checkpoint, `12` random directions per block**. "
        f"On those checked batches, production finite-beta (`beta = 0.01, tol = 1e-6`) gave `min_cos >= {min_prod_cos_all:.5f}`, `max_rel_err <= {max_prod_rel_all:.4f}` "
        f"(`SO4_ch2` sw600 `R_tan = 0.0432`), vs ideal regime (`beta = 1e-3, tol = 1e-12`) `cos >= {min_ideal_cos_all:.7f}`, `rel_err <= {max_ideal_rel_all:.5f}` "
        f"(prod/ideal ratio `{so4_2_ratio_min:.0f}-{so4_2_ratio_max:.0f}x` across blocks — consistent with `O(beta^2)` finite-beta bias at a soft-mode checkpoint, "
        f"though tolerance error is not ruled out). Batches hitting the relaxation step cap were **never gradchecked** "
        f"(`SO4_ch2`: `{cap_stats['SO4_ch2__R_lin']['free_cap_hits']}` free / `{cap_stats['SO4_ch2__R_lin']['nudge_cap_hits']}` nudge cap hits out of `108,000` sweeps, "
        f"`{cap_stats['SO4_ch2__R_lin']['nudge_cap_pct']:.2f}%`, max residual `{cap_stats['SO4_ch2__R_lin']['max_nudge_res']:.1e}`)."
    )
    lines.append(
        "7. **Local-only preregistration lock (T12):** "
        "The lock was local only. That it preceded the fresh run is self-attested and cannot be proven after the fact. "
        "The promotion commit anchors these artifacts' contents only from commit time forward."
    )
    lines.append("")

    # Section 1: Experimental Architecture & Parameter Accounting
    lines.append("## 1. Exact Rank-Matched & Right-Transport Lie-Dimension-Matched 2x2 Design")
    lines.append("")
    lines.append(
        "All non-Abelian arms share the neutral unconstrained linear readout `R_lin` and the unified Numba `R^4` damped inertial "
        "oscillator relaxation kernel (`tol = 1e-6`, `beta = 0.01`, exact embedding-Gram normalized tangent updates). "
        "Abelian `U(1)` arms use `U1_lin` and `R^2`-pair quartic blocks (note: `U(1)`'s 2-dim vs 4-dim mouth quartic differs from the `R^4` arms and affects only `U(1)` contrasts). "
        "Matching BOTH maximal-torus rank AND right-transport Lie-algebra dimension (`R(g)` DOF) between `SU(2)` and `SO(4)` "
        "gives 2x larger `D_T2`, `U` DOF, and `W` params in `SU(2)` at matched rank (logged below and bracketed in §5B via the width-matched `SU2_ch4` vs `SO4_ch4` contrast + within-family monotonicity)."
    )
    lines.append("")
    lines.append("| Arm | Transport | Channels | Torus Rank | R(g) Lie Dim | U(g) DOF/sym | D_T2 | op DOF Total | W Params | Total Params | Gram_R |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for a in arms:
        pc = R["param_counts"][a]
        lines.append(
            f"| `{a}` | {pc['transport']} | {pc['n_ch']} | {pc['max_torus_rank']} | {pc['r_lie_dim_per_sym']} | "
            f"{pc['u_dof_per_sym']} | {pc['t2_real_dim']} | {pc['op_dof_total']} | {pc['w_params']} | {pc['total_params']} | {pc['gram_R']:.1f} |"
        )
    lines.append("")

    # Section 2: Dev Hyperparameter Sensitivity (Seeds 101-105 ONLY)
    lines.append("## 2. Dev Hyperparameter Tuning & Sensitivity (Dev Seeds 101-105 ONLY)")
    lines.append("")
    lines.append(
        "Hyperparameters were selected strictly on Q8 dev seeds `101-105` (Stage 1: `101-103`, Top-2 -> Stage 2: `104-105`, "
        "1x 8-pair + 1x 12-pair per seed) by balanced Q8 held-out accuracy among configs passing `dev101_12p_min_cos >= 0.99`. "
        "D4 dev sensitivity (seeds `101-102`) was archived separately and never used for selection. "
        "**Grid-shape disclosure (T7):** Each grid is a 1-D diagonal sweep through `(lr_W, lr_op, wd_W)`. `SO4_ch2` won at the "
        "min-edge (`cfg 0`), which is also its least-collapsing dev config (`comm12 = 0.667` in Stage 1 / `0.717` in Dev-5); `SO4_ch4` and `U1_ch4` won at the max-edge. "
        "Also note that Q8 dev splits used the exact same two transposed 12-pair masks as the fresh cohort."
    )
    lines.append("")
    lines.append("### 2A. Selected Frozen Hyperparameters & Q8 Dev-5 Summary")
    lines.append("")
    lines.append("| Arm | Sel Cfg | Boundary? | lr_W | lr_op | wd_W | temp | Dev5 Q8 ho | Dev5 8p | Dev5 12p | Dev5 comm12 | Dev5 train | dev101 min_cos | dev101 max_rel_err |")
    lines.append("|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for a in arms:
        av = D["arms"][a]
        ci = av["selected_cfg_idx"]
        n_cfg = len(av["grid"])
        bnd = "min-edge (cfg 0)" if ci == 0 else (f"max-edge (cfg {n_cfg-1})" if ci == n_cfg - 1 else "interior")
        hp = av["selected_hp"]
        lines.append(
            f"| `{a}` | {ci} | {bnd} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | {hp['temp']:.2f} | "
            f"{av['selected_dev5_ho']:.3f} | {av['selected_dev5_ho_8pair']:.3f} | {av['selected_dev5_ho_12pair']:.3f} | "
            f"{av['selected_dev5_comm12']:.3f} | {av['selected_dev5_tr']:.3f} | {av['selected_dev101_12p_min_cos']:.5f} | "
            f"{av['selected_dev101_12p_max_rel_err']:.4f} |"
        )
    lines.append("")

    lines.append("### 2B. Complete Stage-1 Q8 Dev Grid Sensitivity (All 6 Arms, Dev Seeds 101-103)")
    lines.append("")
    lines.append("| Arm | Cfg | lr_W | lr_op | wd_W | Q8 ho | Q8 8p | Q8 12p | Q8 comm12 | Q8 train | dev101 min_cos | dev101 max_rel | Selected? |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for a in arms:
        av = D["arms"][a]
        sel = av["selected_cfg_idx"]
        for row in av["stage1"]:
            hp = row["hp"]
            tag = "**YES**" if row["cfg_idx"] == sel else "no"
            lines.append(
                f"| `{a}` | {row['cfg_idx']} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | "
                f"{row['mean_ho']:.3f} | {row['mean_ho_8pair']:.3f} | {row['mean_ho_12pair']:.3f} | "
                f"{row['mean_comm12']:.3f} | {row['mean_tr']:.3f} | {row['dev101_12p_min_cos']:.5f} | "
                f"{row['dev101_12p_max_rel_err']:.4f} | {tag} |"
            )
    lines.append("")

    lines.append("### 2C. Archived D4 Dev Sensitivity (Dev Seeds 101-102, Never Used for Selection)")
    lines.append("")
    lines.append("| Arm | Cfg | Q8 Winner? | D4 ho | D4 8p | D4 12p | D4 8p sign-given-coset | D4 train |")
    lines.append("|---|---:|---|---:|---:|---:|---:|---:|")
    for a in arms:
        for row in D["arms"][a]["d4_dev_sensitivity"]:
            tag = "**YES**" if row["is_q8_winner"] else "no"
            lines.append(
                f"| `{a}` | {row['cfg_idx']} | {tag} | {row['d4_mean_ho']:.3f} | {row['d4_mean_ho_8pair']:.3f} | "
                f"{row['d4_mean_ho_12pair']:.3f} | {fmt_opt(row['d4_8pair_sign_given_coset'])} | {row['d4_mean_tr']:.3f} |"
            )
    lines.append("")

    # Section 3: EP Gradient Fidelity & Relaxation Convergence (T8)
    lines.append("## 3. EP Gradient Fidelity (Seed 326, 1 Batch/Checkpoint, 12 Directions) & Convergence")
    lines.append("")
    lines.append(
        f"**Coverage qualification (T8):** Finite-difference EP gradchecks were run on **seed `326` only, one batch per checkpoint "
        f"(`init`, `Q8 sw200`, `Q8 sw600`, `D4 sw600`), and `12` random tangent directions per block**. Across all 36 checked "
        f"arm x checkpoint x regime evaluations, production finite-beta (`beta = 0.01`, `tol = 1e-6`) achieved "
        f"`min_cos >= {min_prod_cos_all:.5f}` and `max_rel_err <= {max_prod_rel_all:.4f}` (ideal regime `beta = 1e-3, tol = 1e-12`: "
        f"`min_cos >= {min_ideal_cos_all:.7f}`, `max_rel_err <= {max_ideal_rel_all:.5f}`). "
    )
    lines.append("")
    lines.append(
        f"**Diagnostic of `SO4_ch2__R_lin` sw600 (`rel_err = {gc_so4_2_pr['blocks']['R_tan']['rel_err']:.4f}`):** "
        f"On the exact same checkpoint and batch in the ideal regime, `cos = {gc_so4_2_id['blocks']['R_tan']['cosine']:.8f}` and "
        f"`rel_err = {gc_so4_2_id['blocks']['R_tan']['rel_err']:.5f}` (consistent with no gradient-formula error above ~4e-4 on this batch). "
        f"The production/ideal error ratio is `{so4_2_ratios['W']:.1f}x` (`W`), `{so4_2_ratios['U_tan']:.1f}x` (`U_tan`), "
        f"`{so4_2_ratios['R_tan']:.1f}x` (`R_tan`), matching the `~100x` `O(beta^2)` scaling for `10x` larger `beta` at a soft-mode "
        f"checkpoint (ideal relaxation took `{gc_so4_2_id['free_steps']}/{gc_so4_2_id['pos_steps']}/{gc_so4_2_id['neg_steps']}` steps "
        f"and production `+/-` took `{gc_so4_2_pr['pos_steps']}/{gc_so4_2_pr['neg_steps']}` steps), though tolerance error (`res / (lambda_min * 2 * beta)`) "
        f"is not ruled out without follow-up test `C4`. Batches where relaxation hit the `2500`-step cap were **not gradchecked** "
        f"(see §3B: `SO4_ch2` hit `{cap_stats['SO4_ch2__R_lin']['free_cap_hits']}` free / `{cap_stats['SO4_ch2__R_lin']['nudge_cap_hits']}` nudge cap hits, "
        f"`{cap_stats['SO4_ch2__R_lin']['nudge_cap_pct']:.2f}%` of sweeps, max residual `{cap_stats['SO4_ch2__R_lin']['max_nudge_res']:.1e}`)."
    )
    lines.append("")
    lines.append("| Arm | Checkpoint | Regime | Batch | W cos (rel_err) | U_tan cos (rel_err) | R_tan cos (rel_err) | max_res | min_SO4_det |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for g in R["gradchecks"]:
        bw, bu, br = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        mres = max(g["free_res"], g["pos_res"], g["neg_res"])
        sdet = f"{g['min_so4_det']:.6f}" if g["min_so4_det"] is not None else "n/a"
        lines.append(
            f"| `{g['arm']}` | `{g['checkpoint']}` | `{g['regime']}` | `{g['batch_source']}` | "
            f"{bw['cosine']:.5f} ({bw['rel_err']:.4f}) | {bu['cosine']:.5f} ({bu['rel_err']:.4f}) | "
            f"{br['cosine']:.5f} ({br['rel_err']:.4f}) | {mres:.1e} | {sdet} |"
        )
    lines.append("")

    lines.append("### 3B. Fresh-Cohort Relaxation Convergence & Cap-Hit Telemetry (180 Episodes = 108,000 Sweeps/Arm)")
    lines.append("")
    lines.append("| Arm | Med Free Steps | Med Nudge Steps | Max Free Res | Max Nudge Res | Free Cap Hits | Nudge Cap Hits (% sweeps) | Max Eval Res | Max Eval Steps |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for a in arms:
        cs = cap_stats[a]
        lines.append(
            f"| `{a}` | {cs['med_free_steps']:.1f} | {cs['med_nudge_steps']:.1f} | {cs['max_free_res']:.1e} | "
            f"{cs['max_nudge_res']:.1e} | {cs['free_cap_hits']} | {cs['nudge_cap_hits']} ({cs['nudge_cap_pct']:.3f}%) | "
            f"{cs['eval_res_max']:.1e} | {cs['eval_steps_max']} |"
        )
    lines.append("")

    # Section 4: Pre-Registered Primary Holm-Bonferroni Family (T2, T5, T10, T11)
    lines.append(f"## 4. Pre-Registered Primary Holm-Bonferroni Family (R1-R4, n={len(seeds)} Fresh Seeds {seeds[0]}-{seeds[-1]})")
    lines.append("")
    lines.append(
        "**Statistical & Dependency Notes (T2, T5, T11):** "
        "(i) Exact tie-corrected permutation `p` (with `round(12)` rational tie-rounding) is the exact non-parametric p-value in the presence of ties "
        "(`scipy.wilcoxon(method='exact')` uses the untied null distribution; both agree identically on `R1-R4` here). "
        "(ii) `*` Locked JSON key `R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4` is relabelled **Capacity Scaling (all internal dims x2)** because `ch4 -> ch8` doubles rank, R-dim, `D_T2`, `U DOF`, and `W` together (mouth dim stays 32). "
        "(iii) **Floor/ceiling coupling (T5):** `SU2_ch4 comm = 0.000` on `15/15` seeds and `SO4_ch4 comm = 1.000` on `15/15` seeds, so `R1` equals `SO4_ch2`'s comm vector and **`R2 = 1 - R4` seed-by-seed** (identical `SD = 0.0658`)."
    )
    lines.append("")
    lines.append("| ID | Contrast | n | Mean +/- SD | Median [IQR] | t95 CI | Signs (+/-/0) | W | Exact Tie-Perm p | Holm Tie-Perm p | Exact Wilcoxon p | Holm Wilcoxon p | Reject (0.05) |")
    lines.append("|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|")
    for rid, key, label in PRIMARY_KEYS:
        v = pt[key]
        lines.append(
            f"| **{rid}** | {label} | {v['n_seeds']} | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | "
            f"{v['median_diff']:+.4f} [{v['iqr_diff'][0]:+.4f}, {v['iqr_diff'][1]:+.4f}] | "
            f"{fmt_ci(v['t95_ci'], 4)} | {v['n_pos']}/{v['n_neg']}/{v['n_zero']} | {v['wilcoxon_W']:.1f} | "
            f"{v['tie_perm_num']}/{v['tie_perm_den']} ({v['tie_perm_p_two_sided']:.6g}) | "
            f"{v['holm_tie_perm_p_two_sided']:.6g} | {v['wilcoxon_p_two_sided']:.6g} | "
            f"{v['holm_wilcoxon_p_two_sided']:.6g} | **{'YES' if v['holm_tie_perm_reject_005'] else 'NO'}** |"
        )
    lines.append("")

    lines.append("### 4B. Primary Sensitivity Suite (Post-Hoc: Sign Test, Exact Tie-Perm, Pratt, Paired-t, Leave-One-Out)")
    lines.append("")
    lines.append("*(Note: In `scipy.stats.wilcoxon(zero_method='pratt')`, R3 uses the exact distribution while R1, R2, and R4 fall back to the normal approximation due to ties/zeros.)*")
    lines.append("")
    lines.append("| ID | Sign Test p | Exact Tie-Perm (round 12) | Pratt Wilcoxon p (R3 exact; R1/R2/R4 normal approx) | Paired-t p | LOO Worst Tie-Perm p | LOO Worst Tied Seeds |")
    lines.append("|---|---:|---|---:|---:|---:|---|")
    for rid, key, _ in PRIMARY_KEYS:
        sv = sens[key]
        n_tied = len(sv["loo_worst_seeds"])
        tied_str = f"any of {n_tied} seeds ({sv['loo_worst_seeds'][0]}..)" if n_tied > 3 else ", ".join(str(x) for x in sv["loo_worst_seeds"])
        lines.append(
            f"| **{rid}** | {sv['sign_test_p']:.6g} | {sv['tie_perm_num']}/{sv['tie_perm_den']} ({sv['tie_perm_p']:.6g}) | "
            f"{sv['pratt_p']:.6g} | {sv['paired_t_p']:.6g} | {sv['loo_worst_p']:.6g} | {tied_str} |"
        )
    lines.append("")

    lines.append("### 4C. R3 Companion Diagnostics: Per-Seed 8-Pair Coset Denominators & Robust Crossover Companions (T10)")
    lines.append("")
    lines.append(
        "`sign | coset` conditions on coset-correct subsets that vary across arms (`SU2_ch4` D4 denominators drop as low as "
        f"`{d_d8['SU2_ch4__R_lin']['seed_coset_min']}/32`, median `{d_d8['SU2_ch4__R_lin']['seed_coset_med']:.1f}/32`), and "
        "its Q8 half (`1.000`) is a ceiling from `0/960` z-partner exclusion. Three unconditioned/replicated crossover companions "
        "all agree in direction and magnitude:"
    )
    lines.append("")
    lines.append(
        f"- **Overall element-accuracy crossover (`SU2_ch4 vs SO4_ch2`, Q8 vs D4, pre-specified exploratory):** "
        f"`{r3_elem_all['mean_diff']:+.4f} +/- {r3_elem_all['sd_diff']:.4f}`, `t95 = {fmt_ci(r3_elem_all['t95_ci'], 4)}`, "
        f"signs `{r3_elem_all['n_pos']}/{r3_elem_all['n_neg']}/{r3_elem_all['n_zero']}`, exact tie-perm `p = {subst_perm_p['rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2'][2]:.6g}` (BH `q = {subst_bh_q['rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2']:.6g}`)."
    )
    lines.append(
        f"- **8-pair element-accuracy crossover (`SU2_ch4 vs SO4_ch2`, Q8 vs D4, `[POST-HOC EXPLORATORY]`):** "
        f"`{elem_8p_xover_t10['mean_diff']:+.4f} +/- {elem_8p_xover_t10['sd_diff']:.4f}`, `t95 = {fmt_ci(elem_8p_xover_t10['t95_ci'], 4)}`, "
        f"signs `{elem_8p_xover_t10['n_pos']}/{elem_8p_xover_t10['n_neg']}/{elem_8p_xover_t10['n_zero']}`, exact tie-perm `p = {elem_8p_xover_t10['tie_perm_p_two_sided']:.6g}`."
    )
    lines.append(
        f"- **Rank-8 `sign | coset` crossover replication (`SU2_ch8 vs SO4_ch4`, Q8 vs D4, pre-specified exploratory):** "
        f"`{r8_sgc_xover['mean_diff']:+.4f} +/- {r8_sgc_xover['sd_diff']:.4f}`, `t95 = {fmt_ci(r8_sgc_xover['t95_ci'], 4)}`, "
        f"signs `{r8_sgc_xover['n_pos']}/{r8_sgc_xover['n_neg']}/{r8_sgc_xover['n_zero']}`, exact tie-perm `p = {subst_perm_p['rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4'][2]:.6g}` (BH `q = {subst_bh_q['rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4']:.6g}`)."
    )
    lines.append("")
    lines.append("| Group | Arm | 8-Pair Seed Coset Denom Min / Med / Max (of 32) | Zero-Denom Seeds | Seed sign-given-coset | Pooled sign-given-coset |")
    lines.append("|---|---|---:|---:|---:|---:|")
    for grp in ("Q8", "D4"):
        for a in arms:
            dv = decomp[grp]["8-pair"][a]
            lines.append(
                f"| {grp} | `{a}` | {dv['seed_coset_min']} / {dv['seed_coset_med']:.1f} / {dv['seed_coset_max']} | "
                f"{dv['seed_coset_zero_cnt']}/15 | {dv['seed_sgc_mean']:.3f} | {dv['pooled_sgc']:.3f} |"
            )
    lines.append("")

    # Section 5: Pre-Specified Substantive Secondary Contrasts (m=28, leak detectors split out!) + Post-Hoc Width-Matched Pair
    lines.append("## 5. Pre-Specified Substantive Secondary Contrasts (`m = 28`, BH-FDR) & Width-Matched Bracketing")
    lines.append("")
    lines.append(
        "*(T11: The 6 random-table leak-detector null tests are split OUT of the substantive BH-FDR family and reported separately in §8. "
        "BH-FDR `q`-values below are computed over the `m = 28` substantive secondary contrasts using `round(12)` exact tie-corrected permutation `p`-values. "
        "Within-family `ch4 vs ch8` / `ch2 vs ch4` contrasts are labelled **capacity scaling (all internal dims x2)** — T2, N11.)*"
    )
    lines.append("")
    lines.append("| Contrast (Locked Key) | Description | n | Mean +/- SD | t95 CI | Signs (+/-/0) | Exact Tie-Perm p | Exact Wilcoxon p | BH-FDR q (m=28) |")
    lines.append("|---|---|---:|---|---|---:|---:|---:|---:|")
    for k in substantive_keys:
        v = st_exp[k]
        p_perm = subst_perm_p[k][2]
        lines.append(
            f"| `{k}` | {SECONDARY_LABELS[k]} | {v['n_seeds']} | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | "
            f"{fmt_ci(v['t95_ci'], 3)} | {v['n_pos']}/{v['n_neg']}/{v['n_zero']} | {p_perm:.6g} | "
            f"{v['wilcoxon_p_two_sided']:.6g} | {subst_bh_q[k]:.6g} |"
        )
    lines.append("")

    lines.append("### 5B. Width-Matched Exploratory Pair & Monotonicity Bracketing (T9, Post-Hoc Exploratory)")
    lines.append("")
    lines.append(
        f"Because matching torus rank and `R(g)` Lie-dim gives 2x different state width (`D_T2`), `U` DOF, and `W` params "
        f"(`SU2_ch4` vs `SO4_ch2`, `SU2_ch8` vs `SO4_ch4`), we bracket the width confound two ways: "
        f"(1) **Within-family monotonicity:** doubling internal capacity (`ch2 -> ch4` in `SO(4)` raises 12-pair Q8 `comm` by `{so4_cap['mean_diff']:+.3f}`; "
        f"`ch4 -> ch8` in `U(1)` raises it by `{u1_cap['mean_diff']:+.3f}`), so `SO4_ch2`'s smaller width cannot explain its elevated collapse over `SU2_ch4`. "
        f"(2) **Width-matched pair in this exact cohort (`SU2_ch4__R_lin` vs `SO4_ch4__R_lin`, identical `D_T2 = 16`, `U DOF = 12/sym`, `W = 512`):** "
        f"`comm = 0.000` vs `1.000`, `Delta = {width_matched_t9['mean_diff']:+.4f} +/- {width_matched_t9['sd_diff']:.4f}`, "
        f"signs `{width_matched_t9['n_pos']}/{width_matched_t9['n_neg']}/{width_matched_t9['n_zero']}`, "
        f"exact tie-perm `p = {width_matched_t9['tie_perm_num']}/{width_matched_t9['tie_perm_den']} ({width_matched_t9['tie_perm_p_two_sided']:.6g})` (`[POST-HOC EXPLORATORY]`). "
        f"Note (N4): this pair trades rank matching for width matching (rank 4 vs 8, R Lie dim 12 vs 24, operator DOF 192 vs 288); "
        f"the rank change within SU(2) is bracketed by `R4 = {r4['mean_diff']:+.3f}`; floor vs ceiling, so the test is degenerate (`p =` the `n = 15` floor)."
    )
    lines.append("")

    # Section 6: Full Decomposition, Latin Baselines, and z-Partner Exclusion Table (T3, T4, T7)
    lines.append("## 6. Full Element / Coset / Sign-Given-Coset / Center-Flip / z-Partner Decomposition & Latin Baselines")
    lines.append("")
    lines.append("### 6A. Deterministic Split-Mask & Latin-Square Baselines (Bit-for-Bit Verified Against Stored `mask_uint64`)")
    lines.append("")
    lines.append("| Group | Stratum | Splits | Unique Masks | Per-Seed Unique | Transpose Pair? | Latin 100% Cosets? | Row/Col Mem | Latin Forced Mean [min, max] | Latin Uniform Cand |")
    lines.append("|---|---|---:|---:|---|---|---|---:|---|---:|")
    for grp, ldat in (("Q8", latin_q8), ("D4", latin_d4)):
        for st in ("8-pair", "12-pair"):
            lv = ldat[st]
            lines.append(
                f"| {grp} | {st} | {lv['n_splits']} | {lv['unique_masks']} | {lv['per_seed_unique_set']} | "
                f"{'YES' if lv['masks_are_transposes'] else 'n/a'} | {'YES' if lv['latin_fixes_100pct_cosets'] else 'n/a'} | "
                f"{lv['row_col_memorizer_acc']:.3f} | {lv['latin_uniquely_forced_mean']:.3f} "
                f"[{lv['latin_uniquely_forced_min']:.3f}, {lv['latin_uniquely_forced_max']:.3f}] | "
                f"{lv['latin_uniform_cand_mean']:.3f} |"
            )
    lines.append("")

    lines.append("### 6B. Complete 36-Row Decomposition (`6 Arms x 3 Strata x 2 Groups`)")
    lines.append("")
    lines.append(
        "On 12-pair splits, the flip column counts exact `center x center` block flips (`1*1 = -1` on Q8, `e*e = r2` on D4; "
        "`120` items total, zero trained twins); on 8-pair and overall strata it counts all items whose true label is central (`Central-label`)."
    )
    lines.append("")
    lines.append("| Group | Stratum | Arm | Train | Elem Acc [t95] | Coset Acc [t95] | Pooled sign-given-coset | Seed sign-given-coset (n) | NC Comm Rate [t95] | NC Partition (corr/swap/other) | Center / Central-Label Flips |")
    lines.append("|---|---|---|---:|---|---|---|---|---|---|---|")
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair", "overall"):
            for a in arms:
                dv = decomp[grp][st][a]
                c_lbl = f"{dv['center_flip']}/{dv['center_tot']}"
                lines.append(
                    f"| {grp} | {st} | `{a}` | {dv['train_acc']:.3f} | "
                    f"{dv['ho_mean']:.3f} {fmt_ci(dv['ho_t95'])} | "
                    f"{dv['coset_mean']:.3f} {fmt_ci(dv['coset_t95'])} | "
                    f"{dv['pooled_sgc']:.3f} ({dv['tot_elem_corr']}/{dv['tot_coset_corr']}) | "
                    f"{dv['seed_sgc_mean']:.3f} ({dv['seed_sgc_n']}) | "
                    f"{dv['comm_mean']:.3f} {fmt_ci(dv['comm_t95'])} | "
                    f"{dv['nc_corr']}/{dv['nc_swap']}/{dv['nc_other']} ({dv['tot_nc']}) | {c_lbl} |"
                )
    lines.append("")

    lines.append("### 6C. Central z-Partner Exclusion Table (T4 — Computed Directly from Stored `confusion_matrices`)")
    lines.append("")
    lines.append(
        "For each held-out item with true label `y`, `z*y` is its unique central partner (`-y` in Q8, `r2*y` in D4). "
        "Notice `SU2_ch4__R_lin` predicts `z*y` on **`0/960`** held-out Q8 items (`0/480` on 12-pair + `0/480` on 8-pair) "
        "and predicts the *true* label `y` on **`0/480`** D4 12-pair items — consistent with a label-level sign-exclusion pattern (cell-level rule untested; `C2`)."
    )
    lines.append("")
    lines.append("| Group | Stratum | Arm | True Label (y) | z-Partner (z*y) | Other Cosets | Total | z-Partner Rate |")
    lines.append("|---|---|---|---:|---:|---:|---:|---:|")
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair", "overall"):
            for a in arms:
                zv = z_table[grp][st][a]
                lines.append(
                    f"| {grp} | {st} | `{a}` | {zv['true']} | {zv['z_partner']} | {zv['other']} | {zv['total']} | {zv['z_rate']:.4f} |"
                )
    lines.append("")

    # Section 7: Readout-Coupled Correlate & Negative Operator Diagnostics (T6)
    lines.append("## 7. Operator Diagnostics & Readout-Coupled State Cosine Correlate (Mechanism Open — T6)")
    lines.append("")
    lines.append(
        "**Important mechanistic caveat (T6):** "
        f"1. **Operator diagnostics are negative:** Optimal-gauge relative anti-homomorphism residuals are `{opt_anti_lo:.2f}-{opt_anti_hi:.2f}` across all SU(2)/SO(4) rows, "
        f"and `SU(2)` center traces on Q8 are `~0` (`{su2_q8_ztr_lo:+.3f}` to `{su2_q8_ztr_hi:+.3f}`) rather than `-1` (expected if `R(g)` formed a faithful spin representation of Q8). "
        "Thus no arm learned a group representation or anti-representation; the effect is behavioural and its internal mechanism remains open. "
        f"2. **`cos(b(g,h), b(h,g))` is a readout-coupled correlate, NOT an independent mechanism measure:** Because `f_b` contains `W^T o`, "
        f"`b` already reflects the predicted output state (`|b_cos - o_cos| <= {max_bo_gap:.3f}` across all 24 rows). On 12-pair splits, `rev_nc` equals `all_nc` "
        "identically by construction, and commuting-pair cosine is trivially high because identical labels share the same output state. "
        f"8-pair Q8 shows perfect z-partner exclusion with only weak mean antipodality (`b_cos = {d_q8['SU2_ch4__R_lin']['b_cos_rev']:+.3f}`; `{100.0*d_q8['SU2_ch4__R_lin']['frac_anti']:.0f}%` of channels `< -0.5`). "
        "Because the mean is dominated by correctly answered items, this argues against antipodality being necessary but does not settle it (`C1`/`C2`). "
        "Testing feedforward/clamped (`o = 0`) hidden states (`C1`) is required before claiming any antipodality mechanism."
    )
    lines.append("")
    lines.append("| Group | Stratum | Arm | `cos(b(g,h),b(h,g))` rev_nc | `cos(o(g,h),o(h,g))` rev_nc | `cos(b)` comm ctrl | Ch Frac < -0.5 | Ch Frac > +0.5 | opt_anti (minCh) | orth_anti | opt_comm | Center Trace |")
    lines.append("|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|")
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair"):
            for a in arms:
                dv = decomp[grp][st][a]
                oa_s = f"{dv['opt_anti_mean']:.3f} ({dv['opt_anti_minch']:.3f})" if dv["opt_anti_mean"] is not None else "n/a"
                orth_s = f"{dv['orth_anti_mean']:.3f}" + ("*" if a.startswith("U1") else "")
                lines.append(
                    f"| {grp} | {st} | `{a}` | {dv['b_cos_rev']:+.3f} | {dv['o_cos_rev']:+.3f} | "
                    f"{dv['b_cos_comm']:+.3f} | {dv['frac_anti']:.3f} | {dv['frac_align']:.3f} | "
                    f"{oa_s} | {orth_s} | {dv['opt_comm_mean']:.3f} | {dv['ztr_mean']:+.3f} |"
                )
    lines.append("")
    lines.append("`*` Note: For `U1`, `orth_anti` is the complex unit-circle identity-gauge mean-absolute residual (incomparable metric space to 4x4 Frobenius norm); `opt_anti` is `n/a`. On 12-pair splits, `cos(b)` over `all_nc` equals `rev_nc` identically by construction (omitted as redundant).")
    lines.append("")

    # Section 8: Abelian Z4xZ2 Control & Random 8x8 Leak Detector (Separate Null Checks — T11)
    lines.append("## 8. Abelian `Z4 x Z2` Control & Random 8x8 Table Leak Detector (Separate Null Checks)")
    lines.append("")
    lines.append(
        "The 6 random-table leak-detector null checks (`2` independent balanced splits/seed = `30` splits/arm) are reported "
        "separately from the `m = 28` substantive BH-FDR family (T11). All 6 arms sit cleanly at `0.125` chance (all exact tie-perm `p >= 0.28`)."
    )
    lines.append("")
    lines.append("| Arm | Z4xZ2 Train | Z4xZ2 Held-Out [t95] | Random Table Train | Random Table Held-Out [t95] | vs 0.125 Exact Tie-Perm p | vs 0.125 Wilcoxon p |")
    lines.append("|---|---:|---|---:|---|---:|---:|")
    for a in arms:
        ab_s = R["summary"]["Z4xZ2"]["overall"][a]
        rt_s = R["summary"]["random_table"]["overall"][a]
        rk = f"random_table_{a}_vs_0125"
        rt_t = st_exp[rk]
        rt_pp = leak_perm_p[rk][2]
        lines.append(
            f"| `{a}` | {ab_s['train']['mean']:.3f} | {ab_s['ho']['mean']:.3f} {fmt_ci(ab_s['ho']['t95_ci'])} | "
            f"{rt_s['train']['mean']:.3f} | {rt_s['ho']['mean']:.3f} {fmt_ci(rt_s['ho']['t95_ci'])} | {rt_pp:.4f} | {rt_t['wilcoxon_p_two_sided']:.4f} |"
        )
    lines.append("")

    # Section 9: Open Next-Study Falsifiers (C1-C6)
    lines.append("## 9. Open Next-Study Falsifiers (`C1-C6` — Required Only for Mechanism / Generality Claims)")
    lines.append("")
    lines.append(
        "The following follow-up experiments are NOT needed to support the narrow `d395` claim above, but are required to "
        "establish an internal mechanism or generalize beyond Q8/D4:"
    )
    lines.append("")
    lines.append(
        "- **C1 (Feedforward & clamped-`o=0` antipodality test):** Deterministically regenerate checkpoints from locked code/seeds and compute "
        "`cos(M(R(h))U(g), M(R(g))U(h))` per channel plus `b` with mouth clamped at `o = 0` to separate transport geometry from readout feedback `W^T o`."
    )
    lines.append(
        "- **C2 (Cell-level prediction logging):** Log per-cell `(g, h)` predictions (not just aggregated confusion matrices) to test whether `SU(2)`'s "
        "z-partner exclusion follows a fixed cell-level sign rule and explain its `0/480` inversion on D4 12-pair."
    )
    lines.append(
        "- **C3 (2D / extended hyperparameter grids):** Push `SO4_ch2` below `cfg 0`, add off-diagonal `(lr_W, lr_op, wd_W)` points, and extend "
        "`SO4_ch4` and `U1_ch4` beyond their max edges to test whether any `SO(4)` configuration approaches `SU(2)`'s low twin-label rate."
    )
    lines.append(
        "- **C4 (Gradcheck error attribution):** On `SO4_ch2` sw600, separate finite-`beta` bias from tolerance error via `(beta=0.01, tol=1e-12)` "
        "and `(beta=0.003, tol=1e-6)`, and gradcheck at least one batch that hit the `2500`-step cap."
    )
    lines.append(
        "- **C5 (Frobenius-Schur generality falsifier):** Test new ambiguous held-out designs and higher-order groups (`Q_16 / Dic_n` vs `D_n`). "
        "The Frobenius-Schur hypothesis (quaternionic `-1` vs real `+1` faithful irrep indicator) predicts `SU(2)` resists twisted collapse on "
        "`Q_16 / Dic_n` and inverts on `D_n`, with `SO(4)` showing the reverse — treated strictly as an untested hypothesis until run."
    )
    lines.append(
        "- **C6 (Training-length sensitivity for `SO4_ch2`):** Run `1200` sweeps on dev seeds to confirm convergence beyond `SO4_ch2`'s `0.914` train fit at `600` sweeps."
    )
    lines.append("")

    # Section 10: Verbatim Provenance & Self-Attested Local Lock Disclosure (T12)
    lines.append("## 10. Verbatim SHA-256 Provenance & Local Lock Disclosure (T12)")
    lines.append("")
    lines.append(
        "> **External Anchor Disclosure (T12):** The lock was local only. That it preceded the fresh run is self-attested and "
        "cannot be proven after the fact. The promotion commit anchors these artifacts' contents only from commit time forward."
    )
    lines.append("")
    lines.append(f"- **Lock UTC (local):** `{R['execution']['locked_at_utc']}`")
    lines.append(f"- **Fresh Run Start UTC:** `{R['execution']['started_at_utc']}`")
    lines.append(f"- **Fresh Run End UTC:** `{R['execution']['finished_at_utc']}` (`{R['execution']['elapsed_sec']:.1f}s`)")
    lines.append(f"- **Lock Verified at Start & End:** `{R['execution']['prereg_verified_at_start']}` / `{R['execution']['prereg_verified_at_end']}`")
    lines.append("")
    lines.append("```text")
    lines.append(shasum_raw)
    lines.append("```")
    lines.append("")

    meta = {
        "decomp": decomp,
        "z_table": z_table,
        "latin_q8": latin_q8,
        "latin_d4": latin_d4,
        "substantive_keys": substantive_keys,
        "subst_perm_p": subst_perm_p,
        "subst_bh_q": subst_bh_q,
        "width_matched_t9": width_matched_t9,
        "elem_8p_xover_t10": elem_8p_xover_t10,
    }
    return "\n".join(lines), meta


def reconcile_disk_report(report_text: str, R: dict, D: dict, L: dict, meta: dict, hashes: dict[str, str]) -> list[str]:
    """Re-read REPORT.md from disk and assert exact agreement across tables, headline, and hashes."""
    logs: list[str] = []

    # 1. Markdown table column-count linting
    n_tables = lint_markdown_tables(report_text)
    logs.append(f"PASS [markdown_table_lint]: {n_tables} markdown tables linted with 0 column-count or separator errors")

    # 2. Reconcile R1-R4 primary table rows
    pt = R["primary_tests_holm4"]
    for rid, key, _ in PRIMARY_KEYS:
        v = pt[key]
        m = re.search(rf"^\|\s*\*\*{rid}\*\*\s*\|.*$", report_text, flags=re.MULTILINE)
        assert m is not None, f"Missing primary row {rid} in REPORT.md"
        row = m.group(0)
        assert f"{v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f}" in row, f"Mean/SD mismatch in {rid}"
        assert f"{v['median_diff']:+.4f} [{v['iqr_diff'][0]:+.4f}, {v['iqr_diff'][1]:+.4f}]" in row, f"Median/IQR mismatch in {rid}"
        assert fmt_ci(v["t95_ci"], 4) in row, f"t95 CI mismatch in {rid}"
        assert f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']}" in row, f"Signs mismatch in {rid}"
        assert f"{v['tie_perm_num']}/{v['tie_perm_den']}" in row, f"Tie-perm fraction mismatch in {rid}"
    logs.append("PASS [primary_table_reconcile]: R1-R4 rows (mean, SD, median, IQR, t95-CI, signs, tie-perm) verified against results.json")

    # 3. Reconcile all 36 decomposition rows
    n_decomp = 0
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair", "overall"):
            for a in L["arms"]:
                dv = meta["decomp"][grp][st][a]
                pat = rf"^\|\s*{grp}\s*\|\s*{st}\s*\|\s*`{a}`\s*\|.*$"
                m = re.search(pat, report_text, flags=re.MULTILINE)
                assert m is not None, f"Missing decomp row {grp}/{st}/{a}"
                row = m.group(0)
                assert f"({dv['tot_elem_corr']}/{dv['tot_coset_corr']})" in row
                assert f"{dv['nc_corr']}/{dv['nc_swap']}/{dv['nc_other']} ({dv['tot_nc']})" in row
                assert f"{dv['center_flip']}/{dv['center_tot']}" in row
                n_decomp += 1
    assert n_decomp == 36
    logs.append(f"PASS [decomp_36_reconcile]: all {n_decomp}/36 element/coset/sign-given-coset/NC-partition/center-flip rows reconciled against disk REPORT.md")

    # 4. Reconcile all 36 z-partner exclusion rows (T4)
    n_z = 0
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair", "overall"):
            for a in L["arms"]:
                zv = meta["z_table"][grp][st][a]
                needle = f"| {grp} | {st} | `{a}` | {zv['true']} | {zv['z_partner']} | {zv['other']} | {zv['total']} | {zv['z_rate']:.4f} |"
                assert needle in report_text, f"Missing/mismatched z-partner row: {needle}"
                n_z += 1
    assert n_z == 36
    logs.append(f"PASS [z_partner_36_reconcile]: all {n_z}/36 z-partner exclusion rows reconciled against confusion_matrices")

    # 5. Reconcile all 24 readout-coupled state cosine rows
    n_anti = 0
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair"):
            for a in L["arms"]:
                dv = meta["decomp"][grp][st][a]
                bc_s = re.escape(f"{dv['b_cos_rev']:+.3f}")
                oc_s = re.escape(f"{dv['o_cos_rev']:+.3f}")
                pat = rf"^\|\s*{grp}\s*\|\s*{st}\s*\|\s*`{a}`\s*\|\s*{bc_s}\s*\|\s*{oc_s}\s*\|"
                assert re.search(pat, report_text, flags=re.MULTILINE), f"State cosine mismatch on {grp}/{st}/{a}"
                n_anti += 1
    assert n_anti == 24
    logs.append(f"PASS [state_cosine_24_reconcile]: all {n_anti}/24 b(g,h)/o(g,h) readout-coupled rows reconciled against disk REPORT.md")

    # 6. Reconcile all 28 substantive secondary rows + BH-FDR q (T11)
    for k in meta["substantive_keys"]:
        q_s = f"{meta['subst_bh_q'][k]:.6g}"
        pat = rf"^\|\s*`{re.escape(k)}`\s*\|.*\|\s*{re.escape(q_s)}\s*\|$"
        assert re.search(pat, report_text, flags=re.MULTILINE), f"Missing/mismatched substantive BH row for {k}"
    logs.append(f"PASS [substantive_bh28_reconcile]: all {len(meta['substantive_keys'])}/28 substantive secondary contrasts (leak detectors split out) reconciled")

    # 7. Reconcile all 36 gradcheck rows
    for g in R["gradchecks"]:
        bw, bu, br = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        needle = f"{bw['cosine']:.5f} ({bw['rel_err']:.4f}) | {bu['cosine']:.5f} ({bu['rel_err']:.4f}) | {br['cosine']:.5f} ({br['rel_err']:.4f})"
        assert needle in report_text, f"Gradcheck row missing/mismatch for {g['arm']} {g['checkpoint']} {g['regime']}"
    logs.append(f"PASS [gradcheck_reconcile]: all {len(R['gradchecks'])} gradcheck rows (cos + rel_err) verified on disk")

    # 8. Reconcile banned phrasing absence (T1, T6, N1, N3, N9)
    for banned in (
        "BOTH LIE-GROUP GEOMETRY AND RANK MODULATE",
        "confirms the antipodality hypothesis",
        "LIE-GROUP GEOMETRY CONFIRMED",
        "self-attested until committed",
        "self-attested until the lock",
        "confirming zero gradient-formula bug",
        "direct counterexample",
    ):
        assert banned not in report_text, f"Banned overclaim phrase found in REPORT.md: {banned}"
    logs.append("PASS [overclaim_guard]: zero retracted/banned headline, lock, gradcheck, or antipodality phrases in REPORT.md")

    # 9. Reconcile all SHA-256 digests (N10)
    for fn, digest in hashes.items():
        assert digest in report_text, f"Missing SHA-256 digest for {fn} in REPORT.md"
    logs.append(f"PASS [sha256_reconcile]: {len(hashes)} external shasum -a 256 digests present in REPORT.md; the {len(L['code_and_dev_sha256'])} locked code/dev digests match PREREG_LOCK.json")

    return logs


def main() -> None:
    if os.path.exists(PROV_LOG_PATH):
        os.remove(PROV_LOG_PATH)

    L = json.load(open(LOCK_PATH))
    D = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    files_to_hash = [
        "group_tasks.py",
        "ep_rank_control.py",
        "dev_sweep.py",
        "run_rank_control.py",
        "dev_sweep.json",
        "PREREG_LOCK.json",
        "results.json",
        "generate_report.py",
    ]
    hashes, shasum_raw = run_shasum_table(files_to_hash)

    for fn, expected in L["code_and_dev_sha256"].items():
        assert hashes[fn] == expected, f"LOCK MISMATCH on {fn}: expected {expected}, got {hashes[fn]}"
        assert R["prereg_lock"]["code_and_dev_sha256"][fn] == expected, f"results.prereg_lock mismatch on {fn}"

    prov_logs: list[str] = [
        f"PASS [lock_verification]: all {len(L['code_and_dev_sha256'])} locked files match PREREG_LOCK.json and results.json bit-for-bit via external shasum -a 256",
    ]
    rec_logs, rebuilt_primary_diffs = reconcile_primary_from_raw(R)
    prov_logs.extend(rec_logs)

    report_md, meta = build_report(R, D, L, rebuilt_primary_diffs, hashes, shasum_raw)

    tmp_report = REPORT_PATH + ".tmp"
    with open(tmp_report, "w") as f:
        f.write(report_md)
    os.replace(tmp_report, REPORT_PATH)

    with open(REPORT_PATH) as f:
        disk_text = f.read()
    prov_logs.extend(reconcile_disk_report(disk_text, R, D, L, meta, hashes))
    report_sha = sha256_file(REPORT_PATH)
    prov_logs.append(f"PASS [report_disk_hash]: REPORT.md sha256 (hashlib) = {report_sha} ({len(disk_text)} chars)")
    prov_logs.append("ALL CHECKS PASSED (EXIT=0)")

    with open(PROV_LOG_PATH, "w") as f:
        f.write("\n".join(prov_logs) + "\n")

    for line in prov_logs:
        print(line, flush=True)


if __name__ == "__main__":
    main()

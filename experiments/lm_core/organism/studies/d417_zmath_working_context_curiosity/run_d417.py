"""
Stage 3B Side Experiment (`d417_zmath_working_context_curiosity`):
Pre-Registered Confirmatory Runner over Real Wikidata `Z_math` (`Z_L3_fc_lohe_g10`)
vs Matched Haar Orthogonal Control (`Z_NULL_haar_random`).

Disjoint Seeds:
  - Dev seeds:   [41701, 41702, 41703] (`--run-dev`)
  - Fresh seeds: 41711..41730 (`n = 20`, `--run-fresh`)
  - Exact py vs py -O determinism check: `--verify-seed 41711`

Pre-Registered Primary Holm-Bonferroni Family (`m = 4`, alpha = 0.05, exact 2^20 DP Wilcoxon):
  1. `ZM1_SNR_Minus_Random_AllEntities`:
       `SNR_Active_Zmath - Random_Informative_Zmath` (All held-out entities, Bridge v2 10-probe pool).
  2. `ZM2a_Latch_Minus_Passive_Zmath`:
       `Latch_ON_Zmath - Passive_Decay_Zmath` (Continuous-time working-context recall across 3 real
       other-country Wikidata distractors + 9.0 tu silence).
  3. `ZM2b_Latch_Minus_MidDelayWCZero_Zmath`:
       `Latch_ON_Zmath - MidDelay_WCZero_Zmath` (Strict paired causal ablation `wc[:] = 0.0` while obs OFF).
  4. `ZM3_EPSR_Minus_EPMF_SelectiveMacro`:
       `EP_SR_Zmath - EP_ModelFree_Zmath` (Policy-level selective 2-of-4 language revaluation macro
       4-language accuracy on held-out unseen Wikidata entities, SR critic OFF at eval).

Secondary Family (`m = 13`, BH & BY FDR-controlled):
  Covers `SNR - BareDelta`, `SNR - Blind`, `SNR_Zmath - SNR_Haar`, Top-2 subset, Language-excluded
  8-probe subset, `Latch - SlowPassive_NoShield`, `Latch_Zmath - Latch_Haar`, `EP_SR - EP_PermSR`,
  `EP_SR_Zmath - EP_SR_Haar`, Flipped-language `EP_SR - EP_MF`, and Full 4-of-4 flip `EP_SR - EP_MF`.

Also computes a single non-overlapping canonical fixed-split (`train+val+test -> fresh_test`)
entity-level paired exact McNemar & 10,000-resample bootstrap check to explicitly bound any
finite-corpus split-overlap correlation across the 20 repeated stratified splits.

Zero ML libraries. Zero bare `assert` statements (`_require(...)`).
CPU cap: <= 2 workers, strict 1-thread BLAS/Numba env vars.
"""
from __future__ import annotations

import argparse
import datetime
import json
import math
import os
import platform
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

OUT_ROOT = Path(__file__).resolve().parent
CACHE_DIR_NB = OUT_ROOT / ".numba_cache"
CACHE_DIR_NB.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(CACHE_DIR_NB)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

sys.path.insert(0, str(OUT_ROOT))

import numba  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy import stats  # noqa: E402

from d417_data import (  # noqa: E402
    BRIDGE_V2_PROBE_PROPS,
    NO_LANG_PROBE_PROPS,
    _require,
    file_sha256,
    load_wikidata_zmath_dataset,
    make_canonical_fixed_split,
    make_stratified_split,
)
from d417_engine import (  # noqa: E402
    PCA_DIM,
    ZM1_RIDGE,
    ZM2_DT,
    ZM2_KAPPA_FB,
    ZM2_MID_ABLATE_STEP,
    ZM2_MU_S,
    ZM2_N_TRIALS,
    ZM2_NOISE_STD,
    ZM2_RIDGE,
    ZM2_SEG_STEPS,
    ZM2_TAU_PASSIVE_FAST,
    ZM2_TAU_PASSIVE_SLOW,
    ZM2_WC_OCC_INH,
    ZM2_WC_WELL,
    ZM3_EVAL_TOL,
    ZM3_GRADCHECK_BETAS,
    ZM3_P_BODY,
    ZM3_PHASE1_EP_EPOCHS,
    ZM3_PHASE2_EP_EPOCHS,
    ZM3_PROD_BETA,
    ZM3_RIDGE,
    ZM3_T_ACT,
    ZM3_TRAIN_TOL,
    export_d417_observatory_replay,
    run_zm1_on_split,
    run_zm2_on_split,
    run_zm3_on_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_RESULTS_PATH = OUT_ROOT / "results_dev.json"
FRESH_RESULTS_PATH = OUT_ROOT / "results_d417.json"
REPLAY_PATH = OUT_ROOT / "artifacts" / "d417_zmath_bridge_replay.jsonl"

DEV_SEEDS = [41701, 41702, 41703]
FRESH_SEEDS = list(range(41711, 41731))  # n = 20 disjoint fresh seeds

LOCKED_FILES = [
    "d417_data.py",
    "d417_engine.py",
    "run_d417.py",
    "generate_report.py",
    "results_dev.json",
]

PRIMARY_CONTRASTS = [
    "ZM1_SNR_Minus_Random_AllEntities",
    "ZM2a_Latch_Minus_Passive_Zmath",
    "ZM2b_Latch_Minus_MidDelayWCZero_Zmath",
    "ZM3_EPSR_Minus_EPMF_SelectiveMacro",
]

SECONDARY_CONTRASTS = [
    "ZM1s_SNR_Minus_BareDeltaUnit_All",
    "ZM1s_SNR_Minus_BareDeltaRaw_All",
    "ZM1s_SNR_Minus_Blind_All",
    "ZM1s_SNR_Zmath_Minus_Haar_All",
    "ZM1s_SNR_Minus_Random_Top2",
    "ZM1s_SNR_Minus_BareDeltaUnit_Top2",
    "ZM1s_NoLang_SNR_Minus_Random_All",
    "ZM1s_NoLang_SNR_Minus_BareDeltaUnit_All",
    "ZM2s_Latch_Minus_SlowPassive_NoShield",
    "ZM2s_Latch_Zmath_Minus_Haar",
    "ZM3s_EPSR_Minus_PermSR_SelectiveMacro",
    "ZM3s_EPSR_Zmath_Minus_Haar_SelectiveMacro",
    "ZM3s_EPSR_Minus_EPMF_FlippedLangs",
    "ZM3s_EPSR_Minus_EPMF_FullFlipMacro",
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def library_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "numba": numba.__version__,
        "platform": platform.platform(),
    }


# =============================================================================
# Exact 2^n Integer Dynamic-Programming Wilcoxon Signed-Rank Test + Adjustments
# =============================================================================

def exact_dp_wilcoxon_p(diffs: np.ndarray) -> tuple[int, int, float]:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n = int(len(nz))
    if n == 0:
        return 1, 1, 1.0
    ranks = stats.rankdata(np.abs(nz))
    r2 = np.rint(2.0 * ranks).astype(np.int64)
    _require(bool(np.allclose(2.0 * ranks, r2, atol=1e-12)), "Midranks * 2 must be exact integers")
    total_s = int(np.sum(r2))
    w_pos = int(np.sum(r2[nz > 0.0]))
    w_min = min(w_pos, total_s - w_pos)

    dp = np.zeros(total_s + 1, dtype=np.int64)
    dp[0] = 1
    for v in r2:
        iv = int(v)
        nxt = dp.copy()
        nxt[iv:] += dp[:-iv]
        dp = nxt

    den = 1 << n
    _require(int(np.sum(dp)) == den, f"DP total count mismatch: {int(np.sum(dp))} != {den}")
    ws = np.arange(total_s + 1, dtype=np.int64)
    tail_mask = np.minimum(ws, total_s - ws) <= w_min
    num = int(np.sum(dp[tail_mask]))
    return num, den, num / float(den)


def unit_verify_dp_wilcoxon() -> dict[str, Any]:
    """Verify exact DP Wilcoxon against 2^10 brute-force enumeration with ties."""
    sample = np.array([0.12, -0.05, 0.12, 0.0, 0.30, -0.12, 0.08, 0.20, -0.05, 0.41], dtype=np.float64)
    num_dp, den_dp, p_dp = exact_dp_wilcoxon_p(sample)
    nz = sample[sample != 0.0]
    r2 = np.rint(2.0 * stats.rankdata(np.abs(nz))).astype(np.int64)
    tot = int(np.sum(r2))
    w_pos = int(np.sum(r2[nz > 0]))
    w_min = min(w_pos, tot - w_pos)
    n = len(nz)
    bf_num = 0
    for mask in range(1 << n):
        s_val = 0
        for j in range(n):
            if (mask >> j) & 1:
                s_val += int(r2[j])
        if min(s_val, tot - s_val) <= w_min:
            bf_num += 1
    _require(num_dp == bf_num and den_dp == (1 << n), f"DP vs brute-force mismatch: {num_dp}/{den_dp} vs {bf_num}/{1<<n}")
    return {"verified": True, "n_nz": n, "num": num_dp, "den": den_dp, "p": p_dp}


def holm_adjust(pvals: dict[str, float]) -> dict[str, float]:
    m = len(pvals)
    order = sorted(pvals.keys(), key=lambda k: pvals[k])
    out: dict[str, float] = {}
    rmax = 0.0
    for idx, k in enumerate(order):
        adj = min(1.0, pvals[k] * (m - idx))
        rmax = max(rmax, adj)
        out[k] = float(rmax)
    return out


def bh_and_by_adjust(pvals: dict[str, float]) -> tuple[dict[str, float], dict[str, float]]:
    m = len(pvals)
    order = sorted(pvals.keys(), key=lambda k: pvals[k])
    h_m = sum(1.0 / float(i) for i in range(1, m + 1))
    bh_raw = [pvals[k] * m / float(i + 1) for i, k in enumerate(order)]
    by_raw = [pvals[k] * m * h_m / float(i + 1) for i, k in enumerate(order)]
    bh_mon = [0.0] * m
    by_mon = [0.0] * m
    cur_bh, cur_by = 1.0, 1.0
    for i in range(m - 1, -1, -1):
        cur_bh = min(cur_bh, bh_raw[i])
        cur_by = min(cur_by, by_raw[i])
        bh_mon[i] = float(min(1.0, cur_bh))
        by_mon[i] = float(min(1.0, cur_by))
    return (
        {k: bh_mon[i] for i, k in enumerate(order)},
        {k: by_mon[i] for i, k in enumerate(order)},
    )


def summarize_paired_contrast(diffs: list[float], seeds: list[int], n_boot: int = 10000) -> dict[str, Any]:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    n = len(d)
    nz = d[d != 0.0]
    n_pos = int(np.sum(d > 0.0))
    n_neg = int(np.sum(d < 0.0))
    n_zero = int(np.sum(d == 0.0))
    mean_v = float(np.mean(d))
    sd_v = float(np.std(d, ddof=1)) if n > 1 else 0.0
    half_t = float(stats.t.ppf(0.975, df=n - 1)) * sd_v / math.sqrt(n) if n > 1 else 0.0
    rng = np.random.default_rng(20261128)
    bidx = rng.integers(0, n, size=(n_boot, n))
    bmeans = np.mean(d[bidx], axis=1)
    blo, bhi = np.percentile(bmeans, [2.5, 97.5])
    q25, med, q75 = np.percentile(d, [25.0, 50.0, 75.0])

    num, den, p_dp = exact_dp_wilcoxon_p(d)
    sign_p = float(stats.binomtest(min(n_pos, n_neg), len(nz), 0.5, alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    has_abs_ties = bool(len(np.unique(np.abs(d))) < len(d))
    has_zeros = bool(np.any(d == 0.0))
    pratt_method = "norm-approx" if (has_abs_ties or has_zeros) else "exact"
    pratt_p = float(stats.wilcoxon(d, zero_method="pratt", alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    if n > 1 and sd_v > 0.0:
        t_p = float(stats.ttest_1samp(d, 0.0).pvalue)
    elif n > 1 and abs(mean_v) > 0.0:
        t_p = 0.0
    else:
        t_p = 1.0

    loo_ps = []
    for i in range(n):
        _, _, lp = exact_dp_wilcoxon_p(np.delete(d, i))
        loo_ps.append((lp, int(seeds[i])))
    worst_loo_p = max(x[0] for x in loo_ps) if loo_ps else 1.0
    worst_seeds = [s for lp, s in loo_ps if abs(lp - worst_loo_p) < 1e-15]

    return {
        "n": int(n),
        "mean_diff": mean_v,
        "sd_diff": sd_v,
        "t95_lo": float(mean_v - half_t),
        "t95_hi": float(mean_v + half_t),
        "boot95_lo": float(blo),
        "boot95_hi": float(bhi),
        "median": float(med),
        "iqr_lo": float(q25),
        "iqr_hi": float(q75),
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_zero": n_zero,
        "dp_wilcoxon_num": int(num),
        "dp_wilcoxon_den": int(den),
        "dp_wilcoxon_p_two_sided": float(p_dp),
        "sign_p_two_sided": float(sign_p),
        "pratt_p_two_sided": float(pratt_p),
        "pratt_method": pratt_method,
        "paired_t_p_two_sided": float(t_p),
        "worst_loo_p": float(worst_loo_p),
        "worst_loo_seeds": worst_seeds,
        "seed_diffs": [float(v) for v in diffs],
    }


def paired_entity_mcnemar_and_boot(a_hits: list[int], b_hits: list[int], seed: int = 41799) -> dict[str, Any]:
    a = np.asarray(a_hits, dtype=np.int64)
    b = np.asarray(b_hits, dtype=np.int64)
    _require(len(a) == len(b) and len(a) > 0, "Mismatched entity hit vectors")
    n10 = int(np.sum((a == 1) & (b == 0)))
    n01 = int(np.sum((a == 0) & (b == 1)))
    mcnemar_p = float(stats.binomtest(min(n10, n01), n10 + n01, 0.5, alternative="two-sided").pvalue) if (n10 + n01) > 0 else 1.0
    diff = (a - b).astype(np.float64)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(diff), size=(10000, len(diff)))
    bmeans = diff[idx].mean(axis=1)
    blo, bhi = np.percentile(bmeans, [2.5, 97.5])
    return {
        "n_items": int(len(a)),
        "mean_a": float(np.mean(a)),
        "mean_b": float(np.mean(b)),
        "diff": float(np.mean(diff)),
        "boot95_lo": float(blo),
        "boot95_hi": float(bhi),
        "n10_a_wins": n10,
        "n01_b_wins": n01,
        "exact_mcnemar_p_two_sided": mcnemar_p,
    }


# =============================================================================
# Per-Seed Execution Worker
# =============================================================================

_WORKER_DATA: dict[str, Any] | None = None


def _get_worker_data() -> dict[str, Any]:
    global _WORKER_DATA
    if _WORKER_DATA is None:
        _WORKER_DATA = load_wikidata_zmath_dataset()
    return _WORKER_DATA


def run_single_seed(seed: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    ds = _get_worker_data()
    records = ds["records"]
    Z_L3 = ds["Z_L3"]
    Z_HAAR = ds["Z_HAAR"]
    top8 = ds["top8_countries"]
    zm3_cs = ds["zm3_top8_countries"]
    zm3_ls = ds["zm3_top4_langs"]

    # Shared entity split for ZM1 & ZM2 (zero overlap, v4_train never in test!)
    tr12, te12 = make_stratified_split(records, seed, "country", set(top8), test_frac=0.50)

    # ZM1: Bridge v2 10-probe pool + Language-excluded 8-probe diagnostic pool
    zm1_z = run_zm1_on_split(records, Z_L3, top8, tr12, te12, BRIDGE_V2_PROBE_PROPS, rng_seed=seed + 1000)
    zm1_h = run_zm1_on_split(records, Z_HAAR, top8, tr12, te12, BRIDGE_V2_PROBE_PROPS, rng_seed=seed + 1000)
    zm1_nl_z = run_zm1_on_split(records, Z_L3, top8, tr12, te12, NO_LANG_PROBE_PROPS, rng_seed=seed + 1100)
    zm1_nl_h = run_zm1_on_split(records, Z_HAAR, top8, tr12, te12, NO_LANG_PROBE_PROPS, rng_seed=seed + 1100)

    # ZM2: Continuous-time bistable LG working-context latch across 3 real distractors + 9 tu silence
    zm2_z = run_zm2_on_split(records, Z_L3, top8, tr12, te12, rng_seed=seed + 2000, n_trials=ZM2_N_TRIALS)
    zm2_h = run_zm2_on_split(records, Z_HAAR, top8, tr12, te12, rng_seed=seed + 2000, n_trials=ZM2_N_TRIALS)

    # ZM3: Forward-only local centered +-beta EP + 2-hop SR selective language revaluation
    tr3, te3 = make_stratified_split(
        records, seed + 300, "lang", set(zm3_ls), extra_filter=("country", set(zm3_cs)), test_frac=0.50
    )
    zm3_z = run_zm3_on_split(records, Z_L3, zm3_cs, zm3_ls, tr3, te3, rng_seed=seed + 3000, run_gradcheck=True)
    zm3_h = run_zm3_on_split(records, Z_HAAR, zm3_cs, zm3_ls, tr3, te3, rng_seed=seed + 3000, run_gradcheck=False)

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "zm1": {
            "Z_L3": zm1_z,
            "Z_HAAR": zm1_h,
            "Z_L3_no_lang": zm1_nl_z,
            "Z_HAAR_no_lang": zm1_nl_h,
        },
        "zm2": {
            "Z_L3": zm2_z,
            "Z_HAAR": zm2_h,
        },
        "zm3": {
            "Z_L3": zm3_z,
            "Z_HAAR": zm3_h,
        },
    }


def run_canonical_fixed_split_audit(ds: dict[str, Any], seed: int = 41799) -> dict[str, Any]:
    """
    Single non-overlapping canonical split (`train+val+test -> fresh_test`, ZERO split overlap)
    with entity-level exact McNemar & 10,000-resample paired bootstrap CIs!
    """
    records = ds["records"]
    Z_L3 = ds["Z_L3"]
    Z_HAAR = ds["Z_HAAR"]
    top8 = ds["top8_countries"]
    zm3_cs = ds["zm3_top8_countries"]
    zm3_ls = ds["zm3_top4_langs"]

    tr12, te12 = make_canonical_fixed_split(records, "country", set(top8))
    zm1_z = run_zm1_on_split(records, Z_L3, top8, tr12, te12, BRIDGE_V2_PROBE_PROPS, rng_seed=seed + 10, return_per_entity=True)
    zm1_h = run_zm1_on_split(records, Z_HAAR, top8, tr12, te12, BRIDGE_V2_PROBE_PROPS, rng_seed=seed + 10, return_per_entity=True)
    zm2_z = run_zm2_on_split(records, Z_L3, top8, tr12, te12, rng_seed=seed + 20, n_trials=len(te12), return_per_trial=True)
    zm2_h = run_zm2_on_split(records, Z_HAAR, top8, tr12, te12, rng_seed=seed + 20, n_trials=len(te12), return_per_trial=True)

    tr3, te3 = make_canonical_fixed_split(records, "lang", set(zm3_ls), extra_filter=("country", set(zm3_cs)))
    zm3_z = run_zm3_on_split(records, Z_L3, zm3_cs, zm3_ls, tr3, te3, rng_seed=seed + 30, run_gradcheck=False, return_per_entity=True)
    zm3_h = run_zm3_on_split(records, Z_HAAR, zm3_cs, zm3_ls, tr3, te3, rng_seed=seed + 30, run_gradcheck=False, return_per_entity=True)

    pe1_z = zm1_z["per_entity"]
    pe1_h = zm1_h["per_entity"]
    pt2_z = zm2_z["per_trial"]
    pt2_h = zm2_h["per_trial"]
    pe3_sr = zm3_z["selective_reval"]["arms"]["ep_sr"]["per_entity_hits"]
    pe3_mf = zm3_z["selective_reval"]["arms"]["ep_mf"]["per_entity_hits"]
    pe3_pm = zm3_z["selective_reval"]["arms"]["ep_perm_sr"]["per_entity_hits"]
    pe3_hr = zm3_h["selective_reval"]["arms"]["ep_sr"]["per_entity_hits"]
    pe3_l = zm3_z["selective_reval"]["arms"]["ep_sr"]["per_entity_lang"]

    # Macro-balanced 4-language paired bootstrap on canonical fixed split for ZM3
    rng_b = np.random.default_rng(seed + 31)
    l_arr = np.array(pe3_l, dtype=np.int64)
    sr_arr = np.array(pe3_sr, dtype=np.float64)
    mf_arr = np.array(pe3_mf, dtype=np.float64)
    pm_arr = np.array(pe3_pm, dtype=np.float64)
    hr_arr = np.array(pe3_hr, dtype=np.float64)

    def macro_boot(a_v: np.ndarray, b_v: np.ndarray) -> dict[str, float]:
        diffs_b = np.zeros(10000, dtype=np.float64)
        for lid in range(4):
            m = np.where(l_arr == lid)[0]
            bi = rng_b.integers(0, len(m), size=(10000, len(m)))
            diffs_b += 0.25 * (a_v[m][bi].mean(axis=1) - b_v[m][bi].mean(axis=1))
        obs = float(np.mean([np.mean(a_v[l_arr == k]) - np.mean(b_v[l_arr == k]) for k in range(4)]))
        lo, hi = np.percentile(diffs_b, [2.5, 97.5])
        return {"macro_diff": obs, "boot95_lo": float(lo), "boot95_hi": float(hi)}

    return {
        "split_desc": "canonical_fixed_nonoverlapping (train+val+test -> fresh_test)",
        "zm1_n_train": zm1_z["n_train"],
        "zm1_n_fresh_test": zm1_z["n_test"],
        "zm3_n_train": zm3_z["n_train"],
        "zm3_n_fresh_test": zm3_z["n_test"],
        "zm1_snr_vs_rand": paired_entity_mcnemar_and_boot(pe1_z["snr"], pe1_z["random_informative"], seed=seed + 1),
        "zm1_snr_vs_baredelta": paired_entity_mcnemar_and_boot(pe1_z["snr"], pe1_z["bare_delta_unit"], seed=seed + 2),
        "zm1_snr_vs_blind": paired_entity_mcnemar_and_boot(pe1_z["snr"], pe1_z["blind"], seed=seed + 3),
        "zm1_snr_zmath_vs_haar": paired_entity_mcnemar_and_boot(pe1_z["snr"], pe1_h["snr"], seed=seed + 4),
        "zm2_latch_vs_passive": paired_entity_mcnemar_and_boot(pt2_z["latch_on"], pt2_z["passive_decay"], seed=seed + 5),
        "zm2_latch_vs_wczero": paired_entity_mcnemar_and_boot(pt2_z["latch_on"], pt2_z["mid_delay_wc_zero"], seed=seed + 6),
        "zm2_latch_vs_slowpass": paired_entity_mcnemar_and_boot(pt2_z["latch_on"], pt2_z["slow_passive_noshield"], seed=seed + 7),
        "zm2_latch_zmath_vs_haar": paired_entity_mcnemar_and_boot(pt2_z["latch_on"], pt2_h["latch_on"], seed=seed + 8),
        "zm3_sr_vs_mf_raw": paired_entity_mcnemar_and_boot(pe3_sr, pe3_mf, seed=seed + 9),
        "zm3_sr_vs_perm_raw": paired_entity_mcnemar_and_boot(pe3_sr, pe3_pm, seed=seed + 10),
        "zm3_sr_zmath_vs_haar_raw": paired_entity_mcnemar_and_boot(pe3_sr, pe3_hr, seed=seed + 11),
        "zm3_sr_vs_mf_macro": macro_boot(sr_arr, mf_arr),
        "zm3_sr_vs_perm_macro": macro_boot(sr_arr, pm_arr),
        "zm3_sr_zmath_vs_haar_macro": macro_boot(sr_arr, hr_arr),
        "zm3_macro_means": {
            "ep_sr_zmath": zm3_z["selective_reval"]["arms"]["ep_sr"]["macro_4lang"],
            "ep_mf_zmath": zm3_z["selective_reval"]["arms"]["ep_mf"]["macro_4lang"],
            "ep_perm_zmath": zm3_z["selective_reval"]["arms"]["ep_perm_sr"]["macro_4lang"],
            "ep_sr_haar": zm3_h["selective_reval"]["arms"]["ep_sr"]["macro_4lang"],
        },
    }


def extract_contrasts(runs: list[dict[str, Any]]) -> tuple[dict[str, list[float]], dict[str, list[float]]]:
    prim: dict[str, list[float]] = {k: [] for k in PRIMARY_CONTRASTS}
    sec: dict[str, list[float]] = {k: [] for k in SECONDARY_CONTRASTS}
    for r in runs:
        z1 = r["zm1"]["Z_L3"]
        h1 = r["zm1"]["Z_HAAR"]
        z1nl = r["zm1"]["Z_L3_no_lang"]
        z2 = r["zm2"]["Z_L3"]
        h2 = r["zm2"]["Z_HAAR"]
        z3 = r["zm3"]["Z_L3"]
        h3 = r["zm3"]["Z_HAAR"]

        prim["ZM1_SNR_Minus_Random_AllEntities"].append(z1["all_acc"]["snr"] - z1["all_acc"]["random_informative"])
        prim["ZM2a_Latch_Minus_Passive_Zmath"].append(z2["acc"]["latch_on"] - z2["acc"]["passive_decay"])
        prim["ZM2b_Latch_Minus_MidDelayWCZero_Zmath"].append(z2["acc"]["latch_on"] - z2["acc"]["mid_delay_wc_zero"])
        prim["ZM3_EPSR_Minus_EPMF_SelectiveMacro"].append(
            z3["selective_reval"]["arms"]["ep_sr"]["macro_4lang"]
            - z3["selective_reval"]["arms"]["ep_mf"]["macro_4lang"]
        )

        sec["ZM1s_SNR_Minus_BareDeltaUnit_All"].append(z1["all_acc"]["snr"] - z1["all_acc"]["bare_delta_unit"])
        sec["ZM1s_SNR_Minus_BareDeltaRaw_All"].append(z1["all_acc"]["snr"] - z1["all_acc"]["bare_delta_raw"])
        sec["ZM1s_SNR_Minus_Blind_All"].append(z1["all_acc"]["snr"] - z1["all_acc"]["blind"])
        sec["ZM1s_SNR_Zmath_Minus_Haar_All"].append(z1["all_acc"]["snr"] - h1["all_acc"]["snr"])
        sec["ZM1s_SNR_Minus_Random_Top2"].append(z1["top2_acc"]["snr"] - z1["top2_acc"]["random_informative"])
        sec["ZM1s_SNR_Minus_BareDeltaUnit_Top2"].append(z1["top2_acc"]["snr"] - z1["top2_acc"]["bare_delta_unit"])
        sec["ZM1s_NoLang_SNR_Minus_Random_All"].append(z1nl["all_acc"]["snr"] - z1nl["all_acc"]["random_informative"])
        sec["ZM1s_NoLang_SNR_Minus_BareDeltaUnit_All"].append(z1nl["all_acc"]["snr"] - z1nl["all_acc"]["bare_delta_unit"])
        sec["ZM2s_Latch_Minus_SlowPassive_NoShield"].append(z2["acc"]["latch_on"] - z2["acc"]["slow_passive_noshield"])
        sec["ZM2s_Latch_Zmath_Minus_Haar"].append(z2["acc"]["latch_on"] - h2["acc"]["latch_on"])
        sec["ZM3s_EPSR_Minus_PermSR_SelectiveMacro"].append(
            z3["selective_reval"]["arms"]["ep_sr"]["macro_4lang"]
            - z3["selective_reval"]["arms"]["ep_perm_sr"]["macro_4lang"]
        )
        sec["ZM3s_EPSR_Zmath_Minus_Haar_SelectiveMacro"].append(
            z3["selective_reval"]["arms"]["ep_sr"]["macro_4lang"]
            - h3["selective_reval"]["arms"]["ep_sr"]["macro_4lang"]
        )
        sec["ZM3s_EPSR_Minus_EPMF_FlippedLangs"].append(
            z3["selective_reval"]["arms"]["ep_sr"]["flipped_fr_en"]
            - z3["selective_reval"]["arms"]["ep_mf"]["flipped_fr_en"]
        )
        sec["ZM3s_EPSR_Minus_EPMF_FullFlipMacro"].append(
            z3["full_flip_reval"]["arms"]["ep_sr"]["macro_4lang"]
            - z3["full_flip_reval"]["arms"]["ep_mf"]["macro_4lang"]
        )
    return prim, sec


def compute_statistical_tables(runs: list[dict[str, Any]], seeds: list[int]) -> tuple[dict[str, Any], dict[str, Any]]:
    prim_diffs, sec_diffs = extract_contrasts(runs)
    primary_tests = {k: summarize_paired_contrast(prim_diffs[k], seeds) for k in PRIMARY_CONTRASTS}
    holm_p = holm_adjust({k: primary_tests[k]["dp_wilcoxon_p_two_sided"] for k in PRIMARY_CONTRASTS})
    for k in PRIMARY_CONTRASTS:
        primary_tests[k]["holm_dp_wilcoxon_p_two_sided"] = holm_p[k]

    secondary_tests = {k: summarize_paired_contrast(sec_diffs[k], seeds) for k in SECONDARY_CONTRASTS}
    bh_q, by_q = bh_and_by_adjust({k: secondary_tests[k]["dp_wilcoxon_p_two_sided"] for k in SECONDARY_CONTRASTS})
    for k in SECONDARY_CONTRASTS:
        secondary_tests[k]["bh_fdr_q"] = bh_q[k]
        secondary_tests[k]["by_fdr_q"] = by_q[k]
    return primary_tests, secondary_tests


def run_cohort(seeds: list[int], max_workers: int = 2) -> list[dict[str, Any]]:
    _require(1 <= max_workers <= 2, f"CPU cap violated: max_workers must be 1 or 2, got {max_workers}")
    if max_workers == 1 or len(seeds) == 1:
        return [run_single_seed(s) for s in seeds]
    # Warm up Numba cache in main process first so workers hit compiled cache with zero races
    _ = run_single_seed(seeds[0])
    out = [_]
    rem = seeds[1:]
    with ProcessPoolExecutor(max_workers=max_workers) as pool:
        out.extend(list(pool.map(run_single_seed, rem)))
    out.sort(key=lambda r: r["seed"])
    return out


# =============================================================================
# Preregistration Lock & CLI Entrypoints
# =============================================================================

def create_prereg_lock() -> None:
    _require(DEV_RESULTS_PATH.is_file(), "results_dev.json must exist before locking PREREG_LOCK.json!")
    for fn in LOCKED_FILES:
        _require((OUT_ROOT / fn).is_file(), f"Missing required file before lock: {fn}")
    dev = json.loads(DEV_RESULTS_PATH.read_text(encoding="utf-8"))
    _require(dev["seeds"] == DEV_SEEDS, f"Dev seeds mismatch: {dev['seeds']}")
    _require(set(DEV_SEEDS).isdisjoint(set(FRESH_SEEDS)), "Dev and fresh seeds overlap!")
    dp_check = unit_verify_dp_wilcoxon()

    ds = load_wikidata_zmath_dataset()
    lock = {
        "study": "d417_zmath_working_context_curiosity",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "libraries": library_versions(),
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "dp_wilcoxon_unit_check": dp_check,
        "dataset_provenance": ds["provenance"],
        "hyperparams": {
            "pca_dim": PCA_DIM,
            "zm1": {
                "ridge": ZM1_RIDGE,
                "bridge_v2_probe_props": list(BRIDGE_V2_PROBE_PROPS),
                "no_lang_probe_props": list(NO_LANG_PROBE_PROPS),
            },
            "zm2": {
                "ridge": ZM2_RIDGE, "n_trials": ZM2_N_TRIALS, "dt": ZM2_DT,
                "seg_steps": [int(v) for v in ZM2_SEG_STEPS],
                "mid_ablate_step": ZM2_MID_ABLATE_STEP,
                "mu_s": ZM2_MU_S, "kappa_fb": ZM2_KAPPA_FB, "noise_std": ZM2_NOISE_STD,
                "wc_well": ZM2_WC_WELL, "wc_occ_inh": ZM2_WC_OCC_INH,
                "tau_passive_fast": ZM2_TAU_PASSIVE_FAST, "tau_passive_slow": ZM2_TAU_PASSIVE_SLOW,
            },
            "zm3": {
                "ridge": ZM3_RIDGE, "p_body": ZM3_P_BODY, "prod_beta": ZM3_PROD_BETA,
                "t_act": ZM3_T_ACT, "train_tol": ZM3_TRAIN_TOL, "eval_tol": ZM3_EVAL_TOL,
                "gradcheck_betas": list(ZM3_GRADCHECK_BETAS),
                "phase1_epochs": ZM3_PHASE1_EP_EPOCHS, "phase2_epochs": ZM3_PHASE2_EP_EPOCHS,
            },
        },
        "primary_family_holm_m4": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_plus_sign_test",
            "contrasts": PRIMARY_CONTRASTS,
        },
        "secondary_family_bh_by": SECONDARY_CONTRASTS,
        "code_and_dev_sha256": {fn: file_sha256(OUT_ROOT / fn) for fn in LOCKED_FILES},
    }
    LOCK_PATH.write_text(json.dumps(lock, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Created {LOCK_PATH} at {lock['locked_at_utc']} (DP check={dp_check['verified']})")


def verify_prereg_lock() -> dict[str, Any]:
    _require(LOCK_PATH.is_file(), f"PREREG_LOCK.json missing at {LOCK_PATH}; run --lock first!")
    lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = file_sha256(OUT_ROOT / fn)
        _require(got == expected, f"Lock SHA-256 mismatch on {fn}: expected {expected}, got {got}")
    _require(set(lock["dev_seeds"]).isdisjoint(set(lock["fresh_seeds"])), "Dev/fresh overlap in lock!")
    return lock


def main() -> None:
    ap = argparse.ArgumentParser(description="d417 Z_math x Living Mind Cognitive-Organ Runner")
    ap.add_argument("--run-dev", action="store_true", help="Run dev seeds [41701..41703] -> results_dev.json")
    ap.add_argument("--lock", action="store_true", help="Freeze SHA-256 digests into PREREG_LOCK.json")
    ap.add_argument("--run-fresh", action="store_true", help="Verify PREREG_LOCK.json and run fresh 20-seed cohort")
    ap.add_argument("--verify-seed", type=int, default=None, help="Run one seed and print/save exact JSON for py==pyO check")
    ap.add_argument("--verify-out", type=str, default=None, help="Path to write --verify-seed JSON")
    ap.add_argument("--workers", type=int, default=2, help="Max CPU workers (strictly <= 2)")
    args = ap.parse_args()

    _require(1 <= args.workers <= 2, f"--workers must be 1 or 2, got {args.workers}")

    if args.verify_seed is not None:
        t0 = time.perf_counter()
        res = run_single_seed(int(args.verify_seed))
        # Strip wall-clock elapsed_s before deterministic byte comparison!
        res_det = dict(res)
        res_det.pop("elapsed_s", None)
        payload = {
            "seed": int(args.verify_seed),
            "sys_flags_optimize": int(sys.flags.optimize),
            "result": res_det,
        }
        out_str = json.dumps(payload, sort_keys=True, allow_nan=False, separators=(",", ":"))
        digest = __import__("hashlib").sha256(out_str.encode("utf-8")).hexdigest()
        if args.verify_out:
            Path(args.verify_out).write_text(out_str + "\n", encoding="utf-8")
        print(f"verify_seed={args.verify_seed} optimize={sys.flags.optimize} sha256={digest} elapsed={time.perf_counter()-t0:.2f}s")
        return

    if args.run_dev:
        start_utc = utc_now_iso()
        t0 = time.perf_counter()
        ds = load_wikidata_zmath_dataset()
        runs = run_cohort(DEV_SEEDS, max_workers=args.workers)
        prim, sec = compute_statistical_tables(runs, DEV_SEEDS)
        out = {
            "study": "d417_zmath_working_context_curiosity",
            "cohort": "dev",
            "seeds": DEV_SEEDS,
            "start_utc": start_utc,
            "finish_utc": utc_now_iso(),
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "sys_flags_optimize": int(sys.flags.optimize),
            "dataset_provenance": ds["provenance"],
            "primary_tests": prim,
            "secondary_tests": sec,
            "raw_runs": runs,
        }
        DEV_RESULTS_PATH.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(f"Wrote {DEV_RESULTS_PATH} in {out['elapsed_s']:.2f}s")
        for k in PRIMARY_CONTRASTS:
            print(f"  [DEV] {k}: mean={prim[k]['mean_diff']:+.4f} (n_pos={prim[k]['n_pos']}/{prim[k]['n']})")
        return

    if args.lock:
        create_prereg_lock()
        return

    if args.run_fresh:
        lock = verify_prereg_lock()
        start_utc = utc_now_iso()
        t0 = time.perf_counter()
        ds = load_wikidata_zmath_dataset()
        runs = run_cohort(FRESH_SEEDS, max_workers=args.workers)
        prim, sec = compute_statistical_tables(runs, FRESH_SEEDS)
        canon = run_canonical_fixed_split_audit(ds, seed=41799)
        replay_meta = export_d417_observatory_replay(ds, seed=FRESH_SEEDS[0], out_path=REPLAY_PATH)
        finish_utc = utc_now_iso()
        out = {
            "study": "d417_zmath_working_context_curiosity",
            "cohort": "fresh_confirmatory",
            "prereg_lock": lock,
            "fresh_seeds": FRESH_SEEDS,
            "start_utc": start_utc,
            "finish_utc": finish_utc,
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "sys_flags_optimize": int(sys.flags.optimize),
            "libraries": library_versions(),
            "primary_tests": prim,
            "secondary_tests": sec,
            "canonical_fixed_split_audit": canon,
            "replay_meta": replay_meta,
            "raw_runs": runs,
        }
        FRESH_RESULTS_PATH.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(f"Wrote {FRESH_RESULTS_PATH} in {out['elapsed_s']:.2f}s")
        for k in PRIMARY_CONTRASTS:
            pt = prim[k]
            print(
                f"  [FRESH] {k}: mean={pt['mean_diff']:+.4f} "
                f"CI=[{pt['boot95_lo']:+.4f}, {pt['boot95_hi']:+.4f}] "
                f"pos={pt['n_pos']}/{pt['n']} p_dp={pt['dp_wilcoxon_p_two_sided']:.6g} "
                f"p_holm={pt['holm_dp_wilcoxon_p_two_sided']:.6g}"
            )
        return

    ap.print_help()


if __name__ == "__main__":
    main()

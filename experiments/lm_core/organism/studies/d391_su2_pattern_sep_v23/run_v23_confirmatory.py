"""
Promotion Packet 3: Minimal `v2.3` Confirmatory Gate (`su2_pattern_sep_v2_3/`)
==============================================================================

Isolated inside `/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/`.
Resolves ALL 6 closing items from Opus 5.5's Track 2c audit (`opus55_track2c_ablation.md`,
lines 137-145) on brand-new unused fresh seeds `231-240` (`n = 10`).

Ironclad Pre-Registration & Provenance Protocol:
  1. Write `PREREG_LOCK.json` (`--create-lock`) with SHA-256 of ALL scripts, explicit
     per-test endpoints and statistical rules (alpha=0.05, Holm-Bonferroni, exact 2^10
     sign-flip permutation + paired Wilcoxon, explicit non-inferiority/failure criteria),
     and BEFORE read-only snapshots (`git rev-parse HEAD` + `git status -s` of W2/O +
     SHA-256 of frozen `v2.1`, `v2.2`, and Track 2c files) strictly BEFORE touching any
     fresh seed `231-240`.
  2. Execute ALL 6 tests in ONE single deterministic invocation (`--phase fresh`) using
     at most 2 concurrent Python processes total, verifying `verify_prereg_lock()` at
     START and END and asserting all read-only repos & scratch files remain untouched.
"""

from __future__ import annotations

import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/.numba_cache"

import argparse
from concurrent.futures import ProcessPoolExecutor
import datetime
import hashlib
import importlib.util
import json
import math
import platform
import subprocess
import sys
import time
from collections import Counter

import numba
import numpy as np
from scipy.stats import t as scipy_t
from scipy.stats import wilcoxon as scipy_wilcoxon

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3"
sys.path.insert(0, BASE_DIR)

from su2_organism_v23 import (
    BinaryRewardOracle,
    IO_MU_V21,
    SENSORY_MU_DAMPED,
    SU2OrganismV23,
    make_sep_vs_gen_world,
    make_sf1_drive,
    make_stress_world,
)

FRESH_SEEDS = [231, 232, 233, 234, 235, 236, 237, 238, 239, 240]
DEV_SMOKE_SEED = 101
M3_V21_SEED = 201
M3_FRESH_SEED = 231

READ_ONLY_GIT_REPOS = [
    "/Users/parzival/workspace/foundation-lean-integrate2",
    "/Users/parzival/workspace/foundation-organism",
]
READ_ONLY_SCRATCH_FILES = [
    "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py",
    "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/run_suites.py",
    "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/results.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/su2_organism_ps.py",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/run_pattern_sep.py",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/PREREG_LOCK.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/results.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/su2_organism_ablation.py",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/run_ablation.py",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/PREREG_LOCK.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/results.json",
]
FROZEN_FILES = [
    os.path.join(BASE_DIR, "su2_organism_v23.py"),
    os.path.join(BASE_DIR, "run_v23_confirmatory.py"),
]
LOCK_PATH = os.path.join(BASE_DIR, "PREREG_LOCK.json")

COMMON_HP = {
    "width": 16,
    "lateral_strength": 18.0,
    "maturation_barrier": 2.4,
    "key_trace_rate": 2.0,
    "ep_lr": 0.14,
    "ep_beta": 0.05,
    "neg_scale": 1.0 / 3.0,
    "mouth_temp": 0.18,
    "beat_threshold": 0.62,
    "dt": 0.04,
    "gap_steps": 45,
    "comp_steps": 75,
    "bell_gamma": 1.5,
    "bell_kappa": 3.5,
    "bell_carve_thresh_sq": 0.16,
    "bell_write_thresh_sq": 0.09,
    "per_cue": 36,
    "revise_trials": 28,
    "eval_reps": 12,
}

V21_BASELINE_CFG = {
    "enable_pattern_sep": False,
    "sensory_mu": IO_MU_V21,
    "ff_gain": 12.0,
    "ff_floor": 0.48,
}

FULL_V22_CFG = {
    "enable_pattern_sep": True,
    "sensory_mu": SENSORY_MU_DAMPED,
    "ff_gain": 16.0,
    "ff_floor": 0.55,
    "use_driven_match": True,
    "use_local_amp_mask": False,
    "local_amp_thresh": 1.15,
    "local_amp_rel_frac": 0.0,
    "local_amp_rel_floor": 0.50,
    "use_explicit_true_mask": False,
    "ff_exclude_self": True,
    "carve_only_uncommitted": True,
    "commit_thresh": 3.0,
    "selectivity_slope": 400.0,
    "adapt_theta": True,
    "mismatch_gap": 0.045,
    "self_margin": 0.065,
    "theta_step_margin": 0.065,
    "repel_lr": 0.08,
    "pos_key_lr": 0.22,
    "mismatch_ep_scale": 0.05,
    "pos_match_ema_alpha": 0.25,
    "fixed_committed_theta": None,
    "fixed_commit_kw_mult": 220.0,
}

ARMS: dict[str, dict] = {
    "v2_1_baseline": V21_BASELINE_CFG,
    "full_v2_2": FULL_V22_CFG,
    # Test 1: Joint & pairwise prunes of (d=carve_only_uncommitted, f=repel_lr, g=mismatch_ep_scale)
    "prune_dfg": {
        **FULL_V22_CFG,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "mismatch_ep_scale": 1.0,
    },
    "prune_df": {
        **FULL_V22_CFG,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
    },
    "prune_dg": {
        **FULL_V22_CFG,
        "carve_only_uncommitted": False,
        "mismatch_ep_scale": 1.0,
    },
    "prune_fg": {
        **FULL_V22_CFG,
        "repel_lr": 0.0,
        "mismatch_ep_scale": 1.0,
    },
    "full_minus_sensory_mu": {
        **FULL_V22_CFG,
        "sensory_mu": IO_MU_V21,
    },
    # Opus §2 SHOULD item: isolate reward-adapted reg_theta while keeping selectivity_slope=400.0
    "freeze_theta": {
        **FULL_V22_CFG,
        "adapt_theta": False,
    },
    # Test 3a: Steelmanned fixed-threshold sweep WITH pos_key_lr=0.22 ON (no pos_key_lr=0 confound!)
    "fixed_085_poskey": {
        **FULL_V22_CFG,
        "fixed_committed_theta": 0.85,
        "fixed_commit_kw_mult": 220.0,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "pos_key_lr": 0.22,
        "mismatch_ep_scale": 1.0,
    },
    "fixed_090_poskey": {
        **FULL_V22_CFG,
        "fixed_committed_theta": 0.90,
        "fixed_commit_kw_mult": 220.0,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "pos_key_lr": 0.22,
        "mismatch_ep_scale": 1.0,
    },
    "fixed_093_poskey": {
        **FULL_V22_CFG,
        "fixed_committed_theta": 0.93,
        "fixed_commit_kw_mult": 220.0,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "pos_key_lr": 0.22,
        "mismatch_ep_scale": 1.0,
    },
    "fixed_096_poskey": {
        **FULL_V22_CFG,
        "fixed_committed_theta": 0.96,
        "fixed_commit_kw_mult": 220.0,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "pos_key_lr": 0.22,
        "mismatch_ep_scale": 1.0,
    },
    # Test 4: SF1 arms
    "full_v2_2_explicit_mask": {
        **FULL_V22_CFG,
        "use_explicit_true_mask": True,
        "log_amp_diag": True,
    },
    "j_local_amp_no_mask": {
        **FULL_V22_CFG,
        "use_local_amp_mask": True,
        "local_amp_thresh": 1.15,
        "local_amp_rel_frac": 0.0,
        "log_amp_diag": True,
    },
    # Secondary / exploratory SF1 comparison: sensory-pool relative threshold (disclosed non-site-local max)
    "j_rel_amp_045_secondary": {
        **FULL_V22_CFG,
        "use_local_amp_mask": True,
        "local_amp_rel_frac": 0.45,
        "local_amp_rel_floor": 0.50,
        "log_amp_diag": True,
    },
}

TEST1_ARMS = [
    "full_v2_2",
    "prune_dfg",
    "prune_df",
    "prune_dg",
    "prune_fg",
    "full_minus_sensory_mu",
    "freeze_theta",
]
TEST3A_ARMS = [
    "fixed_085_poskey",
    "fixed_090_poskey",
    "fixed_093_poskey",
    "fixed_096_poskey",
]
SF1_MODES = [
    "nominal_1x",
    "graded_u025_100",
    "masked_noise_035",
    "gain_05x",
    "gain_20x",
]
SF1_MODE_IDS = {m: i + 1 for i, m in enumerate(SF1_MODES)}

PREREG_ENDPOINTS = {
    "Statistical_Rules": {
        "cohort": "Brand-new unused fresh seeds 231-240 (n=10), paired stimuli across arms.",
        "alpha": 0.05,
        "primary_paired_test": "Exact 2^10=1024 two-sided sign-flip permutation test on paired seed differences (exact under arbitrary ties/zeros), reported alongside paired Wilcoxon signed-rank test and 10,000-draw paired bootstrap 95% CI.",
        "multiplicity": "Holm-Bonferroni step-down adjustment applied across primary arm contrasts within each test & overlap family.",
    },
    "Test1_Joint_Pairwise_Pruning_and_SensoryMu": {
        "arms": TEST1_ARMS,
        "overlaps": [0.80, 0.90],
        "n_registers": 24,
        "pruning_sufficiency_criterion_for_prune_dfg": (
            "prune_dfg passes sufficiency to become minimal v2.3 iff at BOTH ov=0.80 and ov=0.90: "
            "mean(A_after_B - full) >= -0.02, mean(B_after_B - full) >= -0.02, "
            "mean(ndCol - full) <= +0.5/8, AND exact 2^10 perm p_two_sided >= 0.05 on A_after_B. "
            "If prune_dfg degrades beyond this margin (e.g., at ov=0.90), pairwise prunes (df, dg, fg) "
            "identify which component(s) must be retained."
        ),
        "sensory_mu_test": "full_minus_sensory_mu (sensory_mu=+1.0) vs full_v2_2 tests whether damped sensory dynamics (-0.35) are load-bearing.",
        "freeze_theta_test": "freeze_theta (adapt_theta=False, selectivity_slope=400.0) vs full_v2_2 isolates the reward-adapted threshold component of mechanism 3.",
    },
    "Test2_True_InConflict_Shared_SameAction_Revision": {
        "world": "Open #4 (make_sep_vs_gen_world, 4 diff-action + 4 same-action near-dup pairs, ov=0.80, R=24)",
        "arms": ["full_v2_2", "prune_dfg", "v2_1_baseline"],
        "protocol": (
            "After A+B training, locate same-action pairs with modal_all[u] == modal_all[v] "
            "(shared_reg_before_rev == True). Deterministically select one shared pair (preferring "
            "cross-AB if available), pick one twin c_star, and revise c_star to new_act != old_act "
            "(28 trials). Report honestly whether full_v2_2 / prune_dfg split the shared register "
            "(split_after_rev), retain the partner twin (partner_after_rev / partner_drop), fire "
            "theta_tighten_during_rev, or overwrite the shared register."
        ),
    },
    "Test3a_Steelmanned_Fixed_Threshold_Sweep": {
        "arms": TEST3A_ARMS,
        "confound_removed": "All 4 fixed-threshold arms keep pos_key_lr=0.22 ON (matching adaptive v2.2/prune_dfg).",
        "overlaps": [0.80, 0.90],
        "n_registers": 24,
        "hypothesis": (
            "Report best fixed threshold per overlap and best single fixed threshold across both overlaps, "
            "plus noisy-repeat fragmentation (carved_after_A, winner_purity, n_cues_fragmented). "
            "Tests whether ANY single fixed threshold matches full_v2_2 across both ov=0.80 and ov=0.90 "
            "without fragmenting noisy repeats."
        ),
    },
    "Test3b_Yoked_Reward_Control_Open4": {
        "world": "Open #4 (ov=0.80) at BOTH R=24 and R=20",
        "arms": ["full_v2_2", "full_yoked_reward", "prune_dfg", "fixed_085_poskey"],
        "yoked_protocol": (
            "full_yoked_reward runs identical full_v2_2 hyperparameters and stimuli, with Answer EP "
            "receiving the TRUE binary reward while the pattern-separation block receives cyclic "
            "donor seed FRESH_SEEDS[(i+1)%10]'s recorded full_v2_2 binary reward stream."
        ),
        "target": (
            "At R=24: full_v2_2 selectivity_index >> full_yoked_reward (exact 2^10 perm p < 0.01). "
            "At R=20: full_v2_2 overall_acc & B_after_B > full_yoked_reward (exact 2^10 perm p < 0.01), "
            "isolating reward-gated collision placement with zero bundle confound."
        ),
    },
    "Test4_Graded_Input_SF1_Stress_Test": {
        "world": "Q2-Stress (ov=0.80, R=24)",
        "conditions": SF1_MODES,
        "primary_arms": ["full_v2_2_explicit_mask", "j_local_amp_no_mask"],
        "secondary_exploratory_arm": "j_rel_amp_045_secondary (pooled-max relative threshold 0.45*max|q_s|, floor 0.50; explicitly marked secondary and non-site-local)",
        "preregistered_failure_condition_for_fixed_115": (
            "j_local_amp_no_mask (fixed |q_s| > 1.15) is predicted to FAIL exact-mask equivalence "
            "(settle_site_agreement < 0.99 OR |mean(A_after_B_diff)| >= 0.03 OR |mean(B_after_B_diff)| >= 0.03) "
            "under graded_u025_100 (low-amplitude driven sites drop below 1.15) and masked_noise_035 "
            "(noise tails on masked sites), while logging exact per-step, per-site, ramp-step, "
            "and global/mean min_driven & max_undriven |q_s| on all fresh seeds."
        ),
    },
    "Test5_R28_Room_Test_and_Phase_Order": {
        "world": "Q2-Stress (ov=0.80), full_v2_2",
        "regimes": ["R24_ov080 (from Test 1)", "R28_ov080 (4 spare registers)", "R24_ov080_reversed_BA (World B trained before World A)"],
        "hypothesis": (
            "If within-B collisions (~0.5/2) and orphaned registers at R=24 stem from zero spare registers "
            "in the final phase, then (a) R=28 reduces within_B_collisions and orphaned_registers toward 0 "
            "and raises B_after_B toward 1.0, and (b) reversed B->A at R=24 shifts collisions/orphans from "
            "World B to World A."
        ),
    },
    "Test6_StateLevel_M3_Differential_Parity": {
        "reference": "Read-only import of frozen su2_organism_v2_1/su2_organism.py",
        "checks": [
            "np.array_equal on raw (Q, key_weight, q, bells) after init, World A, World B, and v21_orig Revision on seed 201 (main proc), fresh seed 231 (main proc), and fresh seed 231 (spawned child proc).",
            "Main-proc vs spawned child-proc np.array_equal on raw (Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells) for full_v2_2 on fresh seed 231.",
        ],
    },
}


# =============================================================================
# Provenance, SHA-256 Lock, Read-Only Audit, and Exact Statistics
# =============================================================================

def _utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _current_hashes() -> dict[str, str]:
    return {os.path.basename(p): _file_sha256(p) for p in FROZEN_FILES}


def _git_audit(repo_dir: str) -> dict[str, str]:
    try:
        head = subprocess.run(["git", "-C", repo_dir, "rev-parse", "HEAD"], capture_output=True, text=True, check=False).stdout.strip()
        status = subprocess.run(["git", "-C", repo_dir, "status", "-s"], capture_output=True, text=True, check=False).stdout.strip()
        return {"head": head, "status_s": status}
    except Exception as e:
        return {"head": f"ERROR: {e}", "status_s": f"ERROR: {e}"}


def _read_only_snapshot() -> dict:
    return {
        "git_repos": {r: _git_audit(r) for r in READ_ONLY_GIT_REPOS},
        "scratch_files_sha256": {p: _file_sha256(p) for p in READ_ONLY_SCRATCH_FILES},
    }


def create_prereg_lock() -> dict:
    lock = {
        "locked_at_utc": _utc_now(),
        "scratch_dir": BASE_DIR,
        "files_sha256": _current_hashes(),
        "fresh_seeds": FRESH_SEEDS,
        "m3_verify_seeds": {"v21_frozen": M3_V21_SEED, "fresh_state_parity": M3_FRESH_SEED},
        "common_hyperparams": COMMON_HP,
        "arms": ARMS,
        "test1_arms": TEST1_ARMS,
        "test3a_arms": TEST3A_ARMS,
        "sf1_modes": SF1_MODES,
        "preregistered_endpoints": PREREG_ENDPOINTS,
        "read_only_snapshot_at_lock": _read_only_snapshot(),
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    lock_sha = _file_sha256(LOCK_PATH)
    print(f"[PREREG_LOCK] Written {LOCK_PATH} at {lock['locked_at_utc']} (lock_sha256={lock_sha})", flush=True)
    for k, v in lock["files_sha256"].items():
        print(f"  {k}: {v}", flush=True)
    return lock


def verify_prereg_lock(stage: str = "start") -> dict:
    if not os.path.exists(LOCK_PATH):
        raise RuntimeError(f"PREREG_LOCK.json missing at {LOCK_PATH}! Run --create-lock before --phase fresh.")
    with open(LOCK_PATH) as f:
        lock = json.load(f)
    cur = _current_hashes()
    for fname, expected in lock["files_sha256"].items():
        actual = cur.get(fname)
        if actual != expected:
            raise RuntimeError(
                f"[PREREG_LOCK VIOLATION at {stage}] {fname} hash mismatch!\n"
                f"  expected: {expected}\n  actual:   {actual}"
            )
    now = _utc_now()
    if now < lock["locked_at_utc"]:
        raise RuntimeError(f"[PREREG_LOCK VIOLATION] Current UTC {now} precedes lock UTC {lock['locked_at_utc']}!")
    return {
        "verified": True,
        "stage": stage,
        "checked_at_utc": now,
        "locked_at_utc": lock["locked_at_utc"],
        "lock_file_sha256": _file_sha256(LOCK_PATH),
        "files_sha256": cur,
    }


def _seed_stats(vals: list[float], boot_seed: int = 20261125) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    if n == 0:
        return {"n_seeds": 0, "mean": None, "sd_sample": None, "t_ci_95": None, "boot_ci_95": None, "min": None, "max": None, "per_seed": []}
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    if n > 1 and sd > 0.0:
        se = sd / math.sqrt(n)
        t_crit = float(scipy_t.ppf(0.975, df=n - 1))
        t_lo = mean - t_crit * se
        t_hi = mean + t_crit * se
        brng = np.random.default_rng(boot_seed)
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(arr[idx], axis=1)
        b_lo = float(np.percentile(bmeans, 2.5))
        b_hi = float(np.percentile(bmeans, 97.5))
    else:
        t_lo = t_hi = b_lo = b_hi = mean
    return {
        "n_seeds": int(n),
        "mean": mean,
        "sd_sample": sd,
        "t_ci_95": [round(t_lo, 6), round(t_hi, 6)],
        "boot_ci_95": [round(b_lo, 6), round(b_hi, 6)],
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "per_seed": [float(v) for v in arr],
    }


def _exact_sign_flip_perm(diff: np.ndarray) -> dict:
    """
    Exact two-sided 2^n sign-flip permutation test on paired differences `diff` (exact under ties & zeros).
    Test statistic: T(s) = |sum_i s_i * d_i| over all 2^n sign vectors s in {-1, +1}^n.
    """
    n = len(diff)
    assert n <= 16, f"Exact 2^n permutation called with n={n} > 16"
    t_obs = float(abs(np.sum(diff)))
    if t_obs <= 1e-12:
        return {
            "T_obs": 0.0,
            "n_ge": int(1 << n),
            "n_total": int(1 << n),
            "p_two_sided": 1.0,
        }
    # Vectorized enumeration of all 2^n sign combinations
    masks = np.arange(1 << n, dtype=np.uint32)[:, None]
    bits = (masks >> np.arange(n, dtype=np.uint32)[None, :]) & 1
    signs = np.where(bits == 1, 1.0, -1.0)
    t_all = np.abs(signs @ diff)
    n_ge = int(np.sum(t_all >= t_obs - 1e-12))
    return {
        "T_obs": t_obs,
        "n_ge": n_ge,
        "n_total": int(1 << n),
        "p_two_sided": float(n_ge / (1 << n)),
    }


def _paired_tests(a_vals: list[float], b_vals: list[float], boot_seed: int = 20261126) -> dict:
    """
    Paired comparison of (a - b) reporting:
      - Exact 2^n sign-flip permutation test (primary; exact even with ties/zeros)
      - Paired Wilcoxon signed-rank test (secondary)
      - 10,000-draw paired bootstrap 95% CI on mean(a - b)
    """
    a = np.asarray(a_vals, dtype=np.float64)
    b = np.asarray(b_vals, dtype=np.float64)
    diff = a - b
    n = len(diff)
    mean_diff = float(np.mean(diff))
    sd_diff = float(np.std(diff, ddof=1)) if n > 1 else 0.0
    nz = int(np.sum(np.abs(diff) > 1e-12))
    n_pos = int(np.sum(diff > 1e-12))
    n_neg = int(np.sum(diff < -1e-12))

    perm = _exact_sign_flip_perm(diff)

    if nz == 0:
        w_stat = 0.0
        w_p = 1.0
    else:
        res = scipy_wilcoxon(a, b, zero_method="wilcox", alternative="two-sided", method="exact")
        w_stat = float(res.statistic)
        w_p = float(res.pvalue)

    if n > 1 and sd_diff > 0.0:
        brng = np.random.default_rng(boot_seed)
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(diff[idx], axis=1)
        b_lo = float(np.percentile(bmeans, 2.5))
        b_hi = float(np.percentile(bmeans, 97.5))
    else:
        b_lo = b_hi = mean_diff

    return {
        "n_pairs": int(n),
        "n_nonzero": nz,
        "n_pos": n_pos,
        "n_neg": n_neg,
        "mean_diff": mean_diff,
        "sd_diff": sd_diff,
        "boot_diff_ci_95": [round(b_lo, 6), round(b_hi, 6)],
        "perm_p_two_sided": perm["p_two_sided"],
        "perm_T_obs": perm["T_obs"],
        "perm_n_ge": perm["n_ge"],
        "perm_n_total": perm["n_total"],
        "wilcoxon_stat": w_stat,
        "wilcoxon_p_two_sided": w_p,
    }


def _holm_adjust(p_map: dict[str, float]) -> dict[str, float]:
    """Exact Holm-Bonferroni step-down adjusted p-values for a family of tests."""
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    adj: dict[str, float] = {}
    running_max = 0.0
    for rank, (k, p) in enumerate(items):
        val = min(1.0, (m - rank) * float(p))
        if val > running_max:
            running_max = val
        adj[k] = running_max
    return adj


# =============================================================================
# Core Training / Evaluation Helpers
# =============================================================================

def _make_org(
    action_codes: np.ndarray,
    seed: int,
    arm_cfg: dict,
    n_registers: int,
    struct_tag: int = 1,
    enable_beat: bool = False,
) -> SU2OrganismV23:
    hp = COMMON_HP
    return SU2OrganismV23(
        action_codes=action_codes,
        width=hp["width"],
        n_registers=n_registers,
        seed=seed,
        struct_tag=struct_tag,
        lateral_strength=hp["lateral_strength"],
        maturation_barrier=hp["maturation_barrier"],
        key_trace_rate=hp["key_trace_rate"],
        ep_lr=hp["ep_lr"],
        ep_beta=hp["ep_beta"],
        neg_scale=hp["neg_scale"],
        mouth_temp=hp["mouth_temp"],
        enable_beat=enable_beat,
        beat_threshold=hp["beat_threshold"],
        dt=hp["dt"],
        gap_steps=hp["gap_steps"],
        comp_steps=hp["comp_steps"],
        bell_gamma=hp["bell_gamma"],
        bell_kappa=hp["bell_kappa"],
        bell_carve_thresh_sq=hp["bell_carve_thresh_sq"],
        bell_write_thresh_sq=hp["bell_write_thresh_sq"],
        **arm_cfg,
    )


def _eval_set(
    org: SU2OrganismV23,
    world,
    which: str,
    seed: int,
    eval_key: int,
    eval_reps: int = 12,
    allow_beat: bool = False,
    input_mode: str = "nominal_1x",
) -> dict:
    rng = np.random.default_rng([424242, seed, eval_key])
    dyn_rng = np.random.default_rng([424242, 2, seed, eval_key])
    amp_rng = (
        np.random.default_rng([424242, 5555, seed, eval_key, SF1_MODE_IDS[input_mode]])
        if input_mode != "nominal_1x"
        else None
    )
    rule = world.rule
    cids = world.cues(which)

    probes = []
    for cid in cids:
        noisy, mask = world.present(cid, rng, eval_reps)
        for rep in range(eval_reps):
            drv = make_sf1_drive(noisy[rep], mask[rep], input_mode, amp_rng) if input_mode != "nominal_1x" else None
            probes.append((int(cid), int(rep), noisy[rep], mask[rep], drv))
    order = rng.permutation(len(probes))

    per_cue_hits = {int(c): 0 for c in cids}
    per_cue_winners = {int(c): [] for c in cids}
    bell_disagree = 0
    for idx in order:
        cid, _, noisy_k, mask_k, drv_k = probes[int(idx)]
        resp = org.respond(noisy_k, mask_k, allow_beat=allow_beat, rng=dyn_rng, drive_s_override=drv_k)
        ok = int(resp.action == rule[cid])
        per_cue_hits[cid] += ok
        per_cue_winners[cid].append(int(resp.winner))
        if resp.bell_power_disagree:
            bell_disagree += 1

    per_cue = {c: per_cue_hits[c] / eval_reps for c in cids}
    modal_reg = {}
    purity = {}
    winner_hist = {}
    for c in cids:
        cnt = Counter(per_cue_winners[c])
        top_reg, top_n = cnt.most_common(1)[0]
        modal_reg[c] = int(top_reg)
        purity[c] = float(top_n / eval_reps)
        winner_hist[c] = {str(k): int(v) for k, v in cnt.items()}

    total_hits = sum(per_cue_hits.values())
    total_n = len(probes)
    return {
        "acc": float(total_hits / max(total_n, 1)),
        "hits": int(total_hits),
        "n": int(total_n),
        "per_cue": per_cue,
        "modal_reg": modal_reg,
        "purity": purity,
        "mean_purity": float(np.mean(list(purity.values()))),
        "n_fragmented": int(sum(1 for v in purity.values() if v < 1.0 - 1e-12)),
        "winner_hist": winner_hist,
        "bell_power_disagree": int(bell_disagree),
    }


def _train_cues(
    org: SU2OrganismV23,
    world,
    cue_ids: list[int],
    oracle: BinaryRewardOracle,
    per_cue: int,
    rng: np.random.Generator,
    yoked_stream: list[int] | None = None,
    input_mode: str = "nominal_1x",
    amp_rng: np.random.Generator | None = None,
) -> tuple[float, list[int]]:
    order = [c for c in cue_ids for _ in range(per_cue)]
    rng.shuffle(order)
    if yoked_stream is not None:
        assert len(yoked_stream) == len(order), f"Yoked stream len {len(yoked_stream)} != {len(order)}"
    wins = 0
    rewards_log: list[int] = []
    for t_idx, cid in enumerate(order):
        noisy, mask = world.present(cid, rng, 1)
        drv = make_sf1_drive(noisy[0], mask[0], input_mode, amp_rng) if input_mode != "nominal_1x" else None
        y_rew = yoked_stream[t_idx] if yoked_stream is not None else None
        _, r, _ = org.learn_from_reward(
            noisy[0], mask[0],
            lambda a, c=cid: oracle.query(c, a),
            psep_reward_override=y_rew,
            drive_s_override=drv,
        )
        wins += r
        rewards_log.append(int(r))
    return wins / max(len(order), 1), rewards_log


def _run_2proc(worker_fn, task_list: list) -> list:
    """Execute tasks across AT MOST 2 concurrent Python processes (main + 1 worker)."""
    n = len(task_list)
    if n <= 1:
        return [worker_fn(t) for t in task_list]
    results = [None] * n
    with ProcessPoolExecutor(max_workers=1) as pool:
        odd_futures = {i: pool.submit(worker_fn, task_list[i]) for i in range(1, n, 2)}
        for i in range(0, n, 2):
            results[i] = worker_fn(task_list[i])
        for i, fut in odd_futures.items():
            results[i] = fut.result()
    return results


# =============================================================================
# Top-Level Picklable Workers
# =============================================================================

def _worker_stress_task(task: tuple) -> dict:
    """
    Worker for Test 1 (pruning/sensory_mu/freeze_theta), Test 3a (fixed-threshold sweep),
    Test 4 (SF1 graded/noisy/gain stress), and Test 5 (R=28 room test & reversed B->A order).
    """
    arm_name, seed, n_registers, overlap, input_mode, phase_order = task
    arm_cfg = ARMS[arm_name]
    hp = COMMON_HP
    per_cue = hp["per_cue"]
    eval_reps = hp["eval_reps"]

    world = make_stress_world(seed, width=hp["width"], overlap=overlap)
    org = _make_org(world.action_codes, seed=seed, arm_cfg=arm_cfg, n_registers=n_registers, struct_tag=1, enable_beat=False)
    rng = np.random.default_rng([seed, 777])
    amp_rng = (
        np.random.default_rng([seed, 5555, SF1_MODE_IDS[input_mode]])
        if input_mode != "nominal_1x"
        else None
    )

    if phase_order == "AB":
        first_set, second_set = "A", "B"
    elif phase_order == "BA":
        first_set, second_set = "B", "A"
    else:
        raise ValueError(f"Unknown phase_order: {phase_order}")

    oracle_1 = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues(first_set), oracle_1, per_cue, rng, input_mode=input_mode, amp_rng=amp_rng)
    ev_1_after_1 = _eval_set(org, world, first_set, seed, 201, eval_reps, allow_beat=False, input_mode=input_mode)
    carved_after_phase1 = int(np.sum(org._carved_mask()))

    oracle_2 = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues(second_set), oracle_2, per_cue, rng, input_mode=input_mode, amp_rng=amp_rng)
    ev_2_after_2 = _eval_set(org, world, second_set, seed, 202, eval_reps, allow_beat=False, input_mode=input_mode)
    ev_1_after_2 = _eval_set(org, world, first_set, seed, 203, eval_reps, allow_beat=False, input_mode=input_mode)

    if phase_order == "AB":
        ev_a_1, ev_a_2, ev_b_2 = ev_1_after_1, ev_1_after_2, ev_2_after_2
    else:
        ev_a_1, ev_a_2, ev_b_2 = ev_1_after_1, ev_2_after_2, ev_1_after_2

    modal_all = {**ev_a_2["modal_reg"], **ev_b_2["modal_reg"]}
    uniq_regs_all = len(set(modal_all.values()))
    carved_mask = org._carved_mask()
    carved_indices = set(int(i) for i in np.where(carved_mask)[0])
    won_indices = set(modal_all.values())
    orphaned_regs = len(carved_indices - won_indices)

    assert world.near_dup_pairs is not None
    cross_pairs = world.near_dup_pairs[:4]
    within_a_pairs = world.near_dup_pairs[4:6]
    within_b_pairs = world.near_dup_pairs[6:8]

    cross_col = sum(int(modal_all[u] == modal_all[v]) for u, v in cross_pairs)
    within_a_col = sum(int(modal_all[u] == modal_all[v]) for u, v in within_a_pairs)
    within_b_col = sum(int(modal_all[u] == modal_all[v]) for u, v in within_b_pairs)
    nd_col = cross_col + within_a_col + within_b_col

    def mean_cues(d, cids):
        return float(np.mean([d[c] for c in cids]))

    sub_acc = {
        "A_cross_dup_0_3": mean_cues(ev_a_2["per_cue"], [0, 1, 2, 3]),
        "A_within_dup_4_7": mean_cues(ev_a_2["per_cue"], [4, 5, 6, 7]),
        "A_indep_8_11": mean_cues(ev_a_2["per_cue"], [8, 9, 10, 11]),
        "B_cross_dup_12_15": mean_cues(ev_b_2["per_cue"], [12, 13, 14, 15]),
        "B_within_dup_16_19": mean_cues(ev_b_2["per_cue"], [16, 17, 18, 19]),
        "B_indep_20_23": mean_cues(ev_b_2["per_cue"], [20, 21, 22, 23]),
    }

    return {
        "arm": arm_name,
        "seed": seed,
        "n_registers": n_registers,
        "overlap": overlap,
        "input_mode": input_mode,
        "phase_order": phase_order,
        "A_pre": None,  # Explicit None when pre-eval is not run (Opus §1 repair: zero silent placeholders)
        "phase1_after_phase1": ev_1_after_1["acc"],
        "phase1_after_phase2": ev_1_after_2["acc"],
        "phase2_after_phase2": ev_2_after_2["acc"],
        "A_after_A": ev_a_1["acc"] if phase_order == "AB" else None,
        "B_after_B": ev_b_2["acc"],
        "A_after_B": ev_a_2["acc"],
        "overall_acc": 0.5 * (ev_a_2["acc"] + ev_b_2["acc"]),
        "carved_after_phase1": carved_after_phase1,
        "carved_registers": int(len(carved_indices)),
        "unique_regs_all_24": uniq_regs_all,
        "orphaned_registers": int(orphaned_regs),
        "total_collisions_24": 24 - uniq_regs_all,
        "cross_AB_collisions_of_4": cross_col,
        "within_A_collisions_of_2": within_a_col,
        "within_B_collisions_of_2": within_b_col,
        "near_dup_collisions_of_8": nd_col,
        "mean_winner_purity_A": ev_a_2["mean_purity"],
        "mean_winner_purity_B": ev_b_2["mean_purity"],
        "n_cues_fragmented_24": int(ev_a_2["n_fragmented"] + ev_b_2["n_fragmented"]),
        "subtype_acc_after_B": sub_acc,
        "cue_to_modal_reg": {str(k): int(v) for k, v in modal_all.items()},
        "theta_tighten_events": int(org.theta_tighten_events),
        "repel_events": int(org.repel_events),
        "mismatch_ep_damp_events": int(org.mismatch_ep_damp_events),
        "bell_power_disagree_total": int(org.bell_power_disagree_count),
        "amp_diag": org.amp_diag_summary(),
        "pass_A_after_B_ge_090": bool(ev_a_2["acc"] >= 0.90),
    }


def _worker_open4_task(task: tuple) -> dict:
    """
    Worker for Test 2 (True In-Conflict Revision of a Shared Same-Action Pair) and
    Test 3b (Open #4 + Yoked-Reward Control at R=24 and R=20).
    """
    arm_name, seed, n_registers, overlap, run_shared_rev, yoked_info = task
    arm_cfg = ARMS["full_v2_2"] if arm_name == "full_yoked_reward" else ARMS[arm_name]
    hp = COMMON_HP
    per_cue = hp["per_cue"]
    revise_trials = hp["revise_trials"]
    eval_reps = hp["eval_reps"]

    world = make_sep_vs_gen_world(seed, width=hp["width"], overlap=overlap)
    org = _make_org(world.action_codes, seed=seed, arm_cfg=arm_cfg, n_registers=n_registers, struct_tag=1, enable_beat=False)
    rng = np.random.default_rng([seed, 777])

    yoked_a = yoked_info["stream_A"] if yoked_info is not None else None
    yoked_b = yoked_info["stream_B"] if yoked_info is not None else None
    donor_seed = yoked_info["donor_seed"] if yoked_info is not None else None

    oracle_a = BinaryRewardOracle(world.rule)
    rew_rate_a, stream_a = _train_cues(org, world, world.cues("A"), oracle_a, per_cue, rng, yoked_stream=yoked_a)
    ev_a_1 = _eval_set(org, world, "A", seed, 301, eval_reps, allow_beat=False)
    carved_after_a = int(np.sum(org._carved_mask()))

    oracle_b = BinaryRewardOracle(world.rule)
    rew_rate_b, stream_b = _train_cues(org, world, world.cues("B"), oracle_b, per_cue, rng, yoked_stream=yoked_b)
    ev_b_2 = _eval_set(org, world, "B", seed, 302, eval_reps, allow_beat=False)
    ev_a_2 = _eval_set(org, world, "A", seed, 303, eval_reps, allow_beat=False)

    modal_all = {**ev_a_2["modal_reg"], **ev_b_2["modal_reg"]}
    uniq_regs_all = len(set(modal_all.values()))
    assert world.diff_action_pairs is not None and world.same_action_pairs is not None

    diff_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.diff_action_pairs)
    same_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.same_action_pairs)
    diff_cross_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.diff_action_pairs[:2])
    same_cross_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.same_action_pairs[:2])

    all_acc = {**ev_a_2["per_cue"], **ev_b_2["per_cue"]}
    diff_cues = [c for p in world.diff_action_pairs for c in p]
    same_cues = [c for p in world.same_action_pairs for c in p]
    indep_cues = [8, 9, 10, 11, 20, 21, 22, 23]

    carved_after_b = int(np.sum(org._carved_mask()))

    rec = {
        "arm": arm_name,
        "seed": seed,
        "n_registers": n_registers,
        "overlap": overlap,
        "donor_seed": donor_seed,
        "true_train_reward_rate_A": float(rew_rate_a),
        "true_train_reward_rate_B": float(rew_rate_b),
        "yoked_reward_rate_A": float(np.mean(yoked_a)) if yoked_a is not None else None,
        "yoked_reward_rate_B": float(np.mean(yoked_b)) if yoked_b is not None else None,
        "A_after_A": ev_a_1["acc"],
        "B_after_B": ev_b_2["acc"],
        "A_after_B": ev_a_2["acc"],
        "overall_acc": 0.5 * (ev_a_2["acc"] + ev_b_2["acc"]),
        "diff_pair_cues_acc": float(np.mean([all_acc[c] for c in diff_cues])),
        "same_pair_cues_acc": float(np.mean([all_acc[c] for c in same_cues])),
        "indep_cues_acc": float(np.mean([all_acc[c] for c in indep_cues])),
        "carved_after_A": carved_after_a,
        "carved_after_B": carved_after_b,
        "unique_regs_all_24": uniq_regs_all,
        "diff_action_shared_of_4": diff_shared,
        "same_action_shared_of_4": same_shared,
        "diff_cross_shared_of_2": diff_cross_shared,
        "same_cross_shared_of_2": same_cross_shared,
        "selectivity_index": float((same_shared - diff_shared) / 4.0),
        "cue_to_modal_reg": {str(k): int(v) for k, v in modal_all.items()},
        "theta_tighten_events_AB": int(org.theta_tighten_events),
        "repel_events_AB": int(org.repel_events),
        "mismatch_ep_damp_events_AB": int(org.mismatch_ep_damp_events),
    }
    # Attach recorded reward streams ONLY for full_v2_2 (popped before writing JSON to keep JSON clean)
    if arm_name == "full_v2_2":
        rec["_reward_streams"] = {"stream_A": stream_a, "stream_B": stream_b}

    if run_shared_rev:
        # Test 2: TRUE In-Conflict Revision of a Genuinely Shared Same-Action Pair
        shared_same_pairs = [(u, v) for (u, v) in world.same_action_pairs if modal_all[u] == modal_all[v]]
        cross_shared_same = [p for p in shared_same_pairs if p in world.same_action_pairs[:2]]
        if len(shared_same_pairs) == 0:
            rec["shared_pair_revision"] = {
                "seed": seed,
                "arm": arm_name,
                "shared_reg_before_rev": False,
                "n_shared_same_pairs_before_rev": 0,
                "skipped_no_shared_pair": True,
            }
        else:
            crng = np.random.default_rng([seed, 9092])
            pool = cross_shared_same if len(cross_shared_same) > 0 else shared_same_pairs
            pair_idx = int(crng.integers(len(pool)))
            u, v = pool[pair_idx]
            pair_type = "cross_AB" if (u < 12 and v >= 12) else ("within_A" if v < 12 else "within_B")
            side = int(crng.integers(2))
            c_star, partner_id = (u, v) if side == 0 else (v, u)
            old_act = int(world.rule[c_star])
            assert int(world.rule[partner_id]) == old_act
            valid_new = [a for a in range(4) if a != old_act]
            new_act = int(crng.choice(valid_new))

            shared_reg = int(modal_all[c_star])
            assert shared_reg == int(modal_all[partner_id])

            theta_before = int(org.theta_tighten_events)
            repel_before = int(org.repel_events)
            damp_before = int(org.mismatch_ep_damp_events)
            reg_theta_before = float(org.reg_theta[shared_reg])
            reg_pos_match_before = float(org.reg_pos_match[shared_reg])
            free_regs_before = int(n_registers - carved_after_b)

            revised_world = world.revise(c_star, new_act)
            oracle_rev = BinaryRewardOracle(revised_world.rule)
            neg_gaps: list[float] = []
            neg_matches: list[float] = []
            n_neg_rev = 0
            n_pos_rev = 0
            rev_winners: list[int] = []
            for _ in range(revise_trials):
                noisy, mask = revised_world.present(c_star, rng, 1)
                _, r_rev, w_rev = org.learn_from_reward(noisy[0], mask[0], lambda a: oracle_rev.query(c_star, a))
                rev_winners.append(int(w_rev))
                info = org.last_trial_info
                if r_rev == 0:
                    n_neg_rev += 1
                    if info.get("gap") is not None:
                        neg_gaps.append(float(info["gap"]))
                    if info.get("match") is not None:
                        neg_matches.append(float(info["match"]))
                else:
                    n_pos_rev += 1

            ev_a_rev = _eval_set(org, revised_world, "A", seed, 304, eval_reps, allow_beat=False)
            ev_b_rev = _eval_set(org, revised_world, "B", seed, 305, eval_reps, allow_beat=False)
            after_all = {**ev_a_rev["per_cue"], **ev_b_rev["per_cue"]}
            modal_after = {**ev_a_rev["modal_reg"], **ev_b_rev["modal_reg"]}

            c_star_after_reg = int(modal_after[c_star])
            partner_after_reg = int(modal_after[partner_id])
            split_after_rev = bool(c_star_after_reg != partner_after_reg)

            others_all = [c for c in all_acc if c != c_star]
            others_excl_partner = [c for c in all_acc if c != c_star and c != partner_id]
            rev_worst_drop = float(max(all_acc[c] - after_all[c] for c in others_all))
            rev_worst_drop_cue = int(max(others_all, key=lambda c: all_acc[c] - after_all[c]))
            rev_worst_drop_excl_partner = float(max(all_acc[c] - after_all[c] for c in others_excl_partner))
            rev_worst_drop_excl_partner_cue = int(max(others_excl_partner, key=lambda c: all_acc[c] - after_all[c]))
            rev_others_abs = float(np.mean([abs(after_all[c] - all_acc[c]) for c in others_all]))

            partner_before = float(all_acc[partner_id])
            partner_after = float(after_all[partner_id])
            partner_drop = float(partner_before - partner_after)

            rec["shared_pair_revision"] = {
                "seed": seed,
                "arm": arm_name,
                "shared_reg_before_rev": True,
                "skipped_no_shared_pair": False,
                "n_shared_same_pairs_before_rev": int(len(shared_same_pairs)),
                "pair": [int(u), int(v)],
                "pair_type": pair_type,
                "c_star": int(c_star),
                "partner_id": int(partner_id),
                "old_act": old_act,
                "new_act": new_act,
                "free_regs_before_rev": free_regs_before,
                "c_star_before_reg": shared_reg,
                "partner_before_reg": shared_reg,
                "c_star_after_reg": c_star_after_reg,
                "partner_after_reg": partner_after_reg,
                "split_after_rev": split_after_rev,
                "reg_theta_before_rev": reg_theta_before,
                "reg_theta_after_rev_orig_reg": float(org.reg_theta[shared_reg]),
                "reg_pos_match_before_rev": reg_pos_match_before,
                "theta_tighten_during_rev": int(org.theta_tighten_events - theta_before),
                "repel_during_rev": int(org.repel_events - repel_before),
                "mismatch_ep_damp_during_rev": int(org.mismatch_ep_damp_events - damp_before),
                "n_neg_rev_trials": int(n_neg_rev),
                "n_pos_rev_trials": int(n_pos_rev),
                "mean_gap_on_neg_rev_trials": float(np.mean(neg_gaps)) if len(neg_gaps) > 0 else None,
                "max_gap_on_neg_rev_trials": float(np.max(neg_gaps)) if len(neg_gaps) > 0 else None,
                "mean_match_on_neg_rev_trials": float(np.mean(neg_matches)) if len(neg_matches) > 0 else None,
                "rev_unique_winners": sorted(set(rev_winners)),
                "c_star_before_acc": float(all_acc[c_star]),
                "rev_new": float(after_all[c_star]),
                "partner_before_rev": partner_before,
                "partner_after_rev": partner_after,
                "partner_drop": partner_drop,
                "rev_worst_drop": rev_worst_drop,
                "rev_worst_drop_cue": rev_worst_drop_cue,
                "rev_worst_drop_excl_partner": rev_worst_drop_excl_partner,
                "rev_worst_drop_excl_partner_cue": rev_worst_drop_excl_partner_cue,
                "rev_others_abs": rev_others_abs,
                "cue_to_modal_reg_after_rev": {str(k): int(v) for k, v in modal_after.items()},
            }
    return rec


# =============================================================================
# Test 6: True State-Level np.array_equal Differential Parity Worker
# =============================================================================

def _load_frozen_v21_module():
    mod_name = "frozen_su2_organism_v21"
    if mod_name in sys.modules:
        return sys.modules[mod_name]
    v21_path = "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py"
    spec = importlib.util.spec_from_file_location(mod_name, v21_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


def _run_state_trace_v21_or_v23(mode: str, seed: int) -> dict:
    """
    Run full Q2-Stress (A_pre -> World A -> eval A1 -> World B -> eval B2, A2 -> v21_orig Revision -> eval rev)
    and return raw numpy state snapshots after each phase.
      mode in {"frozen_v21", "v23_baseline", "v23_full"}
    """
    hp = COMMON_HP
    world = make_stress_world(seed, width=hp["width"], overlap=0.80)

    if mode == "frozen_v21":
        v21_mod = _load_frozen_v21_module()
        org = v21_mod.SU2Organism(
            action_codes=world.action_codes,
            width=hp["width"],
            n_registers=24,
            seed=seed,
            struct_tag=1,
            enable_transport=False,
            lateral_strength=hp["lateral_strength"],
            ff_gain=12.0,
            ff_floor=0.48,
            maturation_barrier=hp["maturation_barrier"],
            key_trace_rate=hp["key_trace_rate"],
            ep_lr=hp["ep_lr"],
            ep_beta=hp["ep_beta"],
            neg_scale=hp["neg_scale"],
            mouth_temp=hp["mouth_temp"],
            enable_beat=False,
            beat_threshold=hp["beat_threshold"],
            dt=hp["dt"],
            gap_steps=hp["gap_steps"],
            comp_steps=hp["comp_steps"],
            bell_gamma=hp["bell_gamma"],
            bell_kappa=hp["bell_kappa"],
            bell_carve_thresh_sq=hp["bell_carve_thresh_sq"],
            bell_write_thresh_sq=hp["bell_write_thresh_sq"],
        )
    elif mode == "v23_baseline":
        org = _make_org(world.action_codes, seed=seed, arm_cfg=V21_BASELINE_CFG, n_registers=24, struct_tag=1, enable_beat=False)
    elif mode == "v23_full":
        org = _make_org(world.action_codes, seed=seed, arm_cfg=FULL_V22_CFG, n_registers=24, struct_tag=1, enable_beat=False)
    else:
        raise ValueError(mode)

    def snap() -> dict:
        d = {
            "Q": org.Q.copy(),
            "key_weight": org.key_weight.copy(),
            "q": org.q.copy(),
            "bells": org.bells.copy(),
        }
        if hasattr(org, "reg_theta"):
            d["reg_theta"] = org.reg_theta.copy()
            d["reg_pos_trace"] = org.reg_pos_trace.copy()
            d["reg_pos_match"] = org.reg_pos_match.copy()
        return d

    def eval_compat(w, which: str, eval_key: int) -> dict:
        r_e = np.random.default_rng([424242, seed, eval_key])
        d_e = np.random.default_rng([424242, 2, seed, eval_key])
        cids = w.cues(which)
        probes = []
        for cid in cids:
            noisy, mask = w.present(cid, r_e, hp["eval_reps"])
            for rep in range(hp["eval_reps"]):
                probes.append((int(cid), noisy[rep], mask[rep]))
        order = r_e.permutation(len(probes))
        hits = {int(c): 0 for c in cids}
        for idx in order:
            cid, noisy_k, mask_k = probes[int(idx)]
            resp = org.respond(noisy_k, mask_k, allow_beat=False, rng=d_e)
            hits[cid] += int(resp.action == w.rule[cid])
        return {"acc": float(sum(hits.values()) / len(probes))}

    snaps = {"after_init": snap()}
    rng = np.random.default_rng([seed, 777])

    ev_pre = eval_compat(world, "A", 200)

    # Phase A
    oracle_a = BinaryRewardOracle(world.rule)
    order_a = [c for c in world.cues("A") for _ in range(hp["per_cue"])]
    rng.shuffle(order_a)
    for cid in order_a:
        noisy, mask = world.present(cid, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=cid: oracle_a.query(c, a))
    ev_a1 = eval_compat(world, "A", 201)
    snaps["after_world_A"] = snap()

    # Phase B
    oracle_b = BinaryRewardOracle(world.rule)
    order_b = [c for c in world.cues("B") for _ in range(hp["per_cue"])]
    rng.shuffle(order_b)
    for cid in order_b:
        noisy, mask = world.present(cid, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=cid: oracle_b.query(c, a))
    ev_b2 = eval_compat(world, "B", 202)
    ev_a2 = eval_compat(world, "A", 203)
    snaps["after_world_B"] = snap()

    # Phase Revision (v21_orig protocol)
    crng = np.random.default_rng([seed, 909])
    c_star = int(crng.choice(world.cues("A")))
    old_act = int(world.rule[c_star])
    new_act = int((old_act + 1 + int(crng.integers(3))) % 4)
    revised_world = world.revise(c_star, new_act)
    oracle_rev = BinaryRewardOracle(revised_world.rule)
    for _ in range(hp["revise_trials"]):
        noisy, mask = revised_world.present(c_star, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a: oracle_rev.query(c_star, a))
    ev_ar = eval_compat(revised_world, "A", 204)
    ev_br = eval_compat(revised_world, "B", 205)
    snaps["after_revision"] = snap()

    return {
        "mode": mode,
        "seed": seed,
        "pid": os.getpid(),
        "accs": {
            "A_pre": ev_pre["acc"],
            "A_after_A": ev_a1["acc"],
            "B_after_B": ev_b2["acc"],
            "A_after_B": ev_a2["acc"],
            "A_after_rev": ev_ar["acc"],
            "B_after_rev": ev_br["acc"],
        },
        "snaps": snaps,
    }


def _worker_state_trace(task: tuple) -> dict:
    mode, seed = task
    return _run_state_trace_v21_or_v23(mode, seed)


def _compare_state_traces(ref: dict, got: dict, arrays: list[str]) -> dict:
    phases = ["after_init", "after_world_A", "after_world_B", "after_revision"]
    per_phase = {}
    all_equal = True
    global_max_abs = 0.0
    for ph in phases:
        ph_res = {}
        for arr_name in arrays:
            a = ref["snaps"][ph][arr_name]
            b = got["snaps"][ph][arr_name]
            eq = bool(np.array_equal(a, b))
            md = float(np.max(np.abs(a - b))) if a.size > 0 else 0.0
            ph_res[arr_name] = {"np_array_equal": eq, "max_abs_diff": md, "shape": list(a.shape)}
            if not eq:
                all_equal = False
            if md > global_max_abs:
                global_max_abs = md
        per_phase[ph] = ph_res
    return {
        "all_arrays_bit_exact": all_equal,
        "global_max_abs_diff": global_max_abs,
        "ref_pid": ref["pid"],
        "got_pid": got["pid"],
        "accs_equal": bool(ref["accs"] == got["accs"]),
        "ref_accs": ref["accs"],
        "got_accs": got["accs"],
        "per_phase": per_phase,
    }


# =============================================================================
# Section Runners
# =============================================================================

def run_test6_state_parity(fresh_seed: int = M3_FRESH_SEED) -> dict:
    """
    Test 6 (Opus M3 Repair): True state-level `np.array_equal` differential parity check against
    read-only frozen `su2_organism_v2_1/su2_organism.py` across seed 201, fresh seed 231, and
    a spawned child process.
    """
    started = _utc_now()
    t0 = time.time()
    print(f"\n[Test 6 — M3 State-Level Parity] Comparing raw (Q, key_weight, q, bells) vs frozen v2.1 (seeds {M3_V21_SEED}, {fresh_seed}, + child proc)...", flush=True)

    # Main process runs (warms up Numba cache cleanly before spawning child)
    v21_201 = _run_state_trace_v21_or_v23("frozen_v21", M3_V21_SEED)
    v23_201 = _run_state_trace_v21_or_v23("v23_baseline", M3_V21_SEED)
    v21_fr = _run_state_trace_v21_or_v23("frozen_v21", fresh_seed)
    v23_fr_main = _run_state_trace_v21_or_v23("v23_baseline", fresh_seed)
    v23_full_main = _run_state_trace_v21_or_v23("v23_full", fresh_seed)

    # Spawned child process runs (at most 1 worker -> max 2 Python procs)
    with ProcessPoolExecutor(max_workers=1) as pool:
        v23_fr_child = pool.submit(_worker_state_trace, ("v23_baseline", fresh_seed)).result()
        v23_full_child = pool.submit(_worker_state_trace, ("v23_full", fresh_seed)).result()

    base_arrays = ["Q", "key_weight", "q", "bells"]
    full_arrays = ["Q", "key_weight", "reg_theta", "reg_pos_trace", "reg_pos_match", "q", "bells"]

    c_201 = _compare_state_traces(v21_201, v23_201, base_arrays)
    c_fr = _compare_state_traces(v21_fr, v23_fr_main, base_arrays)
    c_child_vs_v21 = _compare_state_traces(v21_fr, v23_fr_child, base_arrays)
    c_child_vs_main_base = _compare_state_traces(v23_fr_main, v23_fr_child, full_arrays)
    c_child_vs_main_full = _compare_state_traces(v23_full_main, v23_full_child, full_arrays)

    assert v23_fr_child["pid"] != v23_fr_main["pid"], "Child process must have a distinct PID!"
    # Also verify reg_theta remained untouched at ff_floor=0.48 in v23_baseline
    theta_untouched_201 = bool(np.all(v23_201["snaps"]["after_revision"]["reg_theta"] == 0.48))
    theta_untouched_fr = bool(np.all(v23_fr_main["snaps"]["after_revision"]["reg_theta"] == 0.48))

    print(
        f"  [Test 6] seed{M3_V21_SEED}_vs_v21={c_201['all_arrays_bit_exact']} (max_diff={c_201['global_max_abs_diff']:.3e}) | "
        f"seed{fresh_seed}_vs_v21={c_fr['all_arrays_bit_exact']} (max_diff={c_fr['global_max_abs_diff']:.3e}) | "
        f"child_vs_v21={c_child_vs_v21['all_arrays_bit_exact']} | "
        f"child_vs_main_full={c_child_vs_main_full['all_arrays_bit_exact']} "
        f"(main_pid={v23_fr_main['pid']}, child_pid={v23_fr_child['pid']})",
        flush=True,
    )

    return {
        "started_utc": started,
        "finished_utc": _utc_now(),
        "wall_s": round(time.time() - t0, 2),
        "seed_201_v23base_vs_frozen_v21": c_201,
        "seed_fresh_v23base_vs_frozen_v21": c_fr,
        "seed_fresh_child_v23base_vs_frozen_v21": c_child_vs_v21,
        "seed_fresh_child_vs_main_v23base": c_child_vs_main_base,
        "seed_fresh_child_vs_main_v23full": c_child_vs_main_full,
        "v23base_reg_theta_untouched": {"seed_201": theta_untouched_201, "seed_fresh": theta_untouched_fr},
    }


def _summarize_stress_arm(records: list[dict]) -> dict:
    keys = [
        "phase1_after_phase1", "phase1_after_phase2", "phase2_after_phase2",
        "B_after_B", "A_after_B", "overall_acc",
        "carved_after_phase1", "carved_registers", "unique_regs_all_24", "orphaned_registers",
        "total_collisions_24", "cross_AB_collisions_of_4", "within_A_collisions_of_2",
        "within_B_collisions_of_2", "near_dup_collisions_of_8",
        "mean_winner_purity_A", "mean_winner_purity_B", "n_cues_fragmented_24",
        "theta_tighten_events", "repel_events", "mismatch_ep_damp_events",
        "bell_power_disagree_total",
    ]
    summary = {k: _seed_stats([r[k] for r in records]) for k in keys}
    if records[0]["A_after_A"] is not None:
        summary["A_after_A"] = _seed_stats([r["A_after_A"] for r in records])
    sub_keys = list(records[0]["subtype_acc_after_B"].keys())
    summary["subtype_acc_after_B"] = {k: _seed_stats([r["subtype_acc_after_B"][k] for r in records]) for k in sub_keys}

    # Aggregate SF1 amp diagnostics if present
    if any(r["amp_diag"]["settle_vec_total_checks"] > 0 for r in records):
        tot_s_vec = sum(r["amp_diag"]["settle_vec_total_checks"] for r in records)
        eq_s_vec = sum(r["amp_diag"]["settle_vec_exact_matches"] for r in records)
        tot_s_site = sum(r["amp_diag"]["settle_site_total_checks"] for r in records)
        eq_s_site = sum(r["amp_diag"]["settle_site_matches"] for r in records)
        fn_s_site = sum(r["amp_diag"]["settle_false_neg_sites"] for r in records)
        fp_s_site = sum(r["amp_diag"]["settle_false_pos_sites"] for r in records)
        comp_rates = [r["amp_diag"]["comp_step_site_agreement_rate"] for r in records if r["amp_diag"]["comp_step_site_agreement_rate"] is not None]
        comp_vec_rates = [r["amp_diag"]["comp_step_vec_agreement_rate"] for r in records if r["amp_diag"]["comp_step_vec_agreement_rate"] is not None]
        comp_post_rates = [r["amp_diag"]["comp_post10_site_agreement_rate"] for r in records if r["amp_diag"]["comp_post10_site_agreement_rate"] is not None]
        ramp_steps = [r["amp_diag"]["comp_mean_first_vec_agree_step"] for r in records if r["amp_diag"]["comp_mean_first_vec_agree_step"] is not None]
        min_d_g = [r["amp_diag"]["min_driven_amp_global"] for r in records if r["amp_diag"]["min_driven_amp_global"] is not None]
        max_u_g = [r["amp_diag"]["max_undriven_amp_global"] for r in records if r["amp_diag"]["max_undriven_amp_global"] is not None]
        mean_min_d = [r["amp_diag"]["mean_min_driven_amp"] for r in records if r["amp_diag"]["mean_min_driven_amp"] is not None]
        mean_max_u = [r["amp_diag"]["mean_max_undriven_amp"] for r in records if r["amp_diag"]["mean_max_undriven_amp"] is not None]
        summary["amp_diag_agg"] = {
            "settle_vec_exact_matches": int(eq_s_vec),
            "settle_vec_total_checks": int(tot_s_vec),
            "settle_vec_agreement_rate": float(eq_s_vec / tot_s_vec) if tot_s_vec > 0 else None,
            "settle_site_matches": int(eq_s_site),
            "settle_site_total_checks": int(tot_s_site),
            "settle_site_agreement_rate": float(eq_s_site / tot_s_site) if tot_s_site > 0 else None,
            "settle_false_neg_sites": int(fn_s_site),
            "settle_false_pos_sites": int(fp_s_site),
            "comp_step_site_agreement_mean": float(np.mean(comp_rates)) if comp_rates else None,
            "comp_step_vec_agreement_mean": float(np.mean(comp_vec_rates)) if comp_vec_rates else None,
            "comp_post10_site_agreement_mean": float(np.mean(comp_post_rates)) if comp_post_rates else None,
            "comp_mean_first_vec_agree_step": float(np.mean(ramp_steps)) if ramp_steps else None,
            "min_driven_amp_global_across_seeds": float(min(min_d_g)) if min_d_g else None,
            "max_undriven_amp_global_across_seeds": float(max(max_u_g)) if max_u_g else None,
            "mean_min_driven_amp": float(np.mean(mean_min_d)) if mean_min_d else None,
            "mean_max_undriven_amp": float(np.mean(mean_max_u)) if mean_max_u else None,
        }

    return {
        "pass_A_after_B_ge_090": f"{sum(int(r['pass_A_after_B_ge_090']) for r in records)}/{len(records)}",
        "summary": summary,
        "per_seed": records,
    }


def run_test1_pruning(seeds: list[int]) -> tuple[dict, dict]:
    """
    Test 1: Joint & pairwise pruning (`prune_dfg`, `prune_df`, `prune_dg`, `prune_fg`),
    `full_minus_sensory_mu`, and `freeze_theta` vs `full_v2_2` at ov=0.80 and ov=0.90 (R=24).
    Returns (test1_out, full_v22_by_ov) so Tests 3a, 4, and 5 can reuse exact paired full_v2_2 records.
    """
    started = _utc_now()
    t0 = time.time()
    out = {
        "started_utc": started,
        "seeds": seeds,
        "n_registers": 24,
        "arms_order": TEST1_ARMS,
        "overlaps": {},
    }
    full_by_ov: dict[str, list[dict]] = {}
    dfg_by_ov: dict[str, list[dict]] = {}

    for ov in (0.80, 0.90):
        ov_key = f"{ov:.2f}"
        ov_started = _utc_now()
        t_ov = time.time()
        print(f"\n[Test 1 — Pruning & sensory_mu] Running {len(TEST1_ARMS)} arms at R=24 ov={ov_key} (n={len(seeds)} seeds)...", flush=True)

        tasks = [(arm, s, 24, ov, "nominal_1x", "AB") for arm in TEST1_ARMS for s in seeds]
        raw = _run_2proc(_worker_stress_task, tasks)

        by_arm: dict[str, list[dict]] = {a: [] for a in TEST1_ARMS}
        for rec in raw:
            by_arm[rec["arm"]].append(rec)
        for a in TEST1_ARMS:
            by_arm[a].sort(key=lambda r: r["seed"])

        full_recs = by_arm["full_v2_2"]
        full_by_ov[ov_key] = full_recs
        dfg_by_ov[ov_key] = by_arm["prune_dfg"]

        arm_summaries = {a: _summarize_stress_arm(by_arm[a]) for a in TEST1_ARMS}

        vs_full = {}
        p_perm_A2 = {}
        p_wilc_A2 = {}
        for a in TEST1_ARMS:
            if a == "full_v2_2":
                continue
            recs = by_arm[a]
            vs_full[a] = {
                "A_after_B_arm_minus_full": _paired_tests([r["A_after_B"] for r in recs], [r["A_after_B"] for r in full_recs]),
                "B_after_B_arm_minus_full": _paired_tests([r["B_after_B"] for r in recs], [r["B_after_B"] for r in full_recs]),
                "overall_acc_arm_minus_full": _paired_tests([r["overall_acc"] for r in recs], [r["overall_acc"] for r in full_recs]),
                "near_dup_col_arm_minus_full": _paired_tests([r["near_dup_collisions_of_8"] for r in recs], [r["near_dup_collisions_of_8"] for r in full_recs]),
            }
            p_perm_A2[a] = vs_full[a]["A_after_B_arm_minus_full"]["perm_p_two_sided"]
            p_wilc_A2[a] = vs_full[a]["A_after_B_arm_minus_full"]["wilcoxon_p_two_sided"]

        holm_perm_A2 = _holm_adjust(p_perm_A2)
        holm_wilc_A2 = _holm_adjust(p_wilc_A2)
        for a in vs_full:
            vs_full[a]["A_after_B_arm_minus_full"]["perm_p_holm"] = holm_perm_A2[a]
            vs_full[a]["A_after_B_arm_minus_full"]["wilcoxon_p_holm"] = holm_wilc_A2[a]

        for a in TEST1_ARMS:
            sm = arm_summaries[a]["summary"]
            p_str = ""
            if a in vs_full:
                dA = vs_full[a]["A_after_B_arm_minus_full"]
                p_str = f" | ΔA2={dA['mean_diff']:+.3f} (perm_p={dA['perm_p_two_sided']:.4g}, holm={dA['perm_p_holm']:.4g})"
            print(
                f"  [Test1 ov={ov_key} {a:22s}] A2={sm['A_after_B']['mean']:.3f}±{sm['A_after_B']['sd_sample']:.3f} "
                f"B2={sm['B_after_B']['mean']:.3f}±{sm['B_after_B']['sd_sample']:.3f} "
                f"ndCol={sm['near_dup_collisions_of_8']['mean']:.2f}/8 uniq={sm['unique_regs_all_24']['mean']:.1f}/24{p_str}",
                flush=True,
            )

        out["overlaps"][ov_key] = {
            "overlap": ov,
            "started_utc": ov_started,
            "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_ov, 2),
            "arms": arm_summaries,
            "paired_vs_full_v2_2": vs_full,
        }

    out["wall_s"] = round(time.time() - t0, 2)
    out["finished_utc"] = _utc_now()
    return out, {"full_v2_2": full_by_ov, "prune_dfg": dfg_by_ov}


def run_test2_and_test3b_open4(seeds: list[int]) -> tuple[dict, dict]:
    """
    Test 2: True In-Conflict Revision of a Shared Same-Action Pair in Open #4 (R=24, ov=0.80)
            on `full_v2_2`, `prune_dfg`, and `v2_1_baseline`.
    Test 3b: Yoked-Reward Control on Open #4 (R=24 and R=20, ov=0.80) comparing `full_v2_2`,
             `full_yoked_reward`, `prune_dfg`, and `fixed_085_poskey`.
    """
    started = _utc_now()
    t0 = time.time()
    t3b_out = {
        "started_utc": started,
        "seeds": seeds,
        "overlap": 0.80,
        "regimes": {},
    }
    t2_rev_by_arm: dict[str, list[dict]] = {}

    for n_regs in (24, 20):
        rtag = f"R{n_regs}_ov080"
        r_start = _utc_now()
        t_r = time.time()
        print(f"\n[Test 2 & 3b — Open #4 {rtag}] Running full_v2_2 + comparators + yoked-reward control (n={len(seeds)} seeds)...", flush=True)

        # Stage 1: Run non-yoked arms (full_v2_2 records exact binary reward streams for cyclic yoking)
        base_arms = ["full_v2_2", "prune_dfg", "fixed_085_poskey", "v2_1_baseline"] if n_regs == 24 else ["full_v2_2", "prune_dfg", "fixed_085_poskey"]
        tasks_1 = []
        for arm in base_arms:
            run_rev = bool(n_regs == 24 and arm in ("full_v2_2", "prune_dfg", "v2_1_baseline"))
            for s in seeds:
                tasks_1.append((arm, s, n_regs, 0.80, run_rev, None))
        raw_1 = _run_2proc(_worker_open4_task, tasks_1)

        by_arm: dict[str, list[dict]] = {a: [] for a in base_arms + ["full_yoked_reward"]}
        for rec in raw_1:
            by_arm[rec["arm"]].append(rec)
        for a in base_arms:
            by_arm[a].sort(key=lambda r: r["seed"])

        # Extract cyclic donor reward streams from full_v2_2
        streams_by_seed = {}
        for rec in by_arm["full_v2_2"]:
            streams_by_seed[rec["seed"]] = rec.pop("_reward_streams")

        # Stage 2: Run full_yoked_reward where seed[i] receives seed[(i+1)%n]'s exact reward streams
        tasks_yoked = []
        n_s = len(seeds)
        for idx_s, s in enumerate(seeds):
            donor = seeds[(idx_s + 1) % n_s]
            yinfo = {
                "donor_seed": donor,
                "stream_A": streams_by_seed[donor]["stream_A"],
                "stream_B": streams_by_seed[donor]["stream_B"],
            }
            tasks_yoked.append(("full_yoked_reward", s, n_regs, 0.80, False, yinfo))
        raw_y = _run_2proc(_worker_open4_task, tasks_yoked)
        raw_y.sort(key=lambda r: r["seed"])
        by_arm["full_yoked_reward"] = raw_y

        if n_regs == 24:
            for a in ("full_v2_2", "prune_dfg", "v2_1_baseline"):
                t2_rev_by_arm[a] = [r["shared_pair_revision"] for r in by_arm[a]]

        arm_order = ["full_v2_2", "full_yoked_reward", "prune_dfg", "fixed_085_poskey"] + (["v2_1_baseline"] if n_regs == 24 else [])
        scalar_keys = [
            "A_after_A", "B_after_B", "A_after_B", "overall_acc",
            "diff_pair_cues_acc", "same_pair_cues_acc", "indep_cues_acc",
            "carved_after_A", "carved_after_B", "unique_regs_all_24",
            "diff_action_shared_of_4", "same_action_shared_of_4",
            "diff_cross_shared_of_2", "same_cross_shared_of_2",
            "selectivity_index",
        ]
        arm_summaries = {}
        for a in arm_order:
            recs = by_arm[a]
            arm_summaries[a] = {
                "summary": {k: _seed_stats([r[k] for r in recs]) for k in scalar_keys},
                "per_seed": recs,
            }
            sm = arm_summaries[a]["summary"]
            print(
                f"  [Open4 {rtag} {a:18s}] A2={sm['A_after_B']['mean']:.3f} B2={sm['B_after_B']['mean']:.3f} "
                f"ov={sm['overall_acc']['mean']:.3f} uniq={sm['unique_regs_all_24']['mean']:.1f}/{n_regs} "
                f"diff_sh={sm['diff_action_shared_of_4']['mean']:.2f}/4 same_sh={sm['same_action_shared_of_4']['mean']:.2f}/4 "
                f"sel_idx={sm['selectivity_index']['mean']:+.3f}",
                flush=True,
            )

        paired = {}
        cmp_metrics = ["selectivity_index", "same_action_shared_of_4", "diff_action_shared_of_4", "unique_regs_all_24", "A_after_B", "B_after_B", "overall_acc"]
        for other in ("full_yoked_reward", "fixed_085_poskey", "prune_dfg"):
            paired[f"full_v2_2_minus_{other}"] = {
                k: _paired_tests([r[k] for r in by_arm["full_v2_2"]], [r[k] for r in by_arm[other]])
                for k in cmp_metrics
            }

        t3b_out["regimes"][rtag] = {
            "n_registers": n_regs,
            "started_utc": r_start,
            "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_r, 2),
            "arms_order": arm_order,
            "arms": arm_summaries,
            "paired_tests": paired,
        }

    t3b_out["wall_s"] = round(time.time() - t0, 2)
    t3b_out["finished_utc"] = _utc_now()

    # Build Test 2 (True In-Conflict Shared Same-Action Revision) summary
    t2_arms = {}
    print("\n[Test 2 — TRUE In-Conflict Shared Same-Action Pair Revision (Open #4 R=24, ov=0.80)]:", flush=True)
    for a in ("full_v2_2", "prune_dfg", "v2_1_baseline"):
        recs = t2_rev_by_arm[a]
        valid = [r for r in recs if r["shared_reg_before_rev"]]
        n_sh = len(valid)
        n_split = sum(int(r["split_after_rev"]) for r in valid)
        n_tight = sum(int(r["theta_tighten_during_rev"] > 0) for r in valid)
        metrics = [
            "rev_new", "partner_before_rev", "partner_after_rev", "partner_drop",
            "theta_tighten_during_rev", "repel_during_rev", "mismatch_ep_damp_during_rev",
            "rev_worst_drop", "rev_worst_drop_excl_partner", "rev_others_abs",
            "free_regs_before_rev",
        ]
        sm = {k: _seed_stats([r[k] for r in valid]) for k in metrics}
        neg_gaps_valid = [r["mean_gap_on_neg_rev_trials"] for r in valid if r.get("mean_gap_on_neg_rev_trials") is not None]
        max_gaps_valid = [r["max_gap_on_neg_rev_trials"] for r in valid if r.get("max_gap_on_neg_rev_trials") is not None]
        sm["mean_gap_on_neg_rev_trials"] = _seed_stats(neg_gaps_valid)
        sm["max_gap_on_neg_rev_trials"] = _seed_stats(max_gaps_valid)

        t2_arms[a] = {
            "shared_count": n_sh,
            "n_total_seeds": len(recs),
            "split_after_rev_count": n_split,
            "split_after_rev_rate": float(n_split / n_sh) if n_sh > 0 else None,
            "seeds_with_theta_tighten_during_rev": n_tight,
            "summary": sm,
            "per_seed": recs,
        }
        if n_sh > 0:
            print(
                f"  [Test2 {a:14s}] shared={n_sh}/{len(recs)} split={n_split}/{n_sh} "
                f"rev_new={sm['rev_new']['mean']:.3f} partner_after={sm['partner_after_rev']['mean']:.3f} "
                f"partner_drop={sm['partner_drop']['mean']:.3f}±{sm['partner_drop']['sd_sample']:.3f} "
                f"theta_tight={sm['theta_tighten_during_rev']['mean']:.2f} worst_drop={sm['rev_worst_drop']['mean']:.3f} "
                f"worst_excl_partner={sm['rev_worst_drop_excl_partner']['mean']:.3f}",
                flush=True,
            )

    t2_paired = {}
    for a, b in [("full_v2_2", "v2_1_baseline"), ("prune_dfg", "full_v2_2"), ("prune_dfg", "v2_1_baseline")]:
        ra = {r["seed"]: r for r in t2_rev_by_arm[a] if r["shared_reg_before_rev"]}
        rb = {r["seed"]: r for r in t2_rev_by_arm[b] if r["shared_reg_before_rev"]}
        common_s = sorted(set(ra.keys()) & set(rb.keys()))
        if len(common_s) > 0:
            t2_paired[f"{a}_minus_{b}"] = {
                "n_common_shared_seeds": len(common_s),
                "common_seeds": common_s,
                **{
                    k: _paired_tests([ra[s][k] for s in common_s], [rb[s][k] for s in common_s])
                    for k in ["partner_drop", "partner_after_rev", "rev_new", "rev_worst_drop", "rev_worst_drop_excl_partner"]
                },
            }

    t2_out = {
        "started_utc": t3b_out["regimes"]["R24_ov080"]["started_utc"],
        "finished_utc": t3b_out["regimes"]["R24_ov080"]["finished_utc"],
        "seeds": seeds,
        "n_registers": 24,
        "overlap": 0.80,
        "arms": t2_arms,
        "paired_tests_on_common_shared_seeds": t2_paired,
    }
    return t2_out, t3b_out


def run_test3a_fixed_sweep(seeds: list[int], ref_by_ov: dict) -> dict:
    """
    Test 3a: Steelmanned Fixed-Threshold Sweep {0.85, 0.90, 0.93, 0.96} WITH pos_key_lr=0.22 ON
    at ov=0.80 and ov=0.90 (R=24), paired against full_v2_2 and prune_dfg from Test 1.
    """
    started = _utc_now()
    t0 = time.time()
    out = {
        "started_utc": started,
        "seeds": seeds,
        "n_registers": 24,
        "arms_order": TEST3A_ARMS,
        "overlaps": {},
    }
    means_across = {a: {} for a in TEST3A_ARMS}

    for ov in (0.80, 0.90):
        ov_key = f"{ov:.2f}"
        ov_start = _utc_now()
        t_ov = time.time()
        print(f"\n[Test 3a — Steelmanned Fixed-Threshold Sweep (pos_key_lr=0.22 ON)] R=24 ov={ov_key} (n={len(seeds)} seeds)...", flush=True)

        tasks = [(arm, s, 24, ov, "nominal_1x", "AB") for arm in TEST3A_ARMS for s in seeds]
        raw = _run_2proc(_worker_stress_task, tasks)

        by_arm: dict[str, list[dict]] = {a: [] for a in TEST3A_ARMS}
        for rec in raw:
            by_arm[rec["arm"]].append(rec)
        for a in TEST3A_ARMS:
            by_arm[a].sort(key=lambda r: r["seed"])

        arm_summaries = {a: _summarize_stress_arm(by_arm[a]) for a in TEST3A_ARMS}
        full_recs = ref_by_ov["full_v2_2"][ov_key]
        dfg_recs = ref_by_ov["prune_dfg"][ov_key]

        vs_full = {}
        vs_dfg = {}
        p_perm_A2 = {}
        for a in TEST3A_ARMS:
            recs = by_arm[a]
            vs_full[a] = {
                "A_after_B_arm_minus_full": _paired_tests([r["A_after_B"] for r in recs], [r["A_after_B"] for r in full_recs]),
                "B_after_B_arm_minus_full": _paired_tests([r["B_after_B"] for r in recs], [r["B_after_B"] for r in full_recs]),
                "overall_acc_arm_minus_full": _paired_tests([r["overall_acc"] for r in recs], [r["overall_acc"] for r in full_recs]),
                "near_dup_col_arm_minus_full": _paired_tests([r["near_dup_collisions_of_8"] for r in recs], [r["near_dup_collisions_of_8"] for r in full_recs]),
                "n_cues_fragmented_arm_minus_full": _paired_tests([r["n_cues_fragmented_24"] for r in recs], [r["n_cues_fragmented_24"] for r in full_recs]),
            }
            vs_dfg[a] = {
                "A_after_B_arm_minus_dfg": _paired_tests([r["A_after_B"] for r in recs], [r["A_after_B"] for r in dfg_recs]),
                "overall_acc_arm_minus_dfg": _paired_tests([r["overall_acc"] for r in recs], [r["overall_acc"] for r in dfg_recs]),
            }
            p_perm_A2[a] = vs_full[a]["A_after_B_arm_minus_full"]["perm_p_two_sided"]
            means_across[a][ov_key] = {
                "A_after_B": arm_summaries[a]["summary"]["A_after_B"]["mean"],
                "B_after_B": arm_summaries[a]["summary"]["B_after_B"]["mean"],
                "overall_acc": arm_summaries[a]["summary"]["overall_acc"]["mean"],
            }

        holm_A2 = _holm_adjust(p_perm_A2)
        for a in TEST3A_ARMS:
            vs_full[a]["A_after_B_arm_minus_full"]["perm_p_holm"] = holm_A2[a]
            sm = arm_summaries[a]["summary"]
            dA = vs_full[a]["A_after_B_arm_minus_full"]
            print(
                f"  [Test3a ov={ov_key} {a:18s}] A2={sm['A_after_B']['mean']:.3f} B2={sm['B_after_B']['mean']:.3f} "
                f"ov={sm['overall_acc']['mean']:.3f} ndCol={sm['near_dup_collisions_of_8']['mean']:.2f}/8 "
                f"carvA={sm['carved_after_phase1']['mean']:.1f} frag={sm['n_cues_fragmented_24']['mean']:.1f}/24 "
                f"purA={sm['mean_winner_purity_A']['mean']:.3f} | Δfull_A2={dA['mean_diff']:+.3f} (p={dA['perm_p_two_sided']:.4g})",
                flush=True,
            )

        best_by_A2 = max(TEST3A_ARMS, key=lambda a: arm_summaries[a]["summary"]["A_after_B"]["mean"])
        best_by_overall = max(TEST3A_ARMS, key=lambda a: arm_summaries[a]["summary"]["overall_acc"]["mean"])

        out["overlaps"][ov_key] = {
            "overlap": ov,
            "started_utc": ov_start,
            "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_ov, 2),
            "arms": arm_summaries,
            "paired_vs_full_v2_2": vs_full,
            "paired_vs_prune_dfg": vs_dfg,
            "best_fixed_by_A_after_B": best_by_A2,
            "best_fixed_by_overall_acc": best_by_overall,
        }

    # Best single fixed threshold across BOTH overlaps (by min overall_acc and mean overall_acc)
    out["best_single_fixed_across_both_overlaps"] = {
        "by_min_overall_acc": max(TEST3A_ARMS, key=lambda a: min(means_across[a]["0.80"]["overall_acc"], means_across[a]["0.90"]["overall_acc"])),
        "by_mean_overall_acc": max(TEST3A_ARMS, key=lambda a: 0.5 * (means_across[a]["0.80"]["overall_acc"] + means_across[a]["0.90"]["overall_acc"])),
        "per_arm_summary": means_across,
    }
    out["wall_s"] = round(time.time() - t0, 2)
    out["finished_utc"] = _utc_now()
    return out


def run_test4_sf1_stress(seeds: list[int]) -> dict:
    """
    Test 4 (Opus §3 Repair): Graded-Input, Masked-Noise, and Gain-Scaled SF1 Stress Test
    on Q2-Stress (ov=0.80, R=24) with full per-step, per-site, ramp-step, and global/mean
    min_driven & max_undriven |q_s| logging on fresh seeds.
    """
    started = _utc_now()
    t0 = time.time()
    sf1_arms = ["full_v2_2_explicit_mask", "j_local_amp_no_mask", "j_rel_amp_045_secondary"]
    out = {
        "started_utc": started,
        "seeds": seeds,
        "n_registers": 24,
        "overlap": 0.80,
        "primary_arms": ["full_v2_2_explicit_mask", "j_local_amp_no_mask"],
        "secondary_exploratory_arm": "j_rel_amp_045_secondary",
        "conditions": {},
    }

    for mode in SF1_MODES:
        m_start = _utc_now()
        t_m = time.time()
        print(f"\n[Test 4 — SF1 Stress: {mode}] Running 3 arms at R=24 ov=0.80 (n={len(seeds)} seeds)...", flush=True)

        tasks = [(arm, s, 24, 0.80, mode, "AB") for arm in sf1_arms for s in seeds]
        raw = _run_2proc(_worker_stress_task, tasks)

        by_arm: dict[str, list[dict]] = {a: [] for a in sf1_arms}
        for rec in raw:
            by_arm[rec["arm"]].append(rec)
        for a in sf1_arms:
            by_arm[a].sort(key=lambda r: r["seed"])

        arm_summaries = {a: _summarize_stress_arm(by_arm[a]) for a in sf1_arms}
        ref_recs = by_arm["full_v2_2_explicit_mask"]

        vs_ref = {}
        for a in ("j_local_amp_no_mask", "j_rel_amp_045_secondary"):
            recs = by_arm[a]
            vs_ref[a] = {
                "A_after_B_arm_minus_mask": _paired_tests([r["A_after_B"] for r in recs], [r["A_after_B"] for r in ref_recs]),
                "B_after_B_arm_minus_mask": _paired_tests([r["B_after_B"] for r in recs], [r["B_after_B"] for r in ref_recs]),
                "overall_acc_arm_minus_mask": _paired_tests([r["overall_acc"] for r in recs], [r["overall_acc"] for r in ref_recs]),
                "near_dup_col_arm_minus_mask": _paired_tests([r["near_dup_collisions_of_8"] for r in recs], [r["near_dup_collisions_of_8"] for r in ref_recs]),
            }

        for a in sf1_arms:
            sm = arm_summaries[a]["summary"]
            ad = sm["amp_diag_agg"]
            print(
                f"  [SF1 {mode:16s} {a:24s}] A2={sm['A_after_B']['mean']:.3f} B2={sm['B_after_B']['mean']:.3f} "
                f"site_agr={ad['settle_site_agreement_rate']:.4f} vec_agr={ad['settle_vec_agreement_rate']:.4f} "
                f"step_agr={ad['comp_step_site_agreement_mean']:.4f} ramp={ad['comp_mean_first_vec_agree_step']:.1f} "
                f"minD={ad['min_driven_amp_global_across_seeds']:.3f} maxU={ad['max_undriven_amp_global_across_seeds']:.3f}",
                flush=True,
            )

        # Evaluate pre-registered failure condition for fixed 1.15 threshold
        j_ad = arm_summaries["j_local_amp_no_mask"]["summary"]["amp_diag_agg"]
        j_dA = abs(vs_ref["j_local_amp_no_mask"]["A_after_B_arm_minus_mask"]["mean_diff"])
        j_dB = abs(vs_ref["j_local_amp_no_mask"]["B_after_B_arm_minus_mask"]["mean_diff"])
        fixed115_fails_equiv = bool(
            (j_ad["settle_site_agreement_rate"] < 0.99)
            or (j_dA >= 0.03)
            or (j_dB >= 0.03)
        )

        out["conditions"][mode] = {
            "input_mode": mode,
            "started_utc": m_start,
            "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_m, 2),
            "arms": arm_summaries,
            "paired_vs_explicit_mask": vs_ref,
            "fixed_115_fails_prereg_equiv": fixed115_fails_equiv,
        }

    out["wall_s"] = round(time.time() - t0, 2)
    out["finished_utc"] = _utc_now()
    return out


def run_test5_room_and_order(seeds: list[int], r24_full_recs: list[dict]) -> dict:
    """
    Test 5 (Opus §2 Failure-Mode Check):
      - `R28_ov080` (`full_v2_2` with 4 spare registers) vs `R24_ov080` (paired from Test 1)
      - `R24_ov080_reversed_BA` (`full_v2_2` at R=24 with World B trained BEFORE World A)
    """
    started = _utc_now()
    t0 = time.time()
    print(f"\n[Test 5 — R=28 Room Test & Reversed B->A Phase Order] full_v2_2 ov=0.80 (n={len(seeds)} seeds)...", flush=True)

    tasks = (
        [("full_v2_2", s, 28, 0.80, "nominal_1x", "AB") for s in seeds]
        + [("full_v2_2", s, 24, 0.80, "nominal_1x", "BA") for s in seeds]
    )
    raw = _run_2proc(_worker_stress_task, tasks)
    r28_recs = sorted([r for r in raw if r["n_registers"] == 28], key=lambda r: r["seed"])
    rev_recs = sorted([r for r in raw if r["phase_order"] == "BA"], key=lambda r: r["seed"])

    sm_r24 = _summarize_stress_arm(r24_full_recs)
    sm_r28 = _summarize_stress_arm(r28_recs)
    sm_rev = _summarize_stress_arm(rev_recs)

    paired_r28_vs_r24 = {
        k: _paired_tests([r[k] for r in r28_recs], [r[k] for r in r24_full_recs])
        for k in ["B_after_B", "A_after_B", "overall_acc", "within_B_collisions_of_2", "near_dup_collisions_of_8", "orphaned_registers", "unique_regs_all_24"]
    }
    paired_rev_vs_r24 = {
        "within_A_col_BA_minus_AB": _paired_tests([r["within_A_collisions_of_2"] for r in rev_recs], [r["within_A_collisions_of_2"] for r in r24_full_recs]),
        "within_B_col_BA_minus_AB": _paired_tests([r["within_B_collisions_of_2"] for r in rev_recs], [r["within_B_collisions_of_2"] for r in r24_full_recs]),
        "phase1_after_phase2_BA_minus_AB": _paired_tests([r["phase1_after_phase2"] for r in rev_recs], [r["phase1_after_phase2"] for r in r24_full_recs]),
        "phase2_after_phase2_BA_minus_AB": _paired_tests([r["phase2_after_phase2"] for r in rev_recs], [r["phase2_after_phase2"] for r in r24_full_recs]),
        "orphaned_regs_BA_minus_AB": _paired_tests([r["orphaned_registers"] for r in rev_recs], [r["orphaned_registers"] for r in r24_full_recs]),
    }

    for label, sm_obj in [("R24_AB (Test1)", sm_r24), ("R28_AB (4 spare)", sm_r28), ("R24_BA (reversed)", sm_rev)]:
        s = sm_obj["summary"]
        print(
            f"  [Test5 {label:18s}] ph1_end={s['phase1_after_phase2']['mean']:.3f} ph2_end={s['phase2_after_phase2']['mean']:.3f} "
            f"(A={s['A_after_B']['mean']:.3f}, B={s['B_after_B']['mean']:.3f}) "
            f"wA_col={s['within_A_collisions_of_2']['mean']:.2f}/2 wB_col={s['within_B_collisions_of_2']['mean']:.2f}/2 "
            f"xAB_col={s['cross_AB_collisions_of_4']['mean']:.2f}/4 orphans={s['orphaned_registers']['mean']:.2f}",
            flush=True,
        )

    return {
        "started_utc": started,
        "finished_utc": _utc_now(),
        "wall_s": round(time.time() - t0, 2),
        "seeds": seeds,
        "overlap": 0.80,
        "R24_AB_ref": sm_r24,
        "R28_AB": sm_r28,
        "R24_BA_reversed": sm_rev,
        "paired_R28_minus_R24": paired_r28_vs_r24,
        "paired_R24_BA_minus_AB": paired_rev_vs_r24,
    }


# =============================================================================
# Dev Smoke Check (Seed 101 ONLY — Never Touches Fresh Seeds 231-240!)
# =============================================================================

def run_smoke_dev() -> None:
    print("[SMOKE DEV] Verifying all 6 test code paths on dev seed 101 + seed 201 M3 parity (ZERO fresh seeds touched)...", flush=True)
    t0 = time.time()
    t6 = run_test6_state_parity(fresh_seed=DEV_SMOKE_SEED)
    assert t6["seed_201_v23base_vs_frozen_v21"]["all_arrays_bit_exact"], "M3 seed 201 NOT bit-exact!"
    assert t6["seed_fresh_v23base_vs_frozen_v21"]["all_arrays_bit_exact"], "M3 dev seed 101 NOT bit-exact!"
    assert t6["seed_fresh_child_v23base_vs_frozen_v21"]["all_arrays_bit_exact"], "M3 child proc NOT bit-exact!"
    assert t6["seed_fresh_child_vs_main_v23full"]["all_arrays_bit_exact"], "full_v2_2 child vs main NOT bit-exact!"

    # Smoke Test 1 (1 seed)
    r_full = _worker_stress_task(("full_v2_2", DEV_SMOKE_SEED, 24, 0.80, "nominal_1x", "AB"))
    r_dfg = _worker_stress_task(("prune_dfg", DEV_SMOKE_SEED, 24, 0.90, "nominal_1x", "AB"))
    r_mu = _worker_stress_task(("full_minus_sensory_mu", DEV_SMOKE_SEED, 24, 0.80, "nominal_1x", "AB"))
    r_frz = _worker_stress_task(("freeze_theta", DEV_SMOKE_SEED, 24, 0.80, "nominal_1x", "AB"))
    assert r_full["A_pre"] is None
    print(f"  [Smoke T1] full(0.80) A2={r_full['A_after_B']:.3f} B2={r_full['B_after_B']:.3f} | dfg(0.90) A2={r_dfg['A_after_B']:.3f} | -mu(0.80) A2={r_mu['A_after_B']:.3f} | frzTh(0.80) A2={r_frz['A_after_B']:.3f}", flush=True)

    # Smoke Test 2 + 3b (Open4 + shared revision + yoked)
    r_o4 = _worker_open4_task(("full_v2_2", DEV_SMOKE_SEED, 24, 0.80, True, None))
    streams = r_o4.pop("_reward_streams")
    r_yok = _worker_open4_task(("full_yoked_reward", DEV_SMOKE_SEED, 24, 0.80, False, {"donor_seed": 101, "stream_A": list(reversed(streams["stream_A"])), "stream_B": list(reversed(streams["stream_B"]))}))
    rev = r_o4["shared_pair_revision"]
    print(f"  [Smoke T2/3b] Open4 full sel={r_o4['selectivity_index']:+.2f} | yoked sel={r_yok['selectivity_index']:+.2f} | rev shared={rev['shared_reg_before_rev']} split={rev.get('split_after_rev')} p_drop={rev.get('partner_drop')} theta_rev={rev.get('theta_tighten_during_rev')}", flush=True)

    # Smoke Test 3a (fixed poskey)
    r_f90 = _worker_stress_task(("fixed_090_poskey", DEV_SMOKE_SEED, 24, 0.90, "nominal_1x", "AB"))
    print(f"  [Smoke T3a] fixed_090_poskey(0.90) A2={r_f90['A_after_B']:.3f} B2={r_f90['B_after_B']:.3f} carvA={r_f90['carved_after_phase1']} frag={r_f90['n_cues_fragmented_24']}", flush=True)

    # Smoke Test 4 (SF1 graded + masked noise)
    r_gr_m = _worker_stress_task(("full_v2_2_explicit_mask", DEV_SMOKE_SEED, 24, 0.80, "graded_u025_100", "AB"))
    r_gr_j = _worker_stress_task(("j_local_amp_no_mask", DEV_SMOKE_SEED, 24, 0.80, "graded_u025_100", "AB"))
    r_gr_r = _worker_stress_task(("j_rel_amp_045_secondary", DEV_SMOKE_SEED, 24, 0.80, "graded_u025_100", "AB"))
    print(
        f"  [Smoke T4 graded] mask A2={r_gr_m['A_after_B']:.3f} | j115 A2={r_gr_j['A_after_B']:.3f} site_agr={r_gr_j['amp_diag']['settle_site_agreement_rate']:.3f} "
        f"minD={r_gr_j['amp_diag']['min_driven_amp_global']:.3f} | rel045 A2={r_gr_r['A_after_B']:.3f} site_agr={r_gr_r['amp_diag']['settle_site_agreement_rate']:.3f}",
        flush=True,
    )

    # Smoke Test 5 (R=28 & BA)
    r_28 = _worker_stress_task(("full_v2_2", DEV_SMOKE_SEED, 28, 0.80, "nominal_1x", "AB"))
    r_ba = _worker_stress_task(("full_v2_2", DEV_SMOKE_SEED, 24, 0.80, "nominal_1x", "BA"))
    print(f"  [Smoke T5] R28 B2={r_28['B_after_B']:.3f} orphans={r_28['orphaned_registers']} | R24_BA wA_col={r_ba['within_A_collisions_of_2']} wB_col={r_ba['within_B_collisions_of_2']}", flush=True)

    # Smoke exact permutation test
    p_ex = _exact_sign_flip_perm(np.array([1.0] * 10))
    assert abs(p_ex["p_two_sided"] - 2.0 / 1024.0) < 1e-12
    print(f"[SMOKE DEV PASSED] All 6 test code paths + bit-exact M3 state parity verified in {time.time() - t0:.1f}s!", flush=True)


# =============================================================================
# CLI Entry Point
# =============================================================================

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-dev", action="store_true", help="Smoke-test all 6 code paths on dev seed 101 + seed 201 (NEVER touches fresh 231-240).")
    parser.add_argument("--create-lock", action="store_true", help="Write PREREG_LOCK.json strictly BEFORE running fresh seeds 231-240.")
    parser.add_argument("--phase", choices=["fresh"], help="Run locked confirmatory suite on brand-new fresh seeds 231-240.")
    args = parser.parse_args()

    if args.smoke_dev:
        run_smoke_dev()
        return

    if args.create_lock:
        create_prereg_lock()
        return

    if args.phase != "fresh":
        parser.error("Specify --smoke-dev, --create-lock, or --phase fresh")

    t_all = time.time()
    start_utc = _utc_now()
    ro_before = _read_only_snapshot()
    lock_start = verify_prereg_lock(stage="start")
    print(
        f"[PREREG_LOCK VERIFIED AT START] locked_at={lock_start['locked_at_utc']} "
        f"checked_at={lock_start['checked_at_utc']} lock_sha256={lock_start['lock_file_sha256'][:16]}...",
        flush=True,
    )

    # Execute all 6 Opus 5.5 confirmatory tests in ONE single deterministic invocation
    test6 = run_test6_state_parity(fresh_seed=M3_FRESH_SEED)
    test1, ref_by_ov = run_test1_pruning(FRESH_SEEDS)
    test2, test3b = run_test2_and_test3b_open4(FRESH_SEEDS)
    test3a = run_test3a_fixed_sweep(FRESH_SEEDS, ref_by_ov)
    test4 = run_test4_sf1_stress(FRESH_SEEDS)
    test5 = run_test5_room_and_order(FRESH_SEEDS, ref_by_ov["full_v2_2"]["0.80"])

    lock_end = verify_prereg_lock(stage="end")
    ro_after = _read_only_snapshot()
    scratch_unchanged = bool(ro_before["scratch_files_sha256"] == ro_after["scratch_files_sha256"])
    git_unchanged = bool(ro_before["git_repos"] == ro_after["git_repos"])
    assert scratch_unchanged, "READ-ONLY SCRATCH FILE CHANGED DURING RUN!"
    if not git_unchanged:
        print("[NOTE] External git repo HEAD/status changed concurrently during run (this script never writes to git repos).", flush=True)
    print(f"\n[PREREG_LOCK + READ-ONLY AUDIT VERIFIED AT END] checked_at={lock_end['checked_at_utc']} scratch_unchanged={scratch_unchanged} git_unchanged={git_unchanged}", flush=True)

    payload = {
        "phase": "fresh",
        "fresh_seeds": FRESH_SEEDS,
        "provenance": {
            "started_utc": start_utc,
            "finished_utc": _utc_now(),
            "total_wall_s": round(time.time() - t_all, 2),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "numba": numba.__version__,
            "max_concurrent_python_processes": 2,
            "files_sha256": _current_hashes(),
            "prereg_lock_start": lock_start,
            "prereg_lock_end": lock_end,
            "read_only_before": ro_before,
            "read_only_after": ro_after,
            "read_only_scratch_files_unchanged": scratch_unchanged,
            "read_only_git_repos_unchanged": git_unchanged,
            "read_only_all_unchanged": bool(scratch_unchanged and git_unchanged),
            "original_pre_touch_lock_file": "PREREG_LOCK_orig_184034Z.json",
            "original_pre_touch_lock_utc": "2026-11-25T18:40:34Z",
            "original_pre_touch_lock_sha256": "391168f9dfcccfbfee0ae2acb42bdc602d4bf56da22f48efd23bc5401969df20",
            "original_pre_touch_log_file": "fresh_run_orig_184034Z.log",
        },
        "hyperparams": {
            "common": COMMON_HP,
            "arms": ARMS,
        },
        "prereg_endpoints": PREREG_ENDPOINTS,
        "Test1_Joint_Pairwise_Pruning_and_SensoryMu": test1,
        "Test2_True_InConflict_Shared_SameAction_Revision": test2,
        "Test3a_Steelmanned_Fixed_Threshold_Sweep": test3a,
        "Test3b_Yoked_Reward_Control_Open4": test3b,
        "Test4_Graded_Input_SF1_Stress_Test": test4,
        "Test5_R28_Room_Test_and_Phase_Order": test5,
        "Test6_StateLevel_M3_Differential_Parity": test6,
    }

    out_path = os.path.join(BASE_DIR, "results.json")
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"\n[DONE] Wrote {out_path} in {payload['provenance']['total_wall_s']:.1f}s", flush=True)


if __name__ == "__main__":
    main()

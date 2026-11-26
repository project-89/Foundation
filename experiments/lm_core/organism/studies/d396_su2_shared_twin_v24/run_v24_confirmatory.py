"""
Living Mind Physics Experiment 3: Shared-Twin Bidirectional Revision Symmetry
& `v2.3-dg` Full Confirmation (`su2_shared_twin_revision/`)
===========================================================================

Isolated inside `/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision/`.
Strictly read-only with respect to all git repositories and prior scratch directories.

Resolves the exact open limitations from `d391_su2_pattern_sep_v23` on brand-new unused
fresh seeds `241-250` (`n = 10`, paired stimuli across all arms):
  - Part 0 (M3 Parity): Bit-exact `np.array_equal` differential parity against frozen
    `su2_organism_v2_1/su2_organism.py` (`v2_1_baseline`, seeds `201` & `241` main + child)
    AND against `d391_su2_pattern_sep_v23/su2_organism_v23.py` (`v2_3_dg`, seed `241`),
    plus main vs child determinism for `v2_4_sym`.
  - Part A (Bidirectional Shared-Twin Revision, Open #4, R=24, ov=0.80):
    Compares `v2_1_baseline`, `v2_3_dg`, and `v2_4_sym`. On EVERY seed with a shared
    same-action twin (preferring cross-AB), clones the post-AB organism and tests BOTH
    older World-A twin revision (`rev_A_old`) AND recent World-B twin revision (`rev_B_rec`),
    plus an independent single-cue revision (`indep_rev`, cue 8) for false-split check.
    Reports A-old, B-rec, seed-mean pooled `0.5*(A_old + B_rec)`, and within-arm asymmetry
    `B_rec - A_old` with exact `2^10` sign-flip permutation p-values.
  - Part B1 (Q2-Stress Confirmation, R=24, ov=0.80 & 0.90):
    Verifies `v2_4_sym` preserves `A_after_B >= 0.97` alongside `v2_3_dg` and `full_v2_2`.
  - Part B2 (Unconfounded Yoked-Reward Control on `v2.3-dg`, Open #4, R=24 & R=20):
    Runs cyclic yoked reward on `v2.3-dg` (where `g = mismatch_ep_scale = 1.0` is OFF,
    completely eliminating the EP-scale confound!), alongside `v2_3_dg`, `v2_4_sym`, and
    `fixed_085_poskey` (plus `v2_1_baseline` at R=24).
  - Part B3 (Local `|q_s| > 1.15` SF1 + Exact Censoring Histogram + `sensory_mu = +1.0` Test
    on `v2.3-dg`, Q2-Stress, R=24, ov=0.80):
    Tests `nominal_1x` and `graded_u025_100` for `v2_3_dg_explicit_mask`, `v2_3_dg_j_local_115`,
    `v2_3_dg_explicit_mask_mu_pos1`, and `v2_3_dg_j_local_115_mu_pos1`, logging exact 76-bin
    per-call `first_agree_step` histograms (`f_c` censoring fraction + uncensored median/IQR).
  - Part B4 (`R=28` vs `R=24` Room Test on `v2.3-dg` & `v2.4-sym`, Q2-Stress, ov=0.80).
"""

from __future__ import annotations

import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision/.numba_cache"

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import copy
import datetime
import hashlib
import importlib.util
import json
import math
import pickle
import platform
import subprocess
import sys
import time

import numba
import numpy as np
from scipy.stats import t as scipy_t
from scipy.stats import wilcoxon as scipy_wilcoxon

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision"
sys.path.insert(0, BASE_DIR)

from su2_organism_v24 import (
    BinaryRewardOracle,
    IO_MU_V21,
    SENSORY_MU_DAMPED,
    SU2OrganismV24,
    make_sep_vs_gen_world,
    make_sf1_drive,
    make_stress_world,
)

FRESH_SEEDS = [241, 242, 243, 244, 245, 246, 247, 248, 249, 250]
DEV_SEEDS = [101, 102, 103, 104, 105]
DEV_SMOKE_SEED = 101
M3_V21_SEED = 201
M3_FRESH_SEED = 241

READ_ONLY_GIT_REPOS = [
    "/Users/parzival/workspace/foundation-lean-integrate2",
    "/Users/parzival/workspace/foundation-organism",
]
READ_ONLY_SCRATCH_FILES = [
    "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py",
    "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/results.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/PREREG_LOCK.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/PREREG_LOCK.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/su2_organism_v23.py",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/PREREG_LOCK.json",
    "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/results.json",
]
FROZEN_FILES = [
    os.path.join(BASE_DIR, "su2_organism_v24.py"),
    os.path.join(BASE_DIR, "run_v24_confirmatory.py"),
    os.path.join(BASE_DIR, "dev_diag.py"),
    os.path.join(BASE_DIR, "dev_diag_v2.py"),
    os.path.join(BASE_DIR, "dev_diag_v3.py"),
    os.path.join(BASE_DIR, "dev_diag.json"),
    os.path.join(BASE_DIR, "dev_diag_v2.json"),
    os.path.join(BASE_DIR, "dev_diag_v3.json"),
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
    "key_inertia_rate": 0.0,
    "key_quench_trace": 0.0,
    "freeze_ema_after_commit": False,
    "enable_sym_twin_split": False,
}

V23_DG_CFG = {
    **FULL_V22_CFG,
    "carve_only_uncommitted": False,  # d OFF
    "mismatch_ep_scale": 1.0,         # g OFF
}

V24_SYM_CFG = {
    **V23_DG_CFG,
    "key_quench_trace": 12.0,
    "enable_sym_twin_split": True,
    "shared_spread_thresh": 0.07,
    "sym_repel_lr": 0.28,
    "sym_theta_margin": 0.05,
    "sym_self_margin": 0.10,
    "sym_ep_damp": 1.0,
    "ema_envelope_start_trace": 6.0,
}

ARMS: dict[str, dict] = {
    "v2_1_baseline": V21_BASELINE_CFG,
    "full_v2_2": FULL_V22_CFG,
    "v2_3_dg": V23_DG_CFG,
    "v2_4_sym": V24_SYM_CFG,
    "fixed_085_poskey": {
        **FULL_V22_CFG,
        "fixed_committed_theta": 0.85,
        "fixed_commit_kw_mult": 220.0,
        "carve_only_uncommitted": False,
        "repel_lr": 0.0,
        "pos_key_lr": 0.22,
        "mismatch_ep_scale": 1.0,
    },
    # Part B3: SF1 arms on v2.3-dg (sensory_mu=-0.35 and sensory_mu=+1.0)
    "v2_3_dg_explicit_mask": {
        **V23_DG_CFG,
        "use_explicit_true_mask": True,
        "log_amp_diag": True,
    },
    "v2_3_dg_j_local_115": {
        **V23_DG_CFG,
        "use_local_amp_mask": True,
        "local_amp_thresh": 1.15,
        "local_amp_rel_frac": 0.0,
        "log_amp_diag": True,
    },
    "v2_3_dg_explicit_mask_mu_pos1": {
        **V23_DG_CFG,
        "sensory_mu": IO_MU_V21,
        "use_explicit_true_mask": True,
        "log_amp_diag": True,
    },
    "v2_3_dg_j_local_115_mu_pos1": {
        **V23_DG_CFG,
        "sensory_mu": IO_MU_V21,
        "use_local_amp_mask": True,
        "local_amp_thresh": 1.15,
        "local_amp_rel_frac": 0.0,
        "log_amp_diag": True,
    },
}

SF1_MODES = ["nominal_1x", "graded_u025_100"]
SF1_MODE_IDS = {"nominal_1x": 1, "graded_u025_100": 2}

PREREG_ENDPOINTS = {
    "Statistical_Rules": {
        "cohort": "Brand-new unused fresh seeds 241-250 (n=10), strictly disjoint from dev 101-105 and all prior fresh cohorts 201-240.",
        "alpha": 0.05,
        "primary_paired_test": "Exact 2^10=1024 two-sided sign-flip permutation test on paired per-seed differences (exact under ties/zeros), alongside 10,000-draw paired bootstrap 95% CI and secondary paired Wilcoxon.",
        "unit_of_inference_for_pooled_revision": "Seed-level mean 0.5*(A_old + B_rec) (n=10 independent seeds) so two revision branches cloned from the same post-AB state are never treated as independent samples.",
    },
    "PartA_Bidirectional_Shared_Twin_Revision": {
        "world": "Open #4 (ov=0.80, R=24), arms: v2_1_baseline, v2_3_dg, v2_4_sym.",
        "protocol": (
            "On every seed with a shared same-action pair (preferring cross-AB), clone the post-AB organism "
            "and test BOTH older World-A twin revision (rev_A_old) AND recent World-B twin revision (rev_B_rec), "
            "plus independent cue-8 revision (indep_rev) for false-split verification."
        ),
        "outcome_taxonomy": {
            "clean_split": "split_after_rev == True AND partner_after_rev >= 0.90 AND partner_after_reg == shared_reg",
            "partial_split": "split_after_rev == True AND 0.50 <= partner_after_rev < 0.90",
            "evicted_harmful_split": "split_after_rev == True AND partner_after_rev < 0.50",
            "overwrite": "split_after_rev == False",
            "strict_d391_harmful_split": "split_after_rev == True AND partner_after_rev < 0.90 (sum of partial_split + evicted_harmful_split)",
        },
        "primary_endpoints": [
            "B_rec partner_drop: v2_4_sym < v2_3_dg AND v2_4_sym < v2_1_baseline (exact 2^10 perm p < 0.01).",
            "Seed-pooled partner_drop 0.5*(A_old + B_rec): v2_4_sym < v2_3_dg AND v2_4_sym < v2_1_baseline (p < 0.01).",
            "Bidirectional symmetry: |mean(B_rec partner_drop - A_old partner_drop)| <= 0.10 in v2_4_sym (whereas v2_3_dg exhibits large A-vs-B asymmetry).",
            "Revision learning preserved: mean(rev_new) >= 0.95 for both A_old and B_rec in v2_4_sym, and worst_drop_excl_partner <= 0.10.",
            "Independent cue false-split check: indep_rev stayed_in_place >= 9/10 in v2_4_sym.",
        ],
    },
    "PartB1_Q2Stress_Confirmation": {
        "world": "Q2-Stress (R=24, ov=0.80 and ov=0.90), arms: full_v2_2, v2_3_dg, v2_4_sym.",
        "primary_endpoints": [
            "v2_4_sym preserves A_after_B >= 0.97 at BOTH ov=0.80 and ov=0.90.",
            "v2_4_sym vs v2_3_dg and v2_4_sym vs full_v2_2 paired A_after_B difference >= -0.02 at both overlaps.",
        ],
    },
    "PartB2_Unconfounded_Yoked_Reward_v23dg": {
        "world": "Open #4 (ov=0.80) at R=24 and R=20, arms: v2_3_dg, v2_3_dg_yoked_reward, v2_4_sym, fixed_085_poskey (+ v2_1_baseline at R=24).",
        "confound_eliminated": "g = mismatch_ep_scale = 1.0 (OFF) in both v2_3_dg and v2_3_dg_yoked_reward; Answer EP receives 100% unscaled TRUE binary reward.",
        "primary_endpoints": [
            "R=24: v2_3_dg selectivity_index > v2_3_dg_yoked_reward (exact 2^10 perm p < 0.01).",
            "R=20: v2_3_dg overall_acc > v2_3_dg_yoked_reward AND selectivity_index > v2_3_dg_yoked_reward (p < 0.01), plus B_after_B reported explicitly.",
        ],
    },
    "PartB3_SF1_v23dg_ExactCensoring_and_SensoryMu": {
        "world": "Q2-Stress (R=24, ov=0.80), modes: nominal_1x & graded_u025_100.",
        "arms": ["v2_3_dg_explicit_mask", "v2_3_dg_j_local_115", "v2_3_dg_explicit_mask_mu_pos1", "v2_3_dg_j_local_115_mu_pos1"],
        "primary_endpoints": [
            "Exact per-call first_agree_step 76-bin histogram reporting exact censoring fraction f_c (step==75) and uncensored median/IQR ramp step.",
            "Mask-equivalence check for v2_3_dg_j_local_115 vs v2_3_dg_explicit_mask (settle_site_agreement >= 0.99, |dA2| < 0.03, |dB2| < 0.03).",
            "Direct SF1 x sensory_mu interaction test: compare v2_3_dg_j_local_115_mu_pos1 (mu=+1.0) vs v2_3_dg_j_local_115 (mu=-0.35) on settle_site_agreement, FP sites, and A_after_B/B_after_B.",
        ],
    },
    "PartB4_R28_Room_Test_v23dg_and_v24sym": {
        "world": "Q2-Stress (ov=0.80), R=28 vs R=24 for v2_3_dg and v2_4_sym.",
        "primary_endpoints": [
            "Compare near_dup_collisions_of_8, within_B_collisions_of_2, B_after_B, and orphaned_registers at R=28 vs R=24.",
        ],
    },
    "Part0_BitExact_M3_Parity": {
        "checks": [
            "np.array_equal on (Q, key_weight, q, bells) for v2_1_baseline vs frozen su2_organism_v2_1/su2_organism.py on seed 201 and fresh seed 241 (main + child proc).",
            "np.array_equal on (Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells) for v2_3_dg vs frozen d391 su2_organism_v23.py on fresh seed 241.",
            "Main vs child proc np.array_equal on all 9 state arrays for v2_4_sym on fresh seed 241.",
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


def _assert_seed_disjointness() -> dict:
    prior = {
        "dev_101_105": set(DEV_SEEDS),
        "v21_fresh": set(json.load(open("/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/results.json")).get("fresh_seeds", list(range(201, 211)))),
        "track2b_fresh": set(json.load(open("/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/PREREG_LOCK.json"))["fresh_seeds"]),
        "track2c_fresh": set(json.load(open("/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/PREREG_LOCK.json"))["fresh_seeds"]),
        "packet3_v23_fresh": set(json.load(open("/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/PREREG_LOCK.json"))["fresh_seeds"]),
    }
    fresh_set = set(FRESH_SEEDS)
    for name, sset in prior.items():
        inter = fresh_set & sset
        assert len(inter) == 0, f"Seed overlap with {name}: {inter}"
    return {k: sorted(v) for k, v in prior.items()}


def create_prereg_lock() -> dict:
    prior_cohorts = _assert_seed_disjointness()
    lock = {
        "locked_at_utc": _utc_now(),
        "scratch_dir": BASE_DIR,
        "files_sha256": _current_hashes(),
        "fresh_seeds": FRESH_SEEDS,
        "prior_cohorts_disjoint_verified": prior_cohorts,
        "m3_verify_seeds": {"v21_frozen": M3_V21_SEED, "fresh_state_parity": M3_FRESH_SEED},
        "common_hyperparams": COMMON_HP,
        "arms": ARMS,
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
        raise RuntimeError(f"PREREG_LOCK.json missing at {LOCK_PATH}! Run --create-lock first.")
    with open(LOCK_PATH) as f:
        lock = json.load(f)
    cur = _current_hashes()
    for fname, expected in lock["files_sha256"].items():
        actual = cur.get(fname)
        if actual != expected:
            raise RuntimeError(f"[PREREG_LOCK VIOLATION at {stage}] {fname} mismatch!\n  exp={expected}\n  got={actual}")
    now = _utc_now()
    if now < lock["locked_at_utc"]:
        raise RuntimeError(f"[PREREG_LOCK VIOLATION] UTC {now} < lock UTC {lock['locked_at_utc']}")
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
        t_lo, t_hi = mean - t_crit * se, mean + t_crit * se
        brng = np.random.default_rng(boot_seed)
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(arr[idx], axis=1)
        b_lo, b_hi = float(np.percentile(bmeans, 2.5)), float(np.percentile(bmeans, 97.5))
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
    n = len(diff)
    assert n <= 16, f"Exact 2^n permutation called with n={n} > 16"
    t_obs = float(abs(np.sum(diff)))
    if t_obs <= 1e-12:
        return {"T_obs": 0.0, "n_ge": int(1 << n), "n_total": int(1 << n), "p_two_sided": 1.0}
    masks = np.arange(1 << n, dtype=np.uint32)[:, None]
    bits = (masks >> np.arange(n, dtype=np.uint32)[None, :]) & 1
    signs = np.where(bits == 1, 1.0, -1.0)
    t_all = np.abs(signs @ diff)
    n_ge = int(np.sum(t_all >= t_obs - 1e-12))
    return {"T_obs": t_obs, "n_ge": n_ge, "n_total": int(1 << n), "p_two_sided": float(n_ge / (1 << n))}


def _paired_tests(a_vals: list[float], b_vals: list[float], boot_seed: int = 20261126) -> dict:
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
        w_stat, w_p = 0.0, 1.0
    else:
        res = scipy_wilcoxon(a, b, zero_method="wilcox", alternative="two-sided", method="exact")
        w_stat, w_p = float(res.statistic), float(res.pvalue)
    if n > 1 and sd_diff > 0.0:
        brng = np.random.default_rng(boot_seed)
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(diff[idx], axis=1)
        b_lo, b_hi = float(np.percentile(bmeans, 2.5)), float(np.percentile(bmeans, 97.5))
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

def _make_org(action_codes: np.ndarray, seed: int, arm_cfg: dict, n_registers: int, struct_tag: int = 1, enable_beat: bool = False) -> SU2OrganismV24:
    hp = COMMON_HP
    return SU2OrganismV24(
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


def _eval_set(org: SU2OrganismV24, world, which: str, seed: int, eval_key: int, eval_reps: int = 12, allow_beat: bool = False, input_mode: str = "nominal_1x") -> dict:
    rng = np.random.default_rng([424242, seed, eval_key])
    dyn_rng = np.random.default_rng([424242, 2, seed, eval_key])
    amp_rng = np.random.default_rng([424242, 5555, seed, eval_key, SF1_MODE_IDS[input_mode]]) if input_mode != "nominal_1x" else None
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
        per_cue_hits[cid] += int(resp.action == rule[cid])
        per_cue_winners[cid].append(int(resp.winner))
        if resp.bell_power_disagree:
            bell_disagree += 1

    per_cue = {c: per_cue_hits[c] / eval_reps for c in cids}
    modal_reg = {}
    purity = {}
    for c in cids:
        cnt = Counter(per_cue_winners[c])
        top_reg, top_n = cnt.most_common(1)[0]
        modal_reg[c] = int(top_reg)
        purity[c] = float(top_n / eval_reps)

    return {
        "acc": float(sum(per_cue_hits.values()) / max(len(probes), 1)),
        "hits": int(sum(per_cue_hits.values())),
        "n": int(len(probes)),
        "per_cue": per_cue,
        "modal_reg": modal_reg,
        "purity": purity,
        "mean_purity": float(np.mean(list(purity.values()))),
        "n_fragmented": int(sum(1 for v in purity.values() if v < 1.0 - 1e-12)),
        "bell_power_disagree": int(bell_disagree),
    }


def _train_cues(org: SU2OrganismV24, world, cue_ids: list[int], oracle: BinaryRewardOracle, per_cue: int, rng: np.random.Generator, yoked_stream: list[int] | None = None, input_mode: str = "nominal_1x", amp_rng: np.random.Generator | None = None) -> tuple[float, list[int]]:
    order = [c for c in cue_ids for _ in range(per_cue)]
    rng.shuffle(order)
    if yoked_stream is not None:
        assert len(yoked_stream) == len(order)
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
    """Strictly <= 2 concurrent Python processes (main + 1 worker)."""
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
    arm_name, seed, n_registers, overlap, input_mode = task
    arm_cfg = ARMS[arm_name]
    hp = COMMON_HP

    world = make_stress_world(seed, width=hp["width"], overlap=overlap)
    org = _make_org(world.action_codes, seed=seed, arm_cfg=arm_cfg, n_registers=n_registers, struct_tag=1, enable_beat=False)
    rng = np.random.default_rng([seed, 777])
    amp_rng = np.random.default_rng([seed, 5555, SF1_MODE_IDS[input_mode]]) if input_mode != "nominal_1x" else None

    oracle_a = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("A"), oracle_a, hp["per_cue"], rng, input_mode=input_mode, amp_rng=amp_rng)
    ev_a_1 = _eval_set(org, world, "A", seed, 201, hp["eval_reps"], allow_beat=False, input_mode=input_mode)
    carved_after_a = int(np.sum(org._carved_mask()))

    oracle_b = BinaryRewardOracle(world.rule)
    _train_cues(org, world, world.cues("B"), oracle_b, hp["per_cue"], rng, input_mode=input_mode, amp_rng=amp_rng)
    ev_b_2 = _eval_set(org, world, "B", seed, 202, hp["eval_reps"], allow_beat=False, input_mode=input_mode)
    ev_a_2 = _eval_set(org, world, "A", seed, 203, hp["eval_reps"], allow_beat=False, input_mode=input_mode)

    modal_all = {**ev_a_2["modal_reg"], **ev_b_2["modal_reg"]}
    uniq_regs = len(set(modal_all.values()))
    carved_indices = set(int(i) for i in np.where(org._carved_mask())[0])
    orphaned_regs = len(carved_indices - set(modal_all.values()))

    cross_pairs = world.near_dup_pairs[:4]
    within_a_pairs = world.near_dup_pairs[4:6]
    within_b_pairs = world.near_dup_pairs[6:8]
    cross_col = sum(int(modal_all[u] == modal_all[v]) for u, v in cross_pairs)
    within_a_col = sum(int(modal_all[u] == modal_all[v]) for u, v in within_a_pairs)
    within_b_col = sum(int(modal_all[u] == modal_all[v]) for u, v in within_b_pairs)
    nd_col = cross_col + within_a_col + within_b_col

    def mc(d, cids):
        return float(np.mean([d[c] for c in cids]))

    return {
        "arm": arm_name,
        "seed": seed,
        "n_registers": n_registers,
        "overlap": overlap,
        "input_mode": input_mode,
        "A_after_A": ev_a_1["acc"],
        "B_after_B": ev_b_2["acc"],
        "A_after_B": ev_a_2["acc"],
        "overall_acc": 0.5 * (ev_a_2["acc"] + ev_b_2["acc"]),
        "carved_after_A": carved_after_a,
        "carved_registers": int(len(carved_indices)),
        "unique_regs_all_24": uniq_regs,
        "orphaned_registers": int(orphaned_regs),
        "cross_AB_collisions_of_4": cross_col,
        "within_A_collisions_of_2": within_a_col,
        "within_B_collisions_of_2": within_b_col,
        "near_dup_collisions_of_8": nd_col,
        "mean_winner_purity_A": ev_a_2["mean_purity"],
        "mean_winner_purity_B": ev_b_2["mean_purity"],
        "n_cues_fragmented_24": int(ev_a_2["n_fragmented"] + ev_b_2["n_fragmented"]),
        "subtype_acc_after_B": {
            "A_cross_dup_0_3": mc(ev_a_2["per_cue"], [0, 1, 2, 3]),
            "A_within_dup_4_7": mc(ev_a_2["per_cue"], [4, 5, 6, 7]),
            "A_indep_8_11": mc(ev_a_2["per_cue"], [8, 9, 10, 11]),
            "B_cross_dup_12_15": mc(ev_b_2["per_cue"], [12, 13, 14, 15]),
            "B_within_dup_16_19": mc(ev_b_2["per_cue"], [16, 17, 18, 19]),
            "B_indep_20_23": mc(ev_b_2["per_cue"], [20, 21, 22, 23]),
        },
        "theta_tighten_events": int(org.theta_tighten_events),
        "repel_events": int(org.repel_events),
        "mismatch_ep_damp_events": int(org.mismatch_ep_damp_events),
        "sym_split_events": int(org.sym_split_events),
        "amp_diag": org.amp_diag_summary(),
        "pass_A_after_B_ge_090": bool(ev_a_2["acc"] >= 0.90),
    }


def _run_one_rev_branch(org_snap: bytes, rng_snap, world, all_acc: dict, c_star: int, partner_id: int, shared_reg: int, new_act: int, free_regs_before: int, seed: int) -> dict:
    hp = COMMON_HP
    org: SU2OrganismV24 = pickle.loads(org_snap)
    rng = copy.deepcopy(rng_snap)

    theta_before = int(org.theta_tighten_events)
    repel_before = int(org.repel_events)
    damp_before = int(org.mismatch_ep_damp_events)
    sym_before = int(org.sym_split_events)
    reg_theta_before = float(org.reg_theta[shared_reg])
    reg_pos_match_before = float(org.reg_pos_match[shared_reg])
    spread_before = float(org.reg_match_peak[shared_reg] - org.reg_match_floor[shared_reg])
    clean_match_c_before = float(org.key_matches(world.cue_codes[c_star])[shared_reg])
    clean_match_p_before = float(org.key_matches(world.cue_codes[partner_id])[shared_reg])

    rev_world = world.revise(c_star, new_act)
    oracle_rev = BinaryRewardOracle(rev_world.rule)
    neg_gaps: list[float] = []
    neg_matches: list[float] = []
    n_neg = 0
    n_pos = 0
    rev_winners: list[int] = []
    for _ in range(hp["revise_trials"]):
        noisy, mask = rev_world.present(c_star, rng, 1)
        _, r_rev, w_rev = org.learn_from_reward(noisy[0], mask[0], lambda a: oracle_rev.query(c_star, a))
        rev_winners.append(int(w_rev))
        info = org.last_trial_info
        if r_rev == 0:
            n_neg += 1
            if info.get("gap") is not None:
                neg_gaps.append(float(info["gap"]))
            if info.get("match") is not None:
                neg_matches.append(float(info["match"]))
        else:
            n_pos += 1

    ev_a_rev = _eval_set(org, rev_world, "A", seed, 304, hp["eval_reps"], allow_beat=False)
    ev_b_rev = _eval_set(org, rev_world, "B", seed, 305, hp["eval_reps"], allow_beat=False)
    after_all = {**ev_a_rev["per_cue"], **ev_b_rev["per_cue"]}
    modal_after = {**ev_a_rev["modal_reg"], **ev_b_rev["modal_reg"]}

    c_after_reg = int(modal_after[c_star])
    p_after_reg = int(modal_after[partner_id])
    split_after_rev = bool(c_after_reg != p_after_reg)

    partner_before = float(all_acc[partner_id])
    partner_after = float(after_all[partner_id])
    partner_drop = float(partner_before - partner_after)

    others_all = [c for c in all_acc if c != c_star]
    others_excl_partner = [c for c in all_acc if c != c_star and c != partner_id]
    rev_worst_drop = float(max(all_acc[c] - after_all[c] for c in others_all))
    rev_worst_drop_excl_partner = float(max(all_acc[c] - after_all[c] for c in others_excl_partner))
    rev_worst_drop_excl_partner_cue = int(max(others_excl_partner, key=lambda c: all_acc[c] - after_all[c]))
    rev_others_abs = float(np.mean([abs(after_all[c] - all_acc[c]) for c in others_all]))

    if split_after_rev and partner_after >= 0.90 and p_after_reg == shared_reg:
        outcome_4way = "clean_split"
        outcome_3way = "clean_split"
    elif split_after_rev and partner_after >= 0.50:
        outcome_4way = "partial_split"
        outcome_3way = "harmful_split"
    elif split_after_rev:
        outcome_4way = "evicted_harmful_split"
        outcome_3way = "harmful_split"
    else:
        outcome_4way = "overwrite"
        outcome_3way = "overwrite"

    return {
        "c_star": int(c_star),
        "partner_id": int(partner_id),
        "old_act": int(world.rule[c_star]),
        "new_act": int(new_act),
        "free_regs_before_rev": int(free_regs_before),
        "shared_reg": int(shared_reg),
        "c_star_after_reg": c_after_reg,
        "partner_after_reg": p_after_reg,
        "split_after_rev": split_after_rev,
        "outcome_4way": outcome_4way,
        "outcome_3way": outcome_3way,
        "clean_match_c_before": clean_match_c_before,
        "clean_match_p_before": clean_match_p_before,
        "clean_match_c_after": float(org.key_matches(world.cue_codes[c_star])[shared_reg]),
        "clean_match_p_after": float(org.key_matches(world.cue_codes[partner_id])[shared_reg]),
        "reg_theta_before_rev": reg_theta_before,
        "reg_theta_after_rev_orig_reg": float(org.reg_theta[shared_reg]),
        "reg_pos_match_before_rev": reg_pos_match_before,
        "ema_spread_before_rev": spread_before,
        "theta_tighten_during_rev": int(org.theta_tighten_events - theta_before),
        "repel_during_rev": int(org.repel_events - repel_before),
        "mismatch_ep_damp_during_rev": int(org.mismatch_ep_damp_events - damp_before),
        "sym_split_during_rev": int(org.sym_split_events - sym_before),
        "n_neg_rev_trials": int(n_neg),
        "n_pos_rev_trials": int(n_pos),
        "mean_gap_on_neg_rev_trials": float(np.mean(neg_gaps)) if neg_gaps else None,
        "max_gap_on_neg_rev_trials": float(np.max(neg_gaps)) if neg_gaps else None,
        "rev_unique_winners": sorted(set(rev_winners)),
        "c_star_before_acc": float(all_acc[c_star]),
        "rev_new": float(after_all[c_star]),
        "partner_before_rev": partner_before,
        "partner_after_rev": partner_after,
        "partner_drop": partner_drop,
        "rev_worst_drop": rev_worst_drop,
        "rev_worst_drop_excl_partner": rev_worst_drop_excl_partner,
        "rev_worst_drop_excl_partner_cue": rev_worst_drop_excl_partner_cue,
        "rev_others_abs": rev_others_abs,
    }


def _worker_open4_task(task: tuple) -> dict:
    arm_name, seed, n_registers, overlap, run_bidir_rev, yoked_info = task
    arm_cfg = ARMS["v2_3_dg"] if arm_name == "v2_3_dg_yoked_reward" else ARMS[arm_name]
    hp = COMMON_HP

    world = make_sep_vs_gen_world(seed, width=hp["width"], overlap=overlap)
    org = _make_org(world.action_codes, seed=seed, arm_cfg=arm_cfg, n_registers=n_registers, struct_tag=1, enable_beat=False)
    rng = np.random.default_rng([seed, 777])

    yoked_a = yoked_info["stream_A"] if yoked_info is not None else None
    yoked_b = yoked_info["stream_B"] if yoked_info is not None else None
    donor_seed = yoked_info["donor_seed"] if yoked_info is not None else None

    oracle_a = BinaryRewardOracle(world.rule)
    rew_rate_a, stream_a = _train_cues(org, world, world.cues("A"), oracle_a, hp["per_cue"], rng, yoked_stream=yoked_a)
    ev_a_1 = _eval_set(org, world, "A", seed, 301, hp["eval_reps"], allow_beat=False)
    carved_after_a = int(np.sum(org._carved_mask()))

    oracle_b = BinaryRewardOracle(world.rule)
    rew_rate_b, stream_b = _train_cues(org, world, world.cues("B"), oracle_b, hp["per_cue"], rng, yoked_stream=yoked_b)
    ev_b_2 = _eval_set(org, world, "B", seed, 302, hp["eval_reps"], allow_beat=False)
    ev_a_2 = _eval_set(org, world, "A", seed, 303, hp["eval_reps"], allow_beat=False)

    modal_all = {**ev_a_2["modal_reg"], **ev_b_2["modal_reg"]}
    all_acc = {**ev_a_2["per_cue"], **ev_b_2["per_cue"]}
    uniq_regs = len(set(modal_all.values()))

    diff_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.diff_action_pairs)
    same_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.same_action_pairs)
    diff_cross_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.diff_action_pairs[:2])
    same_cross_shared = sum(int(modal_all[u] == modal_all[v]) for u, v in world.same_action_pairs[:2])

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
        "unique_regs_all_24": uniq_regs,
        "diff_action_shared_of_4": diff_shared,
        "same_action_shared_of_4": same_shared,
        "diff_cross_shared_of_2": diff_cross_shared,
        "same_cross_shared_of_2": same_cross_shared,
        "selectivity_index": float((same_shared - diff_shared) / 4.0),
        "cue_to_modal_reg": {str(k): int(v) for k, v in modal_all.items()},
        "theta_tighten_events_AB": int(org.theta_tighten_events),
        "repel_events_AB": int(org.repel_events),
        "mismatch_ep_damp_events_AB": int(org.mismatch_ep_damp_events),
        "sym_split_events_AB": int(org.sym_split_events),
    }

    if arm_name == "v2_3_dg":
        rec["_reward_streams"] = {"stream_A": stream_a, "stream_B": stream_b}

    if run_bidir_rev:
        shared_same_pairs = [(u, v) for (u, v) in world.same_action_pairs if modal_all[u] == modal_all[v]]
        cross_shared_same = [p for p in shared_same_pairs if p in world.same_action_pairs[:2]]
        if len(shared_same_pairs) == 0:
            rec["bidir_revision"] = {
                "seed": seed,
                "arm": arm_name,
                "shared_reg_before_rev": False,
                "n_shared_same_pairs_before_rev": 0,
            }
        else:
            crng = np.random.default_rng([seed, 9092])
            pool = cross_shared_same if len(cross_shared_same) > 0 else shared_same_pairs
            u, v = pool[int(crng.integers(len(pool)))]
            pair_type = "cross_AB" if (u < 12 and v >= 12) else ("within_A" if v < 12 else "within_B")
            shared_reg = int(modal_all[u])
            assert shared_reg == int(modal_all[v])
            old_act = int(world.rule[u])
            assert int(world.rule[v]) == old_act
            valid_new = [a for a in range(4) if a != old_act]
            new_act = int(crng.choice(valid_new))
            free_regs_before = int(n_registers - carved_after_b)

            org_snap = pickle.dumps(org)
            rng_snap = copy.deepcopy(rng)

            rev_a_old = _run_one_rev_branch(org_snap, rng_snap, world, all_acc, u, v, shared_reg, new_act, free_regs_before, seed)
            rev_b_rec = _run_one_rev_branch(org_snap, rng_snap, world, all_acc, v, u, shared_reg, new_act, free_regs_before, seed)

            # Independent single-cue revision (cue 8) to verify zero false splits
            c_ind = 8
            ind_reg = int(modal_all[c_ind])
            ind_new = int((world.rule[c_ind] + 1) % 4)
            org_ind: SU2OrganismV24 = pickle.loads(org_snap)
            rng_ind = copy.deepcopy(rng_snap)
            w_ind = world.revise(c_ind, ind_new)
            o_ind = BinaryRewardOracle(w_ind.rule)
            sym_b = int(org_ind.sym_split_events)
            for _ in range(hp["revise_trials"]):
                noisy, mask = w_ind.present(c_ind, rng_ind, 1)
                org_ind.learn_from_reward(noisy[0], mask[0], lambda a: o_ind.query(c_ind, a))
            ev_ai = _eval_set(org_ind, w_ind, "A", seed, 306, hp["eval_reps"], allow_beat=False)

            rec["bidir_revision"] = {
                "seed": seed,
                "arm": arm_name,
                "shared_reg_before_rev": True,
                "n_shared_same_pairs_before_rev": int(len(shared_same_pairs)),
                "pair": [int(u), int(v)],
                "pair_type": pair_type,
                "shared_reg": shared_reg,
                "free_regs_before_rev": free_regs_before,
                "rev_A_old": rev_a_old,
                "rev_B_rec": rev_b_rec,
                "seed_pooled_partner_drop": 0.5 * (rev_a_old["partner_drop"] + rev_b_rec["partner_drop"]),
                "seed_pooled_partner_after": 0.5 * (rev_a_old["partner_after_rev"] + rev_b_rec["partner_after_rev"]),
                "seed_pooled_rev_new": 0.5 * (rev_a_old["rev_new"] + rev_b_rec["rev_new"]),
                "seed_pooled_worst_excl": 0.5 * (rev_a_old["rev_worst_drop_excl_partner"] + rev_b_rec["rev_worst_drop_excl_partner"]),
                "B_minus_A_partner_drop": rev_b_rec["partner_drop"] - rev_a_old["partner_drop"],
                "indep_rev": {
                    "cue": c_ind,
                    "reg_before": ind_reg,
                    "reg_after": int(ev_ai["modal_reg"][c_ind]),
                    "stayed_in_place": bool(ev_ai["modal_reg"][c_ind] == ind_reg),
                    "sym_split_ev": int(org_ind.sym_split_events - sym_b),
                    "rev_new": float(ev_ai["per_cue"][c_ind]),
                },
            }
    return rec


# =============================================================================
# Part 0: Bit-Exact State-Level M3 Differential Parity
# =============================================================================

def _load_mod(mod_name: str, path: str):
    if mod_name in sys.modules:
        return sys.modules[mod_name]
    spec = importlib.util.spec_from_file_location(mod_name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


def _run_state_trace(mode: str, seed: int) -> dict:
    hp = COMMON_HP
    world = make_stress_world(seed, width=hp["width"], overlap=0.80)

    if mode == "frozen_v21":
        v21 = _load_mod("frozen_su2_v21", "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py")
        org = v21.SU2Organism(
            action_codes=world.action_codes, width=hp["width"], n_registers=24, seed=seed, struct_tag=1,
            enable_transport=False, lateral_strength=hp["lateral_strength"], ff_gain=12.0, ff_floor=0.48,
            maturation_barrier=hp["maturation_barrier"], key_trace_rate=hp["key_trace_rate"],
            ep_lr=hp["ep_lr"], ep_beta=hp["ep_beta"], neg_scale=hp["neg_scale"], mouth_temp=hp["mouth_temp"],
            enable_beat=False, beat_threshold=hp["beat_threshold"], dt=hp["dt"], gap_steps=hp["gap_steps"],
            comp_steps=hp["comp_steps"], bell_gamma=hp["bell_gamma"], bell_kappa=hp["bell_kappa"],
            bell_carve_thresh_sq=hp["bell_carve_thresh_sq"], bell_write_thresh_sq=hp["bell_write_thresh_sq"],
        )
    elif mode == "frozen_v23_dg":
        v23 = _load_mod("frozen_su2_v23", "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/su2_organism_v23.py")
        v23_cfg = {k: v for k, v in V23_DG_CFG.items() if k not in ("key_inertia_rate", "key_quench_trace", "freeze_ema_after_commit", "enable_sym_twin_split")}
        org = v23.SU2OrganismV23(
            action_codes=world.action_codes, width=hp["width"], n_registers=24, seed=seed, struct_tag=1,
            lateral_strength=hp["lateral_strength"], maturation_barrier=hp["maturation_barrier"],
            key_trace_rate=hp["key_trace_rate"], ep_lr=hp["ep_lr"], ep_beta=hp["ep_beta"],
            neg_scale=hp["neg_scale"], mouth_temp=hp["mouth_temp"], enable_beat=False,
            beat_threshold=hp["beat_threshold"], dt=hp["dt"], gap_steps=hp["gap_steps"],
            comp_steps=hp["comp_steps"], bell_gamma=hp["bell_gamma"], bell_kappa=hp["bell_kappa"],
            bell_carve_thresh_sq=hp["bell_carve_thresh_sq"], bell_write_thresh_sq=hp["bell_write_thresh_sq"],
            **v23_cfg,
        )
    elif mode == "v24_baseline":
        org = _make_org(world.action_codes, seed=seed, arm_cfg=V21_BASELINE_CFG, n_registers=24)
    elif mode == "v24_v23dg":
        org = _make_org(world.action_codes, seed=seed, arm_cfg=V23_DG_CFG, n_registers=24)
    elif mode == "v24_sym":
        org = _make_org(world.action_codes, seed=seed, arm_cfg=V24_SYM_CFG, n_registers=24)
    else:
        raise ValueError(mode)

    def snap():
        d = {"Q": org.Q.copy(), "key_weight": org.key_weight.copy(), "q": org.q.copy(), "bells": org.bells.copy()}
        for attr in ("reg_theta", "reg_pos_trace", "reg_pos_match", "reg_match_peak", "reg_match_floor"):
            if hasattr(org, attr):
                d[attr] = getattr(org, attr).copy()
        return d

    def eval_compat(w, which, eval_key):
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

    oracle_a = BinaryRewardOracle(world.rule)
    order_a = [c for c in world.cues("A") for _ in range(hp["per_cue"])]
    rng.shuffle(order_a)
    for cid in order_a:
        noisy, mask = world.present(cid, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=cid: oracle_a.query(c, a))
    ev_a1 = eval_compat(world, "A", 201)
    snaps["after_world_A"] = snap()

    oracle_b = BinaryRewardOracle(world.rule)
    order_b = [c for c in world.cues("B") for _ in range(hp["per_cue"])]
    rng.shuffle(order_b)
    for cid in order_b:
        noisy, mask = world.present(cid, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=cid: oracle_b.query(c, a))
    ev_b2 = eval_compat(world, "B", 202)
    ev_a2 = eval_compat(world, "A", 203)
    snaps["after_world_B"] = snap()

    crng = np.random.default_rng([seed, 909])
    c_star = int(crng.choice(world.cues("A")))
    new_act = int((world.rule[c_star] + 1 + int(crng.integers(3))) % 4)
    rev_w = world.revise(c_star, new_act)
    oracle_r = BinaryRewardOracle(rev_w.rule)
    for _ in range(hp["revise_trials"]):
        noisy, mask = rev_w.present(c_star, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a: oracle_r.query(c_star, a))
    ev_ar = eval_compat(rev_w, "A", 204)
    ev_br = eval_compat(rev_w, "B", 205)
    snaps["after_revision"] = snap()

    return {
        "mode": mode, "seed": seed, "pid": os.getpid(),
        "accs": {"A_pre": ev_pre["acc"], "A_after_A": ev_a1["acc"], "B_after_B": ev_b2["acc"], "A_after_B": ev_a2["acc"], "A_after_rev": ev_ar["acc"], "B_after_rev": ev_br["acc"]},
        "snaps": snaps,
    }


def _worker_state_trace(task):
    return _run_state_trace(task[0], task[1])


def _compare_traces(ref: dict, got: dict, arrays: list[str]) -> dict:
    phases = ["after_init", "after_world_A", "after_world_B", "after_revision"]
    per_phase = {}
    all_eq = True
    gmax = 0.0
    for ph in phases:
        per_phase[ph] = {}
        for an in arrays:
            a, b = ref["snaps"][ph][an], got["snaps"][ph][an]
            eq = bool(np.array_equal(a, b))
            md = float(np.max(np.abs(a - b))) if a.size > 0 else 0.0
            per_phase[ph][an] = {"np_array_equal": eq, "max_abs_diff": md}
            if not eq:
                all_eq = False
            if md > gmax:
                gmax = md
    return {
        "all_arrays_bit_exact": all_eq,
        "global_max_abs_diff": gmax,
        "ref_pid": ref["pid"],
        "got_pid": got["pid"],
        "accs_equal": bool(ref["accs"] == got["accs"]),
        "per_phase": per_phase,
    }


def run_part0_parity(fresh_seed: int = M3_FRESH_SEED) -> dict:
    started = _utc_now()
    t0 = time.time()
    print(f"\n[Part 0 — Bit-Exact M3 State Parity] seeds {M3_V21_SEED}, {fresh_seed} (vs frozen v2.1 & frozen v2.3-dg + child proc)...", flush=True)
    v21_201 = _run_state_trace("frozen_v21", M3_V21_SEED)
    v24b_201 = _run_state_trace("v24_baseline", M3_V21_SEED)
    v21_fr = _run_state_trace("frozen_v21", fresh_seed)
    v24b_fr = _run_state_trace("v24_baseline", fresh_seed)
    v23_fr = _run_state_trace("frozen_v23_dg", fresh_seed)
    v24dg_fr = _run_state_trace("v24_v23dg", fresh_seed)
    v24sym_fr = _run_state_trace("v24_sym", fresh_seed)

    with ProcessPoolExecutor(max_workers=1) as pool:
        v24b_child = pool.submit(_worker_state_trace, ("v24_baseline", fresh_seed)).result()
        v24sym_child = pool.submit(_worker_state_trace, ("v24_sym", fresh_seed)).result()

    base_arr = ["Q", "key_weight", "q", "bells"]
    v23_arr = ["Q", "key_weight", "reg_theta", "reg_pos_trace", "reg_pos_match", "q", "bells"]
    v24_arr = v23_arr + ["reg_match_peak", "reg_match_floor"]

    c_201 = _compare_traces(v21_201, v24b_201, base_arr)
    c_fr_v21 = _compare_traces(v21_fr, v24b_fr, base_arr)
    c_child_v21 = _compare_traces(v21_fr, v24b_child, base_arr)
    c_fr_v23 = _compare_traces(v23_fr, v24dg_fr, v23_arr)
    c_child_sym = _compare_traces(v24sym_fr, v24sym_child, v24_arr)
    assert v24b_child["pid"] != v24b_fr["pid"]

    print(
        f"  [Part 0] s201_vs_v21={c_201['all_arrays_bit_exact']} | s{fresh_seed}_vs_v21={c_fr_v21['all_arrays_bit_exact']} | "
        f"child_vs_v21={c_child_v21['all_arrays_bit_exact']} | s{fresh_seed}_vs_v23dg={c_fr_v23['all_arrays_bit_exact']} | "
        f"child_vs_main_v24sym={c_child_sym['all_arrays_bit_exact']} (pids {v24b_fr['pid']}/{v24b_child['pid']})",
        flush=True,
    )
    return {
        "started_utc": started, "finished_utc": _utc_now(), "wall_s": round(time.time() - t0, 2),
        "seed_201_vs_frozen_v21": c_201,
        "seed_fresh_vs_frozen_v21": c_fr_v21,
        "seed_fresh_child_vs_frozen_v21": c_child_v21,
        "seed_fresh_v23dg_vs_frozen_v23": c_fr_v23,
        "seed_fresh_child_vs_main_v24sym": c_child_sym,
    }


# =============================================================================
# Summary Helpers
# =============================================================================

def _summarize_stress_arm(records: list[dict]) -> dict:
    keys = [
        "A_after_A", "B_after_B", "A_after_B", "overall_acc",
        "carved_after_A", "carved_registers", "unique_regs_all_24", "orphaned_registers",
        "cross_AB_collisions_of_4", "within_A_collisions_of_2", "within_B_collisions_of_2",
        "near_dup_collisions_of_8", "mean_winner_purity_A", "mean_winner_purity_B",
        "n_cues_fragmented_24", "theta_tighten_events", "repel_events",
        "mismatch_ep_damp_events", "sym_split_events",
    ]
    summary = {k: _seed_stats([r[k] for r in records]) for k in keys}
    sub_keys = list(records[0]["subtype_acc_after_B"].keys())
    summary["subtype_acc_after_B"] = {k: _seed_stats([r["subtype_acc_after_B"][k] for r in records]) for k in sub_keys}

    if any(r["amp_diag"]["settle_vec_total_checks"] > 0 for r in records):
        tot_sv = sum(r["amp_diag"]["settle_vec_total_checks"] for r in records)
        eq_sv = sum(r["amp_diag"]["settle_vec_exact_matches"] for r in records)
        tot_ss = sum(r["amp_diag"]["settle_site_total_checks"] for r in records)
        eq_ss = sum(r["amp_diag"]["settle_site_matches"] for r in records)
        fn_ss = sum(r["amp_diag"]["settle_false_neg_sites"] for r in records)
        fp_ss = sum(r["amp_diag"]["settle_false_pos_sites"] for r in records)
        hist_agg = np.sum([np.asarray(r["amp_diag"]["first_agree_hist"], dtype=np.int64) for r in records], axis=0)
        n_hist = int(np.sum(hist_agg))
        censor_bin = len(hist_agg) - 1
        n_cens = int(hist_agg[censor_bin]) if n_hist > 0 else 0
        n_unc = n_hist - n_cens
        if n_unc > 0:
            unc_steps = np.repeat(np.arange(censor_bin, dtype=np.int64), hist_agg[:censor_bin])
            unc_mean = float(np.mean(unc_steps))
            unc_median = float(np.median(unc_steps))
            unc_q25 = float(np.percentile(unc_steps, 25))
            unc_q75 = float(np.percentile(unc_steps, 75))
        else:
            unc_mean = unc_median = unc_q25 = unc_q75 = None
        all_steps = np.repeat(np.arange(len(hist_agg), dtype=np.int64), hist_agg) if n_hist > 0 else np.array([])
        cens_mean_from_hist = float(np.mean(all_steps)) if n_hist > 0 else None

        comp_rates = [r["amp_diag"]["comp_step_site_agreement_rate"] for r in records if r["amp_diag"]["comp_step_site_agreement_rate"] is not None]
        comp_vr = [r["amp_diag"]["comp_step_vec_agreement_rate"] for r in records if r["amp_diag"]["comp_step_vec_agreement_rate"] is not None]
        min_d_g = [r["amp_diag"]["min_driven_amp_global"] for r in records if r["amp_diag"]["min_driven_amp_global"] is not None]
        max_u_g = [r["amp_diag"]["max_undriven_amp_global"] for r in records if r["amp_diag"]["max_undriven_amp_global"] is not None]
        mean_md = [r["amp_diag"]["mean_min_driven_amp"] for r in records if r["amp_diag"]["mean_min_driven_amp"] is not None]
        mean_mu = [r["amp_diag"]["mean_max_undriven_amp"] for r in records if r["amp_diag"]["mean_max_undriven_amp"] is not None]

        summary["amp_diag_agg"] = {
            "settle_vec_exact_matches": int(eq_sv),
            "settle_vec_total_checks": int(tot_sv),
            "settle_vec_agreement_rate": float(eq_sv / tot_sv) if tot_sv > 0 else None,
            "settle_site_matches": int(eq_ss),
            "settle_site_total_checks": int(tot_ss),
            "settle_site_agreement_rate": float(eq_ss / tot_ss) if tot_ss > 0 else None,
            "settle_false_neg_sites": int(fn_ss),
            "settle_false_pos_sites": int(fp_ss),
            "comp_step_site_agreement_mean": float(np.mean(comp_rates)) if comp_rates else None,
            "comp_step_vec_agreement_mean": float(np.mean(comp_vr)) if comp_vr else None,
            "first_agree_hist_agg": [int(x) for x in hist_agg],
            "first_agree_n_calls": n_hist,
            "first_agree_n_censored": n_cens,
            "first_agree_censoring_frac": float(n_cens / n_hist) if n_hist > 0 else None,
            "first_agree_censored_mean": cens_mean_from_hist,
            "first_agree_uncensored_mean": unc_mean,
            "first_agree_uncensored_median": unc_median,
            "first_agree_uncensored_iqr": [unc_q25, unc_q75] if unc_q25 is not None else None,
            "min_driven_amp_global_across_seeds": float(min(min_d_g)) if min_d_g else None,
            "max_undriven_amp_global_across_seeds": float(max(max_u_g)) if max_u_g else None,
            "mean_min_driven_amp": float(np.mean(mean_md)) if mean_md else None,
            "mean_max_undriven_amp": float(np.mean(mean_mu)) if mean_mu else None,
        }

    return {
        "pass_A_after_B_ge_090": f"{sum(int(r['pass_A_after_B_ge_090']) for r in records)}/{len(records)}",
        "summary": summary,
        "per_seed": records,
    }


# =============================================================================
# Section Runners
# =============================================================================

def run_partA_and_partB2_open4(seeds: list[int]) -> tuple[dict, dict]:
    started = _utc_now()
    t0 = time.time()
    partB2 = {"started_utc": started, "seeds": seeds, "overlap": 0.80, "regimes": {}}
    partA_rev_by_arm: dict[str, list[dict]] = {}

    for n_regs in (24, 20):
        rtag = f"R{n_regs}_ov080"
        r_start = _utc_now()
        t_r = time.time()
        print(f"\n[Part A & B2 — Open #4 {rtag}] Running v2_3_dg + v2_4_sym + comparators + UNCONFOUNDED v2.3-dg yoked control (n={len(seeds)} seeds)...", flush=True)

        base_arms = ["v2_3_dg", "v2_4_sym", "fixed_085_poskey", "v2_1_baseline"] if n_regs == 24 else ["v2_3_dg", "v2_4_sym", "fixed_085_poskey"]
        tasks_1 = []
        for arm in base_arms:
            run_rev = bool(n_regs == 24 and arm in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"))
            for s in seeds:
                tasks_1.append((arm, s, n_regs, 0.80, run_rev, None))
        raw_1 = _run_2proc(_worker_open4_task, tasks_1)

        by_arm: dict[str, list[dict]] = {a: [] for a in base_arms + ["v2_3_dg_yoked_reward"]}
        for rec in raw_1:
            by_arm[rec["arm"]].append(rec)
        for a in base_arms:
            by_arm[a].sort(key=lambda r: r["seed"])

        # Extract cyclic donor binary reward streams from v2_3_dg
        streams_by_seed = {}
        for rec in by_arm["v2_3_dg"]:
            streams_by_seed[rec["seed"]] = rec.pop("_reward_streams")

        tasks_yoked = []
        n_s = len(seeds)
        for idx_s, s in enumerate(seeds):
            donor = seeds[(idx_s + 1) % n_s]
            yinfo = {
                "donor_seed": donor,
                "stream_A": streams_by_seed[donor]["stream_A"],
                "stream_B": streams_by_seed[donor]["stream_B"],
            }
            tasks_yoked.append(("v2_3_dg_yoked_reward", s, n_regs, 0.80, False, yinfo))
        raw_y = _run_2proc(_worker_open4_task, tasks_yoked)
        raw_y.sort(key=lambda r: r["seed"])
        by_arm["v2_3_dg_yoked_reward"] = raw_y

        if n_regs == 24:
            for a in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"):
                partA_rev_by_arm[a] = [r["bidir_revision"] for r in by_arm[a]]

        arm_order = ["v2_3_dg", "v2_3_dg_yoked_reward", "v2_4_sym", "fixed_085_poskey"] + (["v2_1_baseline"] if n_regs == 24 else [])
        scalar_keys = [
            "A_after_A", "B_after_B", "A_after_B", "overall_acc",
            "diff_pair_cues_acc", "same_pair_cues_acc", "indep_cues_acc",
            "carved_after_A", "carved_after_B", "unique_regs_all_24",
            "diff_action_shared_of_4", "same_action_shared_of_4",
            "diff_cross_shared_of_2", "same_cross_shared_of_2",
            "selectivity_index", "mismatch_ep_damp_events_AB",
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
                f"  [Open4 {rtag} {a:20s}] A2={sm['A_after_B']['mean']:.3f} B2={sm['B_after_B']['mean']:.3f} "
                f"ov={sm['overall_acc']['mean']:.3f} uniq={sm['unique_regs_all_24']['mean']:.1f}/{n_regs} "
                f"diff_sh={sm['diff_action_shared_of_4']['mean']:.2f}/4 same_sh={sm['same_action_shared_of_4']['mean']:.2f}/4 "
                f"sel_idx={sm['selectivity_index']['mean']:+.3f} ep_damp={sm['mismatch_ep_damp_events_AB']['mean']:.1f}",
                flush=True,
            )

        paired = {}
        cmp_metrics = ["selectivity_index", "same_action_shared_of_4", "diff_action_shared_of_4", "unique_regs_all_24", "A_after_B", "B_after_B", "overall_acc"]
        for other in ("v2_3_dg_yoked_reward", "fixed_085_poskey", "v2_4_sym"):
            paired[f"v2_3_dg_minus_{other}"] = {
                k: _paired_tests([r[k] for r in by_arm["v2_3_dg"]], [r[k] for r in by_arm[other]])
                for k in cmp_metrics
            }
        paired["v2_4_sym_minus_fixed_085_poskey"] = {
            k: _paired_tests([r[k] for r in by_arm["v2_4_sym"]], [r[k] for r in by_arm["fixed_085_poskey"]])
            for k in cmp_metrics
        }

        partB2["regimes"][rtag] = {
            "n_registers": n_regs, "started_utc": r_start, "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_r, 2), "arms_order": arm_order,
            "arms": arm_summaries, "paired_tests": paired,
        }

    partB2["wall_s"] = round(time.time() - t0, 2)
    partB2["finished_utc"] = _utc_now()

    # Build Part A Bidirectional Shared-Twin Revision summary
    print("\n[Part A — Bidirectional Shared-Twin Revision (Open #4 R=24, ov=0.80)]:", flush=True)
    partA_arms = {}
    for a in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"):
        recs = partA_rev_by_arm[a]
        valid = [r for r in recs if r["shared_reg_before_rev"]]
        n_sh = len(valid)

        def _branch_summary(bkey: str) -> dict:
            bs = [r[bkey] for r in valid]
            c3 = Counter(b["outcome_3way"] for b in bs)
            c4 = Counter(b["outcome_4way"] for b in bs)
            mkeys = ["partner_drop", "partner_after_rev", "rev_new", "rev_worst_drop", "rev_worst_drop_excl_partner", "rev_others_abs", "theta_tighten_during_rev", "repel_during_rev", "sym_split_during_rev"]
            return {
                "n_valid": len(bs),
                "outcomes_3way": {"clean_split": c3["clean_split"], "harmful_split": c3["harmful_split"], "overwrite": c3["overwrite"]},
                "outcomes_4way": {"clean_split": c4["clean_split"], "partial_split": c4["partial_split"], "evicted_harmful_split": c4["evicted_harmful_split"], "overwrite": c4["overwrite"]},
                "metrics": {k: _seed_stats([b[k] for b in bs]) for k in mkeys},
            }

        sm_a = _branch_summary("rev_A_old")
        sm_b = _branch_summary("rev_B_rec")
        pooled_3 = {k: sm_a["outcomes_3way"][k] + sm_b["outcomes_3way"][k] for k in ("clean_split", "harmful_split", "overwrite")}
        pooled_4 = {k: sm_a["outcomes_4way"][k] + sm_b["outcomes_4way"][k] for k in ("clean_split", "partial_split", "evicted_harmful_split", "overwrite")}
        pooled_seed_metrics = {
            "partner_drop": _seed_stats([r["seed_pooled_partner_drop"] for r in valid]),
            "partner_after_rev": _seed_stats([r["seed_pooled_partner_after"] for r in valid]),
            "rev_new": _seed_stats([r["seed_pooled_rev_new"] for r in valid]),
            "rev_worst_drop_excl_partner": _seed_stats([r["seed_pooled_worst_excl"] for r in valid]),
        }
        within_asym = _paired_tests([r["rev_B_rec"]["partner_drop"] for r in valid], [r["rev_A_old"]["partner_drop"] for r in valid])
        indep_stay = sum(int(r["indep_rev"]["stayed_in_place"]) for r in valid)
        indep_rev_new = _seed_stats([r["indep_rev"]["rev_new"] for r in valid])

        partA_arms[a] = {
            "shared_count": n_sh,
            "n_total_seeds": len(recs),
            "A_old": sm_a,
            "B_rec": sm_b,
            "pooled_branch_counts_3way": pooled_3,
            "pooled_branch_counts_4way": pooled_4,
            "pooled_seed_level_metrics": pooled_seed_metrics,
            "within_arm_B_minus_A_partner_drop": within_asym,
            "indep_rev_stayed_in_place": f"{indep_stay}/{n_sh}",
            "indep_rev_new": indep_rev_new,
            "per_seed": recs,
        }
        print(
            f"  [PartA {a:14s}] sh={n_sh}/{len(recs)} | "
            f"A-old: {sm_a['outcomes_3way']['clean_split']}C/{sm_a['outcomes_3way']['harmful_split']}H/{sm_a['outcomes_3way']['overwrite']}O (pdrop={sm_a['metrics']['partner_drop']['mean']:.3f}, rev={sm_a['metrics']['rev_new']['mean']:.3f}) | "
            f"B-rec: {sm_b['outcomes_3way']['clean_split']}C/{sm_b['outcomes_3way']['harmful_split']}H/{sm_b['outcomes_3way']['overwrite']}O (pdrop={sm_b['metrics']['partner_drop']['mean']:.3f}, rev={sm_b['metrics']['rev_new']['mean']:.3f}) | "
            f"B-A_asym={within_asym['mean_diff']:+.3f}(p={within_asym['perm_p_two_sided']:.4g}) | ind_stay={indep_stay}/{n_sh}",
            flush=True,
        )

    partA_paired = {}
    for a, b in [("v2_4_sym", "v2_3_dg"), ("v2_4_sym", "v2_1_baseline"), ("v2_3_dg", "v2_1_baseline")]:
        ra = {r["seed"]: r for r in partA_rev_by_arm[a] if r["shared_reg_before_rev"]}
        rb = {r["seed"]: r for r in partA_rev_by_arm[b] if r["shared_reg_before_rev"]}
        common = sorted(set(ra.keys()) & set(rb.keys()))
        partA_paired[f"{a}_minus_{b}"] = {
            "n_common_seeds": len(common),
            "common_seeds": common,
            "A_old": {
                k: _paired_tests([ra[s]["rev_A_old"][k] for s in common], [rb[s]["rev_A_old"][k] for s in common])
                for k in ("partner_drop", "partner_after_rev", "rev_new", "rev_worst_drop_excl_partner")
            },
            "B_rec": {
                k: _paired_tests([ra[s]["rev_B_rec"][k] for s in common], [rb[s]["rev_B_rec"][k] for s in common])
                for k in ("partner_drop", "partner_after_rev", "rev_new", "rev_worst_drop_excl_partner")
            },
            "seed_pooled": {
                "partner_drop": _paired_tests([ra[s]["seed_pooled_partner_drop"] for s in common], [rb[s]["seed_pooled_partner_drop"] for s in common]),
                "partner_after_rev": _paired_tests([ra[s]["seed_pooled_partner_after"] for s in common], [rb[s]["seed_pooled_partner_after"] for s in common]),
                "rev_new": _paired_tests([ra[s]["seed_pooled_rev_new"] for s in common], [rb[s]["seed_pooled_rev_new"] for s in common]),
                "rev_worst_drop_excl_partner": _paired_tests([ra[s]["seed_pooled_worst_excl"] for s in common], [rb[s]["seed_pooled_worst_excl"] for s in common]),
            },
        }

    partA = {
        "started_utc": partB2["regimes"]["R24_ov080"]["started_utc"],
        "finished_utc": partB2["regimes"]["R24_ov080"]["finished_utc"],
        "seeds": seeds, "n_registers": 24, "overlap": 0.80,
        "arms": partA_arms, "paired_tests": partA_paired,
    }
    return partA, partB2


def run_partB1_q2stress(seeds: list[int]) -> tuple[dict, dict]:
    started = _utc_now()
    t0 = time.time()
    arms = ["full_v2_2", "v2_3_dg", "v2_4_sym"]
    out = {"started_utc": started, "seeds": seeds, "n_registers": 24, "arms_order": arms, "overlaps": {}}
    r24_ref = {}

    for ov in (0.80, 0.90):
        ovk = f"{ov:.2f}"
        ov_s = _utc_now()
        t_ov = time.time()
        print(f"\n[Part B1 — Q2-Stress Confirmation] R=24 ov={ovk} ({arms}, n={len(seeds)} seeds)...", flush=True)
        tasks = [(a, s, 24, ov, "nominal_1x") for a in arms for s in seeds]
        raw = _run_2proc(_worker_stress_task, tasks)
        by_arm = {a: sorted([r for r in raw if r["arm"] == a], key=lambda r: r["seed"]) for a in arms}
        if ovk == "0.80":
            r24_ref["v2_3_dg"] = by_arm["v2_3_dg"]
            r24_ref["v2_4_sym"] = by_arm["v2_4_sym"]

        arm_sm = {a: _summarize_stress_arm(by_arm[a]) for a in arms}
        paired = {}
        for a, b in [("v2_4_sym", "v2_3_dg"), ("v2_4_sym", "full_v2_2"), ("v2_3_dg", "full_v2_2")]:
            paired[f"{a}_minus_{b}"] = {
                k: _paired_tests([r[k] for r in by_arm[a]], [r[k] for r in by_arm[b]])
                for k in ("A_after_B", "B_after_B", "overall_acc", "near_dup_collisions_of_8")
            }
        for a in arms:
            sm = arm_sm[a]["summary"]
            print(
                f"  [B1 ov={ovk} {a:12s}] A2={sm['A_after_B']['mean']:.4f}±{sm['A_after_B']['sd_sample']:.4f} "
                f"B2={sm['B_after_B']['mean']:.4f} ov={sm['overall_acc']['mean']:.4f} "
                f"ndCol={sm['near_dup_collisions_of_8']['mean']:.2f}/8 sym_ev={sm['sym_split_events']['mean']:.2f}",
                flush=True,
            )
        out["overlaps"][ovk] = {
            "overlap": ov, "started_utc": ov_s, "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_ov, 2), "arms": arm_sm, "paired_tests": paired,
        }
    out["wall_s"] = round(time.time() - t0, 2)
    out["finished_utc"] = _utc_now()
    return out, r24_ref


def run_partB3_sf1_v23dg(seeds: list[int]) -> dict:
    started = _utc_now()
    t0 = time.time()
    sf1_arms = [
        "v2_3_dg_explicit_mask",
        "v2_3_dg_j_local_115",
        "v2_3_dg_explicit_mask_mu_pos1",
        "v2_3_dg_j_local_115_mu_pos1",
    ]
    out = {"started_utc": started, "seeds": seeds, "n_registers": 24, "overlap": 0.80, "arms_order": sf1_arms, "conditions": {}}

    for mode in SF1_MODES:
        m_s = _utc_now()
        t_m = time.time()
        print(f"\n[Part B3 — SF1 v2.3-dg + Exact Censoring + sensory_mu=+1.0: {mode}] R=24 ov=0.80 (n={len(seeds)} seeds)...", flush=True)
        tasks = [(a, s, 24, 0.80, mode) for a in sf1_arms for s in seeds]
        raw = _run_2proc(_worker_stress_task, tasks)
        by_arm = {a: sorted([r for r in raw if r["arm"] == a], key=lambda r: r["seed"]) for a in sf1_arms}
        arm_sm = {a: _summarize_stress_arm(by_arm[a]) for a in sf1_arms}

        paired = {
            "j_local_minus_explicit_mu_neg035": {
                k: _paired_tests([r[k] for r in by_arm["v2_3_dg_j_local_115"]], [r[k] for r in by_arm["v2_3_dg_explicit_mask"]])
                for k in ("A_after_B", "B_after_B", "overall_acc", "near_dup_collisions_of_8")
            },
            "j_local_minus_explicit_mu_pos1": {
                k: _paired_tests([r[k] for r in by_arm["v2_3_dg_j_local_115_mu_pos1"]], [r[k] for r in by_arm["v2_3_dg_explicit_mask_mu_pos1"]])
                for k in ("A_after_B", "B_after_B", "overall_acc", "near_dup_collisions_of_8")
            },
            "j_local_mu_pos1_minus_mu_neg035": {
                k: _paired_tests([r[k] for r in by_arm["v2_3_dg_j_local_115_mu_pos1"]], [r[k] for r in by_arm["v2_3_dg_j_local_115"]])
                for k in ("A_after_B", "B_after_B", "overall_acc", "near_dup_collisions_of_8")
            },
        }
        for a in sf1_arms:
            sm = arm_sm[a]["summary"]
            ad = sm["amp_diag_agg"]
            print(
                f"  [B3 {mode:15s} {a:30s}] A2={sm['A_after_B']['mean']:.3f} B2={sm['B_after_B']['mean']:.3f} "
                f"site={ad['settle_site_agreement_rate']:.4f} (FN={ad['settle_false_neg_sites']}, FP={ad['settle_false_pos_sites']}) "
                f"vec={ad['settle_vec_agreement_rate']:.4f} f_c={ad['first_agree_censoring_frac']:.4f} "
                f"unc_med={ad['first_agree_uncensored_median']} minD={ad['min_driven_amp_global_across_seeds']:.3f} maxU={ad['max_undriven_amp_global_across_seeds']:.3f}",
                flush=True,
            )

        out["conditions"][mode] = {
            "input_mode": mode, "started_utc": m_s, "finished_utc": _utc_now(),
            "wall_s": round(time.time() - t_m, 2), "arms": arm_sm, "paired_tests": paired,
        }
    out["wall_s"] = round(time.time() - t0, 2)
    out["finished_utc"] = _utc_now()
    return out


def run_partB4_room_test(seeds: list[int], r24_ref: dict) -> dict:
    started = _utc_now()
    t0 = time.time()
    arms = ["v2_3_dg", "v2_4_sym"]
    print(f"\n[Part B4 — R=28 vs R=24 Room Test] {arms} ov=0.80 (n={len(seeds)} seeds)...", flush=True)
    tasks = [(a, s, 28, 0.80, "nominal_1x") for a in arms for s in seeds]
    raw = _run_2proc(_worker_stress_task, tasks)
    out_arms = {}
    for a in arms:
        r28 = sorted([r for r in raw if r["arm"] == a], key=lambda r: r["seed"])
        r24 = r24_ref[a]
        sm24 = _summarize_stress_arm(r24)
        sm28 = _summarize_stress_arm(r28)
        paired = {
            k: _paired_tests([r[k] for r in r28], [r[k] for r in r24])
            for k in ("B_after_B", "A_after_B", "overall_acc", "within_B_collisions_of_2", "near_dup_collisions_of_8", "orphaned_registers", "unique_regs_all_24")
        }
        s24, s28 = sm24["summary"], sm28["summary"]
        print(
            f"  [B4 {a:10s}] R24: A2={s24['A_after_B']['mean']:.3f} B2={s24['B_after_B']['mean']:.3f} ndCol={s24['near_dup_collisions_of_8']['mean']:.2f}/8 orph={s24['orphaned_registers']['mean']:.2f} "
            f"-> R28: A2={s28['A_after_B']['mean']:.3f} B2={s28['B_after_B']['mean']:.3f} ndCol={s28['near_dup_collisions_of_8']['mean']:.2f}/8 orph={s28['orphaned_registers']['mean']:.2f}",
            flush=True,
        )
        out_arms[a] = {"R24": sm24, "R28": sm28, "paired_R28_minus_R24": paired}
    return {"started_utc": started, "finished_utc": _utc_now(), "wall_s": round(time.time() - t0, 2), "seeds": seeds, "overlap": 0.80, "arms": out_arms}


# =============================================================================
# Smoke Dev & Main Entry Point
# =============================================================================

def run_smoke_dev() -> None:
    print("[SMOKE DEV] Verifying all code paths + bit-exact M3 parity on dev seed 101 & seed 201 (ZERO fresh seeds touched)...", flush=True)
    t0 = time.time()
    _assert_seed_disjointness()
    p0 = run_part0_parity(fresh_seed=DEV_SMOKE_SEED)
    assert p0["seed_201_vs_frozen_v21"]["all_arrays_bit_exact"], "seed 201 NOT bit-exact vs frozen v2.1!"
    assert p0["seed_fresh_vs_frozen_v21"]["all_arrays_bit_exact"], "dev seed 101 NOT bit-exact vs frozen v2.1!"
    assert p0["seed_fresh_child_vs_frozen_v21"]["all_arrays_bit_exact"], "child proc NOT bit-exact vs frozen v2.1!"
    assert p0["seed_fresh_v23dg_vs_frozen_v23"]["all_arrays_bit_exact"], "v2_3_dg NOT bit-exact vs frozen su2_organism_v23!"
    assert p0["seed_fresh_child_vs_main_v24sym"]["all_arrays_bit_exact"], "v2_4_sym child vs main NOT bit-exact!"

    r_o4 = _worker_open4_task(("v2_4_sym", DEV_SMOKE_SEED, 24, 0.80, True, None))
    br = r_o4["bidir_revision"]
    print(f"  [Smoke PartA] v2_4_sym s101: A-old={br['rev_A_old']['outcome_4way']} (p={br['rev_A_old']['partner_after_rev']:.2f}) | B-rec={br['rev_B_rec']['outcome_4way']} (p={br['rev_B_rec']['partner_after_rev']:.2f}) | ind_stay={br['indep_rev']['stayed_in_place']}", flush=True)

    r_sf1_m = _worker_stress_task(("v2_3_dg_j_local_115", DEV_SMOKE_SEED, 24, 0.80, "graded_u025_100"))
    r_sf1_p = _worker_stress_task(("v2_3_dg_j_local_115_mu_pos1", DEV_SMOKE_SEED, 24, 0.80, "nominal_1x"))
    ad_m = r_sf1_m["amp_diag"]
    ad_p = r_sf1_p["amp_diag"]
    assert sum(ad_m["first_agree_hist"]) == ad_m["first_agree_n_calls"] > 0
    print(f"  [Smoke B3 graded mu=-0.35] site={ad_m['settle_site_agreement_rate']:.4f} f_c={ad_m['first_agree_censoring_frac']:.4f} unc_med={ad_m['first_agree_uncensored_median']}", flush=True)
    print(f"  [Smoke B3 nominal mu=+1.0] A2={r_sf1_p['A_after_B']:.3f} site={ad_p['settle_site_agreement_rate']:.4f} FP={ad_p['settle_false_pos_sites']} maxU={ad_p['max_undriven_amp_global']:.3f}", flush=True)
    print(f"[SMOKE DEV PASSED] Verified in {time.time() - t0:.1f}s!", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-dev", action="store_true")
    parser.add_argument("--create-lock", action="store_true")
    parser.add_argument("--phase", choices=["fresh"])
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
    prior_cohorts = _assert_seed_disjointness()
    ro_before = _read_only_snapshot()
    lock_start = verify_prereg_lock(stage="start")
    print(f"[PREREG_LOCK VERIFIED AT START] locked_at={lock_start['locked_at_utc']} lock_sha256={lock_start['lock_file_sha256'][:16]}...", flush=True)

    part0 = run_part0_parity(fresh_seed=M3_FRESH_SEED)
    partA, partB2 = run_partA_and_partB2_open4(FRESH_SEEDS)
    partB1, r24_ref = run_partB1_q2stress(FRESH_SEEDS)
    partB3 = run_partB3_sf1_v23dg(FRESH_SEEDS)
    partB4 = run_partB4_room_test(FRESH_SEEDS, r24_ref)

    lock_end = verify_prereg_lock(stage="end")
    ro_after = _read_only_snapshot()
    scratch_unchanged = bool(ro_before["scratch_files_sha256"] == ro_after["scratch_files_sha256"])
    git_unchanged = bool(ro_before["git_repos"] == ro_after["git_repos"])
    assert scratch_unchanged, "READ-ONLY SCRATCH FILE CHANGED DURING RUN!"
    if not git_unchanged:
        print("[NOTE] External git repo changed concurrently during run (this script never writes to git repos).", flush=True)
    print(f"\n[PREREG_LOCK + READ-ONLY AUDIT VERIFIED AT END] scratch_unchanged={scratch_unchanged} git_unchanged={git_unchanged}", flush=True)

    payload = {
        "phase": "fresh",
        "fresh_seeds": FRESH_SEEDS,
        "prior_cohorts_disjoint": prior_cohorts,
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
        },
        "hyperparams": {"common": COMMON_HP, "arms": ARMS},
        "prereg_endpoints": PREREG_ENDPOINTS,
        "Part0_BitExact_M3_Parity": part0,
        "PartA_Bidirectional_Shared_Twin_Revision": partA,
        "PartB1_Q2Stress_Confirmation": partB1,
        "PartB2_Unconfounded_Yoked_Reward_v23dg": partB2,
        "PartB3_SF1_v23dg_ExactCensoring_and_SensoryMu": partB3,
        "PartB4_R28_Room_Test": partB4,
    }

    out_path = os.path.join(BASE_DIR, "results.json")
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"\n[DONE] Wrote {out_path} in {payload['provenance']['total_wall_s']:.1f}s", flush=True)


if __name__ == "__main__":
    main()

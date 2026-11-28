"""
Stage 3A (`d416_continuous_curiosity_probe`):
Pre-Registered Confirmatory Runner for:
  - Part A: Menu-Free Continuous-Space Curiosity Probe Synthesis in an Anisotropic Noise Field
  - Part B: Unconfounded Constant-Cost (`c_probe = 0.35`) Internal-`q_hat` Phase-Boundary Gate
  - Part C: 3-Geometry Capacity Decomposition (`Sp2_ch2` 8D H vs. `SO8_ch2` 8D R vs. `SO4_ch4` 4D R)
    on `E_- = 2^{1+4}_-` (`FS = -1`) and `E_+ = 2^{1+4}_+` (`FS = +1`)

Pre-Registered Primary Holm-Bonferroni Family (`CC1-CC4`, `m = 4`, exact two-sided `2^20` DP Wilcoxon):
  - `CC1_ContSNR_Minus_Blind_HighStakes`:
      Net viability `Cont_SNR_Curiosity - Blind_Rush` in High-Stakes (`R=1.0, L=3.0, c_probe=0.35`).
      Uninformed null (`q = 0.5`): `-0.35 < 0`.
  - `CC2_ContSNR_Minus_BareDelta_HighStakes`:
      Net viability `Cont_SNR_Curiosity - Cont_BareDelta_Curiosity` under anisotropic noise at
      matched `c_probe = 0.35`. Uninformed null: `0.000`.
  - `CC3_PhaseBoundary_Gate_Minus_BestFixed`:
      `V_comb(Internal_qhat_Gate) - max(V_comb(Always_Blind), V_comb(Always_Probe))` across
      independent High-Stakes (`R=1.0, L=3.0`) & Low-Stakes (`R=1.0, L=0.0`) at strictly constant
      `c_probe = 0.35`, using strictly internal self-calibrated `q_hat(u*)`. Uninformed null: `<= 0.000`.
  - `CC4_SO8_Joint_ObstructionBypass_MinMargin`:
      `min(V_{E_-}(SO8_ch2) - V_{E_-}(SO4_ch4), V_{E_+}(SO8_ch2) - V_{E_+}(Sp2_ch2))` on hidden-polarity
      commutator active questioning, simultaneously isolating channel dimension (`8D R` vs `4D R` on `E_-`)
      and quaternionic commutant (`8D R` vs `8D H` on `E_+`).

Strict Engineering Hygiene:
  - CPU Cap: `<= 2` local single-threaded worker processes (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
  - ZERO bare `assert` statements (`_require(...)` raises `ValueError`, active under `-O`).
  - Locks ALL execution scripts + `generate_report.py` + `dev_sweep_d416.json` into `PREREG_LOCK.json`
    strictly BEFORE executing fresh confirmatory seeds `41611..41630` (`n = 20`).
  - Supports `--lock`, `--run-fresh`, and `--verify-seed 41611` (`python3` vs `python3 -O` parity).
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

OUT_ROOT = Path(__file__).resolve().parent
CACHE_DIR = OUT_ROOT / ".numba_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(CACHE_DIR)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, str(OUT_ROOT))

import numba  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy import stats  # noqa: E402

from d416_continuous_engine import (  # noqa: E402
    FLOW_DT,
    FLOW_LAM_COST_BARE,
    FLOW_LAM_COST_SNR,
    FLOW_N_POLISH,
    FLOW_N_STEPS,
    FLOW_POLISH_ETA_BARE,
    FLOW_POLISH_ETA_SNR,
    ContinuousCuriosityDishBody,
    eval_continuous_parts_ab,
    export_d416_replay_jsonl,
    run_continuous_gradcheck,
)
from d416_lie_engine import (  # noqa: E402
    EVAL_MAX_STEPS,
    EVAL_TOL,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    GRADCHECK_STAT_NORM_THRESHOLD,
    PLAN_DT_X,
    PLAN_DT_Z,
    PLAN_GAMMA_MAX,
    PLAN_KAPPA_WELL,
    PLAN_LAM_GOAL,
    PLAN_N_POLISH,
    PLAN_N_STEPS,
    PLAN_T_HI,
    PLAN_T_LO,
    PROD_BETA,
    PROD_DT,
    PROD_FREE_STEPS,
    PROD_MOM,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    TRANSPORT_META,
    ThreeGeometryLieOscillatorBody,
    compute_homomorphism_diagnostics,
    run_lie_gradcheck,
)
from d416_tasks import (  # noqa: E402
    DEV_SEEDS,
    DISH_C_PROBE_FIXED,
    DISH_HIGH_REGIME,
    DISH_LOW_REGIME,
    DISH_N_EPISODES_HIGH,
    DISH_N_EPISODES_LOW,
    DISH_N_PRIOR_PER_HYP,
    FRESH_SEEDS,
    PART_C_K_PROBES,
    PART_C_N_EPISODES,
    PART_C_NOISE_ETA,
    PART_C_PLAN_DEPTH,
    PART_C_REGIME,
    PLANNING_GENERATORS,
    _require,
    file_sha256,
    make_continuous_dish_episodes,
    make_continuous_dish_spec,
    make_e_minus_table,
    make_e_plus_table,
    make_part_c_polarity_episodes,
    make_prior_interactions,
    make_task_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_SWEEP_PATH = OUT_ROOT / "dev_sweep_d416.json"
RESULTS_PATH = OUT_ROOT / "results_d416.json"
REPLAY_PATH = OUT_ROOT / "artifacts" / "d416_continuous_curiosity_replay.jsonl"
D414_DIR = OUT_ROOT.parent / "d414_resonant_amoeba_observatory"

MAX_WORKERS = 2
NONSTAT_GC_SWEEP = 50

LOCKED_FILES = [
    "d416_tasks.py",
    "d416_continuous_engine.py",
    "d416_lie_engine.py",
    "check_seed_disjointness.py",
    "dev_sweep_d416.py",
    "run_d416.py",
    "generate_report.py",
    "dev_sweep_d416.json",
]

PART_C_CELLS: list[tuple[str, str]] = [
    ("E_minus", "Sp2_ch2"),
    ("E_minus", "SO8_ch2"),
    ("E_minus", "SO4_ch4"),
    ("E_plus",  "Sp2_ch2"),
    ("E_plus",  "SO8_ch2"),
    ("E_plus",  "SO4_ch4"),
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


def compute_locked_hashes() -> dict[str, str]:
    return {fn: file_sha256(OUT_ROOT / fn) for fn in LOCKED_FILES}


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
    half_t = float(stats.t.ppf(0.975, df=n - 1)) * sd_v / np.sqrt(n) if n > 1 else 0.0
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


# =============================================================================
# Pre-Registration Lock Creation & Verification Interlock
# =============================================================================

def create_prereg_lock() -> None:
    _require(DEV_SWEEP_PATH.exists(), "dev_sweep_d416.json must exist before creating PREREG_LOCK.json!")
    for fn in LOCKED_FILES:
        _require((OUT_ROOT / fn).exists(), f"Locked file missing before lock creation: {fn}")
    dev = json.load(open(DEV_SWEEP_PATH))
    _require(dev["dev_seeds"] == DEV_SEEDS, f"Dev seeds mismatch: {dev['dev_seeds']} != {DEV_SEEDS}")
    _require(set(DEV_SEEDS).isdisjoint(set(FRESH_SEEDS)), "Dev/fresh seed overlap!")

    # Unit-verify exact DP Wilcoxon against brute-force enumeration on n=10 with ties
    test_d = np.array([0.4, -0.2, 0.4, 0.9, -0.2, 0.7, 0.1, 0.5, -0.1, 0.3], dtype=np.float64)
    num_dp, den_dp, _ = exact_dp_wilcoxon_p(test_d)
    ranks = stats.rankdata(np.abs(test_d))
    obs_w = min(float(np.sum(ranks[test_d > 0])), float(np.sum(ranks[test_d < 0])))
    masks = ((np.arange(1 << len(test_d))[:, None] >> np.arange(len(test_d))) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_min = np.minimum(w_pos, float(np.sum(ranks)) - w_pos)
    num_bf = int(np.sum(w_min <= obs_w + 1e-12))
    _require(num_dp == num_bf and den_dp == (1 << len(test_d)), f"DP vs brute-force mismatch: {num_dp} vs {num_bf}")

    lock = {
        "study": "d416_continuous_curiosity_probe",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "libraries": library_versions(),
        "max_workers": MAX_WORKERS,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "part_c_cells": [{"group": g, "arm": a} for g, a in PART_C_CELLS],
        "selected_hyperparams": dev["selected"],
        "parts_ab_protocol": {
            "n_prior_per_hyp": DISH_N_PRIOR_PER_HYP,
            "internal_split": "2/3_map_1/3_gauss_markov_self_cal",
            "n_episodes_high": DISH_N_EPISODES_HIGH,
            "n_episodes_low_independent": DISH_N_EPISODES_LOW,
            "c_probe_fixed": DISH_C_PROBE_FIXED,
            "high_regime": DISH_HIGH_REGIME,
            "low_regime": DISH_LOW_REGIME,
            "flow_n_steps": FLOW_N_STEPS,
            "flow_dt": FLOW_DT,
            "flow_n_polish": FLOW_N_POLISH,
            "flow_polish_eta_snr": FLOW_POLISH_ETA_SNR,
            "flow_polish_eta_bare": FLOW_POLISH_ETA_BARE,
            "flow_lam_cost_snr": FLOW_LAM_COST_SNR,
            "flow_lam_cost_bare": FLOW_LAM_COST_BARE,
        },
        "part_c_protocol": {
            "n_episodes": PART_C_N_EPISODES,
            "k_probes": PART_C_K_PROBES,
            "plan_depth": PART_C_PLAN_DEPTH,
            "noise_eta_unit_sphere": PART_C_NOISE_ETA,
            "regime": PART_C_REGIME,
            "transport_meta": TRANSPORT_META,
            "relaxation_protocol": {
                "prod_beta": PROD_BETA,
                "prod_dt": PROD_DT,
                "prod_mom": PROD_MOM,
                "prod_free_steps": PROD_FREE_STEPS,
                "prod_nudge_steps": PROD_NUDGE_STEPS,
                "prod_tol": PROD_TOL,
                "eval_max_steps": EVAL_MAX_STEPS,
                "eval_tol": EVAL_TOL,
            },
            "gradcheck_protocol": {
                "cos_threshold": GRADCHECK_COS_THRESHOLD,
                "rel_threshold": GRADCHECK_REL_THRESHOLD,
                "stat_norm_threshold": GRADCHECK_STAT_NORM_THRESHOLD,
                "nonstationary_checkpoint_sweep": NONSTAT_GC_SWEEP,
            },
            "planner_protocol": {
                "mode": "R1_single_trajectory_continuous_bidirectional_E_plan",
                "lam_goal": PLAN_LAM_GOAL,
                "n_steps": PLAN_N_STEPS,
                "n_polish": PLAN_N_POLISH,
                "T_hi": PLAN_T_HI,
                "T_lo": PLAN_T_LO,
                "gamma_max": PLAN_GAMMA_MAX,
                "kappa_well": PLAN_KAPPA_WELL,
                "dt_x": PLAN_DT_X,
                "dt_z": PLAN_DT_Z,
                "generators": {k: list(v) for k, v in PLANNING_GENERATORS.items()},
            },
        },
        "primary_family_holm_m4": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_plus_sign_test",
            "contrasts": [
                "CC1_ContSNR_Minus_Blind_HighStakes",
                "CC2_ContSNR_Minus_BareDelta_HighStakes",
                "CC3_PhaseBoundary_Gate_Minus_BestFixed",
                "CC4_SO8_Joint_ObstructionBypass_MinMargin",
            ],
        },
        "secondary_family_bh_by": [
            "CC2s_ContSNR_Minus_Random_HighStakes",
            "CC2s_ContSNR_Minus_BareDelta_IDAcc",
            "CC2s_ContSNR_Minus_Random_IDAcc",
            "CC3s_Gate_Minus_AlwaysBlind_HighStakes",
            "CC3s_Gate_Minus_AlwaysProbe_LowStakes",
            "CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes",
            "CC4s_Eminus_SO8_Minus_SO4_PolarityViab",
            "CC4s_Eminus_SO8_Minus_SO4_PolarityID",
            "CC4s_Eplus_SO8_Minus_Sp2_PolarityViab",
            "CC4s_Eplus_SO8_Minus_Sp2_PolarityID",
            "CC4s_Eminus_Sp2_Minus_SO4_PolarityViab",
            "CC4s_Eplus_SO4_Minus_Sp2_PolarityViab",
        ],
        "code_and_dev_sha256": compute_locked_hashes(),
    }
    with open(LOCK_PATH, "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
    print(f"Created {LOCK_PATH} (locked {len(LOCKED_FILES)} files; DP unit check passed).")


def verify_prereg_lock() -> dict[str, Any]:
    _require(LOCK_PATH.exists(), f"Missing {LOCK_PATH}! Run with --lock first.")
    lock = json.load(open(LOCK_PATH))
    _require(set(lock["dev_seeds"]).isdisjoint(set(lock["fresh_seeds"])), "Dev/fresh seeds NOT disjoint!")
    _require(lock["fresh_seeds"] == FRESH_SEEDS, "Fresh seeds mismatch vs lock!")
    got = compute_locked_hashes()
    for fn, expected in lock["code_and_dev_sha256"].items():
        _require(got.get(fn) == expected, f"Lock hash mismatch on {fn}: expected {expected}, got {got.get(fn)}")
    return lock


# =============================================================================
# Read-Only d414 Observatory Adapter Validation
# =============================================================================

def validate_replay_with_d414_adapter(replay_path: Path) -> dict[str, Any]:
    _require(replay_path.exists(), f"Replay file missing: {replay_path}")
    _require((D414_DIR / "observatory_adapter.py").exists(), f"Missing d414 adapter in {D414_DIR}")
    d414_str = str(D414_DIR)
    if d414_str not in sys.path:
        sys.path.append(d414_str)
    from observatory_adapter import normalize_frame_record  # noqa: E402

    lines = [ln for ln in replay_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    _require(60 <= len(lines) <= 100, f"Expected 60-100 replay frames, got {len(lines)}")
    modes_seen: list[str] = []
    for idx, ln in enumerate(lines):
        raw = json.loads(ln)
        norm = normalize_frame_record(raw, idx=idx, default_organism_id="d416_continuous_curiosity", source_mode="replay")
        _require(norm["schema_version"] == 1, f"Unexpected schema_version on frame {idx}")
        _require(len(norm["nodes"]) == 16, f"Expected 16 nodes on frame {idx}")
        m = str(norm["telemetry"]["mode"])
        if not modes_seen or modes_seen[-1] != m:
            modes_seen.append(m)
    return {
        "adapter_path": str(D414_DIR / "observatory_adapter.py"),
        "validated_frames": len(lines),
        "all_frames_valid": True,
        "modes_sequence": modes_seen,
        "replay_sha256": file_sha256(replay_path),
    }


# =============================================================================
# Single-Seed Execution Core (Parts A, B, & C — Worker-Safe & Bit-Exact!)
# =============================================================================

def run_single_seed_all_parts(
    seed: int,
    selected_hp: dict[str, Any],
    do_gradchecks: bool = False,
    export_replay: bool = False,
) -> dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["NUMBA_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"

    t_seed = time.time()

    # --- Parts A & B: Continuous Anisotropic Dish + Negative Controls ---
    spec = make_continuous_dish_spec(seed)
    prior = make_prior_interactions(spec, seed)
    eps_high = make_continuous_dish_episodes(seed, "high", DISH_N_EPISODES_HIGH)
    eps_low = make_continuous_dish_episodes(seed, "low", DISH_N_EPISODES_LOW)

    body_adapted = ContinuousCuriosityDishBody(mode="adapted")
    body_adapted.fit_from_prior(prior)
    body_untrained = ContinuousCuriosityDishBody(mode="untrained")
    body_untrained.fit_from_prior(prior)
    body_shuffled = ContinuousCuriosityDishBody(mode="shuffled")
    body_shuffled.fit_from_prior(prior, shuffle_seed=seed)

    cont_gc = run_continuous_gradcheck(body_adapted, seed=seed) if do_gradchecks else None
    if cont_gc is not None:
        _require(cont_gc["all_passed"], f"Continuous gradcheck failed on seed {seed}")

    ab_adapted = eval_continuous_parts_ab(body_adapted, spec, eps_high, eps_low)
    ab_untrained = eval_continuous_parts_ab(body_untrained, spec, eps_high, eps_low)
    ab_shuffled = eval_continuous_parts_ab(body_shuffled, spec, eps_high, eps_low)
    _require(ab_adapted["total_polish_violations"] == 0, f"Continuous polish violation (adapted) s={seed}")
    _require(ab_untrained["total_polish_violations"] == 0, f"Continuous polish violation (untrained) s={seed}")
    _require(ab_shuffled["total_polish_violations"] == 0, f"Continuous polish violation (shuffled) s={seed}")

    replay_meta = None
    if export_replay:
        replay_meta = export_d416_replay_jsonl(
            body_adapted, spec, eps_high, eps_low, REPLAY_PATH, seed=seed, episode_idx=0,
        )

    # --- Part C: 3-Geometry Capacity Decomposition on E_- and E_+ ---
    tables = {
        "E_minus": make_e_minus_table()[0],
        "E_plus": make_e_plus_table()[0],
    }
    splits = {g: make_task_split(tables[g], g, seed) for g in ("E_minus", "E_plus")}
    eps_c_map = {g: make_part_c_polarity_episodes(tables[g], g, seed) for g in ("E_minus", "E_plus")}

    part_c_runs: dict[str, dict[str, Any]] = {}
    lie_gcs: list[dict[str, Any]] = []

    for gname, arm in PART_C_CELLS:
        T = tables[gname]
        sp = splits[gname]
        tr = sp["train_pairs"]
        ho = sp["heldout_pairs"]
        y_tr = T[tr[:, 0], tr[:, 1]]
        y_ho = T[ho[:, 0], ho[:, 1]]
        hp = selected_hp[arm]
        lr_u = float(hp["lr_u"])
        lr_r = float(hp["lr_r"])
        tau = float(hp["tau"])
        n_sweeps = int(hp["n_sweeps"])

        t0 = time.time()
        m = ThreeGeometryLieOscillatorBody(arm, 32, seed=seed, tau=tau)
        for sw in range(1, n_sweeps + 1):
            m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
            if do_gradchecks and sw == NONSTAT_GC_SWEEP:
                lie_gcs.append(
                    run_lie_gradcheck(
                        m, "finite_beta_prod", f"mid_sw{NONSTAT_GC_SWEEP}_{gname}_{arm}_s{seed}",
                        n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                    )
                )
        t_adapt = time.time() - t0

        if do_gradchecks:
            lie_gcs.append(
                run_lie_gradcheck(
                    m, "finite_beta_prod", f"adapted_sw{n_sweeps}_{gname}_{arm}_s{seed}",
                    n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                )
            )
            lie_gcs.append(
                run_lie_gradcheck(
                    m, "ideal", f"adapted_sw{n_sweeps}_{gname}_{arm}_s{seed}",
                    n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                )
            )

        te = time.time()
        acc_tr = float(np.mean(m.predict(tr[:, 0], tr[:, 1]) == y_tr))
        acc_ho = float(np.mean(m.predict(ho[:, 0], ho[:, 1]) == y_ho))
        hom = compute_homomorphism_diagnostics(m, T, gname)
        part_c = m.eval_part_c_polarity(eps_c_map[gname], T, seed=seed)
        t_eval = time.time() - te

        mi = m.manifold_integrity()
        eval_res_max = float(max(m.eval_res_log)) if m.eval_res_log else 0.0
        _require(m.free_cap_hits == 0 and m.nudge_cap_hits == 0, f"Cap hits on {gname}/{arm}/s{seed}")
        _require(eval_res_max < EVAL_TOL, f"Eval residual too high on {gname}/{arm}/s{seed}: {eval_res_max}")
        _require(part_c["polish_violations"] == 0, f"E_plan polish violations on {gname}/{arm}/s{seed}")

        part_c_runs[f"{gname}__{arm}"] = {
            "seed": int(seed),
            "group": gname,
            "arm": arm,
            "mask_hex": sp["mask_hex"],
            "train_1hop_acc": acc_tr,
            "unseen_1hop_acc": acc_ho,
            "free_cap_hits": int(m.free_cap_hits),
            "nudge_cap_hits": int(m.nudge_cap_hits),
            "max_free_res": float(max(m.free_res_log)),
            "max_nudge_res": float(max(m.nudge_res_log)),
            "eval_res_max": eval_res_max,
            "manifold": mi,
            "homomorphism": hom,
            "part_c": part_c,
            "adapt_sec": round(t_adapt, 2),
            "eval_sec": round(t_eval, 2),
        }

    return {
        "seed": int(seed),
        "dish_psi_rad": float(spec["psi_rad"]),
        "dish_s_asym": float(spec["s_asym"]),
        "parts_ab": ab_adapted,
        "parts_ab_untrained_null": ab_untrained,
        "parts_ab_shuffled_null": ab_shuffled,
        "part_c_cells": part_c_runs,
        "continuous_gradcheck": cont_gc,
        "lie_gradchecks": lie_gcs,
        "replay_meta": replay_meta,
        "seed_runtime_sec": round(time.time() - t_seed, 2),
    }


def _worker_seed_entry(args_tuple: tuple[int, dict[str, Any], bool, bool]) -> dict[str, Any]:
    seed, sel_hp, do_gc, do_rep = args_tuple
    return run_single_seed_all_parts(seed, sel_hp, do_gradchecks=do_gc, export_replay=do_rep)


# =============================================================================
# Primary (Holm m=4) & Secondary (BH/BY) Contrast Evaluation
# =============================================================================

def compute_all_contrasts(seed_records: list[dict[str, Any]], seeds: list[int]) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    n = len(seeds)
    _require(len(seed_records) == n, "Seed record count mismatch")

    cc1_vals = []
    cc2_vals = []
    cc3_vals = []
    cc4_vals = []

    sec_map: dict[str, list[float]] = {
        "CC2s_ContSNR_Minus_Random_HighStakes": [],
        "CC2s_ContSNR_Minus_BareDelta_IDAcc": [],
        "CC2s_ContSNR_Minus_Random_IDAcc": [],
        "CC3s_Gate_Minus_AlwaysBlind_HighStakes": [],
        "CC3s_Gate_Minus_AlwaysProbe_LowStakes": [],
        "CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes": [],
        "CC4s_Eminus_SO8_Minus_SO4_PolarityViab": [],
        "CC4s_Eminus_SO8_Minus_SO4_PolarityID": [],
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityViab": [],
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityID": [],
        "CC4s_Eminus_Sp2_Minus_SO4_PolarityViab": [],
        "CC4s_Eplus_SO4_Minus_Sp2_PolarityViab": [],
    }

    null_map: dict[str, list[float]] = {
        "Untrained_CC1": [],
        "Untrained_CC2": [],
        "Untrained_CC3": [],
        "Shuffled_CC1": [],
        "Shuffled_CC2": [],
        "Shuffled_CC3": [],
    }

    for rec in seed_records:
        ab = rec["parts_ab"]
        hi = ab["high_stakes"]
        lo = ab["low_stakes"]
        cb = ab["combined"]

        cc1 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Blind_Rush"]["mean_viability"]
        cc2 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Cont_BareDelta_Curiosity"]["mean_viability"]
        cc3 = cb["CC3_Gate_Minus_BestFixed"]

        pc = rec["part_c_cells"]
        v_em_sp2 = pc["E_minus__Sp2_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
        v_em_so8 = pc["E_minus__SO8_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
        v_em_so4 = pc["E_minus__SO4_ch4"]["part_c"]["Curiosity_Probe"]["mean_viability"]
        v_ep_sp2 = pc["E_plus__Sp2_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
        v_ep_so8 = pc["E_plus__SO8_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
        v_ep_so4 = pc["E_plus__SO4_ch4"]["part_c"]["Curiosity_Probe"]["mean_viability"]

        id_em_so8 = pc["E_minus__SO8_ch2"]["part_c"]["polarity_id_acc_curiosity"]
        id_em_so4 = pc["E_minus__SO4_ch4"]["part_c"]["polarity_id_acc_curiosity"]
        id_ep_so8 = pc["E_plus__SO8_ch2"]["part_c"]["polarity_id_acc_curiosity"]
        id_ep_sp2 = pc["E_plus__Sp2_ch2"]["part_c"]["polarity_id_acc_curiosity"]

        d_em_so8_so4 = v_em_so8 - v_em_so4
        d_ep_so8_sp2 = v_ep_so8 - v_ep_sp2
        cc4 = min(d_em_so8_so4, d_ep_so8_sp2)

        cc1_vals.append(float(cc1))
        cc2_vals.append(float(cc2))
        cc3_vals.append(float(cc3))
        cc4_vals.append(float(cc4))

        sec_map["CC2s_ContSNR_Minus_Random_HighStakes"].append(
            float(hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Cont_Random_Probe"]["mean_viability"])
        )
        sec_map["CC2s_ContSNR_Minus_BareDelta_IDAcc"].append(
            float(hi["Cont_SNR_Curiosity"]["probe_id_acc"] - hi["Cont_BareDelta_Curiosity"]["probe_id_acc"])
        )
        sec_map["CC2s_ContSNR_Minus_Random_IDAcc"].append(
            float(hi["Cont_SNR_Curiosity"]["probe_id_acc"] - hi["Cont_Random_Probe"]["probe_id_acc"])
        )
        sec_map["CC3s_Gate_Minus_AlwaysBlind_HighStakes"].append(
            float(hi["Internal_qhat_Gate"]["mean_viability"] - hi["Blind_Rush"]["mean_viability"])
        )
        sec_map["CC3s_Gate_Minus_AlwaysProbe_LowStakes"].append(
            float(lo["Internal_qhat_Gate"]["mean_viability"] - lo["Cont_SNR_Curiosity"]["mean_viability"])
        )
        sec_map["CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes"].append(
            float(lo["Internal_qhat_Gate"]["mean_viability"] - lo["Naive_q1_Gate"]["mean_viability"])
        )
        sec_map["CC4s_Eminus_SO8_Minus_SO4_PolarityViab"].append(float(d_em_so8_so4))
        sec_map["CC4s_Eminus_SO8_Minus_SO4_PolarityID"].append(float(id_em_so8 - id_em_so4))
        sec_map["CC4s_Eplus_SO8_Minus_Sp2_PolarityViab"].append(float(d_ep_so8_sp2))
        sec_map["CC4s_Eplus_SO8_Minus_Sp2_PolarityID"].append(float(id_ep_so8 - id_ep_sp2))
        sec_map["CC4s_Eminus_Sp2_Minus_SO4_PolarityViab"].append(float(v_em_sp2 - v_em_so4))
        sec_map["CC4s_Eplus_SO4_Minus_Sp2_PolarityViab"].append(float(v_ep_so4 - v_ep_sp2))

        ab_u = rec["parts_ab_untrained_null"]
        ab_s = rec["parts_ab_shuffled_null"]
        null_map["Untrained_CC1"].append(float(ab_u["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"] - ab_u["high_stakes"]["Blind_Rush"]["mean_viability"]))
        null_map["Untrained_CC2"].append(float(ab_u["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"] - ab_u["high_stakes"]["Cont_BareDelta_Curiosity"]["mean_viability"]))
        null_map["Untrained_CC3"].append(float(ab_u["combined"]["CC3_Gate_Minus_BestFixed"]))
        null_map["Shuffled_CC1"].append(float(ab_s["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"] - ab_s["high_stakes"]["Blind_Rush"]["mean_viability"]))
        null_map["Shuffled_CC2"].append(float(ab_s["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"] - ab_s["high_stakes"]["Cont_BareDelta_Curiosity"]["mean_viability"]))
        null_map["Shuffled_CC3"].append(float(ab_s["combined"]["CC3_Gate_Minus_BestFixed"]))

    prim_diffs = {
        "CC1_ContSNR_Minus_Blind_HighStakes": cc1_vals,
        "CC2_ContSNR_Minus_BareDelta_HighStakes": cc2_vals,
        "CC3_PhaseBoundary_Gate_Minus_BestFixed": cc3_vals,
        "CC4_SO8_Joint_ObstructionBypass_MinMargin": cc4_vals,
    }
    prim_out = {k: summarize_paired_contrast(v, seeds) for k, v in prim_diffs.items()}
    holm_p = holm_adjust({k: prim_out[k]["dp_wilcoxon_p_two_sided"] for k in prim_out})
    for k in prim_out:
        prim_out[k]["holm_dp_wilcoxon_p_two_sided"] = holm_p[k]
        prim_out[k]["reject_holm_0_05"] = bool(holm_p[k] < 0.05)

    sec_out = {k: summarize_paired_contrast(v, seeds) for k, v in sec_map.items()}
    q_bh, q_by = bh_and_by_adjust({k: sec_out[k]["dp_wilcoxon_p_two_sided"] for k in sec_out})
    for k in sec_out:
        sec_out[k]["bh_fdr_q"] = q_bh[k]
        sec_out[k]["by_fdr_q"] = q_by[k]

    null_out = {k: summarize_paired_contrast(v, seeds) for k, v in null_map.items()}
    return prim_out, sec_out, null_out


def run_fresh_cohort() -> None:
    lock = verify_prereg_lock()
    start_utc = utc_now_iso()
    t_start = time.time()

    em_T, em_meta = make_e_minus_table()
    ep_T, ep_meta = make_e_plus_table()
    group_meta = {"E_minus": em_meta, "E_plus": ep_meta}

    # Init EP gradchecks for all 3 geometries at exact deployed tau
    lie_gradchecks: list[dict[str, Any]] = []
    for arm in ("Sp2_ch2", "SO8_ch2", "SO4_ch4"):
        tau = float(lock["selected_hyperparams"][arm]["tau"])
        m0 = ThreeGeometryLieOscillatorBody(arm, 32, seed=42, tau=tau)
        lie_gradchecks.append(run_lie_gradcheck(m0, "ideal", f"init_N32_{arm}_tied", n_dirs=10, seed=42))
        lie_gradchecks.append(run_lie_gradcheck(m0, "finite_beta_prod", f"init_N32_{arm}_tied", n_dirs=10, seed=42))
    for g in lie_gradchecks:
        _require(g["all_passed"], f"Init Lie gradcheck failed: {g['checkpoint']} ({g['regime']})")
    print(f"Init Lie gradchecks PASSED: {len(lie_gradchecks)}/{len(lie_gradchecks)} (all 3 geometries).", flush=True)

    # Warm Numba kernels in parent before launching 2 workers
    _spec0 = make_continuous_dish_spec(FRESH_SEEDS[0])
    _pr0 = make_prior_interactions(_spec0, FRESH_SEEDS[0])
    _b0 = ContinuousCuriosityDishBody("adapted")
    _b0.fit_from_prior(_pr0)
    _b0.synthesize_continuous_probes(np.zeros((2, 2), dtype=np.float64), use_snr=True)

    sel_hp = lock["selected_hyperparams"]
    tasks = [
        (int(s), sel_hp, bool(s == FRESH_SEEDS[0]), bool(s == FRESH_SEEDS[0]))
        for s in FRESH_SEEDS
    ]

    seed_records_by_seed: dict[int, dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for idx, rec in enumerate(ex.map(_worker_seed_entry, tasks), start=1):
            s = int(rec["seed"])
            seed_records_by_seed[s] = rec
            hi = rec["parts_ab"]["high_stakes"]
            cc1 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Blind_Rush"]["mean_viability"]
            cc2 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Cont_BareDelta_Curiosity"]["mean_viability"]
            cc3 = rec["parts_ab"]["combined"]["CC3_Gate_Minus_BestFixed"]
            pc = rec["part_c_cells"]
            cc4 = min(
                pc["E_minus__SO8_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
                - pc["E_minus__SO4_ch4"]["part_c"]["Curiosity_Probe"]["mean_viability"],
                pc["E_plus__SO8_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"]
                - pc["E_plus__Sp2_ch2"]["part_c"]["Curiosity_Probe"]["mean_viability"],
            )
            print(
                f"[{idx:2d}/{len(FRESH_SEEDS)}] seed={s} ({rec['seed_runtime_sec']:.1f}s) | "
                f"CC1={cc1:+.3f} CC2={cc2:+.3f} CC3={cc3:+.4f} CC4={cc4:+.3f}",
                flush=True,
            )

    # Strictly sort by FRESH_SEEDS order
    seed_records = [seed_records_by_seed[int(s)] for s in FRESH_SEEDS]

    cont_gradcheck = seed_records[0]["continuous_gradcheck"]
    _require(cont_gradcheck is not None and cont_gradcheck["all_passed"], "Missing/failed continuous gradcheck")
    lie_gradchecks.extend(seed_records[0]["lie_gradchecks"])
    for g in lie_gradchecks:
        _require(g["all_passed"], f"Lie gradcheck failed: {g['checkpoint']} ({g['regime']})")

    replay_meta = seed_records[0]["replay_meta"]
    _require(replay_meta is not None, "Missing replay export metadata on first fresh seed")
    adapter_check = validate_replay_with_d414_adapter(REPLAY_PATH)
    replay_meta["d414_adapter_validation"] = adapter_check

    # Strip duplicated gradchecks/replay_meta from per-seed raw entries to keep JSON lean
    clean_seeds = []
    for rec in seed_records:
        r_copy = {k: v for k, v in rec.items() if k not in ("continuous_gradcheck", "lie_gradchecks", "replay_meta")}
        clean_seeds.append(r_copy)

    prim_tests, sec_tests, null_tests = compute_all_contrasts(clean_seeds, FRESH_SEEDS)
    finish_utc = utc_now_iso()
    runtime_sec = round(time.time() - t_start, 2)

    payload = {
        "study": "d416_continuous_curiosity_probe",
        "start_utc": start_utc,
        "finish_utc": finish_utc,
        "runtime_sec": runtime_sec,
        "sys_flags_optimize": int(sys.flags.optimize),
        "libraries": library_versions(),
        "fresh_seeds": FRESH_SEEDS,
        "prereg_lock": lock,
        "group_algebra_verified": group_meta,
        "continuous_gradcheck": cont_gradcheck,
        "lie_gradchecks": lie_gradchecks,
        "replay_export": replay_meta,
        "primary_tests": prim_tests,
        "secondary_tests": sec_tests,
        "negative_control_tests": null_tests,
        "raw_seeds": clean_seeds,
    }
    with open(RESULTS_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"\nSaved {RESULTS_PATH} in {runtime_sec}s.")
    for k, v in prim_tests.items():
        print(
            f"  {k}: {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} "
            f"({v['n_pos']}/{v['n_neg']}/{v['n_zero']}) "
            f"exact_p={v['dp_wilcoxon_p_two_sided']:.3e} holm_p={v['holm_dp_wilcoxon_p_two_sided']:.3e} "
            f"reject={v['reject_holm_0_05']}"
        )


def verify_seed_determinism(seed: int) -> None:
    lock = verify_prereg_lock()
    _require(RESULTS_PATH.exists(), "results_d416.json must exist before --verify-seed!")
    res = json.load(open(RESULTS_PATH))
    _require(seed in res["fresh_seeds"], f"Seed {seed} not in fresh_seeds!")
    s_idx = res["fresh_seeds"].index(seed)

    rerun = run_single_seed_all_parts(
        seed=seed,
        selected_hp=lock["selected_hyperparams"],
        do_gradchecks=False,
        export_replay=False,
    )
    rerun_clean = {k: v for k, v in rerun.items() if k not in ("continuous_gradcheck", "lie_gradchecks", "replay_meta")}
    stored = res["raw_seeds"][s_idx]

    max_diff = 0.0
    checked_fields = 0

    def _cmp(a: Any, b: Any, path: str) -> None:
        nonlocal max_diff, checked_fields
        if isinstance(a, dict) and isinstance(b, dict):
            for k in a:
                if k in ("adapt_sec", "eval_sec", "seed_runtime_sec"):
                    continue
                _cmp(a[k], b[k], f"{path}.{k}")
        elif isinstance(a, list) and isinstance(b, list):
            _require(len(a) == len(b), f"List length mismatch at {path}")
            for i, (x, y) in enumerate(zip(a, b)):
                _cmp(x, y, f"{path}[{i}]")
        elif isinstance(a, bool) or isinstance(b, bool):
            _require(a == b, f"Bool mismatch at {path}: {a} != {b}")
            checked_fields += 1
        elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
            diff = abs(float(a) - float(b))
            if diff > max_diff:
                max_diff = diff
            checked_fields += 1
        else:
            _require(a == b, f"Value mismatch at {path}: {a} != {b}")
            checked_fields += 1

    _cmp(rerun_clean, stored, f"seed_{seed}")
    _require(max_diff == 0.0, f"Non-zero determinism diff on seed {seed}: {max_diff}")
    print(
        f"DETERMINISM PASS: seed={seed}, sys.flags.optimize={sys.flags.optimize}, "
        f"checked_fields={checked_fields}, max_abs_diff={max_diff:.1e}"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="d416 Continuous Curiosity Probe Confirmatory Runner")
    ap.add_argument("--lock", action="store_true", help="Create PREREG_LOCK.json locking all code & dev files")
    ap.add_argument("--run-fresh", action="store_true", help="Execute fresh seeds 41611-41630 against PREREG_LOCK.json")
    ap.add_argument("--verify-seed", type=int, default=None, help="Re-run one fresh seed and verify bit-exact parity")
    args = ap.parse_args()

    if args.lock:
        create_prereg_lock()
    elif args.run_fresh:
        run_fresh_cohort()
    elif args.verify_seed is not None:
        verify_seed_determinism(args.verify_seed)
    else:
        ap.print_help()
        raise SystemExit(2)


if __name__ == "__main__":
    main()

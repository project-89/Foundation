"""
Stage 2B (`d415_active_questioning_curiosity`):
Pre-Registered Confirmatory Runner for Pure-Physics Coupled-Oscillator Active Questioning,
Epistemic Curiosity, Spinor vs. Quotient Polarity Questioning Obstruction, Act-vs-Probe Phase
Boundary, and Multi-Step Noisy-Embedding Probe Horizon on Brand-New Fresh Disjoint Seeds
`701-720` (`n = 20`), STRICTLY `1` Single-Threaded CPU Process!

Pre-Registered Primary Holm-Bonferroni Family (`AQ1-AQ4`, `m = 4`, exact two-sided `2^20` DP Wilcoxon):
  - `AQ1_Curiosity_Minus_Blind_HighPenalty`:
      Net viability `Curiosity_Probe - Blind_Act` in high-penalty uncertain regime (`(1-p0)(R+L)=2.00 > 0.40`)
      on `E_- / Sp2_ch2_tied`.
  - `AQ2_Curiosity_Minus_Random_MatchedCost`:
      Net viability `Curiosity_Probe - Random_Probe` at strictly matched probe cost `c_probe = 0.40`
      on `E_- / Sp2_ch2_tied`.
  - `AQ3_Spinor_Minus_Quotient_PolarityViability`:
      Net viability `Sp2_ch2_tied - SO4_ch4_tied` on hidden central-sign commutator polarity ambiguity in `E_- = 2^{1+4}_-`.
  - `AQ4_ActVsProbe_PhaseBoundary_Interaction`:
      Interaction `(Curiosity_Probe - Blind_Act)_{high_penalty} - (Curiosity_Probe - Blind_Act)_{low_penalty}`
      on `E_- / Sp2_ch2_tied` (accompanied by secondary tests verifying `Act_vs_Probe_Gate` beats BOTH
      `Always_Probe` in low-penalty and `Always_Blind` in high-penalty).

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`; isolated `.numba_cache`.
  - Strict 1-thread env vars (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
  - ZERO bare `assert` statements anywhere (`_require(...)`, active under `-O`).
  - Freezes ALL 6 code + dev files INCLUDING `generate_report.py` into `PREREG_LOCK.json` strictly BEFORE fresh execution!
  - Records `sys.flags.optimize` in lock and results JSON.
  - Supports `--lock`, `--run-fresh`, and `--verify-seed 701` (`python3` vs `python3 -O` determinism check).
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import sys
import time
from pathlib import Path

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

from d415_engine import (  # noqa: E402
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
    ActiveQuestioningOscillatorBody,
    compute_homomorphism_diagnostics,
    export_curiosity_replay_jsonl,
    run_gradcheck_on_system,
)
from d415_tasks import (  # noqa: E402
    PART_A_HIGH_REGIME,
    PART_A_K_PROBES,
    PART_A_LOW_REGIME,
    PART_A_N_EPISODES,
    PART_A_NOISE_ETA,
    PART_A_PLAN_DEPTH,
    PART_B_K_PROBES,
    PART_B_N_EPISODES,
    PART_B_NOISE_ETA,
    PART_B_PLAN_DEPTH,
    PART_B_REGIME,
    PART_C_DEPTHS,
    PART_C_ETA_GRID,
    PART_C_N_TRIALS,
    PLANNING_GENERATORS,
    _require,
    file_sha256,
    make_e_minus_table,
    make_e_plus_table,
    make_part_a_episodes,
    make_part_b_polarity_episodes,
    make_part_c_horizon_suite,
    make_task_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_SWEEP_PATH = OUT_ROOT / "dev_sweep_d415.json"
RESULTS_PATH = OUT_ROOT / "results_d415.json"
REPLAY_PATH = OUT_ROOT / "artifacts" / "d415_curiosity_replay.jsonl"

DEV_SEEDS = [101, 102]
FRESH_SEEDS = list(range(701, 721))  # n = 20 brand-new fresh disjoint seeds!
NONSTAT_GC_SWEEP = 50

LOCKED_FILES = [
    "d415_tasks.py",
    "d415_engine.py",
    "dev_sweep_d415.py",
    "run_d415.py",
    "generate_report.py",
    "dev_sweep_d415.json",
]

# Exact fresh cell schedule: (group_name, arm)
FRESH_CELLS: list[tuple[str, str]] = [
    ("E_minus", "Sp2_ch2"),
    ("E_minus", "SO4_ch4"),
    ("E_plus",  "SO4_ch4"),
    ("E_plus",  "Sp2_ch2"),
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
    """
    Exact two-sided Wilcoxon signed-rank p-value via integer dynamic programming over `2 * midranks`
    (exact `2^n` sign-flip distribution, exact tie handling via average midranks, zero float ambiguity!).
    """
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


def summarize_paired_contrast(diffs: list[float], seeds: list[int], n_boot: int = 10000) -> dict:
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
    _require(DEV_SWEEP_PATH.exists(), "dev_sweep_d415.json must exist before creating PREREG_LOCK.json!")
    for fn in LOCKED_FILES:
        _require((OUT_ROOT / fn).exists(), f"Locked file missing before lock creation: {fn}")
    dev = json.load(open(DEV_SWEEP_PATH))
    _require(dev["dev_seeds"] == DEV_SEEDS, f"Dev seeds mismatch: {dev['dev_seeds']} != {DEV_SEEDS}")
    _require(set(DEV_SEEDS).isdisjoint(set(FRESH_SEEDS)), "Dev/fresh seed overlap!")

    # Unit-verify exact DP Wilcoxon against brute-force enumeration on n=10 with ties
    test_d = np.array([0.4, -0.2, 0.4, 0.9, -0.2, 0.7, 0.1, 0.5, -0.1, 0.3], dtype=np.float64)
    num_dp, den_dp, p_dp = exact_dp_wilcoxon_p(test_d)
    ranks = stats.rankdata(np.abs(test_d))
    obs_w = min(float(np.sum(ranks[test_d > 0])), float(np.sum(ranks[test_d < 0])))
    masks = ((np.arange(1 << len(test_d))[:, None] >> np.arange(len(test_d))) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_min = np.minimum(w_pos, float(np.sum(ranks)) - w_pos)
    num_bf = int(np.sum(w_min <= obs_w + 1e-12))
    _require(num_dp == num_bf and den_dp == (1 << len(test_d)), f"DP vs brute-force mismatch: {num_dp} vs {num_bf}")

    lock = {
        "study": "d415_active_questioning_curiosity",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "libraries": library_versions(),
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "fresh_cells": [{"group": g, "arm": a} for g, a in FRESH_CELLS],
        "selected_hyperparams": dev["selected"],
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
            "init_tau": float(dev["selected"]["Sp2_ch2"]["tau"]),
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
        "task_protocol": {
            "part_a": {
                "n_episodes": PART_A_N_EPISODES,
                "k_probes": PART_A_K_PROBES,
                "probe_composition": "4_uninformative_1_coset_1_antipodal_randomly_permuted",
                "plan_depth": PART_A_PLAN_DEPTH,
                "noise_eta_unit_sphere": PART_A_NOISE_ETA,
                "high_penalty_regime": PART_A_HIGH_REGIME,
                "low_penalty_regime": PART_A_LOW_REGIME,
            },
            "part_b": {
                "n_episodes": PART_B_N_EPISODES,
                "k_probes": PART_B_K_PROBES,
                "probe_composition": "4_commuting_2_anticommuting_2step_order_commutator_probes",
                "plan_depth": PART_B_PLAN_DEPTH,
                "noise_eta_unit_sphere": PART_B_NOISE_ETA,
                "regime": PART_B_REGIME,
            },
            "part_c": {
                "depths": list(PART_C_DEPTHS),
                "eta_grid": list(PART_C_ETA_GRID),
                "n_trials": PART_C_N_TRIALS,
                "mid_adaptation_checkpoint_sweep": NONSTAT_GC_SWEEP,
            },
        },
        "primary_family_holm_m4": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_plus_sign_test",
            "contrasts": [
                "AQ1_Curiosity_Minus_Blind_HighPenalty",
                "AQ2_Curiosity_Minus_Random_MatchedCost",
                "AQ3_Spinor_Minus_Quotient_PolarityViability",
                "AQ4_ActVsProbe_PhaseBoundary_Interaction",
            ],
        },
        "secondary_family_bh_by": [
            "AQ2s_Eminus_Sp2_ID_CuriosityMinusRandom",
            "AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset",
            "AQ3s_Eminus_PolarityID_Sp2MinusSO4",
            "AQ3s_Eminus_Qgap_Sp2MinusSO4",
            "AQ3s_Eminus_PlanAcc_Sp2MinusSO4",
            "AQ3s_Eplus_PolarityViab_SO4MinusSp2",
            "AQ3s_Eplus_PolarityID_SO4MinusSp2",
            "AQ3s_Full_FS_Crossover_PolarityViab",
            "AQ3s_Full_FS_Crossover_PolarityID",
            "AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty",
            "AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty",
            "AQ4s_Eminus_GateMinusAlwaysProbe_Combined",
            "AQ4s_Eminus_GateMinusAlwaysBlind_Combined",
            "AQ1s_Eplus_SO4_CuriosityMinusBlind_High",
            "AQ2s_Eplus_SO4_CuriosityMinusRandom_High",
            "AQ4s_Eplus_SO4_PhaseBoundaryInteraction",
            "AQ4s_Eplus_SO4_GateMinusAlwaysProbe_Low",
        ],
        "code_and_dev_sha256": compute_locked_hashes(),
    }
    with open(LOCK_PATH, "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2)
    print(f"Created {LOCK_PATH} (locked {len(LOCKED_FILES)} files; DP unit check passed).")


def verify_prereg_lock() -> dict:
    _require(LOCK_PATH.exists(), f"Missing {LOCK_PATH}! Run with --lock first.")
    lock = json.load(open(LOCK_PATH))
    _require(set(lock["dev_seeds"]).isdisjoint(set(lock["fresh_seeds"])), "Dev/fresh seeds NOT disjoint!")
    _require(lock["fresh_seeds"] == FRESH_SEEDS, "Fresh seeds mismatch vs lock!")
    got = compute_locked_hashes()
    for fn, expected in lock["code_and_dev_sha256"].items():
        _require(got.get(fn) == expected, f"Lock hash mismatch on {fn}: expected {expected}, got {got.get(fn)}")
    return lock


# =============================================================================
# Single-Seed Execution Core (Used by both --run-fresh and --verify-seed)
# =============================================================================

def run_single_seed(
    seed: int,
    lock: dict,
    tables: dict[str, np.ndarray],
    do_gradchecks: bool = False,
    export_replay: bool = False,
) -> tuple[dict[str, dict], list[dict], dict | None]:
    sel = lock["selected_hyperparams"]
    seed_runs: dict[str, dict] = {}
    gcs: list[dict] = []
    replay_meta: dict | None = None

    splits = {g: make_task_split(tables[g], g, seed) for g in ("E_minus", "E_plus")}
    eps_a_map = {g: make_part_a_episodes(tables[g], g, seed) for g in ("E_minus", "E_plus")}
    eps_b_map = {g: make_part_b_polarity_episodes(tables[g], g, seed) for g in ("E_minus", "E_plus")}
    suite_c_map = {g: make_part_c_horizon_suite(tables[g], g, seed) for g in ("E_minus", "E_plus")}

    for gname, arm in FRESH_CELLS:
        T = tables[gname]
        sp = splits[gname]
        tr = sp["train_pairs"]
        ho = sp["heldout_pairs"]
        y_tr = T[tr[:, 0], tr[:, 1]]
        y_ho = T[ho[:, 0], ho[:, 1]]
        hp = sel[arm]
        lr_u = float(hp["lr_u"])
        lr_r = float(hp["lr_r"])
        tau = float(hp["tau"])
        n_sweeps = int(hp["n_sweeps"])

        t0 = time.time()
        m = ActiveQuestioningOscillatorBody(arm, 32, seed=seed, tau=tau)
        part_c_mid50 = None

        for sw in range(1, n_sweeps + 1):
            m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
            if sw == NONSTAT_GC_SWEEP:
                if do_gradchecks:
                    gcs.append(
                        run_gradcheck_on_system(
                            m, "finite_beta_prod", f"mid_sw{NONSTAT_GC_SWEEP}_{gname}_{arm}_s{seed}",
                            n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                        )
                    )
                if gname == "E_minus" and arm == "Sp2_ch2":
                    part_c_mid50 = m.eval_part_c_horizon(suite_c_map[gname], T)

        t_adapt = time.time() - t0

        if do_gradchecks:
            gcs.append(
                run_gradcheck_on_system(
                    m, "finite_beta_prod", f"adapted_sw{n_sweeps}_{gname}_{arm}_s{seed}",
                    n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                )
            )
            gcs.append(
                run_gradcheck_on_system(
                    m, "ideal", f"adapted_sw{n_sweeps}_{gname}_{arm}_s{seed}",
                    n_dirs=10, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                )
            )

        te = time.time()
        acc_tr = float(np.mean(m.predict(tr[:, 0], tr[:, 1]) == y_tr))
        acc_ho = float(np.mean(m.predict(ho[:, 0], ho[:, 1]) == y_ho))
        hom = compute_homomorphism_diagnostics(m, T, gname)
        part_a = m.eval_part_a_curiosity(eps_a_map[gname], T, seed=seed)
        part_b = m.eval_part_b_polarity(eps_b_map[gname], T, seed=seed)
        part_c = m.eval_part_c_horizon(suite_c_map[gname], T)
        t_eval = time.time() - te

        if export_replay and gname == "E_minus" and arm == "Sp2_ch2":
            replay_meta = export_curiosity_replay_jsonl(
                m, eps_a_map[gname], T, REPLAY_PATH, episode_idx=0, seed=seed,
            )

        mi = m.manifold_integrity()
        eval_res_max = float(max(m.eval_res_log)) if m.eval_res_log else 0.0
        _require(m.free_cap_hits == 0 and m.nudge_cap_hits == 0, f"Cap hits on {gname}/{arm}/s{seed}")
        _require(eval_res_max < EVAL_TOL, f"Eval residual too high on {gname}/{arm}/s{seed}: {eval_res_max}")
        _require(part_a["polish_violations"] == 0 and part_b["polish_violations"] == 0, f"Polish violations on {gname}/{arm}/s{seed}")
        _require(part_c["lean_certified_errors"] == 0, f"Lean horizon violation on {gname}/{arm}/s{seed}!")
        if part_c_mid50 is not None:
            _require(part_c_mid50["lean_certified_errors"] == 0, f"Mid50 Lean horizon violation on s{seed}!")

        cell_key = f"{gname}__{arm}"
        seed_runs[cell_key] = {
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
            "part_a": part_a,
            "part_b": part_b,
            "part_c": part_c,
            "part_c_mid50": part_c_mid50,
            "adapt_sec": round(t_adapt, 2),
            "eval_sec": round(t_eval, 2),
        }
    return seed_runs, gcs, replay_meta


def compute_all_contrasts(raw_by_cell: dict[str, list[dict]], seeds: list[int]) -> tuple[dict, dict]:
    n = len(seeds)
    em_sp2 = raw_by_cell["E_minus__Sp2_ch2"]
    em_so4 = raw_by_cell["E_minus__SO4_ch4"]
    ep_so4 = raw_by_cell["E_plus__SO4_ch4"]
    ep_sp2 = raw_by_cell["E_plus__Sp2_ch2"]
    for arr in (em_sp2, em_so4, ep_so4, ep_sp2):
        _require(len(arr) == n, "Cell length mismatch")

    prim_diffs = {
        "AQ1_Curiosity_Minus_Blind_HighPenalty": [
            em_sp2[i]["part_a"]["high_penalty"]["cur_minus_blind"] for i in range(n)
        ],
        "AQ2_Curiosity_Minus_Random_MatchedCost": [
            em_sp2[i]["part_a"]["high_penalty"]["cur_minus_rand"] for i in range(n)
        ],
        "AQ3_Spinor_Minus_Quotient_PolarityViability": [
            em_sp2[i]["part_b"]["Curiosity_Probe"]["mean_viability"]
            - em_so4[i]["part_b"]["Curiosity_Probe"]["mean_viability"]
            for i in range(n)
        ],
        "AQ4_ActVsProbe_PhaseBoundary_Interaction": [
            em_sp2[i]["part_a"]["phase_boundary_interaction"] for i in range(n)
        ],
    }

    prim_out = {k: summarize_paired_contrast(v, seeds) for k, v in prim_diffs.items()}
    holm_p = holm_adjust({k: prim_out[k]["dp_wilcoxon_p_two_sided"] for k in prim_out})
    for k in prim_out:
        prim_out[k]["holm_dp_wilcoxon_p_two_sided"] = holm_p[k]
        prim_out[k]["reject_holm_0_05"] = bool(holm_p[k] < 0.05)

    sec_diffs = {
        "AQ2s_Eminus_Sp2_ID_CuriosityMinusRandom": [
            em_sp2[i]["part_a"]["id_acc_curiosity"] - em_sp2[i]["part_a"]["id_acc_random"]
            for i in range(n)
        ],
        "AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset": [
            em_sp2[i]["part_a"]["adv_noise_id_antipodal"] - em_sp2[i]["part_a"]["adv_noise_id_coset"]
            for i in range(n)
        ],
        "AQ3s_Eminus_PolarityID_Sp2MinusSO4": [
            em_sp2[i]["part_b"]["polarity_id_acc_curiosity"] - em_so4[i]["part_b"]["polarity_id_acc_curiosity"]
            for i in range(n)
        ],
        "AQ3s_Eminus_Qgap_Sp2MinusSO4": [
            em_sp2[i]["part_b"]["Q_commutator_gap"] - em_so4[i]["part_b"]["Q_commutator_gap"]
            for i in range(n)
        ],
        "AQ3s_Eminus_PlanAcc_Sp2MinusSO4": [
            em_sp2[i]["part_b"]["plan_acc_mean"] - em_so4[i]["part_b"]["plan_acc_mean"]
            for i in range(n)
        ],
        "AQ3s_Eplus_PolarityViab_SO4MinusSp2": [
            ep_so4[i]["part_b"]["Curiosity_Probe"]["mean_viability"]
            - ep_sp2[i]["part_b"]["Curiosity_Probe"]["mean_viability"]
            for i in range(n)
        ],
        "AQ3s_Eplus_PolarityID_SO4MinusSp2": [
            ep_so4[i]["part_b"]["polarity_id_acc_curiosity"] - ep_sp2[i]["part_b"]["polarity_id_acc_curiosity"]
            for i in range(n)
        ],
        "AQ3s_Full_FS_Crossover_PolarityViab": [
            (em_sp2[i]["part_b"]["Curiosity_Probe"]["mean_viability"] - em_so4[i]["part_b"]["Curiosity_Probe"]["mean_viability"])
            - (ep_sp2[i]["part_b"]["Curiosity_Probe"]["mean_viability"] - ep_so4[i]["part_b"]["Curiosity_Probe"]["mean_viability"])
            for i in range(n)
        ],
        "AQ3s_Full_FS_Crossover_PolarityID": [
            (em_sp2[i]["part_b"]["polarity_id_acc_curiosity"] - em_so4[i]["part_b"]["polarity_id_acc_curiosity"])
            - (ep_sp2[i]["part_b"]["polarity_id_acc_curiosity"] - ep_so4[i]["part_b"]["polarity_id_acc_curiosity"])
            for i in range(n)
        ],
        "AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty": [
            em_sp2[i]["part_a"]["low_penalty"]["gate_minus_always_probe"] for i in range(n)
        ],
        "AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty": [
            em_sp2[i]["part_a"]["high_penalty"]["gate_minus_always_blind"] for i in range(n)
        ],
        "AQ4s_Eminus_GateMinusAlwaysProbe_Combined": [
            0.5 * (em_sp2[i]["part_a"]["high_penalty"]["gate_minus_always_probe"]
                   + em_sp2[i]["part_a"]["low_penalty"]["gate_minus_always_probe"])
            for i in range(n)
        ],
        "AQ4s_Eminus_GateMinusAlwaysBlind_Combined": [
            0.5 * (em_sp2[i]["part_a"]["high_penalty"]["gate_minus_always_blind"]
                   + em_sp2[i]["part_a"]["low_penalty"]["gate_minus_always_blind"])
            for i in range(n)
        ],
        "AQ1s_Eplus_SO4_CuriosityMinusBlind_High": [
            ep_so4[i]["part_a"]["high_penalty"]["cur_minus_blind"] for i in range(n)
        ],
        "AQ2s_Eplus_SO4_CuriosityMinusRandom_High": [
            ep_so4[i]["part_a"]["high_penalty"]["cur_minus_rand"] for i in range(n)
        ],
        "AQ4s_Eplus_SO4_PhaseBoundaryInteraction": [
            ep_so4[i]["part_a"]["phase_boundary_interaction"] for i in range(n)
        ],
        "AQ4s_Eplus_SO4_GateMinusAlwaysProbe_Low": [
            ep_so4[i]["part_a"]["low_penalty"]["gate_minus_always_probe"] for i in range(n)
        ],
    }

    sec_out = {k: summarize_paired_contrast(v, seeds) for k, v in sec_diffs.items()}
    q_bh, q_by = bh_and_by_adjust({k: sec_out[k]["dp_wilcoxon_p_two_sided"] for k in sec_out})
    for k in sec_out:
        sec_out[k]["bh_fdr_q"] = q_bh[k]
        sec_out[k]["by_fdr_q"] = q_by[k]
    return prim_out, sec_out


def run_fresh_cohort() -> None:
    lock = verify_prereg_lock()
    start_utc = utc_now_iso()
    t_start = time.time()

    em_T, em_meta = make_e_minus_table()
    ep_T, ep_meta = make_e_plus_table()
    tables = {"E_minus": em_T, "E_plus": ep_T}
    group_meta = {"E_minus": em_meta, "E_plus": ep_meta}

    # Init EP gradchecks at exact deployed tau
    gradchecks: list[dict] = []
    for arm in ("Sp2_ch2", "SO4_ch4"):
        tau = float(lock["selected_hyperparams"][arm]["tau"])
        m0 = ActiveQuestioningOscillatorBody(arm, 32, seed=42, tau=tau)
        gradchecks.append(run_gradcheck_on_system(m0, "ideal", f"init_N32_{arm}_tied", n_dirs=10, seed=42))
        gradchecks.append(run_gradcheck_on_system(m0, "finite_beta_prod", f"init_N32_{arm}_tied", n_dirs=10, seed=42))
    for g in gradchecks:
        _require(g["all_passed"], f"Init gradcheck failed: {g['checkpoint']} ({g['regime']})")

    raw_by_cell: dict[str, list[dict]] = {f"{g}__{a}": [] for g, a in FRESH_CELLS}
    replay_meta = None

    for idx, s in enumerate(FRESH_SEEDS):
        ts = time.time()
        s_runs, s_gcs, r_meta = run_single_seed(
            seed=s,
            lock=lock,
            tables=tables,
            do_gradchecks=(s == FRESH_SEEDS[0]),
            export_replay=(s == FRESH_SEEDS[0]),
        )
        for ck, rec in s_runs.items():
            raw_by_cell[ck].append(rec)
        gradchecks.extend(s_gcs)
        if r_meta is not None:
            replay_meta = r_meta
        dt_s = time.time() - ts
        aq1 = s_runs["E_minus__Sp2_ch2"]["part_a"]["high_penalty"]["cur_minus_blind"]
        aq2 = s_runs["E_minus__Sp2_ch2"]["part_a"]["high_penalty"]["cur_minus_rand"]
        aq3 = (
            s_runs["E_minus__Sp2_ch2"]["part_b"]["Curiosity_Probe"]["mean_viability"]
            - s_runs["E_minus__SO4_ch4"]["part_b"]["Curiosity_Probe"]["mean_viability"]
        )
        aq4 = s_runs["E_minus__Sp2_ch2"]["part_a"]["phase_boundary_interaction"]
        print(
            f"[{idx + 1:2d}/{len(FRESH_SEEDS)}] seed={s} ({dt_s:.1f}s) | "
            f"AQ1={aq1:+.3f} AQ2={aq2:+.3f} AQ3={aq3:+.3f} AQ4={aq4:+.3f}",
            flush=True,
        )

    prim_tests, sec_tests = compute_all_contrasts(raw_by_cell, FRESH_SEEDS)
    finish_utc = utc_now_iso()
    runtime_sec = round(time.time() - t_start, 2)

    payload = {
        "study": "d415_active_questioning_curiosity",
        "start_utc": start_utc,
        "finish_utc": finish_utc,
        "runtime_sec": runtime_sec,
        "sys_flags_optimize": int(sys.flags.optimize),
        "libraries": library_versions(),
        "fresh_seeds": FRESH_SEEDS,
        "prereg_lock": lock,
        "group_algebra_verified": group_meta,
        "gradchecks": gradchecks,
        "replay_export": replay_meta,
        "primary_tests": prim_tests,
        "secondary_tests": sec_tests,
        "raw_runs": raw_by_cell,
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
    _require(RESULTS_PATH.exists(), "results_d415.json must exist before --verify-seed!")
    res = json.load(open(RESULTS_PATH))
    _require(seed in res["fresh_seeds"], f"Seed {seed} not in fresh_seeds!")
    s_idx = res["fresh_seeds"].index(seed)

    tables = {"E_minus": make_e_minus_table()[0], "E_plus": make_e_plus_table()[0]}
    rerun, _, _ = run_single_seed(seed=seed, lock=lock, tables=tables, do_gradchecks=False, export_replay=False)

    max_diff = 0.0
    checked_fields = 0

    def _cmp(a, b, path: str) -> None:
        nonlocal max_diff, checked_fields
        if isinstance(a, dict) and isinstance(b, dict):
            for k in a:
                if k in ("adapt_sec", "eval_sec"):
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

    for ck in rerun:
        _cmp(rerun[ck], res["raw_runs"][ck][s_idx], ck)

    _require(max_diff == 0.0, f"Non-zero determinism diff on seed {seed}: {max_diff}")
    print(
        f"DETERMINISM PASS: seed={seed}, sys.flags.optimize={sys.flags.optimize}, "
        f"checked_fields={checked_fields}, max_abs_diff={max_diff:.1e}"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="d415 Active Questioning & Epistemic Curiosity Confirmatory Runner")
    ap.add_argument("--lock", action="store_true", help="Create PREREG_LOCK.json locking all code & dev files")
    ap.add_argument("--run-fresh", action="store_true", help="Execute fresh seeds 701-720 against PREREG_LOCK.json")
    ap.add_argument("--verify-seed", type=int, default=None, help="Re-run one fresh seed and verify bit-exact match")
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

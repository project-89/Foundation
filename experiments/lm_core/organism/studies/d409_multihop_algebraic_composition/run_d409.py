"""
Wave 6 Track 6A (`d409_multihop_algebraic_composition`):
Pre-Registered Confirmatory Runner for Zero-Shot Multi-Hop Algebraic Composition (`M1-M3`) &
Internal Counterfactual Multi-Hop Planning (`M4`) on Brand-New Fresh Seeds `501-515` (`n = 15`),
STRICTLY `1` Single-Threaded CPU Process (ZERO multiprocessing!).

Pre-Registered Primary Holm-Bonferroni Family (`M1-M4`, `m = 4`, strictly two-sided exact tie-perm
with decimal rounding to 12 places + paired bootstrap 95% CIs + Student-t 95% CIs):
  - `M1_MultiHopCovering_SU2_vs_SO3pad1_2T_vs_S4`:
      [(mh(SU2_ch4) - mh(SO3pad1_ch4))_{2T}] - [(mh(SU2_ch4) - mh(SO3pad1_ch4))_{S_4}]
      Zero-shot silent continuous internal-state chaining mean across L in {3, 4, 6, 8} (D=16, 960 params!).
  - `M2_MultiHopFS_Sp2_vs_SO4_Eminus_vs_Eplus`:
      [(mh(Sp2_ch2) - mh(SO4_ch4))_{E_-}] - [(mh(Sp2_ch2) - mh(SO4_ch4))_{E_+}]
      Zero-shot silent continuous internal-state chaining mean across L in {3, 4, 6, 8} (D=16, W=512!).
  - `M3_MultiHopStructure_SO4_mean2TS4_minus_Q24`:
      0.5*(mh(SO4_ch4, 2T) + mh(SO4_ch4, S_4)) - mh(SO4_ch4, quasigroup_24)
      Algebraic-structure falsifier on left-associated multi-hop chains L in {3, 4, 6, 8}.
  - `M4_CounterfactualPlanning_SU2_vs_SO3pad1_2T_vs_S4`:
      [(da_plan(SU2_ch4) - da_plan(SO3pad1_ch4))_{2T}] - [(da_plan(SU2_ch4) - da_plan(SO3pad1_ch4))_{S_4}]
      Zero-shot depth-agnostic internal counterfactual multi-hop planning (external world OFF, 62 candidate
      plans l=1..5, macro-averaged across exact Cayley-graph depths d in {2, 3, 4}, 456 queries each!).

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)`, active under `-O`).
  - Records `sys_flags_optimize`, `start_utc`, `finish_utc`, `numpy`, `scipy`, `numba` versions.
  - Non-stationary mid-adaptation (sweep 100) AND final (sweep 600) EP gradchecks with explicit norms!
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

from d409_engine import (  # noqa: E402
    ALL_ARMS,
    ES32_ARMS,
    EVAL_MAX_STEPS,
    EVAL_TOL,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    GRADCHECK_STAT_NORM_THRESHOLD,
    OCT24_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    TRANSPORT_META,
    MultiHopLieTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from d409_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    MULTIHOP_N_WORDS,
    PLANNING_DEPTHS,
    PLANNING_GENERATORS,
    PLANNING_MAX_LEN,
    SCRAMBLE_LENGTHS,
    _require,
    central_quotient_coset_id,
    file_sha256,
    group_z_idx,
    latin_square_baseline,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_multihop_word_suite,
    make_planning_spec,
    make_quasigroup24_table,
    make_s4_table,
    make_shared_codebook,
    make_task_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_SWEEP_PATH = OUT_ROOT / "dev_sweep_d409.json"
RESULTS_PATH = OUT_ROOT / "results_d409.json"

DEV_SEEDS = [101, 102]
FRESH_SEEDS = list(range(501, 516))  # n = 15 brand-new fresh seeds, disjoint from all prior studies!
NONSTAT_GC_SWEEP = 100

LOCKED_FILES = [
    "d409_tasks.py",
    "d409_engine.py",
    "dev_sweep_d409.py",
    "run_d409.py",
    "dev_sweep_d409.json",
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def compute_locked_hashes() -> dict[str, str]:
    return {fn: file_sha256(OUT_ROOT / fn) for fn in LOCKED_FILES}


def library_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "numba": numba.__version__,
        "platform": platform.platform(),
    }


def create_prereg_lock() -> None:
    _require(DEV_SWEEP_PATH.exists(), "dev_sweep_d409.json must exist before creating PREREG_LOCK.json!")
    dev = json.load(open(DEV_SWEEP_PATH))
    _require(dev["dev_seeds"] == DEV_SEEDS, "dev_sweep_d409.json must only use dev seeds 101-102!")
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "d409_multihop_algebraic_composition_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "oct24_arms": OCT24_ARMS,
        "es32_arms": ES32_ARMS,
        "multihop_protocol": {
            "lengths": list(MULTIHOP_LENGTHS),
            "scramble_lengths": list(SCRAMBLE_LENGTHS),
            "n_words_per_length": int(MULTIHOP_N_WORDS),
            "non_identity_elements_only": True,
            "intermediate_settling": "silent_clamped_o0_physical_relaxation_with_M_id_T_gauge_return",
            "final_readout_settling": "full_coupled_a_b_o_EP_relaxation",
            "identity_identification": "uniquely_identified_from_heldin_1hop_pairs_alone",
        },
        "planning_protocol": {
            "generators": {k: list(v) for k, v in PLANNING_GENERATORS.items()},
            "depths": list(PLANNING_DEPTHS),
            "depth_agnostic_max_len": int(PLANNING_MAX_LEN),
            "n_candidate_plans_da": 62,
            "n_queries_per_group": 456,
            "external_world_access_during_rollout": False,
        },
        "gradcheck_thresholds": {
            "min_cosine": GRADCHECK_COS_THRESHOLD,
            "max_rel_err": GRADCHECK_REL_THRESHOLD,
            "stationary_zero_norm": GRADCHECK_STAT_NORM_THRESHOLD,
            "nonstationary_checkpoint_sweep": NONSTAT_GC_SWEEP,
        },
        "relaxation_protocol": {
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_free_steps": PROD_FREE_STEPS,
            "prod_nudge_steps": PROD_NUDGE_STEPS,
            "eval_tol": EVAL_TOL,
            "eval_max_steps": EVAL_MAX_STEPS,
            "gram_normalization": {
                "R": {k: v["gram_R"] for k, v in TRANSPORT_META.items()},
                "W": 1.0,
                "U": 1.0,
            },
        },
        "frozen_hyperparams": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seeds ({FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated word-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) AND paired bootstrap 95% percentile CI (10,000 resamples, fixed seed) plus median and IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected signed-rank permutation test with decimal rounding to 12 places (primary p); SciPy exact Wilcoxon also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (M1-M4) at family-wise alpha=0.05 (strictly two-sided)",
            "preregistered_verdict_rule": (
                "Evaluates four distinct zero-shot multi-hop algebraic composition & counterfactual planning hypotheses (M1-M4) "
                "under Holm-Bonferroni alpha=0.05 (two-sided): M1 tests the matched-width (D=16, 960 params) covering crossover "
                "(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4} on unseen multi-hop words L in {3,4,6,8}; M2 tests the matched-width "
                "(D=16, W=512) Frobenius-Schur crossover (Sp2 - SO4)_{E_-} - (Sp2 - SO4)_{E_+} on unseen multi-hop words L in {3,4,6,8}; "
                "M3 tests group structure vs a verified non-group order-24 Latin loop on multi-hop chains (SO4 on 0.5*(2T+S_4) - quasigroup_24); "
                "M4 tests zero-shot depth-agnostic internal counterfactual multi-hop planning crossover (SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4} "
                "across exact Cayley-graph depths d in {2,3,4}. Report exact Holm rejection status of each test individually (M1-M4)."
            ),
            "primary_hypotheses": [
                {
                    "id": "M1",
                    "name": "Zero-Shot Multi-Hop Covering Crossover (L in {3,4,6,8}): (SU2_ch4 - SO3pad1_ch4)_{2T} - (SU2_ch4 - SO3pad1_ch4)_{S_4}",
                    "formula": "[(mh(SU2_ch4) - mh(SO3pad1_ch4))_{2T}] - [(mh(SU2_ch4) - mh(SO3pad1_ch4))_{S_4}]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "M2",
                    "name": "Zero-Shot Multi-Hop Frobenius-Schur Crossover (L in {3,4,6,8}): (Sp2_ch2 - SO4_ch4)_{E_-} - (Sp2_ch2 - SO4_ch4)_{E_+}",
                    "formula": "[(mh(Sp2_ch2) - mh(SO4_ch4))_{E_-}] - [(mh(Sp2_ch2) - mh(SO4_ch4))_{E_+}]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "M3",
                    "name": "Algebraic-Structure Falsifier on Multi-Hop Chains (L in {3,4,6,8}): SO4_ch4 on 0.5*(2T + S_4) - quasigroup_24",
                    "formula": "0.5*(mh(SO4_ch4, 2T) + mh(SO4_ch4, S_4)) - mh(SO4_ch4, quasigroup_24)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "M4",
                    "name": "Zero-Shot Internal Counterfactual Multi-Hop Planning Crossover (d in {2,3,4}, depth-agnostic l=1..5): (SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}",
                    "formula": "[(da_plan(SU2_ch4) - da_plan(SO3pad1_ch4))_{2T}] - [(da_plan(SU2_ch4) - da_plan(SO3pad1_ch4))_{S_4}]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "M1 simple effects (2T: SU2 - SO3pad1; S_4: SO3pad1 - SU2), 2T multi-hop sgc / z-partner / A_4 coset contrasts, and per-length L=3,4,6,8 crossovers",
            "M2 simple effects (E_-: Sp2 - SO4; E_+: SO4 - Sp2), multi-hop sgc crossover, E_+ Sp2 1-hop vs multi-hop collapse (ho - mh), and per-length L=3,4,6,8 crossovers",
            "M3 native-arm vs quasigroup_24 (SU2 on 2T - Q24; SO3pad1 on S_4 - Q24) and SO4 on Q24 vs 1/24",
            "Causal mid-chain internal-state scramble drops (intact - mid_scramble on L in {4,6,8}) and gauge-connection necessity (silent - raw_no_gauge) across all matched arms",
            "Continuous silent vs o-live vs discrete decode-reencode chaining diagnostics",
            "M4 simple effects (2T: SU2 - SO3pad1; S_4: SO3pad1 - SU2), 2T planning z-partner rate, fixed-depth planning crossover, SO4 planning vs chance, and causal mid-rollout planning scramble drops",
            "Init, mid-adaptation non-stationary (sweep 100), and final (sweep 600) real-batch EP gradchecks with explicit norms across all arms",
        ],
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"Wrote PREREG_LOCK.json at {lock['locked_at_utc']}", flush=True)
    for fn, h in hashes.items():
        print(f"  {fn:26s}: {h}", flush=True)


def verify_prereg_lock() -> dict:
    _require(LOCK_PATH.exists(), "PREREG_LOCK.json missing! Run --create-lock first.")
    lock = json.load(open(LOCK_PATH))
    current = compute_locked_hashes()
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = current[fn]
        _require(got == expected, f"PREREG LOCK VIOLATION on {fn}: expected {expected}, got {got}!")
    return lock


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    arm_cfg: dict,
    seed: int,
    split_dict: dict,
    word_suite: dict[int, dict],
    plan_spec: dict | None = None,
    do_gradchecks: bool = False,
) -> tuple[dict, list[dict]]:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    g_tag = sum(ord(c) for c in group_name)
    sys_seed = int(seed) * 1000 + N * 100 + g_tag * 17
    system = MultiHopLieTransportSystem(
        arm=arm_cfg["arm"], codebook=codes, seed=sys_seed,
        n_symbols=N, beta=float(arm_cfg.get("beta", PROD_BETA)),
    )

    sweeps = int(arm_cfg["sweeps"])
    half_sw = sweeps // 2
    acc_mid = 0.0
    final_tr_step_acc = 0.0
    gcs: list[dict] = []
    b_real = (tr[:, 0], tr[:, 1], y_tr)

    for sw in range(1, sweeps + 1):
        final_tr_step_acc = system.adapt_step(
            tr[:, 0], tr[:, 1], y_tr,
            lr_W=float(arm_cfg["lr_W"]),
            lr_op=float(arm_cfg["lr_op"]),
            wd_W=float(arm_cfg["wd_W"]),
        )
        if do_gradchecks and sw == NONSTAT_GC_SWEEP:
            gcs.append(run_gradcheck_on_system(
                system, "finite_beta_prod", f"mid_sw{NONSTAT_GC_SWEEP}_{group_name}_s{seed}",
                n_dirs=10, seed=600, batch=b_real,
            ))
        if sw == half_sw:
            pm = system.predict(ho[:, 0], ho[:, 1], log_eval=False)
            acc_mid = float(np.mean(pm == y_ho))

    if do_gradchecks:
        gcs.append(run_gradcheck_on_system(
            system, "finite_beta_prod", f"adapted_sw{sweeps}_{group_name}_s{seed}",
            n_dirs=10, seed=601, batch=b_real,
        ))
        gcs.append(run_gradcheck_on_system(
            system, "ideal", f"adapted_sw{sweeps}_{group_name}_s{seed}",
            n_dirs=10, seed=601, batch=b_real,
        ))

    p_tr = system.predict(tr[:, 0], tr[:, 1], log_eval=True)
    p_ho = system.predict(ho[:, 0], ho[:, 1], log_eval=True)
    tr_c = int(np.sum(p_tr == y_tr)); tr_n = int(len(y_tr)); tr_acc = tr_c / float(tr_n)
    ho_c = int(np.sum(p_ho == y_ho)); ho_n = int(len(y_ho)); ho_acc = ho_c / float(ho_n)

    z_idx = group_z_idx(group_name)
    if z_idx is not None:
        z_partner_ho = table[z_idx, y_ho]
        ho_z_c = int(np.sum(p_ho == z_partner_ho))
        ho_z_rate = ho_z_c / float(ho_n)
        q_pred = central_quotient_coset_id(group_name, p_ho)
        q_true = central_quotient_coset_id(group_name, y_ho)
        ho_coset_c = int(np.sum(q_pred == q_true))
        ho_coset_acc = ho_coset_c / float(ho_n)
        ho_sgc = (ho_c / float(ho_coset_c)) if ho_coset_c > 0 else None
    else:
        ho_z_c, ho_z_rate, ho_coset_c, ho_coset_acc, ho_sgc = None, None, None, None, None

    # Zero-shot multi-hop continuous internal-state chaining + causal scramble & diagnostics
    id_sym = int(split_dict["identity_from_heldin"])
    mh_eval = system.eval_multihop_suite(word_suite, table, group_name, id_sym=id_sym)

    # Zero-shot internal counterfactual multi-hop planning (for 2T and S_4)
    plan_eval = (
        system.eval_counterfactual_planning(plan_spec, table, group_name, seed=seed, id_sym=id_sym)
        if plan_spec is not None
        else None
    )

    hom_diag = compute_homomorphism_diagnostics(system, table, group_name) if group_name != "quasigroup_24" else None
    mi = system.manifold_integrity()

    rec = {
        "seed": int(seed), "group": group_name, "arm": arm_cfg["arm"], "order": int(N),
        "split_type": split_dict["split_type"], "mask_hex": split_dict["mask_hex"],
        "identity_from_heldin": id_sym,
        "train_acc": float(tr_acc), "train_correct": int(tr_c), "train_total": int(tr_n),
        "ho_acc": float(ho_acc), "ho_acc_mid": float(acc_mid),
        "ho_correct": int(ho_c), "ho_total": int(ho_n),
        "ho_coset_acc": ho_coset_acc, "ho_sgc": ho_sgc,
        "ho_z_partner_count": ho_z_c, "ho_z_partner_rate": ho_z_rate,
        "multihop": mh_eval,
        "planning": plan_eval,
        "free_res": float(np.median(system.free_res_log)),
        "max_free_res": float(np.max(system.free_res_log)),
        "nudge_res": float(np.median(system.nudge_res_log)),
        "max_nudge_res": float(np.max(system.nudge_res_log)),
        "free_cap_hits": int(system.free_cap_hits),
        "nudge_cap_hits": int(system.nudge_cap_hits),
        "eval_res_max": float(max(max(system.eval_res_log), mh_eval["max_inter_res"], mh_eval["max_final_res"])),
        "eval_steps_max": int(max(max(system.eval_steps_log), mh_eval["max_eval_steps"])),
        "manifold": mi,
        "final_step_train_acc": float(final_tr_step_acc),
        "homomorphism": hom_diag,
    }
    return rec, gcs


# =============================================================================
# Seed-Level Statistics (Decimal-12 Tie-Perm + Paired Bootstrap 95% CI + Student-t)
# =============================================================================

def seed_level_ci(vals: np.ndarray, n_boot: int = 10000) -> dict:
    x = np.asarray(vals, dtype=np.float64)
    x = x[~np.isnan(x)]
    n = len(x)
    if n == 0:
        return {"n_seeds": 0, "mean": None, "sd": None, "median": None, "iqr": None, "min": None, "max": None,
                "t95_ci": None, "boot95_ci": None, "seed_values": []}
    mean = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if n > 1 else 0.0
    t_crit = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = t_crit * sd / np.sqrt(max(n, 1))
    q25, q75 = np.percentile(x, [25.0, 75.0])
    rng = np.random.default_rng(20261127)
    idx = rng.integers(0, n, size=(n_boot, n))
    bmeans = np.mean(x[idx], axis=1)
    b_lo, b_hi = np.percentile(bmeans, [2.5, 97.5])
    return {
        "n_seeds": int(n), "mean": mean, "sd": sd, "median": float(np.median(x)),
        "iqr": [float(q25), float(q75)], "min": float(np.min(x)), "max": float(np.max(x)),
        "t95_ci": [float(mean - half), float(mean + half)],
        "boot95_ci": [float(b_lo), float(b_hi)],
        "seed_values": [float(v) for v in x],
    }


def exact_tie_corrected_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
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


def paired_contrast(diffs: np.ndarray, seed_ids: list[int] | None = None) -> dict:
    raw = np.asarray(diffs, dtype=np.float64)
    sids = list(FRESH_SEEDS) if seed_ids is None else list(seed_ids)
    valid = ~np.isnan(raw)
    d = raw[valid]
    used_seeds = [int(sids[i]) for i in range(len(raw)) if valid[i]]
    d_r = np.round(d, 12)
    n = len(d)
    n_pos = int(np.sum(d_r > 0))
    n_neg = int(np.sum(d_r < 0))
    n_zero = int(np.sum(d_r == 0))
    nz = d_r[d_r != 0]
    if len(nz) == 0:
        w_two, p_two = 0.0, 1.0
    else:
        r_two = stats.wilcoxon(d_r, zero_method="wilcox", alternative="two-sided", method="exact")
        w_two, p_two = float(r_two.statistic), float(r_two.pvalue)
    perm_num, perm_den, perm_p = exact_tie_corrected_perm_p(d)
    ci = seed_level_ci(d)
    return {
        "n_seeds": int(n), "n_eff_nonzero": int(len(nz)),
        "used_seeds": used_seeds,
        "n_pos": n_pos, "n_neg": n_neg, "n_zero": n_zero,
        "mean_diff": ci["mean"], "sd_diff": ci["sd"],
        "median_diff": ci["median"], "iqr_diff": ci["iqr"],
        "t95_ci": ci["t95_ci"], "boot95_ci": ci["boot95_ci"],
        "wilcoxon_W": w_two, "wilcoxon_p_two_sided": p_two,
        "tie_perm_num": int(perm_num), "tie_perm_den": int(perm_den),
        "tie_perm_p_two_sided": float(perm_p),
        "seed_diffs": [float(v) for v in d],
    }


def apply_holm(tests: dict[str, dict], p_key: str, prefix: str, alpha: float = 0.05) -> None:
    keys = list(tests.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: tests[k][p_key])
    rmax = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, tests[k][p_key] * (m - rank))
        rmax = max(rmax, adj)
        tests[k][f"{prefix}_p_two_sided"] = float(rmax)
        tests[k][f"{prefix}_reject_005"] = bool(rmax < alpha)


def apply_bh_and_by(tests: dict[str, dict], p_key: str, bh_key: str, by_key: str) -> None:
    keys = list(tests.keys())
    m = len(keys)
    c_m = sum(1.0 / float(i) for i in range(1, m + 1))
    order = sorted(keys, key=lambda k: tests[k][p_key])
    q_bh = [0.0] * m
    q_by = [0.0] * m
    rmin_bh = 1.0
    rmin_by = 1.0
    for idx in range(m - 1, -1, -1):
        k = order[idx]
        p = tests[k][p_key]
        rmin_bh = min(rmin_bh, min(1.0, p * m / float(idx + 1)))
        rmin_by = min(rmin_by, min(1.0, p * m * c_m / float(idx + 1)))
        q_bh[idx] = rmin_bh
        q_by[idx] = rmin_by
    for idx, k in enumerate(order):
        tests[k][bh_key] = float(q_bh[idx])
        tests[k][by_key] = float(q_by[idx])


def _seed_vec(runs: list[dict], fn) -> np.ndarray:
    vals = []
    for s in FRESH_SEEDS:
        sr = [r for r in runs if r["seed"] == s]
        _require(len(sr) == 1, f"Expected 1 run for seed {s}, got {len(sr)}")
        v = fn(sr[0])
        vals.append(float("nan") if v is None else float(v))
    return np.array(vals, dtype=np.float64)


def run_fresh() -> None:
    lock_start = verify_prereg_lock()
    started_utc = utc_now_iso()
    _require(started_utc >= lock_start["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!")
    t0 = time.time()

    print("Precomputing algebraic tables, MILP splits, multi-hop word suites, and planning specs for fresh seeds 501-515...", flush=True)
    ts_sp = time.time()
    T2t, m2t = make_2t_table()
    Ts4, ms4 = make_s4_table()
    Tq24, mq24 = make_quasigroup24_table()
    Tep, mep = make_e_plus_table()
    Tem, mem = make_e_minus_table()
    tables = {"2T": T2t, "S_4": Ts4, "quasigroup_24": Tq24, "E_plus": Tep, "E_minus": Tem}
    plan_specs = {"2T": make_planning_spec(T2t, "2T"), "S_4": make_planning_spec(Ts4, "S_4")}

    precomputed_splits: dict[str, dict[int, dict]] = {g: {} for g in tables}
    precomputed_words: dict[str, dict[int, dict]] = {g: {} for g in tables}
    latin_summary: dict[str, dict] = {}
    for gname, tab in tables.items():
        masks, lfs, lus = set(), [], []
        for s in FRESH_SEEDS:
            sp = make_task_split(tab, gname, s)
            precomputed_splits[gname][s] = sp
            precomputed_words[gname][s] = make_multihop_word_suite(tab, gname, s)
            lb = latin_square_baseline(tab, sp["mask"])
            masks.add(sp["mask_hex"]); lfs.append(lb["latin_forced_acc"]); lus.append(lb["latin_uniform_cand_acc"])
        latin_summary[gname] = {
            "n_splits": len(FRESH_SEEDS), "unique_masks": len(masks),
            "latin_forced_mean": float(np.mean(lfs)), "latin_uniform_mean": float(np.mean(lus)),
        }
    print(f"Precomputed all 5 task splits & word suites in {time.time()-ts_sp:.1f}s!", flush=True)

    frozen = lock_start["frozen_hyperparams"]
    gradchecks: list[dict] = []
    param_counts: dict[str, dict] = {"N24": {}, "N32": {}}

    cb24_init = make_shared_codebook(42, 24)
    cb32_init = make_shared_codebook(42, 32)
    for arm in OCT24_ARMS:
        m24 = MultiHopLieTransportSystem(arm, cb24_init, seed=42, n_symbols=24, w_init_scale=0.25)
        param_counts["N24"][arm] = m24.param_counts()
        gradchecks.append(run_gradcheck_on_system(m24, "ideal", "init_N24", n_dirs=10, seed=42))
        gradchecks.append(run_gradcheck_on_system(m24, "finite_beta_prod", "init_N24", n_dirs=10, seed=42))
    for arm in ES32_ARMS:
        m32 = MultiHopLieTransportSystem(arm, cb32_init, seed=42, n_symbols=32, w_init_scale=0.25)
        param_counts["N32"][arm] = m32.param_counts()
        if arm == "Sp2_ch2":
            gradchecks.append(run_gradcheck_on_system(m32, "ideal", "init_N32", n_dirs=10, seed=42))
            gradchecks.append(run_gradcheck_on_system(m32, "finite_beta_prod", "init_N32", n_dirs=10, seed=42))

    raw_runs: dict[str, dict[str, list[dict]]] = {}

    def _run_block(suite_key: str, group_list: list[str], arm_list: list[str]) -> None:
        for gname in group_list:
            raw_runs.setdefault(gname, {})
            tab = tables[gname]
            pspec = plan_specs.get(gname, None)
            for arm in arm_list:
                tc = time.time()
                cfg = frozen[suite_key][arm]
                runs = []
                for s in FRESH_SEEDS:
                    is_gc = (s == FRESH_SEEDS[0] and gname != "quasigroup_24")
                    rec, gcs = run_single_episode(
                        tab, gname, cfg, s,
                        precomputed_splits[gname][s],
                        precomputed_words[gname][s],
                        plan_spec=pspec,
                        do_gradchecks=is_gc,
                    )
                    runs.append(rec)
                    gradchecks.extend(gcs)
                raw_runs[gname][arm] = runs
                m_ho = float(np.mean([r["ho_acc"] for r in runs]))
                m_mh = float(np.mean([r["multihop"]["mh_silent_mean"] for r in runs]))
                m_sc = float(np.mean([r["multihop"]["mh_mid_scramble_468_mean"] for r in runs]))
                caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
                pstr = (
                    f" da_plan={np.mean([r['planning']['da_plan_macro_acc'] for r in runs]):.3f}"
                    if pspec is not None
                    else ""
                )
                print(
                    f"[{suite_key}] {gname:13s} | {arm:11s} | 1hop_ho={m_ho:.3f} mh={m_mh:.3f} "
                    f"scr468={m_sc:.3f}{pstr} caps={caps} ({time.time()-tc:.1f}s)",
                    flush=True,
                )

    _run_block("oct24_ep", ["2T", "S_4", "quasigroup_24"], OCT24_ARMS)
    _run_block("es32_ep",  ["E_plus", "E_minus"], ES32_ARMS)

    lock_end = verify_prereg_lock()
    _require(lock_end == lock_start, "PREREG_LOCK changed during fresh run!")
    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid fresh timestamps")

    def V(grp: str, arm: str, fn) -> np.ndarray:
        return _seed_vec(raw_runs[grp][arm], fn)

    mh_fn = lambda r: r["multihop"]["mh_silent_mean"]
    pl_fn = lambda r: r["planning"]["da_plan_macro_acc"]

    # --- Pre-Registered Primary Holm-Bonferroni Family (M1-M4, m=4, strictly two-sided) ---
    primary_tests = {
        "M1_MultiHopCovering_SU2_vs_SO3pad1_2T_vs_S4": paired_contrast(
            (V("2T", "SU2_ch4", mh_fn) - V("2T", "SO3pad1_ch4", mh_fn))
            - (V("S_4", "SU2_ch4", mh_fn) - V("S_4", "SO3pad1_ch4", mh_fn))
        ),
        "M2_MultiHopFS_Sp2_vs_SO4_Eminus_vs_Eplus": paired_contrast(
            (V("E_minus", "Sp2_ch2", mh_fn) - V("E_minus", "SO4_ch4", mh_fn))
            - (V("E_plus", "Sp2_ch2", mh_fn) - V("E_plus", "SO4_ch4", mh_fn))
        ),
        "M3_MultiHopStructure_SO4_mean2TS4_minus_Q24": paired_contrast(
            0.5 * (V("2T", "SO4_ch4", mh_fn) + V("S_4", "SO4_ch4", mh_fn))
            - V("quasigroup_24", "SO4_ch4", mh_fn)
        ),
        "M4_CounterfactualPlanning_SU2_vs_SO3pad1_2T_vs_S4": paired_contrast(
            (V("2T", "SU2_ch4", pl_fn) - V("2T", "SO3pad1_ch4", pl_fn))
            - (V("S_4", "SU2_ch4", pl_fn) - V("S_4", "SO3pad1_ch4", pl_fn))
        ),
    }
    apply_holm(primary_tests, "tie_perm_p_two_sided", "holm_tie_perm", alpha=0.05)
    apply_holm(primary_tests, "wilcoxon_p_two_sided", "holm_wilcoxon", alpha=0.05)

    # --- Pre-Specified Secondary Contrasts (BH-FDR & arbitrary-dependence BY-FDR) ---
    secondary_tests = {
        # M1 breakdown & per-length crossovers
        "M1s_2T_SU2_vs_SO3pad1_mh": paired_contrast(V("2T", "SU2_ch4", mh_fn) - V("2T", "SO3pad1_ch4", mh_fn)),
        "M1s_S4_SO3pad1_vs_SU2_mh": paired_contrast(V("S_4", "SO3pad1_ch4", mh_fn) - V("S_4", "SU2_ch4", mh_fn)),
        "M1s_2T_SU2_vs_SO3pad1_mh_sgc": paired_contrast(
            V("2T", "SU2_ch4", lambda r: r["multihop"]["mh_sgc_mean"])
            - V("2T", "SO3pad1_ch4", lambda r: r["multihop"]["mh_sgc_mean"])
        ),
        "M1s_2T_SO3pad1_vs_SU2_mh_zpr": paired_contrast(
            V("2T", "SO3pad1_ch4", lambda r: r["multihop"]["mh_zpr_mean"])
            - V("2T", "SU2_ch4", lambda r: r["multihop"]["mh_zpr_mean"])
        ),
        "M1s_2T_SU2_vs_SO3pad1_mh_coset": paired_contrast(
            V("2T", "SU2_ch4", lambda r: r["multihop"]["mh_coset_mean"])
            - V("2T", "SO3pad1_ch4", lambda r: r["multihop"]["mh_coset_mean"])
        ),
        # M2 breakdown & 1-hop vs multi-hop non-homomorphic collapse
        "M2s_Eminus_Sp2_vs_SO4_mh": paired_contrast(V("E_minus", "Sp2_ch2", mh_fn) - V("E_minus", "SO4_ch4", mh_fn)),
        "M2s_Eplus_SO4_vs_Sp2_mh": paired_contrast(V("E_plus", "SO4_ch4", mh_fn) - V("E_plus", "Sp2_ch2", mh_fn)),
        "M2s_FS_Sp2_vs_SO4_mh_sgc_crossover": paired_contrast(
            (V("E_minus", "Sp2_ch2", lambda r: r["multihop"]["mh_sgc_mean"]) - V("E_minus", "SO4_ch4", lambda r: r["multihop"]["mh_sgc_mean"]))
            - (V("E_plus", "Sp2_ch2", lambda r: r["multihop"]["mh_sgc_mean"]) - V("E_plus", "SO4_ch4", lambda r: r["multihop"]["mh_sgc_mean"]))
        ),
        "M2s_Eplus_Sp2_1hop_minus_mh_collapse": paired_contrast(
            V("E_plus", "Sp2_ch2", lambda r: r["ho_acc"]) - V("E_plus", "Sp2_ch2", mh_fn)
        ),
        "M2s_Eminus_Sp2_1hop_minus_mh_drift": paired_contrast(
            V("E_minus", "Sp2_ch2", lambda r: r["ho_acc"]) - V("E_minus", "Sp2_ch2", mh_fn)
        ),
        # M3 native-arm & chance comparisons
        "M3s_SU2_2T_minus_Q24_mh": paired_contrast(V("2T", "SU2_ch4", mh_fn) - V("quasigroup_24", "SU2_ch4", mh_fn)),
        "M3s_SO3pad1_S4_minus_Q24_mh": paired_contrast(V("S_4", "SO3pad1_ch4", mh_fn) - V("quasigroup_24", "SO3pad1_ch4", mh_fn)),
        "M3s_SO4_Q24_mh_minus_chance24": paired_contrast(V("quasigroup_24", "SO4_ch4", mh_fn) - (1.0 / 24.0)),
        # Causal mid-chain internal-state scramble drops (L in {4,6,8}) & gauge-return necessity
        "C_ScrambleDrop_2T_SU2": paired_contrast(V("2T", "SU2_ch4", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop_S4_SO3pad1": paired_contrast(V("S_4", "SO3pad1_ch4", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop_2T_SO4": paired_contrast(V("2T", "SO4_ch4", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop_S4_SO4": paired_contrast(V("S_4", "SO4_ch4", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop_Eminus_Sp2": paired_contrast(V("E_minus", "Sp2_ch2", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop_Eplus_SO4": paired_contrast(V("E_plus", "SO4_ch4", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_GaugeReturn_Eminus_Sp2_silent_minus_raw": paired_contrast(
            V("E_minus", "Sp2_ch2", mh_fn) - V("E_minus", "Sp2_ch2", lambda r: r["multihop"]["mh_raw_no_gauge_mean"])
        ),
        "C_GaugeReturn_S4_SO3pad1_silent_minus_raw": paired_contrast(
            V("S_4", "SO3pad1_ch4", mh_fn) - V("S_4", "SO3pad1_ch4", lambda r: r["multihop"]["mh_raw_no_gauge_mean"])
        ),
        "C_Silent_minus_Discrete_Eminus_Sp2": paired_contrast(
            V("E_minus", "Sp2_ch2", mh_fn) - V("E_minus", "Sp2_ch2", lambda r: r["multihop"]["mh_discrete_mean"])
        ),
        "C_Silent_minus_OLive_Eminus_Sp2": paired_contrast(
            V("E_minus", "Sp2_ch2", mh_fn) - V("E_minus", "Sp2_ch2", lambda r: r["multihop"]["mh_olive_mean"])
        ),
        # M4 counterfactual planning breakdown & causal scramble falsifier
        "M4s_2T_SU2_vs_SO3pad1_da_plan": paired_contrast(V("2T", "SU2_ch4", pl_fn) - V("2T", "SO3pad1_ch4", pl_fn)),
        "M4s_S4_SO3pad1_vs_SU2_da_plan": paired_contrast(V("S_4", "SO3pad1_ch4", pl_fn) - V("S_4", "SU2_ch4", pl_fn)),
        "M4s_2T_SO3pad1_vs_SU2_da_plan_zpr": paired_contrast(
            V("2T", "SO3pad1_ch4", lambda r: r["planning"]["da_plan_zpr_macro"])
            - V("2T", "SU2_ch4", lambda r: r["planning"]["da_plan_zpr_macro"])
        ),
        "M4s_FixedDepth_SU2_vs_SO3pad1_2T_vs_S4": paired_contrast(
            (V("2T", "SU2_ch4", lambda r: r["planning"]["fixed_plan_macro_acc"]) - V("2T", "SO3pad1_ch4", lambda r: r["planning"]["fixed_plan_macro_acc"]))
            - (V("S_4", "SU2_ch4", lambda r: r["planning"]["fixed_plan_macro_acc"]) - V("S_4", "SO3pad1_ch4", lambda r: r["planning"]["fixed_plan_macro_acc"]))
        ),
        "M4s_PlanScrambleDrop_2T_SU2": paired_contrast(V("2T", "SU2_ch4", lambda r: r["planning"]["da_plan_scramble_drop"])),
        "M4s_PlanScrambleDrop_S4_SO3pad1": paired_contrast(V("S_4", "SO3pad1_ch4", lambda r: r["planning"]["da_plan_scramble_drop"])),
        "M4s_SO4_2T_da_plan_minus_chance": paired_contrast(
            V("2T", "SO4_ch4", pl_fn) - float(plan_specs["2T"]["da_chance_macro"])
        ),
        "M4s_SO4_S4_da_plan_minus_chance": paired_contrast(
            V("S_4", "SO4_ch4", pl_fn) - float(plan_specs["S_4"]["da_chance_macro"])
        ),
    }
    # Add per-length M1 and M2 crossovers
    for L in MULTIHOP_LENGTHS:
        sL = str(L)
        secondary_tests[f"M1s_L{L}_crossover"] = paired_contrast(
            (V("2T", "SU2_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"])
             - V("2T", "SO3pad1_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"]))
            - (V("S_4", "SU2_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"])
               - V("S_4", "SO3pad1_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"]))
        )
        secondary_tests[f"M2s_L{L}_crossover"] = paired_contrast(
            (V("E_minus", "Sp2_ch2", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"])
             - V("E_minus", "SO4_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"]))
            - (V("E_plus", "Sp2_ch2", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"])
               - V("E_plus", "SO4_ch4", lambda r, k=sL: r["multihop"]["per_L"][k]["silent"]["acc"]))
        )

    apply_bh_and_by(secondary_tests, "tie_perm_p_two_sided", "bh_fdr_q_tie_perm", "by_fdr_q_tie_perm")

    # Serialize compact planning spec metadata (omit large numpy arrays)
    plan_specs_meta = {
        g: {
            "group": ps["group"], "generators": ps["generators"], "diameter": ps["diameter"],
            "distance_histogram": ps["distance_histogram"],
            "n_candidate_plans_da": ps["n_candidate_plans_da"],
            "n_queries_by_d": ps["n_queries_by_d"],
            "n_queries_total_234": ps["n_queries_total_234"],
            "da_chance_by_d": ps["da_chance_by_d"],
            "da_chance_micro": ps["da_chance_micro"],
            "da_chance_macro": ps["da_chance_macro"],
            "fixed_chance_by_d": ps["fixed_chance_by_d"],
            "fixed_chance_macro": ps["fixed_chance_macro"],
        }
        for g, ps in plan_specs.items()
    }

    results = {
        "schema_version": "d409_multihop_algebraic_composition_results_v1",
        "start_utc": started_utc,
        "finish_utc": finished_utc,
        "sys_flags_optimize": int(sys.flags.optimize),
        "total_elapsed_sec": float(time.time() - t0),
        "library_versions": library_versions(),
        "group_algebra_verified": {"2T": m2t, "S_4": ms4, "quasigroup_24": mq24, "E_plus": mep, "E_minus": mem},
        "planning_specs_meta": plan_specs_meta,
        "prereg_lock": lock_start,
        "fresh_seeds": FRESH_SEEDS,
        "oct24_arms": OCT24_ARMS,
        "es32_arms": ES32_ARMS,
        "param_counts": param_counts,
        "latin_baselines": latin_summary,
        "gradchecks": gradchecks,
        "primary_tests": primary_tests,
        "secondary_tests": secondary_tests,
        "raw_runs": raw_runs,
    }
    with open(RESULTS_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n=== FRESH CONFIRMATORY COHORT COMPLETE in {results['total_elapsed_sec']:.1f}s ===", flush=True)
    for k, v in primary_tests.items():
        print(
            f"  {k:52s}: diff={v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} "
            f"boot95=[{v['boot95_ci'][0]:+.4f},{v['boot95_ci'][1]:+.4f}] "
            f"signs={v['n_pos']}/{v['n_neg']}/{v['n_zero']} "
            f"p={v['tie_perm_p_two_sided']:.6g} holm={v['holm_tie_perm_p_two_sided']:.6g} "
            f"rej={v['holm_tie_perm_reject_005']}",
            flush=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--create-lock", action="store_true")
    parser.add_argument("--run-fresh", action="store_true")
    args = parser.parse_args()
    if args.create_lock:
        create_prereg_lock()
    elif args.run_fresh:
        run_fresh()
    else:
        parser.error("Specify --create-lock or --run-fresh")


if __name__ == "__main__":
    main()

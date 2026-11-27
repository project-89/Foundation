"""
Stage 1A (`d412_harness_free_projective_planning`):
Pre-Registered Confirmatory Runner for Harness-Free Shared-Frame Multi-Hop Composition (`HF1-HF2`)
& Continuous Bidirectional Energy-Resonance Projective Planning (`HF3-HF4`) on Brand-New Fresh
Seeds `521-535` (`n = 15`, strictly disjoint from dev `101-102` and `d409`'s `501-515`),
STRICTLY `1` Single-Threaded CPU Process (ZERO multiprocessing!).

Pre-Registered Primary Holm-Bonferroni Family (`HF1-HF4`, `m = 4`, strictly two-sided exact tie-perm
with decimal rounding to 12 places + paired bootstrap 95% CIs + Student-t 95% CIs):
  - `HF1_GaugeHarnessRemoval_SharedMinusUntied_RawMH`:
      Mean across (Sp2_ch2/E_-, SO4_ch4/2T, SO4_ch4/S_4) of [raw_mh(tied) - raw_mh(untied)]
      on L in {3,4,6,8} with ZERO M(e)^T, ZERO vec_normalize, ZERO W, ZERO identity symbol e.
  - `HF2_HarnessFree_FS_Crossover_RawMH`:
      [(raw_mh(Sp2_ch2) - raw_mh(SO4_ch4))_{E_-}] - [(raw_mh(Sp2_ch2) - raw_mh(SO4_ch4))_{E_+}]
      under Shared-Frame physics on L in {3,4,6,8} (ZERO M(e)^T, ZERO vec_normalize).
  - `HF3_ResonancePlanning_R1_FS_Crossover`:
      [(R1_plan(Sp2_ch2) - R1_plan(SO4_ch4))_{E_-}] - [(R1_plan(Sp2_ch2) - R1_plan(SO4_ch4))_{E_+}]
      across d in {2,3,4} (K=4 gens, 4^d in {16,64,256} words) using R=1 single-trajectory continuous
      bidirectional energy-resonance settling (ZERO word enumeration, ZERO external argmin, ZERO replicas!).
  - `HF4_AlgebraicStructure_SO4_GroupsMinusQ24_RawMH_and_R1Plan`:
      0.5 * [0.5*(raw_mh(2T) + raw_mh(S_4)) - raw_mh(quasigroup_24)]
      + 0.5 * [0.5*(R1_plan(2T) + R1_plan(S_4)) - R1_plan(quasigroup_24)] on Shared-Frame SO4_ch4.

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)`, active under `-O`).
  - Freezes ALL code files INCLUDING `generate_report.py` into `PREREG_LOCK.json` prior to fresh execution!
  - Supports `--verify-seed 521` for deterministic re-execution checks (`python3` vs `python3 -O`).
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

from d412_engine import (  # noqa: E402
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
    PLAN_MULTI_REP,
    PLAN_N_POLISH,
    PLAN_N_STEPS,
    PLAN_T_HI,
    PLAN_T_LO,
    PLAN_X_INIT_SCALE,
    PLAN_Z_INIT_SCALE,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    TRANSPORT_META,
    SharedFrameLieTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from d412_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    MULTIHOP_N_WORDS,
    PLANNING_DEPTHS,
    PLANNING_GENERATORS,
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
    make_task_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_SWEEP_PATH = OUT_ROOT / "dev_sweep_d412.json"
RESULTS_PATH = OUT_ROOT / "results_d412.json"

DEV_SEEDS = [101, 102]
FRESH_SEEDS = list(range(521, 536))  # n = 15 brand-new fresh seeds, disjoint from dev & d409 (501-515)!
NONSTAT_GC_SWEEP = 50

LOCKED_FILES = [
    "d412_tasks.py",
    "d412_engine.py",
    "dev_sweep_d412.py",
    "run_d412.py",
    "generate_report.py",
    "dev_sweep_d412.json",
]

# Exact fresh cell schedule: (suite_key, group_name, arm_key, do_planning)
FRESH_CELLS: list[tuple[str, str, str, bool]] = [
    ("es32",  "E_minus",       "Sp2_ch2_tied",   True),
    ("es32",  "E_minus",       "SO4_ch4_tied",   True),
    ("es32",  "E_minus",       "Sp2_ch2_untied", False),
    ("es32",  "E_plus",        "Sp2_ch2_tied",   True),
    ("es32",  "E_plus",        "SO4_ch4_tied",   True),
    ("oct24", "2T",            "SO4_ch4_tied",   True),
    ("oct24", "2T",            "SO4_ch4_untied", False),
    ("oct24", "S_4",           "SO4_ch4_tied",   True),
    ("oct24", "S_4",           "SO4_ch4_untied", False),
    ("oct24", "quasigroup_24", "SO4_ch4_tied",   True),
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
    _require(DEV_SWEEP_PATH.exists(), "dev_sweep_d412.json must exist before creating PREREG_LOCK.json!")
    for fn in LOCKED_FILES:
        _require((OUT_ROOT / fn).exists(), f"Locked file missing before lock creation: {fn}")
    dev = json.load(open(DEV_SWEEP_PATH))
    _require(dev["dev_seeds"] == DEV_SEEDS, "dev_sweep_d412.json must only use dev seeds 101-102!")
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "d412_harness_free_projective_planning_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "fresh_cells": [
            {"suite": s, "group": g, "arm_key": a, "do_planning": p}
            for s, g, a, p in FRESH_CELLS
        ],
        "multihop_protocol": {
            "lengths": list(MULTIHOP_LENGTHS),
            "scramble_lengths": list(SCRAMBLE_LENGTHS),
            "n_words_per_length": int(MULTIHOP_N_WORDS),
            "non_identity_elements_only": True,
            "primary_chaining": "raw_unnormalized_gauge_free_direct_b_to_u_ZERO_M_id_T_ZERO_vec_normalize_ZERO_e",
            "readout": "tied_shared_frame_inner_product_argmax_b_dot_U",
            "unseen_hop_stratification": True,
        },
        "planning_protocol": {
            "generators": {k: list(v) for k, v in PLANNING_GENERATORS.items()},
            "depths": list(PLANNING_DEPTHS),
            "primary_mode": "R1_single_deterministic_continuous_bidirectional_resonance_ODE_ZERO_replicas_ZERO_word_enum",
            "causal_ablations": ["R1_goalOFF (lam_goal=0)", "R1_bwdOFF (bwd_on=False, lam_goal>0 on x_d)"],
            "multi_replica_secondary": {
                "n_rep": int(PLAN_MULTI_REP),
                "selection_criterion": "lowest_physical_E_plan",
                "matched_budget_control": "R4_rand_energy (4 uniform random words scored by exact physical energy)",
            },
            "annealing_schedule": {
                "lam_goal": PLAN_LAM_GOAL, "n_steps": PLAN_N_STEPS, "n_polish": PLAN_N_POLISH,
                "T_hi": PLAN_T_HI, "T_lo": PLAN_T_LO, "gamma_max": PLAN_GAMMA_MAX,
                "kappa_well": PLAN_KAPPA_WELL, "dt_x": PLAN_DT_X, "dt_z": PLAN_DT_Z,
                "x_init_scale": PLAN_X_INIT_SCALE, "z_init_scale": PLAN_Z_INIT_SCALE,
            },
        },
        "gradcheck_thresholds": {
            "min_cosine": GRADCHECK_COS_THRESHOLD,
            "max_rel_err": GRADCHECK_REL_THRESHOLD,
            "stationary_zero_norm": GRADCHECK_STAT_NORM_THRESHOLD,
            "nonstationary_checkpoint_sweep": NONSTAT_GC_SWEEP,
        },
        "relaxation_protocol": {
            "prod_beta": PROD_BETA, "prod_tol": PROD_TOL,
            "prod_free_steps": PROD_FREE_STEPS, "prod_nudge_steps": PROD_NUDGE_STEPS,
            "eval_tol": EVAL_TOL, "eval_max_steps": EVAL_MAX_STEPS,
            "gram_normalization": {"R": {k: v["gram_R"] for k, v in TRANSPORT_META.items()}, "U": 1.0},
        },
        "frozen_hyperparams": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seeds ({FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated word-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) AND paired bootstrap 95% percentile CI (10,000 resamples, fixed seed) plus median and IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected signed-rank permutation test with decimal rounding to 12 places (primary p); SciPy exact Wilcoxon also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (HF1-HF4) at family-wise alpha=0.05 (strictly two-sided)",
            "primary_hypotheses": [
                {
                    "id": "HF1",
                    "key": "HF1_GaugeHarnessRemoval_SharedMinusUntied_RawMH",
                    "name": "Gauge-Harness Removal (Shared-Frame vs. Untied Raw Unnormalized Multi-Hop, L in {3,4,6,8}, ZERO M(e)^T)",
                    "formula": "mean_{c in {(E_-,Sp2),(2T,SO4),(S_4,SO4)}} [raw_mh(tied, c) - raw_mh(untied, c)]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "HF2",
                    "key": "HF2_HarnessFree_FS_Crossover_RawMH",
                    "name": "Harness-Free Multi-Hop Frobenius-Schur Crossover (L in {3,4,6,8}, ZERO M(e)^T, Shared-Frame)",
                    "formula": "[(raw_mh(Sp2) - raw_mh(SO4))_{E_-}] - [(raw_mh(Sp2) - raw_mh(SO4))_{E_+}]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "HF3",
                    "key": "HF3_ResonancePlanning_R1_FS_Crossover",
                    "name": "Single-Trajectory (R=1) Bidirectional Energy-Resonance Planning Frobenius-Schur Crossover (d in {2,3,4}, K=4, ZERO Word Enumeration)",
                    "formula": "[(R1_plan(Sp2) - R1_plan(SO4))_{E_-}] - [(R1_plan(Sp2) - R1_plan(SO4))_{E_+}]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "HF4",
                    "key": "HF4_AlgebraicStructure_SO4_GroupsMinusQ24_RawMH_and_R1Plan",
                    "name": "Algebraic-Structure Negative Control on Shared-Frame SO4_ch4: Groups (2T, S_4) minus Non-Group Loop (quasigroup_24) across Raw Multi-Hop & R=1 Resonance Planning",
                    "formula": "0.5*[0.5*(raw_mh(2T)+raw_mh(S_4)) - raw_mh(Q24)] + 0.5*[0.5*(R1(2T)+R1(S_4)) - R1(Q24)]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "HF1 per-arm raw multi-hop gains (Sp2/E_-, SO4/2T, SO4/S_4), emergent ||M(e)-I|| reduction, untied M(e)^T recovery, and raw_unnorm vs raw_norm equivalence",
            "HF2 simple effects (E_-: Sp2-SO4; E_+: SO4-Sp2), per-length L=3,4,6,8 crossovers, L=8 unseen-hop-only crossover, and E_+/Sp2 1-hop vs multi-hop collapse",
            "HF3 simple effects (E_-: Sp2-SO4; E_+: SO4-Sp2), R1_on vs R1_goalOFF on all 4 matched arms, R1_on vs R1_bwdOFF (backward-wave causal ablation) on all 4 matched arms + Q24, R4_on FS crossover, and R4_on minus matched-budget R4_rand_energy across all 4 matched arms",
            "HF4 separate components (raw_mh alone, R1_on alone, R4_on alone, R1_bwd_gain alone) and causal mid-chain state-scramble drops (L in {4,6,8}) on all 4 matched arms",
            "Complete init (all 5 arm x order x tied specs), mid-adaptation (sw100), and final adapted EP gradchecks with explicit norms",
        ],
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"Wrote PREREG_LOCK.json at {lock['locked_at_utc']} ({len(hashes)} locked files)", flush=True)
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
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    g_tag = sum(ord(c) for c in group_name)
    sys_seed = int(seed) * 1000 + N * 100 + g_tag * 17
    system = SharedFrameLieTransportSystem(
        arm=arm_cfg["arm"], n_symbols=N, seed=sys_seed,
        tied=bool(arm_cfg["tied"]), tau=float(arm_cfg["tau"]),
        beta=float(arm_cfg.get("beta", PROD_BETA)),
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
            lr_u=float(arm_cfg["lr_u"]),
            lr_r=float(arm_cfg["lr_r"]),
        )
        if do_gradchecks and sw == NONSTAT_GC_SWEEP:
            gcs.append(run_gradcheck_on_system(
                system, "finite_beta_prod", f"mid_sw{NONSTAT_GC_SWEEP}_{group_name}_{arm_cfg['arm_key']}_s{seed}",
                n_dirs=10, seed=600, batch=b_real,
            ))
        if sw == half_sw:
            pm = system.predict(ho[:, 0], ho[:, 1], log_eval=False)
            acc_mid = float(np.mean(pm == y_ho))

    if do_gradchecks:
        gcs.append(run_gradcheck_on_system(
            system, "finite_beta_prod", f"adapted_sw{sweeps}_{group_name}_{arm_cfg['arm_key']}_s{seed}",
            n_dirs=10, seed=601, batch=b_real,
        ))
        gcs.append(run_gradcheck_on_system(
            system, "ideal", f"adapted_sw{sweeps}_{group_name}_{arm_cfg['arm_key']}_s{seed}",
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

    id_sym_diag = int(split_dict["identity_from_heldin"])
    mh_eval = system.eval_multihop_suite(
        word_suite, table, group_name, heldout_mask=split_dict["mask"], id_sym_diag=id_sym_diag,
    )
    plan_eval = (
        system.eval_resonance_planning(plan_spec, table, group_name, seed=seed)
        if (plan_spec is not None and bool(arm_cfg["tied"]))
        else None
    )
    hom_diag = compute_homomorphism_diagnostics(system, table, group_name) if group_name != "quasigroup_24" else None
    mi = system.manifold_integrity()

    rec = {
        "seed": int(seed), "group": group_name, "arm": arm_cfg["arm"],
        "arm_key": arm_cfg["arm_key"], "tied": bool(arm_cfg["tied"]), "order": int(N),
        "split_type": split_dict["split_type"], "mask_hex": split_dict["mask_hex"],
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
        "eval_res_max": float(max(max(system.eval_res_log), mh_eval["max_mh_res"])),
        "eval_steps_max": int(max(max(system.eval_steps_log), mh_eval["max_mh_steps"])),
        "manifold": mi,
        "final_step_train_acc": float(final_tr_step_acc),
        "homomorphism": hom_diag,
    }
    return rec, gcs


# =============================================================================
# Seed-Level Statistics (Exact 2^15 Tie-Perm + Paired Bootstrap 95% CI + Student-t)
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


def run_verify_seed(seed: int) -> None:
    """Deterministic re-execution check for one fresh seed (`E_minus / Sp2_ch2_tied` + `2T / SO4_ch4_tied`) vs results_d412.json."""
    _require(RESULTS_PATH.exists(), "results_d412.json must exist for --verify-seed!")
    lock = verify_prereg_lock()
    res = json.load(open(RESULTS_PATH))
    frozen = lock["frozen_hyperparams"]
    Tem, _ = make_e_minus_table()
    T2t, _ = make_2t_table()

    for suite, gname, arm_key, tab in [
        ("es32", "E_minus", "Sp2_ch2_tied", Tem),
        ("oct24", "2T", "SO4_ch4_tied", T2t),
    ]:
        sp = make_task_split(tab, gname, seed)
        ws = make_multihop_word_suite(tab, gname, seed)
        ps = make_planning_spec(tab, gname)
        rec, _ = run_single_episode(tab, gname, frozen[suite][arm_key], seed, sp, ws, plan_spec=ps, do_gradchecks=False)
        ref = [r for r in res["raw_runs"][gname][arm_key] if r["seed"] == seed][0]
        diffs = {
            "ho_acc": abs(rec["ho_acc"] - ref["ho_acc"]),
            "mh_raw_mean": abs(rec["multihop"]["mh_raw_mean"] - ref["multihop"]["mh_raw_mean"]),
            "R1_macro_acc": abs(rec["planning"]["R1_macro_acc"] - ref["planning"]["R1_macro_acc"]),
            "R1_bwdOFF": abs(rec["planning"]["R1_bwdOFF_macro_acc"] - ref["planning"]["R1_bwdOFF_macro_acc"]),
            "R4_macro_acc": abs(rec["planning"]["R4_macro_acc"] - ref["planning"]["R4_macro_acc"]),
            "R4_rand_energy": abs(rec["planning"]["R4_rand_energy_macro_acc"] - ref["planning"]["R4_rand_energy_macro_acc"]),
            "eval_res_max": abs(rec["eval_res_max"] - ref["eval_res_max"]),
        }
        max_d = max(diffs.values())
        print(
            f"VERIFY_SEED={seed} opt={sys.flags.optimize} {gname}/{arm_key}: "
            f"max_abs_diff={max_d:.3e} (ho={rec['ho_acc']:.6f} mh={rec['multihop']['mh_raw_mean']:.6f} "
            f"R1={rec['planning']['R1_macro_acc']:.6f} R4={rec['planning']['R4_macro_acc']:.6f})",
            flush=True,
        )
        _require(max_d == 0.0, f"Bit-exact determinism mismatch on seed {seed} {gname}/{arm_key}: {diffs}")
    print(f"SEED_{seed}_BIT_EXACT_MATCH=YES (sys.flags.optimize={sys.flags.optimize})", flush=True)


def run_fresh() -> None:
    lock_start = verify_prereg_lock()
    started_utc = utc_now_iso()
    _require(started_utc >= lock_start["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!")
    t0 = time.time()

    print("Precomputing algebraic tables, MILP splits, multi-hop word suites, and planning specs for fresh seeds 521-535...", flush=True)
    ts_sp = time.time()
    T2t, m2t = make_2t_table()
    Ts4, ms4 = make_s4_table()
    Tq24, mq24 = make_quasigroup24_table()
    Tep, mep = make_e_plus_table()
    Tem, mem = make_e_minus_table()
    tables = {"2T": T2t, "S_4": Ts4, "quasigroup_24": Tq24, "E_plus": Tep, "E_minus": Tem}
    plan_specs = {g: make_planning_spec(tab, g) for g, tab in tables.items()}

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
    print(f"Precomputed all 5 task splits, word suites & planning specs in {time.time()-ts_sp:.1f}s!", flush=True)

    frozen = lock_start["frozen_hyperparams"]
    gradchecks: list[dict] = []
    param_counts: dict[str, dict] = {}

    # Complete init gradchecks across ALL 5 arm x order x tied specs (ideal + finite_beta_prod = 10 checks)
    for arm, N, tied in [
        ("Sp2_ch2", 32, True),
        ("Sp2_ch2", 32, False),
        ("SO4_ch4", 32, True),
        ("SO4_ch4", 24, True),
        ("SO4_ch4", 24, False),
    ]:
        key = f"N{N}_{arm}_{'tied' if tied else 'untied'}"
        m_init = SharedFrameLieTransportSystem(arm, N, seed=42, tied=tied, tau=2.5)
        param_counts[key] = m_init.param_counts()
        gradchecks.append(run_gradcheck_on_system(m_init, "ideal", f"init_{key}", n_dirs=10, seed=42))
        gradchecks.append(run_gradcheck_on_system(m_init, "finite_beta_prod", f"init_{key}", n_dirs=10, seed=42))

    raw_runs: dict[str, dict[str, list[dict]]] = {}
    for suite_key, gname, arm_key, do_plan in FRESH_CELLS:
        raw_runs.setdefault(gname, {})
        tc = time.time()
        tab = tables[gname]
        cfg = frozen[suite_key][arm_key]
        pspec = plan_specs[gname] if do_plan else None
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
        raw_runs[gname][arm_key] = runs
        m_ho = float(np.mean([r["ho_acc"] for r in runs]))
        m_mh = float(np.mean([r["multihop"]["mh_raw_mean"] for r in runs]))
        m_id = float(np.mean([r["multihop"]["emergent_id_err_mean_ch"] for r in runs]))
        caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
        pstr = ""
        if pspec is not None:
            r1 = float(np.mean([r["planning"]["R1_macro_acc"] for r in runs]))
            bwd = float(np.mean([r["planning"]["R1_bwdOFF_macro_acc"] for r in runs]))
            gof = float(np.mean([r["planning"]["R1_goalOFF_macro_acc"] for r in runs]))
            r4 = float(np.mean([r["planning"]["R4_macro_acc"] for r in runs]))
            pstr = f" | R1={r1:.3f} bwdOFF={bwd:.3f} goalOFF={gof:.3f} R4={r4:.3f}"
        print(
            f"[{suite_key:5s}] {gname:13s} | {arm_key:15s} | 1hop={m_ho:.3f} raw_mh={m_mh:.3f} "
            f"||M(e)-I||={m_id:.3f}{pstr} caps={caps} ({time.time()-tc:.1f}s)",
            flush=True,
        )

    lock_end = verify_prereg_lock()
    _require(lock_end == lock_start, "PREREG_LOCK changed during fresh run!")
    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid fresh timestamps")

    def V(grp: str, arm_key: str, fn) -> np.ndarray:
        return _seed_vec(raw_runs[grp][arm_key], fn)

    mh_fn = lambda r: r["multihop"]["mh_raw_mean"]
    r1_fn = lambda r: r["planning"]["R1_macro_acc"]
    r4_fn = lambda r: r["planning"]["R4_macro_acc"]

    # --- Pre-Registered Primary Holm-Bonferroni Family (HF1-HF4, m=4, strictly two-sided) ---
    primary_tests = {
        "HF1_GaugeHarnessRemoval_SharedMinusUntied_RawMH": paired_contrast(
            (
                (V("E_minus", "Sp2_ch2_tied", mh_fn) - V("E_minus", "Sp2_ch2_untied", mh_fn))
                + (V("2T", "SO4_ch4_tied", mh_fn) - V("2T", "SO4_ch4_untied", mh_fn))
                + (V("S_4", "SO4_ch4_tied", mh_fn) - V("S_4", "SO4_ch4_untied", mh_fn))
            ) / 3.0
        ),
        "HF2_HarnessFree_FS_Crossover_RawMH": paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", mh_fn) - V("E_minus", "SO4_ch4_tied", mh_fn))
            - (V("E_plus", "Sp2_ch2_tied", mh_fn) - V("E_plus", "SO4_ch4_tied", mh_fn))
        ),
        "HF3_ResonancePlanning_R1_FS_Crossover": paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", r1_fn) - V("E_minus", "SO4_ch4_tied", r1_fn))
            - (V("E_plus", "Sp2_ch2_tied", r1_fn) - V("E_plus", "SO4_ch4_tied", r1_fn))
        ),
        "HF4_AlgebraicStructure_SO4_GroupsMinusQ24_RawMH_and_R1Plan": paired_contrast(
            0.5 * (
                0.5 * (V("2T", "SO4_ch4_tied", mh_fn) + V("S_4", "SO4_ch4_tied", mh_fn))
                - V("quasigroup_24", "SO4_ch4_tied", mh_fn)
            )
            + 0.5 * (
                0.5 * (V("2T", "SO4_ch4_tied", r1_fn) + V("S_4", "SO4_ch4_tied", r1_fn))
                - V("quasigroup_24", "SO4_ch4_tied", r1_fn)
            )
        ),
    }
    apply_holm(primary_tests, "tie_perm_p_two_sided", "holm_tie_perm", alpha=0.05)
    apply_holm(primary_tests, "wilcoxon_p_two_sided", "holm_wilcoxon", alpha=0.05)

    # --- Pre-Specified Secondary Contrasts (BH-FDR & arbitrary-dependence BY-FDR) ---
    secondary_tests = {
        # HF1 breakdown: per-arm gauge-harness removal, emergent ||M(e)-I|| lock, untied M(e)^T recovery, unnorm vs norm
        "HF1s_Eminus_Sp2_tied_minus_untied_rawMH": paired_contrast(
            V("E_minus", "Sp2_ch2_tied", mh_fn) - V("E_minus", "Sp2_ch2_untied", mh_fn)
        ),
        "HF1s_2T_SO4_tied_minus_untied_rawMH": paired_contrast(
            V("2T", "SO4_ch4_tied", mh_fn) - V("2T", "SO4_ch4_untied", mh_fn)
        ),
        "HF1s_S4_SO4_tied_minus_untied_rawMH": paired_contrast(
            V("S_4", "SO4_ch4_tied", mh_fn) - V("S_4", "SO4_ch4_untied", mh_fn)
        ),
        "HF1s_Eminus_Sp2_untied_minus_tied_idErr": paired_contrast(
            V("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["emergent_id_err_mean_ch"])
            - V("E_minus", "Sp2_ch2_tied", lambda r: r["multihop"]["emergent_id_err_mean_ch"])
        ),
        "HF1s_Eminus_Sp2_untied_gaugeRet_minus_rawMH": paired_contrast(
            V("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["mh_gauge_returned_diag_mean"])
            - V("E_minus", "Sp2_ch2_untied", mh_fn)
        ),
        "HF1s_Eminus_Sp2_tied_unnorm_minus_norm": paired_contrast(
            V("E_minus", "Sp2_ch2_tied", mh_fn)
            - V("E_minus", "Sp2_ch2_tied", lambda r: r["multihop"]["mh_raw_norm_mean"])
        ),
        # HF2 breakdown: simple effects, unseen-hop L=8 crossover, 1-hop vs multi-hop collapse
        "HF2s_Eminus_Sp2_minus_SO4_rawMH": paired_contrast(
            V("E_minus", "Sp2_ch2_tied", mh_fn) - V("E_minus", "SO4_ch4_tied", mh_fn)
        ),
        "HF2s_Eplus_SO4_minus_Sp2_rawMH": paired_contrast(
            V("E_plus", "SO4_ch4_tied", mh_fn) - V("E_plus", "Sp2_ch2_tied", mh_fn)
        ),
        "HF2s_Eplus_Sp2_1hop_minus_rawMH_collapse": paired_contrast(
            V("E_plus", "Sp2_ch2_tied", lambda r: r["ho_acc"]) - V("E_plus", "Sp2_ch2_tied", mh_fn)
        ),
        "HF2s_L8_unseenHopOnly_FS_crossover": paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", lambda r: r["multihop"]["per_L"]["8"]["acc_has_unseen_hop"])
             - V("E_minus", "SO4_ch4_tied", lambda r: r["multihop"]["per_L"]["8"]["acc_has_unseen_hop"]))
            - (V("E_plus", "Sp2_ch2_tied", lambda r: r["multihop"]["per_L"]["8"]["acc_has_unseen_hop"])
               - V("E_plus", "SO4_ch4_tied", lambda r: r["multihop"]["per_L"]["8"]["acc_has_unseen_hop"]))
        ),
        # HF3 breakdown: simple effects, goal-on minus goal-off, backward-wave causal ablation, R4 & matched-budget random control
        "HF3s_Eminus_Sp2_minus_SO4_R1plan": paired_contrast(
            V("E_minus", "Sp2_ch2_tied", r1_fn) - V("E_minus", "SO4_ch4_tied", r1_fn)
        ),
        "HF3s_Eplus_SO4_minus_Sp2_R1plan": paired_contrast(
            V("E_plus", "SO4_ch4_tied", r1_fn) - V("E_plus", "Sp2_ch2_tied", r1_fn)
        ),
        "HF3s_Eminus_Sp2_R1_goalGain": paired_contrast(V("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R1_goal_gain"])),
        "HF3s_Eplus_SO4_R1_goalGain": paired_contrast(V("E_plus", "SO4_ch4_tied", lambda r: r["planning"]["R1_goal_gain"])),
        "HF3s_2T_SO4_R1_goalGain": paired_contrast(V("2T", "SO4_ch4_tied", lambda r: r["planning"]["R1_goal_gain"])),
        "HF3s_S4_SO4_R1_goalGain": paired_contrast(V("S_4", "SO4_ch4_tied", lambda r: r["planning"]["R1_goal_gain"])),
        "HF3s_Eminus_Sp2_R1_bwdWaveGain": paired_contrast(V("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R1_bwd_gain"])),
        "HF3s_Eplus_SO4_R1_bwdWaveGain": paired_contrast(V("E_plus", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])),
        "HF3s_2T_SO4_R1_bwdWaveGain": paired_contrast(V("2T", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])),
        "HF3s_S4_SO4_R1_bwdWaveGain": paired_contrast(V("S_4", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])),
        "HF3s_Q24_SO4_R1_bwdWaveGain": paired_contrast(V("quasigroup_24", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])),
        "HF3s_R4_FS_Crossover": paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", r4_fn) - V("E_minus", "SO4_ch4_tied", r4_fn))
            - (V("E_plus", "Sp2_ch2_tied", r4_fn) - V("E_plus", "SO4_ch4_tied", r4_fn))
        ),
        "HF3s_Eminus_Sp2_R4_minus_MatchedRandEnergy": paired_contrast(
            V("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R4_vs_rand_energy_gain"])
        ),
        "HF3s_Eplus_SO4_R4_minus_MatchedRandEnergy": paired_contrast(
            V("E_plus", "SO4_ch4_tied", lambda r: r["planning"]["R4_vs_rand_energy_gain"])
        ),
        "HF3s_2T_SO4_R4_minus_MatchedRandEnergy": paired_contrast(
            V("2T", "SO4_ch4_tied", lambda r: r["planning"]["R4_vs_rand_energy_gain"])
        ),
        "HF3s_S4_SO4_R4_minus_MatchedRandEnergy": paired_contrast(
            V("S_4", "SO4_ch4_tied", lambda r: r["planning"]["R4_vs_rand_energy_gain"])
        ),
        # HF4 separate components + mid-chain causal state-scramble drops (L in {4,6,8})
        "HF4s_SO4_GroupsMinusQ24_rawMH": paired_contrast(
            0.5 * (V("2T", "SO4_ch4_tied", mh_fn) + V("S_4", "SO4_ch4_tied", mh_fn))
            - V("quasigroup_24", "SO4_ch4_tied", mh_fn)
        ),
        "HF4s_SO4_GroupsMinusQ24_R1plan": paired_contrast(
            0.5 * (V("2T", "SO4_ch4_tied", r1_fn) + V("S_4", "SO4_ch4_tied", r1_fn))
            - V("quasigroup_24", "SO4_ch4_tied", r1_fn)
        ),
        "HF4s_SO4_GroupsMinusQ24_R4plan": paired_contrast(
            0.5 * (V("2T", "SO4_ch4_tied", r4_fn) + V("S_4", "SO4_ch4_tied", r4_fn))
            - V("quasigroup_24", "SO4_ch4_tied", r4_fn)
        ),
        "HF4s_SO4_GroupsMinusQ24_bwdWaveGain": paired_contrast(
            0.5 * (V("2T", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])
                   + V("S_4", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"]))
            - V("quasigroup_24", "SO4_ch4_tied", lambda r: r["planning"]["R1_bwd_gain"])
        ),
        "C_ScrambleDrop468_Eminus_Sp2": paired_contrast(V("E_minus", "Sp2_ch2_tied", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop468_Eplus_SO4": paired_contrast(V("E_plus", "SO4_ch4_tied", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop468_2T_SO4": paired_contrast(V("2T", "SO4_ch4_tied", lambda r: r["multihop"]["mh_scramble_drop_468"])),
        "C_ScrambleDrop468_S4_SO4": paired_contrast(V("S_4", "SO4_ch4_tied", lambda r: r["multihop"]["mh_scramble_drop_468"])),
    }
    for L in MULTIHOP_LENGTHS:
        sL = str(L)
        secondary_tests[f"HF2s_L{L}_rawMH_FS_crossover"] = paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", lambda r, k=sL: r["multihop"]["per_L"][k]["raw_unnorm"]["acc"])
             - V("E_minus", "SO4_ch4_tied", lambda r, k=sL: r["multihop"]["per_L"][k]["raw_unnorm"]["acc"]))
            - (V("E_plus", "Sp2_ch2_tied", lambda r, k=sL: r["multihop"]["per_L"][k]["raw_unnorm"]["acc"])
               - V("E_plus", "SO4_ch4_tied", lambda r, k=sL: r["multihop"]["per_L"][k]["raw_unnorm"]["acc"]))
        )
    for d in PLANNING_DEPTHS:
        sd = str(d)
        secondary_tests[f"HF3s_d{d}_R1plan_FS_crossover"] = paired_contrast(
            (V("E_minus", "Sp2_ch2_tied", lambda r, k=sd: r["planning"]["R1_on"]["by_d"][k]["acc"])
             - V("E_minus", "SO4_ch4_tied", lambda r, k=sd: r["planning"]["R1_on"]["by_d"][k]["acc"]))
            - (V("E_plus", "Sp2_ch2_tied", lambda r, k=sd: r["planning"]["R1_on"]["by_d"][k]["acc"])
               - V("E_plus", "SO4_ch4_tied", lambda r, k=sd: r["planning"]["R1_on"]["by_d"][k]["acc"]))
        )

    apply_bh_and_by(secondary_tests, "tie_perm_p_two_sided", "bh_fdr_q_tie_perm", "by_fdr_q_tie_perm")

    plan_specs_meta = {
        g: {
            "group": ps["group"], "order": ps["order"], "generators": ps["generators"],
            "n_generators": ps["n_generators"], "diameter_max": ps["diameter_max"],
            "distance_histogram_from_0": ps["distance_histogram_from_0"],
            "n_words_by_d": ps["n_words_by_d"],
            "n_queries_by_d": ps["n_queries_by_d"],
            "n_queries_total_234": ps["n_queries_total_234"],
            "fixed_chance_by_d": ps["fixed_chance_by_d"],
            "fixed_chance_macro": ps["fixed_chance_macro"],
        }
        for g, ps in plan_specs.items()
    }

    results = {
        "schema_version": "d412_harness_free_projective_planning_results_v1",
        "start_utc": started_utc,
        "finish_utc": finished_utc,
        "sys_flags_optimize": int(sys.flags.optimize),
        "total_elapsed_sec": float(time.time() - t0),
        "library_versions": library_versions(),
        "group_algebra_verified": {"2T": m2t, "S_4": ms4, "quasigroup_24": mq24, "E_plus": mep, "E_minus": mem},
        "planning_specs_meta": plan_specs_meta,
        "prereg_lock": lock_start,
        "fresh_seeds": FRESH_SEEDS,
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
            f"  {k:58s}: diff={v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} "
            f"t95=[{v['t95_ci'][0]:+.4f},{v['t95_ci'][1]:+.4f}] "
            f"signs={v['n_pos']}/{v['n_neg']}/{v['n_zero']} "
            f"p={v['tie_perm_p_two_sided']:.6g} holm={v['holm_tie_perm_p_two_sided']:.6g} "
            f"rej={v['holm_tie_perm_reject_005']}",
            flush=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--create-lock", action="store_true")
    parser.add_argument("--run-fresh", action="store_true")
    parser.add_argument("--verify-seed", type=int, default=None)
    args = parser.parse_args()
    if args.create_lock:
        create_prereg_lock()
    elif args.run_fresh:
        run_fresh()
    elif args.verify_seed is not None:
        run_verify_seed(args.verify_seed)
    else:
        parser.error("Specify --create-lock, --run-fresh, or --verify-seed SEED")


if __name__ == "__main__":
    main()

"""
Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)
Pre-Registered Frozen Evaluation Runner settling Lie-Group Subgroup Geometry vs Maximal-Torus Rank Capacity:
  Rank = 4: SU2_ch4__R_lin (rank 4, R-dim 12), SO4_ch2__R_lin (rank 4, R-dim 12), U1_ch4 (rank 4, R-dim 4)
  Rank = 8: SU2_ch8__R_lin (rank 8, R-dim 24), SO4_ch4__R_lin (rank 8, R-dim 24), U1_ch8 (rank 8, R-dim 8)
across n=15 brand-new unused fresh seeds (326-340) on Q8, D4, Abelian Z4xZ2, and Random 8x8 Leak Detector.

Strict Ironclad Pre-Registration Discipline (Opus-5.5-Grade Rigor from Day 1):
  - `--create-lock`: hashes ALL code + dev_sweep.json into PREREG_LOCK.json BEFORE any fresh seed runs.
  - `--run-fresh`: verifies PREREG_LOCK.json at BOTH start AND end, runs all 6 arms across fresh seeds 326-340
    in ONE clean invocation using strictly <= 2 single-threaded Python processes (parent + 1 spawned child).
  - Pre-registered Primary Holm-Bonferroni Family (R1-R4, m=4, strictly two-sided exact paired Wilcoxon
    + exact tie-corrected permutation p, alpha=0.05):
      R1: comm_rate(SO4_ch2__R_lin) - comm_rate(SU2_ch4__R_lin) on 12-pair Q8
      R2: comm_rate(SO4_ch4__R_lin) - comm_rate(SU2_ch8__R_lin) on 12-pair Q8
      R3: [(SU2_ch4__R_lin - SO4_ch2__R_lin)_Q8] - [(SU2_ch4__R_lin - SO4_ch2__R_lin)_D4] on 8-pair sign|coset
      R4: comm_rate(SU2_ch8__R_lin) - comm_rate(SU2_ch4__R_lin) on 12-pair Q8
"""
from __future__ import annotations

import argparse
import datetime
import json
import multiprocessing as mp
import os
import platform
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_rank_control"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, OUT_ROOT)

import numba  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy import stats  # noqa: E402

from ep_rank_control import (  # noqa: E402
    ALL_ARMS,
    EVAL_MAX_STEPS,
    EVAL_TOL,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    RankControlTransportEP,
    compute_homomorphism_diagnostics,
    compute_state_antipodality_diagnostics,
    run_ep_gradcheck_on_model,
)
from group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    file_sha256,
    make_abelian_splits,
    make_d4_table,
    make_q8_table,
    make_random_table_splits,
    make_shared_codebook,
    make_stratified_nonabelian_splits,
    make_z4xz2_table,
    quotient_coset_id,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_SWEEP_PATH = os.path.join(OUT_ROOT, "dev_sweep.json")
RESULTS_PATH = os.path.join(OUT_ROOT, "results.json")

DEV_SEEDS = list(range(101, 106))
FRESH_SEEDS = list(range(326, 341))  # n = 15 brand-new unused fresh seeds

LOCKED_FILES = [
    "group_tasks.py",
    "ep_rank_control.py",
    "dev_sweep.py",
    "run_rank_control.py",
    "dev_sweep.json",
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def compute_locked_hashes() -> dict[str, str]:
    return {fn: file_sha256(os.path.join(OUT_ROOT, fn)) for fn in LOCKED_FILES}


def library_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "numba": numba.__version__,
        "platform": platform.platform(),
    }


def create_prereg_lock() -> None:
    assert os.path.exists(DEV_SWEEP_PATH), "dev_sweep.json must exist before creating PREREG_LOCK.json!"
    dev = json.load(open(DEV_SWEEP_PATH))
    assert dev["dev_all_seeds"] == DEV_SEEDS, "dev_sweep.json must only use dev seeds 101-105!"
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "nonabelian_rank_control_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "arms": ALL_ARMS,
        "relaxation_protocol": {
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_free_steps": PROD_FREE_STEPS,
            "prod_nudge_steps": PROD_NUDGE_STEPS,
            "eval_tol": EVAL_TOL,
            "eval_max_steps": EVAL_MAX_STEPS,
            "gram_normalization": {
                "R": {"SU2": 4.0, "SO4": 1.0, "U1": 1.0},
                "W": {"R_lin": 1.0, "U1_lin": 1.0},
                "U": "1.0 identically (direct R^4 / S^3 coordinates)",
            },
        },
        "split_design": {
            "Q8": "4 splits/seed = EXACTLY 2 balanced 8-pair (rev_nc=8, center_x_center=2) + 2 balanced 12-pair (rev_nc=12, center_x_center=4)",
            "D4": "4 splits/seed = EXACTLY 2 balanced 8-pair (rev_nc=8, center_x_center=2) + 2 balanced 12-pair (rev_nc=12, center_x_center=4)",
            "Z4xZ2": "2 balanced 48/16 splits/seed (Abelian control, rev_nc=0)",
            "random_table": "2 independent balanced 48/16 splits/seed (leak detector, chance=0.125)",
        },
        "frozen_arms": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seed means (seeds {FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated item-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) ONLY in primary reporting (median and IQR also logged)",
            "primary_test": f"Exact TWO-SIDED paired Wilcoxon signed-rank test + exact tie-corrected permutation test on n={len(FRESH_SEEDS)} independent fresh seeds",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (R1-R4) at family-wise alpha=0.05 (strictly two-sided)",
            "r3_seed_metric_definition": "For each fresh seed s, seed-level 8-pair sign|coset = (sum ho_correct over the two 8-pair splits) / (sum ho_coset_correct over the two 8-pair splits), evaluated over all seeds with positive coset denominator in both arms (expected n=15/15).",
            "primary_hypotheses": [
                {
                    "id": "R1",
                    "name": "Rank-4 Geometry Contrast on 12-pair Q8 swapped-order collapse (SO4_ch2 vs SU2_ch4, matched rank=4 & R-dim=12)",
                    "formula": "comm_rate(SO4_ch2__R_lin) - comm_rate(SU2_ch4__R_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "R2",
                    "name": "Rank-8 Geometry Contrast on 12-pair Q8 swapped-order collapse (SO4_ch4 vs SU2_ch8, matched rank=8 & R-dim=24)",
                    "formula": "comm_rate(SO4_ch4__R_lin) - comm_rate(SU2_ch8__R_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "R3",
                    "name": "Rank-4 Geometry Crossover on 8-pair sign|coset, Q8 vs D4 (SU2_ch4 vs SO4_ch2, matched rank=4 & R-dim=12)",
                    "formula": "[(SU2_ch4__R_lin - SO4_ch2__R_lin)_Q8] - [(SU2_ch4__R_lin - SO4_ch2__R_lin)_D4] on 8-pair sign|coset",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "R4",
                    "name": "Pure Rank Effect within SU(2) on 12-pair Q8 swapped-order collapse (SU2_ch8 vs SU2_ch4)",
                    "formula": "comm_rate(SU2_ch8__R_lin) - comm_rate(SU2_ch4__R_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "Pure rank effect within SO(4) (SO4_ch4 vs SO4_ch2) and within U(1) (U1_ch8 vs U1_ch4) on 12-pair Q8 comm_rate, element acc, coset acc, and 8-pair sign|coset",
            "Rank-8 Geometry Crossover on 8-pair sign|coset (SU2_ch8 vs SO4_ch4, Q8 vs D4)",
            "Arm decompositions of R3 (8-pair sign|coset on Q8 and D4 separately) and overall element-accuracy crossovers (matching d392 P4 form)",
            "Full element / coset / sign|coset / center-block flip decomposition across all 6 arms x 3 strata x 2 groups",
            "Opus antipodality diagnostic: hidden-state b(g,h) vs b(h,g) and mouth-state o(g,h) vs o(h,g) cosines across all 6 arms",
            "Gauge-invariant homomorphism residuals, commutator norms, and center traces across all 6 arms",
            "Deterministic Latin-square and row/col memorizer baselines verified against exact stored 64-bit split masks",
            "Abelian Z4xZ2 control and Random 8x8 leak detector (2 splits/seed) across all 6 arms",
            "Init AND real-48-pair-batch trained EP gradchecks (sw200 & sw600 on 12-pair Q8, sw600 on 12-pair D4) across ALL 6 arms reporting both cos and rel_err",
        ],
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"Wrote PREREG_LOCK.json at {lock['locked_at_utc']}", flush=True)
    for fn, h in hashes.items():
        print(f"  {fn:22s}: {h}", flush=True)


def verify_prereg_lock() -> dict:
    assert os.path.exists(LOCK_PATH), "PREREG_LOCK.json missing! Run --create-lock first."
    lock = json.load(open(LOCK_PATH))
    current = compute_locked_hashes()
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = current[fn]
        if got != expected:
            raise RuntimeError(
                f"PREREG LOCK VIOLATION on {fn}: expected {expected}, got {got}! "
                "Refusing to proceed."
            )
    return lock


def _sample_real_batch_no_rng_mutate(model: RankControlTransportEP, table: np.ndarray, tr: np.ndarray, seed_tag: int):
    """Sample a real 48-pair training batch (g1, g2, chosen, rewards) without mutating model.rng."""
    _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
    e = model.mouth_energies(o0)
    logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
    probs = np.exp(logits)
    probs /= np.sum(probs, axis=-1, keepdims=True)
    rng_gc = np.random.default_rng([20261125, 88102, seed_tag])
    ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
    rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
    return (tr[:, 0], tr[:, 1], ch, rw)


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    arm_cfg: dict,
    seed: int,
    split_dict: dict,
    collect_mid_gradcheck: bool = False,
    return_model: bool = False,
) -> tuple:
    """Run one complete strictly binary-reward EP episode and return full untruncated split record."""
    codes = make_shared_codebook(seed)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    rev = split_dict["heldout_is_rev_noncomm"]
    s_idx = int(split_dict["split_idx"])

    oracle = BinaryRewardOracle(table)
    g_tag = sum(ord(c) for c in group_name)
    model_seed = int(seed) * 1000 + g_tag * 17 + s_idx
    model = RankControlTransportEP(
        arm=arm_cfg["arm"],
        codebook_r32=codes,
        seed=model_seed,
        beta=float(arm_cfg.get("beta", PROD_BETA)),
        neg_scale=float(arm_cfg["neg_scale"]),
        mouth_temp=float(arm_cfg["temp"]),
    )

    sweeps = int(arm_cfg["sweeps"])
    acc_300 = None
    mid_gc = None
    final_rew = 0.0
    for sw in range(1, sweeps + 1):
        final_rew = model.learn_step(
            tr[:, 0], tr[:, 1], oracle,
            lr_W=float(arm_cfg["lr_W"]),
            lr_op=float(arm_cfg["lr_op"]),
            wd_W=float(arm_cfg["wd_W"]),
        )
        if collect_mid_gradcheck and sw == 200:
            batch_200 = _sample_real_batch_no_rng_mutate(model, table, tr, seed_tag=seed * 1000 + 200)
            mid_gc = run_ep_gradcheck_on_model(
                model, regime="finite_beta_prod",
                checkpoint_label=f"trained_{group_name.lower()}_12p_s{seed}_sw200",
                n_dirs=12, seed=200, batch=batch_200,
            )
        if sw == 300:
            p300 = model.predict(ho[:, 0], ho[:, 1], log_eval=False)
            acc_300, _, _ = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p300)

    p_tr = model.predict(tr[:, 0], tr[:, 1], log_eval=True)
    p_ho = model.predict(ho[:, 0], ho[:, 1], log_eval=True)
    tr_acc, tr_c, tr_n = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
    ho_acc, ho_c, ho_n = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)

    ho_rev = ho[rev]
    rev_n = int(len(ho_rev))
    if rev_n > 0:
        p_ho_rev = p_ho[rev]
        rev_acc, rev_c, _ = oracle.evaluate_accuracy(ho_rev[:, 0], ho_rev[:, 1], p_ho_rev)
        p_twin = model.predict(ho_rev[:, 1], ho_rev[:, 0], log_eval=True)
        t_ho = table[ho_rev[:, 0], ho_rev[:, 1]]
        t_tw = table[ho_rev[:, 1], ho_rev[:, 0]]
        both_c = int(np.sum((p_ho_rev == t_ho) & (p_twin == t_tw)))
        both_acc = both_c / rev_n
        comm_c = int(np.sum(p_ho_rev == p_twin))
        comm_rate = comm_c / float(rev_n)
        swapped_c = int(np.sum(p_ho_rev == t_tw))
        swapped_true_rate = swapped_c / float(rev_n)
        q_pred_nc = quotient_coset_id(group_name, p_ho_rev)
        q_true_nc = quotient_coset_id(group_name, t_ho)
        other_coset_c = int(np.sum(q_pred_nc != q_true_nc)) if q_pred_nc is not None else 0
        other_coset_nc_rate = other_coset_c / float(rev_n)
    else:
        rev_acc, rev_c, both_c, both_acc = 0.0, 0, 0, 0.0
        comm_c, comm_rate, swapped_c, swapped_true_rate, other_coset_c, other_coset_nc_rate = 0, 0.0, 0, 0.0, 0, 0.0

    true_ho = table[ho[:, 0], ho[:, 1]]
    q_pred = quotient_coset_id(group_name, p_ho)
    q_true = quotient_coset_id(group_name, true_ho)
    ho_coset_c = int(np.sum(q_pred == q_true)) if q_pred is not None else None
    ho_axis_acc = (ho_coset_c / float(ho_n)) if ho_coset_c is not None else None

    conf_8 = np.zeros((8, 8), dtype=np.int64)
    for ty, py in zip(true_ho, p_ho):
        conf_8[int(ty), int(py)] += 1
    conf_4 = None
    if q_pred is not None and q_true is not None:
        conf_4 = np.zeros((4, 4), dtype=np.int64)
        for tc, pc in zip(q_true, q_pred):
            conf_4[int(tc), int(pc)] += 1

    hom_diag = None
    anti_diag = None
    if group_name in ("Q8", "D4", "Z4xZ2"):
        hom_diag = compute_homomorphism_diagnostics(model, table, group_name)
    if group_name in ("Q8", "D4"):
        anti_diag = compute_state_antipodality_diagnostics(model, table, split_dict)

    rec = {
        "seed": int(seed),
        "group": group_name,
        "split_idx": s_idx,
        "split_type": split_dict["split_type"],
        "mask_uint64": int(split_dict["mask_uint64"]),
        "rev_nc_total": int(rev_n),
        "center_x_center_held": int(split_dict["center_x_center_held"]),
        "train_acc": float(tr_acc),
        "train_correct": int(tr_c),
        "train_total": int(tr_n),
        "ho_acc": float(ho_acc),
        "ho_acc_300": float(acc_300),
        "ho_correct": int(ho_c),
        "ho_total": int(ho_n),
        "ho_coset_correct": ho_coset_c,
        "ho_axis_acc": ho_axis_acc,
        "rev_nc_acc": float(rev_acc),
        "rev_nc_correct": int(rev_c),
        "rev_nc_both_acc": float(both_acc),
        "rev_nc_both_correct": int(both_c),
        "rev_nc_comm_count": int(comm_c),
        "rev_nc_comm_pred_rate": float(comm_rate),
        "rev_nc_swapped_count": int(swapped_c),
        "rev_nc_swapped_label_rate": float(swapped_true_rate),
        "rev_nc_other_coset_count": int(other_coset_c),
        "rev_nc_other_coset_rate": float(other_coset_nc_rate),
        "free_res": float(np.median(model.free_res_log)),
        "p95_free_res": float(np.percentile(model.free_res_log, 95)),
        "max_free_res": float(np.max(model.free_res_log)),
        "nudge_res": float(np.median(model.nudge_res_log)),
        "p95_nudge_res": float(np.percentile(model.nudge_res_log, 95)),
        "max_nudge_res": float(np.max(model.nudge_res_log)),
        "free_cap_hits": int(model.free_cap_hits),
        "nudge_cap_hits": int(model.nudge_cap_hits),
        "med_free_steps": float(np.median(model.free_steps_log)),
        "p95_free_steps": float(np.percentile(model.free_steps_log, 95)),
        "med_nudge_steps": float(np.median(model.nudge_steps_log)),
        "p95_nudge_steps": float(np.percentile(model.nudge_steps_log, 95)),
        "eval_res_med": float(np.median(model.eval_res_log)),
        "eval_res_max": float(np.max(model.eval_res_log)),
        "eval_steps_med": float(np.median(model.eval_steps_log)),
        "eval_steps_max": int(np.max(model.eval_steps_log)),
        "max_op_spec_norm": float(model.max_op_spec_norm()),
        "min_so4_det": model.min_so4_det(),
        "final_reward_rate": float(final_rew),
        "oracle_queries": int(oracle.n_queries),
        "homomorphism": hom_diag,
        "antipodality": anti_diag,
    }
    return rec, conf_8, conf_4, mid_gc, (model if return_model else None)


def _worker_run_arms(arm_names: list[str], frozen_arms: dict, worker_tag: str) -> dict:
    q8 = make_q8_table()
    d4 = make_d4_table()
    z4z2 = make_z4xz2_table()

    q8_splits = {s: make_stratified_nonabelian_splits(q8, "Q8", s, n_8pair=2, n_12pair=2) for s in FRESH_SEEDS}
    d4_splits = {s: make_stratified_nonabelian_splits(d4, "D4", s, n_8pair=2, n_12pair=2) for s in FRESH_SEEDS}
    ab_splits = {s: make_abelian_splits(z4z2, s, n_splits=2) for s in FRESH_SEEDS}
    rt_pairs = {s: make_random_table_splits(s, n_splits=2) for s in FRESH_SEEDS}

    out = {
        "gradchecks": [],
        "param_counts": {},
        "confusion_matrices": {"Q8": {}, "D4": {}},
        "Q8": {},
        "D4": {},
        "Z4xZ2": {},
        "random_table": {},
    }

    for arm in arm_names:
        cfg = frozen_arms[arm]
        tc = time.time()

        # 1. Untrained-init EP gradchecks (ideal + finite_beta_prod)
        m_init = RankControlTransportEP(
            arm=arm,
            codebook_r32=make_shared_codebook(42),
            seed=42,
            w_init_scale=0.25,
            beta=float(cfg.get("beta", PROD_BETA)),
            neg_scale=float(cfg["neg_scale"]),
        )
        out["param_counts"][arm] = m_init.param_counts()
        gc_init_id = run_ep_gradcheck_on_model(m_init, regime="ideal", checkpoint_label="init", n_dirs=12, seed=42)
        gc_init_pr = run_ep_gradcheck_on_model(m_init, regime="finite_beta_prod", checkpoint_label="init", n_dirs=12, seed=42)
        out["gradchecks"].extend([gc_init_id, gc_init_pr])

        # 2. Q8 fresh (n=15 seeds x 4 stratified splits: 2x 8-pair + 2x 12-pair)
        q8_runs = []
        q8_c8 = {"8-pair": np.zeros((8, 8), dtype=np.int64), "12-pair": np.zeros((8, 8), dtype=np.int64)}
        q8_c4 = {"8-pair": np.zeros((4, 4), dtype=np.int64), "12-pair": np.zeros((4, 4), dtype=np.int64)}
        trained_q8_ckpt = None
        trained_q8_sp = None
        for s in FRESH_SEEDS:
            for sp in q8_splits[s]:
                is_gc_ep = (s == FRESH_SEEDS[0] and sp["split_idx"] == 2)
                rec, c8, c4, mid_gc, m_ret = run_single_episode(
                    q8, "Q8", cfg, s, sp, collect_mid_gradcheck=is_gc_ep, return_model=is_gc_ep,
                )
                q8_runs.append(rec)
                q8_c8[sp["split_type"]] += c8
                q8_c4[sp["split_type"]] += c4
                if mid_gc is not None:
                    out["gradchecks"].append(mid_gc)
                if m_ret is not None:
                    trained_q8_ckpt = m_ret
                    trained_q8_sp = sp
        out["Q8"][arm] = q8_runs
        out["confusion_matrices"]["Q8"][arm] = {
            "8-pair_8x8": q8_c8["8-pair"].tolist(),
            "12-pair_8x8": q8_c8["12-pair"].tolist(),
            "8-pair_coset_4x4": q8_c4["8-pair"].tolist(),
            "12-pair_coset_4x4": q8_c4["12-pair"].tolist(),
        }

        # 3. Trained real-48-pair-batch EP gradchecks on 12-pair Q8 (first fresh seed, split 2, sweep 600: ideal + prod)
        tr_q8 = trained_q8_sp["train_pairs"]
        batch_q8_600 = _sample_real_batch_no_rng_mutate(trained_q8_ckpt, q8, tr_q8, seed_tag=FRESH_SEEDS[0] * 1000 + 600)
        gc_q8_id = run_ep_gradcheck_on_model(
            trained_q8_ckpt, regime="ideal",
            checkpoint_label=f"trained_q8_12p_s{FRESH_SEEDS[0]}_sw600",
            n_dirs=12, seed=600, batch=batch_q8_600,
        )
        gc_q8_pr = run_ep_gradcheck_on_model(
            trained_q8_ckpt, regime="finite_beta_prod",
            checkpoint_label=f"trained_q8_12p_s{FRESH_SEEDS[0]}_sw600",
            n_dirs=12, seed=600, batch=batch_q8_600,
        )
        out["gradchecks"].extend([gc_q8_id, gc_q8_pr])

        # 4. D4 fresh (n=15 seeds x 4 stratified splits: 2x 8-pair + 2x 12-pair)
        d4_runs = []
        d4_c8 = {"8-pair": np.zeros((8, 8), dtype=np.int64), "12-pair": np.zeros((8, 8), dtype=np.int64)}
        d4_c4 = {"8-pair": np.zeros((4, 4), dtype=np.int64), "12-pair": np.zeros((4, 4), dtype=np.int64)}
        trained_d4_ckpt = None
        trained_d4_sp = None
        for s in FRESH_SEEDS:
            for sp in d4_splits[s]:
                is_d4_gc = (s == FRESH_SEEDS[0] and sp["split_idx"] == 2)
                rec, c8, c4, _, m_ret = run_single_episode(
                    d4, "D4", cfg, s, sp, collect_mid_gradcheck=False, return_model=is_d4_gc,
                )
                d4_runs.append(rec)
                d4_c8[sp["split_type"]] += c8
                d4_c4[sp["split_type"]] += c4
                if m_ret is not None:
                    trained_d4_ckpt = m_ret
                    trained_d4_sp = sp
        out["D4"][arm] = d4_runs
        out["confusion_matrices"]["D4"][arm] = {
            "8-pair_8x8": d4_c8["8-pair"].tolist(),
            "12-pair_8x8": d4_c8["12-pair"].tolist(),
            "8-pair_coset_4x4": d4_c4["8-pair"].tolist(),
            "12-pair_coset_4x4": d4_c4["12-pair"].tolist(),
        }

        # 5. Trained real-48-pair-batch EP gradcheck on 12-pair D4 (first fresh seed, split 2, sweep 600)
        tr_d4 = trained_d4_sp["train_pairs"]
        batch_d4_600 = _sample_real_batch_no_rng_mutate(trained_d4_ckpt, d4, tr_d4, seed_tag=FRESH_SEEDS[0] * 1000 + 601)
        gc_d4_pr = run_ep_gradcheck_on_model(
            trained_d4_ckpt, regime="finite_beta_prod",
            checkpoint_label=f"trained_d4_12p_s{FRESH_SEEDS[0]}_sw600",
            n_dirs=12, seed=601, batch=batch_d4_600,
        )
        out["gradchecks"].append(gc_d4_pr)

        # 6. Abelian Z4xZ2 fresh (n=15 seeds x 2 balanced splits)
        ab_runs = []
        for s in FRESH_SEEDS:
            for sp in ab_splits[s]:
                rec, _, _, _, _ = run_single_episode(z4z2, "Z4xZ2", cfg, s, sp)
                ab_runs.append(rec)
        out["Z4xZ2"][arm] = ab_runs

        # 7. Random 8x8 table leak detector (n=15 seeds x 2 balanced splits)
        rt_runs = []
        for s in FRESH_SEEDS:
            for rt_tab, rt_sp in rt_pairs[s]:
                rec, _, _, _, _ = run_single_episode(rt_tab, "random_table", cfg, s, rt_sp)
                rt_runs.append(rec)
        out["random_table"][arm] = rt_runs

        q8_12_comm = float(np.mean([r["rev_nc_comm_pred_rate"] for r in q8_runs if r["split_type"] == "12-pair"]))
        q8_12_ho = float(np.mean([r["ho_acc"] for r in q8_runs if r["split_type"] == "12-pair"]))
        q8_8_r = [r for r in q8_runs if r["split_type"] == "8-pair"]
        d4_8_r = [r for r in d4_runs if r["split_type"] == "8-pair"]
        q8_8_sgc = sum(r["ho_correct"] for r in q8_8_r) / max(1, sum(r["ho_coset_correct"] for r in q8_8_r))
        d4_8_sgc = sum(r["ho_correct"] for r in d4_8_r) / max(1, sum(r["ho_coset_correct"] for r in d4_8_r))
        ab_m = float(np.mean([r["ho_acc"] for r in ab_runs]))
        rt_m = float(np.mean([r["ho_acc"] for r in rt_runs]))
        bcos12 = float(np.mean([r["antipodality"]["b_cos_rev_nc_mean"] for r in q8_runs if r["split_type"] == "12-pair"]))
        min_pr_cos = min(
            min(v["cosine"] for v in g["blocks"].values())
            for g in out["gradchecks"]
            if g["arm"] == arm and g["regime"] == "finite_beta_prod"
        )
        max_pr_rel = max(
            max(v["rel_err"] for v in g["blocks"].values())
            for g in out["gradchecks"]
            if g["arm"] == arm and g["regime"] == "finite_beta_prod"
        )
        print(
            f"[{worker_tag}] {arm:14s} ({time.time()-tc:5.1f}s) | "
            f"Q8_12p: comm={q8_12_comm:.3f} ho={q8_12_ho:.3f} bcos={bcos12:+.3f} | "
            f"8p_sgc: Q8={q8_8_sgc:.3f} D4={d4_8_sgc:.3f} | "
            f"Z4xZ2={ab_m:.3f} rand={rt_m:.3f} | cos>={min_pr_cos:.5f} rel<={max_pr_rel:.4f}",
            flush=True,
        )
    return out


def _child_worker_entry(arm_names: list[str], frozen_arms: dict, tmp_path: str) -> None:
    res = _worker_run_arms(arm_names, frozen_arms, "W2")
    with open(tmp_path, "w") as f:
        json.dump(res, f)


# =============================================================================
# Non-Pseudo-Replicated Seed-Level Statistics, Exact Permutation & Holm Family
# =============================================================================

def seed_level_ci(vals: np.ndarray) -> dict:
    """Seed-level mean, SD (ddof=1), median, IQR, min, max, and Student-t 95% CI (zero pseudo-replication!)."""
    x = np.asarray(vals, dtype=np.float64)
    n = len(x)
    mean = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if n > 1 else 0.0
    t_crit = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = t_crit * sd / np.sqrt(max(n, 1))
    q25, q75 = np.percentile(x, [25.0, 75.0])
    return {
        "n_seeds": int(n),
        "mean": mean,
        "sd": sd,
        "median": float(np.median(x)),
        "iqr": [float(q25), float(q75)],
        "min": float(np.min(x)),
        "max": float(np.max(x)),
        "t95_ci": [float(mean - half), float(mean + half)],
        "seed_values": [float(v) for v in x],
    }


def exact_tie_corrected_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    """Exact 2-sided permutation p-value on the tied signed-rank vector (all 2^n_nz sign flips)."""
    d = np.asarray(diffs, dtype=np.float64)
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


def paired_wilcoxon_contrast(diffs: np.ndarray) -> dict:
    """Exact TWO-SIDED paired Wilcoxon signed-rank test + exact tie-corrected permutation test."""
    d = np.asarray(diffs, dtype=np.float64)
    valid = ~np.isnan(d)
    d = d[valid]
    n = len(d)
    n_pos = int(np.sum(d > 0))
    n_neg = int(np.sum(d < 0))
    n_zero = int(np.sum(d == 0))
    nz = d[d != 0]
    if len(nz) == 0:
        w_two, p_two = 0.0, 1.0
    else:
        r_two = stats.wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="exact")
        w_two = float(r_two.statistic)
        p_two = float(r_two.pvalue)

    perm_num, perm_den, perm_p = exact_tie_corrected_perm_p(d)
    ci = seed_level_ci(d)
    return {
        "n_seeds": n,
        "n_eff_nonzero": int(len(nz)),
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_zero": n_zero,
        "mean_diff": ci["mean"],
        "sd_diff": ci["sd"],
        "median_diff": ci["median"],
        "iqr_diff": ci["iqr"],
        "t95_ci": ci["t95_ci"],
        "wilcoxon_W": w_two,
        "wilcoxon_p_two_sided": p_two,
        "tie_perm_num": int(perm_num),
        "tie_perm_den": int(perm_den),
        "tie_perm_p_two_sided": float(perm_p),
        "seed_diffs": [float(v) for v in d],
    }


def apply_holm_bonferroni(tests: dict[str, dict], p_key: str, out_prefix: str, alpha: float = 0.05) -> None:
    keys = list(tests.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: tests[k][p_key])
    running_max = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, tests[k][p_key] * (m - rank))
        running_max = max(running_max, adj)
        tests[k][f"{out_prefix}_p_two_sided"] = float(running_max)
        tests[k][f"{out_prefix}_reject_005"] = bool(running_max < alpha)


def seed_means_array(runs: list[dict], metric: str = "ho_acc", split_filter: str | None = None) -> np.ndarray:
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    return np.array([float(np.mean([r[metric] for r in sub if r["seed"] == s])) for s in FRESH_SEEDS], dtype=np.float64)


def seed_sign_given_coset_array(runs: list[dict], split_filter: str | None = None) -> np.ndarray:
    """Seed-level sign|coset = sum(ho_correct) / sum(ho_coset_correct) over the seed's splits."""
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    vals = []
    for s in FRESH_SEEDS:
        sr = [r for r in sub if r["seed"] == s]
        ec = sum(int(r["ho_correct"]) for r in sr)
        cc = sum(int(r["ho_coset_correct"]) for r in sr)
        vals.append((ec / float(cc)) if cc > 0 else float("nan"))
    return np.array(vals, dtype=np.float64)


def seed_antipodality_array(runs: list[dict], key: str, split_filter: str | None = None) -> np.ndarray:
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    return np.array([float(np.mean([r["antipodality"][key] for r in sub if r["seed"] == s])) for s in FRESH_SEEDS], dtype=np.float64)


def summarize_group_runs(runs: list[dict], split_filter: str | None = None) -> dict:
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    seed_ho, seed_tr, seed_ho300, seed_both, seed_comm, seed_swap, seed_other, seed_axis = [], [], [], [], [], [], [], []
    seed_sgc = []
    seed_opt_anti, seed_orth_anti, seed_comm_norm, seed_ztr = [], [], [], []
    seed_bcos_rev, seed_ocos_rev, seed_bcos_all_nc, seed_bcos_comm = [], [], [], []
    for s in FRESH_SEEDS:
        sr = [r for r in sub if r["seed"] == s]
        assert len(sr) > 0
        seed_ho.append(float(np.mean([r["ho_acc"] for r in sr])))
        seed_tr.append(float(np.mean([r["train_acc"] for r in sr])))
        seed_ho300.append(float(np.mean([r["ho_acc_300"] for r in sr])))
        seed_both.append(float(np.mean([r["rev_nc_both_acc"] for r in sr])))
        seed_comm.append(float(np.mean([r["rev_nc_comm_pred_rate"] for r in sr])))
        seed_swap.append(float(np.mean([r["rev_nc_swapped_label_rate"] for r in sr])))
        seed_other.append(float(np.mean([r["rev_nc_other_coset_rate"] for r in sr])))
        if sr[0]["ho_axis_acc"] is not None:
            seed_axis.append(float(np.mean([r["ho_axis_acc"] for r in sr])))
            ec = sum(int(r["ho_correct"]) for r in sr)
            cc = sum(int(r["ho_coset_correct"]) for r in sr)
            if cc > 0:
                seed_sgc.append(ec / float(cc))
        if sr[0]["homomorphism"] is not None:
            if sr[0]["homomorphism"]["opt_gauge_rel_anti_res_mean"] is not None:
                seed_opt_anti.append(float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sr])))
            seed_orth_anti.append(float(np.mean([r["homomorphism"]["orth_gauge_anti_res_mean"] for r in sr])))
            seed_comm_norm.append(float(np.mean([r["homomorphism"]["commutator_norm_mean"] for r in sr])))
            if sr[0]["homomorphism"]["center_trace_mean"] is not None:
                seed_ztr.append(float(np.mean([r["homomorphism"]["center_trace_mean"] for r in sr])))
        if sr[0]["antipodality"] is not None:
            seed_bcos_rev.append(float(np.mean([r["antipodality"]["b_cos_rev_nc_mean"] for r in sr])))
            seed_ocos_rev.append(float(np.mean([r["antipodality"]["o_cos_rev_nc_mean"] for r in sr])))
            seed_bcos_all_nc.append(float(np.mean([r["antipodality"]["b_cos_all_nc_mean"] for r in sr])))
            seed_bcos_comm.append(float(np.mean([r["antipodality"]["b_cos_comm_offdiag_mean"] for r in sr])))

    return {
        "split_filter": split_filter or "all",
        "n_split_runs": len(sub),
        "ho": seed_level_ci(np.array(seed_ho)),
        "train": seed_level_ci(np.array(seed_tr)),
        "ho_300_mean": float(np.mean(seed_ho300)),
        "rev_nc_both_mean": float(np.mean(seed_both)),
        "rev_nc_comm_pred_rate": seed_level_ci(np.array(seed_comm)),
        "rev_nc_swapped_label_rate_mean": float(np.mean(seed_swap)),
        "rev_nc_other_coset_rate_mean": float(np.mean(seed_other)),
        "ho_axis": seed_level_ci(np.array(seed_axis)) if seed_axis else None,
        "ho_sign_given_coset": seed_level_ci(np.array(seed_sgc)) if seed_sgc else None,
        "homomorphism_summary": {
            "opt_gauge_rel_anti_res": seed_level_ci(np.array(seed_opt_anti)) if seed_opt_anti else None,
            "orth_gauge_anti_res": seed_level_ci(np.array(seed_orth_anti)),
            "commutator_norm": seed_level_ci(np.array(seed_comm_norm)),
            "center_trace": seed_level_ci(np.array(seed_ztr)) if seed_ztr else None,
        } if seed_orth_anti else None,
        "antipodality_summary": {
            "b_cos_rev_nc": seed_level_ci(np.array(seed_bcos_rev)),
            "o_cos_rev_nc": seed_level_ci(np.array(seed_ocos_rev)),
            "b_cos_all_nc": seed_level_ci(np.array(seed_bcos_all_nc)),
            "b_cos_comm_offdiag": seed_level_ci(np.array(seed_bcos_comm)),
        } if seed_bcos_rev else None,
        "med_free_res": float(np.median([r["free_res"] for r in sub])),
        "p95_free_res_max": float(np.max([r["p95_free_res"] for r in sub])),
        "max_free_res": float(np.max([r["max_free_res"] for r in sub])),
        "med_nudge_res": float(np.median([r["nudge_res"] for r in sub])),
        "p95_nudge_res_max": float(np.max([r["p95_nudge_res"] for r in sub])),
        "max_nudge_res": float(np.max([r["max_nudge_res"] for r in sub])),
        "total_free_cap_hits": int(sum(r["free_cap_hits"] for r in sub)),
        "total_nudge_cap_hits": int(sum(r["nudge_cap_hits"] for r in sub)),
        "med_free_steps": float(np.median([r["med_free_steps"] for r in sub])),
        "med_nudge_steps": float(np.median([r["med_nudge_steps"] for r in sub])),
        "eval_res_max": float(np.max([r["eval_res_max"] for r in sub])),
        "eval_steps_max": int(np.max([r["eval_steps_max"] for r in sub])),
        "max_op_spec_norm": float(np.max([r["max_op_spec_norm"] for r in sub])),
    }


def run_fresh() -> None:
    lock_start = verify_prereg_lock()
    started_utc = utc_now_iso()
    assert started_utc >= lock_start["locked_at_utc"], "Fresh run started before lock timestamp!"
    t0 = time.time()

    # Warm up Numba cache once in parent before spawning 1 child process
    codes0 = make_shared_codebook(FRESH_SEEDS[0])
    for arm in ("SU2_ch4__R_lin", "U1_ch4"):
        m = RankControlTransportEP(arm, codes0, seed=1)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Strictly <= 2 single-threaded Python processes (balanced compute: 3 arms each)
    half_a = ["SU2_ch4__R_lin", "SO4_ch4__R_lin", "U1_ch4"]
    half_b = ["SU2_ch8__R_lin", "SO4_ch2__R_lin", "U1_ch8"]
    assert sorted(half_a + half_b) == sorted(ALL_ARMS)

    tmp_b = os.path.join(OUT_ROOT, "_fresh_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_worker_entry, args=(half_b, lock_start["frozen_arms"], tmp_b))
    p.start()
    res_a = _worker_run_arms(half_a, lock_start["frozen_arms"], "W1")
    p.join()
    assert p.exitcode == 0, f"Child worker W2 failed with exit code {p.exitcode}"
    with open(tmp_b) as f:
        res_b = json.load(f)
    os.remove(tmp_b)

    lock_end = verify_prereg_lock()
    assert lock_end["code_and_dev_sha256"] == lock_start["code_and_dev_sha256"]
    finished_utc = utc_now_iso()

    gradchecks = res_a["gradchecks"] + res_b["gradchecks"]
    param_counts = {a: (res_a["param_counts"][a] if a in res_a["param_counts"] else res_b["param_counts"][a]) for a in ALL_ARMS}
    confusion_matrices = {
        grp: {a: (res_a["confusion_matrices"][grp][a] if a in res_a["confusion_matrices"][grp] else res_b["confusion_matrices"][grp][a]) for a in ALL_ARMS}
        for grp in ("Q8", "D4")
    }
    raw_runs = {
        grp: {a: (res_a[grp][a] if a in res_a[grp] else res_b[grp][a]) for a in ALL_ARMS}
        for grp in ("Q8", "D4", "Z4xZ2", "random_table")
    }

    summary = {
        "Q8": {
            "overall": {a: summarize_group_runs(raw_runs["Q8"][a], None) for a in ALL_ARMS},
            "8-pair": {a: summarize_group_runs(raw_runs["Q8"][a], "8-pair") for a in ALL_ARMS},
            "12-pair": {a: summarize_group_runs(raw_runs["Q8"][a], "12-pair") for a in ALL_ARMS},
        },
        "D4": {
            "overall": {a: summarize_group_runs(raw_runs["D4"][a], None) for a in ALL_ARMS},
            "8-pair": {a: summarize_group_runs(raw_runs["D4"][a], "8-pair") for a in ALL_ARMS},
            "12-pair": {a: summarize_group_runs(raw_runs["D4"][a], "12-pair") for a in ALL_ARMS},
        },
        "Z4xZ2": {
            "overall": {a: summarize_group_runs(raw_runs["Z4xZ2"][a], None) for a in ALL_ARMS},
        },
        "random_table": {
            "overall": {a: summarize_group_runs(raw_runs["random_table"][a], None) for a in ALL_ARMS},
        },
    }

    q8_all = {a: seed_means_array(raw_runs["Q8"][a], "ho_acc", None) for a in ALL_ARMS}
    q8_8p = {a: seed_means_array(raw_runs["Q8"][a], "ho_acc", "8-pair") for a in ALL_ARMS}
    q8_12p = {a: seed_means_array(raw_runs["Q8"][a], "ho_acc", "12-pair") for a in ALL_ARMS}
    q8_12p_ax = {a: seed_means_array(raw_runs["Q8"][a], "ho_axis_acc", "12-pair") for a in ALL_ARMS}
    q8_12p_comm = {a: seed_means_array(raw_runs["Q8"][a], "rev_nc_comm_pred_rate", "12-pair") for a in ALL_ARMS}
    q8_8p_sgc = {a: seed_sign_given_coset_array(raw_runs["Q8"][a], "8-pair") for a in ALL_ARMS}
    q8_12p_bcos = {a: seed_antipodality_array(raw_runs["Q8"][a], "b_cos_rev_nc_mean", "12-pair") for a in ALL_ARMS}

    d4_all = {a: seed_means_array(raw_runs["D4"][a], "ho_acc", None) for a in ALL_ARMS}
    d4_8p = {a: seed_means_array(raw_runs["D4"][a], "ho_acc", "8-pair") for a in ALL_ARMS}
    d4_12p = {a: seed_means_array(raw_runs["D4"][a], "ho_acc", "12-pair") for a in ALL_ARMS}
    d4_8p_sgc = {a: seed_sign_given_coset_array(raw_runs["D4"][a], "8-pair") for a in ALL_ARMS}

    ab_all = {a: seed_means_array(raw_runs["Z4xZ2"][a], "ho_acc", None) for a in ALL_ARMS}
    rt_all = {a: seed_means_array(raw_runs["random_table"][a], "ho_acc", None) for a in ALL_ARMS}

    # --- Pre-Registered Primary Holm Family (R1-R4, m=4, strictly two-sided) ---
    primary_tests = {
        "R1_rank4_Q8_12p_comm_SO4_ch2_vs_SU2_ch4": paired_wilcoxon_contrast(
            q8_12p_comm["SO4_ch2__R_lin"] - q8_12p_comm["SU2_ch4__R_lin"]
        ),
        "R2_rank8_Q8_12p_comm_SO4_ch4_vs_SU2_ch8": paired_wilcoxon_contrast(
            q8_12p_comm["SO4_ch4__R_lin"] - q8_12p_comm["SU2_ch8__R_lin"]
        ),
        "R3_rank4_8p_sgc_crossover_SU2_ch4_vs_SO4_ch2": paired_wilcoxon_contrast(
            (q8_8p_sgc["SU2_ch4__R_lin"] - q8_8p_sgc["SO4_ch2__R_lin"])
            - (d4_8p_sgc["SU2_ch4__R_lin"] - d4_8p_sgc["SO4_ch2__R_lin"])
        ),
        "R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4": paired_wilcoxon_contrast(
            q8_12p_comm["SU2_ch8__R_lin"] - q8_12p_comm["SU2_ch4__R_lin"]
        ),
    }
    apply_holm_bonferroni(primary_tests, p_key="wilcoxon_p_two_sided", out_prefix="holm_wilcoxon", alpha=0.05)
    apply_holm_bonferroni(primary_tests, p_key="tie_perm_p_two_sided", out_prefix="holm_tie_perm", alpha=0.05)

    # --- Pre-Specified Secondary / Exploratory Contrasts ---
    secondary_tests = {
        # Pure rank effects within SO4 and U1
        "rank_SO4_Q8_12p_comm_ch4_vs_ch2": paired_wilcoxon_contrast(q8_12p_comm["SO4_ch4__R_lin"] - q8_12p_comm["SO4_ch2__R_lin"]),
        "rank_U1_Q8_12p_comm_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p_comm["U1_ch8"] - q8_12p_comm["U1_ch4"]),
        "rank_SU2_Q8_12p_ho_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p["SU2_ch8__R_lin"] - q8_12p["SU2_ch4__R_lin"]),
        "rank_SO4_Q8_12p_ho_ch4_vs_ch2": paired_wilcoxon_contrast(q8_12p["SO4_ch4__R_lin"] - q8_12p["SO4_ch2__R_lin"]),
        "rank_U1_Q8_12p_ho_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p["U1_ch8"] - q8_12p["U1_ch4"]),
        "rank_SU2_Q8_12p_coset_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p_ax["SU2_ch8__R_lin"] - q8_12p_ax["SU2_ch4__R_lin"]),
        "rank_U1_Q8_12p_coset_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p_ax["U1_ch8"] - q8_12p_ax["U1_ch4"]),
        # Rank-8 crossover mirror of R3 + arm decompositions of R3 & Rank-8 crossover
        "rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4": paired_wilcoxon_contrast(
            (q8_8p_sgc["SU2_ch8__R_lin"] - q8_8p_sgc["SO4_ch4__R_lin"])
            - (d4_8p_sgc["SU2_ch8__R_lin"] - d4_8p_sgc["SO4_ch4__R_lin"])
        ),
        "R3_arm_Q8_8p_sgc_SU2_ch4_vs_SO4_ch2": paired_wilcoxon_contrast(q8_8p_sgc["SU2_ch4__R_lin"] - q8_8p_sgc["SO4_ch2__R_lin"]),
        "R3_arm_D4_8p_sgc_SU2_ch4_vs_SO4_ch2": paired_wilcoxon_contrast(d4_8p_sgc["SU2_ch4__R_lin"] - d4_8p_sgc["SO4_ch2__R_lin"]),
        "rank8_arm_Q8_8p_sgc_SU2_ch8_vs_SO4_ch4": paired_wilcoxon_contrast(q8_8p_sgc["SU2_ch8__R_lin"] - q8_8p_sgc["SO4_ch4__R_lin"]),
        "rank8_arm_D4_8p_sgc_SU2_ch8_vs_SO4_ch4": paired_wilcoxon_contrast(d4_8p_sgc["SU2_ch8__R_lin"] - d4_8p_sgc["SO4_ch4__R_lin"]),
        # Element-accuracy crossovers (matching d392 P4 form)
        "rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2": paired_wilcoxon_contrast(
            (q8_all["SU2_ch4__R_lin"] - q8_all["SO4_ch2__R_lin"]) - (d4_all["SU2_ch4__R_lin"] - d4_all["SO4_ch2__R_lin"])
        ),
        "rank8_overall_ho_crossover_SU2_ch8_vs_SO4_ch4": paired_wilcoxon_contrast(
            (q8_all["SU2_ch8__R_lin"] - q8_all["SO4_ch4__R_lin"]) - (d4_all["SU2_ch8__R_lin"] - d4_all["SO4_ch4__R_lin"])
        ),
        "rank4_Q8_12p_ho_SU2_ch4_vs_SO4_ch2": paired_wilcoxon_contrast(q8_12p["SU2_ch4__R_lin"] - q8_12p["SO4_ch2__R_lin"]),
        "rank8_Q8_12p_ho_SU2_ch8_vs_SO4_ch4": paired_wilcoxon_contrast(q8_12p["SU2_ch8__R_lin"] - q8_12p["SO4_ch4__R_lin"]),
        "rank4_Q8_12p_comm_U1_ch4_vs_SU2_ch4": paired_wilcoxon_contrast(q8_12p_comm["U1_ch4"] - q8_12p_comm["SU2_ch4__R_lin"]),
        "rank8_Q8_12p_comm_U1_ch8_vs_SU2_ch8": paired_wilcoxon_contrast(q8_12p_comm["U1_ch8"] - q8_12p_comm["SU2_ch8__R_lin"]),
        # Antipodality b(g,h) vs b(h,g) cosine contrasts on 12-pair Q8
        "antipodality_bcos_rank4_SO4_ch2_vs_SU2_ch4": paired_wilcoxon_contrast(q8_12p_bcos["SO4_ch2__R_lin"] - q8_12p_bcos["SU2_ch4__R_lin"]),
        "antipodality_bcos_rank8_SO4_ch4_vs_SU2_ch8": paired_wilcoxon_contrast(q8_12p_bcos["SO4_ch4__R_lin"] - q8_12p_bcos["SU2_ch8__R_lin"]),
        "antipodality_bcos_pure_rank_SU2_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p_bcos["SU2_ch8__R_lin"] - q8_12p_bcos["SU2_ch4__R_lin"]),
        "antipodality_bcos_pure_rank_U1_ch8_vs_ch4": paired_wilcoxon_contrast(q8_12p_bcos["U1_ch8"] - q8_12p_bcos["U1_ch4"]),
        # Abelian Z4xZ2 control contrasts
        "Abelian_rank4_SO4_ch2_vs_SU2_ch4": paired_wilcoxon_contrast(ab_all["SO4_ch2__R_lin"] - ab_all["SU2_ch4__R_lin"]),
        "Abelian_rank8_SO4_ch4_vs_SU2_ch8": paired_wilcoxon_contrast(ab_all["SO4_ch4__R_lin"] - ab_all["SU2_ch8__R_lin"]),
        "Abelian_pure_rank_SU2_ch8_vs_ch4": paired_wilcoxon_contrast(ab_all["SU2_ch8__R_lin"] - ab_all["SU2_ch4__R_lin"]),
        "Abelian_pure_rank_U1_ch8_vs_ch4": paired_wilcoxon_contrast(ab_all["U1_ch8"] - ab_all["U1_ch4"]),
        "Abelian_rank4_U1_ch4_vs_SU2_ch4": paired_wilcoxon_contrast(ab_all["U1_ch4"] - ab_all["SU2_ch4__R_lin"]),
        "Abelian_rank8_U1_ch8_vs_SU2_ch8": paired_wilcoxon_contrast(ab_all["U1_ch8"] - ab_all["SU2_ch8__R_lin"]),
        # Leak detector vs 0.125 across all 6 arms
        **{f"random_table_{a}_vs_0125": paired_wilcoxon_contrast(rt_all[a] - 0.125) for a in ALL_ARMS},
    }

    results = {
        "schema_version": "nonabelian_rank_control_results_v1",
        "prereg_lock": lock_start,
        "execution": {
            "locked_at_utc": lock_start["locked_at_utc"],
            "started_at_utc": started_utc,
            "finished_at_utc": finished_utc,
            "elapsed_sec": float(time.time() - t0),
            "prereg_verified_at_start": True,
            "prereg_verified_at_end": True,
            "library_versions": library_versions(),
        },
        "param_counts": param_counts,
        "gradchecks": gradchecks,
        "confusion_matrices": confusion_matrices,
        "summary": summary,
        "primary_tests_holm4": primary_tests,
        "secondary_tests_exploratory": secondary_tests,
        "raw_runs": raw_runs,
    }

    with open(RESULTS_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n=== SAVED {RESULTS_PATH} in {results['execution']['elapsed_sec']:.1f}s ===", flush=True)
    print(f"\n--- PRIMARY PRE-REGISTERED HOLM FAMILY (R1-R4, n={len(FRESH_SEEDS)} fresh seeds {FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}, 2-sided) ---")
    for k, v in primary_tests.items():
        print(
            f"  {k:46s}: diff={v['mean_diff']:+.4f}+/-{v['sd_diff']:.4f} "
            f"t95=[{v['t95_ci'][0]:+.3f},{v['t95_ci'][1]:+.3f}] "
            f"pos={v['n_pos']}/{v['n_seeds']} neg={v['n_neg']}/{v['n_seeds']} "
            f"pW={v['wilcoxon_p_two_sided']:.6f} hW={v['holm_wilcoxon_p_two_sided']:.6f} "
            f"pPerm={v['tie_perm_p_two_sided']:.6f} hPerm={v['holm_tie_perm_p_two_sided']:.6f} "
            f"rej={v['holm_wilcoxon_reject_005']}",
            flush=True,
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--create-lock", action="store_true")
    g.add_argument("--run-fresh", action="store_true")
    args = ap.parse_args()
    if args.create_lock:
        create_prereg_lock()
    else:
        run_fresh()

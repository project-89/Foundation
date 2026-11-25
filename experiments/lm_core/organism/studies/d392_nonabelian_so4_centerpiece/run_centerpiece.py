"""
Promotion Packet 4c: Pre-Registered Frozen Evaluation Runner for the Tight-Tolerance
Q8/D4/SO(4) Non-Abelian Centerpiece Factorial:
  Transport in {SU2, SO4, U2, R4}  x  Readout in {H_lin, R_lin}  (4x2 = 8 cells)
  + U1_ch8 commutative baseline  ->  9 cells total
  on Q8, D4, Abelian Z4xZ2, and Random 8x8 Leak Detector across n=15 brand-new fresh seeds (311-325).

Strict Ironclad Pre-Registration Discipline (resolving ALL Opus 5.5 audit items):
  - `--create-lock`: hashes ALL code + dev_sweep.json into PREREG_LOCK.json BEFORE any fresh seed runs.
  - `--run-fresh`: runs ALL fresh seeds 311-325 in ONE clean script invocation, calling
    `verify_prereg_lock()` at BOTH start AND end, using strictly <= 2 single-threaded Python
    processes (parent + 1 spawned child), and saving complete untruncated per-split records,
    trained real-batch gradchecks for ALL 9 cells, exact homomorphism residuals, center traces,
    evaluation relaxation residuals, and 8x8 / 4x4 confusion matrices.
  - Primary inference: 4-contrast Holm-Bonferroni family (P1-P4) using exact TWO-SIDED paired
    Wilcoxon signed-rank tests across n=15 independent fresh seeds, with seed-level Student-t
    95% CIs ONLY (zero pseudo-replication, zero anti-conservative bootstrap highlighting).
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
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

from ep_centerpiece import (  # noqa: E402
    CenterpieceTransportEP,
    EVAL_MAX_STEPS,
    EVAL_TOL,
    FACTORIAL_READOUTS,
    FACTORIAL_TRANSPORTS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    cell_name,
    compute_homomorphism_diagnostics,
    run_ep_gradcheck_on_model,
)
from group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    file_sha256,
    make_abelian_splits,
    make_d4_table,
    make_q8_table,
    make_random_table,
    make_random_table_split,
    make_shared_codebook,
    make_stratified_nonabelian_splits,
    make_z4xz2_table,
    quotient_coset_id,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_SWEEP_PATH = os.path.join(OUT_ROOT, "dev_sweep.json")
RESULTS_PATH = os.path.join(OUT_ROOT, "results.json")

DEV_SEEDS = list(range(101, 106))
FRESH_SEEDS = list(range(311, 326))  # n = 15 brand-new unused fresh seeds

FACTORIAL_CELLS = [cell_name(tr, ro) for tr in FACTORIAL_TRANSPORTS for ro in FACTORIAL_READOUTS]
ALL_CELLS = FACTORIAL_CELLS + ["U1_ch8"]

LOCKED_FILES = [
    "group_tasks.py",
    "ep_centerpiece.py",
    "dev_sweep.py",
    "run_centerpiece.py",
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
        "schema_version": "nonabelian_so4_centerpiece_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "cells": ALL_CELLS,
        "relaxation_protocol": {
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_free_steps": PROD_FREE_STEPS,
            "prod_nudge_steps": PROD_NUDGE_STEPS,
            "eval_tol": EVAL_TOL,
            "eval_max_steps": EVAL_MAX_STEPS,
            "gram_normalization": {
                "R": {"SU2": 4.0, "U2": 2.0, "SO4": 1.0, "R4": 1.0, "U1": 1.0},
                "W": {"H_lin": 4.0, "R_lin": 1.0, "U1_lin": 1.0},
                "U": "1.0 identically (direct R^4 / S^3 coordinates)",
            },
        },
        "split_design": {
            "Q8": "4 splits/seed = EXACTLY 2 balanced 8-pair (rev_nc=8, center_x_center=2) + 2 balanced 12-pair (rev_nc=12, center_x_center=4)",
            "D4": "4 splits/seed = EXACTLY 2 balanced 8-pair (rev_nc=8, center_x_center=2) + 2 balanced 12-pair (rev_nc=12, center_x_center=4)",
            "Z4xZ2": "2 balanced 48/16 splits/seed (Abelian control, rev_nc=0)",
            "random_table": "1 balanced 48/16 split/seed (leak detector, chance=0.125)",
        },
        "frozen_cells": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seed means (seeds {FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated item-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) ONLY in primary reporting (median and IQR also logged)",
            "primary_test": f"Exact TWO-SIDED paired Wilcoxon signed-rank test on n={len(FRESH_SEEDS)} independent fresh seeds",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (P1-P4) at family-wise alpha=0.05 (strictly two-sided)",
            "primary_hypotheses": [
                {
                    "id": "P1",
                    "name": "Clean Q8 12-pair accuracy at fixed R_lin (gradient-matched SU2 vs R4)",
                    "formula": "(SU2__R_lin - R4__R_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "P2",
                    "name": "Clean Q8 12-pair accuracy at fixed H_lin (gradient-matched SU2 vs R4)",
                    "formula": "(SU2__H_lin - R4__H_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "P3",
                    "name": "Lie-Group vs Compactness on Q8 12-pair at fixed R_lin (SU2 vs SO4)",
                    "formula": "(SU2__R_lin - SO4__R_lin) on 12-pair Q8",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "P4",
                    "name": "Compact Transport x Group Crossover at fixed R_lin (SU2 vs SO4, Q8 vs D4)",
                    "formula": "[(SU2__R_lin - SO4__R_lin)_Q8] - [(SU2__R_lin - SO4__R_lin)_D4] (overall balanced)",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "Arm decompositions of P4 (SU2 vs SO4 on Q8 overall, D4 overall, 8-pair, 12-pair) at both R_lin and H_lin",
            "Compactness isolation (SO4 vs R4) on Q8 and D4 at both R_lin and H_lin",
            "SU2 vs U2 and SO4 vs U2 on Q8 and D4",
            "Crossover [(SU2 - SO4)_Q8] - [(SU2 - SO4)_D4] at H_lin, marginal {H_lin, R_lin}, and stratified 8-pair / 12-pair",
            "Crossover [(SU2 - R4)_Q8] - [(SU2 - R4)_D4] at R_lin and H_lin",
            "Swapped-order prediction rate (rev_nc_comm_pred_rate) on 12-pair Q8 across all 9 cells",
            "Mechanism diagnostics: gauge-invariant homomorphism residuals, commutator norms, center traces, and 8x8 / 4x4 held-out confusion matrices",
            "Abelian Z4xZ2 control and Random 8x8 table leak detector across all 9 cells",
            "Init AND real-training-batch trained EP gradchecks (sw200 & sw600 on 12-pair Q8, sw600 on 12-pair D4) across ALL 9 cells",
        ],
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"Wrote PREREG_LOCK.json at {lock['locked_at_utc']}", flush=True)
    for fn, h in hashes.items():
        print(f"  {fn:20s}: {h}", flush=True)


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


def _sample_real_batch_no_rng_mutate(model: CenterpieceTransportEP, table: np.ndarray, tr: np.ndarray, seed_tag: int):
    """Sample a real training batch (g1, g2, chosen, rewards) without mutating model.rng."""
    _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
    e = model.mouth_energies(o0)
    logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
    probs = np.exp(logits)
    probs /= np.sum(probs, axis=-1, keepdims=True)
    rng_gc = np.random.default_rng([20261125, 88101, seed_tag])
    ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
    rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
    return (tr[:, 0], tr[:, 1], ch, rw)


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    cell_cfg: dict,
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
    model = CenterpieceTransportEP(
        transport=cell_cfg["transport"],
        readout=cell_cfg["readout"],
        codebook_r32=codes,
        seed=model_seed,
        beta=float(cell_cfg.get("beta", PROD_BETA)),
        neg_scale=float(cell_cfg["neg_scale"]),
        mouth_temp=float(cell_cfg["temp"]),
    )

    sweeps = int(cell_cfg["sweeps"])
    acc_300 = None
    mid_gc = None
    final_rew = 0.0
    for sw in range(1, sweeps + 1):
        final_rew = model.learn_step(
            tr[:, 0], tr[:, 1], oracle,
            lr_W=float(cell_cfg["lr_W"]),
            lr_op=float(cell_cfg["lr_op"]),
            wd_W=float(cell_cfg["wd_W"]),
            wd_op=float(cell_cfg["wd_op"]),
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
        comm_rate = float(np.mean(p_ho_rev == p_twin))
        # Exact 3-way partition on non-commuting held-out items: correct / swapped-order / other-coset
        swapped_true_rate = float(np.mean(p_ho_rev == t_tw))
        q_pred_nc = quotient_coset_id(group_name, p_ho_rev)
        q_true_nc = quotient_coset_id(group_name, t_ho)
        other_coset_nc_rate = float(np.mean(q_pred_nc != q_true_nc)) if q_pred_nc is not None else 0.0
    else:
        rev_acc, rev_c, both_c, both_acc, comm_rate, swapped_true_rate, other_coset_nc_rate = 0.0, 0, 0, 0.0, 0.0, 0.0, 0.0

    # Commutator quotient G / Z(G) accuracy + confusion matrices for Q8 and D4
    true_ho = table[ho[:, 0], ho[:, 1]]
    q_pred = quotient_coset_id(group_name, p_ho)
    q_true = quotient_coset_id(group_name, true_ho)
    ho_axis_acc = float(np.mean(q_pred == q_true)) if q_pred is not None else None

    conf_8 = np.zeros((8, 8), dtype=np.int64)
    for ty, py in zip(true_ho, p_ho):
        conf_8[int(ty), int(py)] += 1
    conf_4 = None
    if q_pred is not None and q_true is not None:
        conf_4 = np.zeros((4, 4), dtype=np.int64)
        for tc, pc in zip(q_true, q_pred):
            conf_4[int(tc), int(pc)] += 1

    hom_diag = None
    if group_name in ("Q8", "D4", "Z4xZ2"):
        hom_diag = compute_homomorphism_diagnostics(model, table, group_name)

    rec = {
        "seed": int(seed),
        "group": group_name,
        "split_idx": s_idx,
        "split_type": split_dict["split_type"],
        "rev_nc_total": int(rev_n),
        "center_x_center_held": int(split_dict["center_x_center_held"]),
        "train_acc": float(tr_acc),
        "train_correct": int(tr_c),
        "train_total": int(tr_n),
        "ho_acc": float(ho_acc),
        "ho_acc_300": float(acc_300),
        "ho_correct": int(ho_c),
        "ho_total": int(ho_n),
        "ho_axis_acc": ho_axis_acc,
        "rev_nc_acc": float(rev_acc),
        "rev_nc_correct": int(rev_c),
        "rev_nc_both_acc": float(both_acc),
        "rev_nc_both_correct": int(both_c),
        "rev_nc_comm_pred_rate": float(comm_rate),
        "rev_nc_swapped_label_rate": float(swapped_true_rate),
        "rev_nc_other_coset_rate": float(other_coset_nc_rate),
        "free_res": float(np.median(model.free_res_log)),
        "p95_free_res": float(np.percentile(model.free_res_log, 95)),
        "max_free_res": float(np.max(model.free_res_log)),
        "nudge_res": float(np.median(model.nudge_res_log)),
        "p95_nudge_res": float(np.percentile(model.nudge_res_log, 95)),
        "max_nudge_res": float(np.max(model.nudge_res_log)),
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
        "r4_clip_hits": int(model.r4_clip_hits),
        "final_reward_rate": float(final_rew),
        "oracle_queries": int(oracle.n_queries),
        "homomorphism": hom_diag,
    }
    return rec, conf_8, conf_4, mid_gc, (model if return_model else None)


def _worker_run_cells(cell_names: list[str], frozen_cells: dict, worker_tag: str) -> dict:
    q8 = make_q8_table()
    d4 = make_d4_table()
    z4z2 = make_z4xz2_table()

    q8_splits = {s: make_stratified_nonabelian_splits(q8, "Q8", s, n_8pair=2, n_12pair=2) for s in FRESH_SEEDS}
    d4_splits = {s: make_stratified_nonabelian_splits(d4, "D4", s, n_8pair=2, n_12pair=2) for s in FRESH_SEEDS}
    ab_splits = {s: make_abelian_splits(z4z2, s, n_splits=2) for s in FRESH_SEEDS}
    rt_tables = {s: make_random_table(s) for s in FRESH_SEEDS}
    rt_splits = {s: make_random_table_split(rt_tables[s], s) for s in FRESH_SEEDS}

    out = {
        "gradchecks": [],
        "param_counts": {},
        "confusion_matrices": {"Q8": {}, "D4": {}},
        "Q8": {},
        "D4": {},
        "Z4xZ2": {},
        "random_table": {},
    }

    for cname in cell_names:
        cfg = frozen_cells[cname]
        tc = time.time()

        # 1. Untrained-init EP gradchecks (ideal + finite_beta_prod)
        m_init = CenterpieceTransportEP(
            transport=cfg["transport"], readout=cfg["readout"],
            codebook_r32=make_shared_codebook(42), seed=42, w_init_scale=0.25,
            beta=float(cfg.get("beta", PROD_BETA)),
            neg_scale=float(cfg["neg_scale"]),
        )
        out["param_counts"][cname] = m_init.param_counts()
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
                # Run real-batch gradcheck on first 12-pair split (split_idx == 2) of seed 311!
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
        out["Q8"][cname] = q8_runs
        out["confusion_matrices"]["Q8"][cname] = {
            "8-pair_8x8": q8_c8["8-pair"].tolist(),
            "12-pair_8x8": q8_c8["12-pair"].tolist(),
            "8-pair_coset_4x4": q8_c4["8-pair"].tolist(),
            "12-pair_coset_4x4": q8_c4["12-pair"].tolist(),
        }

        # 3. Trained real-batch EP gradchecks on 12-pair Q8 (seed 311, split 2, sweep 600: ideal + prod!)
        tr_q8 = trained_q8_sp["train_pairs"]
        batch_q8_600 = _sample_real_batch_no_rng_mutate(trained_q8_ckpt, q8, tr_q8, seed_tag=311600)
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
        out["D4"][cname] = d4_runs
        out["confusion_matrices"]["D4"][cname] = {
            "8-pair_8x8": d4_c8["8-pair"].tolist(),
            "12-pair_8x8": d4_c8["12-pair"].tolist(),
            "8-pair_coset_4x4": d4_c4["8-pair"].tolist(),
            "12-pair_coset_4x4": d4_c4["12-pair"].tolist(),
        }

        # 5. Trained real-batch EP gradcheck on 12-pair D4 (seed 311, split 2, sweep 600)
        tr_d4 = trained_d4_sp["train_pairs"]
        batch_d4_600 = _sample_real_batch_no_rng_mutate(trained_d4_ckpt, d4, tr_d4, seed_tag=311601)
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
        out["Z4xZ2"][cname] = ab_runs

        # 7. Random 8x8 table leak detector (n=15 seeds x 1 balanced split)
        rt_runs = []
        for s in FRESH_SEEDS:
            rec, _, _, _, _ = run_single_episode(rt_tables[s], "random_table", cfg, s, rt_splits[s])
            rt_runs.append(rec)
        out["random_table"][cname] = rt_runs

        q8_8 = float(np.mean([r["ho_acc"] for r in q8_runs if r["split_type"] == "8-pair"]))
        q8_12 = float(np.mean([r["ho_acc"] for r in q8_runs if r["split_type"] == "12-pair"]))
        d4_8 = float(np.mean([r["ho_acc"] for r in d4_runs if r["split_type"] == "8-pair"]))
        d4_12 = float(np.mean([r["ho_acc"] for r in d4_runs if r["split_type"] == "12-pair"]))
        ab_m = float(np.mean([r["ho_acc"] for r in ab_runs]))
        rt_m = float(np.mean([r["ho_acc"] for r in rt_runs]))
        min_pr_cos = min(
            min(v["cosine"] for v in g["blocks"].values())
            for g in out["gradchecks"]
            if g["cell"] == cname and g["regime"] == "finite_beta_prod"
        )
        eres_max = max(r["eval_res_max"] for r in q8_runs + d4_runs + ab_runs + rt_runs)
        print(
            f"[{worker_tag}] {cname:11s} ({time.time()-tc:5.1f}s) | "
            f"Q8={0.5*(q8_8+q8_12):.3f} (8p={q8_8:.3f},12p={q8_12:.3f}) | "
            f"D4={0.5*(d4_8+d4_12):.3f} (8p={d4_8:.3f},12p={d4_12:.3f}) | "
            f"Z4xZ2={ab_m:.3f} | rand={rt_m:.3f} | min_pr_cos={min_pr_cos:.5f} | max_eres={eres_max:.1e}",
            flush=True,
        )
    return out


def _child_worker_entry(cell_names: list[str], frozen_cells: dict, tmp_path: str) -> None:
    res = _worker_run_cells(cell_names, frozen_cells, "W2")
    with open(tmp_path, "w") as f:
        json.dump(res, f)


# =============================================================================
# Non-Pseudo-Replicated Seed-Level Statistics & Holm-Bonferroni Primary Tests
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


def summarize_group_runs(runs: list[dict], split_filter: str | None = None) -> dict:
    """Compute strictly seed-level (n=15) summary for a cell on a group (optionally filtered by split_type)."""
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    seed_ho, seed_tr, seed_ho300, seed_both, seed_comm, seed_swap, seed_other, seed_axis = [], [], [], [], [], [], [], []
    seed_opt_anti, seed_orth_anti, seed_comm_norm, seed_ztr = [], [], [], []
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
        if sr[0]["homomorphism"] is not None:
            seed_opt_anti.append(float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sr])))
            seed_orth_anti.append(float(np.mean([r["homomorphism"]["orth_gauge_anti_res_mean"] for r in sr])))
            seed_comm_norm.append(float(np.mean([r["homomorphism"]["commutator_norm_mean"] for r in sr])))
            if sr[0]["homomorphism"]["center_trace_mean"] is not None:
                seed_ztr.append(float(np.mean([r["homomorphism"]["center_trace_mean"] for r in sr])))

    out = {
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
        "homomorphism_summary": {
            "opt_gauge_rel_anti_res": seed_level_ci(np.array(seed_opt_anti)),
            "orth_gauge_anti_res": seed_level_ci(np.array(seed_orth_anti)),
            "commutator_norm": seed_level_ci(np.array(seed_comm_norm)),
            "center_trace": seed_level_ci(np.array(seed_ztr)) if seed_ztr else None,
        } if seed_opt_anti else None,
        "med_free_res": float(np.median([r["free_res"] for r in sub])),
        "p95_free_res_max": float(np.max([r["p95_free_res"] for r in sub])),
        "med_nudge_res": float(np.median([r["nudge_res"] for r in sub])),
        "p95_nudge_res_max": float(np.max([r["p95_nudge_res"] for r in sub])),
        "med_free_steps": float(np.median([r["med_free_steps"] for r in sub])),
        "med_nudge_steps": float(np.median([r["med_nudge_steps"] for r in sub])),
        "eval_res_max": float(np.max([r["eval_res_max"] for r in sub])),
        "eval_steps_max": int(np.max([r["eval_steps_max"] for r in sub])),
        "max_op_spec_norm": float(np.max([r["max_op_spec_norm"] for r in sub])),
        "total_r4_clip_hits": int(sum(r["r4_clip_hits"] for r in sub)),
    }
    return out


def paired_wilcoxon_contrast(diffs: np.ndarray) -> dict:
    """Exact TWO-SIDED paired Wilcoxon signed-rank test on n=15 independent seed-level contrast values."""
    d = np.asarray(diffs, dtype=np.float64)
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
        "seed_diffs": [float(v) for v in d],
    }


def apply_holm_bonferroni(tests: dict[str, dict], p_key: str = "wilcoxon_p_two_sided", alpha: float = 0.05) -> None:
    """In-place Holm-Bonferroni adjusted p-values and rejection indicators across the test dict."""
    keys = list(tests.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: tests[k][p_key])
    running_max = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, tests[k][p_key] * (m - rank))
        running_max = max(running_max, adj)
        tests[k]["holm_p_two_sided"] = float(running_max)
        tests[k]["holm_reject_005"] = bool(running_max < alpha)


def seed_means_array(runs: list[dict], metric: str = "ho_acc", split_filter: str | None = None) -> np.ndarray:
    sub = [r for r in runs if (split_filter is None or r["split_type"] == split_filter)]
    return np.array([float(np.mean([r[metric] for r in sub if r["seed"] == s])) for s in FRESH_SEEDS], dtype=np.float64)


def run_fresh() -> None:
    lock_start = verify_prereg_lock()
    started_utc = utc_now_iso()
    assert started_utc >= lock_start["locked_at_utc"], "Fresh run started before lock timestamp!"
    t0 = time.time()

    # Warm up Numba cache once in parent before spawning 1 child process
    codes0 = make_shared_codebook(FRESH_SEEDS[0])
    for tr, ro in [("SU2", "H_lin"), ("U1", "U1_lin")]:
        m = CenterpieceTransportEP(tr, ro, codes0, seed=1)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Strictly <= 2 single-threaded Python processes: parent runs half_a, 1 child runs half_b
    # Balance the 2 R4 cells evenly across the 2 workers:
    half_a = ["SU2__H_lin", "SO4__R_lin", "U2__R_lin", "R4__H_lin"]
    half_b = ["SU2__R_lin", "SO4__H_lin", "U2__H_lin", "R4__R_lin", "U1_ch8"]
    assert sorted(half_a + half_b) == sorted(ALL_CELLS)

    tmp_b = os.path.join(OUT_ROOT, "_fresh_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_worker_entry, args=(half_b, lock_start["frozen_cells"], tmp_b))
    p.start()
    res_a = _worker_run_cells(half_a, lock_start["frozen_cells"], "W1")
    p.join()
    assert p.exitcode == 0, f"Child worker W2 failed with exit code {p.exitcode}"
    with open(tmp_b) as f:
        res_b = json.load(f)
    os.remove(tmp_b)

    # Verify PREREG_LOCK.json AGAIN at the end of fresh evaluation!
    lock_end = verify_prereg_lock()
    assert lock_end["code_and_dev_sha256"] == lock_start["code_and_dev_sha256"]
    finished_utc = utc_now_iso()

    gradchecks = res_a["gradchecks"] + res_b["gradchecks"]
    param_counts = {c: (res_a["param_counts"][c] if c in res_a["param_counts"] else res_b["param_counts"][c]) for c in ALL_CELLS}
    confusion_matrices = {
        grp: {c: (res_a["confusion_matrices"][grp][c] if c in res_a["confusion_matrices"][grp] else res_b["confusion_matrices"][grp][c]) for c in ALL_CELLS}
        for grp in ("Q8", "D4")
    }
    raw_runs = {
        grp: {c: (res_a[grp][c] if c in res_a[grp] else res_b[grp][c]) for c in ALL_CELLS}
        for grp in ("Q8", "D4", "Z4xZ2", "random_table")
    }

    # Build stratified + overall summaries (strictly seed-level n=15)
    summary = {
        "Q8": {
            "overall": {c: summarize_group_runs(raw_runs["Q8"][c], None) for c in ALL_CELLS},
            "8-pair": {c: summarize_group_runs(raw_runs["Q8"][c], "8-pair") for c in ALL_CELLS},
            "12-pair": {c: summarize_group_runs(raw_runs["Q8"][c], "12-pair") for c in ALL_CELLS},
        },
        "D4": {
            "overall": {c: summarize_group_runs(raw_runs["D4"][c], None) for c in ALL_CELLS},
            "8-pair": {c: summarize_group_runs(raw_runs["D4"][c], "8-pair") for c in ALL_CELLS},
            "12-pair": {c: summarize_group_runs(raw_runs["D4"][c], "12-pair") for c in ALL_CELLS},
        },
        "Z4xZ2": {
            "overall": {c: summarize_group_runs(raw_runs["Z4xZ2"][c], None) for c in ALL_CELLS},
        },
        "random_table": {
            "overall": {c: summarize_group_runs(raw_runs["random_table"][c], None) for c in ALL_CELLS},
        },
    }

    q8_all = {c: seed_means_array(raw_runs["Q8"][c], "ho_acc", None) for c in ALL_CELLS}
    q8_8p = {c: seed_means_array(raw_runs["Q8"][c], "ho_acc", "8-pair") for c in ALL_CELLS}
    q8_12p = {c: seed_means_array(raw_runs["Q8"][c], "ho_acc", "12-pair") for c in ALL_CELLS}
    d4_all = {c: seed_means_array(raw_runs["D4"][c], "ho_acc", None) for c in ALL_CELLS}
    d4_8p = {c: seed_means_array(raw_runs["D4"][c], "ho_acc", "8-pair") for c in ALL_CELLS}
    d4_12p = {c: seed_means_array(raw_runs["D4"][c], "ho_acc", "12-pair") for c in ALL_CELLS}
    ab_all = {c: seed_means_array(raw_runs["Z4xZ2"][c], "ho_acc", None) for c in ALL_CELLS}
    rt_all = {c: seed_means_array(raw_runs["random_table"][c], "ho_acc", None) for c in ALL_CELLS}
    q8_12p_comm = {c: seed_means_array(raw_runs["Q8"][c], "rev_nc_comm_pred_rate", "12-pair") for c in ALL_CELLS}

    # --- Pre-Declared Primary Holm Family (P1-P4, m=4, strictly two-sided exact paired Wilcoxon) ---
    primary_tests = {
        "P1_Q8_12pair_SU2_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(q8_12p["SU2__R_lin"] - q8_12p["R4__R_lin"]),
        "P2_Q8_12pair_SU2_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(q8_12p["SU2__H_lin"] - q8_12p["R4__H_lin"]),
        "P3_Q8_12pair_SU2_R_lin_vs_SO4_R_lin": paired_wilcoxon_contrast(q8_12p["SU2__R_lin"] - q8_12p["SO4__R_lin"]),
        "P4_crossover_SU2_vs_SO4_fixed_R_lin": paired_wilcoxon_contrast(
            (q8_all["SU2__R_lin"] - q8_all["SO4__R_lin"]) - (d4_all["SU2__R_lin"] - d4_all["SO4__R_lin"])
        ),
    }
    apply_holm_bonferroni(primary_tests, p_key="wilcoxon_p_two_sided", alpha=0.05)

    # --- Pre-Specified Secondary / Exploratory Analyses (clearly separated from P1-P4!) ---
    secondary_tests = {
        # Arm decompositions of P4 (R_lin) & H_lin mirror
        "P4_arm_Q8_overall_SU2_vs_SO4_R_lin": paired_wilcoxon_contrast(q8_all["SU2__R_lin"] - q8_all["SO4__R_lin"]),
        "P4_arm_D4_overall_SU2_vs_SO4_R_lin": paired_wilcoxon_contrast(d4_all["SU2__R_lin"] - d4_all["SO4__R_lin"]),
        "P4_8pair_crossover_SU2_vs_SO4_R_lin": paired_wilcoxon_contrast(
            (q8_8p["SU2__R_lin"] - q8_8p["SO4__R_lin"]) - (d4_8p["SU2__R_lin"] - d4_8p["SO4__R_lin"])
        ),
        "P4_12pair_crossover_SU2_vs_SO4_R_lin": paired_wilcoxon_contrast(
            (q8_12p["SU2__R_lin"] - q8_12p["SO4__R_lin"]) - (d4_12p["SU2__R_lin"] - d4_12p["SO4__R_lin"])
        ),
        "Q8_12pair_SU2_H_lin_vs_SO4_H_lin": paired_wilcoxon_contrast(q8_12p["SU2__H_lin"] - q8_12p["SO4__H_lin"]),
        "Q8_overall_SU2_H_lin_vs_SO4_H_lin": paired_wilcoxon_contrast(q8_all["SU2__H_lin"] - q8_all["SO4__H_lin"]),
        "D4_overall_SU2_H_lin_vs_SO4_H_lin": paired_wilcoxon_contrast(d4_all["SU2__H_lin"] - d4_all["SO4__H_lin"]),
        "crossover_SU2_vs_SO4_fixed_H_lin": paired_wilcoxon_contrast(
            (q8_all["SU2__H_lin"] - q8_all["SO4__H_lin"]) - (d4_all["SU2__H_lin"] - d4_all["SO4__H_lin"])
        ),
        # Pure compactness contrast: SO(4) vs R4
        "Q8_12pair_SO4_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(q8_12p["SO4__R_lin"] - q8_12p["R4__R_lin"]),
        "Q8_overall_SO4_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(q8_all["SO4__R_lin"] - q8_all["R4__R_lin"]),
        "D4_overall_SO4_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(d4_all["SO4__R_lin"] - d4_all["R4__R_lin"]),
        "Q8_12pair_SO4_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(q8_12p["SO4__H_lin"] - q8_12p["R4__H_lin"]),
        "Q8_overall_SO4_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(q8_all["SO4__H_lin"] - q8_all["R4__H_lin"]),
        "D4_overall_SO4_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(d4_all["SO4__H_lin"] - d4_all["R4__H_lin"]),
        # Direct Track 4b comparisons: SU2 vs R4 overall & crossovers
        "Q8_overall_SU2_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(q8_all["SU2__R_lin"] - q8_all["R4__R_lin"]),
        "D4_overall_SU2_R_lin_vs_R4_R_lin": paired_wilcoxon_contrast(d4_all["SU2__R_lin"] - d4_all["R4__R_lin"]),
        "crossover_SU2_vs_R4_fixed_R_lin": paired_wilcoxon_contrast(
            (q8_all["SU2__R_lin"] - q8_all["R4__R_lin"]) - (d4_all["SU2__R_lin"] - d4_all["R4__R_lin"])
        ),
        "Q8_overall_SU2_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(q8_all["SU2__H_lin"] - q8_all["R4__H_lin"]),
        "D4_overall_SU2_H_lin_vs_R4_H_lin": paired_wilcoxon_contrast(d4_all["SU2__H_lin"] - d4_all["R4__H_lin"]),
        "crossover_SU2_vs_R4_fixed_H_lin": paired_wilcoxon_contrast(
            (q8_all["SU2__H_lin"] - q8_all["R4__H_lin"]) - (d4_all["SU2__H_lin"] - d4_all["R4__H_lin"])
        ),
        # U2 comparisons
        "Q8_12pair_SU2_R_lin_vs_U2_R_lin": paired_wilcoxon_contrast(q8_12p["SU2__R_lin"] - q8_12p["U2__R_lin"]),
        "D4_overall_SO4_R_lin_vs_U2_R_lin": paired_wilcoxon_contrast(d4_all["SO4__R_lin"] - d4_all["U2__R_lin"]),
        # Swapped-order (commutative collapse) contrasts on 12-pair Q8
        "Q8_12pair_comm_rate_SU2_vs_R4_R_lin": paired_wilcoxon_contrast(q8_12p_comm["SU2__R_lin"] - q8_12p_comm["R4__R_lin"]),
        "Q8_12pair_comm_rate_SU2_vs_SO4_R_lin": paired_wilcoxon_contrast(q8_12p_comm["SU2__R_lin"] - q8_12p_comm["SO4__R_lin"]),
        "Q8_12pair_comm_rate_SO4_vs_R4_R_lin": paired_wilcoxon_contrast(q8_12p_comm["SO4__R_lin"] - q8_12p_comm["R4__R_lin"]),
        "Q8_12pair_comm_rate_SU2_vs_R4_H_lin": paired_wilcoxon_contrast(q8_12p_comm["SU2__H_lin"] - q8_12p_comm["R4__H_lin"]),
        "Q8_12pair_comm_rate_SU2_vs_SO4_H_lin": paired_wilcoxon_contrast(q8_12p_comm["SU2__H_lin"] - q8_12p_comm["SO4__H_lin"]),
        # Readout effects within each transport
        "readout_H_vs_R_Q8_SU2": paired_wilcoxon_contrast(q8_all["SU2__H_lin"] - q8_all["SU2__R_lin"]),
        "readout_H_vs_R_Q8_SO4": paired_wilcoxon_contrast(q8_all["SO4__H_lin"] - q8_all["SO4__R_lin"]),
        "readout_H_vs_R_Q8_R4": paired_wilcoxon_contrast(q8_all["R4__H_lin"] - q8_all["R4__R_lin"]),
        "readout_H_vs_R_D4_SU2": paired_wilcoxon_contrast(d4_all["SU2__H_lin"] - d4_all["SU2__R_lin"]),
        "readout_H_vs_R_D4_SO4": paired_wilcoxon_contrast(d4_all["SO4__H_lin"] - d4_all["SO4__R_lin"]),
        # Chance tests on 12-pair Q8 and leak detector
        "Q8_12pair_SU2_H_lin_vs_chance": paired_wilcoxon_contrast(q8_12p["SU2__H_lin"] - 0.125),
        "Q8_12pair_SU2_R_lin_vs_chance": paired_wilcoxon_contrast(q8_12p["SU2__R_lin"] - 0.125),
        "Q8_12pair_SO4_R_lin_vs_chance": paired_wilcoxon_contrast(q8_12p["SO4__R_lin"] - 0.125),
        "Q8_12pair_R4_R_lin_vs_chance": paired_wilcoxon_contrast(q8_12p["R4__R_lin"] - 0.125),
        "Abelian_U1_vs_chance": paired_wilcoxon_contrast(ab_all["U1_ch8"] - 0.125),
        "Abelian_SO4_R_lin_vs_SU2_R_lin": paired_wilcoxon_contrast(ab_all["SO4__R_lin"] - ab_all["SU2__R_lin"]),
    }

    # Marginal means across the 4x2 factorial
    marginals = {}
    for grp, arr_map in [("Q8_overall", q8_all), ("Q8_12pair", q8_12p), ("D4_overall", d4_all), ("D4_12pair", d4_12p), ("Z4xZ2", ab_all)]:
        by_tr = {
            tr: seed_level_ci(np.mean([arr_map[cell_name(tr, ro)] for ro in FACTORIAL_READOUTS], axis=0))
            for tr in FACTORIAL_TRANSPORTS
        }
        by_ro = {
            ro: seed_level_ci(np.mean([arr_map[cell_name(tr, ro)] for tr in FACTORIAL_TRANSPORTS], axis=0))
            for ro in FACTORIAL_READOUTS
        }
        marginals[grp] = {"by_transport": by_tr, "by_readout": by_ro}

    # Marginal SU2 vs SO4 crossover averaged over {H_lin, R_lin}
    q8_tr_su2 = np.mean([q8_all["SU2__H_lin"], q8_all["SU2__R_lin"]], axis=0)
    q8_tr_so4 = np.mean([q8_all["SO4__H_lin"], q8_all["SO4__R_lin"]], axis=0)
    d4_tr_su2 = np.mean([d4_all["SU2__H_lin"], d4_all["SU2__R_lin"]], axis=0)
    d4_tr_so4 = np.mean([d4_all["SO4__H_lin"], d4_all["SO4__R_lin"]], axis=0)
    secondary_tests["marginal_crossover_SU2_vs_SO4"] = paired_wilcoxon_contrast(
        (q8_tr_su2 - q8_tr_so4) - (d4_tr_su2 - d4_tr_so4)
    )

    results = {
        "schema_version": "nonabelian_so4_centerpiece_results_v1",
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
        "factorial_marginals": marginals,
        "primary_tests_holm4": primary_tests,
        "secondary_tests_exploratory": secondary_tests,
        "raw_runs": raw_runs,
    }

    with open(RESULTS_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n=== SAVED {RESULTS_PATH} in {results['execution']['elapsed_sec']:.1f}s ===", flush=True)
    print(f"\n--- PRIMARY PRE-REGISTERED HOLM FAMILY (n={len(FRESH_SEEDS)} fresh seeds {FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}, 2-sided Wilcoxon) ---")
    for k, v in primary_tests.items():
        print(
            f"  {k:40s}: diff={v['mean_diff']:+.4f}±{v['sd_diff']:.4f} "
            f"t95=[{v['t95_ci'][0]:+.3f},{v['t95_ci'][1]:+.3f}] "
            f"pos={v['n_pos']}/{v['n_seeds']} neg={v['n_neg']}/{v['n_seeds']} "
            f"p2={v['wilcoxon_p_two_sided']:.6f} holm_p={v['holm_p_two_sided']:.6f} reject={v['holm_reject_005']}",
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

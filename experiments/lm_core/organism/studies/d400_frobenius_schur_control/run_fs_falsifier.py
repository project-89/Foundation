"""
Part 2: Pre-Registered Frobenius-Schur Group-Family Falsifier (`frobenius_schur_control/`)
Tests Opus 5.5's exact falsifiable hypothesis (d395 C5) on TWO brand-new matched-order pairs:
  - Order 12 (G/Z ~= D3): Dic3 (FS = -1, embeds in SU(2)) vs D6 (FS = +1, real, no faithful SU(2) image)
  - Order 16 (G/Z ~= D4): Q16  (FS = -1, embeds in SU(2)) vs D8 (FS = +1, real, no faithful SU(2) image)
across n=15 brand-new unused fresh seeds (341-355) and 5 arms:
  - Rank 4 matched: SU2_ch4__R_lin, SO4_ch2__R_lin, U1_ch4
  - Rank 8 matched: SU2_ch8__R_lin, SO4_ch4__R_lin (also giving exact width-matched SU2_ch4 vs SO4_ch4!)
plus balanced random_12 & random_16 leak detectors and init + trained real-batch EP gradchecks.

Strict Pre-Registration Discipline:
  - `--create-lock`: hashes ALL code + dev_sweep_fs.json into PREREG_LOCK.json BEFORE any fresh seed runs.
  - `--run-fresh`: verifies PREREG_LOCK.json at BOTH start AND end, runs all 5 arms across seeds 341-355
    in ONE clean invocation using strictly <= 2 single-threaded Python processes (parent + 1 child).
  - Pre-registered Primary Holm-Bonferroni Family (FS1-FS4, m=4, strictly two-sided exact tie-corrected
    permutation p with round(12) rational tie-rounding, alpha=0.05):
      FS1: Order-12 (Dic3 vs D6) witnessed element-accuracy crossover (SU2_ch4 - SO4_ch2)
      FS2: Order-16 (Q16  vs D8) witnessed element-accuracy crossover (SU2_ch4 - SO4_ch2)
      FS3: Order-16 (Q16  vs D8) witnessed sign|coset crossover (SU2_ch4 - SO4_ch2)
      FS4: Order-16 Q16 1-orient z-anti-commuting swapped-order collapse (SO4_ch2 - SU2_ch4 comm_rate)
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/frobenius_schur_control"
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

from ep_fs_engine import (  # noqa: E402
    ALL_ARMS,
    EVAL_MAX_STEPS,
    EVAL_TOL,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    FrobeniusSchurTransportEP,
    compute_c1_antipodality_diagnostics,
    compute_homomorphism_diagnostics,
    run_ep_gradcheck_on_model,
)
from fs_group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    central_quotient_coset_id,
    file_sha256,
    group_z_idx,
    latin_square_baseline,
    make_d6_table,
    make_d8_table,
    make_dic3_table,
    make_order12_splits,
    make_order16_splits,
    make_q16_table,
    make_random_table_splits,
    make_shared_codebook,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_SWEEP_PATH = os.path.join(OUT_ROOT, "dev_sweep_fs.json")
RESULTS_PATH = os.path.join(OUT_ROOT, "results_fs.json")

DEV_SEEDS = list(range(101, 106))
FRESH_SEEDS = list(range(341, 356))  # n = 15 brand-new unused fresh seeds

LOCKED_FILES = [
    "fs_group_tasks.py",
    "ep_fs_engine.py",
    "dev_sweep_fs.py",
    "run_fs_falsifier.py",
    "dev_sweep_fs.json",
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
    assert os.path.exists(DEV_SWEEP_PATH), "dev_sweep_fs.json must exist before creating PREREG_LOCK.json!"
    dev = json.load(open(DEV_SWEEP_PATH))
    assert dev["dev_all_seeds"] == DEV_SEEDS, "dev_sweep_fs.json must only use dev seeds 101-105!"
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "frobenius_schur_control_prereg_v1",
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
                "U": "1.0 identically",
            },
        },
        "split_design": {
            "Dic3_and_D6": (
                "Order 12 (Z={0,3}, G/Z ~= D3, [G,G]={0,2,4}, 0 z-anti pairs; even k required by Hall-Paige theorem for Dic3): "
                "1 witnessed split (k=4, 48 held-out / 96 train, 24/36 NC held out, 12 NC pairs witnessed in both orientations, cxc=2) "
                "+ 1 1-orient split (k=6, 72 held-out / 72 train, ALL 36/36 NC held out in 1 orientation, cxc=4) per seed."
            ),
            "Q16_and_D8": (
                "Order 16 (Z={0,4}, G/Z ~= D4, [G,G]={0,2,4,6}, 24 unordered z-anti pairs gh=z(hg)): "
                "1 witnessed split (k=4, 64 held-out / 192 train, 40/72 NC = 12 z-anti + 28 non-z NC held out, cxc=2) "
                "+ 1 1-orient split (k=7, 112 held-out / 144 train, ALL 72/72 NC = 24 z-anti + 48 non-z NC held out in 1 orientation, cxc=4) per seed."
            ),
            "random_12": "1 balanced k=4 (48 held-out / 96 train) random 12x12 table per seed (leak detector, chance = 1/12 = 0.08333).",
            "random_16": "1 balanced k=4 (64 held-out / 192 train) random 16x16 table per seed (leak detector, chance = 1/16 = 0.06250).",
        },
        "frozen_arms_by_order": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seeds ({FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated item-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) plus median and IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected signed-rank permutation test with round(12) rational tie-rounding (primary p); scipy exact Wilcoxon also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (FS1-FS4) at family-wise alpha=0.05 (strictly two-sided)",
            "preregistered_verdict_rule": (
                "Frobenius-Schur hypothesis CONFIRMED AT BOTH ORDERS if FS1, FS2, FS3, and FS4 ALL reject at Holm alpha=0.05 in the predicted positive direction "
                "(SU2 > SO4 on FS=-1 groups Dic3/Q16 relative to FS=+1 groups D6/D8, and SO4 > SU2 on Q16 1-orient z-anti comm_rate); "
                "PARTIAL SUPPORT if a proper subset of FS1-FS4 rejects in the predicted direction; "
                "FALSIFIED if zero of FS1-FS4 reject in the predicted direction (or if any rejects significantly in the opposite direction)."
            ),
            "primary_hypotheses": [
                {
                    "id": "FS1",
                    "name": "Order-12 (Dic3 vs D6) Rank-4 Element-Accuracy Crossover (witnessed split, 0 z-anti pairs)",
                    "formula": "[(ho_acc(SU2_ch4) - ho_acc(SO4_ch2))_Dic3] - [(ho_acc(SU2_ch4) - ho_acc(SO4_ch2))_D6] on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "FS2",
                    "name": "Order-16 (Q16 vs D8) Rank-4 Element-Accuracy Crossover (witnessed split)",
                    "formula": "[(ho_acc(SU2_ch4) - ho_acc(SO4_ch2))_Q16] - [(ho_acc(SU2_ch4) - ho_acc(SO4_ch2))_D8] on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "FS3",
                    "name": "Order-16 (Q16 vs D8) Rank-4 sign|coset Crossover (witnessed split, exact d395 R3 generalization)",
                    "formula": "[(sgc(SU2_ch4) - sgc(SO4_ch2))_Q16] - [(sgc(SU2_ch4) - sgc(SO4_ch2))_D8] on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "FS4",
                    "name": "Order-16 Q16 1-Orient z-Anti-Commuting Swapped-Order Collapse (SO4_ch2 - SU2_ch4)",
                    "formula": "z_anti_comm_pred_rate(SO4_ch2) - z_anti_comm_pred_rate(SU2_ch4) on 1-orient Q16",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "Rank-8 matched (SU2_ch8 vs SO4_ch4) replications of FS1-FS4 (both arms have D_T2 >= 16, eliminating N=16 linear readout bottleneck)",
            "Width-matched (SU2_ch4 vs SO4_ch4, identical D_T2=16, W=512) replications of FS1-FS4",
            "Order-12 (Dic3 vs D6) witnessed sign|coset crossovers at Rank-4, Rank-8, and Width-matched",
            "FS4 swapped-label companion (z_anti_swapped_label_rate) and all-NC comm_pred_rate on Q16 1-orient and Dic3 1-orient",
            "Abelian U1_ch4 vs SU2_ch4 crossovers (Order 12, Order 16, Q16 1-orient z-anti collapse)",
            "Individual group arm contrasts (Dic3, D6, Q16, D8 separately) and center x center block flips on 1-orient splits",
            "C1 feedforward M(R(h))U(g) and clamped-output (o==0) b_{o=0} antipodality across all 5 arms and 4 groups",
            "Exact z-partner exclusion counts and confusion matrices across all 5 arms x 4 groups x 2 strata",
            "Gauge-invariant homomorphism residuals and center traces Tr(R_hat(z))/4",
            "Separately reported leak detectors (random_12, random_16; explicitly split OUT of substantive BH-FDR family)",
            "Init and trained real-train-batch EP gradchecks across all 5 arms and both orders (N=12, N=16)",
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
            raise RuntimeError(f"PREREG LOCK VIOLATION on {fn}: expected {expected}, got {got}!")
    return lock


def _sample_real_batch_no_rng_mutate(model: FrobeniusSchurTransportEP, table: np.ndarray, tr: np.ndarray, seed_tag: int):
    _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
    e = model.mouth_energies(o0)
    logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
    probs = np.exp(logits); probs /= np.sum(probs, axis=-1, keepdims=True)
    rng_gc = np.random.default_rng([20261126, 88109, table.shape[0], seed_tag])
    ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
    rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
    return (tr[:, 0], tr[:, 1], ch, rw)


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    arm_cfg: dict,
    seed: int,
    split_dict: dict,
    return_model: bool = False,
) -> tuple:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    rev_nc = split_dict["heldout_is_rev_noncomm"]
    rev_za = split_dict["heldout_is_rev_z_anti"]
    s_idx = int(split_dict["split_idx"])

    oracle = BinaryRewardOracle(table)
    g_tag = sum(ord(c) for c in group_name)
    model_seed = int(seed) * 1000 + N * 100 + g_tag * 17 + s_idx
    model = FrobeniusSchurTransportEP(
        arm=arm_cfg["arm"],
        codebook_r32=codes,
        seed=model_seed,
        n_symbols=N,
        beta=float(arm_cfg.get("beta", PROD_BETA)),
        neg_scale=float(arm_cfg["neg_scale"]),
        mouth_temp=float(arm_cfg["temp"]),
    )

    sweeps = int(arm_cfg["sweeps"])
    half_sw = sweeps // 2
    acc_mid = 0.0
    final_rew = 0.0
    for sw in range(1, sweeps + 1):
        final_rew = model.learn_step(
            tr[:, 0], tr[:, 1], oracle,
            lr_W=float(arm_cfg["lr_W"]),
            lr_op=float(arm_cfg["lr_op"]),
            wd_W=float(arm_cfg["wd_W"]),
        )
        if sw == half_sw:
            pm = model.predict(ho[:, 0], ho[:, 1], log_eval=False)
            acc_mid, _, _ = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], pm)

    p_tr = model.predict(tr[:, 0], tr[:, 1], log_eval=True)
    p_ho = model.predict(ho[:, 0], ho[:, 1], log_eval=True)
    tr_acc, tr_c, tr_n = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
    ho_acc, ho_c, ho_n = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)
    true_ho = table[ho[:, 0], ho[:, 1]]

    z_idx = group_z_idx(group_name)
    if z_idx is not None:
        z_partner_ho = table[z_idx, true_ho]
        ho_z_c = int(np.sum(p_ho == z_partner_ho))
        ho_z_rate = ho_z_c / float(ho_n)
        q_pred = central_quotient_coset_id(group_name, p_ho)
        q_true = central_quotient_coset_id(group_name, true_ho)
        ho_coset_c = int(np.sum(q_pred == q_true))
        ho_axis_acc = ho_coset_c / float(ho_n)
        ho_sgc = (ho_c / float(ho_coset_c)) if ho_coset_c > 0 else None
        # Center x center block
        c_set = {0, z_idx}
        cxc_mask = np.array([(int(r) in c_set and int(c) in c_set) for r, c in ho], dtype=bool)
        cxc_n = int(np.sum(cxc_mask))
        cxc_corr = int(np.sum(p_ho[cxc_mask] == true_ho[cxc_mask])) if cxc_n > 0 else 0
        cxc_zflip = int(np.sum(p_ho[cxc_mask] == z_partner_ho[cxc_mask])) if cxc_n > 0 else 0
    else:
        ho_z_c, ho_z_rate, ho_coset_c, ho_axis_acc, ho_sgc = None, None, None, None, None
        cxc_n, cxc_corr, cxc_zflip = 0, 0, 0

    def _nc_stats(mask_sub: np.ndarray) -> dict:
        ho_sub = ho[mask_sub]
        cnt = int(len(ho_sub))
        if cnt == 0:
            return {"n": 0, "acc": None, "correct": 0, "comm_count": 0, "comm_rate": None,
                    "swapped_count": 0, "swapped_rate": None, "other_coset_count": 0}
        p_sub = p_ho[mask_sub]
        p_tw = model.predict(ho_sub[:, 1], ho_sub[:, 0], log_eval=True)
        t_sub = table[ho_sub[:, 0], ho_sub[:, 1]]
        t_tw = table[ho_sub[:, 1], ho_sub[:, 0]]
        corr = int(np.sum(p_sub == t_sub))
        comm = int(np.sum(p_sub == p_tw))
        swap = int(np.sum(p_sub == t_tw))
        other_c = 0
        if z_idx is not None:
            other_c = int(np.sum(central_quotient_coset_id(group_name, p_sub) != central_quotient_coset_id(group_name, t_sub)))
        return {
            "n": cnt, "acc": corr / float(cnt), "correct": corr,
            "comm_count": comm, "comm_rate": comm / float(cnt),
            "swapped_count": swap, "swapped_rate": swap / float(cnt),
            "other_coset_count": other_c,
        }

    nc_st = _nc_stats(rev_nc)
    za_st = _nc_stats(rev_za)

    conf = np.zeros((N, N), dtype=np.int64)
    for ty, py in zip(true_ho, p_ho):
        conf[int(ty), int(py)] += 1

    hom_diag = None
    c1_diag = None
    if group_name in ("Dic3", "D6", "Q16", "D8"):
        hom_diag = compute_homomorphism_diagnostics(model, table, group_name)
        c1_diag = compute_c1_antipodality_diagnostics(model, table, split_dict)

    rec = {
        "seed": int(seed), "group": group_name, "order": int(N),
        "split_idx": s_idx, "split_type": split_dict["split_type"],
        "mask_hex": split_dict["mask_hex"],
        "train_acc": float(tr_acc), "train_correct": int(tr_c), "train_total": int(tr_n),
        "ho_acc": float(ho_acc), "ho_acc_mid": float(acc_mid),
        "ho_correct": int(ho_c), "ho_total": int(ho_n),
        "ho_coset_correct": ho_coset_c, "ho_axis_acc": ho_axis_acc, "ho_sign_given_coset": ho_sgc,
        "ho_z_partner_count": ho_z_c, "ho_z_partner_rate": ho_z_rate,
        "cxc_total": int(cxc_n), "cxc_correct": int(cxc_corr), "cxc_z_flip": int(cxc_zflip),
        "rev_nc": nc_st,
        "rev_z_anti": za_st,
        "free_res": float(np.median(model.free_res_log)),
        "max_free_res": float(np.max(model.free_res_log)),
        "nudge_res": float(np.median(model.nudge_res_log)),
        "max_nudge_res": float(np.max(model.nudge_res_log)),
        "free_cap_hits": int(model.free_cap_hits),
        "nudge_cap_hits": int(model.nudge_cap_hits),
        "med_free_steps": float(np.median(model.free_steps_log)),
        "med_nudge_steps": float(np.median(model.nudge_steps_log)),
        "eval_res_max": float(np.max(model.eval_res_log)),
        "eval_steps_max": int(np.max(model.eval_steps_log)),
        "max_op_spec_norm": float(model.max_op_spec_norm()),
        "min_so4_det": model.min_so4_det(),
        "final_reward_rate": float(final_rew),
        "oracle_queries": int(oracle.n_queries),
        "homomorphism": hom_diag,
        "c1_antipodality": c1_diag,
    }
    return rec, conf, (model if return_model else None)


def _worker_run_arms(arm_names: list[str], frozen_by_order: dict, precomputed: dict, tag: str) -> dict:
    tables = {
        "Dic3": make_dic3_table(), "D6": make_d6_table(),
        "Q16": make_q16_table(), "D8": make_d8_table(),
    }
    out = {
        "gradchecks": [],
        "param_counts": {"12": {}, "16": {}},
        "confusion_matrices": {g: {} for g in ("Dic3", "D6", "Q16", "D8")},
        "Dic3": {}, "D6": {}, "Q16": {}, "D8": {}, "random_12": {}, "random_16": {},
    }

    for arm in arm_names:
        tc = time.time()
        # 1. Init gradchecks for N=12 & N=16 (ideal + prod)
        for N in (12, 16):
            cfg = frozen_by_order[str(N)][arm]
            m_init = FrobeniusSchurTransportEP(
                arm=arm, codebook_r32=make_shared_codebook(42, N), seed=42, n_symbols=N,
                w_init_scale=0.25, beta=float(cfg["beta"]), neg_scale=float(cfg["neg_scale"]),
            )
            out["param_counts"][str(N)][arm] = m_init.param_counts()
            out["gradchecks"].append(run_ep_gradcheck_on_model(m_init, "ideal", f"init_N{N}", n_dirs=10, seed=42))
            out["gradchecks"].append(run_ep_gradcheck_on_model(m_init, "finite_beta_prod", f"init_N{N}", n_dirs=10, seed=42))

        # 2. Group tasks: Dic3, D6 (N=12), Q16, D8 (N=16)
        for gname, N in (("Dic3", 12), ("D6", 12), ("Q16", 16), ("D8", 16)):
            cfg = frozen_by_order[str(N)][arm]
            tab = tables[gname]
            runs = []
            confs = {"witnessed": np.zeros((N, N), dtype=np.int64), "1-orient": np.zeros((N, N), dtype=np.int64)}
            ckpt_m, ckpt_sp = None, None
            for s in FRESH_SEEDS:
                for sp in precomputed[gname][s]:
                    is_gc = (s == FRESH_SEEDS[0] and sp["split_type"] == "witnessed")
                    rec, conf, m_ret = run_single_episode(tab, gname, cfg, s, sp, return_model=is_gc)
                    runs.append(rec)
                    confs[sp["split_type"]] += conf
                    if m_ret is not None:
                        ckpt_m, ckpt_sp = m_ret, sp
            out[gname][arm] = runs
            out["confusion_matrices"][gname][arm] = {
                "witnessed": confs["witnessed"].tolist(),
                "1-orient": confs["1-orient"].tolist(),
            }
            # Trained real-batch EP gradchecks on first fresh seed (341) witnessed checkpoint
            b_real = _sample_real_batch_no_rng_mutate(ckpt_m, tab, ckpt_sp["train_pairs"], seed_tag=FRESH_SEEDS[0] * 100 + N)
            out["gradchecks"].append(run_ep_gradcheck_on_model(
                ckpt_m, "finite_beta_prod", f"trained_{gname}_wit_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
            ))
            if gname in ("Dic3", "Q16"):
                out["gradchecks"].append(run_ep_gradcheck_on_model(
                    ckpt_m, "ideal", f"trained_{gname}_wit_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
                ))

        # 3. Leak detectors: random_12 & random_16
        for rname, N in (("random_12", 12), ("random_16", 16)):
            cfg = frozen_by_order[str(N)][arm]
            rruns = []
            for s in FRESH_SEEDS:
                for rtab, rsp in precomputed[rname][s]:
                    rec, _, _ = run_single_episode(rtab, rname, cfg, s, rsp)
                    rruns.append(rec)
            out[rname][arm] = rruns

        # Quick live progress line
        dic3_w = np.mean([r["ho_acc"] for r in out["Dic3"][arm] if r["split_type"] == "witnessed"])
        d6_w   = np.mean([r["ho_acc"] for r in out["D6"][arm]   if r["split_type"] == "witnessed"])
        q16_w  = np.mean([r["ho_acc"] for r in out["Q16"][arm]  if r["split_type"] == "witnessed"])
        d8_w   = np.mean([r["ho_acc"] for r in out["D8"][arm]   if r["split_type"] == "witnessed"])
        q16_za = np.mean([r["rev_z_anti"]["comm_rate"] for r in out["Q16"][arm] if r["split_type"] == "1-orient"])
        r12_m  = np.mean([r["ho_acc"] for r in out["random_12"][arm]])
        r16_m  = np.mean([r["ho_acc"] for r in out["random_16"][arm]])
        min_c = min(min(v["cosine"] for v in g["blocks"].values()) for g in out["gradchecks"] if g["arm"] == arm and g["regime"] == "finite_beta_prod")
        max_r = max(max(v["rel_err"] for v in g["blocks"].values()) for g in out["gradchecks"] if g["arm"] == arm and g["regime"] == "finite_beta_prod")
        print(
            f"[{tag}] {arm:14s} ({time.time()-tc:5.1f}s) | "
            f"O12(wit): Dic3={dic3_w:.3f} D6={d6_w:.3f} | "
            f"O16(wit): Q16={q16_w:.3f} D8={d8_w:.3f} | Q16_1or_za_comm={q16_za:.3f} | "
            f"rand12={r12_m:.3f} rand16={r16_m:.3f} | cos>={min_c:.5f} rel<={max_r:.4f}",
            flush=True,
        )
    return out


def _child_entry(arm_names, frozen_by_order, precomputed, tmp_path):
    res = _worker_run_arms(arm_names, frozen_by_order, precomputed, "W2")
    with open(tmp_path, "w") as f:
        json.dump(res, f)


# =============================================================================
# Non-Pseudo-Replicated Seed-Level Statistics (round(12) Rational Tie-Rounding)
# =============================================================================

def seed_level_ci(vals: np.ndarray) -> dict:
    x = np.asarray(vals, dtype=np.float64)
    x = x[~np.isnan(x)]
    n = len(x)
    if n == 0:
        return {"n_seeds": 0, "mean": None, "sd": None, "median": None, "iqr": None, "min": None, "max": None, "t95_ci": None, "seed_values": []}
    mean = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if n > 1 else 0.0
    t_crit = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = t_crit * sd / np.sqrt(max(n, 1))
    q25, q75 = np.percentile(x, [25.0, 75.0])
    return {
        "n_seeds": int(n), "mean": mean, "sd": sd, "median": float(np.median(x)),
        "iqr": [float(q25), float(q75)], "min": float(np.min(x)), "max": float(np.max(x)),
        "t95_ci": [float(mean - half), float(mean + half)],
        "seed_values": [float(v) for v in x],
    }


def exact_tie_corrected_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    """Exact two-sided signed-rank permutation p-value with round(12) rational tie-rounding."""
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
        "median_diff": ci["median"], "iqr_diff": ci["iqr"], "t95_ci": ci["t95_ci"],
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


def apply_bh(tests: dict[str, dict], p_key: str, out_key: str) -> None:
    keys = list(tests.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: tests[k][p_key])
    q_vals = [0.0] * m
    rmin = 1.0
    for idx in range(m - 1, -1, -1):
        k = order[idx]
        q = min(1.0, tests[k][p_key] * m / float(idx + 1))
        rmin = min(rmin, q)
        q_vals[idx] = rmin
    for idx, k in enumerate(order):
        tests[k][out_key] = float(q_vals[idx])


def _seed_vec(runs: list[dict], split_type: str | None, fn) -> np.ndarray:
    vals = []
    for s in FRESH_SEEDS:
        sr = [r for r in runs if r["seed"] == s and (split_type is None or r["split_type"] == split_type)]
        assert len(sr) == 1, f"Expected 1 run for seed {s}, split {split_type}, got {len(sr)}"
        v = fn(sr[0])
        vals.append(float("nan") if v is None else float(v))
    return np.array(vals, dtype=np.float64)


def run_fresh() -> None:
    lock_start = verify_prereg_lock()
    started_utc = utc_now_iso()
    assert started_utc >= lock_start["locked_at_utc"], "Fresh run started before lock timestamp!"
    t0 = time.time()

    # Warm up Numba cache once in parent before spawning 1 child
    cb12 = make_shared_codebook(FRESH_SEEDS[0], 12)
    for arm in ("SU2_ch4__R_lin", "U1_ch4"):
        m = FrobeniusSchurTransportEP(arm, cb12, seed=1, n_symbols=12)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)
        m.relax_clamped_o0(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Precompute all fresh splits ONCE in parent (guaranteed bit-for-bit identical across all 5 arms!)
    print("Precomputing exact balanced MILP splits for seeds 341-355...", flush=True)
    ts_sp = time.time()
    tables = {"Dic3": make_dic3_table(), "D6": make_d6_table(), "Q16": make_q16_table(), "D8": make_d8_table()}
    precomputed = {"Dic3": {}, "D6": {}, "Q16": {}, "D8": {}, "random_12": {}, "random_16": {}}
    latin_summary = {}
    for gname, fn in [("Dic3", make_order12_splits), ("D6", make_order12_splits),
                      ("Q16", make_order16_splits), ("D8", make_order16_splits)]:
        tab = tables[gname]
        w_m, o_m, w_lf, w_lu, o_lf, o_lu = set(), set(), [], [], [], []
        for s in FRESH_SEEDS:
            sps = fn(tab, gname, s, n_witnessed=1, n_one_orient=1)
            precomputed[gname][s] = sps
            for sp in sps:
                lb = latin_square_baseline(tab, sp["mask"])
                if sp["split_type"] == "witnessed":
                    w_m.add(sp["mask_hex"]); w_lf.append(lb["latin_forced_acc"]); w_lu.append(lb["latin_uniform_cand_acc"])
                else:
                    o_m.add(sp["mask_hex"]); o_lf.append(lb["latin_forced_acc"]); o_lu.append(lb["latin_uniform_cand_acc"])
        latin_summary[gname] = {
            "witnessed": {"n_splits": len(FRESH_SEEDS), "unique_masks": len(w_m),
                          "latin_forced_mean": float(np.mean(w_lf)), "latin_uniform_mean": float(np.mean(w_lu))},
            "1-orient":  {"n_splits": len(FRESH_SEEDS), "unique_masks": len(o_m),
                          "latin_forced_mean": float(np.mean(o_lf)), "latin_uniform_mean": float(np.mean(o_lu))},
        }
    for s in FRESH_SEEDS:
        precomputed["random_12"][s] = make_random_table_splits(12, s, n_splits=1)
        precomputed["random_16"][s] = make_random_table_splits(16, s, n_splits=1)
    print(f"Precomputed all fresh splits in {time.time()-ts_sp:.1f}s!", flush=True)

    # Strictly <= 2 single-threaded Python processes (balanced compute: W1=3 arms, W2=2 arms incl. SU2_ch8)
    half_a = ["SU2_ch4__R_lin", "SO4_ch4__R_lin", "U1_ch4"]
    half_b = ["SU2_ch8__R_lin", "SO4_ch2__R_lin"]
    assert sorted(half_a + half_b) == sorted(ALL_ARMS)

    tmp_b = os.path.join(OUT_ROOT, "_fresh_fs_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, lock_start["frozen_arms_by_order"], precomputed, tmp_b))
    p.start()
    res_a = _worker_run_arms(half_a, lock_start["frozen_arms_by_order"], precomputed, "W1")
    p.join()
    assert p.exitcode == 0, f"Child W2 failed with exit code {p.exitcode}"
    res_b = json.load(open(tmp_b))
    os.remove(tmp_b)

    lock_end = verify_prereg_lock()
    assert lock_end["code_and_dev_sha256"] == lock_start["code_and_dev_sha256"]
    finished_utc = utc_now_iso()

    gradchecks = res_a["gradchecks"] + res_b["gradchecks"]
    param_counts = {
        N_s: {a: (res_a["param_counts"][N_s][a] if a in res_a["param_counts"][N_s] else res_b["param_counts"][N_s][a]) for a in ALL_ARMS}
        for N_s in ("12", "16")
    }
    confusion_matrices = {
        g: {a: (res_a["confusion_matrices"][g][a] if a in res_a["confusion_matrices"][g] else res_b["confusion_matrices"][g][a]) for a in ALL_ARMS}
        for g in ("Dic3", "D6", "Q16", "D8")
    }
    raw_runs = {
        g: {a: (res_a[g][a] if a in res_a[g] else res_b[g][a]) for a in ALL_ARMS}
        for g in ("Dic3", "D6", "Q16", "D8", "random_12", "random_16")
    }

    # --- Primary Pre-Registered Holm-Bonferroni Family (FS1-FS4) ---
    ho_w = {g: {a: _seed_vec(raw_runs[g][a], "witnessed", lambda r: r["ho_acc"]) for a in ALL_ARMS} for g in ("Dic3", "D6", "Q16", "D8")}
    sgc_w = {g: {a: _seed_vec(raw_runs[g][a], "witnessed", lambda r: r["ho_sign_given_coset"]) for a in ALL_ARMS} for g in ("Dic3", "D6", "Q16", "D8")}
    za_comm_1o = {g: {a: _seed_vec(raw_runs[g][a], "1-orient", lambda r: r["rev_z_anti"]["comm_rate"]) for a in ALL_ARMS} for g in ("Q16", "D8")}
    za_swap_1o = {g: {a: _seed_vec(raw_runs[g][a], "1-orient", lambda r: r["rev_z_anti"]["swapped_rate"]) for a in ALL_ARMS} for g in ("Q16", "D8")}
    nc_comm_1o = {g: {a: _seed_vec(raw_runs[g][a], "1-orient", lambda r: r["rev_nc"]["comm_rate"]) for a in ALL_ARMS} for g in ("Dic3", "D6", "Q16", "D8")}
    ff_za_1o = {g: {a: _seed_vec(raw_runs[g][a], "1-orient", lambda r: r["c1_antipodality"]["rev_z_anti"]["ff_cos"]) for a in ALL_ARMS} for g in ("Q16", "D8")}
    ff_nc_1o = {g: {a: _seed_vec(raw_runs[g][a], "1-orient", lambda r: r["c1_antipodality"]["rev_nc"]["ff_cos"]) for a in ALL_ARMS} for g in ("Dic3", "D6", "Q16", "D8")}

    primary_tests = {
        "FS1_O12_rank4_wit_ho_crossover": paired_contrast(
            (ho_w["Dic3"]["SU2_ch4__R_lin"] - ho_w["Dic3"]["SO4_ch2__R_lin"])
            - (ho_w["D6"]["SU2_ch4__R_lin"] - ho_w["D6"]["SO4_ch2__R_lin"])
        ),
        "FS2_O16_rank4_wit_ho_crossover": paired_contrast(
            (ho_w["Q16"]["SU2_ch4__R_lin"] - ho_w["Q16"]["SO4_ch2__R_lin"])
            - (ho_w["D8"]["SU2_ch4__R_lin"] - ho_w["D8"]["SO4_ch2__R_lin"])
        ),
        "FS3_O16_rank4_wit_sgc_crossover": paired_contrast(
            (sgc_w["Q16"]["SU2_ch4__R_lin"] - sgc_w["Q16"]["SO4_ch2__R_lin"])
            - (sgc_w["D8"]["SU2_ch4__R_lin"] - sgc_w["D8"]["SO4_ch2__R_lin"])
        ),
        "FS4_O16_Q16_1or_zanti_comm_SO4_vs_SU2": paired_contrast(
            za_comm_1o["Q16"]["SO4_ch2__R_lin"] - za_comm_1o["Q16"]["SU2_ch4__R_lin"]
        ),
    }
    apply_holm(primary_tests, "tie_perm_p_two_sided", "holm_tie_perm", alpha=0.05)
    apply_holm(primary_tests, "wilcoxon_p_two_sided", "holm_wilcoxon", alpha=0.05)

    # --- Pre-Specified Substantive Secondary Contrasts (BH-FDR; leak detectors split OUT!) ---
    secondary_tests = {
        # Rank-8 matched replications (D_T2 >= 16 on BOTH arms!)
        "rank8_O12_wit_ho_crossover": paired_contrast(
            (ho_w["Dic3"]["SU2_ch8__R_lin"] - ho_w["Dic3"]["SO4_ch4__R_lin"])
            - (ho_w["D6"]["SU2_ch8__R_lin"] - ho_w["D6"]["SO4_ch4__R_lin"])
        ),
        "rank8_O16_wit_ho_crossover": paired_contrast(
            (ho_w["Q16"]["SU2_ch8__R_lin"] - ho_w["Q16"]["SO4_ch4__R_lin"])
            - (ho_w["D8"]["SU2_ch8__R_lin"] - ho_w["D8"]["SO4_ch4__R_lin"])
        ),
        "rank8_O16_wit_sgc_crossover": paired_contrast(
            (sgc_w["Q16"]["SU2_ch8__R_lin"] - sgc_w["Q16"]["SO4_ch4__R_lin"])
            - (sgc_w["D8"]["SU2_ch8__R_lin"] - sgc_w["D8"]["SO4_ch4__R_lin"])
        ),
        "rank8_Q16_1or_zanti_comm_SO4_vs_SU2": paired_contrast(
            za_comm_1o["Q16"]["SO4_ch4__R_lin"] - za_comm_1o["Q16"]["SU2_ch8__R_lin"]
        ),
        # Width-matched replications (SU2_ch4 vs SO4_ch4: BOTH D_T2=16, W=512!)
        "width_O12_wit_ho_crossover": paired_contrast(
            (ho_w["Dic3"]["SU2_ch4__R_lin"] - ho_w["Dic3"]["SO4_ch4__R_lin"])
            - (ho_w["D6"]["SU2_ch4__R_lin"] - ho_w["D6"]["SO4_ch4__R_lin"])
        ),
        "width_O16_wit_ho_crossover": paired_contrast(
            (ho_w["Q16"]["SU2_ch4__R_lin"] - ho_w["Q16"]["SO4_ch4__R_lin"])
            - (ho_w["D8"]["SU2_ch4__R_lin"] - ho_w["D8"]["SO4_ch4__R_lin"])
        ),
        "width_O16_wit_sgc_crossover": paired_contrast(
            (sgc_w["Q16"]["SU2_ch4__R_lin"] - sgc_w["Q16"]["SO4_ch4__R_lin"])
            - (sgc_w["D8"]["SU2_ch4__R_lin"] - sgc_w["D8"]["SO4_ch4__R_lin"])
        ),
        "width_Q16_1or_zanti_comm_SO4_vs_SU2": paired_contrast(
            za_comm_1o["Q16"]["SO4_ch4__R_lin"] - za_comm_1o["Q16"]["SU2_ch4__R_lin"]
        ),
        # Order-12 sign|coset crossovers
        "rank4_O12_wit_sgc_crossover": paired_contrast(
            (sgc_w["Dic3"]["SU2_ch4__R_lin"] - sgc_w["Dic3"]["SO4_ch2__R_lin"])
            - (sgc_w["D6"]["SU2_ch4__R_lin"] - sgc_w["D6"]["SO4_ch2__R_lin"])
        ),
        "rank8_O12_wit_sgc_crossover": paired_contrast(
            (sgc_w["Dic3"]["SU2_ch8__R_lin"] - sgc_w["Dic3"]["SO4_ch4__R_lin"])
            - (sgc_w["D6"]["SU2_ch8__R_lin"] - sgc_w["D6"]["SO4_ch4__R_lin"])
        ),
        "width_O12_wit_sgc_crossover": paired_contrast(
            (sgc_w["Dic3"]["SU2_ch4__R_lin"] - sgc_w["Dic3"]["SO4_ch4__R_lin"])
            - (sgc_w["D6"]["SU2_ch4__R_lin"] - sgc_w["D6"]["SO4_ch4__R_lin"])
        ),
        # Swapped-label & all-NC 1-orient companions
        "rank4_Q16_1or_zanti_swap_SO4_vs_SU2": paired_contrast(
            za_swap_1o["Q16"]["SO4_ch2__R_lin"] - za_swap_1o["Q16"]["SU2_ch4__R_lin"]
        ),
        "rank8_Q16_1or_zanti_swap_SO4_vs_SU2": paired_contrast(
            za_swap_1o["Q16"]["SO4_ch4__R_lin"] - za_swap_1o["Q16"]["SU2_ch8__R_lin"]
        ),
        "rank8_Dic3_1or_allnc_comm_SO4_vs_SU2": paired_contrast(
            nc_comm_1o["Dic3"]["SO4_ch4__R_lin"] - nc_comm_1o["Dic3"]["SU2_ch8__R_lin"]
        ),
        # Abelian U1_ch4 contrasts
        "abelian_O12_wit_ho_crossover_SU2_vs_U1": paired_contrast(
            (ho_w["Dic3"]["SU2_ch4__R_lin"] - ho_w["Dic3"]["U1_ch4"])
            - (ho_w["D6"]["SU2_ch4__R_lin"] - ho_w["D6"]["U1_ch4"])
        ),
        "abelian_O16_wit_ho_crossover_SU2_vs_U1": paired_contrast(
            (ho_w["Q16"]["SU2_ch4__R_lin"] - ho_w["Q16"]["U1_ch4"])
            - (ho_w["D8"]["SU2_ch4__R_lin"] - ho_w["D8"]["U1_ch4"])
        ),
        "abelian_Q16_1or_zanti_comm_U1_vs_SU2": paired_contrast(
            za_comm_1o["Q16"]["U1_ch4"] - za_comm_1o["Q16"]["SU2_ch4__R_lin"]
        ),
        # Individual group arm contrasts (Rank-4 & Rank-8)
        "arm_Dic3_wit_ho_SU2ch4_vs_SO4ch2": paired_contrast(ho_w["Dic3"]["SU2_ch4__R_lin"] - ho_w["Dic3"]["SO4_ch2__R_lin"]),
        "arm_D6_wit_ho_SU2ch4_vs_SO4ch2":   paired_contrast(ho_w["D6"]["SU2_ch4__R_lin"]   - ho_w["D6"]["SO4_ch2__R_lin"]),
        "arm_Q16_wit_ho_SU2ch4_vs_SO4ch2":  paired_contrast(ho_w["Q16"]["SU2_ch4__R_lin"]  - ho_w["Q16"]["SO4_ch2__R_lin"]),
        "arm_D8_wit_ho_SU2ch4_vs_SO4ch2":   paired_contrast(ho_w["D8"]["SU2_ch4__R_lin"]   - ho_w["D8"]["SO4_ch2__R_lin"]),
        "arm_Dic3_wit_ho_SU2ch8_vs_SO4ch4": paired_contrast(ho_w["Dic3"]["SU2_ch8__R_lin"] - ho_w["Dic3"]["SO4_ch4__R_lin"]),
        "arm_D6_wit_ho_SU2ch8_vs_SO4ch4":   paired_contrast(ho_w["D6"]["SU2_ch8__R_lin"]   - ho_w["D6"]["SO4_ch4__R_lin"]),
        "arm_Q16_wit_ho_SU2ch8_vs_SO4ch4":  paired_contrast(ho_w["Q16"]["SU2_ch8__R_lin"]  - ho_w["Q16"]["SO4_ch4__R_lin"]),
        "arm_D8_wit_ho_SU2ch8_vs_SO4ch4":   paired_contrast(ho_w["D8"]["SU2_ch8__R_lin"]   - ho_w["D8"]["SO4_ch4__R_lin"]),
        # C1 feedforward antipodality contrasts
        "c1_ff_Q16_1or_zanti_SO4ch2_vs_SU2ch4": paired_contrast(ff_za_1o["Q16"]["SO4_ch2__R_lin"] - ff_za_1o["Q16"]["SU2_ch4__R_lin"]),
        "c1_ff_Q16_1or_zanti_SO4ch4_vs_SU2ch8": paired_contrast(ff_za_1o["Q16"]["SO4_ch4__R_lin"] - ff_za_1o["Q16"]["SU2_ch8__R_lin"]),
        "c1_ff_Dic3_1or_allnc_SO4ch4_vs_SU2ch8": paired_contrast(ff_nc_1o["Dic3"]["SO4_ch4__R_lin"] - ff_nc_1o["Dic3"]["SU2_ch8__R_lin"]),
    }
    apply_bh(secondary_tests, "tie_perm_p_two_sided", "bh_fdr_q_tie_perm")

    # Separate leak-detector null tests (NOT mixed into substantive BH-FDR!)
    leak_detector_tests = {}
    for rname, chance in (("random_12", 1.0 / 12.0), ("random_16", 1.0 / 16.0)):
        leak_detector_tests[rname] = {}
        for arm in ALL_ARMS:
            v = _seed_vec(raw_runs[rname][arm], None, lambda r: r["ho_acc"])
            c = paired_contrast(v - chance)
            c["chance"] = chance
            c["ho_ci"] = seed_level_ci(v)
            leak_detector_tests[rname][arm] = c

    results = {
        "schema_version": "frobenius_schur_control_results_v1",
        "started_at_utc": started_utc,
        "finished_at_utc": finished_utc,
        "total_elapsed_sec": float(time.time() - t0),
        "library_versions": library_versions(),
        "prereg_lock": lock_start,
        "fresh_seeds": FRESH_SEEDS,
        "arms": ALL_ARMS,
        "param_counts": param_counts,
        "latin_baselines": latin_summary,
        "gradchecks": gradchecks,
        "primary_tests": primary_tests,
        "secondary_tests": secondary_tests,
        "leak_detector_tests": leak_detector_tests,
        "confusion_matrices": confusion_matrices,
        "raw_runs": raw_runs,
    }
    with open(RESULTS_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n=== Saved {RESULTS_PATH} in {results['total_elapsed_sec']:.1f}s ===", flush=True)
    for k, t in primary_tests.items():
        print(
            f"  PRIMARY {k:38s}: mean={t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} "
            f"signs={t['n_pos']}/{t['n_neg']}/{t['n_zero']} "
            f"tie_p={t['tie_perm_p_two_sided']:.3e} holm={t['holm_tie_perm_p_two_sided']:.3e} "
            f"rej={t['holm_tie_perm_reject_005']}",
            flush=True,
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--create-lock", action="store_true")
    ap.add_argument("--run-fresh", action="store_true")
    args = ap.parse_args()
    if args.create_lock:
        create_prereg_lock()
    elif args.run_fresh:
        run_fresh()
    else:
        ap.error("Specify --create-lock or --run-fresh")


if __name__ == "__main__":
    main()

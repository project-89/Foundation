"""
Wave 4 Track 4F (`d406_octahedral_2T_vs_S4`):
Pre-Registered Matched-Order-24 3-Diamond Double-Group Universal-Cover Falsifier:
  - `2T` ~= SL(2, 3) (Binary Tetrahedral spinor group, order 24, unique central involution z = -1,
      faithful in SU(2) and SO(4); ZERO faithful embedding in SO(3) — every 2T -> SO(3) kills z -> +I,
      collapsing 2T to A_4 subset SO(3), literally LT-116's Center Symmetry Obstruction!)
  - `S_4` ~= O (Octahedral / 3-diamond bosonic symmetry group, order 24, trivial center, 9 involutions,
      faithful in SO(3) and SO(4); ZERO non-abelian homomorphism in SU(2) — every S_4 -> SU(2) kills A_4
      and collapses through the abelian sign character {+I, -I}!)
  - `random_24`: balanced 24x24 non-Latin leak detector (chance = 1/24 = 0.04167).

Across n = 15 brand-new fresh seeds (381-395, strictly disjoint from all prior studies 326-375)
and 4 clean compact Lie-group arms:
  - `SU2_ch4` (4 x SU(2) on 4 x R^4, D_T2=16, Lie dim=12, rank=4)  [embeds 2T ONLY; ZERO non-abelian S_4!]
  - `SO3_ch4` (4 x SO(3) on 4 x R^3, D_T2=12, Lie dim=12, rank=4)  [EXACT Lie-algebra su(2) ~= so(3), Lie dim=12, rank=4 match to SU2_ch4! Embeds S_4 ONLY; kills 2T center z -> +I!]
  - `SO4_ch4` (4 x SO(4) on 4 x R^4, D_T2=16, Lie dim=24, rank=8)  [state-width-matched positive control: embeds BOTH!]
  - `U1_ch8`  (8 x U(1)  on 8 x R^2, D_T2=16, Lie dim=8,  rank=8)  [state-width-matched abelian control: embeds NEITHER!]

Strict Pre-Registration Discipline:
  - `--create-lock`: hashes ALL code + dev_sweep_oct24.json into PREREG_LOCK.json BEFORE any fresh seed runs.
  - `--run-fresh`: verifies PREREG_LOCK.json at BOTH start AND end, enforces locked <= started <= finished,
    runs all 4 arms across fresh seeds 381-395 in ONE clean invocation using strictly <= 2 single-threaded Python processes.
  - Pre-registered Primary Holm-Bonferroni Family (OC1-OC4, m=4, strictly two-sided exact tie-corrected
    signed-rank permutation test with round(12) rational tie-rounding, alpha=0.05):
      OC1: Exact universal-cover SU2_ch4 vs SO3_ch4 witnessed ho_acc crossover on 2T vs S_4
      OC2: 2T spinor sign-given-coset (SU2_ch4 - SO3_ch4) testing LT-116 Center Symmetry Obstruction
      OC3: S_4 bosonic arm (SO3_ch4 - SU2_ch4) witnessed ho_acc proving full double dissociation
      OC4: Positive (SO4_ch4) vs Abelian (U1_ch8) mean witnessed ho_acc across 2T and S_4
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/octahedral_2T_vs_S4"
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

from ep_oct24_engine import (  # noqa: E402
    EVAL_MAX_STEPS,
    EVAL_TOL,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    PRIMARY_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    TRANSPORT_META,
    OctahedralTransportEP,
    compute_c1_antipodality_diagnostics,
    compute_homomorphism_diagnostics,
    run_ep_gradcheck_on_system,
)
from oct24_group_tasks import (  # noqa: E402
    central_quotient_coset_id,
    file_sha256,
    group_z_idx,
    latin_square_baseline,
    make_2t_table,
    make_order24_splits,
    make_random24_splits,
    make_s4_table,
    make_shared_codebook,
    verify_2t_quotient_homomorphism,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_SWEEP_PATH = os.path.join(OUT_ROOT, "dev_sweep_oct24.json")
RESULTS_PATH = os.path.join(OUT_ROOT, "results_oct24.json")

DEV_SEEDS = [101, 102]
FRESH_SEEDS = list(range(381, 396))  # n = 15 brand-new fresh seeds, strictly disjoint from 326-375

LOCKED_FILES = [
    "oct24_group_tasks.py",
    "ep_oct24_engine.py",
    "dev_sweep_oct24.py",
    "run_oct24_falsifier.py",
    "dev_sweep_oct24.json",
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
    assert os.path.exists(DEV_SWEEP_PATH), "dev_sweep_oct24.json must exist before creating PREREG_LOCK.json!"
    dev = json.load(open(DEV_SWEEP_PATH))
    assert dev["dev_seeds"] == DEV_SEEDS, "dev_sweep_oct24.json must only use dev seeds 101-102!"
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "octahedral_2T_vs_S4_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "arms": PRIMARY_ARMS,
        "ep_protocol": "pure_two_phase_symmetric_target_ep",
        "gradcheck_thresholds": {
            "min_cosine": GRADCHECK_COS_THRESHOLD,
            "max_rel_err": GRADCHECK_REL_THRESHOLD,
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
        "split_design": {
            "2T_and_S4": (
                "Matched order-24 universal-cover pair (`2T ~= SL(2,3)` vs `S_4 ~= O`): "
                "1 witnessed split per seed (k=9, 216 held-out = 37.50% / 360 train = 62.50%; "
                "2T: 136/204 NC held out in 1 orientation, cxc=2/4; S_4: 152/228 NC held out in 1 orientation) "
                "+ 1 secondary-stratum 1-orient split per seed (k=12, 288 held-out = 50.00% / 288 train = 50.00%; "
                "2T: ALL 204/204 NC held out in 1 orientation, cxc=2/4; S_4: ALL 228/228 NC held out in 1 orientation; "
                "0 two-orientation NC witnesses)."
            ),
            "random_24": (
                "1 balanced k=9 (216 held-out / 360 train) non-Latin random 24x24 table per seed "
                "(leak detector, chance = 1/24 = 0.041667)."
            ),
        },
        "frozen_arms": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seeds ({FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated item-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) plus median and IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected signed-rank permutation test with round(12) rational tie-rounding (primary p); scipy exact Wilcoxon also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (OC1-OC4) at family-wise alpha=0.05 (strictly two-sided)",
            "preregistered_verdict_rule": (
                "UNIVERSAL-COVER DOUBLE DISSOCIATION CONFIRMED if OC1, OC2, OC3, and OC4 ALL reject at Holm alpha=0.05 "
                "in the predicted positive direction (SU2_ch4 vs SO3_ch4 crossover on 2T vs S_4, SU2_ch4 > SO3_ch4 on 2T "
                "spinor sign-given-coset testing LT-116 Center Symmetry Obstruction, SO3_ch4 > SU2_ch4 on S_4 bosonic "
                "held-out accuracy establishing a full crossover, AND positive control SO4_ch4 > abelian U1_ch8 across "
                "both 2T and S_4); PARTIAL SUPPORT if a proper subset of OC1-OC4 rejects in the predicted direction; "
                "FALSIFIED if zero of OC1-OC4 reject in the predicted direction (or if any rejects significantly in the opposite direction)."
            ),
            "primary_hypotheses": [
                {
                    "id": "OC1",
                    "name": "Exact Universal-Cover (su(2) ~= so(3), Lie dim=12, rank=4) SU2_ch4 vs SO3_ch4 Witnessed Element-Accuracy Crossover",
                    "formula": "[(ho_acc(SU2_ch4) - ho_acc(SO3_ch4))_{2T}] - [(ho_acc(SU2_ch4) - ho_acc(SO3_ch4))_{S_4}] on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "OC2",
                    "name": "2T Spinor Sign-Given-Coset (LT-116 Center Symmetry Obstruction: SO(3) kills z -> +I)",
                    "formula": "sgc(SU2_ch4, 2T) - sgc(SO3_ch4, 2T) on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "OC3",
                    "name": "S_4 Bosonic Arm (SO3_ch4 > SU2_ch4 Witnessed Held-Out Accuracy — Proving Full Double Dissociation)",
                    "formula": "ho_acc(SO3_ch4, S_4) - ho_acc(SU2_ch4, S_4) on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "OC4",
                    "name": "Positive vs Abelian Width-Matched Control: SO4_ch4 vs U1_ch8 Mean Witnessed Accuracy Across Both 2T & S_4",
                    "formula": "0.5*(ho_acc(SO4_ch4, 2T) + ho_acc(SO4_ch4, S_4)) - 0.5*(ho_acc(U1_ch8, 2T) + ho_acc(U1_ch8, S_4)) on witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "1-orient secondary-stratum (k=12, ZERO two-orientation NC witnesses) replications of OC1, OC2, OC3, and OC4",
            "2T element-accuracy arm contrast SU2_ch4 - SO3_ch4 (witnessed & 1-orient) complementing OC3 for full element-accuracy crossover",
            "2T central-quotient A_4 coset accuracy and z-partner error rate contrasts (SU2_ch4 vs SO3_ch4, witnessed & 1-orient)",
            "Positive control SO4_ch4 vs obstructed arms (SO3_ch4 on 2T; SU2_ch4 on S_4) and vs U1_ch8 on each group separately",
            "Obstructed-arm vs abelian comparisons (SU2_ch4 vs U1_ch8 on S_4; SO3_ch4 vs U1_ch8 on 2T)",
            "Training-accuracy and generalization-gap (train_acc - ho_acc) crossovers for OC1 on witnessed & 1-orient",
            "Joint same-channel faithful homomorphism lift crossover (2T: opt<0.25 & z_trace<-0.5; S_4: opt<0.25 & v4_dev>0.5) and 2T A_4 quotient homomorphism detection (SO3_ch4 vs SU2_ch4)",
            "1-orient commutation collapse (rev_z_anti on 2T; rev_nc on S_4) and C1 feedforward antipodality diagnostics",
            "Full arm x group x stratum cap-hit (per 100 sweeps) and evaluation-residual breakdown vs EVAL_TOL",
            "Separately reported random_24 non-Latin leak detectors vs 1/24 = 0.041667 (explicitly split OUT of substantive BH-FDR)",
            "Init and adapted real-batch EP gradchecks (BOTH ideal and finite_beta_prod) on BOTH 2T and S_4 across all 4 arms",
        ],
    }
    with open(LOCK_PATH, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"Wrote PREREG_LOCK.json at {lock['locked_at_utc']}", flush=True)
    for fn, h in hashes.items():
        print(f"  {fn:24s}: {h}", flush=True)


def verify_prereg_lock() -> dict:
    assert os.path.exists(LOCK_PATH), "PREREG_LOCK.json missing! Run --create-lock first."
    lock = json.load(open(LOCK_PATH))
    current = compute_locked_hashes()
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = current[fn]
        if got != expected:
            raise RuntimeError(f"PREREG LOCK VIOLATION on {fn}: expected {expected}, got {got}!")
    return lock


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    arm_cfg: dict,
    seed: int,
    split_dict: dict,
    return_system: bool = False,
) -> tuple:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    rev_nc = split_dict["heldout_is_rev_noncomm"]
    rev_za = split_dict["heldout_is_rev_z_anti"]
    s_idx = int(split_dict["split_idx"])
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    g_tag = sum(ord(c) for c in group_name)
    sys_seed = int(seed) * 1000 + N * 100 + g_tag * 17 + s_idx
    system = OctahedralTransportEP(
        arm=arm_cfg["arm"],
        codebook_r24=codes,
        seed=sys_seed,
        n_symbols=N,
        beta=float(arm_cfg.get("beta", PROD_BETA)),
    )

    sweeps = int(arm_cfg["sweeps"])
    half_sw = sweeps // 2
    acc_mid = 0.0
    final_tr_step_acc = 0.0
    for sw in range(1, sweeps + 1):
        final_tr_step_acc = system.adapt_step_target_ep(
            tr[:, 0], tr[:, 1], y_tr,
            lr_W=float(arm_cfg["lr_W"]),
            lr_op=float(arm_cfg["lr_op"]),
            wd_W=float(arm_cfg["wd_W"]),
        )
        if sw == half_sw:
            pm = system.predict(ho[:, 0], ho[:, 1], log_eval=False)
            acc_mid = float(np.mean(pm == y_ho))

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
        ho_axis_acc = ho_coset_c / float(ho_n)
        ho_sgc = (ho_c / float(ho_coset_c)) if ho_coset_c > 0 else None
        c_set = {0, z_idx}
        cxc_mask = np.array([(int(r) in c_set and int(c) in c_set) for r, c in ho], dtype=bool)
        cxc_n = int(np.sum(cxc_mask))
        cxc_corr = int(np.sum(p_ho[cxc_mask] == y_ho[cxc_mask])) if cxc_n > 0 else 0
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
        p_tw = system.predict(ho_sub[:, 1], ho_sub[:, 0], log_eval=True)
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
    for ty, py in zip(y_ho, p_ho):
        conf[int(ty), int(py)] += 1

    hom_diag = None
    c1_diag = None
    if group_name in ("2T", "S_4"):
        hom_diag = compute_homomorphism_diagnostics(system, table, group_name)
        c1_diag = compute_c1_antipodality_diagnostics(system, table, split_dict)

    mi = system.manifold_integrity()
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
        "free_res": float(np.median(system.free_res_log)),
        "max_free_res": float(np.max(system.free_res_log)),
        "nudge_res": float(np.median(system.nudge_res_log)),
        "max_nudge_res": float(np.max(system.nudge_res_log)),
        "free_cap_hits": int(system.free_cap_hits),
        "nudge_cap_hits": int(system.nudge_cap_hits),
        "med_free_steps": float(np.median(system.free_steps_log)),
        "med_nudge_steps": float(np.median(system.nudge_steps_log)),
        "eval_res_max": float(np.max(system.eval_res_log)),
        "eval_steps_max": int(np.max(system.eval_steps_log)),
        "manifold": mi,
        "final_step_train_acc": float(final_tr_step_acc),
        "homomorphism": hom_diag,
        "c1_antipodality": c1_diag,
    }
    return rec, conf, (system if return_system else None)


def _worker_run_arms(arm_names: list[str], frozen_arms: dict, precomputed: dict, tag: str) -> dict:
    T2t, _ = make_2t_table()
    Ts4, _ = make_s4_table()
    tables = {"2T": T2t, "S_4": Ts4}
    out = {
        "gradchecks": [],
        "param_counts": {},
        "confusion_matrices": {"2T": {}, "S_4": {}},
        "2T": {}, "S_4": {}, "random_24": {},
    }

    for arm in arm_names:
        tc = time.time()
        cfg = frozen_arms[arm]

        # 1. Init gradchecks (BOTH ideal and finite_beta_prod)
        m_init = OctahedralTransportEP(
            arm=arm, codebook_r24=make_shared_codebook(42, 24), seed=42, n_symbols=24,
            w_init_scale=0.25, beta=float(cfg["beta"]),
        )
        out["param_counts"][arm] = m_init.param_counts()
        out["gradchecks"].append(run_ep_gradcheck_on_system(m_init, "ideal", "init_N24", n_dirs=10, seed=42))
        out["gradchecks"].append(run_ep_gradcheck_on_system(m_init, "finite_beta_prod", "init_N24", n_dirs=10, seed=42))

        # 2. Group tasks: 2T and S_4 (both witnessed and 1-orient)
        for gname in ("2T", "S_4"):
            tab = tables[gname]
            runs = []
            confs = {"witnessed": np.zeros((24, 24), dtype=np.int64), "1-orient": np.zeros((24, 24), dtype=np.int64)}
            ckpt_sys, ckpt_sp = None, None
            for s in FRESH_SEEDS:
                for sp in precomputed[gname][s]:
                    is_gc = (s == FRESH_SEEDS[0] and sp["split_type"] == "witnessed")
                    rec, conf, sys_ret = run_single_episode(tab, gname, cfg, s, sp, return_system=is_gc)
                    runs.append(rec)
                    confs[sp["split_type"]] += conf
                    if sys_ret is not None:
                        ckpt_sys, ckpt_sp = sys_ret, sp
            out[gname][arm] = runs
            out["confusion_matrices"][gname][arm] = {
                "witnessed": confs["witnessed"].tolist(),
                "1-orient": confs["1-orient"].tolist(),
            }
            # Adapted real-train-batch EP gradchecks (BOTH finite_beta_prod AND ideal!) on seed 381 witnessed for BOTH 2T & S_4!
            tr = ckpt_sp["train_pairs"]
            y_tr = tab[tr[:, 0], tr[:, 1]]
            b_real = (tr[:, 0], tr[:, 1], y_tr)
            out["gradchecks"].append(run_ep_gradcheck_on_system(
                ckpt_sys, "finite_beta_prod", f"adapted_{gname}_wit_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
            ))
            out["gradchecks"].append(run_ep_gradcheck_on_system(
                ckpt_sys, "ideal", f"adapted_{gname}_wit_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
            ))

        # 3. Leak detector: random_24 (non-Latin balanced 24x24 table)
        rruns = []
        for s in FRESH_SEEDS:
            for rtab, rsp in precomputed["random_24"][s]:
                rec, _, _ = run_single_episode(rtab, "random_24", cfg, s, rsp)
                rruns.append(rec)
        out["random_24"][arm] = rruns

        w2t = np.mean([r["ho_acc"] for r in out["2T"][arm] if r["split_type"] == "witnessed"])
        ws4 = np.mean([r["ho_acc"] for r in out["S_4"][arm] if r["split_type"] == "witnessed"])
        o2t = np.mean([r["ho_acc"] for r in out["2T"][arm] if r["split_type"] == "1-orient"])
        os4 = np.mean([r["ho_acc"] for r in out["S_4"][arm] if r["split_type"] == "1-orient"])
        sgc2t = np.mean([r["ho_sign_given_coset"] for r in out["2T"][arm] if r["split_type"] == "witnessed"])
        r24_m = np.mean([r["ho_acc"] for r in out["random_24"][arm]])
        min_c = min(min(v["cosine"] for v in g["blocks"].values()) for g in out["gradchecks"] if g["arm"] == arm and g["regime"] == "finite_beta_prod")
        max_r = max(max(v["rel_err"] for v in g["blocks"].values()) for g in out["gradchecks"] if g["arm"] == arm and g["regime"] == "finite_beta_prod")
        print(
            f"[{tag}] {arm:8s} ({time.time()-tc:6.1f}s) | "
            f"wit: 2T={w2t:.3f} (sgc={sgc2t:.3f}) S4={ws4:.3f} | 1-or: 2T={o2t:.3f} S4={os4:.3f} | "
            f"rand24={r24_m:.3f} | cos>={min_c:.5f} rel<={max_r:.4f}",
            flush=True,
        )
    return out


def _child_entry(arm_names, frozen_arms, precomputed, tmp_path):
    res = _worker_run_arms(arm_names, frozen_arms, precomputed, "W2")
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
    cb24 = make_shared_codebook(FRESH_SEEDS[0], 24)
    m_warm = OctahedralTransportEP("SU2_ch4", cb24, seed=1, n_symbols=24)
    m_warm.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)
    m_warm.relax_clamped_o0(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Precompute all fresh splits ONCE in parent (guaranteed bit-for-bit identical across all 4 arms!)
    print("Precomputing exact balanced MILP splits for fresh seeds 381-395...", flush=True)
    ts_sp = time.time()
    T2t, meta_2t = make_2t_table()
    Ts4, meta_s4 = make_s4_table()
    verify_2t_quotient_homomorphism(T2t)
    tables = {"2T": T2t, "S_4": Ts4}
    precomputed = {"2T": {}, "S_4": {}, "random_24": {}}
    latin_summary = {}
    for gname in ("2T", "S_4"):
        tab = tables[gname]
        w_m, o_m, w_lf, w_lu, o_lf, o_lu = set(), set(), [], [], [], []
        for s in FRESH_SEEDS:
            sps = make_order24_splits(tab, gname, s, n_witnessed=1, n_one_orient=1)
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
        precomputed["random_24"][s] = make_random24_splits(s, n_splits=1)
    print(f"Precomputed all fresh splits in {time.time()-ts_sp:.1f}s!", flush=True)

    # Strictly <= 2 single-threaded Python processes (balanced compute: 2 arms each)
    half_a = ["SU2_ch4", "U1_ch8"]
    half_b = ["SO3_ch4", "SO4_ch4"]
    assert sorted(half_a + half_b) == sorted(PRIMARY_ARMS)

    tmp_b = os.path.join(OUT_ROOT, "_fresh_oct24_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, lock_start["frozen_arms"], precomputed, tmp_b))
    p.start()
    res_a = _worker_run_arms(half_a, lock_start["frozen_arms"], precomputed, "W1")
    p.join()
    assert p.exitcode == 0, f"Child W2 failed with exit code {p.exitcode}"
    res_b = json.load(open(tmp_b))
    os.remove(tmp_b)

    lock_end = verify_prereg_lock()
    assert lock_end["code_and_dev_sha256"] == lock_start["code_and_dev_sha256"]
    finished_utc = utc_now_iso()
    assert started_utc <= finished_utc

    gradchecks = res_a["gradchecks"] + res_b["gradchecks"]
    param_counts = {a: (res_a["param_counts"][a] if a in res_a["param_counts"] else res_b["param_counts"][a]) for a in PRIMARY_ARMS}
    confusion_matrices = {
        g: {a: (res_a["confusion_matrices"][g][a] if a in res_a["confusion_matrices"][g] else res_b["confusion_matrices"][g][a]) for a in PRIMARY_ARMS}
        for g in ("2T", "S_4")
    }
    raw_runs = {
        g: {a: (res_a[g][a] if a in res_a[g] else res_b[g][a]) for a in PRIMARY_ARMS}
        for g in ("2T", "S_4", "random_24")
    }

    # Extract seed-level arrays
    ho_w   = {g: {a: _seed_vec(raw_runs[g][a], "witnessed", lambda r: r["ho_acc"]) for a in PRIMARY_ARMS} for g in ("2T", "S_4")}
    ho_1   = {g: {a: _seed_vec(raw_runs[g][a], "1-orient",  lambda r: r["ho_acc"]) for a in PRIMARY_ARMS} for g in ("2T", "S_4")}
    tr_w   = {g: {a: _seed_vec(raw_runs[g][a], "witnessed", lambda r: r["train_acc"]) for a in PRIMARY_ARMS} for g in ("2T", "S_4")}
    tr_1   = {g: {a: _seed_vec(raw_runs[g][a], "1-orient",  lambda r: r["train_acc"]) for a in PRIMARY_ARMS} for g in ("2T", "S_4")}
    sgc_w  = {a: _seed_vec(raw_runs["2T"][a], "witnessed", lambda r: r["ho_sign_given_coset"]) for a in PRIMARY_ARMS}
    sgc_1  = {a: _seed_vec(raw_runs["2T"][a], "1-orient",  lambda r: r["ho_sign_given_coset"]) for a in PRIMARY_ARMS}
    ax_w   = {a: _seed_vec(raw_runs["2T"][a], "witnessed", lambda r: r["ho_axis_acc"]) for a in PRIMARY_ARMS}
    ax_1   = {a: _seed_vec(raw_runs["2T"][a], "1-orient",  lambda r: r["ho_axis_acc"]) for a in PRIMARY_ARMS}
    zpr_w  = {a: _seed_vec(raw_runs["2T"][a], "witnessed", lambda r: r["ho_z_partner_rate"]) for a in PRIMARY_ARMS}
    zpr_1  = {a: _seed_vec(raw_runs["2T"][a], "1-orient",  lambda r: r["ho_z_partner_rate"]) for a in PRIMARY_ARMS}
    za_c1  = {a: _seed_vec(raw_runs["2T"][a], "1-orient",  lambda r: r["rev_z_anti"]["comm_rate"]) for a in PRIMARY_ARMS}
    nc_c1  = {a: _seed_vec(raw_runs["S_4"][a], "1-orient", lambda r: r["rev_nc"]["comm_rate"]) for a in PRIMARY_ARMS}
    ff_za1 = {a: _seed_vec(raw_runs["2T"][a], "1-orient",  lambda r: r["c1_antipodality"]["rev_z_anti"]["ff_cos"]) for a in PRIMARY_ARMS}
    fhl_w  = {g: {a: _seed_vec(raw_runs[g][a], "witnessed", lambda r: 1.0 if r["homomorphism"]["has_faithful_lift"] else 0.0) for a in PRIMARY_ARMS} for g in ("2T", "S_4")}
    qna_w  = {a: _seed_vec(raw_runs["2T"][a], "witnessed", lambda r: 1.0 if r["homomorphism"]["has_nonab_quotient_hom"] else 0.0) for a in PRIMARY_ARMS}

    # --- Pre-Registered Primary Holm-Bonferroni Family (OC1-OC4, m=4, strictly two-sided) ---
    primary_tests = {
        "OC1_UniversalCover_SU2_vs_SO3_wit_ho_crossover": paired_contrast(
            (ho_w["2T"]["SU2_ch4"] - ho_w["2T"]["SO3_ch4"])
            - (ho_w["S_4"]["SU2_ch4"] - ho_w["S_4"]["SO3_ch4"])
        ),
        "OC2_2T_Spinor_SU2_vs_SO3_wit_sgc": paired_contrast(
            sgc_w["SU2_ch4"] - sgc_w["SO3_ch4"]
        ),
        "OC3_S4_Bosonic_SO3_vs_SU2_wit_ho": paired_contrast(
            ho_w["S_4"]["SO3_ch4"] - ho_w["S_4"]["SU2_ch4"]
        ),
        "OC4_PositiveControl_SO4_vs_U1_wit_mean_ho": paired_contrast(
            0.5 * (ho_w["2T"]["SO4_ch4"] + ho_w["S_4"]["SO4_ch4"])
            - 0.5 * (ho_w["2T"]["U1_ch8"] + ho_w["S_4"]["U1_ch8"])
        ),
    }
    apply_holm(primary_tests, "tie_perm_p_two_sided", "holm_tie_perm", alpha=0.05)
    apply_holm(primary_tests, "wilcoxon_p_two_sided", "holm_wilcoxon", alpha=0.05)

    # --- Pre-Specified Substantive Secondary Contrasts (BH-FDR; random_24 split OUT!) ---
    secondary_tests = {
        # 1-orient secondary-stratum replications of OC1-OC4
        "1or_UniversalCover_SU2_vs_SO3_ho_crossover": paired_contrast(
            (ho_1["2T"]["SU2_ch4"] - ho_1["2T"]["SO3_ch4"])
            - (ho_1["S_4"]["SU2_ch4"] - ho_1["S_4"]["SO3_ch4"])
        ),
        "1or_2T_Spinor_SU2_vs_SO3_sgc": paired_contrast(
            sgc_1["SU2_ch4"] - sgc_1["SO3_ch4"]
        ),
        "1or_S4_Bosonic_SO3_vs_SU2_ho": paired_contrast(
            ho_1["S_4"]["SO3_ch4"] - ho_1["S_4"]["SU2_ch4"]
        ),
        "1or_PositiveControl_SO4_vs_U1_mean_ho": paired_contrast(
            0.5 * (ho_1["2T"]["SO4_ch4"] + ho_1["S_4"]["SO4_ch4"])
            - 0.5 * (ho_1["2T"]["U1_ch8"] + ho_1["S_4"]["U1_ch8"])
        ),
        # Explicit 2T element-accuracy arm tests (complementing OC3 for full element-accuracy crossover!)
        "arm_2T_wit_SU2_vs_SO3_ho": paired_contrast(ho_w["2T"]["SU2_ch4"] - ho_w["2T"]["SO3_ch4"]),
        "arm_2T_1or_SU2_vs_SO3_ho": paired_contrast(ho_1["2T"]["SU2_ch4"] - ho_1["2T"]["SO3_ch4"]),
        # 2T A_4 coset accuracy & z-partner error rate (LT-116 signature!)
        "wit_2T_coset_SU2_vs_SO3": paired_contrast(ax_w["SU2_ch4"] - ax_w["SO3_ch4"]),
        "1or_2T_coset_SU2_vs_SO3": paired_contrast(ax_1["SU2_ch4"] - ax_1["SO3_ch4"]),
        "wit_2T_z_partner_SO3_vs_SU2": paired_contrast(zpr_w["SO3_ch4"] - zpr_w["SU2_ch4"]),
        "1or_2T_z_partner_SO3_vs_SU2": paired_contrast(zpr_1["SO3_ch4"] - zpr_1["SU2_ch4"]),
        # Positive & obstructed/abelian arm comparisons
        "wit_SO4_vs_SO3_2T_ho": paired_contrast(ho_w["2T"]["SO4_ch4"] - ho_w["2T"]["SO3_ch4"]),
        "wit_SO4_vs_SU2_S4_ho": paired_contrast(ho_w["S_4"]["SO4_ch4"] - ho_w["S_4"]["SU2_ch4"]),
        "wit_SO4_vs_U1_2T_ho":  paired_contrast(ho_w["2T"]["SO4_ch4"] - ho_w["2T"]["U1_ch8"]),
        "wit_SO4_vs_U1_S4_ho":  paired_contrast(ho_w["S_4"]["SO4_ch4"] - ho_w["S_4"]["U1_ch8"]),
        "wit_SU2_vs_U1_S4_ho":  paired_contrast(ho_w["S_4"]["SU2_ch4"] - ho_w["S_4"]["U1_ch8"]),
        "wit_SO3_vs_U1_2T_ho":  paired_contrast(ho_w["2T"]["SO3_ch4"] - ho_w["2T"]["U1_ch8"]),
        # Train-acc and generalization-gap crossovers
        "train_OC1_SU2_vs_SO3_wit_crossover": paired_contrast(
            (tr_w["2T"]["SU2_ch4"] - tr_w["2T"]["SO3_ch4"])
            - (tr_w["S_4"]["SU2_ch4"] - tr_w["S_4"]["SO3_ch4"])
        ),
        "gengap_OC1_SU2_vs_SO3_wit_crossover": paired_contrast(
            ((tr_w["2T"]["SU2_ch4"] - ho_w["2T"]["SU2_ch4"]) - (tr_w["2T"]["SO3_ch4"] - ho_w["2T"]["SO3_ch4"]))
            - ((tr_w["S_4"]["SU2_ch4"] - ho_w["S_4"]["SU2_ch4"]) - (tr_w["S_4"]["SO3_ch4"] - ho_w["S_4"]["SO3_ch4"]))
        ),
        "train_OC1_SU2_vs_SO3_1or_crossover": paired_contrast(
            (tr_1["2T"]["SU2_ch4"] - tr_1["2T"]["SO3_ch4"])
            - (tr_1["S_4"]["SU2_ch4"] - tr_1["S_4"]["SO3_ch4"])
        ),
        "gengap_OC1_SU2_vs_SO3_1or_crossover": paired_contrast(
            ((tr_1["2T"]["SU2_ch4"] - ho_1["2T"]["SU2_ch4"]) - (tr_1["2T"]["SO3_ch4"] - ho_1["2T"]["SO3_ch4"]))
            - ((tr_1["S_4"]["SU2_ch4"] - ho_1["S_4"]["SU2_ch4"]) - (tr_1["S_4"]["SO3_ch4"] - ho_1["S_4"]["SO3_ch4"]))
        ),
        # Homomorphism lifts, A_4 quotient homs, commutation collapse & C1 antipodality
        "faithful_hom_lift_OC1_SU2_vs_SO3_wit_crossover": paired_contrast(
            (fhl_w["2T"]["SU2_ch4"] - fhl_w["2T"]["SO3_ch4"])
            - (fhl_w["S_4"]["SU2_ch4"] - fhl_w["S_4"]["SO3_ch4"])
        ),
        "nonab_quotient_hom_2T_SO3_vs_SU2_wit": paired_contrast(qna_w["SO3_ch4"] - qna_w["SU2_ch4"]),
        "1or_za_comm_2T_SO3_vs_SU2": paired_contrast(za_c1["SO3_ch4"] - za_c1["SU2_ch4"]),
        "1or_nc_comm_S4_SU2_vs_SO3": paired_contrast(nc_c1["SU2_ch4"] - nc_c1["SO3_ch4"]),
        "c1_ff_1or_za_2T_SO3_vs_SU2": paired_contrast(ff_za1["SO3_ch4"] - ff_za1["SU2_ch4"]),
    }
    apply_bh(secondary_tests, "tie_perm_p_two_sided", "bh_fdr_q_tie_perm")

    # Separate leak-detector null tests vs 1/24 (NOT mixed into substantive BH-FDR!)
    chance24 = 1.0 / 24.0
    leak_detector_tests = {"random_24": {}}
    for arm in PRIMARY_ARMS:
        v = _seed_vec(raw_runs["random_24"][arm], None, lambda r: r["ho_acc"])
        c = paired_contrast(v - chance24)
        c["chance"] = chance24
        c["ho_ci"] = seed_level_ci(v)
        leak_detector_tests["random_24"][arm] = c

    results = {
        "schema_version": "octahedral_2T_vs_S4_results_v1",
        "started_at_utc": started_utc,
        "finished_at_utc": finished_utc,
        "total_elapsed_sec": float(time.time() - t0),
        "library_versions": library_versions(),
        "group_algebra_verified": {"2T": meta_2t, "S_4": meta_s4},
        "prereg_lock": lock_start,
        "fresh_seeds": FRESH_SEEDS,
        "arms": PRIMARY_ARMS,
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

    print(f"\n=== FRESH CONFIRMATORY COHORT COMPLETE in {results['total_elapsed_sec']:.1f}s ===", flush=True)
    for k, v in primary_tests.items():
        print(
            f"  {k:48s}: diff={v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} "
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

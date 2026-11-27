"""
Wave 5 Track 5E (`d408_journal_controls`):
Pre-Registered Confirmatory Runner for the Four Physical Review Research Journal Controls (`J1-J4`),
brand-new fresh seeds `401-415` (`n = 15`), STRICTLY `1` single-threaded CPU process!

Pre-Registered Primary Holm-Bonferroni Family (`J1-J4`, `m = 4`, strictly two-sided exact tie-perm `round(12)` + paired bootstrap 95% CIs + Student-t 95% CIs):
  - `J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP`:
      [(ho(SU2_ch4) - ho(U2_ch4))_{E_-}] - [(ho(SU2_ch4) - ho(U2_ch4))_{E_+}] on EP (matched non-embeddability, nested SU(2) subset U(2) subset SO(4), D=16, W=512!)
  - `J2_WidthMatched_SU2_vs_SO3pad1_2T_vs_S4_EP`:
      [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{2T}] - [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{S_4}] on EP (EXACT width/param/Lie-algebra match: D=16, W=384, 960 params!)
  - `J3_GroupVsQuasigroup_SO4_mean2TS4_minus_Q24_EP`:
      0.5*(ho(SO4_ch4, 2T) + ho(SO4_ch4, S_4)) - ho(SO4_ch4, quasigroup_24) on EP (verified non-group Latin loop control!)
  - `J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF`:
      [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{2T}] - [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{S_4}] on exact Feedforward Bilinear Riemannian-GD!

Zero-cost referee diagnostics logged in EVERY episode:
  1. On `E_+` & `E_-`: per-seed held-out (and train!) accuracy & z-partner rate stratified by (`Q8_nc`, `D4_nc`, `comm`) pairs + per-channel mean `dist(R_hat(g), +-I)` on non-central involutions vs order-4 elements (testing M7 local-Q8 `H_loc` vs global-type `H_type`!).
  2. On `2T` & `S_4`: BOTH training-set AND held-out `z`-partner error rates, `A_4` coset accuracy, and `sign-given-coset`!

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)`, active under both `python3` and `python3 -O`).
  - Records `sys_flags_optimize`, `start_utc`, `finish_utc`, `numpy`, `scipy`, `numba` versions.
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

from jcontrols_engine import (  # noqa: E402
    ALL_ARMS,
    ES32_ARMS,
    EVAL_MAX_STEPS,
    EVAL_TOL,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    OCT24_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    TRANSPORT_META,
    JournalControlTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from jcontrols_tasks import (  # noqa: E402
    _require,
    central_quotient_coset_id,
    classify_es32_pair_types,
    file_sha256,
    group_z_idx,
    latin_square_baseline,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_quasigroup24_table,
    make_s4_table,
    make_shared_codebook,
    make_task_split,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_SWEEP_PATH = OUT_ROOT / "dev_sweep_jcontrols.json"
RESULTS_PATH = OUT_ROOT / "results_jcontrols.json"

DEV_SEEDS = [101, 102]
FRESH_SEEDS = list(range(401, 416))  # n = 15 brand-new fresh seeds, strictly disjoint from all prior studies!

LOCKED_FILES = [
    "jcontrols_tasks.py",
    "jcontrols_engine.py",
    "dev_sweep_jcontrols.py",
    "run_jcontrols.py",
    "dev_sweep_jcontrols.json",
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
    _require(DEV_SWEEP_PATH.exists(), "dev_sweep_jcontrols.json must exist before creating PREREG_LOCK.json!")
    dev = json.load(open(DEV_SWEEP_PATH))
    _require(dev["dev_seeds"] == DEV_SEEDS, "dev_sweep_jcontrols.json must only use dev seeds 101-102!")
    hashes = compute_locked_hashes()

    lock = {
        "schema_version": "d408_journal_controls_prereg_v1",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "code_and_dev_sha256": hashes,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "es32_arms": ES32_ARMS,
        "oct24_arms": OCT24_ARMS,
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
        "frozen_hyperparams": dev["selected_hyperparams"],
        "primary_inference": {
            "unit_of_analysis": f"n={len(FRESH_SEEDS)} independent fresh seeds ({FRESH_SEEDS[0]}-{FRESH_SEEDS[-1]}); ZERO pseudo-replicated item-level CIs",
            "confidence_intervals": f"Seed-level Student-t 95% CI (df={len(FRESH_SEEDS)-1}) AND paired bootstrap 95% percentile CI (10,000 resamples, fixed seed) plus median and IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected signed-rank permutation test with round(12) rational tie-rounding (primary p); scipy exact Wilcoxon also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary journal-control contrasts (J1-J4) at family-wise alpha=0.05 (strictly two-sided)",
            "preregistered_verdict_rule": (
                "Evaluates four independent PRR referee controls (J1-J4) under Holm-Bonferroni alpha=0.05 (two-sided): "
                "J1 tests whether H-type SU(2) shifts more strongly toward E_- (relative to E_+) than C-type U(2) at matched non-embeddability (nested SU(2) subset U(2)); "
                "J2 tests whether the covering-group SU(2) vs SO(3)+1 crossover on 2T vs S_4 holds at EXACT matched state width (D=16, W=384, 960 params); "
                "J3 tests whether group structure (SO4 on 2T/S_4) strongly outperforms a verified non-group order-24 Latin loop (quasigroup_24); "
                "J4 tests whether exact feedforward bilinear Riemannian-GD (zero iterative EP relaxation) reproduces the width-matched SU(2) vs SO(3)+1 2T/S_4 crossover. "
                "Report exact Holm rejection status of each control individually (J1, J2, J3, J4) without pooling distinct scientific questions."
            ),
            "primary_hypotheses": [
                {
                    "id": "J1",
                    "name": "Prospective Dyson Commutant Test at Matched Non-Embeddability: SU2_ch4 (H) vs U2_ch4 (C) on E_- vs E_+ (EP)",
                    "formula": "[(ho(SU2_ch4) - ho(U2_ch4))_{E_-}] - [(ho(SU2_ch4) - ho(U2_ch4))_{E_+}] on EP witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "J2",
                    "name": "Exact Width- & Param-Matched (D=16, W=384, 960 params) SU2_ch4 vs SO3pad1_ch4 Crossover on 2T vs S_4 (EP)",
                    "formula": "[(ho(SU2_ch4) - ho(SO3pad1_ch4))_{2T}] - [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{S_4}] on EP witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "J3",
                    "name": "Group Structure vs Verified Non-Group Order-24 Latin Loop (quasigroup_24): SO4_ch4 on mean(2T, S_4) - quasigroup_24 (EP)",
                    "formula": "0.5*(ho(SO4_ch4, 2T) + ho(SO4_ch4, S_4)) - ho(SO4_ch4, quasigroup_24) on EP k=9",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "J4",
                    "name": "Feedforward Bilinear Riemannian-GD Ablation (Zero EP Relaxation): SU2_ch4 vs SO3pad1_ch4 Crossover on 2T vs S_4 (FF)",
                    "formula": "[(ho(SU2_ch4) - ho(SO3pad1_ch4))_{2T}] - [(ho(SU2_ch4) - ho(SO3pad1_ch4))_{S_4}] on FF witnessed",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "J1 nested chain contrasts: EP SU2 vs SO4 and U2 vs SO4 on E_- vs E_+, plus within-arm E_- - E_+ for SU2, U2, SO4",
            "M7 cell-level pair-type stratification (Q8_nc, D4_nc, comm) on E_+ and E_- (testing H_loc vs H_type within & across groups) + per-channel dist(R_hat(g), +-I) on non-central involutions vs order-4 elements",
            "J2 within-group arms (2T ho, S_4 ho, 2T sgc, 2T held-out & train z-partner rates, 2T A_4 coset accuracy)",
            "J3 native-arm vs quasigroup_24 contrasts (SU2 on 2T vs Q24; SO3pad1 on S_4 vs Q24) and SO4/Q24 vs chance 1/24",
            "J4 FF replications of J1 (SU2 vs U2, SU2 vs SO4) and J3 (SO4 group vs Q24), plus direct paired EP - FF comparisons",
            "Init and adapted real-batch gradchecks (EP ideal + finite_beta_prod; FF ff_exact) across all arms",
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


def _pair_type_breakdown(pairs: np.ndarray, preds: np.ndarray, targets: np.ndarray, z_partner: np.ndarray, ptype_mat: np.ndarray) -> dict:
    out = {}
    pt_vals = ptype_mat[pairs[:, 0], pairs[:, 1]]
    for code, name in [(1, "Q8_nc"), (2, "D4_nc"), (0, "comm")]:
        m = (pt_vals == code)
        n = int(np.sum(m))
        if n == 0:
            out[name] = {"n": 0, "correct": 0, "acc": None, "err_rate": None, "z_partner_count": 0, "z_partner_rate": None}
        else:
            c = int(np.sum(preds[m] == targets[m]))
            zp = int(np.sum(preds[m] == z_partner[m]))
            out[name] = {
                "n": n, "correct": c, "acc": c / float(n), "err_rate": 1.0 - (c / float(n)),
                "z_partner_count": zp, "z_partner_rate": zp / float(n),
            }
    return out


def run_single_episode(
    table: np.ndarray,
    group_name: str,
    arm_cfg: dict,
    seed: int,
    split_dict: dict,
    ptype_mat: np.ndarray | None = None,
    return_system: bool = False,
) -> tuple:
    N = table.shape[0]
    mode = str(arm_cfg["mode"])
    codes = make_shared_codebook(seed, n_classes=N)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    g_tag = sum(ord(c) for c in group_name)
    m_tag = 1 if mode == "ep" else 2
    sys_seed = int(seed) * 1000 + N * 100 + g_tag * 17 + m_tag
    system = JournalControlTransportSystem(
        arm=arm_cfg["arm"], codebook=codes, seed=sys_seed,
        n_symbols=N, mode=mode, beta=float(arm_cfg.get("beta", PROD_BETA)),
    )

    sweeps = int(arm_cfg["sweeps"])
    half_sw = sweeps // 2
    acc_mid = 0.0
    final_tr_step_acc = 0.0
    for sw in range(1, sweeps + 1):
        final_tr_step_acc = system.adapt_step(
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
        z_partner_tr = table[z_idx, y_tr]
        tr_z_c = int(np.sum(p_tr == z_partner_tr))
        tr_z_rate = tr_z_c / float(tr_n)
        qt_pred = central_quotient_coset_id(group_name, p_tr)
        qt_true = central_quotient_coset_id(group_name, y_tr)
        tr_coset_c = int(np.sum(qt_pred == qt_true))
        tr_axis_acc = tr_coset_c / float(tr_n)
        tr_sgc = (tr_c / float(tr_coset_c)) if tr_coset_c > 0 else None

        z_partner_ho = table[z_idx, y_ho]
        ho_z_c = int(np.sum(p_ho == z_partner_ho))
        ho_z_rate = ho_z_c / float(ho_n)
        q_pred = central_quotient_coset_id(group_name, p_ho)
        q_true = central_quotient_coset_id(group_name, y_ho)
        ho_coset_c = int(np.sum(q_pred == q_true))
        ho_axis_acc = ho_coset_c / float(ho_n)
        ho_sgc = (ho_c / float(ho_coset_c)) if ho_coset_c > 0 else None
    else:
        tr_z_c, tr_z_rate, tr_coset_c, tr_axis_acc, tr_sgc = None, None, None, None, None
        ho_z_c, ho_z_rate, ho_coset_c, ho_axis_acc, ho_sgc = None, None, None, None, None
        z_partner_tr, z_partner_ho = None, None

    ho_pair_strata = None
    tr_pair_strata = None
    if ptype_mat is not None and z_partner_ho is not None and z_partner_tr is not None:
        ho_pair_strata = _pair_type_breakdown(ho, p_ho, y_ho, z_partner_ho, ptype_mat)
        tr_pair_strata = _pair_type_breakdown(tr, p_tr, y_tr, z_partner_tr, ptype_mat)

    hom_diag = compute_homomorphism_diagnostics(system, table, group_name) if group_name != "quasigroup_24" else None
    mi = system.manifold_integrity()

    rec = {
        "seed": int(seed), "group": group_name, "mode": mode, "order": int(N),
        "split_type": split_dict["split_type"], "mask_hex": split_dict["mask_hex"],
        "train_acc": float(tr_acc), "train_correct": int(tr_c), "train_total": int(tr_n),
        "train_coset_acc": tr_axis_acc, "train_sign_given_coset": tr_sgc,
        "train_z_partner_count": tr_z_c, "train_z_partner_rate": tr_z_rate,
        "ho_acc": float(ho_acc), "ho_acc_mid": float(acc_mid),
        "ho_correct": int(ho_c), "ho_total": int(ho_n),
        "ho_coset_correct": ho_coset_c, "ho_axis_acc": ho_axis_acc, "ho_sign_given_coset": ho_sgc,
        "ho_z_partner_count": ho_z_c, "ho_z_partner_rate": ho_z_rate,
        "ho_pair_strata": ho_pair_strata, "tr_pair_strata": tr_pair_strata,
        "free_res": float(np.median(system.free_res_log)),
        "max_free_res": float(np.max(system.free_res_log)),
        "nudge_res": float(np.median(system.nudge_res_log)),
        "max_nudge_res": float(np.max(system.nudge_res_log)),
        "free_cap_hits": int(system.free_cap_hits),
        "nudge_cap_hits": int(system.nudge_cap_hits),
        "eval_res_max": float(np.max(system.eval_res_log)),
        "eval_steps_max": int(np.max(system.eval_steps_log)),
        "manifold": mi,
        "final_step_train_acc": float(final_tr_step_acc),
        "homomorphism": hom_diag,
    }
    return rec, (system if return_system else None)


# =============================================================================
# Seed-Level Statistics (round(12) Tie-Perm + Paired Bootstrap 95% CI + Student-t)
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

    # Precompute all 5 algebraic tables & balanced MILP splits for seeds 401-415
    print("Precomputing algebraic tables and balanced MILP splits for fresh seeds 401-415...", flush=True)
    ts_sp = time.time()
    Tep, mep = make_e_plus_table()
    Tem, mem = make_e_minus_table()
    T2t, m2t = make_2t_table()
    Ts4, ms4 = make_s4_table()
    Tq24, mq24 = make_quasigroup24_table()
    tables = {"E_plus": Tep, "E_minus": Tem, "2T": T2t, "S_4": Ts4, "quasigroup_24": Tq24}
    ptypes = {"E_plus": classify_es32_pair_types(Tep, 16), "E_minus": classify_es32_pair_types(Tem, 16)}

    precomputed: dict[str, dict[int, dict]] = {g: {} for g in tables}
    latin_summary: dict[str, dict] = {}
    for gname, tab in tables.items():
        masks, lfs, lus = set(), [], []
        for s in FRESH_SEEDS:
            sp = make_task_split(tab, gname, s)
            precomputed[gname][s] = sp
            lb = latin_square_baseline(tab, sp["mask"])
            masks.add(sp["mask_hex"]); lfs.append(lb["latin_forced_acc"]); lus.append(lb["latin_uniform_cand_acc"])
        latin_summary[gname] = {
            "n_splits": len(FRESH_SEEDS), "unique_masks": len(masks),
            "latin_forced_mean": float(np.mean(lfs)), "latin_uniform_mean": float(np.mean(lus)),
        }
    print(f"Precomputed all 5 task splits in {time.time()-ts_sp:.1f}s!", flush=True)

    frozen = lock_start["frozen_hyperparams"]
    gradchecks: list[dict] = []
    param_counts: dict[str, dict] = {"N32": {}, "N24": {}}

    # Init gradchecks across ALL 4 arms (both EP ideal/prod AND FF ff_exact)
    cb24_init = make_shared_codebook(42, 24)
    cb32_init = make_shared_codebook(42, 32)
    for arm in ALL_ARMS:
        m24 = JournalControlTransportSystem(arm, cb24_init, seed=42, n_symbols=24, mode="ep", w_init_scale=0.25)
        param_counts["N24"][arm] = m24.param_counts()
        m32 = JournalControlTransportSystem(arm, cb32_init, seed=42, n_symbols=32, mode="ep", w_init_scale=0.25)
        param_counts["N32"][arm] = m32.param_counts()
        gradchecks.append(run_gradcheck_on_system(m24, "ideal", "init_N24_ep", n_dirs=10, seed=42))
        gradchecks.append(run_gradcheck_on_system(m24, "finite_beta_prod", "init_N24_ep", n_dirs=10, seed=42))
        m24_ff = JournalControlTransportSystem(arm, cb24_init, seed=42, n_symbols=24, mode="ff", w_init_scale=0.25)
        gradchecks.append(run_gradcheck_on_system(m24_ff, "ff_exact", "init_N24_ff", n_dirs=10, seed=42))

    raw_runs: dict[str, dict[str, dict[str, list[dict]]]] = {"ep": {}, "ff": {}}

    # Helper to run a block strictly on 1 single-threaded CPU
    def _run_block(mode: str, suite_key: str, group_list: list[str], arm_list: list[str]) -> None:
        for gname in group_list:
            raw_runs[mode].setdefault(gname, {})
            tab = tables[gname]
            pt = ptypes.get(gname, None)
            for arm in arm_list:
                tc = time.time()
                cfg = frozen[suite_key][arm]
                runs = []
                ckpt_sys, ckpt_sp = None, None
                for s in FRESH_SEEDS:
                    sp = precomputed[gname][s]
                    is_gc = (s == FRESH_SEEDS[0] and gname != "quasigroup_24")
                    rec, sys_ret = run_single_episode(tab, gname, cfg, s, sp, ptype_mat=pt, return_system=is_gc)
                    runs.append(rec)
                    if sys_ret is not None:
                        ckpt_sys, ckpt_sp = sys_ret, sp
                raw_runs[mode][gname][arm] = runs
                if ckpt_sys is not None and ckpt_sp is not None:
                    tr = ckpt_sp["train_pairs"]; y_tr = tab[tr[:, 0], tr[:, 1]]
                    b_real = (tr[:, 0], tr[:, 1], y_tr)
                    if mode == "ep":
                        gradchecks.append(run_gradcheck_on_system(
                            ckpt_sys, "finite_beta_prod", f"adapted_ep_{gname}_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
                        ))
                        gradchecks.append(run_gradcheck_on_system(
                            ckpt_sys, "ideal", f"adapted_ep_{gname}_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
                        ))
                    else:
                        gradchecks.append(run_gradcheck_on_system(
                            ckpt_sys, "ff_exact", f"adapted_ff_{gname}_s{FRESH_SEEDS[0]}", n_dirs=10, seed=600, batch=b_real,
                        ))
                m_ho = float(np.mean([r["ho_acc"] for r in runs]))
                m_tr = float(np.mean([r["train_acc"] for r in runs]))
                caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
                print(f"[{mode:2s}] {gname:14s} | {arm:12s} | ho={m_ho:.3f} tr={m_tr:.3f} caps={caps} ({time.time()-tc:.1f}s)", flush=True)

    # Execute ALL 4 controls sequentially on 1 CPU
    _run_block("ep", "es32_ep",  ["E_plus", "E_minus"], ES32_ARMS)
    _run_block("ep", "oct24_ep", ["2T", "S_4", "quasigroup_24"], OCT24_ARMS)
    _run_block("ff", "es32_ff",  ["E_plus", "E_minus"], ES32_ARMS)
    _run_block("ff", "oct24_ff", ["2T", "S_4", "quasigroup_24"], OCT24_ARMS)

    lock_end = verify_prereg_lock()
    _require(lock_end == lock_start, "PREREG_LOCK changed during fresh run!")
    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid fresh timestamps")

    # Seed vectors helper
    def V(mode: str, grp: str, arm: str, fn) -> np.ndarray:
        return _seed_vec(raw_runs[mode][grp][arm], fn)

    # --- Pre-Registered Primary Holm-Bonferroni Family (J1-J4, m=4, two-sided) ---
    primary_tests = {
        "J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP": paired_contrast(
            (V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_minus", "U2_ch4", lambda r: r["ho_acc"]))
            - (V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "U2_ch4", lambda r: r["ho_acc"]))
        ),
        "J2_WidthMatched_SU2_vs_SO3pad1_2T_vs_S4_EP": paired_contrast(
            (V("ep", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
            - (V("ep", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        ),
        "J3_GroupVsQuasigroup_SO4_mean2TS4_minus_Q24_EP": paired_contrast(
            0.5 * (V("ep", "2T", "SO4_ch4", lambda r: r["ho_acc"]) + V("ep", "S_4", "SO4_ch4", lambda r: r["ho_acc"]))
            - V("ep", "quasigroup_24", "SO4_ch4", lambda r: r["ho_acc"])
        ),
        "J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF": paired_contrast(
            (V("ff", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
            - (V("ff", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        ),
    }
    apply_holm(primary_tests, "tie_perm_p_two_sided", "holm_tie_perm", alpha=0.05)
    apply_holm(primary_tests, "wilcoxon_p_two_sided", "holm_wilcoxon", alpha=0.05)

    # --- Pre-Specified Substantive Secondary Contrasts (BH-FDR) ---
    j2_ep_vec = (
        (V("ep", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        - (V("ep", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
    )
    j2_ff_vec = (
        (V("ff", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        - (V("ff", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
    )
    j1_ep_vec = (
        (V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_minus", "U2_ch4", lambda r: r["ho_acc"]))
        - (V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "U2_ch4", lambda r: r["ho_acc"]))
    )
    j1_ff_vec = (
        (V("ff", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "E_minus", "U2_ch4", lambda r: r["ho_acc"]))
        - (V("ff", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "E_plus", "U2_ch4", lambda r: r["ho_acc"]))
    )
    su2_so4_ep = (
        (V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_minus", "SO4_ch4", lambda r: r["ho_acc"]))
        - (V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "SO4_ch4", lambda r: r["ho_acc"]))
    )
    su2_so4_ff = (
        (V("ff", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "E_minus", "SO4_ch4", lambda r: r["ho_acc"]))
        - (V("ff", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "E_plus", "SO4_ch4", lambda r: r["ho_acc"]))
    )

    secondary_tests = {
        # J1 nested Dyson commutant chain & M7 cell-stratified (H_loc vs H_type) tests
        "J1s_EP_SU2_vs_SO4_Eminus_vs_Eplus": paired_contrast(su2_so4_ep),
        "J1s_EP_U2_vs_SO4_Eminus_vs_Eplus": paired_contrast(
            (V("ep", "E_minus", "U2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_minus", "SO4_ch4", lambda r: r["ho_acc"]))
            - (V("ep", "E_plus", "U2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "SO4_ch4", lambda r: r["ho_acc"]))
        ),
        "J1s_EP_SU2_within_Eminus_minus_Eplus": paired_contrast(
            V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_acc"])
        ),
        "J1s_EP_U2_within_Eminus_minus_Eplus": paired_contrast(
            V("ep", "E_minus", "U2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "U2_ch4", lambda r: r["ho_acc"])
        ),
        "J1s_EP_SO4_within_Eminus_minus_Eplus": paired_contrast(
            V("ep", "E_minus", "SO4_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "SO4_ch4", lambda r: r["ho_acc"])
        ),
        "M7_EP_SU2_Eminus_minus_Eplus_on_D4_nc": paired_contrast(
            V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_pair_strata"]["D4_nc"]["acc"])
            - V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_pair_strata"]["D4_nc"]["acc"])
        ),
        "M7_EP_SU2_Eminus_minus_Eplus_on_Q8_nc": paired_contrast(
            V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_pair_strata"]["Q8_nc"]["acc"])
            - V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_pair_strata"]["Q8_nc"]["acc"])
        ),
        "M7_EP_SU2_Eminus_minus_Eplus_on_comm": paired_contrast(
            V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_pair_strata"]["comm"]["acc"])
            - V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_pair_strata"]["comm"]["acc"])
        ),
        "M7_EP_SU2_within_Eplus_Q8nc_minus_D4nc": paired_contrast(
            V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_pair_strata"]["Q8_nc"]["acc"])
            - V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_pair_strata"]["D4_nc"]["acc"])
        ),
        "M7_EP_SU2_within_Eminus_Q8nc_minus_D4nc": paired_contrast(
            V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_pair_strata"]["Q8_nc"]["acc"])
            - V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_pair_strata"]["D4_nc"]["acc"])
        ),
        # J2 width-matched SU2 vs SO3pad1 arm-level & sign-error breakdown
        "J2s_EP_2T_SU2_vs_SO3pad1_ho": paired_contrast(
            V("ep", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"])
        ),
        "J2s_EP_S4_SO3pad1_vs_SU2_ho": paired_contrast(
            V("ep", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]) - V("ep", "S_4", "SU2_ch4", lambda r: r["ho_acc"])
        ),
        "J2s_EP_2T_SU2_vs_SO3pad1_sgc": paired_contrast(
            V("ep", "2T", "SU2_ch4", lambda r: r["ho_sign_given_coset"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_sign_given_coset"])
        ),
        "J2s_EP_2T_SO3pad1_vs_SU2_ho_zpr": paired_contrast(
            V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_z_partner_rate"]) - V("ep", "2T", "SU2_ch4", lambda r: r["ho_z_partner_rate"])
        ),
        "J2s_EP_2T_SO3pad1_vs_SU2_train_zpr": paired_contrast(
            V("ep", "2T", "SO3pad1_ch4", lambda r: r["train_z_partner_rate"]) - V("ep", "2T", "SU2_ch4", lambda r: r["train_z_partner_rate"])
        ),
        "J2s_EP_2T_SU2_vs_SO3pad1_coset": paired_contrast(
            V("ep", "2T", "SU2_ch4", lambda r: r["ho_axis_acc"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_axis_acc"])
        ),
        # J3 native-arm vs quasigroup_24 contrasts
        "J3s_EP_SU2_2T_minus_Q24": paired_contrast(
            V("ep", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "quasigroup_24", "SU2_ch4", lambda r: r["ho_acc"])
        ),
        "J3s_EP_SO3pad1_S4_minus_Q24": paired_contrast(
            V("ep", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]) - V("ep", "quasigroup_24", "SO3pad1_ch4", lambda r: r["ho_acc"])
        ),
        "J3s_EP_SO4_Q24_minus_chance24": paired_contrast(
            V("ep", "quasigroup_24", "SO4_ch4", lambda r: r["ho_acc"]) - (1.0 / 24.0)
        ),
        # J4 feedforward replications & direct paired EP vs FF comparisons
        "J4s_FF_SU2_vs_U2_Eminus_vs_Eplus": paired_contrast(j1_ff_vec),
        "J4s_FF_SU2_vs_SO4_Eminus_vs_Eplus": paired_contrast(su2_so4_ff),
        "J4s_FF_SO4_mean2TS4_minus_Q24": paired_contrast(
            0.5 * (V("ff", "2T", "SO4_ch4", lambda r: r["ho_acc"]) + V("ff", "S_4", "SO4_ch4", lambda r: r["ho_acc"]))
            - V("ff", "quasigroup_24", "SO4_ch4", lambda r: r["ho_acc"])
        ),
        "J4s_FF_2T_SU2_vs_SO3pad1_ho": paired_contrast(
            V("ff", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"])
        ),
        "J4s_FF_S4_SO3pad1_vs_SU2_ho": paired_contrast(
            V("ff", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]) - V("ff", "S_4", "SU2_ch4", lambda r: r["ho_acc"])
        ),
        "J4s_FF_2T_SU2_vs_SO3pad1_sgc": paired_contrast(
            V("ff", "2T", "SU2_ch4", lambda r: r["ho_sign_given_coset"]) - V("ff", "2T", "SO3pad1_ch4", lambda r: r["ho_sign_given_coset"])
        ),
        "J4s_EP_minus_FF_J2_2T_S4_crossover": paired_contrast(j2_ep_vec - j2_ff_vec),
        "J4s_EP_minus_FF_J1_SU2_U2_crossover": paired_contrast(j1_ep_vec - j1_ff_vec),
        "J4s_EP_minus_FF_SU2_SO4_E_crossover": paired_contrast(su2_so4_ep - su2_so4_ff),
        "J4s_EP_minus_FF_SO4_2T_S4_mean": paired_contrast(
            0.5 * (V("ep", "2T", "SO4_ch4", lambda r: r["ho_acc"]) + V("ep", "S_4", "SO4_ch4", lambda r: r["ho_acc"]))
            - 0.5 * (V("ff", "2T", "SO4_ch4", lambda r: r["ho_acc"]) + V("ff", "S_4", "SO4_ch4", lambda r: r["ho_acc"]))
        ),
    }
    apply_bh(secondary_tests, "tie_perm_p_two_sided", "bh_fdr_q_tie_perm")

    results = {
        "schema_version": "d408_journal_controls_results_v1",
        "start_utc": started_utc,
        "finish_utc": finished_utc,
        "sys_flags_optimize": int(sys.flags.optimize),
        "total_elapsed_sec": float(time.time() - t0),
        "library_versions": library_versions(),
        "group_algebra_verified": {"E_plus": mep, "E_minus": mem, "2T": m2t, "S_4": ms4, "quasigroup_24": mq24},
        "prereg_lock": lock_start,
        "fresh_seeds": FRESH_SEEDS,
        "es32_arms": ES32_ARMS,
        "oct24_arms": OCT24_ARMS,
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

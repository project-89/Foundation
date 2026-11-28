"""
Post-Hoc Round-1 Opus 5.5 Remediation Diagnostics (`reviews/run_r1_diagnostics.py`).
Strictly READ-ONLY over locked execution code (`d417_data.py`, `d417_engine.py`, `run_d417.py`)
and untouched confirmatory results (`results_d417.json`).

Computes all diagnostics requested by Claude Opus 5.5 Round-1 (`reviews/opus_r1_review.md`):
  1. Re-run the exact 6 capped ZM3 evaluation settles at 10x max_steps (150,000) to verify
     whether they converge below eval_tol=1e-6 and whether ANY prediction flips.
  2. Canonical fixed-split `SNR vs BareDeltaRaw` (McNemar + 10,000-resample paired bootstrap),
     canonical `ZM2` immediate-readout ceiling & retention, and exact majority-class (`France`)
     baselines for ZM1/ZM2 across both 20-seed splits and canonical `fresh_test`.
  3. Pre-flip `ZM3` per-group (`flipped_fr_en` and `unchanged_fi_ru`) baselines across all 20 fresh seeds.
  4. Exact 3-way determinism receipt comparing `determinism_s41711_py.json`, `determinism_s41711_pyO.json`,
     and `results_d417.json["raw_runs"][0]` (fresh seed 41711).
  5. Exact Nadeau-Bengio (2003) repeated-split variance-corrected paired t-test p-values
     (`var_nb = (1/K + n_te/n_tr) * s^2`, `df = K - 1 = 19`) for ALL 4 primary & 14 secondary contrasts
     (plus Holm-adjusted Nadeau-Bengio p-values on the m=4 primary family).
  6. Exact corpus deduplication / missing-QID / label-fallback accounting.

Zero bare `assert` statements (`_require(...)`).
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sys
from collections import Counter
from pathlib import Path
from typing import Any

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

STUDY_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STUDY_DIR))

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

from d417_data import (  # noqa: E402
    BRIDGE_V2_PROBE_PROPS,
    CACHE_DIR,
    _require,
    fit_train_pca_ols,
    load_wikidata_zmath_dataset,
    make_canonical_fixed_split,
    make_stratified_split,
)
from d417_engine import (  # noqa: E402
    PCA_DIM,
    ZM3_EVAL_MAX_STEPS,
    ZM3_EVAL_TOL,
    ZM3_N_OSC,
    ZM3_P_BODY,
    ZM3_PAIR_I,
    ZM3_PAIR_J,
    ZM3_PHASE1_EP_EPOCHS,
    ZM3_PHASE1_EP_LR,
    ZM3_PHASE2_EP_EPOCHS,
    ZM3_PHASE2_EP_LR,
    ZM3_PROD_BETA,
    ZM3_R_POST_FULL,
    ZM3_R_POST_SELECTIVE,
    ZM3_R_PRE,
    ZM3_RIDGE,
    ZM3_T_ACT,
    ZM3_TRAIN_MAX_STEPS,
    ZM3_TRAIN_TOL,
    ZM3_W_DECAY,
    ZM3_W_INIT_STD,
    _macro_lang_acc,
    _zm3_eval_body_nb,
    _zm3_train_ep_epoch_nb,
    run_zm1_on_split,
    run_zm2_on_split,
)
from run_d417 import (  # noqa: E402
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    bh_and_by_adjust,
    holm_adjust,
    paired_entity_mcnemar_and_boot,
    summarize_paired_contrast,
)


def nadeau_bengio_corrected_t(diffs: list[float], n_te: int, n_tr: int) -> dict[str, float]:
    """
    Nadeau & Bengio (2003) repeated-holdout variance-corrected paired t-test:
      se_nb = sqrt((1/K + n_te/n_tr) * s^2), df = K - 1.
    """
    d = np.asarray(diffs, dtype=np.float64)
    k = len(d)
    mean_v = float(np.mean(d))
    var_v = float(np.var(d, ddof=1)) if k > 1 else 0.0
    se_nb = math.sqrt((1.0 / float(k) + float(n_te) / float(n_tr)) * var_v)
    if se_nb > 0.0:
        t_stat = mean_v / se_nb
        p_val = float(2.0 * stats.t.sf(abs(t_stat), df=k - 1))
    else:
        t_stat = math.inf if mean_v > 0 else (-math.inf if mean_v < 0 else 0.0)
        p_val = 0.0 if mean_v != 0.0 else 1.0
    t_crit = float(stats.t.ppf(0.975, df=k - 1))
    return {
        "k": int(k),
        "n_te": int(n_te),
        "n_tr": int(n_tr),
        "ratio_te_tr": float(n_te) / float(n_tr),
        "mean_diff": mean_v,
        "se_nb": se_nb,
        "t_nb": float(t_stat),
        "p_nb_two_sided": p_val,
        "ci95_nb_lo": float(mean_v - t_crit * se_nb),
        "ci95_nb_hi": float(mean_v + t_crit * se_nb),
    }


def diagnose_zm3_preflip_and_10x_caps(ds: dict[str, Any]) -> dict[str, Any]:
    """
    Reproduce ZM3 training identically per fresh seed (read-only) to extract:
      (a) exact pre-flip `flipped_fr_en` and `unchanged_fi_ru` baselines across all 20 fresh seeds,
      (b) exact 10x max_steps (150,000) re-evaluation on every fresh seed/manifold that had eval_caps > 0.
    """
    records = ds["records"]
    zm3_cs = ds["zm3_top8_countries"]
    zm3_ls = ds["zm3_top4_langs"]
    c2i = {c: k for k, c in enumerate(zm3_cs)}
    l2i = {l: k for k, l in enumerate(zm3_ls)}
    K_C, K_L = len(zm3_cs), len(zm3_ls)

    res_locked = json.loads((STUDY_DIR / "results_d417.json").read_text(encoding="utf-8"))
    raw_by_seed = {int(r["seed"]): r for r in res_locked["raw_runs"]}
    cap_targets = set()
    for r in res_locked["raw_runs"]:
        for mn in ("Z_L3", "Z_HAAR"):
            if int(r["zm3"][mn]["eval_caps"]) > 0:
                cap_targets.add((int(r["seed"]), mn))

    pre_fr_en_z: list[float] = []
    pre_fi_ru_z: list[float] = []
    pre_fr_en_h: list[float] = []
    pre_fi_ru_h: list[float] = []
    cap_reruns: list[dict[str, Any]] = []
    total_pred_flips_10x = 0
    total_caps_remaining_10x = 0

    for seed in FRESH_SEEDS:
        tr3, te3 = make_stratified_split(
            records, seed + 300, "lang", set(zm3_ls), extra_filter=("country", set(zm3_cs)), test_frac=0.50
        )
        for mname, Z_full in (("Z_L3", ds["Z_L3"]), ("Z_HAAR", ds["Z_HAAR"])):
            # Reproduce exact RNG sequence of run_zm3_on_split
            rng = np.random.default_rng(int(seed + 3000))
            X_tr, X_te, M1 = fit_train_pca_ols(
                Z_full, records, tr3, te3, zm3_cs, "country", dim=PCA_DIM, ridge=ZM3_RIDGE
            )
            y_c_tr = np.array([c2i[records[i]["country"]] for i in tr3], dtype=np.int64)
            y_l_tr = np.array([l2i[records[i]["lang"]] for i in tr3], dtype=np.int64)
            y_l_te = np.array([l2i[records[i]["lang"]] for i in te3], dtype=np.int64)
            H_tr, H_te = X_tr @ M1, X_te @ M1
            mu_h = H_tr.mean(axis=0, keepdims=True)
            sd_h = H_tr.std(axis=0, keepdims=True) + 1e-6
            phi_tr = np.clip(1.1 * (H_tr - mu_h) / sd_h, -2.2, 2.2)
            phi_te = np.clip(1.1 * (H_te - mu_h) / sd_h, -2.2, 2.2)

            M2_hat = np.full((K_C, K_L), 1.0 / float(K_L), dtype=np.float64)
            w_R = np.zeros(K_L, dtype=np.float64)
            w_MF = np.zeros(PCA_DIM, dtype=np.float64)
            l_cnt = np.array([max(1, int(np.sum(y_l_tr == k))) for k in range(K_L)], dtype=np.float64)
            l_bal = (1.0 / l_cnt) / float(np.mean(1.0 / l_cnt))
            for _ in range(8):
                for m in rng.permutation(len(tr3)):
                    cm, lm = int(y_c_tr[m]), int(y_l_tr[m])
                    rm = float(ZM3_R_PRE[lm])
                    oh = np.zeros(K_L, dtype=np.float64)
                    oh[lm] = 1.0
                    M2_hat[cm] += 0.15 * (oh - M2_hat[cm])
                    w_R[lm] += 0.25 * (rm - w_R[lm])
                    w_MF += 0.06 * l_bal[lm] * (rm - float(np.dot(w_MF, X_tr[m]))) * X_tr[m]

            W0 = np.zeros((ZM3_N_OSC, ZM3_N_OSC), dtype=np.float64)
            for k in range(ZM3_P_BODY):
                v = float(rng.normal(0.0, ZM3_W_INIT_STD))
                W0[ZM3_PAIR_I[k], ZM3_PAIR_J[k]] = v
                W0[ZM3_PAIR_J[k], ZM3_PAIR_I[k]] = v

            y_pre_tr = (ZM3_R_PRE[y_l_tr] > 0.0).astype(np.int64)
            y_pre_te = (ZM3_R_PRE[y_l_te] > 0.0).astype(np.int64)
            w_pre_tr = l_bal[y_l_tr].copy()
            W_pre = W0.copy()
            for _ in range(ZM3_PHASE1_EP_EPOCHS):
                ord_p = rng.permutation(len(tr3)).astype(np.int64)
                _zm3_train_ep_epoch_nb(
                    W_pre, phi_tr, y_pre_tr, w_pre_tr, ord_p,
                    ZM3_PHASE1_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
                )
            pr_pre, c_pre15, mg_pre15 = _zm3_eval_body_nb(W_pre, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
            fr_en = _macro_lang_acc(pr_pre, y_pre_te, y_l_te, (0, 1))
            fi_ru = _macro_lang_acc(pr_pre, y_pre_te, y_l_te, (2, 3))
            if mname == "Z_L3":
                pre_fr_en_z.append(fr_en)
                pre_fi_ru_z.append(fi_ru)
            else:
                pre_fr_en_h.append(fr_en)
                pre_fi_ru_h.append(fi_ru)

            if (seed, mname) not in cap_targets:
                continue

            # Check W_pre and both reval protocols at 15k vs 150k steps!
            if c_pre15 > 0:
                pr_pre150, c_pre150, mg_pre150 = _zm3_eval_body_nb(W_pre, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS * 10)
                flips = int(np.sum(pr_pre != pr_pre150))
                total_pred_flips_10x += flips
                total_caps_remaining_10x += int(c_pre150)
                cap_reruns.append({
                    "seed": seed, "manifold": mname, "stage": "pre_flip", "arm": "W_pre",
                    "caps_15k": int(c_pre15), "max_g_15k": float(mg_pre15),
                    "caps_150k": int(c_pre150), "max_g_150k": float(mg_pre150),
                    "pred_flips": flips,
                    "macro_delta": float(_macro_lang_acc(pr_pre150, y_pre_te, y_l_te, (0, 1, 2, 3)) - _macro_lang_acc(pr_pre, y_pre_te, y_l_te, (0, 1, 2, 3))),
                })

            for stage_lbl, R_tgt, offset in (("selective", ZM3_R_POST_SELECTIVE, 77), ("full_flip", ZM3_R_POST_FULL, 99)):
                prng = np.random.default_rng(int(seed + 3000) + offset)
                w_R_post = w_R.copy()
                for _ in range(8):
                    for lid in range(K_L):
                        w_R_post[lid] += 0.45 * (R_tgt[lid] - w_R_post[lid])

                def _mk_t(vp: np.ndarray, lo: np.ndarray | None) -> tuple[np.ndarray, np.ndarray]:
                    tg = (vp > 0.0).astype(np.int64)
                    if lo is not None:
                        pl = np.argmax(lo, axis=1)
                        cp = np.array([max(1, int(np.sum(pl == k))) for k in range(K_L)], dtype=np.float64)
                        bal = ((1.0 / cp) / float(np.mean(1.0 / cp)))[pl]
                    else:
                        n1, n0 = max(1, int(np.sum(tg == 1))), max(1, int(np.sum(tg == 0)))
                        bal = np.where(tg == 1, 0.5 * len(tg) / float(n1), 0.5 * len(tg) / float(n0))
                    return tg, np.minimum(2.0, bal * np.clip(np.abs(vp) * 1.5, 0.25, 1.5))

                occ_sr = H_tr @ M2_hat
                tgt_sr, w_sr = _mk_t(occ_sr @ w_R_post, occ_sr)
                perm_r = prng.permutation(K_C)
                while bool(np.any(perm_r == np.arange(K_C))):
                    perm_r = prng.permutation(K_C)
                occ_pm = H_tr @ M2_hat[perm_r]
                tgt_pm, w_pm = _mk_t(occ_pm @ w_R_post, occ_pm)
                tgt_mf, w_mf = _mk_t(X_tr @ w_MF, None)

                W_sr, W_pm, W_mf = W_pre.copy(), W_pre.copy(), W_pre.copy()
                for _ in range(ZM3_PHASE2_EP_EPOCHS):
                    ord_r = prng.permutation(len(tr3)).astype(np.int64)
                    for Wc, tg, wt in ((W_sr, tgt_sr, w_sr), (W_pm, tgt_pm, w_pm), (W_mf, tgt_mf, w_mf)):
                        _zm3_train_ep_epoch_nb(
                            Wc, phi_tr, tg, wt, ord_r,
                            ZM3_PHASE2_EP_LR, ZM3_W_DECAY, ZM3_PROD_BETA, ZM3_T_ACT, ZM3_TRAIN_TOL, ZM3_TRAIN_MAX_STEPS
                        )
                y_tgt_te = (R_tgt[y_l_te] > 0.0).astype(np.int64)
                for arm_lbl, Wev in (("ep_sr", W_sr), ("ep_mf", W_mf), ("ep_perm_sr", W_pm)):
                    p15, c15, mg15 = _zm3_eval_body_nb(Wev, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS)
                    if c15 > 0:
                        m15 = float(_macro_lang_acc(p15, y_tgt_te, y_l_te, (0, 1, 2, 3)))
                        stage_key = "selective_reval" if stage_lbl == "selective" else "full_flip_reval"
                        locked_m = float(raw_by_seed[seed]["zm3"][mname][stage_key]["arms"][arm_lbl]["macro_4lang"])
                        _require(abs(m15 - locked_m) < 1e-12, f"15k rerun mismatch vs raw_runs on seed {seed} {mname} {stage_lbl} {arm_lbl}: {m15} vs {locked_m}")
                        p150, c150, mg150 = _zm3_eval_body_nb(Wev, phi_te, ZM3_EVAL_TOL, ZM3_EVAL_MAX_STEPS * 10)
                        flips = int(np.sum(p15 != p150))
                        total_pred_flips_10x += flips
                        total_caps_remaining_10x += int(c150)
                        cap_reruns.append({
                            "seed": seed, "manifold": mname, "stage": stage_lbl, "arm": arm_lbl,
                            "caps_15k": int(c15), "max_g_15k": float(mg15),
                            "caps_150k": int(c150), "max_g_150k": float(mg150),
                            "pred_flips": flips,
                            "locked_macro_verified": True,
                            "macro_delta": float(_macro_lang_acc(p150, y_tgt_te, y_l_te, (0, 1, 2, 3)) - m15),
                        })

    _require(sum(x["caps_15k"] for x in cap_reruns) == 6, f"Expected to reproduce all 6 eval caps, got {cap_reruns}")
    return {
        "preflip_20seed_subgroups": {
            "Z_L3_flipped_fr_en_mean": float(np.mean(pre_fr_en_z)),
            "Z_L3_flipped_fr_en_sd": float(np.std(pre_fr_en_z, ddof=1)),
            "Z_L3_unchanged_fi_ru_mean": float(np.mean(pre_fi_ru_z)),
            "Z_L3_unchanged_fi_ru_sd": float(np.std(pre_fi_ru_z, ddof=1)),
            "Z_HAAR_flipped_fr_en_mean": float(np.mean(pre_fr_en_h)),
            "Z_HAAR_unchanged_fi_ru_mean": float(np.mean(pre_fi_ru_h)),
        },
        "eval_caps_10x_rerun": {
            "n_capped_settles_reproduced": int(sum(x["caps_15k"] for x in cap_reruns)),
            "n_caps_remaining_at_150k": int(total_caps_remaining_10x),
            "total_prediction_flips_at_150k": int(total_pred_flips_10x),
            "details": cap_reruns,
        },
    }


def main() -> None:
    ds = load_wikidata_zmath_dataset()
    records = ds["records"]
    top8 = ds["top8_countries"]
    res = json.loads((STUDY_DIR / "results_d417.json").read_text(encoding="utf-8"))

    # 1. Corpus deduplication & label-fallback accounting
    with open(CACHE_DIR / "v4_unified_dataset.json", "r", encoding="utf-8") as fh:
        raw_items = json.load(fh)["items"]
    with open(CACHE_DIR / "wikidata_raw.json", "r", encoding="utf-8") as fh:
        wd1 = json.load(fh)
    with open(CACHE_DIR / "v4_fresh_wikidata_raw.json", "r", encoding="utf-8") as fh:
        wd2 = json.load(fh)
    wd_all = {**wd1, **wd2}
    lbl_counts_wd = Counter(v.get("label") for v in wd_all.values() if v.get("label"))
    n_ambig_labels_wd = sum(1 for _, c in lbl_counts_wd.items() if c > 1)
    lbl_to_qid = {v.get("label"): q for q, v in wd_all.items() if v.get("label")}
    n_direct_qid = 0
    n_label_fallback = 0
    n_missing_wd = 0
    n_dup_qid = 0
    n_retained_ambig_lbl = 0
    split_x_match: dict[str, dict[str, int]] = {}
    seen_q = set()
    for it in raw_items:
        q_dir = it.get("qid")
        q_lbl = lbl_to_qid.get(it["subject"])
        q = q_dir or q_lbl
        if not q or q not in wd_all:
            n_missing_wd += 1
            continue
        if q in seen_q:
            n_dup_qid += 1
            continue
        seen_q.add(q)
        sp = str(it["split"])
        split_x_match.setdefault(sp, {"direct_qid": 0, "label_fallback": 0})
        if q_dir:
            n_direct_qid += 1
            split_x_match[sp]["direct_qid"] += 1
        else:
            n_label_fallback += 1
            split_x_match[sp]["label_fallback"] += 1
            if lbl_counts_wd.get(it["subject"], 0) > 1:
                n_retained_ambig_lbl += 1
    corpus_audit = {
        "raw_v4_items": len(raw_items),
        "retained_unique_qids": len(seen_q),
        "dropped_missing_or_unmatched_wd": n_missing_wd,
        "dropped_duplicate_qids": n_dup_qid,
        "matched_via_direct_qid": n_direct_qid,
        "matched_via_label_fallback": n_label_fallback,
        "split_by_match_mode": split_x_match,
        "ambiguous_labels_in_wd_all": int(n_ambig_labels_wd),
        "retained_label_fallback_with_ambiguous_wd_label": int(n_retained_ambig_lbl),
    }

    # 2. Canonical fixed-split SNR vs BareDeltaRaw & BareDeltaRaw vs BareDeltaUnit + ZM2 ceiling + majority baselines
    tr12_c, te12_c = make_canonical_fixed_split(records, "country", set(top8))
    zm1_c = run_zm1_on_split(records, ds["Z_L3"], top8, tr12_c, te12_c, BRIDGE_V2_PROBE_PROPS, rng_seed=41799 + 10, return_per_entity=True)
    pe1_c = zm1_c["per_entity"]
    canon_snr_vs_bdr = paired_entity_mcnemar_and_boot(pe1_c["snr"], pe1_c["bare_delta_raw"], seed=41799 + 102)
    canon_bdr_vs_bdu = paired_entity_mcnemar_and_boot(pe1_c["bare_delta_raw"], pe1_c["bare_delta_unit"], seed=41799 + 103)
    zm2_c = run_zm2_on_split(records, ds["Z_L3"], top8, tr12_c, te12_c, rng_seed=41799 + 20, n_trials=len(te12_c), return_per_trial=False)

    # Majority-class baselines (most frequent country on TRAIN predicted for every TEST entity)
    c_tr_c = Counter(records[i]["country"] for i in tr12_c)
    maj_c_canon = c_tr_c.most_common(1)[0][0]
    maj_acc_canon = float(np.mean([records[i]["country"] == maj_c_canon for i in te12_c]))
    maj_20_accs: list[float] = []
    for s in FRESH_SEEDS:
        trs, tes = make_stratified_split(records, s, "country", set(top8), test_frac=0.50)
        mc = Counter(records[i]["country"] for i in trs).most_common(1)[0][0]
        maj_20_accs.append(float(np.mean([records[i]["country"] == mc for i in tes])))

    # 3. Dev/Fresh OOS test-set overlap rate (BOTH ZM1/ZM2 country split AND ZM3 language split!)
    dev_te_union: set[int] = set()
    for ds_seed in [41701, 41702, 41703]:
        _, dte = make_stratified_split(records, ds_seed, "country", set(top8), test_frac=0.50)
        dev_te_union.update(dte)
    fresh_test_set = set(te12_c)
    dev_overlap_fresh = len(dev_te_union.intersection(fresh_test_set)) / float(len(fresh_test_set))

    zm3_cs_set, zm3_ls_set = set(ds["zm3_top8_countries"]), set(ds["zm3_top4_langs"])
    _, te3_c = make_canonical_fixed_split(records, "lang", zm3_ls_set, extra_filter=("country", zm3_cs_set))
    dev_te3_union: set[int] = set()
    for ds_seed in [41701, 41702, 41703]:
        _, dte3 = make_stratified_split(records, ds_seed + 300, "lang", zm3_ls_set, extra_filter=("country", zm3_cs_set), test_frac=0.50)
        dev_te3_union.update(dte3)
    fresh_test3_set = set(te3_c)
    dev_overlap_fresh3 = len(dev_te3_union.intersection(fresh_test3_set)) / float(len(fresh_test3_set))

    # 4. 3-way determinism check including raw_runs[0] (seed 41711) from results_d417.json
    py0 = json.loads((STUDY_DIR / "determinism_s41711_py.json").read_text(encoding="utf-8"))
    py1 = json.loads((STUDY_DIR / "determinism_s41711_pyO.json").read_text(encoding="utf-8"))
    raw0 = dict(res["raw_runs"][0])
    _require(int(raw0["seed"]) == 41711, "raw_runs[0] is not seed 41711")
    raw0.pop("elapsed_s", None)
    h_py0 = hashlib.sha256(json.dumps(py0["result"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    h_py1 = hashlib.sha256(json.dumps(py1["result"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    h_raw0 = hashlib.sha256(json.dumps(raw0, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    _require(h_py0 == h_py1 == h_raw0, f"3-way determinism mismatch: {h_py0}, {h_py1}, {h_raw0}")

    # 5. Exact Nadeau-Bengio corrected t-tests for ALL primary & secondary contrasts
    n_te_12 = int(res["raw_runs"][0]["zm1"]["Z_L3"]["n_test"])
    n_tr_12 = int(res["raw_runs"][0]["zm1"]["Z_L3"]["n_train"])
    n_te_3 = int(res["raw_runs"][0]["zm3"]["Z_L3"]["n_test"])
    n_tr_3 = int(res["raw_runs"][0]["zm3"]["Z_L3"]["n_train"])

    nb_primary: dict[str, Any] = {}
    for k in PRIMARY_CONTRASTS:
        nte, ntr = (n_te_3, n_tr_3) if k.startswith("ZM3") else (n_te_12, n_tr_12)
        nb_primary[k] = nadeau_bengio_corrected_t(res["primary_tests"][k]["seed_diffs"], nte, ntr)
    nb_prim_holm = holm_adjust({k: nb_primary[k]["p_nb_two_sided"] for k in PRIMARY_CONTRASTS})
    for k in PRIMARY_CONTRASTS:
        nb_primary[k]["holm_p_nb"] = nb_prim_holm[k]

    nb_secondary: dict[str, Any] = {}
    for k in SECONDARY_CONTRASTS:
        nte, ntr = (n_te_3, n_tr_3) if k.startswith("ZM3") else (n_te_12, n_tr_12)
        nb_secondary[k] = nadeau_bengio_corrected_t(res["secondary_tests"][k]["seed_diffs"], nte, ntr)
    nb_sec_bh, nb_sec_by = bh_and_by_adjust({k: nb_secondary[k]["p_nb_two_sided"] for k in SECONDARY_CONTRASTS})
    for k in SECONDARY_CONTRASTS:
        nb_secondary[k]["bh_q_nb"] = nb_sec_bh[k]
        nb_secondary[k]["by_q_nb"] = nb_sec_by[k]

    # Post-hoc 20-seed BDR - BDU contrast (un-normalization decomposition)
    bdr_minus_bdu_diffs = [
        float(r["zm1"]["Z_L3"]["all_acc"]["bare_delta_raw"] - r["zm1"]["Z_L3"]["all_acc"]["bare_delta_unit"])
        for r in res["raw_runs"]
    ]
    posthoc_20seed_bdr_minus_bdu = {
        "summary": summarize_paired_contrast(bdr_minus_bdu_diffs, FRESH_SEEDS),
        "nadeau_bengio": nadeau_bengio_corrected_t(bdr_minus_bdu_diffs, n_te_12, n_tr_12),
    }

    # Dev scratch script mtimes vs PREREG_LOCK UTC
    import datetime
    dev_scratch_mtimes = {}
    for fn in ("dev_proto_d417.py", "dev_proto_zm3.py", "dev_calibrate_d417.py"):
        fp = STUDY_DIR / fn
        if fp.is_file():
            mt = datetime.datetime.fromtimestamp(fp.stat().st_mtime, tz=datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            dev_scratch_mtimes[fn] = mt

    # 6. ZM3 pre-flip subgroups & 10x eval cap rerun
    zm3_diag = diagnose_zm3_preflip_and_10x_caps(ds)

    out = {
        "corpus_dedup_audit": corpus_audit,
        "dev_fresh_data_overlap": {
            "zm1_zm2_n_fresh_test_top8": len(fresh_test_set),
            "zm1_zm2_n_in_any_dev_test_half": len(dev_te_union.intersection(fresh_test_set)),
            "zm1_zm2_overlap_fraction": round(dev_overlap_fresh, 4),
            "zm3_n_fresh_test": len(fresh_test3_set),
            "zm3_n_in_any_dev_test_half": len(dev_te3_union.intersection(fresh_test3_set)),
            "zm3_overlap_fraction": round(dev_overlap_fresh3, 4),
        },
        "dev_scratch_mtimes_utc": dev_scratch_mtimes,
        "majority_class_baselines": {
            "majority_country_qid": maj_c_canon,
            "majority_country_label": ds["vlab"].get(maj_c_canon, maj_c_canon),
            "fresh_20seed_mean": float(np.mean(maj_20_accs)),
            "fresh_20seed_sd": float(np.std(maj_20_accs, ddof=1)),
            "canonical_fresh_test": maj_acc_canon,
        },
        "canonical_additional": {
            "zm1_snr_vs_baredelta_raw": canon_snr_vs_bdr,
            "zm1_baredelta_raw_vs_unit": canon_bdr_vs_bdu,
            "zm2_latch_on": zm2_c["acc"]["latch_on"],
            "zm2_immediate_ceiling": zm2_c["acc"]["immediate_ceiling"],
            "zm2_retention_ratio": zm2_c["retention_ratio_vs_ceiling"],
        },
        "posthoc_20seed_bdr_minus_bdu": posthoc_20seed_bdr_minus_bdu,
        "determinism_3way_seed41711": {
            "py_eq_pyO_eq_results_raw0": True,
            "sha256": h_py0,
        },
        "nadeau_bengio_primary": nb_primary,
        "nadeau_bengio_secondary": nb_secondary,
        "zm3_diagnostics": zm3_diag,
    }
    out_p = STUDY_DIR / "reviews" / "r1_audit_diagnostics.json"
    out_p.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_p}")
    print("3-way determinism py==pyO==raw_runs[0]:", out["determinism_3way_seed41711"])
    print("10x eval cap rerun:", zm3_diag["eval_caps_10x_rerun"]["n_capped_settles_reproduced"],
          "remaining_caps:", zm3_diag["eval_caps_10x_rerun"]["n_caps_remaining_at_150k"],
          "pred_flips:", zm3_diag["eval_caps_10x_rerun"]["total_prediction_flips_at_150k"])
    print("Canonical SNR vs BareDeltaRaw:", canon_snr_vs_bdr)
    print("Majority baseline 20-seed:", round(out["majority_class_baselines"]["fresh_20seed_mean"], 4),
          "canon:", round(maj_acc_canon, 4))
    print("Pre-flip ZM3 Z_L3 Fr/En:", round(zm3_diag["preflip_20seed_subgroups"]["Z_L3_flipped_fr_en_mean"], 4),
          "Fi/Ru:", round(zm3_diag["preflip_20seed_subgroups"]["Z_L3_unchanged_fi_ru_mean"], 4))
    print("Nadeau-Bengio primary Holm p:", {k: f"{v['holm_p_nb']:.4g}" for k, v in nb_primary.items()})


if __name__ == "__main__":
    main()

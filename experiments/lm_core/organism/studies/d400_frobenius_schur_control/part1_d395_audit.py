"""
Part 1: d395 Mechanism Audit (C1, C2, C4) — Strictly isolated inside frobenius_schur_control/.
Replays locked d395 checkpoints deterministically (verified bit-for-bit against d395 results.json!)
using <= 2 single-threaded Python processes:
  - C1: Pure feedforward M(R(h))U(g) vs clamped-output (o == 0) b_{o=0} vs full free b/o antipodality
        across ALL 6 d395 arms on seeds 326-330 (Q8 & D4, 8-pair & 12-pair).
  - C2: Exact per-cell prediction, algebraic rule classification, and mouth-energy rank analysis on Q8 & D4
        (explaining WHY SU2_ch4 hits 0/960 z-partner on Q8 and 0/480 true-label on D4 12-pair).
  - C4: SO4_ch2__R_lin sw600 2x2 factorial gradcheck attribution (beta=0.01/0.003/0.001 x tol=1e-6/1e-12)
        PLUS actual cap-hit batch gradchecks on D4 s326 sp0, Q8 s333 sp3, and D4 s335 sp2!
"""
from __future__ import annotations

import json
import multiprocessing as mp
import os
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

import numpy as np  # noqa: E402

from d395_replay_lib import (  # noqa: E402
    ALL_ARMS,
    D4_NAMES,
    IDEAL_DT,
    IDEAL_MAX_STEPS,
    IDEAL_MOM,
    IDEAL_TOL,
    PROD_BETA,
    PROD_DT,
    PROD_FREE_STEPS,
    PROD_MOM,
    PROD_NUDGE_STEPS,
    PROD_TOL,
    Q8_NAMES,
    BinaryRewardOracle,
    RankControlTransportEP,
    compute_c1_diagnostics,
    group_center_indices,
    make_d4_table,
    make_q8_table,
    make_shared_codebook,
    make_stratified_nonabelian_splits,
    quotient_coset_id,
    run_ep_gradcheck_custom,
)

D395_DIR = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d395_nonabelian_rank_control"
D395_LOCK = os.path.join(D395_DIR, "PREREG_LOCK.json")
D395_RES = os.path.join(D395_DIR, "results.json")
REPLAY_SEEDS = list(range(326, 331))  # 5 seeds (326-330) across all 6 arms x 2 groups x 4 splits = 240 episodes


def _sample_real_batch_no_rng_mutate(model, table, tr, seed_tag):
    _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
    e = model.mouth_energies(o0)
    logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
    probs = np.exp(logits); probs /= np.sum(probs, axis=-1, keepdims=True)
    rng_gc = np.random.default_rng([20261125, 88102, seed_tag])
    ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
    rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
    return (tr[:, 0], tr[:, 1], ch, rw)


def _replay_one(table, group_name, arm_cfg, seed, split_dict, capture_first_cap_hit=False):
    codes = make_shared_codebook(seed)
    tr = split_dict["train_pairs"]
    ho = split_dict["heldout_pairs"]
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
    cap_hits = []
    for sw in range(1, int(arm_cfg["sweeps"]) + 1):
        _, snap = model.learn_step(
            tr[:, 0], tr[:, 1], oracle,
            lr_W=float(arm_cfg["lr_W"]),
            lr_op=float(arm_cfg["lr_op"]),
            wd_W=float(arm_cfg["wd_W"]),
            capture_cap_hit=(capture_first_cap_hit and len(cap_hits) < 3),
        )
        if snap is not None:
            snap["sweep"] = sw
            cap_hits.append(snap)
        if sw == 300:
            _ = model.predict(ho[:, 0], ho[:, 1], log_eval=False)
    p_tr = model.predict(tr[:, 0], tr[:, 1], log_eval=True)
    p_ho = model.predict(ho[:, 0], ho[:, 1], log_eval=True)
    tr_acc, tr_c, tr_n = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
    ho_acc, ho_c, ho_n = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)
    return model, p_tr, p_ho, tr_acc, ho_acc, cap_hits


def _analyze_c2_cells(group_name, table, split_dict, p_free_grid, p_wb0_grid, e_free_grid):
    z = 1 if group_name == "Q8" else 2
    center = set(group_center_indices(table))
    inv = np.array([int(np.where(table[g] == 0)[0][0]) for g in range(8)], dtype=np.int64)
    ho = split_dict["heldout_pairs"]
    rev = split_dict["heldout_is_rev_noncomm"]
    cells = []
    for idx, (g, h) in enumerate(ho):
        gi, hi = int(g), int(h)
        y_true = int(table[gi, hi])
        y_z = int(table[z, y_true])
        y_swap = int(table[hi, gi])
        y_inv = int(inv[y_true])
        pf = int(p_free_grid[gi, hi])
        pf_tw = int(p_free_grid[hi, gi])
        p0 = int(p_wb0_grid[gi, hi])
        p0_tw = int(p_wb0_grid[hi, gi])
        energies = e_free_grid[gi, hi]
        order = np.argsort(energies)
        rank_true = int(np.where(order == y_true)[0][0])
        rank_z = int(np.where(order == y_z)[0][0])
        cells.append({
            "g": gi, "h": hi,
            "is_rev_nc": bool(rev[idx]),
            "is_center_x_center": bool((gi in center) and (hi in center)),
            "y_true": y_true, "y_z": y_z, "y_swap": y_swap, "y_inv": y_inv,
            "pred_free": pf, "pred_free_twin": pf_tw,
            "pred_wb0": p0, "pred_wb0_twin": p0_tw,
            "rank_true": rank_true, "rank_z": rank_z,
            "e_true": float(energies[y_true]), "e_z": float(energies[y_z]),
            "e_pred": float(energies[pf]),
            "coset_true": int(quotient_coset_id(group_name, y_true)),
            "coset_pred": int(quotient_coset_id(group_name, pf)),
            "coset_pred_wb0": int(quotient_coset_id(group_name, p0)),
        })
    return cells


def _worker_replay(arm_names, frozen_arms, d395_raw, tag):
    q8 = make_q8_table()
    d4 = make_d4_table()
    tables = {"Q8": q8, "D4": d4}
    out = {"c1_episodes": {}, "c2_cells": {}, "bit_repro": {"checked": 0, "exact_matches": 0, "max_abs_diff": 0.0}}

    for arm in arm_names:
        tc = time.time()
        cfg = frozen_arms[arm]
        out["c1_episodes"][arm] = {"Q8": [], "D4": []}
        out["c2_cells"][arm] = {"Q8": [], "D4": []}

        # Index d395 raw runs for exact bit-for-bit verification
        ref_map = {}
        for grp in ("Q8", "D4"):
            for r in d395_raw[grp][arm]:
                ref_map[(grp, int(r["seed"]), int(r["split_idx"]))] = r

        for grp in ("Q8", "D4"):
            tab = tables[grp]
            for s in REPLAY_SEEDS:
                splits = make_stratified_nonabelian_splits(tab, grp, s, n_8pair=2, n_12pair=2)
                for sp in splits:
                    model, _, p_ho, tr_acc, ho_acc, _ = _replay_one(tab, grp, cfg, s, sp)
                    c1 = compute_c1_diagnostics(model, tab, sp)
                    ref = ref_map[(grp, s, sp["split_idx"])]
                    diff_ho = abs(ho_acc - ref["ho_acc"])
                    diff_tr = abs(tr_acc - ref["train_acc"])
                    diff_bc = abs(c1["rev_nc"]["b_free_cos_full"] - ref["antipodality"]["b_cos_rev_nc_mean"])
                    max_d = max(diff_ho, diff_tr, diff_bc)
                    out["bit_repro"]["checked"] += 1
                    out["bit_repro"]["max_abs_diff"] = max(out["bit_repro"]["max_abs_diff"], max_d)
                    if max_d < 1e-12 and model.free_cap_hits == ref["free_cap_hits"] and model.nudge_cap_hits == ref["nudge_cap_hits"]:
                        out["bit_repro"]["exact_matches"] += 1

                    # Store C1 without large grids
                    c1_rec = {
                        "seed": s, "split_idx": sp["split_idx"], "split_type": sp["split_type"],
                        "mask_uint64": sp["mask_uint64"],
                        "ho_acc": float(ho_acc), "train_acc": float(tr_acc),
                        "clamped_o0_res": c1["clamped_o0_res"], "clamped_o0_steps": c1["clamped_o0_steps"],
                        "rev_nc": c1["rev_nc"], "all_nc": c1["all_nc"], "comm_offdiag": c1["comm_offdiag"],
                    }
                    out["c1_episodes"][arm][grp].append(c1_rec)
                    cells = _analyze_c2_cells(grp, tab, sp, c1["pred_grid_free"], c1["pred_grid_wb_o0"], c1["energy_grid_free"])
                    out["c2_cells"][arm][grp].append({
                        "seed": s, "split_idx": sp["split_idx"], "split_type": sp["split_type"],
                        "mask_uint64": sp["mask_uint64"], "cells": cells,
                    })

        # Print quick summary
        q12 = [e for e in out["c1_episodes"][arm]["Q8"] if e["split_type"] == "12-pair"]
        print(
            f"[{tag}] {arm:14s} ({time.time()-tc:4.1f}s) | Q8 12p C1: "
            f"ff={np.mean([e['rev_nc']['ff_cos_full'] for e in q12]):+.3f} "
            f"b_o0={np.mean([e['rev_nc']['b_o0_cos_full'] for e in q12]):+.3f} "
            f"wb_o0={np.mean([e['rev_nc']['wb_o0_cos_full'] for e in q12]):+.3f} "
            f"b_free={np.mean([e['rev_nc']['b_free_cos_full'] for e in q12]):+.3f} "
            f"o_free={np.mean([e['rev_nc']['o_free_cos_full'] for e in q12]):+.3f} | "
            f"repro={out['bit_repro']['exact_matches']}/{out['bit_repro']['checked']}",
            flush=True,
        )
    return out


def _child_entry(arm_names, frozen_arms, d395_raw, tmp_path):
    res = _worker_replay(arm_names, frozen_arms, d395_raw, "W2")
    with open(tmp_path, "w") as f:
        json.dump(res, f)


def run_c4_gradcheck_attribution(frozen_arms) -> dict:
    """
    C4:
      (A) 2x2 factorial attribution on exact d395 SO4_ch2__R_lin Q8 12-pair seed 326 split 2 sw600 batch:
          (beta=0.01, tol=1e-6), (beta=0.01, tol=1e-12), (beta=0.003, tol=1e-6), (beta=0.001, tol=1e-12)
      (B) Actual cap-hit training-batch gradchecks on SO4_ch2__R_lin:
          - D4 seed 326 split 0 (8-pair, nudge cap hit)
          - Q8 seed 333 split 3 (12-pair, free + nudge cap hits)
          - D4 seed 335 split 2 (12-pair, max free_res=5.58e-3 cap hit)
    """
    q8 = make_q8_table()
    d4 = make_d4_table()
    cfg = frozen_arms["SO4_ch2__R_lin"]

    # (A) Q8 seed 326 split 2 sw600
    sp_q8_326 = make_stratified_nonabelian_splits(q8, "Q8", 326, n_8pair=2, n_12pair=2)[2]
    m_326, _, _, _, _, _ = _replay_one(q8, "Q8", cfg, 326, sp_q8_326, capture_first_cap_hit=False)
    batch_600 = _sample_real_batch_no_rng_mutate(m_326, q8, sp_q8_326["train_pairs"], seed_tag=326 * 1000 + 600)

    factorial = []
    for lbl, beta, tol, dt, mom, fcap, ncap in [
        ("prod_beta0.01_tol1e-6",   0.01,  1e-6,  PROD_DT,  PROD_MOM,  PROD_FREE_STEPS, PROD_NUDGE_STEPS),
        ("attr_beta0.01_tol1e-12",  0.01,  1e-12, IDEAL_DT, IDEAL_MOM, IDEAL_MAX_STEPS, IDEAL_MAX_STEPS),
        ("attr_beta0.003_tol1e-6",  0.003, 1e-6,  PROD_DT,  PROD_MOM,  PROD_FREE_STEPS, PROD_NUDGE_STEPS),
        ("ideal_beta0.001_tol1e-12", 0.001, 1e-12, IDEAL_DT, IDEAL_MOM, IDEAL_MAX_STEPS, IDEAL_MAX_STEPS),
    ]:
        gc = run_ep_gradcheck_custom(m_326, batch_600, beta=beta, tol=tol, free_steps=fcap, nudge_steps=ncap, dt=dt, mom=mom, label=lbl, n_dirs=12, seed=600)
        factorial.append(gc)
        print(
            f"[C4-A] {lbl:26s} | W={gc['blocks']['W']['rel_err']:.5f} U={gc['blocks']['U_tan']['rel_err']:.5f} "
            f"R={gc['blocks']['R_tan']['rel_err']:.5f} | min_cos={min(v['cosine'] for v in gc['blocks'].values()):.6f} "
            f"steps={gc['free_steps']}/{gc['pos_steps']}/{gc['neg_steps']}",
            flush=True,
        )

    # (B) Actual cap-hit batches
    cap_hit_checks = []
    targets = [
        ("D4", d4, 326, 0),
        ("Q8", q8, 333, 3),
        ("D4", d4, 335, 2),
    ]
    for grp, tab, s, sp_idx in targets:
        sp = make_stratified_nonabelian_splits(tab, grp, s, n_8pair=2, n_12pair=2)[sp_idx]
        m_cap, _, _, _, _, snaps = _replay_one(tab, grp, cfg, s, sp, capture_first_cap_hit=True)
        assert len(snaps) > 0, f"Expected cap hit on {grp} s{s} sp{sp_idx}!"
        # Pick worst-residual captured cap hit
        snap = max(snaps, key=lambda x: max(x["free_res"], x["pos_res"], x["neg_res"]))
        # Restore exact pre-update model state at that sweep
        m_cap.W = snap["W"].copy(); m_cap.U = snap["U"].copy(); m_cap.R = snap["R"].copy()
        batch = (snap["g1"], snap["g2"], snap["chosen"], snap["rewards"])
        gc_prod = run_ep_gradcheck_custom(
            m_cap, batch, beta=PROD_BETA, tol=PROD_TOL, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
            dt=PROD_DT, mom=PROD_MOM, label=f"caphit_{grp}_s{s}_sp{sp_idx}_sw{snap['sweep']}_prod", n_dirs=12, seed=700 + s,
        )
        gc_ideal = run_ep_gradcheck_custom(
            m_cap, batch, beta=0.001, tol=IDEAL_TOL, free_steps=IDEAL_MAX_STEPS, nudge_steps=IDEAL_MAX_STEPS,
            dt=IDEAL_DT, mom=IDEAL_MOM, label=f"caphit_{grp}_s{s}_sp{sp_idx}_sw{snap['sweep']}_ideal", n_dirs=12, seed=700 + s,
        )
        cap_hit_checks.append({
            "group": grp, "seed": s, "split_idx": sp_idx, "split_type": sp["split_type"],
            "sweep": int(snap["sweep"]),
            "recorded_free_res": snap["free_res"], "recorded_pos_res": snap["pos_res"], "recorded_neg_res": snap["neg_res"],
            "prod_gradcheck": gc_prod, "ideal_gradcheck": gc_ideal,
        })
        print(
            f"[C4-B] {grp} s{s} sp{sp_idx} sw{snap['sweep']} | "
            f"PROD(hit={gc_prod['hit_free_cap']}/{gc_prod['hit_nudge_cap']} res={max(gc_prod['free_res'],gc_prod['pos_res'],gc_prod['neg_res']):.2e}): "
            f"min_cos={min(v['cosine'] for v in gc_prod['blocks'].values()):.5f} max_rel={max(v['rel_err'] for v in gc_prod['blocks'].values()):.4f} | "
            f"IDEAL: min_cos={min(v['cosine'] for v in gc_ideal['blocks'].values()):.6f} max_rel={max(v['rel_err'] for v in gc_ideal['blocks'].values()):.5f}",
            flush=True,
        )

    return {"so4_ch2_sw600_factorial": factorial, "so4_ch2_cap_hit_batches": cap_hit_checks}


def summarize_c2(c2_cells: dict) -> dict:
    """Compute exact per-cell category tables and wb_o0 (clamped) vs free prediction comparison."""
    out = {}
    for arm, grp_d in c2_cells.items():
        out[arm] = {}
        for grp, eps in grp_d.items():
            out[arm][grp] = {}
            for stype in ("12-pair", "8-pair"):
                sub = [e for e in eps if e["split_type"] == stype]
                all_c = [c for e in sub for c in e["cells"]]
                nc_c = [c for c in all_c if c["is_rev_nc"]]
                cc_c = [c for c in all_c if c["is_center_x_center"]]
                N = len(all_c)
                N_nc = len(nc_c)

                def _rates(cs):
                    if not cs:
                        return {}
                    n = len(cs)
                    return {
                        "n": n,
                        "free_correct": sum(1 for c in cs if c["pred_free"] == c["y_true"]),
                        "free_z_partner": sum(1 for c in cs if c["pred_free"] == c["y_z"]),
                        "free_coset_correct": sum(1 for c in cs if c["coset_pred"] == c["coset_true"]),
                        "free_pred_eq_twin_pred": sum(1 for c in cs if c["pred_free"] == c["pred_free_twin"]),
                        "free_pred_eq_left_arg": sum(1 for c in cs if c["pred_free"] == c["g"]),
                        "free_pred_eq_right_arg": sum(1 for c in cs if c["pred_free"] == c["h"]),
                        "free_pred_central": sum(1 for c in cs if c["coset_pred"] == 0),
                        "free_mean_rank_true": float(np.mean([c["rank_true"] for c in cs])),
                        "free_mean_rank_z": float(np.mean([c["rank_z"] for c in cs])),
                        "free_rank_true_gt_z_frac": float(np.mean([c["rank_true"] < c["rank_z"] for c in cs])),
                        "wb0_correct": sum(1 for c in cs if c["pred_wb0"] == c["y_true"]),
                        "wb0_z_partner": sum(1 for c in cs if c["pred_wb0"] == c["y_z"]),
                        "wb0_coset_correct": sum(1 for c in cs if c["coset_pred_wb0"] == c["coset_true"]),
                        "wb0_pred_eq_twin_pred": sum(1 for c in cs if c["pred_wb0"] == c["pred_wb0_twin"]),
                        "free_agrees_wb0": sum(1 for c in cs if c["pred_free"] == c["pred_wb0"]),
                        "free_pred_hist": [sum(1 for c in cs if c["pred_free"] == k) for k in range(8)],
                        "free_coset_hist": [sum(1 for c in cs if c["coset_pred"] == k) for k in range(4)],
                    }

                # Also compute per-cell breakdown for the 12-pair stratum (unique cells (g,h) across the 2 masks)
                cell_table = {}
                if stype == "12-pair":
                    by_gh = {}
                    for c in all_c:
                        key = f"({c['g']},{c['h']})"
                        by_gh.setdefault(key, []).append(c)
                    for key, cs in sorted(by_gh.items()):
                        c0 = cs[0]
                        cell_table[key] = {
                            "n": len(cs),
                            "is_rev_nc": c0["is_rev_nc"],
                            "is_cxc": c0["is_center_x_center"],
                            "y_true": c0["y_true"], "y_z": c0["y_z"],
                            "n_correct": sum(1 for c in cs if c["pred_free"] == c["y_true"]),
                            "n_z": sum(1 for c in cs if c["pred_free"] == c["y_z"]),
                            "n_wb0_correct": sum(1 for c in cs if c["pred_wb0"] == c["y_true"]),
                            "n_wb0_z": sum(1 for c in cs if c["pred_wb0"] == c["y_z"]),
                            "mean_rank_true": float(np.mean([c["rank_true"] for c in cs])),
                            "mean_rank_z": float(np.mean([c["rank_z"] for c in cs])),
                            "preds_free": [c["pred_free"] for c in cs],
                        }

                out[arm][grp][stype] = {
                    "all_heldout": _rates(all_c),
                    "rev_nc": _rates(nc_c),
                    "center_x_center": _rates(cc_c),
                    "per_cell_12p": cell_table if stype == "12-pair" else None,
                }
    return out


def main():
    t0 = time.time()
    L = json.load(open(D395_LOCK))
    R = json.load(open(D395_RES))
    frozen_arms = L["frozen_arms"]
    d395_raw = R["raw_runs"]

    # Warm up Numba cache once in parent
    c0 = make_shared_codebook(326)
    for arm in ("SU2_ch4__R_lin", "U1_ch4"):
        m = RankControlTransportEP(arm, c0, seed=1)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)
        m.relax_clamped_o0(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Strictly <= 2 single-threaded processes
    half_a = ["SU2_ch4__R_lin", "SO4_ch4__R_lin", "U1_ch4"]
    half_b = ["SU2_ch8__R_lin", "SO4_ch2__R_lin", "U1_ch8"]
    tmp_b = os.path.join(OUT_ROOT, "_part1_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, frozen_arms, d395_raw, tmp_b))
    p.start()
    res_a = _worker_replay(half_a, frozen_arms, d395_raw, "W1")
    p.join()
    assert p.exitcode == 0, f"Part 1 W2 failed with {p.exitcode}"
    res_b = json.load(open(tmp_b))
    os.remove(tmp_b)

    c1_episodes = {**res_a["c1_episodes"], **res_b["c1_episodes"]}
    c2_cells = {**res_a["c2_cells"], **res_b["c2_cells"]}
    bit_repro = {
        "checked": res_a["bit_repro"]["checked"] + res_b["bit_repro"]["checked"],
        "exact_matches": res_a["bit_repro"]["exact_matches"] + res_b["bit_repro"]["exact_matches"],
        "max_abs_diff": max(res_a["bit_repro"]["max_abs_diff"], res_b["bit_repro"]["max_abs_diff"]),
    }

    # Summarize C1 across arms x groups x strata
    c1_summary = {}
    for arm in ALL_ARMS:
        c1_summary[arm] = {}
        for grp in ("Q8", "D4"):
            c1_summary[arm][grp] = {}
            for stype in ("12-pair", "8-pair"):
                eps = [e for e in c1_episodes[arm][grp] if e["split_type"] == stype]
                blk = {}
                for subset in ("rev_nc", "all_nc", "comm_offdiag"):
                    blk[subset] = {}
                    for k in ("ff_cos_full", "ff_cos_ch_mean", "ff_frac_anti_lt_m05",
                              "b_o0_cos_full", "b_o0_cos_ch_mean", "b_o0_frac_anti_lt_m05",
                              "a_o0_cos_full", "wb_o0_cos_full",
                              "b_free_cos_full", "b_free_cos_ch_mean", "b_free_frac_anti_lt_m05",
                              "o_free_cos_full", "cos_b_o0_vs_b_free"):
                        vals = [e[subset][k] for e in eps if e[subset][k] is not None]
                        blk[subset][k] = float(np.mean(vals)) if vals else None
                c1_summary[arm][grp][stype] = blk

    c2_summary = summarize_c2(c2_cells)

    print("\n=== Running C4 Gradcheck Attribution & Cap-Hit Checks ===", flush=True)
    c4_results = run_c4_gradcheck_attribution(frozen_arms)

    archive = {
        "schema_version": "d395_c1_c2_c4_mechanism_audit_v1",
        "replay_seeds": REPLAY_SEEDS,
        "arms": ALL_ARMS,
        "elapsed_sec": float(time.time() - t0),
        "bit_for_bit_repro_vs_d395": bit_repro,
        "c1_summary": c1_summary,
        "c1_episodes": c1_episodes,
        "c2_summary": c2_summary,
        "c4_gradcheck_attribution": c4_results,
    }
    out_path = os.path.join(OUT_ROOT, "part1_d395_audit.json")
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['elapsed_sec']:.1f}s | Bit-repro: {bit_repro} ===", flush=True)


if __name__ == "__main__":
    main()

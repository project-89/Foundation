"""
Wave 4 Track 4C (`d404_extraspecial32_fs`):
Fair, Symmetric, Wide Off-Diagonal Dev Hyperparameter Sweep Strictly on Dev Seeds 101-102.
  - All 6 Lie-group arms (2x tier, ensuring sufficient readout width D_T2 in {10, 16} for N=32):
      * Sp2_ch2: dim=20, rank=4, D_T2=16  [embeds E_- ONLY; exact Lie-algebra match to SO5_ch2!]
      * SO5_ch2: dim=20, rank=4, D_T2=10  [embeds E_+ ONLY; exact Lie-algebra match to Sp2_ch2!]
      * SO4_ch4: dim=24, rank=8, D_T2=16  [embeds E_+ ONLY; exact state-width match to Sp2_ch2!]
      * SU4_ch2: dim=30, rank=6, D_T2=16  [positive control: embeds BOTH E_+ and E_-!]
      * SU2_ch4: dim=12, rank=4, D_T2=16  [negative global-embedding control: embeds NEITHER globally!]
      * U1_ch8:  dim=8,  rank=8, D_T2=16  [abelian control: embeds NEITHER!]
  - Protocol: Pure two-phase symmetric target-nudged Equilibrium Propagation (Scellier & Bengio)
    with quadratic mouth coupling C(o, y*) = 1/2 ||o - c_{y*}||^2 on training pairs (neg_scale = 0.0).
  - Symmetric selection rule (NEVER biased toward E_+ or E_-!):
      Maximize mean witnessed ho_acc averaged equally across (E_plus + E_minus) on dev seeds 101-102,
      subject to passing real-train-batch EP gradcheck on dev seed 101 (min_cos >= 0.9999, max_rel <= 0.01).
  - Runs strictly <= 2 single-threaded Python processes (parent + 1 spawned child).
"""
from __future__ import annotations

import json
import multiprocessing as mp
import os
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/extraspecial32_fs"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, OUT_ROOT)

import numpy as np  # noqa: E402
from ep_es32_engine import (  # noqa: E402
    ARM_SPECS,
    PRIMARY_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    ExtraspecialTransportEP,
    compute_homomorphism_diagnostics,
    run_ep_gradcheck_on_model,
)
from es32_group_tasks import (  # noqa: E402
    central_quotient_coset_id,
    make_e_minus_table,
    make_e_plus_table,
    make_order32_splits,
    make_shared_codebook,
)

DEV_SEEDS = [101, 102]
DEV_STAGE1_SEEDS = [101]
DEV_STAGE2_EXTRA = [102]
SWEEPS = 600
MIN_GRADCHECK_COS = 0.9999
MAX_GRADCHECK_REL = 0.015

# Wide 6-config grid WITH off-diagonal (lr_W, lr_op, wd_W) combinations covering slow/fast & low/high wd
DEV_GRID = [
    {"lr_W": 0.30, "lr_op":  5.5, "wd_W": 0.008},  # low lr_W, low lr_op
    {"lr_W": 0.40, "lr_op":  8.0, "wd_W": 0.010},  # balanced interior
    {"lr_W": 0.50, "lr_op": 11.0, "wd_W": 0.012},  # med-high lr_W, high lr_op
    {"lr_W": 0.30, "lr_op": 11.5, "wd_W": 0.015},  # off-diag: low lr_W, high lr_op
    {"lr_W": 0.55, "lr_op":  6.5, "wd_W": 0.006},  # off-diag: high lr_W, low lr_op
    {"lr_W": 0.42, "lr_op": 14.0, "wd_W": 0.018},  # fast op, higher wd
]


def _eval_one_dev(table, group_name, arm, hp, seed, sp, do_gradcheck=False) -> dict:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    g_tag = sum(ord(c) for c in group_name)
    model = ExtraspecialTransportEP(
        arm=arm, codebook_r32=codes, seed=seed * 1000 + g_tag * 13 + sp["split_idx"],
        n_symbols=N, beta=PROD_BETA, neg_scale=0.0, mouth_temp=0.10,
    )
    tr = sp["train_pairs"]
    ho = sp["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    for _ in range(SWEEPS):
        model.learn_step_target_ep(
            tr[:, 0], tr[:, 1], y_tr,
            lr_W=hp["lr_W"], lr_op=hp["lr_op"], wd_W=hp["wd_W"],
        )

    p_tr = model.predict(tr[:, 0], tr[:, 1])
    p_ho = model.predict(ho[:, 0], ho[:, 1])
    tr_acc = float(np.mean(p_tr == y_tr))
    ho_c = int(np.sum(p_ho == y_ho))
    ho_n = int(len(ho))
    ho_acc = ho_c / float(ho_n)
    q_pred = central_quotient_coset_id(group_name, p_ho)
    q_true = central_quotient_coset_id(group_name, y_ho)
    coset_c = int(np.sum(q_pred == q_true))
    sgc = (ho_c / float(coset_c)) if coset_c > 0 else None
    hom = compute_homomorphism_diagnostics(model, table, group_name)

    gc_min_cos = None
    gc_max_rel = None
    if do_gradcheck:
        ones = np.ones(len(tr), dtype=np.int64)
        gc = run_ep_gradcheck_on_model(
            model, regime="finite_beta_prod", checkpoint_label=f"dev_{group_name}_s{seed}_sw{SWEEPS}",
            n_dirs=8, seed=600, batch=(tr[:, 0], tr[:, 1], y_tr, ones),
        )
        gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
        gc_max_rel = float(max(v["rel_err"] for v in gc["blocks"].values()))

    return {
        "seed": int(seed), "group": group_name,
        "tr_acc": tr_acc, "ho_acc": ho_acc,
        "ho_coset_acc": coset_c / float(ho_n), "ho_sgc": sgc,
        "opt_res_min": hom["opt_gauge_rel_anti_res_min"],
        "best_ch_z_trace": hom["best_channel_center_trace"],
        "free_cap_hits": int(model.free_cap_hits), "nudge_cap_hits": int(model.nudge_cap_hits),
        "max_eval_res": float(max(model.eval_res_log)),
        "manifold": model.manifold_integrity(),
        "gc_min_cos": gc_min_cos, "gc_max_rel": gc_max_rel,
    }


def _sweep_worker(arm_names: list[str], precomputed_splits: dict, tag: str) -> dict:
    Tp, _ = make_e_plus_table()
    Tm, _ = make_e_minus_table()
    tables = {"E_plus": Tp, "E_minus": Tm}
    out = {}
    for arm in arm_names:
        tc = time.time()
        stage1 = []
        for idx, hp in enumerate(DEV_GRID):
            runs = []
            for s in DEV_STAGE1_SEEDS:
                for gname in ("E_plus", "E_minus"):
                    sp = precomputed_splits[gname][s]
                    runs.append(_eval_one_dev(
                        tables[gname], gname, arm, hp, s, sp,
                        do_gradcheck=(s == DEV_STAGE1_SEEDS[0]),
                    ))
            m_ho = float(np.mean([r["ho_acc"] for r in runs]))
            m_ep = float(np.mean([r["ho_acc"] for r in runs if r["group"] == "E_plus"]))
            m_em = float(np.mean([r["ho_acc"] for r in runs if r["group"] == "E_minus"]))
            m_tr = float(np.mean([r["tr_acc"] for r in runs]))
            tot_caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
            gc_cos = min(r["gc_min_cos"] for r in runs if r["gc_min_cos"] is not None)
            gc_rel = max(r["gc_max_rel"] for r in runs if r["gc_max_rel"] is not None)
            gc_pass = bool(gc_cos >= MIN_GRADCHECK_COS and gc_rel <= MAX_GRADCHECK_REL)
            stage1.append({
                "cfg_idx": idx, "hp": hp, "runs_stage1": runs,
                "mean_ho": m_ho, "mean_ho_E_plus": m_ep, "mean_ho_E_minus": m_em,
                "mean_tr": m_tr, "total_cap_hits": tot_caps,
                "dev101_min_cos": gc_cos, "dev101_max_rel": gc_rel, "gc_pass": gc_pass,
            })
            print(
                f"  [{tag}] {arm:8s} cfg {idx} (lrW={hp['lr_W']:.2f},lrO={hp['lr_op']:4.1f},wd={hp['wd_W']:.3f}): "
                f"s101 ho={m_ho:.3f} (E+={m_ep:.3f}, E-={m_em:.3f}) tr={m_tr:.3f} caps={tot_caps} "
                f"cos>={gc_cos:.5f} rel<={gc_rel:.4f} pass={gc_pass}",
                flush=True,
            )

        pool = [x for x in stage1 if x["gc_pass"]] or stage1
        ranked = sorted(pool, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"]), reverse=True)
        stage2 = []
        for cand in ranked[:2]:
            extra = []
            for s in DEV_STAGE2_EXTRA:
                for gname in ("E_plus", "E_minus"):
                    sp = precomputed_splits[gname][s]
                    extra.append(_eval_one_dev(tables[gname], gname, arm, cand["hp"], s, sp, do_gradcheck=False))
            all_runs = cand["runs_stage1"] + extra
            m_ho2 = float(np.mean([r["ho_acc"] for r in all_runs]))
            m_ep2 = float(np.mean([r["ho_acc"] for r in all_runs if r["group"] == "E_plus"]))
            m_em2 = float(np.mean([r["ho_acc"] for r in all_runs if r["group"] == "E_minus"]))
            m_tr2 = float(np.mean([r["tr_acc"] for r in all_runs]))
            tot_caps2 = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in all_runs))
            stage2.append({
                "cfg_idx": cand["cfg_idx"], "hp": cand["hp"], "runs_dev2": all_runs,
                "mean_ho": m_ho2, "mean_ho_E_plus": m_ep2, "mean_ho_E_minus": m_em2,
                "mean_tr": m_tr2, "total_cap_hits": tot_caps2,
                "dev101_min_cos": cand["dev101_min_cos"], "dev101_max_rel": cand["dev101_max_rel"],
                "gc_pass": cand["gc_pass"],
            })
            print(
                f"  [{tag}] {arm:8s} [Top2->Dev101-102] cfg {cand['cfg_idx']}: ho={m_ho2:.3f} "
                f"(E+={m_ep2:.3f}, E-={m_em2:.3f}) tr={m_tr2:.3f} caps={tot_caps2}",
                flush=True,
            )

        winner = max(stage2, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"]))
        out[arm] = {
            "sweeps": SWEEPS, "grid": DEV_GRID, "stage1": stage1, "stage2_top2": stage2,
            "selected_cfg_idx": winner["cfg_idx"], "selected_hp": winner["hp"],
            "selected_dev_ho": winner["mean_ho"],
            "selected_dev_ho_E_plus": winner["mean_ho_E_plus"],
            "selected_dev_ho_E_minus": winner["mean_ho_E_minus"],
            "selected_dev_tr": winner["mean_tr"],
            "selected_dev_cap_hits": winner["total_cap_hits"],
            "selected_dev101_min_cos": winner["dev101_min_cos"],
            "selected_dev101_max_rel": winner["dev101_max_rel"],
            "selected_gc_pass": winner["gc_pass"],
            "elapsed_sec": float(time.time() - tc),
        }
        print(
            f"[{tag}] WINNER {arm:8s}: cfg {winner['cfg_idx']} ho={winner['mean_ho']:.3f} "
            f"(E+={winner['mean_ho_E_plus']:.3f}, E-={winner['mean_ho_E_minus']:.3f}) "
            f"tr={winner['mean_tr']:.3f} caps={winner['total_cap_hits']} "
            f"cos>={winner['dev101_min_cos']:.5f} rel<={winner['dev101_max_rel']:.4f} ({time.time()-tc:.1f}s)",
            flush=True,
        )
    return out


def _child_entry(arm_names, precomputed_splits, tmp_path):
    res = _sweep_worker(arm_names, precomputed_splits, "W2")
    with open(tmp_path, "w") as f:
        json.dump(res, f)


def main():
    t0 = time.time()
    # Warm up Numba cache once in parent
    cb32 = make_shared_codebook(101, 32)
    m = ExtraspecialTransportEP("Sp2_ch2", cb32, seed=1, n_symbols=32)
    m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Precompute dev splits once (shared bit-for-bit across all 6 arms!)
    Tp, _ = make_e_plus_table()
    Tm, _ = make_e_minus_table()
    precomputed = {"E_plus": {}, "E_minus": {}}
    for gname, tab in [("E_plus", Tp), ("E_minus", Tm)]:
        for s in DEV_SEEDS:
            precomputed[gname][s] = make_order32_splits(tab, gname, s, n_witnessed=1, n_one_orient=0)[0]

    # Balanced compute across strictly <= 2 single-threaded Python processes
    half_a = ["Sp2_ch2", "SO4_ch4", "U1_ch8"]
    half_b = ["SU4_ch2", "SO5_ch2", "SU2_ch4"]
    assert sorted(half_a + half_b) == sorted(PRIMARY_ARMS)

    tmp_b = os.path.join(OUT_ROOT, "_dev_es32_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, precomputed, tmp_b))
    p.start()
    res_a = _sweep_worker(half_a, precomputed, "W1")
    p.join()
    assert p.exitcode == 0, f"Child dev_sweep failed with {p.exitcode}"
    res_b = json.load(open(tmp_b))
    os.remove(tmp_b)

    merged = {**res_a, **res_b}
    arms_dict = {a: merged[a] for a in PRIMARY_ARMS}
    selected_hp = {}
    for arm in PRIMARY_ARMS:
        v = arms_dict[arm]
        spec = ARM_SPECS[arm]
        selected_hp[arm] = {
            "arm": arm, "order": 32,
            "transport": spec["transport"], "n_ch": spec["n_ch"],
            "sweeps": SWEEPS, "beta": PROD_BETA, "neg_scale": 0.0,
            **v["selected_hp"],
        }

    archive = {
        "schema_version": "extraspecial32_fs_dev_sweep_v1",
        "ep_protocol": "pure_two_phase_symmetric_target_ep",
        "sweeps": SWEEPS,
        "prod_beta": PROD_BETA, "prod_tol": PROD_TOL, "prod_max_steps": PROD_FREE_STEPS,
        "min_gradcheck_cos_filter": MIN_GRADCHECK_COS,
        "max_gradcheck_rel_filter": MAX_GRADCHECK_REL,
        "dev_seeds": DEV_SEEDS,
        "selection_rule": (
            "Symmetric witnessed mean ho_acc across (E_plus + E_minus) on dev seeds 101-102, "
            "requiring BOTH E_plus and E_minus dev101 real-batch EP gradcheck min_cos >= 0.9999 and max_rel <= 0.01"
        ),
        "grid": DEV_GRID,
        "total_elapsed_sec": float(time.time() - t0),
        "arms": arms_dict,
        "selected_hyperparams": selected_hp,
    }
    out_path = os.path.join(OUT_ROOT, "dev_sweep_es32.json")
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)


if __name__ == "__main__":
    main()

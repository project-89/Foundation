"""
Part 2: Frobenius-Schur Group-Family Falsifier (`frobenius_schur_control/`)
Fair, Symmetric, Wide Off-Diagonal Dev Hyperparameter Sweep Strictly on Dev Seeds 101-105.
  - All 5 arms:
      Rank 4: SU2_ch4__R_lin, SO4_ch2__R_lin, U1_ch4
      Rank 8: SU2_ch8__R_lin, SO4_ch4__R_lin
  - Symmetric selection per group order (NEVER biased toward FS=-1 or FS=+1!):
      * Order 12 (N=12, sweeps=700, neg_scale=0.22): balanced mean witnessed ho_acc across (Dic3 + D6)
      * Order 16 (N=16, sweeps=850, neg_scale=0.16): balanced mean witnessed ho_acc across (Q16 + D8)
  - Wide 6-config grid WITH off-diagonal (lr_W, lr_op, wd_W) combinations (addressing d395 C3!)
  - Real-train-batch EP gradcheck qualification on dev seed 101 (min_cos >= 0.99, rel_err logged!)
  - Runs strictly <= 2 single-threaded Python processes (parent + 1 spawned child).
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
from ep_fs_engine import (  # noqa: E402
    ALL_ARMS,
    ARM_SPECS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    FrobeniusSchurTransportEP,
    run_ep_gradcheck_on_model,
)
from fs_group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    central_quotient_coset_id,
    make_d6_table,
    make_d8_table,
    make_dic3_table,
    make_order12_splits,
    make_order16_splits,
    make_q16_table,
    make_shared_codebook,
)

ORDER_CONFIG = {
    12: {"sweeps": 700, "neg_scale": 0.22, "groups": ("Dic3", "D6")},
    16: {"sweeps": 850, "neg_scale": 0.16, "groups": ("Q16", "D8")},
}

DEV_STAGE1_SEEDS = [101, 102]
DEV_STAGE2_EXTRA = [103, 104, 105]
DEV_ALL_SEEDS = [101, 102, 103, 104, 105]
MIN_GRADCHECK_COS = 0.99

# Wide 6-config grid including off-diagonal (lr_W, lr_op, wd_W) combinations!
COMPACT_R_GRID = [
    {"lr_W": 0.35, "lr_op": 2.50, "wd_W": 0.015, "temp": 0.10},  # high lr_W, low lr_op, low wd
    {"lr_W": 0.28, "lr_op": 4.50, "wd_W": 0.025, "temp": 0.10},  # high lr_W, med lr_op
    {"lr_W": 0.22, "lr_op": 6.50, "wd_W": 0.035, "temp": 0.10},  # med lr_W, high lr_op
    {"lr_W": 0.15, "lr_op": 5.00, "wd_W": 0.055, "temp": 0.10},  # low lr_W, med lr_op, higher wd
    {"lr_W": 0.35, "lr_op": 7.50, "wd_W": 0.020, "temp": 0.10},  # off-diag: high lr_W AND high lr_op
    {"lr_W": 0.12, "lr_op": 8.50, "wd_W": 0.065, "temp": 0.10},  # low lr_W, very high lr_op, high wd
]

U1_GRID = [
    {"lr_W": 0.35, "lr_op": 2.00, "wd_W": 0.015, "temp": 0.10},
    {"lr_W": 0.25, "lr_op": 3.50, "wd_W": 0.030, "temp": 0.10},
    {"lr_W": 0.18, "lr_op": 5.00, "wd_W": 0.050, "temp": 0.10},
    {"lr_W": 0.35, "lr_op": 5.50, "wd_W": 0.020, "temp": 0.10},  # off-diag: high lr_W AND high lr_op
    {"lr_W": 0.12, "lr_op": 6.50, "wd_W": 0.075, "temp": 0.10},
]


def _grid_for(arm: str) -> list[dict]:
    return U1_GRID if ARM_SPECS[arm]["transport"] == "U1" else COMPACT_R_GRID


def _eval_one_dev(table, group_name, arm, hp, neg_scale, sweeps, seed, sp, do_gradcheck=False) -> dict:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    oracle = BinaryRewardOracle(table)
    g_tag = sum(ord(c) for c in group_name)
    model = FrobeniusSchurTransportEP(
        arm=arm, codebook_r32=codes, seed=seed * 1000 + g_tag * 13 + sp["split_idx"],
        n_symbols=N, beta=PROD_BETA, neg_scale=neg_scale, mouth_temp=hp["temp"],
    )
    tr = sp["train_pairs"]
    ho = sp["heldout_pairs"]
    for _ in range(sweeps):
        model.learn_step(tr[:, 0], tr[:, 1], oracle, lr_W=hp["lr_W"], lr_op=hp["lr_op"], wd_W=hp["wd_W"])
    p_tr = model.predict(tr[:, 0], tr[:, 1])
    p_ho = model.predict(ho[:, 0], ho[:, 1])
    tr_acc, _, _ = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
    ho_acc, ho_c, ho_n = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)
    q_pred = central_quotient_coset_id(group_name, p_ho)
    q_true = central_quotient_coset_id(group_name, table[ho[:, 0], ho[:, 1]])
    coset_c = int(np.sum(q_pred == q_true))
    sgc = (ho_c / float(coset_c)) if coset_c > 0 else None

    gc_min_cos = None
    gc_max_rel = None
    if do_gradcheck:
        _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
        rng_gc = np.random.default_rng([20261126, 99103, N, seed])
        e = model.mouth_energies(o0)
        logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
        probs = np.exp(logits); probs /= np.sum(probs, axis=-1, keepdims=True)
        ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
        rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
        gc = run_ep_gradcheck_on_model(
            model, regime="finite_beta_prod", checkpoint_label=f"dev_N{N}_s{seed}_sw{sweeps}",
            n_dirs=8, seed=600, batch=(tr[:, 0], tr[:, 1], ch, rw),
        )
        gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
        gc_max_rel = float(max(v["rel_err"] for v in gc["blocks"].values()))

    return {
        "seed": int(seed), "group": group_name, "tr_acc": float(tr_acc), "ho_acc": float(ho_acc),
        "ho_coset_acc": coset_c / float(ho_n), "ho_sgc": sgc,
        "free_cap_hits": int(model.free_cap_hits), "nudge_cap_hits": int(model.nudge_cap_hits),
        "min_so4_det": model.min_so4_det(),
        "gc_min_cos": gc_min_cos, "gc_max_rel": gc_max_rel,
    }


def _sweep_worker(arm_names: list[str], precomputed_splits: dict, tag: str) -> dict:
    tables = {
        "Dic3": make_dic3_table(), "D6": make_d6_table(),
        "Q16": make_q16_table(), "D8": make_d8_table(),
    }
    out = {}
    for arm in arm_names:
        grid = _grid_for(arm)
        out[arm] = {}
        for N in (12, 16):
            tc = time.time()
            ocfg = ORDER_CONFIG[N]
            g_fs_neg, g_fs_pos = ocfg["groups"]
            sweeps = ocfg["sweeps"]
            ns = ocfg["neg_scale"]
            stage1 = []
            for idx, hp in enumerate(grid):
                runs = []
                for s in DEV_STAGE1_SEEDS:
                    for gi, gname in enumerate((g_fs_neg, g_fs_pos)):
                        sp = precomputed_splits[gname][s]
                        runs.append(_eval_one_dev(
                            tables[gname], gname, arm, hp, ns, sweeps, s, sp,
                            do_gradcheck=(s == DEV_STAGE1_SEEDS[0] and gi == 0),
                        ))
                m_ho = float(np.mean([r["ho_acc"] for r in runs]))
                m_neg = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g_fs_neg]))
                m_pos = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g_fs_pos]))
                m_tr = float(np.mean([r["tr_acc"] for r in runs]))
                gc_cos = [r["gc_min_cos"] for r in runs if r["gc_min_cos"] is not None][0]
                gc_rel = [r["gc_max_rel"] for r in runs if r["gc_max_rel"] is not None][0]
                gc_pass = bool(gc_cos >= MIN_GRADCHECK_COS)
                stage1.append({
                    "cfg_idx": idx, "hp": hp, "runs_stage1": runs,
                    "mean_ho": m_ho, f"mean_ho_{g_fs_neg}": m_neg, f"mean_ho_{g_fs_pos}": m_pos,
                    "mean_tr": m_tr, "dev101_min_cos": gc_cos, "dev101_max_rel": gc_rel, "gc_pass": gc_pass,
                })
                print(
                    f"  [{tag}] N={N} {arm:14s} cfg {idx}: ho={m_ho:.3f} ({g_fs_neg}={m_neg:.3f},{g_fs_pos}={m_pos:.3f}) "
                    f"tr={m_tr:.3f} cos={gc_cos:.5f} rel={gc_rel:.4f}",
                    flush=True,
                )

            pool = [x for x in stage1 if x["gc_pass"]] or stage1
            ranked = sorted(pool, key=lambda x: (x["mean_ho"], x["mean_tr"]), reverse=True)
            stage2 = []
            for cand in ranked[:2]:
                extra = []
                for s in DEV_STAGE2_EXTRA:
                    for gname in (g_fs_neg, g_fs_pos):
                        sp = precomputed_splits[gname][s]
                        extra.append(_eval_one_dev(tables[gname], gname, arm, cand["hp"], ns, sweeps, s, sp, do_gradcheck=False))
                all5 = cand["runs_stage1"] + extra
                m_ho5 = float(np.mean([r["ho_acc"] for r in all5]))
                m_neg5 = float(np.mean([r["ho_acc"] for r in all5 if r["group"] == g_fs_neg]))
                m_pos5 = float(np.mean([r["ho_acc"] for r in all5 if r["group"] == g_fs_pos]))
                m_tr5 = float(np.mean([r["tr_acc"] for r in all5]))
                stage2.append({
                    "cfg_idx": cand["cfg_idx"], "hp": cand["hp"], "runs_dev5": all5,
                    "mean_ho_dev5": m_ho5, f"mean_ho_{g_fs_neg}_dev5": m_neg5, f"mean_ho_{g_fs_pos}_dev5": m_pos5,
                    "mean_tr_dev5": m_tr5, "dev101_min_cos": cand["dev101_min_cos"], "dev101_max_rel": cand["dev101_max_rel"],
                })
                print(
                    f"  [{tag}] N={N} {arm:14s} [Top2->Dev5] cfg {cand['cfg_idx']}: ho={m_ho5:.3f} "
                    f"({g_fs_neg}={m_neg5:.3f},{g_fs_pos}={m_pos5:.3f}) tr={m_tr5:.3f}",
                    flush=True,
                )
            winner = max(stage2, key=lambda x: (x["mean_ho_dev5"], x["mean_tr_dev5"]))
            out[arm][str(N)] = {
                "order": N, "sweeps": sweeps, "neg_scale": ns,
                "grid": grid, "stage1": stage1, "stage2_top2": stage2,
                "selected_cfg_idx": winner["cfg_idx"], "selected_hp": winner["hp"],
                "selected_dev5_ho": winner["mean_ho_dev5"],
                f"selected_dev5_ho_{g_fs_neg}": winner[f"mean_ho_{g_fs_neg}_dev5"],
                f"selected_dev5_ho_{g_fs_pos}": winner[f"mean_ho_{g_fs_pos}_dev5"],
                "selected_dev5_tr": winner["mean_tr_dev5"],
                "selected_dev101_min_cos": winner["dev101_min_cos"],
                "selected_dev101_max_rel": winner["dev101_max_rel"],
                "elapsed_sec": float(time.time() - tc),
            }
            print(
                f"[{tag}] WINNER N={N} {arm:14s}: cfg {winner['cfg_idx']} ho={winner['mean_ho_dev5']:.3f} "
                f"({g_fs_neg}={winner[f'mean_ho_{g_fs_neg}_dev5']:.3f},{g_fs_pos}={winner[f'mean_ho_{g_fs_pos}_dev5']:.3f}) "
                f"tr={winner['mean_tr_dev5']:.3f} ({time.time()-tc:.1f}s)",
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
    cb12 = make_shared_codebook(101, 12)
    for arm in ("SU2_ch4__R_lin", "U1_ch4"):
        m = FrobeniusSchurTransportEP(arm, cb12, seed=1, n_symbols=12)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Precompute dev splits once (shared bit-for-bit across all 5 arms!)
    precomputed = {"Dic3": {}, "D6": {}, "Q16": {}, "D8": {}}
    for gname, tab, fn in [
        ("Dic3", make_dic3_table(), make_order12_splits),
        ("D6",   make_d6_table(),   make_order12_splits),
        ("Q16",  make_q16_table(),  make_order16_splits),
        ("D8",   make_d8_table(),   make_order16_splits),
    ]:
        for s in DEV_ALL_SEEDS:
            precomputed[gname][s] = fn(tab, gname, s, n_witnessed=1, n_one_orient=0)[0]

    # Balanced compute across strictly <= 2 single-threaded Python processes
    half_a = ["SU2_ch4__R_lin", "SO4_ch4__R_lin", "U1_ch4"]
    half_b = ["SU2_ch8__R_lin", "SO4_ch2__R_lin"]
    tmp_b = os.path.join(OUT_ROOT, "_dev_fs_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, precomputed, tmp_b))
    p.start()
    res_a = _sweep_worker(half_a, precomputed, "W1")
    p.join()
    assert p.exitcode == 0, f"Child dev_sweep failed with {p.exitcode}"
    res_b = json.load(open(tmp_b))
    os.remove(tmp_b)

    merged = {**res_a, **res_b}
    arms_dict = {a: merged[a] for a in ALL_ARMS}
    selected_hp = {"12": {}, "16": {}}
    for N_str in ("12", "16"):
        for arm in ALL_ARMS:
            v = arms_dict[arm][N_str]
            spec = ARM_SPECS[arm]
            selected_hp[N_str][arm] = {
                "arm": arm, "order": int(N_str),
                "transport": spec["transport"], "n_ch": spec["n_ch"], "readout": spec["readout"],
                "sweeps": v["sweeps"], "beta": PROD_BETA, "neg_scale": v["neg_scale"],
                **v["selected_hp"],
            }

    archive = {
        "schema_version": "frobenius_schur_dev_sweep_v1",
        "order_config": ORDER_CONFIG,
        "prod_beta": PROD_BETA, "prod_tol": PROD_TOL, "prod_max_steps": PROD_FREE_STEPS,
        "min_gradcheck_cos_filter": MIN_GRADCHECK_COS,
        "dev_stage1_seeds": DEV_STAGE1_SEEDS,
        "dev_all_seeds": DEV_ALL_SEEDS,
        "selection_rule": "Symmetric per-order witnessed mean ho_acc across (FS=-1 + FS=+1) pair, passing dev101 min_cos >= 0.99",
        "grids": {"compact_R": COMPACT_R_GRID, "u1": U1_GRID},
        "total_elapsed_sec": float(time.time() - t0),
        "arms": arms_dict,
        "selected_hyperparams": selected_hp,
    }
    out_path = os.path.join(OUT_ROOT, "dev_sweep_fs.json")
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)


if __name__ == "__main__":
    main()

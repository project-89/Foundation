"""
Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)
Fair, Gram-Normalized Dev Hyperparameter Sweep Strictly on Dev Seeds 101-105.
  - All 6 rank-matched arms:
      Rank 4: SU2_ch4__R_lin, SO4_ch2__R_lin, U1_ch4
      Rank 8: SU2_ch8__R_lin, SO4_ch4__R_lin, U1_ch8
  - Balanced stratified dev splits on Q8 ONLY for selection (1x 8-pair + 1x 12-pair per dev seed)
  - Wide ambient-metric Gram-normalized grids (extending well beyond d392 corner values!)
  - Real-48-pair-batch trained EP gradcheck qualification on dev seed 101 (min_cos >= 0.99, rel_err logged!)
  - D4 dev sensitivity check archived separately on dev seeds 101-102 for ALL 6 arms (without contaminating Q8 selection)

Runs strictly <= 2 single-threaded Python processes (parent + 1 spawned child).
"""
from __future__ import annotations

import json
import multiprocessing as mp
import os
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

import numpy as np  # noqa: E402
from ep_rank_control import (  # noqa: E402
    ALL_ARMS,
    ARM_SPECS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    RankControlTransportEP,
    run_ep_gradcheck_on_model,
)
from group_tasks import (  # noqa: E402
    BinaryRewardOracle,
    make_d4_table,
    make_q8_table,
    make_shared_codebook,
    make_stratified_nonabelian_splits,
    quotient_coset_id,
)

SWEEPS = 600
DEV_STAGE1_SEEDS = [101, 102, 103]
DEV_STAGE2_EXTRA = [104, 105]
DEV_ALL_SEEDS = [101, 102, 103, 104, 105]
MIN_GRADCHECK_COS = 0.99

# Well-centered ambient-metric Gram-normalized grids extending past d392's corner (lr_op 1.2..6.4, lr_W 0.06..0.18, wd_W 0.04..0.12)
COMPACT_R_GRID = [
    {"lr_W": 0.18, "lr_op": 1.20, "wd_W": 0.040, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.15, "lr_op": 2.20, "wd_W": 0.055, "temp": 0.12, "neg_scale": 0.35},
    {"lr_W": 0.12, "lr_op": 3.20, "wd_W": 0.075, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.10, "lr_op": 4.40, "wd_W": 0.090, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.08, "lr_op": 5.40, "wd_W": 0.100, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.06, "lr_op": 6.40, "wd_W": 0.120, "temp": 0.10, "neg_scale": 0.35},
]

U1_GRID = [
    {"lr_W": 0.18, "lr_op": 0.80, "wd_W": 0.040, "temp": 0.12, "neg_scale": 0.35},
    {"lr_W": 0.14, "lr_op": 1.20, "wd_W": 0.060, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.11, "lr_op": 1.60, "wd_W": 0.085, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.09, "lr_op": 2.10, "wd_W": 0.110, "temp": 0.10, "neg_scale": 0.35},
    {"lr_W": 0.07, "lr_op": 2.60, "wd_W": 0.135, "temp": 0.10, "neg_scale": 0.35},
]


def _grid_for(arm: str) -> list[dict]:
    if ARM_SPECS[arm]["transport"] == "U1":
        return U1_GRID
    return COMPACT_R_GRID


def eval_dev_seed(
    table: np.ndarray,
    group_name: str,
    arm: str,
    hp: dict,
    seed: int,
    check_grad_on_12p: bool = False,
) -> list[dict]:
    """Evaluate 1x 8-pair + 1x 12-pair stratified balanced splits for one dev seed."""
    splits = make_stratified_nonabelian_splits(table, group_name, seed=seed, n_8pair=1, n_12pair=1)
    codes = make_shared_codebook(seed)
    results = []
    for sp in splits:
        oracle = BinaryRewardOracle(table)
        s_idx = sp["split_idx"]
        model = RankControlTransportEP(
            arm=arm,
            codebook_r32=codes,
            seed=seed * 100 + s_idx,
            beta=PROD_BETA,
            neg_scale=hp["neg_scale"],
            mouth_temp=hp["temp"],
        )
        tr = sp["train_pairs"]
        ho = sp["heldout_pairs"]
        rev = sp["heldout_is_rev_noncomm"]
        for _ in range(SWEEPS):
            model.learn_step(
                tr[:, 0], tr[:, 1], oracle,
                lr_W=hp["lr_W"], lr_op=hp["lr_op"], wd_W=hp["wd_W"],
            )
        p_tr = model.predict(tr[:, 0], tr[:, 1])
        p_ho = model.predict(ho[:, 0], ho[:, 1])
        tr_acc, _, _ = oracle.evaluate_accuracy(tr[:, 0], tr[:, 1], p_tr)
        ho_acc, ho_c, ho_n = oracle.evaluate_accuracy(ho[:, 0], ho[:, 1], p_ho)
        true_ho = table[ho[:, 0], ho[:, 1]]
        q_pred = quotient_coset_id(group_name, p_ho)
        q_true = quotient_coset_id(group_name, true_ho)
        coset_c = int(np.sum(q_pred == q_true))
        sgc = (ho_c / float(coset_c)) if coset_c > 0 else float("nan")

        ho_rev = ho[rev]
        p_ho_rev = p_ho[rev]
        p_twin = model.predict(ho_rev[:, 1], ho_rev[:, 0])
        t_ho = table[ho_rev[:, 0], ho_rev[:, 1]]
        t_tw = table[ho_rev[:, 1], ho_rev[:, 0]]
        both_acc = float(np.mean((p_ho_rev == t_ho) & (p_twin == t_tw)))
        comm_rate = float(np.mean(p_ho_rev == p_twin))

        gc_min_cos = None
        gc_max_rel_err = None
        if check_grad_on_12p and sp["split_type"] == "12-pair":
            _, _, o0, _, _ = model.relax(tr[:, 0], tr[:, 1], beta=0.0, max_steps=PROD_FREE_STEPS, tol=PROD_TOL)
            rng_gc = np.random.default_rng([20261125, 99102, seed])
            e = model.mouth_energies(o0)
            logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(model.mouth_temp, 1e-6)
            probs = np.exp(logits); probs /= np.sum(probs, axis=-1, keepdims=True)
            ch = np.argmax(rng_gc.random(len(o0))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)
            rw = (ch == table[tr[:, 0], tr[:, 1]]).astype(np.int64)
            gc = run_ep_gradcheck_on_model(
                model, regime="finite_beta_prod", checkpoint_label=f"dev_s{seed}_12p_sw600",
                n_dirs=10, seed=600, batch=(tr[:, 0], tr[:, 1], ch, rw),
            )
            gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
            gc_max_rel_err = float(max(v["rel_err"] for v in gc["blocks"].values()))

        results.append({
            "seed": int(seed),
            "split_idx": int(s_idx),
            "split_type": sp["split_type"],
            "rev_nc_total": int(sp["n_rev_noncomm"]),
            "tr_acc": float(tr_acc),
            "ho_acc": float(ho_acc),
            "ho_correct": int(ho_c),
            "ho_total": int(ho_n),
            "ho_coset_correct": int(coset_c),
            "ho_sign_given_coset": float(sgc) if not np.isnan(sgc) else None,
            "rev_nc_both": both_acc,
            "rev_nc_comm_rate": comm_rate,
            "med_free_res": float(np.median(model.free_res_log)),
            "p95_free_res": float(np.percentile(model.free_res_log, 95)),
            "med_nudge_res": float(np.median(model.nudge_res_log)),
            "p95_nudge_res": float(np.percentile(model.nudge_res_log, 95)),
            "free_cap_hits": int(model.free_cap_hits),
            "nudge_cap_hits": int(model.nudge_cap_hits),
            "max_eval_res": float(np.max(model.eval_res_log)),
            "max_op_spec_norm": float(model.max_op_spec_norm()),
            "min_so4_det": model.min_so4_det(),
            "trained_12p_min_cos": gc_min_cos,
            "trained_12p_max_rel_err": gc_max_rel_err,
        })
    return results


def sweep_arm_list(arm_names: list[str], worker_tag: str) -> dict:
    q8 = make_q8_table()
    d4 = make_d4_table()
    out = {}
    for arm in arm_names:
        grid = _grid_for(arm)
        tc = time.time()
        print(f"[{worker_tag}] === Sweeping {arm} ({len(grid)} configs, balanced 8+12 Q8 dev splits) ===", flush=True)
        stage1 = []
        for idx, hp in enumerate(grid):
            runs = []
            for s in DEV_STAGE1_SEEDS:
                runs.extend(eval_dev_seed(q8, "Q8", arm, hp, s, check_grad_on_12p=(s == DEV_STAGE1_SEEDS[0])))
            m_ho = float(np.mean([r["ho_acc"] for r in runs]))
            m_ho8 = float(np.mean([r["ho_acc"] for r in runs if r["split_type"] == "8-pair"]))
            m_ho12 = float(np.mean([r["ho_acc"] for r in runs if r["split_type"] == "12-pair"]))
            m_tr = float(np.mean([r["tr_acc"] for r in runs]))
            m_both = float(np.mean([r["rev_nc_both"] for r in runs]))
            m_comm12 = float(np.mean([r["rev_nc_comm_rate"] for r in runs if r["split_type"] == "12-pair"]))
            m_fres = float(np.median([r["med_free_res"] for r in runs]))
            m_nres = float(np.median([r["med_nudge_res"] for r in runs]))
            gc_cos = [r["trained_12p_min_cos"] for r in runs if r["trained_12p_min_cos"] is not None][0]
            gc_rel = [r["trained_12p_max_rel_err"] for r in runs if r["trained_12p_max_rel_err"] is not None][0]
            gc_pass = bool(gc_cos >= MIN_GRADCHECK_COS)
            stage1.append({
                "cfg_idx": idx,
                "hp": hp,
                "runs_stage1": runs,
                "mean_ho": m_ho,
                "mean_ho_8pair": m_ho8,
                "mean_ho_12pair": m_ho12,
                "mean_tr": m_tr,
                "mean_rev_both": m_both,
                "mean_comm12": m_comm12,
                "med_free_res": m_fres,
                "med_nudge_res": m_nres,
                "dev101_12p_min_cos": float(gc_cos),
                "dev101_12p_max_rel_err": float(gc_rel),
                "gradcheck_pass_099": gc_pass,
            })
            print(
                f"  [{worker_tag}] {arm:14s} cfg {idx}: ho={m_ho:.3f} (8p={m_ho8:.3f},12p={m_ho12:.3f}) "
                f"tr={m_tr:.3f} comm12={m_comm12:.2f} cos={gc_cos:.5f} rel={gc_rel:.4f}({'OK' if gc_pass else 'LOW'})",
                flush=True,
            )

        passing = [x for x in stage1 if x["gradcheck_pass_099"]]
        pool = passing if passing else stage1
        ranked = sorted(pool, key=lambda x: (x["mean_ho"], x["mean_ho_12pair"], x["mean_rev_both"], x["mean_tr"]), reverse=True)
        stage2 = []
        for cand in ranked[:2]:
            extra = []
            for s in DEV_STAGE2_EXTRA:
                extra.extend(eval_dev_seed(q8, "Q8", arm, cand["hp"], s, check_grad_on_12p=False))
            all5 = cand["runs_stage1"] + extra
            m_ho5 = float(np.mean([r["ho_acc"] for r in all5]))
            m_ho8 = float(np.mean([r["ho_acc"] for r in all5 if r["split_type"] == "8-pair"]))
            m_ho12 = float(np.mean([r["ho_acc"] for r in all5 if r["split_type"] == "12-pair"]))
            m_both5 = float(np.mean([r["rev_nc_both"] for r in all5]))
            m_tr5 = float(np.mean([r["tr_acc"] for r in all5]))
            m_comm12_5 = float(np.mean([r["rev_nc_comm_rate"] for r in all5 if r["split_type"] == "12-pair"]))
            stage2.append({
                "cfg_idx": cand["cfg_idx"],
                "hp": cand["hp"],
                "runs_dev5_balanced": all5,
                "mean_ho_dev5": m_ho5,
                "mean_ho_8pair_dev5": m_ho8,
                "mean_ho_12pair_dev5": m_ho12,
                "mean_rev_both_dev5": m_both5,
                "mean_comm12_dev5": m_comm12_5,
                "mean_tr_dev5": m_tr5,
                "dev101_12p_min_cos": cand["dev101_12p_min_cos"],
                "dev101_12p_max_rel_err": cand["dev101_12p_max_rel_err"],
                "gradcheck_pass_099": cand["gradcheck_pass_099"],
            })
            print(
                f"  [{worker_tag}] {arm:14s} [Top2->Dev5] cfg {cand['cfg_idx']}: "
                f"ho={m_ho5:.3f} (8p={m_ho8:.3f},12p={m_ho12:.3f}) comm12={m_comm12_5:.2f} tr={m_tr5:.3f} cos={cand['dev101_12p_min_cos']:.5f}",
                flush=True,
            )

        winner = max(stage2, key=lambda x: (x["mean_ho_dev5"], x["mean_ho_12pair_dev5"], x["mean_rev_both_dev5"], x["mean_tr_dev5"]))

        # D4 dev sensitivity check (dev seeds 101-102, 3 spread configs incl. Q8 winner) -- archived ONLY, never used for selection
        d4_sens = []
        sens_idxs = sorted({0, winner["cfg_idx"], len(grid) - 1})
        for idx in sens_idxs:
            d4_runs = []
            for s in [101, 102]:
                d4_runs.extend(eval_dev_seed(d4, "D4", arm, grid[idx], s, check_grad_on_12p=False))
            r8 = [r for r in d4_runs if r["split_type"] == "8-pair"]
            ec8 = sum(r["ho_correct"] for r in r8)
            cc8 = sum(r["ho_coset_correct"] for r in r8)
            d4_sens.append({
                "cfg_idx": idx,
                "hp": grid[idx],
                "is_q8_winner": bool(idx == winner["cfg_idx"]),
                "d4_mean_ho": float(np.mean([r["ho_acc"] for r in d4_runs])),
                "d4_mean_ho_8pair": float(np.mean([r["ho_acc"] for r in r8])),
                "d4_mean_ho_12pair": float(np.mean([r["ho_acc"] for r in d4_runs if r["split_type"] == "12-pair"])),
                "d4_8pair_sign_given_coset": (ec8 / float(cc8)) if cc8 > 0 else None,
                "d4_mean_tr": float(np.mean([r["tr_acc"] for r in d4_runs])),
            })

        spec = ARM_SPECS[arm]
        out[arm] = {
            "arm": arm,
            "transport": spec["transport"],
            "n_ch": spec["n_ch"],
            "readout": spec["readout"],
            "max_torus_rank": spec["n_ch"] * spec["rank_per_ch"],
            "r_lie_dim_per_sym": spec["n_ch"] * spec["lie_dim_per_ch"],
            "grid": grid,
            "stage1": stage1,
            "stage2_top2": stage2,
            "d4_dev_sensitivity": d4_sens,
            "selected_cfg_idx": winner["cfg_idx"],
            "selected_hp": winner["hp"],
            "selected_dev5_ho": winner["mean_ho_dev5"],
            "selected_dev5_ho_8pair": winner["mean_ho_8pair_dev5"],
            "selected_dev5_ho_12pair": winner["mean_ho_12pair_dev5"],
            "selected_dev5_comm12": winner["mean_comm12_dev5"],
            "selected_dev5_rev_both": winner["mean_rev_both_dev5"],
            "selected_dev5_tr": winner["mean_tr_dev5"],
            "selected_dev101_12p_min_cos": winner["dev101_12p_min_cos"],
            "selected_dev101_12p_max_rel_err": winner["dev101_12p_max_rel_err"],
            "elapsed_sec": float(time.time() - tc),
        }
        print(
            f"[{worker_tag}] WINNER {arm:14s}: cfg {winner['cfg_idx']} "
            f"ho={winner['mean_ho_dev5']:.3f} (8p={winner['mean_ho_8pair_dev5']:.3f},12p={winner['mean_ho_12pair_dev5']:.3f}) "
            f"comm12={winner['mean_comm12_dev5']:.2f} cos={winner['dev101_12p_min_cos']:.5f} ({time.time() - tc:.1f}s)",
            flush=True,
        )
    return out


def _child_entry(arm_names: list[str], out_path: str) -> None:
    res = sweep_arm_list(arm_names, "W2")
    with open(out_path, "w") as f:
        json.dump(res, f, indent=2)


def main() -> None:
    t0 = time.time()
    # Warm up Numba cache once in parent before spawning 1 child process
    codes0 = make_shared_codebook(101)
    for arm in ("SU2_ch4__R_lin", "U1_ch4"):
        m = RankControlTransportEP(arm, codes0, seed=1)
        m.relax(np.array([0, 1]), np.array([2, 3]), max_steps=5)

    # Strictly <= 2 single-threaded Python processes (balanced compute: 3 arms each)
    half_a = ["SU2_ch4__R_lin", "SO4_ch4__R_lin", "U1_ch4"]
    half_b = ["SU2_ch8__R_lin", "SO4_ch2__R_lin", "U1_ch8"]
    assert sorted(half_a + half_b) == sorted(ALL_ARMS)

    tmp_b = os.path.join(OUT_ROOT, "_dev_sweep_w2_tmp.json")
    ctx = mp.get_context("spawn")
    p = ctx.Process(target=_child_entry, args=(half_b, tmp_b))
    p.start()
    res_a = sweep_arm_list(half_a, "W1")
    p.join()
    assert p.exitcode == 0, f"Child dev_sweep worker failed with exit code {p.exitcode}"
    with open(tmp_b) as f:
        res_b = json.load(f)
    os.remove(tmp_b)

    merged = {**res_a, **res_b}
    arms_dict = {k: merged[k] for k in ALL_ARMS}
    selected_hp = {
        arm: {
            "arm": arm,
            "transport": v["transport"],
            "n_ch": v["n_ch"],
            "readout": v["readout"],
            "sweeps": SWEEPS,
            "beta": PROD_BETA,
            **v["selected_hp"],
        }
        for arm, v in arms_dict.items()
    }
    archive = {
        "schema_version": "nonabelian_rank_control_dev_sweep_v1",
        "sweeps": SWEEPS,
        "prod_beta": PROD_BETA,
        "prod_tol": PROD_TOL,
        "prod_max_steps": PROD_FREE_STEPS,
        "min_gradcheck_cos_filter": MIN_GRADCHECK_COS,
        "dev_stage1_seeds": DEV_STAGE1_SEEDS,
        "dev_all_seeds": DEV_ALL_SEEDS,
        "dev_splits_per_seed": "1x 8-pair + 1x 12-pair (Q8 ONLY for selection; D4 sensitivity archived separately)",
        "grids": {
            "compact_R": COMPACT_R_GRID,
            "u1": U1_GRID,
        },
        "total_elapsed_sec": float(time.time() - t0),
        "arms": arms_dict,
        "selected_hyperparams": selected_hp,
    }
    out_path = os.path.join(OUT_ROOT, "dev_sweep.json")
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)
    for arm, v in arms_dict.items():
        hp = v["selected_hp"]
        print(
            f"  {arm:14s}: cfg={v['selected_cfg_idx']} dev5_ho={v['selected_dev5_ho']:.3f} "
            f"(8p={v['selected_dev5_ho_8pair']:.3f},12p={v['selected_dev5_ho_12pair']:.3f}) "
            f"comm12={v['selected_dev5_comm12']:.2f} tr={v['selected_dev5_tr']:.3f} "
            f"cos={v['selected_dev101_12p_min_cos']:.5f} rel={v['selected_dev101_12p_max_rel_err']:.4f} | "
            f"lrW={hp['lr_W']} lrO={hp['lr_op']} wdW={hp['wd_W']}",
            flush=True,
        )


if __name__ == "__main__":
    main()

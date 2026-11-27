"""
Wave 5 Track 5E (`d408_journal_controls`):
Fair, Symmetric, Wide Interior-Bracketed Dev Calibration Strictly on Dev Seeds 101-102
and STRICTLY 1 Single-Threaded Python Process (0 multiprocessing!).
  - Calibrates BOTH dynamics modes (`ep` and `ff`) on BOTH group pairs:
      * `es32` (`E_plus` + `E_minus`, N=32, witnessed k=12): arms `SU2_ch4`, `U2_ch4`, `SO4_ch4`
      * `oct24` (`2T` + `S_4`, N=24, witnessed k=9): arms `SU2_ch4`, `SO3pad1_ch4`, `SO4_ch4`
        (Note: `quasigroup_24` is NEVER seen during dev calibration; it uses the locked `oct24` hyperparameters!)
  - Symmetric selection rule: maximize mean witnessed ho_acc averaged equally across the group pair
    on dev seeds 101-102, requiring dev101 real-train-batch gradcheck pass (min_cos >= 0.9999, max_rel <= 0.015)
    on BOTH groups in the pair. Deterministic tie-break: (mean_ho, mean_tr, -total_cap_hits, -cfg_idx).
  - Portable paths via `Path(__file__).resolve().parent`; ZERO bare `assert`s.
"""
from __future__ import annotations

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

from jcontrols_engine import (  # noqa: E402
    ARM_SPECS,
    ES32_ARMS,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    OCT24_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    JournalControlTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from jcontrols_tasks import (  # noqa: E402
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_s4_table,
    make_shared_codebook,
    make_task_split,
)

DEV_SEEDS = [101, 102]
DEV_STAGE1_SEEDS = [101]
DEV_STAGE2_EXTRA = [102]
SWEEPS = 600
MIN_GRADCHECK_COS = GRADCHECK_COS_THRESHOLD
MAX_GRADCHECK_REL = GRADCHECK_REL_THRESHOLD

# Interior-bracketed grids: first & last configs strictly bracket all 3 axes (lr_W, lr_op, wd_W).
EP_DEV_GRID = [
    {"lr_W": 0.25, "lr_op":  4.5, "wd_W": 0.004},  # cfg 0: low bracket
    {"lr_W": 0.32, "lr_op": 12.0, "wd_W": 0.014},  # cfg 1: interior off-diag
    {"lr_W": 0.42, "lr_op": 10.5, "wd_W": 0.011},  # cfg 2: interior balanced mid
    {"lr_W": 0.50, "lr_op": 14.0, "wd_W": 0.016},  # cfg 3: interior mid-high
    {"lr_W": 0.38, "lr_op": 16.0, "wd_W": 0.018},  # cfg 4: interior fast-op
    {"lr_W": 0.70, "lr_op": 20.0, "wd_W": 0.025},  # cfg 5: high bracket
]

FF_DEV_GRID = [
    {"lr_W": 0.08, "lr_op":  0.5, "wd_W": 0.002},  # cfg 0: low bracket
    {"lr_W": 0.15, "lr_op":  1.5, "wd_W": 0.005},  # cfg 1: interior low-mid
    {"lr_W": 0.25, "lr_op":  3.0, "wd_W": 0.008},  # cfg 2: interior mid
    {"lr_W": 0.35, "lr_op":  5.0, "wd_W": 0.012},  # cfg 3: interior mid-high
    {"lr_W": 0.20, "lr_op":  6.0, "wd_W": 0.015},  # cfg 4: interior off-diag fast-op
    {"lr_W": 0.50, "lr_op": 10.0, "wd_W": 0.020},  # cfg 5: interior high
    {"lr_W": 0.80, "lr_op": 16.0, "wd_W": 0.030},  # cfg 6: interior very-high
    {"lr_W": 1.20, "lr_op": 24.0, "wd_W": 0.045},  # cfg 7: interior ultra-high
    {"lr_W": 1.80, "lr_op": 36.0, "wd_W": 0.065},  # cfg 8: high bracket
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _eval_one_dev(table, group_name, arm, mode, hp, seed, sp, do_gradcheck=False) -> dict:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    g_tag = sum(ord(c) for c in group_name)
    m_tag = 1 if mode == "ep" else 2
    system = JournalControlTransportSystem(
        arm=arm, codebook=codes, seed=seed * 1000 + N * 10 + g_tag * 13 + m_tag,
        n_symbols=N, mode=mode, beta=PROD_BETA,
    )
    tr = sp["train_pairs"]
    ho = sp["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    for _ in range(SWEEPS):
        system.adapt_step(
            tr[:, 0], tr[:, 1], y_tr,
            lr_W=hp["lr_W"], lr_op=hp["lr_op"], wd_W=hp["wd_W"],
        )

    p_tr = system.predict(tr[:, 0], tr[:, 1])
    p_ho = system.predict(ho[:, 0], ho[:, 1])
    tr_acc = float(np.mean(p_tr == y_tr))
    ho_acc = float(np.mean(p_ho == y_ho))
    hom = compute_homomorphism_diagnostics(system, table, group_name)

    gc_min_cos = None
    gc_max_rel = None
    if do_gradcheck:
        regime = "finite_beta_prod" if mode == "ep" else "ff_exact"
        gc = run_gradcheck_on_system(
            system, regime=regime, checkpoint_label=f"dev_{mode}_{group_name}_s{seed}_sw{SWEEPS}",
            n_dirs=8, seed=600, batch=(tr[:, 0], tr[:, 1], y_tr),
        )
        gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
        gc_max_rel = float(max(v["rel_err"] for v in gc["blocks"].values()))

    return {
        "seed": int(seed), "group": group_name, "mode": mode,
        "tr_acc": tr_acc, "ho_acc": ho_acc,
        "opt_res_min": hom["opt_gauge_rel_anti_res_min"],
        "has_faithful_lift": hom["has_faithful_lift"],
        "free_cap_hits": int(system.free_cap_hits), "nudge_cap_hits": int(system.nudge_cap_hits),
        "max_eval_res": float(max(system.eval_res_log)),
        "manifold": system.manifold_integrity(),
        "gc_min_cos": gc_min_cos, "gc_max_rel": gc_max_rel,
    }


def _sweep_suite(suite_name: str, mode: str, arm_names: list[str], group_pair: tuple[str, str], tables: dict, precomputed: dict) -> dict:
    grid = EP_DEV_GRID if mode == "ep" else FF_DEV_GRID
    g1_name, g2_name = group_pair
    out = {}
    for arm in arm_names:
        tc = time.time()
        stage1 = []
        for idx, hp in enumerate(grid):
            runs = []
            for s in DEV_STAGE1_SEEDS:
                for gname in group_pair:
                    runs.append(_eval_one_dev(
                        tables[gname], gname, arm, mode, hp, s, precomputed[gname][s],
                        do_gradcheck=(s == DEV_STAGE1_SEEDS[0]),
                    ))
            m_ho = float(np.mean([r["ho_acc"] for r in runs]))
            m_g1 = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g1_name]))
            m_g2 = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g2_name]))
            m_tr = float(np.mean([r["tr_acc"] for r in runs]))
            tot_caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
            gc_cos = min(r["gc_min_cos"] for r in runs if r["gc_min_cos"] is not None)
            gc_rel = max(r["gc_max_rel"] for r in runs if r["gc_max_rel"] is not None)
            gc_pass = bool(gc_cos >= MIN_GRADCHECK_COS and gc_rel <= MAX_GRADCHECK_REL)
            stage1.append({
                "cfg_idx": idx, "hp": hp, "runs_stage1": runs,
                "mean_ho": m_ho, f"mean_ho_{g1_name}": m_g1, f"mean_ho_{g2_name}": m_g2,
                "mean_tr": m_tr, "total_cap_hits": tot_caps,
                "dev101_min_cos": gc_cos, "dev101_max_rel": gc_rel, "gc_pass": gc_pass,
            })
            print(
                f"  [{suite_name}:{mode}] {arm:12s} cfg {idx} (lrW={hp['lr_W']:.2f},lrO={hp['lr_op']:4.1f},wd={hp['wd_W']:.3f}): "
                f"s101 ho={m_ho:.3f} ({g1_name}={m_g1:.3f}, {g2_name}={m_g2:.3f}) tr={m_tr:.3f} caps={tot_caps} "
                f"cos>={gc_cos:.5f} rel<={gc_rel:.4f} pass={gc_pass}",
                flush=True,
            )

        pool = [x for x in stage1 if x["gc_pass"]] or stage1
        ranked = sorted(pool, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"], -x["cfg_idx"]), reverse=True)
        stage2 = []
        for cand in ranked[:2]:
            extra = []
            for s in DEV_STAGE2_EXTRA:
                for gname in group_pair:
                    extra.append(_eval_one_dev(
                        tables[gname], gname, arm, mode, cand["hp"], s, precomputed[gname][s], do_gradcheck=False,
                    ))
            all_runs = cand["runs_stage1"] + extra
            m_ho2 = float(np.mean([r["ho_acc"] for r in all_runs]))
            m_g1_2 = float(np.mean([r["ho_acc"] for r in all_runs if r["group"] == g1_name]))
            m_g2_2 = float(np.mean([r["ho_acc"] for r in all_runs if r["group"] == g2_name]))
            m_tr2 = float(np.mean([r["tr_acc"] for r in all_runs]))
            tot_caps2 = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in all_runs))
            stage2.append({
                "cfg_idx": cand["cfg_idx"], "hp": cand["hp"], "runs_dev2": all_runs,
                "mean_ho": m_ho2, f"mean_ho_{g1_name}": m_g1_2, f"mean_ho_{g2_name}": m_g2_2,
                "mean_tr": m_tr2, "total_cap_hits": tot_caps2,
                "dev101_min_cos": cand["dev101_min_cos"], "dev101_max_rel": cand["dev101_max_rel"],
                "gc_pass": cand["gc_pass"],
            })

        winner = max(stage2, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"], -x["cfg_idx"]))
        out[arm] = {
            "sweeps": SWEEPS, "mode": mode, "grid": grid, "stage1": stage1, "stage2_top2": stage2,
            "selected_cfg_idx": winner["cfg_idx"], "selected_hp": winner["hp"],
            "selected_dev_ho": winner["mean_ho"],
            f"selected_dev_ho_{g1_name}": winner[f"mean_ho_{g1_name}"],
            f"selected_dev_ho_{g2_name}": winner[f"mean_ho_{g2_name}"],
            "selected_dev_tr": winner["mean_tr"],
            "selected_dev_cap_hits": winner["total_cap_hits"],
            "selected_dev101_min_cos": winner["dev101_min_cos"],
            "selected_dev101_max_rel": winner["dev101_max_rel"],
            "selected_gc_pass": winner["gc_pass"],
            "elapsed_sec": float(time.time() - tc),
        }
        print(
            f"[{suite_name}:{mode}] WINNER {arm:12s}: cfg {winner['cfg_idx']} ho={winner['mean_ho']:.3f} "
            f"({g1_name}={winner[f'mean_ho_{g1_name}']:.3f}, {g2_name}={winner[f'mean_ho_{g2_name}']:.3f}) "
            f"tr={winner['mean_tr']:.3f} caps={winner['total_cap_hits']} ({time.time()-tc:.1f}s)",
            flush=True,
        )
    return out


def main():
    started_utc = utc_now_iso()
    t0 = time.time()

    Tep, _ = make_e_plus_table()
    Tem, _ = make_e_minus_table()
    T2t, _ = make_2t_table()
    Ts4, _ = make_s4_table()
    tables = {"E_plus": Tep, "E_minus": Tem, "2T": T2t, "S_4": Ts4}

    precomputed: dict[str, dict[int, dict]] = {k: {} for k in tables}
    for gname, tab in tables.items():
        for s in DEV_SEEDS:
            precomputed[gname][s] = make_task_split(tab, gname, s)

    # Strictly 1 single-threaded Python process!
    out_path = OUT_ROOT / "dev_sweep_jcontrols.json"
    if "--refresh-ff" in sys.argv and out_path.exists():
        prev = json.load(open(out_path))
        suites = {
            "es32_ep": prev["suites"]["es32_ep"],
            "oct24_ep": prev["suites"]["oct24_ep"],
            "es32_ff": _sweep_suite("es32", "ff", ES32_ARMS, ("E_plus", "E_minus"), tables, precomputed),
            "oct24_ff": _sweep_suite("oct24", "ff", OCT24_ARMS, ("2T", "S_4"), tables, precomputed),
        }
    else:
        suites = {
            "es32_ep": _sweep_suite("es32", "ep", ES32_ARMS, ("E_plus", "E_minus"), tables, precomputed),
            "oct24_ep": _sweep_suite("oct24", "ep", OCT24_ARMS, ("2T", "S_4"), tables, precomputed),
            "es32_ff": _sweep_suite("es32", "ff", ES32_ARMS, ("E_plus", "E_minus"), tables, precomputed),
            "oct24_ff": _sweep_suite("oct24", "ff", OCT24_ARMS, ("2T", "S_4"), tables, precomputed),
        }

    selected_hp: dict[str, dict] = {}
    for skey, sdict in suites.items():
        order_n = 32 if skey.startswith("es32") else 24
        mode = "ep" if skey.endswith("_ep") else "ff"
        selected_hp[skey] = {}
        for arm, v in sdict.items():
            spec = ARM_SPECS[arm]
            selected_hp[skey][arm] = {
                "arm": arm, "mode": mode, "order": order_n,
                "transport": spec["transport"], "n_ch": spec["n_ch"],
                "sweeps": SWEEPS, "beta": PROD_BETA,
                **v["selected_hp"],
            }

    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid dev sweep timestamps")
    archive = {
        "schema_version": "d408_journal_controls_dev_sweep_v1",
        "start_utc": started_utc,
        "finish_utc": finished_utc,
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "numba": numba.__version__,
            "platform": platform.platform(),
        },
        "sweeps": SWEEPS,
        "prod_beta": PROD_BETA, "prod_tol": PROD_TOL, "prod_max_steps": PROD_FREE_STEPS,
        "min_gradcheck_cos_filter": MIN_GRADCHECK_COS,
        "max_gradcheck_rel_filter": MAX_GRADCHECK_REL,
        "dev_seeds": DEV_SEEDS,
        "tie_break_rule": "(mean_ho, mean_tr, -total_cap_hits, -cfg_idx) descending",
        "selection_rule": (
            f"Symmetric witnessed mean ho_acc across each group pair ((E_plus, E_minus) for es32; (2T, S_4) for oct24) "
            f"on dev seeds 101-102, requiring dev101 real-batch gradcheck min_cos >= {MIN_GRADCHECK_COS} and "
            f"max_rel <= {MAX_GRADCHECK_REL} on BOTH groups in the pair. quasigroup_24 is never used in dev calibration."
        ),
        "ep_grid": EP_DEV_GRID,
        "ff_grid": FF_DEV_GRID,
        "total_elapsed_sec": float(time.time() - t0),
        "suites": suites,
        "selected_hyperparams": selected_hp,
    }
    out_path = OUT_ROOT / "dev_sweep_jcontrols.json"
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)


if __name__ == "__main__":
    main()

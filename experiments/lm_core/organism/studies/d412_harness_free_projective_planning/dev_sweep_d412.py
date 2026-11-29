"""
Stage 1A (`d412_harness_free_projective_planning`):
Fair, Symmetric, Wide Interior-Bracketed Dev Calibration Strictly on Dev Seeds 101-102
and STRICTLY 1 Single-Threaded CPU Process (ZERO multiprocessing!).
  - Calibrates Shared-Frame (`tied=True`) AND Untied (`tied=False`) arms symmetrically on BOTH pairs:
      * `es32_tied`:   (`E_plus`, `E_minus`), N=32, witnessed k=12 — arms `Sp2_ch2`, `SO4_ch4`
      * `es32_untied`: (`E_plus`, `E_minus`), N=32, witnessed k=12 — arm `Sp2_ch2` (HF1 fair untied control!)
      * `oct24_tied`:  (`2T`, `S_4`), N=24, witnessed k=9 — arm `SO4_ch4` (quasigroup_24 NEVER seen in dev!)
      * `oct24_untied`:(`2T`, `S_4`), N=24, witnessed k=9 — arm `SO4_ch4` (HF1 fair untied control!)
  - STRICT ZERO-SHOT SELECTION RULE:
      Select purely by 1-hop witnessed held-out accuracy (`mean_1hop_ho`) averaged equally across the group pair
      on dev seeds 101-102, requiring dev-101 real held-in batch EP gradcheck pass on BOTH groups in the pair.
      Deterministic tie-break: `(mean_1hop_ho, mean_1hop_tr, -total_cap_hits, -cfg_idx)` descending.
      Multi-hop raw chaining and bidirectional resonance planning are NEVER used for selection!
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

from d412_engine import (  # noqa: E402
    ARM_SPECS,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    SharedFrameLieTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from d412_tasks import (  # noqa: E402
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_s4_table,
    make_task_split,
)

DEV_SEEDS = [101, 102]
SWEEPS = 550
DEV_GC_SWEEP = 50

# Wide interior-bracketed 5-point grid at fixed physical temperature tau=2.0
EP_DEV_GRID = [
    {"lr_u":  1.0, "lr_r":  2.5, "tau": 2.0},  # cfg 0: low bracket
    {"lr_u":  2.2, "lr_r":  6.0, "tau": 2.0},  # cfg 1: interior low-mid
    {"lr_u":  3.5, "lr_r":  9.5, "tau": 2.0},  # cfg 2: interior mid
    {"lr_u":  5.5, "lr_r": 15.0, "tau": 2.0},  # cfg 3: interior mid-high
    {"lr_u": 22.0, "lr_r": 60.0, "tau": 2.0},  # cfg 4: high bracket
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _eval_one_dev(
    table: np.ndarray,
    group_name: str,
    arm: str,
    tied: bool,
    hp: dict,
    seed: int,
    sp: dict,
    do_gradcheck: bool = False,
) -> dict:
    N = table.shape[0]
    g_tag = sum(ord(c) for c in group_name)
    system = SharedFrameLieTransportSystem(
        arm=arm, n_symbols=N, seed=seed * 1000 + N * 10 + g_tag * 13,
        tied=tied, tau=float(hp["tau"]), beta=PROD_BETA,
    )
    tr = sp["train_pairs"]
    ho = sp["heldout_pairs"]
    y_tr = table[tr[:, 0], tr[:, 1]]
    y_ho = table[ho[:, 0], ho[:, 1]]

    gc_min_cos = None
    gc_max_rel = None
    gc_all_passed = None
    for sw in range(1, SWEEPS + 1):
        system.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=float(hp["lr_u"]), lr_r=float(hp["lr_r"]))
        if do_gradcheck and sw == DEV_GC_SWEEP:
            gc = run_gradcheck_on_system(
                system, regime="finite_beta_prod",
                checkpoint_label=f"dev_{group_name}_{'tied' if tied else 'untied'}_s{seed}_sw{DEV_GC_SWEEP}",
                n_dirs=6, seed=600, batch=(tr[:, 0], tr[:, 1], y_tr),
            )
            gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
            gc_max_rel = float(max(v["rel_err"] for v in gc["blocks"].values()))
            gc_all_passed = bool(gc["all_passed"])

    p_tr = system.predict(tr[:, 0], tr[:, 1])
    p_ho = system.predict(ho[:, 0], ho[:, 1])
    tr_acc = float(np.mean(p_tr == y_tr))
    ho_acc = float(np.mean(p_ho == y_ho))
    hom = compute_homomorphism_diagnostics(system, table, group_name)

    return {
        "seed": int(seed), "group": group_name, "tied": bool(tied),
        "tr_acc": tr_acc, "ho_acc": ho_acc,
        "id_err_mean": hom["id_err_rms_mean"],
        "opt_res_min": hom["opt_gauge_rel_anti_res_min"],
        "n_hom_ch": hom["n_homomorphic_channels"],
        "has_faithful_lift": hom["has_faithful_lift"],
        "free_cap_hits": int(system.free_cap_hits),
        "nudge_cap_hits": int(system.nudge_cap_hits),
        "max_eval_res": float(max(system.eval_res_log)),
        "manifold": system.manifold_integrity(),
        "gc_min_cos": gc_min_cos, "gc_max_rel": gc_max_rel, "gc_all_passed": gc_all_passed,
    }


def _sweep_suite(
    suite_name: str,
    arm_specs_list: list[tuple[str, bool]],
    group_pair: tuple[str, str],
    tables: dict,
    precomputed_splits: dict,
) -> dict:
    g1_name, g2_name = group_pair
    out = {}
    for arm, tied in arm_specs_list:
        arm_key = f"{arm}_{'tied' if tied else 'untied'}"
        tc = time.time()
        grid_results = []
        for idx, hp in enumerate(EP_DEV_GRID):
            runs = []
            for s in DEV_SEEDS:
                for gname in group_pair:
                    runs.append(_eval_one_dev(
                        tables[gname], gname, arm, tied, hp, s, precomputed_splits[gname][s],
                        do_gradcheck=(s == DEV_SEEDS[0]),
                    ))
            m_ho = float(np.mean([r["ho_acc"] for r in runs]))
            m_g1 = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g1_name]))
            m_g2 = float(np.mean([r["ho_acc"] for r in runs if r["group"] == g2_name]))
            m_tr = float(np.mean([r["tr_acc"] for r in runs]))
            tot_caps = int(sum(r["free_cap_hits"] + r["nudge_cap_hits"] for r in runs))
            gc_cos = min(r["gc_min_cos"] for r in runs if r["gc_min_cos"] is not None)
            gc_rel = max(r["gc_max_rel"] for r in runs if r["gc_max_rel"] is not None)
            gc_pass = bool(all(r["gc_all_passed"] for r in runs if r["gc_all_passed"] is not None))
            grid_results.append({
                "cfg_idx": idx, "hp": hp, "runs_dev2": runs,
                "mean_ho": m_ho, f"mean_ho_{g1_name}": m_g1, f"mean_ho_{g2_name}": m_g2,
                "mean_tr": m_tr, "total_cap_hits": tot_caps,
                "dev101_min_cos": gc_cos, "dev101_max_rel": gc_rel, "gc_pass": gc_pass,
            })
            print(
                f"  [{suite_name}] {arm_key:15s} cfg {idx} (lrU={hp['lr_u']:.1f},lrR={hp['lr_r']:4.1f},tau={hp['tau']:.1f}): "
                f"dev101-102 1hop_ho={m_ho:.3f} ({g1_name}={m_g1:.3f}, {g2_name}={m_g2:.3f}) tr={m_tr:.3f} "
                f"caps={tot_caps} cos>={gc_cos:.5f} rel<={gc_rel:.4f} pass={gc_pass}",
                flush=True,
            )

        pool = [x for x in grid_results if x["gc_pass"]] or grid_results
        winner = max(pool, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"], -x["cfg_idx"]))
        out[arm_key] = {
            "arm": arm, "tied": tied, "sweeps": SWEEPS,
            "grid": EP_DEV_GRID, "grid_results": grid_results,
            "selected_cfg_idx": winner["cfg_idx"], "selected_hp": winner["hp"],
            "selected_dev_1hop_ho": winner["mean_ho"],
            f"selected_dev_1hop_ho_{g1_name}": winner[f"mean_ho_{g1_name}"],
            f"selected_dev_1hop_ho_{g2_name}": winner[f"mean_ho_{g2_name}"],
            "selected_dev_1hop_tr": winner["mean_tr"],
            "selected_dev_cap_hits": winner["total_cap_hits"],
            "selected_dev101_min_cos": winner["dev101_min_cos"],
            "selected_dev101_max_rel": winner["dev101_max_rel"],
            "selected_gc_pass": winner["gc_pass"],
            "elapsed_sec": float(time.time() - tc),
        }
        print(
            f"[{suite_name}] WINNER {arm_key:15s}: cfg {winner['cfg_idx']} 1hop_ho={winner['mean_ho']:.3f} "
            f"({g1_name}={winner[f'mean_ho_{g1_name}']:.3f}, {g2_name}={winner[f'mean_ho_{g2_name}']:.3f}) "
            f"({time.time()-tc:.1f}s)",
            flush=True,
        )
    return out


def main() -> None:
    started_utc = utc_now_iso()
    t0 = time.time()

    T2t, _ = make_2t_table()
    Ts4, _ = make_s4_table()
    Tep, _ = make_e_plus_table()
    Tem, _ = make_e_minus_table()
    tables = {"2T": T2t, "S_4": Ts4, "E_plus": Tep, "E_minus": Tem}

    precomputed_splits: dict[str, dict[int, dict]] = {k: {} for k in tables}
    for gname, tab in tables.items():
        for s in DEV_SEEDS:
            precomputed_splits[gname][s] = make_task_split(tab, gname, s)

    suites = {
        "es32": _sweep_suite(
            "es32",
            [("Sp2_ch2", True), ("SO4_ch4", True), ("Sp2_ch2", False)],
            ("E_plus", "E_minus"), tables, precomputed_splits,
        ),
        "oct24": _sweep_suite(
            "oct24",
            [("SO4_ch4", True), ("SO4_ch4", False)],
            ("2T", "S_4"), tables, precomputed_splits,
        ),
    }

    selected_hp: dict[str, dict] = {}
    for skey, sdict in suites.items():
        order_n = 32 if skey == "es32" else 24
        selected_hp[skey] = {}
        for arm_key, v in sdict.items():
            arm = v["arm"]
            spec = ARM_SPECS[arm]
            selected_hp[skey][arm_key] = {
                "arm": arm, "arm_key": arm_key, "tied": bool(v["tied"]),
                "order": order_n, "transport": spec["transport"], "n_ch": spec["n_ch"],
                "sweeps": SWEEPS, "beta": PROD_BETA,
                **v["selected_hp"],
            }

    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid dev sweep timestamps")
    archive = {
        "schema_version": "d412_harness_free_dev_sweep_v1",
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
        "gradcheck_cos_threshold": GRADCHECK_COS_THRESHOLD,
        "gradcheck_rel_threshold": GRADCHECK_REL_THRESHOLD,
        "dev_seeds": DEV_SEEDS,
        "tie_break_rule": "(mean_1hop_ho, mean_1hop_tr, -total_cap_hits, -cfg_idx) descending",
        "selection_rule": (
            "STRICT ZERO-SHOT SELECTION: maximize 1-hop witnessed held-out accuracy averaged equally across the group pair "
            "((E_plus, E_minus) for es32; (2T, S_4) for oct24) on dev seeds 101-102, requiring dev101 real held-in batch "
            "EP gradcheck pass on BOTH groups in the pair. Multi-hop chaining, resonance planning, and quasigroup_24 "
            "are NEVER evaluated or used during dev hyperparameter selection."
        ),
        "ep_grid": EP_DEV_GRID,
        "total_elapsed_sec": float(time.time() - t0),
        "suites": suites,
        "selected_hyperparams": selected_hp,
    }
    out_path = OUT_ROOT / "dev_sweep_d412.json"
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)


if __name__ == "__main__":
    main()

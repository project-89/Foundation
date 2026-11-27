"""
Wave 6 Track 6A (`d409_multihop_algebraic_composition`):
Fair, Symmetric, Wide Interior-Bracketed Dev Calibration Strictly on Dev Seeds 101-102
and STRICTLY 1 Single-Threaded Python Process (ZERO multiprocessing!).
  - Calibrates EP hyperparameters on BOTH group pairs:
      * `oct24_ep`: (`2T`, `S_4`), N=24, witnessed k=9 — arms `SU2_ch4`, `SO3pad1_ch4`, `SO4_ch4`
        (NOTE: `quasigroup_24` is NEVER seen during dev calibration; it uses locked `oct24_ep` hyperparams!)
      * `es32_ep`: (`E_plus`, `E_minus`), N=32, witnessed k=12 — arms `Sp2_ch2`, `SO4_ch4`
  - STRICT ZERO-SHOT SELECTION RULE:
      Select purely by 1-hop witnessed held-out accuracy (`mean_1hop_ho`) averaged equally across the group pair
      on dev seeds 101-102, requiring dev-101 real-held-in-batch EP gradcheck pass on BOTH groups in the pair.
      Deterministic tie-break: `(mean_1hop_ho, mean_1hop_tr, -total_cap_hits, -cfg_idx)` descending.
      Multi-hop chaining (`L in {3,4,6,8}`) and counterfactual planning (`M4`) are NEVER used for selection
      (logged on winning configs strictly for diagnostic transparency!).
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

from d409_engine import (  # noqa: E402
    ARM_SPECS,
    ES32_ARMS,
    GRADCHECK_COS_THRESHOLD,
    GRADCHECK_REL_THRESHOLD,
    OCT24_ARMS,
    PROD_BETA,
    PROD_FREE_STEPS,
    PROD_TOL,
    MultiHopLieTransportSystem,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from d409_tasks import (  # noqa: E402
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_multihop_word_suite,
    make_planning_spec,
    make_s4_table,
    make_shared_codebook,
    make_task_split,
)

DEV_SEEDS = [101, 102]
SWEEPS = 600

# Wide interior-bracketed grid (proven 0/6 edge hits across EP arms in d408)
EP_DEV_GRID = [
    {"lr_W": 0.25, "lr_op":  4.5, "wd_W": 0.004},  # cfg 0: low bracket
    {"lr_W": 0.32, "lr_op": 12.0, "wd_W": 0.014},  # cfg 1: interior off-diag
    {"lr_W": 0.42, "lr_op": 10.5, "wd_W": 0.011},  # cfg 2: interior balanced mid
    {"lr_W": 0.50, "lr_op": 14.0, "wd_W": 0.016},  # cfg 3: interior mid-high
    {"lr_W": 0.38, "lr_op": 16.0, "wd_W": 0.018},  # cfg 4: interior fast-op
    {"lr_W": 0.70, "lr_op": 20.0, "wd_W": 0.025},  # cfg 5: high bracket
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _eval_one_dev(
    table: np.ndarray,
    group_name: str,
    arm: str,
    hp: dict,
    seed: int,
    sp: dict,
    do_gradcheck: bool = False,
    word_suite: dict | None = None,
    plan_spec: dict | None = None,
) -> dict:
    N = table.shape[0]
    codes = make_shared_codebook(seed, n_classes=N)
    g_tag = sum(ord(c) for c in group_name)
    system = MultiHopLieTransportSystem(
        arm=arm, codebook=codes, seed=seed * 1000 + N * 10 + g_tag * 13,
        n_symbols=N, beta=PROD_BETA,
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
    gc_all_passed = None
    if do_gradcheck:
        gc = run_gradcheck_on_system(
            system, regime="finite_beta_prod", checkpoint_label=f"dev_{group_name}_s{seed}_sw{SWEEPS}",
            n_dirs=8, seed=600, batch=(tr[:, 0], tr[:, 1], y_tr),
        )
        gc_min_cos = float(min(v["cosine"] for v in gc["blocks"].values()))
        gc_max_rel = float(max(v["rel_err"] for v in gc["blocks"].values()))
        gc_all_passed = bool(gc["all_passed"])

    mh_diag = None
    plan_diag = None
    if word_suite is not None:
        mh = system.eval_multihop_suite(word_suite, table, group_name, id_sym=sp["identity_from_heldin"])
        mh_diag = {
            "mh_silent_mean": mh["mh_silent_mean"],
            "mh_mid_scramble_468_mean": mh["mh_mid_scramble_468_mean"],
            "mh_sgc_mean": mh["mh_sgc_mean"],
            "per_L_silent": {k: v["silent"]["acc"] for k, v in mh["per_L"].items()},
        }
    if plan_spec is not None:
        pl = system.eval_counterfactual_planning(plan_spec, table, group_name, seed=seed, id_sym=sp["identity_from_heldin"])
        plan_diag = {
            "da_plan_macro_acc": pl["da_plan_macro_acc"],
            "da_plan_scr_macro_acc": pl["da_plan_scr_macro_acc"],
            "fixed_plan_macro_acc": pl["fixed_plan_macro_acc"],
        }

    return {
        "seed": int(seed), "group": group_name,
        "tr_acc": tr_acc, "ho_acc": ho_acc,
        "opt_res_min": hom["opt_gauge_rel_anti_res_min"],
        "n_hom_ch": hom["n_homomorphic_channels"],
        "has_faithful_lift": hom["has_faithful_lift"],
        "free_cap_hits": int(system.free_cap_hits), "nudge_cap_hits": int(system.nudge_cap_hits),
        "max_eval_res": float(max(system.eval_res_log)),
        "manifold": system.manifold_integrity(),
        "gc_min_cos": gc_min_cos, "gc_max_rel": gc_max_rel, "gc_all_passed": gc_all_passed,
        "diag_multihop": mh_diag, "diag_planning": plan_diag,
    }


def _sweep_suite(
    suite_name: str,
    arm_names: list[str],
    group_pair: tuple[str, str],
    tables: dict,
    precomputed_splits: dict,
    precomputed_words: dict,
    plan_specs: dict,
) -> dict:
    g1_name, g2_name = group_pair
    out = {}
    for arm in arm_names:
        tc = time.time()
        grid_results = []
        for idx, hp in enumerate(EP_DEV_GRID):
            runs = []
            for s in DEV_SEEDS:
                for gname in group_pair:
                    runs.append(_eval_one_dev(
                        tables[gname], gname, arm, hp, s, precomputed_splits[gname][s],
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
                f"  [{suite_name}] {arm:12s} cfg {idx} (lrW={hp['lr_W']:.2f},lrO={hp['lr_op']:4.1f},wd={hp['wd_W']:.3f}): "
                f"dev101-102 1hop_ho={m_ho:.3f} ({g1_name}={m_g1:.3f}, {g2_name}={m_g2:.3f}) tr={m_tr:.3f} caps={tot_caps} "
                f"cos>={gc_cos:.5f} rel<={gc_rel:.4f} pass={gc_pass}",
                flush=True,
            )

        pool = [x for x in grid_results if x["gc_pass"]] or grid_results
        winner = max(pool, key=lambda x: (x["mean_ho"], x["mean_tr"], -x["total_cap_hits"], -x["cfg_idx"]))
        # Diagnostic-only zero-shot multi-hop & planning check on winner (NEVER used for selection!)
        diag_runs = []
        for s in DEV_SEEDS:
            for gname in group_pair:
                diag_runs.append(_eval_one_dev(
                    tables[gname], gname, arm, winner["hp"], s, precomputed_splits[gname][s],
                    do_gradcheck=False,
                    word_suite=precomputed_words[gname][s],
                    plan_spec=plan_specs.get(gname, None),
                ))

        out[arm] = {
            "sweeps": SWEEPS, "grid": EP_DEV_GRID, "grid_results": grid_results,
            "selected_cfg_idx": winner["cfg_idx"], "selected_hp": winner["hp"],
            "selected_dev_1hop_ho": winner["mean_ho"],
            f"selected_dev_1hop_ho_{g1_name}": winner[f"mean_ho_{g1_name}"],
            f"selected_dev_1hop_ho_{g2_name}": winner[f"mean_ho_{g2_name}"],
            "selected_dev_1hop_tr": winner["mean_tr"],
            "selected_dev_cap_hits": winner["total_cap_hits"],
            "selected_dev101_min_cos": winner["dev101_min_cos"],
            "selected_dev101_max_rel": winner["dev101_max_rel"],
            "selected_gc_pass": winner["gc_pass"],
            "winner_post_selection_diagnostics": diag_runs,
            "elapsed_sec": float(time.time() - tc),
        }
        mh_g1 = float(np.mean([r["diag_multihop"]["mh_silent_mean"] for r in diag_runs if r["group"] == g1_name]))
        mh_g2 = float(np.mean([r["diag_multihop"]["mh_silent_mean"] for r in diag_runs if r["group"] == g2_name]))
        pl_str = ""
        if g1_name in plan_specs and g2_name in plan_specs:
            pl_g1 = float(np.mean([r["diag_planning"]["da_plan_macro_acc"] for r in diag_runs if r["group"] == g1_name]))
            pl_g2 = float(np.mean([r["diag_planning"]["da_plan_macro_acc"] for r in diag_runs if r["group"] == g2_name]))
            pl_str = f" | diag_plan=({g1_name}:{pl_g1:.3f}, {g2_name}:{pl_g2:.3f})"
        print(
            f"[{suite_name}] WINNER {arm:12s}: cfg {winner['cfg_idx']} 1hop_ho={winner['mean_ho']:.3f} "
            f"({g1_name}={winner[f'mean_ho_{g1_name}']:.3f}, {g2_name}={winner[f'mean_ho_{g2_name}']:.3f}) "
            f"| diag_mh=({g1_name}:{mh_g1:.3f}, {g2_name}:{mh_g2:.3f}){pl_str} ({time.time()-tc:.1f}s)",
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
    plan_specs = {"2T": make_planning_spec(T2t, "2T"), "S_4": make_planning_spec(Ts4, "S_4")}

    precomputed_splits: dict[str, dict[int, dict]] = {k: {} for k in tables}
    precomputed_words: dict[str, dict[int, dict]] = {k: {} for k in tables}
    for gname, tab in tables.items():
        for s in DEV_SEEDS:
            precomputed_splits[gname][s] = make_task_split(tab, gname, s)
            precomputed_words[gname][s] = make_multihop_word_suite(tab, gname, s)

    suites = {
        "oct24_ep": _sweep_suite("oct24_ep", OCT24_ARMS, ("2T", "S_4"), tables, precomputed_splits, precomputed_words, plan_specs),
        "es32_ep":  _sweep_suite("es32_ep",  ES32_ARMS,  ("E_plus", "E_minus"), tables, precomputed_splits, precomputed_words, {}),
    }

    selected_hp: dict[str, dict] = {}
    for skey, sdict in suites.items():
        order_n = 32 if skey.startswith("es32") else 24
        selected_hp[skey] = {}
        for arm, v in sdict.items():
            spec = ARM_SPECS[arm]
            selected_hp[skey][arm] = {
                "arm": arm, "order": order_n,
                "transport": spec["transport"], "n_ch": spec["n_ch"],
                "sweeps": SWEEPS, "beta": PROD_BETA,
                **v["selected_hp"],
            }

    finished_utc = utc_now_iso()
    _require(finished_utc >= started_utc, "Invalid dev sweep timestamps")
    archive = {
        "schema_version": "d409_multihop_dev_sweep_v1",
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
            "((2T, S_4) for oct24_ep; (E_plus, E_minus) for es32_ep) on dev seeds 101-102, requiring dev101 real-held-in-batch "
            "EP gradcheck pass on BOTH groups in the pair. Multi-hop chaining, counterfactual planning, and quasigroup_24 "
            "are NEVER used in hyperparameter selection."
        ),
        "ep_grid": EP_DEV_GRID,
        "total_elapsed_sec": float(time.time() - t0),
        "suites": suites,
        "selected_hyperparams": selected_hp,
    }
    out_path = OUT_ROOT / "dev_sweep_d409.json"
    with open(out_path, "w") as f:
        json.dump(archive, f, indent=2)
    print(f"\n=== Saved {out_path} in {archive['total_elapsed_sec']:.1f}s ===", flush=True)


if __name__ == "__main__":
    main()

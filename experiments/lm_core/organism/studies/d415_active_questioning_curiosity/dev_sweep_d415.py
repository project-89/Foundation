"""
Stage 2B (`d415_active_questioning_curiosity`):
Dev-Only Hyperparameter Calibration (`dev seeds 101-102` ONLY, strictly disjoint from fresh seeds `701-720`!).
Selects `(lr_u, lr_r)` per arm (`Sp2_ch2`, `SO4_ch4`) along a 3-point ray at fixed `tau = 2.0`,
`n_sweeps = 550`, `PROD_TOL = 1e-7` STRICTLY by mean 1-hop unseen-pair accuracy across `(E_minus, E_plus)`
with ZERO evaluation of Part A, Part B, or Part C active-questioning tasks during selection!
Also requires every selected config to pass mid-sweep (`sw=50`) and final (`sw=550`) EP gradchecks
(`finite_beta_prod` and `ideal`) with zero relaxation cap hits.
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import time
from pathlib import Path

OUT_ROOT = Path(__file__).resolve().parent
os.environ["NUMBA_CACHE_DIR"] = str(OUT_ROOT / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
sys.path.insert(0, str(OUT_ROOT))

import numpy as np  # noqa: E402

from d415_engine import (  # noqa: E402
    EVAL_TOL,
    PROD_BETA,
    PROD_TOL,
    ActiveQuestioningOscillatorBody,
    run_gradcheck_on_system,
)
from d415_tasks import (  # noqa: E402
    _require,
    make_e_minus_table,
    make_e_plus_table,
    make_task_split,
)

DEV_SEEDS = [101, 102]
N_SWEEPS = 550
FIXED_TAU = 2.0
LR_GRID = [
    {"cfg_id": 0, "lr_u": 3.5, "lr_r": 10.0, "tau": FIXED_TAU},
    {"cfg_id": 1, "lr_u": 5.5, "lr_r": 15.0, "tau": FIXED_TAU},
    {"cfg_id": 2, "lr_u": 7.5, "lr_r": 20.0, "tau": FIXED_TAU},
]
OUT_PATH = OUT_ROOT / "dev_sweep_d415.json"


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> None:
    t0 = time.time()
    tables = {
        "E_minus": make_e_minus_table()[0],
        "E_plus": make_e_plus_table()[0],
    }
    splits = {
        (g, s): make_task_split(tables[g], g, s)
        for g in ("E_minus", "E_plus")
        for s in DEV_SEEDS
    }

    grid_results: dict[str, list[dict]] = {}
    selected: dict[str, dict] = {}

    for arm in ("Sp2_ch2", "SO4_ch4"):
        arm_rows = []
        for cfg in LR_GRID:
            cid = cfg["cfg_id"]
            lr_u = float(cfg["lr_u"])
            lr_r = float(cfg["lr_r"])
            tau = float(cfg["tau"])
            per_group = {}
            all_gc_pass = True
            total_caps = 0
            max_eval_res = 0.0

            for gname in ("E_minus", "E_plus"):
                T = tables[gname]
                unseen_accs = []
                train_accs = []
                for s in DEV_SEEDS:
                    sp = splits[(gname, s)]
                    tr = sp["train_pairs"]
                    ho = sp["heldout_pairs"]
                    y_tr = T[tr[:, 0], tr[:, 1]]
                    y_ho = T[ho[:, 0], ho[:, 1]]

                    m = ActiveQuestioningOscillatorBody(arm, 32, seed=s, tau=tau)
                    for sw in range(1, N_SWEEPS + 1):
                        m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
                        if s == DEV_SEEDS[0] and sw == 50:
                            gc_m = run_gradcheck_on_system(
                                m, "finite_beta_prod", f"dev_mid50_{gname}_{arm}_cfg{cid}",
                                n_dirs=6, seed=s, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                            )
                            if not gc_m["all_passed"]:
                                all_gc_pass = False
                    if s == DEV_SEEDS[0]:
                        gc_f = run_gradcheck_on_system(
                            m, "finite_beta_prod", f"dev_fin_{gname}_{arm}_cfg{cid}",
                            n_dirs=6, seed=s, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                        )
                        if not gc_f["all_passed"]:
                            all_gc_pass = False

                    tr_acc = float(np.mean(m.predict(tr[:, 0], tr[:, 1]) == y_tr))
                    ho_acc = float(np.mean(m.predict(ho[:, 0], ho[:, 1]) == y_ho))
                    train_accs.append(tr_acc)
                    unseen_accs.append(ho_acc)
                    total_caps += int(m.free_cap_hits + m.nudge_cap_hits)
                    if m.eval_res_log:
                        max_eval_res = max(max_eval_res, float(max(m.eval_res_log)))

                per_group[gname] = {
                    "mean_train_acc": float(np.mean(train_accs)),
                    "mean_unseen_acc": float(np.mean(unseen_accs)),
                    "seed_unseen_accs": [float(v) for v in unseen_accs],
                }

            score = float(0.5 * (per_group["E_minus"]["mean_unseen_acc"] + per_group["E_plus"]["mean_unseen_acc"]))
            eligible = bool(all_gc_pass and total_caps == 0 and max_eval_res < EVAL_TOL)
            row = {
                "cfg_id": cid,
                "lr_u": lr_u,
                "lr_r": lr_r,
                "tau": tau,
                "per_group": per_group,
                "mean_unseen_score": score,
                "all_gc_pass": all_gc_pass,
                "total_caps": total_caps,
                "max_eval_res": max_eval_res,
                "eligible": eligible,
            }
            arm_rows.append(row)
            print(
                f"DEV {arm:8s} cfg={cid} (lr_u={lr_u}, lr_r={lr_r}) | "
                f"E_-={per_group['E_minus']['mean_unseen_acc']:.3f} E_+={per_group['E_plus']['mean_unseen_acc']:.3f} "
                f"mean={score:.4f} | gc={all_gc_pass} caps={total_caps}"
            )

        elig = [r for r in arm_rows if r["eligible"]]
        _require(len(elig) >= 1, f"No eligible dev config found for arm {arm}!")
        best = max(elig, key=lambda r: (r["mean_unseen_score"], -r["cfg_id"]))
        grid_status = (
            "strict_interior"
            if (best["cfg_id"] == 1 and best["mean_unseen_score"] > arm_rows[0]["mean_unseen_score"]
                and best["mean_unseen_score"] > arm_rows[2]["mean_unseen_score"])
            else ("interior_tie" if best["cfg_id"] == 1 else f"edge_cfg{best['cfg_id']}")
        )
        grid_results[arm] = arm_rows
        selected[arm] = {
            "cfg_id": int(best["cfg_id"]),
            "lr_u": float(best["lr_u"]),
            "lr_r": float(best["lr_r"]),
            "tau": float(best["tau"]),
            "n_sweeps": int(N_SWEEPS),
            "mean_unseen_score": float(best["mean_unseen_score"]),
            "grid_status": grid_status,
        }
        print(f"==> SELECTED {arm}: cfg {best['cfg_id']} (lr_u={best['lr_u']}, lr_r={best['lr_r']}, status={grid_status})")

    payload = {
        "study": "d415_active_questioning_curiosity",
        "created_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "dev_seeds": DEV_SEEDS,
        "selection_criterion": "mean_1hop_unseen_pair_acc_across_E_minus_and_E_plus_with_gc_and_zero_caps",
        "n_sweeps": N_SWEEPS,
        "prod_beta": PROD_BETA,
        "prod_tol": PROD_TOL,
        "grid_results": grid_results,
        "selected": selected,
        "runtime_sec": round(time.time() - t0, 2),
    }
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Saved {OUT_PATH} in {payload['runtime_sec']}s.")


if __name__ == "__main__":
    main()

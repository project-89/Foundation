"""
Unlocked Dev-Only Reproduction Wrapper (`reviews/run_dev_repro_c1.py`) for Opus 5.5 R2 `C1`.

Runs the locked `dev_sweep_d416` strictly on `DEV_SEEDS = [41601, 41602, 41603]` with output
redirected to `reviews/dev_repro_d416.json` (NEVER touching locked `dev_sweep_d416.json`!),
records every single dev gradcheck block's norms, errors, cosine, and pass flags, and compares
`parts_ab_dev_verification` and `grid_results` field-by-field against locked `dev_sweep_d416.json`.
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

STUDY_DIR = Path(__file__).resolve().parent.parent
REVIEWS_DIR = Path(__file__).resolve().parent
os.environ["NUMBA_CACHE_DIR"] = str(STUDY_DIR / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, str(STUDY_DIR))

import numpy as np  # noqa: E402

import dev_sweep_d416 as ds  # noqa: E402
from d416_lie_engine import EVAL_TOL, ThreeGeometryLieOscillatorBody, run_lie_gradcheck  # noqa: E402
from d416_tasks import (  # noqa: E402
    DEV_SEEDS,
    _require,
    make_e_minus_table,
    make_e_plus_table,
    make_task_split,
)


def _worker_dev_repro_job(job: tuple[str, int, float, float, float, str, int]) -> dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["NUMBA_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"

    arm, cid, lr_u, lr_r, tau, gname, seed = job
    T = make_e_minus_table()[0] if gname == "E_minus" else make_e_plus_table()[0]
    sp = make_task_split(T, gname, seed)
    tr = sp["train_pairs"]
    ho = sp["heldout_pairs"]
    y_tr = T[tr[:, 0], tr[:, 1]]
    y_ho = T[ho[:, 0], ho[:, 1]]

    m = ThreeGeometryLieOscillatorBody(arm, 32, seed=seed, tau=tau)
    gc_pass = True
    gc_logs: list[dict[str, Any]] = []
    for sw in range(1, ds.N_SWEEPS + 1):
        m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
        if seed == DEV_SEEDS[0] and sw == 50:
            gc_m = run_lie_gradcheck(
                m, "finite_beta_prod", f"dev_mid50_{gname}_{arm}_cfg{cid}",
                n_dirs=6, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
            )
            gc_logs.append(gc_m)
            if not gc_m["all_passed"]:
                gc_pass = False
    if seed == DEV_SEEDS[0]:
        gc_f = run_lie_gradcheck(
            m, "finite_beta_prod", f"dev_fin_{gname}_{arm}_cfg{cid}",
            n_dirs=6, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
        )
        gc_logs.append(gc_f)
        if not gc_f["all_passed"]:
            gc_pass = False

    tr_acc = float(np.mean(m.predict(tr[:, 0], tr[:, 1]) == y_tr))
    ho_acc = float(np.mean(m.predict(ho[:, 0], ho[:, 1]) == y_ho))
    return {
        "arm": arm,
        "cfg_id": int(cid),
        "group": gname,
        "seed": int(seed),
        "train_acc": tr_acc,
        "unseen_acc": ho_acc,
        "gc_pass": bool(gc_pass),
        "gc_logs": gc_logs,
        "caps": int(m.free_cap_hits + m.nudge_cap_hits),
        "max_eval_res": float(max(m.eval_res_log)) if m.eval_res_log else 0.0,
    }


def _compare_numeric(a: Any, b: Any, path: str, diffs: list[dict[str, Any]]) -> None:
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a.keys()) | set(b.keys())):
            if k in ("created_utc", "runtime_sec"):
                continue
            if k not in a or k not in b:
                diffs.append({"path": f"{path}.{k}", "locked": a.get(k), "repro": b.get(k)})
            else:
                _compare_numeric(a[k], b[k], f"{path}.{k}", diffs)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append({"path": path, "locked_len": len(a), "repro_len": len(b)})
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                _compare_numeric(x, y, f"{path}[{i}]", diffs)
    elif isinstance(a, bool) or isinstance(b, bool):
        if a != b:
            diffs.append({"path": path, "locked": a, "repro": b})
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if abs(float(a) - float(b)) > 0.0:
            diffs.append({"path": path, "locked": a, "repro": b, "abs_diff": abs(float(a) - float(b))})
    else:
        if a != b:
            diffs.append({"path": path, "locked": a, "repro": b})


def main() -> None:
    t0 = time.time()
    ab_repro = ds._run_parts_ab_dev_verification()

    _warm = ThreeGeometryLieOscillatorBody("Sp2_ch2", 32, seed=DEV_SEEDS[0], tau=ds.FIXED_TAU)
    _warm.relax(np.array([0, 1]), np.array([1, 2]), beta=0.0, max_steps=5)

    jobs: list[tuple[str, int, float, float, float, str, int]] = []
    for arm in ds.ARMS:
        for cfg in ds.LR_GRID:
            for gname in ("E_minus", "E_plus"):
                for s in DEV_SEEDS:
                    jobs.append((arm, int(cfg["cfg_id"]), float(cfg["lr_u"]), float(cfg["lr_r"]), float(cfg["tau"]), gname, int(s)))

    raw_map: dict[tuple[str, int, str, int], dict[str, Any]] = {}
    all_gc_logs: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=ds.MAX_WORKERS) as ex:
        for idx, res in enumerate(ex.map(_worker_dev_repro_job, jobs), start=1):
            raw_map[(res["arm"], res["cfg_id"], res["group"], res["seed"])] = res
            for gl in res["gc_logs"]:
                all_gc_logs.append({
                    "arm": res["arm"],
                    "cfg_id": res["cfg_id"],
                    "group": res["group"],
                    "checkpoint": gl["checkpoint"],
                    "all_passed": gl["all_passed"],
                    "U_tan": gl["blocks"]["U_tan"],
                    "R_tan": gl["blocks"]["R_tan"],
                })
            if idx % 12 == 0 or idx == len(jobs):
                print(f"[dev repro {idx:2d}/{len(jobs)}] elapsed={time.time() - t0:.1f}s", flush=True)

    grid_results: dict[str, list[dict[str, Any]]] = {}
    selected: dict[str, dict[str, Any]] = {}
    for arm in ds.ARMS:
        arm_rows = []
        for cfg in ds.LR_GRID:
            cid = int(cfg["cfg_id"])
            per_group: dict[str, Any] = {}
            all_gc_pass = True
            total_caps = 0
            max_eval_res = 0.0
            for gname in ("E_minus", "E_plus"):
                tr_accs, ho_accs = [], []
                for s in DEV_SEEDS:
                    r = raw_map[(arm, cid, gname, int(s))]
                    tr_accs.append(r["train_acc"])
                    ho_accs.append(r["unseen_acc"])
                    if not r["gc_pass"]:
                        all_gc_pass = False
                    total_caps += int(r["caps"])
                    max_eval_res = max(max_eval_res, float(r["max_eval_res"]))
                per_group[gname] = {
                    "mean_train_acc": float(np.mean(tr_accs)),
                    "mean_unseen_acc": float(np.mean(ho_accs)),
                    "seed_unseen_accs": [float(v) for v in ho_accs],
                }
            score = float(0.5 * (per_group["E_minus"]["mean_unseen_acc"] + per_group["E_plus"]["mean_unseen_acc"]))
            eligible = bool(all_gc_pass and total_caps == 0 and max_eval_res < EVAL_TOL)
            arm_rows.append({
                "cfg_id": cid,
                "lr_u": float(cfg["lr_u"]),
                "lr_r": float(cfg["lr_r"]),
                "tau": float(cfg["tau"]),
                "per_group": per_group,
                "mean_unseen_score": score,
                "all_gc_pass": all_gc_pass,
                "total_caps": total_caps,
                "max_eval_res": max_eval_res,
                "eligible": eligible,
            })
        elig = [r for r in arm_rows if r["eligible"]]
        _require(len(elig) >= 1, f"No eligible cfg for {arm}")
        best = max(elig, key=lambda r: (r["mean_unseen_score"], -r["cfg_id"]))
        cid_b = int(best["cfg_id"])
        is_int = (0 < cid_b < len(ds.LR_GRID) - 1)
        if is_int and best["mean_unseen_score"] > arm_rows[cid_b - 1]["mean_unseen_score"] and best["mean_unseen_score"] > arm_rows[cid_b + 1]["mean_unseen_score"]:
            gstat = "strict_interior"
        elif is_int:
            gstat = "interior_plateau"
        else:
            gstat = f"edge_cfg{cid_b}"
        grid_results[arm] = arm_rows
        selected[arm] = {
            "cfg_id": cid_b,
            "lr_u": float(best["lr_u"]),
            "lr_r": float(best["lr_r"]),
            "tau": float(best["tau"]),
            "n_sweeps": int(ds.N_SWEEPS),
            "mean_unseen_score": float(best["mean_unseen_score"]),
            "grid_status": gstat,
        }

    locked_dev = json.load(open(STUDY_DIR / "dev_sweep_d416.json"))
    diffs_ab: list[dict[str, Any]] = []
    diffs_grid: list[dict[str, Any]] = []
    diffs_sel: list[dict[str, Any]] = []
    _compare_numeric(locked_dev["parts_ab_dev_verification"], ab_repro, "parts_ab", diffs_ab)
    _compare_numeric(locked_dev["grid_results"], grid_results, "grid_results", diffs_grid)
    _compare_numeric(locked_dev["selected"], selected, "selected", diffs_sel)

    out_payload = {
        "repro_utc": ds.utc_now_iso(),
        "runtime_sec": round(time.time() - t0, 2),
        "dev_seeds": DEV_SEEDS,
        "parts_ab_bit_exact_match": len(diffs_ab) == 0,
        "parts_ab_diffs": diffs_ab,
        "grid_results_bit_exact_match": len(diffs_grid) == 0,
        "grid_results_diffs": diffs_grid,
        "selected_bit_exact_match": len(diffs_sel) == 0,
        "selected_diffs": diffs_sel,
        "repro_selected": selected,
        "locked_selected": locked_dev["selected"],
        "gradcheck_logs": all_gc_logs,
        "grid_results": grid_results,
    }
    out_p = REVIEWS_DIR / "dev_repro_d416.json"
    out_p.write_text(json.dumps(out_payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_p} in {out_payload['runtime_sec']}s")
    print(f"  parts_ab_bit_exact_match={out_payload['parts_ab_bit_exact_match']} (n_diffs={len(diffs_ab)})")
    print(f"  grid_results_bit_exact_match={out_payload['grid_results_bit_exact_match']} (n_diffs={len(diffs_grid)})")
    print(f"  selected_bit_exact_match={out_payload['selected_bit_exact_match']} (n_diffs={len(diffs_sel)})")
    for d in diffs_grid:
        print("  GRID DIFF:", d)
    for d in diffs_sel:
        print("  SEL  DIFF:", d)


if __name__ == "__main__":
    main()

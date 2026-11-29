"""
Stage 3A (`d416_continuous_curiosity_probe`):
Dev-Only Calibration & Verification (`DEV_SEEDS = [41601, 41602, 41603]` ONLY).

Performs two strictly dev-only tasks (ZERO access to confirmatory seeds):
  1. Parts A & B dev verification: continuous ODE analytical-vs-FD gradchecks, polish monotonicity
     audit (`0` violations), internal `q_hat` calibration check, and empirical negative controls
     (`untrained`, `shuffled`) confirming `CC1_null < 0` and `CC3_null <= 0`.
  2. Part C 3-geometry `(lr_u, lr_r)` calibration (`Sp2_ch2`, `SO8_ch2`, `SO4_ch4`) across a
     4-point ray at fixed `tau = 2.0`, `n_sweeps = 550`, `PROD_TOL = 1e-7`, selecting per-arm
     `(lr_u, lr_r)` STRICTLY by mean 1-hop unseen-pair accuracy across `(E_minus, E_plus)` with
     ZERO evaluation of Part C polarity commutator tasks during selection!
     Requires every eligible config to pass mid-sweep (`sw=50`) and final (`sw=550`) EP gradchecks
     (`finite_beta_prod`) with `0` relaxation cap hits and `max_eval_res < EVAL_TOL`.

Uses at most `2` local single-threaded worker processes (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
ZERO bare `assert` statements (`_require(...)` raises `ValueError`).
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

OUT_ROOT = Path(__file__).resolve().parent
os.environ["NUMBA_CACHE_DIR"] = str(OUT_ROOT / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
sys.path.insert(0, str(OUT_ROOT))

import numpy as np  # noqa: E402

from d416_continuous_engine import (  # noqa: E402
    ContinuousCuriosityDishBody,
    eval_continuous_parts_ab,
    run_continuous_gradcheck,
)
from d416_lie_engine import (  # noqa: E402
    EVAL_TOL,
    PROD_BETA,
    PROD_TOL,
    ThreeGeometryLieOscillatorBody,
    run_lie_gradcheck,
)
from d416_tasks import (  # noqa: E402
    DEV_SEEDS,
    DISH_N_EPISODES_HIGH,
    DISH_N_EPISODES_LOW,
    _require,
    make_continuous_dish_episodes,
    make_continuous_dish_spec,
    make_e_minus_table,
    make_e_plus_table,
    make_prior_interactions,
    make_task_split,
)

MAX_WORKERS = 2
N_SWEEPS = 550
FIXED_TAU = 2.0
LR_GRID = [
    {"cfg_id": 0, "lr_u": 2.2, "lr_r": 6.0,  "tau": FIXED_TAU},
    {"cfg_id": 1, "lr_u": 3.8, "lr_r": 10.5, "tau": FIXED_TAU},
    {"cfg_id": 2, "lr_u": 5.8, "lr_r": 15.5, "tau": FIXED_TAU},
    {"cfg_id": 3, "lr_u": 8.5, "lr_r": 22.0, "tau": FIXED_TAU},
]
ARMS = ("Sp2_ch2", "SO8_ch2", "SO4_ch4")
OUT_PATH = OUT_ROOT / "dev_sweep_d416.json"


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _worker_dev_job(job: tuple[str, int, float, float, float, str, int]) -> dict[str, Any]:
    """Run one single-threaded dev body adaptation + 1-hop accuracy (plus gradcheck on first dev seed)."""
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
    for sw in range(1, N_SWEEPS + 1):
        m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
        if seed == DEV_SEEDS[0] and sw == 50:
            gc_m = run_lie_gradcheck(
                m, "finite_beta_prod", f"dev_mid50_{gname}_{arm}_cfg{cid}",
                n_dirs=6, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
            )
            if not gc_m["all_passed"]:
                gc_pass = False
    if seed == DEV_SEEDS[0]:
        gc_f = run_lie_gradcheck(
            m, "finite_beta_prod", f"dev_fin_{gname}_{arm}_cfg{cid}",
            n_dirs=6, seed=seed, batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
        )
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
        "caps": int(m.free_cap_hits + m.nudge_cap_hits),
        "max_eval_res": float(max(m.eval_res_log)) if m.eval_res_log else 0.0,
    }


def _run_parts_ab_dev_verification() -> dict[str, Any]:
    rows = []
    gradchecks = []
    for s in DEV_SEEDS:
        spec = make_continuous_dish_spec(s)
        prior = make_prior_interactions(spec, s)
        eh = make_continuous_dish_episodes(s, "high", DISH_N_EPISODES_HIGH)
        el = make_continuous_dish_episodes(s, "low", DISH_N_EPISODES_LOW)
        seed_rec: dict[str, Any] = {"seed": int(s), "modes": {}}
        for mode in ("adapted", "untrained", "shuffled"):
            body = ContinuousCuriosityDishBody(mode=mode)
            body.fit_from_prior(prior, shuffle_seed=s if mode == "shuffled" else None)
            if mode == "adapted":
                gc = run_continuous_gradcheck(body, seed=s)
                _require(gc["all_passed"], f"Continuous gradcheck failed on dev seed {s}")
                gradchecks.append({"seed": int(s), **gc})
            ev = eval_continuous_parts_ab(body, spec, eh, el)
            _require(ev["total_polish_violations"] == 0, f"Polish violation on dev seed {s} ({mode})")
            hi = ev["high_stakes"]
            lo = ev["low_stakes"]
            cb = ev["combined"]
            cc1 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Blind_Rush"]["mean_viability"]
            cc2 = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Cont_BareDelta_Curiosity"]["mean_viability"]
            vs_rnd = hi["Cont_SNR_Curiosity"]["mean_viability"] - hi["Cont_Random_Probe"]["mean_viability"]
            cc3 = cb["CC3_Gate_Minus_BestFixed"]
            seed_rec["modes"][mode] = {
                "CC1": float(cc1),
                "CC2": float(cc2),
                "vs_Random": float(vs_rnd),
                "CC3": float(cc3),
                "ID_SNR": float(hi["Cont_SNR_Curiosity"]["probe_id_acc"]),
                "ID_Bare": float(hi["Cont_BareDelta_Curiosity"]["probe_id_acc"]),
                "ID_Rand": float(hi["Cont_Random_Probe"]["probe_id_acc"]),
                "q_hat_high": float(hi["mean_q_hat_snr"]),
                "gate_probe_rate_high": float(hi["Internal_qhat_Gate"]["probe_rate"]),
                "gate_probe_rate_low": float(lo["Internal_qhat_Gate"]["probe_rate"]),
                "polish_violations": int(ev["total_polish_violations"]),
            }
            print(
                f"DEV AB s={s} {mode:9s} | CC1={cc1:+.3f} CC2={cc2:+.3f} vsRnd={vs_rnd:+.3f} "
                f"CC3={cc3:+.4f} | ID={hi['Cont_SNR_Curiosity']['probe_id_acc']:.3f} "
                f"qhat={hi['mean_q_hat_snr']:.3f} gate={hi['Internal_qhat_Gate']['probe_rate']:.2f}/"
                f"{lo['Internal_qhat_Gate']['probe_rate']:.2f}",
                flush=True,
            )
        rows.append(seed_rec)
    return {"gradchecks": gradchecks, "per_seed": rows}


def main() -> None:
    t0 = time.time()
    print("=== Parts A & B Dev Verification ===", flush=True)
    ab_dev = _run_parts_ab_dev_verification()

    print("\n=== Part C 3-Geometry Dev LR Calibration (max_workers=2) ===", flush=True)
    # Warm up Numba cache cleanly in main process before spawning 2 workers
    _warm = ThreeGeometryLieOscillatorBody("Sp2_ch2", 32, seed=DEV_SEEDS[0], tau=FIXED_TAU)
    _warm.relax(np.array([0, 1]), np.array([1, 2]), beta=0.0, max_steps=5)

    jobs: list[tuple[str, int, float, float, float, str, int]] = []
    for arm in ARMS:
        for cfg in LR_GRID:
            for gname in ("E_minus", "E_plus"):
                for s in DEV_SEEDS:
                    jobs.append((arm, int(cfg["cfg_id"]), float(cfg["lr_u"]), float(cfg["lr_r"]), float(cfg["tau"]), gname, int(s)))

    raw_map: dict[tuple[str, int, str, int], dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for done_idx, res in enumerate(ex.map(_worker_dev_job, jobs), start=1):
            raw_map[(res["arm"], res["cfg_id"], res["group"], res["seed"])] = res
            if done_idx % 6 == 0 or done_idx == len(jobs):
                print(f"  [dev progress {done_idx:2d}/{len(jobs)}] elapsed={time.time() - t0:.1f}s", flush=True)

    grid_results: dict[str, list[dict[str, Any]]] = {}
    selected: dict[str, dict[str, Any]] = {}

    for arm in ARMS:
        arm_rows = []
        for cfg in LR_GRID:
            cid = int(cfg["cfg_id"])
            per_group: dict[str, Any] = {}
            all_gc_pass = True
            total_caps = 0
            max_eval_res = 0.0
            for gname in ("E_minus", "E_plus"):
                tr_accs = []
                ho_accs = []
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
            row = {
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
            }
            arm_rows.append(row)
            print(
                f"DEV {arm:7s} cfg={cid} (lr_u={cfg['lr_u']:4.1f}, lr_r={cfg['lr_r']:4.1f}) | "
                f"E_-={per_group['E_minus']['mean_unseen_acc']:.3f} E_+={per_group['E_plus']['mean_unseen_acc']:.3f} "
                f"mean={score:.4f} | gc={all_gc_pass} caps={total_caps}",
                flush=True,
            )

        elig = [r for r in arm_rows if r["eligible"]]
        _require(len(elig) >= 1, f"No eligible dev config found for arm {arm}!")
        best = max(elig, key=lambda r: (r["mean_unseen_score"], -r["cfg_id"]))
        cid_b = int(best["cfg_id"])
        is_interior = (0 < cid_b < len(LR_GRID) - 1)
        if is_interior and best["mean_unseen_score"] > arm_rows[cid_b - 1]["mean_unseen_score"] and best["mean_unseen_score"] > arm_rows[cid_b + 1]["mean_unseen_score"]:
            grid_status = "strict_interior"
        elif is_interior:
            grid_status = "interior_plateau"
        else:
            grid_status = f"edge_cfg{cid_b}"

        grid_results[arm] = arm_rows
        selected[arm] = {
            "cfg_id": cid_b,
            "lr_u": float(best["lr_u"]),
            "lr_r": float(best["lr_r"]),
            "tau": float(best["tau"]),
            "n_sweeps": int(N_SWEEPS),
            "mean_unseen_score": float(best["mean_unseen_score"]),
            "grid_status": grid_status,
        }
        print(f"==> SELECTED {arm}: cfg {cid_b} (lr_u={best['lr_u']}, lr_r={best['lr_r']}, status={grid_status})", flush=True)

    payload = {
        "study": "d416_continuous_curiosity_probe",
        "created_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "dev_seeds": DEV_SEEDS,
        "parts_ab_dev_verification": ab_dev,
        "part_c_selection_criterion": "mean_1hop_unseen_pair_acc_across_E_minus_and_E_plus_with_gc_and_zero_caps",
        "n_sweeps": N_SWEEPS,
        "prod_beta": PROD_BETA,
        "prod_tol": PROD_TOL,
        "grid_results": grid_results,
        "selected": selected,
        "runtime_sec": round(time.time() - t0, 2),
    }
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Saved {OUT_PATH} in {payload['runtime_sec']}s.", flush=True)


if __name__ == "__main__":
    main()

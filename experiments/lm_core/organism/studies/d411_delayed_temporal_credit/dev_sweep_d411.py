"""
Symmetric Dev Calibration Script for Wave 6 Track 6C (`d411_delayed_temporal_credit`).
Runs STRICTLY on dev seeds [101, 102, 103, 104, 105] (ZERO access to fresh seeds 601-620).

Symmetric Budget:
  - `EP_Elig`:  9 configs (3 lr x 3 gamma_e)
  - `EP_SR`:    9 configs (3 lr x 3 alpha_sr)
  - `BPTT_Ref`: 9 configs (3 lr x 3 val_coef)
  - Selection objective (identical across all 3 tuned arms):
      score = 0.5 * mean_dev_ho_acc(TaskA_d4) + 0.5 * mean_dev_joint_acc(TaskB)
  - Control arms (`EP_NoElig`, `EP_ShufElig`, `EP_Elig_TraceZero`) inherit the exact
    frozen hyperparameters of `EP_Elig`; `EP_NoElig` is additionally verified across all
    3 `lr` values to document that passive carry stays near chance regardless of step size.
  - Also profiles extended horizon probes (Delta=16, 32) and TaskB_long (Delta1=8, Delta2=8)
    on dev seeds 101-105 for runtime budgeting and mechanism validation.

Strictly 1 single-threaded CPU worker (`OMP_NUM_THREADS=1`, etc.).
Zero bare `assert` statements.
"""
from __future__ import annotations

import datetime
import json
import os
import platform
import sys
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

STUDY_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, STUDY_DIR)

import numba  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402

from oscillator_credit_engine import (  # noqa: E402
    ARM_PARAM_COUNTS,
    PROD_BETA,
    PROD_MAX_STEPS,
    PROD_TOL,
    run_arm_task_a,
    run_arm_task_b,
    run_temporal1_gradcheck,
    verify_bptt_gradcheck,
)
from temporal_credit_tasks import (  # noqa: E402
    _require,
    generate_task_a_dataset,
    generate_task_b_dataset,
    verify_action_code_geometry,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
N_TRAIN_A = 1600
N_EVAL_A = 200
N_TRAIN_B = 3000
N_EVAL_B = 200
T_ACT_FIXED = 0.50


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> None:
    t_start = time.time()
    print(f"[dev_sweep_d411] Starting symmetric dev calibration on seeds {DEV_SEEDS}", flush=True)

    geom = verify_action_code_geometry()
    t1_gc = run_temporal1_gradcheck(DEV_SEEDS[0])
    bptt_gc = verify_bptt_gradcheck(DEV_SEEDS[0])
    _require(t1_gc["pass"], "TEMPORAL-1 gradcheck failed in dev sweep")
    _require(bptt_gc["pass"], "BPTT gradcheck failed in dev sweep")

    # Pre-generate dev datasets once (shared identically across all arms and grid points)
    ds_a_map = {s: generate_task_a_dataset(s, delta=4, n_train=N_TRAIN_A, n_eval=N_EVAL_A) for s in DEV_SEEDS}
    ds_b_map = {s: generate_task_b_dataset(s, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=4, delta2=4) for s in DEV_SEEDS}

    # --- 1. EP_Elig (9 configs: 3 lr x 3 gamma_e) ---
    elig_grid = [
        {"lr": lr, "gamma_e": ge, "t_act": T_ACT_FIXED}
        for lr in [0.020, 0.030, 0.045]
        for ge in [0.75, 0.80, 0.85]
    ]
    elig_trials = []
    for cfg in elig_grid:
        a_scores, b_scores, b_h1, nc_rates = [], [], [], []
        for s in DEV_SEEDS:
            ra = run_arm_task_a("EP_Elig", ds_a_map[s], s, cfg)
            rb = run_arm_task_b("EP_Elig", ds_b_map[s], s, cfg)
            a_scores.append(ra["ho_acc"])
            b_scores.append(rb["joint_acc"])
            b_h1.append(rb["hop1_viable_acc"])
            nc_rates.append(0.5 * (ra["nonconv_rate"] + rb["nonconv_rate"]))
        mean_a = float(np.mean(a_scores))
        mean_b = float(np.mean(b_scores))
        comb = 0.5 * (mean_a + mean_b)
        rec = {
            "cfg": cfg,
            "mean_task_a_d4": mean_a,
            "mean_task_b_joint": mean_b,
            "mean_task_b_h1": float(np.mean(b_h1)),
            "combined_score": comb,
            "mean_nonconv_rate": float(np.mean(nc_rates)),
            "per_seed_a": a_scores,
            "per_seed_b": b_scores,
        }
        elig_trials.append(rec)
        print(f"  EP_Elig lr={cfg['lr']:.3f} ge={cfg['gamma_e']:.2f} -> A={mean_a:.3f} B={mean_b:.3f} (h1={rec['mean_task_b_h1']:.3f}) comb={comb:.3f} nc={100*rec['mean_nonconv_rate']:.2f}%", flush=True)
    best_elig = max(elig_trials, key=lambda r: r["combined_score"])
    best_ge = best_elig["cfg"]["gamma_e"]

    # --- 2. EP_SR (9 configs: 3 lr x 3 alpha_sr, same physical gamma_e = best_ge or 0.80) ---
    # Use gamma_e = 0.80 (center of physical decay grid) for symmetric independent tuning
    sr_grid = [
        {"lr": lr, "gamma_e": 0.80, "t_act": T_ACT_FIXED, "gamma_sr": 0.95, "alpha_sr_m": a_sr, "alpha_sr_r": a_sr}
        for lr in [0.020, 0.030, 0.045]
        for a_sr in [0.08, 0.14, 0.22]
    ]
    sr_trials = []
    for cfg in sr_grid:
        a_scores, b_scores, b_h1, nc_rates = [], [], [], []
        for s in DEV_SEEDS:
            ra = run_arm_task_a("EP_SR", ds_a_map[s], s, cfg)
            rb = run_arm_task_b("EP_SR", ds_b_map[s], s, cfg)
            a_scores.append(ra["ho_acc"])
            b_scores.append(rb["joint_acc"])
            b_h1.append(rb["hop1_viable_acc"])
            nc_rates.append(0.5 * (ra["nonconv_rate"] + rb["nonconv_rate"]))
        mean_a = float(np.mean(a_scores))
        mean_b = float(np.mean(b_scores))
        comb = 0.5 * (mean_a + mean_b)
        rec = {
            "cfg": cfg,
            "mean_task_a_d4": mean_a,
            "mean_task_b_joint": mean_b,
            "mean_task_b_h1": float(np.mean(b_h1)),
            "combined_score": comb,
            "mean_nonconv_rate": float(np.mean(nc_rates)),
            "per_seed_a": a_scores,
            "per_seed_b": b_scores,
        }
        sr_trials.append(rec)
        print(f"  EP_SR   lr={cfg['lr']:.3f} asr={cfg['alpha_sr_m']:.2f} -> A={mean_a:.3f} B={mean_b:.3f} (h1={rec['mean_task_b_h1']:.3f}) comb={comb:.3f} nc={100*rec['mean_nonconv_rate']:.2f}%", flush=True)
    best_sr = max(sr_trials, key=lambda r: r["combined_score"])

    # --- 3. BPTT_Ref (9 configs: 3 lr x 3 val_coef) ---
    bptt_grid = [
        {"lr": lr, "val_coef": vc, "grad_clip": 5.0}
        for lr in [0.015, 0.030, 0.050]
        for vc in [0.25, 0.50, 1.00]
    ]
    bptt_trials = []
    for cfg in bptt_grid:
        a_scores, b_scores, b_h1 = [], [], []
        for s in DEV_SEEDS:
            ra = run_arm_task_a("BPTT_Ref", ds_a_map[s], s, cfg)
            rb = run_arm_task_b("BPTT_Ref", ds_b_map[s], s, cfg)
            a_scores.append(ra["ho_acc"])
            b_scores.append(rb["joint_acc"])
            b_h1.append(rb["hop1_viable_acc"])
        mean_a = float(np.mean(a_scores))
        mean_b = float(np.mean(b_scores))
        comb = 0.5 * (mean_a + mean_b)
        rec = {
            "cfg": cfg,
            "mean_task_a_d4": mean_a,
            "mean_task_b_joint": mean_b,
            "mean_task_b_h1": float(np.mean(b_h1)),
            "combined_score": comb,
            "per_seed_a": a_scores,
            "per_seed_b": b_scores,
        }
        bptt_trials.append(rec)
        print(f"  BPTT    lr={cfg['lr']:.3f} vc={cfg['val_coef']:.2f} -> A={mean_a:.3f} B={mean_b:.3f} comb={comb:.3f}", flush=True)
    best_bptt = max(bptt_trials, key=lambda r: r["combined_score"])

    # --- 4. Verify EP_NoElig passive-carry control across all 3 lrs ---
    noelig_lr_check = []
    for lr in [0.020, 0.030, 0.045]:
        cfg = {"lr": lr, "gamma_e": best_ge, "t_act": T_ACT_FIXED}
        a_s = [run_arm_task_a("EP_NoElig", ds_a_map[s], s, cfg)["ho_acc"] for s in DEV_SEEDS]
        b_s = [run_arm_task_b("EP_NoElig", ds_b_map[s], s, cfg)["joint_acc"] for s in DEV_SEEDS]
        noelig_lr_check.append({
            "lr": lr,
            "mean_task_a_d4": float(np.mean(a_s)),
            "mean_task_b_joint": float(np.mean(b_s)),
        })
        print(f"  EP_NoElig check lr={lr:.3f} -> A={np.mean(a_s):.3f} B={np.mean(b_s):.3f}", flush=True)

    # --- 5. Profile 1 full seed (seed 101) including Delay Horizon (2,4,6,16,32) & TaskB_long (8,8) ---
    t_prof0 = time.time()
    prof_horizon = {}
    for d in [2, 4, 6, 16, 32]:
        ds_d = generate_task_a_dataset(101, delta=d, n_train=N_TRAIN_A, n_eval=N_EVAL_A)
        t_d0 = time.time()
        re = run_arm_task_a("EP_Elig", ds_d, 101, best_elig["cfg"])
        rz = run_arm_task_a("EP_Elig_TraceZero", ds_d, 101, best_elig["cfg"])
        rn = run_arm_task_a("EP_NoElig", ds_d, 101, best_elig["cfg"])
        prof_horizon[str(d)] = {
            "EP_Elig": re["ho_acc"],
            "EP_Elig_TraceZero": rz["ho_acc"],
            "EP_NoElig": rn["ho_acc"],
            "elapsed_sec": round(time.time() - t_d0, 2),
        }
        print(f"  Profile Horizon d={d:2d}: Elig={re['ho_acc']:.3f} TZ={rz['ho_acc']:.3f} NoElig={rn['ho_acc']:.3f} ({prof_horizon[str(d)]['elapsed_sec']}s)", flush=True)

    # Profile TaskB_long (Delta1=8, Delta2=8) across all 5 dev seeds
    t_bl0 = time.time()
    bl_sr, bl_elig, bl_no = [], [], []
    for s in DEV_SEEDS:
        ds_bl = generate_task_b_dataset(s, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=8, delta2=8)
        bl_sr.append(run_arm_task_b("EP_SR", ds_bl, s, best_sr["cfg"])["joint_acc"])
        bl_elig.append(run_arm_task_b("EP_Elig", ds_bl, s, best_elig["cfg"])["joint_acc"])
        bl_no.append(run_arm_task_b("EP_NoElig", ds_bl, s, best_elig["cfg"])["joint_acc"])
    prof_bl = {
        "delta1": 8,
        "delta2": 8,
        "EP_SR_mean": float(np.mean(bl_sr)),
        "EP_Elig_mean": float(np.mean(bl_elig)),
        "EP_NoElig_mean": float(np.mean(bl_no)),
        "EP_SR_per_seed": bl_sr,
        "EP_Elig_per_seed": bl_elig,
        "EP_NoElig_per_seed": bl_no,
        "elapsed_sec_5seeds": round(time.time() - t_bl0, 2),
    }
    print(f"  Profile TaskB_long (8,8) 5-seed: SR={prof_bl['EP_SR_mean']:.3f} Elig={prof_bl['EP_Elig_mean']:.3f} NoElig={prof_bl['EP_NoElig_mean']:.3f} ({prof_bl['elapsed_sec_5seeds']}s)", flush=True)

    frozen_arms = {
        "EP_Elig": best_elig["cfg"],
        "EP_SR": best_sr["cfg"],
        "EP_NoElig": dict(best_elig["cfg"]),
        "EP_ShufElig": dict(best_elig["cfg"]),
        "EP_Elig_TraceZero": dict(best_elig["cfg"]),
        "BPTT_Ref": best_bptt["cfg"],
    }

    payload = {
        "schema_version": "d411_dev_sweep_v1",
        "timestamp_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "numba": numba.__version__,
            "platform": platform.platform(),
        },
        "dev_seeds": DEV_SEEDS,
        "n_train_a": N_TRAIN_A,
        "n_eval_a": N_EVAL_A,
        "n_train_b": N_TRAIN_B,
        "n_eval_b": N_EVAL_B,
        "action_geometry": geom,
        "arm_param_counts": ARM_PARAM_COUNTS,
        "temporal1_gradcheck_dev101": t1_gc,
        "bptt_gradcheck_dev101": bptt_gc,
        "selection_criterion": "0.5 * mean_dev_ho_acc(TaskA_d4) + 0.5 * mean_dev_joint_acc(TaskB)",
        "symmetric_grid_size_per_tuned_arm": 9,
        "ep_elig_trials": elig_trials,
        "ep_sr_trials": sr_trials,
        "bptt_ref_trials": bptt_trials,
        "ep_noelig_lr_check": noelig_lr_check,
        "selected_frozen_arms": frozen_arms,
        "profile_horizon_seed101": prof_horizon,
        "profile_task_b_long_dev": prof_bl,
        "total_elapsed_sec": round(time.time() - t_start, 2),
    }

    out_path = os.path.join(STUDY_DIR, "dev_sweep_d411.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"[dev_sweep_d411] Saved {out_path} in {payload['total_elapsed_sec']}s", flush=True)
    print("[dev_sweep_d411] Selected frozen arms:", json.dumps(frozen_arms, indent=2), flush=True)


if __name__ == "__main__":
    main()

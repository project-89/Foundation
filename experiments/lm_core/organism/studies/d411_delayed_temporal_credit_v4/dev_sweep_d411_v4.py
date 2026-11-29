"""
Symmetric Dev Calibration Script (v4) for Wave 6 Track 6C (`d411_delayed_temporal_credit_v4`).
Runs STRICTLY on dev seeds [101, 102, 103, 104, 105] under the EXACT frozen v4 engine
and embeds the exact SHA-256 digests of `oscillator_credit_engine.py` and
`temporal_credit_tasks.py` directly inside `dev_sweep_d411_v4.json` (closing M7!).

Symmetric Budget (ZERO access to fresh seeds 641-660):
  - `EP_Elig`:  9 configs (3 lr x 3 gamma_e)
  - `EP_SR`:    9 configs (3 lr x 3 alpha_sr)
  - `BPTT_Ref`: 9 configs (3 lr x 3 val_coef)
  - Identical selection objective across all 3 tuned arms:
      score = 0.5 * mean_dev_ho_acc(TaskA_d4) + 0.5 * mean_dev_joint_acc(TaskB)
  - Control arms (`EP_NoElig`, `EP_LaggedElig`, `EP_Elig_TraceZero`) inherit the exact
    frozen hyperparameters of `EP_Elig`; `EP_NoElig` is additionally verified across all
    3 `lr` values.
  - Also validates policy-level revaluation in W across all 5 dev seeds and profiles full
    single-seed runtime to verify 20-seed confirmatory budget (~35-55 min on 1 CPU).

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
    T_ACT_PROD,
    evaluate_revaluation_suite,
    run_arm_task_a,
    run_arm_task_b,
    run_temporal1_gradcheck,
    verify_bptt_gradcheck,
)
from temporal_credit_tasks import (  # noqa: E402
    _require,
    file_sha256,
    generate_task_a_dataset,
    generate_task_b_dataset,
    verify_action_code_geometry,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
N_TRAIN_A = 1600
N_EVAL_A = 200
N_TRAIN_B = 3000
N_EVAL_B = 200


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> None:
    t_start = time.time()
    engine_path = os.path.join(STUDY_DIR, "oscillator_credit_engine.py")
    tasks_path = os.path.join(STUDY_DIR, "temporal_credit_tasks.py")
    engine_sha = file_sha256(engine_path)
    tasks_sha = file_sha256(tasks_path)

    print(
        f"[dev_sweep_d411_v4] Starting symmetric dev calibration on seeds {DEV_SEEDS} "
        f"(PROD_MAX_STEPS={PROD_MAX_STEPS}, engine_sha={engine_sha[:12]}...)",
        flush=True,
    )

    geom = verify_action_code_geometry()
    t1_gc = run_temporal1_gradcheck(DEV_SEEDS[0])
    bptt_gc = verify_bptt_gradcheck(DEV_SEEDS[0])
    _require(t1_gc["pass"], "TEMPORAL-1 O(beta^2) gradcheck failed in dev sweep")
    _require(bptt_gc["pass"], "BPTT gradcheck failed in dev sweep")

    ds_a_map = {s: generate_task_a_dataset(s, delta=4, n_train=N_TRAIN_A, n_eval=N_EVAL_A) for s in DEV_SEEDS}
    ds_b_map = {s: generate_task_b_dataset(s, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=4, delta2=4) for s in DEV_SEEDS}

    # --- 1. EP_Elig (9 configs: 3 lr x 3 gamma_e) ---
    elig_lr_grid = [0.020, 0.030, 0.045]
    elig_ge_grid = [0.75, 0.80, 0.85]
    elig_grid = [
        {"lr": lr, "gamma_e": ge, "t_act": T_ACT_PROD}
        for lr in elig_lr_grid
        for ge in elig_ge_grid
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
        print(
            f"  EP_Elig lr={cfg['lr']:.3f} ge={cfg['gamma_e']:.2f} -> "
            f"A={mean_a:.3f} B={mean_b:.3f} (h1={rec['mean_task_b_h1']:.3f}) "
            f"comb={comb:.3f} nc={100*rec['mean_nonconv_rate']:.3f}%",
            flush=True,
        )
    best_elig = max(elig_trials, key=lambda r: r["combined_score"])
    best_ge = best_elig["cfg"]["gamma_e"]

    # --- 2. EP_SR (9 configs: 3 lr x 3 alpha_sr, center physical gamma_e = 0.80) ---
    sr_lr_grid = [0.020, 0.030, 0.045]
    sr_alpha_grid = [0.08, 0.14, 0.22]
    sr_grid = [
        {"lr": lr, "gamma_e": 0.80, "t_act": T_ACT_PROD, "gamma_sr": 0.95, "alpha_sr_m": a_sr, "alpha_sr_r": a_sr}
        for lr in sr_lr_grid
        for a_sr in sr_alpha_grid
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
        print(
            f"  EP_SR   lr={cfg['lr']:.3f} asr={cfg['alpha_sr_m']:.2f} -> "
            f"A={mean_a:.3f} B={mean_b:.3f} (h1={rec['mean_task_b_h1']:.3f}) "
            f"comb={comb:.3f} nc={100*rec['mean_nonconv_rate']:.3f}%",
            flush=True,
        )
    best_sr = max(sr_trials, key=lambda r: r["combined_score"])

    # --- 3. BPTT_Ref (9 configs: 3 lr x 3 val_coef) ---
    bptt_lr_grid = [0.015, 0.030, 0.050]
    bptt_vc_grid = [0.25, 0.50, 1.00]
    bptt_grid = [
        {"lr": lr, "val_coef": vc, "grad_clip": 5.0}
        for lr in bptt_lr_grid
        for vc in bptt_vc_grid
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
    for lr in elig_lr_grid:
        cfg = {"lr": lr, "gamma_e": best_ge, "t_act": T_ACT_PROD}
        a_s = [run_arm_task_a("EP_NoElig", ds_a_map[s], s, cfg)["ho_acc"] for s in DEV_SEEDS]
        b_s = [run_arm_task_b("EP_NoElig", ds_b_map[s], s, cfg)["joint_acc"] for s in DEV_SEEDS]
        noelig_lr_check.append({
            "lr": lr,
            "mean_task_a_d4": float(np.mean(a_s)),
            "mean_task_b_joint": float(np.mean(b_s)),
        })
        print(f"  EP_NoElig check lr={lr:.3f} -> A={np.mean(a_s):.3f} B={np.mean(b_s):.3f}", flush=True)

    # --- 5. Validate Policy-Level & Critic-Level Revaluation across all 5 dev seeds ---
    dev_reval_rows = []
    for s in DEV_SEEDS:
        r_sr = run_arm_task_b("EP_SR", ds_b_map[s], s, best_sr["cfg"], return_state=True)
        r_no = run_arm_task_b("EP_TD_noSR", ds_b_map[s], s, best_sr["cfg"], return_state=True)
        r_lg = run_arm_task_b("EP_SR_LaggedCritic", ds_b_map[s], s, best_sr["cfg"], return_state=True)
        rev = evaluate_revaluation_suite(
            r_sr["_state"]["W_final"], r_sr["_state"]["M_sr"], r_sr["_state"]["w_r"],
            r_sr["_state"]["w_mf"], r_sr["_state"]["w_mf_q"],
            r_no["_state"]["W_final"], r_no["_state"]["w_r"],
            r_lg["_state"]["W_final"], r_lg["_state"]["M_sr"], r_lg["_state"]["w_r"],
            ds_b_map[s], s, best_sr["cfg"],
        )
        dev_reval_rows.append({"seed": s, "min_visits": r_sr["min_x0_u1_visits"], **rev})
        print(
            f"  Dev Reval seed={s} (min_vis={r_sr['min_x0_u1_visits']:2d}): "
            f"W_SR={rev['policy_w_sr_pre_new_viable_acc']:.3f}->{rev['policy_w_sr_post_new_viable_acc']:.3f} | "
            f"W_MFQ={rev['policy_w_mfq_post_new_viable_acc']:.3f} | "
            f"W_noSR={rev['policy_w_td_nosr_post_new_viable_acc']:.3f} | "
            f"W_PermM={rev['policy_w_permuted_m_post_new_viable_acc']:.3f} | "
            f"dV_SR={rev['v1_sr_reval_shift']:+.2f}",
            flush=True,
        )

    # --- 6. Profile Horizon & Delay-Equivalence on seed 101 ---
    prof_horizon = {}
    for d in [0, 2, 4, 6, 16, 32]:
        ds_d = generate_task_a_dataset(101, delta=d, n_train=N_TRAIN_A, n_eval=N_EVAL_A)
        t_d0 = time.time()
        re = run_arm_task_a("EP_Elig", ds_d, 101, best_elig["cfg"])
        prof_horizon[str(d)] = {"EP_Elig": re["ho_acc"], "nonconv_rate": re["nonconv_rate"], "elapsed_sec": round(time.time() - t_d0, 2)}
    ds_d0 = generate_task_a_dataset(101, delta=0, n_train=N_TRAIN_A, n_eval=N_EVAL_A)
    lr_eq = float(best_elig["cfg"]["lr"]) * (float(best_elig["cfg"]["gamma_e"]) ** 16)
    re_eq = run_arm_task_a("EP_Elig", ds_d0, 101, best_elig["cfg"], lr_override=lr_eq)
    prof_horizon["0_scaled_lr_g16"] = {"EP_Elig": re_eq["ho_acc"], "lr_eff": lr_eq}
    print(f"  Dev101 Horizon & Delay-Eq: d16={prof_horizon['16']['EP_Elig']:.3f} vs d0_scaled_lr={re_eq['ho_acc']:.3f}", flush=True)

    frozen_arms = {
        "EP_Elig": best_elig["cfg"],
        "EP_SR": best_sr["cfg"],
        "EP_NoElig": dict(best_elig["cfg"]),
        "EP_LaggedElig": dict(best_elig["cfg"]),
        "EP_Elig_TraceZero": dict(best_elig["cfg"]),
        "BPTT_Ref": best_bptt["cfg"],
    }

    payload = {
        "schema_version": "d411_dev_sweep_v4",
        "timestamp_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "engine_code_sha256": {
            "oscillator_credit_engine.py": engine_sha,
            "temporal_credit_tasks.py": tasks_sha,
        },
        "prod_settle_spec": {
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_max_steps": PROD_MAX_STEPS,
            "t_act_prod": T_ACT_PROD,
        },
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
        "grids": {
            "EP_Elig": {"lr": elig_lr_grid, "gamma_e": elig_ge_grid},
            "EP_SR": {"lr": sr_lr_grid, "alpha_sr": sr_alpha_grid},
            "BPTT_Ref": {"lr": bptt_lr_grid, "val_coef": bptt_vc_grid},
        },
        "ep_elig_trials": elig_trials,
        "ep_sr_trials": sr_trials,
        "bptt_ref_trials": bptt_trials,
        "ep_noelig_lr_check": noelig_lr_check,
        "dev_revaluation_validation": dev_reval_rows,
        "selected_frozen_arms": frozen_arms,
        "profile_horizon_seed101": prof_horizon,
        "total_elapsed_sec": round(time.time() - t_start, 2),
    }

    out_path = os.path.join(STUDY_DIR, "dev_sweep_d411_v4.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"[dev_sweep_d411_v4] Saved {out_path} in {payload['total_elapsed_sec']}s", flush=True)
    print("[dev_sweep_d411_v4] Selected frozen arms:", json.dumps(frozen_arms, indent=2), flush=True)


if __name__ == "__main__":
    main()

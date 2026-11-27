"""
Pre-Registered Confirmatory Runner (v3) for Wave 6 Track 6C (`d411_delayed_temporal_credit`):
  Claim `LM-TEMPORAL-CREDIT` — Rungs `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`.

Confirmatory Cohort v3 (Fresh Seeds 621-640, n = 20):
  - Strictly disjoint from symmetric dev calibration seeds (101-105) AND from
    archived Exploratory Cohort v2 (601-620, preserved in results_d411_v2_seeds601_620.json
    with full forensic accounting in AMENDMENT_v1_v2.json).
  - PREREG_LOCK.json (v3) hashes ALL study code INCLUDING generate_report.py,
    dev_sweep_d411.json, and AMENDMENT_v1_v2.json STRICTLY BEFORE any seed 621-640 runs.
  - Non-crashing TEMPORAL-1 gate (all 4 actions, T=0.50, both random-init W0 and trained W)
    so the pre-registered FALSIFIED branch is genuinely reachable.
  - Strictly 1 single-threaded CPU process (`OMP_NUM_THREADS=1`, etc.).
  - Zero bare `assert` statements; records `sys.flags.optimize` in lock and results JSON.
"""
from __future__ import annotations

import argparse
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
    ALPHA_ANCHOR,
    ARM_ORDER,
    ARM_PARAM_COUNTS,
    BRANCH_GUARD_RAD,
    GRADCHECK_BETA,
    GRADCHECK_COS_MIN,
    GRADCHECK_PROD_COS_MIN,
    GRADCHECK_REL_MAX,
    GRADCHECK_TOL,
    P_BODY,
    P_BPTT,
    P_SR_ORGAN,
    PROD_BETA,
    PROD_MAX_STEPS,
    PROD_TOL,
    T_ACT_PROD,
    W_DECAY,
    W_INIT_STD,
    W_MAX,
    measure_passive_carry_erasure,
    run_arm_task_a,
    run_arm_task_b,
    run_temporal1_gradcheck,
    verify_bptt_gradcheck,
)
from temporal_credit_tasks import (  # noqa: E402
    N_ACTIONS,
    N_HID,
    N_IN,
    N_OSC,
    N_OUT,
    TASK_A_N_CUES,
    TASK_A_SIGMA_IN,
    TASK_B_DELTA1,
    TASK_B_DELTA2,
    TASK_B_SIGMA_IN,
    _require,
    file_sha256,
    generate_task_a_dataset,
    generate_task_b_dataset,
    verify_action_code_geometry,
)

LOCK_PATH = os.path.join(STUDY_DIR, "PREREG_LOCK.json")
DEV_SWEEP_PATH = os.path.join(STUDY_DIR, "dev_sweep_d411.json")
AMEND_PATH = os.path.join(STUDY_DIR, "AMENDMENT_v1_v2.json")
RESULTS_PATH = os.path.join(STUDY_DIR, "results_d411.json")

DEV_SEEDS = [101, 102, 103, 104, 105]
ARCHIVED_V2_SEEDS = list(range(601, 621))
FRESH_SEEDS = list(range(621, 641))  # n = 20 brand-new confirmatory seeds (v3)
_require(len(set(DEV_SEEDS) & set(FRESH_SEEDS)) == 0, "Dev and fresh seeds must be disjoint")
_require(len(set(ARCHIVED_V2_SEEDS) & set(FRESH_SEEDS)) == 0, "Archived v2 and fresh v3 seeds must be disjoint")

PRIMARY_DELTAS = [2, 4, 6]
PASSIVE_PROBE_DELTAS = [1, 2, 4, 6]
FAILURE_BOUNDARY_DELTAS = [16, 32]
TASK_B_LONG_D1 = 8
TASK_B_LONG_D2 = 8
SENSITIVITY_SEEDS = [621, 622, 623]

N_TRAIN_A = 1600
N_EVAL_A = 200
N_TRAIN_B = 3000
N_EVAL_B = 200

# Lock ALL code files INCLUDING generate_report.py + dev calibration + forensic amendment
LOCKED_FILES = [
    "temporal_credit_tasks.py",
    "oscillator_credit_engine.py",
    "dev_sweep_d411.py",
    "run_d411_temporal_credit.py",
    "generate_report.py",
    "dev_sweep_d411.json",
    "AMENDMENT_v1_v2.json",
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def compute_locked_hashes() -> dict[str, str]:
    out = {}
    for fn in LOCKED_FILES:
        fullp = os.path.join(STUDY_DIR, fn)
        _require(os.path.isfile(fullp), f"Missing locked file: {fullp}")
        out[fn] = file_sha256(fullp)
    return out


def library_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "numba": numba.__version__,
        "platform": platform.platform(),
    }


def create_prereg_lock() -> None:
    _require(os.path.isfile(DEV_SWEEP_PATH), f"Missing {DEV_SWEEP_PATH}")
    _require(os.path.isfile(AMEND_PATH), f"Missing {AMEND_PATH}")
    with open(DEV_SWEEP_PATH, "r", encoding="utf-8") as f:
        dev = json.load(f)

    # Verify dev_sweep_d411.json used the exact 144-bond body (M7 check)
    _require(
        dev["arm_param_counts"]["EP_Elig"]["body_params"] == P_BODY,
        f"Dev sweep body_params {dev['arm_param_counts']['EP_Elig']['body_params']} != {P_BODY}",
    )

    frozen_arms = dict(dev["selected_frozen_arms"])
    for arm in ARM_ORDER + ["EP_Elig_TraceZero"]:
        _require(arm in frozen_arms, f"Missing frozen config for {arm}")

    # Derived diagnostic & ablation configs (strictly deterministic from frozen_arms)
    ep_sr_matched = dict(frozen_arms["EP_SR"])
    ep_sr_matched["gamma_e"] = float(frozen_arms["EP_Elig"]["gamma_e"])
    frozen_arms["EP_SR_matched_ge"] = ep_sr_matched

    frozen_arms["EP_NoElig_a0"] = dict(frozen_arms["EP_Elig"])
    frozen_arms["EP_Elig_Ungated"] = dict(frozen_arms["EP_Elig"])
    frozen_arms["EP_TD_noSR"] = dict(frozen_arms["EP_SR"])
    frozen_arms["EP_SR_ShufCritic"] = dict(frozen_arms["EP_SR"])

    ep_elig_g1 = dict(frozen_arms["EP_Elig"])
    ep_elig_g1["gamma_e"] = 1.0
    frozen_arms["EP_Elig_g1"] = ep_elig_g1

    ep_elig_g090 = dict(frozen_arms["EP_Elig"])
    ep_elig_g090["gamma_e"] = 0.90
    frozen_arms["EP_Elig_g090"] = ep_elig_g090

    # Verify v3 engine parity on dev seed 101 (recorded inside lock for M7 traceability)
    ds_a_dev101 = generate_task_a_dataset(101, delta=4, n_train=N_TRAIN_A, n_eval=N_EVAL_A)
    ds_b_dev101 = generate_task_b_dataset(101, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=4, delta2=4)
    dev101_v3_parity = {
        "task_a_d4_EP_Elig_v3": run_arm_task_a("EP_Elig", ds_a_dev101, 101, frozen_arms["EP_Elig"])["ho_acc"],
        "task_a_d4_EP_SR_v3": run_arm_task_a("EP_SR", ds_a_dev101, 101, frozen_arms["EP_SR"])["ho_acc"],
        "task_b_EP_Elig_v3": run_arm_task_b("EP_Elig", ds_b_dev101, 101, frozen_arms["EP_Elig"])["joint_acc"],
        "task_b_EP_SR_v3_once_decay": run_arm_task_b("EP_SR", ds_b_dev101, 101, frozen_arms["EP_SR"])["joint_acc"],
        "dev_sweep_v2_body_params_verified": int(dev["arm_param_counts"]["EP_Elig"]["body_params"]),
    }

    lock = {
        "schema_version": "d411_delayed_temporal_credit_prereg_v3",
        "claim_id": "LM-TEMPORAL-CREDIT",
        "rungs": ["TEMPORAL-1", "TEMPORAL-2", "TEMPORAL-3"],
        "cohort_role": "CONFIRMATORY_REPLICATION_V3_ZERO_DEVIATION",
        "prior_cohort_disposition": "Seeds 601-620 (results_d411_v2_seeds601_620.json) archived as Exploratory Cohort v2 per AMENDMENT_v1_v2.json.",
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "code_and_dev_sha256": compute_locked_hashes(),
        "dev_seeds": DEV_SEEDS,
        "archived_v2_seeds": ARCHIVED_V2_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "arms": ARM_ORDER,
        "diagnostic_and_ablation_arms": [
            "EP_Elig_TraceZero",
            "EP_NoElig_a0",
            "EP_Elig_Ungated",
            "EP_SR_matched_ge",
            "EP_TD_noSR",
            "EP_SR_ShufCritic",
            "EP_Elig_g1",
            "EP_Elig_g090",
        ],
        "arm_param_counts": ARM_PARAM_COUNTS,
        "dev101_v3_parity": dev101_v3_parity,
        "physical_body_spec": {
            "substrate": "Reciprocal U(1) Kuramoto / XY coupled-oscillator body + digital forward three-factor controller",
            "n_in": N_IN,
            "n_hid": N_HID,
            "n_out": N_OUT,
            "n_osc": N_OSC,
            "n_actions": N_ACTIONS,
            "p_body_reciprocal_bonds": P_BODY,
            "p_bptt_matched_params": P_BPTT,
            "p_sr_temporal_organ_params": P_SR_ORGAN,
            "alpha_anchor": ALPHA_ANCHOR,
            "w_init_std": W_INIT_STD,
            "w_max": W_MAX,
            "w_decay_once_per_episode": W_DECAY,
            "branch_guard_rad": BRANCH_GUARD_RAD,
            "t_act_prod": T_ACT_PROD,
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_max_steps": PROD_MAX_STEPS,
            "gradcheck_beta": GRADCHECK_BETA,
            "gradcheck_tol": GRADCHECK_TOL,
            "gradcheck_cos_min": GRADCHECK_COS_MIN,
            "gradcheck_rel_max": GRADCHECK_REL_MAX,
            "gradcheck_prod_cos_min": GRADCHECK_PROD_COS_MIN,
            "g_commit_disclosure": "g_commit is a harness-provided decision-timing gate (living_mind.json agency_gate port); distractor interference without gating is explicitly measured by EP_Elig_Ungated.",
            "bptt_framing": "EXPLICITLY NON-PHYSICAL RECURRENT REFERENCE (reverse-time trajectory tape + exact BPTT); NOT an organism claim and NOT a same-substrate ceiling (the same-substrate ceiling is EP_Elig at Delta=0).",
        },
        "task_specs": {
            "task_a": {
                "name": "Single-Commit Delayed Credit with Fast-Phase Erasure (TEMPORAL-2)",
                "n_cues": TASK_A_N_CUES,
                "n_actions": N_ACTIONS,
                "chance_acc": 1.0 / N_ACTIONS,
                "sigma_in_rad": TASK_A_SIGMA_IN,
                "n_train": N_TRAIN_A,
                "n_eval_heldout": N_EVAL_A,
                "primary_delta": 4,
                "horizon_deltas_primary": PRIMARY_DELTAS,
                "passive_probe_deltas": PASSIVE_PROBE_DELTAS,
                "trace_attenuation_boundary_deltas": FAILURE_BOUNDARY_DELTAS,
                "kappa_dose_response_grid": [0.0, 0.25, 0.50, 1.0],
            },
            "task_b": {
                "name": "Two-Hop Composed Delayed Credit Without Reverse Traversal (TEMPORAL-3)",
                "delta1": TASK_B_DELTA1,
                "delta2": TASK_B_DELTA2,
                "outcome_step_index": TASK_B_DELTA1 + TASK_B_DELTA2 + 2,
                "long_span_delta1": TASK_B_LONG_D1,
                "long_span_delta2": TASK_B_LONG_D2,
                "sigma_in_rad": TASK_B_SIGMA_IN,
                "n_train": N_TRAIN_B,
                "n_eval_heldout": N_EVAL_B,
                "chance_joint_acc": 0.125,
                "hop2_only_ceiling": 0.500,
                "optimal_joint_acc": 1.000,
            },
        },
        "frozen_arms": frozen_arms,
        "primary_inference": {
            "unit_of_analysis": "n=20 independent fresh confirmatory seeds (621-640); ZERO pseudo-replicated episode-level CIs",
            "confidence_intervals": "Seed-level Student-t 95% CI (df=19) plus deterministic percentile bootstrap (B=20000) and median/IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected 2^{n_nz} DP signed-rank permutation test with round(12) rational tie-rounding; scipy Wilcoxon (exact when tie-free, approx fallback logged) and exact two-sided sign test also logged",
            "multiplicity_control": "Holm-Bonferroni across the 4 pre-declared primary contrasts (TC1-TC4) at family-wise alpha=0.05 (strictly two-sided)",
            "secondary_multiplicity_control": "Benjamini-Hochberg (BH) and Benjamini-Yekutieli (BY) FDR across all pre-registered secondary contrasts, plus Leave-One-Seed-Out (LOO) robustness on TC1-TC4",
            "temporal1_gate": (
                "Non-crashing gate across ALL 20/20 fresh seeds (621-640) on random-init W0 across all 4 actions at T_act=0.50: "
                "centered two-phase EP matches exact FD gradients (direct cost and Boltzmann score) with min_cos >= 0.9999, "
                "max_rel <= 1e-3, production-tolerance non-stationary probe cos_prod >= 0.99, and operational Lean "
                "antisymmetric sin-trace symmetric update max_abs <= 1e-15 (vs reciprocal cos-EP L2 > 1e-3). "
                "Additionally logged on trained final W of EP_Elig for every seed."
            ),
            "preregistered_verdict_rule": (
                "TEMPORAL CREDIT CONFIRMED if TEMPORAL-1 exactness gate passes on 20/20 fresh seeds "
                "AND TC1, TC2, TC3, and TC4 ALL reject at Holm-Bonferroni alpha=0.05 (two-sided) in "
                "the predicted positive direction; PARTIAL SUPPORT if TEMPORAL-1 passes and a proper "
                "non-empty subset of TC1-TC4 rejects in the predicted direction with zero opposite-sign "
                "rejections; FALSIFIED if TEMPORAL-1 fails OR zero of TC1-TC4 reject in the predicted "
                "direction OR any primary contrast rejects significantly in the opposite direction."
            ),
            "primary_hypotheses": [
                {
                    "id": "TC1",
                    "name": "TEMPORAL-2 Commit-Slot Eligibility vs Outcome-Slot Passive-Carry Control (Task A, Delta=4)",
                    "formula": "ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_NoElig, TaskA_d4)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC2",
                    "name": "Magnitude-Matched Causal Credit Alignment Falsifier (Task A, Delta=4)",
                    "formula": "ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_ShufElig, TaskA_d4)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC3",
                    "name": "Two-Hop Delayed Credit Without Reverse Traversal vs Passive-Carry Control (Task B, 4+4)",
                    "formula": "joint_acc(EP_SR, TaskB) - joint_acc(EP_NoElig, TaskB)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC4",
                    "name": "Mid-Delay Causal Trace-Zeroing Intervention Across Delta in {2, 4, 6}",
                    "formula": "mean_{d in {2,4,6}} [ho_acc(EP_Elig, TaskA_d) - ho_acc(EP_Elig_TraceZero, TaskA_d)]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "Task A (Delta=4): EP_Elig - EP_NoElig_a0 (committed-action passive carry), EP_Elig - EP_Elig_Ungated (commit-gate isolation), EP_Elig_Ungated - EP_NoElig, EP_Elig_Delta0 - EP_Elig (same-substrate delay cost), EP_SR - EP_NoElig, EP_SR - EP_ShufElig, EP_Elig - EP_SR, and BPTT_Ref - EP_Elig (non-physical reference)",
            "Task A (Delta=4) mid-delay trace-scaling dose-response: kappa in {0.0, 0.25, 0.50, 1.0} (kappa=0.50 vs 0.0, kappa=1.0 vs 0.25)",
            "Task B (Delta1=4, Delta2=4) TEMPORAL-3 isolation suite: EP_SR - EP_ShufElig, EP_SR - EP_SR_ShufCritic (300-param null), EP_SR - EP_TD_noSR (M_sr isolation), EP_SR - EP_Elig, EP_SR_matched_ge - EP_Elig, EP_SR - EP_Elig_g1 (zero-decay Hop-1 step control), EP_Elig - EP_NoElig, BPTT_Ref - EP_SR, Hop-1 viability & Hop-2 conditional contrasts",
            "Task B Long-Span Dissociation (Delta1=8, Delta2=8): EP_SR - EP_Elig, EP_SR_matched_ge - EP_Elig, EP_SR - EP_TD_noSR, EP_SR - EP_Elig_g1, EP_SR - EP_NoElig, EP_Elig - EP_NoElig",
            "Non-tautological Dayan (1993) SR Revaluation Test: Hop-1 value shift Delta V_SR(z_1) vs model-free critic Delta V_MF(z_1) and vs M=I Delta V_noSR(z_1) after Hop-2-only reward-sign flip",
            "Delay-horizon individual contrasts at Delta=2, 4, 6 (EP_Elig vs EP_NoElig and vs TraceZero)",
            "Trace-attenuation boundary probes at Delta=16, 32 (gamma_e=0.75) plus Delta=32 recovery at gamma_e=0.90 and gamma_e=1.00 (EP_Elig_g090 - EP_Elig_g075, EP_Elig_g100 - EP_Elig_g075)",
            "Passive-carry erasure on trained final W (EP_Elig and EP_NoElig) across Delta in {1, 2, 4, 6}: probe(t=0) - probe(t=Delta) plus tdelta_phasor_std",
            "High-precision settling convergence sensitivity check (max_steps=5000 vs 1200) on seeds 621-623",
        ],
    }

    with open(LOCK_PATH, "w", encoding="utf-8") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK v3] Created {LOCK_PATH} at {lock['locked_at_utc']}", flush=True)
    for fn, digest in lock["code_and_dev_sha256"].items():
        print(f"  {digest}  {fn}", flush=True)


def verify_prereg_lock(stage: str) -> dict:
    _require(os.path.isfile(LOCK_PATH), f"[{stage}] Missing PREREG_LOCK.json at {LOCK_PATH}")
    with open(LOCK_PATH, "r", encoding="utf-8") as f:
        lock = json.load(f)
    current = compute_locked_hashes()
    locked = lock["code_and_dev_sha256"]
    _require(set(current.keys()) == set(locked.keys()), f"[{stage}] Locked file list mismatch")
    for fn, exp_h in locked.items():
        got_h = current[fn]
        _require(got_h == exp_h, f"[{stage}] SHA-256 mismatch for {fn}: expected {exp_h}, got {got_h}")
    return lock


def run_single_seed(seed: int, frozen_arms: dict) -> dict:
    t0 = time.time()

    # 1. TEMPORAL-1 gradcheck on random-init W0 (non-crashing, all 4 actions, T=0.50)
    t1_gc_init = run_temporal1_gradcheck(seed, W_override=None, label="random_init")

    # 2. Task A datasets across Delta = 0, 1, 2, 4, 6, 16, 32
    ds_a = {}
    for d in [0, 1] + PRIMARY_DELTAS + FAILURE_BOUNDARY_DELTAS:
        ds_a[d] = generate_task_a_dataset(seed, delta=d, n_train=N_TRAIN_A, n_eval=N_EVAL_A)

    # Task A primary (Delta = 4): all primary + diagnostic arms; keep trained W for M3 & M8 probes
    task_a_d4 = {}
    res_elig_d4 = run_arm_task_a("EP_Elig", ds_a[4], seed, frozen_arms["EP_Elig"], return_weights=True)
    W_elig_trained = res_elig_d4.pop("_W_final")
    task_a_d4["EP_Elig"] = res_elig_d4

    res_noelig_d4 = run_arm_task_a("EP_NoElig", ds_a[4], seed, frozen_arms["EP_NoElig"], return_weights=True)
    W_noelig_trained = res_noelig_d4.pop("_W_final")
    task_a_d4["EP_NoElig"] = res_noelig_d4

    for arm in ["EP_SR", "EP_NoElig_a0", "EP_ShufElig", "EP_Elig_TraceZero", "EP_Elig_Ungated", "BPTT_Ref"]:
        task_a_d4[arm] = run_arm_task_a(arm, ds_a[4], seed, frozen_arms[arm])

    # Mid-delay trace-scaling dose-response at Delta=4 (kappa = 0.25, 0.50; 0.0=TraceZero, 1.0=EP_Elig)
    task_a_d4["EP_Elig_Kappa025"] = run_arm_task_a(
        "EP_Elig_Kappa", ds_a[4], seed, frozen_arms["EP_Elig"], kappa_mid=0.25
    )
    task_a_d4["EP_Elig_Kappa050"] = run_arm_task_a(
        "EP_Elig_Kappa", ds_a[4], seed, frozen_arms["EP_Elig"], kappa_mid=0.50
    )

    # Same-substrate immediate-reward ceiling (Delta = 0, zero distractors)
    task_a_d0_elig = run_arm_task_a("EP_Elig", ds_a[0], seed, frozen_arms["EP_Elig"])

    # TEMPORAL-1 gradcheck on trained final W of EP_Elig (M8)
    t1_gc_trained = run_temporal1_gradcheck(seed, W_override=W_elig_trained, label="trained_EP_Elig_d4")

    # Passive-carry erasure probes on ACTUAL trained W (EP_Elig and EP_NoElig) across Delta in {1, 2, 4, 6} (M3)
    passive_probes_elig = {
        str(d): measure_passive_carry_erasure(ds_a[d], W_elig_trained, body_label="trained_EP_Elig")
        for d in PASSIVE_PROBE_DELTAS
    }
    passive_probes_noelig = {
        str(d): measure_passive_carry_erasure(ds_a[d], W_noelig_trained, body_label="trained_EP_NoElig")
        for d in PASSIVE_PROBE_DELTAS
    }

    # Task A delay-horizon scaling (Delta = 2, 4, 6)
    horizon_primary = {}
    for d in PRIMARY_DELTAS:
        if d == 4:
            horizon_primary["4"] = {
                arm: task_a_d4[arm]
                for arm in ["EP_Elig", "EP_Elig_TraceZero", "EP_NoElig", "BPTT_Ref"]
            }
        else:
            horizon_primary[str(d)] = {
                arm: run_arm_task_a(arm, ds_a[d], seed, frozen_arms[arm])
                for arm in ["EP_Elig", "EP_Elig_TraceZero", "EP_NoElig", "BPTT_Ref"]
            }

    # Trace-attenuation boundary probes (Delta = 16, 32) + gamma_e = 0.90, 1.00 recovery at Delta = 32 (M2)
    horizon_boundary = {
        "16": {
            "EP_Elig": run_arm_task_a("EP_Elig", ds_a[16], seed, frozen_arms["EP_Elig"]),
            "EP_NoElig": run_arm_task_a("EP_NoElig", ds_a[16], seed, frozen_arms["EP_NoElig"]),
        },
        "32": {
            "EP_Elig": run_arm_task_a("EP_Elig", ds_a[32], seed, frozen_arms["EP_Elig"]),
            "EP_NoElig": run_arm_task_a("EP_NoElig", ds_a[32], seed, frozen_arms["EP_NoElig"]),
            "EP_Elig_g090": run_arm_task_a("EP_Elig", ds_a[32], seed, frozen_arms["EP_Elig_g090"]),
            "EP_Elig_g100": run_arm_task_a("EP_Elig", ds_a[32], seed, frozen_arms["EP_Elig_g1"]),
        },
    }

    # 3. Task B (2-hop, Delta1=4, Delta2=4): all 5 primary + isolating TEMPORAL-3 controls (M4)
    ds_b = generate_task_b_dataset(
        seed, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=TASK_B_DELTA1, delta2=TASK_B_DELTA2
    )
    task_b = {}
    for arm in ARM_ORDER + ["EP_TD_noSR", "EP_SR_ShufCritic"]:
        task_b[arm] = run_arm_task_b(arm, ds_b, seed, frozen_arms[arm])
    task_b["EP_SR_matched_ge"] = run_arm_task_b("EP_SR", ds_b, seed, frozen_arms["EP_SR_matched_ge"])
    task_b["EP_Elig_g1"] = run_arm_task_b("EP_Elig", ds_b, seed, frozen_arms["EP_Elig_g1"])

    # 4. Task B Long-Span secondary dissociation probe (Delta1=8, Delta2=8)
    ds_bl = generate_task_b_dataset(
        seed, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=TASK_B_LONG_D1, delta2=TASK_B_LONG_D2
    )
    task_b_long = {
        arm: run_arm_task_b(arm, ds_bl, seed, frozen_arms[arm])
        for arm in ["EP_SR", "EP_TD_noSR", "EP_Elig", "EP_NoElig", "BPTT_Ref"]
    }
    task_b_long["EP_SR_matched_ge"] = run_arm_task_b("EP_SR", ds_bl, seed, frozen_arms["EP_SR_matched_ge"])
    task_b_long["EP_Elig_g1"] = run_arm_task_b("EP_Elig", ds_bl, seed, frozen_arms["EP_Elig_g1"])

    # 5. High-precision settle convergence sensitivity check (max_steps=5000) on seeds 621-623 (M8)
    max_steps_sens = None
    if seed in SENSITIVITY_SEEDS:
        max_steps_sens = {
            "max_steps": 5000,
            "task_a_d4_EP_Elig": run_arm_task_a(
                "EP_Elig", ds_a[4], seed, frozen_arms["EP_Elig"], max_steps_override=5000
            ),
            "task_b_EP_SR": run_arm_task_b(
                "EP_SR", ds_b, seed, frozen_arms["EP_SR"], max_steps_override=5000
            ),
        }

    elapsed = round(time.time() - t0, 2)
    return {
        "seed": int(seed),
        "elapsed_sec": elapsed,
        "temporal1_gradcheck_init": t1_gc_init,
        "temporal1_gradcheck_trained": t1_gc_trained,
        "passive_carry_probes_trained_elig": passive_probes_elig,
        "passive_carry_probes_trained_noelig": passive_probes_noelig,
        "task_a_d0_elig": task_a_d0_elig,
        "task_a_d4": task_a_d4,
        "horizon_primary": horizon_primary,
        "horizon_boundary": horizon_boundary,
        "task_b": task_b,
        "task_b_long": task_b_long,
        "max_steps_5000_sensitivity": max_steps_sens,
    }


def run_fresh() -> None:
    lock = verify_prereg_lock("START")
    locked_at = lock["locked_at_utc"]
    started_at = utc_now_iso()
    _require(locked_at <= started_at, f"Timestamp order violated: locked={locked_at} > started={started_at}")

    print(
        f"[run_d411 v3] PREREG_LOCK verified at START (locked={locked_at}, started={started_at}, "
        f"fresh_seeds={FRESH_SEEDS[0]}..{FRESH_SEEDS[-1]}, sys.flags.optimize={sys.flags.optimize})",
        flush=True,
    )
    geom = verify_action_code_geometry()
    bptt_gc = verify_bptt_gradcheck(FRESH_SEEDS[0])
    frozen_arms = lock["frozen_arms"]

    t_all = time.time()
    per_seed = {}
    for idx, s in enumerate(FRESH_SEEDS, 1):
        rec = run_single_seed(s, frozen_arms)
        per_seed[str(s)] = rec
        a4 = rec["task_a_d4"]
        tb = rec["task_b"]
        tbl = rec["task_b_long"]
        reval = tb["EP_SR"]["sr_reval_probe"]
        print(
            f"  [{idx:2d}/{len(FRESH_SEEDS)}] seed={s} ({rec['elapsed_sec']:5.1f}s) | "
            f"T1={'OK' if rec['temporal1_gradcheck_init']['pass'] else 'FAIL'} "
            f"A4: Elig={a4['EP_Elig']['ho_acc']:.3f} Ung={a4['EP_Elig_Ungated']['ho_acc']:.3f} "
            f"NoE={a4['EP_NoElig']['ho_acc']:.3f} NoEa0={a4['EP_NoElig_a0']['ho_acc']:.3f} "
            f"Shuf={a4['EP_ShufElig']['ho_acc']:.3f} | "
            f"B: SR={tb['EP_SR']['joint_acc']:.3f} TDnoSR={tb['EP_TD_noSR']['joint_acc']:.3f} "
            f"Elig={tb['EP_Elig']['joint_acc']:.3f} Eg1={tb['EP_Elig_g1']['joint_acc']:.3f} "
            f"ShufC={tb['EP_SR_ShufCritic']['joint_acc']:.3f} | "
            f"reval={reval['v1_sr_reval_shift']:+.2f} | "
            f"BL: SR={tbl['EP_SR']['joint_acc']:.3f} Elig={tbl['EP_Elig']['joint_acc']:.3f}",
            flush=True,
        )

    verify_prereg_lock("END")
    finished_at = utc_now_iso()
    _require(started_at <= finished_at, f"Timestamp order violated: started={started_at} > finished={finished_at}")

    payload = {
        "schema_version": "d411_delayed_temporal_credit_results_v3",
        "claim_id": "LM-TEMPORAL-CREDIT",
        "cohort_role": "CONFIRMATORY_REPLICATION_V3_ZERO_DEVIATION",
        "locked_at_utc": locked_at,
        "started_at_utc": started_at,
        "finished_at_utc": finished_at,
        "total_elapsed_sec": round(time.time() - t_all, 2),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "prereg_lock_sha256": file_sha256(LOCK_PATH),
        "code_and_dev_sha256_verified_start_and_end": lock["code_and_dev_sha256"],
        "fresh_seeds": FRESH_SEEDS,
        "frozen_arms": frozen_arms,
        "arm_param_counts": ARM_PARAM_COUNTS,
        "action_geometry": geom,
        "bptt_gradcheck_seed621": bptt_gc,
        "per_seed": per_seed,
    }

    tmp_path = RESULTS_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    os.replace(tmp_path, RESULTS_PATH)
    print(f"[run_d411 v3] Saved {RESULTS_PATH} ({payload['total_elapsed_sec']}s) — PREREG_LOCK verified END.", flush=True)


def run_determinism_check(seed: int) -> None:
    lock = verify_prereg_lock("DETERMINISM")
    rec = run_single_seed(seed, lock["frozen_arms"])
    rec_cmp = dict(rec)
    rec_cmp.pop("elapsed_sec", None)
    out_path = os.path.join(STUDY_DIR, f"determinism_seed{seed}_opt{sys.flags.optimize}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "seed": int(seed),
                "sys_flags_optimize": int(sys.flags.optimize),
                "prereg_lock_sha256": file_sha256(LOCK_PATH),
                "record": rec_cmp,
            },
            f,
            indent=2,
        )
    print(f"[run_d411 v3] Wrote determinism snapshot {out_path}", flush=True)


def main() -> None:
    p = argparse.ArgumentParser(description="Pre-registered v3 confirmatory runner for d411_delayed_temporal_credit")
    p.add_argument("--create-lock", action="store_true", help="Create PREREG_LOCK.json (v3) before fresh run")
    p.add_argument("--run-fresh", action="store_true", help="Execute locked confirmatory fresh seeds 621-640")
    p.add_argument("--check-determinism", action="store_true", help="Run single seed determinism snapshot")
    p.add_argument("--seed", type=int, default=621, help="Seed for --check-determinism")
    args = p.parse_args()

    n_modes = int(args.create_lock) + int(args.run_fresh) + int(args.check_determinism)
    _require(n_modes == 1, "Specify exactly one of --create-lock, --run-fresh, --check-determinism")
    if args.create_lock:
        create_prereg_lock()
    elif args.run_fresh:
        run_fresh()
    elif args.check_determinism:
        run_determinism_check(args.seed)


if __name__ == "__main__":
    main()

"""
Pre-Registered Confirmatory Runner (v4) for Wave 6 Track 6C (`d411_delayed_temporal_credit_v4`):
  Claim `LM-TEMPORAL-CREDIT` — Separate Per-Rung Verdicts for `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`.

Confirmatory Cohort v4 (Brand-New Disjoint Fresh Seeds 641-660, n = 20):
  - Strictly disjoint from dev seeds (101-105), archived v2 seeds (601-620), AND
    archived v3 seeds (621-640).
  - Explicit motivation from v3 (`d411_delayed_temporal_credit`): v3 passed TC1-TC4 (4/4)
    but triggered FALSIFIED on seed 627 alone under the brittle fixed-beta=0.002 rel<=1e-3
    bound despite cos=0.999995 and exact 4.09x O(beta^2) scaling (`ADDENDUM_v3_post_signoff.md`).
  - v4 upgrades closing ALL Opus 5.5 Round-2 Sign-Off items:
      1. Separate per-rung verdicts (`TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`) — no single
         monolithic flag vetoing unrelated rungs (N1).
      2. Exact O(beta^2) `TEMPORAL-1` scaling gate across beta in {0.004, 0.002, 0.001}
         for all 4 actions on random-init W0 and trained W (on real Task A cue), keeping the
         3 discriminating mutations and removing the structural `antisymmetric_scalar_debt`
         check from the empirical gate (M5(c), N1, N8).
      3. Production settle cap `PROD_MAX_STEPS = 5000` (slashing non-convergence to < 0.5%)
         plus `max_steps = 10000` sensitivity check on seeds 641-643 (N2).
      4. Fresh symmetric dev sweep (`dev_sweep_d411_v4.json`) run under the EXACT frozen v4
         engine with embedded engine SHA-256 verified at lock creation and report time (M7).
      5. Policy-level Dayan (1993) revaluation in physical body W (`TC5`, `TEMPORAL-3`):
         after Hop-2-only reward-sign flip (ZERO Hop-1->Hop-2 transitions, ZERO Hop-1 rewards)
         and identical 400-episode offline internal-critic-guided centered EP consolidation,
         evaluates held-out deterministic physical body W_reval (critic OFF) comparing
         `EP_SR` (learned action-conditioned M_SR[u]) vs matched-body non-zero-update-norm
         model-free `EP_MF_Q` (plus `EP_TD_noSR` and action-permuted `M_SR` controls) (N3, N4).
      6. Opus Round-2 delay-equivalence mechanistic test: `EP_Elig(Delta=0, lr * gamma_e^16)`
         vs `EP_Elig(Delta=16, lr)` sharing the exact same initial body W0 (N8).
      7. Hardened lock & progress logging (N7): refuses to overwrite an existing
         `PREREG_LOCK.json`, and appends each finished seed atomically with fsync to
         `results_d411_v4_progress.jsonl`.

Strictly 1 single-threaded CPU process (`OMP_NUM_THREADS=1`, etc.).
Zero bare `assert` statements; records `sys.flags.optimize` everywhere.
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
    GRADCHECK_BETAS,
    GRADCHECK_COS_MIN,
    GRADCHECK_MAX_STEPS,
    GRADCHECK_PROD_COS_MIN,
    GRADCHECK_RATIO_MAX,
    GRADCHECK_RATIO_MIN,
    GRADCHECK_REL_FLOOR,
    GRADCHECK_REL_MAX_FALLBACK,
    GRADCHECK_TOL,
    P_BODY,
    P_BPTT,
    P_SR_ORGAN_TASK_A,
    P_SR_ORGAN_TASK_B,
    PROD_BETA,
    PROD_MAX_STEPS,
    PROD_TOL,
    T_ACT_PROD,
    W_DECAY,
    W_INIT_STD,
    W_MAX,
    evaluate_revaluation_suite,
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
    N_REVAL_OFFLINE,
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
DEV_SWEEP_PATH = os.path.join(STUDY_DIR, "dev_sweep_d411_v4.json")
RESULTS_PATH = os.path.join(STUDY_DIR, "results_d411_v4.json")
PROGRESS_JSONL_PATH = os.path.join(STUDY_DIR, "results_d411_v4_progress.jsonl")

DEV_SEEDS = [101, 102, 103, 104, 105]
ARCHIVED_V2_SEEDS = list(range(601, 621))
ARCHIVED_V3_SEEDS = list(range(621, 641))
FRESH_SEEDS = list(range(641, 661))  # n = 20 brand-new confirmatory seeds (v4)
_require(len(set(DEV_SEEDS) & set(FRESH_SEEDS)) == 0, "Dev and fresh seeds must be disjoint")
_require(len(set(ARCHIVED_V2_SEEDS) & set(FRESH_SEEDS)) == 0, "Archived v2 and fresh v4 seeds must be disjoint")
_require(len(set(ARCHIVED_V3_SEEDS) & set(FRESH_SEEDS)) == 0, "Archived v3 and fresh v4 seeds must be disjoint")

PRIMARY_DELTAS = [2, 4, 6]
PASSIVE_PROBE_DELTAS = [1, 2, 4, 6]
FAILURE_BOUNDARY_DELTAS = [16, 32]
TASK_B_LONG_D1 = 8
TASK_B_LONG_D2 = 8
SENSITIVITY_SEEDS = [641, 642, 643]
SENSITIVITY_MAX_STEPS = 10000

N_TRAIN_A = 1600
N_EVAL_A = 200
N_TRAIN_B = 3000
N_EVAL_B = 200

LOCKED_FILES = [
    "temporal_credit_tasks.py",
    "oscillator_credit_engine.py",
    "dev_sweep_d411_v4.py",
    "run_d411_temporal_credit_v4.py",
    "generate_report.py",
    "dev_sweep_d411_v4.json",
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
    # N7 hardening: NEVER overwrite an existing lock!
    _require(
        not os.path.exists(LOCK_PATH),
        f"Refusing to overwrite existing PREREG_LOCK.json at {LOCK_PATH} (N7 immutability rule)",
    )
    _require(os.path.isfile(DEV_SWEEP_PATH), f"Missing {DEV_SWEEP_PATH}")
    with open(DEV_SWEEP_PATH, "r", encoding="utf-8") as f:
        dev = json.load(f)

    # M7 hardening: verify dev_sweep_d411_v4.json was generated under the EXACT current engine & tasks files!
    cur_hashes = compute_locked_hashes()
    dev_eng_hashes = dev.get("engine_code_sha256", {})
    for fn in ["oscillator_credit_engine.py", "temporal_credit_tasks.py"]:
        _require(
            dev_eng_hashes.get(fn) == cur_hashes[fn],
            f"M7 mismatch: dev_sweep_d411_v4.json {fn} SHA {dev_eng_hashes.get(fn)} != disk {cur_hashes[fn]}",
        )
    _require(
        dev["prod_settle_spec"]["prod_max_steps"] == PROD_MAX_STEPS,
        f"Dev sweep PROD_MAX_STEPS {dev['prod_settle_spec']['prod_max_steps']} != {PROD_MAX_STEPS}",
    )

    frozen_arms = dict(dev["selected_frozen_arms"])
    for arm in ARM_ORDER + ["EP_Elig_TraceZero"]:
        _require(arm in frozen_arms, f"Missing frozen config for {arm}")

    ep_sr_matched = dict(frozen_arms["EP_SR"])
    ep_sr_matched["gamma_e"] = float(frozen_arms["EP_Elig"]["gamma_e"])
    frozen_arms["EP_SR_matched_ge"] = ep_sr_matched

    frozen_arms["EP_NoElig_a0"] = dict(frozen_arms["EP_Elig"])
    frozen_arms["EP_Elig_Ungated"] = dict(frozen_arms["EP_Elig"])
    frozen_arms["EP_TD_noSR"] = dict(frozen_arms["EP_SR"])
    frozen_arms["EP_SR_LaggedCritic"] = dict(frozen_arms["EP_SR"])

    ep_elig_g1 = dict(frozen_arms["EP_Elig"])
    ep_elig_g1["gamma_e"] = 1.0
    frozen_arms["EP_Elig_g1"] = ep_elig_g1

    ep_elig_g090 = dict(frozen_arms["EP_Elig"])
    ep_elig_g090["gamma_e"] = 0.90
    frozen_arms["EP_Elig_g090"] = ep_elig_g090

    lock = {
        "schema_version": "d411_delayed_temporal_credit_prereg_v4",
        "claim_id": "LM-TEMPORAL-CREDIT",
        "rungs": ["TEMPORAL-1", "TEMPORAL-2", "TEMPORAL-3"],
        "cohort_role": "CONFIRMATORY_CLOSURE_V4_PER_RUNG_VERDICTS",
        "v3_motivation_disclosure": (
            "v3 (seeds 621-640) passed behavioral primaries TC1-TC4 (4/4, Holm p=7.63e-06) "
            "but triggered monolithic FALSIFIED on soft-Hessian seed 627 alone under the brittle "
            "fixed-beta=0.002 rel<=1e-3 gate despite cos=0.999995 and exact 4.09x O(beta^2) scaling "
            "(d411_delayed_temporal_credit/ADDENDUM_v3_post_signoff.md). v4 uses brand-new disjoint "
            "seeds 641-660, separate per-rung verdicts, exact O(beta^2) beta-scaling across "
            "{0.004, 0.002, 0.001}, PROD_MAX_STEPS=5000, fresh engine-hashed dev sweep, and a "
            "policy-level Dayan (1993) revaluation primary TC5 in physical body W."
        ),
        "locked_at_utc": utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "library_versions": library_versions(),
        "code_and_dev_sha256": cur_hashes,
        "dev_sweep_embedded_engine_sha256_verified": True,
        "dev_seeds": DEV_SEEDS,
        "archived_v2_seeds": ARCHIVED_V2_SEEDS,
        "archived_v3_seeds": ARCHIVED_V3_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "arms": ARM_ORDER,
        "diagnostic_and_ablation_arms": [
            "EP_Elig_TraceZero",
            "EP_NoElig_a0",
            "EP_Elig_Ungated",
            "EP_SR_matched_ge",
            "EP_TD_noSR",
            "EP_SR_LaggedCritic",
            "EP_Elig_g1",
            "EP_Elig_g090",
        ],
        "arm_param_counts": ARM_PARAM_COUNTS,
        "physical_body_spec": {
            "substrate": "Reciprocal U(1) Kuramoto / XY coupled-oscillator body + digital forward three-factor controller",
            "n_in": N_IN,
            "n_hid": N_HID,
            "n_out": N_OUT,
            "n_osc": N_OSC,
            "n_actions": N_ACTIONS,
            "p_body_reciprocal_bonds": P_BODY,
            "p_bptt_matched_params": P_BPTT,
            "p_sr_temporal_organ_params_task_a": P_SR_ORGAN_TASK_A,
            "p_sr_temporal_organ_params_task_b": P_SR_ORGAN_TASK_B,
            "alpha_anchor": ALPHA_ANCHOR,
            "w_init_std": W_INIT_STD,
            "w_max": W_MAX,
            "w_decay_once_per_episode": W_DECAY,
            "branch_guard_rad": BRANCH_GUARD_RAD,
            "t_act_prod": T_ACT_PROD,
            "prod_beta": PROD_BETA,
            "prod_tol": PROD_TOL,
            "prod_max_steps": PROD_MAX_STEPS,
            "sensitivity_max_steps": SENSITIVITY_MAX_STEPS,
            "gradcheck_betas": list(GRADCHECK_BETAS),
            "gradcheck_tol": GRADCHECK_TOL,
            "gradcheck_max_steps": GRADCHECK_MAX_STEPS,
            "gradcheck_cos_min": GRADCHECK_COS_MIN,
            "gradcheck_rel_floor": GRADCHECK_REL_FLOOR,
            "gradcheck_rel_max_fallback": GRADCHECK_REL_MAX_FALLBACK,
            "gradcheck_ratio_window": [GRADCHECK_RATIO_MIN, GRADCHECK_RATIO_MAX],
            "gradcheck_prod_cos_min": GRADCHECK_PROD_COS_MIN,
            "g_commit_and_hop2_timing_disclosure": (
                "Both the commit-slot timing gate g_commit (Task A & B) and the Hop-2 TD update event "
                "timing (Task B) are harness-provided timing ports; distractor interference without "
                "commit gating is explicitly measured by EP_Elig_Ungated (which writes centered EP "
                "contrasts on the commit slot and every distractor settle, skipping only the blank outcome slot)."
            ),
            "eval_reset_disclosure": (
                "Held-out evaluation resets theta_ev = 0 at the start of every episode (eliminating "
                "sequential episode-order carry). Task A evaluates commit-slot readout without subsequent "
                "distractors; Task B runs Gap-1 distractors between Hop 1 and Hop 2 during held-out evaluation."
            ),
            "structural_symmetry_note": (
                "Reciprocal coupling symmetry W[i,j] = W[j,i] holds identically by construction in "
                "_apply_bond_update_nb and is intentionally excluded from the empirical TEMPORAL-1 gate (M5(c))."
            ),
            "bptt_framing": (
                "EXPLICITLY NON-PHYSICAL RECURRENT REFERENCE (reverse-time trajectory tape + exact BPTT); "
                "NOT an organism claim and NOT a same-substrate ceiling (same-substrate ceiling is EP_Elig at Delta=0)."
            ),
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
                "shared_w0_across_deltas": True,
            },
            "task_b": {
                "name": "Two-Hop Composed Delayed Credit & Policy-Level Revaluation in W (TEMPORAL-3)",
                "delta1": TASK_B_DELTA1,
                "delta2": TASK_B_DELTA2,
                "outcome_step_index": TASK_B_DELTA1 + TASK_B_DELTA2 + 2,
                "long_span_delta1": TASK_B_LONG_D1,
                "long_span_delta2": TASK_B_LONG_D2,
                "sigma_in_rad": TASK_B_SIGMA_IN,
                "n_train": N_TRAIN_B,
                "n_eval_heldout": N_EVAL_B,
                "n_reval_offline_hop1": N_REVAL_OFFLINE,
                "chance_joint_acc": 0.125,
                "hop2_only_ceiling": 0.500,
                "optimal_joint_acc": 1.000,
            },
        },
        "frozen_arms": frozen_arms,
        "primary_inference": {
            "unit_of_analysis": "n=20 independent fresh confirmatory seeds (641-660); ZERO pseudo-replicated episode-level CIs",
            "confidence_intervals": "Seed-level Student-t 95% CI (df=19) plus deterministic percentile bootstrap (B=20000) and median/IQR",
            "primary_test": "Exact TWO-SIDED tie-corrected 2^{n_nz} DP signed-rank permutation test with round(12) rational tie-rounding; scipy Wilcoxon (exact when tie-free, approx fallback logged) and exact two-sided sign test also logged",
            "multiplicity_control": "Global Holm-Bonferroni across ALL 5 pre-declared primary contrasts (TC1-TC5, m=5) at family-wise alpha=0.05 (strictly two-sided)",
            "secondary_multiplicity_control": "Benjamini-Hochberg (BH) and Benjamini-Yekutieli (BY) FDR across all pre-registered secondary contrasts, plus Leave-One-Seed-Out (LOO) robustness on TC1-TC5",
            "per_rung_verdict_rules": {
                "TEMPORAL-1": (
                    "CONFIRMED iff ALL 20/20 fresh seeds (641-660) pass the random-init W0 O(beta^2) gate "
                    "across all 4 actions at T_act=0.50 and beta in {0.004, 0.002, 0.001}: "
                    "(i) free settle, all FD settles, and all nudged settles converge to tol=1e-12 within 35000 steps; "
                    "(ii) for BOTH direct cost C_a(theta*) and Boltzmann score log P(a|theta*) across all 4 actions, "
                    "cos(beta=0.001) >= 0.9999 AND [if rel_err(0.002) > 1e-4 then rel_err(0.001) < rel_err(0.002) < rel_err(0.004) "
                    "and rel_err(0.002)/rel_err(0.001) in [3.2, 5.0], else rel_err(0.001) <= 1e-3]; "
                    "(iii) production-tolerance non-stationary probe (tol=1e-5, max_steps=5000, beta=0.002) cos_prod >= 0.99; "
                    "(iv) all 3 discriminating mutations (uncentered, wrong-action, permuted-bonds) break parity (cos < 0.99). "
                    "Otherwise FALSIFIED. Identical check is ALSO executed and reported on trained final W (EP_Elig d=4) on a real held-out Task A cue."
                ),
                "TEMPORAL-2": (
                    "CONFIRMED iff TC1, TC2, and TC4 ALL reject at global Holm-Bonferroni alpha=0.05 (two-sided, m=5) "
                    "in the predicted positive direction with zero opposite-sign rejections among {TC1, TC2, TC4}; "
                    "PARTIAL SUPPORT iff a proper non-empty subset rejects in + with zero opposite-sign rejections; "
                    "FALSIFIED otherwise."
                ),
                "TEMPORAL-3": (
                    "CONFIRMED iff BOTH TC3 (two-hop forward credit vs passive carry) AND TC5 (M_SR-necessary policy-level "
                    "revaluation in physical body W with critic OFF at eval) reject at global Holm-Bonferroni alpha=0.05 "
                    "(two-sided, m=5) in the predicted positive direction with zero opposite-sign rejections among {TC3, TC5}; "
                    "PARTIAL SUPPORT iff exactly one of {TC3, TC5} rejects in + with zero opposite-sign rejections; "
                    "FALSIFIED otherwise."
                ),
            },
            "primary_hypotheses": [
                {
                    "id": "TC1",
                    "rung": "TEMPORAL-2",
                    "name": "Commit-Slot Eligibility vs Outcome-Slot Passive-Carry Control (Task A, Delta=4)",
                    "formula": "ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_NoElig, TaskA_d4)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC2",
                    "rung": "TEMPORAL-2",
                    "name": "Magnitude-Matched 5-Episode Lagged-Outcome Causal Alignment Falsifier (Task A, Delta=4)",
                    "formula": "ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_LaggedElig, TaskA_d4)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC3",
                    "rung": "TEMPORAL-3",
                    "name": "Two-Hop Forward Delayed Credit Without Reverse Traversal vs Passive Carry (Task B, 4+4)",
                    "formula": "joint_acc(EP_SR, TaskB) - joint_acc(EP_NoElig, TaskB)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC4",
                    "rung": "TEMPORAL-2",
                    "name": "Mid-Delay Causal Trace-Zeroing Intervention Across Delta in {2, 4, 6} (kappa=0)",
                    "formula": "mean_{d in {2,4,6}} [ho_acc(EP_Elig, TaskA_d) - ho_acc(EP_Elig_TraceZero, TaskA_d)]",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
                {
                    "id": "TC5",
                    "rung": "TEMPORAL-3",
                    "name": "Policy-Level Dayan (1993) Revaluation in Physical Body W (Critic OFF at Eval): EP_SR vs Matched-Body Non-Zero-Update Model-Free EP_MF_Q",
                    "formula": "policy_w_post_new_viable_acc(EP_SR) - policy_w_post_new_viable_acc(EP_MF_Q)",
                    "predicted_sign": "+",
                    "primary_sidedness": "two-sided",
                },
            ],
        },
        "secondary_prespecified_analyses": [
            "Task A (Delta=4): EP_Elig - EP_NoElig_a0, EP_Elig - EP_Elig_Ungated, EP_Elig_Ungated - EP_NoElig, same-body Delay Cost EP_Elig(d=0) - EP_Elig(d=4), EP_SR vs controls, BPTT_Ref - EP_Elig, kappa dose-response {0, 0.25, 0.50, 1.0}",
            "Opus Round-2 Delay-Equivalence Mechanistic Test (shared W0): EP_Elig(Delta=0, lr * gamma_e^16) - EP_Elig(Delta=16, lr)",
            "Task B (4+4) TEMPORAL-3 isolation: EP_SR vs EP_LaggedElig, EP_SR_LaggedCritic (732-param null), EP_TD_noSR (M=I), EP_Elig, EP_SR_matched_ge, EP_Elig_g1, EP_NoElig, BPTT_Ref, Hop-1 viability & Hop-2 conditional contrasts",
            "Task B Long-Span (8+8): EP_SR vs EP_Elig, EP_SR_matched_ge vs EP_Elig, EP_SR vs EP_TD_noSR, EP_SR vs EP_Elig_g1, EP_SR vs EP_NoElig",
            "Policy-Level Revaluation Controls in W (critic OFF at eval): EP_SR vs EP_TD_noSR (M=I), EP_SR vs EP_SR_PermutedM (732-param norm-matched action-permuted M_SR null), EP_SR within-body switch gain (post - pre), plus zero-shot critic-gated choice (Q_SR vs Q_MF) and critic-level Dayan (1993) value shift (Delta V_SR vs V_MF and V_noSR)",
            "Delay-horizon individual contrasts (Delta=2, 4, 6) & trace-attenuation boundary (Delta=16, 32; gamma_e in {0.75, 0.90, 1.00})",
            "Passive-carry erasure on trained final W (EP_Elig and EP_NoElig) across Delta in {1, 2, 4, 6}",
            "Ultra-high-precision settling convergence sensitivity (max_steps=10000 vs 5000) on seeds 641-643",
        ],
    }

    with open(LOCK_PATH, "w", encoding="utf-8") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK v4] Created {LOCK_PATH} at {lock['locked_at_utc']}", flush=True)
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

    # 1. TEMPORAL-1 O(beta^2) scaling gradcheck on random-init W0 (all 4 actions, T=0.50)
    t1_gc_init = run_temporal1_gradcheck(seed, W_override=None, phi_in_override=None, label="random_init")

    # 2. Task A datasets across Delta = 0, 1, 2, 4, 6, 16, 32
    ds_a = {}
    for d in [0, 1] + PRIMARY_DELTAS + FAILURE_BOUNDARY_DELTAS:
        ds_a[d] = generate_task_a_dataset(seed, delta=d, n_train=N_TRAIN_A, n_eval=N_EVAL_A)

    # Task A primary (Delta = 4)
    task_a_d4 = {}
    res_elig_d4 = run_arm_task_a("EP_Elig", ds_a[4], seed, frozen_arms["EP_Elig"], return_weights=True)
    W_elig_trained = res_elig_d4.pop("_W_final")
    task_a_d4["EP_Elig"] = res_elig_d4

    res_noelig_d4 = run_arm_task_a("EP_NoElig", ds_a[4], seed, frozen_arms["EP_NoElig"], return_weights=True)
    W_noelig_trained = res_noelig_d4.pop("_W_final")
    task_a_d4["EP_NoElig"] = res_noelig_d4

    for arm in ["EP_SR", "EP_NoElig_a0", "EP_LaggedElig", "EP_Elig_TraceZero", "EP_Elig_Ungated", "BPTT_Ref"]:
        task_a_d4[arm] = run_arm_task_a(arm, ds_a[4], seed, frozen_arms[arm])

    task_a_d4["EP_Elig_Kappa025"] = run_arm_task_a(
        "EP_Elig_Kappa", ds_a[4], seed, frozen_arms["EP_Elig"], kappa_mid=0.25
    )
    task_a_d4["EP_Elig_Kappa050"] = run_arm_task_a(
        "EP_Elig_Kappa", ds_a[4], seed, frozen_arms["EP_Elig"], kappa_mid=0.50
    )

    # Same-body immediate-reward ceiling (Delta = 0) + Opus Round-2 delay-equivalence test (lr * gamma_e^16)
    task_a_d0_elig = run_arm_task_a("EP_Elig", ds_a[0], seed, frozen_arms["EP_Elig"])
    ge_frozen = float(frozen_arms["EP_Elig"]["gamma_e"])
    lr_eq_d16 = float(frozen_arms["EP_Elig"]["lr"]) * (ge_frozen ** 16)
    task_a_d0_scaled_lr = run_arm_task_a(
        "EP_Elig", ds_a[0], seed, frozen_arms["EP_Elig"], lr_override=lr_eq_d16
    )

    # TEMPORAL-1 O(beta^2) gradcheck on trained final W of EP_Elig using a real held-out Task A cue (N8 fix!)
    t1_gc_trained = run_temporal1_gradcheck(
        seed,
        W_override=W_elig_trained,
        phi_in_override=ds_a[4]["heldout"]["cue_phases"][0],
        label="trained_EP_Elig_d4_task_cue",
    )

    # Passive-carry erasure probes on ACTUAL trained W across Delta in {1, 2, 4, 6}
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

    # Trace-attenuation boundary probes (Delta = 16, 32) + gamma_e = 0.90, 1.00 recovery at Delta = 32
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

    # 3. Task B (2-hop, Delta1=4, Delta2=4) + Policy-Level & Critic-Level Revaluation Suite
    ds_b = generate_task_b_dataset(
        seed, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=TASK_B_DELTA1, delta2=TASK_B_DELTA2
    )
    task_b = {}
    res_b_sr = run_arm_task_b("EP_SR", ds_b, seed, frozen_arms["EP_SR"], return_state=True)
    st_sr = res_b_sr.pop("_state")
    task_b["EP_SR"] = res_b_sr

    res_b_nosr = run_arm_task_b("EP_TD_noSR", ds_b, seed, frozen_arms["EP_TD_noSR"], return_state=True)
    st_nosr = res_b_nosr.pop("_state")
    task_b["EP_TD_noSR"] = res_b_nosr

    res_b_lag = run_arm_task_b("EP_SR_LaggedCritic", ds_b, seed, frozen_arms["EP_SR_LaggedCritic"], return_state=True)
    st_lag = res_b_lag.pop("_state")
    task_b["EP_SR_LaggedCritic"] = res_b_lag

    for arm in ["EP_Elig", "EP_NoElig", "EP_LaggedElig", "BPTT_Ref"]:
        task_b[arm] = run_arm_task_b(arm, ds_b, seed, frozen_arms[arm])
    if frozen_arms["EP_SR_matched_ge"] == frozen_arms["EP_SR"]:
        task_b["EP_SR_matched_ge"] = dict(task_b["EP_SR"])
    else:
        task_b["EP_SR_matched_ge"] = run_arm_task_b("EP_SR", ds_b, seed, frozen_arms["EP_SR_matched_ge"])
    task_b["EP_Elig_g1"] = run_arm_task_b("EP_Elig", ds_b, seed, frozen_arms["EP_Elig_g1"])

    reval_suite = evaluate_revaluation_suite(
        st_sr["W_final"], st_sr["M_sr"], st_sr["w_r"], st_sr["w_mf"], st_sr["w_mf_q"],
        st_nosr["W_final"], st_nosr["w_r"],
        st_lag["W_final"], st_lag["M_sr"], st_lag["w_r"],
        ds_b, seed, frozen_arms["EP_SR"],
    )

    # 4. Task B Long-Span dissociation probe (Delta1=8, Delta2=8)
    ds_bl = generate_task_b_dataset(
        seed, n_train=N_TRAIN_B, n_eval=N_EVAL_B, delta1=TASK_B_LONG_D1, delta2=TASK_B_LONG_D2
    )
    task_b_long = {
        arm: run_arm_task_b(arm, ds_bl, seed, frozen_arms[arm])
        for arm in ["EP_SR", "EP_TD_noSR", "EP_Elig", "EP_NoElig", "BPTT_Ref"]
    }
    if frozen_arms["EP_SR_matched_ge"] == frozen_arms["EP_SR"]:
        task_b_long["EP_SR_matched_ge"] = dict(task_b_long["EP_SR"])
    else:
        task_b_long["EP_SR_matched_ge"] = run_arm_task_b("EP_SR", ds_bl, seed, frozen_arms["EP_SR_matched_ge"])
    task_b_long["EP_Elig_g1"] = run_arm_task_b("EP_Elig", ds_bl, seed, frozen_arms["EP_Elig_g1"])

    # 5. Ultra-high-precision settling sensitivity (max_steps=10000 vs 5000) on seeds 641-643
    max_steps_sens = None
    if seed in SENSITIVITY_SEEDS:
        max_steps_sens = {
            "max_steps": SENSITIVITY_MAX_STEPS,
            "task_a_d4_EP_Elig": run_arm_task_a(
                "EP_Elig", ds_a[4], seed, frozen_arms["EP_Elig"], max_steps_override=SENSITIVITY_MAX_STEPS
            ),
            "task_b_EP_SR": run_arm_task_b(
                "EP_SR", ds_b, seed, frozen_arms["EP_SR"], max_steps_override=SENSITIVITY_MAX_STEPS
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
        "task_a_d0_scaled_lr": task_a_d0_scaled_lr,
        "task_a_d4": task_a_d4,
        "horizon_primary": horizon_primary,
        "horizon_boundary": horizon_boundary,
        "task_b": task_b,
        "revaluation_suite": reval_suite,
        "task_b_long": task_b_long,
        "max_steps_10000_sensitivity": max_steps_sens,
    }


def _append_progress_jsonl(seed: int, finished_utc: str, rec: dict) -> None:
    """Append one compact summary line per seed and fsync immediately (N7 fix)."""
    a4 = rec["task_a_d4"]
    tb = rec["task_b"]
    rv = rec["revaluation_suite"]
    line = json.dumps({
        "seed": int(seed),
        "finished_utc": finished_utc,
        "elapsed_sec": rec["elapsed_sec"],
        "t1_init_pass": rec["temporal1_gradcheck_init"]["pass"],
        "t1_trained_pass": rec["temporal1_gradcheck_trained"]["pass"],
        "a4_elig": a4["EP_Elig"]["ho_acc"],
        "a4_noelig": a4["EP_NoElig"]["ho_acc"],
        "a4_lagged": a4["EP_LaggedElig"]["ho_acc"],
        "b_sr": tb["EP_SR"]["joint_acc"],
        "b_noelig": tb["EP_NoElig"]["joint_acc"],
        "reval_w_sr_post": rv["policy_w_sr_post_new_viable_acc"],
        "reval_w_mfq_post": rv["policy_w_mfq_post_new_viable_acc"],
        "reval_w_nosr_post": rv["policy_w_td_nosr_post_new_viable_acc"],
        "reval_w_permm_post": rv["policy_w_permuted_m_post_new_viable_acc"],
    })
    with open(PROGRESS_JSONL_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
        f.flush()
        os.fsync(f.fileno())


def run_fresh() -> None:
    lock = verify_prereg_lock("START")
    locked_at = lock["locked_at_utc"]
    started_at = utc_now_iso()
    _require(locked_at <= started_at, f"Timestamp order violated: locked={locked_at} > started={started_at}")
    _require(
        not os.path.exists(RESULTS_PATH),
        f"Refusing to overwrite existing results file {RESULTS_PATH}",
    )

    print(
        f"[run_d411_v4] PREREG_LOCK verified at START (locked={locked_at}, started={started_at}, "
        f"fresh_seeds={FRESH_SEEDS[0]}..{FRESH_SEEDS[-1]}, PROD_MAX_STEPS={PROD_MAX_STEPS}, "
        f"sys.flags.optimize={sys.flags.optimize})",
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
        _append_progress_jsonl(s, utc_now_iso(), rec)
        a4 = rec["task_a_d4"]
        tb = rec["task_b"]
        rv = rec["revaluation_suite"]
        print(
            f"  [{idx:2d}/{len(FRESH_SEEDS)}] seed={s} ({rec['elapsed_sec']:5.1f}s) | "
            f"T1={'OK' if rec['temporal1_gradcheck_init']['pass'] else 'FAIL'}/"
            f"{'OK' if rec['temporal1_gradcheck_trained']['pass'] else 'FAIL'} | "
            f"A4: Elig={a4['EP_Elig']['ho_acc']:.3f} NoE={a4['EP_NoElig']['ho_acc']:.3f} Lag={a4['EP_LaggedElig']['ho_acc']:.3f} | "
            f"B: SR={tb['EP_SR']['joint_acc']:.3f} TDnoSR={tb['EP_TD_noSR']['joint_acc']:.3f} Elig={tb['EP_Elig']['joint_acc']:.3f} | "
            f"W_Reval: SR={rv['policy_w_sr_pre_new_viable_acc']:.2f}->{rv['policy_w_sr_post_new_viable_acc']:.2f} "
            f"MFQ={rv['policy_w_mfq_post_new_viable_acc']:.2f} PermM={rv['policy_w_permuted_m_post_new_viable_acc']:.2f}",
            flush=True,
        )

    verify_prereg_lock("END")
    finished_at = utc_now_iso()
    _require(started_at <= finished_at, f"Timestamp order violated: started={started_at} > finished={finished_at}")

    payload = {
        "schema_version": "d411_delayed_temporal_credit_results_v4",
        "claim_id": "LM-TEMPORAL-CREDIT",
        "cohort_role": "CONFIRMATORY_CLOSURE_V4_PER_RUNG_VERDICTS",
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
        "bptt_gradcheck_seed641": bptt_gc,
        "per_seed": per_seed,
    }

    tmp_path = RESULTS_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    os.replace(tmp_path, RESULTS_PATH)
    print(f"[run_d411_v4] Saved {RESULTS_PATH} ({payload['total_elapsed_sec']}s) — PREREG_LOCK verified END.", flush=True)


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
    print(f"[run_d411_v4] Wrote determinism snapshot {out_path}", flush=True)


def main() -> None:
    p = argparse.ArgumentParser(description="Pre-registered v4 confirmatory runner for d411_delayed_temporal_credit_v4")
    p.add_argument("--create-lock", action="store_true", help="Create PREREG_LOCK.json (v4) before fresh run")
    p.add_argument("--run-fresh", action="store_true", help="Execute locked confirmatory fresh seeds 641-660")
    p.add_argument("--check-determinism", action="store_true", help="Run single seed determinism snapshot")
    p.add_argument("--seed", type=int, default=641, help="Seed for --check-determinism")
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

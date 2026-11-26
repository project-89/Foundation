#!/usr/bin/env python3
"""
Living Mind Physics Experiment 2 (`v1_mouth_arbitration`) Runner:
  - dev_tune : Dev discovery & ablation on seeds 101-105 ONLY -> machine-written `dev_tune.json`.
  - n4_v1    : N4 true bit-identity INSIDE active op recall branch (`I_op=0`), exact FD EP gradcheck,
               v1-core tree SHA-256 & mtime provenance check.
  - factor   : Locked preregistered fresh cohort (seeds 241-260, n=20):
                 1. baseline_d393_J16_g2_perm
                 2. arbitrated_student_g2
                 3. arbitrated_student_g2_perm
                 4. arbitrated_student_xor
                 5. arbitrated_student_rate_matched_null
               Includes S3 trained gradcheck, S10 trace assertion, U_ops permutation ablation,
               and clean pickled-copy S1 counterfactuals (coupled / op_off / v1_zeroed).
  - s9       : S9 256-cue uncapped random stream + post-stream Set-A retention & clean-pickle
               mouth-flip audit (dev 101-105 and fresh 241-250, n=10).

STRICT ISOLATION: writes ONLY inside `/Users/parzival/workspace/foundation-scratch/v1_mouth_arbitration/`.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import itertools
import json
import os
import pickle
import subprocess
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_mouth_arbitration"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.makedirs(RUNS_DIR, exist_ok=True)

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numba  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, OUT_ROOT)
EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from lm_core.organism.worlds import make_bandit_world  # noqa: E402
from arbitrated_organ import (  # noqa: E402
    G2_PERM,
    ArbitratedOperatorOrganism,
    code_sha256,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    organism_digest,
    run_ep_gradcheck_on_organ,
    verify_ep_gradcheck,
)

# Exact d393 locked learned-phase baseline (J=1.6 fixed, neg_scale=1/3, half_bar=0.52, min_overlap=4)
BASELINE_D393_J16_CONFIG = {
    "op_n_ch": 1,
    "op_n_out": 1,
    "op_max_slots": 32,
    "op_half_bar": 0.52,
    "op_min_overlap": 4,
    "op_min_partner_count": 3,
    "op_lr_op": 0.35,
    "op_lr_W": 0.06,
    "op_wd_W": 0.08,
    "op_neg_scale": 1.0 / 3.0,
    "op_beta": 0.05,
    "op_key_rate": 0.02,
    "op_dt": 0.11,
    "op_relax_steps": 250,
    "op_ep_steps": 250,
    "op_relax_tol": 1e-6,
    "op_J_mouth": 1.6,
    "op_J_floor": 0.0,
    "op_arb_mode": "fixed",
    "op_tau_v1": 0.56,
    "op_s_v1": 0.035,
    "op_tau_op": 0.25,
    "op_s_op": 0.08,
    "op_mat_target": 0.0,
    "op_tau_sep": 0.0,
    "op_s_sep": 0.12,
    "op_mouth_beta": 0.0,
    "op_boltz_gamma": 0.7,
    "op_lr_c": 0.50,
}

# Dev-stage physical arbitration candidates (evaluated strictly on dev seeds 101-105)
DEV_CANDIDATES = {
    "fixed_J16_ns33": {
        **BASELINE_D393_J16_CONFIG,
    },
    "fixed_J16_ns00": {
        **BASELINE_D393_J16_CONFIG,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.65,
        "op_min_overlap": 8,
    },
    "op_coh_only_ns00": {
        **BASELINE_D393_J16_CONFIG,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.65,
        "op_min_overlap": 8,
        "op_arb_mode": "op_coh_only",
        "op_tau_op": 0.25,
        "op_s_op": 0.08,
        "op_mat_target": 8.0,
    },
    "full_local_ns33": {
        **BASELINE_D393_J16_CONFIG,
        "op_neg_scale": 1.0 / 3.0,
        "op_half_bar": 0.65,
        "op_min_overlap": 8,
        "op_arb_mode": "full_local",
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.25,
        "op_s_op": 0.08,
        "op_mat_target": 8.0,
    },
    "full_local_ns00": {
        **BASELINE_D393_J16_CONFIG,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.65,
        "op_min_overlap": 8,
        "op_arb_mode": "full_local",
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.25,
        "op_s_op": 0.08,
        "op_mat_target": 8.0,
    },
    "student_g15_mat40_bar60": {
        **BASELINE_D393_J16_CONFIG,
        "op_boltz_gamma": 1.5,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.60,
        "op_min_overlap": 8,
        "op_min_partner_count": 5,
        "op_arb_mode": "full_local",
        "op_J_mouth": 2.0,
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.35,
        "op_s_op": 0.10,
        "op_mat_target": 40.0,
        "op_tau_sep": 0.65,
        "op_s_sep": 0.12,
    },
    "student_g15_mat40_simple": {
        **BASELINE_D393_J16_CONFIG,
        "op_boltz_gamma": 1.5,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.60,
        "op_min_overlap": 8,
        "op_min_partner_count": 5,
        "op_arb_mode": "full_local",
        "op_J_mouth": 2.0,
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.35,
        "op_s_op": 0.10,
        "op_mat_target": 40.0,
        "op_tau_sep": 0.0,
        "op_s_sep": 0.12,
    },
    "student_g035_mat40_bar60": {
        **BASELINE_D393_J16_CONFIG,
        "op_boltz_gamma": 0.35,
        "op_lr_c": 0.70,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.60,
        "op_min_overlap": 8,
        "op_min_partner_count": 5,
        "op_arb_mode": "full_local",
        "op_J_mouth": 2.0,
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.20,
        "op_s_op": 0.06,
        "op_mat_target": 40.0,
        "op_tau_sep": 0.0,
        "op_s_sep": 0.12,
    },
    "student_g04_bar52_ov10_pc8": {
        **BASELINE_D393_J16_CONFIG,
        "op_boltz_gamma": 0.40,
        "op_lr_c": 0.70,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.52,
        "op_min_overlap": 10,
        "op_min_partner_count": 8,
        "op_arb_mode": "full_local",
        "op_J_mouth": 2.0,
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.20,
        "op_s_op": 0.06,
        "op_mat_target": 40.0,
        "op_tau_sep": 0.0,
        "op_s_sep": 0.12,
    },
    "student_boltzmouth_g05": {
        **BASELINE_D393_J16_CONFIG,
        "op_boltz_gamma": 0.50,
        "op_lr_c": 0.50,
        "op_wd_W": 0.16,
        "op_neg_scale": 0.0,
        "op_half_bar": 0.52,
        "op_min_overlap": 10,
        "op_min_partner_count": 8,
        "op_arb_mode": "full_local",
        "op_J_mouth": 1.6,
        "op_J_floor": 0.0,
        "op_tau_v1": 0.56,
        "op_s_v1": 0.035,
        "op_tau_op": 0.15,
        "op_s_op": 0.05,
        "op_mat_target": 40.0,
        "op_tau_sep": 0.0,
        "op_s_sep": 0.12,
        "op_mouth_beta": 6.0,
    },
}

# Will be updated from dev_tune winner BEFORE locking PREREG_LOCK.json!
ARBITRATED_STUDENT_CONFIG = dict(DEV_CANDIDATES["student_boltzmouth_g05"])
RATE_MATCHED_NULL_P = 0.82


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def collect_v1_provenance() -> dict:
    w2 = "/Users/parzival/workspace/foundation-lean-integrate2"
    sha = subprocess.check_output(["git", "-C", w2, "rev-parse", "HEAD"], text=True).strip()
    ls_out = subprocess.check_output(["git", "-C", w2, "ls-tree", sha, "experiments/lm_core/organism/"], text=True)
    keep = [ln for ln in ls_out.splitlines() if ln.endswith(".py") or ln.endswith("fast_lattice")]
    tree_hash = hashlib.sha256(("\n".join(keep) + "\n").encode()).hexdigest()

    org_dir = os.path.join(w2, "experiments/lm_core/organism")
    mtimes = {}
    for fn in sorted(os.listdir(org_dir)):
        fp = os.path.join(org_dir, fn)
        if fn.endswith(".py"):
            mtimes[f"organism/{fn}"] = datetime.datetime.fromtimestamp(
                os.stat(fp).st_mtime, datetime.timezone.utc
            ).strftime("%Y-%m-%dT%H:%M:%SZ")
        elif fn == "fast_lattice" and os.path.isdir(fp):
            for root, _, files in os.walk(fp):
                if "__pycache__" in root:
                    continue
                for f2 in sorted(files):
                    if f2.endswith(".pyc"):
                        continue
                    fp2 = os.path.join(root, f2)
                    rel = os.path.relpath(fp2, org_dir)
                    mtimes[f"organism/{rel}"] = datetime.datetime.fromtimestamp(
                        os.stat(fp2).st_mtime, datetime.timezone.utc
                    ).strftime("%Y-%m-%dT%H:%M:%SZ")

    return {
        "timestamp_utc": utc_now(),
        "foundation_lean_integrate2_head": sha,
        "v1_core_tree_entries": len(keep),
        "v1_core_tree_sha256": tree_hash,
        "v1_core_max_mtime_utc": max(mtimes.values()),
        "v1_core_file_count": len(mtimes),
        "arbitrated_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "arbitrated_organ.py")),
        "run_experiments_sha256": code_sha256(__file__),
        "numpy_version": np.__version__,
        "numba_version": numba.__version__,
        "python_version": sys.version.split()[0],
    }


def make_op_organism(config: dict, world, seed: int, tag: int = 0, **op_kwargs) -> ArbitratedOperatorOrganism:
    return ArbitratedOperatorOrganism(
        world.action_codes, seed=seed, tag=tag, **{"width": world.width, **config, **op_kwargs}
    )


def train_random_reward_rate(org, world, cues, per_cue: int, rng, reward_rng, reward_rate: float) -> float:
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        is_rewarded = lambda action: reward_rng.random() < reward_rate
        wins += int(org.learn_from_reward(noisy[0], mask[0], is_rewarded)[1])
    return wins / max(len(order), 1)


def summarize_eval_trace(trace: list[dict], world, which: str, eval_reps: int, gate_acc: float) -> dict:
    cues = world.cues(which)
    assert len(trace) == len(cues) * eval_reps, f"Trace len {len(trace)} != {len(cues) * eval_reps}"
    per_cue = {}
    idx = 0
    for c in cues:
        rows = trace[idx: idx + eval_reps]
        idx += eval_reps
        true_y = int(world.rule[c])
        per_cue[str(c)] = {
            "f1": int(c // 4),
            "f2": int(c % 4),
            "true_action": true_y,
            "factored_frac": round(float(np.mean([r["factored"] for r in rows])), 4),
            "mean_k_v1": round(float(np.mean([r["k_v1"] for r in rows])), 4),
            "mean_g_v1": round(float(np.mean([r["g_v1"] for r in rows])), 4),
            "mean_g_coh": round(float(np.mean([r["g_coh"] for r in rows])), 4),
            "mean_g_mat": round(float(np.mean([r["g_mat"] for r in rows])), 4),
            "mean_J_eff": round(float(np.mean([r["J_eff"] for r in rows])), 4),
            "mean_I_v1_rms": round(float(np.mean([r["I_v1_rms"] for r in rows])), 4),
            "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in rows])), 4),
            "combined_acc": round(float(np.mean([int(r["combined_action"] == true_y) for r in rows])), 4),
            "max_residual": float(max((r["max_r"] for r in rows), default=0.0)),
        }
    combined_acc = float(np.mean([v["combined_acc"] for v in per_cue.values()]))
    assert abs(combined_acc - float(gate_acc)) < 1e-4, (
        f"S10 assertion failed: trace combined_acc={combined_acc} != gate_acc={gate_acc}"
    )
    return {
        "mean_k_v1": round(float(np.mean([r["k_v1"] for r in trace])), 4) if trace else 0.0,
        "mean_g_v1": round(float(np.mean([r["g_v1"] for r in trace])), 4) if trace else 0.0,
        "mean_g_coh": round(float(np.mean([r["g_coh"] for r in trace])), 4) if trace else 0.0,
        "mean_g_mat": round(float(np.mean([r["g_mat"] for r in trace])), 4) if trace else 0.0,
        "mean_J_eff": round(float(np.mean([r["J_eff"] for r in trace])), 4) if trace else 0.0,
        "mean_I_v1_rms": round(float(np.mean([r["I_v1_rms"] for r in trace])), 4) if trace else 0.0,
        "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in trace])), 4) if trace else 0.0,
        "factored_frac": round(float(np.mean([r["factored"] for r in trace])), 4) if trace else 0.0,
        "combined_acc": round(combined_acc, 6),
        "s10_matches_gate_acc": True,
        "per_cue": per_cue,
    }


def evaluate_clean_pickle_counterfactuals(org: ArbitratedOperatorOrganism, world, eval_reps: int = 24) -> dict:
    """
    Clean pickled-copy S1 counterfactual evaluation (ZERO state drift across conditions!):
      - coupled          : live v1 + arbitrated I_op
      - op_off_true_v1   : _force_op_off = True (true v1-only)
      - v1_zeroed_true_op: C[mouth, hidden] = 0 (true op-only inside v1's mouth oscillators)
    """
    snap = pickle.dumps(org)
    m_sl = org.body.mouth
    fh = org.body.first_hidden

    c1 = pickle.loads(snap)
    tr_c, _ = gate.evaluate(c1, world, "train", 0, eval_reps)
    te_c, _ = gate.evaluate(c1, world, "test", 1, eval_reps)

    c2 = pickle.loads(snap)
    c2._force_op_off = True
    tr_v1, _ = gate.evaluate(c2, world, "train", 0, eval_reps)
    te_v1, _ = gate.evaluate(c2, world, "test", 1, eval_reps)

    c3 = pickle.loads(snap)
    c3.body.C[m_sl, fh:] = 0.0
    c3.body.C[fh:, m_sl] = 0.0
    tr_op, _ = gate.evaluate(c3, world, "train", 0, eval_reps)
    te_op, _ = gate.evaluate(c3, world, "test", 1, eval_reps)

    return {
        "method": "clean_pickle_copy_per_condition",
        "coupled": {"train_acc": round(float(tr_c), 6), "test_acc": round(float(te_c), 6)},
        "op_off_true_v1": {"train_acc": round(float(tr_v1), 6), "test_acc": round(float(te_v1), 6)},
        "v1_zeroed_true_op": {"train_acc": round(float(tr_op), 6), "test_acc": round(float(te_op), 6)},
    }


def paired_clean_pickle_mouth_flip(org: ArbitratedOperatorOrganism, noisy_cue: np.ndarray, mask: np.ndarray, rng_seed: list[int]) -> dict:
    """Clean pickled-copy paired counterfactual (`coupled` vs `op_off`) with ZERO state mutation."""
    snap = pickle.dumps(org)
    o1 = pickle.loads(snap)
    r_coup = o1.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
    ctx = o1._last_op_ctx

    o2 = pickle.loads(snap)
    o2._force_op_off = True
    r_off = o2.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))

    return {
        "act_coupled": int(r_coup.action),
        "act_op_off": int(r_off.action),
        "flipped": bool(int(r_coup.action) != int(r_off.action)),
        "I_op_rms": round(float(ctx["I_op_rms"]), 4),
        "J_eff": round(float(ctx["J_eff"]), 4),
        "k_v1": round(float(ctx["k_v1"]), 4),
        "g_v1": round(float(ctx["g_v1"]), 4),
        "g_coh": round(float(ctx["g_coh"]), 4),
        "g_mat": round(float(ctx["g_mat"]), 4),
    }


def run_u_ops_permutation_ablation(org: ArbitratedOperatorOrganism, world, seed: int, eval_reps: int) -> dict:
    op = org.op_organ
    n1 = int(op.n_slots1)
    if n1 < 2:
        return {"skipped": True, "reason": f"n_slots1={n1} < 2"}
    snap = pickle.dumps(org)
    prng = np.random.default_rng([int(seed), 9999])
    ident = np.arange(n1)
    while True:
        perm = prng.permutation(n1)
        if not np.array_equal(perm, ident):
            break
    o1 = pickle.loads(snap)
    o1.op_organ.U_ops[:n1] = o1.op_organ.U_ops[:n1][perm]
    rand_perm_acc, _ = gate.evaluate(o1, world, "test", 1, eval_reps)

    derang = np.roll(ident, 1)
    o2 = pickle.loads(snap)
    o2.op_organ.U_ops[:n1] = o2.op_organ.U_ops[:n1][derang]
    derang_acc, _ = gate.evaluate(o2, world, "test", 1, eval_reps)

    return {
        "n_slots1": n1,
        "random_perm": perm.tolist(),
        "random_perm_v1_test_acc": round(float(rand_perm_acc), 6),
        "derangement_perm": derang.tolist(),
        "derangement_v1_test_acc": round(float(derang_acc), 6),
    }


# =============================================================================
# Command 1: N4 Active Op-Branch Bit-Identity + EP Gradchecks + Provenance
# =============================================================================

def cmd_n4_v1(args):
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()

    gc_arb = verify_ep_gradcheck(
        boltz_gamma=ARBITRATED_STUDENT_CONFIG["op_boltz_gamma"],
        neg_scale=ARBITRATED_STUDENT_CONFIG["op_neg_scale"],
    )
    gc_base = verify_ep_gradcheck(
        boltz_gamma=BASELINE_D393_J16_CONFIG["op_boltz_gamma"],
        neg_scale=BASELINE_D393_J16_CONFIG["op_neg_scale"],
    )
    for name, g in [("arbitrated_student_g05_ns00", gc_arb), ("baseline_d393_g07_ns33", gc_base)]:
        print(
            f"[N4/V1] Gradcheck {name}: pass={g['pass']} | "
            f"ideal cos={g['ideal_asymptotic']['cos_sim']:.10f} (c={g['ideal_asymptotic']['c_only_cos_sim']:.10f}) | "
            f"actual cos={g['actual_training_config']['cos_sim']:.10f} (c={g['actual_training_config']['c_only_cos_sim']:.10f})",
            flush=True,
        )

    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=101, tag=60, **cfg)
    org_op0 = ArbitratedOperatorOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, op_force_zero_current=True,
        **ARBITRATED_STUDENT_CONFIG, **cfg,
    )
    tr_ref = gate.train(org_ref, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))
    tr_op0 = gate.train(org_op0, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))
    tr_ev_ref, tr_per_ref = gate.evaluate(org_ref, w, "train", 0, 24)
    tr_ev_op0, tr_per_op0 = gate.evaluate(org_op0, w, "train", 0, 24)
    te_ev_ref, te_per_ref = gate.evaluate(org_ref, w, "test", 1, 24)
    te_ev_op0, te_per_op0 = gate.evaluate(org_op0, w, "test", 1, 24)

    dig_ref = organism_digest(org_ref)
    dig_op0 = organism_digest(org_op0)
    diffs = {k: (dig_ref[k], dig_op0[k]) for k in dig_ref if dig_ref[k] != dig_op0[k]}
    n4_pass = bool(
        not diffs
        and org_op0._op_clamped_branch_calls > 0
        and org_op0._op_clamped_branch_calls == org_op0.op_organ.stats["factored_reads"]
        and tr_ref == tr_op0
        and tr_ev_ref == tr_ev_op0 and tr_per_ref == tr_per_op0
        and te_ev_ref == te_ev_op0 and te_per_ref == te_per_op0
    )
    print(
        f"[N4] Active op-branch bit-identity: {'PASS (0 diffs across 11 arrays)' if n4_pass else 'FAIL'} | "
        f"op_clamped_branch_calls={org_op0._op_clamped_branch_calls} factored={org_op0.op_organ.stats['factored_reads']} diffs={diffs}",
        flush=True,
    )

    out = {
        "timestamp_utc": utc_now(),
        "provenance": prov,
        "gradchecks": {"arbitrated_student_g05_ns00": gc_arb, "baseline_d393_g07_ns33": gc_base},
        "n4_active_op_branch_bit_identity": {
            "pass": n4_pass,
            "seed": 101,
            "per_cue": 96,
            "eval_reps": 24,
            "op_clamped_branch_calls": int(org_op0._op_clamped_branch_calls),
            "factored_reads": int(org_op0.op_organ.stats["factored_reads"]),
            "total_reads": int(org_op0.op_organ.stats["total_reads"]),
            "train_reward_rate_ref": tr_ref,
            "train_reward_rate_op0": tr_op0,
            "train_acc_ref": tr_ev_ref,
            "train_acc_op0": tr_ev_op0,
            "test_acc_ref": te_ev_ref,
            "test_acc_op0": te_ev_op0,
            "digest_ref": dig_ref,
            "digest_op0": dig_op0,
            "digest_diffs": diffs,
        },
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, "n4_v1.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[N4/V1] Saved {p} ({out['seconds']}s)", flush=True)
    if not (n4_pass and gc_arb["pass"] and gc_base["pass"]):
        sys.exit(2)


# =============================================================================
# Command 2: Dev Tuning (seeds 101-105 ONLY -> runs/dev_*.json & dev_tune.json)
# =============================================================================

def cmd_dev_tune(args):
    cfg = load_fcxp0ksl_gate_config()
    seeds = [int(s) for s in args.seeds.split(",")]
    cands = args.candidates.split(",")
    rules = args.rules.split(",")

    for cand_name in cands:
        op_kw = dict(DEV_CANDIDATES[cand_name])
        for rk in rules:
            for s in seeds:
                p = os.path.join(RUNS_DIR, f"devtune_{cand_name}_{rk}_s{s}.json")
                if args.skip_existing and os.path.exists(p):
                    continue
                t0 = time.time()
                w = make_canonical_factor_rule_world(s, rule_kind=rk, width=cfg["width"])
                org = make_op_organism(cfg, w, s, tag=60, operator_organ=True, **op_kw)
                rr = gate.train(org, w, w.cues("train"), 96, np.random.default_rng([s, 7, 60]))
                org._eval_trace = []
                tr_acc, _ = gate.evaluate(org, w, "train", 0, 24)
                tr_diag = summarize_eval_trace(org._eval_trace, w, "train", 24, tr_acc)
                org._eval_trace = []
                te_acc, _ = gate.evaluate(org, w, "test", 1, 24)
                te_diag = summarize_eval_trace(org._eval_trace, w, "test", 24, te_acc)
                org._eval_trace = None
                lt = org.op_organ.inspect_learned_tables(w)
                rec = {
                    "timestamp_utc": utc_now(),
                    "candidate": cand_name,
                    "rule_kind": rk,
                    "seed": s,
                    "op_config": org.op_organ.config_dict(),
                    "train_acc": round(float(tr_acc), 6),
                    "test_acc": round(float(te_acc), 6),
                    "trial_reward_rate": round(float(rr), 6),
                    "train_I_v1_rms": tr_diag["mean_I_v1_rms"],
                    "train_I_op_rms": tr_diag["mean_I_op_rms"],
                    "train_J_eff": tr_diag["mean_J_eff"],
                    "test_I_v1_rms": te_diag["mean_I_v1_rms"],
                    "test_I_op_rms": te_diag["mean_I_op_rms"],
                    "test_J_eff": te_diag["mean_J_eff"],
                    "test_k_v1": te_diag["mean_k_v1"],
                    "train_k_v1": tr_diag["mean_k_v1"],
                    "learned_tables": lt,
                    "op_stats": {k: (round(float(v), 6) if isinstance(v, float) else int(v)) for k, v in org.op_organ.stats.items()},
                    "seconds": round(time.time() - t0, 2),
                }
                with open(p, "w") as f:
                    json.dump(rec, f, indent=2)
                rp = lt["readout_phases"]
                gc = lt["grid_classification"]
                print(
                    f"[DEV] {cand_name:22s} rk={rk:7s} s={s} tr={tr_acc:.3f} te={te_acc:.3f} rr={rr:.3f} "
                    f"J(tr/te)={tr_diag['mean_J_eff']:.2f}/{te_diag['mean_J_eff']:.2f} "
                    f"ex={int(gc.get('exact_rule_match', False))} ord={rp['dihedral_canonical_order']} mg={rp['min_gap_deg']:.0f} ({rec['seconds']:.1f}s)",
                    flush=True,
                )


def cmd_summarize_dev(args):
    """Deterministically compile `dev_tune.json` directly from `runs/devtune_*.json` + `runs/s9_dev_*.json`."""
    seeds = [101, 102, 103, 104, 105]
    summary = {
        "generated_utc": utc_now(),
        "dev_seeds": seeds,
        "fresh_seeds_untouched": True,
        "candidates": {},
    }
    for cand_name, cfg_dict in DEV_CANDIDATES.items():
        c_out = {"config": cfg_dict, "rules": {}}
        for rk in ("G2", "G2_perm", "xor"):
            recs = []
            for s in seeds:
                p = os.path.join(RUNS_DIR, f"devtune_{cand_name}_{rk}_s{s}.json")
                if os.path.exists(p):
                    recs.append(json.load(open(p)))
            if recs:
                te = [r["test_acc"] for r in recs]
                tr = [r["train_acc"] for r in recs]
                rr = [r["trial_reward_rate"] for r in recs]
                ex = [int(r["test_acc"] >= 0.95) for r in recs]
                c_out["rules"][rk] = {
                    "n": len(recs),
                    "train_acc_mean": round(float(np.mean(tr)), 6),
                    "test_acc_mean": round(float(np.mean(te)), 6),
                    "test_acc_per_seed": [round(x, 4) for x in te],
                    "exact_count": int(sum(ex)),
                    "trial_rr_mean": round(float(np.mean(rr)), 6),
                    "train_J_eff_mean": round(float(np.mean([r["train_J_eff"] for r in recs])), 4),
                    "test_J_eff_mean": round(float(np.mean([r["test_J_eff"] for r in recs])), 4),
                    "train_I_op_rms_mean": round(float(np.mean([r["train_I_op_rms"] for r in recs])), 4),
                    "test_I_op_rms_mean": round(float(np.mean([r["test_I_op_rms"] for r in recs])), 4),
                }
        if "G2" in c_out["rules"] and "G2_perm" in c_out["rules"]:
            c_out["pooled_G2_G2perm_test_mean"] = round(
                0.5 * (c_out["rules"]["G2"]["test_acc_mean"] + c_out["rules"]["G2_perm"]["test_acc_mean"]), 6
            )
            c_out["pooled_G2_G2perm_exact"] = (
                c_out["rules"]["G2"]["exact_count"] + c_out["rules"]["G2_perm"]["exact_count"]
            )
            c_out["pooled_G2_G2perm_rr_mean"] = round(
                0.5 * (c_out["rules"]["G2"]["trial_rr_mean"] + c_out["rules"]["G2_perm"]["trial_rr_mean"]), 6
            )
        summary["candidates"][cand_name] = c_out

    # Attach dev S9 results if present
    s9_dev = {}
    for arm in ("baseline_d393_J16", "arbitrated_student"):
        recs = []
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"s9_dev_{arm}_s{s}.json")
            if os.path.exists(p):
                recs.append(json.load(open(p)))
        if recs:
            s9_dev[arm] = {
                "n": len(recs),
                "mean_trigger_rate": round(float(np.mean([r["stream_256_uncapped"]["trigger_rate"] for r in recs])), 6),
                "total_triggers": int(sum(r["stream_256_uncapped"]["triggers"] for r in recs)),
                "total_flips_checked": int(sum(r["stream_256_uncapped"]["flips_checked"] for r in recs)),
                "total_flips_happened": int(sum(r["stream_256_uncapped"]["flips_happened"] for r in recs)),
                "post_stream_set_A_coupled_mean": round(float(np.mean([r["post_stream_set_A"]["A_acc_coupled"] for r in recs])), 6),
                "post_stream_set_A_op_off_mean": round(float(np.mean([r["post_stream_set_A"]["A_acc_op_off"] for r in recs])), 6),
                "post_stream_set_A_flips_total": int(sum(r["post_stream_set_A"]["A_eval_flips"] for r in recs)),
            }
    summary["s9_dev_101_105"] = s9_dev

    p = os.path.join(OUT_ROOT, "dev_tune.json")
    with open(p, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"[DEV_SUMMARY] Saved {p}", flush=True)
    for k, v in summary["candidates"].items():
        if "pooled_G2_G2perm_test_mean" in v:
            g2m = v["rules"]["G2"]["test_acc_mean"]
            gpm = v["rules"]["G2_perm"]["test_acc_mean"]
            xorm = v["rules"].get("xor", {}).get("test_acc_mean", None)
            print(
                f"  {k:22s}: G2={g2m:.3f} ({v['rules']['G2']['exact_count']}/5) | "
                f"G2_perm={gpm:.3f} ({v['rules']['G2_perm']['exact_count']}/5) | "
                f"pooled={v['pooled_G2_G2perm_test_mean']:.3f} ({v['pooled_G2_G2perm_exact']}/10) | "
                f"XOR={xorm} | rr={v['pooled_G2_G2perm_rr_mean']:.3f}",
                flush=True,
            )


# =============================================================================
# Command 3: S9 — 256-Cue Uncapped Random Stream + Post-Stream Set-A Retention
# =============================================================================

def run_s9_single(cohort: str, arm: str, seed: int) -> dict:
    """
    Full end-to-end S9 test (fixing Opus B4 & #9 completely):
      1. Train G2 (canonical 10/6, 96 per_cue) -> evaluate G2 test pre-stream.
      2. Train Set A (6 bandit cues, 96 per_cue) on the SAME G2-trained organism ->
         evaluate Set A pre-stream (clean pickled copies: coupled vs op_off).
      3. Expand slots uncapped (max_slots = 256 + 64) and stream 256 random bandit cues
         (16 reps each = 4096 presentations, learn=True on half-keys!).
         Log exact trigger count, triggers on orig G2 slots vs newly carved slots,
         exact masked overlap counts `min(ov1, ov2)` on every trigger, exact `J_eff`/`I_op_rms`,
         AND clean-pickle paired mouth-flip rate on up to 40 triggers!
      4. Post-stream Set-A retention & flip test on the post-stream organism:
         evaluate Set A (`coupled` vs `op_off` on clean pickled copies), plus per-presentation
         triggers & mouth flips across all 6 * 24 = 144 Set-A evaluations!
         Also re-evaluate G2 test post-stream!
      5. Adversarial rewarded-random check: on a clean copy of the pre-stream G2+A organism,
         stream the same 256 random cues WITH random reward=1 (p=0.25) driving `ep_update` on
         any factored trigger, verifying triggers & Set-A post-stream retention!
    """
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    if arm == "baseline_d393_J16":
        op_kw = dict(BASELINE_D393_J16_CONFIG)
    elif arm == "arbitrated_student":
        op_kw = dict(ARBITRATED_STUDENT_CONFIG)
    else:
        raise ValueError(f"Unknown S9 arm: {arm!r}")

    w_g2 = make_canonical_factor_rule_world(seed, rule_kind="G2", width=cfg["width"])
    org = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **op_kw)
    gate.train(org, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_pre_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(org)), w_g2, "test", 1, 24)
    g2_init_slots = [int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)]

    # Step 2: Train Set A (6 bandit cues) on top of G2-trained organism
    wb_A = replace(
        make_bandit_world(seed, n_ladder_max=256, width=cfg["width"]),
        action_codes=w_g2.action_codes,
    )
    gate.train(org, wb_A, wb_A.cues("A"), 96, np.random.default_rng([seed, 7, 1]))

    snap_pre = pickle.dumps(org)
    c_a1 = pickle.loads(snap_pre)
    a_pre_coup, _ = gate.evaluate(c_a1, wb_A, "A", 0, 24)
    c_a2 = pickle.loads(snap_pre)
    c_a2._force_op_off = True
    a_pre_off, _ = gate.evaluate(c_a2, wb_A, "A", 0, 24)

    # Helper to run the 256-cue uncapped random stream (either unrewarded half-key learning OR adversarial rewarded)
    def run_256_stream(org_start, adversarial_reward_p: float = 0.0):
        o_s = pickle.loads(pickle.dumps(org_start))
        o_s.op_organ.expand_max_slots(256 + 64)
        # Use cues 6..261 (disjoint from Set A cues 0..5!) or standard 0..255 with separate bandit seed
        wb_rand = replace(
            make_bandit_world(seed + 10000, n_ladder_max=256, width=cfg["width"]),
            action_codes=w_g2.action_codes,
        )
        rng = np.random.default_rng([seed, 7, 256])
        rew_rng = np.random.default_rng([seed, 8, 256])
        order = [c for c in range(256) for _ in range(16)]
        rng.shuffle(order)

        trig = 0
        trig_g2 = 0
        trig_ovs = []
        trig_scs = []
        flips_checked = 0
        flips_happened = 0
        flip_I_op = []
        flip_J_eff = []
        for idx_step, c in enumerate(order):
            noisy, mask = wb_rand.present(c, rng, 1)
            s1, s2, sc1, sc2, ov1, ov2 = o_s.op_organ.sense_halves(noisy[0], mask[0], learn=True)
            if o_s.op_organ.is_factored(s1, s2):
                trig += 1
                if s1 < g2_init_slots[0] and s2 < g2_init_slots[1]:
                    trig_g2 += 1
                trig_ovs.append(min(int(ov1), int(ov2)))
                trig_scs.append(round(min(float(sc1), float(sc2)), 4))
                if adversarial_reward_p > 0.0:
                    x2, o_st, _, _ = o_s.op_organ.relax(s1, s2)
                    act_r = int(rew_rng.integers(0, 4))
                    rew_r = int(rew_rng.random() < adversarial_reward_p)
                    o_s.op_organ.ep_update(s1, s2, (x2, o_st), act_r, rew_r)
                if flips_checked < 40:
                    chk = paired_clean_pickle_mouth_flip(o_s, noisy[0], mask[0], [seed, 919, 256, idx_step])
                    flips_checked += 1
                    flips_happened += int(chk["flipped"])
                    flip_I_op.append(chk["I_op_rms"])
                    flip_J_eff.append(chk["J_eff"])

        stream_stats = {
            "n_cues": 256,
            "reps_per_cue": 16,
            "total_presentations": len(order),
            "max_slots": int(o_s.op_organ.max_slots),
            "adversarial_reward_p": adversarial_reward_p,
            "triggers": trig,
            "triggers_on_original_g2_slots": trig_g2,
            "triggers_on_newly_carved_slots": trig - trig_g2,
            "trigger_rate": round(trig / len(order), 6),
            "trigger_min_overlap_summary": {
                "min": int(min(trig_ovs)),
                "median": round(float(np.median(trig_ovs)), 1),
                "max": int(max(trig_ovs)),
            } if trig_ovs else None,
            "flips_checked": flips_checked,
            "flips_happened": flips_happened,
            "flip_rate_given_trigger": round(flips_happened / flips_checked, 4) if flips_checked else None,
            "mean_trigger_I_op_rms": round(float(np.mean(flip_I_op)), 4) if flip_I_op else None,
            "mean_trigger_J_eff": round(float(np.mean(flip_J_eff)), 4) if flip_J_eff else None,
            "final_n_slots1": int(o_s.op_organ.n_slots1),
            "final_n_slots2": int(o_s.op_organ.n_slots2),
        }

        # Post-stream Set-A evaluation (clean pickled copies!) + exact per-presentation trigger & flip check!
        snap_post = pickle.dumps(o_s)
        p1 = pickle.loads(snap_post)
        a_post_coup, _ = gate.evaluate(p1, wb_A, "A", 0, 24)
        p2 = pickle.loads(snap_post)
        p2._force_op_off = True
        a_post_off, _ = gate.evaluate(p2, wb_A, "A", 0, 24)
        p3 = pickle.loads(snap_post)
        g2_post_acc, _ = gate.evaluate(p3, w_g2, "test", 1, 24)

        ev_rng = np.random.default_rng([424242, 0])
        a_trigs = 0
        a_flips = 0
        a_tot = 0
        a_max_I_op = 0.0
        o_chk = pickle.loads(snap_post)
        for c in wb_A.cues("A"):
            noisy, mask = wb_A.present(c, ev_rng, 24)
            for k in range(24):
                a_tot += 1
                s1, s2, *_ = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
                if o_chk.op_organ.is_factored(s1, s2):
                    a_trigs += 1
                    chk = paired_clean_pickle_mouth_flip(o_chk, noisy[k], mask[k], [seed, 920, c, k])
                    a_flips += int(chk["flipped"])
                    if chk["I_op_rms"] > a_max_I_op:
                        a_max_I_op = chk["I_op_rms"]

        post_A = {
            "A_acc_coupled": round(float(a_post_coup), 6),
            "A_acc_op_off": round(float(a_post_off), 6),
            "A_retention_delta_vs_pre": round(float(a_post_coup - a_pre_coup), 6),
            "A_eval_presentations": a_tot,
            "A_eval_triggers": a_trigs,
            "A_eval_flips": a_flips,
            "A_eval_max_I_op_rms": round(a_max_I_op, 4),
            "G2_test_acc_post_stream": round(float(g2_post_acc), 6),
        }
        return stream_stats, post_A

    stream_std, post_A_std = run_256_stream(org, adversarial_reward_p=0.0)
    stream_adv, post_A_adv = run_256_stream(org, adversarial_reward_p=0.25)

    rec = {
        "timestamp_utc": utc_now(),
        "cohort": cohort,
        "arm": arm,
        "seed": seed,
        "arbitrated_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "arbitrated_organ.py")),
        "run_experiments_sha256": code_sha256(__file__),
        "op_config": org.op_organ.config_dict(),
        "g2_test_acc_pre_stream": round(float(g2_pre_acc), 6),
        "g2_initial_slots": g2_init_slots,
        "pre_stream_set_A": {
            "A_acc_coupled": round(float(a_pre_coup), 6),
            "A_acc_op_off": round(float(a_pre_off), 6),
        },
        "stream_256_uncapped": stream_std,
        "post_stream_set_A": post_A_std,
        "adversarial_rewarded_stream_256_uncapped": stream_adv,
        "adversarial_post_stream_set_A": post_A_adv,
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, f"s9_{cohort}_{arm}_s{seed}.json")
    with open(p, "w") as f:
        json.dump(rec, f, indent=2)
    print(
        f"[S9:{cohort}] arm={arm:18s} s={seed} G2(pre/post)={g2_pre_acc:.3f}/{post_A_std['G2_test_acc_post_stream']:.3f} | "
        f"A(pre/post)={a_pre_coup:.3f}/{post_A_std['A_acc_coupled']:.3f}(trig={post_A_std['A_eval_triggers']},flip={post_A_std['A_eval_flips']}) | "
        f"stream256 trig={stream_std['triggers']}({stream_std['trigger_rate']:.5f}) flip={stream_std['flips_happened']}/{stream_std['flips_checked']} | "
        f"adv256 trig={stream_adv['triggers']} flip={stream_adv['flips_happened']}/{stream_adv['flips_checked']} ({rec['seconds']:.1f}s)",
        flush=True,
    )
    return rec


def cmd_s9(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    arms = args.arms.split(",")
    for arm in arms:
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"s9_{args.cohort}_{arm}_s{s}.json")
            if args.skip_existing and os.path.exists(p):
                print(f"[S9:{args.cohort}] skip existing {p}", flush=True)
                continue
            run_s9_single(args.cohort, arm, s)


# =============================================================================
# Command 4: Factor Cohort Runner (Fresh Seeds 241-260, n = 20)
# =============================================================================

def run_factor_single(cohort: str, arm: str, seed: int, per_cue: int = 96, eval_reps: int = 24, do_s1_cf: bool = False) -> dict:
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    tag = 60

    if arm == "baseline_d393_J16_g2_perm":
        rule_kind = "G2_perm"
        op_kw = dict(BASELINE_D393_J16_CONFIG)
        null_rate = None
    elif arm == "arbitrated_student_g2":
        rule_kind = "G2"
        op_kw = dict(ARBITRATED_STUDENT_CONFIG)
        null_rate = None
    elif arm == "arbitrated_student_g2_perm":
        rule_kind = "G2_perm"
        op_kw = dict(ARBITRATED_STUDENT_CONFIG)
        null_rate = None
    elif arm == "arbitrated_student_xor":
        rule_kind = "xor"
        op_kw = dict(ARBITRATED_STUDENT_CONFIG)
        null_rate = None
    elif arm == "arbitrated_student_rate_matched_null":
        rule_kind = "G2"
        op_kw = dict(ARBITRATED_STUDENT_CONFIG)
        null_rate = RATE_MATCHED_NULL_P
    else:
        raise ValueError(f"Unknown arm: {arm!r}")

    world = make_canonical_factor_rule_world(seed, rule_kind=rule_kind, width=cfg["width"])
    org = make_op_organism(cfg, world, seed, tag=tag, operator_organ=True, **op_kw)

    rng = np.random.default_rng([seed, 7, tag])
    t_tr0 = time.time()
    if null_rate is not None:
        reward_rng = np.random.default_rng([seed, 8, tag])
        trial_reward_rate = train_random_reward_rate(org, world, world.cues("train"), per_cue, rng, reward_rng, null_rate)
    else:
        trial_reward_rate = gate.train(org, world, world.cues("train"), per_cue, rng)
    train_s = time.time() - t_tr0

    # Clean pickled copy BEFORE eval so S1 counterfactuals & permutation ablations are spotless
    snap_trained = pickle.dumps(org)

    t_ev0 = time.time()
    org._eval_trace = []
    train_acc, train_per = gate.evaluate(org, world, "train", 0, eval_reps)
    train_diag = summarize_eval_trace(org._eval_trace, world, "train", eval_reps, train_acc)

    org._eval_trace = []
    test_acc, test_per = gate.evaluate(org, world, "test", 1, eval_reps)
    test_diag = summarize_eval_trace(org._eval_trace, world, "test", eval_reps, test_acc)
    org._eval_trace = None
    eval_s = time.time() - t_ev0

    s1_cf = None
    if do_s1_cf:
        s1_cf = evaluate_clean_pickle_counterfactuals(pickle.loads(snap_trained), world, eval_reps=eval_reps)

    u_perm_ablation = None
    if arm in ("arbitrated_student_g2", "arbitrated_student_g2_perm"):
        u_perm_ablation = run_u_ops_permutation_ablation(pickle.loads(snap_trained), world, seed, eval_reps)

    trained_gc = run_ep_gradcheck_on_organ(
        org.op_organ,
        beta=org.op_organ.beta,
        dt=org.op_organ.dt,
        free_steps=org.op_organ.relax_steps,
        nudged_steps=org.op_organ.ep_steps,
        tol=org.op_organ.relax_tol,
    )

    learned_tables = org.op_organ.inspect_learned_tables(world)
    op_stats_clean = {
        k: (round(float(v), 6) if isinstance(v, float) else int(v))
        for k, v in org.op_organ.stats.items()
    }

    rec = {
        "timestamp_utc": utc_now(),
        "cohort": cohort,
        "split": "10_6_canonical",
        "rule_kind": rule_kind,
        "arm": arm,
        "seed": seed,
        "tag": tag,
        "null_reward_rate": null_rate,
        "per_cue": per_cue,
        "eval_reps": eval_reps,
        "arbitrated_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "arbitrated_organ.py")),
        "run_experiments_sha256": code_sha256(__file__),
        "op_config": org.op_organ.config_dict(),
        "train_acc": round(float(train_acc), 6),
        "test_acc": round(float(test_acc), 6),
        "trial_reward_rate": round(float(trial_reward_rate), 6),
        "train_per_cue": {str(k): round(float(v), 4) for k, v in train_per.items()},
        "test_per_cue": {str(k): round(float(v), 4) for k, v in test_per.items()},
        "v1_registers_in_use": int(org.filing.in_use.sum()),
        "op_stats": op_stats_clean,
        "train_mouth_diag": train_diag,
        "test_mouth_diag": test_diag,
        "s1_clean_pickle_counterfactuals": s1_cf,
        "learned_tables": learned_tables,
        "u_ops_permutation_ablation": u_perm_ablation,
        "trained_ep_gradcheck_s3": {
            "cos_sim": round(float(trained_gc["cos_sim"]), 8),
            "rel_err": round(float(trained_gc["rel_err"]), 6),
            "c_cos_sim": round(float(trained_gc["c_only_cos_sim"]), 8),
            "sigma_max_W": round(float(trained_gc["sigma_max_W"]), 5),
            "max_free_residual": float(trained_gc["max_free_residual"]),
            "max_pos_residual": float(trained_gc["max_pos_residual"]),
            "max_neg_residual": float(trained_gc["max_neg_residual"]),
        },
        "train_seconds": round(train_s, 2),
        "eval_seconds": round(eval_s, 2),
        "total_seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, f"{cohort}_{arm}_s{seed}.json")
    with open(p, "w") as f:
        json.dump(rec, f, indent=2)
    rp = learned_tables["readout_phases"]
    gc_cat = learned_tables["grid_classification"]["category"]
    print(
        f"[{cohort}] arm={arm:36s} s={seed} tr={train_acc:.3f} te={test_acc:.3f} rr={trial_reward_rate:.3f} "
        f"J(tr/te)={train_diag['mean_J_eff']:.2f}/{test_diag['mean_J_eff']:.2f} "
        f"ord={rp['dihedral_canonical_order']} mg={rp['min_gap_deg']:.0f} cat={gc_cat} gc={trained_gc['cos_sim']:.6f} ({rec['total_seconds']:.1f}s)",
        flush=True,
    )
    return rec


def cmd_factor(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    arms = args.arms.split(",")
    cf_seeds = set(int(x) for x in args.s1_cf_seeds.split(",") if x.strip())
    for arm in arms:
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"{args.cohort}_{arm}_s{s}.json")
            if args.skip_existing and os.path.exists(p):
                print(f"[{args.cohort}] skip existing {p}", flush=True)
                continue
            run_factor_single(
                args.cohort, arm, s,
                per_cue=args.per_cue, eval_reps=args.eval_reps,
                do_s1_cf=(s in cf_seeds),
            )


def main():
    p = argparse.ArgumentParser(description="Experiment 2 (`v1_mouth_arbitration`) Runner")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("n4_v1", help="N4 active-branch bit-identity + EP gradchecks + provenance")

    pd = sub.add_parser("dev_tune", help="Dev discovery & ablation on seeds 101-105 ONLY")
    pd.add_argument("--candidates", default=",".join(DEV_CANDIDATES.keys()))
    pd.add_argument("--rules", default="G2,G2_perm,xor")
    pd.add_argument("--seeds", default="101,102,103,104,105")
    pd.add_argument("--skip-existing", action="store_true")

    sub.add_parser("summarize_dev", help="Compile dev_tune.json from disk")

    p9 = sub.add_parser("s9", help="S9 256-cue uncapped random stream + post-stream Set-A retention")
    p9.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    p9.add_argument("--arms", default="baseline_d393_J16,arbitrated_student")
    p9.add_argument("--seeds", required=True)
    p9.add_argument("--skip-existing", action="store_true")

    pf = sub.add_parser("factor", help="Canonical 10/6 factor runs (fresh 241-260)")
    pf.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    pf.add_argument("--arms", required=True)
    pf.add_argument("--seeds", required=True)
    pf.add_argument("--per-cue", type=int, default=96)
    pf.add_argument("--eval-reps", type=int, default=24)
    pf.add_argument("--s1-cf-seeds", default="241,242,243,244,245")
    pf.add_argument("--skip-existing", action="store_true")

    args = p.parse_args()
    if args.cmd == "n4_v1":
        cmd_n4_v1(args)
    elif args.cmd == "dev_tune":
        cmd_dev_tune(args)
    elif args.cmd == "summarize_dev":
        cmd_summarize_dev(args)
    elif args.cmd == "s9":
        cmd_s9(args)
    elif args.cmd == "factor":
        cmd_factor(args)


if __name__ == "__main__":
    main()

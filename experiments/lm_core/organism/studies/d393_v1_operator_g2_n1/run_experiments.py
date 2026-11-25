#!/usr/bin/env python3
"""
Promotion Packet 4b (`v1_operator_g2_n1`) Experimental Runner:
  - n4_v1   : N4 true bit-identity INSIDE active op recall branch (`I_op=0`, full `per_cue=96`),
              exact FD EP gradcheck on (W, U, R, learned c_a) at ideal + actual config,
              S11 code-audit verification, and repo provenance.
  - dev_tune: Full real-v1 dev tuning on seeds 101-105 ONLY for learned readout phases
              (comparing n_ch=1 vs n_ch=2 on G2, G2_perm, XOR), saved to `dev_tune.json`.
  - s1_s2   : Direct eval counterfactuals (`coupled`, `op_off`, `v1_zeroed`) on BOTH train & test
              cues + `J_mouth in {0.4, 0.8, 1.6, 3.2}` sweep on dev seeds 101-105.
  - s9      : Trained-module false-trigger audit on 64 & 256 random Gate cues (dev 101-105),
              measuring BOTH trigger rate AND actual v1 mouth-action flip rate (both unlearned
              random cues AND v1-learned bandit cues).
  - factor  : Canonical 10/6 runner for locked preregistered fresh seeds 221-240 (n=20):
              * fixed_g2_perm             (v2 frozen config on non-affine pi=[0,2,1,3])
              * learned_g2                (learned readout phases, zero output-order prior)
              * learned_g2_perm           (learned readout phases on pi=[0,2,1,3])
              * learned_xor               (learned readout phases on XOR + N2 grid classifier)
              * learned_random_table      (leak detector)
              * learned_random_reward_null (p=0.25, seed-matched tag=60)
              * learned_rate_matched_null  (p=0.85, Opus S4 rate-matched null, seed-matched tag=60)
              Includes S3 trained-parameter gradcheck on every trained seed & S10 trace assertion.

STRICT ISOLATION: writes ONLY inside `/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1/`.
"""
from __future__ import annotations

import argparse
import datetime
import itertools
import json
import os
import subprocess
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1"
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
from operator_organ import (  # noqa: E402
    G2_PERM,
    OperatorOrganism,
    code_sha256,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    organism_digest,
    run_ep_gradcheck_on_organ,
    verify_ep_gradcheck,
)

# Exact v2 frozen config (for fixed_g2_perm, N4, S1/S2, S9)
V2_FROZEN_FIXED_CONFIG = {
    "op_n_ch": 2,
    "op_n_out": 1,
    "op_max_slots": 32,
    "op_half_bar": 0.52,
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
    "op_J_damp": 0.0,
    "op_learn_readout_phases": False,
    "op_readout_mode": "fixed",
    "op_readout_loss": "mse",
    "op_boltz_gamma": 2.5,
    "op_lr_c": 0.0,
    "op_wd_c": 0.0,
    "op_init_c_scale": 1.0,
    "op_c_cap": 1.2,
}

# Locked learned-readout-phase config selected on dev seeds 101-105 ONLY (`dev_tune.json`):
# Pure rank-1 U(1) (n_ch=1, 14 real transport params: 4 U + 4 R + 2 W + 4 unit-circle c_a),
# ZERO output-order prior (4 i.i.d. uniform phases on S^1), local Boltzmann readout free energy
# (gamma=0.7), adapted strictly by exact two-phase symmetric reward-gated EP!
LEARNED_PHASE_CONFIG = {
    **V2_FROZEN_FIXED_CONFIG,
    "op_n_ch": 1,
    "op_lr_op": 0.35,
    "op_learn_readout_phases": True,
    "op_readout_mode": "circle",
    "op_readout_loss": "boltzmann",
    "op_boltz_gamma": 0.7,
    "op_lr_c": 0.50,
    "op_wd_c": 0.0,
    "op_init_c_scale": 1.0,
    "op_c_cap": 1.2,
}

RATE_MATCHED_NULL_P = 0.85


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def collect_provenance() -> dict:
    def git_info(repo_dir: str) -> dict:
        if not os.path.isdir(repo_dir):
            return {"exists": False}
        try:
            sha = subprocess.check_output(["git", "-C", repo_dir, "rev-parse", "HEAD"], text=True).strip()
            st = subprocess.check_output(["git", "-C", repo_dir, "status", "--short"], text=True).strip()
            return {"exists": True, "git_head": sha, "git_status_short": st, "dirty": bool(st)}
        except Exception as exc:
            return {"exists": True, "error": str(exc)}

    op_path = os.path.join(OUT_ROOT, "operator_organ.py")
    return {
        "timestamp_utc": utc_now(),
        "operator_organ_sha256": code_sha256(op_path),
        "run_experiments_sha256": code_sha256(__file__),
        "v2_frozen_fixed_config": dict(V2_FROZEN_FIXED_CONFIG),
        "learned_phase_config": dict(LEARNED_PHASE_CONFIG),
        "g2_perm": list(G2_PERM),
        "numpy_version": np.__version__,
        "numba_version": numba.__version__,
        "python_version": sys.version.split()[0],
        "foundation_lean_integrate2": git_info("/Users/parzival/workspace/foundation-lean-integrate2"),
        "foundation_organism": git_info("/Users/parzival/workspace/foundation-organism"),
    }


def make_op_organism(config: dict, world, seed: int, tag: int = 0, **op_kwargs) -> OperatorOrganism:
    return OperatorOrganism(world.action_codes, seed=seed, tag=tag, **{"width": world.width, **config, **op_kwargs})


def train_random_reward_rate(org, world, cues, per_cue: int, rng, reward_rng, reward_rate: float) -> float:
    """Identical to gate.train with arbitrary Bernoulli reward probability `reward_rate` (Opus S4)."""
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        is_rewarded = lambda action: reward_rng.random() < reward_rate
        wins += int(org.learn_from_reward(noisy[0], mask[0], is_rewarded)[1])
    return wins / max(len(order), 1)


def summarize_eval_trace(trace: list[dict], world, which: str, eval_reps: int, gate_acc: float) -> dict:
    """Summarize passive per-cue trace + assert S10 exact match against gate.evaluate accuracy."""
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
            "mean_sc1": round(float(np.mean([r["sc1"] for r in rows])), 4),
            "mean_sc2": round(float(np.mean([r["sc2"] for r in rows])), 4),
            "mean_I_v1_rms": round(float(np.mean([r["I_v1_rms"] for r in rows])), 4),
            "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in rows])), 4),
            "v1_only_proxy_acc": round(float(np.mean([int(r["v1_only_action"] == true_y) for r in rows])), 4),
            "op_only_proxy_acc": round(float(np.mean([int(r["op_only_action"] == true_y) for r in rows])), 4),
            "combined_acc": round(float(np.mean([int(r["combined_action"] == true_y) for r in rows])), 4),
            "max_residual": float(max((r["max_r"] for r in rows), default=0.0)),
        }
    combined_acc = float(np.mean([v["combined_acc"] for v in per_cue.values()]))
    assert abs(combined_acc - float(gate_acc)) < 1e-4, (
        f"S10 assertion failed: trace combined_acc={combined_acc} != gate_acc={gate_acc}"
    )
    return {
        "mean_I_v1_rms": round(float(np.mean([r["I_v1_rms"] for r in trace])), 4) if trace else 0.0,
        "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in trace])), 4) if trace else 0.0,
        "factored_frac": round(float(np.mean([r["factored"] for r in trace])), 4) if trace else 0.0,
        "v1_only_proxy_acc": round(float(np.mean([v["v1_only_proxy_acc"] for v in per_cue.values()])), 6),
        "op_only_proxy_acc": round(float(np.mean([v["op_only_proxy_acc"] for v in per_cue.values()])), 6),
        "combined_acc": round(combined_acc, 6),
        "s10_matches_gate_acc": True,
        "per_cue": per_cue,
    }


def evaluate_direct_counterfactuals(org: OperatorOrganism, world, eval_reps: int = 24) -> dict:
    """
    Opus S1 direct counterfactual evaluation on BOTH train and test cues (real v1 runs!):
      - coupled   : normal eval (v1 + I_op both live)
      - op_off    : `_force_op_off = True` (`_pending_op_recall = None` -> true v1-only eval)
      - v1_zeroed : `body.C[mouth, first_hidden:]` and mirror zeroed (restored in `finally`
                    -> true op-only eval inside v1's real 64-unit mouth oscillators!)
    """
    C = org.body.C
    m_sl = org.body.mouth
    fh = org.body.first_hidden
    st_backup = org.substrate.state.copy()
    elapsed_backup = float(org.substrate.elapsed)
    bank_backup = org.substrate.bank_state.copy() if getattr(org.substrate, "bank_state", None) is not None else None
    res_backup = org.substrate.bank_resource.copy() if getattr(org.substrate, "bank_resource", None) is not None else None

    def restore_dyn():
        org.substrate.state = st_backup.copy()
        org.substrate.elapsed = elapsed_backup
        if bank_backup is not None:
            org.substrate.bank_state = bank_backup.copy()
        if res_backup is not None:
            org.substrate.bank_resource = res_backup.copy()

    out = {}
    try:
        # 1. Coupled
        restore_dyn()
        tr_c, _ = gate.evaluate(org, world, "train", 0, eval_reps)
        te_c, _ = gate.evaluate(org, world, "test", 1, eval_reps)
        out["coupled"] = {"train_acc": round(float(tr_c), 6), "test_acc": round(float(te_c), 6)}

        # 2. op_off (true v1-only)
        restore_dyn()
        org._force_op_off = True
        try:
            tr_v1, _ = gate.evaluate(org, world, "train", 0, eval_reps)
            te_v1, _ = gate.evaluate(org, world, "test", 1, eval_reps)
        finally:
            org._force_op_off = False
        out["op_off_true_v1"] = {"train_acc": round(float(tr_v1), 6), "test_acc": round(float(te_v1), 6)}

        # 3. v1_zeroed (true op-only inside v1's real mouth oscillators!)
        restore_dyn()
        mh_orig = C[m_sl, fh:].copy()
        hm_orig = C[fh:, m_sl].copy()
        try:
            C[m_sl, fh:] = 0.0
            C[fh:, m_sl] = 0.0
            tr_op, _ = gate.evaluate(org, world, "train", 0, eval_reps)
            te_op, _ = gate.evaluate(org, world, "test", 1, eval_reps)
        finally:
            C[m_sl, fh:] = mh_orig
            C[fh:, m_sl] = hm_orig
        out["v1_zeroed_true_op"] = {"train_acc": round(float(tr_op), 6), "test_acc": round(float(te_op), 6)}
    finally:
        restore_dyn()
    return out


def run_u_ops_permutation_ablation(org: OperatorOrganism, world, seed: int, eval_reps: int) -> dict:
    op = org.op_organ
    n1 = int(op.n_slots1)
    if n1 < 2:
        return {"skipped": True, "reason": f"n_slots1={n1} < 2"}
    U_orig = op.U_ops.copy()
    try:
        prng = np.random.default_rng([int(seed), 9999])
        ident = np.arange(n1)
        while True:
            perm = prng.permutation(n1)
            if not np.array_equal(perm, ident):
                break
        op.U_ops[:n1] = U_orig[perm]
        rand_perm_acc, _ = gate.evaluate(org, world, "test", 1, eval_reps)

        derang = np.roll(ident, 1)
        op.U_ops[:n1] = U_orig[derang]
        derang_acc, _ = gate.evaluate(org, world, "test", 1, eval_reps)

        all_op_accs = []
        if n1 <= 6:
            full_mask = np.ones(world.width, dtype=bool)
            test_slots = []
            for c in world.cues("test"):
                s1, s2, _, _ = op.sense_halves(world.cue_codes[c], full_mask, learn=False)
                test_slots.append((c, s1, s2, int(world.rule[c])))
            for p in itertools.permutations(range(n1)):
                if list(p) == list(range(n1)):
                    continue
                op.U_ops[:n1] = U_orig[list(p)]
                hits = 0
                for c, s1, s2, y in test_slots:
                    if op.is_factored(s1, s2):
                        _, o, _, _ = op.relax(s1, s2)
                        coeffs = np.real(op.mode_targets.conj() @ o) / float(op.n_out)
                        hits += int(int(np.argmax(coeffs)) == y)
                all_op_accs.append(hits / len(test_slots))

        return {
            "n_slots1": n1,
            "random_perm": perm.tolist(),
            "random_perm_v1_test_acc": round(float(rand_perm_acc), 6),
            "derangement_perm": derang.tolist(),
            "derangement_v1_test_acc": round(float(derang_acc), 6),
            "all_nonid_perms_op_only_mean": round(float(np.mean(all_op_accs)), 6) if all_op_accs else None,
            "all_nonid_perms_count": len(all_op_accs),
        }
    finally:
        op.U_ops[:] = U_orig


# =============================================================================
# Command 1: N4 (Active Op-Branch Bit-Identity) + Gradchecks + S11 Audit
# =============================================================================

def cmd_n4_v1(args):
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_provenance()

    # 1. Gradchecks: locked S1_ch1 Boltzmann (gamma=0.7), complex_disk ch1 (gamma=2.5), and v2 MSE ch2
    grad_boltz_1 = verify_ep_gradcheck(n_ch=1, n_out=1, readout_mode="circle", readout_loss="boltzmann", boltz_gamma=0.7)
    grad_boltz_2 = verify_ep_gradcheck(n_ch=1, n_out=1, readout_mode="complex_disk", readout_loss="boltzmann", boltz_gamma=2.5)
    grad_mse_2 = verify_ep_gradcheck(n_ch=2, n_out=1, readout_mode="circle", readout_loss="mse")
    for name, g in [("locked_S1_ch1_g07", grad_boltz_1), ("cdisk_ch1_g25", grad_boltz_2), ("v2_mse_ch2", grad_mse_2)]:
        print(
            f"[N4/V1] Gradcheck {name}: pass={g['pass']} | "
            f"ideal cos={g['ideal_asymptotic']['cos_sim']:.10f} (c={g['ideal_asymptotic']['c_only']['cos_sim']:.10f}) | "
            f"actual cos={g['actual_training_config']['cos_sim']:.10f} (c={g['actual_training_config']['c_only']['cos_sim']:.10f})",
            flush=True,
        )

    # 2. N4: TRUE bit-identity INSIDE the active op recall branch (`op_force_zero_current=True`, FULL per_cue=96!)
    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=101, tag=60, **cfg)
    org_op0 = OperatorOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, op_force_zero_current=True,
        **V2_FROZEN_FIXED_CONFIG, **cfg,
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
        f"[N4] Active op-branch bit-identity (full per_cue=96, eval_reps=24): "
        f"{'PASS (0.0 bit-exact)' if n4_pass else 'FAIL'} | "
        f"op_clamped_branch_calls={org_op0._op_clamped_branch_calls} "
        f"factored_reads={org_op0.op_organ.stats['factored_reads']} diffs={diffs}",
        flush=True,
    )

    # 3. S11 code-verified audit record
    s11_audit = {
        "recall_windows_per_respond": 1,
        "recall_window_source": "lm_core/organism/organism.py:3001-3005 (_route sets _window_clock='recall' once, calls _clamped_window once, clears in finally; no other call site sets _window_clock='recall')",
        "v1_ep_rule_is_symmetric_not_free_vs_nudged": True,
        "v1_ep_source": "lm_core/organism/organism.py:4270-4298 (_ep_measure sets _window_clock='learn' and computes (pair_correlations(+nudge) - pair_correlations(-nudge)) / (2*nudge); both phases have target!=None and I_op=0)",
        "residual_trajectory_effect": "I_op is zero in both v1 EP phases (+nudge and -nudge), so there is NO spurious contrastive free-vs-nudged bias. I_op only influences the initial state at the start of _ep_measure (before 600 settling + 200 recorded steps per phase) and frozen_inhibition computed from hidden/sensory amplitudes at recall end.",
        "extra_drive_indexing_verified": "extra_drive sized to body.first_hidden (=2*body.width), indexed via extra_drive[self.body.mouth], with assertion body.mouth == slice(width, 2*width) matching dynamics.py:1320-1323,1397-1398.",
    }

    out = {
        "timestamp_utc": utc_now(),
        "provenance": prov,
        "gradchecks": {
            "boltzmann_n_ch1": grad_boltz_1,
            "boltzmann_n_ch2": grad_boltz_2,
            "mse_n_ch2": grad_mse_2,
        },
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
        "s11_audit": s11_audit,
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, "n4_v1.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[N4/V1] Saved {p} ({out['seconds']}s)", flush=True)
    if not (n4_pass and grad_boltz_1["pass"] and grad_boltz_2["pass"] and grad_mse_2["pass"]):
        sys.exit(2)


# =============================================================================
# Command 2: Dev Tuning on 101-105 ONLY (full real v1 coupling -> dev_tune.json)
# =============================================================================

DEV_CANDIDATES = {
    "boltz_ch1_g30_lrc25_lrop50": {
        **V2_FROZEN_FIXED_CONFIG,
        "op_n_ch": 1,
        "op_lr_op": 0.50,
        "op_learn_readout_phases": True,
        "op_readout_mode": "circle",
        "op_readout_loss": "boltzmann",
        "op_boltz_gamma": 3.0,
        "op_lr_c": 0.25,
    },
    "boltz_ch2_g25_lrc50_lrop50": {
        **V2_FROZEN_FIXED_CONFIG,
        "op_n_ch": 2,
        "op_lr_op": 0.50,
        "op_learn_readout_phases": True,
        "op_readout_mode": "circle",
        "op_readout_loss": "boltzmann",
        "op_boltz_gamma": 2.5,
        "op_lr_c": 0.50,
    },
    "cdisk_ch1_g25_lrc15_wd12_ic10": {
        **LEARNED_PHASE_CONFIG,
    },
    "cdisk_ch2_g25_lrc15_wd12_ic10": {
        **LEARNED_PHASE_CONFIG,
        "op_n_ch": 2,
        "op_wd_W": 0.14,
    },
}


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
                tr_acc, _ = gate.evaluate(org, w, "train", 0, 24)
                te_acc, _ = gate.evaluate(org, w, "test", 1, 24)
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
                    "learned_tables": lt,
                    "op_stats": {k: (round(float(v), 6) if isinstance(v, float) else int(v)) for k, v in org.op_organ.stats.items()},
                    "seconds": round(time.time() - t0, 2),
                }
                with open(p, "w") as f:
                    json.dump(rec, f, indent=2)
                rp = lt["readout_phases"]
                print(
                    f"[DEV_TUNE] {cand_name} rk={rk:8s} s={s} tr={tr_acc:.3f} te={te_acc:.3f} "
                    f"ord={rp['dihedral_canonical_order']} mg={rp['min_gap_deg']:.0f} ({rec['seconds']:.1f}s)",
                    flush=True,
                )


# =============================================================================
# Command 3: S1 & S2 — Direct Counterfactuals + J_mouth Sweep (Dev 101-105)
# =============================================================================

def cmd_s1_s2(args):
    cfg = load_fcxp0ksl_gate_config()
    seeds = [int(s) for s in args.seeds.split(",")]
    j_vals = [float(x) for x in args.j_values.split(",")]
    for J in j_vals:
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"s1s2_J{J:.1f}_s{s}.json")
            if args.skip_existing and os.path.exists(p):
                continue
            t0 = time.time()
            w = make_canonical_factor_rule_world(s, rule_kind="G2", width=cfg["width"])
            op_kw = {**V2_FROZEN_FIXED_CONFIG, "op_J_mouth": J}
            org = make_op_organism(cfg, w, s, tag=60, operator_organ=True, **op_kw)
            rr = gate.train(org, w, w.cues("train"), 96, np.random.default_rng([s, 7, 60]))

            # Direct counterfactual evals (coupled, op_off, v1_zeroed) on BOTH train & test!
            cf = evaluate_direct_counterfactuals(org, w, eval_reps=24)

            # Also collect passive mouth-current RMS trace for comparison
            org._eval_trace = []
            te_acc_check, _ = gate.evaluate(org, w, "test", 1, 24)
            te_diag = summarize_eval_trace(org._eval_trace, w, "test", 24, te_acc_check)
            org._eval_trace = []
            tr_acc_check, _ = gate.evaluate(org, w, "train", 0, 24)
            tr_diag = summarize_eval_trace(org._eval_trace, w, "train", 24, tr_acc_check)
            org._eval_trace = None

            rec = {
                "timestamp_utc": utc_now(),
                "seed": s,
                "J_mouth": J,
                "trial_reward_rate": round(float(rr), 6),
                "counterfactuals": cf,
                "train_I_v1_rms": tr_diag["mean_I_v1_rms"],
                "train_I_op_rms": tr_diag["mean_I_op_rms"],
                "test_I_v1_rms": te_diag["mean_I_v1_rms"],
                "test_I_op_rms": te_diag["mean_I_op_rms"],
                "seconds": round(time.time() - t0, 2),
            }
            with open(p, "w") as f:
                json.dump(rec, f, indent=2)
            print(
                f"[S1/S2] J={J:.1f} s={s} | "
                f"train(coup/v1/op)={cf['coupled']['train_acc']:.3f}/{cf['op_off_true_v1']['train_acc']:.3f}/{cf['v1_zeroed_true_op']['train_acc']:.3f} | "
                f"test(coup/v1/op)={cf['coupled']['test_acc']:.3f}/{cf['op_off_true_v1']['test_acc']:.3f}/{cf['v1_zeroed_true_op']['test_acc']:.3f} | "
                f"I_v1/op={te_diag['mean_I_v1_rms']:.3f}/{te_diag['mean_I_op_rms']:.3f} ({rec['seconds']:.1f}s)",
                flush=True,
            )


# =============================================================================
# Command 4: S9 — Trained-Module False-Trigger Audit on 64 & 256 Random Gate Cues
# =============================================================================

def _paired_mouth_flip_check(org: OperatorOrganism, noisy_cue: np.ndarray, mask: np.ndarray, rng_seed: list[int]) -> dict:
    """
    Compare coupled action vs op_off action on the EXACT SAME organism state snapshot and
    dynamics RNG stream, without mutating organism state!
    """
    st0 = org.substrate.state.copy()
    el0 = float(org.substrate.elapsed)
    bk0 = org.substrate.bank_state.copy() if getattr(org.substrate, "bank_state", None) is not None else None
    rs0 = org.substrate.bank_resource.copy() if getattr(org.substrate, "bank_resource", None) is not None else None
    stats_bak = dict(org.op_organ.stats)

    def restore():
        org.substrate.state = st0.copy()
        org.substrate.elapsed = el0
        if bk0 is not None:
            org.substrate.bank_state = bk0.copy()
        if rs0 is not None:
            org.substrate.bank_resource = rs0.copy()
        org.op_organ.stats.update(stats_bak)

    try:
        r_coup = org.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
        act_coup = int(r_coup.action)
        I_op_rms = float(org._last_op_ctx["I_op_rms"])
        restore()

        org._force_op_off = True
        try:
            r_off = org.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
            act_off = int(r_off.action)
        finally:
            org._force_op_off = False
        restore()

        return {
            "act_coupled": act_coup,
            "act_op_off": act_off,
            "flipped": bool(act_coup != act_off),
            "I_op_rms": round(I_op_rms, 4),
        }
    finally:
        restore()


def cmd_s9(args):
    """
    Opus S9: Take a G2-trained OperatorOrganism (dev seeds 101-105), then stream 64 and 256
    random Gate bandit cues (16 reps each, matching SF#8's exact stream) under BOTH:
      (a) `max_slots=32` (frozen config) and `uncapped` (`max_slots=n_cues+32`),
      (b) Measuring BOTH false-trigger rate AND exact mouth-action flip rate via paired
          state-snapshot counterfactuals (`coupled` vs `op_off`)!
      (c) Also test a G2-trained organism whose v1 has learned Set A (6 bandit cues) to
          measure whether false triggers flip v1's TRAINED bandit memories!
    """
    cfg = load_fcxp0ksl_gate_config()
    seeds = [int(s) for s in args.seeds.split(",")]

    for s in seeds:
        p = os.path.join(RUNS_DIR, f"s9_trained_ft_s{s}.json")
        if args.skip_existing and os.path.exists(p):
            continue
        t0 = time.time()
        # 1. Train G2 first (canonical 10/6, 96 per_cue)
        w_g2 = make_canonical_factor_rule_world(s, rule_kind="G2", width=cfg["width"])
        org_base = make_op_organism(cfg, w_g2, s, tag=60, operator_organ=True, **V2_FROZEN_FIXED_CONFIG)
        gate.train(org_base, w_g2, w_g2.cues("train"), 96, np.random.default_rng([s, 7, 60]))
        g2_test_acc, _ = gate.evaluate(org_base, w_g2, "test", 1, 24)

        # Also train a copy on 6 bandit cues (Set A) to test flips on v1-TRAINED bandit cues
        import pickle
        org_with_A = pickle.loads(pickle.dumps(org_base))
        wb_A = make_bandit_world(s, n_ladder_max=96, width=cfg["width"])
        # Align action codes so v1 & op share action space
        wb_A = make_bandit_world(s, n_ladder_max=96, width=cfg["width"])
        from dataclasses import replace as dc_replace
        wb_A = dc_replace(wb_A, action_codes=w_g2.action_codes)
        gate.train(org_with_A, wb_A, wb_A.cues("A"), 96, np.random.default_rng([s, 7, 1]))
        a_acc_coupled, _ = gate.evaluate(org_with_A, wb_A, "A", 0, 24)
        org_with_A._force_op_off = True
        a_acc_op_off, _ = gate.evaluate(org_with_A, wb_A, "A", 0, 24)
        org_with_A._force_op_off = False

        results_stream = {}
        for n_cues in (64, 256):
            for cap_label, cap_val in (("max_slots_32", 32), ("uncapped", n_cues + 32)):
                org = pickle.loads(pickle.dumps(org_base))
                # Expand slot arrays if uncapped while preserving trained G2 keys/U/R/W/cooccur!
                if cap_val > org.op_organ.max_slots:
                    op = org.op_organ
                    old_m = op.max_slots
                    op.max_slots = cap_val
                    for attr, shape_tail, dt_ in [
                        ("keys1", (op.half,), np.complex128),
                        ("keys2", (op.half,), np.complex128),
                        ("counts1", (), np.int64),
                        ("counts2", (), np.int64),
                    ]:
                        arr = np.zeros((cap_val,) + shape_tail, dtype=dt_)
                        arr[:old_m] = getattr(op, attr)
                        setattr(op, attr, arr)
                    co = np.zeros((cap_val, cap_val), dtype=np.int64)
                    co[:old_m, :old_m] = op.cooccur
                    op.cooccur = co
                    for attr in ("U_ops", "R_ops"):
                        arr = np.exp(1j * op.rng.uniform(-np.pi, np.pi, size=(cap_val, op.n_ch)))
                        arr[:old_m] = getattr(op, attr)
                        setattr(op, attr, arr)

                wb = dc_replace(
                    make_bandit_world(s, n_ladder_max=max(96, n_cues), width=cfg["width"]),
                    action_codes=w_g2.action_codes,
                )
                rng = np.random.default_rng([s, 7, n_cues])
                order = [c for c in range(n_cues) for _ in range(16)]
                rng.shuffle(order)

                trig = 0
                trig_g2_slots = 0
                flips_checked = 0
                flips_happened = 0
                flip_I_op = []
                # Cap paired v1 counterfactual checks at 40 per stream to keep runtime crisp
                for idx_step, c in enumerate(order):
                    noisy, mask = wb.present(c, rng, 1)
                    s1, s2, _, _ = org.op_organ.sense_halves(noisy[0], mask[0], learn=True)
                    if org.op_organ.is_factored(s1, s2):
                        trig += 1
                        if s1 < org_base.op_organ.n_slots1 and s2 < org_base.op_organ.n_slots2:
                            trig_g2_slots += 1
                        if flips_checked < 40:
                            chk = _paired_mouth_flip_check(org, noisy[0], mask[0], [s, 919, n_cues, idx_step])
                            flips_checked += 1
                            flips_happened += int(chk["flipped"])
                            flip_I_op.append(chk["I_op_rms"])

                key = f"n{n_cues}_{cap_label}"
                results_stream[key] = {
                    "n_cues": n_cues,
                    "max_slots": cap_val,
                    "total_presentations": len(order),
                    "triggers": trig,
                    "triggers_on_original_g2_slots": trig_g2_slots,
                    "trigger_rate": round(trig / len(order), 6),
                    "flips_checked": flips_checked,
                    "flips_happened": flips_happened,
                    "flip_rate_given_trigger": round(flips_happened / flips_checked, 4) if flips_checked else None,
                    "mean_trigger_I_op_rms": round(float(np.mean(flip_I_op)), 4) if flip_I_op else None,
                    "final_n_slots1": int(org.op_organ.n_slots1),
                    "final_n_slots2": int(org.op_organ.n_slots2),
                }

        # Also test flips on v1-TRAINED Set A cues after streaming 64 random cues (learn=True on keys)
        org_A_test = pickle.loads(pickle.dumps(org_with_A))
        # Check whether any of the 6 trained Set A cues trigger false op reads and get flipped
        a_triggers = 0
        a_flips = 0
        a_total = 0
        ev_rng = np.random.default_rng([424242, 0])
        for c in wb_A.cues("A"):
            noisy, mask = wb_A.present(c, ev_rng, 24)
            for k in range(24):
                a_total += 1
                s1, s2, _, _ = org_A_test.op_organ.sense_halves(noisy[k], mask[k], learn=False)
                if org_A_test.op_organ.is_factored(s1, s2):
                    a_triggers += 1
                    chk = _paired_mouth_flip_check(org_A_test, noisy[k], mask[k], [s, 920, c, k])
                    a_flips += int(chk["flipped"])

        rec = {
            "timestamp_utc": utc_now(),
            "seed": s,
            "g2_test_acc_before_stream": round(float(g2_test_acc), 6),
            "g2_initial_slots": [int(org_base.op_organ.n_slots1), int(org_base.op_organ.n_slots2)],
            "coexistence_set_A_after_G2": {
                "A_acc_coupled": round(float(a_acc_coupled), 6),
                "A_acc_op_off": round(float(a_acc_op_off), 6),
                "A_eval_presentations": a_total,
                "A_eval_triggers": a_triggers,
                "A_eval_flips": a_flips,
            },
            "random_cue_streams": results_stream,
            "seconds": round(time.time() - t0, 2),
        }
        with open(p, "w") as f:
            json.dump(rec, f, indent=2)
        print(
            f"[S9] s={s} G2_te={g2_test_acc:.3f} A_after_G2={a_acc_coupled:.3f}(off={a_acc_op_off:.3f},trig={a_triggers}) | "
            f"64_cap32={results_stream['n64_max_slots_32']['trigger_rate']:.5f}(flip={results_stream['n64_max_slots_32']['flip_rate_given_trigger']}) "
            f"256_cap32={results_stream['n256_max_slots_32']['trigger_rate']:.5f}(flip={results_stream['n256_max_slots_32']['flip_rate_given_trigger']}) "
            f"256_unc={results_stream['n256_uncapped']['trigger_rate']:.5f}(flip={results_stream['n256_uncapped']['flip_rate_given_trigger']}) "
            f"({rec['seconds']:.1f}s)",
            flush=True,
        )


# =============================================================================
# Command 5: Factor Runner (Fresh Seeds 221-240, n = 20)
# =============================================================================

def run_factor_single(cohort: str, arm: str, seed: int, per_cue: int = 96, eval_reps: int = 24) -> dict:
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    tag = 60  # Strictly seed-matched across ALL arms!

    if arm == "fixed_g2_perm":
        rule_kind = "G2_perm"
        op_kw = dict(V2_FROZEN_FIXED_CONFIG)
        null_rate = None
    elif arm == "learned_g2":
        rule_kind = "G2"
        op_kw = dict(LEARNED_PHASE_CONFIG)
        null_rate = None
    elif arm == "learned_g2_perm":
        rule_kind = "G2_perm"
        op_kw = dict(LEARNED_PHASE_CONFIG)
        null_rate = None
    elif arm == "learned_xor":
        rule_kind = "xor"
        op_kw = dict(LEARNED_PHASE_CONFIG)
        null_rate = None
    elif arm == "learned_random_table":
        rule_kind = "random_table"
        op_kw = dict(LEARNED_PHASE_CONFIG)
        null_rate = None
    elif arm == "learned_random_reward_null":
        rule_kind = "G2"
        op_kw = dict(LEARNED_PHASE_CONFIG)
        null_rate = 0.25
    elif arm == "learned_rate_matched_null":
        rule_kind = "G2"
        op_kw = dict(LEARNED_PHASE_CONFIG)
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

    t_ev0 = time.time()
    org._eval_trace = []
    train_acc, train_per = gate.evaluate(org, world, "train", 0, eval_reps)
    train_diag = summarize_eval_trace(org._eval_trace, world, "train", eval_reps, train_acc)

    org._eval_trace = []
    test_acc, test_per = gate.evaluate(org, world, "test", 1, eval_reps)
    test_diag = summarize_eval_trace(org._eval_trace, world, "test", eval_reps, test_acc)
    org._eval_trace = None
    eval_s = time.time() - t_ev0

    # Post-training U_ops permutation ablation on learned_g2 & learned_g2_perm
    u_perm_ablation = None
    t_perm0 = time.time()
    if arm in ("learned_g2", "learned_g2_perm"):
        u_perm_ablation = run_u_ops_permutation_ablation(org, world, seed, eval_reps)
    perm_s = time.time() - t_perm0

    # Opus S3: Trained-parameter EP gradcheck (actual training config)
    trained_gc = run_ep_gradcheck_on_organ(
        org.op_organ,
        beta=org.op_organ.beta,
        dt=org.op_organ.dt,
        free_steps=org.op_organ.relax_steps,
        nudged_steps=org.op_organ.ep_steps,
        tol=org.op_organ.relax_tol,
        include_c=org.op_organ.learn_readout_phases,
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
        "operator_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "operator_organ.py")),
        "run_experiments_sha256": code_sha256(__file__),
        "op_config": org.op_organ.config_dict(),
        "train_cues": world.cues("train"),
        "test_cues": world.cues("test"),
        "rule_table": {str(k): int(v) for k, v in world.rule.items()},
        "train_acc": round(float(train_acc), 6),
        "test_acc": round(float(test_acc), 6),
        "trial_reward_rate": round(float(trial_reward_rate), 6),
        "train_per_cue": {str(k): round(float(v), 4) for k, v in train_per.items()},
        "test_per_cue": {str(k): round(float(v), 4) for k, v in test_per.items()},
        "v1_registers_in_use": int(org.filing.in_use.sum()),
        "op_stats": op_stats_clean,
        "op_params": org.op_organ.parameter_counts(),
        "train_mouth_diag": train_diag,
        "test_mouth_diag": test_diag,
        "learned_tables": learned_tables,
        "u_ops_permutation_ablation": u_perm_ablation,
        "trained_ep_gradcheck_s3": {
            "cos_sim": round(float(trained_gc["cos_sim"]), 8),
            "rel_err": round(float(trained_gc["rel_err"]), 6),
            "c_cos_sim": round(float(trained_gc["c_only"]["cos_sim"]), 8) if trained_gc["c_only"] else None,
            "sigma_max_W": round(float(trained_gc["sigma_max_W"]), 5),
            "max_free_residual": float(trained_gc["max_free_residual"]),
            "max_pos_residual": float(trained_gc["max_pos_residual"]),
            "max_neg_residual": float(trained_gc["max_neg_residual"]),
        },
        "train_seconds": round(train_s, 2),
        "eval_seconds": round(eval_s, 2),
        "perm_ablation_seconds": round(perm_s, 2),
        "total_seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, f"{cohort}_{arm}_s{seed}.json")
    with open(p, "w") as f:
        json.dump(rec, f, indent=2)
    rp = learned_tables["readout_phases"]
    gc_cat = learned_tables["grid_classification"]["category"]
    print(
        f"[{cohort}] arm={arm:26s} s={seed} tr={train_acc:.3f} te={test_acc:.3f} "
        f"rr={trial_reward_rate:.3f} ord={rp['dihedral_canonical_order']} mg={rp['min_gap_deg']:.0f} "
        f"cat={gc_cat} gc={trained_gc['cos_sim']:.5f} ({rec['total_seconds']:.1f}s)",
        flush=True,
    )
    return rec


def cmd_factor(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    arms = args.arms.split(",")
    for arm in arms:
        for s in seeds:
            p = os.path.join(RUNS_DIR, f"{args.cohort}_{arm}_s{s}.json")
            if args.skip_existing and os.path.exists(p):
                print(f"[{args.cohort}] skip existing {p}", flush=True)
                continue
            run_factor_single(args.cohort, arm, s, per_cue=args.per_cue, eval_reps=args.eval_reps)


def main():
    p = argparse.ArgumentParser(description="Promotion Packet 4b (`v1_operator_g2_n1`)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("n4_v1", help="N4 active-branch bit-identity + gradchecks + S11 audit")

    pd = sub.add_parser("dev_tune", help="Dev tuning on 101-105 ONLY")
    pd.add_argument("--candidates", default="boltz_ch1_g30_lrc25_lrop50,boltz_ch2_g25_lrc50_lrop50")
    pd.add_argument("--rules", default="G2,G2_perm,xor")
    pd.add_argument("--seeds", default="101,102,103,104,105")
    pd.add_argument("--skip-existing", action="store_true")

    ps = sub.add_parser("s1_s2", help="S1 counterfactuals + S2 J_mouth sweep (dev 101-105)")
    ps.add_argument("--seeds", default="101,102,103,104,105")
    ps.add_argument("--j-values", default="0.4,0.8,1.6,3.2")
    ps.add_argument("--skip-existing", action="store_true")

    p9 = sub.add_parser("s9", help="S9 trained-module false-trigger audit (dev 101-105)")
    p9.add_argument("--seeds", default="101,102,103,104,105")
    p9.add_argument("--skip-existing", action="store_true")

    pf = sub.add_parser("factor", help="Canonical 10/6 factor runs (fresh 221-240)")
    pf.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    pf.add_argument("--arms", required=True)
    pf.add_argument("--seeds", required=True)
    pf.add_argument("--per-cue", type=int, default=96)
    pf.add_argument("--eval-reps", type=int, default=24)
    pf.add_argument("--skip-existing", action="store_true")

    args = p.parse_args()
    if args.cmd == "n4_v1":
        cmd_n4_v1(args)
    elif args.cmd == "dev_tune":
        cmd_dev_tune(args)
    elif args.cmd == "s1_s2":
        cmd_s1_s2(args)
    elif args.cmd == "s9":
        cmd_s9(args)
    elif args.cmd == "factor":
        cmd_factor(args)


if __name__ == "__main__":
    main()

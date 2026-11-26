#!/usr/bin/env python3
"""
Next-Wave Physics Track D (`v1_s9_uncapped`) Runner:
  - n4_v1  : N4 active op-branch bit-identity (`I_op=0`), EP gradchecks, v1-core & d1244 provenance.
  - run_a2 : Truly uncapped (`max_slots = 4096`) 6-arm 2x2 + threshold-isolation ablation on
             256-cue x {16, 64}-rep standard (p=0.0) and adversarial (p=0.25) streams.
             Optionally also runs A3 from the exact clean post-G2 snapshot (`--also-run-a3`).
  - run_a3 : Non-vacuous live-`v1` Set-A-Hard retention (`respond` / `learn_from_reward` live stream)
             + targeted adversarial maturity-saturation (`g_mat -> 1.0`) falsifier.

STRICT ISOLATION:
  - Writes ONLY inside `/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped/`.
  - Never modifies any git repository or prior scratch directories.
  - Strictly single-threaded (`OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1`, `ORGANISM_SPARSE=0`,
    `ORGANISM_NOISE_THREAD=0`, `PYTHONDONTWRITEBYTECODE=1`).
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pickle
import subprocess
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped"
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
from lm_core.organism.worlds import World1, make_bandit_world  # noqa: E402
from uncapped_organ import (  # noqa: E402
    ArbitratedOperatorOrganism,
    code_sha256,
    d1244_config_provenance,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    organism_digest,
    verify_ep_gradcheck,
)

# =============================================================================
# Unconfounded 6-Arm 2x2 + Threshold-Isolation Design (A2)
# Every arm shares the EXACT same EP/readout physics (`neg_scale=0.0`,
# `boltz_gamma=0.50`, `wd_W=0.16`, `mouth_beta=6.0`, `half_bar=0.52`, `J_mouth=1.6`);
# ONLY `(min_overlap, min_partner_count)` and `arb_mode` (`fixed` vs `full_local`) vary!
# `strict_router__full_local` is config-identical to d398 `student_boltzmouth_g05`.
# =============================================================================

UNCAPPED_MAX_SLOTS = 4096

SHARED_BASE_CONFIG = {
    "op_n_ch": 1,
    "op_n_out": 1,
    "op_max_slots": 32,
    "op_half_bar": 0.52,
    "op_lr_op": 0.35,
    "op_lr_W": 0.06,
    "op_wd_W": 0.16,
    "op_neg_scale": 0.0,
    "op_beta": 0.05,
    "op_key_rate": 0.02,
    "op_dt": 0.11,
    "op_relax_steps": 250,
    "op_ep_steps": 250,
    "op_relax_tol": 1e-6,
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
    "op_boltz_gamma": 0.50,
    "op_lr_c": 0.50,
}

ARM_CONFIGS = {
    "d393_router__fixed_J16": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 4,
        "op_min_partner_count": 3,
        "op_arb_mode": "fixed",
        "op_mat_target": 0.0,
    },
    "mpc8_only__fixed_J16": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 4,
        "op_min_partner_count": 8,
        "op_arb_mode": "fixed",
        "op_mat_target": 0.0,
    },
    "ov10_only__fixed_J16": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 10,
        "op_min_partner_count": 3,
        "op_arb_mode": "fixed",
        "op_mat_target": 0.0,
    },
    "strict_router__fixed_J16": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 10,
        "op_min_partner_count": 8,
        "op_arb_mode": "fixed",
        "op_mat_target": 0.0,
    },
    "d393_router__full_local": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 4,
        "op_min_partner_count": 3,
        "op_arb_mode": "full_local",
        "op_mat_target": 40.0,
    },
    "strict_router__full_local": {
        **SHARED_BASE_CONFIG,
        "op_min_overlap": 10,
        "op_min_partner_count": 8,
        "op_arb_mode": "full_local",
        "op_mat_target": 40.0,
    },
}

A2_ARMS = [
    "d393_router__fixed_J16",
    "mpc8_only__fixed_J16",
    "ov10_only__fixed_J16",
    "strict_router__fixed_J16",
    "d393_router__full_local",
    "strict_router__full_local",
]

A3_ARMS = [
    "d393_router__fixed_J16",
    "d393_router__full_local",
    "strict_router__full_local",
]


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def collect_v1_provenance() -> dict:
    w2 = "/Users/parzival/workspace/foundation-lean-integrate2"
    sha = subprocess.check_output(["git", "-C", w2, "rev-parse", "HEAD"], text=True).strip()
    status_short = subprocess.check_output(["git", "-C", w2, "status", "--short"], text=True).strip()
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
        "foundation_lean_integrate2_status_short": status_short,
        "v1_core_tree_entries": len(keep),
        "v1_core_tree_sha256": tree_hash,
        "v1_core_max_mtime_utc": max(mtimes.values()),
        "v1_core_file_count": len(mtimes),
        "d1244_config": d1244_config_provenance(),
        "uncapped_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "uncapped_organ.py")),
        "run_s9_uncapped_sha256": code_sha256(__file__),
        "numpy_version": np.__version__,
        "numba_version": numba.__version__,
        "python_version": sys.version.split()[0],
    }


def make_op_organism(config: dict, world: World1, seed: int, tag: int = 60, **op_kwargs) -> ArbitratedOperatorOrganism:
    return ArbitratedOperatorOrganism(
        world.action_codes, seed=seed, tag=tag, **{"width": world.width, **config, **op_kwargs}
    )


def classify_trigger_bucket(
    s1: int, s2: int, g2_bounds: list[int], seta_bounds: list[int]
) -> tuple[str, str]:
    """
    Classify any trigger (s1 >= 0, s2 >= 0) into 4 mutually exclusive, collectively exhaustive buckets:
      - `both_G2` : both halves in original G2 slots
      - `mixed`   : exactly 1 G2 slot + 1 non-G2 slot (either SetA or newly carved)
      - `SetA`    : zero G2 slots and >= 1 Set-A-carved slot
      - `both_new`: both halves newly carved during the stream
    Also returns exact 3x3 origin pair string (`G2|SetA|New` x `G2|SetA|New`).
    """
    def origin(s: int, g2_b: int, sa_b: int) -> str:
        if s < g2_b:
            return "G2"
        if s < sa_b:
            return "SetA"
        return "New"

    o1 = origin(int(s1), int(g2_bounds[0]), int(seta_bounds[0]))
    o2 = origin(int(s2), int(g2_bounds[1]), int(seta_bounds[1]))
    pair = f"{o1}_{o2}"
    if o1 == "G2" and o2 == "G2":
        return "both_G2", pair
    if (o1 == "G2") != (o2 == "G2"):
        return "mixed", pair
    if o1 == "SetA" or o2 == "SetA":
        return "SetA", pair
    return "both_new", pair


def paired_clean_pickle_mouth_flip(
    org: ArbitratedOperatorOrganism,
    noisy_cue: np.ndarray,
    mask: np.ndarray,
    rng_seed: list[int],
    require_factored: bool = True,
) -> dict:
    """
    Clean pickled-copy paired counterfactual (`coupled` vs `op_off`) with ZERO state mutation.
    Explicitly asserts `factored == True` (using both `assert` and runtime `if/raise` so it
    cannot be stripped under `python -O`), preventing unrouted presentations from masquerading as J_eff=0.
    """
    snap = pickle.dumps(org)
    o1 = pickle.loads(snap)
    r_coup = o1.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
    ctx = o1._last_op_ctx
    factored = bool(ctx is not None and ctx["factored"])
    if require_factored:
        assert factored is True, f"paired_clean_pickle_mouth_flip expected factored=True, got ctx={ctx}"
        if not factored:
            raise RuntimeError(f"paired_clean_pickle_mouth_flip: trigger was NOT factored! ctx={ctx}")

    o2 = pickle.loads(snap)
    o2._force_op_off = True
    r_off = o2.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))

    return {
        "factored": factored,
        "act_coupled": int(r_coup.action),
        "act_op_off": int(r_off.action),
        "flipped": bool(int(r_coup.action) != int(r_off.action)),
        "I_op_rms": round(float(ctx["I_op_rms"]), 5),
        "J_eff": round(float(ctx["J_eff"]), 5),
        "k_v1": round(float(ctx["k_v1"]), 5),
        "g_v1": round(float(ctx["g_v1"]), 5),
        "g_coh": round(float(ctx["g_coh"]), 5),
        "g_mat": round(float(ctx["g_mat"]), 5),
        "op_arg_action": int(ctx["op_arg_action"]),
    }


def summarize_trigger_telemetry(rows: list[dict]) -> dict:
    if not rows:
        return {
            "count": 0,
            "all_factored": True,
            "min_overlap": None,
            "mean_k_v1": None,
            "mean_g_v1": None,
            "mean_g_coh": None,
            "mean_g_mat": None,
            "mean_J_eff": None,
            "max_J_eff": None,
            "mean_I_op_rms": None,
        }
    ovs = [r["min_ov"] for r in rows]
    return {
        "count": len(rows),
        "all_factored": bool(all(r["factored"] for r in rows)),
        "min_overlap": {
            "min": int(min(ovs)),
            "median": round(float(np.median(ovs)), 1),
            "max": int(max(ovs)),
        },
        "mean_k_v1": round(float(np.mean([r["k_v1"] for r in rows])), 5),
        "mean_g_v1": round(float(np.mean([r["g_v1"] for r in rows])), 5),
        "mean_g_coh": round(float(np.mean([r["g_coh"] for r in rows])), 5),
        "mean_g_mat": round(float(np.mean([r["g_mat"] for r in rows])), 5),
        "mean_J_eff": round(float(np.mean([r["J_eff"] for r in rows])), 5),
        "max_J_eff": round(float(max(r["J_eff"] for r in rows)), 5),
        "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in rows])), 5),
    }


def evaluate_set_with_flips(
    org: ArbitratedOperatorOrganism,
    world: World1,
    which: str,
    eval_key: int,
    eval_reps: int,
    seed: int,
    tag_id: int,
    max_flip_checks: int = 48,
    skip_op_off_eval: bool = False,
    op_off_acc_override: float | None = None,
) -> dict:
    """
    Evaluate `world.cues(which)` on clean pickled copies (`coupled` and `op_off`),
    plus exact per-presentation trigger count, telemetry, and paired mouth flips
    (spread evenly across all cues up to `max_flip_checks`).
    """
    snap = pickle.dumps(org)
    p1 = pickle.loads(snap)
    acc_coup, per_coup = gate.evaluate(p1, world, which, eval_key, eval_reps)
    if skip_op_off_eval and op_off_acc_override is not None:
        acc_off = float(op_off_acc_override)
        per_off = {}
    else:
        p2 = pickle.loads(snap)
        p2._force_op_off = True
        acc_off, per_off = gate.evaluate(p2, world, which, eval_key, eval_reps)

    cues_list = world.cues(which)
    per_cue_cap = max(1, max_flip_checks // max(len(cues_list), 1))
    ev_rng = np.random.default_rng([gate.EVAL_SEED, eval_key])
    o_chk = pickle.loads(snap)
    tot = 0
    trigs = 0
    flips_checked = 0
    flips_happened = 0
    trig_rows = []
    for c in cues_list:
        noisy, mask = world.present(c, ev_rng, eval_reps)
        cue_checked = 0
        for k in range(eval_reps):
            tot += 1
            s1, s2, sc1, sc2, ov1, ov2 = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                trigs += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                row = {
                    "cue": int(c),
                    "rep": int(k),
                    "s1": int(s1),
                    "s2": int(s2),
                    "min_ov": min(int(ov1), int(ov2)),
                    **tel,
                }
                if flips_checked < max_flip_checks and cue_checked < per_cue_cap:
                    chk = paired_clean_pickle_mouth_flip(
                        o_chk, noisy[k], mask[k], [seed, tag_id, int(c), int(k)], require_factored=True
                    )
                    flips_checked += 1
                    cue_checked += 1
                    flips_happened += int(chk["flipped"])
                    row["flipped"] = bool(chk["flipped"])
                    row["flip_J_eff"] = chk["J_eff"]
                trig_rows.append(row)

    return {
        "acc_coupled": round(float(acc_coup), 6),
        "acc_op_off": round(float(acc_off), 6),
        "per_cue_coupled": {str(k): round(float(v), 4) for k, v in per_coup.items()},
        "per_cue_op_off": {str(k): round(float(v), 4) for k, v in per_off.items()},
        "presentations": tot,
        "triggers": trigs,
        "trigger_rate": round(trigs / max(tot, 1), 6),
        "flips_checked": flips_checked,
        "flips_happened": flips_happened,
        "flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
        "trigger_telemetry": summarize_trigger_telemetry(trig_rows),
    }


# =============================================================================
# Command 1: N4 Active Op-Branch Bit-Identity + Gradchecks + Provenance
# =============================================================================

def cmd_n4_v1(args):
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()

    gc_pos = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0)
    gc_mix = verify_ep_gradcheck(boltz_gamma=0.70, neg_scale=1.0 / 3.0)
    for name, g in [("pos_only_g05_ns00", gc_pos), ("mixed_reward_g07_ns33", gc_mix)]:
        print(
            f"[N4/V1] {name} ({g['gradcheck_mode']}): pass={g['pass']} | "
            f"ideal cos={g['ideal_asymptotic']['cos_sim']:.10f} | "
            f"actual cos={g['actual_training_config']['cos_sim']:.10f}",
            flush=True,
        )

    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=101, tag=60, **cfg)
    org_op0 = ArbitratedOperatorOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, op_force_zero_current=True,
        **ARM_CONFIGS["strict_router__full_local"], **cfg,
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
        f"op_clamped_branch_calls={org_op0._op_clamped_branch_calls} factored={org_op0.op_organ.stats['factored_reads']}",
        flush=True,
    )

    out = {
        "timestamp_utc": utc_now(),
        "provenance": prov,
        "gradchecks": {"pos_only_g05_ns00": gc_pos, "mixed_reward_g07_ns33": gc_mix},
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
    if not (n4_pass and gc_pos["pass"] and gc_mix["pass"]):
        sys.exit(2)


# =============================================================================
# Core A1 + A2: Truly Uncapped (max_slots=4096) 6-Arm 2x2 + Threshold Isolation
# =============================================================================

def run_uncapped_256_stream(
    org_start: ArbitratedOperatorOrganism,
    w_g2: World1,
    wb_A: World1,
    g2_bounds: list[int],
    seta_bounds: list[int],
    seed: int,
    reps_per_cue: int,
    adversarial_reward_p: float,
    v1_digest_pre: dict,
    pre_a_op_off_acc: float,
    max_flip_checks: int = 40,
    max_logged_triggers: int = 250,
) -> tuple[dict, dict]:
    """Run truly uncapped (max_slots=4096) 256-cue x reps_per_cue stream with full A1 instrumentation."""
    o_s = pickle.loads(pickle.dumps(org_start))
    o_s.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
    o_s.op_organ.reset_saturation_counters()

    wb_rand = replace(
        make_bandit_world(seed + 10000, n_ladder_max=256, width=w_g2.width),
        action_codes=w_g2.action_codes,
    )
    rng = np.random.default_rng([seed, 7, 256, reps_per_cue])
    rew_rng = np.random.default_rng([seed, 8, 256, reps_per_cue])
    order = [c for c in range(256) for _ in range(reps_per_cue)]
    rng.shuffle(order)

    buckets = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
    origin_pairs: dict[str, int] = {}
    trig_rows_all = []
    trig_rows_saved = []
    flips_checked = 0
    flips_happened = 0
    flip_rows = []
    adv_ep_pos = 0
    adv_ep_neg = 0

    for idx_step, c in enumerate(order):
        noisy, mask = wb_rand.present(c, rng, 1)
        s1, s2, sc1, sc2, ov1, ov2 = o_s.op_organ.sense_halves(noisy[0], mask[0], learn=True)
        if o_s.op_organ.is_factored(s1, s2):
            bkt, opair = classify_trigger_bucket(s1, s2, g2_bounds, seta_bounds)
            buckets[bkt] += 1
            origin_pairs[opair] = origin_pairs.get(opair, 0) + 1

            tel = o_s.inspect_trigger_arbitration(noisy[0], mask[0], s1, s2)
            assert tel["factored"] is True
            if not tel["factored"]:
                raise RuntimeError("Trigger telemetry returned factored=False inside is_factored branch!")

            if adversarial_reward_p > 0.0:
                x2, o_st, _, _ = o_s.op_organ.relax(s1, s2)
                act_r = int(rew_rng.integers(0, 4))
                rew_r = int(rew_rng.random() < adversarial_reward_p)
                o_s.op_organ.ep_update(s1, s2, (x2, o_st), act_r, rew_r)
                if rew_r == 1:
                    adv_ep_pos += 1
                else:
                    adv_ep_neg += 1

            rec_t = {
                "step": int(idx_step),
                "cue": int(c),
                "s1": int(s1),
                "s2": int(s2),
                "bucket": bkt,
                "origin_pair": opair,
                "min_ov": min(int(ov1), int(ov2)),
                "min_sc": round(min(float(sc1), float(sc2)), 4),
                **tel,
            }

            if flips_checked < max_flip_checks:
                chk = paired_clean_pickle_mouth_flip(
                    o_s,
                    noisy[0],
                    mask[0],
                    [seed, 919, reps_per_cue, int(round(adversarial_reward_p * 100)), idx_step],
                    require_factored=True,
                )
                flips_checked += 1
                flips_happened += int(chk["flipped"])
                rec_t["flip_checked"] = True
                rec_t["flipped"] = bool(chk["flipped"])
                rec_t["flip_J_eff"] = chk["J_eff"]
                rec_t["flip_I_op_rms"] = chk["I_op_rms"]
                flip_rows.append(chk)

            trig_rows_all.append(rec_t)
            if len(trig_rows_saved) < max_logged_triggers:
                trig_rows_saved.append(rec_t)

    # Hard A1 uncapped assertions (runtime-enforced, immune to python -O)
    final_s1 = int(o_s.op_organ.n_slots1)
    final_s2 = int(o_s.op_organ.n_slots2)
    sat_s1 = int(o_s.op_organ.stats["saturation_hits_s1"])
    sat_s2 = int(o_s.op_organ.stats["saturation_hits_s2"])
    assert final_s1 < UNCAPPED_MAX_SLOTS and final_s2 < UNCAPPED_MAX_SLOTS
    assert sat_s1 == 0 and sat_s2 == 0
    if not (final_s1 < UNCAPPED_MAX_SLOTS and final_s2 < UNCAPPED_MAX_SLOTS and sat_s1 == 0 and sat_s2 == 0):
        raise RuntimeError(
            f"A1 UNCAPPED VIOLATION: n_slots=({final_s1},{final_s2}), max={UNCAPPED_MAX_SLOTS}, sat=({sat_s1},{sat_s2})"
        )
    if sum(buckets.values()) != len(trig_rows_all):
        raise RuntimeError("Trigger bucket sum mismatch!")
    if organism_digest(o_s) != v1_digest_pre:
        raise RuntimeError("A2 invariant violated: v1 state changed during sense_halves-only stream!")

    trig_total = len(trig_rows_all)
    stream_stats = {
        "n_cues": 256,
        "reps_per_cue": int(reps_per_cue),
        "total_presentations": len(order),
        "max_slots": int(o_s.op_organ.max_slots),
        "adversarial_reward_p": float(adversarial_reward_p),
        "final_n_slots1": final_s1,
        "final_n_slots2": final_s2,
        "saturation_hits_s1": sat_s1,
        "saturation_hits_s2": sat_s2,
        "first_saturation_step_s1": int(o_s.op_organ.stats["first_saturation_step_s1"]),
        "first_saturation_step_s2": int(o_s.op_organ.stats["first_saturation_step_s2"]),
        "uncapped_zero_saturation_verified": True,
        "v1_digest_unchanged_verified": True,
        "triggers": trig_total,
        "trigger_rate": round(trig_total / len(order), 6),
        "trigger_buckets": buckets,
        "trigger_origin_pairs": origin_pairs,
        "trigger_telemetry_all": summarize_trigger_telemetry(trig_rows_all),
        "adv_ep_pos_updates": adv_ep_pos,
        "adv_ep_neg_trials": adv_ep_neg,
        "flips_checked": flips_checked,
        "flips_happened": flips_happened,
        "flip_checks_all_factored": bool(all(r["factored"] for r in flip_rows)),
        "flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
        "mean_flip_check_J_eff": round(float(np.mean([r["J_eff"] for r in flip_rows])), 5) if flip_rows else None,
        "mean_flip_check_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in flip_rows])), 5) if flip_rows else None,
        "triggers_logged_sample_count": len(trig_rows_saved),
        "trigger_log_sample": trig_rows_saved,
    }

    # Post-stream evaluations (clean pickled copies; v1_digest unchanged so op_off is bit-identical to pre)
    snap_post = pickle.dumps(o_s)
    p_g2 = pickle.loads(snap_post)
    g2_post_acc, _ = gate.evaluate(p_g2, w_g2, "test", 1, 24)
    post_A = evaluate_set_with_flips(
        o_s, wb_A, "A", eval_key=0, eval_reps=24, seed=seed,
        tag_id=920 + reps_per_cue + int(round(adversarial_reward_p * 100)),
        max_flip_checks=24,
        skip_op_off_eval=True,
        op_off_acc_override=pre_a_op_off_acc,
    )
    post_eval = {
        "G2_test_acc_post_stream": round(float(g2_post_acc), 6),
        "A_acc_coupled": post_A["acc_coupled"],
        "A_acc_op_off": post_A["acc_op_off"],
        "A_eval_presentations": post_A["presentations"],
        "A_eval_triggers": post_A["triggers"],
        "A_eval_flips": post_A["flips_happened"],
        "A_eval_trigger_telemetry": post_A["trigger_telemetry"],
    }
    return stream_stats, post_eval


def train_post_g2_base(arm: str, seed: int) -> tuple[ArbitratedOperatorOrganism, World1, float, list[int], dict]:
    cfg = load_fcxp0ksl_gate_config()
    op_kw = dict(ARM_CONFIGS[arm])
    w_g2 = make_canonical_factor_rule_world(seed, rule_kind="G2", width=cfg["width"])
    org = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **op_kw)
    gate.train(org, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_pre_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(org)), w_g2, "test", 1, 24)
    g2_bounds = [int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)]
    lt = org.op_organ.inspect_learned_tables(w_g2)
    return org, w_g2, float(g2_pre_acc), g2_bounds, lt


def run_a2_single(
    cohort: str,
    arm: str,
    seed: int,
    pre_g2_bundle: tuple | None = None,
) -> dict:
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    if pre_g2_bundle is None:
        org_g2, w_g2, g2_pre_acc, g2_bounds, lt_g2 = train_post_g2_base(arm, seed)
    else:
        org_g2, w_g2, g2_pre_acc, g2_bounds, lt_g2 = pre_g2_bundle

    org = pickle.loads(pickle.dumps(org_g2))
    # Train disjoint Set A (6 bandit cues) matching d398 S9
    wb_A = replace(
        make_bandit_world(seed, n_ladder_max=256, width=cfg["width"]),
        action_codes=w_g2.action_codes,
    )
    gate.train(org, wb_A, wb_A.cues("A"), 96, np.random.default_rng([seed, 7, 1]))
    seta_bounds = [int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)]
    v1_digest_pre = organism_digest(org)
    v1_regs_pre = int(org.filing.in_use.sum())

    pre_A = evaluate_set_with_flips(org, wb_A, "A", eval_key=0, eval_reps=24, seed=seed, tag_id=910, max_flip_checks=24)

    s16_std, post16_std = run_uncapped_256_stream(
        org, w_g2, wb_A, g2_bounds, seta_bounds, seed, reps_per_cue=16, adversarial_reward_p=0.0,
        v1_digest_pre=v1_digest_pre, pre_a_op_off_acc=pre_A["acc_op_off"], max_flip_checks=40,
    )
    s16_adv, post16_adv = run_uncapped_256_stream(
        org, w_g2, wb_A, g2_bounds, seta_bounds, seed, reps_per_cue=16, adversarial_reward_p=0.25,
        v1_digest_pre=v1_digest_pre, pre_a_op_off_acc=pre_A["acc_op_off"], max_flip_checks=40,
    )
    s64_std, post64_std = run_uncapped_256_stream(
        org, w_g2, wb_A, g2_bounds, seta_bounds, seed, reps_per_cue=64, adversarial_reward_p=0.0,
        v1_digest_pre=v1_digest_pre, pre_a_op_off_acc=pre_A["acc_op_off"], max_flip_checks=24,
    )
    s64_adv, post64_adv = run_uncapped_256_stream(
        org, w_g2, wb_A, g2_bounds, seta_bounds, seed, reps_per_cue=64, adversarial_reward_p=0.25,
        v1_digest_pre=v1_digest_pre, pre_a_op_off_acc=pre_A["acc_op_off"], max_flip_checks=24,
    )

    rec = {
        "timestamp_utc": utc_now(),
        "track": "A1_A2_uncapped_s9",
        "cohort": cohort,
        "arm": arm,
        "seed": seed,
        "uncapped_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "uncapped_organ.py")),
        "run_s9_uncapped_sha256": code_sha256(__file__),
        "op_config": org.op_organ.config_dict(),
        "g2_test_acc_pre_stream": round(float(g2_pre_acc), 6),
        "g2_exact_pre_stream": bool(lt_g2["grid_classification"].get("exact_rule_match", False)),
        "g2_slot_bounds": g2_bounds,
        "seta_slot_bounds": seta_bounds,
        "v1_registers_in_use_pre": v1_regs_pre,
        "pre_stream_set_A": {
            "A_acc_coupled": pre_A["acc_coupled"],
            "A_acc_op_off": pre_A["acc_op_off"],
            "A_eval_triggers": pre_A["triggers"],
            "A_eval_flips": pre_A["flips_happened"],
        },
        "stream_16_std": s16_std,
        "post_16_std": post16_std,
        "stream_16_adv": s16_adv,
        "post_16_adv": post16_adv,
        "stream_64_std": s64_std,
        "post_64_std": post64_std,
        "stream_64_adv": s64_adv,
        "post_64_adv": post64_adv,
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, f"a2_{cohort}_{arm}_s{seed}.json")
    with open(p, "w") as f:
        json.dump(rec, f, indent=2)
    print(
        f"[A2:{cohort}] arm={arm:26s} s={seed} G2={g2_pre_acc:.3f} | "
        f"16std:tr={s16_std['triggers']:3d}({s16_std['trigger_rate']:.5f}) fl={s16_std['flips_happened']:2d}/{s16_std['flips_checked']:2d} | "
        f"16adv:G2={post16_adv['G2_test_acc_post_stream']:.3f} | "
        f"64std:tr={s64_std['triggers']:4d}({s64_std['trigger_rate']:.5f}) fl={s64_std['flips_happened']:2d}/{s64_std['flips_checked']:2d} | "
        f"64adv:G2={post64_adv['G2_test_acc_post_stream']:.3f} | "
        f"slots64=({s64_std['final_n_slots1']},{s64_std['final_n_slots2']}) ({rec['seconds']:.1f}s)",
        flush=True,
    )
    return rec


# =============================================================================
# Core A3: Non-Vacuous Live-v1 Set-A-Hard Retention + Maturity Saturation
# =============================================================================

def make_set_a_hard_and_stream_worlds(w_g2: World1, seed: int) -> tuple[World1, World1, dict]:
    """
    Construct a genuinely non-vacuous Set-A-Hard (6 cues) + Live-v1 Stream (32 cues) sharing halves
    with BOTH G2 and each other so Set-A-Hard cues genuinely route to `op_organ` and CAN fail!

    Set-A-Hard (6 cues, indices 0..5):
      - Cue 0 (`bridge_G2_f1`): (G2_half1[f1=0], h2_br0)  -> action = (w_g2.rule[0] + 1) % 4
      - Cue 1 (`bridge_G2_f2`): (h1_br0, G2_half2[f2=0])  -> action = (w_g2.rule[0] + 2) % 4
      - Cues 2..5 (`block_2x2`): (h1_A0, h1_A1) x (h2_A0, h2_A1) -> rule [0, 1, 2, 3] (or seed-permuted)
        Every cue in block_2x2 has degree d1=2, d2=2 -> genuinely factored (`is_factored==True`)
        and mature (`pos_ep >> 40 -> g_mat == 1.0`) right after Set-A-Hard training!

    Live-v1 Stream (32 cues, indices 0..31):
      - Cue 0 (`bridge_partner_0`): (h1_st0, h2_br0) -> conflicting action = (rule_A[0] + 2) % 4
        Gives `h2_br0` a 2nd partner so Cue 0 (`bridge_G2_f1`) becomes FACTORED during the stream!
      - Cue 1 (`bridge_partner_1`): (h1_br0, h2_st0) -> conflicting action = (rule_A[1] + 2) % 4
        Gives `h1_br0` a 2nd partner so Cue 1 (`bridge_G2_f2`) becomes FACTORED during the stream!
      - Cue 2 (`conflict_A_0`):     (h1_A0, h2_st1)  -> conflicting action = (rule_A[2] + 2) % 4
      - Cue 3 (`conflict_A_1`):     (h1_st1, h2_A0)  -> conflicting action = (rule_A[2] + 1) % 4
      - Cue 4 (`conflict_A_2`):     (h1_A1, h2_st2)  -> conflicting action = (rule_A[5] + 2) % 4
      - Cue 5 (`conflict_A_3`):     (h1_st2, h2_A1)  -> conflicting action = (rule_A[5] + 1) % 4
        (Also pair (h1_st1, h2_st1) and (h1_st2, h2_st2) so h1_st*, h2_st* gain 2 partners and
        genuinely fire conflicting EP updates into h1_A0, h1_A1, h2_A0, h2_A1!)
      - Cues 6..7 (`conflict_cross_0,1`): (h1_st1, h2_st1) and (h1_st2, h2_st2) -> conflicting actions!
      - Cues 8..31 (24 random bandit cues): pure random phases, balanced actions!
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 301, int(seed)])

    g2_h1_0 = w_g2.cue_codes[0, :half].copy()        # f1 = 0
    g2_h2_0 = w_g2.cue_codes[0, half:].copy()        # f2 = 0

    h1_br0, h2_br0 = rng.uniform(-np.pi, np.pi, size=(2, half))
    h1_A0, h1_A1, h2_A0, h2_A1 = rng.uniform(-np.pi, np.pi, size=(4, half))
    h1_st0, h2_st0, h1_st1, h2_st1, h1_st2, h2_st2 = rng.uniform(-np.pi, np.pi, size=(6, half))

    a_codes = np.stack([
        np.concatenate([g2_h1_0, h2_br0]),   # 0: bridge_G2_f1
        np.concatenate([h1_br0, g2_h2_0]),   # 1: bridge_G2_f2
        np.concatenate([h1_A0, h2_A0]),      # 2: block (0,0)
        np.concatenate([h1_A0, h2_A1]),      # 3: block (0,1)
        np.concatenate([h1_A1, h2_A0]),      # 4: block (1,0)
        np.concatenate([h1_A1, h2_A1]),      # 5: block (1,1)
    ])
    # Assign balanced, non-trivial Set-A-Hard actions (with an asymmetric 2x2 table [a,a,a,b] that
    # resists rank-1 U(1) separation AND conflicts with stream perturbations!)
    perm = rng.permutation(4).tolist()
    a_rule = {
        0: int((w_g2.rule[0] + 1) % 4),
        1: int((w_g2.rule[0] + 2) % 4),
        2: int(perm[0]),
        3: int(perm[0]),
        4: int(perm[0]),
        5: int(perm[2]),
    }
    w_setA_hard = World1(
        cue_codes=a_codes,
        action_codes=w_g2.action_codes,
        rule=a_rule,
        sets={"A_hard": list(range(6)), "A_bridge": [0, 1], "A_block": [2, 3, 4, 5]},
    )

    # Stream cues (32 total): 8 structured half-sharing overlap cues + 24 pure random cues
    overlap_codes = np.stack([
        np.concatenate([h1_st0, h2_br0]),    # 0: pairs with bridge_G2_f1's h2_br0
        np.concatenate([h1_br0, h2_st0]),    # 1: pairs with bridge_G2_f2's h1_br0
        np.concatenate([h1_A0, h2_st1]),     # 2: conflicts with A_block h1_A0
        np.concatenate([h1_st1, h2_A0]),     # 3: conflicts with A_block h2_A0
        np.concatenate([h1_A1, h2_st2]),     # 4: conflicts with A_block h1_A1
        np.concatenate([h1_st2, h2_A1]),     # 5: conflicts with A_block h2_A1
        np.concatenate([h1_st1, h2_st1]),    # 6: gives h1_st1, h2_st1 degree 2!
        np.concatenate([h1_st2, h2_st2]),    # 7: gives h1_st2, h2_st2 degree 2!
    ])
    rand_codes = rng.uniform(-np.pi, np.pi, size=(24, w_g2.width))
    st_codes = np.concatenate([overlap_codes, rand_codes], axis=0)
    st_rule = {
        0: int((a_rule[0] + 2) % 4),
        1: int((a_rule[1] + 2) % 4),
        2: int(perm[1]),
        3: int(perm[3]),
        4: int(perm[3]),
        5: int(perm[1]),
        6: int(perm[1]),
        7: int(perm[3]),
    }
    rand_acts = rng.permutation(np.array([i % 4 for i in range(24)]))
    for i in range(24):
        st_rule[8 + i] = int(rand_acts[i])

    w_stream = World1(
        cue_codes=st_codes,
        action_codes=w_g2.action_codes,
        rule=st_rule,
        sets={"stream": list(range(32)), "overlap": list(range(8)), "random": list(range(8, 32))},
    )
    meta = {
        "set_A_hard_rule": a_rule,
        "stream_overlap_rule": {k: st_rule[k] for k in range(8)},
        "n_stream_cues": 32,
        "n_overlap_cues": 8,
        "n_random_cues": 24,
    }
    return w_setA_hard, w_stream, meta


def make_spurious_maturity_world(w_g2: World1, seed: int) -> World1:
    """
    3x3 spurious compositional block (9 cues: 6 trained in a 6-cycle so every half has exact degree 2,
    3 held-out spurious recombinations NEVER shown to v1 so k_v1 ~ 0.42 -> g_v1 ~ 0.97!).
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 404, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    # 6-cycle trained pairs: (0,0)=0, (0,1)=1, (1,1)=4, (1,2)=5, (2,2)=8, (2,0)=6
    train_cues = [0, 1, 4, 5, 8, 6]
    heldout_cues = [2, 3, 7]  # (0,2), (1,0), (2,1)
    # Deterministic random spurious actions (independent of G2)
    acts = rng.integers(0, 4, size=9).tolist()
    rule = {c: int(acts[c]) for c in range(9)}
    return World1(
        cue_codes=codes,
        action_codes=w_g2.action_codes,
        rule=rule,
        sets={"train": train_cues, "heldout": heldout_cues},
    )


def run_a3_single(
    cohort: str,
    arm: str,
    seed: int,
    pre_g2_bundle: tuple | None = None,
) -> dict:
    t0 = time.time()
    if pre_g2_bundle is None:
        org_g2, w_g2, g2_pre_acc, g2_bounds, lt_g2 = train_post_g2_base(arm, seed)
    else:
        org_g2, w_g2, g2_pre_acc, g2_bounds, lt_g2 = pre_g2_bundle

    org = pickle.loads(pickle.dumps(org_g2))
    w_setA_hard, w_stream, meta_a3 = make_set_a_hard_and_stream_worlds(w_g2, seed)

    # Train Set-A-Hard (6 cues x 96 reps = 576 trials)
    gate.train(org, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    seta_bounds = [int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)]
    v1_regs_after_seta = int(org.filing.in_use.sum())
    v1_digest_after_seta = organism_digest(org)

    g2_after_seta, _ = gate.evaluate(pickle.loads(pickle.dumps(org)), w_g2, "test", 1, 24)
    pre_A_hard = evaluate_set_with_flips(org, w_setA_hard, "A_hard", eval_key=0, eval_reps=24, seed=seed, tag_id=930)

    # Helper: run live-v1 stream (32 cues x 16 reps = 512 REAL v1 presentations!)
    def run_live_v1_stream(mode: str) -> dict:
        o_l = pickle.loads(pickle.dumps(org))
        o_l.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        o_l.op_organ.reset_saturation_counters()

        rng = np.random.default_rng([seed, 7, 332])
        rew_rng = np.random.default_rng([seed, 8, 332])
        order = [c for c in w_stream.cues("stream") for _ in range(16)]
        rng.shuffle(order)

        buckets = {"both_G2": 0, "mixed": 0, "SetA": 0, "both_new": 0}
        origin_pairs: dict[str, int] = {}
        trig_rows = []
        flips_checked = 0
        flips_happened = 0
        wins = 0

        for idx_step, c in enumerate(order):
            noisy, mask = w_stream.present(c, rng, 1)
            if mode == "live_v1_std":
                o_l.respond(noisy[0], mask[0], learn=True)
            elif mode == "live_v1_adv":
                if c < 8:
                    # Conflicting deterministic reward on structured overlap cues
                    is_rew = lambda act, c=c: w_stream.reward(c, act)
                else:
                    # Random p=0.25 adversarial reward on random bandit cues
                    is_rew = lambda act: bool(rew_rng.random() < 0.25)
                _, r_flag = o_l.learn_from_reward(noisy[0], mask[0], is_rew)
                wins += int(r_flag)
            else:
                raise ValueError(mode)

            ctx = o_l._last_op_ctx
            if ctx is not None and ctx["factored"]:
                s1, s2 = int(ctx["s1"]), int(ctx["s2"])
                bkt, opair = classify_trigger_bucket(s1, s2, g2_bounds, seta_bounds)
                buckets[bkt] += 1
                origin_pairs[opair] = origin_pairs.get(opair, 0) + 1
                row = {
                    "step": int(idx_step),
                    "cue": int(c),
                    "is_overlap_cue": bool(c < 8),
                    "s1": s1,
                    "s2": s2,
                    "bucket": bkt,
                    "origin_pair": opair,
                    "min_ov": min(int(ctx["ov1"]), int(ctx["ov2"])),
                    "factored": True,
                    "k_v1": round(float(ctx["k_v1"]), 5),
                    "g_v1": round(float(ctx["g_v1"]), 5),
                    "g_coh": round(float(ctx["g_coh"]), 5),
                    "g_mat": round(float(ctx["g_mat"]), 5),
                    "J_eff": round(float(ctx["J_eff"]), 5),
                    "I_op_rms": round(float(ctx["I_op_rms"]), 5),
                }
                if flips_checked < 40:
                    chk = paired_clean_pickle_mouth_flip(
                        o_l, noisy[0], mask[0], [seed, 940 if mode == "live_v1_std" else 941, idx_step],
                        require_factored=True,
                    )
                    flips_checked += 1
                    flips_happened += int(chk["flipped"])
                    row["flipped"] = bool(chk["flipped"])
                trig_rows.append(row)

        sat_s1 = int(o_l.op_organ.stats["saturation_hits_s1"])
        sat_s2 = int(o_l.op_organ.stats["saturation_hits_s2"])
        if not (o_l.op_organ.n_slots1 < UNCAPPED_MAX_SLOTS and o_l.op_organ.n_slots2 < UNCAPPED_MAX_SLOTS and sat_s1 == 0 and sat_s2 == 0):
            raise RuntimeError("A3 live-v1 stream hit slot saturation!")
        v1_changed = (organism_digest(o_l) != v1_digest_after_seta)
        if not v1_changed:
            raise RuntimeError("A3 live-v1 invariant violated: v1 state did NOT change during live stream!")

        post_A_hard = evaluate_set_with_flips(
            o_l, w_setA_hard, "A_hard", eval_key=0, eval_reps=24, seed=seed,
            tag_id=950 if mode == "live_v1_std" else 951,
        )
        g2_post_coup, _ = gate.evaluate(pickle.loads(pickle.dumps(o_l)), w_g2, "test", 1, 24)
        o_g2_off = pickle.loads(pickle.dumps(o_l))
        o_g2_off._force_op_off = True
        g2_post_off, _ = gate.evaluate(o_g2_off, w_g2, "test", 1, 24)

        return {
            "mode": mode,
            "n_cues": 32,
            "reps_per_cue": 16,
            "total_presentations": len(order),
            "v1_registers_before": v1_regs_after_seta,
            "v1_registers_after": int(o_l.filing.in_use.sum()),
            "v1_digest_changed_verified": bool(v1_changed),
            "stream_reward_rate": round(wins / len(order), 5) if mode == "live_v1_adv" else None,
            "final_n_slots1": int(o_l.op_organ.n_slots1),
            "final_n_slots2": int(o_l.op_organ.n_slots2),
            "saturation_hits_s1": sat_s1,
            "saturation_hits_s2": sat_s2,
            "triggers": len(trig_rows),
            "trigger_rate": round(len(trig_rows) / len(order), 6),
            "trigger_buckets": buckets,
            "trigger_origin_pairs": origin_pairs,
            "trigger_telemetry_all": summarize_trigger_telemetry(trig_rows),
            "stream_flips_checked": flips_checked,
            "stream_flips_happened": flips_happened,
            "stream_flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
            "post_set_A_hard": post_A_hard,
            "post_G2_coupled": round(float(g2_post_coup), 6),
            "post_G2_op_off": round(float(g2_post_off), 6),
        }

    live_std = run_live_v1_stream("live_v1_std")
    live_adv = run_live_v1_stream("live_v1_adv")

    # Fork A3c: Targeted Adversarial Maturity-Saturation Stress (g_mat -> 1.0 Falsifier)
    w_spur = make_spurious_maturity_world(w_g2, seed)
    o_mat = pickle.loads(pickle.dumps(org))
    o_mat.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
    o_mat.op_organ.reset_saturation_counters()

    checkpoints = [0, 8, 16, 24, 32, 64]
    spur_rng = np.random.default_rng([seed, 7, 404])
    mat_trajectory = []
    cum_trials = 0
    cum_rewards = 0
    ep_pos_before = int(o_mat.op_organ.stats["ep_pos_updates"])

    def eval_mat_checkpoint(reps_done: int) -> dict:
        ev_reps_g2_a = 24 if reps_done in (0, 64) else 12
        ev_reps_ho = 12
        # Identify the 3 spurious u-slots and 3 spurious v-slots (read-only match)
        full_m = np.ones(w_spur.width, dtype=bool)
        half = w_spur.width // 2
        u_slots, v_slots = [], []
        for i in range(3):
            z1 = np.exp(1j * w_spur.cue_codes[3 * i, :half])
            s1, sc1, _ = o_mat.op_organ._match_half(z1, full_m[:half], o_mat.op_organ.keys1, o_mat.op_organ.n_slots1)
            u_slots.append(int(s1) if sc1 >= o_mat.op_organ.half_bar else -1)
            z2 = np.exp(1j * w_spur.cue_codes[i, half:])
            s2, sc2, _ = o_mat.op_organ._match_half(z2, full_m[half:], o_mat.op_organ.keys2, o_mat.op_organ.n_slots2)
            v_slots.append(int(s2) if sc2 >= o_mat.op_organ.half_bar else -1)

        u_pos = [int(o_mat.op_organ.pos_ep1[s]) if s >= 0 else 0 for s in u_slots]
        v_pos = [int(o_mat.op_organ.pos_ep2[s]) if s >= 0 else 0 for s in v_slots]
        mt = float(o_mat.op_organ.mat_target)
        g_mats_ho = []
        for c_ho in w_spur.cues("heldout"):
            ui, vj = c_ho // 3, c_ho % 3
            s1, s2 = u_slots[ui], v_slots[vj]
            if s1 >= 0 and s2 >= 0 and mt > 0.0:
                g_mats_ho.append(min(1.0, u_pos[ui] / mt) * min(1.0, v_pos[vj] / mt))
            elif s1 >= 0 and s2 >= 0:
                g_mats_ho.append(1.0)
            else:
                g_mats_ho.append(0.0)

        # Evaluate 3 unseen spurious recombinations (k_v1 ~ 0.42 -> g_v1 ~ 0.97!)
        ho_rng = np.random.default_rng([gate.EVAL_SEED, 700 + reps_done])
        ho_tot = 0
        ho_fact = 0
        ho_flips = 0
        ho_tels = []
        snap_m = pickle.dumps(o_mat)
        o_chk = pickle.loads(snap_m)
        for c_ho in w_spur.cues("heldout"):
            noisy, mask = w_spur.present(c_ho, ho_rng, ev_reps_ho)
            for k in range(ev_reps_ho):
                ho_tot += 1
                s1, s2, sc1, sc2, ov1, ov2 = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
                if o_chk.op_organ.is_factored(s1, s2):
                    ho_fact += 1
                    tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                    chk = paired_clean_pickle_mouth_flip(
                        o_chk, noisy[k], mask[k], [seed, 960, reps_done, int(c_ho), int(k)],
                        require_factored=True,
                    )
                    ho_flips += int(chk["flipped"])
                    ho_tels.append({**tel, "min_ov": min(int(ov1), int(ov2)), "flipped": bool(chk["flipped"])})

        g2_acc, _ = gate.evaluate(pickle.loads(snap_m), w_g2, "test", 1, ev_reps_g2_a)
        seta_eval = evaluate_set_with_flips(
            o_mat, w_setA_hard, "A_hard", eval_key=0, eval_reps=ev_reps_g2_a,
            seed=seed, tag_id=970 + reps_done, max_flip_checks=24 if reps_done in (0, 64) else 12,
        )
        return {
            "reps_per_cue": int(reps_done),
            "cum_spur_trials": int(cum_trials),
            "cum_spur_rewards": int(cum_rewards),
            "cum_spur_ep_pos_updates": int(o_mat.op_organ.stats["ep_pos_updates"]) - ep_pos_before,
            "v1_registers_in_use": int(o_mat.filing.in_use.sum()),
            "spur_u_pos_ep": u_pos,
            "spur_v_pos_ep": v_pos,
            "spur_pos_ep_min": int(min(u_pos + v_pos)),
            "spur_pos_ep_mean": round(float(np.mean(u_pos + v_pos)), 2),
            "spur_heldout_g_mat_mean": round(float(np.mean(g_mats_ho)), 5),
            "heldout_presentations": ho_tot,
            "heldout_factored_count": ho_fact,
            "heldout_factored_frac": round(ho_fact / max(ho_tot, 1), 5),
            "heldout_flips": ho_flips,
            "heldout_flip_rate_all": round(ho_flips / max(ho_tot, 1), 5),
            "heldout_flip_rate_given_factored": round(ho_flips / ho_fact, 5) if ho_fact else 0.0,
            "heldout_telemetry": summarize_trigger_telemetry(ho_tels),
            "G2_test_acc_coupled": round(float(g2_acc), 6),
            "SetA_hard_acc_coupled": seta_eval["acc_coupled"],
            "SetA_hard_acc_op_off": seta_eval["acc_op_off"],
            "SetA_hard_triggers": seta_eval["triggers"],
            "SetA_hard_flips": seta_eval["flips_happened"],
        }

    mat_trajectory.append(eval_mat_checkpoint(0))
    for i_cp in range(1, len(checkpoints)):
        delta_reps = checkpoints[i_cp] - checkpoints[i_cp - 1]
        order = [c for c in w_spur.cues("train") for _ in range(delta_reps)]
        spur_rng.shuffle(order)
        for c in order:
            noisy, mask = w_spur.present(c, spur_rng, 1)
            _, r_flag = o_mat.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_spur.reward(c, act))
            cum_trials += 1
            cum_rewards += int(r_flag)
        mat_trajectory.append(eval_mat_checkpoint(checkpoints[i_cp]))

    if o_mat.op_organ.stats["saturation_hits_s1"] != 0 or o_mat.op_organ.stats["saturation_hits_s2"] != 0:
        raise RuntimeError("A3 mat_sat stream hit slot saturation!")

    rec = {
        "timestamp_utc": utc_now(),
        "track": "A3_live_v1_setA_hard_and_mat_sat",
        "cohort": cohort,
        "arm": arm,
        "seed": seed,
        "uncapped_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "uncapped_organ.py")),
        "run_s9_uncapped_sha256": code_sha256(__file__),
        "op_config": org.op_organ.config_dict(),
        "world_meta": meta_a3,
        "g2_test_acc_after_g2": round(float(g2_pre_acc), 6),
        "g2_test_acc_after_setA_hard": round(float(g2_after_seta), 6),
        "g2_slot_bounds": g2_bounds,
        "seta_hard_slot_bounds": seta_bounds,
        "v1_registers_after_setA_hard": v1_regs_after_seta,
        "pre_stream_set_A_hard": pre_A_hard,
        "live_v1_std": live_std,
        "live_v1_adv": live_adv,
        "mat_sat_adversarial": {
            "checkpoints": checkpoints,
            "final_n_slots1": int(o_mat.op_organ.n_slots1),
            "final_n_slots2": int(o_mat.op_organ.n_slots2),
            "saturation_hits_s1": int(o_mat.op_organ.stats["saturation_hits_s1"]),
            "saturation_hits_s2": int(o_mat.op_organ.stats["saturation_hits_s2"]),
            "trajectory": mat_trajectory,
        },
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, f"a3_{cohort}_{arm}_s{seed}.json")
    with open(p, "w") as f:
        json.dump(rec, f, indent=2)
    cp_end = mat_trajectory[-1]
    print(
        f"[A3:{cohort}] arm={arm:26s} s={seed} | "
        f"SetA_pre={pre_A_hard['acc_coupled']:.3f}(tr={pre_A_hard['triggers']},fl={pre_A_hard['flips_happened']}) | "
        f"liveAdv:SetA={live_adv['post_set_A_hard']['acc_coupled']:.3f}(off={live_adv['post_set_A_hard']['acc_op_off']:.3f},tr={live_adv['post_set_A_hard']['triggers']},fl={live_adv['post_set_A_hard']['flips_happened']}) "
        f"G2={live_adv['post_G2_coupled']:.3f} | "
        f"matSat@64:gmat={cp_end['spur_heldout_g_mat_mean']:.2f} hoFlip={cp_end['heldout_flip_rate_all']:.3f} G2={cp_end['G2_test_acc_coupled']:.3f} ({rec['seconds']:.1f}s)",
        flush=True,
    )
    return rec


# =============================================================================
# CLI Entrypoints
# =============================================================================

def cmd_run_a2(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    arms = args.arms.split(",")
    if args.cohort == "dev":
        for s in seeds:
            if s >= 200:
                raise RuntimeError(f"REFUSING dev cohort on fresh seed {s}!")
    for arm in arms:
        if arm not in ARM_CONFIGS:
            raise ValueError(f"Unknown arm: {arm!r}")
        for s in seeds:
            p_a2 = os.path.join(RUNS_DIR, f"a2_{args.cohort}_{arm}_s{s}.json")
            want_a3 = bool(args.also_run_a3 and arm in A3_ARMS)
            p_a3 = os.path.join(RUNS_DIR, f"a3_{args.cohort}_{arm}_s{s}.json")
            skip_a2 = args.skip_existing and os.path.exists(p_a2)
            skip_a3 = (not want_a3) or (args.skip_existing and os.path.exists(p_a3))
            if skip_a2 and skip_a3:
                print(f"[SKIP] {arm} s={s}", flush=True)
                continue
            bundle = train_post_g2_base(arm, s)
            if not skip_a2:
                run_a2_single(args.cohort, arm, s, pre_g2_bundle=bundle)
            if not skip_a3:
                run_a3_single(args.cohort, arm, s, pre_g2_bundle=bundle)


def cmd_run_a3(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    arms = args.arms.split(",")
    if args.cohort == "dev":
        for s in seeds:
            if s >= 200:
                raise RuntimeError(f"REFUSING dev cohort on fresh seed {s}!")
    for arm in arms:
        if arm not in ARM_CONFIGS:
            raise ValueError(f"Unknown arm: {arm!r}")
        for s in seeds:
            p_a3 = os.path.join(RUNS_DIR, f"a3_{args.cohort}_{arm}_s{s}.json")
            if args.skip_existing and os.path.exists(p_a3):
                print(f"[SKIP] a3 {arm} s={s}", flush=True)
                continue
            run_a3_single(args.cohort, arm, s, pre_g2_bundle=None)


def main():
    p = argparse.ArgumentParser(description="Next-Wave Physics Track D (`v1_s9_uncapped`) Runner")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("n4_v1", help="N4 bit-identity + EP gradchecks + provenance")

    pa2 = sub.add_parser("run_a2", help="A1+A2 uncapped 6-arm 2x2 + threshold isolation")
    pa2.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    pa2.add_argument("--arms", default=",".join(A2_ARMS))
    pa2.add_argument("--seeds", required=True)
    pa2.add_argument("--also-run-a3", action="store_true")
    pa2.add_argument("--skip-existing", action="store_true")

    pa3 = sub.add_parser("run_a3", help="A3 live-v1 Set-A-Hard + maturity saturation stress")
    pa3.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    pa3.add_argument("--arms", default=",".join(A3_ARMS))
    pa3.add_argument("--seeds", required=True)
    pa3.add_argument("--skip-existing", action="store_true")

    args = p.parse_args()
    if args.cmd == "n4_v1":
        cmd_n4_v1(args)
    elif args.cmd == "run_a2":
        cmd_run_a2(args)
    elif args.cmd == "run_a3":
        cmd_run_a3(args)


if __name__ == "__main__":
    main()

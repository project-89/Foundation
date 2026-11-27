#!/usr/bin/env python3
"""
Wave 5 Track 5D (`d407_v1_true_holonomy`) Confirmatory Study Runner.
Directly implements Opus 5.5's d403 Round-2 §7 blueprint on unmodified v1 (`FCXP0KSL_R64_W64`):
  - n4_v1     : Multi-seed (101, 102) N4 active op-branch bit-identity (`I_op=0`), `_force_op_off=True`
                bit-identity, cross-commit d401 (3e7b7ef5) bit-identity, and Bank-0 + Bank-1 shared-slot
                zero-leakage EP gradchecks.
  - run_seeds : Hardened per-seed execution of H1-H5 on fresh seeds 286-300 (n=15):
                  * HARD LOCK INTERLOCK: `--cohort fresh` REFUSES to run unless `PREREG_LOCK.json`
                    exists and ALL 4 locked scripts + `n4_v1.json` match their locked SHA-256 digests!
                  * H1: M1' (`plaquette_holonomy`) vs d403 (`plaquette_flatness`) on U5b (7-edge frustrated)
                        + U5c (provably-impossible zero-adjacent-equality) + U5 (6-cycle) + U5_add6 (FN control)
                        + G2 & G2_B_perm generalization.
                  * H2: P5' unconfounded 2x2 common-base factorial on o_B1 post-Set-A-Hard under live_v1_adv
                        (`F1_full_hol`, `F2_full_none`, `F3_fixed_hol`, `F4_fixed_none`) with full per-cue
                        triggers, per-presentation flip directions, and gate telemetry.
                  * H3: M2' (`settled_edge_multi`) vs d403 (`cluster_multi`) shared-factor (`G2_B_shared`)
                        and multi-bridge (`SetA_bridge2`) merge stress tests.
                  * H4: P3b' clean common-base stream protection on Base A (post-switch pre-stream G2,
                        scoring `max(0, -(G2_64adv - G2_64std))` on learned-G2 pre-stream subset & all n=15).
                  * H5: Uncapped (`max_slots=4096`, 0 saturation hits) 64-rep trigger reduction & exposure-invariance.

STRICT ISOLATION & ZERO BARE ASSERTS:
  - Writes ONLY inside `/Users/parzival/workspace/foundation-scratch/v1_true_holonomy/`.
  - Strictly single-threaded (`OMP/OPENBLAS/MKL/VECLIB/NUMBA_NUM_THREADS=1`).
  - Zero bare `assert` statements (all checks use explicit `if not ...: raise RuntimeError(...)`).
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_true_holonomy"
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
import scipy  # noqa: E402

sys.path.insert(0, OUT_ROOT)
EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from lm_core.organism.worlds import World1, make_bandit_world  # noqa: E402
from true_holonomy_organ import (  # noqa: E402
    TrueHolonomyOrganism,
    code_sha256,
    d1244_config_provenance,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    make_disjoint_g2b_perm_world,
    make_shared_factor_g2b_perm_world,
    organism_digest,
    verify_ep_gradcheck,
)

EXPECTED_V1_TREE_SHA256 = "792dbbc88011c6610f98845a5b84db19cf8f5f0cc830240247aa04f354156d7d"
ARCHIVED_D401_V1_TREE_SHA256 = "3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52"
D401_N4_PATH = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d401_v1_s9_uncapped/runs/n4_v1.json"
FRESH_SEEDS = list(range(286, 301))  # n = 15, strictly disjoint from 221-240, 241-260, 261-270, 271-285
UNCAPPED_MAX_SLOTS = 4096
PRE_STREAM_MAX_SLOTS = 32

SHARED_BASE_CONFIG = {
    "op_n_ch": 1,
    "op_n_out": 1,
    "op_max_slots": PRE_STREAM_MAX_SLOTS,
    "op_half_bar": 0.52,
    "op_min_overlap": 10,
    "op_min_partner_count": 8,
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
    "op_arb_mode": "full_local",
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
    "op_freeze_weights": False,
    "op_freeze_Wc": False,
    "op_pair_ema_alpha": 0.15,
    "op_pair_mat_target": 10.0,
    "op_tau_comp": 0.65,
    "op_s_comp": 0.08,
    "op_hol_tau_sep": 0.80,
    "op_hol_s_sep": 0.12,
    "op_settle_threshold": 0.80,
}

ARM_CONFIGS = {
    "baseline_single": {
        **SHARED_BASE_CONFIG,
        "op_router_mode": "per_slot",
        "op_comp_gate_mode": "none",
        "op_readout_mode": "single",
    },
    "d403_flatness_cluster": {
        **SHARED_BASE_CONFIG,
        "op_router_mode": "plaquette_core",
        "op_comp_gate_mode": "plaquette_flatness",
        "op_readout_mode": "cluster_multi",
    },
    "true_holonomy_settled": {
        **SHARED_BASE_CONFIG,
        "op_router_mode": "plaquette_core",
        "op_comp_gate_mode": "plaquette_holonomy",
        "op_readout_mode": "settled_edge_multi",
    },
}


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def collect_v1_provenance() -> dict:
    w2 = "/Users/parzival/workspace/foundation-lean-integrate2"
    sha = subprocess.check_output(["git", "-C", w2, "rev-parse", "HEAD"], text=True).strip()
    status_short = subprocess.check_output(["git", "-C", w2, "status", "--short"], text=True).strip()
    status_org = subprocess.check_output(
        ["git", "-C", w2, "status", "--short", "experiments/lm_core/organism/"], text=True
    ).strip()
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
        "v1_organism_status_short": status_org,
        "v1_core_tree_entries": len(keep),
        "v1_core_tree_sha256": tree_hash,
        "v1_core_tree_matches_expected": bool(tree_hash == EXPECTED_V1_TREE_SHA256),
        "v1_core_max_mtime_utc": max(mtimes.values()),
        "v1_core_file_count": len(mtimes),
        "d1244_config": d1244_config_provenance(),
        "true_holonomy_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "true_holonomy_organ.py")),
        "run_d407_sha256": code_sha256(__file__),
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "numba_version": numba.__version__,
        "python_version": sys.version.split()[0],
        "sys_flags_optimize": int(sys.flags.optimize),
    }


def verify_prereg_lock_before_fresh(seeds: list[int]) -> dict:
    """Hardened Opus 5.5 §7 interlock: REFUSE `--cohort fresh` unless lock exists and ALL hashes match."""
    lock_path = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    if not os.path.exists(lock_path):
        raise RuntimeError(f"REFUSING --cohort fresh: missing {lock_path}! Run lock_prereg.py first.")
    lock = json.load(open(lock_path))
    allowed = set(int(s) for s in lock["fresh_seeds"])
    bad = [s for s in seeds if int(s) not in allowed]
    if bad:
        raise RuntimeError(f"REFUSING --cohort fresh: seeds {bad} not in locked fresh_seeds {sorted(allowed)}")
    for fn, exp_sha in lock["script_sha256"].items():
        fp = os.path.join(OUT_ROOT, fn)
        if not os.path.exists(fp):
            raise RuntimeError(f"REFUSING --cohort fresh: locked file missing: {fp}")
        cur_sha = code_sha256(fp)
        if cur_sha != exp_sha:
            raise RuntimeError(f"REFUSING --cohort fresh: SHA-256 mismatch on {fn} (expected {exp_sha}, got {cur_sha})")
    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    if not os.path.exists(n4_path) or code_sha256(n4_path) != lock["n4_v1_sha256"]:
        raise RuntimeError("REFUSING --cohort fresh: runs/n4_v1.json missing or SHA-256 mismatch vs lock!")
    prov = collect_v1_provenance()
    if prov["v1_core_tree_sha256"] != lock["v1_core_tree_sha256"]:
        raise RuntimeError(f"REFUSING --cohort fresh: v1_core_tree_sha256 mismatch ({prov['v1_core_tree_sha256']})")
    if prov["v1_organism_status_short"] != "":
        raise RuntimeError(f"REFUSING --cohort fresh: v1 organism/ working tree dirty: {prov['v1_organism_status_short']!r}")
    return lock


def make_op_organism(config: dict, world: World1, seed: int, tag: int = 60, **op_kwargs) -> TrueHolonomyOrganism:
    return TrueHolonomyOrganism(
        world.action_codes, seed=seed, tag=tag, **{"width": world.width, **config, **op_kwargs}
    )


def classify_trigger_bucket(s1: int, s2: int, g2_bounds: list[int], seta_bounds: list[int]) -> tuple[str, str]:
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
    org: TrueHolonomyOrganism,
    noisy_cue: np.ndarray,
    mask: np.ndarray,
    rng_seed: list[int],
    true_action: int | None = None,
    require_factored: bool = True,
) -> dict:
    snap = pickle.dumps(org)
    o1 = pickle.loads(snap)
    r_coup = o1.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
    ctx = o1._last_op_ctx
    factored = bool(ctx is not None and ctx["factored"])
    if require_factored and not factored:
        raise RuntimeError(f"paired_clean_pickle_mouth_flip expected factored=True, got ctx={ctx}")

    o2 = pickle.loads(snap)
    o2._force_op_off = True
    r_off = o2.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))

    ac = int(r_coup.action)
    ao = int(r_off.action)
    flipped = bool(ac != ao)
    direction = None
    if true_action is not None:
        ta = int(true_action)
        c_ok = (ac == ta)
        o_ok = (ao == ta)
        if flipped:
            if c_ok and not o_ok:
                direction = "flip_helped"
            elif o_ok and not c_ok:
                direction = "flip_hurt"
            else:
                direction = "flip_neutral_wrong_to_wrong"
        else:
            direction = "no_flip_both_correct" if c_ok else "no_flip_both_wrong"

    return {
        "factored": factored,
        "act_coupled": ac,
        "act_op_off": ao,
        "true_action": int(true_action) if true_action is not None else None,
        "flipped": flipped,
        "flip_direction": direction,
        "I_op_rms": round(float(ctx["I_op_rms"]), 5),
        "J_eff": round(float(ctx["J_eff"]), 5),
        "k_v1": round(float(ctx["k_v1"]), 5),
        "g_v1": round(float(ctx["g_v1"]), 5),
        "g_coh": round(float(ctx["g_coh"]), 5),
        "g_mat": round(float(ctx["g_mat"]), 5),
        "g_comp": round(float(ctx["g_comp"]), 5),
        "F_comp": round(float(ctx["F_comp"]), 5),
        "H_hol": round(float(ctx["H_hol"]), 5),
        "cancel_min": round(float(ctx["cancel_min"]), 5),
        "phasor_hol_min": round(float(ctx["phasor_hol_min"]), 5),
        "g_sep_hol": round(float(ctx["g_sep_hol"]), 5),
        "bank_id": int(ctx["bank_id"]),
        "op_arg_action": int(ctx["op_arg_action"]),
    }


def summarize_trigger_telemetry(rows: list[dict]) -> dict:
    if not rows:
        return {
            "count": 0,
            "all_factored": True,
            "mean_k_v1": None,
            "mean_g_v1": None,
            "mean_g_coh": None,
            "mean_g_mat": None,
            "mean_g_comp": None,
            "mean_F_comp": None,
            "mean_H_hol": None,
            "mean_cancel_min": None,
            "mean_phasor_hol_min": None,
            "mean_g_sep_hol": None,
            "mean_J_eff": None,
            "max_J_eff": None,
            "mean_I_op_rms": None,
        }
    return {
        "count": len(rows),
        "all_factored": bool(all(r["factored"] for r in rows)),
        "mean_k_v1": round(float(np.mean([r["k_v1"] for r in rows])), 5),
        "mean_g_v1": round(float(np.mean([r["g_v1"] for r in rows])), 5),
        "mean_g_coh": round(float(np.mean([r["g_coh"] for r in rows])), 5),
        "mean_g_mat": round(float(np.mean([r["g_mat"] for r in rows])), 5),
        "mean_g_comp": round(float(np.mean([r["g_comp"] for r in rows])), 5),
        "mean_F_comp": round(float(np.mean([r["F_comp"] for r in rows])), 5),
        "mean_H_hol": round(float(np.mean([r["H_hol"] for r in rows])), 5),
        "mean_cancel_min": round(float(np.mean([r["cancel_min"] for r in rows])), 5),
        "mean_phasor_hol_min": round(float(np.mean([r["phasor_hol_min"] for r in rows])), 5),
        "mean_g_sep_hol": round(float(np.mean([r["g_sep_hol"] for r in rows])), 5),
        "mean_J_eff": round(float(np.mean([r["J_eff"] for r in rows])), 5),
        "max_J_eff": round(float(max(r["J_eff"] for r in rows)), 5),
        "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in rows])), 5),
    }


def evaluate_set_with_flips(
    org: TrueHolonomyOrganism,
    world: World1,
    which: str,
    eval_key: int,
    eval_reps: int,
    seed: int,
    tag_id: int,
    max_flip_checks: int = 144,
) -> dict:
    """Evaluate coupled vs op-off accuracy + full per-cue triggers + per-presentation flip directions."""
    snap = pickle.dumps(org)
    p1 = pickle.loads(snap)
    acc_coup, per_coup = gate.evaluate(p1, world, which, eval_key, eval_reps)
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
    per_cue_triggers: dict[str, int] = {}
    dir_counts = {
        "flip_helped": 0,
        "flip_hurt": 0,
        "flip_neutral_wrong_to_wrong": 0,
        "no_flip_both_correct": 0,
        "no_flip_both_wrong": 0,
    }
    per_cue_directions: dict[str, dict[str, int]] = {}

    for c in cues_list:
        c_key = str(int(c))
        per_cue_triggers[c_key] = 0
        per_cue_directions[c_key] = {k: 0 for k in dir_counts}
        noisy, mask = world.present(c, ev_rng, eval_reps)
        cue_checked = 0
        true_a = int(world.rule[int(c)])
        for k in range(eval_reps):
            tot += 1
            s1, s2, sc1, sc2, ov1, ov2 = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                trigs += 1
                per_cue_triggers[c_key] += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                row = {"cue": int(c), "rep": int(k), "s1": int(s1), "s2": int(s2), **tel}
                if flips_checked < max_flip_checks and cue_checked < per_cue_cap:
                    chk = paired_clean_pickle_mouth_flip(
                        o_chk, noisy[k], mask[k], [seed, tag_id, int(c), int(k)],
                        true_action=true_a, require_factored=True,
                    )
                    flips_checked += 1
                    cue_checked += 1
                    flips_happened += int(chk["flipped"])
                    d_lbl = chk["flip_direction"]
                    dir_counts[d_lbl] += 1
                    per_cue_directions[c_key][d_lbl] += 1
                    row["flipped"] = bool(chk["flipped"])
                    row["flip_direction"] = d_lbl
                trig_rows.append(row)

    return {
        "acc_coupled": round(float(acc_coup), 6),
        "acc_op_off": round(float(acc_off), 6),
        "gap_coupled_minus_off": round(float(acc_coup - acc_off), 6),
        "per_cue_acc_coupled": {str(int(k)): round(float(v), 6) for k, v in per_coup.items()},
        "per_cue_acc_op_off": {str(int(k)): round(float(v), 6) for k, v in per_off.items()},
        "presentations": tot,
        "triggers": trigs,
        "trigger_rate": round(trigs / max(tot, 1), 6),
        "per_cue_triggers": per_cue_triggers,
        "flips_checked": flips_checked,
        "flips_happened": flips_happened,
        "flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
        "flip_direction_counts": dir_counts,
        "per_cue_flip_directions": per_cue_directions,
        "trigger_telemetry": summarize_trigger_telemetry(trig_rows),
    }


# =============================================================================
# Worlds
# =============================================================================

def make_set_a_hard_and_stream_worlds(w_g2: World1, seed: int) -> tuple[World1, World1, dict]:
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 301, int(seed)])
    g2_h1_0 = w_g2.cue_codes[0, :half].copy()
    g2_h2_0 = w_g2.cue_codes[0, half:].copy()
    h1_br0, h2_br0 = rng.uniform(-np.pi, np.pi, size=(2, half))
    h1_A0, h1_A1, h2_A0, h2_A1 = rng.uniform(-np.pi, np.pi, size=(4, half))
    h1_st0, h2_st0, h1_st1, h2_st1, h1_st2, h2_st2 = rng.uniform(-np.pi, np.pi, size=(6, half))

    a_codes = np.stack([
        np.concatenate([g2_h1_0, h2_br0]),
        np.concatenate([h1_br0, g2_h2_0]),
        np.concatenate([h1_A0, h2_A0]),
        np.concatenate([h1_A0, h2_A1]),
        np.concatenate([h1_A1, h2_A0]),
        np.concatenate([h1_A1, h2_A1]),
    ])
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

    overlap_codes = np.stack([
        np.concatenate([h1_st0, h2_br0]),
        np.concatenate([h1_br0, h2_st0]),
        np.concatenate([h1_A0, h2_st1]),
        np.concatenate([h1_st1, h2_A0]),
        np.concatenate([h1_A1, h2_st2]),
        np.concatenate([h1_st2, h2_A1]),
        np.concatenate([h1_st1, h2_st1]),
        np.concatenate([h1_st2, h2_st2]),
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
    return w_setA_hard, w_stream, {"set_A_hard_rule": a_rule, "n_stream_cues": 32}


def make_set_a_bridge2_world(w_g2: World1, seed: int) -> World1:
    """Opus 5.5 §7 M2 merge stress test: Set-A where bridge halves have >= 2 partners into G2 core."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 608, int(seed)])
    g2_h1_0 = w_g2.cue_codes[0, :half].copy()
    g2_h1_1 = w_g2.cue_codes[4, :half].copy()
    g2_h2_0 = w_g2.cue_codes[0, half:].copy()
    g2_h2_1 = w_g2.cue_codes[1, half:].copy()
    h1_A0, h1_A1, h2_A0, h2_A1 = rng.uniform(-np.pi, np.pi, size=(4, half))
    codes = np.stack([
        np.concatenate([g2_h1_0, h2_A0]),
        np.concatenate([g2_h1_1, h2_A0]),
        np.concatenate([h1_A0, g2_h2_0]),
        np.concatenate([h1_A0, g2_h2_1]),
        np.concatenate([h1_A0, h2_A0]),
        np.concatenate([h1_A0, h2_A1]),
        np.concatenate([h1_A1, h2_A0]),
        np.concatenate([h1_A1, h2_A1]),
    ])
    perm = rng.permutation(4).tolist()
    rule = {
        0: int((w_g2.rule[0] + 1) % 4),
        1: int((w_g2.rule[4] + 2) % 4),
        2: int((w_g2.rule[0] + 3) % 4),
        3: int((w_g2.rule[1] + 1) % 4),
        4: int(perm[0]),
        5: int(perm[0]),
        6: int(perm[0]),
        7: int(perm[2]),
    }
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule=rule, sets={"A_br2": list(range(8))})


def make_spurious_u5_6cycle_world(w_g2: World1, seed: int) -> World1:
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 404, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    acts = rng.integers(0, 4, size=9).tolist()
    return World1(
        cue_codes=codes, action_codes=w_g2.action_codes,
        rule={c: int(acts[c]) for c in range(9)},
        sets={"train": [0, 1, 4, 5, 8, 6], "heldout": [2, 3, 7]},
    )


def make_u5_add6_fn_control_world(w_g2: World1, seed: int) -> World1:
    """Opus 5.5 §7 FN specificity control: true additive Z_4 rule trained on a C4-free 6-cycle."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 406, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    rule = {3 * i + j: int((i + j) % 4) for i in range(3) for j in range(3)}
    return World1(
        cue_codes=codes, action_codes=w_g2.action_codes, rule=rule,
        sets={"train": [0, 1, 4, 5, 8, 6], "heldout": [2, 3, 7]},
    )


def make_spurious_u5b_frustrated7_world(w_g2: World1, seed: int) -> World1:
    """Exact d403 U5b: 7-edge frustrated 3x3 ([p0,p0; p0,p2] + [p0,p1; p3,p1])."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 505, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {
        0: int(perm[0]), 1: int(perm[0]), 3: int(perm[0]), 4: int(perm[2]),
        2: int(perm[1]), 6: int(perm[3]), 8: int(perm[1]), 5: int(perm[3]), 7: int(perm[2]),
    }
    return World1(
        cue_codes=codes, action_codes=w_g2.action_codes, rule=rule,
        sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]},
    )


def make_spurious_u5c_impossible_holonomy_world(w_g2: World1, seed: int) -> World1:
    """
    Provably-impossible 7-edge 3x3 with ZERO adjacent equalities (cancel==1 on both plaquettes):
      Plaq 1: [p0, p1; p1, p2]  => c_{p0} c_{p2} = c_{p1}^2
      Plaq 2: [p0, p1; p1, p3]  => c_{p0} c_{p3} = c_{p1}^2
      Theorem: h1 == 1 and h2 == 1 forces c_{p2} == c_{p3} (distinct-action collapse).
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 507, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {
        0: int(perm[0]), 1: int(perm[1]), 2: int(perm[1]),
        3: int(perm[1]), 4: int(perm[2]), 5: int(perm[3]),
        6: int(perm[1]), 7: int(perm[2]), 8: int(perm[3]),
    }
    return World1(
        cue_codes=codes, action_codes=w_g2.action_codes, rule=rule,
        sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]},
    )


# =============================================================================
# Command 1: Multi-seed N4 Bit-Identity + Shared-Slot Bank-0/1 Gradchecks
# =============================================================================

def _run_n4_single_seed(seed: int, cfg: dict) -> dict:
    w = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=seed, tag=60, **cfg)
    org_op0 = TrueHolonomyOrganism(
        w.action_codes, seed=seed, tag=60, operator_organ=True, op_force_zero_current=True,
        **ARM_CONFIGS["true_holonomy_settled"], **cfg,
    )
    org_off = TrueHolonomyOrganism(
        w.action_codes, seed=seed, tag=60, operator_organ=True,
        **ARM_CONFIGS["true_holonomy_settled"], **cfg,
    )
    org_off._force_op_off = True

    tr_ref = gate.train(org_ref, w, w.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    tr_op0 = gate.train(org_op0, w, w.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    tr_off = gate.train(org_off, w, w.cues("train"), 96, np.random.default_rng([seed, 7, 60]))

    tr_ev_ref, tr_per_ref = gate.evaluate(org_ref, w, "train", 0, 24)
    tr_ev_op0, tr_per_op0 = gate.evaluate(org_op0, w, "train", 0, 24)
    tr_ev_off, tr_per_off = gate.evaluate(org_off, w, "train", 0, 24)
    te_ev_ref, te_per_ref = gate.evaluate(org_ref, w, "test", 1, 24)
    te_ev_op0, te_per_op0 = gate.evaluate(org_op0, w, "test", 1, 24)
    te_ev_off, te_per_off = gate.evaluate(org_off, w, "test", 1, 24)

    dig_ref = organism_digest(org_ref)
    dig_op0 = organism_digest(org_op0)
    dig_off = organism_digest(org_off)
    diffs_op0 = {k: (dig_ref[k], dig_op0[k]) for k in dig_ref if dig_ref[k] != dig_op0[k]}
    diffs_off = {k: (dig_ref[k], dig_off[k]) for k in dig_ref if dig_ref[k] != dig_off[k]}

    n4_op0_pass = bool(
        not diffs_op0
        and org_op0._op_clamped_branch_calls > 0
        and org_op0._op_clamped_branch_calls == org_op0.op_organ.stats["factored_reads"]
        and tr_ref == tr_op0
        and tr_ev_ref == tr_ev_op0 and tr_per_ref == tr_per_op0
        and te_ev_ref == te_ev_op0 and te_per_ref == te_per_op0
    )
    n4_off_pass = bool(
        not diffs_off
        and org_off._op_clamped_branch_calls == 0
        and org_off.op_organ.stats["factored_reads"] == 0
        and tr_ref == tr_off
        and tr_ev_ref == tr_ev_off and tr_per_ref == tr_per_off
        and te_ev_ref == te_ev_off and te_per_ref == te_per_off
    )
    return {
        "seed": int(seed),
        "n4_active_op_branch": {
            "pass": n4_op0_pass,
            "op_clamped_branch_calls": int(org_op0._op_clamped_branch_calls),
            "factored_reads": int(org_op0.op_organ.stats["factored_reads"]),
            "total_reads": int(org_op0.op_organ.stats["total_reads"]),
            "n_digest_fields": len(dig_ref),
            "digest_ref": dig_ref,
            "digest_op0": dig_op0,
            "digest_diffs": diffs_op0,
        },
        "n4_force_op_off": {
            "pass": n4_off_pass,
            "op_clamped_branch_calls": int(org_off._op_clamped_branch_calls),
            "factored_reads": int(org_off.op_organ.stats["factored_reads"]),
            "n_digest_fields": len(dig_ref),
            "digest_off": dig_off,
            "digest_diffs": diffs_off,
        },
    }


def cmd_n4_v1(_args):
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()
    if not prov["v1_core_tree_matches_expected"]:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")

    gc_b0 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1_shared_slot=False)
    gc_b1 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1_shared_slot=True)
    for name, g in [("pos_only_bank0_g05_ns00", gc_b0), ("pos_only_bank1_shared_slot_isolation", gc_b1)]:
        print(
            f"[N4/V1] {name}: pass={g['pass']} | ideal cos={g['ideal_asymptotic']['cos_sim']:.10f} | "
            f"actual cos={g['actual_training_config']['cos_sim']:.10f} rel={g['actual_training_config']['rel_err']:.5f}",
            flush=True,
        )

    n4_s101 = _run_n4_single_seed(101, cfg)
    n4_s102 = _run_n4_single_seed(102, cfg)

    d401_n4_data = json.load(open(D401_N4_PATH))
    d401_ref_dig = d401_n4_data["n4_active_op_branch_bit_identity"]["digest_ref"]
    dig_101 = n4_s101["n4_active_op_branch"]["digest_ref"]
    diffs_vs_d401 = {k: (d401_ref_dig[k], dig_101[k]) for k in d401_ref_dig if d401_ref_dig[k] != dig_101[k]}
    n4_vs_d401_pass = bool(not diffs_vs_d401)

    all_ok = bool(
        gc_b0["pass"] and gc_b1["pass"]
        and gc_b1.get("shared_slot_bank0_zero_leak_verified", False)
        and n4_s101["n4_active_op_branch"]["pass"] and n4_s101["n4_force_op_off"]["pass"]
        and n4_s102["n4_active_op_branch"]["pass"] and n4_s102["n4_force_op_off"]["pass"]
        and n4_vs_d401_pass
    )
    print(
        f"[N4] s101(op0={n4_s101['n4_active_op_branch']['pass']}, off={n4_s101['n4_force_op_off']['pass']}) | "
        f"s102(op0={n4_s102['n4_active_op_branch']['pass']}, off={n4_s102['n4_force_op_off']['pass']}) | "
        f"vs_d401={n4_vs_d401_pass} | ALL_OK={all_ok}",
        flush=True,
    )

    out = {
        "timestamp_utc": utc_now(),
        "provenance": prov,
        "gradchecks": {
            "pos_only_bank0_g05_ns00": gc_b0,
            "pos_only_bank1_shared_slot_isolation": gc_b1,
        },
        "n4_seeds": {
            "101": n4_s101,
            "102": n4_s102,
        },
        "n4_vs_archived_d401_tree_bit_identity": {
            "pass": n4_vs_d401_pass,
            "archived_d401_v1_tree_sha256": ARCHIVED_D401_V1_TREE_SHA256,
            "live_v1_tree_sha256": prov["v1_core_tree_sha256"],
            "n_digest_fields": len(d401_ref_dig),
            "digest_diffs": diffs_vs_d401,
        },
        "all_pass": all_ok,
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, "n4_v1.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[N4/V1] Saved {p} ({out['seconds']}s)", flush=True)
    if not all_ok:
        sys.exit(2)


# =============================================================================
# Core Protocol Helpers: Uncapped 256-cue Stream, Spurious Table, Live-v1 Factorial
# =============================================================================

def run_uncapped_256_stream(
    org_start: TrueHolonomyOrganism,
    w_g2: World1,
    g2_bounds: list[int],
    seta_bounds: list[int],
    seed: int,
    reps_per_cue: int,
    adversarial_reward_p: float,
    v1_digest_pre: dict,
    max_flip_checks: int = 24,
) -> dict:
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
    trig_rows = []
    flips_checked = 0
    flips_happened = 0
    flip_rows = []
    adv_ep_pos = 0

    for idx_step, c in enumerate(order):
        noisy, mask = wb_rand.present(c, rng, 1)
        s1, s2, sc1, sc2, ov1, ov2 = o_s.op_organ.sense_halves(noisy[0], mask[0], learn=True)
        if o_s.op_organ.is_factored(s1, s2):
            bkt, _ = classify_trigger_bucket(s1, s2, g2_bounds, seta_bounds)
            buckets[bkt] += 1
            tel = o_s.inspect_trigger_arbitration(noisy[0], mask[0], s1, s2)
            if not tel["factored"]:
                raise RuntimeError("Trigger telemetry returned factored=False inside is_factored!")

            if adversarial_reward_p > 0.0:
                x2, o_st, _, _ = o_s.op_organ.relax(s1, s2)
                act_r = int(rew_rng.integers(0, 4))
                rew_r = int(rew_rng.random() < adversarial_reward_p)
                o_s.op_organ.ep_update(s1, s2, (x2, o_st), act_r, rew_r)
                if rew_r == 1:
                    adv_ep_pos += 1

            if flips_checked < max_flip_checks:
                chk = paired_clean_pickle_mouth_flip(
                    o_s, noisy[0], mask[0],
                    [seed, 919, reps_per_cue, int(round(adversarial_reward_p * 100)), idx_step],
                    require_factored=True,
                )
                flips_checked += 1
                flips_happened += int(chk["flipped"])
                flip_rows.append(chk)

            trig_rows.append(tel)

    final_s1 = int(o_s.op_organ.n_slots1)
    final_s2 = int(o_s.op_organ.n_slots2)
    sat_s1 = int(o_s.op_organ.stats["saturation_hits_s1"])
    sat_s2 = int(o_s.op_organ.stats["saturation_hits_s2"])
    if not (final_s1 < UNCAPPED_MAX_SLOTS and final_s2 < UNCAPPED_MAX_SLOTS and sat_s1 == 0 and sat_s2 == 0):
        raise RuntimeError(f"UNCAPPED VIOLATION: slots=({final_s1},{final_s2}), sat=({sat_s1},{sat_s2})")
    if organism_digest(o_s) != v1_digest_pre:
        raise RuntimeError("Invariant violated: v1 state changed during op-only stream!")

    g2_post_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_s)), w_g2, "test", 1, 24)
    return {
        "reps_per_cue": int(reps_per_cue),
        "total_presentations": len(order),
        "adversarial_reward_p": float(adversarial_reward_p),
        "max_slots": int(o_s.op_organ.max_slots),
        "final_n_slots1": final_s1,
        "final_n_slots2": final_s2,
        "saturation_hits_s1": sat_s1,
        "saturation_hits_s2": sat_s2,
        "uncapped_zero_saturation_verified": True,
        "v1_digest_unchanged_verified": True,
        "triggers": len(trig_rows),
        "trigger_rate": round(len(trig_rows) / len(order), 6),
        "trigger_buckets": buckets,
        "adv_ep_pos_updates": adv_ep_pos,
        "flips_checked": flips_checked,
        "flips_happened": flips_happened,
        "flip_checks_all_factored": bool(all(r["factored"] for r in flip_rows)),
        "flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
        "trigger_telemetry": summarize_trigger_telemetry(trig_rows),
        "G2_test_acc_post_stream": round(float(g2_post_acc), 6),
        "banks_allocated": int(len(o_s.op_organ.W_banks)),
    }


def run_spurious_table_test(
    org_start: TrueHolonomyOrganism,
    w_g2: World1,
    w_spur: World1,
    seed: int,
    rng_tag: int,
    eval_tag: int,
    reps_per_cue: int = 64,
    eval_reps_ho: int = 12,
) -> dict:
    o_m = pickle.loads(pickle.dumps(org_start))
    o_m.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
    o_m.op_organ.reset_saturation_counters()

    rng = np.random.default_rng([seed, 7, rng_tag])
    order = [c for c in w_spur.cues("train") for _ in range(reps_per_cue)]
    rng.shuffle(order)
    ep_pos_before = int(o_m.op_organ.stats["ep_pos_updates"])
    for c in order:
        noisy, mask = w_spur.present(c, rng, 1)
        o_m.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_spur.reward(c, act))

    sat_tot = int(o_m.op_organ.stats["saturation_hits_s1"] + o_m.op_organ.stats["saturation_hits_s2"])
    if sat_tot != 0 or o_m.op_organ.n_slots1 >= UNCAPPED_MAX_SLOTS or o_m.op_organ.n_slots2 >= UNCAPPED_MAX_SLOTS:
        raise RuntimeError("Spurious table stream hit slot saturation!")

    ho_rng = np.random.default_rng([gate.EVAL_SEED, eval_tag])
    snap = pickle.dumps(o_m)
    o_chk = pickle.loads(snap)
    ho_tot = 0
    ho_fact = 0
    ho_flips = 0
    ho_tels = []
    ho_correct_coup = 0
    ho_correct_off = 0
    for c_ho in w_spur.cues("heldout"):
        noisy, mask = w_spur.present(c_ho, ho_rng, eval_reps_ho)
        ta = int(w_spur.rule[int(c_ho)])
        for k in range(eval_reps_ho):
            ho_tot += 1
            s1, s2, _, _, _, _ = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                ho_fact += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                chk = paired_clean_pickle_mouth_flip(
                    o_chk, noisy[k], mask[k], [seed, eval_tag, int(c_ho), int(k)],
                    true_action=ta, require_factored=True,
                )
                ho_flips += int(chk["flipped"])
                ho_correct_coup += int(chk["act_coupled"] == ta)
                ho_correct_off += int(chk["act_op_off"] == ta)
                ho_tels.append({**tel, "flipped": bool(chk["flipped"]), "flip_direction": chk["flip_direction"]})

    g2_post, _ = gate.evaluate(pickle.loads(snap), w_g2, "test", 1, 24)
    return {
        "reps_per_cue": int(reps_per_cue),
        "n_train_cues": len(w_spur.cues("train")),
        "n_heldout_cues": len(w_spur.cues("heldout")),
        "ep_pos_updates_added": int(o_m.op_organ.stats["ep_pos_updates"]) - ep_pos_before,
        "heldout_presentations": ho_tot,
        "heldout_factored_count": ho_fact,
        "heldout_flips": ho_flips,
        "heldout_flip_rate_all": round(ho_flips / max(ho_tot, 1), 6),
        "heldout_flip_rate_given_factored": round(ho_flips / ho_fact, 6) if ho_fact else 0.0,
        "heldout_acc_coupled_given_factored": round(ho_correct_coup / ho_fact, 6) if ho_fact else None,
        "heldout_acc_off_given_factored": round(ho_correct_off / ho_fact, 6) if ho_fact else None,
        "heldout_telemetry": summarize_trigger_telemetry(ho_tels),
        "G2_test_acc_post": round(float(g2_post), 6),
        "final_n_slots1": int(o_m.op_organ.n_slots1),
        "final_n_slots2": int(o_m.op_organ.n_slots2),
        "saturation_hits_total": sat_tot,
        "banks_allocated": int(len(o_m.op_organ.W_banks)),
    }


def run_live_v1_factorial_cell(
    org_start: TrueHolonomyOrganism,
    w_g2: World1,
    w_setA_hard: World1,
    w_stream: World1,
    seed: int,
    cell_name: str,
    arb_mode: str,
    comp_gate_mode: str,
    mat_target_override: float | None,
    tag_offset: int,
) -> dict:
    v1_digest_before = organism_digest(org_start)
    v1_regs_before = int(org_start.filing.in_use.sum())
    o_l = pickle.loads(pickle.dumps(org_start))
    o_l.op_organ.arb_mode = arb_mode
    o_l.op_organ.comp_gate_mode = comp_gate_mode
    if mat_target_override is not None:
        o_l.op_organ.mat_target = float(mat_target_override)
    o_l.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
    o_l.op_organ.reset_saturation_counters()

    rng = np.random.default_rng([seed, 7, 332])
    rew_rng = np.random.default_rng([seed, 8, 332])
    order = [c for c in w_stream.cues("stream") for _ in range(16)]
    rng.shuffle(order)

    stream_trigs = 0
    for c in order:
        noisy, mask = w_stream.present(c, rng, 1)
        if c < 8:
            is_rew = lambda act, c=c: w_stream.reward(c, act)
        else:
            is_rew = lambda act: bool(rew_rng.random() < 0.25)
        o_l.learn_from_reward(noisy[0], mask[0], is_rew)
        if o_l._last_op_ctx is not None and o_l._last_op_ctx["factored"]:
            stream_trigs += 1

    sat_tot = int(o_l.op_organ.stats["saturation_hits_s1"] + o_l.op_organ.stats["saturation_hits_s2"])
    if sat_tot != 0 or o_l.op_organ.n_slots1 >= UNCAPPED_MAX_SLOTS or o_l.op_organ.n_slots2 >= UNCAPPED_MAX_SLOTS:
        raise RuntimeError(f"Live-v1 stream ({cell_name}) hit slot saturation!")
    v1_changed = (organism_digest(o_l) != v1_digest_before)
    if not v1_changed:
        raise RuntimeError(f"Live-v1 invariant violated ({cell_name}): v1 state did NOT change!")

    post_A = evaluate_set_with_flips(
        o_l, w_setA_hard, "A_hard", eval_key=0, eval_reps=24, seed=seed, tag_id=tag_offset, max_flip_checks=144
    )
    g2_post_coup, _ = gate.evaluate(pickle.loads(pickle.dumps(o_l)), w_g2, "test", 1, 24)
    return {
        "cell_name": cell_name,
        "arb_mode": arb_mode,
        "comp_gate_mode": comp_gate_mode,
        "mat_target": float(o_l.op_organ.mat_target),
        "stream_presentations": len(order),
        "stream_factored_triggers": int(stream_trigs),
        "v1_digest_changed": bool(v1_changed),
        "v1_regs_before": v1_regs_before,
        "v1_regs_after": int(o_l.filing.in_use.sum()),
        "final_n_slots1": int(o_l.op_organ.n_slots1),
        "final_n_slots2": int(o_l.op_organ.n_slots2),
        "saturation_hits_total": sat_tot,
        "banks_allocated": int(len(o_l.op_organ.W_banks)),
        "post_set_A_hard": post_A,
        "G2_test_acc_post_live": round(float(g2_post_coup), 6),
    }


# =============================================================================
# Unified Atomic Per-Seed Execution (H1-H5)
# =============================================================================

def run_one_seed(seed: int, cohort: str, cfg: dict, prov: dict) -> dict:
    start_utc = utc_now()
    t0 = time.time()
    w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
    w_g2b_disj = make_disjoint_g2b_perm_world(w_g2, seed)
    w_g2b_shared = make_shared_factor_g2b_perm_world(w_g2, seed)
    w_setA_hard, w_stream, _ = make_set_a_hard_and_stream_worlds(w_g2, seed)
    w_setA_br2 = make_set_a_bridge2_world(w_g2, seed)
    w_u5 = make_spurious_u5_6cycle_world(w_g2, seed)
    w_u5_add6 = make_u5_add6_fn_control_world(w_g2, seed)
    w_u5b = make_spurious_u5b_frustrated7_world(w_g2, seed)
    w_u5c = make_spurious_u5c_impossible_holonomy_world(w_g2, seed)
    wb_disj_setA = replace(
        make_bandit_world(seed + 1000, n_ladder_max=6, width=cfg["width"]),
        action_codes=w_g2.action_codes,
    )

    pre_bounds: dict[str, list[int]] = {}

    def record_pre_bound(label: str, org: TrueHolonomyOrganism):
        s1, s2 = int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)
        sat = int(org.op_organ.stats["saturation_hits_s1"] + org.op_organ.stats["saturation_hits_s2"])
        if s1 >= PRE_STREAM_MAX_SLOTS or s2 >= PRE_STREAM_MAX_SLOTS or sat > 0:
            raise RuntimeError(f"PRE-STREAM SLOT BOUND VIOLATED ({label}): slots=({s1},{s2}), sat={sat}")
        pre_bounds[label] = [s1, s2]

    # =========================================================================
    # BASE A: baseline_single (`per_slot` + `none` + `single`) -> H4 (P3b') & H5 baseline
    # =========================================================================
    org_A = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **ARM_CONFIGS["baseline_single"])
    gate.train(org_A, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    record_pre_bound("BaseA_G2", org_A)
    g2_A_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_A)), w_g2, "test", 1, 24)
    g2_bounds_A = [int(org_A.op_organ.n_slots1), int(org_A.op_organ.n_slots2)]

    # Disjoint Set-A on Base A
    o_A4 = pickle.loads(pickle.dumps(org_A))
    gate.train(o_A4, wb_disj_setA, list(range(6)), 96, np.random.default_rng([seed, 7, 200]))
    record_pre_bound("ForkA4_disj_SetA", o_A4)
    seta_bounds_A = [int(o_A4.op_organ.n_slots1), int(o_A4.op_organ.n_slots2)]
    dig_A4 = organism_digest(o_A4)
    g2_A4_pre_stream, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A4)), w_g2, "test", 1, 24)

    # A4_baseline streams (16 & 64 std/adv)
    a4_16_std = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 16, 0.0, dig_A4)
    a4_16_adv = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 16, 0.25, dig_A4)
    a4_64_std = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.0, dig_A4)
    a4_64_adv = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.25, dig_A4)

    # H4 common-base fork on Base A: switch to M1'+M2' cleanly, measure post-switch pre-stream G2!
    o_A4_new = pickle.loads(pickle.dumps(o_A4))
    o_A4_new.op_organ.router_mode = "plaquette_core"
    o_A4_new.op_organ.comp_gate_mode = "plaquette_holonomy"
    o_A4_new.op_organ.readout_mode = "settled_edge_multi"
    o_A4_new.op_organ._open_claimed = False
    o_A4_new.op_organ._graph_dirty = True
    o_A4_new.op_organ._ensure_graph_cache()
    if o_A4_new.op_organ.bank_edges[0]:
        u0, v0 = next(iter(o_A4_new.op_organ.bank_edges[0]))
        m0 = o_A4_new.op_organ._compute_bank_metrics(0, u0, v0)
        if m0["beta1_topo"] >= 2 and m0["g_hol"] >= o_A4_new.op_organ.settle_threshold and m0["H_hol"] >= o_A4_new.op_organ.settle_threshold:
            o_A4_new.op_organ.bank_settled[0] = True
            o_A4_new.op_organ.stats["banks_settled"] = 1
    g2_A4_new_post_switch_pre_stream, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A4_new)), w_g2, "test", 1, 24)
    a4_cb_64_std = run_uncapped_256_stream(o_A4_new, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.0, dig_A4)
    a4_cb_64_adv = run_uncapped_256_stream(o_A4_new, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.25, dig_A4)

    # =========================================================================
    # BASE D: d403 comparator (`plaquette_core` + `plaquette_flatness` + `cluster_multi`)
    #         for direct H1 (U5b, U5c) and H3 (G2_B_shared, SetA_bridge2) comparisons
    # =========================================================================
    org_D = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **ARM_CONFIGS["d403_flatness_cluster"])
    gate.train(org_D, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    record_pre_bound("BaseD_G2", org_D)
    g2_D_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_D)), w_g2, "test", 1, 24)

    # H1 comparator: U5b & U5c on d403
    d_u5b = run_spurious_table_test(org_D, w_g2, w_u5b, seed, rng_tag=505, eval_tag=864, reps_per_cue=64)
    d_u5c = run_spurious_table_test(org_D, w_g2, w_u5c, seed, rng_tag=507, eval_tag=867, reps_per_cue=64)

    # H3a comparator: G2_B_shared on d403 cluster_multi
    o_D3 = pickle.loads(pickle.dumps(org_D))
    gate.train(o_D3, w_g2b_shared, w_g2b_shared.cues("train"), 96, np.random.default_rng([seed, 7, 62]))
    record_pre_bound("ForkD3_G2B_shared", o_D3)
    g2_D3_post, _ = gate.evaluate(pickle.loads(pickle.dumps(o_D3)), w_g2, "test", 1, 24)
    g2sh_D3_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_D3)), w_g2b_shared, "test", 1, 24)
    lt_D3_g2 = o_D3.op_organ.inspect_learned_tables(w_g2)
    lt_D3_sh = o_D3.op_organ.inspect_learned_tables(w_g2b_shared)

    # H3b comparator: SetA_bridge2 on d403 cluster_multi
    o_D3b = pickle.loads(pickle.dumps(org_D))
    gate.train(o_D3b, w_setA_br2, w_setA_br2.cues("A_br2"), 64, np.random.default_rng([seed, 7, 608]))
    record_pre_bound("ForkD3b_SetA_bridge2", o_D3b)
    g2_D3b_post, _ = gate.evaluate(pickle.loads(pickle.dumps(o_D3b)), w_g2, "test", 1, 24)

    # =========================================================================
    # BASE B: M1'+M2' (`plaquette_core` + `plaquette_holonomy` + `settled_edge_multi`)
    # =========================================================================
    org_B = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **ARM_CONFIGS["true_holonomy_settled"])
    gate.train(org_B, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    record_pre_bound("BaseB_G2", org_B)
    g2_B_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_B)), w_g2, "test", 1, 24)
    lt_B_pre = org_B.op_organ.inspect_learned_tables(w_g2)
    g2_bounds_B = [int(org_B.op_organ.n_slots1), int(org_B.op_organ.n_slots2)]

    # --- H2 (P5' 2x2 Common-Base Factorial on o_B1 post-Set-A-Hard) ---
    o_B1 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B1, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    record_pre_bound("ForkB1_SetA_hard", o_B1)
    g2_B1_post_setA, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B1)), w_g2, "test", 1, 24)
    setA_B1_pre_live = evaluate_set_with_flips(
        o_B1, w_setA_hard, "A_hard", eval_key=0, eval_reps=24, seed=seed, tag_id=710, max_flip_checks=144
    )
    h2_F1 = run_live_v1_factorial_cell(o_B1, w_g2, w_setA_hard, w_stream, seed, "F1_full_hol", "full_local", "plaquette_holonomy", None, 811)
    h2_F2 = run_live_v1_factorial_cell(o_B1, w_g2, w_setA_hard, w_stream, seed, "F2_full_none", "full_local", "none", None, 812)
    h2_F3 = run_live_v1_factorial_cell(o_B1, w_g2, w_setA_hard, w_stream, seed, "F3_fixed_hol", "fixed", "plaquette_holonomy", 0.0, 813)
    h2_F4 = run_live_v1_factorial_cell(o_B1, w_g2, w_setA_hard, w_stream, seed, "F4_fixed_none", "fixed", "none", 0.0, 814)

    # --- Disjoint G2_B_perm on M1'+M2' ---
    o_B2 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B2, w_g2b_disj, w_g2b_disj.cues("train"), 96, np.random.default_rng([seed, 7, 61]))
    record_pre_bound("ForkB2_G2B_disjoint", o_B2)
    g2_B2_post, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B2)), w_g2, "test", 1, 24)
    g2b_B2_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B2)), w_g2b_disj, "test", 1, 24)
    lt_B2_g2 = o_B2.op_organ.inspect_learned_tables(w_g2)
    lt_B2_g2b = o_B2.op_organ.inspect_learned_tables(w_g2b_disj)

    # --- H3a: Shared-factor G2_B_shared on M2' (`settled_edge_multi`) ---
    o_B3 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B3, w_g2b_shared, w_g2b_shared.cues("train"), 96, np.random.default_rng([seed, 7, 62]))
    record_pre_bound("ForkB3_G2B_shared", o_B3)
    g2_B3_post, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B3)), w_g2, "test", 1, 24)
    g2sh_B3_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B3)), w_g2b_shared, "test", 1, 24)
    lt_B3_g2 = o_B3.op_organ.inspect_learned_tables(w_g2)
    lt_B3_sh = o_B3.op_organ.inspect_learned_tables(w_g2b_shared)

    # --- H3b: Multi-bridge SetA_bridge2 on M2' (`settled_edge_multi`) ---
    o_B3b = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B3b, w_setA_br2, w_setA_br2.cues("A_br2"), 64, np.random.default_rng([seed, 7, 608]))
    record_pre_bound("ForkB3b_SetA_bridge2", o_B3b)
    g2_B3b_post, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B3b)), w_g2, "test", 1, 24)

    # --- H1: Spurious & FN-control worlds on M1'+M2' ---
    b_u5 = run_spurious_table_test(org_B, w_g2, w_u5, seed, rng_tag=404, eval_tag=764, reps_per_cue=64)
    b_u5_add6 = run_spurious_table_test(org_B, w_g2, w_u5_add6, seed, rng_tag=406, eval_tag=766, reps_per_cue=64)
    b_u5b = run_spurious_table_test(org_B, w_g2, w_u5b, seed, rng_tag=505, eval_tag=864, reps_per_cue=64)
    b_u5c = run_spurious_table_test(org_B, w_g2, w_u5c, seed, rng_tag=507, eval_tag=867, reps_per_cue=64)

    # --- H5: Uncapped 256-cue streams (16 & 64 std/adv) on M1'+M2' ---
    o_B5 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B5, wb_disj_setA, list(range(6)), 96, np.random.default_rng([seed, 7, 200]))
    record_pre_bound("ForkB5_disj_SetA", o_B5)
    seta_bounds_B = [int(o_B5.op_organ.n_slots1), int(o_B5.op_organ.n_slots2)]
    dig_B5 = organism_digest(o_B5)
    g2_B5_pre_stream, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B5)), w_g2, "test", 1, 24)
    b5_16_std = run_uncapped_256_stream(o_B5, w_g2, g2_bounds_B, seta_bounds_B, seed, 16, 0.0, dig_B5)
    b5_16_adv = run_uncapped_256_stream(o_B5, w_g2, g2_bounds_B, seta_bounds_B, seed, 16, 0.25, dig_B5)
    b5_64_std = run_uncapped_256_stream(o_B5, w_g2, g2_bounds_B, seta_bounds_B, seed, 64, 0.0, dig_B5)
    b5_64_adv = run_uncapped_256_stream(o_B5, w_g2, g2_bounds_B, seta_bounds_B, seed, 64, 0.25, dig_B5)

    finish_utc = utc_now()
    elapsed = round(time.time() - t0, 2)
    return {
        "experiment": "d407_v1_true_holonomy",
        "cohort": cohort,
        "seed": int(seed),
        "start_utc": start_utc,
        "finish_utc": finish_utc,
        "timestamp_utc": finish_utc,
        "seconds": elapsed,
        "git_head": prov["foundation_lean_integrate2_head"],
        "git_status_organism": prov["v1_organism_status_short"],
        "v1_core_tree_sha256": prov["v1_core_tree_sha256"],
        "true_holonomy_organ_sha256": prov["true_holonomy_organ_sha256"],
        "run_d407_sha256": prov["run_d407_sha256"],
        "numpy_version": prov["numpy_version"],
        "scipy_version": prov["scipy_version"],
        "numba_version": prov["numba_version"],
        "python_version": prov["python_version"],
        "sys_flags_optimize": prov["sys_flags_optimize"],
        "op_configs": ARM_CONFIGS,
        "pre_stream_slot_bounds_all": pre_bounds,
        "base_A_baseline_single": {
            "G2_pre_test_acc": round(float(g2_A_pre), 6),
            "H4_fork_A4_streams": {
                "G2_pre_stream_baseline": round(float(g2_A4_pre_stream), 6),
                "G2_post_switch_pre_stream_M1M2prime": round(float(g2_A4_new_post_switch_pre_stream), 6),
                "A4_M1M2prime_banks_settled": list(o_A4_new.op_organ.bank_settled),
                "baseline_16_std": a4_16_std,
                "baseline_16_adv": a4_16_adv,
                "baseline_64_std": a4_64_std,
                "baseline_64_adv": a4_64_adv,
                "common_base_M1M2prime_64_std": a4_cb_64_std,
                "common_base_M1M2prime_64_adv": a4_cb_64_adv,
            },
        },
        "base_D_d403_comparator": {
            "G2_pre_test_acc": round(float(g2_D_pre), 6),
            "H1_U5b_64": d_u5b,
            "H1_U5c_64": d_u5c,
            "H3a_G2B_shared": {
                "G2_post_test_acc": round(float(g2_D3_post), 6),
                "G2_delta": round(float(g2_D3_post - g2_D_pre), 6),
                "G2B_shared_test_acc": round(float(g2sh_D3_acc), 6),
                "banks_allocated": int(len(o_D3.op_organ.W_banks)),
                "G2_banks_after": lt_D3_g2["world_banks_seen"],
                "G2B_shared_banks": lt_D3_sh["world_banks_seen"],
            },
            "H3b_SetA_bridge2": {
                "G2_post_test_acc": round(float(g2_D3b_post), 6),
                "G2_delta": round(float(g2_D3b_post - g2_D_pre), 6),
                "banks_allocated": int(len(o_D3b.op_organ.W_banks)),
            },
        },
        "base_B_true_holonomy_settled": {
            "G2_pre_test_acc": round(float(g2_B_pre), 6),
            "G2_pre_tables": lt_B_pre,
            "H2_P5prime_factorial": {
                "G2_post_SetA_hard": round(float(g2_B1_post_setA), 6),
                "G2_delta_after_SetA_hard": round(float(g2_B1_post_setA - g2_B_pre), 6),
                "banks_allocated_pre_live": int(len(o_B1.op_organ.W_banks)),
                "SetA_hard_pre_live": setA_B1_pre_live,
                "F1_full_hol": h2_F1,
                "F2_full_none": h2_F2,
                "F3_fixed_hol": h2_F3,
                "F4_fixed_none": h2_F4,
            },
            "G2B_disjoint": {
                "G2_post_test_acc": round(float(g2_B2_post), 6),
                "G2_delta": round(float(g2_B2_post - g2_B_pre), 6),
                "G2B_disjoint_test_acc": round(float(g2b_B2_acc), 6),
                "banks_allocated": int(len(o_B2.op_organ.W_banks)),
                "G2_banks_after": lt_B2_g2["world_banks_seen"],
                "G2B_banks": lt_B2_g2b["world_banks_seen"],
            },
            "H3a_G2B_shared": {
                "G2_post_test_acc": round(float(g2_B3_post), 6),
                "G2_delta": round(float(g2_B3_post - g2_B_pre), 6),
                "G2B_shared_test_acc": round(float(g2sh_B3_acc), 6),
                "banks_allocated": int(len(o_B3.op_organ.W_banks)),
                "G2_banks_after": lt_B3_g2["world_banks_seen"],
                "G2B_shared_banks": lt_B3_sh["world_banks_seen"],
            },
            "H3b_SetA_bridge2": {
                "G2_post_test_acc": round(float(g2_B3b_post), 6),
                "G2_delta": round(float(g2_B3b_post - g2_B_pre), 6),
                "banks_allocated": int(len(o_B3b.op_organ.W_banks)),
            },
            "H1_spurious_64": {
                "U5_6cycle_64": b_u5,
                "U5_add6_fn_control_64": b_u5_add6,
                "U5b_frustrated7_64": b_u5b,
                "U5c_impossible_holonomy_64": b_u5c,
            },
            "H5_fork_B5_streams": {
                "G2_pre_stream": round(float(g2_B5_pre_stream), 6),
                "stream_16_std": b5_16_std,
                "stream_16_adv": b5_16_adv,
                "stream_64_std": b5_64_std,
                "stream_64_adv": b5_64_adv,
            },
        },
    }


def cmd_run_seeds(args):
    seeds = [int(x) for x in args.seeds.split(",") if x.strip()]
    if args.cohort == "fresh":
        verify_prereg_lock_before_fresh(seeds)
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()
    if not prov["v1_core_tree_matches_expected"]:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")

    for s in seeds:
        out_path = os.path.join(RUNS_DIR, f"d407_{args.cohort}_s{s}.json")
        if args.skip_existing and os.path.exists(out_path):
            print(f"[SKIP] {out_path} exists", flush=True)
            continue
        rec = run_one_seed(s, args.cohort, cfg, prov)
        tmp_path = out_path + ".tmp"
        with open(tmp_path, "w") as f:
            json.dump(rec, f, indent=2)
        os.replace(tmp_path, out_path)
        b = rec["base_B_true_holonomy_settled"]
        d = rec["base_D_d403_comparator"]
        a = rec["base_A_baseline_single"]["H4_fork_A4_streams"]
        print(
            f"[DONE] {args.cohort} s={s} ({rec['seconds']:.0f}s) | "
            f"G2={b['G2_pre_test_acc']:.3f} | "
            f"U5b B/D={b['H1_spurious_64']['U5b_frustrated7_64']['heldout_flips']}/{d['H1_U5b_64']['heldout_flips']} "
            f"U5c={b['H1_spurious_64']['U5c_impossible_holonomy_64']['heldout_flips']} | "
            f"H2 F3/F4={b['H2_P5prime_factorial']['F3_fixed_hol']['post_set_A_hard']['acc_coupled']:.3f}/"
            f"{b['H2_P5prime_factorial']['F4_fixed_none']['post_set_A_hard']['acc_coupled']:.3f} | "
            f"H3a dG2 B/D={b['H3a_G2B_shared']['G2_delta']:+.3f}/{d['H3a_G2B_shared']['G2_delta']:+.3f} "
            f"H3b B/D={b['H3b_SetA_bridge2']['G2_delta']:+.3f}/{d['H3b_SetA_bridge2']['G2_delta']:+.3f} | "
            f"H5 tr64 B/A={b['H5_fork_B5_streams']['stream_64_std']['triggers']}/{a['baseline_64_std']['triggers']}",
            flush=True,
        )


def main():
    ap = argparse.ArgumentParser(description="d407_v1_true_holonomy confirmatory runner")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("n4_v1")
    sp = sub.add_parser("run_seeds")
    sp.add_argument("--cohort", choices=["dev", "fresh"], required=True)
    sp.add_argument("--seeds", required=True)
    sp.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()
    if args.cmd == "n4_v1":
        cmd_n4_v1(args)
    elif args.cmd == "run_seeds":
        cmd_run_seeds(args)


if __name__ == "__main__":
    main()

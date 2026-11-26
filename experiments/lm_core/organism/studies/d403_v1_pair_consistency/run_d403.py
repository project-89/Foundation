#!/usr/bin/env python3
"""
Wave 4 Track 4B (`d403_v1_pair_consistency`) Confirmatory Study Runner:
  - n4_v1    : N4 active op-branch bit-identity (`I_op=0`), `_force_op_off` bit-identity,
               Bank-0 & Bank-1 EP gradchecks (with zero cross-bank leakage proof), v1 & d1244 provenance.
  - run_seed : Unified atomic per-seed execution of P1-P5 (common-base forks + end-to-end M1+M2):
                 * P1: W/c-freeze causal proof on Set-A-Hard (common-base forked on Base A)
                 * P2: Local cluster-routed multi-readout coexistence on Set-A-Hard & G2_B_perm (M2)
                 * P3: 64-rep exposure-invariant S9 protection (end-to-end M1+M2 + common-base fork A4-M1)
                 * P4: U5 (6-cycle) + U5b (7-edge frustrated 3x3) rejection at 64 reps vs G2 generalization
                 * P5: Non-vacuous live-v1 Set-A-Hard retention under live_v1_adv (with common-base fixed_J16 fork)

STRICT ISOLATION:
  - Writes ONLY inside `/Users/parzival/workspace/foundation-scratch/v1_pair_consistency/`.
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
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
from pair_consistency_organ import (  # noqa: E402
    PairConsistencyOrganism,
    code_sha256,
    d1244_config_provenance,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    make_disjoint_g2b_perm_world,
    organism_digest,
    verify_ep_gradcheck,
)

EXPECTED_V1_TREE_SHA256 = "792dbbc88011c6610f98845a5b84db19cf8f5f0cc830240247aa04f354156d7d"
ARCHIVED_D401_V1_TREE_SHA256 = "3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52"
D401_N4_PATH = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d401_v1_s9_uncapped/runs/n4_v1.json"
FRESH_SEEDS = list(range(271, 286))  # n = 15, strictly disjoint from 221-240, 241-260, 261-270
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
}

ARM_CONFIGS = {
    "baseline_single": {
        **SHARED_BASE_CONFIG,
        "op_router_mode": "per_slot",
        "op_comp_gate_mode": "none",
        "op_plasticity_gate_mode": "none",
        "op_readout_mode": "single",
    },
    "pair_consistency_multi": {
        **SHARED_BASE_CONFIG,
        "op_router_mode": "plaquette_core",
        "op_comp_gate_mode": "plaquette_flatness",
        "op_plasticity_gate_mode": "none",
        "op_readout_mode": "cluster_multi",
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
        "pair_consistency_organ_sha256": code_sha256(os.path.join(OUT_ROOT, "pair_consistency_organ.py")),
        "run_d403_sha256": code_sha256(__file__),
        "numpy_version": np.__version__,
        "numba_version": numba.__version__,
        "python_version": sys.version.split()[0],
    }


def make_op_organism(config: dict, world: World1, seed: int, tag: int = 60, **op_kwargs) -> PairConsistencyOrganism:
    return PairConsistencyOrganism(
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
    org: PairConsistencyOrganism,
    noisy_cue: np.ndarray,
    mask: np.ndarray,
    rng_seed: list[int],
    require_factored: bool = True,
) -> dict:
    snap = pickle.dumps(org)
    o1 = pickle.loads(snap)
    r_coup = o1.respond(noisy_cue, mask, learn=False, rng=np.random.default_rng(rng_seed))
    ctx = o1._last_op_ctx
    factored = bool(ctx is not None and ctx["factored"])
    if require_factored:
        assert factored is True
        if not factored:
            raise RuntimeError(f"paired_clean_pickle_mouth_flip expected factored=True, got ctx={ctx}")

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
        "g_comp": round(float(ctx["g_comp"]), 5),
        "F_comp": round(float(ctx["F_comp"]), 5),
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
        "mean_J_eff": round(float(np.mean([r["J_eff"] for r in rows])), 5),
        "max_J_eff": round(float(max(r["J_eff"] for r in rows)), 5),
        "mean_I_op_rms": round(float(np.mean([r["I_op_rms"] for r in rows])), 5),
    }


def evaluate_set_with_flips(
    org: PairConsistencyOrganism,
    world: World1,
    which: str,
    eval_key: int,
    eval_reps: int,
    seed: int,
    tag_id: int,
    max_flip_checks: int = 48,
) -> dict:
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
    for c in cues_list:
        noisy, mask = world.present(c, ev_rng, eval_reps)
        cue_checked = 0
        for k in range(eval_reps):
            tot += 1
            s1, s2, sc1, sc2, ov1, ov2 = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                trigs += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                row = {"cue": int(c), "rep": int(k), "s1": int(s1), "s2": int(s2), **tel}
                if flips_checked < max_flip_checks and cue_checked < per_cue_cap:
                    chk = paired_clean_pickle_mouth_flip(
                        o_chk, noisy[k], mask[k], [seed, tag_id, int(c), int(k)], require_factored=True
                    )
                    flips_checked += 1
                    cue_checked += 1
                    flips_happened += int(chk["flipped"])
                    row["flipped"] = bool(chk["flipped"])
                trig_rows.append(row)

    return {
        "acc_coupled": round(float(acc_coup), 6),
        "acc_op_off": round(float(acc_off), 6),
        "gap_coupled_minus_off": round(float(acc_coup - acc_off), 6),
        "presentations": tot,
        "triggers": trigs,
        "trigger_rate": round(trigs / max(tot, 1), 6),
        "flips_checked": flips_checked,
        "flips_happened": flips_happened,
        "flip_rate_given_trigger": round(flips_happened / flips_checked, 6) if flips_checked else None,
        "trigger_telemetry": summarize_trigger_telemetry(trig_rows),
    }


# =============================================================================
# Worlds: Set-A-Hard + Live Stream (exact d401), U5 (exact d401), U5b (7-edge)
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


def make_spurious_u5_6cycle_world(w_g2: World1, seed: int) -> World1:
    """Exact d401 U5: 3x3 arbitrary non-compositional 6-cycle (6 trained, 3 held-out)."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 404, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    train_cues = [0, 1, 4, 5, 8, 6]
    heldout_cues = [2, 3, 7]
    acts = rng.integers(0, 4, size=9).tolist()
    rule = {c: int(acts[c]) for c in range(9)}
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule=rule, sets={"train": train_cues, "heldout": heldout_cues})


def make_spurious_u5b_frustrated_7edge_world(w_g2: World1, seed: int) -> World1:
    """
    Harder adversarial U5b: 3x3 non-compositional table with 7 trained edges (beta1_topo = 2,
    containing TWO closed 2x2 plaquettes!) and 2 held-out recombinations.
    Tests whether plaquette flatness (`g_comp`) rejects non-compositional tables EVEN WHEN
    closed plaquettes and beta1 >= 2 are present!
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 505, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {
        0: int(perm[0]),  # (0,0)
        1: int(perm[0]),  # (0,1)
        3: int(perm[0]),  # (1,0)
        4: int(perm[2]),  # (1,1) frustrated corner
        2: int(perm[1]),  # (0,2)
        6: int(perm[3]),  # (2,0)
        8: int(perm[1]),  # (2,2)
        5: int(perm[3]),  # (1,2) held-out
        7: int(perm[2]),  # (2,1) held-out
    }
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule=rule, sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]})


# =============================================================================
# Command 1: N4 Bit-Identity (I_op=0 AND _force_op_off=True) + Gradchecks
# =============================================================================

def cmd_n4_v1(_args):
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()
    if not prov["v1_core_tree_matches_expected"]:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")

    gc_b0 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1=False)
    gc_b1 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1=True)
    for name, g in [("pos_only_bank0_g05_ns00", gc_b0), ("pos_only_bank1_g05_ns00_isolation", gc_b1)]:
        print(
            f"[N4/V1] {name}: pass={g['pass']} | ideal cos={g['ideal_asymptotic']['cos_sim']:.10f} | "
            f"actual cos={g['actual_training_config']['cos_sim']:.10f}",
            flush=True,
        )

    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=101, tag=60, **cfg)
    org_op0 = PairConsistencyOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, op_force_zero_current=True,
        **ARM_CONFIGS["pair_consistency_multi"], **cfg,
    )
    org_off = PairConsistencyOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True,
        **ARM_CONFIGS["pair_consistency_multi"], **cfg,
    )
    org_off._force_op_off = True

    tr_ref = gate.train(org_ref, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))
    tr_op0 = gate.train(org_op0, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))
    tr_off = gate.train(org_off, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))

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
    d401_n4_data = json.load(open(D401_N4_PATH))
    d401_ref_dig = d401_n4_data["n4_active_op_branch_bit_identity"]["digest_ref"]
    diffs_vs_d401 = {k: (d401_ref_dig[k], dig_ref[k]) for k in d401_ref_dig if d401_ref_dig[k] != dig_ref[k]}
    n4_vs_d401_pass = bool(not diffs_vs_d401)
    print(
        f"[N4] Active op-branch (I_op=0): {'PASS (0/11 diffs)' if n4_op0_pass else 'FAIL'} "
        f"(branch={org_op0._op_clamped_branch_calls}, factored={org_op0.op_organ.stats['factored_reads']}) | "
        f"_force_op_off: {'PASS (0/11 diffs)' if n4_off_pass else 'FAIL'} | "
        f"vs archived d401 (3e7b7ef5): {'PASS (0/11 diffs)' if n4_vs_d401_pass else 'FAIL'}",
        flush=True,
    )

    out = {
        "timestamp_utc": utc_now(),
        "provenance": prov,
        "gradchecks": {
            "pos_only_bank0_g05_ns00": gc_b0,
            "pos_only_bank1_g05_ns00_isolation": gc_b1,
        },
        "n4_active_op_branch_bit_identity": {
            "pass": n4_op0_pass,
            "seed": 101,
            "per_cue": 96,
            "eval_reps": 24,
            "op_clamped_branch_calls": int(org_op0._op_clamped_branch_calls),
            "factored_reads": int(org_op0.op_organ.stats["factored_reads"]),
            "total_reads": int(org_op0.op_organ.stats["total_reads"]),
            "n_digest_fields": len(dig_ref),
            "digest_ref": dig_ref,
            "digest_op0": dig_op0,
            "digest_diffs": diffs_op0,
        },
        "n4_force_op_off_bit_identity": {
            "pass": n4_off_pass,
            "seed": 101,
            "op_clamped_branch_calls": int(org_off._op_clamped_branch_calls),
            "factored_reads": int(org_off.op_organ.stats["factored_reads"]),
            "n_digest_fields": len(dig_ref),
            "digest_off": dig_off,
            "digest_diffs": diffs_off,
        },
        "n4_vs_archived_d401_tree_bit_identity": {
            "pass": n4_vs_d401_pass,
            "archived_d401_v1_tree_sha256": ARCHIVED_D401_V1_TREE_SHA256,
            "live_v1_tree_sha256": prov["v1_core_tree_sha256"],
            "n_digest_fields": len(d401_ref_dig),
            "digest_diffs": diffs_vs_d401,
            "note": "Proves live v1 HEAD (after sibling Track 4A d402 bank_target opt-in commit) is bit-identical (0/11 diffs) to d401 tree 3e7b7ef5 on standing FCXP0KSL_R64_W64.",
        },
        "seconds": round(time.time() - t0, 2),
    }
    p = os.path.join(RUNS_DIR, "n4_v1.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[N4/V1] Saved {p} ({out['seconds']}s)", flush=True)
    if not (n4_op0_pass and n4_off_pass and n4_vs_d401_pass and gc_b0["pass"] and gc_b1["pass"]):
        sys.exit(2)


# =============================================================================
# Core Helpers: Uncapped 256-cue Stream (P3), U5/U5b (P4), Live-v1 Stream (P5)
# =============================================================================

def run_uncapped_256_stream(
    org_start: PairConsistencyOrganism,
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
            assert tel["factored"] is True
            if not tel["factored"]:
                raise RuntimeError("Trigger telemetry returned factored=False inside is_factored!")

            if adversarial_reward_p > 0.0:
                x2, o_st, _, _ = o_s.op_organ.relax(s1, s2)
                act_r = int(rew_rng.integers(0, 4))
                rew_r = int(rew_rng.random() < adversarial_reward_p)
                o_s.op_organ.ep_update(s1, s2, (x2, o_st), act_r, rew_r, k_v1=float(tel["k_v1"]))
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
    org_start: PairConsistencyOrganism,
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
    for c_ho in w_spur.cues("heldout"):
        noisy, mask = w_spur.present(c_ho, ho_rng, eval_reps_ho)
        for k in range(eval_reps_ho):
            ho_tot += 1
            s1, s2, _, _, _, _ = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                ho_fact += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                chk = paired_clean_pickle_mouth_flip(
                    o_chk, noisy[k], mask[k], [seed, eval_tag, int(c_ho), int(k)], require_factored=True
                )
                ho_flips += int(chk["flipped"])
                ho_tels.append({**tel, "flipped": bool(chk["flipped"])})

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
        "heldout_telemetry": summarize_trigger_telemetry(ho_tels),
        "G2_test_acc_post": round(float(g2_post), 6),
        "final_n_slots1": int(o_m.op_organ.n_slots1),
        "final_n_slots2": int(o_m.op_organ.n_slots2),
        "saturation_hits_total": sat_tot,
        "banks_allocated": int(len(o_m.op_organ.W_banks)),
    }


def run_live_v1_stream(
    org_start: PairConsistencyOrganism,
    w_g2: World1,
    w_setA_hard: World1,
    w_stream: World1,
    seed: int,
    mode: str,
    tag_offset: int,
    force_fixed_no_comp: bool = False,
) -> dict:
    v1_digest_before = organism_digest(org_start)
    v1_regs_before = int(org_start.filing.in_use.sum())
    o_l = pickle.loads(pickle.dumps(org_start))
    if force_fixed_no_comp:
        o_l.op_organ.arb_mode = "fixed"
        o_l.op_organ.comp_gate_mode = "none"
        o_l.op_organ.mat_target = 0.0
    o_l.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
    o_l.op_organ.reset_saturation_counters()

    rng = np.random.default_rng([seed, 7, 332])
    rew_rng = np.random.default_rng([seed, 8, 332])
    order = [c for c in w_stream.cues("stream") for _ in range(16)]
    rng.shuffle(order)

    stream_trigs = 0
    for c in order:
        noisy, mask = w_stream.present(c, rng, 1)
        if mode == "live_v1_std":
            o_l.respond(noisy[0], mask[0], learn=True)
        elif mode == "live_v1_adv":
            if c < 8:
                is_rew = lambda act, c=c: w_stream.reward(c, act)
            else:
                is_rew = lambda act: bool(rew_rng.random() < 0.25)
            o_l.learn_from_reward(noisy[0], mask[0], is_rew)
        else:
            raise ValueError(mode)
        if o_l._last_op_ctx is not None and o_l._last_op_ctx["factored"]:
            stream_trigs += 1

    sat_tot = int(o_l.op_organ.stats["saturation_hits_s1"] + o_l.op_organ.stats["saturation_hits_s2"])
    if sat_tot != 0 or o_l.op_organ.n_slots1 >= UNCAPPED_MAX_SLOTS or o_l.op_organ.n_slots2 >= UNCAPPED_MAX_SLOTS:
        raise RuntimeError("Live-v1 stream hit slot saturation!")
    v1_changed = (organism_digest(o_l) != v1_digest_before)
    if not v1_changed:
        raise RuntimeError("Live-v1 invariant violated: v1 state did NOT change!")

    post_A = evaluate_set_with_flips(o_l, w_setA_hard, "A_hard", eval_key=0, eval_reps=24, seed=seed, tag_id=tag_offset)
    g2_post_coup, _ = gate.evaluate(pickle.loads(pickle.dumps(o_l)), w_g2, "test", 1, 24)
    return {
        "mode": mode,
        "force_fixed_no_comp": bool(force_fixed_no_comp),
        "total_presentations": len(order),
        "v1_registers_before": v1_regs_before,
        "v1_registers_after": int(o_l.filing.in_use.sum()),
        "v1_digest_changed_verified": bool(v1_changed),
        "stream_triggers": stream_trigs,
        "final_n_slots1": int(o_l.op_organ.n_slots1),
        "final_n_slots2": int(o_l.op_organ.n_slots2),
        "saturation_hits_total": sat_tot,
        "post_set_A_hard": post_A,
        "post_G2_coupled": round(float(g2_post_coup), 6),
        "banks_allocated": int(len(o_l.op_organ.W_banks)),
    }


# =============================================================================
# Unified Atomic Per-Seed Execution (`run_seed`)
# =============================================================================

def check_pre_stream_bounds(org: PairConsistencyOrganism, label: str) -> list[int]:
    b = [int(org.op_organ.n_slots1), int(org.op_organ.n_slots2)]
    sat = int(org.op_organ.stats["saturation_hits_s1"] + org.op_organ.stats["saturation_hits_s2"])
    if b[0] >= PRE_STREAM_MAX_SLOTS or b[1] >= PRE_STREAM_MAX_SLOTS or sat != 0:
        raise RuntimeError(f"Pre-stream slot saturation on {label}: bounds={b}, sat={sat}")
    return b


def run_single_seed(cohort: str, seed: int) -> dict:
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    prov = collect_v1_provenance()
    if not prov["v1_core_tree_matches_expected"]:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")

    w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
    w_g2b = make_disjoint_g2b_perm_world(w_g2, seed)
    w_setA_hard, w_stream, _ = make_set_a_hard_and_stream_worlds(w_g2, seed)
    wb_A = replace(make_bandit_world(seed, n_ladder_max=256, width=cfg["width"]), action_codes=w_g2.action_codes)
    w_u5 = make_spurious_u5_6cycle_world(w_g2, seed)
    w_u5b = make_spurious_u5b_frustrated_7edge_world(w_g2, seed)

    # -------------------------------------------------------------------------
    # BASE A: `baseline_single` (exact d401 strict_router__full_local)
    # -------------------------------------------------------------------------
    org_A = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **ARM_CONFIGS["baseline_single"])
    gate.train(org_A, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_pre_A, _ = gate.evaluate(pickle.loads(pickle.dumps(org_A)), w_g2, "test", 1, 24)
    lt_g2_A = org_A.op_organ.inspect_learned_tables(w_g2)
    g2_bounds_A = check_pre_stream_bounds(org_A, "BaseA_G2")

    # Fork A1 (P1 unfrozen Set-A-Hard)
    o_A1 = pickle.loads(pickle.dumps(org_A))
    gate.train(o_A1, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    g2_A1_post_sa, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A1)), w_g2, "test", 1, 24)
    sa_A1 = evaluate_set_with_flips(o_A1, w_setA_hard, "A_hard", 0, 24, seed, tag_id=101)
    bounds_A1 = check_pre_stream_bounds(o_A1, "ForkA1_SetA_unfrozen")

    # Fork A2 (P1 W/c-frozen Set-A-Hard — exact common-base counterfactual!)
    o_A2 = pickle.loads(pickle.dumps(org_A))
    o_A2.op_organ.freeze_Wc = True
    gate.train(o_A2, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    g2_A2_post_sa, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A2)), w_g2, "test", 1, 24)
    sa_A2 = evaluate_set_with_flips(o_A2, w_setA_hard, "A_hard", 0, 24, seed, tag_id=102)
    bounds_A2 = check_pre_stream_bounds(o_A2, "ForkA2_SetA_WcFrozen")

    # Fork A3 (P2 single-readout comparator on G2_B_perm)
    o_A3 = pickle.loads(pickle.dumps(org_A))
    gate.train(o_A3, w_g2b, w_g2b.cues("train"), 96, np.random.default_rng([seed, 7, 61]))
    g2_A3_post_b, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A3)), w_g2, "test", 1, 24)
    g2b_A3_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_A3)), w_g2b, "test", 1, 24)
    bounds_A3 = check_pre_stream_bounds(o_A3, "ForkA3_G2B_single")

    # Fork A4 (P3 baseline_single S9 streams + C1-free common-base M1+M2 fork A4_M1!)
    o_A4 = pickle.loads(pickle.dumps(org_A))
    gate.train(o_A4, wb_A, wb_A.cues("A"), 96, np.random.default_rng([seed, 7, 1]))
    seta_bounds_A = check_pre_stream_bounds(o_A4, "ForkA4_SetA")
    v1_dig_A4 = organism_digest(o_A4)
    a4_16_std = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 16, 0.0, v1_dig_A4)
    a4_16_adv = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 16, 0.25, v1_dig_A4)
    a4_64_std = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.0, v1_dig_A4)
    a4_64_adv = run_uncapped_256_stream(o_A4, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.25, v1_dig_A4)

    # Common-base C1-free M1+M2 stream fork from identical o_A4 state
    o_A4_m1 = pickle.loads(pickle.dumps(o_A4))
    o_A4_m1.op_organ.router_mode = "plaquette_core"
    o_A4_m1.op_organ.comp_gate_mode = "plaquette_flatness"
    o_A4_m1.op_organ.readout_mode = "cluster_multi"
    o_A4_m1.op_organ._graph_dirty = True
    o_A4_m1.op_organ._ensure_graph_cache()
    a4_m1_64_std = run_uncapped_256_stream(o_A4_m1, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.0, v1_dig_A4)
    a4_m1_64_adv = run_uncapped_256_stream(o_A4_m1, w_g2, g2_bounds_A, seta_bounds_A, seed, 64, 0.25, v1_dig_A4)

    # Fork A5 (P4 baseline_single on U5 6-cycle & U5b 7-edge frustrated 3x3 at 64 reps)
    a5_u5 = run_spurious_table_test(org_A, w_g2, w_u5, seed, rng_tag=404, eval_tag=764, reps_per_cue=64, eval_reps_ho=12)
    a5_u5b = run_spurious_table_test(org_A, w_g2, w_u5b, seed, rng_tag=505, eval_tag=864, reps_per_cue=64, eval_reps_ho=12)

    # -------------------------------------------------------------------------
    # BASE B: `pair_consistency_multi` (M1 + M2 end-to-end from step 0)
    # -------------------------------------------------------------------------
    org_B = make_op_organism(cfg, w_g2, seed, tag=60, operator_organ=True, **ARM_CONFIGS["pair_consistency_multi"])
    gate.train(org_B, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_pre_B, _ = gate.evaluate(pickle.loads(pickle.dumps(org_B)), w_g2, "test", 1, 24)
    lt_g2_B = org_B.op_organ.inspect_learned_tables(w_g2)
    g2_bounds_B = check_pre_stream_bounds(org_B, "BaseB_G2")

    # Fork B1 (P2 Set-A-Hard multi-readout + P5 non-vacuous live-v1 retention & common-base fixed_J16 fork)
    o_B1 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B1, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    g2_B1_post_sa, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B1)), w_g2, "test", 1, 24)
    sa_B1_pre_live = evaluate_set_with_flips(o_B1, w_setA_hard, "A_hard", 0, 24, seed, tag_id=201)
    bounds_B1 = check_pre_stream_bounds(o_B1, "ForkB1_SetA_multi")
    banks_B1_after_sa = int(len(o_B1.op_organ.W_banks))

    b1_live_std = run_live_v1_stream(o_B1, w_g2, w_setA_hard, w_stream, seed, "live_v1_std", tag_offset=210, force_fixed_no_comp=False)
    b1_live_adv = run_live_v1_stream(o_B1, w_g2, w_setA_hard, w_stream, seed, "live_v1_adv", tag_offset=211, force_fixed_no_comp=False)
    b1_live_adv_fixed = run_live_v1_stream(o_B1, w_g2, w_setA_hard, w_stream, seed, "live_v1_adv", tag_offset=212, force_fixed_no_comp=True)

    # Fork B2 (P2 dual compositional Z4 coexistence: G2 + G2_B_perm)
    o_B2 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B2, w_g2b, w_g2b.cues("train"), 96, np.random.default_rng([seed, 7, 61]))
    g2_B2_post_b, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B2)), w_g2, "test", 1, 24)
    g2b_B2_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_B2)), w_g2b, "test", 1, 24)
    lt_g2_B2_after = o_B2.op_organ.inspect_learned_tables(w_g2)
    lt_g2b_B2 = o_B2.op_organ.inspect_learned_tables(w_g2b)
    bounds_B2 = check_pre_stream_bounds(o_B2, "ForkB2_G2B_multi")

    # Fork B3 (P3 end-to-end M1+M2 uncapped S9 streams: 16 & 64 reps, std & adv)
    o_B3 = pickle.loads(pickle.dumps(org_B))
    gate.train(o_B3, wb_A, wb_A.cues("A"), 96, np.random.default_rng([seed, 7, 1]))
    seta_bounds_B = check_pre_stream_bounds(o_B3, "ForkB3_SetA")
    v1_dig_B3 = organism_digest(o_B3)
    b3_16_std = run_uncapped_256_stream(o_B3, w_g2, g2_bounds_B, seta_bounds_B, seed, 16, 0.0, v1_dig_B3)
    b3_16_adv = run_uncapped_256_stream(o_B3, w_g2, g2_bounds_B, seta_bounds_B, seed, 16, 0.25, v1_dig_B3)
    b3_64_std = run_uncapped_256_stream(o_B3, w_g2, g2_bounds_B, seta_bounds_B, seed, 64, 0.0, v1_dig_B3)
    b3_64_adv = run_uncapped_256_stream(o_B3, w_g2, g2_bounds_B, seta_bounds_B, seed, 64, 0.25, v1_dig_B3)

    # Fork B4 (P4 end-to-end M1+M2 on U5 6-cycle & U5b 7-edge frustrated 3x3 at 64 reps)
    b4_u5 = run_spurious_table_test(org_B, w_g2, w_u5, seed, rng_tag=404, eval_tag=764, reps_per_cue=64, eval_reps_ho=12)
    b4_u5b = run_spurious_table_test(org_B, w_g2, w_u5b, seed, rng_tag=505, eval_tag=864, reps_per_cue=64, eval_reps_ho=12)

    rec = {
        "timestamp_utc": utc_now(),
        "experiment": "d403_v1_pair_consistency",
        "cohort": cohort,
        "seed": int(seed),
        "foundation_lean_integrate2_head": prov["foundation_lean_integrate2_head"],
        "v1_core_tree_sha256": prov["v1_core_tree_sha256"],
        "pair_consistency_organ_sha256": prov["pair_consistency_organ_sha256"],
        "run_d403_sha256": prov["run_d403_sha256"],
        "op_configs": {
            "baseline_single": org_A.op_organ.config_dict(),
            "pair_consistency_multi": org_B.op_organ.config_dict(),
        },
        "pre_stream_slot_bounds_all": {
            "BaseA_G2": g2_bounds_A,
            "ForkA1_SetA_unfrozen": bounds_A1,
            "ForkA2_SetA_WcFrozen": bounds_A2,
            "ForkA3_G2B_single": bounds_A3,
            "ForkA4_SetA": seta_bounds_A,
            "BaseB_G2": g2_bounds_B,
            "ForkB1_SetA_multi": bounds_B1,
            "ForkB2_G2B_multi": bounds_B2,
            "ForkB3_SetA": seta_bounds_B,
        },
        "base_A_baseline_single": {
            "g2_test_acc_pre": round(float(g2_pre_A), 6),
            "g2_exact_pre": bool(lt_g2_A["grid_classification"].get("exact_rule_match", False)),
            "g2_slot_bounds": g2_bounds_A,
            "v1_regs_after_g2": int(org_A.filing.in_use.sum()),
            "P1_fork_A1_setA_unfrozen": {
                "G2_test_acc_post": round(float(g2_A1_post_sa), 6),
                "G2_delta": round(float(g2_A1_post_sa - g2_pre_A), 6),
                "SetA_hard": sa_A1,
            },
            "P1_fork_A2_setA_Wc_frozen": {
                "G2_test_acc_post": round(float(g2_A2_post_sa), 6),
                "G2_delta": round(float(g2_A2_post_sa - g2_pre_A), 6),
                "SetA_hard": sa_A2,
            },
            "P2_fork_A3_G2B_single": {
                "G2_test_acc_post": round(float(g2_A3_post_b), 6),
                "G2_delta": round(float(g2_A3_post_b - g2_pre_A), 6),
                "G2B_perm_test_acc": round(float(g2b_A3_acc), 6),
            },
            "P3_fork_A4_streams": {
                "stream_16_std": a4_16_std,
                "stream_16_adv": a4_16_adv,
                "stream_64_std": a4_64_std,
                "stream_64_adv": a4_64_adv,
                "common_base_M1M2_64_std": a4_m1_64_std,
                "common_base_M1M2_64_adv": a4_m1_64_adv,
            },
            "P4_fork_A5_spurious": {
                "U5_6cycle_64": a5_u5,
                "U5b_frustrated7_64": a5_u5b,
            },
        },
        "base_B_pair_consistency_multi": {
            "g2_test_acc_pre": round(float(g2_pre_B), 6),
            "g2_exact_pre": bool(lt_g2_B["grid_classification"].get("exact_rule_match", False)),
            "g2_F_comp_pre": lt_g2_B["world_F_comp"],
            "g2_g_comp_pre": lt_g2_B["world_g_comp"],
            "g2_banks_pre": lt_g2_B["world_banks_seen"],
            "g2_slot_bounds": g2_bounds_B,
            "v1_regs_after_g2": int(org_B.filing.in_use.sum()),
            "P2_fork_B1_setA_multi": {
                "G2_test_acc_post": round(float(g2_B1_post_sa), 6),
                "G2_delta": round(float(g2_B1_post_sa - g2_pre_B), 6),
                "banks_allocated": banks_B1_after_sa,
                "SetA_hard_pre_live": sa_B1_pre_live,
            },
            "P5_fork_B1_live_v1": {
                "live_v1_std": b1_live_std,
                "live_v1_adv": b1_live_adv,
                "live_v1_adv_common_base_fixed_J16": b1_live_adv_fixed,
            },
            "P2_fork_B2_G2B_multi": {
                "G2_test_acc_post": round(float(g2_B2_post_b), 6),
                "G2_delta": round(float(g2_B2_post_b - g2_pre_B), 6),
                "G2B_perm_test_acc": round(float(g2b_B2_acc), 6),
                "G2B_exact": bool(lt_g2b_B2["grid_classification"].get("exact_rule_match", False)),
                "G2_banks_after": lt_g2_B2_after["world_banks_seen"],
                "G2B_banks": lt_g2b_B2["world_banks_seen"],
                "banks_allocated": int(len(o_B2.op_organ.W_banks)),
            },
            "P3_fork_B3_streams": {
                "stream_16_std": b3_16_std,
                "stream_16_adv": b3_16_adv,
                "stream_64_std": b3_64_std,
                "stream_64_adv": b3_64_adv,
            },
            "P4_fork_B4_spurious": {
                "U5_6cycle_64": b4_u5,
                "U5b_frustrated7_64": b4_u5b,
            },
        },
        "seconds": round(time.time() - t0, 2),
    }

    p = os.path.join(RUNS_DIR, f"d403_{cohort}_s{seed}.json")
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(rec, f, indent=2)
    os.replace(tmp, p)

    print(
        f"[d403:{cohort}] s={seed} ({rec['seconds']:.0f}s) | "
        f"P1(BaseA G2={g2_pre_A:.3f} -> unfr={g2_A1_post_sa:.3f} vs frz={g2_A2_post_sa:.3f}) | "
        f"P2(BaseB G2={g2_pre_B:.3f} -> SA:{g2_B1_post_sa:.3f}, G2B:{g2_B2_post_b:.3f}/B={g2b_B2_acc:.3f}) | "
        f"P3(64std tr={a4_64_std['triggers']}->{b3_64_std['triggers']}, 64adv G2={a4_64_adv['G2_test_acc_post_stream']:.3f}->{b3_64_adv['G2_test_acc_post_stream']:.3f}) | "
        f"P4(U5={a5_u5['heldout_flips']}->{b4_u5['heldout_flips']}/36, U5b={a5_u5b['heldout_flips']}->{b4_u5b['heldout_flips']}/24) | "
        f"P5(liveAdv SA={b1_live_adv['post_set_A_hard']['acc_coupled']:.3f}/{b1_live_adv['post_set_A_hard']['acc_op_off']:.3f} vs fix={b1_live_adv_fixed['post_set_A_hard']['acc_coupled']:.3f})",
        flush=True,
    )
    return rec


def cmd_run_seeds(args):
    seeds = [int(s) for s in args.seeds.split(",")]
    for s in seeds:
        if args.cohort == "dev" and s >= 200:
            raise RuntimeError(f"REFUSING dev cohort on fresh seed {s}!")
        if args.cohort == "fresh" and s not in FRESH_SEEDS:
            raise RuntimeError(f"REFUSING fresh cohort on seed {s} outside preregistered {FRESH_SEEDS[0]}..{FRESH_SEEDS[-1]}!")
    for s in seeds:
        p = os.path.join(RUNS_DIR, f"d403_{args.cohort}_s{s}.json")
        if args.skip_existing and os.path.exists(p):
            print(f"[SKIP] {args.cohort} s={s}", flush=True)
            continue
        run_single_seed(args.cohort, s)


def main():
    p = argparse.ArgumentParser(description="Wave 4 Track 4B (`d403_v1_pair_consistency`) Runner")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("n4_v1", help="N4 active & force-off bit-identity + Bank-0/1 EP gradchecks + provenance")
    ps = sub.add_parser("run_seeds", help="Run unified atomic P1-P5 protocol per seed")
    ps.add_argument("--cohort", required=True, choices=["dev", "fresh"])
    ps.add_argument("--seeds", required=True)
    ps.add_argument("--skip-existing", action="store_true")
    args = p.parse_args()
    if args.cmd == "n4_v1":
        cmd_n4_v1(args)
    elif args.cmd == "run_seeds":
        cmd_run_seeds(args)


if __name__ == "__main__":
    main()

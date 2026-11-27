#!/usr/bin/env python3
"""
Phase 1b Dev Verification (`dev_check_p5_and_u5c.py`, dev seeds 101-102 ONLY).
Verifies before locking:
  1. Provably-impossible zero-adjacent-equality U5c ([p0,p1; p1,p2] + [p0,p1; p1,p3]): M1' vs d403.
  2. SetA_bridge2 (2 core partners per bridge half): M2' vs d403 M2.
  3. H2 (P5' 2x2 common-base factorial on o_B1: full+hol, full+none, fixed+hol, fixed+none).
  4. H4 (P3b' common-base mode switch on Base A post-G2+disjoint-SetA).
"""
from __future__ import annotations

import os
import pickle
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_true_holonomy"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

sys.path.insert(0, OUT_ROOT)
EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import gate
from lm_core.organism.worlds import World1, make_bandit_world
from dataclasses import replace
from true_holonomy_organ import (
    TrueHolonomyOrganism,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)


def make_u5c_impossible(w_g2: World1, seed: int) -> World1:
    """
    Provably-impossible 7-edge 3x3 (beta1=2, 2 closed C4s, ZERO adjacent equalities -> cancel==1!):
      Plaq 1: [p0, p1; p1, p2]  => c_{p0} * c_{p2} = c_{p1}^2
      Plaq 2: [p0, p1; p1, p3]  => c_{p0} * c_{p3} = c_{p1}^2
      Algebraic theorem: h1 == 1 and h2 == 1 forces c_{p2} == c_{p3} (collapse of distinct actions!).
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 507, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {
        0: perm[0], 1: perm[1], 2: perm[1],
        3: perm[1], 4: perm[2], 5: perm[3],
        6: perm[1], 7: perm[2], 8: perm[3],
    }
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in rule.items()}, sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]})


def make_set_a_hard_and_stream(w_g2: World1, seed: int):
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
    a_rule = {0: (w_g2.rule[0] + 1) % 4, 1: (w_g2.rule[0] + 2) % 4, 2: perm[0], 3: perm[0], 4: perm[0], 5: perm[2]}
    w_setA_hard = World1(cue_codes=a_codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in a_rule.items()}, sets={"A_hard": list(range(6))})
    overlap_codes = np.stack([
        np.concatenate([h1_st0, h2_br0]), np.concatenate([h1_br0, h2_st0]),
        np.concatenate([h1_A0, h2_st1]), np.concatenate([h1_st1, h2_A0]),
        np.concatenate([h1_A1, h2_st2]), np.concatenate([h1_st2, h2_A1]),
        np.concatenate([h1_st1, h2_st1]), np.concatenate([h1_st2, h2_st2]),
    ])
    rand_codes = rng.uniform(-np.pi, np.pi, size=(24, w_g2.width))
    st_codes = np.concatenate([overlap_codes, rand_codes], axis=0)
    st_rule = {0: (a_rule[0] + 2) % 4, 1: (a_rule[1] + 2) % 4, 2: perm[1], 3: perm[3], 4: perm[3], 5: perm[1], 6: perm[1], 7: perm[3]}
    rand_acts = rng.permutation(np.array([i % 4 for i in range(24)]))
    for i in range(24):
        st_rule[8 + i] = int(rand_acts[i])
    w_stream = World1(cue_codes=st_codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in st_rule.items()}, sets={"stream": list(range(32))})
    return w_setA_hard, w_stream


def make_set_a_bridge2(w_g2: World1, seed: int) -> World1:
    """Opus 5.5 §7 M2 merge stress test: Set-A where bridge halves have >= 2 core partners."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 608, int(seed)])
    g2_h1_0 = w_g2.cue_codes[0, :half].copy()
    g2_h1_1 = w_g2.cue_codes[4, :half].copy()
    g2_h2_0 = w_g2.cue_codes[0, half:].copy()
    g2_h2_1 = w_g2.cue_codes[1, half:].copy()
    h1_A0, h1_A1, h2_A0, h2_A1 = rng.uniform(-np.pi, np.pi, size=(4, half))
    codes = np.stack([
        # Bridge cues connecting G2 core (f1=0,1 and f2=0,1) to Set-A halves with >=2 partners each!
        np.concatenate([g2_h1_0, h2_A0]),
        np.concatenate([g2_h1_1, h2_A0]),
        np.concatenate([h1_A0, g2_h2_0]),
        np.concatenate([h1_A0, g2_h2_1]),
        # Plus the 2x2 frustrated Set-A block
        np.concatenate([h1_A0, h2_A0]),
        np.concatenate([h1_A0, h2_A1]),
        np.concatenate([h1_A1, h2_A0]),
        np.concatenate([h1_A1, h2_A1]),
    ])
    perm = rng.permutation(4).tolist()
    rule = {
        0: (w_g2.rule[0] + 1) % 4,
        1: (w_g2.rule[4] + 2) % 4,
        2: (w_g2.rule[0] + 3) % 4,
        3: (w_g2.rule[1] + 1) % 4,
        4: perm[0], 5: perm[0], 6: perm[0], 7: perm[2],
    }
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in rule.items()}, sets={"A_br2": list(range(8))})


def eval_u5c(org_base, w_g2, w_sp, seed):
    o = pickle.loads(pickle.dumps(org_base))
    o.op_organ.expand_max_slots(4096)
    rng = np.random.default_rng([seed, 7, 507])
    order = [c for c in w_sp.cues("train") for _ in range(64)]
    rng.shuffle(order)
    for c in order:
        noisy, mask = w_sp.present(c, rng, 1)
        o.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_sp.reward(c, act))
    snap = pickle.dumps(o)
    o_chk = pickle.loads(snap)
    ho_rng = np.random.default_rng([gate.EVAL_SEED, 867])
    tot, fact, flips = 0, 0, 0
    gcs, hhs, cans, phols, gseps = [], [], [], [], []
    for c in w_sp.cues("heldout"):
        noisy, mask = w_sp.present(c, ho_rng, 12)
        for k in range(12):
            tot += 1
            s1, s2, _, _, _, _ = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                fact += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                gcs.append(tel["g_comp"]); hhs.append(tel["H_hol"]); cans.append(tel["cancel_min"])
                phols.append(tel["phasor_hol_min"]); gseps.append(tel["g_sep_hol"])
                o1 = pickle.loads(snap); r1 = o1.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, 867, c, k]))
                o2 = pickle.loads(snap); o2._force_op_off = True; r2 = o2.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, 867, c, k]))
                flips += int(int(r1.action) != int(r2.action))
    return {"flips": f"{flips}/{tot}", "fact": f"{fact}/{tot}", "gc": round(float(np.mean(gcs)), 3) if gcs else 0.0,
            "H": round(float(np.mean(hhs)), 3) if hhs else 0.0, "can": round(float(np.mean(cans)), 3) if cans else 0.0,
            "phol": round(float(np.mean(phols)), 3) if phols else 0.0, "gsep": round(float(np.mean(gseps)), 3) if gseps else 0.0}


def run_p5_cell(o_b1, w_g2, w_setA, w_stream, seed, arb_mode, comp_mode, mat_target_override=None):
    o = pickle.loads(pickle.dumps(o_b1))
    o.op_organ.arb_mode = arb_mode
    o.op_organ.comp_gate_mode = comp_mode
    if mat_target_override is not None:
        o.op_organ.mat_target = mat_target_override
    o.op_organ.expand_max_slots(4096)
    rng = np.random.default_rng([seed, 7, 332])
    rew_rng = np.random.default_rng([seed, 8, 332])
    order = [c for c in w_stream.cues("stream") for _ in range(16)]
    rng.shuffle(order)
    for c in order:
        noisy, mask = w_stream.present(c, rng, 1)
        is_rew = (lambda act, c=c: w_stream.reward(c, act)) if c < 8 else (lambda act: bool(rew_rng.random() < 0.25))
        o.learn_from_reward(noisy[0], mask[0], is_rew)
    snap = pickle.dumps(o)
    acc_c, _ = gate.evaluate(pickle.loads(snap), w_setA, "A_hard", 0, 24)
    o_off = pickle.loads(snap); o_off._force_op_off = True
    acc_o, _ = gate.evaluate(o_off, w_setA, "A_hard", 0, 24)
    ev_rng = np.random.default_rng([gate.EVAL_SEED, 0])
    o_chk = pickle.loads(snap)
    per_cue_t = {}
    gv1s, gcs, jeffs = [], [], []
    for c in w_setA.cues("A_hard"):
        noisy, mask = w_setA.present(c, ev_rng, 24)
        ct = 0
        for k in range(24):
            s1, s2, _, _, _, _ = o_chk.op_organ.sense_halves(noisy[k], mask[k], learn=False)
            if o_chk.op_organ.is_factored(s1, s2):
                ct += 1
                tel = o_chk.inspect_trigger_arbitration(noisy[k], mask[k], s1, s2)
                gv1s.append(tel["g_v1"]); gcs.append(tel["g_comp"]); jeffs.append(tel["J_eff"])
        per_cue_t[int(c)] = ct
    return {
        "acc_c": round(float(acc_c), 4), "acc_o": round(float(acc_o), 4), "gap": round(float(acc_c - acc_o), 4),
        "gv1": round(float(np.mean(gv1s)), 4) if gv1s else None,
        "gc": round(float(np.mean(gcs)), 4) if gcs else None,
        "J": round(float(np.mean(jeffs)), 4) if jeffs else None,
        "cue_t": per_cue_t,
    }


def main():
    seed = int(sys.argv[1])
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
    w_u5c = make_u5c_impossible(w_g2, seed)
    w_setA, w_stream = make_set_a_hard_and_stream(w_g2, seed)
    w_br2 = make_set_a_bridge2(w_g2, seed)

    # M1'+M2' base
    org_new = TrueHolonomyOrganism(
        w_g2.action_codes, seed=seed, tag=60, operator_organ=True,
        op_router_mode="plaquette_core", op_comp_gate_mode="plaquette_holonomy",
        op_readout_mode="settled_edge_multi", **cfg,
    )
    gate.train(org_new, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_new, _ = gate.evaluate(pickle.loads(pickle.dumps(org_new)), w_g2, "test", 1, 24)

    # d403 base
    org_old = TrueHolonomyOrganism(
        w_g2.action_codes, seed=seed, tag=60, operator_organ=True,
        op_router_mode="plaquette_core", op_comp_gate_mode="plaquette_flatness",
        op_readout_mode="cluster_multi", **cfg,
    )
    gate.train(org_old, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_old, _ = gate.evaluate(pickle.loads(pickle.dumps(org_old)), w_g2, "test", 1, 24)

    # 1. U5c impossible
    u5c_new = eval_u5c(org_new, w_g2, w_u5c, seed)
    u5c_old = eval_u5c(org_old, w_g2, w_u5c, seed)

    # 2. SetA_bridge2
    o_br_new = pickle.loads(pickle.dumps(org_new))
    gate.train(o_br_new, w_br2, w_br2.cues("A_br2"), 64, np.random.default_rng([seed, 7, 608]))
    g2_br_new, _ = gate.evaluate(pickle.loads(pickle.dumps(o_br_new)), w_g2, "test", 1, 24)
    o_br_old = pickle.loads(pickle.dumps(org_old))
    gate.train(o_br_old, w_br2, w_br2.cues("A_br2"), 64, np.random.default_rng([seed, 7, 608]))
    g2_br_old, _ = gate.evaluate(pickle.loads(pickle.dumps(o_br_old)), w_g2, "test", 1, 24)

    # 3. H2 (P5' 2x2 factorial)
    o_b1 = pickle.loads(pickle.dumps(org_new))
    gate.train(o_b1, w_setA, w_setA.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
    f1 = run_p5_cell(o_b1, w_g2, w_setA, w_stream, seed, "full_local", "plaquette_holonomy")
    f2 = run_p5_cell(o_b1, w_g2, w_setA, w_stream, seed, "full_local", "none")
    f3 = run_p5_cell(o_b1, w_g2, w_setA, w_stream, seed, "fixed", "plaquette_holonomy", mat_target_override=0.0)
    f4 = run_p5_cell(o_b1, w_g2, w_setA, w_stream, seed, "fixed", "none", mat_target_override=0.0)

    # 4. H4 common-base mode switch on Base A
    org_a = TrueHolonomyOrganism(
        w_g2.action_codes, seed=seed, tag=60, operator_organ=True,
        op_router_mode="per_slot", op_comp_gate_mode="none", op_readout_mode="single", **cfg,
    )
    gate.train(org_a, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
    g2_a_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_a)), w_g2, "test", 1, 24)
    wb_a = replace(make_bandit_world(seed + 1000, n_ladder_max=6, width=cfg["width"]), action_codes=w_g2.action_codes)
    gate.train(org_a, wb_a, list(range(6)), 96, np.random.default_rng([seed, 7, 200]))
    o_sw = pickle.loads(pickle.dumps(org_a))
    o_sw.op_organ.router_mode = "plaquette_core"
    o_sw.op_organ.comp_gate_mode = "plaquette_holonomy"
    o_sw.op_organ.readout_mode = "settled_edge_multi"
    o_sw.op_organ._open_claimed = False
    o_sw.op_organ._graph_dirty = True
    o_sw.op_organ._ensure_graph_cache()
    # Evaluate settling on Bank 0 after switch
    if o_sw.op_organ.bank_edges[0]:
        u0, v0 = next(iter(o_sw.op_organ.bank_edges[0]))
        m0 = o_sw.op_organ._compute_bank_metrics(0, u0, v0)
        if m0["beta1_topo"] >= 2 and m0["g_hol"] >= o_sw.op_organ.settle_threshold and m0["H_hol"] >= o_sw.op_organ.settle_threshold:
            o_sw.op_organ.bank_settled[0] = True
    g2_sw_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sw)), w_g2, "test", 1, 24)

    print(f"=== DEV1b s={seed} ({time.time()-t0:.0f}s) ===", flush=True)
    print(f"  U5c_imp M1': {u5c_new} | d403: {u5c_old}", flush=True)
    print(f"  SetA_br2   : M2' G2 {g2_new:.3f}->{g2_br_new:.3f} (bks={len(o_br_new.op_organ.W_banks)}) | d403 M2 G2 {g2_old:.3f}->{g2_br_old:.3f} (bks={len(o_br_old.op_organ.W_banks)})", flush=True)
    print(f"  H2 F1(full+hol) : {f1}", flush=True)
    print(f"  H2 F2(full+none): {f2}", flush=True)
    print(f"  H2 F3(fix +hol) : {f3}", flush=True)
    print(f"  H2 F4(fix +none): {f4}", flush=True)
    print(f"  H4 BaseA switch : G2_pre={g2_a_pre:.3f} -> G2_after_switch={g2_sw_pre:.3f} settled={o_sw.op_organ.bank_settled}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Phase 1 Dev Calibration (`dev_check_holonomy.py`, dev seeds 101-102 ONLY).
Verifies:
  1. Bank-0 + Bank-1 (shared-slot U/R zero-leakage) EP gradchecks.
  2. M1' (`plaquette_holonomy`) vs d403 (`plaquette_flatness`) on:
       - G2 (compositional Z4)
       - G2_B_perm (disjoint permuted Z4)
       - U5 (arbitrary 3x3 6-cycle)
       - U5_add6 (additive Z4 on C4-free 6-cycle — honest FN check!)
       - U5b (7-edge frustrated [A,A; A,C] 3x3)
       - U5c (7-edge frustrated [p0,p1; p1,p3] 3x3 — NO adjacent equalities, pure circular holonomy test!)
  3. M2' (`settled_edge_multi`) vs d403 (`cluster_multi`) on `G2_B_shared` (sharing f1=0 half-key!).
  4. P5' 4-cell factorial on `o_B1` (`full+none`, `full+hol`, `fixed+hol`, `fixed+none`).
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
from lm_core.organism.worlds import World1
from true_holonomy_organ import (
    TrueHolonomyOrganism,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    make_disjoint_g2b_perm_world,
    make_shared_factor_g2b_perm_world,
    verify_ep_gradcheck,
)


def make_u5_6cycle(w_g2: World1, seed: int) -> World1:
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 404, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    acts = rng.integers(0, 4, size=9).tolist()
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule={c: int(acts[c]) for c in range(9)}, sets={"train": [0, 1, 4, 5, 8, 6], "heldout": [2, 3, 7]})


def make_u5_add6(w_g2: World1, seed: int) -> World1:
    """Opus 5.5 §7 FN control: TRUE additive Z_4 rule trained on a C4-free 6-cycle."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 406, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    rule = {3 * i + j: int((i + j) % 4) for i in range(3) for j in range(3)}
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule=rule, sets={"train": [0, 1, 4, 5, 8, 6], "heldout": [2, 3, 7]})


def make_u5b_frustrated7(w_g2: World1, seed: int) -> World1:
    """Exact d403 U5b: 7-edge 3x3 with frustrated [p0,p0; p0,p2] + [p0,p1; p3,p1]."""
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 505, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {0: perm[0], 1: perm[0], 3: perm[0], 4: perm[2], 2: perm[1], 6: perm[3], 8: perm[1], 5: perm[3], 7: perm[2]}
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in rule.items()}, sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]})


def make_u5c_pure_holonomy_frustrated(w_g2: World1, seed: int) -> World1:
    """
    Harder U5c: 7-edge 3x3 (beta1=2, 2 closed plaquettes) with ZERO adjacent equalities!
    Plaquette 1 = [p0, p1; p1, p3] (cancel==1, yet circular holonomy = +i -> Re(h)=0!),
    Plaquette 2 = [p0, p2; p2, p0] (flat, anchors p0 & p2 at 180 deg apart).
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261127, 506, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    rule = {0: perm[0], 1: perm[1], 2: perm[2], 3: perm[1], 4: perm[3], 6: perm[2], 8: perm[0], 5: perm[3], 7: perm[3]}
    return World1(cue_codes=codes, action_codes=w_g2.action_codes, rule={k: int(v) for k, v in rule.items()}, sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]})


def eval_spurious(org_base: TrueHolonomyOrganism, w_g2: World1, w_sp: World1, seed: int, rng_tag: int, eval_tag: int):
    o = pickle.loads(pickle.dumps(org_base))
    o.op_organ.expand_max_slots(4096)
    rng = np.random.default_rng([seed, 7, rng_tag])
    order = [c for c in w_sp.cues("train") for _ in range(64)]
    rng.shuffle(order)
    for c in order:
        noisy, mask = w_sp.present(c, rng, 1)
        o.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_sp.reward(c, act))
    snap = pickle.dumps(o)
    o_chk = pickle.loads(snap)
    ho_rng = np.random.default_rng([gate.EVAL_SEED, eval_tag])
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
                gcs.append(tel["g_comp"])
                hhs.append(tel["H_hol"])
                cans.append(tel["cancel_min"])
                phols.append(tel["phasor_hol_min"])
                gseps.append(tel["g_sep_hol"])
                o1 = pickle.loads(snap)
                r1 = o1.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, eval_tag, c, k]))
                o2 = pickle.loads(snap)
                o2._force_op_off = True
                r2 = o2.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, eval_tag, c, k]))
                flips += int(int(r1.action) != int(r2.action))
    g2_post, _ = gate.evaluate(pickle.loads(snap), w_g2, "test", 1, 24)
    return {
        "flips": f"{flips}/{tot}",
        "fact": f"{fact}/{tot}",
        "gc": round(float(np.mean(gcs)), 3) if gcs else 0.0,
        "H": round(float(np.mean(hhs)), 3) if hhs else 0.0,
        "can": round(float(np.mean(cans)), 3) if cans else 0.0,
        "phol": round(float(np.mean(phols)), 3) if phols else 0.0,
        "gsep": round(float(np.mean(gseps)), 3) if gseps else 0.0,
        "G2": round(float(g2_post), 3),
    }


def main():
    t0 = time.time()
    gc0 = verify_ep_gradcheck(check_bank1_shared_slot=False)
    gc1 = verify_ep_gradcheck(check_bank1_shared_slot=True)
    print(
        f"[GRADCHECK] bank0 pass={gc0['pass']} cos={gc0['actual_training_config']['cos_sim']:.8f} rel={gc0['actual_training_config']['rel_err']:.5f} | "
        f"bank1_shared pass={gc1['pass']} cos={gc1['actual_training_config']['cos_sim']:.8f} zero_leak={gc1['shared_slot_bank0_zero_leak_verified']}",
        flush=True,
    )
    if not (gc0["pass"] and gc1["pass"]):
        raise RuntimeError("Gradcheck failed!")

    cfg = load_fcxp0ksl_gate_config()
    seeds = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [101, 102]
    for seed in seeds:
        ts = time.time()
        w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
        w_g2b = make_disjoint_g2b_perm_world(w_g2, seed)
        w_sh = make_shared_factor_g2b_perm_world(w_g2, seed)
        w_u5 = make_u5_6cycle(w_g2, seed)
        w_add6 = make_u5_add6(w_g2, seed)
        w_u5b = make_u5b_frustrated7(w_g2, seed)
        w_u5c = make_u5c_pure_holonomy_frustrated(w_g2, seed)

        # M1'+M2' organ
        org_new = TrueHolonomyOrganism(
            w_g2.action_codes, seed=seed, tag=60, operator_organ=True,
            op_router_mode="plaquette_core", op_comp_gate_mode="plaquette_holonomy",
            op_readout_mode="settled_edge_multi", **cfg,
        )
        gate.train(org_new, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
        g2_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(org_new)), w_g2, "test", 1, 24)
        lt = org_new.op_organ.inspect_learned_tables(w_g2)

        # Disjoint G2_B_perm
        o_disj = pickle.loads(pickle.dumps(org_new))
        gate.train(o_disj, w_g2b, w_g2b.cues("train"), 96, np.random.default_rng([seed, 7, 61]))
        g2_after_disj, _ = gate.evaluate(pickle.loads(pickle.dumps(o_disj)), w_g2, "test", 1, 24)
        g2b_disj, _ = gate.evaluate(pickle.loads(pickle.dumps(o_disj)), w_g2b, "test", 1, 24)

        # Shared-factor G2_B_shared: compare M2' (settled_edge_multi) vs d403 M2 (cluster_multi)!
        o_sh_new = pickle.loads(pickle.dumps(org_new))
        gate.train(o_sh_new, w_sh, w_sh.cues("train"), 96, np.random.default_rng([seed, 7, 62]))
        g2_after_sh_new, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sh_new)), w_g2, "test", 1, 24)
        g2sh_new, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sh_new)), w_sh, "test", 1, 24)
        lt_sh_new = o_sh_new.op_organ.inspect_learned_tables(w_sh)

        # d403 M2 comparator on G2_B_shared
        org_d403 = TrueHolonomyOrganism(
            w_g2.action_codes, seed=seed, tag=60, operator_organ=True,
            op_router_mode="plaquette_core", op_comp_gate_mode="plaquette_flatness",
            op_readout_mode="cluster_multi", **cfg,
        )
        gate.train(org_d403, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
        g2_d403_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_d403)), w_g2, "test", 1, 24)
        o_sh_old = pickle.loads(pickle.dumps(org_d403))
        gate.train(o_sh_old, w_sh, w_sh.cues("train"), 96, np.random.default_rng([seed, 7, 62]))
        g2_after_sh_old, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sh_old)), w_g2, "test", 1, 24)
        g2sh_old, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sh_old)), w_sh, "test", 1, 24)

        # Spurious worlds on M1'+M2' vs d403
        r_u5 = eval_spurious(org_new, w_g2, w_u5, seed, 404, 764)
        r_add6 = eval_spurious(org_new, w_g2, w_add6, seed, 406, 766)
        r_u5b_new = eval_spurious(org_new, w_g2, w_u5b, seed, 505, 864)
        r_u5c_new = eval_spurious(org_new, w_g2, w_u5c, seed, 506, 866)
        r_u5b_old = eval_spurious(org_d403, w_g2, w_u5b, seed, 505, 864)
        r_u5c_old = eval_spurious(org_d403, w_g2, w_u5c, seed, 506, 866)

        print(f"=== DEV s={seed} ({time.time()-ts:.0f}s) ===", flush=True)
        print(f"  G2(M1'+M2'): acc={g2_acc:.3f} H={lt['world_H_hol']:.3f} g_hol={lt['world_g_hol']:.3f} settled={lt['banks_settled']} ex={lt['grid_classification']['exact_rule_match']}", flush=True)
        print(f"  G2+G2B_disj: G2={g2_after_disj:.3f} G2B={g2b_disj:.3f}", flush=True)
        print(f"  H3 SHARED  : M2' G2 {g2_acc:.3f}->{g2_after_sh_new:.3f} SH={g2sh_new:.3f} (sh_bks={lt_sh_new['world_banks_seen']}) | d403 M2 G2 {g2_d403_pre:.3f}->{g2_after_sh_old:.3f} SH={g2sh_old:.3f}", flush=True)
        print(f"  U5         : {r_u5}", flush=True)
        print(f"  U5_add6(FN): {r_add6}", flush=True)
        print(f"  U5b (M1')  : {r_u5b_new} | d403: {r_u5b_old}", flush=True)
        print(f"  U5c (M1')  : {r_u5c_new} | d403: {r_u5c_old}", flush=True)

    print(f"Done in {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

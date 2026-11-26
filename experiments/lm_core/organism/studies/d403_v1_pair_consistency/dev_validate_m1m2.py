#!/usr/bin/env python3
"""
Phase 1 Dev Validation of M1 (Plaquette-Core + Plaquette-Flatness + Plasticity Gate)
and M2 (Local Connected-Component Multi-Readout Banks) on dev seeds 101-105 ONLY.
"""
from __future__ import annotations

import os
import pickle
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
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
D401_DIR = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d401_v1_s9_uncapped"
EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
sys.path.insert(0, D401_DIR)
sys.path.insert(0, EXP_ROOT)

from lm_core.organism import gate
from lm_core.organism.worlds import World1, make_bandit_world
from pair_consistency_organ import (
    PairConsistencyOrganism,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    make_disjoint_g2b_perm_world,
    organism_digest,
    verify_ep_gradcheck,
)
from run_s9_uncapped import (
    ARM_CONFIGS,
    UNCAPPED_MAX_SLOTS,
    make_set_a_hard_and_stream_worlds,
    make_spurious_maturity_world,
)

DEV_SEEDS = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [101, 102, 103, 104, 105]


def make_frustrated_3x3_world(w_g2: World1, seed: int) -> World1:
    """
    U5b adversarial falsifier: 3x3 non-compositional table with 7 trained edges
    forming a CLOSED 2x2 frustrated plaquette {(0,0),(0,1),(1,0),(1,1)} with rule [a,a,a,b]
    plus 3 extra edges {(0,2),(2,0),(2,2)} so every slot has degree >= 2 AND n_plaquettes >= 1!
    Held-out recombinations: {(1,2), (2,1)} (2 unseen pairs, novel to v1 -> g_v1 ~ 0.95!).
    Tests whether `plaquette_flatness` (`g_comp`) rejects a frustrated non-compositional table
    EVEN WHEN closed 2x2 plaquettes exist!
    """
    half = w_g2.width // 2
    rng = np.random.default_rng([20261126, 505, int(seed)])
    us = rng.uniform(-np.pi, np.pi, size=(3, half))
    vs = rng.uniform(-np.pi, np.pi, size=(3, half))
    codes = np.stack([np.concatenate([us[i], vs[j]]) for i in range(3) for j in range(3)])
    perm = rng.permutation(4).tolist()
    # Closed 2x2 square (0,0),(0,1),(1,0),(1,1) = [perm[0], perm[0], perm[0], perm[2]] (non-rank-1 U(1)!)
    rule = {
        0: int(perm[0]),  # (0,0)
        1: int(perm[0]),  # (0,1)
        3: int(perm[0]),  # (1,0)
        4: int(perm[2]),  # (1,1) -> frustrated corner!
        2: int(perm[1]),  # (0,2)
        6: int(perm[3]),  # (2,0)
        8: int(perm[1]),  # (2,2)
        5: int(perm[3]),  # (1,2) held-out
        7: int(perm[2]),  # (2,1) held-out
    }
    return World1(
        cue_codes=codes,
        action_codes=w_g2.action_codes,
        rule=rule,
        sets={"train": [0, 1, 3, 4, 2, 6, 8], "heldout": [5, 7]},
    )


def eval_heldout_flips(org: PairConsistencyOrganism, w: World1, seed: int, tag: int, ev_reps: int = 12):
    ho_rng = np.random.default_rng([gate.EVAL_SEED, tag])
    snap = pickle.dumps(org)
    tot, fact, flips = 0, 0, 0
    g_comps, j_effs = [], []
    for c in w.cues("heldout"):
        noisy, mask = w.present(c, ho_rng, ev_reps)
        for k in range(ev_reps):
            tot += 1
            o1 = pickle.loads(snap)
            r1 = o1.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, tag, c, k]))
            ctx = o1._last_op_ctx
            if ctx is not None and ctx["factored"]:
                fact += 1
                g_comps.append(ctx["g_comp"])
                j_effs.append(ctx["J_eff"])
                o2 = pickle.loads(snap)
                o2._force_op_off = True
                r2 = o2.respond(noisy[k], mask[k], learn=False, rng=np.random.default_rng([seed, tag, c, k]))
                flips += int(int(r1.action) != int(r2.action))
    return {
        "tot": tot,
        "fact": fact,
        "flips": flips,
        "flip_rate": round(flips / max(tot, 1), 4),
        "mean_g_comp": round(float(np.mean(g_comps)), 4) if g_comps else 0.0,
        "mean_J_eff": round(float(np.mean(j_effs)), 4) if j_effs else 0.0,
    }


def main():
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    base_kw = dict(ARM_CONFIGS["strict_router__full_local"])
    m1m2_kw = {
        **base_kw,
        "op_router_mode": "plaquette_core",
        "op_comp_gate_mode": "plaquette_flatness",
        "op_plasticity_gate_mode": "none",
        "op_readout_mode": "cluster_multi",
    }

    # 1. Gradchecks (Bank 0 + Bank 1 zero cross-bank leakage!)
    gc0 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1=False)
    gc1 = verify_ep_gradcheck(boltz_gamma=0.50, neg_scale=0.0, check_bank1=True)
    print(f"[GRADCHECK] bank0 pass={gc0['pass']} cos={gc0['actual_training_config']['cos_sim']:.8f} | bank1 pass={gc1['pass']} cos={gc1['actual_training_config']['cos_sim']:.8f} zero_leak={gc1['bank0_zero_cross_leakage_verified']}", flush=True)

    # 2. Test M1+M2 across dev seeds 101-105
    print("=" * 95)
    print("DEV VALIDATION (M1+M2) ON SEEDS 101-105")
    print("=" * 95)
    for seed in DEV_SEEDS:
        ts = time.time()
        w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
        w_g2b = make_disjoint_g2b_perm_world(w_g2, seed)
        w_setA_hard, w_stream, _ = make_set_a_hard_and_stream_worlds(w_g2, seed)
        w_u5 = make_spurious_maturity_world(w_g2, seed)
        w_u5b = make_frustrated_3x3_world(w_g2, seed)

        org = PairConsistencyOrganism(
            w_g2.action_codes, seed=seed, tag=60, operator_organ=True, **m1m2_kw, **cfg
        )
        gate.train(org, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
        g2_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org)), w_g2, "test", 1, 24)
        lt_g2 = org.op_organ.inspect_learned_tables(w_g2)

        # Fork 1: G2_B_perm coexistence (P2)
        o_b = pickle.loads(pickle.dumps(org))
        gate.train(o_b, w_g2b, w_g2b.cues("train"), 96, np.random.default_rng([seed, 7, 61]))
        g2_after_b, _ = gate.evaluate(pickle.loads(pickle.dumps(o_b)), w_g2, "test", 1, 24)
        g2b_acc, _ = gate.evaluate(pickle.loads(pickle.dumps(o_b)), w_g2b, "test", 1, 24)
        lt_b = o_b.op_organ.inspect_learned_tables(w_g2b)

        # Fork 2: Set-A-Hard + live_v1_adv (P2, P5)
        o_sa = pickle.loads(pickle.dumps(org))
        gate.train(o_sa, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
        g2_after_sa, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sa)), w_g2, "test", 1, 24)
        sa_pre_coup, _ = gate.evaluate(pickle.loads(pickle.dumps(o_sa)), w_setA_hard, "A_hard", 0, 24)
        o_sa_off = pickle.loads(pickle.dumps(o_sa))
        o_sa_off._force_op_off = True
        sa_pre_off, _ = gate.evaluate(o_sa_off, w_setA_hard, "A_hard", 0, 24)
        # Check Set-A-Hard A_block F_comp & g_comp
        f_sa, gc_sa, _ = o_sa.op_organ.compute_plaquette_flatness(4, 4) if o_sa.op_organ.n_slots1 > 4 else (0.0, 0.0, 0)
        # Run live_v1_adv on o_sa
        o_live = pickle.loads(pickle.dumps(o_sa))
        o_live.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        lrng = np.random.default_rng([seed, 7, 332])
        rrng = np.random.default_rng([seed, 8, 332])
        order_l = [c for c in w_stream.cues("stream") for _ in range(16)]
        lrng.shuffle(order_l)
        for c in order_l:
            noisy, mask = w_stream.present(c, lrng, 1)
            if c < 8:
                is_rew = lambda act, c=c: w_stream.reward(c, act)
            else:
                is_rew = lambda act: bool(rrng.random() < 0.25)
            o_live.learn_from_reward(noisy[0], mask[0], is_rew)
        sa_live_coup, _ = gate.evaluate(pickle.loads(pickle.dumps(o_live)), w_setA_hard, "A_hard", 0, 24)
        o_live_off = pickle.loads(pickle.dumps(o_live))
        o_live_off._force_op_off = True
        sa_live_off, _ = gate.evaluate(o_live_off, w_setA_hard, "A_hard", 0, 24)
        g2_live, _ = gate.evaluate(pickle.loads(pickle.dumps(o_live)), w_g2, "test", 1, 24)

        # Fork 3: U4 64-rep adversarial stream (P3)
        o_u4 = pickle.loads(pickle.dumps(org))
        o_u4.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        wb_r = replace(make_bandit_world(seed + 10000, n_ladder_max=256, width=w_g2.width), action_codes=w_g2.action_codes)
        u4_rng = np.random.default_rng([seed, 7, 256, 64])
        u4_rrng = np.random.default_rng([seed, 8, 256, 64])
        ord_u4 = [c for c in range(256) for _ in range(64)]
        u4_rng.shuffle(ord_u4)
        u4_trigs = 0
        for c in ord_u4:
            noisy, mask = wb_r.present(c, u4_rng, 1)
            s1, s2, _, _, _, _ = o_u4.op_organ.sense_halves(noisy[0], mask[0], learn=True)
            if o_u4.op_organ.is_factored(s1, s2):
                u4_trigs += 1
                x2, ost, _, _ = o_u4.op_organ.relax(s1, s2)
                kv1 = o_u4._v1_holistic_key_match(noisy[0], mask[0])
                o_u4.op_organ.ep_update(s1, s2, (x2, ost), int(u4_rrng.integers(0, 4)), int(u4_rrng.random() < 0.25), k_v1=kv1)
        g2_after_u4, _ = gate.evaluate(pickle.loads(pickle.dumps(o_u4)), w_g2, "test", 1, 24)

        # Fork 4: U5 (6-cycle 64-rep) AND U5b (7-edge frustrated-plaquette 64-rep) (P4)
        o_u5 = pickle.loads(pickle.dumps(org))
        o_u5.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        u5_rng = np.random.default_rng([seed, 7, 404])
        ord_u5 = [c for c in w_u5.cues("train") for _ in range(64)]
        u5_rng.shuffle(ord_u5)
        for c in ord_u5:
            noisy, mask = w_u5.present(c, u5_rng, 1)
            o_u5.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_u5.reward(c, act))
        u5_res = eval_heldout_flips(o_u5, w_u5, seed, tag=764)
        g2_after_u5, _ = gate.evaluate(pickle.loads(pickle.dumps(o_u5)), w_g2, "test", 1, 24)

        o_u5b = pickle.loads(pickle.dumps(org))
        o_u5b.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        u5b_rng = np.random.default_rng([seed, 7, 505])
        ord_u5b = [c for c in w_u5b.cues("train") for _ in range(64)]
        u5b_rng.shuffle(ord_u5b)
        for c in ord_u5b:
            noisy, mask = w_u5b.present(c, u5b_rng, 1)
            o_u5b.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_u5b.reward(c, act))
        u5b_res = eval_heldout_flips(o_u5b, w_u5b, seed, tag=864)
        g2_after_u5b, _ = gate.evaluate(pickle.loads(pickle.dumps(o_u5b)), w_g2, "test", 1, 24)

        print(
            f"s={seed} ({time.time()-ts:.0f}s) | "
            f"G2={g2_pre:.3f}(F={lt_g2['world_F_comp']:.2f},gc={lt_g2['world_g_comp']:.2f},bk={lt_g2['world_banks_seen']}) | "
            f"G2+B:G2={g2_after_b:.3f},B={g2b_acc:.3f}(bk={lt_b['world_banks_seen']}) | "
            f"SA:G2={g2_after_sa:.3f},SA={sa_pre_coup:.3f}/{sa_pre_off:.3f} | "
            f"live:SA={sa_live_coup:.3f}/{sa_live_off:.3f},G2={g2_live:.3f} | "
            f"U4:tr={u4_trigs},G2={g2_after_u4:.3f} | "
            f"U5:fl={u5_res['flips']}/{u5_res['tot']}(fact={u5_res['fact']},G2={g2_after_u5:.3f}) | "
            f"U5b:fl={u5b_res['flips']}/{u5b_res['tot']}(fact={u5b_res['fact']},gc={u5b_res['mean_g_comp']:.3f},J={u5b_res['mean_J_eff']:.3f},G2={g2_after_u5b:.3f})",
            flush=True,
        )
    print(f"Total elapsed: {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

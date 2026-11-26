#!/usr/bin/env python3
"""
Phase 1 Dev Diagnostic (`dev_diagnose.py`, dev seeds 101-105 ONLY).
1. Exact W/c-freeze causal ablation on Set-A-Hard (common-base forking).
2. Inspect exact local graph/phase/prediction-consistency statistics across:
   - G2 (compositional Z4)
   - G2_perm (permuted Z4)
   - Set-A-Hard (asymmetric 2x2 [a,a,a,b])
   - U5 (3x3 arbitrary 6-cycle)
   - U4 (256-cue x 64-rep random stream false triggers)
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

D401_DIR = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d401_v1_s9_uncapped"
EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
sys.path.insert(0, D401_DIR)
sys.path.insert(0, EXP_ROOT)

from lm_core.organism import gate
from lm_core.organism.worlds import make_bandit_world
from uncapped_organ import (
    ArbitratedOperatorOrganism,
    analyze_readout_phases,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)
from run_s9_uncapped import (
    ARM_CONFIGS,
    UNCAPPED_MAX_SLOTS,
    make_set_a_hard_and_stream_worlds,
    make_spurious_maturity_world,
)

DEV_SEEDS = [101, 102, 103, 104, 105]


def count_closed_4cycles(cooccur: np.ndarray, n1: int, n2: int, mpc: int) -> tuple[int, dict]:
    adj = (cooccur[:n1, :n2] >= mpc)
    sq_per_pair = {}
    total_sq = 0
    for i in range(n1):
        for j in range(n2):
            # Number of 2x2 squares completed by (i, j) where the OTHER 3 corners exist
            # i.e. exist i'!=i, j'!=j with adj[i,j'] & adj[i',j] & adj[i',j']
            cnt = 0
            js = np.where(adj[i])[0]
            is_ = np.where(adj[:, j])[0]
            for ip in is_:
                if ip == i:
                    continue
                for jp in js:
                    if jp == j:
                        continue
                    if adj[ip, jp]:
                        cnt += 1
            if cnt > 0:
                sq_per_pair[(i, j)] = cnt
                if adj[i, j]:
                    total_sq += cnt
    return total_sq // 4, sq_per_pair


def inspect_world_on_organ(org: ArbitratedOperatorOrganism, world, cues, label: str):
    op = org.op_organ
    full_m = np.ones(world.width, dtype=bool)
    half = world.width // 2
    hits = 0
    margins = []
    cosines = []
    fact_cnt = 0
    for c in cues:
        z1 = np.exp(1j * world.cue_codes[c, :half])
        z2 = np.exp(1j * world.cue_codes[c, half:])
        s1, sc1, _ = op._match_half(z1, full_m[:half], op.keys1, op.n_slots1)
        s2, sc2, _ = op._match_half(z2, full_m[half:], op.keys2, op.n_slots2)
        if sc1 >= op.half_bar and sc2 >= op.half_bar and op.is_factored(s1, s2):
            fact_cnt += 1
            _, o, _, _ = op.relax(s1, s2)
            coeffs = np.real(op.mode_targets.conj() @ o)
            pred = int(np.argmax(coeffs))
            true_a = int(world.rule[c])
            hits += int(pred == true_a)
            s_c = np.sort(coeffs)
            margins.append(float(s_c[-1] - s_c[-2]))
            o_unit = o[0] / max(abs(o[0]), 1e-12)
            cosines.append(float(np.real(np.conj(o_unit) * op.mode_targets[true_a, 0])))
    rp = analyze_readout_phases(op.mode_targets)
    return {
        "label": label,
        "fact": f"{fact_cnt}/{len(cues)}",
        "acc": round(hits / max(fact_cnt, 1), 3),
        "mean_margin": round(float(np.mean(margins)), 3) if margins else 0.0,
        "mean_cos_true": round(float(np.mean(cosines)), 3) if cosines else 0.0,
        "min_cos_true": round(float(min(cosines)), 3) if cosines else 0.0,
        "min_gap_deg": rp["min_gap_deg"],
    }


def main():
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    op_kw = dict(ARM_CONFIGS["strict_router__full_local"])

    print("=" * 80)
    print("1. W/c-FREEZE CAUSAL ABLATION ON SET-A-HARD (dev seeds 101-105)")
    print("=" * 80)
    g2_pre_list, g2_unfr_list, g2_fr_list = [], [], []
    sa_unfr_list, sa_fr_list = [], []

    for seed in DEV_SEEDS:
        w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
        org_base = ArbitratedOperatorOrganism(
            w_g2.action_codes, seed=seed, tag=60, operator_organ=True, **op_kw, **cfg
        )
        gate.train(org_base, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
        g2_pre, _ = gate.evaluate(pickle.loads(pickle.dumps(org_base)), w_g2, "test", 1, 24)
        g2_info = inspect_world_on_organ(org_base, w_g2, w_g2.cues("train"), "G2_tr")
        n_sq_g2, sq_map_g2 = count_closed_4cycles(org_base.op_organ.cooccur, org_base.op_organ.n_slots1, org_base.op_organ.n_slots2, 8)
        g2_te_sq = [sq_map_g2.get((c // 4, c % 4), 0) for c in w_g2.cues("test")]

        w_setA_hard, _, _ = make_set_a_hard_and_stream_worlds(w_g2, seed)

        # Fork A: unfrozen (W, c_a)
        o_unfr = pickle.loads(pickle.dumps(org_base))
        gate.train(o_unfr, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
        g2_unfr, _ = gate.evaluate(pickle.loads(pickle.dumps(o_unfr)), w_g2, "test", 1, 24)
        sa_unfr, _ = gate.evaluate(pickle.loads(pickle.dumps(o_unfr)), w_setA_hard, "A_hard", 0, 24)

        # Fork B: freeze (W, c_a) by setting lr_W=0, wd_W=0, lr_c=0
        o_fr = pickle.loads(pickle.dumps(org_base))
        o_fr.op_organ.lr_W = 0.0
        o_fr.op_organ.wd_W = 0.0
        o_fr.op_organ.lr_c = 0.0
        gate.train(o_fr, w_setA_hard, w_setA_hard.cues("A_hard"), 96, np.random.default_rng([seed, 7, 301]))
        g2_fr, _ = gate.evaluate(pickle.loads(pickle.dumps(o_fr)), w_g2, "test", 1, 24)
        sa_fr, _ = gate.evaluate(pickle.loads(pickle.dumps(o_fr)), w_setA_hard, "A_hard", 0, 24)
        sa_info = inspect_world_on_organ(o_unfr, w_setA_hard, w_setA_hard.cues("A_block"), "SetA_blk")

        g2_pre_list.append(g2_pre)
        g2_unfr_list.append(g2_unfr)
        g2_fr_list.append(g2_fr)
        sa_unfr_list.append(sa_unfr)
        sa_fr_list.append(sa_fr)

        # Fork C: U5 spurious 3x3 directly on a FRESH organ (or post-G2 organ) to inspect its exact stats!
        w_spur = make_spurious_maturity_world(w_g2, seed)
        o_u5 = pickle.loads(pickle.dumps(org_base))
        o_u5.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        spur_rng = np.random.default_rng([seed, 7, 404])
        order = [c for c in w_spur.cues("train") for _ in range(64)]
        spur_rng.shuffle(order)
        for c in order:
            noisy, mask = w_spur.present(c, spur_rng, 1)
            o_u5.learn_from_reward(noisy[0], mask[0], lambda act, c=c: w_spur.reward(c, act))
        u5_info = inspect_world_on_organ(o_u5, w_spur, w_spur.cues("train"), "U5_tr")
        g2_after_u5, _ = gate.evaluate(pickle.loads(pickle.dumps(o_u5)), w_g2, "test", 1, 24)
        u5_rule_tr = [w_spur.rule[c] for c in w_spur.cues("train")]

        print(
            f"seed={seed}: G2 pre={g2_pre:.3f} | unfr={g2_unfr:.3f} (SetA={sa_unfr:.3f}) | "
            f"Wc_FRZ={g2_fr:.3f} (SetA={sa_fr:.3f}) | G2_sq={n_sq_g2} | "
            f"G2_tr_fit={g2_info['acc']}(cos={g2_info['mean_cos_true']},min={g2_info['min_cos_true']},gap={g2_info['min_gap_deg']}) | "
            f"SetA_fit={sa_info['acc']}(cos={sa_info['mean_cos_true']}) | "
            f"U5_tr_fit={u5_info['acc']}(cos={u5_info['mean_cos_true']},min={u5_info['min_cos_true']},gap={u5_info['min_gap_deg']},acts={u5_rule_tr},G2={g2_after_u5:.3f})",
            flush=True,
        )

    print(
        f"SUMMARY (n=5): G2 pre={np.mean(g2_pre_list):.4f} -> unfr={np.mean(g2_unfr_list):.4f} "
        f"vs Wc_FRZ={np.mean(g2_fr_list):.4f} | SetA unfr={np.mean(sa_unfr_list):.4f} vs Wc_FRZ={np.mean(sa_fr_list):.4f}"
    )

    # Also inspect U4 64-rep random stream false triggers on seed 101-102 to see EXACTLY how they arise!
    print("=" * 80)
    print("2. U4 64-REP RANDOM STREAM FALSE-TRIGGER ANATOMY (dev seeds 101-103)")
    print("=" * 80)
    for seed in [101, 102, 103]:
        w_g2 = make_canonical_factor_rule_world(seed, "G2", width=cfg["width"])
        org = ArbitratedOperatorOrganism(
            w_g2.action_codes, seed=seed, tag=60, operator_organ=True, **op_kw, **cfg
        )
        gate.train(org, w_g2, w_g2.cues("train"), 96, np.random.default_rng([seed, 7, 60]))
        org.op_organ.expand_max_slots(UNCAPPED_MAX_SLOTS)
        wb_rand = replace(
            make_bandit_world(seed + 10000, n_ladder_max=256, width=w_g2.width),
            action_codes=w_g2.action_codes,
        )
        rng = np.random.default_rng([seed, 7, 256, 64])
        order = [c for c in range(256) for _ in range(64)]
        rng.shuffle(order)
        trigs = 0
        trig_pairs = set()
        cue_slot_map = {}
        for c in order:
            noisy, mask = wb_rand.present(c, rng, 1)
            s1, s2, sc1, sc2, ov1, ov2 = org.op_organ.sense_halves(noisy[0], mask[0], learn=True)
            cue_slot_map.setdefault(c, set()).add((s1, s2))
            if org.op_organ.is_factored(s1, s2):
                trigs += 1
                trig_pairs.add((s1, s2))
        op = org.op_organ
        n_sq_all, _ = count_closed_4cycles(op.cooccur, op.n_slots1, op.n_slots2, 8)
        # Analyze how many triggers came from noise-split vs cross-cue
        pair_details = []
        for s1, s2 in sorted(trig_pairs):
            if s1 >= 4 and s2 >= 4:
                d1 = int(np.sum(op.cooccur[s1, :op.n_slots2] >= 8))
                d2 = int(np.sum(op.cooccur[:op.n_slots1, s2] >= 8))
                c_pair = int(op.cooccur[s1, s2])
                # Check if keys of partners of s1 are similar to each other!
                p2s = np.where(op.cooccur[s1, :op.n_slots2] >= 8)[0]
                p1s = np.where(op.cooccur[:op.n_slots1, s2] >= 8)[0]
                # Check if same cue maps to multiple (s1, s2)
                cues_hitting_s1 = [c for c, ps in cue_slot_map.items() if any(p[0] == s1 for p in ps)]
                cues_hitting_s2 = [c for c, ps in cue_slot_map.items() if any(p[1] == s2 for p in ps)]
                pair_details.append((s1, s2, d1, d2, c_pair, len(cues_hitting_s1), len(cues_hitting_s2), len(set(cues_hitting_s1) & set(cues_hitting_s2))))
        print(
            f"seed={seed}: trigs={trigs}, unique_trig_pairs={len(trig_pairs)}, total_4cycles={n_sq_all}, "
            f"slots=({op.n_slots1},{op.n_slots2}), sample_new_pairs(s1,s2,d1,d2,cooc,nc1,nc2,shared_c)={pair_details[:8]}",
            flush=True,
        )
    print(f"Done in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()

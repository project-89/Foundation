#!/usr/bin/env python3
"""
Fast pre-check on DEV seeds 101-105 ONLY:
  1. Exact FD EP gradcheck on (W, U, R, c_a) at ideal & actual training config.
  2. N4 active op-branch bit-identity check (`op_force_zero_current=True`).
  3. Fast standalone op-module sweep on dev seeds 101-105 to pick candidate (lr_c, sep_c)
     values for full real-v1 dev tuning (dev_tune.json).
"""
from __future__ import annotations

import os
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

sys.path.insert(0, OUT_ROOT)
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

import numpy as np
from lm_core.organism import gate
from lm_core.organism.organism import Organism
from operator_organ import (
    OperatorBondOrgan,
    OperatorOrganism,
    analyze_readout_phases,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    organism_digest,
    verify_ep_gradcheck,
)


def main():
    # 1. Exact FD EP gradcheck (sep_c = 0.0 and sep_c = 0.08)
    for sc in (0.0, 0.08):
        g = verify_ep_gradcheck(sep_c=sc)
        id_ = g["ideal_asymptotic"]
        ac_ = g["actual_training_config"]
        print(
            f"[GRADCHECK sep_c={sc}] pass={g['pass']} | "
            f"ideal all_cos={id_['cos_sim']:.10f} rel={id_['rel_err']:.2e} "
            f"c_cos={id_['c_only']['cos_sim']:.10f} c_rel={id_['c_only']['rel_err']:.2e} | "
            f"actual all_cos={ac_['cos_sim']:.10f} rel={ac_['rel_err']:.2e} "
            f"c_cos={ac_['c_only']['cos_sim']:.10f} c_rel={ac_['c_only']['rel_err']:.2e}",
            flush=True,
        )

    # 2. N4 active op-branch bit-identity on real v1 G2 (seed 101, per_cue=24 quick smoke)
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org_ref = Organism(w.action_codes, seed=101, tag=60, **cfg)
    org_op0 = OperatorOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, op_force_zero_current=True, **cfg
    )
    tr_ref = gate.train(org_ref, w, w.cues("train"), 24, np.random.default_rng([101, 7, 60]))
    tr_op0 = gate.train(org_op0, w, w.cues("train"), 24, np.random.default_rng([101, 7, 60]))
    ev_ref, per_ref = gate.evaluate(org_ref, w, "test", 1, 12)
    ev_op0, per_op0 = gate.evaluate(org_op0, w, "test", 1, 12)
    d_ref, d_op0 = organism_digest(org_ref), organism_digest(org_op0)
    diffs = {k: (d_ref[k], d_op0[k]) for k in d_ref if d_ref[k] != d_op0[k]}
    print(
        f"[N4 ACTIVE-BRANCH BIT-ID per_cue=24] branch_calls={org_op0._op_clamped_branch_calls} "
        f"factored_reads={org_op0.op_organ.stats['factored_reads']} "
        f"tr_eq={tr_ref == tr_op0} ev_eq={ev_ref == ev_op0} per_eq={per_ref == per_op0} "
        f"digest_diffs={diffs} ({time.time() - t0:.1f}s)",
        flush=True,
    )

    # 3. Fast standalone op-module sweep on dev seeds 101-105 ONLY (exploring noisy softmax-like actions)
    print("\n[FAST STANDALONE DEV SWEEP 101-105]", flush=True)
    dev_seeds = [101, 102, 103, 104, 105]
    for lr_c in (0.15, 0.25, 0.35):
        for sep_c in (0.0, 0.03, 0.08):
            res_rule = {}
            for rk in ("G2", "G2_perm", "xor"):
                accs = []
                ord_hits = 0
                for s in dev_seeds:
                    wd = make_canonical_factor_rule_world(s, rk, width=64)
                    op = OperatorBondOrgan(
                        wd.action_codes, 64, np.random.default_rng([s, 7777, 60]),
                        learn_readout_phases=True, lr_c=lr_c, sep_c=sep_c,
                    )
                    trng = np.random.default_rng([s, 7, 60])
                    arng = np.random.default_rng([s, 13, 60])
                    order = [c for c in wd.cues("train") for _ in range(96)]
                    trng.shuffle(order)
                    for step_i, c in enumerate(order):
                        noisy, mask = wd.present(c, trng, 1)
                        s1, s2, _, _ = op.sense_halves(noisy[0], mask[0], learn=True)
                        if op.is_factored(s1, s2):
                            x2, o, _, _ = op.relax(s1, s2)
                            coeffs = np.real(op.mode_targets.conj() @ o)
                            # Mimic v1 noisy exploration (v1 learns train cues over first ~150 steps)
                            if arng.random() < max(0.15, 0.75 * np.exp(-step_i / 200.0)):
                                act = int(arng.integers(4))
                            else:
                                act = int(np.argmax(coeffs))
                            rew = int(wd.reward(c, act))
                            op.ep_update(s1, s2, (x2, o), act, rew)
                    # Evaluate clean test cues
                    fm = np.ones(64, dtype=bool)
                    hits = 0
                    for c in wd.cues("test"):
                        s1, s2, _, _ = op.sense_halves(wd.cue_codes[c], fm, learn=False)
                        _, o, _, _ = op.relax(s1, s2)
                        pred = int(np.argmax(np.real(op.mode_targets.conj() @ o)))
                        hits += int(pred == wd.rule[c])
                    accs.append(hits / len(wd.cues("test")))
                    rp = analyze_readout_phases(op.mode_targets)
                    if rk == "G2" and rp["matches_g2_cyclic_order"]:
                        ord_hits += 1
                    elif rk == "G2_perm" and rp["matches_g2_perm_cyclic_order"]:
                        ord_hits += 1
                res_rule[rk] = (float(np.mean(accs)), [round(a, 2) for a in accs], ord_hits)
            print(
                f"  lr_c={lr_c:.2f} sep_c={sep_c:.2f} | "
                f"G2={res_rule['G2'][0]:.3f} (ord {res_rule['G2'][2]}/5) {res_rule['G2'][1]} | "
                f"G2p={res_rule['G2_perm'][0]:.3f} (ord {res_rule['G2_perm'][2]}/5) {res_rule['G2_perm'][1]} | "
                f"XOR={res_rule['xor'][0]:.3f} {res_rule['xor'][1]}",
                flush=True,
            )


if __name__ == "__main__":
    main()

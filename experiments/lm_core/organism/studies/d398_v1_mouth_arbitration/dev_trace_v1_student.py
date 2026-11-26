#!/usr/bin/env python3
"""
Record exact per-trial real-v1 `(cue, true_y, action, reward, k_v1)` trajectories on dev G2_perm
seeds 103, 104, 105 (pure unmodified v1 student regime!) and replay them offline to diagnose
the exact physical mechanism causing S^1 phase-order trapping on real v1.
"""
from __future__ import annotations

import os
import sys
import time
from collections import Counter

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_mouth_arbitration"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

sys.path.insert(0, OUT_ROOT)
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

from lm_core.organism import gate
from lm_core.organism.organism import Organism
from arbitrated_organ import (
    ArbitratedOperatorOrgan,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
)


def main():
    t0 = time.time()
    cfg = load_fcxp0ksl_gate_config()
    traces = {}

    for s in (103, 104, 105):
        w = make_canonical_factor_rule_world(s, "G2_perm", width=cfg["width"])
        org = Organism(w.action_codes, seed=s, tag=60, **cfg)
        rng = np.random.default_rng([s, 7, 60])
        cues = w.cues("train")
        order = [c for c in cues for _ in range(96)]
        rng.shuffle(order)

        tr = []
        wins_by_cue = Counter()
        wins_by_act = Counter()
        for idx, c in enumerate(order):
            noisy, mask = w.present(c, rng, 1)
            true_y = int(w.rule[c])
            act, rew = org.learn_from_reward(noisy[0], mask[0], lambda a, y=true_y: a == y)
            tr.append((int(c), true_y, int(act), int(rew)))
            if rew:
                wins_by_cue[int(c)] += 1
                wins_by_act[int(act)] += 1
        traces[s] = (w, tr)
        print(f"\n=== PURE V1 TRACE G2_perm s={s} (tot_wins={sum(wins_by_cue.values())}/960) ===", flush=True)
        print("  wins_by_cue:", {c: (wins_by_cue[c], int(w.rule[c])) for c in sorted(cues)}, flush=True)
        print("  wins_by_act:", dict(sorted(wins_by_act.items())), flush=True)

    print("\n=== OFFLINE REPLAY ON EXACT REAL-V1 TRACES (G2_perm s=103,104,105) ===", flush=True)
    # Test clean local EP variants on the EXACT real-v1 traces!
    variants = [
        ("boltz_g07_lrc50_lrop35_ns00",  dict(boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g07_lrc50_lrop35_ns33",  dict(boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=1/3)),
        ("boltz_g12_lrc50_lrop35_ns00",  dict(boltz_gamma=1.2, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g15_lrc50_lrop35_ns00",  dict(boltz_gamma=1.5, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g05_lrc50_lrop35_ns00",  dict(boltz_gamma=0.5, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g07_lrc30_lrop20_ns00",  dict(boltz_gamma=0.7, lr_c=0.30, lr_op=0.20, lr_W=0.04, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g10_lrc35_lrop25_ns00",  dict(boltz_gamma=1.0, lr_c=0.35, lr_op=0.25, lr_W=0.04, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g15_lrc25_lrop25_ns00",  dict(boltz_gamma=1.5, lr_c=0.25, lr_op=0.25, lr_W=0.04, wd_W=0.08, neg_scale=0.0)),
        ("boltz_g07_lrc50_lrop35_wdW20", dict(boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.20, neg_scale=0.0)),
        ("boltz_g15_lrc50_lrop35_wdW20", dict(boltz_gamma=1.5, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.20, neg_scale=0.0)),
    ]
    for name, kw in variants:
        res_s = []
        for s in (103, 104, 105):
            w, tr = traces[s]
            # Average over 3 init seeds for robustness
            hits_l = []
            for k_init in range(3):
                op = ArbitratedOperatorOrgan(
                    w.action_codes, width=64,
                    rng=np.random.default_rng([s, 7777 + k_init, 60]),
                    n_ch=1, n_out=1, **kw,
                )
                op.n_slots1 = 4
                op.n_slots2 = 4
                op.cooccur[:4, :4] = 10
                for c, true_y, act, rew in tr:
                    s1, s2 = c // 4, c % 4
                    x2, o, _, _ = op.relax(s1, s2)
                    op.ep_update(s1, s2, (x2, o), act, rew)
                hits = 0
                for c in w.cues("test"):
                    _, o, _, _ = op.relax(c // 4, c % 4)
                    hits += int(int(np.argmax(np.real(op.mode_targets.conj() @ o))) == int(w.rule[c]))
                hits_l.append(hits / 6.0)
            res_s.append((s, round(float(np.mean(hits_l)), 3), [round(x, 2) for x in hits_l]))
        mean_all = float(np.mean([x[1] for x in res_s]))
        print(f"  {name:30s}: mean={mean_all:.3f} | {res_s}", flush=True)

    print(f"\nDone in {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

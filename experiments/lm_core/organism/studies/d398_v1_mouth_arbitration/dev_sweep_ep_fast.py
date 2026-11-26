#!/usr/bin/env python3
"""
Fast (<15s) pure-op sweep across 30 random initializations (10 inits x 3 hard real-v1
G2_perm unbalanced win distributions from dev seeds 103, 104, 105) to find the cleanest
S_4-equivariant Boltzmann EP regime that avoids S^1 local-minimum traps.
"""
from __future__ import annotations

import os
import sys
import time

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

from arbitrated_organ import ArbitratedOperatorOrgan, make_canonical_factor_rule_world

# Exact empirical per-cue win counts recorded from unmodified real v1 on dev G2_perm s=103, 104, 105
REAL_V1_WINS = {
    103: {0: 34, 3: 89, 5: 94, 6: 94, 7: 1, 9: 94, 11: 94, 12: 94, 14: 6, 15: 88},
    104: {2: 93, 3: 91, 4: 93, 5: 74, 7: 42, 9: 93, 11: 7, 12: 75, 13: 91, 14: 88},
    105: {0: 72, 1: 92, 4: 95, 6: 89, 7: 76, 8: 70, 9: 91, 10: 91, 13: 68, 15: 95},
}


def main():
    t0 = time.time()
    # Prebuild exact empirical positive-reward trial sequences matching real v1 win counts
    seq_by_seed = {}
    worlds = {}
    for s, wmap in REAL_V1_WINS.items():
        w = make_canonical_factor_rule_world(s, "G2_perm", width=64)
        worlds[s] = w
        rng = np.random.default_rng([s, 7, 60])
        trials = []
        for c, n_wins in wmap.items():
            y = int(w.rule[c])
            # Wins arrive at end of the 96 presentations for that cue (mimicking v1 learning onset)
            for k in range(96):
                if k >= 96 - n_wins:
                    trials.append((k, c, y, 1))
        # Shuffle within epoch k to preserve realistic staggered onset
        rng.shuffle(trials)
        trials.sort(key=lambda x: x[0])
        seq_by_seed[s] = [(c, y) for _, c, y, _ in trials]

    configs = [
        ("g07_lrc50_lrop35_lrW06_wd08", dict(boltz_gamma=0.7, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08)),
        ("g15_lrc50_lrop35_lrW06_wd08", dict(boltz_gamma=1.5, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08)),
        ("g15_lrc50_lrop35_lrW03_wd08", dict(boltz_gamma=1.5, lr_c=0.50, lr_op=0.35, lr_W=0.03, wd_W=0.08)),
        ("g15_lrc50_lrop50_lrW03_wd12", dict(boltz_gamma=1.5, lr_c=0.50, lr_op=0.50, lr_W=0.03, wd_W=0.12)),
        ("g20_lrc50_lrop35_lrW06_wd08", dict(boltz_gamma=2.0, lr_c=0.50, lr_op=0.35, lr_W=0.06, wd_W=0.08)),
        ("g20_lrc50_lrop50_lrW03_wd12", dict(boltz_gamma=2.0, lr_c=0.50, lr_op=0.50, lr_W=0.03, wd_W=0.12)),
        ("g25_lrc40_lrop40_lrW04_wd10", dict(boltz_gamma=2.5, lr_c=0.40, lr_op=0.40, lr_W=0.04, wd_W=0.10)),
        ("g30_lrc35_lrop40_lrW04_wd10", dict(boltz_gamma=3.0, lr_c=0.35, lr_op=0.40, lr_W=0.04, wd_W=0.10)),
        ("g20_lrc35_lrop35_lrW03_wd15", dict(boltz_gamma=2.0, lr_c=0.35, lr_op=0.35, lr_W=0.03, wd_W=0.15)),
        ("g30_lrc50_lrop50_lrW03_wd15", dict(boltz_gamma=3.0, lr_c=0.50, lr_op=0.50, lr_W=0.03, wd_W=0.15)),
        ("g15_lrc70_lrop50_lrW03_wd12", dict(boltz_gamma=1.5, lr_c=0.70, lr_op=0.50, lr_W=0.03, wd_W=0.12)),
        ("g20_lrc70_lrop50_lrW02_wd15", dict(boltz_gamma=2.0, lr_c=0.70, lr_op=0.50, lr_W=0.02, wd_W=0.15)),
    ]

    for name, kw in configs:
        accs = []
        exacts = 0
        per_s = {}
        for s in (103, 104, 105):
            w = worlds[s]
            seq = seq_by_seed[s]
            s_acc = []
            s_ex = 0
            for k_init in range(10):
                op = ArbitratedOperatorOrgan(
                    w.action_codes, width=64,
                    rng=np.random.default_rng([s, 7777 + k_init, 60]),
                    n_ch=1, n_out=1, neg_scale=0.0, **kw,
                )
                op.n_slots1 = 4
                op.n_slots2 = 4
                op.cooccur[:4, :4] = 10
                for c, y in seq:
                    s1, s2 = c // 4, c % 4
                    x2, o, _, _ = op.relax(s1, s2)
                    op.ep_update(s1, s2, (x2, o), y, 1)
                hits = 0
                for c in w.cues("test"):
                    _, o, _, _ = op.relax(c // 4, c % 4)
                    hits += int(int(np.argmax(np.real(op.mode_targets.conj() @ o))) == int(w.rule[c]))
                s_acc.append(hits / 6.0)
                s_ex += int(hits == 6)
            accs.extend(s_acc)
            exacts += s_ex
            per_s[s] = f"{np.mean(s_acc):.2f}({s_ex}/10)"
        print(
            f"  {name:30s}: mean={np.mean(accs):.3f} exact={exacts:2d}/30 ({exacts/30*100:4.1f}%) | "
            f"103={per_s[103]} 104={per_s[104]} 105={per_s[105]}",
            flush=True,
        )
    print(f"Done in {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""POST-HOC (labelled): the archive behind seed 34's failed rule organ vs seed 32. Each archived entry is labelled with
its TRUE cue (instrumentation only: nearest world cue code on the observed sites); per sleep-time cluster: size, action,
purity, true cues; per cluster, the fraction of IDEAL-support entries whose phase agrees with the ideal organ."""
import json, sys
import numpy as np
import gate_v091 as GQ
import toy_t3_ideal_organ as T3
from organism_w1 import IU, JU
L91 = GQ.L91; G = GQ.G
for seed in [int(a) for a in sys.argv[1:]]:
    world = G.make_factor_world(seed, "G2")
    org, lr = GQ.build(GQ.CAND, "native", seed, 60)
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    codes = np.exp(1j * world.cue_codes)
    def true_cue(e):
        u = np.where(e["mask"], np.exp(1j * e["cue"]), 0)
        return int(np.argmax(np.abs(np.conj(codes) @ u)))
    Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
    buckets = L91.cluster_buckets(lr.archive)
    rows = []
    for g in buckets:
        tc = [true_cue(e) for e in g]
        Z = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
        Y = np.stack([np.exp(1j * world.action_codes[e["action"]]) for e in g])
        A = Y.T @ np.conj(Z[:, IU] * Z[:, JU])
        agree = np.cos(np.angle(A[sup]) - np.angle(Ti[sup]))
        obs = np.abs(A[sup]) > 1e-12
        rows.append({"n": len(g), "action": g[0]["action"], "true_cues": sorted(set(tc)), "purity": round(max(tc.count(x) for x in set(tc)) / len(tc), 2),
                     "correct_action": all(world.rule[c] == g[0]["action"] for c in tc), "train_cues": all(c in world.cues("train") for c in tc),
                     "ideal_agree_mean_cos": round(float(agree[obs].mean()), 3) if obs.any() else None})
    tr = sorted(world.cues("train")); covered = sorted({c for r in rows for c in r["true_cues"]})
    print(json.dumps({"seed": seed, "archive": len(lr.archive), "train_cues": tr, "covered": covered, "clusters": rows}), flush=True)

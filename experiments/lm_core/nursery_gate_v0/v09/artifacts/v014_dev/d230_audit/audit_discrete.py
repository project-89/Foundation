#!/usr/bin/env python3
"""Seed robustness of the V1 multi-cue result, with frozen label-free evaluation on exact and noisy cues.
Usage: audit_discrete.py struct_seed rng_seed cue_seed n_cues out.json"""
import json
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path.insert(0, V15)
sys.path.insert(0, os.path.dirname(V15))
from minimal_scaffold import build, episode  # noqa: E402

struct_seed, rng_seed, cue_seed, n_cues = (int(x) for x in sys.argv[1:5])
out = sys.argv[5]
triad = not (len(sys.argv) > 6 and sys.argv[6] == "notriad")

sc = build(structure_seed=struct_seed, rng_seed=rng_seed, n_actions=2, modules=16, triad=triad)
rng = np.random.default_rng(cue_seed)
cues = [rng.uniform(0, 2 * np.pi, 16) for _ in range(n_cues)]
mask = np.ones(16, dtype=bool)
acts = [i % 2 for i in range(n_cues)]


def rf(i):
    def fn(a):
        return (1.0 if a == acts[i] else 0.0, sc.codes[acts[i]])
    return fn


train = {i: [] for i in range(n_cues)}
for ep in range(n_cues * 25):
    i = ep % n_cues
    a, r, _ = episode(sc, cues[i], mask, rf(i))
    train[i].append(r)

n_protos = len(sc.identity_protos)
ev = np.random.default_rng(10_000 + cue_seed)
res = {"config": [struct_seed, rng_seed, cue_seed, n_cues],
       "train_last10": [float(np.mean(train[i][-10:])) for i in range(n_cues)]}
for sigma in (0.0, 0.3, 0.6):
    accs = []
    for i in range(n_cues):
        hits = 0
        for _ in range(8):
            c = cues[i] + (ev.normal(0, sigma, 16) if sigma else 0.0)
            _, a, _ = sc.present(c, mask)
            hits += int(a == acts[i])
        accs.append(hits / 8)
    res[f"frozen_sigma_{sigma}"] = accs
res["new_registers_during_eval"] = len(sc.identity_protos) - n_protos
json.dump(res, open(out, "w"))
print(json.dumps(res))

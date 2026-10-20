#!/usr/bin/env python3
"""F: is the free-running continuous substrate chaotic (tiny perturbations grow)? G: does the learned L phase survive long horizons?"""
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path.insert(0, V15)
sys.path.insert(0, os.path.dirname(V15))
from continuous_substrate import build_continuous  # noqa: E402

H = slice(32, 64)


def rel(x, y):
    return np.linalg.norm(x - y) / np.sqrt(np.linalg.norm(x) * np.linalg.norm(y))


print("== F. twin divergence from a 1e-6 perturbation of the hidden state (no inputs) ==")
for seed in (0, 1, 2):
    a, b = build_continuous(42, seed), build_continuous(42, seed)
    a.run(200); b.run(200)
    kick = np.random.default_rng(seed + 50).standard_normal(32) + 1j * np.random.default_rng(seed + 60).standard_normal(32)
    b.w[H] = b.w[H] + 1e-6 * kick
    trail = []
    for _ in range(10):
        a.run(200); b.run(200)
        trail.append(rel(a.w[H], b.w[H]))
    print(f"seed {seed}: " + " ".join(f"{t:.1e}" for t in trail))

print("\n== G. learned L phase over a long horizon (learn->0 for 20 epochs, then 60 windows of 50 steps, no learning) ==")
rows = []
for sd in range(101, 109):
    s = build_continuous(sd, sd)
    for _ in range(20):
        s.run(50)
        s.learn_toward(s.codes[0])
    dec = []
    for _ in range(60):
        s.run(50)
        dec.append(s.decode_trajectory() == 0)
    rows.append(dec)
rows = np.array(rows, dtype=float)
print("fraction decoding the trained action, by 10-window bin (each bin = 5 time units):",
      " ".join(f"{x:.2f}" for x in rows.reshape(len(rows), 6, 10).mean(axis=(0, 2))))

#!/usr/bin/env python3
"""Audit of continuous_substrate.py claims with matched controls (twin runs share seeds, so noise is identical)."""
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path.insert(0, V15)
sys.path.insert(0, os.path.dirname(V15))
from continuous_substrate import build_continuous  # noqa: E402
from w1.organism_w1 import P, L  # noqa: E402

H = slice(32, 64)
M16 = np.ones(16, dtype=bool)


def phase_change(post, base):
    return 1 - np.abs(np.mean(np.exp(1j * (post - base))))


print("== A. coupling into/out of L at birth ==")
s = build_continuous(42, 0)
C = s.organism.C
print(f"max|C[L,:]|={np.abs(C[L, :]).max():.3g}  max|C[:,L]|={np.abs(C[:, L]).max():.3g}  "
      f"max|C[P,H]|={np.abs(C[P, H]).max():.3g}  mask allows L-L: {s.organism.mask[16, 17]}  L-H: {s.organism.mask[16, 40]}")

print("\n== B. impulse twin (same seeds, same elapsed time; one pulsed, one not) ==")
for seed in (0, 1, 2):
    a, b = build_continuous(42, seed), build_continuous(42, seed)
    a.run(100); b.run(100)
    base_a, base_b = a.get_l_phases().copy(), b.get_l_phases().copy()
    cue = np.random.default_rng(1).uniform(0, 2 * np.pi, 16)
    a.apply_impulse(cue, M16)
    b.run(100)
    print(f"seed {seed}: max|dL|={np.abs(a.w[L] - b.w[L]).max():.3g}  max|dP|={np.abs(a.w[P] - b.w[P]).max():.3g}  "
          f"max|dH|={np.abs(a.w[H] - b.w[H]).max():.3g}  | test metric pulsed={phase_change(a.get_l_phases(), base_a):.3f} "
          f"unpulsed={phase_change(b.get_l_phases(), base_b):.3f}")

print("\n== C. accumulation metric with and without inputs ==")


def accum(disable, struct=42, seed=0, cue_seed=1):
    s = build_continuous(struct, seed)
    rng = np.random.default_rng(cue_seed)
    cues = [rng.uniform(0, 2 * np.pi, 16) for _ in range(3)]
    states = []
    for c in cues:
        s.run(100) if disable else s.apply_impulse(c, M16)
        states.append(s.w.copy())
    return states


def corr(x, y):
    return np.corrcoef(x, y)[0, 1]


def centered(a):
    out = a.copy()
    for sl in (P, L, H):
        out[sl] = out[sl] - out[sl].mean()
    return out


for disable in (False, True):
    st = accum(disable)
    amp = [np.abs(x) for x in st]
    print(f"inputs {'OFF' if disable else 'ON '}: raw corr 3v2={corr(amp[2], amp[1]):.3f} 3v1={corr(amp[2], amp[0]):.3f} | "
          f"block-centered 3v2={corr(centered(amp[2]), centered(amp[1])):.3f} 3v1={corr(centered(amp[2]), centered(amp[0])):.3f}")
other = accum(False, struct=43, seed=7, cue_seed=99)
print(f"different organism + different inputs vs original final state: raw amp corr="
      f"{corr(np.abs(accum(False)[2]), np.abs(other[2])):.3f}")

print("\n== D. real history dependence: twins see [A,B] vs [C,B]; how much of the A-vs-C difference survives? ==")
rng = np.random.default_rng(5)
A, B, Cc = (rng.uniform(0, 2 * np.pi, 16) for _ in range(3))


def rel(x, y):
    return np.linalg.norm(x - y) / np.sqrt(np.linalg.norm(x) * np.linalg.norm(y))


for seed in (0, 1, 2):
    s1, s2 = build_continuous(42, seed), build_continuous(42, seed)
    s1.run(100); s2.run(100)
    s1.apply_impulse(A, M16); s2.apply_impulse(Cc, M16)
    d_first = (rel(s1.w[P], s2.w[P]), rel(s1.w[H], s2.w[H]), rel(s1.w[L], s2.w[L]))
    s1.apply_impulse(B, M16); s2.apply_impulse(B, M16)
    d_after = (rel(s1.w[P], s2.w[P]), rel(s1.w[H], s2.w[H]), rel(s1.w[L], s2.w[L]))
    trail = []
    for _ in range(5):
        s1.run(200); s2.run(200)
        trail.append(rel(s1.w[H], s2.w[H]))
    print(f"seed {seed}: after A vs C  P={d_first[0]:.3f} H={d_first[1]:.3f} L={d_first[2]:.3g} | "
          f"after shared B  P={d_after[0]:.3f} H={d_after[1]:.3f} L={d_after[2]:.3g} | "
          f"H diff over +1000 free steps: {' '.join(f'{t:.3f}' for t in trail)}")

print("\n== E. continuous learning: target-specific? persistent? (16 seeds, structure=rng=seed) ==")


def learn(seed, target_action, do_learn):
    s = build_continuous(seed, seed)
    tgt = s.codes[target_action]
    for _ in range(20):
        s.run(50)
        if do_learn:
            s.learn_toward(tgt)
    final = s.decode_trajectory()
    later = []
    for _ in range(10):
        s.run(50)
        later.append(s.decode_trajectory())
    return final, later


seeds = range(101, 117)
for label, tgt, do in (("no learning", 0, False), ("learn->0", 0, True), ("learn->1", 1, True)):
    finals, persist = [], []
    for sd in seeds:
        f, later = learn(sd, tgt, do)
        finals.append(f)
        persist.append(np.mean([x == tgt for x in later]))
    hit = np.mean([f == tgt for f in finals])
    print(f"{label:12s}: final action == {tgt} on {hit:.2f} of seeds | action==target during 10 later windows "
          f"(no learning): mean {np.mean(persist):.2f}")

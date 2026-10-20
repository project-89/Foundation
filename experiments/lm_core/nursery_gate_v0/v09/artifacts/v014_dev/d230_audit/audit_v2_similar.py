#!/usr/bin/env python3
"""V2 similar-cue claim: split bookkeeping, label use during training, and frozen label-free eval under cue noise."""
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path.insert(0, V15)
sys.path.insert(0, os.path.dirname(V15))
import minimal_scaffold_v2 as v2  # noqa: E402
from minimal_scaffold_v2 import build_v2, episode_v2  # noqa: E402

rng = np.random.default_rng(1)
base = rng.uniform(0, 2 * np.pi, 16)
similar = (base + rng.uniform(-np.pi, np.pi, 16) * 0.2) % (2 * np.pi)
mask = np.ones(16, dtype=bool)
print(f"cue similarity |mean exp(i(a-b))| = {np.abs(np.mean(np.exp(1j * (base - similar)))):.3f}")

print("\n== split bookkeeping (routing only, no physics) ==")
sc = build_v2(42, 0)
r_base = sc.find_or_assign_register(base, mask)
r_sim = sc.find_or_assign_register(similar, mask)
print(f"before split: base->{r_base} similar->{r_sim} prototypes(reg)={[r for _, r in sc.identity_protos]}")
r_new = sc.force_new_register(similar, mask)
print(f"after force_new_register(similar)->{r_new}: prototypes(reg)={[r for _, r in sc.identity_protos]}; "
      f"label-free routing now base->{sc.find_or_assign_register(base, mask)} "
      f"similar->{sc.find_or_assign_register(similar, mask)}")

print("\n== train exactly as test_similar_cues, counting label-routed presentations ==")
sc = build_v2(42, 0, n_actions=2, modules=16)
cues, acts = [base, similar], [0, 1]
label_routed = {"n": 0}
orig_present = sc.present


def counting_present(cue, cue_mask, expected_action=None):
    if expected_action is not None:
        label_routed["n"] += 1
    return orig_present(cue, cue_mask, expected_action)


sc.present = counting_present


def rf(i):
    def fn(a):
        return (1.0 if a == acts[i] else 0.0, sc.codes[acts[i]], acts[i])
    return fn


for ep in range(100):
    i = ep % 2
    episode_v2(sc, cues[i], mask, rf(i))
sc.present = orig_present
ub, us = sc._cue_to_unit(base, mask), sc._cue_to_unit(similar, mask)
print(f"presentations routed WITH the correct label during training: {label_routed['n']}")
print("final prototype table (reg, |sim to base|, |sim to similar|, learned action):")
for p, r in sc.identity_protos:
    print(f"   reg {r}: {abs(np.vdot(p, ub)):.3f} {abs(np.vdot(p, us)):.3f} action={sc.register_actions.get(r)}")

print("\n== frozen, label-free evaluation (10 presentations per cue per noise level) ==")
ev = np.random.default_rng(2024)
for sigma in (0.0, 0.1, 0.2, 0.3):
    line = []
    for i in (0, 1):
        hits, regs = 0, []
        for _ in range(10):
            c = cues[i] + (ev.normal(0, sigma, 16) if sigma else 0.0)
            _, a, reg = sc.present(c, mask)
            hits += int(a == acts[i])
            regs.append(reg)
        line.append(f"cue{i}: acc {hits / 10:.1f} regs {sorted(set(regs))}")
    print(f"sigma={sigma:.1f}  " + " | ".join(line))

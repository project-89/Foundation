#!/usr/bin/env python3
"""Routing-table-only calibration of theta_match (no physics): replay W1 training streams through the prototype table
and measure purity (fraction of presentations whose register is owned by the same cue) and registers used."""
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15)]
from minimal_scaffold import Prototype  # noqa: E402
from world1 import make_bandit_world  # noqa: E402


def replay(world, cues, per_cue, theta, seed, n_reg=16):
    rng = np.random.default_rng([seed, 7])
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    protos, owner_votes, nxt = [], {}, 0
    routed = []
    for c in order:
        x, m = world.present(c, rng, 1)
        x, m = x[0], m[0]
        best, pb = -1.0, None
        for p in protos:
            s = p.match(x, m)
            if s > best:
                best, pb = s, p
        if pb is not None and best >= theta:
            pb.absorb(x, m)
            reg = pb.register
        else:
            reg = nxt % n_reg
            if nxt >= n_reg:
                protos = [p for p in protos if p.register != reg]
                owner_votes.pop(reg, None)
            nxt += 1
            protos.append(Prototype(reg, np.where(m, np.exp(1j * x), 0.0)))
        owner_votes.setdefault(reg, {}).setdefault(c, 0)
        owner_votes[reg][c] += 1
        routed.append((c, reg))
    owner = {r: max(v, key=v.get) for r, v in owner_votes.items()}
    purity = np.mean([owner.get(r) == c for c, r in routed[len(routed) // 2:]])   # second half: after formation
    return purity, nxt


for n in (6, 12):
    print(f"A{n}:", end="")
    for theta in (0.55, 0.58, 0.60, 0.62):
        pur, used = zip(*(replay(make_bandit_world(s), list(range(n)), 24, theta, s) for s in range(201, 209)))
        print(f"  th {theta:.2f}: purity {np.mean(pur):.3f} regs {np.mean(used):.1f}", end="")
    print()

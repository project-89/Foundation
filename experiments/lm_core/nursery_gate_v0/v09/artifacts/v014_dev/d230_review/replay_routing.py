"""Replay the d230 prototype routing without physics (routing depends only on presentations)."""
import sys, os
V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15), os.path.join(os.path.dirname(V15), "v09")]
import numpy as np
from collections import Counter, defaultdict
from minimal_scaffold import Prototype
from world1 import make_bandit_world
import test_minimal_scaffold as T

class Table:
    def __init__(s, theta=0.55, n=16):
        s.protos, s.next, s.theta, s.n, s.recycled = [], 0, theta, n, 0
        s.owner = {}            # register -> Counter of cue ids that were routed there (training)
    def route(s, cue, mask, learn, cid=None):
        best, pb = -1.0, None
        for p in s.protos:
            m = p.match(cue, mask)
            if m > best: best, pb = m, p
        if not learn:
            return (pb.register if pb else 0), best
        if pb is not None and best >= s.theta:
            pb.absorb(cue, mask); r = pb.register
        else:
            r = s.next % s.n
            if s.next >= s.n:
                s.recycled += 1; s.protos = [p for p in s.protos if p.register != r]; s.owner[r] = Counter()
            s.next += 1
            s.protos.append(Prototype(r, np.where(mask, np.exp(1j*cue), 0.0)))
        s.owner.setdefault(r, Counter())[cid] += 1
        return r, best

def train(tab, world, cues, per_cue, rng):
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        x, m = world.present(c, rng, 1)
        tab.route(x[0], m[0], True, c)

def eval_routes(tab, world, which, key, reps=24):
    rng = np.random.default_rng([T.EVAL_SEED, key])
    out = {}
    for c in world.cues(which):
        x, m = world.present(c, rng, reps)
        out[c] = [tab.route(x[k], m[k], False)[0] for k in range(reps)]
    return out

def purity(tab, cues_ok=None):
    tot = sum(sum(v.values()) for v in tab.owner.values())
    maj = sum(max(v.values()) for v in tab.owner.values() if v)
    mixed = {r: dict(v) for r, v in tab.owner.items() if len(v) > 1}
    return maj / tot, mixed

for seed in (101, 102, 103, 104):
    w = make_bandit_world(seed)
    # ladder A12 (rng [seed,7])
    tab = Table(); train(tab, w, w.cues("A12"), 24, np.random.default_rng([seed, 7]))
    p, mixed = purity(tab)
    ev = eval_routes(tab, w, "A12", 12)
    # evaluation: fraction of presentations routed to a register whose training majority is the presented cue
    ok = np.mean([max(tab.owner[r], key=tab.owner[r].get) == c for c, rs in ev.items() for r in rs])
    print(f"seed {seed} A12: alloc {tab.next} purity {p:.3f} eval-route-correct {ok:.3f} mixed {mixed}")
    # similar (A then S) with V1 routing
    ws = T.similar_world(seed)
    tab = Table(); rng = np.random.default_rng([seed, 7])
    train(tab, ws, ws.cues("A"), 24, rng); nA = tab.next
    train(tab, ws, ws.cues("S"), 24, rng)
    A, S = ws.cues("A"), ws.cues("S")
    joined = {r: dict(v) for r, v in tab.owner.items() if any(c in A for c in v) and any(c in S for c in v)}
    ev = eval_routes(tab, ws, "A", 0)
    to_S_only = np.mean([all(cc in S for cc in tab.owner[r]) for c, rs in ev.items() for r in rs])
    to_shared = np.mean([any(cc in S for cc in tab.owner[r]) and any(cc in A for cc in tab.owner[r]) for c, rs in ev.items() for r in rs])
    print(f"   similar: alloc after A {nA}, after S {tab.next}; A-eval routed to S-only reg {to_S_only:.3f}, to shared A+S reg {to_shared:.3f}; shared regs {joined}")

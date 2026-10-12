#!/usr/bin/env python3
"""D56 (dev diagnosis): how does revising c* destroy ANOTHER cue (seed 102, V010z4)? Before and after the revision
episodes: per cue, the best committed register (by key match, majority over 24 presentations), its remembered action,
whether it is an authority register, and per-cue accuracy. Plus the registers touched by the revision episodes."""
import json, sys, collections
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v011_dev as V11
from world1 import make_bandit_world
G = GR.G
seed = int(sys.argv[1]); cls = V11.V011c
org, lr0 = GR.build(GR.CAND, "native", seed, 0)
lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
world = make_bandit_world(seed); rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
G.train(lr, org, world, world.cues("A"), G.CFG["per_cue"], rng, rr, False)
G.train(lr, org, world, world.cues("B"), G.CFG["per_cue"], rng, rr, False)
def owners(w_):
    regs = lr._regs(org); live = np.flatnonzero(lr.carved & lr.committed); erng = np.random.default_rng([G.EVAL_SEED, 5])
    out = {}
    for c in world.cues("A") + world.cues("B"):
        n, m = w_.present(c, erng, 24)
        best = collections.Counter()
        for i in range(24):
            km = [lr.key_match(org, n[i:i + 1], m[i:i + 1], regs[w]) for w in live]
            if km: best[int(live[int(np.argmax(km))])] += 1
        w = best.most_common(1)[0][0] if best else -1
        out[int(c)] = {"reg": w, "share": best.most_common(1)[0][1] if best else 0, "mem": lr.mem_action.get(w), "auth": w in getattr(lr, "authority", set()), "rule": int(w_.rule[c])}
    return out
import learners_v091 as L91
def famfrac(w_):
    erng = np.random.default_rng([G.EVAL_SEED, 6]); out = {}
    for c in world.cues("A") + world.cues("B"):
        n, m = w_.present(c, erng, 24)
        out[int(c)] = round(float(np.mean([float(np.abs(lr.P_unit.conj() @ L91.unit_obs(n[i], m[i])).max()) >= lr.theta_fam for i in range(24)])), 2)
    return out
fam0, th0, np0 = famfrac(world), float(lr.theta_fam), len(lr.P_sum)
accA0, perA0 = G.evaluate(lr, org, world, "A", 0); accB0, perB0 = G.evaluate(lr, org, world, "B", 1)
own0 = owners(world)
crng = np.random.default_rng([seed, 9]); c_star = int(crng.choice(world.cues("A"))); new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
w2 = world.revise(c_star, new_a)
events = []
for k in range(G.REVISE_EPISODES):
    n, m = w2.present(c_star, rng, 1)
    sup0, ret0, mg0 = getattr(lr, "superseded", 0), getattr(lr, "retired", 0), getattr(lr, "merged", 0)
    a, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
    events.append({"k": k, "w": int(getattr(lr, "_last_w", -1)), "a": a, "r": int(r), "sup": getattr(lr, "superseded", 0) - sup0, "ret": getattr(lr, "retired", 0) - ret0, "merged": getattr(lr, "merged", 0) - mg0})
accA1, perA1 = G.evaluate(lr, org, w2, "A", 0); accB1, perB1 = G.evaluate(lr, org, w2, "B", 1)
fam1, th1, np1 = famfrac(w2), float(lr.theta_fam), len(lr.P_sum)
print(json.dumps({"theta_fam": [round(th0, 4), round(th1, 4)], "n_protos": [np0, np1], "protos_retired": int(getattr(lr, "protos_retired", 0)), "fam_before": fam0, "fam_after": fam1}))
own1 = owners(w2)
print(json.dumps({"seed": seed, "c_star": c_star, "old": int(world.rule[c_star]), "new": new_a}))
for c in sorted(own0):
    before = {**perA0, **perB0}[c]; after = {**perA1, **perB1}[c]
    flag = "  <-- LOST" if c != c_star and before - after >= 0.25 else ("  (c*)" if c == c_star else "")
    print(c, "acc", round(before, 3), "->", round(after, 3), "| owner before", own0[c], "| after", own1[c], flag)
for e in events: print(json.dumps(e))

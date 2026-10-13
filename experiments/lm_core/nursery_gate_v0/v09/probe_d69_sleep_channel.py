#!/usr/bin/env python3
"""D69: which channel carries the sleep-time loss of A after distractor experience (r3x smoke: A intact before the
sleeps, -17% of its gain after them)? Train A (V012c), distractors as suites_v012.suite_r3x, snapshot S0, 3 sleeps -> S1.
Then restore single components of S1 back to their S0 values and re-score A (pooled): the dense organ T, the rule
organ T_rule, the prototype table / familiarity state, the registers' couplings (C)."""
import copy, json, pickle, sys
import numpy as np
import gate_v092 as GR
import learners_v012_dev as V12
import suites_v012 as S
from world1 import make_bandit_world
import organism_w1 as ow
G = GR.G
seed = int(sys.argv[1]); per_cue = int(sys.argv[2]) if len(sys.argv) > 2 else G.CFG["per_cue"]
org, lr0 = GR.build(GR.CAND, "native", seed, 80)
lr = V12.V012c.__new__(V12.V012c); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
world = make_bandit_world(seed)
rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
out = {"seed": seed, "per_cue": per_cue, "A_pre": S._pooled_acc(lr, org, world, "A")}
G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
out["A_after_A"] = S._pooled_acc(lr, org, world, "A"); out["archive_after_A"] = len(lr.archive)
drng = np.random.default_rng([seed, 21]); k = int(round(world.mask_frac * 16))
for _ in range(per_cue * len(world.cues("A"))):
    cue = drng.uniform(-np.pi, np.pi, size=(1, 16)); mask = np.ones((1, 16), bool); mask[0, drng.choice(16, k, replace=False)] = False
    lr.episode(org, -1, cue, mask, world, lambda a: bool(drng.random() < 0.25))
out["A_after_distract"] = S._pooled_acc(lr, org, world, "A"); out["archive_after_distract"] = len(lr.archive)
out["archive_regs"] = {str(r): n for r, n in zip(*np.unique([e["reg"] for e in lr.archive], return_counts=True))}
S0o, S0l = ow.Organism.from_checkpoint(org.checkpoint_bytes()), copy.deepcopy(lr)
for _ in range(3):
    lr.sleep(org, world)
out["A_after_sleeps"] = S._pooled_acc(lr, org, world, "A"); out["sleep_log"] = [list(map(lambda x: x if not isinstance(x, float) else round(x, 3), s)) for s in lr.sleep_log[-3:]]
PROTO = ("P_ph", "P_act", "P_cnt", "P_sum", "P_unit", "theta_fam")
def swap(T=False, Tr=False, P=False, C=False):
    o, l = ow.Organism.from_checkpoint(org.checkpoint_bytes()), copy.deepcopy(lr)
    if T: o.T = None if S0o.T is None else S0o.T.copy()
    if C: o.C = S0o.C.copy()
    if Tr: l.T_rule = copy.deepcopy(S0l.T_rule)
    if P:
        for a in PROTO:
            if hasattr(S0l, a): setattr(l, a, copy.deepcopy(getattr(S0l, a)))
    return S._pooled_acc(l, o, world, "A")
out["restore_T"] = swap(T=True); out["restore_T_rule"] = swap(Tr=True); out["restore_protos"] = swap(P=True)
out["restore_C"] = swap(C=True); out["restore_T_and_T_rule"] = swap(T=True, Tr=True)
print(json.dumps(out, default=float))

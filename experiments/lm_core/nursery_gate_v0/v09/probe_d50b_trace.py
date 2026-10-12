#!/usr/bin/env python3
"""D39b (dev diagnosis): trace V010s revision episodes (seed given): per episode register, match, committed,
remembered action, answer, reward, CUSUM value, eps estimate, decision branch."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v092 as L2
import world1
G = GR.G
seed = int(sys.argv[1])
TR = {"eps": []}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010z3.__new__(V.V010z3); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build
orig = V.V010z3.episode
def traced(self, org, cue_idx, cue, mask, world, reward_fn):
    pre = None
    if getattr(self, "_tracing", False):
        regs = self._regs(org); w, fam = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        pre = {"reg": int(w), "match": round(self._last_match, 3), "committed": bool(self.committed[w]) if w >= 0 else None,
               "mem": self.mem_action.get(w) if hasattr(self, "mem_action") else None, "cus_before": round(self.cus.get(w, 0.0), 2) if hasattr(self, "cus") else None,
               "trials": self.c_trials.get(w, 0) if hasattr(self, "c_trials") else None, "fails": self.c_fails.get(w, 0) if hasattr(self, "c_fails") else None,
               "auth": w in getattr(self, "authority", set()), "revising": w in getattr(self, "revising", {})}
    a, r = orig(self, org, cue_idx, cue, mask, world, reward_fn)
    if pre is not None:
        pre.update({"a": a, "r": r, "branch": self.log[-1][3], "cus_after": round(self.cus.get(pre["reg"], 0.0), 2)}); TR["eps"].append(pre)
    return a, r
V.V010z3.episode = traced
orig_rev = world1.World1.revise
def rev(self, c, a):
    TR["lr"]._tracing = True; TR["c"], TR["new"] = c, a
    return orig_rev(self, c, a)
world1.World1.revise = rev
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
print(json.dumps({"seed": seed, "c": TR["c"], "old": int(G.make_bandit_world(seed).rule[TR["c"]]), "new": TR["new"], "rev_new": o["revision"]["changed_new_rule_acc"]}))
for e in TR["eps"]:
    print(json.dumps(e, default=int))

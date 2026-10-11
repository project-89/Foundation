#!/usr/bin/env python3
"""D35h (dev diagnosis): seed 104's revision under V010f: per revision episode the address (register, match, committed),
the identity gate's inputs (presentation prototype id + its match, register stimulus id, theta_fam), branch, reward."""
import json
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v091 as L91
import learners_v092 as L2
import world1
G = GR.G
seed = 104
TR = {"eps": []}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010f.__new__(V.V010f); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build
orig = V.V010f.episode
def traced(self, org, cue_idx, cue, mask, world, reward_fn):
    if getattr(self, "_tracing", False):
        self._org_ref = org
        regs = self._regs(org)
        w, fam = L2.TwoSystemV092.address(self, org, cue, mask, regs)
        m = self._last_match
        s = np.abs(self.P_unit.conj() @ L91.unit_obs(cue[0], mask[0])) if self.P_unit is not None else np.zeros(1)
        rec = {"reg": int(w), "match": round(m, 3), "committed": bool(self.committed[w]) if w >= 0 else None,
               "proto_best": int(s.argmax()), "proto_match": round(float(s.max()), 3), "theta_fam": round(float(self.theta_fam), 3),
               "reg_stimulus": self._register_stimulus(w) if w >= 0 else None, "n_protos": len(self.P_sum),
               "proto_actions": [int(a) for a in self.P_act]}
    a, r = orig(self, org, cue_idx, cue, mask, world, reward_fn)
    if getattr(self, "_tracing", False):
        rec.update({"a": a, "r": r, "branch": self.log[-1][3]}); TR["eps"].append(rec)
    return a, r
V.V010f.episode = traced
orig_rev = world1.World1.revise
def rev(self, c, a):
    TR["lr"]._tracing = True; TR["c"] = c; TR["new"] = a
    return orig_rev(self, c, a)
world1.World1.revise = rev
G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
print(json.dumps({"cstar": TR["c"], "new": TR["new"]}))
for e in TR["eps"]:
    print(json.dumps(e, default=int))

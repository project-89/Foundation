#!/usr/bin/env python3
"""D48d (dev diagnosis, V010z2 seed 106): B-phase training trace for chosen cues: per presentation the addressed register,
its match and status before the episode, the action, reward, the log branch, streak after, recycles so far."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
G = GR.G
seed = int(sys.argv[1]); WATCH = {int(x) for x in sys.argv[2].split(",")}
TR = {"phase": "A", "rows": []}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010z2.__new__(V.V010z2); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build
orig = V.V010z2.episode
def ep(self, org, cue_idx, cue, mask, world, reward_fn):
    if TR["phase"] == "B" and int(cue_idx) in WATCH:
        regs = self._regs(org); w, fam = V.L2.TwoSystemV092.address(self, org, cue, mask, regs)
        pre = {"cue": int(cue_idx), "w": int(w), "m": round(self._last_match, 3), "comm": bool(self.committed[w]) if w >= 0 else None,
               "carved": bool(self.carved[w]) if w >= 0 else None, "mem": self.mem_action.get(w) if hasattr(self, "mem_action") else None,
               "streak": int(self.streak[w]) if w >= 0 else None, "free": int((~self.carved).sum()), "unc": int((self.carved & ~self.committed).sum())}
        a, r = orig(self, org, cue_idx, cue, mask, world, reward_fn)
        pre.update({"a": a, "r": int(r), "br": self.log[-1][3], "w_after": int(getattr(self, "_last_w", -1)),
                    "streak_after": int(self.streak[w]) if w >= 0 else None, "recycled": int(getattr(self, "recycled", 0))})
        TR["rows"].append(pre); return a, r
    return orig(self, org, cue_idx, cue, mask, world, reward_fn)
V.V010z2.episode = ep
orig_train = G.train
def tr(learner, org, world, cues, *a, **k):
    if set(cues) == set(world.cues("B")): TR["phase"] = "B"
    out = orig_train(learner, org, world, cues, *a, **k)
    if TR["phase"] == "B": TR["phase"] = "done"
    return out
G.train = tr
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
for r in TR["rows"]:
    print(json.dumps(r))
print(json.dumps({"B": o["B_after_B"], "rule": {c: int(v) for c, v in G.make_bandit_world(seed).rule.items() if int(c) in WATCH}}))

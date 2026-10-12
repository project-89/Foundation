#!/usr/bin/env python3
"""D35c (dev diagnosis): trace the R5 revision episodes of the V010b learner (bandit, seeds 102/104): per episode the
branch code (lr.log: 0 familiar, 1 novel, 2 protected failure), the address match, the register, revising/authority/
committed state; then which path answers the changed cue at the read."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
G = GR.G
seed = int(sys.argv[1])
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010b.__new__(V.V010b); lr.__dict__.update(lr0.__dict__); TR["lr"], TR["org"] = lr, org
    return org, lr
TR = {}
G.build = build
orig = V.V010b.episode
def traced(self, org, cue_idx, cue, mask, world, reward_fn):
    a, r = orig(self, org, cue_idx, cue, mask, world, reward_fn)
    if getattr(self, "_tracing", False):
        w = self._last_w
        TR.setdefault("eps", []).append({"a": a, "r": r, "branch": self.log[-1][3], "reg": int(w), "match": round(self._last_match, 3),
                                         "revising": sorted(self.revising.get(w, [])) if w in getattr(self, "revising", {}) else None,
                                         "committed": bool(self.committed[w]) if w >= 0 else None, "authority": w in getattr(self, "authority", set()),
                                         "sup_writes": getattr(self, "supersede_writes", [])[-1:] })
    return a, r
V.V010b.episode = traced
o_rev = G.suite_bandit.__globals__["REVISE_EPISODES"]
# enable tracing exactly for the revision loop: patch world.revise to flip the flag
import world1
orig_rev = world1.World1.revise
def rev(self, c, a):
    TR["lr"]._tracing = True; TR["cstar"] = c; TR["new"] = a
    return orig_rev(self, c, a)
world1.World1.revise = rev
out = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
lr, org = TR["lr"], TR["org"]
regs = lr._regs(org); carved = np.flatnonzero(lr.carved)
w2 = G.make_bandit_world(seed).revise(TR["cstar"], TR["new"])
rng = np.random.default_rng(5); n, m = w2.present(TR["cstar"], rng, 6)
km = [[round(lr.key_match(org, n[i:i+1], m[i:i+1], regs[w]), 3) for w in carved] for i in range(6)]
best = [int(carved[int(np.argmax(k))]) for k in km]
print(json.dumps({"seed": seed, "cstar": TR["cstar"], "new": TR["new"], "old": int(G.make_bandit_world(seed).rule[TR["cstar"]]), "episodes": TR.get("eps"),
                  "read_best_regs": best, "read_best_match": [max(k) for k in km], "authority": sorted(int(x) for x in getattr(lr, "authority", set())),
                  "committed_best": [bool(lr.committed[b]) for b in best], "rev_new": out["revision"]["changed_new_rule_acc"]}, default=int, indent=0))

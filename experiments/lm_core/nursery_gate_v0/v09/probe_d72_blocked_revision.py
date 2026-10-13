#!/usr/bin/env python3
"""D72: why does V012c block genuine revisions (D67: seeds 107, 112, 113 new rule = 0)? Trace every identity check
(clock, register, cues of the failing window, failing mean match, floor, k, n_own) and the revision episodes."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v012_dev as V12
import world1
G = GR.G
seed = int(sys.argv[1]); cls = getattr(V12, sys.argv[2] if len(sys.argv) > 2 else "V012c")
LOG = {"checks": [], "rev": []}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); LOG["lr"] = lr
    return org, lr
G.build = build
cue_of = {}
orig_ep, orig_cc = cls.episode, cls._confirm_change
def ep(self, org, cue_idx, cue, mask, world, reward_fn):
    self._cur_cue_idx = int(cue_idx)
    a, r = orig_ep(self, org, cue_idx, cue, mask, world, reward_fn)
    for w, L in getattr(self, "run_list", {}).items():
        for (t, u) in L:
            cue_of.setdefault(id(u), int(cue_idx) if u is self._cur_u else cue_of.get(id(u), -9))
    if getattr(self, "_rev", False):
        w = getattr(self, "_last_w", -1)
        LOG["rev"].append({"t": int(self.clock), "w": int(w), "a": int(a), "r": bool(r), "cus": round(float(self.cus.get(w, 0.0)), 2),
                           "committed": bool(self.committed[w]) if w >= 0 else None, "run_n": len(self.run_list.get(w, [])) if w >= 0 else None})
    return a, r
def cc(self, w):
    ok = orig_cc(self, w)
    tau = self._tau(w)
    win = [cue_of.get(id(u), -9) for (t, u) in getattr(self, "run_list", {}).get(w, []) if not np.isfinite(tau) or self.clock - t <= tau]
    LOG["checks"].append({"t": int(self.clock), "w": int(w), "cur_cue": self._cur_cue_idx, "window_cues": win, "rev": bool(getattr(self, "_rev", False)),
                          "check": self.id_checks[-1] if getattr(self, "id_checks", None) else None, "ok": bool(ok), "tau": round(float(tau), 1)})
    return ok
cls.episode, cls._confirm_change = ep, cc
orig_rev = world1.World1.revise
def rev(self, c, a):
    LOG["lr"]._rev = True; LOG["c"], LOG["new"] = c, a
    return orig_rev(self, c, a)
world1.World1.revise = rev
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
print(json.dumps({"seed": seed, "cls": cls.__name__, "c_star": LOG["c"], "new": LOG["new"], "rev_new": o["revision"]["changed_new_rule_acc"]}))
for e in LOG["checks"]:
    print(json.dumps(e, default=float))
for e in LOG["rev"]:
    print(json.dumps({"rev_ep": e}))

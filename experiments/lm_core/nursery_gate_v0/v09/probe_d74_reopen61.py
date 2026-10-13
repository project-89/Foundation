#!/usr/bin/env python3
"""D63 (dev diagnosis on SPENT v0.11 registered seed 61, disclosed): how did A cue 3's mature memory get reopened during
B training (V011d)? Every B-phase episode whose peek-routed register is cue 3's register, or that changes its state."""
import json, sys, collections
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v011_dev as V11
import learners_v012_dev as V12
import learners_v092 as L2
from world1 import make_bandit_world
G = GR.G
seed, CUE = int(sys.argv[1]), int(sys.argv[2])
org, lr0 = GR.build(GR.CAND, "native", seed, 0)
lr = getattr(V12, sys.argv[3] if len(sys.argv) > 3 else "V012e").__new__(getattr(V12, sys.argv[3] if len(sys.argv) > 3 else "V012e")); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
world = make_bandit_world(seed); rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
G.train(lr, org, world, world.cues("A"), G.CFG["per_cue"], rng, rr, False)
regs = lr._regs(org); erng = np.random.default_rng([5, seed])
n, m = world.present(CUE, erng, 24); live = np.flatnonzero(lr.carved & lr.committed)
own = collections.Counter(int(live[int(np.argmax([lr.key_match(org, n[i:i+1], m[i:i+1], regs[w]) for w in live]))]) for i in range(24))
R = own.most_common(1)[0][0]
print(json.dumps({"seed": seed, "cue": CUE, "rule": int(world.rule[CUE]), "owner_after_A": R, "owner_share": own[R], "mem": lr.mem_action.get(R),
                  "n_acc": int(lr.n_acc[R]), "c_trials": lr.c_trials.get(R, 0), "c_fails": lr.c_fails.get(R, 0), "iv": round(float(getattr(lr, "iv", {}).get(R, -1)), 1),
                  "A_per_cue": {int(k): round(v, 3) for k, v in G.evaluate(lr, org, world, "A", 0)[1].items()}}))
orig = getattr(V12, sys.argv[3] if len(sys.argv) > 3 else "V012e").episode
def ep(self, org_, cue_idx, cue, mask, world_, reward_fn):
    w_pre, _ = L2.TwoSystemV092.address(self, org_, cue, mask, self._regs(org_)); km = self._last_match
    before = (bool(self.committed[R]), bool(self.carved[R]), self.mem_action.get(R), round(self.cus.get(R, 0.0), 2) if hasattr(self, "cus") else None)
    cnt0 = {k: int(getattr(self, k, 0) or 0) for k in ("cusum_reopens", "superseded", "merged", "eliminations", "surprise_supersedes", "other_success_grants", "retired")}
    a, r = orig(self, org_, cue_idx, cue, mask, world_, reward_fn)
    after = (bool(self.committed[R]), bool(self.carved[R]), self.mem_action.get(R), round(self.cus.get(R, 0.0), 2) if hasattr(self, "cus") else None)
    cnt1 = {k: int(getattr(self, k, 0) or 0) for k in cnt0}
    if w_pre == R or before != after:
        print(json.dumps({"t": self.clock, "cue": int(cue_idx), "rule": int(world_.rule[cue_idx]), "w_pre": int(w_pre), "km": round(km, 3),
                          "floor": round(float(self._evidence_match_floor(R)), 3), "a": a, "r": int(r), "before": before, "after": after,
                          "eps_run": round(float(getattr(self, "eps_run", {}).get(R, -1)), 3), "events": {k: cnt1[k] - cnt0[k] for k in cnt0 if cnt1[k] != cnt0[k]}}))
    return a, r
getattr(V12, sys.argv[3] if len(sys.argv) > 3 else "V012e").episode = ep
G.train(lr, org, world, world.cues("B"), G.CFG["per_cue"], rng, rr, False)
print(json.dumps({"A_per_cue_after_B": {int(k): round(v, 3) for k, v in G.evaluate(lr, org, world, "A", 0)[1].items()}}))

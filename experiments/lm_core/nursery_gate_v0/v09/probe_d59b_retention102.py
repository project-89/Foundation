#!/usr/bin/env python3
"""D47b (dev diagnosis, V010z seed given): (1) every merge at commit -- which stimulus each register actually holds (best
key match to the world's clean cue codes), remembered action, key overlap, key ages; (2) at the A test after B: per A cue,
the dense answer, the best committed register (its stimulus, action, match) and the final answer."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v011_dev as V11
import learners_v091 as L91
G = GR.G
seed = int(sys.argv[1])
TR = {"merges": [], "phase": "A"}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V11.V011c.__new__(V11.V011c); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build
def stim(lr, org, world, w):
    regs = lr._regs(org)
    s = [lr.key_match(org, world.cue_codes[c][None], np.ones((1, 16), bool), regs[w]) for c in range(len(world.cue_codes))]
    return int(np.argmax(s)), round(float(max(s)), 3)
orig_ep = V11.V011c.episode
def ep(self, org, cue_idx, cue, mask, world, reward_fn):
    TR["ctx"] = (org, world, cue_idx); return orig_ep(self, org, cue_idx, cue, mask, world, reward_fn)
V11.V011c.episode = ep
orig_free = V11.V011c._free_register
def free(self, org, v):
    org_, world, cue_idx = TR["ctx"]; w = self._last_w; regs = self._regs(org)
    TR["merges"].append({"phase": TR["phase"], "cue": int(cue_idx), "w": int(w), "v": int(v), "act": self.mem_action.get(v), "ov": round(V._key_overlap(org, regs, w, v), 3),
                         "n_w": int(self.n_acc[w]), "n_v": int(self.n_acc[v]), "stim_w": stim(self, org, world, w), "stim_v": stim(self, org, world, v)})
    return orig_free(self, org, v)
V11.V011c._free_register = free
orig_train = G.train
def tr(learner, org, world, cues, *a, **k):
    TR["phase"] = "B" if set(cues) == set(world.cues("B")) else TR["phase"]
    out = orig_train(learner, org, world, cues, *a, **k)
    if TR["phase"] == "B": TR["trainedB"] = True
    return out
G.train = tr
orig_eval = G.evaluate
def ev(lr, org, world, which, key=0):
    if which == "A" and TR.get("trainedB") and not TR.get("done"):
        TR["done"] = True
        rng = np.random.default_rng([G.EVAL_SEED, key]); dyn = np.random.default_rng([97, seed]); regs = lr._regs(org)
        live = np.flatnonzero(lr.carved & lr.committed)
        print(json.dumps({"registers": {int(w): {"stim": stim(lr, org, world, w), "act": lr.mem_action.get(int(w)), "n": int(lr.n_acc[w])} for w in live}}))
        for c in world.cues("A"):
            n, m = world.present(c, rng, G.EVAL_REPS); t = int(world.rule[c]); row = {"cue": int(c), "rule": t, "dense": 0, "final": 0, "best": {}}
            for i in range(n.shape[0]):
                c1, m1 = n[i:i + 1], m[i:i + 1]
                row["dense"] += int(L91.TwoSystemV091.respond(lr, org, None, c1, m1, world, rng=dyn)[0] == t)
                row["final"] += int(lr.respond(org, None, c1, m1, world, rng=dyn)[0] == t)
                km = np.array([lr.key_match(org, c1, m1, regs[w]) for w in live]); w = int(live[int(km.argmax())])
                row["best"][w] = row["best"].get(w, 0) + 1
            print(json.dumps(row))
    return orig_eval(lr, org, world, which, key)
G.evaluate = ev
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
for mg in TR["merges"]:
    print(json.dumps(mg))
print(json.dumps({"A_after_B": o["A_after_B"], "B": o["B_after_B"], "rev_new": o["revision"]["changed_new_rule_acc"]}))

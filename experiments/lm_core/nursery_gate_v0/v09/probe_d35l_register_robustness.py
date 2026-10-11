#!/usr/bin/env python3
"""D35l (dev diagnosis): after R5 revision (V010i), is the residual error ROUTING or the REGISTER? For the changed cue's
test presentations (EVAL seed, 24 reps): (a) the routed read (respond); (b) the authority register FORCED to answer every
presentation (organ off, register engaged); (c) the dense organ forced (gated read with T_dense). Seeds 101, 103."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v08 as LV
from learners_2s import organ_off
from organism_w1 import L, init_state, langevin
import world1
G = GR.G
seed = int(sys.argv[1])
TR = {}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010i.__new__(V.V010i); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"], TR["org"] = lr, org
    return org, lr
G.build = build
orig_rev = world1.World1.revise
def rev(self, c, a):
    TR["c"], TR["new"], TR["w2"] = c, a, None
    out = orig_rev(self, c, a); TR["w2"] = out
    return out
world1.World1.revise = rev
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
lr, org, c, new = TR["lr"], TR["org"], TR["c"], TR["new"]
w2 = TR["w2"]; codes = w2.action_codes; old = int(G.make_bandit_world(seed).rule[c])
rng = np.random.default_rng([G.EVAL_SEED, 0]); cue, mask = w2.present(c, rng, G.EVAL_REPS)
routed = lr.respond(org, c, cue, mask, w2, rng=np.random.default_rng(3))
auth = sorted(int(x) for x in getattr(lr, "authority", set())); regs = lr._regs(org)
out = {"seed": seed, "c": c, "old": old, "new": new, "authority": auth, "binds": [w for _, w in getattr(lr, "id_bind_vec", [])],
       "routed_new": float(np.mean(routed == new)), "routed_old": float(np.mean(routed == old))}
for w in auth:
    ans = []
    for i in range(cue.shape[0]):
        with organ_off(org):
            fin, _ = langevin(init_state(np.random.default_rng([7, i]), 1, org.N), org, np.random.default_rng([8, i]), org.phys.query_steps, cue[i:i+1], mask[i:i+1], mu_extra=lr.engage(org, regs, w))
        ans.append(int(LV._mouth_scores(fin, codes).argmax(1)[0]))
    ans = np.array(ans)
    km = [lr.key_match(org, cue[i:i+1], mask[i:i+1], regs[w]) for i in range(cue.shape[0])]
    out[f"forced_reg{w}"] = {"new": float(np.mean(ans == new)), "old": float(np.mean(ans == old)), "committed": bool(lr.committed[w]), "keymatch_mean": round(float(np.mean(km)), 3)}
lr.read_policy = "organ_gated"
dense = V.L2.TwoSystemV092.respond(lr, org, c, cue, mask, w2, rng=np.random.default_rng(4))
out["dense_v092_read_new"] = float(np.mean(dense == new)); out["dense_v092_read_old"] = float(np.mean(dense == old))
out["rev"] = {k: o["revision"][k] for k in ("changed_new_rule_acc", "old_rule_after_delay_restore")}
print(json.dumps(out))

#!/usr/bin/env python3
"""D46 (dev diagnosis, R4): who answers the B cues at the B test (V010y)? For each B presentation: the dense-organ answer,
the best committed register (key match, remembered action, authority) and its B-settle integrated answer, and the final
answer. Also register occupancy, archive composition and prototype counts."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v091 as L91
G = GR.G
seed = int(sys.argv[1])
TR = {}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010z2.__new__(V.V010z2); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build

def reg_int(lr, org, c1, m1, regs, w, codes, rng):
    B = lr.reps
    with V.organ_off(org):
        fin, _ = V.langevin(V.init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(c1, B, 0), np.repeat(m1, B, 0), mu_extra=lr.engage(org, regs, w))
    return int(V.LV._mouth_scores(fin, codes).mean(0).argmax())

def diag(lr, org, world):
    rng = np.random.default_rng([G.EVAL_SEED, 1]); dyn = np.random.default_rng([98, seed])
    codes = world.action_codes; regs = lr._regs(org)
    live = np.flatnonzero(lr.carved & lr.committed)
    A, Bc = set(world.cues("A")), list(world.cues("B"))
    arch = [e for e in lr.archive]
    print(json.dumps({"seed": seed, "carved": int(lr.carved.sum()), "committed": int(lr.committed.sum()), "regs": len(lr.carved),
                      "archive": len(arch), "protos": len(lr.P_sum), "id_protos": len(getattr(lr, "I_sum", [])),
                      "auth": sorted(int(w) for w in getattr(lr, "authority", set())), "mem": {int(k): int(v) for k, v in getattr(lr, "mem_action", {}).items()},
                      "theta_fam": round(float(lr.theta_fam), 3)}))
    for c in Bc:
        n, m = world.present(c, rng, G.EVAL_REPS)
        t = int(world.rule[c]); agg = {"cue": int(c), "rule": t, "dense": 0, "cover": 0, "reg_ok": 0, "final": 0, "fam": 0, "best_regs": {}}
        for i in range(n.shape[0]):
            c1, m1 = n[i:i + 1], m[i:i + 1]
            u = L91.unit_obs(c1[0], m1[0])
            agg["fam"] += int(float(np.abs(lr.P_unit.conj() @ u).max()) >= lr.theta_fam)
            agg["dense"] += int(L91.TwoSystemV091.respond(lr, org, None, c1, m1, world, rng=dyn)[0] == t)
            if live.size:
                km = np.array([lr.key_match(org, c1, m1, regs[w]) for w in live]); w = int(live[int(km.argmax())])
                if km.max() >= lr.theta_new:
                    agg["cover"] += 1; agg["reg_ok"] += int(reg_int(lr, org, c1, m1, regs, w, codes, dyn) == t)
                    agg["best_regs"][w] = agg["best_regs"].get(w, 0) + 1
            agg["final"] += int(lr.respond(org, None, c1, m1, world, rng=dyn)[0] == t)
        print(json.dumps(agg))

orig_eval = G.evaluate
def ev(learner, org, world, which, key=0):
    if which == "B" and key == 1 and TR.get("trainedB") and not TR.get("done"):
        TR["done"] = True; diag(learner, org, world)
    return orig_eval(learner, org, world, which, key)
G.evaluate = ev
orig_train = G.train
def tr(learner, org, world, cues, *a, **k):
    out = orig_train(learner, org, world, cues, *a, **k)
    if set(cues) == set(world.cues("B")):
        TR["trainedB"] = True
    return out
G.train = tr
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
print(json.dumps({"B_after_B": o["B_after_B"], "A_after_B": o["A_after_B"]}))

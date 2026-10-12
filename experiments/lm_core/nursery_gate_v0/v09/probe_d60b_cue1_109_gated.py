#!/usr/bin/env python3
"""D59d: per-presentation read path of an unchanged cue (seed 109, cue 1) before and after revising c* = cue 5 (V011c)."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v011_dev as V11
import learners_v091 as L91
from world1 import make_bandit_world
G = GR.G
seed, CUE = 109, 1
org, lr0 = GR.build(GR.CAND, "native", seed, 0)
lr = V11.V011d.__new__(V11.V011d); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
world = make_bandit_world(seed); rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
G.train(lr, org, world, world.cues("A"), G.CFG["per_cue"], rng, rr, False)
G.train(lr, org, world, world.cues("B"), G.CFG["per_cue"], rng, rr, False)
def paths(w_, tag):
    erng = np.random.default_rng([G.EVAL_SEED, 0]); dyn = np.random.default_rng([97, 1])
    pres = {c: w_.present(c, erng, G.EVAL_REPS) for c in w_.cues("A")}
    n, m = pres[CUE]; regs = lr._regs(org); codes = w_.action_codes
    live = np.flatnonzero(lr.carved & lr.committed); auth = getattr(lr, "authority", set())
    rows = []
    for i in range(n.shape[0]):
        c1, m1 = n[i:i + 1], m[i:i + 1]; u = L91.unit_obs(c1[0], m1[0])
        fam = float(np.abs(lr.P_unit.conj() @ u).max()) >= lr.theta_fam
        km = np.array([lr.key_match(org, c1, m1, regs[w]) for w in live]); w = int(live[int(km.argmax())])
        with V.organ_off(org):
            fin, _ = V.langevin(V.init_state(dyn, lr.reps, org.N), org, dyn, org.phys.query_steps, np.repeat(c1, lr.reps, 0), np.repeat(m1, lr.reps, 0), mu_extra=lr.engage(org, regs, w))
        reg_ans = int(V.LV._mouth_scores(fin, codes).mean(0).argmax())
        dense = int(L91.TwoSystemV091.respond(lr, org, None, c1, m1, w_, rng=dyn)[0])
        base = int(V.V010y.respond(lr, org, None, c1, m1, w_, rng=dyn)[0])
        final = int(lr.respond(org, None, c1, m1, w_, rng=dyn)[0])
        rows.append({"fam": fam, "w": w, "auth": w in auth, "km": round(float(km.max()), 3), "thj": round(float(V.theta_join(int(lr.n_acc[w]))), 3),
                     "reg": reg_ans, "dense": dense, "base": base, "final": final})
    t = int(w_.rule[CUE])
    print(json.dumps({"tag": tag, "rule": t, "final_ok": sum(r["final"] == t for r in rows), "dense_ok": sum(r["dense"] == t for r in rows),
                      "reg_ok": sum(r["reg"] == t for r in rows), "base_ok": sum(r["base"] == t for r in rows),
                      "fam": sum(r["fam"] for r in rows), "w": sorted({r["w"] for r in rows}), "auth_hits": sum(r["auth"] for r in rows),
                      "fam_read_applies": sum(r["fam"] and not r["auth"] and r["km"] >= r["thj"] for r in rows)}, default=int))
    return rows
r0 = paths(world, "before")
crng = np.random.default_rng([seed, 9]); c_star = int(crng.choice(world.cues("A"))); new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
w2 = world.revise(c_star, new_a)
for k in range(G.REVISE_EPISODES):
    n, m = w2.present(c_star, rng, 1); lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
r1 = paths(w2, "after")
for a, b in zip(r0, r1):
    if a["final"] != b["final"]:
        print("changed", json.dumps({k: (a[k], b[k]) for k in a}, default=lambda x: x.item() if hasattr(x, "item") else str(x)))

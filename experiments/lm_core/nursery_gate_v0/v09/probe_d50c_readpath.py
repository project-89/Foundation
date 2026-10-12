#!/usr/bin/env python3
"""D41b (dev diagnosis): READ-PATH trace of the revised cue at the post-revision test (V010u). For each test presentation
of c*: best key-matched register (match, committed, authority, remembered action, what it says), each authority
register's match and answer, the dense-organ answer, the identity-bind check, and the final answer."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v010_dev as V
import learners_v091 as L91
import world1
G = GR.G
seed = int(sys.argv[1])
TR = {}
def build(arm, role, s, tag):
    org, lr0 = GR.build(GR.CAND, role, s, tag)
    lr = V.V010z3.__new__(V.V010z3); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); TR["lr"] = lr
    return org, lr
G.build = build
orig_rev = world1.World1.revise
def rev(self, c, a):
    TR["c"], TR["new"], TR["old"] = c, a, int(self.rule[c])
    return orig_rev(self, c, a)
world1.World1.revise = rev

def reg_says(lr, org, c1, m1, regs, w, codes, rng):
    with V.organ_off(org):
        fin, _ = V.langevin(V.init_state(rng, 1, org.N), org, rng, org.phys.query_steps, c1, m1, mu_extra=lr.engage(org, regs, w))
    return int(V.LV._mouth_scores(fin, codes).argmax(1)[0])

def diag(lr, org, world, c_star):
    rng = np.random.default_rng([G.EVAL_SEED, 0]); dyn = np.random.default_rng([99, seed])
    pres = {}
    for c in world.cues("A"):
        n, m = world.present(c, rng, G.EVAL_REPS); pres[c] = (n, m)
    n, m = pres[c_star]; codes = world.action_codes; regs = lr._regs(org); carved = np.flatnonzero(lr.carved)
    auth = sorted(getattr(lr, "authority", set())); binds = getattr(lr, "id_bind_vec", [])
    U, th = lr._id_unit()
    print(json.dumps({"seed": seed, "c": c_star, "old": TR["old"], "new": TR["new"], "theta_new": round(lr.theta_new, 3), "theta_fam": round(lr.theta_fam, 3),
                      "auth": [(int(w), lr.auth_action.get(w), bool(lr.committed[w])) for w in auth], "binds": [int(w) for _, w in binds], "id_th": None if th is None else round(float(th), 3)}))
    for i in range(n.shape[0]):
        c1, m1 = n[i:i + 1], m[i:i + 1]
        km = np.array([lr.key_match(org, c1, m1, regs[w]) for w in carved])
        order = np.argsort(-km); wb = int(carved[order[0]])
        u = L91.unit_obs(c1[0], m1[0])
        bsim = [round(float(abs(np.vdot(v, u))), 3) for v, w in binds]
        idmax = None if U is None else round(float(np.abs(U.conj() @ u).max()), 3)
        cue_fam = float(np.abs(lr.P_unit.conj() @ u).max()) >= lr.theta_fam
        row = {"i": i, "fam": bool(cue_fam), "best": wb, "km": round(float(km[order[0]]), 3), "km2": round(float(km[order[1]]), 3) if len(order) > 1 else None,
               "best_comm": bool(lr.committed[wb]), "best_auth": wb in auth, "best_mem": lr.mem_action.get(wb), "best_says": reg_says(lr, org, c1, m1, regs, wb, codes, dyn),
               "auth_km": {int(w): round(float(lr.key_match(org, c1, m1, regs[w])), 3) for w in auth},
               "dense": int(L91.TwoSystemV091.respond(lr, org, None, c1, m1, world, rng=dyn)[0]),
               "bind_sims": bsim, "id_max": idmax, "final": int(lr.respond(org, None, c1, m1, world, rng=dyn)[0])}
        print(json.dumps(row))

orig_eval = G.evaluate
def ev(learner, org, world, which, key=0):
    if TR.get("c") is not None and which == "A" and not TR.get("done"):
        TR["done"] = True; diag(learner, org, world, TR["c"])
    return orig_eval(learner, org, world, which, key)
G.evaluate = ev
o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"])
print(json.dumps({"rev_new": o["revision"]["changed_new_rule_acc"]}))

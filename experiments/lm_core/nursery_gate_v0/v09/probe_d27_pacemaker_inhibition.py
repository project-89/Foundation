#!/usr/bin/env python3
"""D27 (dev, physics track): PACEMAKER + STRONG INHIBITION of non-engaged memories, in wake AND sleep. D24b: the global
pacemaker field drives quenched registers (amplitude ~eps/|mu|) so their keys superpose onto recall; quench 40 in replay
fixes the offsets (eps 10: true absolute recall 0.394 -> 0.864). D24 eps 10 also broke WAKE learning (G2 0.375), plausibly
the same superposition. Train the v0.9.2 organism (G2, dev seed 101) with pacemaker eps and lr.quench = 40 (every quench:
non-engaged registers in wake, the hidden layer in sleep and reads); then (1) G2 held-out, (2) TRUE absolute recall of
reactivated registers (others quenched 40), (3) the rule organ built ONLY from reactivated registers (two-stage replay:
recall, then hold the recalled pattern and nudge the output; archived and TRUE labels; equal votes; CGP soft exact rho*)."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state  # noqa: E402
G = GR.G
eps, Qn = float(sys.argv[1]), float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 101
world = G.make_factor_world(seed, "G2"); codes = world.action_codes; cc = world.cue_codes
org, lr = GR.build(GR.CAND, "native", seed, 60); org.pacemaker_eps = eps; lr.quench = Qn
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
pickle.dump((org, lr), open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm{eps}_q{Qn}_G2_{seed}.pkl"), "wb"))
te = G.evaluate(lr, org, world, "test", 1)[0]
regs = lr._regs(org); ph = org.phys; sup = np.abs(T3.ideal_T(world, 1.0)) > 0
cands = [w for w in np.flatnonzero(lr.carved) if lr.n_acc[w] >= 2]
T0 = org.T; org.T = np.zeros_like(T0)
tr, drives, info = [], {"archived": [], "true": []}, []
try:
    for w in cands:
        owner = lr.owner.get(int(w), -1); acts = [e["action"] for e in lr.archive if e["reg"] == w]
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        r0 = np.random.default_rng([seed, 98, int(w)])
        free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
        _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
        m_ = np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0); mask = np.abs(m_) > 0.5
        if owner >= 0:
            tr.append(float(np.real(np.exp(1j * (np.angle(m_) - cc[owner])).mean())))
        for lab, a in (("archived", int(np.bincount(acts).argmax()) if acts else None), ("true", int(world.rule[owner]) if owner >= 0 else None)):
            if a is None or mask.sum() < 2:
                continue
            drives[lab].append(L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 4))
        info.append({"reg": int(w), "owner": owner, "n_acc": int(lr.n_acc[w]), "archived": (int(np.bincount(acts).argmax()) if acts else None), "true": int(world.rule[owner]) if owner >= 0 else None})
finally:
    org.T = T0
out = {"eps": eps, "quench": Qn, "seed": seed, "G2_test": round(te, 3), "TRUE_abs_recall": round(float(np.mean(tr)), 3) if tr else None,
       "TRUE_abs_min": round(float(np.min(tr)), 3) if tr else None, "label_errors": sum(1 for r in info if r["archived"] is not None and r["true"] is not None and r["archived"] != r["true"]), "n_regs": len(info)}
for lab, X in drives.items():
    if len(X) >= 2:
        T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
        ro, arb = D18.reads(lr, org, world, T)
        out[f"register_organ_{lab}"] = {"n": len(X), "rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
ro, arb = D18.reads(lr, org, world, lr.T_rule)
out["prototype_table_run"] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3)}
print(json.dumps(out), flush=True)

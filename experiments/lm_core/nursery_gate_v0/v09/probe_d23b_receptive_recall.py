#!/usr/bin/env python3
"""D23b (dev, physics track): register recall with RECEPTIVE sensory units. D23: with supercritical sensory units
(mu_io = 1, |w_P| ~ 1.46) a 2-unit register barely sets their phases (per-site coherence 0.06-0.54). Here, during the
recall settle, sensory units are made subcritical (mu_extra -dq on P, dq in {0, 1.5, 3}): with no input they are quiet,
so their phase is set by what drives them -- the engaged register (sleep-time sensory gating). Same trained organism
(v0.9.2 learner, G2, dev seed 101); committed and well-carved registers; outputs nudged to the register's action
(absolute anchor) vs free. Reported: absolute and relative agreement with the owner cue, per-site coherence, |w_P|."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v08 as LV
from organism_w1 import L, P, init_state, langevin
G = GR.G
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
world = G.make_factor_world(seed, "G2")
org, lr = GR.build(GR.CAND, "native", seed, 60)
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
regs = lr._regs(org); codes = world.action_codes; ph = org.phys
summary = {}
for w in np.flatnonzero(lr.carved):
    owner = lr.owner.get(int(w), -1)
    acts = [e["action"] for e in lr.archive if e["reg"] == w]
    if owner < 0:
        continue
    a = int(np.bincount(acts).argmax()) if acts else int(world.rule[owner])
    T0 = org.T; org.T = np.zeros_like(T0)
    try:
        for dq in (0.0, 1.5, 3.0):
            q = lr.engage(org, regs, w).copy(); q[P] -= dq
            for name, nudge in (("anchored", lr.nu), ("free", 0.0)):
                B = 8; r0 = np.random.default_rng([seed, 77, int(w)])
                tgt = np.repeat(codes[a][None], B, 0)
                free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
                _, s = langevin(free, org, r0, LV._STEPS, None, None, tgt if nudge else None, nudge, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
                wP = s[..., P].reshape(-1, 16)
                d = np.exp(1j * (np.angle(wP) - world.cue_codes[owner][None])).mean(0)
                summary.setdefault((dq, name), []).append((float(np.abs(d.mean())), float(np.abs(d).mean()), float(np.abs(wP).mean()), bool(lr.committed[w]), int(lr.n_acc[w])))
    finally:
        org.T = T0
for (dq, name), v in sorted(summary.items()):
    v = np.array([x[:3] for x in v]); com = np.array([x[3] for x in summary[(dq, name)]])
    print(json.dumps({"sensory_quench": dq, "mode": name, "n_regs": len(v), "abs_mean": round(float(v[:, 0].mean()), 3), "abs_committed": round(float(v[com, 0].mean()), 3) if com.any() else None,
                      "rel_mean": round(float(v[:, 1].mean()), 3), "rel_committed": round(float(v[com, 1].mean()), 3) if com.any() else None, "amp_P": round(float(v[:, 2].mean()), 3)}), flush=True)

#!/usr/bin/env python3
"""D23d (dev, physics track): REACTIVATION. D23c: register keys store their cue at 0.96-0.998 (relative), but recall
settles reach only ~0.33: the engaged register's hidden units are subcritical (mu_h = -0.2) and nothing drives them
without a cue. Here the engaged register's hidden units are BOOSTED (mu_extra +b on its units: self-sustained
oscillation), sensory units made receptive (-s), outputs nudged to the register's action (absolute anchor) or free.
Grid b in {0, 1.5, 3}, s in {0, 1.5, 3}. Uses the pickled trained organism of D23c. Reports relative and absolute
agreement of the recalled sensory phases with the owner cue (well-carved registers: n_acc >= 12)."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import learners_v08 as LV
from organism_w1 import P, init_state, langevin
G = GR.G
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; ph = org.phys
good = [w for w in np.flatnonzero(lr.carved) if lr.owner.get(int(w), -1) >= 0 and lr.n_acc[w] >= 12]
T0 = org.T; org.T = np.zeros_like(T0)
res = {}
for b in (0.0, 1.5, 3.0):
    for s_ in (0.0, 1.5, 3.0):
        for name, nudge in (("anchored", lr.nu), ("free", 0.0)):
            ab, rel, coh = [], [], []
            for w in good:
                owner = lr.owner[int(w)]
                acts = [e["action"] for e in lr.archive if e["reg"] == w]
                a = int(np.bincount(acts).argmax()) if acts else int(world.rule[owner])
                q = lr.engage(org, regs, w).copy(); q[regs[w]] += b; q[P] -= s_
                B = 8; r0 = np.random.default_rng([seed, 78, int(w)])
                tgt = np.repeat(codes[a][None], B, 0)
                free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
                _, smp = langevin(free, org, r0, LV._STEPS, None, None, tgt if nudge else None, nudge, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
                wP = smp[..., P].reshape(-1, 16)
                d = np.exp(1j * (np.angle(wP) - world.cue_codes[owner][None]))
                ab.append(float(np.abs(d.mean(0).mean())))
                rel.append(float(np.mean(np.abs(d.mean(1)))))                       # per-sample best global rotation
                coh.append(float(np.abs(np.exp(1j * np.angle(wP)).mean(0)).mean()))
            res[(b, s_, name)] = (np.mean(ab), np.mean(rel), np.mean(coh))
            print(json.dumps({"boost": b, "sensory_quench": s_, "mode": name, "n": len(good), "abs": round(float(np.mean(ab)), 3),
                              "rel_per_sample": round(float(np.mean(rel)), 3), "site_coherence_across_samples": round(float(np.mean(coh)), 3)}), flush=True)
org.T = T0

#!/usr/bin/env python3
"""D24 (dev, physics track): PACEMAKER. Train the v0.9.2 organism (G2, dev seed 101) with a phase-0 reference field eps
on hidden units in wake and sleep (pacemaker.py); then (1) G2 held-out (does the field disturb learning?), (2) register
key ABSOLUTE quality |mean_j e^{i(-arg K_hj - cue_j)}| (no rotation) vs relative, (3) reactivation (boost +3, sensory
-1.5, field on, no cue) ABSOLUTE recall vs the owner cue. Pickles the trained organism."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import pacemaker as PM
import learners_v08 as LV
PM.install()
from organism_w1 import P, init_state  # noqa: E402
import organism_w1 as ow  # noqa: E402
G = GR.G
eps = float(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 101
world = G.make_factor_world(seed, "G2")
org, lr = GR.build(GR.CAND, "native", seed, 60); org.pacemaker_eps = eps
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
pickle.dump((org, lr), open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm{eps}_G2_{seed}.pkl"), "wb"))
te = G.evaluate(lr, org, world, "test", 1)[0]
regs = lr._regs(org); cc = world.cue_codes; ph = org.phys
good = [w for w in np.flatnonzero(lr.carved) if lr.owner.get(int(w), -1) >= 0 and lr.n_acc[w] >= 12]
key_abs, key_rel, rec, true_abs = [], [], [], []
T0 = org.T; org.T = np.zeros_like(T0)
for w in good:
    owner = lr.owner[int(w)]; K = org.C[np.ix_(regs[w], np.arange(16))]
    d = np.exp(1j * (-np.angle(K) - cc[owner][None]))
    key_abs.append(float(np.abs(d.mean(1)).mean() if False else np.mean(np.real(d.mean(1)))))   # absolute: cos of mean offset
    key_rel.append(float(np.abs(d.mean(1)).mean()))
    q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
    B = 8; r0 = np.random.default_rng([seed, 81, int(w)])
    free, _ = PM.langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
    _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
    wP = smp[..., P].reshape(-1, 16)
    rec.append(float(np.abs(np.exp(1j * (np.angle(wP) - cc[owner][None])).mean(0)).mean()))
    off = np.exp(1j * (np.angle(np.exp(1j * np.angle(wP)).mean(0)) - cc[owner])).mean()      # mean recalled-vs-cue offset
    true_abs.append(float(np.real(off)))                                                       # TRUE absolute: Re (offset ~ 0)
org.T = T0
print(json.dumps({"eps": eps, "seed": seed, "G2_test": round(te, 3), "n_regs": len(good), "key_abs_cos": round(float(np.mean(key_abs)), 3),
                  "key_rel": round(float(np.mean(key_rel)), 3), "recall_abs": round(float(np.mean(rec)), 3), "recall_abs_min": round(float(np.min(rec)), 3) if rec else None, "recall_stable": round(float(np.mean(rec)), 3), "TRUE_absolute_recall_Re": round(float(np.mean(true_abs)), 3), "TRUE_abs_min": round(float(np.min(true_abs)), 3) if true_abs else None}), flush=True)

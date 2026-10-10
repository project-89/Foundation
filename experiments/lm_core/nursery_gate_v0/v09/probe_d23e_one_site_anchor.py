#!/usr/bin/env python3
"""D23e (dev, physics track): does ONE absolute phase reference fix the recall gauge? D23d: boosted reactivation recalls
the cue pattern per sample at 0.94 (relative) but its global phase drifts (absolute ~0.32). Pin ONE sensory site j to the
owner cue's true phase (instrumentation stand-in for a pacemaker unit present in wake and sleep) and measure ABSOLUTE
recall on the other 15 sites (boost 3, sensory quench 1.5; pickled D23c organism). Sites j = 0, 5, 10."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import learners_v08 as LV
from organism_w1 import P, init_state, langevin
G = GR.G
seed = 101
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); ph = org.phys
good = [w for w in np.flatnonzero(lr.carved) if lr.owner.get(int(w), -1) >= 0 and lr.n_acc[w] >= 12]
T0 = org.T; org.T = np.zeros_like(T0)
for j in (None, 0, 5, 10):
    ab = []
    for w in good:
        owner = lr.owner[int(w)]; cue = world.cue_codes[owner]
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        B = 8; r0 = np.random.default_rng([seed, 79, int(w)])
        if j is None:
            c, m = None, None
        else:
            c = np.repeat(cue[None], B, 0); m = np.zeros((B, 16), bool); m[:, j] = True
        free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, c, m, mu_extra=q)
        _, smp = langevin(free, org, r0, LV._STEPS, c, m, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
        wP = smp[..., P].reshape(-1, 16)
        others = [k for k in range(16) if k != j]
        d = np.exp(1j * (np.angle(wP[:, others]) - cue[None, others]))
        ab.append(float(np.abs(d.mean(0)).mean()))                       # per-site absolute coherence with the cue
    print(json.dumps({"anchor_site": j, "n": len(good), "absolute_recall_other_sites": round(float(np.mean(ab)), 3), "min": round(float(np.min(ab)), 3)}), flush=True)
org.T = T0

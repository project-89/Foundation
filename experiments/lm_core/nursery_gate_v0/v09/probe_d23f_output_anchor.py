#!/usr/bin/env python3
"""D23f (dev, physics track): can the OUTPUT (absolute action code) be the phase reference? Reactivated register
(boost 3, sensory quench 1.5), no cue, outputs nudged to the register's action with nu in {1, 4, 16, 64}; absolute
recall of all 16 sensory sites vs the owner cue (pickled D23c organism). Also the H-L vs P-H coupling magnitudes of
each register (does the register's output coupling carry its action strongly enough to anchor?)."""
import json, os, pickle
import numpy as np
import gate_v092 as GR
import learners_v08 as LV
from organism_w1 import L, P, init_state, langevin
G = GR.G
seed = 101
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); ph = org.phys; codes = world.action_codes
good = [w for w in np.flatnonzero(lr.carved) if lr.owner.get(int(w), -1) >= 0 and lr.n_acc[w] >= 12]
IDX = np.arange(org.N); hl = [float(np.abs(org.C[np.ix_(regs[w], IDX[L])]).mean()) for w in good]; ph_ = [float(np.abs(org.C[np.ix_(regs[w], IDX[P])]).mean()) for w in good]
print(json.dumps({"mean|C_HL|": round(np.mean(hl), 4), "mean|C_HP|": round(np.mean(ph_), 4)}), flush=True)
T0 = org.T; org.T = np.zeros_like(T0)
for nu in (1.0, 4.0, 16.0, 64.0):
    ab = []
    for w in good:
        owner = lr.owner[int(w)]; cue = world.cue_codes[owner]
        acts = [e["action"] for e in lr.archive if e["reg"] == w]
        a = int(np.bincount(acts).argmax()) if acts else int(world.rule[owner])
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        B = 8; r0 = np.random.default_rng([seed, 80, int(w)])
        tgt = np.repeat(codes[a][None], B, 0)
        free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, tgt, nu, mu_extra=q)
        _, smp = langevin(free, org, r0, LV._STEPS, None, None, tgt, nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
        wP = smp[..., P].reshape(-1, 16)
        ab.append(float(np.abs(np.exp(1j * (np.angle(wP) - cue[None])).mean(0)).mean()))
    print(json.dumps({"output_nudge": nu, "absolute_recall": round(float(np.mean(ab)), 3), "min": round(float(np.min(ab)), 3)}), flush=True)
org.T = T0

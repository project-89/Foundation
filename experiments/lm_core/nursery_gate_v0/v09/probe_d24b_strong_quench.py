#!/usr/bin/env python3
"""D24b (dev, physics track): the pacemaker field acts on ALL hidden units, so quenched (non-replayed) registers are
driven to amplitude ~eps/|mu| and their keys superpose onto the recall. Replay the pickled pacemaker organisms (eps 1, 3,
10; G2 seed 101) with the other registers quenched at Q in {4 (default), 40}; TRUE absolute recall Re(mean offset) and
per-register offsets; the drive of the recalled pattern (two-stage, TRUE label) vs the ideal."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state  # noqa: E402
G = GR.G
seed = 101
world = G.make_factor_world(seed, "G2"); codes = world.action_codes; cc = world.cue_codes
sup = np.abs(T3.ideal_T(world, 1.0)) > 0
for eps in (1.0, 3.0, 10.0):
    org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm{eps}_G2_{seed}.pkl"), "rb"))
    regs = lr._regs(org); ph = org.phys
    good = [w for w in np.flatnonzero(lr.carved) if lr.owner.get(int(w), -1) >= 0 and lr.n_acc[w] >= 12]
    T0 = org.T; org.T = np.zeros_like(T0)
    for Q in (4.0, 40.0):
        tr, offs, dv = [], [], []
        for w in good:
            owner = lr.owner[int(w)]
            q = np.zeros(org.N)
            for m, u in enumerate(regs):
                if m != w:
                    q[u] -= Q
            q[regs[w]] += 3.0; q[P] -= 1.5
            r0 = np.random.default_rng([seed, 97, int(w)])
            free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            m_ = np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0)
            off = np.exp(1j * (np.angle(m_) - cc[owner])).mean()
            tr.append(float(np.real(off))); offs.append(round(float(np.degrees(np.angle(off)))))
            if Q == 40.0:
                a = int(world.rule[owner]); mask = np.abs(m_) > 0.5
                x = L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 2)
                z = np.exp(1j * cc[owner]); ideal = np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]
                o = sup & (np.abs(x) > 1e-9 * np.abs(x).max())
                dv.append(round(float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o])))), 3))
        print(json.dumps({"eps": eps, "quench_others": Q, "n": len(good), "TRUE_abs_recall": round(float(np.mean(tr)), 3), "min": round(float(np.min(tr)), 3),
                          "offsets_deg": offs, "drive_vs_ideal": dv}), flush=True)
    org.T = T0

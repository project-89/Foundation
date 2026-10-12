#!/usr/bin/env python3
"""D32b (dev): residual crosstalk test. In replay the pacemaker field (eps 10) holds every quenched register at amplitude
~eps/Q (0.25 at Q 40); 14 registers x 2 units x |C| ~0.3 x 0.25 ~ 2 of crosstalk drive vs ~1 from the engaged register.
Replay the pickled D32 organism (pacemaker-referenced keys) with replay-time inhibition of the other registers Q in
{40, 400}: per-register recall, drive-vs-ideal, committed-register organ."""
import json, os, pickle, sys, types
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state  # noqa: E402
sys.modules.setdefault("__main__", types.ModuleType("__main__"))
G = GR.G
class RefKeys(L2.TwoSystemV092):
    pass
import __main__
__main__.RefKeys = RefKeys
for seed in (101, 102):
    org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_refkeys_G2_{seed}.pkl"), "rb"))
    world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; cc = world.cue_codes; ph = org.phys
    sup = np.abs(T3.ideal_T(world, 1.0)) > 0
    for Q in (40.0, 400.0):
        T0 = org.T; org.T = np.zeros_like(T0); X, rec, dv = [], [], []
        try:
            for w in np.flatnonzero(lr.carved & lr.committed):
                acts = [e["action"] for e in lr.archive if e["reg"] == w]
                if not acts:
                    continue
                a = int(np.bincount(acts).argmax()); owner = lr.owner.get(int(w), -1)
                q = np.zeros(org.N)
                for m, u in enumerate(regs):
                    if m != w:
                        q[u] -= Q
                q[regs[w]] += 3.0; q[P] -= 1.5
                ms = []
                for r in range(4):
                    r0 = np.random.default_rng([seed, 105, int(w), r])
                    free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
                    _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
                    ms.append(np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0))
                m_ = np.mean(ms, axis=0); mask = np.abs(m_) > 0.5
                rec.append(float(np.real(np.exp(1j * (np.angle(m_) - cc[owner])).mean())))
                x = L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 4)
                z = np.exp(1j * cc[owner]); ideal = np.exp(1j * codes[int(world.rule[owner])])[:, None] * np.conj(z[IU] * z[JU])[None, :]
                o = sup & (np.abs(x) > 1e-9 * np.abs(x).max())
                dv.append(float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o]))))); X.append(x)
        finally:
            org.T = T0
        T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
        ro, arb = D18.reads(lr, org, world, T)
        print(json.dumps({"seed": seed, "replay_quench": Q, "n": len(X), "recall_true_abs": round(float(np.mean(rec)), 3), "recall_min": round(float(np.min(rec)), 3),
                          "drive_vs_ideal": round(float(np.mean(dv)), 3), "drive_min": round(float(np.min(dv)), 3),
                          "organ": {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}}), flush=True)

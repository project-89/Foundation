#!/usr/bin/env python3
"""D28 (dev, physics track): register-only rule organ with (a) R independent reactivations averaged per register
(circular mean of the recalled sensory phasors), (b) votes weighted by the register's own recall reliability
(w = r_j r_k with r_j = recall coherence |m_j| of site j). Pickled D27 organism (pacemaker eps 10, quench 40, G2 seed
101). Two-stage drive (hold the recalled pattern, nudge to the ARCHIVED action, K = 4). R in {1, 4, 8}."""
import json, os, pickle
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
seed = 101
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm10.0_q40.0_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; cc = world.cue_codes; ph = org.phys
Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
cands = [w for w in np.flatnonzero(lr.carved) if lr.n_acc[w] >= 2 and any(e["reg"] == w for e in lr.archive)]
T0 = org.T; org.T = np.zeros_like(T0)
recalls = {}
try:
    for w in cands:
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        ms = []
        for r in range(8):
            r0 = np.random.default_rng([seed, 99, int(w), r])
            free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            ms.append(np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0))
        recalls[w] = ms
    out = {}
    for R in (1, 4, 8):
        X, Wt, dv, ta = [], [], [], []
        for w in cands:
            m_ = np.mean(recalls[w][:R], axis=0); r_ = np.abs(m_); mask = r_ > 0.5
            if mask.sum() < 2:
                continue
            acts = [e["action"] for e in lr.archive if e["reg"] == w]; a = int(np.bincount(acts).argmax())
            x = L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w) + 17 * R, 4)
            X.append(x); Wt.append(np.broadcast_to((r_[IU] * r_[JU])[None, :], x.shape).copy())
            owner = lr.owner.get(int(w), -1)
            if owner >= 0:
                ta.append(float(np.real(np.exp(1j * (np.angle(m_) - cc[owner])).mean())))
                z = np.exp(1j * cc[owner]); ideal = np.exp(1j * codes[int(world.rule[owner])])[:, None] * np.conj(z[IU] * z[JU])[None, :]
                o = sup & (np.abs(x) > 1e-9 * np.abs(x).max()); dv.append(float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o])))))
        for wname, weights in (("equal", [np.ones_like(x, dtype=float) for x in X]), ("recall_reliability", Wt)):
            T = L2.cgp_organ(X, weights); nz = np.abs(T) > 0
            ro, arb = D18.reads(lr, org, world, T)
            out[f"R{R}_{wname}"] = {"n": len(X), "rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum()),
                                    "true_abs_recall": round(float(np.mean(ta)), 3), "drive_vs_ideal_mean": round(float(np.mean(dv)), 3), "drive_vs_ideal_min": round(float(np.min(dv)), 3)}
            print(f"R{R}_{wname}", json.dumps(out[f"R{R}_{wname}"]), flush=True)
finally:
    org.T = T0

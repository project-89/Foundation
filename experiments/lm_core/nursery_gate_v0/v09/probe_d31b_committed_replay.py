#!/usr/bin/env python3
"""D31b (dev): the register-only rule organ from COMMITTED registers only (consolidated memories replay; uncommitted,
still-blending registers do not). Pickled D27 organism (pacemaker eps 10, quench 40, G2 seed 101). Two-stage replay
(recall averaged over R = 4 reactivations; hold the recalled pattern; nudge to the archived action; K = 4). Equal votes,
CGP soft exact rho*. Also per-register drive-vs-ideal (instrumentation). Compared with all registers (D28) and the
prototype-table organ."""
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
sup = np.abs(T3.ideal_T(world, 1.0)) > 0
T0 = org.T; org.T = np.zeros_like(T0)
per, X_all, X_com = [], [], []
try:
    for w in np.flatnonzero(lr.carved):
        acts = [e["action"] for e in lr.archive if e["reg"] == w]
        if not acts or lr.n_acc[w] < 2:
            continue
        a = int(np.bincount(acts).argmax())
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        ms = []
        for r in range(4):
            r0 = np.random.default_rng([seed, 103, int(w), r])
            free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            ms.append(np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0))
        m_ = np.mean(ms, axis=0); mask = np.abs(m_) > 0.5
        if mask.sum() < 2:
            continue
        x = L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 4)
        owner = lr.owner.get(int(w), -1)
        z = np.exp(1j * cc[owner]); ideal = np.exp(1j * codes[int(world.rule[owner])])[:, None] * np.conj(z[IU] * z[JU])[None, :]
        o = sup & (np.abs(x) > 1e-9 * np.abs(x).max())
        dv = float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o]))))
        off = np.exp(1j * (np.angle(m_) - cc[owner])).mean()
        per.append({"reg": int(w), "committed": bool(lr.committed[w]), "owner": owner, "action": a, "true": int(world.rule[owner]),
                    "recall_true_abs": round(float(np.real(off)), 3), "offset_deg": round(float(np.degrees(np.angle(off)))), "drive_vs_ideal": round(dv, 3)})
        X_all.append(x)
        if lr.committed[w]:
            X_com.append(x)
finally:
    org.T = T0
for p in per:
    print(json.dumps(p))
res = {}
for name, X in (("all_registers", X_all), ("committed_only", X_com)):
    T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
    ro, arb = D18.reads(lr, org, world, T)
    res[name] = {"n": len(X), "rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
ro, arb = D18.reads(lr, org, world, lr.T_rule); res["prototype_table"] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3)}
print(json.dumps(res))

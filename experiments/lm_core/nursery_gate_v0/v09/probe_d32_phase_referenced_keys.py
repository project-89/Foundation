#!/usr/bin/env python3
"""D32 (dev, physics track): PACEMAKER-REFERENCED KEY PLASTICITY. D31b: committed registers are clean but recall carries
residual global offsets (-13..+18 deg) because keys store the cue relative to the hidden unit's wake phase. Here the key
write uses the PACEMAKER phase (0) in place of the hidden phase: sample = e^{i0} conj(w_P) (rows normalized, running
mean as before), so K_hj ~ e^{-i theta_j}; in wake the cue then drives the register to phase 0 (= the pacemaker) by
construction, and in replay the pinned register drives the sensory units to the ABSOLUTE cue. Pacemaker eps 10, quench
40 (D27). G2 dev seed 101 (and 102): G2 test, true absolute recall, committed-only register organ (two-stage replay)."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state, project  # noqa: E402
G = GR.G


class RefKeys(L2.TwoSystemV092):
    def crm_key(self, org, free, units, m):
        target = 4.0 * org.body.init_ph
        wp = free[:, 0:16]
        row = np.conj(wp).mean(axis=0)                                  # pacemaker phase 0 in place of the hidden phase
        sample = np.repeat(row[None, :], len(units), axis=0)
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, np.arange(0, 16))]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C.copy()
        C[np.ix_(units, np.arange(0, 16))] = new
        C[np.ix_(np.arange(0, 16), units)] = np.conj(new).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1


seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
world = G.make_factor_world(seed, "G2"); codes = world.action_codes; cc = world.cue_codes
org, lr0 = GR.build(GR.CAND, "native", seed, 60); org.pacemaker_eps = 10.0
lr = RefKeys.__new__(RefKeys); lr.__dict__.update(lr0.__dict__); lr.quench = 40.0
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
pickle.dump((org, lr), open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_refkeys_G2_{seed}.pkl"), "wb"))
te = G.evaluate(lr, org, world, "test", 1)[0]
regs = lr._regs(org); ph = org.phys; sup = np.abs(T3.ideal_T(world, 1.0)) > 0
T0 = org.T; org.T = np.zeros_like(T0); per, X = [], []
try:
    for w in np.flatnonzero(lr.carved & lr.committed):
        acts = [e["action"] for e in lr.archive if e["reg"] == w]
        if not acts:
            continue
        a = int(np.bincount(acts).argmax()); owner = lr.owner.get(int(w), -1)
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        ms = []
        for r in range(4):
            r0 = np.random.default_rng([seed, 104, int(w), r])
            free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            ms.append(np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0))
        m_ = np.mean(ms, axis=0); mask = np.abs(m_) > 0.5
        off = np.exp(1j * (np.angle(m_) - cc[owner])).mean()
        x = L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 4)
        z = np.exp(1j * cc[owner]); ideal = np.exp(1j * codes[int(world.rule[owner])])[:, None] * np.conj(z[IU] * z[JU])[None, :]
        o = sup & (np.abs(x) > 1e-9 * np.abs(x).max())
        per.append({"reg": int(w), "owner": owner, "label_ok": a == int(world.rule[owner]), "recall_true_abs": round(float(np.real(off)), 3),
                    "offset_deg": round(float(np.degrees(np.angle(off)))), "drive_vs_ideal": round(float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o])))), 3)})
        X.append(x)
finally:
    org.T = T0
out = {"seed": seed, "G2_test": round(te, 3), "per_register": per}
if len(X) >= 2:
    T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
    ro, arb = D18.reads(lr, org, world, T)
    out["committed_register_organ"] = {"n": len(X), "rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
ro, arb = D18.reads(lr, org, world, lr.T_rule); out["prototype_table"] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3)}
print(json.dumps(out))

#!/usr/bin/env python3
"""D25b (dev, instrumentation diagnosis of D25's empty register organ): the same reactivated-register drives (pickled
D24 organism, eps 1.0, G2 seed 101) with the output target = the TRUE action of the register's owner cue
(instrumentation), and each drive's agreement with the IDEAL drive of its owner cue on the rule support:
mean cos(arg x_reg - arg ideal_owner) over ideal-support entries. Separates action labelling from drive quality."""
import json, os, pickle
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state, triple_moments  # noqa: E402
G = GR.G
seed, K, B = 101, 4, 4
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm1.0_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; ph = org.phys
Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
cands = [w for w in np.flatnonzero(lr.carved) if lr.n_acc[w] >= 2 and lr.owner.get(int(w), -1) >= 0]
T0 = org.T; org.T = np.zeros_like(T0)
X, agree, rows = [], [], []
try:
    for w in cands:
        owner = lr.owner[int(w)]; a = int(world.rule[owner])
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        acc = 0.0
        for k in range(K):
            r0 = np.random.default_rng([seed, 92, int(w), k])
            free, _ = PM.langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            tgt = np.repeat(codes[a][None], B, 0); sd = int(r0.integers(2**63))
            _, s_to = PM.langevin(free, org, np.random.default_rng(sd), LV._STEPS, None, None, tgt, +lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            _, s_aw = PM.langevin(free, org, np.random.default_rng(sd), LV._STEPS, None, None, tgt, -lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            acc = acc + (triple_moments(s_to) - triple_moments(s_aw)) / (2 * lr.nu)
        x = acc / K
        z = np.exp(1j * world.cue_codes[owner]); ideal = np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]
        cs = float(np.mean(np.cos(np.angle(x[sup]) - np.angle(ideal[sup]))))
        X.append(x); agree.append(cs); rows.append({"reg": int(w), "owner": owner, "n_acc": int(lr.n_acc[w]), "drive_vs_ideal_cos": round(cs, 3), "|x|_sup": round(float(np.abs(x[sup]).mean()), 4)})
finally:
    org.T = T0
T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
ro, arb = D18.reads(lr, org, world, T)
print(json.dumps({"registers": rows, "organ_true_labels": {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())},
                  "owners": sorted({r["owner"] for r in rows}), "train_cues": sorted(world.cues("train"))}, indent=0))

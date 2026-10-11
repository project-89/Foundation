#!/usr/bin/env python3
"""D26 (dev, physics track): TWO-STAGE REPLAY from registers. D25: drives measured in the reactivated state with the
output nudged disagree with the cue's ideal drive (cos -0.5..0.9). Here stage 1 RECALLS (register boosted +3, others
quenched, sensory receptive -1.5, pacemaker on, no cue; recalled pattern = circular mean of the sensory phases over
samples, mask = sites recalled coherently), and stage 2 HOLDS the recalled pattern (sensory units clamped to it,
registers quenched + disconnected, organ off) while the output is nudged to/away from the action: the D19 body replay,
with the prototype supplied PHYSICALLY by register recall. Pickled D24 organism (eps 1.0, G2 seed 101).
Labels: archived action (bookkeeping) and TRUE owner action (instrumentation). Per register: recall agreement, drive vs
ideal cos. Organs: CGP (soft, exact rho*) with equal weights, all carved registers (n_acc >= 2) and well-carved only
(n_acc >= 12)."""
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
seed, K = 101, 4
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm1.0_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; ph = org.phys
Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
cands = [w for w in np.flatnonzero(lr.carved) if lr.n_acc[w] >= 2]
T0 = org.T; org.T = np.zeros_like(T0)
rows, drives = [], {"archived": [], "true": []}
try:
    for w in cands:
        owner = lr.owner.get(int(w), -1)
        acts = [e["action"] for e in lr.archive if e["reg"] == w]
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        r0 = np.random.default_rng([seed, 95, int(w)])
        free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
        _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
        m = np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0)
        rec_phase, rec_coh = np.angle(m), np.abs(m)
        mask = rec_coh > 0.5                                           # sites recalled coherently (abstain otherwise)
        rec_agree = float(np.abs(np.exp(1j * (rec_phase - world.cue_codes[owner])).mean())) if owner >= 0 else None
        out = {"reg": int(w), "owner": owner, "n_acc": int(lr.n_acc[w]), "recall_abs": None if rec_agree is None else round(rec_agree, 3), "sites_recalled": int(mask.sum())}
        for lab, a in (("archived", int(np.bincount(acts).argmax()) if acts else None), ("true", int(world.rule[owner]) if owner >= 0 else None)):
            if a is None or mask.sum() < 2:
                drives[lab].append(None); continue
            x = L2.body_drive(org, lr, rec_phase, mask, codes[a], seed * 1000 + int(w), K)
            drives[lab].append(x)
            if owner >= 0:
                z = np.exp(1j * world.cue_codes[owner]); ideal = np.exp(1j * codes[int(world.rule[owner])])[:, None] * np.conj(z[IU] * z[JU])[None, :]
                o = sup & (np.abs(x) > 1e-9 * np.abs(x).max())
                out[f"drive_vs_ideal_{lab}"] = round(float(np.mean(np.cos(np.angle(x[o]) - np.angle(ideal[o])))), 3)
        rows.append(out); print(json.dumps(out), flush=True)
finally:
    org.T = T0
res = {}
for lab in drives:
    for name, sel in (("all", lambda r: True), ("well_carved", lambda r: r["n_acc"] >= 12)):
        X = [x for x, r in zip(drives[lab], rows) if x is not None and sel(r)]
        if len(X) < 2:
            continue
        T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
        ro, arb = D18.reads(lr, org, world, T)
        res[f"{lab}_{name}"] = {"n": len(X), "rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
ro, arb = D18.reads(lr, org, world, lr.T_rule); nz = np.abs(lr.T_rule) > 0
res["prototype_table_run"] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
print(json.dumps(res, indent=0))

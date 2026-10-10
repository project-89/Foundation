#!/usr/bin/env python3
"""D25 (dev, physics track): the rule organ built ENTIRELY from REACTIVATED REGISTERS (no prototype table, no literal
cue). Pickled D24 organism (pacemaker eps = 1.0, G2, dev seed 101). For each carved register with n_acc >= 2:
reactivate it (engaged hidden units boosted +3, other registers quenched, sensory receptive -1.5, organ off, pacemaker
on, NO cue) and measure the drive in the reactivated body (K = 4 replays, B = 4):
  (a) EP contrast of triple moments with the outputs nudged to/away from the register's ARCHIVED action (bookkeeping);
  (b) EP contrast toward the action DECODED from the register's own recalled output (physical: the mouth decodes it);
  (c) the plain triple moment of the reactivated state (no nudge).
Votes: one register, one vote (equal weights). Organ = local coherence-gated plasticity (soft, exact rho*(N_eff)).
Read: G2 held-out rule-only and arbitrated, against the run's own prototype-table organ on the same organism."""
import json, os, pickle
import numpy as np
import gate_v092 as GR
import pacemaker as PM
PM.install()
import learners_v08 as LV  # noqa: E402
import learners_v092 as L2  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import L, P, init_state, triple_moments  # noqa: E402
G = GR.G
seed, K, B = 101, 4, 4
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm1.0_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); codes = world.action_codes; ph = org.phys
Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
cands = [w for w in np.flatnonzero(lr.carved) if lr.n_acc[w] >= 2]
T0 = org.T
drives = {"a_archived": [], "b_decoded": [], "c_plain": []}
info = []
org.T = np.zeros_like(T0)
try:
    for w in cands:
        acts = [e["action"] for e in lr.archive if e["reg"] == w]
        q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
        acc = {k: 0.0 for k in drives}; dec = []
        for k in range(K):
            r0 = np.random.default_rng([seed, 90, int(w), k])
            free, _ = PM.langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, s0 = PM.langevin(free, org, np.random.default_rng([seed, 91, int(w), k]), LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            acc["c_plain"] = acc["c_plain"] + triple_moments(s0)
            a_dec = int(np.bincount(LV._mouth_scores(s0.reshape(-1, org.N), codes).argmax(1), minlength=4).argmax()); dec.append(a_dec)
            for key, a in (("a_archived", int(np.bincount(acts).argmax()) if acts else a_dec), ("b_decoded", a_dec)):
                tgt = np.repeat(codes[a][None], B, 0); sd = int(r0.integers(2**63))
                _, s_to = PM.langevin(free, org, np.random.default_rng(sd), LV._STEPS, None, None, tgt, +lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
                _, s_aw = PM.langevin(free, org, np.random.default_rng(sd), LV._STEPS, None, None, tgt, -lr.nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
                acc[key] = acc[key] + (triple_moments(s_to) - triple_moments(s_aw)) / (2 * lr.nu)
        for k_ in drives:
            drives[k_].append(acc[k_] / K)
        owner = lr.owner.get(int(w), -1)
        info.append({"reg": int(w), "n_acc": int(lr.n_acc[w]), "owner": owner, "archived_action": (int(np.bincount(acts).argmax()) if acts else None),
                     "decoded_action": int(np.bincount(dec).argmax()), "true_action": int(world.rule[owner]) if owner >= 0 else None})
finally:
    org.T = T0
out = {"seed": seed, "registers": info}
variants = {"prototype_table (run)": lr.T_rule}
for k_, X in drives.items():
    variants[f"registers_{k_}"] = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X])
for name, T in variants.items():
    nz = np.abs(T) > 0
    ro, arb = D18.reads(lr, org, world, T)
    out[name] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
print(json.dumps(out, indent=0))

#!/usr/bin/env python3
"""D23 (dev, physics track): can REGISTERS serve as the physical prototype store? A register key (C[H_w, P]) is a running
circular mean of hidden x conj(sensory) -- the cue up to a GLOBAL phase. The triadic organ has charge (1,-1,-1) and needs
ABSOLUTE phases, so replay must be anchored. Test: after training (v0.9.2 learner, G2, dev seed), for each carved
register w with an action (from its archive entries, else its owner's -- instrumentation fallback): settle with ONLY
register w engaged (others quenched), NO cue clamp, organ off, and the outputs nudged to its action code (absolute
anchor). Read the recalled sensory phases (circular mean over samples) and compare with the true cue code of the
register's owner (instrumentation): absolute agreement |mean e^{i(P - cue)}| and relative agreement (best global
rotation). Also the same without the output nudge (expected: absolute agreement ~ 0)."""
import json, sys
import numpy as np
import gate_v092 as GR
import learners_v08 as LV
from organism_w1 import L, P, init_state, langevin
G = GR.G
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
world = G.make_factor_world(seed, "G2")
org, lr = GR.build(GR.CAND, "native", seed, 60)
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
regs = lr._regs(org); codes = world.action_codes; ph = org.phys
rows = []
for w in np.flatnonzero(lr.carved):
    acts = [e["action"] for e in lr.archive if e["reg"] == w]
    owner = lr.owner.get(int(w), -1)
    a = int(np.bincount(acts).argmax()) if acts else (int(world.rule[owner]) if owner >= 0 else None)
    if a is None or owner < 0:
        continue
    q = lr.engage(org, regs, w)
    out = {"reg": int(w), "owner_cue": owner, "action": a, "action_correct": int(world.rule[owner]) == a, "committed": bool(lr.committed[w]), "n_acc": int(lr.n_acc[w])}
    T0 = org.T; org.T = np.zeros_like(T0)
    try:
        for name, nudge in (("anchored", lr.nu), ("free", 0.0)):
            B = 8; r0 = np.random.default_rng([seed, 77, int(w)])
            tgt = np.repeat(codes[a][None], B, 0)
            free, _ = langevin(init_state(r0, B, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, s = langevin(free, org, r0, LV._STEPS, None, None, tgt if nudge else None, nudge, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            wP = s[..., P].reshape(-1, 16); wL = s[..., L].reshape(-1, 16)
            d = np.exp(1j * (np.angle(wP) - world.cue_codes[owner][None]))
            per_site = d.mean(0)                                      # agreement per site (absolute)
            out[name] = {"abs": round(float(np.abs(per_site.mean())), 3), "rel": round(float(np.abs(per_site).mean()), 3),
                         "site_coherence": round(float(np.abs(np.exp(1j * np.angle(wP)).mean(0)).mean()), 3),
                         "amp_P": round(float(np.abs(wP).mean()), 3),
                         "out_decodes_action": float(np.mean(LV._mouth_scores(s.reshape(-1, org.N), codes).argmax(1) == a))}
    finally:
        org.T = T0
    rows.append(out)
    print(json.dumps(out), flush=True)

#!/usr/bin/env python3
"""Dev diagnosis (D20 seed 107, G2): the sleep-time physical rule organ read 0.424. Rerun the D20 job's training, then
at the final state compare: the sleep-time T_rule; the literal-prototype organ; a fresh body organ (K=4, new seeds);
prototype count, members, action purity against the TRUE cue (instrumentation only)."""
import json, sys
import numpy as np
import probe_d20_v092_suites as D20
import probe_d19_prototype_replay as D19
import probe_d18_physical_consistency as D18
import toy_t3_ideal_organ as T3
G, GQ = D20.G, D20.GQ
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 107
world = G.make_factor_world(seed, "G2")
org, lr0 = GQ.build(GQ.CAND, "native", seed, 60)
lr = D20.TwoSystemV092.__new__(D20.TwoSystemV092); lr.__dict__.update(lr0.__dict__); lr.P_ph = []
G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
codes = world.action_codes; Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
cc = np.exp(1j * world.cue_codes)
def true_cue(ph):
    return int(np.argmax(np.abs(np.conj(cc) @ ph)))
protos = []
for ph, a, mem in zip(lr.P_ph, lr.P_act, lr.P_mem):
    tc = true_cue(ph)
    protos.append({"n": len(mem), "action": a, "true_cue": tc, "correct": int(world.rule[tc]) == a, "train": tc in world.cues("train")})
out = {"seed": seed, "protos": protos, "diag": lr.diag}
for name, T in (("sleep_time_T_rule", lr.T_rule), ("P_LIT_soft", D19.organ(D19.proto_blocks(lr, codes), "soft")[0]),
                ("P_BODY_fresh_soft", D19.organ(D19.proto_blocks(lr, codes, org, True, 99991, 4), "soft")[0])):
    nz = np.abs(T) > 0
    ro, arb = D18.reads(lr, org, world, T)
    out[name] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
print(json.dumps(out, indent=0))

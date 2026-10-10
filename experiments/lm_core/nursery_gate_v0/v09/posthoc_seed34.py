#!/usr/bin/env python3
"""POST-HOC (registered seed 34, labelled; not part of the registered analysis): why did the v0.9.1 candidate's G2
collapse (0.451) while twin-cls got 0.910 and v091-no-rule 0.653? Rerun the candidate's G2 job (the registered build),
then read the held-out set three ways on the same final state (arbitrated = harness; rule organ for every cue; dense
organ for every cue), with the familiarity fraction, the rule-organ mask size per sleep, prototype count, theta_fam, and
the rule organ's alignment with the ideal phase-addition organ (T4's rho)."""
import json, sys
import numpy as np
import gate_v091 as GQ
import toy_t3_ideal_organ as T3
import learners_v08 as LV
G = GQ.G
seeds = [int(a) for a in sys.argv[1:]] or [34]
for seed in seeds:
    world = G.make_factor_world(seed, "G2")
    org, lr = GQ.build(GQ.CAND, "native", seed, 60)
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    base = G.evaluate(lr, org, world, "test", 1)[0]
    fam_frac = lr.fam_log[-1]
    rng = np.random.default_rng([G.EVAL_SEED, 1]); cues, masks, truth = [], [], []
    for c in world.cues("test"):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    cue, mask, truth = np.concatenate(cues), np.concatenate(masks), np.array(truth)
    out = {}
    T_dense = org.T
    for name, T in (("rule_all", lr.T_rule), ("dense_all", T_dense)):
        org.T = T
        fin = lr._gated_settle(org, np.random.default_rng([G.EVAL_SEED, 2]), GQ.L91.init_state(np.random.default_rng(5), cue.shape[0], org.N), cue, mask)
        out[name] = float(np.mean(LV._mouth_scores(fin, world.action_codes).argmax(axis=1) == truth))
    org.T = T_dense
    Ti = T3.ideal_T(world, 1.0)
    rho = lambda T: float(abs(np.vdot(Ti, T)) / (np.linalg.norm(Ti) * np.linalg.norm(T) + 1e-12))
    print(json.dumps({"seed": seed, "G2_arbitrated": round(base, 3), "familiar_frac_test": round(fam_frac, 3), **{k: round(v, 3) for k, v in out.items()},
                      "rho_rule_vs_ideal": round(rho(lr.T_rule), 3), "rho_dense_vs_ideal": round(rho(T_dense), 3),
                      "rule_nonzero": int((np.abs(lr.T_rule) > 0).sum()), "ideal_support": int((np.abs(Ti) > 0).sum()),
                      "rule_on_ideal_support": int(((np.abs(lr.T_rule) > 0) & (np.abs(Ti) > 0)).sum()),
                      "sleeps": lr.diag, "archive": len(lr.archive), "registers_carved": int(lr.carved.sum())}), flush=True)

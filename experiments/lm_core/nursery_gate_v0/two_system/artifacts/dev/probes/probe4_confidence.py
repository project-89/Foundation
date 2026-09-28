"""Dev probe 4 (seed given): does the organ's own decode confidence separate cues it knows from cues it does not?
Confidence of one organ-only settle (registers quenched) = max_a |mean_j exp(i(theta_Lj - code_a,j))| (MOUTH's score).
World 'bandit': train v07-two-system on A (6 days, sleeps included); score A cues (trained) and B cues (novel, random).
World 'G2': train on the 10 training combos; score training combos and the 6 held-out combos, split by correctness."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [TS, os.path.join(os.path.dirname(TS), "w1"), os.path.dirname(TS)]
import gate_2s  # noqa: rebinds the W1 hooks
import gate_w1 as G
import organism_w1 as ow
from world1 import make_bandit_world, make_factor_world
kind, seed = sys.argv[1], int(sys.argv[2])
if len(sys.argv) > 3:                                   # dev sweep: JSON overrides of the v0.7 learner settings
    gate_2s.V07.update(json.loads(sys.argv[3]))
def organ_scores(org, lr, world, cues, key):
    rng = np.random.default_rng([4242, key])
    res = []
    for c in cues:
        n, m = world.present(c, rng, 24)
        q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
        w, _ = ow.langevin(ow.init_state(rng, 24, org.N), org, rng, org.phys.query_steps, n, m, mu_extra=q)
        th = np.angle(w[:, ow.L])
        sc = np.abs(np.mean(np.exp(1j * (th[:, None, :] - world.action_codes[None, :, :])), axis=2))
        pred = sc.argmax(axis=1); conf = sc.max(axis=1)
        res += [(float(cf), int(p == world.rule[c])) for cf, p in zip(conf, pred)]
    return res
def summ(res):
    cf = np.array([r[0] for r in res]); ok = np.array([r[1] for r in res])
    return {"n": len(res), "acc": round(float(ok.mean()), 3), "conf_q10_50_90": np.round(np.percentile(cf, [10, 50, 90]), 3).tolist(),
            "conf_when_right": round(float(cf[ok == 1].mean()), 3) if ok.any() else None,
            "conf_when_wrong": round(float(cf[ok == 0].mean()), 3) if (ok == 0).any() else None}
if kind == "bandit":
    world = make_bandit_world(seed); org, lr = G.build("v07-two-system", "native", seed, 0)
    G.train(lr, org, world, world.cues("A"), 96, np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8]), False)
    out = {"trained_A": summ(organ_scores(org, lr, world, world.cues("A"), 0)), "novel_B": summ(organ_scores(org, lr, world, world.cues("B"), 1))}
else:
    world = make_factor_world(seed, "G2"); org, lr = G.build("v07-two-system", "native", seed, 60)
    G.train(lr, org, world, world.cues("train"), 96, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    out = {"train_combos": summ(organ_scores(org, lr, world, world.cues("train"), 0)), "heldout_combos": summ(organ_scores(org, lr, world, world.cues("test"), 1)),
           "archive": len(lr.archive), "sleeps_accepted": int(sum(x[0] for x in lr.sleep_log)), "sleeps": len(lr.sleep_log)}
print(json.dumps({"kind": kind, "seed": seed, "v07": gate_2s.V07, **out}))

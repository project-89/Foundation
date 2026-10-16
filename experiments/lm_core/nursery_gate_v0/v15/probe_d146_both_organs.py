#!/usr/bin/env python3
"""d146 probe: can BOTH triad organs act in one free settle, replacing the digital CLS gate?

U3 reads a familiar cue with the dense memory store T and a novel cue with the rule organ T_rule; a digital
prototype-familiarity test decides which one sits in the organ (respond__TwoSystemV091). The organ term is linear in
its tensor, so both organs acting together is the single tensor g1 T + g2 T_rule. Here, on saved trained states:
  routed    U3's own read (lr.respond)
  free      one free settle of the whole body (registers compete through lam 3, no choice, quench or disconnection)
            with the organ g1 T + g2 T_rule, over a grid of gains
on fresh presentations of trained cues and, for G1/G2 states, of the HELD-OUT combinations. In lookup worlds
(capacity, similar14) T_rule should be near-empty; the same grid checks that it does not hurt there.
Output: v09/artifacts/dev/probe_d146_<state>.json
argv: STATE_PKL [N_OBS (default 12)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import suites_v013 as S13  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402

GAINS = [(0.0, 1.0), (0.25, 1.0), (0.5, 1.0), (0.25, 2.0), (0.5, 2.0), (0.5, 0.5), (0.5, 0.0), (0.0, 2.0)]


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24); sets = {"trained": world.cues("A")}
    elif suite == "similar14":
        world, _ = S13.similar_world(seed, 0.8); sets = {"trained": world.cues("A") + world.cues("S")}
    else:
        world = make_factor_world(seed, suite); sets = {"trained": world.cues("train"), "held_out": world.cues("test")}
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed,
           "T_dense_rowsum_max": float(np.abs(org.T).sum(1).max()), "T_rule_rowsum_max": float(np.abs(Tr).sum(1).max()),
           "routed": {}, "free": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1460, len(name)])
        C, M, T = [], [], []
        for c in cues:
            n, m = world.present(c, rng, n_obs)
            C.append(n); M.append(m); T += [world.rule[c]] * n_obs
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        rows = C.shape[0]
        ans = lr.respond(org, None, C, M, world, rng=np.random.default_rng([seed, 1461]))
        out["routed"][name] = round(float((np.asarray(ans) == T).mean()), 4)
        for g1, g2 in GAINS:
            o = replace(org, T=g1 * org.T + g2 * Tr, body=replace(org.body, lam=3.0))
            r2 = np.random.default_rng([seed, 1462])
            fin, _ = LV.settle_raw(LV.init_state(r2, rows * B, N), o, r2, steps, np.repeat(C, B, 0), np.repeat(M, B, 0))
            a = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
            out["free"].setdefault(f"g{g1:g}_r{g2:g}", {})[name] = round(float((a == T).mean()), 4)
    out["secs"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(V09, "artifacts", "dev", f"probe_d146_{os.path.basename(path).replace('.pkl', '')}.json"), "w"), indent=1)
    print(json.dumps(out))


if __name__ == "__main__":
    main()

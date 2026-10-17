#!/usr/bin/env python3
"""d152 probe: ONE fully physical read for every state type - no register choice, no quench/disconnect, no digital
familiarity (CLS) gate - with both triad organs acting (g * T dense memory + r * T_rule) and, optionally, the organ's
drive muted by register activity (substrate_arms.gated_langevin, gamma = 1 / (1 + (A_max / a0)^2)).

d150 showed the free read with an ungated dense store loses revisions (the stale store outvotes the register that
learned the new rule: R5 1/4) and near-copies; d146 showed the rule organ at gain 2 replaces the CLS gate on G2.
Here, on saved U3 states (capacity, similar14, G2, G1), fresh presentations of trained cues (and held-out
combinations for G states): U3's routed read vs the free read over a grid of (g, r) x gate a0.
Output: v09/artifacts/dev/probe_d152_<state>.json
argv: STATE_PKL [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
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
import substrate_arms as SA  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402

GAINS = [(0.5, 0.0), (0.5, 1.0), (0.25, 2.0), (0.5, 2.0)]
GATES = [None, 1.5, 2.5, 4.0]


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24); sets = {"trained": world.cues("A")}
    elif suite == "similar14":
        world, _ = S13.similar_world(seed, 0.8); sets = {"A": world.cues("A"), "S": world.cues("S")}
    else:
        world = make_factor_world(seed, suite); sets = {"trained": world.cues("train"), "held_out": world.cues("test")}
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    regs = lr._regs(org)
    Tr = getattr(lr, "T_rule", None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    o3 = replace(org, body=replace(org.body, lam=3.0))
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "routed": {}, "free": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1520, len(name)])
        C, M, T = [], [], []
        for c in cues:
            n, m = world.present(c, rng, n_obs)
            C.append(n); M.append(m); T += [world.rule[c]] * n_obs
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        rows = C.shape[0]
        ans = lr.respond(org, None, C, M, world, rng=np.random.default_rng([seed, 1521]))
        out["routed"][name] = round(float((np.asarray(ans) == T).mean()), 4)
        for g, r in GAINS:
            Te = g * org.T + r * Tr
            for a0 in GATES:
                r2 = np.random.default_rng([seed, 1522])
                w0 = LV.init_state(r2, rows * B, N)
                if a0 is None:
                    fin, _ = LV.settle_raw(w0, replace(o3, T=Te), r2, steps, np.repeat(C, B, 0), np.repeat(M, B, 0))
                else:
                    fin = SA.gated_langevin(w0, o3, r2, steps, np.repeat(C, B, 0), np.repeat(M, B, 0), Te, a0, regs)
                a = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
                key = f"g{g:g}_r{r:g}_" + ("ungated" if a0 is None else f"gate{a0:g}")
                out["free"].setdefault(key, {})[name] = round(float((a == T).mean()), 4)
    out["secs"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(V09, "artifacts", "dev", f"probe_d152_{os.path.basename(path).replace('.pkl', '')}.json"), "w"), indent=1)
    print(json.dumps(out))


if __name__ == "__main__":
    main()

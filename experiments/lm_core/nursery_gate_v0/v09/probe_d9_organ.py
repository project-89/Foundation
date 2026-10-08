#!/usr/bin/env python3
"""v0.9 dev probe D9 (dev seeds 101-104): ORGAN CAPACITY. D6/D7 concluded that in the over-capacity regime (A24) the
slow system's consolidation throughput binds. Which part of it? The v0.8 candidate (ChurnV09, churn=none unless
stated) on the ladder (A12, A24), with one consolidation knob changed per arm:
  base       v0.8 (s_replay 288, n_arch 128, sleep accepted only if slow accuracy does not drop, register buckets)
  replay4    s_replay 1152 (4x replay per sleep)
  arch4      n_arch 512 (4x archive)
  accept     every sleep accepted (commit_tol = inf)
  all        replay4 + arch4 + accept + cluster-balanced replay + staleonly eviction guard
Reported per ladder size: accuracy (vote_fam) and ORGAN-ONLY accuracy (registers quenched, the organ's own settle on
fresh evaluation presentations), plus sleeps accepted / attempted."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402
P = D6.P
ARMS = {"base": {}, "replay4": {"s_replay": 1152}, "arch4": {"n_arch": 512}, "accept": {"commit_tol": float("inf")},
        "all": {"s_replay": 1152, "n_arch": 512, "commit_tol": float("inf"), "replay_balance": "cluster", "churn": "staleonly"}}
_BUILT = []


def make_build(name):
    base = D6.make_build(ARMS[name].get("churn", "none"))
    def build(arm, role, seed, tag):
        org, lr = base(arm, role, seed, tag)
        for k, v in ARMS[name].items():
            if k != "churn":
                setattr(lr, k, v)
        _BUILT.append((lr, org))
        return org, lr
    return build


def organ_only(lr, org, world, seed):
    rng = np.random.default_rng([seed, 991]); dyn = np.random.default_rng([seed, 992])
    cues, masks, truth = [], [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, 24); cues.append(n); masks.append(m); truth += [world.rule[c]] * 24
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
    w, _ = langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
    return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth)))


def job(args):
    name, seed = args
    P.G.build, P.G.evaluate = make_build(name), D6.evaluate
    P.G.ARMS["d9-" + name] = dict(kind="osc", triad=True, roles=("native",))
    del _BUILT[:]
    t0 = time.time()
    out = P.G.suite_ladder("d9-" + name, "native", seed, P.G.CFG["per_cue"])
    res = {"arm": name, "seed": seed, "secs": round(time.time() - t0, 1)}
    for (lr, org), size in zip(_BUILT, (12, 24)):
        world = P.G.make_bandit_world(seed, n_a=size)
        res[f"A{size}"] = out[f"A{size}"]["after"]
        res[f"organ{size}"] = organ_only(lr, org, world, seed)
        res[f"sleeps{size}"] = [int(sum(s[0] for s in lr.sleep_log)), len(lr.sleep_log)]
        res[f"churn{size}"] = lr.churn_summary()
    return res


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    jobs = [(a, s) for s in seeds for a in os.environ.get("ARMS", " ".join(ARMS)).split()]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d9_organ.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in r if not k.startswith("churn")}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

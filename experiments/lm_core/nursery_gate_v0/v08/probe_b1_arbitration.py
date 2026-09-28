#!/usr/bin/env python3
"""v0.8 dev probe B1 (dev seeds 101-108): read policies on the SAME trained organism.
Candidate trained as v0.8 so far: v0.7 two-system (own replay, sleep, coupling keys theta 0.50) + reconsolidation gate
(theta_protect 0.70). Training always uses exclusive arbitration; at every evaluation point the accuracy is computed
under each read policy (exclusive / none / vote / graded) with identical evaluation randomness. Suites: W1 bandit (A,
B, retention A after B) and factor G1 (train combinations and held-out test)."""
import json, os, sys, time
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402  (imports gate_2s: W1 harness with the v0.7 sleep-train hook)
from learners_v08 import TwoSystemV08  # noqa: E402
import organism_w1 as ow  # noqa: E402
POLICIES = tuple(os.environ.get("B_POLICIES", "exclusive,none,vote,graded").split(","))
LOG = []
_BUILT = []
_EVAL = P.G.evaluate


def build(arm, role, seed, tag):
    rid = P.G2.ROLES.index(role)
    org = ow.Organism.grow(ow.Body(**P.G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
    kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(P.G2.V07); kw.update(replay="own", arbitrate=True, theta_new=0.50)
    lr = TwoSystemV08(frozen=(role == "frozen"), theta_protect=0.70, **kw)
    _BUILT.append(lr)
    return org, lr


def evaluate(learner, org, world, which, key=0):
    res = {}
    for pol in POLICIES:
        learner.read_policy = pol
        res[pol] = _EVAL(learner, org, world, which, key)
    learner.read_policy = "exclusive"
    LOG.append((which, key, {p: round(res[p][0], 4) for p in POLICIES}))
    return res["exclusive"]


def job(args):
    suite, seed = args
    LOG.clear()                                         # (B1 bug fix: the per-worker log must not carry over)
    P.G.build, P.G.evaluate = build, evaluate
    P.G.ARMS["b1-v08"] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    if suite == "bandit":
        P.G.suite_bandit("b1-v08", "native", seed, P.G.CFG["per_cue"])
    else:
        P.G.suite_factor("b1-v08", "native", seed, P.G.CFG["per_cue"], "G1")
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "evals": list(LOG)}


if __name__ == "__main__":
    jobs = [(s, seed) for seed in range(101, 109) for s in ("bandit", "G1")]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", os.environ.get("B_OUT", "probe_b1_arbitration.json")), "w"), indent=1)
    # summary: bandit evals in order: A_pre, A_after_A, B_pre, B_after_B, A_after_B, then revision evals;
    # G1 evals in order: train_pre, test_pre, train_after, test_after
    def pick(r, idx): return r["evals"][idx][2]
    for label, suite, idx in (("A_after_A", "bandit", 1), ("B_after_B", "bandit", 3), ("A_after_B", "bandit", 4),
                              ("G1_train", "G1", 2), ("G1_heldout", "G1", 3)):
        rs = [r for r in rows if r["suite"] == suite]
        print(f"{label:11s}", {p: round(float(np.mean([pick(r, idx)[p] for r in rs])), 3) for p in POLICIES},
              " per-seed exclusive/vote/graded:", [(r["seed"], pick(r, idx)["exclusive"], pick(r, idx)["vote"], pick(r, idx)["graded"]) for r in sorted(rs, key=lambda r: r["seed"])][:8])

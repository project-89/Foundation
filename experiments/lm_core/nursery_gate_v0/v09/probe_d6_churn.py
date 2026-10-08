#!/usr/bin/env python3
"""v0.9 dev probe D6 (dev seeds 101-104): register-churn levers (learners_churn.ChurnV09) on the v0.8 candidate
(v0.7 two-system, own replay + sleep, coupling keys theta_new 0.50, reconsolidation gate theta_protect 0.70; training
exclusive; evaluation under vote_fam). Arms: staleonly, strike2, organfirst; baseline = D5 fixed16 (same seeds, same
harness), with one regression job (arm none, bandit, seed 101) that must reproduce fixed16 exactly.
Suites: ladder (A12, A24) and bandit (A, B, A after B). Reported per learner: churn_summary()."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "v08")); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learners_churn import ChurnV09  # noqa: E402
ARMS = tuple(os.environ.get("ARMS", "staleonly strike2 organfirst").split())
_BUILT = []
_EVAL = P.G.evaluate
OUT = os.path.join(HERE, "artifacts", "dev", os.environ.get("OUTNAME", "probe_d6_churn.json"))


def make_build(name):
    def build(arm, role, seed, tag):
        rid = P.G2.ROLES.index(role)
        org = ow.Organism.grow(ow.Body(**P.G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
        kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
        kw.update(P.G2.V07); kw.update(replay="own", arbitrate=True, theta_new=0.50)
        lr = ChurnV09(frozen=(role == "frozen"), theta_protect=0.70, churn=name.split("+")[0], **kw)
        if name.endswith("+cluster"):                      # D7: cluster-balanced sleep replay (v0.8 C-series option)
            lr.replay_balance = "cluster"
        _BUILT.append(lr)
        return org, lr
    return build


def evaluate(learner, org, world, which, key=0):
    learner.read_policy = "vote_fam"
    r = _EVAL(learner, org, world, which, key)
    learner.read_policy = "exclusive"
    return r


def job(args):
    name, suite, seed = args
    P.G.build, P.G.evaluate = make_build(name), evaluate
    P.G.ARMS["d6-" + name] = dict(kind="osc", triad=True, roles=("native",))
    del _BUILT[:]
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d6-" + name, "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_bandit("d6-" + name, "native", seed, P.G.CFG["per_cue"])
    return {"arm": name, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out,
            "churn": [l.churn_summary() for l in _BUILT]}


def summary(r):
    keys = ("A12", "A24", "A_after_A", "B_after_B", "A_after_B")
    return {k: (v.get("after") if isinstance(v, dict) and "after" in v else v) for k, v in r["out"].items() if k in keys}


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    jobs = [("none", "bandit", 101)] if os.environ.get("REGRESSION", "1") == "1" else []
    jobs += [(a, s, seed) for s in os.environ.get("SUITES", "ladder bandit").split() for seed in seeds for a in ARMS]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "4"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "summary": summary(r), "churn": r["churn"]}), flush=True)
            json.dump(rows, open(OUT, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

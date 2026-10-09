#!/usr/bin/env python3
"""D15c (dev 101-104, full budget, suites G2 G1 ladder bandit): the v0.9.1 learner (learners_v091: consistency sleep,
clamp x16) with and without the cold commit; at EVERY evaluation the same trained state is read three ways
(organ_gated = harness value; fam_gated; vote_fam_gated). Compare with D14 (v0.9 learner, gated read)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
import learners_v091 as L91  # noqa: E402
G = GV.G
_SIDE = []
_EVAL, _BUILD = G.evaluate, G.build


def evaluate(learner, org, world, which, key=0):
    base = _EVAL(learner, org, world, which, key)
    rec = {"which": which, "key": key, "organ_gated": base[0]}
    pol = learner.read_policy
    for p in ("fam_gated", "vote_fam_gated"):
        learner.read_policy = p
        rec[p] = _EVAL(learner, org, world, which, key)[0]
    learner.read_policy = pol
    rec["T_nz"] = float((np.abs(org.T) > 0).mean())
    _SIDE.append(rec)
    return base


def job(args):
    suite, seed, commit = args
    G.evaluate = evaluate

    def build(arm, role, s, tag):
        org, lr0 = _BUILD(arm, role, s, tag)
        lr = L91.TwoSystemV091Heb.__new__(L91.TwoSystemV091Heb); lr.__dict__.update(lr0.__dict__)
        lr.read_policy, lr.cold_commit = "organ_gated", commit
        return org, lr
    G.build = build
    del _SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = G.suite_ladder(GV.CAND, "native", seed, G.CFG["per_cue"])
    elif suite == "bandit":
        out = G.suite_bandit(GV.CAND, "native", seed, G.CFG["per_cue"])
    else:
        out = G.suite_factor(GV.CAND, "native", seed, G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "commit": commit, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE)}


if __name__ == "__main__":
    print("theta* =", round(float(L91.THETA_STAR), 4), flush=True)
    jobs = [(s, seed, c) for c in (True, False) for s in ("G2", "G1", "bandit", "ladder") for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d15c_v091_suites.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "commit", "secs")} |
                             {"side": [(e["which"], round(e["organ_gated"], 3), round(e["fam_gated"], 3), round(e["vote_fam_gated"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

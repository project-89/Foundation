#!/usr/bin/env python3
"""v0.11 robustness harness (dev). Replicates gate_w1.suite_bandit for one (class, seed) with the identical training RNG
streams. Every stage is evaluated on the registered evaluation draw (A key 0, B key 1) plus NX alternative draws
(evaluate() has its own rng, so extra evaluations do not perturb training).
Per draw: A_pre, A_after_A, A_after_B, gain_kept, B; revision new rule, others mean, the worst single unchanged cue's
drop, the number of unchanged cues dropping >= 0.25; the restored new rule; and, after two post-revision sleeps, the new
and old rules and the worst unchanged-cue drop. Adapted from the v0.10 referee's sens_bandit.py.
usage: robust_bandit_v011.py OUT.json CLASS[,CLASS...] SEED[,SEED...] [NX]"""
import json, os, sys, time
import multiprocessing as mp
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
G = GR.G
MODULES = {"V010z4": "learners_v010_dev"}


def _mod_for(name):
    if name in MODULES:
        return MODULES[name]
    if name.startswith("V013"):
        return "learners_v013_dev"
    return "learners_v012_dev" if name.startswith("V012") else "learners_v011_dev"


def cls_of(name):
    mod = _mod_for(name)
    return getattr(__import__(mod), name)


def job(args):
    name, seed, NX = args
    C = cls_of(name)
    t0 = time.time()
    org, lr0 = GR.build(GR.CAND, "native", seed, 0)
    lr = C.__new__(C); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    KA = [0] + [100 + j for j in range(NX)]; KB = {0: 1, **{100 + j: 200 + j for j in range(NX)}}
    cur = {"org": org}
    def ev(w, which):
        return {k: G.evaluate(lr, cur["org"], w, which, k if which == "A" else KB[k]) for k in KA}
    S = {"A_pre": ev(world, "A")}
    G.train(lr, org, world, world.cues("A"), G.CFG["per_cue"], rng, rr, False)
    S["A_after_A"] = ev(world, "A")
    G.train(lr, org, world, world.cues("B"), G.CFG["per_cue"], rng, rr, False)
    S["B_after_B"] = ev(world, "B"); S["A_after_B"] = ev(world, "A")
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    for _ in range(G.REVISE_EPISODES):
        n, m = w2.present(c_star, rng, 1)
        lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
    S["revA"] = ev(w2, "A"); S["revB"] = ev(w2, "B")
    cur["org"] = G.restore(lr, org)
    S["restA"] = ev(w2, "A")
    for _ in range(2):
        lr.sleep(cur["org"], w2)
    S["sleepA"] = ev(w2, "A"); S["sleepB"] = ev(w2, "B"); S["sleepOld"] = ev(world, "A")
    draws = {}
    for k in KA:
        ap, aa, ab = S["A_pre"][k][0], S["A_after_A"][k][0], S["A_after_B"][k][0]
        before = {**S["A_after_B"][k][1], **S["B_after_B"][k][1]}
        after = {**S["revA"][k][1], **S["revB"][k][1]}
        slept = {**S["sleepA"][k][1], **S["sleepB"][k][1]}
        others = [c for c in before if c != c_star]
        drops = [before[c] - after[c] for c in others]; sdrops = [before[c] - slept[c] for c in others]
        draws[k] = {"A_pre": ap, "A": aa, "A_after_B": ab, "gain_kept": (ab - ap) / (aa - ap) if aa > ap else 0.0,
                    "B": S["B_after_B"][k][0], "new": S["revA"][k][1][c_star],
                    "others_mean": float(np.mean([abs(after[c] - before[c]) for c in others])),
                    "worst_drop": float(max(drops)), "n_drop25": int(sum(d >= 0.25 for d in drops)),
                    "restore_new": S["restA"][k][1][c_star], "sleep_new": S["sleepA"][k][1][c_star],
                    "sleep_old": S["sleepOld"][k][1][c_star], "sleep_worst_drop": float(max(sdrops)),
                    "sleep_n_drop25": int(sum(d >= 0.25 for d in sdrops)),
                    "A_cue_drops_B": {int(c): S["A_after_A"][k][1][c] - S["A_after_B"][k][1][c] for c in S["A_after_A"][k][1]}}
    cnt = {k: int(getattr(lr, k, 0) or 0) for k in ("cusum_reopens", "surprise_supersedes", "other_success_grants",
                                                     "superseded", "retired", "merged", "eliminations", "protected_failures")}
    return {"cls": name, "seed": seed, "secs": round(time.time() - t0, 1), "c_star": c_star, "draws": draws, "counters": cnt}


if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2].split(","); seeds = [int(x) for x in sys.argv[3].split(",") if x.strip()]
    NX = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    jobs = [(n, s, NX) for s in seeds for n in names]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps({"done": f"{r['cls']}/{r['seed']}", "secs": r["secs"]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1)

#!/usr/bin/env python3
"""v0.9 dev probe D2b: does a larger register pool hold DUPLICATE registers per cue (false-novel carving), and do
duplicates explain why 32 registers do worse than 16?  Bandit set A (6 cues), dev seeds 101-104, fixed16 vs fixed32.
After training A: registers per owning cue (carved / committed), misroute rate, accuracy (vote_fam)."""
import json, os, sys
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_d2_recruit as D  # noqa: E402
from world1 import make_bandit_world  # noqa: E402


def job(args):
    name, seed = args
    P = D.P
    P.G.build, P.G.evaluate = D.make_build(name), D.evaluate
    P.G.ARMS["d2-" + name] = dict(kind="osc", triad=True, roles=("native",))
    world = make_bandit_world(seed)
    org, lr = P.G.build("d2-" + name, "native", seed, 0)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    P.G.train(lr, org, world, world.cues("A"), P.G.CFG["per_cue"], rng, rr, False)
    acc, _ = P.G.evaluate(lr, org, world, "A", 0)
    per = {}
    for w, c in lr.owner.items():
        if lr.carved[w]:
            d = per.setdefault(int(c), {"carved": 0, "committed": 0}); d["carved"] += 1; d["committed"] += int(lr.committed[w])
    return {"arm": name, "seed": seed, "acc_A": acc, "per_cue": per, "summary": lr.addressing_summary()}


if __name__ == "__main__":
    jobs = [(a, s) for s in range(101, 105) for a in os.environ.get("D2B_ARMS", "fixed16,fixed32").split(",")]
    rows = []
    with mp.get_context("spawn").Pool(4) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            regs = [v["carved"] for v in r["per_cue"].values()]; com = [v["committed"] for v in r["per_cue"].values()]
            print(f"{r['arm']:8s} s{r['seed']} acc_A {r['acc_A']:.3f} | carved regs per cue {regs} (mean {np.mean(regs):.1f}) committed {com} | misroute {r['summary']['misroute_rate']} recycled {r['summary']['recycled']}", flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", os.environ.get("D2B_OUT", "probe_d2b_dupes.json")), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

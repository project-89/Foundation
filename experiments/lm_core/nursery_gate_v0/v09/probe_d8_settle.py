#!/usr/bin/env python3
"""v0.9 dev probe D8 (dev seeds 101-104): is the W1 organism SETTLE-LIMITED? (Meter dev K: v0.3 EP behaviour gains
+0.33 bits / +0.08 accuracy from 16x longer free settles.) The v0.8 candidate (ChurnV09 churn=none == D5 fixed16) is
trained exactly as in D5/D6; at EVERY evaluation the response is computed at the normal settle length (returned to
the harness, so training and the reported suite values are unchanged) and again at MULT x the settle length (recorded
on the side). Training settles are never changed. Suites: bandit, G1, G2."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d6_churn as D6  # noqa: E402
import dataclasses  # noqa: E402
P = D6.P
MULTS = tuple(int(m) for m in os.environ.get("MULTS", "4").split())
_SIDE = []


def evaluate(learner, org, world, which, key=0):
    base = D6.evaluate(learner, org, world, which, key)
    phys = org.phys                                  # every response path settles for org.phys.query_steps
    for m in MULTS:                                  # (a first version patched the STEPS constant: a no-op, see
        org.phys = dataclasses.replace(phys, query_steps=phys.query_steps * m)   # *_BUGGED_noopPatch.log)
        try:
            _SIDE.append({"which": which, "key": key, "mult": m, "acc": D6.evaluate(learner, org, world, which, key)[0],
                          "acc_x1": base[0]})
        finally:
            org.phys = phys
    return base


def job(args):
    suite, seed = args
    P.G.build, P.G.evaluate = D6.make_build("none"), evaluate
    P.G.ARMS["d8-none"] = dict(kind="osc", triad=True, roles=("native",))
    del _SIDE[:]
    t0 = time.time()
    if suite == "bandit":
        out = P.G.suite_bandit("d8-none", "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_factor("d8-none", "native", seed, P.G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE)}


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    jobs = [(s, seed) for s in ("G2", "G1", "bandit") for seed in seeds]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d8_settle.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "4"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "evals": [(e["which"], e["key"], e["mult"], round(e["acc_x1"], 3), round(e["acc"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

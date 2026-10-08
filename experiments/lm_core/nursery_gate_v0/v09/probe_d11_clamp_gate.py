#!/usr/bin/env python3
"""v0.9 dev probe D11 (dev seeds 101-104): the remaining Gate evidence for the stiff-clamp two-system (D10 v08x16)
before any registration.
  bandit   R2/R4/R5 and A-after-B retention at clamp x4, x16, x32 (dose; v0.8 x1 baseline from D5/D6 fixed16)
  ladder   A12/A24 at clamp x4 and x32 (x16 from D10, x1 from D5/D9)
  G1, G2   frozen and shuffled CONTROLS at clamp x16 (the GEN tokens need max(frozen, shuffled) + 0.15)
  chain    R6 at clamp x16
Every evaluation records the normal (vote_fam) accuracy and the ORGAN-ONLY accuracy on the same presentations."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d10_clamp as D10  # noqa: E402
P = D10.P
D10.ARMS.update({"v08x4": ("v08", 4), "v08x16": ("v08", 16), "v08x32": ("v08", 32)})


def job(args):
    name, suite, role, seed = args
    P.G.build, P.G.evaluate = D10.make_build(name), D10.evaluate
    P.G.ARMS["d11-" + name] = dict(kind="osc", triad=True, roles=("native", "shuffled", "frozen"))
    del D10._SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d11-" + name, role, seed, P.G.CFG["per_cue"])
    elif suite == "bandit":
        out = P.G.suite_bandit("d11-" + name, role, seed, P.G.CFG["per_cue"])
    elif suite == "chain":
        out = P.G.suite_chain("d11-" + name, role, seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_factor("d11-" + name, role, seed, P.G.CFG["per_cue"], suite)
    return {"arm": name, "suite": suite, "role": role, "seed": seed, "secs": round(time.time() - t0, 1), "out": out,
            "side": list(D10._SIDE)}


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    jobs = ([(a, "bandit", "native", s) for s in seeds for a in ("v08x4", "v08x16", "v08x32")]
            + [("v08x16", g, r, s) for s in seeds for g in ("G1", "G2") for r in ("frozen", "shuffled")]
            + [(a, "ladder", "native", s) for s in seeds for a in ("v08x4", "v08x32")]
            + [("v08x16", "chain", "native", s) for s in seeds])
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d11_clamp_gate.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "role": r["role"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["acc"], 3), round(e["organ"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

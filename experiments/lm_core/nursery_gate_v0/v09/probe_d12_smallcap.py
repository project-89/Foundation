#!/usr/bin/env python3
"""v0.9 dev probe D12 (dev seeds 101-104): the OTHER lever from the reciprocity tradeoff. C5: at W1's own clamp the
organ cap t_cap = 0.5 sits 2x past the back-action edge (0.25); an implanted optimal organ at cap 0.0625 reaches 0.876
at 24 cues. Here v0.8 TRAINS at W1's clamp with a small organ cap (training, sleep projection and evaluation all use
it): arms cap0.0625 and cap0.125. Suites ladder, G1, G2, bandit. Every evaluation also records organ-only accuracy.
Compare: v0.8 at cap 0.5 (D5/D8/D9 baselines, exact-regression harness) and v0.8 at clamp x16 (D10/D11)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d6_churn as D6  # noqa: E402
import probe_d10_clamp as D10  # noqa: E402
P = D6.P
CAPS = {"cap0.0625": 0.0625, "cap0.125": 0.125}


def make_build(name):
    def build(arm, role, seed, tag):
        org, lr = D6.make_build("none")(arm, role, seed, tag)
        org.t_cap = CAPS[name]
        return org, lr
    return build


def job(args):
    name, suite, seed = args
    P.G.build, P.G.evaluate = make_build(name), D10.evaluate
    P.G.ARMS["d12-" + name] = dict(kind="osc", triad=True, roles=("native",))
    del D10._SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d12-" + name, "native", seed, P.G.CFG["per_cue"])
    elif suite == "bandit":
        out = P.G.suite_bandit("d12-" + name, "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_factor("d12-" + name, "native", seed, P.G.CFG["per_cue"], suite)
    return {"arm": name, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(D10._SIDE)}


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    jobs = [(a, s, seed) for s in ("ladder", "G2", "G1", "bandit") for seed in seeds for a in CAPS]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d12_smallcap.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["acc"], 3), round(e["organ"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

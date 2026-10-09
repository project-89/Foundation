#!/usr/bin/env python3
"""v0.9 dev probe D13 (dev seeds 101-104): does the stiff-clamp TRAINING gain come from PHASE stiffness (back-action
protection; ReciprocalBackAction) or from sensory AMPLITUDE (organ signal)? (v0.9 Review P2-5.) The v0.8 learner
(ChurnV09 none == D5 fixed16) trained in two bodies from body_modes.py (W1's clamp plus 15x extra force):
  phase16   tangential only, as an exact rotation: untrained |w_P| 2.08 (W1's), phase deviation 0.015 (as full x16)
  amp16     radial only: untrained |w_P| 4.67 (as full x16), phase deviation 0.078 (as W1)
Suites G2, G1, ladder; every evaluation records vote_fam and ORGAN-ONLY accuracy (D10's harness). References on the
same dev seeds: full x16 = D10 (G1 .988/.993, G2 .497/.599, A12 .712/.813, A24 .567/.528); W1 x1 = D5/D8/D9."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d6_churn as D6  # noqa: E402
import probe_d10_clamp as D10  # noqa: E402
import body_modes as BM  # noqa: E402
P = D6.P
MODES = {"phase16": ("phase", 16), "amp16": ("amp", 16)}


def make_build(name):
    def build(arm, role, seed, tag):
        org, lr = D6.make_build("none")(arm, role, seed, tag)
        org.body_mode, org.body_mult = MODES[name]
        return org, lr
    return build


def job(args):
    name, suite, seed = args
    BM.install()
    P.G.build, P.G.evaluate = make_build(name), D10.evaluate
    P.G.ARMS["d13-" + name] = dict(kind="osc", triad=True, roles=("native",))
    del D10._SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d13-" + name, "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_factor("d13-" + name, "native", seed, P.G.CFG["per_cue"], suite)
    return {"arm": name, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(D10._SIDE)}


if __name__ == "__main__":
    jobs = [(a, s, seed) for s in ("G2", "ladder", "G1") for seed in (101, 102, 103, 104) for a in MODES]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d13_phase_amp.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["acc"], 3), round(e["organ"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

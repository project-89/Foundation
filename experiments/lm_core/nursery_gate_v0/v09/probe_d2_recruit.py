#!/usr/bin/env python3
"""v0.9 dev probe D2 (dev seeds 101-104): register recruitment. Learner = the v0.8 candidate (v0.7 two-system, own
replay + sleep, coupling keys theta_new 0.50, reconsolidation gate theta_protect 0.70; training exclusive; evaluation
under the vote_fam read policy). Arms:
  fixed16    v0.8 body (32 hidden, 16 registers)                 -- reproduces the v0.8 candidate
  fixed32    64 hidden, 32 registers, all alive                   -- matched maximum capacity
  grow16_32  64 hidden, 32 registers, 16 alive, recruit on demand -- growth
Suites: ladder (A12, A24: more cues than 16 registers) and bandit (A, B, A after B). Reported: accuracies, registers
alive at the end, recycles, protected failures."""
import json, os, sys, time
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "v08")); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learners_v09 import TwoSystemV09, StructuralGrowthV09  # noqa: E402
ARMS = {"fixed16": dict(body=dict(n_hidden=32, modules=16), n_alive0=None, grow=False),
        "fixed32": dict(body=dict(n_hidden=64, modules=32), n_alive0=None, grow=False),
        "grow16_32": dict(body=dict(n_hidden=64, modules=32), n_alive0=16, grow=True),
        "alive16_in32": dict(body=dict(n_hidden=64, modules=32), n_alive0=16, grow=False),
        "masked16_in32": dict(body=dict(n_hidden=64, modules=32), n_alive0=16, grow=False, mask_dormant=True),
        "sgrow16": dict(body=dict(n_hidden=32, modules=16), structural=True)}
if os.environ.get("D5"):
    ARMS = {k: ARMS[k] for k in ("fixed16", "sgrow16")}
_BUILT = []
_EVAL = P.G.evaluate


def make_build(name):
    def build(arm, role, seed, tag):
        rid = P.G2.ROLES.index(role)
        body = dict(P.G.BODY); body.update(ARMS[name]["body"])
        org = ow.Organism.grow(ow.Body(**body), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
        kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
        kw.update(P.G2.V07); kw.update(replay="own", arbitrate=True, theta_new=0.50)
        if ARMS[name].get("structural"):
            lr = StructuralGrowthV09(frozen=(role == "frozen"), theta_protect=0.70, **kw)
        else:
            lr = TwoSystemV09(frozen=(role == "frozen"), theta_protect=0.70, n_alive0=ARMS[name]["n_alive0"],
                              grow=ARMS[name]["grow"], **kw)
        if ARMS[name].get("mask_dormant"):                 # structurally absent dormant registers: no couplings at all
            regs = lr._regs(org)
            dead = np.concatenate([regs[w] for w in range(len(regs)) if not lr.alive[w]])
            org.mask = org.mask.copy(); org.mask[dead, :] = False; org.mask[:, dead] = False
            C = org.C.copy(); C[dead, :] = 0.0; C[:, dead] = 0.0; org.C = C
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
    P.G.ARMS["d2-" + name] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d2-" + name, "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_bandit("d2-" + name, "native", seed, P.G.CFG["per_cue"])
    lrs = _BUILT[-2:] if suite == "ladder" else _BUILT[-1:]
    return {"arm": name, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out,
            "alive": [int(l.alive.sum()) for l in lrs], "grown": [l.grown for l in lrs],
            "recycled": [l.recycled for l in lrs], "protected": [getattr(l, "protected_failures", 0) for l in lrs]}


if __name__ == "__main__":
    jobs = [(a, s, seed) for seed in range(101, 105) for s in ("ladder", "bandit") for a in ARMS]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps({k: r[k] for k in r if k != "out"} | {"summary": {k: (v.get("after") if isinstance(v, dict) and "after" in v else v) for k, v in r["out"].items() if k in ("A12", "A24", "A_after_A", "B_after_B", "A_after_B")}}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_d5_structural.json" if os.environ.get("D5") else "probe_d2_recruit.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

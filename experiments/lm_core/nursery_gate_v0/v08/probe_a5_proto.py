#!/usr/bin/env python3
"""v0.8 dev probe A5 (dev seeds 101-108): LITERAL PROTOTYPE keys for the address decision (learners_v08, proto=True).
Arms (no-replay, native, W1 bandit suite): p050g / p055g / p060g = prototype keys at theta_new 0.50/0.55/0.60 with the
reconsolidation gate (theta_protect 0.70); p055 = theta 0.55 without the gate. Compare with probe A3 (v07, protect)."""
import json, os, sys, time
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402
from learners_v08 import TwoSystemV08  # noqa: E402
import organism_w1 as ow  # noqa: E402
VARIANTS = {"p050g": (0.50, 0.70), "p055g": (0.55, 0.70), "p060g": (0.60, 0.70), "p055": (0.55, -1.0)}
_BUILT = []


def build(arm, role, seed, tag):
    th, tp = VARIANTS[arm[3:]]
    rid = P.G2.ROLES.index(role)
    org = ow.Organism.grow(ow.Body(**P.G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
    kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(P.G2.V07); kw.update(replay="none", arbitrate=True, theta_new=th)
    lr = TwoSystemV08(frozen=(role == "frozen"), theta_protect=tp, proto=True, **kw)
    _BUILT.append(lr)
    return org, lr


def job(args):
    arm, seed = args
    P.G.build = build
    P.G.ARMS["a5-" + arm] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    out = P.G.suite_bandit("a5-" + arm, "native", seed, P.G.CFG["per_cue"])
    lr = _BUILT[-1]; rv = out.get("revision", {})
    return {"arm": arm, "seed": seed, "secs": round(time.time() - t0, 1), "A": out["A_after_A"], "B": out["B_after_B"],
            "A_after_B": out["A_after_B"], "rev_new": rv.get("changed_new_rule_acc"), "addressing": lr.addressing_summary()}


if __name__ == "__main__":
    jobs = [(a, s) for s in range(101, 109) for a in VARIANTS]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_a5_proto.json"), "w"), indent=1)
    for a in VARIANTS:
        rs = sorted([r for r in rows if r["arm"] == a], key=lambda r: r["seed"])
        f = lambda k: np.round([r[k] for r in rs], 2).tolist()
        print(f"{a:6s} A {f('A')} mean {np.mean([r['A'] for r in rs]):.3f} | A_after_B {np.mean([r['A_after_B'] for r in rs]):.3f} | B {np.mean([r['B'] for r in rs]):.3f} | rev {np.mean([r['rev_new'] for r in rs]):.3f} | misroutes {sum(r['addressing']['misroutes'] for r in rs)}/{sum(r['addressing']['familiar'] for r in rs)} | recycled {sum(r['addressing']['recycled'] for r in rs)}")

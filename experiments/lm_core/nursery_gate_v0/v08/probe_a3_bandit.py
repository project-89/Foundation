#!/usr/bin/env python3
"""v0.8 dev probe A3/A5 (dev seeds 101-108 only): does the v0.8 addressing fix the fast system on the W1 bandit?
Arms (all no-replay, native role, so only the fast system and addressing differ):
  v07        theta_new 0.50, no reconsolidation gate   (v0.7's fast system)
  th060      theta_new 0.60, no gate
  protect    theta_new 0.50, gate theta_protect 0.70
  v08addr    theta_new 0.60, gate theta_protect 0.70
Runs W1's suite_bandit (A, B, retention, revision) unchanged, and the learner's addressing instrumentation.
"""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "two_system")]
import gate_2s as G2  # noqa: E402  (rebinds the W1 harness hooks: ARMS, build, train)
G = G2.G
import organism_w1 as ow  # noqa: E402
from learners_v08 import TwoSystemV08  # noqa: E402

VARIANTS = {"v07": (0.50, -1.0), "th060": (0.60, -1.0), "protect": (0.50, 0.70), "v08addr": (0.60, 0.70)}   # theta_protect -1 = no gate (v0.7 behaviour)
_BUILT = []
_BASE_BUILD = G.build


def build(arm, role, seed, tag):
    if arm.startswith("a3-"):
        th, tp = VARIANTS[arm[3:]]
        rid = G2.ROLES.index(role)
        org = ow.Organism.grow(ow.Body(**G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=G.T_CAP)
        kw = {k: v for k, v in G.LEARNER.items() if k not in ("vigilance",)}
        kw.update(G2.V07); kw.update(replay="none", arbitrate=True, theta_new=th)
        lr = TwoSystemV08(frozen=(role == "frozen"), theta_protect=tp, **kw)
        _BUILT.append(lr)
        return org, lr
    return _BASE_BUILD(arm, role, seed, tag)


def job(args):
    arm, seed = args
    G.build = build
    for name in VARIANTS:
        G.ARMS["a3-" + name] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    out = G.suite_bandit("a3-" + arm, "native", seed, G.CFG["per_cue"])
    lr = _BUILT[-1]
    rv = out.get("revision", {})
    return {"arm": arm, "seed": seed, "secs": round(time.time() - t0, 1), "A": out["A_after_A"], "B": out["B_after_B"],
            "A_after_B": out["A_after_B"], "rev_new": rv.get("changed_new_rule_acc"), "rev_others": rv.get("others_mean_abs_change"),
            "addressing": lr.addressing_summary()}


if __name__ == "__main__":
    jobs = [(a, s) for s in range(101, 109) for a in VARIANTS]
    with mp.get_context("spawn").Pool(8) as pool:
        rows = []
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_a3_bandit.json"), "w"), indent=1)
    import numpy as np
    for a in VARIANTS:
        rs = [r for r in rows if r["arm"] == a]
        f = lambda k: np.round([r[k] for r in sorted(rs, key=lambda r: r["seed"])], 2).tolist()
        print(f"{a:8s} A {f('A')} mean {np.mean([r['A'] for r in rs]):.3f} | A_after_B mean {np.mean([r['A_after_B'] for r in rs]):.3f} | B mean {np.mean([r['B'] for r in rs]):.3f} | rev_new mean {np.mean([r['rev_new'] for r in rs]):.3f} | misroutes {sum(r['addressing']['misroutes'] for r in rs)} / fam {sum(r['addressing']['familiar'] for r in rs)} | protected {sum(r['addressing']['protected_failures'] for r in rs)}")

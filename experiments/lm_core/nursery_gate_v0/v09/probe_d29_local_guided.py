#!/usr/bin/env python3
"""D29 (dev seeds 101-108, G2 and G1, full budget): items 1-2 after v0.9.2. Arms: A = v0.9.2 as registered
(learners_v092.TwoSystemV092); B = LocalCGP (persistent local coherence-gated integrators, local normalization);
C = GuidedLocalCGP (B + rule-organ proposals while a familiar register is uncommitted). Reads: arbitrated (harness)
and rule-only; wake reward; rule proposals; rule-organ size."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v092 as L2  # noqa: E402
import learners_v093_dev as D  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
G = GR.G
CLS = {"A_v092": L2.TwoSystemV092, "B_localCGP": D.LocalCGP, "C_guided_localCGP": D.GuidedLocalCGP}


def job(args):
    arm, suite, seed = args
    t0 = time.time()
    world = G.make_factor_world(seed, suite); tag = 50 if suite == "G1" else 60
    org, lr0 = GR.build(GR.CAND, "native", seed, tag)
    lr = CLS[arm].__new__(CLS[arm]); lr.__dict__.update(lr0.__dict__)
    succ = G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag]), False)
    te = G.evaluate(lr, org, world, "test", 1)[0]; tr = G.evaluate(lr, org, world, "train", 0)[0]
    ro = D18.reads(lr, org, world, lr.T_rule)[0] if lr.T_rule is not None and np.abs(lr.T_rule).any() else None
    return {"arm": arm, "suite": suite, "seed": seed, "test": round(te, 3), "train": round(tr, 3), "rule_only": ro and round(ro, 3),
            "wake_reward": round(succ, 3), "rule_proposed": int(getattr(lr, "rule_proposed", 0)), "rule_nz": int((np.abs(lr.T_rule) > 0).sum()) if lr.T_rule is not None else 0,
            "secs": round(time.time() - t0, 1)}


if __name__ == "__main__":
    jobs = [(a, s, seed) for seed in range(101, 109) for s in ("G2", "G1") for a in CLS]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d29_local_guided.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

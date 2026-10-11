#!/usr/bin/env python3
"""D36 (dev seeds 101-108, G2): isolate the G2 regression (~0.90 -> ~0.83) along the v0.10 class chain
V010 -> V010c -> V010e -> V010h -> V010j, with mechanism counters per run (how often each revision component fires in a
factor world): identity reopens, protected failures, supersedes, recall fixes, retired duplicates, authority size,
committed/carved registers, hops, prototypes, identity prototypes."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v010_dev as V  # noqa: E402
G = GR.G
CLS = ["V010", "V010c", "V010e", "V010h", "V010j"]
_LR = {}


def job(args):
    cname, seed = args
    cls = getattr(V, cname)
    def build(arm, role, s, tag):
        org, lr0 = GR.build(GR.CAND, role, s, tag)
        lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); _LR["lr"] = lr
        return org, lr
    G.build = build
    t0 = time.time()
    o = G.suite_factor(GR.CAND, "native", seed, G.CFG["per_cue"], "G2")
    lr = _LR["lr"]
    cnt = {k: int(getattr(lr, k, 0)) for k in ("identity_reopens", "protected_failures", "superseded", "recall_fixes", "retired", "hops")}
    cnt.update({"authority": len(getattr(lr, "authority", set())), "committed": int(lr.committed.sum()), "carved": int(lr.carved.sum()),
                "protos": len(lr.P_sum), "id_protos": len(getattr(lr, "I_sum", []))})
    return {"cls": cname, "seed": seed, "test": round(o["test_after"], 3), "train": round(o["train_after"], 3), **cnt, "secs": round(time.time() - t0, 1)}


if __name__ == "__main__":
    jobs = [(c, s) for s in range(101, 109) for c in CLS]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d36_g2_regression.json")
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

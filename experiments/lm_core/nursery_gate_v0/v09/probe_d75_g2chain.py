#!/usr/bin/env python3
"""D75: G2 (generalization) and chain (R6) suites for a v0.12 dev class on dev seeds. usage: CLASS SEEDS(comma)"""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import learners_v013_dev as V13  # noqa: E402
G = GR.G
CLS = sys.argv[1]


def build(arm, role, seed, tag):
    org, lr0 = GR.build(GR.CAND, role, seed, tag)
    C = getattr(V13 if CLS.startswith('V013') else V12, CLS); lr = C.__new__(C); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    return org, lr


def job(a):
    suite, seed = a; t0 = time.time()
    G.build = build
    if suite == "G2":
        r = G.suite_factor(GR.CAND, "native", seed, G.CFG["per_cue"], "G2"); out = {"G2": r["test_after"], "G2_train": r["train_after"]}
    else:
        r = G.suite_chain(GR.CAND, "native", seed, G.CFG["per_cue"]); out = {k: v["chained_x_to_a"] for k, v in r.items()}
    return {"cls": CLS, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **out}


if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[2].split(",") if s]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        suites = sys.argv[3].split(",") if len(sys.argv) > 3 else ["G2", "chain"]
        for r in pool.imap_unordered(job, [(s, sd) for s in suites for sd in seeds]):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", f"probe_d75_g2chain_{CLS}.json"), "w"), indent=1)

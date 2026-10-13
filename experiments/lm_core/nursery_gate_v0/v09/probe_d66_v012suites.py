#!/usr/bin/env python3
"""D66 = the v0.12 Gate suites (leak, carrier, r1x, r3x) at FULL budget on dev 101-104. usage: CLASS [OUT_TAG]"""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import suites_v012 as S  # noqa: E402
CLS = sys.argv[1] if len(sys.argv) > 1 else "V012c"


def build(seed):
    org, lr0 = GR.build(GR.CAND, "native", seed, 0)
    C = getattr(V12, CLS); lr = C.__new__(C); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    return org, lr


def job(a):
    suite, seed = a; t0 = time.time()
    fn = {"leak": S.suite_leak, "carrier": S.suite_carrier, "r1x": S.suite_r1x, "r3x": S.suite_r3x}[suite]
    return {"cls": CLS, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **fn(build, seed, GR.G.CFG["per_cue"])}


if __name__ == "__main__":
    jobs = [(s, sd) for s in ("r3x", "carrier", "r1x", "leak") for sd in (101, 102, 103, 104)]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            r["secs"] = r["secs"]; rows.append(r); print(json.dumps(r, default=float), flush=True)
            json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", f"probe_d66_v012suites_{CLS}.json"), "w"), indent=1, default=float)

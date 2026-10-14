#!/usr/bin/env python3
"""D78 = the v0.13 Gate suites (leak13, carrier13, r1y, r3x13 K=3, similar rho 0.8) at FULL budget on dev 101-104.
usage: CLASS"""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import learners_v013_dev as V13  # noqa: E402
import suites_v013 as S  # noqa: E402
CLS = sys.argv[1] if len(sys.argv) > 1 else "V013b"


def build(seed):
    org, lr0 = GR.build(GR.CAND, "native", seed, 80)
    C = getattr(V13, CLS); lr = C.__new__(C); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    return org, lr


def job(a):
    suite, seed = a; t0 = time.time()
    fn = {"leak13": S.suite_leak13, "carrier13": S.suite_carrier13, "r1y": S.suite_r1y, "r3x13": S.suite_r3x13,
          "similar": S.suite_similar}[suite]
    return {"cls": CLS, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **fn(build, seed, GR.G.CFG["per_cue"])}


if __name__ == "__main__":
    jobs = [(s, sd) for s in ("r3x13", "leak13", "r1y", "carrier13", "similar") for sd in (101, 102, 103, 104)]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r, default=float), flush=True)
            json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", f"probe_d78_v013suites_{CLS}.json"), "w"), indent=1, default=float)

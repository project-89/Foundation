#!/usr/bin/env python3
"""Run a list of dev jobs with one worker pool, through run_v014_dev.run_job (same outputs: one JSON per
(class, suite, seed) in v09/artifacts/v014_dev/<tag>/). Jobs whose output already exists are skipped.

Run from v09 with PYTHONPATH=../v15:
  python3 ../v15/queue_dev.py --workers 6 --job TAG CLASS_SPEC SUITE[,SUITE..] SEED[,SEED..] [--job ...]
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
ORDER = {"capacity": 0, "pressure": 1, "bandit": 2, "composed": 3, "chain": 4, "similar14": 5, "G1": 6, "G2": 7}


def run(job):
    import run_v014_dev as R
    return R.run_job(job)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--per-cue", type=int, default=96)
    ap.add_argument("--job", nargs=4, action="append", metavar=("TAG", "CLASS", "SUITES", "SEEDS"), required=True)
    a = ap.parse_args()
    jobs = []
    for tag, spec, suites, seeds in a.job:
        outdir = os.path.join(V09, "artifacts", "v014_dev", tag)
        os.makedirs(outdir, exist_ok=True)
        for su in suites.split(","):
            for sd in seeds.split(","):
                if not os.path.exists(os.path.join(outdir, f"{spec.split(':')[1]}_{su}_{sd}.json")):
                    jobs.append((spec, su, int(sd), a.per_cue, outdir))
    jobs.sort(key=lambda j: ORDER.get(j[1], 9))                     # longest suites first
    print(json.dumps({"jobs": len(jobs)}), flush=True)
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        for name, secs in pool.imap_unordered(run, jobs):
            print(json.dumps({"done": name, "secs": secs}), flush=True)


if __name__ == "__main__":
    main()

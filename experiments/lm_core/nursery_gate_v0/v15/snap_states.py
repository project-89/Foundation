#!/usr/bin/env python3
"""d131 state snapshots: run a v0.14 dev suite for a learner class exactly as run_v014_dev does (make_build + S14.SUITES,
same seeds and streams) and save the learner's FINAL trained state for offline probes (physical addressing).

Output: v09/artifacts/v015_states/<Class>_<suite>_<seed>.pkl (gitignored) =
  {"org": organism checkpoint bytes, "lr": pickled learner, "class", "suite", "seed", "per_cue", "result"}.
Load with organism_w1.Organism.from_checkpoint(d["org"]) and pickle.loads(d["lr"]).

Run from v09 with PYTHONPATH=../v15:
  python3 ../v15/snap_states.py --classes learner_v015:NurseryV015U3 --suites capacity similar14 --seeds 101 102 --workers 2
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, pickle, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path.insert(0, V09)
sys.path.insert(0, HERE)
OUT = os.path.join(V09, "artifacts", "v015_states")


def run(job):
    spec, suite, seed, per_cue = job
    import run_v014_dev as R
    holder = {}
    build = R.make_build(spec)

    def b(s):
        org, lr = build(s)
        holder["org"], holder["lr"] = org, lr
        return org, lr
    t0 = time.time()
    res = R.S14.SUITES[suite](b, seed, per_cue)
    org, lr = holder["org"], holder["lr"]
    name = f"{spec.split(':')[1]}_{suite}_{seed}.pkl"
    tmp = os.path.join(OUT, name + ".tmp")
    with open(tmp, "wb") as f:
        pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5), "class": spec, "suite": suite,
                     "seed": seed, "per_cue": per_cue, "result": res}, f, protocol=5)
    os.replace(tmp, os.path.join(OUT, name))
    return name, round(time.time() - t0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--classes", nargs="+", default=["learner_v015:NurseryV015U3"])
    ap.add_argument("--suites", nargs="+", default=["capacity", "similar14"])
    ap.add_argument("--seeds", type=int, nargs="+", default=[101, 102, 103, 104])
    ap.add_argument("--per-cue", type=int, default=96)
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    gi = os.path.join(OUT, ".gitignore")
    if not os.path.exists(gi):
        open(gi, "w").write("*.pkl\n*.tmp\n")
    jobs = [(c, s, sd, a.per_cue) for c in a.classes for s in a.suites for sd in a.seeds]
    jobs.sort(key=lambda j: {"capacity": 0}.get(j[1], 1))
    print(json.dumps({"jobs": len(jobs)}), flush=True)
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        for name, secs in pool.imap_unordered(run, jobs):
            print(json.dumps({"done": name, "secs": secs}), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Run one dev suite exactly as run_v014_dev.run_job does (same builders, streams and result JSON, written to
artifacts/v014_dev/<TAG>/<Class>_<suite>_<seed>.json) and also save the learner's final trained state to
artifacts/v015_states/<TAG>/<Class>_<suite>_<seed>.pkl for offline read probes (the snap_states.py layout: organism
checkpoint bytes and the pickled learner). Arm suites (bandit, chain, G1, G2): the last organism and learner that
gate_v013.build built; the others: the last make_build call. Suites that evaluate in fresh processes (pressure,
composed) leave the parent's state, not the final one: capture those with capture_eval instead.
argv (run from v09, PYTHONPATH=../v15): TAG CLASS_SPEC SUITE SEED [PER_CUE (default 96)]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import pickle, sys  # noqa: E401,E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import run_v014_dev as R  # noqa: E402


def main():
    tag, spec, suite, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    per_cue = int(sys.argv[5]) if len(sys.argv) > 5 else 96
    outdir = os.path.join(V09, "artifacts", "v014_dev", tag)
    os.makedirs(outdir, exist_ok=True)
    held = {}
    orig_build = R.G13.build

    def build(arm, role, seed_, tag_):
        org, lr = orig_build(arm, role, seed_, tag_)
        held["org"], held["lr"] = org, lr
        return org, lr
    R.G13.build = build
    R.G13.G.build = build
    orig_make_build = R.make_build

    def make_build(spec_):
        b = orig_make_build(spec_)

        def b2(s):
            org, lr = b(s)
            held["org"], held["lr"] = org, lr
            return org, lr
        return b2
    R.make_build = make_build
    name, secs = R.run_job((spec, suite, seed, per_cue, outdir))
    sdir = os.path.join(V09, "artifacts", "v015_states", tag)
    os.makedirs(sdir, exist_ok=True)
    pk = os.path.join(sdir, name.replace(".json", ".pkl"))
    with open(pk + ".tmp", "wb") as f:
        pickle.dump({"org": held["org"].checkpoint_bytes(), "lr": pickle.dumps(held["lr"], protocol=5), "class": spec,
                     "suite": suite, "seed": seed, "per_cue": per_cue}, f, protocol=5)
    os.replace(pk + ".tmp", pk)
    print(name, secs, flush=True)


if __name__ == "__main__":
    main()

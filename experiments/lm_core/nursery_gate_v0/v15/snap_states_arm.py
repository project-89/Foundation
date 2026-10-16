#!/usr/bin/env python3
"""d146 state snapshots for the ARM-based W1 suites (G1, G2 compositional generalization): run the suite exactly as
run_v014_dev does (arm_for + gate_w1.suite_factor) and save the learner's FINAL trained state, capturing the organism
and learner the suite builds (gate_v013.build is wrapped for this process only).

Output: v09/artifacts/v015_states/<Class>_<suite>_<seed>.pkl, same layout as snap_states.py.
argv (run from v09, PYTHONPATH=../v15): CLASS_SPEC SUITE SEED [SEED ...]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import pickle, sys, time  # noqa: E401,E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import run_v014_dev as R  # noqa: E402
G13 = R.G13
OUT = os.path.join(V09, "artifacts", "v015_states")


def main():
    spec, suite, seeds = sys.argv[1], sys.argv[2], [int(s) for s in sys.argv[3:]]
    held = {}
    orig = G13.build

    def build(arm, role, seed, tag):
        org, lr = orig(arm, role, seed, tag)
        held["org"], held["lr"] = org, lr
        return org, lr
    G13.build = build
    G13.G.build = build
    for seed in seeds:
        t0 = time.time()
        res = R.ARM_SUITES[suite](R.arm_for(spec), seed, 96)
        name = f"{spec.split(':')[1]}_{suite}_{seed}.pkl"
        tmp = os.path.join(OUT, name + ".tmp")
        with open(tmp, "wb") as f:
            pickle.dump({"org": held["org"].checkpoint_bytes(), "lr": pickle.dumps(held["lr"], protocol=5), "class": spec,
                         "suite": suite, "seed": seed, "per_cue": 96, "result": res}, f, protocol=5)
        os.replace(tmp, os.path.join(OUT, name))
        print(name, round(time.time() - t0, 1), {k: res[k] for k in ("train_after", "test_after") if k in res}, flush=True)


if __name__ == "__main__":
    main()

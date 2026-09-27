#!/usr/bin/env python3
"""Observational replay of the registered v0.5 checkpoint run (lmw2-a2c0beb3;
v05/artifacts/v05_checkpoint_registered/result.json) with the QC-1 thesis instrument, oscillator arms only.

The replay calls the unchanged v05 gate.run_job. Only the gate's `train` is wrapped: it measures before the set's
first episode, after every BLOCK episodes per cue (the v0.3 cadence: 16 per cue, 96 episodes of the 6-cue set), and
after the set's last episode. Measurement settles copies of the organism's state from dedicated RNG streams
([seed, 41..43, tag]) and never touches org.rng, org.C or the learner, so the trajectory is the registered one;
fidelity is verified per job by final_checkpoint_sha256 (which covers the organism's RNG state) and the rung
accuracies. Amplitude-phase states enter QC-1 with their actual amplitudes |w|.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
V05 = os.path.join(os.path.dirname(HERE), "v05")
sys.path.insert(0, V05)
sys.path.insert(1, os.path.dirname(HERE))
sys.path.insert(2, HERE)

import numpy as np  # noqa: E402

import gate as g5  # noqa: E402
import quotient_capital as qc  # noqa: E402

REGISTERED = os.path.join(V05, "artifacts", "v05_checkpoint_registered", "result.json")
RUNG_KEYS = ("A_pre", "B_pre", "A_after_A", "A_after_B", "B_after_B", "A_restart_process", "final_checkpoint_sha256")
OSC_ARMS = [a for a in g5.ARM_NAMES if g5.ARMS[a]["kind"] == "osc"]
CUE_REPS = 4
REST_REPS = 8
BLOCK = 16

_orig_train = g5.train
_LOG = {}


def measure(org, world, seed, tag):
    cue_rng = np.random.default_rng([seed, 41, tag])
    dyn = np.random.default_rng([seed, 42, tag])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, cue_rng, CUE_REPS)
        cues.append(n); masks.append(m)
    states = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    rest = org.rest(REST_REPS, np.random.default_rng([seed, 43, tag]))
    b = org.body
    blocks = qc.partition(org.N, b.n_hidden, b.modules)
    return {"cue": qc.measure_states(np.angle(states), np.abs(states), org.C, org.mask, blocks),
            "rest": qc.measure_states(np.angle(rest), np.abs(rest), org.C, org.mask, blocks),
            "struct": qc.structural(org.C, org.mask, blocks)}


def train_hooked(learner, org, world, which, rng):
    log = _LOG["cur"]
    seed = log["seed"]
    per_block = BLOCK * len(world.cues(which))

    def cap(label):
        log["qc1"][label] = measure(org, world, seed, len(log["qc1"]))

    cap(f"{which}_0")
    inner = learner.episode
    count = [0]

    def episode(*args, **kw):
        res = inner(*args, **kw)
        count[0] += 1
        if count[0] % per_block == 0:
            cap(f"{which}_{count[0] // len(world.cues(which))}")
        return res

    learner.episode = episode
    try:
        _orig_train(learner, org, world, which, rng)
    finally:
        del learner.episode
    assert count[0] == g5.PER_CUE * len(world.cues(which))


g5.train = train_hooked


def replay_job(job):
    arm, role, seed = job
    _LOG["cur"] = {"seed": seed, "qc1": {}}
    row, secs = g5.run_job(job)
    return row, _LOG["cur"]["qc1"], secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=OSC_ARMS)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    assert qc.canon_sha256() == qc.CANON_SHA256
    assert all(g5.ARMS[x]["kind"] == "osc" for x in a.arms)
    reg = json.load(open(REGISTERED))
    idx = {(r["arm"], r["role"], r["seed"]): r for r in reg["rows"]}
    jobs = [(arm, r, s) for s in a.seeds for arm in a.arms for r in g5.ARMS[arm]["roles"]]
    jobs.sort(key=lambda j: j[1] == "frozen")
    t0 = time.time()
    out_rows = []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, qc1, secs in pool.imap_unordered(replay_job, jobs):
            key = (row["arm"], row["role"], row["seed"])
            r = idx[key]
            fid = {k: row.get(k) == r.get(k) for k in RUNG_KEYS if k in r}
            fid["all"] = all(fid.values())
            keep = {k: row.get(k) for k in ("arm", "role", "seed") + RUNG_KEYS}
            keep.update({"qc1": qc1, "fidelity": fid, "secs": secs})
            out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g5.ARM_NAMES.index(r["arm"]), g5.ALL.index(r["role"])))
    summary = {"version": "v0.5", "registered": os.path.relpath(REGISTERED, HERE), "jobs": len(out_rows),
               "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"summary": summary, "rows": out_rows}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

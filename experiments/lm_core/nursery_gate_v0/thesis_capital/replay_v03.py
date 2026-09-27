#!/usr/bin/env python3
"""Observational replay of the registered v0.3 run (lmw2-9ffaf12f; v03/artifacts/v03_registered/result.json) with
the QC-1 thesis instrument attached at every registered capital checkpoint.

The replay calls the unchanged v03 gate.run_job. Only the gate's `measure` hook is replaced, by a function that
(1) generates the SAME checkpoint states as v03/instrument.measure from the same dedicated RNG streams, (2) recomputes
the original v0.3 canonical readout from them (fidelity: it must equal the registered value exactly), and (3) adds the
QC-1 panel on those states. Measurement never touches org.rng or org.C, so the organism's trajectory is the registered
one; fidelity is verified per job by final_checkpoint_sha256 (which covers the organism's RNG state), the rung
accuracies, and every registered capital readout.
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
V03 = os.path.join(os.path.dirname(HERE), "v03")
sys.path.insert(0, V03)
sys.path.insert(1, os.path.dirname(HERE))
sys.path.insert(2, HERE)

import numpy as np  # noqa: E402

import gate as g3  # noqa: E402
import instrument as ins3  # noqa: E402
import quotient_capital as qc  # noqa: E402

REGISTERED = os.path.join(V03, "artifacts", "v03_registered", "result.json")
RUNG_KEYS = ("A_pre", "B_pre", "A_after_A", "A_after_B", "B_after_B", "A_restart_process", "final_checkpoint_sha256")


def measure_qc1(org, world, seed, tag):
    cue_rng = np.random.default_rng([seed, 31, tag])
    dyn = np.random.default_rng([seed, 32, tag])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, cue_rng, ins3.CUE_REPS)
        cues.append(n); masks.append(m)
    states = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    rest = org.rest(ins3.REST_REPS, np.random.default_rng([seed, 33, tag]))
    Cmag, adj = np.abs(org.C), org.mask
    orig = {"cue": ins3.summarize([ins3.state_metrics(th, Cmag, adj) for th in states]),
            "rest": ins3.summarize([ins3.state_metrics(th, Cmag, adj) for th in rest]),
            "cue_meta": ins3.meta_readout(states, org.body.n_hidden),
            "rest_meta": ins3.meta_readout(rest, org.body.n_hidden),
            "coupling_absmean": round(float(Cmag[adj].mean()), 6),
            "coupling_absmax": round(float(Cmag.max()), 6)}
    b = org.body
    blocks = qc.partition(org.N, b.n_hidden, b.modules)
    orig["qc1"] = {"cue": qc.measure_states(states, np.ones_like(states), org.C, adj, blocks),
                   "rest": qc.measure_states(rest, np.ones_like(rest), org.C, adj, blocks),
                   "struct": qc.structural(org.C, adj, blocks)}
    return orig


g3.measure = measure_qc1


def replay_job(job):
    row, secs = g3.run_job(job)
    return row, secs


def fidelity(row, reg):
    out = {k: row.get(k) == reg.get(k) for k in RUNG_KEYS if k in reg}
    cap_ok = True
    for lab, v in reg["capital"].items():
        mine = {k: vv for k, vv in row["capital"][lab].items() if k != "qc1"}
        cap_ok &= mine == v
    out["capital_readouts"] = cap_ok
    out["all"] = all(out.values())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--bodies", nargs="+", default=list(g3.BODIES))
    ap.add_argument("--roles", nargs="+", default=list(g3.ROLES))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    assert qc.canon_sha256() == qc.CANON_SHA256
    reg = json.load(open(REGISTERED))
    cfg = reg["config"]
    idx = {(r["body"], r["role"], r["seed"]): r for r in reg["rows"]}
    jobs = [(b, r, s, cfg["eta"], cfg["episodes_per_cue"], cfg["a_only"], cfg["init_scale"])
            for s in a.seeds for b in a.bodies for r in a.roles]
    jobs.sort(key=lambda j: ("n_hidden" in g3.BODY_PLANS[j[0]]) * 2 + (j[1] != "frozen"), reverse=True)
    t0 = time.time()
    out_rows = []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(replay_job, jobs):
            key = (row["body"], row["role"], row["seed"])
            fid = fidelity(row, idx[key])
            keep = {k: row.get(k) for k in ("body", "role", "seed") + RUNG_KEYS}
            keep["qc1"] = {lab: v["qc1"] for lab, v in row["capital"].items()}
            keep["fidelity"] = fid
            keep["secs"] = secs
            out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g3.BODIES.index(r["body"]), g3.ROLES.index(r["role"])))
    summary = {"version": "v0.3", "registered": os.path.relpath(REGISTERED, HERE), "jobs": len(out_rows),
               "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"summary": summary, "rows": out_rows}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

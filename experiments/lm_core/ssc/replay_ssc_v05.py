#!/usr/bin/env python3
"""SSC replay of the registered v0.5 checkpoint run: QC-1's bit-exact replay (thesis_capital/replay_v05.py,
unchanged) with SSC added at every capital checkpoint (ssc.ssc_v05, own stream [seed, 62]). Fidelity: QC-1's rung check."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
TC = os.path.join(os.path.dirname(HERE), "nursery_gate_v0", "thesis_capital")
sys.path.insert(0, TC); sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import replay_v05 as base  # noqa: E402  (hooks g5.train; measure is looked up in base's namespace at call time)
import ssc as S  # noqa: E402
import organism as om  # noqa: E402
g5, qc = base.g5, base.qc
_orig_measure = base.measure


def measure_ssc(org, world, seed, tag):
    res = _orig_measure(org, world, seed, tag)
    res["ssc"] = S.ssc_v05(org, world, seed, om)
    return res


base.measure = measure_ssc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=base.OSC_ARMS)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    assert qc.canon_sha256() == qc.CANON_SHA256
    reg = json.load(open(base.REGISTERED))
    idx = {(r["arm"], r["role"], r["seed"]): r for r in reg["rows"]}
    jobs = [(arm, r, s) for s in a.seeds for arm in a.arms for r in g5.ARMS[arm]["roles"]]
    jobs.sort(key=lambda j: j[1] == "frozen")
    t0, out_rows = time.time(), []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, qc1, secs in pool.imap_unordered(base.replay_job, jobs):
            key = (row["arm"], row["role"], row["seed"]); r = idx[key]
            fid = {k: row.get(k) == r.get(k) for k in base.RUNG_KEYS if k in r}
            ssc = {lab: d.pop("ssc") for lab, d in qc1.items()}
            fid["all"] = all(fid.values())
            keep = {k: row.get(k) for k in ("arm", "role", "seed") + base.RUNG_KEYS}
            keep.update({"qc1": qc1, "ssc": ssc, "fidelity": fid, "secs": secs}); out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g5.ARM_NAMES.index(r["arm"]), g5.ALL.index(r["role"])))
    summary = {"version": "v0.5", "jobs": len(out_rows), "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "ssc_reps": S.REPS, "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"summary": summary, "rows": out_rows}, open(a.out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

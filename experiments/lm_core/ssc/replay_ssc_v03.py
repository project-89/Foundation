#!/usr/bin/env python3
"""SSC replay of the registered v0.3 run: QC-1's bit-exact replay (thesis_capital/replay_v03.py, unchanged) with SSC
added at every capital checkpoint (ssc.ssc_v03, own stream [seed, 61]; never touches org.rng or org.C). Fidelity:
QC-1's registered-rung and capital-readout checks with the qc1 and ssc keys excluded."""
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
import replay_v03 as base  # noqa: E402  (sets g3.measure = measure_qc1 and the v03 import paths)
import ssc as S  # noqa: E402
import organism as om  # noqa: E402
g3, ins3, qc = base.g3, base.ins3, base.qc


def measure_ssc(org, world, seed, tag):
    res = base.measure_qc1(org, world, seed, tag)
    res["ssc"] = S.ssc_v03(org, world, seed, om)
    return res


g3.measure = measure_ssc


def fidelity(row, reg):
    out = {k: row.get(k) == reg.get(k) for k in base.RUNG_KEYS if k in reg}
    ok = True
    for lab, v in reg["capital"].items():
        ok &= {k: vv for k, vv in row["capital"][lab].items() if k not in ("qc1", "ssc")} == v
    out["capital_readouts"] = ok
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
    reg = json.load(open(base.REGISTERED)); cfg = reg["config"]
    idx = {(r["body"], r["role"], r["seed"]): r for r in reg["rows"]}
    jobs = [(b, r, s, cfg["eta"], cfg["episodes_per_cue"], cfg["a_only"], cfg["init_scale"])
            for s in a.seeds for b in a.bodies for r in a.roles]
    jobs.sort(key=lambda j: ("n_hidden" in g3.BODY_PLANS[j[0]]) * 2 + (j[1] != "frozen"), reverse=True)
    t0, out_rows = time.time(), []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(base.replay_job, jobs):
            key = (row["body"], row["role"], row["seed"])
            fid = fidelity(row, idx[key])
            keep = {k: row.get(k) for k in ("body", "role", "seed") + base.RUNG_KEYS}
            keep["qc1"] = {lab: v["qc1"] for lab, v in row["capital"].items()}
            keep["ssc"] = {lab: v["ssc"] for lab, v in row["capital"].items()}
            keep.update({"fidelity": fid, "secs": secs}); out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g3.BODIES.index(r["body"]), g3.ROLES.index(r["role"])))
    summary = {"version": "v0.3", "jobs": len(out_rows), "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "ssc_reps": S.REPS, "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"summary": summary, "rows": out_rows}, open(a.out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

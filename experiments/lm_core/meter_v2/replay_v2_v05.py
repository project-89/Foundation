#!/usr/bin/env python3
"""Meter v2 replay of the registered v0.5 checkpoint run: QC-1's bit-exact replay (thesis_capital/replay_v05.py,
unchanged) with the v2 panel added at every capital checkpoint. Cue states are regenerated from QC-1's streams
([seed, 41/42, tag]); S_REST rest settles come from a new stream [seed, 45, tag]. Fidelity: QC-1's rung check plus
reproduced_qc1 (regenerated cue states give QC-1's replay Q_C to 1e-7)."""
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
import v2_panel as v2p  # noqa: E402
g5, qc = base.g5, base.qc
_orig_measure = base.measure


def measure_v2(org, world, seed, tag):
    res = _orig_measure(org, world, seed, tag)
    cue_rng = np.random.default_rng([seed, 41, tag]); dyn = np.random.default_rng([seed, 42, tag])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, cue_rng, base.CUE_REPS); cues.append(n); masks.append(m)
    states = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    rest = org.rest(v2p.S_REST, np.random.default_rng([seed, 45, tag]))
    b = org.body
    blocks = qc.partition(org.N, b.n_hidden, b.modules)
    p = v2p.panel(np.angle(states), np.abs(states), np.angle(rest), np.abs(rest), org.C, org.mask, blocks)
    p["reproduced_qc1"] = bool(abs(p["cue"]["Q_C_canon"] - res["cue"]["Q_C"]) <= 1e-7)
    res["v2"] = p
    return res


base.measure = measure_v2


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
            v2 = {lab: d.pop("v2") for lab, d in qc1.items()}
            fid["reproduced_qc1"] = all(v["reproduced_qc1"] for v in v2.values())
            fid["all"] = all(fid.values())
            keep = {k: row.get(k) for k in ("arm", "role", "seed") + base.RUNG_KEYS}
            keep.update({"qc1": qc1, "v2": v2, "fidelity": fid, "secs": secs}); out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g5.ARM_NAMES.index(r["arm"]), g5.ALL.index(r["role"])))
    summary = {"version": "v0.5", "jobs": len(out_rows), "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "s_rest": v2p.S_REST, "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"summary": summary, "rows": out_rows}, open(a.out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

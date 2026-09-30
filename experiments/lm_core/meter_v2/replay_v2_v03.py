#!/usr/bin/env python3
"""Meter v2 replay of the registered v0.3 run: QC-1's bit-exact replay (thesis_capital/replay_v03.py, unchanged) with
the v2 panel added at every capital checkpoint. The panel regenerates QC-1's cue states from the same dedicated streams
([seed, 31/32, tag]) and draws S_REST rest settles from a new stream [seed, 35, tag]; nothing touches org.rng or org.C.
Per job: registered fidelity (QC-1's check, with the qc1 and v2 keys excluded) and reproduced_qc1 (the regenerated cue
states give QC-1's registered-replay Q_C to 1e-7)."""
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
import v2_panel as v2p  # noqa: E402
g3, ins3, qc = base.g3, base.ins3, base.qc


def measure_v2(org, world, seed, tag):
    res = base.measure_qc1(org, world, seed, tag)
    cue_rng = np.random.default_rng([seed, 31, tag]); dyn = np.random.default_rng([seed, 32, tag])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, cue_rng, ins3.CUE_REPS); cues.append(n); masks.append(m)
    states = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    rest = org.rest(v2p.S_REST, np.random.default_rng([seed, 35, tag]))
    b = org.body
    blocks = qc.partition(org.N, b.n_hidden, b.modules)
    p = v2p.panel(states, np.ones_like(states), rest, np.ones_like(rest), org.C, org.mask, blocks)
    p["reproduced_qc1"] = bool(abs(p["cue"]["Q_C_canon"] - res["qc1"]["cue"]["Q_C"]) <= 1e-7)
    res["v2"] = p
    return res


g3.measure = measure_v2


def fidelity(row, reg):
    out = {k: row.get(k) == reg.get(k) for k in base.RUNG_KEYS if k in reg}
    ok = True
    for lab, v in reg["capital"].items():
        ok &= {k: vv for k, vv in row["capital"][lab].items() if k not in ("qc1", "v2")} == v
    out["capital_readouts"] = ok
    out["reproduced_qc1"] = all(row["capital"][lab]["v2"]["reproduced_qc1"] for lab in row["capital"])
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
            keep["v2"] = {lab: v["v2"] for lab, v in row["capital"].items()}
            keep.update({"fidelity": fid, "secs": secs}); out_rows.append(keep)
            print(json.dumps({"done": "/".join(map(str, key)), "fidelity": fid["all"], "secs": secs}), flush=True)
    out_rows.sort(key=lambda r: (r["seed"], g3.BODIES.index(r["body"]), g3.ROLES.index(r["role"])))
    summary = {"version": "v0.3", "jobs": len(out_rows), "fidelity_all": all(r["fidelity"]["all"] for r in out_rows),
               "canon_sha256": qc.canon_sha256(), "s_rest": v2p.S_REST, "wall_seconds": round(time.time() - t0, 1)}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"summary": summary, "rows": out_rows}, open(a.out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

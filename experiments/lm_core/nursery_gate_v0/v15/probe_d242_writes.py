#!/usr/bin/env python3
"""d242 probe (a diagnosis, no criterion): with match tracking, which B trials still write into A's registers?

d241's rule re-files a failed read on a mature register that matches the cue below V_WRITE. Three paths can still
write a B trial into an A register:
  SUCCESS   the read was right (B's answer equals the register's): the trial is written in place, whatever the match
  REVISE    the read failed and the match was >= V_WRITE (or the register was young): corrected in place
  REFILED   the read failed, the search ran again, and it accepted another A register (its match only had to beat the
            first register's match by 0.001)
The probe replays suite_retain_revise's A then B training (same streams as the suite) and logs, per B trial, the
register that answered, the outcome, the register written (after_trial's choice) and that register's pre-trial key
match and maturity. Counts are per seed; nothing is evaluated.
usage: probe_d242_writes.py [--seeds 101,...] [--variants lv-resC-cal-L4-MT] [--workers 2] [--out DIR]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from physical_filing import N_MATURE, V_WRITE  # noqa: E402
from test_minimal_scaffold import make, make_bandit_world, train  # noqa: E402

OUT_DEFAULT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d242_write_probe")


def job(args):
    seed, variant = args
    t0 = time.time()
    world = make_bandit_world(seed)
    sc = make(seed, variant, world)
    rng = np.random.default_rng([seed, 7])
    T.evaluate(sc, world, "A", 0)                      # the suite's A_pre evaluation advances the living trajectory
    train(sc, world, world.cues("A"), T.CFG["per_cue"], rng)
    regsA = {int(r) for r in np.where(sc.carved)[0]}
    T.evaluate(sc, world, "A", 0)
    T.evaluate(sc, world, "B", 1)
    log = []
    orig_after = sc.after_trial
    regs = sc._registers()

    def logged_after(reg, cue, mask, success):
        undo = getattr(sc, "_undo", None)
        pre = None
        if undo is not None:
            C0, n0, carved0, _, c, m = undo
            u = np.where(m, np.exp(1j * c), 0.0)
            K = C0[np.ix_(regs[reg], np.arange(0, 16))]
            pre = (float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12))),
                   int(n0[reg]), bool(carved0[reg]))
        mt0 = sc.addr_stats.get("mt_events", 0)
        out = orig_after(reg, cue, mask, success)
        refiled = sc.addr_stats.get("mt_events", 0) > mt0
        log.append({"answered": int(reg), "success": bool(success), "written": int(out) if sc._accepted else None,
                    "refiled": refiled, "pre_match": None if pre is None else pre[0],
                    "pre_n": None if pre is None else pre[1]})
        return out

    sc.after_trial = logged_after
    train(sc, world, world.cues("B"), T.CFG["per_cue"], rng)
    del sc.after_trial
    into_A = [e for e in log if e["written"] in regsA]
    path = Counter()
    for e in into_A:
        if e["refiled"]:
            path["refiled_into_A"] += 1
        elif e["success"]:
            path["success_in_place"] += 1
        elif e["pre_n"] is not None and e["pre_n"] < N_MATURE:
            path["young_in_place"] += 1
        else:
            path["revise_strong_match"] += 1
    return {"seed": seed, "variant": variant, "B_trials": len(log), "written_into_A": len(into_A), "paths": dict(path),
            "refiled": sum(e["refiled"] for e in log), "refiled_no_write": sum(e["refiled"] and e["written"] is None
                                                                               for e in log),
            "success_into_A_weak_match": sum(1 for e in into_A if e["success"] and e["pre_match"] is not None
                                             and e["pre_match"] < V_WRITE),
            "seconds": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102,103,104,105,106,107,108")
    ap.add_argument("--variants", default="lv-resC-cal-L4-MT")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    jobs = [(int(s), v) for v in a.variants.split(",") for s in a.seeds.split(",")]
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for r in pool.imap_unordered(job, jobs):
            with open(os.path.join(a.out, f"write_probe_{r['variant']}_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"{r['variant']:18s} {r['seed']} B trials {r['B_trials']} written into A {r['written_into_A']} "
                  f"{r['paths']} refiled {r['refiled']} (no write {r['refiled_no_write']}) "
                  f"success-into-A below V_WRITE {r['success_into_A_weak_match']} ({r['seconds']}s)", flush=True)


if __name__ == "__main__":
    main()

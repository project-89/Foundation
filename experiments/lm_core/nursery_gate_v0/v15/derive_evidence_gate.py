#!/usr/bin/env python3
"""Evidence-gated revision, checked on held-out seeds before the d250 test (DESIGN 11.32; seeds 201-208; a mechanism
check, not a test).

Runs test_minimal_scaffold.suite_retain_revise (the exact retain + revise procedure) for lv-resC-cal-L4-MV583-FEMS and
lv-resC-cal-L4-MV583-FEMSG, and reports per seed: A kept, B after B, retain and revise passes, the revised cue's score on
its new rule, and the gate's counters (collisions refiled, own-looking failures held, gates opened, refiles that found
no register).
Expected, stated before the run: FEMSG's A kept is >= FEMS's - 0.02 on every seed and >= 0.85 on >= 7/8; FEMSG passes
revise on at least FEMS's count - 1; at least one gate opens in every run whose revision passes.
--arm g2 (d251): FEMS against lv-resC-cal-L4-MV583-FEMSG2 (the corrected gate). Expected, stated before that run:
FEMSG2 passes retain on >= 7/8 with A kept >= 0.85 on >= 7/8, and revise on >= FEMS's count - 1 (7 - 1 = 6).
(Result for g2: retain 8/8, A kept >= 0.95, revise 6/8; all three expectations hold. On the two misses the refiled copy
won the training episodes while the old register still won evaluation.)
--arm g3 (d251): FEMS against lv-resC-cal-L4-MV583-FEMSG3 (g2 plus contradiction evidence and retirement). Expected,
stated before that run: retain >= 7/8 with A kept >= 0.85 on >= 7/8, and revise >= 7/8.
(Result for g3: retain 8/8, revise 5/8: the expectation fails, and g3 is dropped.)
--arm g4 (d251): FEMS against lv-resC-cal-L4-MV583-FEMSG4 (g2 counting only failures of the remembered action: a failed
read whose register stores the rewarded answer is a read error, corrected as before). Expected, stated before that run:
retain >= 7/8 with A kept >= 0.85 on >= 7/8, and revise >= 7/8.
usage: derive_evidence_gate.py [--workers 8] [--arm g|g2|g3|g4]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402

SEEDS = tuple(range(201, 209))
ARMS = ("lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FEMSG")
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d250_evidence_gate", "derive_evidence_gate.json")


def job(args):
    seed, arm = args
    r = T.suite_retain_revise(seed, arm, T.CFG["per_cue"])
    a = r["routing"].get("address") or {}
    return {"seed": seed, "arm": arm, "A_kept": r["A_kept"], "B": r["B_after_B"], "retain": bool(r["retain_pass"]),
            "revise": bool(r["revise_pass"]), "new_rule": r["revision"]["changed_new_rule"],
            "worst_drop": r["revision"]["worst_drop"],
            "gate": {k: a.get(k, 0) for k in ("eg_refiled", "eg_held", "eg_opened", "eg_refile_none", "eg_contradicted",
                                              "eg_retired", "eg_read_errors")},
            "no_accept": a.get("no_accept"), "carved": a.get("carved")}


def main():
    global ARMS, OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--arm", default="g", choices=("g", "g2", "g3", "g4"))
    a = ap.parse_args()
    if a.arm in ("g2", "g3", "g4"):
        ARMS = ("lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FEMSG" + a.arm[1])
        OUT = OUT.replace(".json", f"_{a.arm}.json")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = sorted(pool.imap_unordered(job, [(s, arm) for arm in ARMS for s in SEEDS]), key=lambda r: (r["arm"], r["seed"]))
    by = {(r["arm"], r["seed"]): r for r in res}
    for arm in ARMS:
        rows = [by[(arm, s)] for s in SEEDS]
        print(f"{arm}: retain {sum(r['retain'] for r in rows)}/8, revise {sum(r['revise'] for r in rows)}/8; A kept "
              f"{[round(r['A_kept'], 2) for r in rows]}; B {[round(r['B'], 2) for r in rows]}; new rule "
              f"{[round(r['new_rule'], 2) for r in rows]}; no-accepts {[r['no_accept'] for r in rows]}")
        if arm.endswith(("G", "G2", "G3", "G4")):
            print("   gate per run (refiled/held/opened/refile-none): "
                  + " ".join(f"{r['gate']['eg_refiled']}/{r['gate']['eg_held']}/{r['gate']['eg_opened']}/"
                             f"{r['gate']['eg_refile_none']}" for r in rows))
    f, g = ARMS
    k1 = all(by[(g, s)]["A_kept"] >= by[(f, s)]["A_kept"] - 0.02 for s in SEEDS)
    k2 = sum(by[(g, s)]["A_kept"] >= 0.85 for s in SEEDS) >= 7
    k3 = sum(by[(g, s)]["revise"] for s in SEEDS) >= sum(by[(f, s)]["revise"] for s in SEEDS) - 1
    k4 = all(by[(g, s)]["gate"]["eg_opened"] >= 1 for s in SEEDS if by[(g, s)]["revise"])
    if a.arm == "g":
        print(f"expected: A kept >= FEMS - 0.02 on every seed {k1}; >= 0.85 on >= 7/8 {k2}; revise >= FEMS - 1 {k3}; "
              f"a gate opens in every passing revision {k4}")
    elif a.arm == "g2":
        k5 = sum(by[(g, s)]["retain"] for s in SEEDS) >= 7
        print(f"expected (g2): retain >= 7/8 {k5}; A kept >= 0.85 on >= 7/8 {k2}; revise >= FEMS - 1 {k3}")
    else:
        k5 = sum(by[(g, s)]["retain"] for s in SEEDS) >= 7
        k6 = sum(by[(g, s)]["revise"] for s in SEEDS) >= 7
        print(f"expected ({a.arm}): retain >= 7/8 {k5}; A kept >= 0.85 on >= 7/8 {k2}; revise >= 7/8 {k6}; contradictions/"
              f"retirements per run {[(by[(g, s)]['gate']['eg_contradicted'], by[(g, s)]['gate']['eg_retired']) for s in SEEDS]}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

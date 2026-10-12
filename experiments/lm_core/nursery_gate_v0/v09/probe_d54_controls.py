#!/usr/bin/env python3
"""D54 = the candidate's FROZEN and SHUFFLED control roles (V010z4) at full budget on dev seeds 101-104 (bandit + G2):
the R2/R4/R5 and GEN criteria compare the native arm against these, never run in dev before."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v010 as V  # noqa: E402
G = GR.G


def job(args):
    suite, seed, role = args
    def build(arm, role_, s, tag):
        org, lr0 = GR.build(GR.CAND, role_, s, tag)
        lr = V.V010z4.__new__(V.V010z4); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
        return org, lr
    G.build = build
    t0 = time.time()
    if suite == "bandit":
        o = G.suite_bandit(GR.CAND, role, seed, G.CFG["per_cue"])
        out = {"A": o["A_after_A"], "B": o["B_after_B"], "A_pre": o["A_pre"],
               "rev_new": o.get("revision", {}).get("changed_new_rule_acc")}
    else:
        o = G.suite_factor(GR.CAND, role, seed, G.CFG["per_cue"], suite)
        out = {"test": o["test_after"], "train": o["train_after"]}
    return {"suite": suite, "seed": seed, "role": role, "secs": round(time.time() - t0, 1), **out}


if __name__ == "__main__":
    jobs = [(s, sd, ro) for ro in ("shuffled", "frozen") for s in ("bandit", "G2") for sd in (101, 102, 103, 104)]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d54_controls.json")
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

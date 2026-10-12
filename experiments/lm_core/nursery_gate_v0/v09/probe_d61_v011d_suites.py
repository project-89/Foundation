#!/usr/bin/env python3
"""D61 = V011d (gated engagement) on the non-bandit suites: G2 + chain on dev 101-108, G1 + ladder on 101-104 (gating changes training dynamics everywhere)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v011_dev as V11  # noqa: E402
G = GR.G
_LAST = {}


def job(args):
    suite, seed = args
    def build(arm, role, s, tag):
        org, lr0 = GR.build(GR.CAND, role, s, tag)
        lr = V11.V011d.__new__(V11.V011d); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); _LAST["lr"] = lr
        return org, lr
    G.build = build
    t0 = time.time()
    if suite == "bandit":
        o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"]); rv = o["revision"]
        gain = o["A_after_A"] - o["A_pre"]
        out = {"A": o["A_after_A"], "B": o["B_after_B"], "A_after_B": o["A_after_B"], "gain_kept": (o["A_after_B"] - o["A_pre"]) / gain if gain > 0 else None,
               "rev_new": rv["changed_new_rule_acc"], "rev_others": rv["others_mean_abs_change"], "rev_restored": rv["changed_after_delay_restore"],
               "rev_old_restored": rv["old_rule_after_delay_restore"], "rev_curve": rv["train_success_curve"]}
    elif suite == "ladder":
        o = G.suite_ladder(GR.CAND, "native", seed, G.CFG["per_cue"])
        out = {"A12": o["A12"]["after"], "A24": o["A24"]["after"]}
    elif suite == "chain":
        o = G.suite_chain(GR.CAND, "native", seed, G.CFG["per_cue"])
        out = {v: o[v]["chained_x_to_a"] for v in o} | {"CHAIN_o": o["CHAIN"]["B_prime_o_to_a"]}
    else:
        o = G.suite_factor(GR.CAND, "native", seed, G.CFG["per_cue"], suite)
        out = {"test": o["test_after"], "train": o["train_after"]}
    lr_ = _LAST.get("lr")
    if lr_ is not None and suite not in ("chain", "ladder"):
        out.update({k: int(getattr(lr_, k, 0)) for k in ("cusum_reopens", "surprise_supersedes", "retired", "superseded", "merged", "eliminations", "other_success_grants")})
        out["id_binds"] = len(getattr(lr_, "id_bind_vec", [])); out["rewrite_writes"] = getattr(lr_, "rewrite_writes", []); out["rewrite_capped"] = int(getattr(lr_, "rewrite_capped", 0))
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in out.items()}}


if __name__ == "__main__":
    jobs = [(s, sd) for s, sds in (("G2", range(101, 109)), ("chain", range(101, 109)), ("G1", range(101, 105)), ("ladder", range(101, 105))) for sd in sds]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d61_v011d_suites.json")
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

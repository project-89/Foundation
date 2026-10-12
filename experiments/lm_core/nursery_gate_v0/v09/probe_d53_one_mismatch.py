#!/usr/bin/env python3
"""D53 = the registered ablation v010-one-mismatch (V010z4 with ALPHA = 1: the evidence gate removed) on dev 101-108 (bandit + G2), to set the EVIDENCE_GATE_PROTECTS_G2 prior: G2 + bandit on dev 101-108, chain on 101-104. D35n = V010j on UNTUNED dev seeds 105-108 (all suites): the R5 variants were iterated on 101-104. D35m = D35 with V010j (clear-and-rewrite supersede). D35k = D35 with V010i (identity-routed authority read). D35j = D35 with V010h (coarse theta* clusters for the rule organ; fine size-aware identity table for revision). D35i = D35 with V010g (L1-law size-aware prototype joining). D35g = D35 with V010f (key-based register identity). D35f = D35 with V010e (stimulus-identity reopen gate; robust supersede). D35e = D35 with V010d (authority read at theta_new; retire duplicates; same-stimulus confirmation). D35d = D35 with V010c (recall-error vs rule-change; ambiguous-failure confirmation). D35b = D35 with V010b (write-until-verified supersede, authority read). D35 (dev seeds 101-104): the v0.10 dev learner (learners_v010_dev.V010: R5 supersede revision + R6 guarded
re-addressing hop + fast-system read for familiar committed cues) on the bandit suite (R2/R4/R5 quantities), the chain
suite (R6) and G2/G1 (regression), with the harness's own evaluate (the V010 read)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import learners_v010_dev as V  # noqa: E402
G = GR.G
_LAST = {}


class OneMismatch(V.V010z4):
    ALPHA = 1.0


def job(args):
    suite, seed = args
    def build(arm, role, s, tag):
        org, lr0 = GR.build(GR.CAND, role, s, tag)
        lr = OneMismatch.__new__(OneMismatch); lr._org_ref = None; lr.__dict__.update(lr0.__dict__); _LAST["lr"] = lr
        return org, lr
    G.build = build
    t0 = time.time()
    if suite == "bandit":
        o = G.suite_bandit(GR.CAND, "native", seed, G.CFG["per_cue"]); rv = o["revision"]
        gain = o["A_after_A"] - o["A_pre"]
        out = {"A": o["A_after_A"], "B": o["B_after_B"], "A_after_B": o["A_after_B"], "gain_kept": (o["A_after_B"] - o["A_pre"]) / gain if gain > 0 else None,
               "rev_new": rv["changed_new_rule_acc"], "rev_others": rv["others_mean_abs_change"], "rev_restored": rv["changed_after_delay_restore"],
               "rev_old_restored": rv["old_rule_after_delay_restore"], "rev_curve": rv["train_success_curve"]}
    elif suite == "chain":
        o = G.suite_chain(GR.CAND, "native", seed, G.CFG["per_cue"])
        out = {v: o[v]["chained_x_to_a"] for v in o} | {"CHAIN_o": o["CHAIN"]["B_prime_o_to_a"]}
    else:
        o = G.suite_factor(GR.CAND, "native", seed, G.CFG["per_cue"], suite)
        out = {"test": o["test_after"], "train": o["train_after"]}
    lr_ = _LAST.get("lr")
    if lr_ is not None and suite != "chain":
        out.update({k: int(getattr(lr_, k, 0)) for k in ("cusum_reopens", "surprise_supersedes", "retired", "superseded", "merged", "eliminations", "other_success_grants")})
        out["id_binds"] = len(getattr(lr_, "id_bind_vec", [])); out["rewrite_writes"] = getattr(lr_, "rewrite_writes", []); out["rewrite_capped"] = int(getattr(lr_, "rewrite_capped", 0))
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in out.items()}}


if __name__ == "__main__":
    jobs = [(s, sd) for s, sds in (("G2", range(101, 109)), ("bandit", range(101, 109))) for sd in sds]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d53_one_mismatch.json")
    with mp.get_context("spawn").Pool(6) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)

#!/usr/bin/env python3
"""Registered v0.9.1 harness: v0.9's harness (gate_v09.py on ../two_system/gate_2s.py: W1 world, suites, criteria,
sleep hook) with the v0.9.1 arms. Nothing in W1, gate_2s or gate_v09 is modified.
CANDIDATE v091-candidate = learners_v091.TwoSystemV091 (dev D17b): v0.9's learner and body (clamp x16) training
unchanged (the dense EP organ = the MEMORIZER) + the DERIVED CONSISTENCY ORGAN (the GENERALIZER; zero fitted
parameters: theta* from the L1 law, rho*(N_eff) from Lean ConsistencyThreshold) + familiarity ARBITRATION from a
persistent prototype table with an archive-derived threshold, rule abstention, gated read.
Arms: v091-candidate (native/shuffled/frozen); v09-candidate (the registered predecessor, its organ read, paired);
v091-no-rule (v0.9 learner + gated read = dev D14: isolates the rule organ + arbitration); v091-no-replay,
v091-random-replay (consolidation controls); twin-cls and twin-rule (the FAIR DIGITAL TWINS of the candidate's own
algorithm: reward-only, no cue identity, same derived thresholds; storage NOT matched -- an unconstrained reference);
mlp-policy (a trained network, reward-only, dev-tuned); kv-equal-bytes (capacity = the candidate's plastic bytes incl.
the rule organ and the prototype bound) and reservoir (all roles)."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
import learners_v091 as L91  # noqa: E402
import baselines_v091 as BL  # noqa: E402
from baselines_w1 import KVReward  # noqa: E402
G, G2, ROLES = GV.G, GV.G2, GV.ROLES
CAND = "v091-candidate"
V09 = "v09-candidate"
MLP_CFG = dict(rule="qreg", lr=0.1, temp=0.1, hidden=128)          # dev-tuned (tune_baselines_v091.json: best G1)


def plastic_bytes_v091():
    return G2.plastic_bytes_2s() + 16 * 120 * 16 + L91.N_PROTO_MAX * G.KV_ENTRY_BYTES


ARMS = {
    CAND: dict(kind="osc", v091="cls", roles=ROLES, candidate=True),
    V09: dict(GV.ARMS[V09], roles=("native",), candidate=False),
    "v091-no-rule": dict(kind="osc", v091="no-rule", roles=("native",)),
    "v091-no-replay": dict(kind="osc", v091="cls", replay="none", roles=("native",)),
    "v091-random-replay": dict(kind="osc", v091="cls", replay="random", roles=("native",)),
    "twin-cls": dict(kind="twin", memory=True, roles=("native",)),
    "twin-rule": dict(kind="twin", memory=False, roles=("native",)),
    "mlp-policy": dict(kind="mlp", roles=("native",)),
    "kv-equal-bytes": dict(kind="kv", roles=ROLES),
    "reservoir": dict(GV.ARMS["reservoir"]),
}
_V09_BUILD = GV.build


def build(arm, role, seed, tag):
    a = ARMS[arm]
    rid = ROLES.index(role)
    if a["kind"] == "twin":
        t = BL.TwinAdaptive(memory=a["memory"], frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)
        return None, t
    if a["kind"] == "mlp":
        return None, BL.MLPPolicy(frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag, **MLP_CFG)
    if a["kind"] == "kv":
        return None, KVReward(plastic_bytes_v091() // G.KV_ENTRY_BYTES, frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)
    if "v091" not in a:
        return _V09_BUILD(arm, role, seed, tag)
    org, lr0 = _V09_BUILD(V09, role, seed, tag)                 # v0.9 body (clamp x16) and learner config
    if "replay" in a:
        lr0.replay = a["replay"]
    if a["v091"] == "no-rule":
        lr = L91.TwoSystemV091Heb.__new__(L91.TwoSystemV091Heb); lr.__dict__.update(lr0.__dict__)
        lr.sleep = lambda org, world, _lr=lr0: type(lr0).sleep(lr, org, world)          # v0.9's EP sleep
        lr.read_policy = "organ_gated"
        return org, lr
    lr = L91.TwoSystemV091.__new__(L91.TwoSystemV091); lr.__dict__.update(lr0.__dict__)
    lr._init_v091()
    return org, lr


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build
GV.build = build
GV.CAND = CAND


def run_job(job):
    row, secs = G.run_job(job)
    if job[0] == CAND and job[1] == "native":
        ok, n_arch, n_sleep = GV.archive_disconnected_check(job[2])
        row.update({"archive_disconnected_identical": ok, "disconnect_check_archive": n_arch, "disconnect_check_sleeps": n_sleep})
    return row, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[31, 32, 33, 34, 35])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--suites", nargs="+", default=list(G.SUITES))
    ap.add_argument("--per-cue", type=int, default=G.CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    jobs = [(arm, r, s, tuple(a.suites), a.per_cue) for s in a.seeds for arm in a.arms for r in ARMS[arm]["roles"] if r in a.roles]
    jobs.sort(key=lambda j: (ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0, rows, timing = time.time(), [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row); timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": "nursery-organism-v0.9.1", "arms": ARMS, "body": G.BODY, "learner": G.LEARNER,
              "v07": G2.V07, "v08": GV.V08, "clamp_mult": GV.CLAMP_MULT, "day_per_cue": G2.DAY_PER_CUE,
              "theta_star": float(L91.THETA_STAR), "S_T": L91.S_T, "n_proto_max": L91.N_PROTO_MAX, "mlp_cfg": MLP_CFG,
              "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue,
              "kv_capacity_entries": plastic_bytes_v091() // G.KV_ENTRY_BYTES, "candidate_plastic_bytes": plastic_bytes_v091()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Registered v0.9.2 harness: the v0.9.1 harness (gate_v091.py; W1 world, suites, criteria, sleep hook) with the v0.9.2
arms. Nothing in W1, gate_2s, gate_v09 or gate_v091 is modified.
CANDIDATE v092-candidate = learners_v092.TwoSystemV092: the PHYSICAL-CONSISTENCY organism (v0.9 body and dense EP
memorizer; online prototypes; prototypes replayed through the body; local coherence-gated plasticity at the exact
rho*(N_eff); rule-guided wake; familiarity arbitration with rule abstention; gated read).
Arms: v092-candidate (native/shuffled/frozen); v091-candidate (the registered predecessor, paired); v091-no-rule (v0.9
learner + gated read: the memorizer alone); v092-random-replay (phase-scrambled rule drives + v0.9 random replay:
consolidation control); twin-cls, twin-rule (fair digital twins of the consistency algorithm); twin-l1 (a sparse digital
learner: reward-only correlation + dev-tuned L1 soft threshold); mlp-policy; kv-equal-bytes; reservoir."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v091 as GQ  # noqa: E402
import learners_v092 as L92  # noqa: E402
import baselines_v091 as BL  # noqa: E402
G, G2, GV, ROLES = GQ.G, GQ.G2, GQ.GV, GQ.ROLES
CAND = "v092-candidate"
V091 = "v091-candidate"
_V091_BUILD = GQ.build
ARMS = {
    CAND: dict(kind="osc", v092=True, roles=ROLES, candidate=True),
    V091: dict(GQ.ARMS[GQ.CAND], roles=("native",), candidate=False),
    "v091-no-rule": dict(GQ.ARMS["v091-no-rule"]),
    "v092-random-replay": dict(kind="osc", v092=True, replay="random", roles=("native",)),
    "twin-cls": dict(GQ.ARMS["twin-cls"]),
    "twin-rule": dict(GQ.ARMS["twin-rule"]),
    "twin-l1": dict(kind="twin-l1", roles=("native",)),
    "mlp-policy": dict(GQ.ARMS["mlp-policy"]),
    "kv-equal-bytes": dict(GQ.ARMS["kv-equal-bytes"]),
    "reservoir": dict(GQ.ARMS["reservoir"]),
}


def build(arm, role, seed, tag):
    a = ARMS[arm]
    rid = ROLES.index(role)
    if a["kind"] == "twin-l1":
        return None, BL.TwinL1(frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)
    if not a.get("v092"):
        return _V091_BUILD(GQ.CAND if arm == V091 else arm, role, seed, tag)
    org, lr0 = _V091_BUILD(GQ.CAND, role, seed, tag)
    if "replay" in a:
        lr0.replay = a["replay"]
    lr = L92.TwoSystemV092.__new__(L92.TwoSystemV092); lr.__dict__.update(lr0.__dict__)
    lr._init_v092(seed * 1000 + rid * 100 + tag)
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
    ap.add_argument("--seeds", type=int, nargs="+", default=[41, 42, 43, 44, 45])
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
    config = {"world": "W1", "organism": "nursery-organism-v0.9.2", "arms": ARMS, "body": G.BODY, "learner": G.LEARNER,
              "v07": G2.V07, "v08": GV.V08, "clamp_mult": GV.CLAMP_MULT, "day_per_cue": G2.DAY_PER_CUE,
              "theta_star": float(L92.L91.THETA_STAR), "S_T": L92.L91.S_T, "n_proto_max": L92.L91.N_PROTO_MAX,
              "k_replay": L92.K_REPLAY, "silence": L92.SILENCE, "mlp_cfg": GQ.MLP_CFG, "seeds": a.seeds, "suites": a.suites,
              "per_cue": a.per_cue, "kv_capacity_entries": GQ.plastic_bytes_v091() // G.KV_ENTRY_BYTES,
              "candidate_plastic_bytes": GQ.plastic_bytes_v091()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

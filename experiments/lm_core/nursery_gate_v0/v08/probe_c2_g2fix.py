#!/usr/bin/env python3
"""v0.8 dev probe C2 (dev seeds 101-104): can the organism's OWN archive teach the G2 rule if sleep replays it better?
Arms (no oracle; only the organism's archive): actual (v0.7 sleep; must reproduce probe C1 'actual' exactly), cluster
(replay balanced over offline literal-cue clusters, theta 0.42), renoise (register-balanced, re-noised replay kappa 8,
drop 0.25), cluster_renoise, cluster_renoise_tol (cold commit tolerates a 0.05 archive-accuracy drop).
Instrumentation as in C1 (organ-only train/held-out after each sleep; acceptance; |T|; number of replay buckets)."""
import json, os, sys, time
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_c1_g2 as C1  # noqa: E402
P = C1.P
ARMS = {"actual": {}, "cluster": {"replay_balance": "cluster"}, "renoise": {"renoise_kappa": 8.0},
        "cluster_renoise": {"replay_balance": "cluster", "renoise_kappa": 8.0},
        "cluster_renoise_tol": {"replay_balance": "cluster", "renoise_kappa": 8.0, "commit_tol": 0.05}}
if os.environ.get("D4"):                                     # v0.9 probe D4: consolidate only clusters with >= n_min members
    ARMS = {"prototype_nocc": {"replay_balance": "prototype", "commit_tol": 9.0},
            "proto_nmin3_nocc": {"replay_balance": "prototype", "commit_tol": 9.0, "n_min": 3},
            "proto_nmin6_nocc": {"replay_balance": "prototype", "commit_tol": 9.0, "n_min": 6},
            "proto_nmin6": {"replay_balance": "prototype", "n_min": 6}}
elif os.environ.get("C5"):                                     # probe C5: action-aware sleep clustering
    ARMS = {"prototype_nocc": {"replay_balance": "prototype", "commit_tol": 9.0},
            "proto_act_nocc": {"replay_balance": "prototype", "cluster_by_action": True, "commit_tol": 9.0},
            "proto_act": {"replay_balance": "prototype", "cluster_by_action": True}}
elif os.environ.get("C4"):                                     # probe C4: coverage history vs the cold commit
    ARMS = {"actual": {}, "actual_nocc": {"commit_tol": 9.0}, "prototype_nocc": {"replay_balance": "prototype", "commit_tol": 9.0},
            "oracle_partial": {"_mode": "oracle_partial"}}
elif os.environ.get("C3"):                                     # probe C3: generative replay from cluster prototypes
    ARMS = {"actual": {}, "prototype": {"replay_balance": "prototype"},
            "prototype_tol": {"replay_balance": "prototype", "commit_tol": 0.05},
            "prototype_k8": {"replay_balance": "prototype", "proto_kappa": 8.0}}
_BUILT = []


def build(arm, role, seed, tag):
    name = arm.split("-", 1)[1]
    rid = P.G2.ROLES.index(role)
    org = C1.ow.Organism.grow(C1.ow.Body(**P.G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
    kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(P.G2.V07); kw.update(replay="own", arbitrate=True, theta_new=0.50)
    lr = C1.C1Learner(sleep_mode="actual", frozen=(role == "frozen"), theta_protect=0.70, **kw)
    for k, v in ARMS[name].items():
        if k == "_mode":
            lr.sleep_mode = v
        else:
            setattr(lr, k, v)
    _BUILT.append(lr)
    return org, lr


def job(args):
    name, seed = args
    P.G.build = build
    P.G.ARMS["c2-" + name] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    out = P.G.suite_factor("c2-" + name, "native", seed, P.G.CFG["per_cue"], "G2")
    lr = _BUILT[-1]
    return {"arm": name, "seed": seed, "secs": round(time.time() - t0, 1), "G2_train": out["train_after"],
            "G2_test": out["test_after"], "buckets": getattr(lr, "n_buckets_log", []), "sleeps": lr.c1_log}


if __name__ == "__main__":
    jobs = [(a, s) for s in range(101, 105) for a in ARMS]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "../../../v09/artifacts/dev/probe_d4_nmin.json" if os.environ.get("D4") else "probe_c5_action.json" if os.environ.get("C5") else "probe_c4_coverage.json" if os.environ.get("C4") else "probe_c3_proto.json" if os.environ.get("C3") else "probe_c2_g2fix.json"), "w"), indent=1)
    for a in ARMS:
        rs = sorted([r for r in rows if r["arm"] == a], key=lambda r: r["seed"])
        last = [r["sleeps"][-1] for r in rs if r["sleeps"]]
        print(f"{a:20s} suite G2 test {np.round([r['G2_test'] for r in rs], 3).tolist()} | organ-only test "
              f"{[l['organ_test'] for l in last]} (mean {np.mean([l['organ_test'] for l in last]):.3f}) train "
              f"{[l['organ_train'] for l in last]} | accepted {[round(sum(s['accepted'] for s in r['sleeps'])/max(1,len(r['sleeps'])),2) for r in rs]} | buckets(last) {[r['buckets'][-1] if r['buckets'] else None for r in rs]}")

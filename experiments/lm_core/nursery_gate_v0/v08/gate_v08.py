#!/usr/bin/env python3
"""Registered v0.8 harness: v0.7's two-system harness (../two_system/gate_2s.py: W1 world, suites, criteria, the sleep
train hook, the equal-bytes KV budget) with the v0.8 arms. Nothing in W1 or gate_2s is modified; this module rebinds
G.ARMS / G.build like gate_2s does.
CANDIDATE v08-candidate = v0.7 two-system (own replay, register-balanced sleep with cold commit, coupling keys,
theta_new 0.50) + the reconsolidation gate (theta_protect 0.70: a committed register is reopened only when the failing
presentation matched it at >= 0.70) + the vote_fam read policy (a register answers when its key match >= theta_protect
or its decode beats the organ's; otherwise the organ answers). Training writes are exclusive (unchanged).
Arms: v08-candidate (native/shuffled/frozen); v08-no-replay and v08-random-replay (consolidation controls, native);
v08-proto (secondary: generative prototype replay without the cold commit, the best own-archive G2 arm in dev C5/D4,
native); v07-two-system (the predecessor, paired comparator, native); v06-organ (native); kv-equal-bytes and
reservoir (all roles), exactly as in v0.7."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "two_system")]
import numpy as np  # noqa: E402
import gate_2s as G2  # noqa: E402
from learners_v08 import TwoSystemV08  # noqa: E402
G, ow, ROLES = G2.G, G2.ow, G2.ROLES
CAND = "v08-candidate"
V08 = dict(theta_protect=0.70, read_policy="vote_fam")
ARMS = {
    CAND: dict(kind="osc", triad=True, v08=dict(replay="own"), roles=ROLES, candidate=True),
    "v08-no-replay": dict(kind="osc", triad=True, v08=dict(replay="none"), roles=("native",)),
    "v08-random-replay": dict(kind="osc", triad=True, v08=dict(replay="random"), roles=("native",)),
    "v08-proto": dict(kind="osc", triad=True, v08=dict(replay="own", replay_balance="prototype", commit_tol=9.0), roles=("native",)),
    "v07-two-system": dict(G2.ARMS["v07-two-system"], roles=("native",), candidate=False),
    "v06-organ": G2.ARMS["v06-organ"],
    "kv-equal-bytes": G2.ARMS["kv-equal-bytes"],
    "reservoir": G2.ARMS["reservoir"],
}
_G2_BUILD = G2.build


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if "v08" not in a:
        return _G2_BUILD(arm, role, seed, tag)
    rid = ROLES.index(role)
    org = ow.Organism.grow(ow.Body(**G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=G.T_CAP)
    kw = {k: v for k, v in G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(G2.V07); kw.update(arbitrate=True)
    extra = dict(a["v08"])
    kw["replay"] = extra.pop("replay")
    lr = TwoSystemV08(frozen=(role == "frozen"), theta_protect=V08["theta_protect"], **kw)
    for k, v in extra.items():
        setattr(lr, k, v)
    lr.read_policy = V08["read_policy"]
    return org, lr


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build


def archive_disconnected_check(seed):
    """As gate_2s's check, for the v0.8 candidate."""
    world = G.make_bandit_world(seed)
    org, lr = build(CAND, "native", seed, 90)
    G2.train(lr, org, world, world.cues("A"), 2 * G2.DAY_PER_CUE, np.random.default_rng([seed, 7, 90]),
             np.random.default_rng([seed, 8, 90]), False)
    rng = np.random.default_rng([seed, 91])
    cue, msk = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, 8); cue.append(n); msk.append(m)
    cue, msk = np.concatenate(cue), np.concatenate(msk)
    a1 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng([seed, 92]))
    saved, lr.archive = lr.archive, []
    a2 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng([seed, 92]))
    lr.archive = saved
    return bool(np.array_equal(a1, a2)), len(saved), len(lr.sleep_log)


def run_job(job):
    row, secs = G.run_job(job)
    if job[0] == CAND and job[1] == "native":
        ok, n_arch, n_sleep = archive_disconnected_check(job[2])
        row.update({"archive_disconnected_identical": ok, "disconnect_check_archive": n_arch, "disconnect_check_sleeps": n_sleep})
    return row, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[11, 12, 13, 14, 15])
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
    config = {"world": "W1", "organism": "nursery-organism-v0.8", "arms": ARMS, "body": G.BODY, "learner": G.LEARNER,
              "v07": G2.V07, "v08": V08, "day_per_cue": G2.DAY_PER_CUE, "seeds": a.seeds, "suites": a.suites,
              "per_cue": a.per_cue, "kv_capacity_entries": G2.plastic_bytes_2s() // G.KV_ENTRY_BYTES,
              "candidate_plastic_bytes": G2.plastic_bytes_2s()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

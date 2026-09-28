#!/usr/bin/env python3
"""Two-system (v0.7) harness: the W1 world, suites and criteria (../w1/gate_w1.py, unchanged) with the v0.7 arms.

The W1 harness is imported and three of its module hooks are rebound, explicitly, here:
  G.ARMS   the arms below (the suites look arms up by name and kind);
  G.build  constructs the v0.7 arms (other arms go to W1's build);
  G.train  W1's train() plus SLEEP: after every day (DAY_PER_CUE episodes per cue of the set being trained) the learner
           sleeps, if it can.
Everything else (world, evaluate, suites, run_job, verdict fields) is W1's code.
KV budget: the CANDIDATE's strict bytes = writable couplings (bonds touching the hidden population) + T + the archive at
capacity (n_arch entries of one observed 16-site complex cue, an action and a register id).
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
W1 = os.path.join(os.path.dirname(HERE), "w1")
sys.path[:0] = [HERE, W1, os.path.dirname(HERE)]

import numpy as np  # noqa: E402

import gate_w1 as G  # noqa: E402
import organism_w1 as ow  # noqa: E402
from baselines_w1 import KVReward, ReservoirReward  # noqa: E402
from learners_2s import TwoSystemEP  # noqa: E402

ROLES = G.ROLES
DAY_PER_CUE = 16
V07 = dict(theta_new=0.5, n_arch=128, s_replay=288, eta_T=0.004, kappa_T=0.04, tau_conf=0.85)
ARMS = {
    "v07-two-system": dict(kind="osc", triad=True, v07=dict(replay="own", arbitrate=True), roles=ROLES, candidate=True),
    "v07-no-replay": dict(kind="osc", triad=True, v07=dict(replay="none", arbitrate=True), roles=("native",)),
    "v07-random-replay": dict(kind="osc", triad=True, v07=dict(replay="random", arbitrate=True), roles=("native",)),
    "v07-no-arbitration": dict(kind="osc", triad=True, v07=dict(replay="own", arbitrate=False), roles=("native",)),
    "v06-organ": dict(G.ARMS["v06-organ"], roles=("native",)),
    "kv-equal-bytes": dict(kind="kv", roles=ROLES),
    "reservoir": dict(kind="res", roles=ROLES),
}
_W1_BUILD = G.build
_W1_TRAIN = G.train


def plastic_bytes_2s():
    org = ow.Organism.grow(ow.Body(**G.BODY), [0, 101], [0], triad=True)
    touch = np.zeros_like(org.mask)
    touch[org.body.hidden, :] = True
    touch[:, org.body.hidden] = True
    couplings = int(np.triu(org.mask & touch, 1).sum()) * 16
    return couplings + org.T.size * 16 + V07["n_arch"] * (16 * 16 + 8)


def build(arm, role, seed, tag):
    a = ARMS[arm]
    rid = ROLES.index(role)
    if "v07" in a:
        org = ow.Organism.grow(ow.Body(**G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=G.T_CAP)
        kw = {k: v for k, v in G.LEARNER.items() if k not in ("vigilance",)}
        kw.update(V07)
        kw.update(a["v07"])
        return org, TwoSystemEP(frozen=(role == "frozen"), **kw)
    if a["kind"] == "kv":
        return None, KVReward(plastic_bytes_2s() // G.KV_ENTRY_BYTES, frozen=(role == "frozen"),
                              seed=seed * 100 + rid * 10 + tag)
    if a["kind"] == "res":
        return None, ReservoirReward(n_feat=G.BODY["n_hidden"], frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)
    return _W1_BUILD(arm, role, seed, tag)


def train(learner, org, world, cues, per_cue, rng, reward_rng, shuffled, observe=False):
    """W1's train(), one day at a time, with a sleep after each day."""
    wins, n = 0.0, 0
    day = min(DAY_PER_CUE, per_cue)
    done = 0
    while done < per_cue:
        k = min(day, per_cue - done)
        s = _W1_TRAIN(learner, org, world, cues, k, rng, reward_rng, shuffled, observe)
        wins += s * k * len(cues)
        n += k * len(cues)
        done += k
        if hasattr(learner, "sleep") and org is not None and not observe:
            learner.sleep(org, world)
    return wins / max(n, 1)


G.ARMS = ARMS
G.build = build
G.train = train


def archive_disconnected_check(seed):
    """ARCHIVE_DISCONNECTED (PREREG_2S.md): a fresh candidate learns bandit A for two days (two sleeps). Its answers
    to held-out presentations of every A cue are then computed twice with identical noise, once with the archive
    intact and once with it emptied. They must be identical: the archive is never read at action time."""
    world = G.make_bandit_world(seed)
    org, lr = build("v07-two-system", "native", seed, 90)
    train(lr, org, world, world.cues("A"), 2 * DAY_PER_CUE, np.random.default_rng([seed, 7, 90]),
          np.random.default_rng([seed, 8, 90]), False)
    rng = np.random.default_rng([seed, 91])
    cue, msk = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, 8)
        cue.append(n); msk.append(m)
    cue, msk = np.concatenate(cue), np.concatenate(msk)
    a1 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng([seed, 92]))
    saved, lr.archive = lr.archive, []
    a2 = lr.respond(org, None, cue, msk, world, rng=np.random.default_rng([seed, 92]))
    lr.archive = saved
    return bool(np.array_equal(a1, a2)), len(saved), len(lr.sleep_log)


def run_job(job):
    row, secs = G.run_job(job)
    arm, role, seed = job[0], job[1], job[2]
    if arm == "v07-two-system" and role == "native":
        ok, n_arch, n_sleep = archive_disconnected_check(seed)
        row.update({"archive_disconnected_identical": ok, "disconnect_check_archive": n_arch,
                    "disconnect_check_sleeps": n_sleep})
    return row, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--suites", nargs="+", default=list(G.SUITES))
    ap.add_argument("--per-cue", type=int, default=G.CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    jobs = [(arm, r, s, tuple(a.suites), a.per_cue) for s in a.seeds for arm in a.arms for r in ARMS[arm]["roles"]
            if r in a.roles]
    jobs.sort(key=lambda j: (ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0 = time.time()
    rows, timing = [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": "nursery-organism-v0.7", "arms": ARMS, "body": G.BODY, "learner": G.LEARNER,
              "v07": V07, "day_per_cue": DAY_PER_CUE, "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue,
              "kv_capacity_entries": plastic_bytes_2s() // G.KV_ENTRY_BYTES, "candidate_plastic_bytes": plastic_bytes_2s()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"config": config, "rows": rows}, fh, indent=1, sort_keys=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w") as fh:
            json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))}, fh, indent=1)


if __name__ == "__main__":
    main()

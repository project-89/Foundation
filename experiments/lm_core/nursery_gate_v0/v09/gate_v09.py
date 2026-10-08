#!/usr/bin/env python3
"""Registered v0.9 harness: v0.8's harness (../v08/gate_v08.py pattern on ../two_system/gate_2s.py: W1 world, suites,
criteria, sleep train hook, equal-bytes KV budget) with the v0.9 arms. Nothing in W1 or gate_2s is modified.
CANDIDATE v09-candidate = the v0.8 learner (v0.7 two-system + reconsolidation gate; training unchanged) in a body whose
EAR cue clamp on P is 16x W1's (clamp_strength 6 -> 96: the RECIPROCITY TRADEOFF, ../../../../Foundation/Rung0_Substrate/
ReciprocalBackAction.lean and v09/DESIGN.md C1-C5, D10-D11), answering with the ORGAN-ONLY read (registers quenched;
registers protect and replay, they do not answer).
Arms: v09-candidate (native/shuffled/frozen); v09-vote (same body and training, v0.8's vote_fam read: isolates the read
policy); v09-no-replay, v09-random-replay (consolidation controls, clamp x16, organ read); v08-candidate (W1 clamp,
vote_fam: the registered predecessor, paired); v06-organ (the plain single-system organ, W1 clamp: it beat v0.8 on G1,
G2, B and A24 in Work lmw2-dd13f68e); kv-equal-bytes and reservoir (all roles), exactly as in v0.7/v0.8."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, dataclasses, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "v08"), os.path.join(os.path.dirname(HERE), "two_system")]
import numpy as np  # noqa: E402
import gate_2s as G2  # noqa: E402
from learners_v08 import TwoSystemV08  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402
G, ow, ROLES = G2.G, G2.ow, G2.ROLES
CAND = "v09-candidate"
CLAMP_MULT = 16
V08 = dict(theta_protect=0.70)


class TwoSystemV09(TwoSystemV08):
    """The v0.8 learner with one added read policy, "organ": settle with every hidden register quenched (the organ T and
    the pairwise couplings answer; no register is engaged). Training is v0.8's, unchanged."""

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        if getattr(self, "read_policy", "exclusive") != "organ":
            return TwoSystemV08.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        q = np.zeros(org.N)
        q[org.body.hidden] -= self.quench
        w, _ = langevin(init_state(rng, cue_r.shape[0], org.N), org, rng, org.phys.query_steps, cue_r, mask_r, mu_extra=q)
        return decode(w[:, L], world.action_codes)


ARMS = {
    CAND: dict(kind="osc", triad=True, v09=dict(replay="own", read="organ", clamp=CLAMP_MULT), roles=ROLES, candidate=True),
    "v09-vote": dict(kind="osc", triad=True, v09=dict(replay="own", read="vote_fam", clamp=CLAMP_MULT), roles=("native",)),
    "v09-no-replay": dict(kind="osc", triad=True, v09=dict(replay="none", read="organ", clamp=CLAMP_MULT), roles=("native",)),
    "v09-random-replay": dict(kind="osc", triad=True, v09=dict(replay="random", read="organ", clamp=CLAMP_MULT), roles=("native",)),
    "v08-candidate": dict(kind="osc", triad=True, v09=dict(replay="own", read="vote_fam", clamp=1), roles=("native",)),
    "v06-organ": G2.ARMS["v06-organ"],
    "kv-equal-bytes": G2.ARMS["kv-equal-bytes"],
    "reservoir": G2.ARMS["reservoir"],
}
_G2_BUILD = G2.build


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if "v09" not in a:
        return _G2_BUILD(arm, role, seed, tag)
    rid = ROLES.index(role)
    org = ow.Organism.grow(ow.Body(**G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=G.T_CAP)
    if a["v09"]["clamp"] != 1:
        org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * a["v09"]["clamp"])
    kw = {k: v for k, v in G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(G2.V07); kw.update(arbitrate=True, replay=a["v09"]["replay"])
    lr = TwoSystemV09(frozen=(role == "frozen"), theta_protect=V08["theta_protect"], **kw)
    lr.read_policy = a["v09"]["read"]
    return org, lr


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build


def archive_disconnected_check(seed):
    """As v0.7/v0.8: the candidate's answers are identical with its archive removed (the organ read never touches it)."""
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
    ap.add_argument("--seeds", type=int, nargs="+", default=[21, 22, 23, 24, 25])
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
    config = {"world": "W1", "organism": "nursery-organism-v0.9", "arms": ARMS, "body": G.BODY, "learner": G.LEARNER,
              "v07": G2.V07, "v08": V08, "clamp_mult": CLAMP_MULT, "day_per_cue": G2.DAY_PER_CUE, "seeds": a.seeds,
              "suites": a.suites, "per_cue": a.per_cue, "kv_capacity_entries": G2.plastic_bytes_2s() // G.KV_ENTRY_BYTES,
              "candidate_plastic_bytes": G2.plastic_bytes_2s()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

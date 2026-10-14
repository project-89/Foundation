#!/usr/bin/env python3
"""Registered v0.13 harness: the v0.11/v0.12 harness stack (W1 world; the pooled bandit suite of gate_v011; ladder, G1,
G2, chain; the v0.11 r1 suite) with the v0.13 candidate, arms and Gate suites. Nothing in W1, gate_v09x, gate_v010,
gate_v011 or gate_v012 is modified (gate_v011 is imported; its module-level build/ARMS hooks are replaced here).

Gate suites (suites_v012.py / suites_v013.py; every A/B quantity pooled over the 5 registered evaluation draws):
- leak13 (R2 control with POSITIVE controls): corrupted answer table; leak-at-answer and leak-at-training learners must
  show an effect, the candidate must not.
- carrier13 (R4 control): A's registers x slow store (2x2) + the MATCHED union-irrelevant arm.
- r1y (R1): released-clamp decode pooled over 5 noise draws for trained, untrained, shuffled-reward-trained and the
  trained organism with its sensory->body couplings cut (the causal control).
- r3x13 (R3): interference over 3 distractor draws from the same trained state, each ending in a fresh-process restart.
- r3i: the v0.11 idle protocol (descriptive; it cannot fail by decay).
- similar: the identity check on genuinely similar new stimuli (descriptive).

Arms:
- v013-candidate (native/shuffled/frozen);
- v012-candidate (V012e, the registered predecessor, paired, native);
- ablations of the candidate (native): no-committed-acceptance, no-coherent-familiarity, no-identity-check, one-mismatch,
  no-hop, no-write-gating;
- twin-rule, kv-equal-bytes (descriptive references)."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v011 as G11  # noqa: E402
import learners_v011_dev as V11  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import learners_v013_dev as V13  # noqa: E402,F401
import ablations_v013 as AB  # noqa: E402
import suites_v011 as S11  # noqa: E402
import suites_v012 as S12  # noqa: E402
import suites_v013 as S13  # noqa: E402
GR = G11.GR
G, G2, GV, ROLES = GR.G, GR.G2, GR.GV, GR.ROLES
CAND, V012 = "v013-candidate", "v012-candidate"
CAND_CLASS = AB.CAND_CLASS
COUNTERS = G11.COUNTERS + ("misroute_defers",)
R3_KEYS = (21, 22, 23)

ABLATIONS = {
    "v013-no-committed-acceptance": AB.V013NoCommittedAcceptance,
    "v013-no-coherent-familiarity": AB.V013NoCoherentFamiliarity,
    "v013-no-identity-check": AB.V013NoIdentityCheck,
    "v013-one-mismatch": AB.V013OneMismatch,
    "v013-no-hop": AB.V013NoHop,
    "v013-no-write-gating": AB.V013NoWriteGating,
}
ABL_SUITES = {"v013-no-committed-acceptance": ("r3x13",), "v013-no-coherent-familiarity": ("r3x13", "G2"),
              "v013-no-identity-check": ("bandit", "r3x13"), "v013-one-mismatch": ("bandit",), "v013-no-hop": ("chain",),
              "v013-no-write-gating": ("bandit", "G2")}
ALL_SUITES = ("bandit", "ladder", "G1", "G2", "chain", "r1", "r1y", "r3i", "r3x13", "leak13", "carrier13", "similar")
SPLIT = (("bandit", "ladder", "chain", "r1"), ("G1", "G2", "r3i"), ("r3x13",), ("r1y",), ("leak13",), ("carrier13", "similar"))
ARMS = {
    CAND: dict(kind="osc", v013=CAND_CLASS, roles=ROLES, candidate=True, suites=ALL_SUITES),
    V012: dict(kind="osc", v013=V12.V012e, roles=("native",), suites=("bandit", "G2", "chain", "r3x13", "carrier13")),
    **{a: dict(kind="osc", v013=c, roles=("native",), suites=ABL_SUITES[a]) for a, c in ABLATIONS.items()},
    "twin-rule": dict(GR.ARMS["twin-rule"], suites=("bandit", "ladder", "G1", "G2")),
    "kv-equal-bytes": dict(GR.ARMS["kv-equal-bytes"], suites=("bandit", "ladder", "G1", "G2")),
}
_BUILT = []


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if not a.get("v013"):
        return G11._V092_BUILD(arm, role, seed, tag)
    org, lr0 = G11._V092_BUILD(GR.CAND, role, seed, tag)
    cls = a["v013"]
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    _BUILT.append(lr)
    return org, lr


def _suite_build(arm):
    return lambda seed: build(arm, "native", seed, 80)


def run_job(job):
    arm, role, seed, suites, per_cue = job
    t0 = time.time()
    row = {"arm": arm, "role": role, "seed": seed, "candidate": bool(ARMS[arm].get("candidate", False))}
    for s in suites:
        _BUILT.clear()
        native = role == "native"
        if s == "bandit":
            row["bandit"] = G11.suite_bandit(arm, role, seed, per_cue)
        elif s == "ladder":
            row["ladder"] = G.suite_ladder(arm, role, seed, per_cue)
        elif s in ("G1", "G2"):
            row[s] = G.suite_factor(arm, role, seed, per_cue, s)
        elif s == "chain" and native:
            row["chain"] = G.suite_chain(arm, role, seed, per_cue)
        elif s == "r1" and native:
            row["r1"] = S11.suite_r1(_suite_build(arm), seed)
        elif s == "r1y" and native:
            row["r1y"] = S13.suite_r1y(_suite_build(arm), seed, per_cue)
        elif s == "r3i" and native:
            row["r3i"] = S12.suite_r3x(_suite_build(arm), seed, per_cue, interference=False)
        elif s == "r3x13" and native:
            row["r3x13"] = S13.suite_r3x13(_suite_build(arm), seed, per_cue, keys=R3_KEYS)
        elif s == "leak13" and native:
            row["leak13"] = S13.suite_leak13(_suite_build(arm), seed, per_cue)
        elif s == "carrier13" and native:
            row["carrier13"] = S13.suite_carrier13(_suite_build(arm), seed, per_cue)
        elif s == "similar" and native:
            row["similar"] = S13.suite_similar(_suite_build(arm), seed, per_cue, rho=0.8)
        if _BUILT:
            row.setdefault("v013_counters", {})[s] = {k: int(sum(int(getattr(lr, k, 0) or 0) for lr in _BUILT)) for k in COUNTERS}
    return row, round(time.time() - t0, 1)


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build
GV.build = build


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[81, 82, 83, 84, 85])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--suites", nargs="+", default=list(ALL_SUITES))
    ap.add_argument("--per-cue", type=int, default=G.CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    jobs = []
    for s in a.seeds:
        for arm in a.arms:
            for r in ARMS[arm]["roles"]:
                if r not in a.roles:
                    continue
                suites = tuple(x for x in ARMS[arm]["suites"] if x in a.suites)
                groups = SPLIT if (arm == CAND and r == "native") else (suites,)
                for g in groups:
                    g = tuple(x for x in g if x in suites)
                    if g:
                        jobs.append((arm, r, s, g, a.per_cue))
    jobs.sort(key=lambda j: (j[0] != CAND or j[1] != "native", "r3x13" not in j[3], ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0, merged, timing = time.time(), {}, {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            key = (row["arm"], row["role"], row["seed"])
            m = merged.setdefault(key, {})
            cnt = {**m.get("v013_counters", {}), **row.get("v013_counters", {})}
            m.update(row)
            if cnt:
                m["v013_counters"] = cnt
            tk = f"{row['arm']}/{row['role']}/{row['seed']}"; timing[tk] = round(timing.get(tk, 0.0) + secs, 1)
            print(json.dumps({"done": f"{tk}:{'+'.join(k for k in row if k in ALL_SUITES)}", "secs": secs}), flush=True)
    rows = sorted(merged.values(), key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": "nursery-organism-v0.13", "candidate_class": CAND_CLASS.__name__,
              "arms": {k: {kk: (vv.__name__ if isinstance(vv, type) else vv) for kk, vv in v.items()} for k, v in ARMS.items()},
              "nx_extra_draws": G11.NX, "alpha": CAND_CLASS.ALPHA, "k_min": CAND_CLASS.K_MIN, "c_tau": V11.c_tau(CAND_CLASS.ALPHA),
              "r3_keys": R3_KEYS, "similar_rho": 0.8, "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue,
              "delay_steps": G.DELAY_STEPS}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

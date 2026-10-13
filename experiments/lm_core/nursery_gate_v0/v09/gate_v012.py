#!/usr/bin/env python3
"""Registered v0.12 harness: the v0.11 harness (gate_v011.py; W1 world; the pooled bandit suite; ladder, G1, G2, chain;
the v0.11 r1 suite) with the v0.12 candidate, arms and Gate suites. Nothing in W1, gate_v09x, gate_v010 or gate_v011 is
modified (gate_v011 is imported; its module-level build/ARMS hooks are replaced by this module's).

New suites (suites_v012.py; every A/B quantity pooled over the 5 registered evaluation draws):
- leak (R2 control "answer-leak corruption, must not help"): the learner trains and answers through a world view whose
  answer table is corrupted; rewards and scoring are true.
- carrier (R4 control "relevant carrier ablated (A's blocks)"): A's registers x the slow store (dense + rule organs reset
  to pre-A), plus an irrelevant-blocks (B's registers) specificity control.
- r1x (adaptation-sensitive R1): cue decoded from the unclamped units after the clamp is RELEASED and the body free-runs,
  for the trained and the untrained organism, against a permutation null.
- r3x (R3 under interference): distractor experience (novel random patterns, random 25% reward, plasticity on) + 3 sleeps,
  then save / terminate / fresh-process restart; controls: maintenance disabled, pre-learning checkpoint, memory reset.
- r3i: the v0.11 idle-delay R3 protocol (2000 idle steps + 1 sleep, fresh-process restart), pooled.

Arms:
- v012-candidate (native/shuffled/frozen);
- v011-candidate (the registered predecessor V011d, paired, native);
- ablations of the candidate (native): no-identity-check, no-write-gating, one-mismatch (alpha = 1 and no identity check:
  the evidence gate removed), no-hop (R6), no-proto-hygiene (the v0.9.2 prototype table: forced absorption, single
  observations in familiarity);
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
import suites_v011 as S11  # noqa: E402
import suites_v012 as S12  # noqa: E402
GR = G11.GR
G, G2, GV, ROLES = GR.G, GR.G2, GR.GV, GR.ROLES
CAND, V011 = "v012-candidate", "v011-candidate"
CAND_CLASS = V12.V012e
COUNTERS = G11.COUNTERS + ("misroute_defers",)


def _ablate(name, **attrs):
    return type(name, (CAND_CLASS,), attrs)


def _always(self, w):
    return True


def _engage_ungated_writes(self, org, regs, w):
    return V11.V011d.engage(self, org, regs, w)                       # engaged settles gated, write settles not


ABLATIONS = {
    "v012-no-identity-check": _ablate("V012NoIdentityCheck", _confirm_change=_always),
    "v012-no-write-gating": _ablate("V012NoWriteGating", engage=_engage_ungated_writes),
    "v012-one-mismatch": _ablate("V012OneMismatch", ALPHA=1.0, _confirm_change=_always),
    "v012-no-hop": _ablate("V012NoHop", hop_enabled=False),
    "v012-no-proto-hygiene": _ablate("V012NoProtoHygiene", _proto_update=V12.V012c._proto_update,
                                     _id_unit=V12.V012c._id_unit, _absorb=V12.V012c._absorb),
}
ABL_SUITES = {"v012-no-identity-check": ("bandit", "r3x"), "v012-no-write-gating": ("bandit", "G2"),
              "v012-one-mismatch": ("bandit",), "v012-no-hop": ("chain",), "v012-no-proto-hygiene": ("r3x",)}
ALL_SUITES = ("bandit", "ladder", "G1", "G2", "chain", "r1", "r1x", "r3i", "r3x", "leak", "carrier")
SPLIT = (("bandit", "ladder", "chain", "r1"), ("G1", "G2", "r1x", "r3i"), ("r3x",), ("leak", "carrier"))
ARMS = {
    CAND: dict(kind="osc", v012=CAND_CLASS, roles=ROLES, candidate=True, suites=ALL_SUITES),
    V011: dict(kind="osc", v012=V11.V011d, roles=("native",), suites=("bandit", "G2", "chain", "r3x", "carrier")),
    **{a: dict(kind="osc", v012=c, roles=("native",), suites=ABL_SUITES[a]) for a, c in ABLATIONS.items()},
    "twin-rule": dict(GR.ARMS["twin-rule"], suites=("bandit", "ladder", "G1", "G2")),
    "kv-equal-bytes": dict(GR.ARMS["kv-equal-bytes"], suites=("bandit", "ladder", "G1", "G2")),
}
_BUILT = []


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if not a.get("v012"):
        return G11._V092_BUILD(arm, role, seed, tag)
    org, lr0 = G11._V092_BUILD(GR.CAND, role, seed, tag)
    cls = a["v012"]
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
        elif s == "r1x" and native:
            row["r1x"] = S12.suite_r1x(_suite_build(arm), seed, per_cue)
        elif s == "r3i" and native:
            row["r3i"] = S12.suite_r3x(_suite_build(arm), seed, per_cue, interference=False)
        elif s == "r3x" and native:
            row["r3x"] = S12.suite_r3x(_suite_build(arm), seed, per_cue, interference=True)
        elif s == "leak" and native:
            row["leak"] = S12.suite_leak(_suite_build(arm), seed, per_cue)
        elif s == "carrier" and native:
            row["carrier"] = S12.suite_carrier(_suite_build(arm), seed, per_cue)
        if _BUILT:
            row.setdefault("v012_counters", {})[s] = {k: int(sum(int(getattr(lr, k, 0) or 0) for lr in _BUILT)) for k in COUNTERS}
    return row, round(time.time() - t0, 1)


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build
GV.build = build


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[71, 72, 73, 74, 75])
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
                groups = SPLIT if (arm == CAND and r == "native") else (suites,)   # the candidate's native suites in 3 jobs
                for g in groups:
                    g = tuple(x for x in g if x in suites)
                    if g:
                        jobs.append((arm, r, s, g, a.per_cue))
    jobs.sort(key=lambda j: (j[0] != CAND or j[1] != "native", ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0, merged, timing = time.time(), {}, {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            key = (row["arm"], row["role"], row["seed"])
            m = merged.setdefault(key, {})
            cnt = {**m.get("v012_counters", {}), **row.get("v012_counters", {})}
            m.update(row)
            if cnt:
                m["v012_counters"] = cnt
            tk = f"{row['arm']}/{row['role']}/{row['seed']}"; timing[tk] = round(timing.get(tk, 0.0) + secs, 1)
            print(json.dumps({"done": f"{tk}:{'+'.join(k for k in row if k in ALL_SUITES)}", "secs": secs}), flush=True)
    rows = sorted(merged.values(), key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": "nursery-organism-v0.12", "candidate_class": CAND_CLASS.__name__,
              "arms": {k: {kk: (vv.__name__ if isinstance(vv, type) else vv) for kk, vv in v.items()} for k, v in ARMS.items()},
              "nx_extra_draws": G11.NX, "alpha": CAND_CLASS.ALPHA, "k_min": CAND_CLASS.K_MIN, "c_tau": V11.c_tau(CAND_CLASS.ALPHA),
              "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue, "delay_steps": G.DELAY_STEPS}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

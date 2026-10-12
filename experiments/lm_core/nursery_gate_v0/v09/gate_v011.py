#!/usr/bin/env python3
"""Registered v0.11 harness (DRAFT until frozen): the v0.10 harness (gate_v010.py; W1 world, suites, sleep hook) with
the v0.11 suites and arms. Nothing in W1, gate_v09x or gate_v010 is modified.

Suites:
- bandit: replicates gate_w1.suite_bandit (identical training RNG streams and draw-0 outputs, so analyze_w1 still runs
  unchanged) and ADDITIONALLY evaluates every stage on NX extra evaluation draws (evaluate() uses its own rng, so training
  is not perturbed). Pooled (mean over 1 + NX draws) per-cue accuracies give the robust R4/R5 quantities: the revision's
  per-cue drops of every unchanged cue, and two post-revision sleeps.
- r3: Gate R3. Train A, delay (idle noisy dynamics), one maintenance sleep, then SAVE the full state (organism checkpoint
  bytes + pickled learner), TERMINATE, and retest A in a FRESH python process. Controls: restart from the pre-learning
  checkpoint; memory reset (a fresh organism + learner); maintenance disabled (no sleep in the delay).
- r1: Gate R1. Within one settle, the cue is decoded from the UNCLAMPED units (hidden + output) by cross-validated
  nearest-centroid on unit phasors, against a label-shuffled permutation null.
- ladder, G1, G2, chain: unchanged (W1).

Arms:
- v011-candidate (native/shuffled/frozen);
- v010-candidate (the registered predecessor V010z4, paired, native);
- ablations of the candidate (native): no-hop (R6), no-familiar-read, no-merge, no-elimination (R4), one-mismatch
  (alpha = 1: the evidence gate removed);
- twin-rule, kv-equal-bytes (descriptive references)."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v010 as G10  # noqa: E402
import learners_v010 as L10  # noqa: E402
import learners_v011_dev as V11  # noqa: E402
import suites_v011 as S11  # noqa: E402
GR = G10.GR
G, G2, GV, ROLES = GR.G, GR.G2, GR.GV, GR.ROLES
CAND, V010 = "v011-candidate", "v010-candidate"
CAND_CLASS = V11.V011d
NX = 4
_V092_BUILD = GR.build
COUNTERS = G10.COUNTERS + ("protos_retired",)


def _ablate(name, **attrs):
    return type(name, (CAND_CLASS,), attrs)


class _NoElimination(CAND_CLASS):
    def _eliminated(self, w):
        return None


ABLATIONS = {
    "v011-no-hop": _ablate("V011NoHop", hop_enabled=False),
    "v011-no-familiar-read": _ablate("V011NoFamiliarRead", FAMILIAR_READ=False),
    "v011-no-merge": _ablate("V011NoMerge", MERGE_AT_COMMIT=False),
    "v011-no-elimination": _NoElimination,
    "v011-one-mismatch": _ablate("V011OneMismatch", ALPHA=1.0),
}
ALL_SUITES = ("bandit", "ladder", "G1", "G2", "chain", "r3", "r1")
ARMS = {
    CAND: dict(kind="osc", v011=CAND_CLASS, roles=ROLES, candidate=True, suites=ALL_SUITES),
    V010: dict(kind="osc", v011=L10.V010z4, roles=("native",), suites=("bandit", "G1", "G2", "chain", "r3")),
    **{a: dict(kind="osc", v011=c, roles=("native",), suites=("bandit", "G2", "chain")) for a, c in ABLATIONS.items()},
    "twin-rule": dict(GR.ARMS["twin-rule"], suites=("bandit", "ladder", "G1", "G2")),
    "kv-equal-bytes": dict(GR.ARMS["kv-equal-bytes"], suites=("bandit", "ladder", "G1", "G2")),
}
_BUILT = []


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if not a.get("v011"):
        return _V092_BUILD(arm, role, seed, tag)
    org, lr0 = _V092_BUILD(GR.CAND, role, seed, tag)
    cls = a["v011"]
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    _BUILT.append(lr)
    return org, lr


def _pooled(lr, org, world, which, keys):
    res = [G.evaluate(lr, org, world, which, k) for k in keys]
    per = {int(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
    return res[0], (float(np.mean([r[0] for r in res])), per)


def suite_bandit(arm, role, seed, per_cue):
    """gate_w1.suite_bandit, identical training and draw-0 outputs, plus pooled multi-draw and post-revision sleep."""
    out = {}
    world = G.make_bandit_world(seed)
    org, lr = G.build(arm, role, seed, 0)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    sh = role == "shuffled"
    KA, KB = [0] + [100 + j for j in range(NX)], [1] + [200 + j for j in range(NX)]
    (out["A_pre"], _), p = _pooled(lr, org, world, "A", KA); out["A_pre_pooled"] = p[0]
    out["train_success_A"] = G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, sh)
    (out["A_after_A"], out["A_per_cue_after_A"]), p = _pooled(lr, org, world, "A", KA)
    out["A_after_A_pooled"], out["A_per_cue_after_A_pooled"] = p
    out["B_pre"], _ = G.evaluate(lr, org, world, "B", 1)
    out["train_success_B"] = G.train(lr, org, world, world.cues("B"), per_cue, rng, rr, sh)
    (out["B_after_B"], out["B_per_cue_after_B"]), pb = _pooled(lr, org, world, "B", KB)
    (out["A_after_B"], out["A_per_cue_after_B"]), pa = _pooled(lr, org, world, "A", KA)
    out["B_after_B_pooled"], out["B_per_cue_after_B_pooled"] = pb
    out["A_after_B_pooled"], out["A_per_cue_after_B_pooled"] = pa
    if role == "shuffled":
        return out
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    before = {**out["A_per_cue_after_B"], **out["B_per_cue_after_B"]}
    before_p = {**out["A_per_cue_after_B_pooled"], **out["B_per_cue_after_B_pooled"]}
    curve = []
    for _k in range(G.REVISE_EPISODES):
        n, m = w2.present(c_star, rng, 1)
        _, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
        curve.append(int(r))
    (_, perA), (_, perA_p) = _pooled(lr, org, w2, "A", KA)
    (_, perB), (_, perB_p) = _pooled(lr, org, w2, "B", KB)
    after, after_p = {**perA, **perB}, {**perA_p, **perB_p}
    others = [c for c in before if c != c_star]
    org2 = G.restore(lr, org)
    (_, perA2), (_, perA2_p) = _pooled(lr, org2, w2, "A", KA)
    out["revision"] = {"cue": c_star, "old_action": world.rule[c_star], "new_action": new_a, "train_success_curve": curve,
                       "changed_new_rule_acc": perA[c_star],
                       "others_mean_abs_change": float(np.mean([abs(after[c] - before[c]) for c in others])),
                       "changed_after_delay_restore": perA2[c_star], "old_rule_after_delay_restore": None}
    _, perOld = G.evaluate(lr, org2, world, "A", 0)
    out["revision"]["old_rule_after_delay_restore"] = perOld[c_star]
    drops_p = {c: before_p[c] - after_p[c] for c in others}
    out["revision_pooled"] = {"new": perA_p[c_star], "others_mean_abs_change": float(np.mean([abs(after_p[c] - before_p[c]) for c in others])),
                              "worst_drop": float(max(drops_p.values())), "per_cue_drop": drops_p,
                              "restored_new": perA2_p[c_star]}
    if org2 is None or not hasattr(lr, "sleep"):                    # digital references have no sleep
        out["post_sleep_pooled"] = None
        return out
    for _ in range(2):
        lr.sleep(org2, w2)
    (_, sA), (_, sA_p) = _pooled(lr, org2, w2, "A", KA)
    (_, sB), (_, sB_p) = _pooled(lr, org2, w2, "B", KB)
    (_, _), (_, sOld_p) = _pooled(lr, org2, world, "A", KA)
    slept_p = {**sA_p, **sB_p}
    out["post_sleep_pooled"] = {"new": sA_p[c_star], "old": sOld_p[c_star],
                                "worst_drop": float(max(before_p[c] - slept_p[c] for c in others))}
    return out


def _r3_build(arm):
    return lambda seed: build(arm, "native", seed, 80)


_COUNTS = {}


def run_job(job):
    arm, role, seed, suites, per_cue = job
    t0 = time.time()
    row = {"arm": arm, "role": role, "seed": seed, "candidate": bool(ARMS[arm].get("candidate", False))}
    for s in suites:
        _BUILT.clear()
        if s == "bandit":
            row["bandit"] = suite_bandit(arm, role, seed, per_cue)
        elif s == "ladder":
            row["ladder"] = G.suite_ladder(arm, role, seed, per_cue)
        elif s in ("G1", "G2"):
            row[s] = G.suite_factor(arm, role, seed, per_cue, s)
        elif s == "chain" and role == "native":
            row["chain"] = G.suite_chain(arm, role, seed, per_cue)
        elif s == "r3" and role == "native":
            row["r3"] = S11.suite_r3(_r3_build(arm), seed, per_cue)
        elif s == "r1" and role == "native":
            row["r1"] = S11.suite_r1(_r3_build(arm), seed)
        if _BUILT:
            row.setdefault("v011_counters", {})[s] = {k: int(sum(int(getattr(lr, k, 0) or 0) for lr in _BUILT)) for k in COUNTERS}
    return row, round(time.time() - t0, 1)


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build
GV.build = build


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[61, 62, 63, 64, 65])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--suites", nargs="+", default=list(ALL_SUITES))
    ap.add_argument("--per-cue", type=int, default=G.CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    jobs = [(arm, r, s, tuple(x for x in ARMS[arm]["suites"] if x in a.suites), a.per_cue)
            for s in a.seeds for arm in a.arms for r in ARMS[arm]["roles"] if r in a.roles]
    jobs.sort(key=lambda j: (ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0, rows, timing = time.time(), [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row); timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": "nursery-organism-v0.11", "candidate_class": CAND_CLASS.__name__,
              "arms": {k: {kk: (vv.__name__ if isinstance(vv, type) else vv) for kk, vv in v.items()} for k, v in ARMS.items()},
              "nx_extra_draws": NX, "alpha": CAND_CLASS.ALPHA, "k_min": CAND_CLASS.K_MIN, "c_tau": V11.c_tau(CAND_CLASS.ALPHA),
              "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue, "delay_steps": G.DELAY_STEPS}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

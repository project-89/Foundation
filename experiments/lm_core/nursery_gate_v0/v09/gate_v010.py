#!/usr/bin/env python3
"""Registered v0.10 harness: the v0.9.2 harness (gate_v092.py; W1 world, suites, criteria, sleep hook) with the v0.10
arms. Nothing in W1, gate_2s, gate_v09, gate_v091 or gate_v092 is modified.

CANDIDATE v010-candidate = learners_v010.V010z4 on the v0.9.2 organism. learners_v010.py is a byte-identical frozen copy
of the dev chain learners_v010_dev.py (record: ../v10/DESIGN.md, D33-D52). The v0.9.2 body, dense EP memorizer and rule
organ are unchanged. It adds:
- R5 revision: a reset-CUSUM evidence gate reopens a committed memory (increment log(1/eps), eps frozen per run;
  reopen at log(1/alpha), alpha = 0.01; Lean EvidenceGatedRevision, dev). Then elimination, supersede with a verified
  clear-and-rewrite, authority, and an integrated (reps-settle) authority read. A per-identity CUSUM surprise path
  covers stimuli whose old answer lived only in the dense organ.
- R4 cumulative learning: committed registers answer their own familiar stimuli (integrated read, capture at the L1-law
  own/other boundary theta_join(n)); duplicate memories merge at commit at a key-vs-key boundary (the L1-law
  same-stimulus overlap and the organism's measured different-stimulus tail); canon elimination for registers in
  formation.
- R6 chaining: a guarded output-to-cue re-addressing hop.

Arms:
- v010-candidate (native/shuffled/frozen);
- v092-candidate (the registered predecessor, paired, native);
- v010-one-mismatch (the candidate with the evidence gate removed: alpha = 1, so every single observation acts; the
  canon one-mismatch gate; native);
- twin-rule, kv-equal-bytes (descriptive references).
"""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import learners_v010 as V  # noqa: E402
G, G2, GV, GQ, ROLES = GR.G, GR.G2, GR.GV, GR.GQ, GR.ROLES
CAND = "v010-candidate"
V092 = "v092-candidate"
ABL = "v010-one-mismatch"
_V092_BUILD = GR.build
COUNTERS = ("cusum_reopens", "surprise_supersedes", "other_success_grants", "superseded", "retired", "merged",
            "eliminations", "recall_fixes", "protected_failures", "hops")


class V010OneMismatch(V.V010z4):
    """Ablation: the evidence gate removed (alpha = 1 -> threshold log(1) = 0). Every single remembered-action failure
    reopens, every single contradicting reward grants, as the canon one-mismatch gate (ContinualAssociationControls
    .mismatch_opens) does."""
    ALPHA = 1.0


ARMS = {
    CAND: dict(kind="osc", v010="candidate", roles=ROLES, candidate=True),
    V092: dict(GR.ARMS[GR.CAND], roles=("native",), candidate=False),
    ABL: dict(kind="osc", v010="one-mismatch", roles=("native",)),
    "twin-rule": dict(GR.ARMS["twin-rule"]),
    "kv-equal-bytes": dict(GR.ARMS["kv-equal-bytes"]),
}
_BUILT = []


def build(arm, role, seed, tag):
    a = ARMS[arm]
    if not a.get("v010"):
        return _V092_BUILD(GR.CAND if arm == V092 else arm, role, seed, tag)
    org, lr0 = _V092_BUILD(GR.CAND, role, seed, tag)
    cls = V.V010z4 if a["v010"] == "candidate" else V010OneMismatch
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    _BUILT.append(lr)
    return org, lr


_COUNTS = {}


def _counted(fn, name):
    """Record the v0.10 learners' event counters (summed over the learners built inside one suite call) in a separate
    per-job field (suite outputs are left exactly as W1 defines them)."""
    def wrapped(*args, **kw):
        _BUILT.clear()
        out = fn(*args, **kw)
        if _BUILT:
            key = args[4] if name == "factor" else name
            _COUNTS[key] = {k: int(sum(int(getattr(lr, k, 0) or 0) for lr in _BUILT)) for k in COUNTERS}
        return out
    return wrapped


G2.ARMS.update(ARMS)
G.ARMS = ARMS
G.build = build
GV.build = build
GV.CAND = CAND
G.suite_bandit, G.suite_ladder, G.suite_factor, G.suite_chain = (
    _counted(G.suite_bandit, "bandit"), _counted(G.suite_ladder, "ladder"), _counted(G.suite_factor, "factor"),
    _counted(G.suite_chain, "chain"))


def run_job(job):
    _COUNTS.clear()
    row, secs = G.run_job(job)
    if _COUNTS:
        row["v010_counters"] = dict(_COUNTS)
    return row, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[51, 52, 53, 54, 55])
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
    config = {"world": "W1", "organism": "nursery-organism-v0.10", "candidate_class": "learners_v010.V010z4",
              "arms": ARMS, "body": G.BODY, "learner": G.LEARNER, "v07": G2.V07, "v08": GV.V08, "clamp_mult": GV.CLAMP_MULT,
              "day_per_cue": G2.DAY_PER_CUE, "alpha": V.V010z4.ALPHA, "rewrite_budget": V.V010z4.REWRITE_BUDGET,
              "supersede_budget": V.V010z4.SUPERSEDE_BUDGET, "p95_other": V.P95_OTHER, "seeds": a.seeds, "suites": a.suites,
              "per_cue": a.per_cue}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"config": config, "rows": rows}, open(a.out, "w"), indent=1, sort_keys=True, default=str)
        json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))},
                  open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

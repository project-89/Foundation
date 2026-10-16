#!/usr/bin/env python3
"""D116 probe: why REENGAGE_CONSOL loses near-copy A cues on similar14 (seed 102). Runs the similar14 suite once with a
learner class, instruments (in this process only) the consolidated-memory events and the revision side effects, and
prints a time-ordered event trace plus the final counters.
argv: CLASS_SPEC SEED [PER_CUE]   e.g. learner_v015:NurseryV015RConsol 102 96   (PYTHONPATH must include v15)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_v014_dev as R  # noqa: E402

spec, seed = sys.argv[1], int(sys.argv[2])
per_cue = int(sys.argv[3]) if len(sys.argv) > 3 else 96
Cls = R.load_class(spec)
EV = []


def wrap(name, describe):
    orig = getattr(Cls, name)

    def f(self, *a, **kw):
        before = describe(self, a, kw, "pre")
        out = orig(self, *a, **kw)
        after = describe(self, a, kw, "post")
        if after is not None:
            EV.append({"t": int(getattr(self, "clock", 0)), "ev": name, **(before or {}), **after})
        return out
    setattr(Cls, name, f)


def d_retire_protos(self, a, kw, when):
    if when == "pre":
        return {"n0": len(self.P_sum), "acts0": [int(x) for x in self.P_act]}
    return {"n1": len(self.P_sum), "acts1": [int(x) for x in self.P_act], "keep_action": kw.get("keep_action")}


def d_resolved(self, a, kw, when):
    if when == "pre":
        return {"ck": a[0], "action": int(self.consol[a[0]]["action"]) if a[0] in getattr(self, "consol", {}) else None}
    return {"still_in_consol": a[0] in getattr(self, "consol", {})}


def d_link(self, a, kw, when):
    if when == "pre":
        return {"w": int(a[0]), "revising_before": sorted(self.revising.get(int(a[0]), set()))}
    ck = getattr(self, "cons_link", {}).get(int(a[0]))
    return {"ck": ck, "revising_after": sorted(self.revising.get(int(a[0]), set()))} if ck is not None else None


wrap("_retire_prototypes", d_retire_protos)
wrap("_cons_resolved", d_resolved)
wrap("_link_register", d_link)

holder = {}
build = R.make_build(spec)


def b(s):
    org, lr = build(s)
    holder["lr"] = lr
    return org, lr


res = R.S14.SUITES["similar14"](b, seed, per_cue)
lr = holder["lr"]
keep = [e for e in EV if e["ev"] != "_retire_prototypes" or e.get("n1") != e.get("n0")]
print(json.dumps({"events": keep}, default=int, indent=None)[:20000])
cnt = {k: getattr(lr, k, None) for k in ("reengaged", "reengage_refused", "reconsolidated", "cons_near", "protos_retired",
                                          "retired", "superseded", "released", "consol_hits", "split_inherits", "split_reads",
                                          "recon_registers", "cusum_reopens", "splits_made")}
cnt["consol_left"] = {int(k): int(d["action"]) for k, d in (getattr(lr, "consol", {}) or {}).items()}
cnt["revoked"] = len(getattr(lr, "revoked", []) or [])
cnt["cons_checks"] = getattr(lr, "cons_checks", [])[-30:]
print(json.dumps({"counters": cnt, "A_cue_drops": res["A_cue_drops"], "A_after_S": res["A_after_S"]}, default=int))

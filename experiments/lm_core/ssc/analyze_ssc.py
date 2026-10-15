#!/usr/bin/env python3
"""Pre-registered SSC analysis (criteria frozen in PREREG.md). QC-1's frozen contrasts/t1/t2 verbatim
(thesis_capital/analyze.py; labels v0.3 pre -> A_96 per body, v0.5 A_0 -> A_96 per arm; LEARNING_DA 0.10; T1 >= 4/5
seeds per learning unit and >= 2/3 of units; T2 Spearman >= 0.5 with one-sided permutation p <= 0.01, 10,000
permutations, seed 20260927). PRIMARY: SSC. Token: INVALID if any job fails fidelity; SSC_TRACKS_LEARNING when T1 and
T2 pass in both versions; SSC_DOES_NOT_TRACK when all four fail; SSC_PARTIAL otherwise. SECONDARY (description):
SSC_norm and coupling_mass under the same tests; per-unit SSC trajectories."""
import argparse, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "nursery_gate_v0", "thesis_capital"))
import analyze as qa  # noqa: E402

LABELS = {"v0.3": ("body", "pre", "A_96"), "v0.5": ("arm", "A_0", "A_96")}


def rows_as(rep):
    return [{**r, "qc1": {lab: {"ssc": v} for lab, v in r["ssc"].items()}} for r in rep["rows"]]


def version(rep, name):
    unit, pre, post = LABELS[name]
    rows = rows_as(rep)
    out = {"fidelity_all": rep["summary"]["fidelity_all"], "jobs": len(rows)}
    for k, with_p in (("SSC", True), ("SSC_norm", True), ("coupling_mass", False)):
        cs = qa.contrasts(rows, unit, pre, post, "ssc", k)
        a, b = qa.t1(cs), qa.t2(cs, with_p=with_p)
        out[k] = {"T1": a, "T2": b}
    traj = {}
    for u in sorted({r[unit] for r in rep["rows"]}):
        for role in ("native", "shuffled", "frozen"):
            rs = [r for r in rep["rows"] if r[unit] == u and r["role"] == role]
            if rs:
                traj[f"{u}/{role}"] = {lab: round(float(np.mean([r["ssc"][lab]["SSC"] for r in rs])), 4) for lab in rs[0]["ssc"]}
    out["trajectory_SSC"] = traj
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v03", required=True); ap.add_argument("--v05", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    reps = {"v0.3": json.load(open(a.v03)), "v0.5": json.load(open(a.v05))}
    res = {v: version(r, v) for v, r in reps.items()}
    if not all(res[v]["fidelity_all"] for v in res):
        token = "INVALID"
    else:
        p = [res[v]["SSC"][t]["pass"] for v in res for t in ("T1", "T2")]
        token = "SSC_TRACKS_LEARNING" if all(p) else ("SSC_DOES_NOT_TRACK" if not any(p) else "SSC_PARTIAL")
    res["token"] = token
    J = lambda o: o.item() if hasattr(o, "item") else str(o)
    print(json.dumps({"token": token, **{v: {"T1": {"pass": res[v]["SSC"]["T1"]["pass"], "units_passed": res[v]["SSC"]["T1"]["units_passed"],
                                                    "learning_units": res[v]["SSC"]["T1"]["learning_units"]},
                                             "T2": res[v]["SSC"]["T2"]} for v in reps}}, indent=1, default=J))
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1, sort_keys=True, default=J)


if __name__ == "__main__":
    main()

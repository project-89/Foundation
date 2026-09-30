#!/usr/bin/env python3
"""Pre-registered Meter v2 analysis (criteria frozen in PREREG.md). Reuses QC-1's frozen contrast and test functions
(thesis_capital/analyze.py: contrasts, t1, t2; same labels: v0.3 pre -> A_96 per body, v0.5 A_0 -> A_96 per arm;
LEARNING_DA 0.10; T1 >= 4/5 seeds per learning unit and >= 2/3 of units; T2 Spearman >= 0.5 with one-sided
permutation p <= 0.01, 10,000 permutations, seed 20260927).
PRIMARY: Q_C_v2 on cue-driven states (QC-1's primary family), both versions.
Token: METER_V2_UNCERTIFIED if certification failed; INVALID if any replayed job fails fidelity (registered rungs and
capital readouts, and reproduced_qc1); else METER_V2_TRACKS_LEARNING when T1 and T2 pass in both versions,
METER_V2_DOES_NOT_TRACK when all four fail, METER_V2_PARTIAL otherwise.
SANITY (reported): Q_C_canon on the same states must reproduce QC-1's registered primary T1/T2 outcome.
SECONDARY (description only, same tests): the decomposition Q_C_canon / Q_C_bfb2 / Q_C_npd2, full-graph composites,
B_fb and B_fb_v2 alone, NPD_ms alone, Q_I_phase; rest family; plus descriptive NPD_ms occupancy."""
import argparse, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "nursery_gate_v0", "thesis_capital"))
import analyze as qa  # noqa: E402

PRIMARY = "Q_C_v2"
SECONDARY = ["Q_C_canon", "Q_C_bfb2", "Q_C_npd2", "full_C_v2", "full_C_canon", "full_C_bfb2", "full_C_npd2",
             "Q_B_fb", "Q_B_fb_v2", "full_B_fb", "full_B_fb_v2", "NPD_ms", "Q_I_phase", "Q_NPD_canon"]
LABELS = {"v0.3": ("body", "pre", "A_96"), "v0.5": ("arm", "A_0", "A_96")}


def as_qc1(rep):
    return [{**r, "qc1": r["v2"]} for r in rep["rows"]]


def test(rows, unit, pre, post, fam, key, with_p):
    cs = qa.contrasts(rows, unit, pre, post, fam, key)
    return cs, qa.t1(cs), qa.t2(cs, with_p=with_p)


def occupancy(rows, unit):
    out = {}
    for u in sorted({r[unit] for r in rows}):
        for role in ("native", "shuffled", "frozen"):
            rs = [r for r in rows if r[unit] == u and r["role"] == role]
            if rs:
                labs = list(rs[0]["v2"].keys())
                out[f"{u}/{role}"] = {lab: round(float(np.mean([r["v2"][lab]["struct"]["NPD_ms"] for r in rs])), 3) for lab in labs}
    return out


def version(rep, name):
    unit, pre, post = LABELS[name]
    rows = as_qc1(rep)
    res = {"fidelity_all": rep["summary"]["fidelity_all"], "jobs": len(rows)}
    _, a, b = test(rows, unit, pre, post, "cue", PRIMARY, True)
    res["primary"] = {"instrument": PRIMARY, "family": "cue", "T1": a, "T2": b}
    _, a, b = test(rows, unit, pre, post, "cue", "Q_C_canon", True)
    res["sanity_Q_C_canon"] = {"T1_pass": a["pass"], "T1_units_passed": a["units_passed"], "T2": b}
    sec = {}
    for fam, keys in (("cue", SECONDARY), ("rest", [PRIMARY, "Q_C_canon", "Q_C_bfb2", "Q_C_npd2", "Q_B_fb", "Q_B_fb_v2"])):
        for k in keys:
            _, a, b = test(rows, unit, pre, post, fam, k, False)
            sec[f"{fam}:{k}"] = {"T1_units_passed": f"{a['units_passed']}/{len(a['learning_units'])}", "T1_pass": a["pass"],
                                 "T2_rho_s": b["rho_s"],
                                 "native_mean_dC": {u: v["native_mean_dC"] for u, v in a["per_unit"].items()},
                                 "shuffled_mean_dC": {u: v["shuffled_mean_dC"] for u, v in a["per_unit"].items()},
                                 "frozen_mean_dC": {u: v["frozen_mean_dC"] for u, v in a["per_unit"].items()}}
    res["secondary"] = sec
    res["NPD_ms_occupancy"] = occupancy(rep["rows"], unit)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cert", required=True); ap.add_argument("--v03", required=True); ap.add_argument("--v05", required=True)
    ap.add_argument("--qc1", default=os.path.join(os.path.dirname(HERE), "nursery_gate_v0", "thesis_capital",
                                                  "artifacts", "qc1_registered", "analysis.json"))
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    cert = json.load(open(a.cert))
    res = {"certification": {k: (v["pass"] if isinstance(v, dict) else v) for k, v in cert.items()}}
    reps = {"v0.3": json.load(open(a.v03)), "v0.5": json.load(open(a.v05))}
    for v, rep in reps.items():
        res[v] = version(rep, v)
    qc1 = json.load(open(a.qc1))
    res["sanity_matches_qc1"] = {v: {"T1": res[v]["sanity_Q_C_canon"]["T1_pass"] == qc1[v]["primary"]["T1"]["pass"],
                                     "T2": res[v]["sanity_Q_C_canon"]["T2"]["pass"] == qc1[v]["primary"]["T2"]["pass"]}
                                 for v in reps}
    if not cert.get("CERTIFIED"):
        token = "METER_V2_UNCERTIFIED"
    elif not all(res[v]["fidelity_all"] for v in reps):
        token = "INVALID"
    else:
        passes = [res[v]["primary"][t]["pass"] for v in reps for t in ("T1", "T2")]
        token = "METER_V2_TRACKS_LEARNING" if all(passes) else ("METER_V2_DOES_NOT_TRACK" if not any(passes) else "METER_V2_PARTIAL")
    res["token"] = token
    print(json.dumps({"token": token, "certification": res["certification"]["CERTIFIED"],
                      "sanity_matches_qc1": res["sanity_matches_qc1"],
                      **{v: {"T1": {"pass": res[v]["primary"]["T1"]["pass"], "units_passed": res[v]["primary"]["T1"]["units_passed"],
                                    "learning_units": res[v]["primary"]["T1"]["learning_units"]},
                             "T2": res[v]["primary"]["T2"]} for v in reps}}, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1, sort_keys=True, default=lambda o: o.item() if hasattr(o, "item") else str(o))


if __name__ == "__main__":
    main()

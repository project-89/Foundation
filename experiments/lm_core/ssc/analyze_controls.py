#!/usr/bin/env python3
"""Pre-registered SSC-controls analysis (PREREG_CONTROLS.md). d = post - pre.
S1 specificity (wrongmap): per body where wrongmap learns (mean dacc_wrong >= 0.10): dSSC_true < 0 AND dSSC_wrong > 0
   in >= 4/5 seeds; pass if >= 2/3 of such bodies pass.
S2 mirror (native): per body where native learns (mean dacc_true >= 0.10): dSSC_true > 0 AND dSSC_wrong < 0 in >= 4/5
   seeds; pass if >= 2/3 of such bodies pass.
S3 learner generality (hebb, non-EP): per body: dSSC_true > dSSC_true(frozen, same seed) AND dSSC_wrong < dSSC_wrong(frozen)
   in >= 4/5 seeds; pass if >= 2/3 of bodies pass (direction only; no accuracy requirement).
Token: SSC_SPECIFIC_GENERAL (S1, S2, S3 pass); SSC_SPECIFIC (S1, S2 pass, S3 fails); SSC_NOT_SPECIFIC (S1 or S2 fails).
Descriptive: Spearman of dSSC_true vs dacc_true over all runs, and within each learner type."""
import argparse, json
import numpy as np


def spearman(x, y):
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y))
    return float(np.corrcoef(rx, ry)[0, 1]) if len(x) > 2 else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--rows", required=True); ap.add_argument("--out", default="")
    a = ap.parse_args()
    rows = json.load(open(a.rows))["rows"]
    d = lambda r, k: r[f"{k}_post"] - r[f"{k}_pre"]
    by = {(r["body"], r["arm"], r["seed"]): r for r in rows}
    bodies = sorted({r["body"] for r in rows}); seeds = sorted({r["seed"] for r in rows})
    res = {"S1": {}, "S2": {}, "S3": {}}
    for b in bodies:
        wm = [by[(b, "wrongmap", s)] for s in seeds]; nt = [by[(b, "native", s)] for s in seeds]
        hb = [by[(b, "hebb", s)] for s in seeds]; fz = [by[(b, "frozen", s)] for s in seeds]
        res["S1"][b] = {"learns": bool(np.mean([d(r, "acc_wrong") for r in wm]) >= 0.10),
                        "wins": int(sum(d(r, "ssc_true") < 0 and d(r, "ssc_wrong") > 0 for r in wm))}
        res["S2"][b] = {"learns": bool(np.mean([d(r, "acc_true") for r in nt]) >= 0.10),
                        "wins": int(sum(d(r, "ssc_true") > 0 and d(r, "ssc_wrong") < 0 for r in nt))}
        res["S3"][b] = {"wins": int(sum(d(h, "ssc_true") > d(f, "ssc_true") and d(h, "ssc_wrong") < d(f, "ssc_wrong") for h, f in zip(hb, fz))),
                        "mean_dacc_true": round(float(np.mean([d(r, "acc_true") for r in hb])), 4),
                        "mean_dssc_true": round(float(np.mean([d(r, "ssc_true") for r in hb])), 4)}
    def verdict(key, need_learn=True):
        units = [b for b in bodies if (res[key][b].get("learns", True) if need_learn else True)]
        passed = sum(res[key][b]["wins"] >= 4 for b in units)
        return {"units": units, "passed": passed, "pass": bool(units) and passed * 3 >= 2 * len(units)}
    v = {"S1": verdict("S1"), "S2": verdict("S2"), "S3": verdict("S3", need_learn=False)}
    if v["S1"]["pass"] and v["S2"]["pass"]:
        token = "SSC_SPECIFIC_GENERAL" if v["S3"]["pass"] else "SSC_SPECIFIC"
    else:
        token = "SSC_NOT_SPECIFIC"
    desc = {"all": spearman([d(r, "ssc_true") for r in rows], [d(r, "acc_true") for r in rows])}
    for arm in ("native", "wrongmap", "hebb"):
        rs = [r for r in rows if r["arm"] == arm]
        desc[arm] = spearman([d(r, "ssc_true") for r in rs], [d(r, "acc_true") for r in rs])
    out = {"token": token, "verdicts": v, "per_body": res, "spearman_dssc_true_vs_dacc_true": desc}
    print(json.dumps({"token": token, **{k: {"passed": v[k]["passed"], "of": len(v[k]["units"]), "pass": v[k]["pass"]} for k in v}, "spearman": desc}, indent=1))
    if a.out:
        json.dump(out, open(a.out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Meter dev G analysis: does the FREE-energy table (SSC_F, I_G) avoid the false positives of the clamped-energy
table (SSC_int, M series) on the same training runs? Matched by (body, arm, seed); training is identical by seed."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, "gibbs_capital.json")))
Mrows = {(r["body"], r["arm"], r["seed"]): r for r in
         json.load(open(os.path.join(HERE, "m_series.json"))) + json.load(open(os.path.join(HERE, "m_rh_dev.json")))}
EP = {"native", "wrongmap", "shuffled"}


def rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x)); return r


def rho(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(np.corrcoef(rank(a), rank(b))[0, 1]) if len(a) > 2 and a.std() and b.std() else float("nan")


def gmi(DF, beta):
    m = np.asarray(DF).mean(axis=2)
    z = -beta * (m - m.min(axis=1, keepdims=True)); p = np.exp(z); p /= p.sum(axis=1, keepdims=True)
    po = p.mean(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.where(p > 0, p * np.log2(p / po), 0).sum() / p.shape[0])


rows = []
for r in G:
    m = Mrows.get((r["body"], r["arm"], r["seed"]))
    d = {"arm": r["arm"], "body": r["body"], "seed": r["seed"],
         "dI_beh": r["post"]["I_beh"] - r["pre"]["I_beh"], "dSSC_F": r["post"]["SSC_F"] - r["pre"]["SSC_F"],
         "dI_G20": r["post"]["I_G"] - r["pre"]["I_G"],
         "dSSC_int": (m["curve"][-1]["SSC_int"] - m["curve"][0]["SSC_int"]) if m else float("nan"),
         "reg_I_beh": (abs(m["curve"][-1]["I_beh"] - r["post"]["I_beh"]) < 1e-9) if m else None}
    for beta in (0.5, 1, 2, 5):
        d[f"dI_G{beta}"] = gmi(r["post"]["DF"], beta) - gmi(r["pre"]["DF"], beta)
    rows.append(d)
print("regression (post I_beh identical to M series):", sum(bool(d["reg_I_beh"]) for d in rows), "/", len(rows))
cols = ["dI_beh", "dSSC_int", "dSSC_F", "dI_G0.5", "dI_G1", "dI_G2", "dI_G5", "dI_G20"]
print(f"{'arm':13s} {'n':>3s} " + " ".join(f"{c:>9s}" for c in cols))
for a in sorted({d["arm"] for d in rows}, key=lambda a: (a not in EP | {"frozen"}, a)):
    R = [d for d in rows if d["arm"] == a]
    print(f"{a:13s} {len(R):3d} " + " ".join(f"{np.nanmean([d[c] for d in R]):+9.3f}" for c in cols))
print()
for lab, sel in (("all", rows), ("non-EP + frozen", [d for d in rows if d["arm"] not in EP]), ("EP family", [d for d in rows if d["arm"] in EP])):
    print(f"{lab:16s} n={len(sel):3d} " + " ".join(f"rho(dI_beh,{c})={rho([d['dI_beh'] for d in sel], [d[c] for d in sel]):+.2f}" for c in cols[1:]))
print("\nfalse-positive rate (metric rises > 25% of native mean rise while dI_beh < 0.1), non-EP + shuffled + frozen:")
nat = {c: np.mean([d[c] for d in rows if d["arm"] == "native"]) for c in cols[1:]}
bad = [d for d in rows if d["arm"] not in ("native", "wrongmap") and d["dI_beh"] < 0.1]
print("  " + " ".join(f"{c}: {sum(d[c] > 0.25 * nat[c] for d in bad)}/{len(bad)}" for c in cols[1:]))

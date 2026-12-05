#!/usr/bin/env python3
"""Meter dev series M analysis (dev, descriptive). Per arm: post - pre deltas of acc_true, I_beh (label-free behaviour),
SSC_true (supervised), SSC_int (label-free interaction capital), coupling mass. Then:
  across ALL jobs     Spearman(dSSC_int, dI_beh) and Spearman(dSSC_true, dacc_true)
  without EP arms     the same over non-EP + null arms only (is the meter learner-independent?)
  dose (within job)   Spearman over the 7 checkpoints of SSC_int vs I_beh, per learning job, median per arm"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "m_series.json")))
EP = {"native", "wrongmap", "shuffled"}
NULL = {"frozen", "shuffled"}


def rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x)); return r


def rho(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(rank(a), rank(b))[0, 1])


def d(r, k):
    return r["curve"][-1][k] - r["curve"][0][k]


arms = sorted({r["arm"] for r in rows}, key=lambda a: (a not in EP | {"frozen"}, a))
print(f"{'arm':13s} {'n':>3s} {'dacc':>7s} {'dI_beh':>7s} {'dSSC_true':>10s} {'dSSC_int':>10s} {'sd_int':>8s} {'dmass':>8s} {'dose_rho':>8s}")
for a in arms:
    R = [r for r in rows if r["arm"] == a]
    dose = [rho([c["SSC_int"] for c in r["curve"]], [c["I_beh"] for c in r["curve"]]) for r in R]
    dose = [x for x in dose if x == x]
    print(f"{a:13s} {len(R):3d} {np.mean([d(r,'acc_true') for r in R]):+7.3f} {np.mean([d(r,'I_beh') for r in R]):+7.3f}"
          f" {np.mean([d(r,'SSC_true') for r in R]):+10.2f} {np.mean([d(r,'SSC_int') for r in R]):+10.2f}"
          f" {np.std([d(r,'SSC_int') for r in R]):8.2f} {np.mean([d(r,'mass') for r in R]):+8.2f}"
          f" {np.median(dose) if dose else float('nan'):8.2f}")
print()
for lab, sel in (("all jobs", rows), ("non-EP + frozen", [r for r in rows if r["arm"] not in EP]),
                 ("EP family", [r for r in rows if r["arm"] in EP])):
    print(f"{lab:16s} rho(dSSC_int, dI_beh) = {rho([d(r,'SSC_int') for r in sel], [d(r,'I_beh') for r in sel]):+.2f}"
          f"   rho(dSSC_true, dacc) = {rho([d(r,'SSC_true') for r in sel], [d(r,'acc_true') for r in sel]):+.2f}   n={len(sel)}")
print("\nper body (dSSC_int / dI_beh):")
bodies = sorted({r["body"] for r in rows})
print(f"{'arm':13s} " + " ".join(f"{b:>16s}" for b in bodies))
for a in arms:
    cells = []
    for b in bodies:
        R = [r for r in rows if r["arm"] == a and r["body"] == b]
        cells.append(f"{np.mean([d(r,'SSC_int') for r in R]):+8.1f}/{np.mean([d(r,'I_beh') for r in R]):+.2f}" if R else "-")
    print(f"{a:13s} " + " ".join(f"{c:>16s}" for c in cells))

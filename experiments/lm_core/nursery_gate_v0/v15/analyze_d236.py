#!/usr/bin/env python3
"""Score d236 (probe_d236_near_critical.py) against its declared predictions, from the per-organism JSONs.
usage: analyze_d236.py [DIR]
"""
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "v09", "artifacts", "v014_dev",
                                                         "d236_near_critical")
ARMS = ["W1", "HOPF_sub", "HOPF-0.5", "HOPF-0.2", "HOPF-0.05", "HOPF0", "EDGE0", "EDGE0.5", "EDGE0.9", "EDGE1.6"]
DELAYS = {"T1": (0, 100, 300, 1000, 3000), "T2": (0, 100, 300, 1000, 3000, 10000), "T3": (0, 100, 300, 1000, 3000)}
CENSOR = 150.0   # the certificate's longest lag (tu): a censored 1/e time is reported as > this

rows = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(DIR, "*_*.json"))) if "derivation" not in f]
by = {a: [r for r in rows if r["arm"] == a] for a in ARMS}


def m(rr, key):
    v = [r[key] for r in rr if key in r]
    return float(np.mean(v)) if v else float("nan")


def overtone(r):
    return any(r[f"T2|native|H|{d}"] - max(0.25, r[f"T2|swap|H|{d}"]) >= 0.10 and r[f"T2|p_reset|H_own|{d}"] >= 0.35
               for d in DELAYS["T2"] if d >= 300)


def tau(r):
    t = r["certificate"]["own"]["tau_e_tu"]
    return CENSOR if t is None else t


def retention(rr, floor=0.02):
    """R = (H_own(3000) - 0.25) / (H_own(300) - 0.25) on organism means (T2, native); None when there is no trace at
    300 steps to retain (mean H_own(300) within `floor` of chance)."""
    base = m(rr, "T2|native|H_own|300") - 0.25
    return None if base <= floor else (m(rr, "T2|native|H_own|3000") - 0.25) / base


def fmt_R(R):
    return "n/a (no trace at 300)" if R is None else f"{R:.2f}"


print(f"d236: {len(rows)} organisms from {DIR}")
for a in ARMS:
    rr = by[a]
    if not rr:
        continue
    cert = [r["certificate"] for r in rr]
    cens = sum(c["own"]["tau_e_tu"] is None for c in cert)
    print(f"\n## {a} ({len(rr)}): <a^2>_H {m(rr, 'mean_a2_H'):.3f} D_eff {m(rr, 'D_eff'):.3f} beta_eff {m(rr, 'beta_eff'):.3f}"
          f" | free A(t) 1/e: {np.mean([tau(r) for r in rr]):.1f} tu (censored {cens}/{len(rr)}),"
          f" canon units {np.mean([tau(r) * r['D_eff'] for r in rr]):.2f}; A at 1/10/30/100 tu "
          + " ".join(f"{np.mean([c['own']['A_at'].get(str(t), np.nan) for c in cert]):.3f}" for t in (1, 10, 30, 100)))
    for task in ("T1", "T2", "T3"):
        for cond, f in (("native", "H"), ("native", "H_own"), ("native", "H_phase_own"), ("native", "H_far_own"),
                        ("native", "P"), ("swap", "H"), ("swap", "H_own"), ("swap", "H_far_own"), ("p_reset", "H_own"),
                        ("p_reset", "H_far_own"), ("shuffled", "H_own")):
            if f"{task}|{cond}|{f}|0" in rr[0]:
                print(f"  {task} {cond:8s} {f:12s} " + " ".join(f"{m(rr, f'{task}|{cond}|{f}|{d}'):.3f}" for d in DELAYS[task]))
    held = [r["T2|p_reset|H_own|300"] - max(0.25, r["T2|swap|H_own|300"]) for r in rr]
    print(f"  hidden-held T2 trace at 300 (p_reset H_own - max(chance, swap H_own)): mean {np.mean(held):+.3f}"
          f" | retention R(3000:300): {fmt_R(retention(rr))} | overtone {sum(overtone(r) for r in rr)}/{len(rr)}")

print("\n## Declared predictions")
hopf = [a for a in ("HOPF-0.5", "HOPF-0.2", "HOPF-0.05", "HOPF0") if by[a]]
for a in hopf:
    rr = by[a]
    held = np.mean([r["T2|p_reset|H_own|300"] - max(0.25, r["T2|swap|H_own|300"]) for r in rr])
    ot = sum(overtone(r) for r in rr)
    print(f"P1 {a}: overtone {ot}/{len(rr)} (<= 2 required), hidden-held trace {held:+.3f} (< 0.10 required) -> "
          f"{'HOLDS' if ot <= 2 and held < 0.10 else 'FAILS'}")
if all(by[a] for a in ("EDGE0", "EDGE0.5", "EDGE0.9", "EDGE1.6")):
    t = {a: np.mean([tau(r) for r in by[a]]) for a in ("EDGE0", "EDGE0.5", "EDGE0.9", "EDGE1.6")}
    ok = t["EDGE1.6"] >= t["EDGE0.9"] > t["EDGE0.5"] and t["EDGE0.9"] >= 3 * t["EDGE0.5"] and t["EDGE0"] <= 10.0
    print(f"P2 free kernel 1/e (tu, censored at {CENSOR:.0f}): " + ", ".join(f"{a} {v:.1f}" for a, v in t.items())
          + f" -> {'HOLDS' if ok else 'FAILS'}")
    R = {a: retention(by[a]) for a in ("EDGE0", "EDGE0.9", "EDGE1.6")}
    # an edge arm with no trace at 300 has nothing to retain (P3 fails there); EDGE0 without a trace is consistent
    ok3 = (all(R[a] is not None and R[a] >= 0.5 for a in ("EDGE0.9", "EDGE1.6"))
           and (R["EDGE0"] is None or R["EDGE0"] < 0.5))
    print("P3 T2 retention R(3000:300), ratio of organism means: " + ", ".join(f"{a} {fmt_R(v)}" for a, v in R.items())
          + f" -> {'HOLDS' if ok3 else 'FAILS'}")
    far = [m(by["EDGE0"], f"T2|native|H_far_own|{d}") for d in DELAYS["T2"]]
    print("P4 EDGE0 far sites (T2 native H_far_own by delay): " + " ".join(f"{v:.3f}" for v in far)
          + f" -> {'HOLDS' if max(abs(v - 0.25) for v in far) <= 0.05 else 'FAILS'} (within 0.05 of chance)")

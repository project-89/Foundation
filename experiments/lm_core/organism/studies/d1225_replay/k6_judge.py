"""11.225's lines K6a-K6d on the fourteen 64-back organisms, as committed with the forecast (666695f90). Written on
2026-11-10 before any 64-back output was read. Reads key_wear.py's W_NAME.json and noisy_keys.py's P_NAME.json (both
scripts unchanged; noisy_keys.py with 2,000 draws and the last stretch from 96), the runs' checkpoint counters
(NAME.json.law.json) and the committed forecast (forecast_64.json). Runs no dynamics.

  K6a  the wear law at the fixed rate: filler homes with at least 2,000 hearings, predicted clean
       1 / sqrt(1 + 1.01 / n + 2.572e-5 n); holds if the median absolute error of clean is at most 0.02 on at least
       12 of 14 organisms, and on at least 6 of the 8 fresh seeds. (An organism with no such home does not count.)
  K6b  the forecast share on 96 to 120 against the run's own counters (no_accept / searches between the checkpoints
       96 and 120); holds if forecast over measured is in [0.5, 2.0] on at least 10 of 14.
  K6c  part P's bound: predicted at least the measured share on at least 13 of 14.
  K6d  one rate for every role: contexts' median rate over fillers' between 0.8 and 1.2, pooled over the fourteen
       (rate = (r - 1.01 / n) / n, every home key_wear.py lists, as K2 took them).
Described, not judged: the stretch 48 to 96; the busiest key's hearings against the forecast's; the rate by hearings.
Nothing is judged on a part: with a file missing the script prints which and stops.

usage: k6_judge.py OUT_DIR RUNS64_DIR [OUT_JSON]"""
import json
import os
import sys

import numpy as np

A0, RHO, FLOOR = 1.01, 2.572e-5, 2000.0
DEV = [f"C64d_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
FRESH = [f"C64f_{s}" for s in range(1301, 1309)]


def seed_of(name):
    return name.split("_")[1]


def rate(h):
    return (h["r"] - A0 / h["n_eff"]) / h["n_eff"]


def med(x):
    return float(np.median(x)) if len(x) else float("nan")


def main():
    d, runs = sys.argv[1:3]
    names = DEV + FRESH
    need = [f"{d}/W_{n}.json" for n in names] + [f"{d}/P_{n}.json" for n in names] + \
           [f"{runs}/{n}.json.law.json" for n in names] + [f"{d}/forecast_64.json"]
    missing = [f for f in need if not os.path.exists(f)]
    if missing:
        print("not complete; missing:", ", ".join(os.path.basename(f) for f in missing))
        return 1
    fc = json.load(open(f"{d}/forecast_64.json"))
    W = {n: json.load(open(f"{d}/W_{n}.json")) for n in names}
    homes = {n: [h for h in W[n]["homes"] if h["n_eff"] > 0] for n in names}
    res = {}
    print("K6a (the wear law at the fixed rate; filler homes with n >= 2000)")
    ok = {}
    for n in names:
        x = [h for h in homes[n] if h["role"] == "filler" and h["n_eff"] >= FLOOR]
        if not x:
            ok[n] = False
            print(f"   {n}: no filler home with n >= {FLOOR:.0f}")
            continue
        pr = np.array([1 / np.sqrt(1 + A0 / h["n_eff"] + RHO * h["n_eff"]) for h in x])
        me = np.array([h["clean"] for h in x])
        err = med(np.abs(pr - me))
        ok[n] = bool(err <= 0.02)
        print(f"   {n}: homes {len(x):3d}  n {min(h['n_eff'] for h in x):7.0f}-{max(h['n_eff'] for h in x):7.0f}"
              f"  measured clean {me.min():.3f}-{me.max():.3f}  median |error| {err:.4f}  mean signed error (predicted"
              f" - measured) {float((pr - me).mean()):+.4f}  {'ok' if ok[n] else 'over'}")
    a_all, a_fresh = sum(ok.values()), sum(ok[n] for n in FRESH)
    res["K6a"] = bool(a_all >= 12 and a_fresh >= 6)
    print(f"   ok on {a_all} of 14 (asked 12) and on {a_fresh} of 8 fresh (asked 6): {'HIT' if res['K6a'] else 'MISS'}")
    print("K6b (the forecast share on 96 to 120 against the run's own counters)")
    inb, early = 0, []
    for n in names:
        st = {int(c["P"]): c["stats"] for c in json.load(open(f"{runs}/{n}.json.law.json"))["checkpoints"]}
        f = fc[seed_of(n)]["forecast"]
        m = {}
        for lo, hi in ((48, 96), (96, 120)):
            m[hi] = (st[hi]["no_accept"] - st[lo]["no_accept"]) / max(st[hi]["searches"] - st[lo]["searches"], 1)
        m48 = st[48]["no_accept"] / max(st[48]["searches"], 1)
        ratio = f[2] / m[120] if m[120] > 0 else float("inf")
        inb += int(0.5 <= ratio <= 2.0)
        early.append((f[1], m[96]))
        print(f"   {n}: 96-120 forecast {f[2]:.4f}  measured {m[120]:.4f}  ratio {ratio:.3f}"
              f"  {'in' if 0.5 <= ratio <= 2.0 else 'out'};  48-96 forecast {f[1]:.4f}  measured {m[96]:.4f};"
              f"  0-48 measured {m48:.4f}")
    res["K6b"] = bool(inb >= 10)
    print(f"   forecast over measured in [0.5, 2.0] on {inb} of 14 (asked 10): {'HIT' if res['K6b'] else 'MISS'}")
    print("K6c (part P's bound: predicted at least measured)")
    up = 0
    for n in names:
        r = json.load(open(f"{d}/P_{n}.json"))
        up += int(r["predicted"] >= r["measured"])
        print(f"   {n}: predicted {r['predicted']:.4f}  measured {r['measured']:.4f}"
              f"  {'at least' if r['predicted'] >= r['measured'] else 'BELOW'};  fillers' share of predicted failures"
              f" {r['roles']['filler']['share_of_predicted_failures']:.3f}")
    res["K6c"] = bool(up >= 13)
    print(f"   predicted at least measured on {up} of 14 (asked 13): {'HIT' if res['K6c'] else 'MISS'}")
    print("K6d (one rate for every role; the fourteen pooled, every home)")
    by = {ro: [rate(h) for n in names for h in homes[n] if h["role"] == ro] for ro in ("context", "target", "filler")}
    for ro, x in by.items():
        print(f"   {ro:8s} homes {len(x):3d}  rate median {med(x):.3e}  quartiles"
              f" {np.percentile(x, 25) if x else float('nan'):.3e}, {np.percentile(x, 75) if x else float('nan'):.3e}")
    c, f = med(by["context"]), med(by["filler"])
    res["K6d"] = bool(f > 0 and 0.8 <= c / f <= 1.2)
    print(f"   contexts / fillers = {c / f if f else float('nan'):.3f} (asked 0.8 to 1.2): {'HIT' if res['K6d'] else 'MISS'}")
    print("Described, no line")
    big = [(a, b) for a, b in early if b >= 0.01]
    print(f"   48 to 96: measured share median {med([b for _, b in early]):.4f} (forecast median"
          f" {med([a for a, _ in early]):.4f}); runs with a measured share of at least 0.01: {len(big)}")
    for n in names:
        x = [h for h in homes[n] if h["role"] == "filler"]
        top = max((h["n_eff"] for h in x), default=float("nan"))
        print(f"   {n}: busiest filler key {top:.0f} hearings (forecast {fc[seed_of(n)]['n_end_max']:.0f});"
              f" filler homes {len(x)}; cues with more than one filler home"
              f" {sum(v > 1 for v in np.bincount([h['own'] for h in x])) if x else 0}")
    edges = [0, 300, 700, 1500, 3000, 6000, 10000, 14000, 20000, 1e9]
    for lo, hi in zip(edges[:-1], edges[1:]):
        a = [h for n in names for h in homes[n] if lo <= h["n_eff"] < hi]
        if a:
            mid = med([h["n_eff"] for h in a])
            print(f"   n {lo:6.0f}-{hi:6.0f}: {len(a):3d} homes  clean median {med([h['clean'] for h in a]):.3f}"
                  f"  law at the median n {1 / np.sqrt(1 + A0 / mid + RHO * mid):.3f}  rate median"
                  f" {med([rate(h) for h in a]):.3e}")
    if len(sys.argv) > 3:
        json.dump(res, open(sys.argv[3], "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())

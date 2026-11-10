"""11.225 follow-up: read key_wear.py's and noisy_keys.py's outputs against the lines K0-K5 as written in DESIGN.
usage: key_wear_report.py OUT_DIR"""
import json
import sys

import numpy as np

A0 = 1.01                                   # v / s^2 of 11.24 (s = 0.576, v = 0.335): the averaging term a / n
FLOOR = 2000.0
SEEN = ["HZ32_105_t3", "HZ32_106_t3"] + [f"L32_{s}_t{t}" for s in (105, 106) for t in range(3)]
NEW = [f"L{d}_{s}_t{t}" for d in (16, 24) for s in (105, 106) for t in range(3)]


def rate(h):
    return (h["r"] - A0 / h["n_eff"]) / h["n_eff"]


def med(x):
    return float(np.median(x)) if len(x) else float("nan")


def main():
    d = sys.argv[1]
    W = {n: json.load(open(f"{d}/W_{n}.json")) for n in SEEN + NEW}
    homes = {n: [h for h in W[n]["homes"] if h["n_eff"] > 0] for n in W}
    print("K0 (fitted on the eight organisms already read)")
    fit = [h for n in SEEN for h in homes[n] if h["n_eff"] >= FLOOR]
    rs = np.array([rate(h) for h in fit])
    rho = med(rs)
    print(f"   homes with n >= {FLOOR:.0f}: {len(fit)}; rho = median (r - {A0}/n)/n = {rho:.3e}"
          f"  (quartiles {np.percentile(rs, 25):.3e}, {np.percentile(rs, 75):.3e})")
    for ro in ("context", "target", "filler"):
        x = [h for n in SEEN for h in homes[n] if h["role"] == ro]
        if x:
            q = [h["n_eff"] / max(h["own_wins"], 1) for h in x]
            print(f"   {ro:8s} homes {len(x):3d}: n from {min(h['n_eff'] for h in x):8.0f} to {max(h['n_eff'] for h in x):8.0f};"
                  f" n / (presentations of its cue it won) median {med(q):.3f}; rate median {med([rate(h) for h in x]):.3e}")
    for n in SEEN:
        P = 512 if n.startswith("HZ") else 256
        x = [h["n_eff"] / (h["plays_per_trial"] * 16 * P) for h in homes[n] if h["role"] == "filler"]
        print(f"   {n}: filler homes {len(x)}; n / nominal count (plays x 16 x {P}) median {med(x):.3f},"
              f" least {min(x):.3f}, most {max(x):.3f}")
    print("K1 (the law out of sample: the twelve at 16 and 24 back; homes with n >= 2000)")
    ok = 0
    allp, allm = [], []
    for n in NEW:
        x = [h for h in homes[n] if h["n_eff"] >= FLOOR]
        if not x:
            print(f"   {n}: no home with n >= {FLOOR:.0f}")
            continue
        pr = np.array([1 / np.sqrt(1 + A0 / h["n_eff"] + rho * h["n_eff"]) for h in x])
        me = np.array([h["clean"] for h in x])
        err = med(np.abs(pr - me))
        ok += int(err <= 0.02)
        allp += list(pr)
        allm += list(me)
        print(f"   {n}: homes {len(x):3d}  n {min(h['n_eff'] for h in x):7.0f}-{max(h['n_eff'] for h in x):7.0f}"
              f"  measured clean {me.min():.3f}-{me.max():.3f}  median |error| {err:.4f}"
              f"  mean signed error (predicted - measured) {float((pr - me).mean()):+.4f}  {'ok' if err <= 0.02 else 'over'}")
    cor = float(np.corrcoef(allp, allm)[0, 1]) if len(allp) > 2 else float("nan")
    print(f"   organisms with median |error| <= 0.02: {ok} of 12 (asked 10); pooled correlation {cor:.3f} (asked 0.80)"
          f" over {len(allp)} homes: {'HIT' if ok >= 10 and cor >= 0.80 else 'MISS'}")
    print("K2 (one rate for every role; the twelve pooled, every home)")
    by = {ro: [rate(h) for n in NEW for h in homes[n] if h["role"] == ro] for ro in ("context", "target", "filler")}
    for ro, x in by.items():
        print(f"   {ro:8s} homes {len(x):3d}  rate median {med(x):.3e}  quartiles"
              f" {np.percentile(x, 25) if x else float('nan'):.3e}, {np.percentile(x, 75) if x else float('nan'):.3e}")
    c, f = med(by["context"]), med(by["filler"])
    k2 = c > 0 and f > 0 and max(c, f) / min(c, f) <= 1.5
    print(f"   contexts / fillers = {c / f if f else float('nan'):.3f} (asked within a factor 1.5): {'HIT' if k2 else 'MISS'}")
    print("K3 (not another cue: the off-cue power inside the other cues' span; filler homes with n >= 2000)")
    k3 = True
    for dep, names in ((16, [n for n in NEW if n.startswith("L16")]), (24, [n for n in NEW if n.startswith("L24")]),
                       (32, SEEN)):
        x = [h["span"] for n in names for h in homes[n] if h["role"] == "filler" and h["n_eff"] >= FLOOR]
        ch = W[names[0]]["span_chance"]
        good = len(x) > 0 and abs(med(x) - ch) <= 0.10
        k3 = k3 and good
        print(f"   {dep} back: homes {len(x):3d}  median {med(x):.3f}  (chance {ch:.3f})  {'ok' if good else 'off'}")
    print(f"   {'HIT' if k3 else 'MISS'}")
    print("K4 (where the loss sits: sizes against phases; filler homes with n >= 2000, the twenty pooled)")
    x = [h for n in SEEN + NEW for h in homes[n] if h["role"] == "filler" and h["n_eff"] >= FLOOR]
    sh = [(1 - h["A"] ** 2) / max((1 - h["A"] ** 2) + (1 - h["Phi"] ** 2), 1e-300) for h in x]
    print(f"   homes {len(x)}: the sizes' share of the loss, median {med(sh):.3f} (quartiles {np.percentile(sh, 25):.3f},"
          f" {np.percentile(sh, 75):.3f}); A median {med([h['A'] for h in x]):.4f}, Phi median {med([h['Phi'] for h in x]):.4f}:"
          f" {'HIT' if 0.25 <= med(sh) <= 0.75 else 'MISS'} (asked 0.25 to 0.75)")
    print("K5 (part P's method at 16 and 24 back)")
    ok = 0
    meas = {16: [], 24: []}
    for n in NEW:
        r = json.load(open(f"{d}/P_{n}.json"))
        ratio = r["predicted"] / r["measured"] if r["measured"] > 0 else float("inf")
        ok += int(1.0 <= ratio <= 2.2)
        meas[int(n[1:3])].append(r["measured"])
        print(f"   {n}: predicted {r['predicted']:.4f}  measured {r['measured']:.4f}  ratio {ratio:.3f}"
              f"  fillers' share of predicted failures {r['roles']['filler']['share_of_predicted_failures']:.3f}"
              f"  filler clean {r['roles']['filler']['clean_weighted_mean']:.3f}")
    m32 = float(np.mean([json.load(open(f"{d}/P_{n}.json"))["measured"] for n in SEEN if n.startswith("L32")]))
    m16, m24 = float(np.mean(meas[16])), float(np.mean(meas[24]))
    print(f"   ratio in [1.0, 2.2]: {ok} of 12 (asked 9): {'HIT' if ok >= 9 else 'MISS'};  measured share, mean of six:"
          f" 16 back {m16:.4f}, 24 back {m24:.4f}, 32 back {m32:.4f}: {'HIT' if m16 < m24 < m32 else 'MISS'} (asked rising)")
    print("Described, no line")
    for label, names in (("16 back", [n for n in NEW if n.startswith("L16")]),
                         ("24 back", [n for n in NEW if n.startswith("L24")]), ("32 back (eight)", SEEN)):
        for ro in ("context", "target", "filler"):
            x = [h for n in names for h in homes[n] if h["role"] == ro]
            if x:
                print(f"   {label:16s} {ro:8s} homes {len(x):3d}  n {min(h['n_eff'] for h in x):7.0f}-{max(h['n_eff'] for h in x):7.0f}"
                      f"  clean median {med([h['clean'] for h in x]):.3f}  rows alike median {med([h['rows'] for h in x]):.3f}"
                      f"  clean^2 median {med([h['clean'] ** 2 for h in x]):.3f}")
    print("   clean match by the trace's size, the twelve (out of sample) against the eight:")
    edges = [0, 300, 700, 1500, 3000, 6000, 10000, 14000, 20000, 28000, 1e9]
    for lo, hi in zip(edges[:-1], edges[1:]):
        a = [h for n in NEW for h in homes[n] if lo <= h["n_eff"] < hi]
        b = [h for n in SEEN for h in homes[n] if lo <= h["n_eff"] < hi]
        mid = med([h["n_eff"] for h in a + b]) if a or b else float("nan")
        law = 1 / np.sqrt(1 + A0 / mid + rho * mid) if a or b else float("nan")
        print(f"      n {lo:6.0f}-{hi:6.0f}: twelve {len(a):3d} homes clean {med([h['clean'] for h in a]):.3f}"
              f"   eight {len(b):3d} homes clean {med([h['clean'] for h in b]):.3f}   law at the median n {law:.3f}")


if __name__ == "__main__":
    main()

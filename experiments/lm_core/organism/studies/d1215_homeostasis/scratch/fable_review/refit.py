"""Independent re-read of the soft ladder's law fit (DESIGN 11.214/11.215). Development, no line.
Reads only the ladder's saved .law.json files. Single thread.

A. the judge's fit, reproduced;
B. the seed effect: each seed alone, and a shared law with a per-seed shift;
C. the form of the depth shift: power, logarithmic and linear in D, with what each predicts at 64-256 back;
D. leave one depth out;
E. slots in use by depth and checkpoint.
usage: python3 refit.py RUNS_DIR"""
import glob
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares

FLOOR = 0.25


def unit_of(name):
    p = os.path.basename(name).replace(".json", "").split("_")
    return int(p[0][1:]), int(p[1]), int(p[2][1:])


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def load(runs_dir):
    rows = []
    for f in sorted(glob.glob(os.path.join(runs_dir, "L*_*_t*.json"))):
        if f.endswith(".law.json") or not os.path.exists(f + ".law.json"):
            continue
        D, s, t = unit_of(f)
        for ck in json.load(open(f + ".law.json"))["checkpoints"]:
            if valid(ck):
                rows.append(dict(D=D, s=s, t=t, P=int(ck["P"]), acc=ck["eval"]["target"], in_use=ck["in_use"]))
    return rows


def cells_of(rows, keep=lambda r: True):
    c = defaultdict(list)
    for r in rows:
        if keep(r):
            c[(r["D"], r["P"])].append(r["acc"])
    return c


def shift(form, D, p):
    """log2 of the half-way training P50 at depth D. p = (c, b)."""
    c, b = p
    if form == "power":
        return c + b * np.log2(D / 16.0)
    if form == "log":                                    # P50 = 2^c (1 + b log2(D/16))
        return c + np.log2(np.maximum(1e-9, 1.0 + b * np.log2(D / 16.0)))
    if form == "linear":                                 # P50 = 2^c (1 + b (D/16 - 1))
        return c + np.log2(np.maximum(1e-9, 1.0 + b * (D / 16.0 - 1.0)))
    raise ValueError(form)


def model(form, p, D, P):
    A, k = p[0], p[1]
    return FLOOR + (A - FLOOR) / (1.0 + 2.0 ** (-k * (np.log2(P) - shift(form, D, p[2:4]))))


def fit(cells, form="power", min_n=2):
    keys = sorted(k for k, v in cells.items() if len(v) >= min_n)
    y = np.array([np.mean(cells[k]) for k in keys])
    w = np.array([len(cells[k]) / max(np.var(cells[k], ddof=1) if len(cells[k]) > 1 else 0.0, 0.03 ** 2)
                  for k in keys])
    Ds = np.array([k[0] for k in keys], float)
    Ps = np.array([k[1] for k in keys], float)
    res = least_squares(lambda p: np.sqrt(w) * (model(form, p, Ds, Ps) - y), [0.9, 2.0, 6.0, 0.5],
                        bounds=([0.3, 0.2, 2.0, -3.0], [1.0, 20.0, 12.0, 8.0]))
    chi2 = float(np.sum(w * (model(form, res.x, Ds, Ps) - y) ** 2))
    return res.x, chi2, len(keys) - 4


def pstar(form, p, D, a=0.80):
    A, k = p[0], p[1]
    return float(2.0 ** (shift(form, np.array(float(D)), p[2:4]) - (1.0 / k) * math.log2((A - a) / (a - FLOOR))))


def main(argv):
    rows = load(argv[0])
    cells = cells_of(rows)
    print("A. THE JUDGE'S FIT, REPRODUCED")
    p, chi2, dof = fit(cells)
    print(f"  A {p[0]:.3f}, k {p[1]:.2f}, c {p[2]:.2f}, beta {p[3]:.3f}; chi2/dof {chi2 / dof:.2f} ({dof} dof); "
          f"P*(64) {pstar('power', p, 64):.1f}; acc(64, 120) {float(model('power', p, 64.0, 120.0)):.3f}")

    print("B. THE SEED EFFECT")
    for s in (105, 106):
        cs = cells_of(rows, lambda r, s=s: r["s"] == s)
        ps, ch, df = fit(cs)
        print(f"  seed {s} alone (3 paths): A {ps[0]:.3f}, k {ps[1]:.2f}, c {ps[2]:.2f}, beta {ps[3]:.3f}; "
              f"chi2/dof {ch / df:.2f}; P*(16) {pstar('power', ps, 16):.0f}, P*(32) {pstar('power', ps, 32):.0f}, "
              f"P*(64) {pstar('power', ps, 64):.0f}; acc(64, 120) {float(model('power', ps, 64.0, 120.0)):.3f}")
    # the cell means by seed at the steep checkpoints
    for P in (48, 96):
        line = []
        for D in (16, 24, 32):
            a = [np.mean([r["acc"] for r in rows if r["D"] == D and r["P"] == P and r["s"] == s]) for s in (105, 106)]
            line.append(f"D{D} {a[0]:.3f} / {a[1]:.3f}")
        print(f"  P{P}, seed 105 / 106: " + "; ".join(line))
    # run-level residual split: between seeds against within a seed (over paths)
    res = defaultdict(list)
    for r in rows:
        if r["P"] in (48, 96):
            res[(r["D"], r["P"], r["s"])].append(r["acc"] - float(model("power", p, float(r["D"]), float(r["P"]))))
    within = np.mean([np.var(v, ddof=1) for v in res.values()])
    seed_gap = [np.mean(res[(D, P, 105)]) - np.mean(res[(D, P, 106)]) for D in (16, 24, 32) for P in (48, 96)]
    print(f"  residuals at P48 and P96: sd over paths within a seed {math.sqrt(within):.3f}; "
          f"seed 105 minus 106, per cell: " + ", ".join(f"{g:+.3f}" for g in seed_gap)
          + f" (mean {np.mean(seed_gap):+.3f})")

    print("C. THE FORM OF THE DEPTH SHIFT (the same logistic; P50 as a function of D)")
    fits = {}
    for form in ("power", "log", "linear"):
        pf, ch, df = fit(cells, form)
        fits[form] = pf
        print(f"  {form:6s}: chi2 {ch:.2f} ({df} dof), A {pf[0]:.3f}, k {pf[1]:.2f}, c {pf[2]:.2f}, b {pf[3]:.3f}; "
              "P*(0.80) at 16/24/32/64/128/256: "
              + "/".join(f"{pstar(form, pf, D):.0f}" for D in (16, 24, 32, 64, 128, 256))
              + f"; acc(64, 120) {float(model(form, pf, 64.0, 120.0)):.3f}")
    print("  what a run at 128 back would read under each form, at P = 160 / 192 / 224: "
          + "; ".join(f"{form} " + "/".join(f"{float(model(form, fits[form], 128.0, float(P))):.3f}"
                                             for P in (160, 192, 224)) for form in fits))
    print("  what a run at 8 back would read under each form, at P = 24 / 32 / 48: "
          + "; ".join(f"{form} " + "/".join(f"{float(model(form, fits[form], 8.0, float(P))):.3f}"
                                             for P in (24, 32, 48)) for form in fits))

    print("D. LEAVE ONE DEPTH OUT (power form; fit on two depths, read the third)")
    for out in (16, 24, 32):
        ct = cells_of(rows, lambda r, out=out: r["D"] != out)
        pt, ch, df = fit(ct)
        errs = []
        for P in (24, 48, 96, 160, 256):
            obs = float(np.mean(cells[(out, P)]))
            errs.append(f"P{P} {float(model('power', pt, float(out), float(P))):.3f} vs {obs:.3f}")
        print(f"  without D{out}: beta {pt[3]:.3f}, P*(64) {pstar('power', pt, 64):.0f}, acc(64, 120) "
              f"{float(model('power', pt, 64.0, 120.0)):.3f}; D{out} predicted vs measured: " + ", ".join(errs))

    print("E. SLOTS IN USE (mean over the 6 runs)")
    for D in (16, 24, 32):
        print(f"  D{D}: " + ", ".join(
            f"P{P} {np.mean([r['in_use'] for r in rows if r['D'] == D and r['P'] == P]):.1f}"
            for P in (24, 48, 96, 160, 256)))


if __name__ == "__main__":
    main(sys.argv[1:])

"""Worker law_data_first, part 2 (written 23:20 MST, after analysis.out was read; POST HOC; no organism is run).
1. P*(D; 0.80) per depth with bootstrap intervals (runs resampled within the cell).
2. Within-seed spread of single-run shifts, and what a paired 64/128 design on new fresh seeds could resolve.
3. Prediction intervals for a 128-back cell on the development seeds (6 runs) under F1 and F4, joint fit, bootstrap
   over (seed, path) units (ladder + C64d) plus the new cell's own run sampling.
4. Sensitivity (not a form): the power form with A and k refit jointly on 16-64 (4 parameters).
usage: python3 -B analysis2.py > analysis2.out"""
import math
import sys
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, "/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_data_first")
import analysis as M

rng = np.random.default_rng(1111)
NB = 400


def main():
    rows = M.load()
    lad = lambda r: r["arm"] == "ladder"
    p4, _, _ = M.judge_fit(M.cells_of(rows, lad))
    A, k = float(p4[0]), float(p4[1])

    def pstar(c):
        return 2.0 ** (c - (1.0 / k) * math.log2((A - 0.80) / (0.80 - M.FLOOR)))

    print("1. P*(D; 0.80) per cell, bootstrap 90% over runs within the cell (A, k fixed)")
    groups = [("D16", lambda r: lad(r) and r["D"] == 16), ("D24", lambda r: lad(r) and r["D"] == 24),
              ("D32", lambda r: lad(r) and r["D"] == 32), ("C64d", lambda r: r["arm"] == "c64d"),
              ("C64f", lambda r: r["arm"] == "c64f")]
    for lab, f in groups:
        runs = sorted(set(r["name"] for r in rows if f(r)))
        by = {n: [r for r in rows if r["name"] == n] for n in runs}
        c0 = M.free_shift(M.cells_of(rows, f), A, k)
        bs = []
        for _ in range(NB):
            pick = [runs[i] for i in rng.integers(len(runs), size=len(runs))]
            if len(set(pick)) < 2:
                continue
            cc = defaultdict(list)
            for n in pick:
                for r in by[n]:
                    if r["ok"]:
                        cc[(r["D"], r["P"])].append(r["acc"])
            bs.append(pstar(M.free_shift(cc, A, k)))
        print(f"  {lab}: P*(0.80) {pstar(c0):.1f} [{np.percentile(bs, 5):.1f}, {np.percentile(bs, 95):.1f}] "
              f"(runs {len(runs)})")

    print("\n2. single-run shifts (A, k fixed; checkpoints below 0.97), within-seed spread")
    per = defaultdict(list)
    for n in sorted(set(r["name"] for r in rows if r["arm"] in ("ladder", "c64d", "hz"))):
        rs = [r for r in rows if r["name"] == n and r["P"] <= 256]
        per[(rs[0]["D"], rs[0]["s"], rs[0]["arm"] if rs[0]["arm"] != "hz" else "ladder")].append(M.run_shift(rs, A, k))
    resid = []
    for key, v in sorted(per.items()):
        print(f"  D{key[0]} seed {key[1]} ({key[2]}): " + ", ".join(f"{x:.2f}" for x in v)
              + f"  mean {np.mean(v):.3f} sd {np.std(v, ddof=1):.3f}")
        resid += list(np.array(v) - np.mean(v))
    dof = sum(len(v) - 1 for v in per.values())
    sd_w = math.sqrt(sum(x * x for x in resid) / dof)
    print(f"  pooled within (depth, seed) sd of a single-run shift: {sd_w:.3f} ({dof} dof)")
    cf = [M.run_shift([r for r in rows if r["name"] == n], A, k)
          for n in sorted(set(r["name"] for r in rows if r["arm"] == "c64f"))]
    print(f"  C64f single-run shifts: " + ", ".join(f"{x:.2f}" for x in cf) + f"  sd {np.std(cf, ddof=1):.3f} "
          f"(seeds + paths)")
    # seed effect: per-seed mean shift difference at each depth
    for D in (16, 24, 32, 64):
        arm = "c64d" if D == 64 else "ladder"
        print(f"  D{D}: seed 106 minus seed 105 mean shift {np.mean(per[(D, 106, arm)]) - np.mean(per[(D, 105, arm)]):+.3f}")
    for nseeds in (6, 8, 12):
        se = sd_w * math.sqrt(2) / math.sqrt(nseeds)
        print(f"  paired 64/128 on {nseeds} new seeds (one path each depth): se of mean delta-c about {se:.3f}; "
              f"F1 (+0.236) vs F4 (+0.085): {(0.236 - 0.085) / se:.1f} se; F1 vs F0 (0): {0.236 / se:.1f} se; "
              f"F3 (+0.426) vs F4: {(0.426 - 0.085) / se:.1f} se")

    print("\n3. a 128-back cell on the development seeds (105, 106; three paths each), joint fit, 90% intervals")
    units = sorted(set((r["s"], r["t"]) for r in rows if r["arm"] in ("ladder", "c64d")))
    d_cells = M.cells_of(rows, lambda r: r["arm"] == "c64d")
    lad_cells = M.cells_of(rows, lad)
    for form in ("F0", "F1", "F2", "F3", "F4"):
        joint = defaultdict(list)
        for kk, v in list(lad_cells.items()) + list(d_cells.items()):
            joint[kk] += v
        qj = M.fit_form(form, joint, A, k)[0]
        c128 = float(np.atleast_1d(M.cform(form, 128.0, qj))[0])
        sims = defaultdict(list)
        for _ in range(NB):
            pick = [units[i] for i in rng.integers(len(units), size=len(units))]
            cc = defaultdict(list)
            for u in pick:
                for r in rows:
                    if r["ok"] and r["arm"] in ("ladder", "c64d") and (r["s"], r["t"]) == u:
                        cc[(r["D"], r["P"])].append(r["acc"])
            qb = M.fit_form(form, cc, A, k)[0]
            cb = float(np.atleast_1d(M.cform(form, 128.0, qb))[0])
            for P in (96, 120, 160):
                mu = float(M.acc_c(A, k, cb, P))
                sdr = 0.10 if mu < 0.90 else 0.05          # run sd by level, from the cells above (0.04 to 0.12)
                sims[P].append(mu + rng.normal(0, sdr / math.sqrt(6)))
        print(f"  {form}: c(128) {c128:.3f}, P*(0.80) {pstar(c128):.0f}; cell mean of 6: " + "; ".join(
            f"P{P} {float(M.acc_c(A, k, c128, P)):.3f} [{np.percentile(v, 5):.3f}, {np.percentile(v, 95):.3f}]"
            for P, v in sorted(sims.items())))

    print("\n4. sensitivity (not a form): power law with A, k, c, beta all fitted on the ladder + C64d")
    joint = defaultdict(list)
    for kk, v in list(lad_cells.items()) + list(d_cells.items()):
        joint[kk] += v
    keys, y, w, D, P = M.wls_arrays(joint)
    res = least_squares(lambda p: np.sqrt(w) * (M.curve4(p, D, P) - y), [0.9, 2.0, 6.5, 0.3],
                        bounds=([0.30, 0.2, 2.0, -3.0], [1.0, 20.0, 12.0, 4.0]))
    chi2 = float(np.sum(w * (M.curve4(res.x, D, P) - y) ** 2))
    print(f"  A {res.x[0]:.3f} k {res.x[1]:.3f} c {res.x[2]:.3f} beta {res.x[3]:.3f}; chi2/dof {chi2 / (len(keys) - 4):.2f}; "
          f"acc(128, 96/120/160) " + "/".join(f"{float(M.curve4(res.x, 128.0, Pp)):.3f}" for Pp in (96, 120, 160)))
    # the same 4-parameter power law, ladder only, without D16 (a check on where beta comes from)
    for lab, keep in (("16-64 without D16", lambda kk: kk[0] != 16), ("24-64", lambda kk: kk[0] >= 24),
                      ("32-64", lambda kk: kk[0] >= 32)):
        sub = {kk: v for kk, v in joint.items() if keep(kk)}
        q, ch, df = M.fit_form("F1", sub, A, k)
        print(f"  F1 (A, k fixed) on {lab}: c0 {q[0]:.3f} b {q[1]:.3f}; chi2/dof {ch / max(df, 1):.2f}")


if __name__ == "__main__":
    main()

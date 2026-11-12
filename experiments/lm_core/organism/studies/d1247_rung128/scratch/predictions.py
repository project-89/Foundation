"""rung128 scratch (2026-11-12): numpy-only reproduction of the three competing predictions for the 128-back rung, and
the old fit's 90% interval at 128 back computed by judge_1214.py's own method (bootstrap over (seed, tag) units, then
the P_c interval formula half = 1.645 sqrt(((hi - lo)/3.29)^2 + sd_run^2/6)).
Reads saved .law.json files only (d1215/runs_ks: the soft ladder; d1215/runs64_ks: C64d). Runs no organism.
The workers' scripts used scipy.optimize.least_squares; this python has no scipy, so a small bounded Levenberg-Marquardt
stands in. Points should agree to about 1e-3; bootstrap intervals to sampling error.
usage: python3 -B predictions.py > predictions.out"""
import glob
import json
import math
import os
from collections import defaultdict

import numpy as np

R = "/Users/parzival/workspace/foundation-runs/d1215"
FLOOR = 0.25


def lsq(res, x0, lo, hi, iters=400):
    """minimise |res(x)|^2 on the box [lo, hi]: Levenberg-Marquardt, forward-difference Jacobian, active-set bounds."""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    x = np.clip(np.asarray(x0, float), lo, hi)
    r = res(x)
    f = float(r @ r)
    lam = 1e-3
    for _ in range(iters):
        n = len(x)
        J = np.empty((len(r), n))
        for j in range(n):
            h = 1e-7 * max(1.0, abs(x[j]))
            xp = x.copy()
            if x[j] + h <= hi[j]:
                xp[j] += h
                J[:, j] = (res(xp) - r) / h
            else:
                xp[j] -= h
                J[:, j] = (r - res(xp)) / h
        g = J.T @ r
        free = ~(((x <= lo) & (g > 0)) | ((x >= hi) & (g < 0)))
        if not free.any():
            break
        Jf, gf = J[:, free], g[free]
        H = Jf.T @ Jf
        moved = False
        for _ in range(40):
            step = np.zeros(n)
            step[free] = np.linalg.solve(H + lam * (np.diag(np.diag(H)) + 1e-12 * np.eye(len(gf))), -gf)
            xn = np.clip(x + step, lo, hi)
            rn = res(xn)
            fn = float(rn @ rn)
            if fn < f:
                rel = (f - fn) / max(f, 1e-30)
                x, r, f = xn, rn, fn
                lam = max(lam / 3.0, 1e-12)
                moved = True
                break
            lam *= 4.0
        if not moved or rel < 1e-13:
            break
    return x, f


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def load():
    rows = []
    for f in sorted(glob.glob(f"{R}/runs_ks/L*_*_t*.json.law.json")):
        p = os.path.basename(f).replace(".json.law.json", "").split("_")
        D, s, t = int(p[0][1:]), int(p[1]), int(p[2][1:])
        for ck in json.load(open(f))["checkpoints"]:
            rows.append(dict(arm="ladder", D=D, s=s, t=t, P=int(ck["P"]), acc=ck["eval"]["target"], ok=valid(ck)))
    for f in sorted(glob.glob(f"{R}/runs64_ks/C64d_*_t*.json.law.json")):
        p = os.path.basename(f).replace(".json.law.json", "").split("_")
        s, t = int(p[1]), int(p[2][1:])
        for ck in json.load(open(f))["checkpoints"]:
            rows.append(dict(arm="c64d", D=64, s=s, t=t, P=int(ck["P"]), acc=ck["eval"]["target"], ok=valid(ck)))
    return rows


def cells_of(rows, keep):
    c = defaultdict(list)
    for r in rows:
        if r["ok"] and keep(r):
            c[(r["D"], r["P"])].append(r["acc"])
    return c


def arrays(cells, domain=None):
    keys = sorted(k for k, v in cells.items() if len(v) >= 2 and (domain is None or k[0] in domain))
    y = np.array([np.mean(cells[k]) for k in keys])
    w = np.array([len(cells[k]) / max(np.var(cells[k], ddof=1), 0.03 ** 2) for k in keys])
    return keys, y, w, np.array([k[0] for k in keys], float), np.array([k[1] for k in keys], float)


def curve(p, D, P):
    A, k, c, b = p
    return FLOOR + (A - FLOOR) / (1.0 + 2.0 ** (-k * (np.log2(P) - c - b * np.log2(D / 16.0))))


def acc_c(A, k, c, P):
    return FLOOR + (A - FLOOR) / (1.0 + 2.0 ** (-k * (np.log2(P) - c)))


def pstar(p, D, a=0.80):
    A, k, c, b = p
    return float(2.0 ** (c - (1.0 / k) * math.log2((A - a) / (a - FLOOR))) * (D / 16.0) ** b) if A > a else float("inf")


def judge_fit(cells):
    keys, y, w, D, P = arrays(cells, (16, 24, 32))
    x, f = lsq(lambda p: np.sqrt(w) * (curve(p, D, P) - y), [0.9, 2.0, 6.5, 0.5],
               [0.30, 0.2, 2.0, -3.0], [1.0, 20.0, 12.0, 4.0])
    return x, f, len(keys) - 4


def main():
    rows = load()
    lad = cells_of(rows, lambda r: r["arm"] == "ladder")
    print("ladder cells (D, P): mean (n): " + "; ".join(f"({D},{P}) {np.mean(v):.3f} ({len(v)})"
                                                      for (D, P), v in sorted(lad.items())))
    print("invalid checkpoints:", [(r["arm"], r["D"], r["s"], r["t"], r["P"]) for r in rows if not r["ok"]])
    p4, chi2, dof = judge_fit(lad)
    print(f"\nA. THE 11.215 SOFT-LADDER FIT (judge_1214 method; DESIGN 23306 says A 1.000, k 3.25, c 5.54, beta 0.439, "
          f"chi2/dof 0.55, P*(128) 158 [123, 203]):")
    print(f"   A {p4[0]:.4f} k {p4[1]:.4f} c {p4[2]:.4f} beta {p4[3]:.4f}; chi2 {chi2:.3f} on {dof} dof "
          f"({chi2 / dof:.2f})")
    for D in (64, 128):
        print(f"   P*({D}; 0.80) = {pstar(p4, D):.1f};  acc at ({D}, P48 / P96 / P120 / P160) = "
              + " / ".join(f"{float(curve(p4, D, P)):.3f}" for P in (48, 96, 120, 160)))
    units = sorted({(r["s"], r["t"]) for r in rows if r["arm"] == "ladder"})
    by = defaultdict(dict)
    for r in rows:
        if r["arm"] == "ladder" and r["ok"]:
            by[(r["s"], r["t"])][(r["D"], r["P"])] = r["acc"]
    brng = np.random.default_rng(12140)
    boots = []
    for _ in range(2000):
        pick = [units[i] for i in brng.integers(len(units), size=len(units))]
        bc = defaultdict(list)
        for u in pick:
            for key, a in by[u].items():
                bc[key].append(a)
        boots.append(judge_fit(bc)[0])
    boots = np.array(boots)
    print(f"   bootstrap (2000 over (seed, tag)): beta 90% [{np.percentile(boots[:, 3], 5):.3f}, "
          f"{np.percentile(boots[:, 3], 95):.3f}] (DESIGN: 0.296-0.594)")
    for D in (64, 128):
        ps = [pstar(b, D) for b in boots]
        print(f"   P*({D}; 0.80) 90% [{np.percentile(ps, 5):.0f}, {np.percentile(ps, 95):.0f}]")
    sd_run = float(np.sqrt(np.mean([np.var(v, ddof=1) for k, v in lad.items() if len(v) >= 2 and k[0] in (16, 24, 32)])))
    print(f"   run sd (judge_1214's sd_run over the domain cells) {sd_run:.4f} (DESIGN 23341: 0.062)")
    pc_old = None
    for D, P in ((64, 120), (128, 48), (128, 96), (128, 120)):
        cv = [float(curve(b, D, P)) for b in boots]
        lo_, hi_ = np.percentile(cv, [5, 95])
        mid = float(curve(p4, D, P))
        half = 1.645 * math.sqrt(((hi_ - lo_) / 3.29) ** 2 + sd_run ** 2 / 6.0)
        print(f"   OLD FIT at ({D}, P{P}): mean of 6 predicted {mid:.3f}, 90% interval [{mid - half:.3f}, {mid + half:.3f}]"
              f" (curve-only 90% [{lo_:.3f}, {hi_:.3f}])" + ("  <- check against 11.215's committed [0.730, 0.899]"
                                                              if D == 64 else ""))
        if (D, P) == (128, 120):
            pc_old = (mid, mid - half, mid + half)
    A, k = float(p4[0]), float(p4[1])

    print(f"\nB. F1, THE POWER LAW REFITTED ON 16-64 BACK (ladder + C64d; A {A:.4f} and k {k:.4f} fixed; law_data_first "
          f"analysis.py / analysis2.py section 3; reported: b 0.236, c(128) 6.328, P* 110, P120 0.840 [0.749, 0.916])")
    joint = defaultdict(list)
    for kk, v in list(lad.items()) + list(cells_of(rows, lambda r: r["arm"] == "c64d").items()):
        joint[kk] += v

    def fit_f1(cells):
        keys, y, w, D, P = arrays(cells)
        q, f = lsq(lambda q: np.sqrt(w) * (acc_c(A, k, q[0] + q[1] * np.log2(D / 16.0), P) - y), [5.6, 0.4],
                   [2.0, -3.0], [12.0, 20.0])
        return q, f, len(keys) - 2
    q, f, d = fit_f1(joint)
    c128 = q[0] + q[1] * 3.0
    c64 = q[0] + q[1] * 2.0
    print(f"   c0 {q[0]:.4f}, b {q[1]:.4f}; chi2/dof {f / d:.2f} ({d} dof); c(64) {c64:.3f}, c(128) {c128:.3f}; "
          f"P*(128) {2 ** (c128 - (1 / k) * math.log2((A - 0.8) / 0.55)):.1f}")
    print("   acc at 128 back, P48 / P96 / P120 / P160: " + " / ".join(f"{float(acc_c(A, k, c128, P)):.3f}"
                                                                    for P in (48, 96, 120, 160)))
    units2 = sorted({(r["s"], r["t"]) for r in rows})
    rng = np.random.default_rng(1111)
    sims, bs_b = defaultdict(list), []
    for _ in range(400):
        pick = [units2[i] for i in rng.integers(len(units2), size=len(units2))]
        cc = defaultdict(list)
        for u in pick:
            for r in rows:
                if r["ok"] and (r["s"], r["t"]) == u:
                    cc[(r["D"], r["P"])].append(r["acc"])
        qb = fit_f1(cc)[0]
        bs_b.append(qb[1])
        cb = qb[0] + qb[1] * 3.0
        for P in (48, 96, 120, 160):
            mu = float(acc_c(A, k, cb, P))
            sdr = 0.10 if mu < 0.90 else 0.05
            sims[P].append(mu + rng.normal(0, sdr / math.sqrt(6)))
    print("   bootstrap 90% (400 over units, plus the new cell's run sampling, as analysis2.py): " + "; ".join(
        f"P{P} [{np.percentile(v, 5):.3f}, {np.percentile(v, 95):.3f}]" for P, v in sorted(sims.items())))
    print(f"   b 90% [{np.percentile(bs_b, 5):.3f}, {np.percentile(bs_b, 95):.3f}] (law_data_first: fit-only 0.178-0.291)")

    print("\nC. THE BAND MODEL (law_mechanism_first predict128.py: C64d's own shift, A 1, k 3.25 unweighted, then the "
          "x_read ratio 64 -> 128 as a budget factor; reported 0.861 central, 0.814 low, 0.902 high at P120)")
    P3, a3 = np.array([48, 96, 120.0]), np.array([0.466, 0.810, 0.916])
    cd, _ = lsq(lambda c: acc_c(1.0, 3.25, c[0], P3) - a3, [6.0], [2.0], [12.0])
    cd = float(cd[0])
    print(f"   C64d shift (unweighted, A 1, k 3.25): {cd:.3f} (predict128.out: 6.032)")
    for lab, xr in (("central", 0.86 * 1.00), ("low (costly)", 0.808 * 0.95), ("high (cheap)", 0.906 * 1.08)):
        sh = -math.log2(xr)
        c = cd + sh
        print(f"   {lab}: x_read ratio {xr:.3f}, shift +{sh:.3f}: P*(128) "
              f"{2 ** (c - (1 / 3.25) * math.log2(0.2 / 0.55)):.1f}; acc P48 {acc_c(1, 3.25, c, 48):.3f}, "
              f"P96 {acc_c(1, 3.25, c, 96):.3f}, P120 {acc_c(1, 3.25, c, 120):.3f}")

    print("\nD. THE SHIFT STEP 64 -> 128 PREDICTED BY EACH (log2 units of the half-way budget, per doubling)")
    print(f"   old fit: beta {p4[3]:.3f} per doubling; F1: b {q[1]:.3f}; band model: +0.218 central "
          f"[+0.031, +0.382] (predict128.out); F4 saturating +0.085, F0 0 (law_data_first.md:273)")
    print(f"   free shift of C64d (A {A:.4f}, k {k:.4f}, weights n/var floored 0.03^2): ", end="")
    cdc = cells_of(rows, lambda r: r["arm"] == "c64d")
    keys, y, w, D, P = arrays(cdc)
    cs, _ = lsq(lambda c: np.sqrt(w) * (acc_c(A, k, c[0], P) - y), [6.0], [2.0], [12.0])
    print(f"{float(cs[0]):.3f} (law_data_first.md:141: 6.022)")
    json.dump({"old_fit": {"A": A, "k": k, "c": float(p4[2]), "beta": float(p4[3]), "acc_128_120": pc_old},
               "f1": {"c0": float(q[0]), "b": float(q[1])}, "c64d_shift_weighted": float(cs[0])},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "predictions.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

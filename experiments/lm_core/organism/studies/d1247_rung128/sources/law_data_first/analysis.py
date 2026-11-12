"""Worker law_data_first, 2026-11-11 (written 23:04 MST, before this script was first run).
POST HOC on saved numbers only. No organism is run. Reads .law.json checkpoints and the frozen link tables.

FORMS, STATED BEFORE FITTING (the training curve is 11.214's logistic; its shape constants A and k are FIXED at the soft
ladder's judge fit, recomputed below, and are not retuned; each form tunes at most 2 parameters):
  acc(D, P) = 1/4 + (A - 1/4) / (1 + 2^(-k (log2 P - c(D)))),  c(D) = log2 of the half-way training P50(D)
  F0 constant    c(D) = c0                                   (1 parameter: no depth cost)
  F1 power       c(D) = c0 + b log2(D/16)                    (2: 11.214's law, P50 ~ D^b)
  F2 log         c(D) = c0 + log2(1 + b log2(D/16))          (2: the re-read's logarithmic form)
  F3 linear      c(D) = c0 + log2(1 + b (D/16 - 1))          (2: the re-read's linear form)
  F4 saturating  c(D) = c0 + b (1 - 16/D)                    (2: P50 tends to a finite limit; ADDED AFTER I had read
                                                                 that C64d's checkpoint means sit at the 32-back cell's)
  F5 share       c(D) = c0 + log2(s2(16) / s2(D))            (1: P50 ~ 1/s2, s2 the measured reading share; no depth fit)
  F6 read rate   c(D) = c0 + log2(x(16) / x(D))              (1: P50 ~ 1/x_read, the measured LMS rate of the readings)
SURVIVAL RULE (stated before fitting): fitted jointly on the ladder (16, 24, 32 back, seeds 105-106, 6 runs a cell) and
C64d (64 back, same seeds, 6 runs a cell), a form survives if chi2/dof <= 2 AND each of C64d's three cell means lies
within 2 standard errors (sd / sqrt(6)) of the form. Reported beside it: the form fitted on the ladder alone and its
prediction for C64d (the out-of-sample direction), per seed, and against C64f (fresh seeds; seed confounded).
Every number printed here is post hoc: I read the 64-back checkpoint means in DESIGN 11.231 and confirm.txt before
writing this script.
usage: python3 -B analysis.py > analysis.out"""
import glob
import json
import math
import os
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares

R = "/Users/parzival/workspace/foundation-runs"
FLOOR = 0.25
NB = 400
rng = np.random.default_rng(20261111)


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def load():
    rows = []
    specs = [(f"{R}/d1215/runs_ks/L*_*_t*.json.law.json", "ladder"),
             (f"{R}/d1215/runs_ks/HZ32_*_t3.json.law.json", "hz"),
             (f"{R}/d1233/runs/HZ32_*_t4.json.law.json", "hz"),
             (f"{R}/d1215/runs64_ks/C64d_*.json.law.json", "c64d"),
             (f"{R}/d1215/runs64_ks/C64f_*.json.law.json", "c64f")]
    for pat, arm in specs:
        for f in sorted(glob.glob(pat)):
            name = os.path.basename(f).replace(".json.law.json", "")
            p = name.split("_")
            if arm in ("ladder", "hz"):
                D, s, t = int(p[0][1:] if arm == "ladder" else 32), int(p[1]), int(p[2][1:])
            elif arm == "c64d":
                D, s, t = 64, int(p[1]), int(p[2][1:])
            else:
                D, s, t = 64, int(p[1]), 0
            for ck in json.load(open(f))["checkpoints"]:
                rows.append(dict(name=name, arm=arm, D=D, s=s, t=t, P=int(ck["P"]), acc=ck["eval"]["target"],
                                 ok=valid(ck), in_use=ck["in_use"]))
    return rows


def cells_of(rows, keep):
    c = defaultdict(list)
    for r in rows:
        if r["ok"] and keep(r):
            c[(r["D"], r["P"])].append(r["acc"])
    return c


def wls_arrays(cells):
    keys = sorted(k for k, v in cells.items() if len(v) >= 2)
    y = np.array([np.mean(cells[k]) for k in keys])
    w = np.array([len(cells[k]) / max(np.var(cells[k], ddof=1), 0.03 ** 2) for k in keys])
    D = np.array([k[0] for k in keys], float)
    P = np.array([k[1] for k in keys], float)
    return keys, y, w, D, P


def curve4(p, D, P):
    A, k, c, b = p
    return FLOOR + (A - FLOOR) / (1.0 + 2.0 ** (-k * (np.log2(P) - c - b * np.log2(D / 16.0))))


def judge_fit(cells):
    keys, y, w, D, P = wls_arrays(cells)
    res = least_squares(lambda p: np.sqrt(w) * (curve4(p, D, P) - y), [0.9, 2.0, 6.5, 0.5],
                        bounds=([0.30, 0.2, 2.0, -3.0], [1.0, 20.0, 12.0, 4.0]))
    chi2 = float(np.sum(w * (curve4(res.x, D, P) - y) ** 2))
    return res.x, chi2, len(keys) - 4


def acc_c(A, k, c, P):
    return FLOOR + (A - FLOOR) / (1.0 + 2.0 ** (-k * (np.log2(P) - c)))


COV = {}          # measured covariates per depth: s2 and x_read (filled in main)


def cform(form, D, q):
    D = np.asarray(D, float)
    if form == "F0":
        return q[0] + 0 * D
    if form == "F1":
        return q[0] + q[1] * np.log2(D / 16.0)
    if form == "F2":
        return q[0] + np.log2(np.maximum(1e-9, 1.0 + q[1] * np.log2(D / 16.0)))
    if form == "F3":
        return q[0] + np.log2(np.maximum(1e-9, 1.0 + q[1] * (D / 16.0 - 1.0)))
    if form == "F4":
        return q[0] + q[1] * (1.0 - 16.0 / D)
    if form == "F5":
        return q[0] + np.array([math.log2(COV["s2"][16] / COV["s2"][int(d)]) for d in np.atleast_1d(D)])
    if form == "F6":
        return q[0] + np.array([math.log2(COV["x"][16] / COV["x"][int(d)]) for d in np.atleast_1d(D)])
    raise ValueError(form)


NPAR = dict(F0=1, F1=2, F2=2, F3=2, F4=2, F5=1, F6=1)
FORMS = ["F0", "F1", "F2", "F3", "F4", "F5", "F6"]


def fit_form(form, cells, A, k):
    keys, y, w, D, P = wls_arrays(cells)
    n = NPAR[form]
    x0 = [5.6, 0.4][:n]
    lo, hi = [2.0, -3.0][:n], [12.0, 20.0][:n]

    def r(q):
        return np.sqrt(w) * (acc_c(A, k, cform(form, D, q), P) - y)
    res = least_squares(r, x0, bounds=(lo, hi))
    chi2 = float(np.sum(r(res.x) ** 2))
    return res.x, chi2, len(keys) - n


def free_shift(cells, A, k):
    keys, y, w, D, P = wls_arrays(cells)
    res = least_squares(lambda q: np.sqrt(w) * (acc_c(A, k, q[0], P) - y), [6.0], bounds=([2.0], [12.0]))
    return float(res.x[0])


def run_shift(rs, A, k):
    """one run's shift: unweighted least squares on its valid checkpoints with accuracy below 0.97"""
    pts = [(r["P"], r["acc"]) for r in rs if r["ok"] and r["acc"] < 0.97]
    if len(pts) < 1:
        return float("nan")
    P = np.array([p for p, _ in pts], float)
    y = np.array([a for _, a in pts])
    res = least_squares(lambda q: acc_c(A, k, q[0], P) - y, [6.0], bounds=([2.0], [12.0]))
    return float(res.x[0])


def main():
    rows = load()
    out = print
    lad = lambda r: r["arm"] == "ladder"
    out("=== A. THE JUDGE'S FIT REPRODUCED (soft ladder, 18 runs, all valid checkpoints) ===")
    cl = cells_of(rows, lad)
    p4, chi2, dof = judge_fit(cl)
    A, k = float(p4[0]), float(p4[1])
    out(f"A {p4[0]:.3f}  k {p4[1]:.3f}  c {p4[2]:.3f}  beta {p4[3]:.3f}  chi2 {chi2:.2f} on {dof} dof "
        f"(chi2/dof {chi2 / dof:.2f})")
    out(f"acc(64, 48/96/120) = " + " / ".join(f"{float(curve4(p4, 64.0, P)):.3f}" for P in (48, 96, 120)))
    out(f"A and k are FIXED below at A {A:.4f}, k {k:.4f}")

    out("\n=== B. CELL MEANS BY RUNG (mean, sd, n) ===")
    groups = [("ladder D16", lambda r: lad(r) and r["D"] == 16), ("ladder D24", lambda r: lad(r) and r["D"] == 24),
              ("ladder D32", lambda r: lad(r) and r["D"] == 32),
              ("HZ32 t3+t4 (new paths, 32 back)", lambda r: r["arm"] == "hz"),
              ("C64d (64 back, seeds 105-106)", lambda r: r["arm"] == "c64d"),
              ("C64f (64 back, fresh 1301-1308)", lambda r: r["arm"] == "c64f")]
    for g, f in groups:
        c = cells_of(rows, f)
        out(f"{g}: " + "; ".join(f"P{P} {np.mean(v):.3f} sd {np.std(v, ddof=1) if len(v) > 1 else 0:.3f} n{len(v)}"
                                 for (D, P), v in sorted(c.items()) if P <= 256))
        if g.startswith("ladder") or g.startswith("C64d") or g.startswith("HZ"):
            for s in (105, 106):
                cs = cells_of(rows, lambda r, s=s, f=f: f(r) and r["s"] == s)
                out(f"    seed {s}: " + "; ".join(f"P{P} {np.mean(v):.3f}" for (D, P), v in sorted(cs.items())
                                                  if P <= 256))

    out("\n=== C. 32 BACK ON NEW NOISE PATHS (HZ32 t3, t4) AGAINST THE LADDER FIT (no line; t3's first three "
        "checkpoints were read by the 11.215 re-read) ===")
    ch = cells_of(rows, lambda r: r["arm"] == "hz")
    for (D, P), v in sorted(ch.items()):
        if P > 256:
            continue
        pred = float(curve4(p4, 32.0, P))
        se = np.std(v, ddof=1) / math.sqrt(len(v))
        out(f"P{P}: 4 runs mean {np.mean(v):.3f} (se {se:.3f}); fit {pred:.3f}; diff {np.mean(v) - pred:+.3f}")

    # measured covariates per depth (frozen link tables)
    lr = json.load(open(f"{R}/d1215/links/ladder_rev.json")) + json.load(open(f"{R}/d1215/links/c64_rev.json"))
    out("\n=== D. MEASURED COVARIATES BY DEPTH (link tables; mean over runs) ===")
    cov = defaultdict(lambda: defaultdict(list))
    for r in lr:
        if r.get("cell") == "C64f":
            key = "64f"
        elif r["D"] == 64:
            key = "64d"
        else:
            key = str(r["D"])
        for fld in ("s2", "x_read", "ratio", "in_use", "acc"):
            cov[(key, r["P"])][fld].append(r[fld])
    for key in ("16", "24", "32", "64d", "64f"):
        line = []
        for P in (24, 48, 96, 120, 160, 256):
            if (key, P) in cov:
                c = cov[(key, P)]
                line.append(f"P{P}: s2 {np.mean(c['s2']):.4f} x_read {np.mean(c['x_read']):.5f} ratio "
                            f"{np.mean(c['ratio']):.3f} slots {np.mean(c['in_use']):.1f}")
        out(f"D {key}: " + " | ".join(line))
    # covariate per depth used by F5/F6: the mean over P48 and P96 (checkpoints every depth has)
    COV["s2"] = {d: float(np.mean(cov[(str(d) if d != 64 else "64d", 48)]["s2"] + cov[(str(d) if d != 64 else "64d", 96)]["s2"]))
                 for d in (16, 24, 32, 64)}
    COV["x"] = {d: float(np.mean(cov[(str(d) if d != 64 else "64d", 48)]["x_read"] + cov[(str(d) if d != 64 else "64d", 96)]["x_read"]))
                for d in (16, 24, 32, 64)}
    out("F5/F6 covariates (mean of P48 and P96): s2 " + ", ".join(f"D{d} {v:.4f}" for d, v in COV["s2"].items())
        + "; x_read " + ", ".join(f"D{d} {v:.5f}" for d, v in COV["x"].items()))
    out("  implied log2 P50 shift over D16 (F5, from s2): " + ", ".join(
        f"D{d} {math.log2(COV['s2'][16] / v):+.3f}" for d, v in COV["s2"].items()))
    out("  implied log2 P50 shift over D16 (F6, from x_read): " + ", ".join(
        f"D{d} {math.log2(COV['x'][16] / v):+.3f}" for d, v in COV["x"].items()))

    out("\n=== E. FREE SHIFT PER CELL (c = log2 P50 at A, k fixed), with bootstrap se over runs ===")
    def cell_shift(f):
        runs = sorted(set(r["name"] for r in rows if f(r)))
        by = {n: [r for r in rows if r["name"] == n] for n in runs}
        c0 = free_shift(cells_of(rows, f), A, k) if len(runs) >= 2 else run_shift(by[runs[0]], A, k)
        bs = []
        if len(runs) >= 2:
            for _ in range(NB):
                pick = [runs[i] for i in rng.integers(len(runs), size=len(runs))]
                cc = defaultdict(list)
                for n in pick:
                    for r in by[n]:
                        if r["ok"]:
                            cc[(r["D"], r["P"])].append(r["acc"])
                if all(len(set(pick)) >= 2 for _ in [0]):
                    bs.append(free_shift(cc, A, k))
        per_run = [run_shift(by[n], A, k) for n in runs]
        return c0, (float(np.std(bs, ddof=1)) if bs else float("nan")), per_run
    shifts = {}
    def pstar(c):
        return 2.0 ** (c - (1.0 / k) * math.log2((A - 0.80) / (0.80 - FLOOR)))
    for lab, f in [("D16", lambda r: lad(r) and r["D"] == 16), ("D24", lambda r: lad(r) and r["D"] == 24),
                   ("D32", lambda r: lad(r) and r["D"] == 32), ("HZ32", lambda r: r["arm"] == "hz" and r["P"] <= 256),
                   ("C64d", lambda r: r["arm"] == "c64d"), ("C64f", lambda r: r["arm"] == "c64f")]:
        for sl, sf in [("both", lambda r: True), ("105", lambda r: r["s"] == 105), ("106", lambda r: r["s"] == 106)]:
            if lab == "C64f" and sl != "both":
                continue
            g = lambda r, f=f, sf=sf: f(r) and sf(r)
            c0, se, per = cell_shift(g)
            shifts[(lab, sl)] = (c0, se, per)
            out(f"{lab:5s} seeds {sl:4s}: c {c0:.3f} (se {se:.3f}); P50 {2 ** c0:.1f}; P*(0.80) {pstar(c0):.1f}; "
                f"per-run c " + ", ".join(f"{x:.2f}" for x in per))
    # restricted to P48 and P96 only (checkpoints common to every depth)
    out("  restricted to P48 and P96 (like for like):")
    for lab, f in [("D16", lambda r: lad(r) and r["D"] == 16), ("D24", lambda r: lad(r) and r["D"] == 24),
                   ("D32", lambda r: lad(r) and r["D"] == 32), ("HZ32", lambda r: r["arm"] == "hz"),
                   ("C64d", lambda r: r["arm"] == "c64d"), ("C64f", lambda r: r["arm"] == "c64f")]:
        g = lambda r, f=f: f(r) and r["P"] in (48, 96)
        out(f"    {lab}: c {free_shift(cells_of(rows, g), A, k):.3f}" + "".join(
            f"; seed {s} c {free_shift(cells_of(rows, lambda r, s=s, g=g: g(r) and r['s'] == s), A, k):.3f}"
            for s in (105, 106) if lab != "C64f"))
    out("  local exponents (shift per doubling of depth), pooled seeds / seed 105 / seed 106:")
    for a, b, lab in [("D16", "D24", "16->24"), ("D24", "D32", "24->32"), ("D16", "D32", "16->32"),
                      ("D32", "C64d", "32->64")]:
        dd = math.log2({"D16": 16, "D24": 24, "D32": 32, "C64d": 64}[b] / {"D16": 16, "D24": 24, "D32": 32}[a])
        vals = []
        for sl in ("both", "105", "106"):
            ca, sa, _ = shifts[(a, sl)]
            cb, sb, _ = shifts[(b, sl)]
            vals.append(f"{(cb - ca) / dd:+.3f} (se {math.sqrt(sa ** 2 + sb ** 2) / dd:.3f})")
        out(f"    {lab}: " + " / ".join(vals))

    out("\n=== F. THE FORMS ===")
    lad_cells = cells_of(rows, lad)
    d_cells = cells_of(rows, lambda r: r["arm"] == "c64d")
    f_cells = cells_of(rows, lambda r: r["arm"] == "c64f")
    joint = defaultdict(list)
    for kk, v in list(lad_cells.items()) + list(d_cells.items()):
        joint[kk] += v
    res_store = {}
    for form in FORMS:
        q1, ch1, df1 = fit_form(form, lad_cells, A, k)
        c64_1 = float(np.atleast_1d(cform(form, 64.0, q1))[0])
        pr = {P: float(acc_c(A, k, c64_1, P)) for P in (48, 96, 120)}
        zs, chi64 = [], 0.0
        for P in (48, 96, 120):
            v = d_cells[(64, P)]
            se = np.std(v, ddof=1) / math.sqrt(len(v))
            z = (np.mean(v) - pr[P]) / se
            zs.append(z)
            chi64 += (np.mean(v) - pr[P]) ** 2 * len(v) / max(np.var(v, ddof=1), 0.03 ** 2)
        qj, chj, dfj = fit_form(form, joint, A, k)
        cj64 = float(np.atleast_1d(cform(form, 64.0, qj))[0])
        zj = []
        for P in (48, 96, 120):
            v = d_cells[(64, P)]
            se = np.std(v, ddof=1) / math.sqrt(len(v))
            zj.append((np.mean(v) - float(acc_c(A, k, cj64, P))) / se)
        # ladder residuals in the joint fit
        keys, y, w, Dd, Pp = wls_arrays(lad_cells)
        cl_ = np.array([float(np.atleast_1d(cform(form, d, qj))[0]) for d in Dd])
        lres = y - acc_c(A, k, cl_, Pp)
        lz = lres * np.sqrt(w)
        survive = (chj / dfj <= 2.0) and all(abs(z) <= 2.0 for z in zj)
        res_store[form] = (qj, chj, dfj, survive)
        out(f"{form}: LADDER ONLY q {np.round(q1, 3).tolist()} chi2 {ch1:.2f}/{df1} = {ch1 / df1:.2f}; "
            f"predicts C64d P48/96/120 " + "/".join(f"{pr[P]:.3f}" for P in (48, 96, 120))
            + " against " + "/".join(f"{np.mean(d_cells[(64, P)]):.3f}" for P in (48, 96, 120))
            + f" (z " + ", ".join(f"{z:+.1f}" for z in zs) + f"; chi2 of the 3 cells {chi64:.1f})")
        out(f"    JOINT (ladder + C64d) q {np.round(qj, 3).tolist()} chi2 {chj:.2f}/{dfj} = {chj / dfj:.2f}; "
            f"c(64) {cj64:.3f}; C64d z " + ", ".join(f"{z:+.1f}" for z in zj)
            + f"; largest ladder |z| {np.max(np.abs(lz)):.1f}; SURVIVES {survive}")
        # C64f against the joint form at 64 (fresh seeds; seed-confounded)
        out(f"    C64f (fresh) at P48/96/120: " + "/".join(f"{np.mean(f_cells[(64, P)]):.3f}" for P in (48, 96, 120))
            + " against the joint form's " + "/".join(f"{float(acc_c(A, k, cj64, P)):.3f}" for P in (48, 96, 120)))
    out("\n  per seed (3 runs a cell; the joint fit on that seed's ladder + its C64d cells):")
    for s in (105, 106):
        ls = cells_of(rows, lambda r, s=s: lad(r) and r["s"] == s)
        ds = cells_of(rows, lambda r, s=s: r["arm"] == "c64d" and r["s"] == s)
        js = defaultdict(list)
        for kk, v in list(ls.items()) + list(ds.items()):
            js[kk] += v
        for form in FORMS:
            q1, ch1, df1 = fit_form(form, ls, A, k)
            c64 = float(np.atleast_1d(cform(form, 64.0, q1))[0])
            qj, chj, dfj = fit_form(form, js, A, k)
            cj = float(np.atleast_1d(cform(form, 64.0, qj))[0])
            zj = [(np.mean(ds[(64, P)]) - float(acc_c(A, k, cj, P))) / (np.std(ds[(64, P)], ddof=1) / math.sqrt(3))
                  for P in (48, 96, 120)]
            out(f"  seed {s} {form}: ladder-only chi2/dof {ch1 / df1:.2f}, predicts C64d "
                + "/".join(f"{float(acc_c(A, k, c64, P)):.3f}" for P in (48, 96, 120)) + " against "
                + "/".join(f"{np.mean(ds[(64, P)]):.3f}" for P in (48, 96, 120))
                + f"; joint chi2/dof {chj / dfj:.2f}, C64d z " + ", ".join(f"{z:+.1f}" for z in zj))

    out("\n=== G. WHAT A NEXT RUNG WOULD READ (surviving forms, joint fit; dev-seed level) ===")
    for form in FORMS:
        qj, chj, dfj, sv = res_store[form]
        line = []
        for D in (48, 96, 128, 256):
            cD = float(np.atleast_1d(cform(form, float(D), qj))[0]) if form not in ("F5", "F6") else float("nan")
            if math.isnan(cD):
                continue
            line.append(f"D{D}: P50 {2 ** cD:.0f}, P*(0.80) {pstar(cD):.0f}, acc@96 {float(acc_c(A, k, cD, 96)):.3f}, "
                        f"@120 {float(acc_c(A, k, cD, 120)):.3f}, @160 {float(acc_c(A, k, cD, 160)):.3f}")
        out(f"{form} (survives {sv}): " + " | ".join(line))

    # the fresh-seed anchor: C64f's shift and a paired-difference prediction for 128 back
    out("\n=== H. FRESH-SEED ANCHOR FOR A 128-BACK RUNG (bootstrap over C64f runs and over the joint fit's units) ===")
    cf = shifts[("C64f", "both")][0]
    f_runs = sorted(set(r["name"] for r in rows if r["arm"] == "c64f"))
    units = sorted(set((r["s"], r["t"]) for r in rows if r["arm"] in ("ladder", "c64d")))
    for form in ("F1", "F2", "F4", "F0"):
        qj = res_store[form][0]
        d128 = float(np.atleast_1d(cform(form, 128.0, qj))[0]) - float(np.atleast_1d(cform(form, 64.0, qj))[0])
        sims = {120: [], 160: [], 96: []}
        for _ in range(NB):
            pick = [units[i] for i in rng.integers(len(units), size=len(units))]
            cc = defaultdict(list)
            for u in pick:
                for r in rows:
                    if r["ok"] and r["arm"] in ("ladder", "c64d") and (r["s"], r["t"]) == u:
                        cc[(r["D"], r["P"])].append(r["acc"])
            try:
                qb = fit_form(form, cc, A, k)[0]
            except Exception:
                continue
            db = float(np.atleast_1d(cform(form, 128.0, qb))[0]) - float(np.atleast_1d(cform(form, 64.0, qb))[0])
            fp = [f_runs[i] for i in rng.integers(len(f_runs), size=len(f_runs))]
            fc = defaultdict(list)
            for n in fp:
                for r in rows:
                    if r["name"] == n and r["ok"]:
                        fc[(r["D"], r["P"])].append(r["acc"])
            if len(set(fp)) < 2:
                continue
            cfb = free_shift(fc, A, k)
            # the new cell's own sampling: 8 fresh seeds, run sd taken from C64f at that P
            for P in sims:
                mu = float(acc_c(A, k, cfb + db, P))
                sdr = float(np.std(f_cells[(64, P if P in (48, 96, 120) else 120)], ddof=1))
                sims[P].append(mu + rng.normal(0, sdr / math.sqrt(8)))
        out(f"{form}: c(128) - c(64) = {d128:+.3f}; C128f mean of 8 fresh seeds: " + "; ".join(
            f"P{P} {float(acc_c(A, k, cf + d128, P)):.3f} [{np.percentile(v, 5):.3f}, {np.percentile(v, 95):.3f}]"
            for P, v in sorted(sims.items())))
    out("\n(paired design) the same forms as a per-seed difference c(128) - c(64), and the accuracy gap at P96 / P120 "
        "for a seed at C64f's mean shift:")
    for form in ("F0", "F1", "F2", "F3", "F4"):
        qj = res_store[form][0]
        d128 = float(np.atleast_1d(cform(form, 128.0, qj))[0]) - float(np.atleast_1d(cform(form, 64.0, qj))[0])
        out(f"  {form}: delta c {d128:+.3f}; acc(64) - acc(128) at P96 "
            f"{float(acc_c(A, k, cf, 96) - acc_c(A, k, cf + d128, 96)):+.3f}, at P120 "
            f"{float(acc_c(A, k, cf, 120) - acc_c(A, k, cf + d128, 120)):+.3f}")


if __name__ == "__main__":
    main()

"""judge_step.py: the fresh-seed depth step (32 back to 64 back) of DESIGN 11.249, fixed before any run of 11.244.

  python3 -B judge_step.py lines D1244 [C64DIR]     # only after D1244/run_1244.log ends with "11.244 done"

Statistic. For each seed s in 1301-1308, as built, noise path 0: c_s(D) is the shift of the shared curve
(A 1.000, k 3.252; acc = 0.25 + 0.75 / (1 + 2^(-k (log2 P - c)))) fitted by unweighted least squares to that run's
accuracy at 48 and 96 per combination. d_s = c_s(64) - c_s(32); c_s(64) from C64f (judged in 11.231), c_s(32) from
A32b_s. Delta = mean d_s, se = sd(d_s) / sqrt(n), L and U = Delta -/+ t se (t: Student, n - 1 dof, 95% one-sided).
Lines: S-VALID, S-SHAPE, S-F1, S-BOUND, S-COST (the docstring of lines()). Passive: it reads law files only.
Exit codes: 0 judged, 1 not complete, 2 malformed.
"""
import json
import math
import os
import sys
import numpy as np

A_FIT, K_FIT = 1.000, 3.252
GRID = np.arange(3.0, 10.0, 0.0005)
SEEDS = list(range(1301, 1309))
C64DIR = "/Users/parzival/workspace/foundation-runs/d1215/runs64_ks"
T95 = {6: 1.943, 7: 1.895}                    # Student t, 95% one-sided, by degrees of freedom
CHI95 = {1: 3.84, 2: 5.99, 3: 7.81}
F1_STEP, F1_SE, OLD_STEP = 0.236, 0.034, 0.439
FORMS = {"OLD": 0.439, "F3 linear": 0.272, "F1 power": 0.236, "F2 log": 0.227, "F4 saturating": 0.170, "F0 no cost": 0.0}
C64F = {1301: 6.031, 1302: 6.354, 1303: 6.418, 1304: 6.404, 1305: 6.146, 1306: 6.688, 1307: 5.933, 1308: 6.699}
ADDED = {1301: 5, 1302: 0, 1303: 2, 1304: 3, 1305: 3, 1306: 1, 1307: 0, 1308: 2}   # filler items added, 32 -> 64 back
PRED = {"OLD": (0.508, 0.857), "F1 power": (0.441, 0.801), "F0 no cost": (0.379, 0.721)}   # 32 back at 48, 96


def acc_c(c, P):
    return 0.25 + (A_FIT - 0.25) / (1.0 + 2.0 ** (-K_FIT * (np.log2(P) - c)))


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def acc(ck):
    return float(ck["eval"]["target"])


def load(folder, name):
    d = json.load(open(os.path.join(folder, name + ".json.law.json")))
    return {int(c["P"]): c for c in d["checkpoints"]}


def shift(law, marks, below=None):
    pts = [(P, acc(law[P])) for P in marks if P in law and valid(law[P]) and (below is None or acc(law[P]) < below)]
    if not pts:
        return float("nan"), 0
    P, y = np.array([p for p, _ in pts], float), np.array([a for _, a in pts])
    chi = ((acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    return float(GRID[int(np.argmin(chi))]), len(pts)


def cell_shape(runs, marks):
    """judge_1214's cell fit with one free shift: weights n / variance (floored at 0.03^2) on the cell means."""
    keys, y, w = [], [], []
    for P in marks:
        v = [acc(r[P]) for r in runs if P in r and valid(r[P])]
        if len(v) >= 2:
            keys.append(P); y.append(np.mean(v)); w.append(len(v) / max(np.var(v, ddof=1), 0.03 ** 2))
    P, y, w = np.array(keys, float), np.array(y), np.array(w)
    chi = (w[None, :] * (acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    i = int(np.argmin(chi))
    return float(GRID[i]), float(chi[i]), len(keys) - 1


def stats(d):
    n = len(d)
    m, se = float(np.mean(d)), float(np.std(d, ddof=1) / math.sqrt(n))
    t = T95[n - 1]
    return m, se, m - t * se, m + t * se, t


def lines(d1244, c64dir):
    """S-VALID  at least 7 of the 8 seeds have both checkpoints (48, 96) valid on A32b_s and on C64f_s.
    S-SHAPE  the as-built 32-back cell (24, 48, 96, 160) fits the shared shape: chi^2 at most the 95% point.
    S-F1     |Delta - 0.236| <= t sqrt(se^2 + 0.034^2).
    S-BOUND  U <= 0.439.     S-COST  L > 0.     The three step lines are read only if S-VALID and S-SHAPE hold."""
    log = os.path.join(d1244, "run_1244.log")
    last = [x for x in open(log).read().splitlines() if x.strip()][-1] if os.path.exists(log) else ""
    if "11.244 done" not in last:
        print("11.244 is not done: nothing is judged on a part"); return 1
    out = []
    try:
        a32 = {s: load(os.path.join(d1244, "runs32"), f"A32b_{s}") for s in SEEDS}
        l32 = {s: load(os.path.join(d1244, "runs32"), f"A32l_{s}") for s in SEEDS}
        l64 = {s: load(os.path.join(d1244, "runs64"), f"B64l_{s}") for s in SEEDS}
        b64 = {s: load(c64dir, f"C64f_{s}") for s in SEEDS}
    except (OSError, KeyError, ValueError) as e:
        print(f"malformed or missing: {e!r}"); return 2
    M = (48, 96)
    c64 = {s: shift(b64[s], M) for s in SEEDS}
    drift = [s for s in SEEDS if abs(c64[s][0] - C64F[s]) > 0.0006]
    out.append("C64f's shifts equal the preregistered table: " + ("yes" if not drift else f"NO, on {drift}"))
    c32 = {s: shift(a32[s], M) for s in SEEDS}
    ok = [s for s in SEEDS if c32[s][1] == 2 and c64[s][1] == 2]
    out.append("per seed (as built): " + ", ".join(f"{s}: c32 {c32[s][0]:.3f} c64 {c64[s][0]:.3f} step {c64[s][0] - c32[s][0]:+.3f}"
                                                   + ("" if s in ok else " (DROPPED: a checkpoint is not valid)") for s in SEEDS))
    v = len(ok) >= 7 and not drift
    out.append(f"S-VALID ({len(ok)} of 8 seeds usable): {'HOLDS' if v else 'FAILS'}")
    c, chi, dof = cell_shape([a32[s] for s in SEEDS], (24, 48, 96, 160))
    sh = dof >= 1 and chi <= CHI95[dof]
    out.append(f"S-SHAPE (cell shift {c:.3f}, chi^2 {chi:.2f} on {dof} dof, asked at most {CHI95.get(dof, float('nan'))}): {'HOLDS' if sh else 'FAILS'}")
    if v:
        d = [c64[s][0] - c32[s][0] for s in ok]
        m, se, lo, up, t = stats(d)
        out.append(f"Delta {m:+.3f}, se {se:.3f} (sd of the steps {se * math.sqrt(len(d)):.3f}, n {len(d)}), 90% interval [{lo:+.3f}, {up:+.3f}]")
        out.append(f"the octave's budget factor 2^Delta: {2 ** m:.3f}, 90% interval [{2 ** lo:.3f}, {2 ** up:.3f}]"
                   + ("" if sh else " (S-SHAPE fails: the shift is not a fair summary)"))
        if sh:
            tol = t * math.sqrt(se ** 2 + F1_SE ** 2)
            f1 = abs(m - F1_STEP) <= tol
            side = "" if f1 else (" (the step is smaller than F1 says)" if m < F1_STEP else " (the step is larger than F1 says)")
            out.append(f"S-F1 (|Delta - 0.236| = {abs(m - F1_STEP):.3f}, asked at most {tol:.3f}): {'HOLDS' if f1 else 'FAILS' + side}")
            out.append(f"S-BOUND (U {up:+.3f}, asked at most 0.439): {'HOLDS' if up <= OLD_STEP else 'FAILS'}")
            out.append(f"S-COST (L {lo:+.3f}, asked above 0): {'HOLDS' if lo > 0 else 'FAILS'}")
        else:
            out.append("S-F1, S-BOUND, S-COST: not read (S-SHAPE fails)")
        out.append("Described, no line")
        out.append("   forms inside the 90% interval: " + ", ".join(f"{k} ({st:+.3f}) {'in' if lo <= st <= up else 'OUT'}" for k, st in FORMS.items()))
        full = [shift(b64[s], (48, 96, 120), 0.97)[0] - shift(a32[s], (24, 48, 96, 160), 0.97)[0] for s in ok]
        fm, fse, flo, fup, _ = stats(full)
        out.append(f"   all checkpoints below 0.97: Delta {fm:+.3f}, se {fse:.3f}, [{flo:+.3f}, {fup:+.3f}]")
        for i, P in enumerate(M):
            a = [acc(a32[s][P]) for s in ok]
            dd = [acc(b64[s][P]) - acc(a32[s][P]) for s in ok]
            out.append(f"   accuracy at {P}: 32 back {np.mean(a):.3f} (predicted " + ", ".join(f"{k} {p[i]:.3f}" for k, p in PRED.items())
                       + f"); 64 back less 32 back {np.mean(dd):+.3f} (se {np.std(dd, ddof=1) / math.sqrt(len(dd)):.3f})")
        x = np.array([ADDED[s] for s in ok], float)
        slope = float(np.polyfit(x, np.array(d), 1)[0])
        out.append(f"   step against filler items added (0 to 5): slope {slope:+.3f} per item, r {float(np.corrcoef(x, d)[0, 1]):+.2f}")
        cl32, cl64 = {s: shift(l32[s], M) for s in SEEDS}, {s: shift(l64[s], M) for s in SEEDS}
        okl = [s for s in SEEDS if cl32[s][1] == 2 and cl64[s][1] == 2]
        if len(okl) >= 7:
            dl = [cl64[s][0] - cl32[s][0] for s in okl]
            lm, lse, llo, lup, _ = stats(dl)
            out.append(f"   the lever arm (A32l, B64l; {len(okl)} seeds): Delta {lm:+.3f}, se {lse:.3f}, [{llo:+.3f}, {lup:+.3f}]")
            both = [s for s in ok if s in okl]
            df = [(cl64[s][0] - cl32[s][0]) - (c64[s][0] - c32[s][0]) for s in both]
            out.append(f"   lever step less as-built step, by seed: mean {np.mean(df):+.3f} (se {np.std(df, ddof=1) / math.sqrt(len(df)):.3f})")
        else:
            out.append(f"   the lever arm: only {len(okl)} seeds usable, not computed")
    else:
        out.append("no step line is read (S-VALID fails)")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "lines":
        print(__doc__); sys.exit(2)
    sys.exit(lines(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else C64DIR))

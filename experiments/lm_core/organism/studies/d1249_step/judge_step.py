"""judge_step.py: the fresh-seed depth step (32 back to 64 back) of DESIGN 11.249, fixed before any run of 11.244.

  python3 -B judge_step.py lines D1244 [C64DIR]     # only after D1244/run_1244.log ends with "11.244 done"

Statistic. For each seed s in 1301-1308, as built, noise path 0: c_s(D) is the shift of the shared curve
(A 1.000, k 3.252; acc = 0.25 + 0.75 / (1 + 2^(-k (log2 P - c)))) fitted by unweighted least squares to that run's
accuracy at 48 and 96 per combination. d_s = c_s(64) - c_s(32); c_s(64) from C64f (judged in 11.231), c_s(32) from
A32b_s. Delta = mean d_s, se = sd(d_s) / sqrt(n), L and U = Delta -/+ t se (t: Student, n - 1 dof, 95% one-sided).
Lines: S-VALID, S-SHAPE, S-F1, S-BOUND, S-COST (the docstring of lines()). Passive: it reads law files only.
Exit codes: 0 judged, 1 not complete (no "11.244 done"), 2 missing, malformed or not what a file's name says.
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
ITEMS32 = {1301: 11, 1302: 15, 1303: 14, 1304: 13, 1305: 13, 1306: 15, 1307: 15, 1308: 14}   # distinct fillers, 32 back
PRED = ("OLD", "F1 power", "F0 no cost")   # forms whose predicted 32-back accuracy at 48 and 96 is described


def acc_c(c, P):
    return 0.25 + (A_FIT - 0.25) / (1.0 + 2.0 ** (-K_FIT * (np.log2(P) - c)))


def valid(ck):
    nl = max(ck["shuffled"]["target"], ck["frozen"]["target"])
    return (ck["in_use"] <= 120 and nl <= 0.35 and ck["eval"]["context"] >= 0.95
            and ck["eval"].get("filler", 1.0) >= 0.95)


def acc(ck):
    return float(ck["eval"]["target"])


def load(folder, name, seed, depth, per_combo, need, lever):
    """One run's law file, checked against what its name says: seed, depth, budget, noise path 0, K 8, T 2, every
    needed checkpoint present with finite values; and the run's JSON records the arm (as built: no write_keys and no
    cycle; lever: write_keys "none"). Anything else raises (the judge then reports malformed, exit 2)."""
    d = json.load(open(os.path.join(folder, name + ".json.law.json")))
    got = (d.get("seed"), d.get("depth"), d.get("per_combo"), d.get("noise_tag", 0), d.get("K"), d.get("T"))
    if got != (seed, depth, per_combo, 0, 8, 2):
        raise ValueError(f"{name} records (seed, depth, per combination, noise tag, K, T) = {got}")
    law = {int(c["P"]): c for c in d["checkpoints"]}
    for P in need:
        c = law[P]
        xs = (c["eval"]["target"], c["eval"]["context"], c["shuffled"]["target"], c["frozen"]["target"], c["in_use"])
        if not all(math.isfinite(float(x)) for x in xs):
            raise ValueError(f"{name}: a value at checkpoint {P} is not finite")
    extra = json.load(open(os.path.join(folder, name + ".json"))).get("extra") or {}
    if extra.get("write_keys", "all") != ("none" if lever else "all") or "cycle" in extra or "pacemaker" in extra:
        raise ValueError(f"{name}: not the arm its name says (write_keys {extra.get('write_keys')!r}, cycle {extra.get('cycle')!r})")
    return law


def shift(law, marks, below=None):
    pts = [(P, acc(law[P])) for P in marks if P in law and valid(law[P]) and (below is None or acc(law[P]) < below)]
    if not pts:
        return float("nan"), 0
    P, y = np.array([p for p, _ in pts], float), np.array([a for _, a in pts])
    chi = ((acc_c(GRID[:, None], P[None, :]) - y[None, :]) ** 2).sum(axis=1)
    i = int(np.argmin(chi))
    if i in (0, len(GRID) - 1):
        raise ValueError("a shift lies at the edge of the grid")
    return float(GRID[i]), len(pts)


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


def signflip(d, m0, upper):
    """Exact sign-flip test over the n steps: the share of the 2^n sign patterns of (d - m0) whose mean is at least
    (upper) or at most (not upper) the observed mean of (d - m0)."""
    x = np.asarray(d, float) - m0
    n = len(x)
    signs = np.array([[1.0 if (k >> j) & 1 else -1.0 for j in range(n)] for k in range(2 ** n)])
    means = (signs * x[None, :]).mean(axis=1)
    return float(np.mean(means >= x.mean() - 1e-12) if upper else np.mean(means <= x.mean() + 1e-12))


def judge(d1244, c64dir):
    out = []
    r32, r64 = os.path.join(d1244, "runs32"), os.path.join(d1244, "runs64")
    a32 = {s: load(r32, f"A32b_{s}", s, 32, 256, (24, 48, 96, 160), False) for s in SEEDS}
    l32 = {s: load(r32, f"A32l_{s}", s, 32, 256, (24, 48, 96, 160), True) for s in SEEDS}
    l64 = {s: load(r64, f"B64l_{s}", s, 64, 120, (48, 96, 120), True) for s in SEEDS}
    b64 = {s: load(c64dir, f"C64f_{s}", s, 64, 120, (48, 96, 120), False) for s in SEEDS}
    M = (48, 96)
    c64 = {s: shift(b64[s], M) for s in SEEDS}
    drift = [s for s in SEEDS if not (c64[s][1] == 2 and abs(c64[s][0] - C64F[s]) <= 0.0006)]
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
    if not v:
        out.append("no step line is read (S-VALID fails)")
        return out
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
    out.append("   forms inside [L, U] (no fit error; S-F1 adds 0.034): "
               + ", ".join(f"{k} ({st:+.3f}) {'in' if lo <= st <= up else 'OUT'}" for k, st in FORMS.items()))
    out.append(f"   exact sign-flip tests over the {len(d)} steps: mean step <= 0, p {signflip(d, 0.0, True):.3f}; "
               f"mean step >= 0.439, p {signflip(d, OLD_STEP, False):.3f}")
    pairs = [(s, shift(b64[s], (48, 96, 120), 0.97)[0], shift(a32[s], (24, 48, 96, 160), 0.97)[0]) for s in SEEDS]
    full = [b - a for _, b, a in pairs if math.isfinite(a) and math.isfinite(b)]
    if len(full) >= 7:
        fm, fse, flo, fup, _ = stats(full)
        out.append(f"   every valid checkpoint below 0.97, all seeds with one ({len(full)}): Delta {fm:+.3f}, se {fse:.3f}, [{flo:+.3f}, {fup:+.3f}]")
    for P in M:
        a = [acc(a32[s][P]) for s in ok]
        dd = [acc(b64[s][P]) - acc(a32[s][P]) for s in ok]
        pred = ", ".join(f"{k} {np.mean([acc_c(C64F[s] - FORMS[k], float(P)) for s in ok]):.3f}" for k in PRED)
        out.append(f"   accuracy at {P}: 32 back {np.mean(a):.3f} (predicted on these seeds: {pred}); 64 back less 32 back "
                   f"{np.mean(dd):+.3f} (se {np.std(dd, ddof=1) / math.sqrt(len(dd)):.3f})")
    x = np.array([ADDED[s] for s in ok], float)
    out.append(f"   step against filler items gained (0 to 5): slope {float(np.polyfit(x, np.array(d), 1)[0]):+.3f} per item, "
               f"r {float(np.corrcoef(x, d)[0, 1]):+.2f}")
    x32, y32 = np.array([ITEMS32[s] for s in ok], float), np.array([c32[s][0] for s in ok])
    out.append(f"   c(32) against distinct fillers at 32 back (11 to 15): slope {float(np.polyfit(x32, y32, 1)[0]):+.3f} per item, "
               f"r {float(np.corrcoef(x32, y32)[0, 1]):+.2f}")
    cl32, cl64 = {s: shift(l32[s], M) for s in SEEDS}, {s: shift(l64[s], M) for s in SEEDS}
    okl = [s for s in SEEDS if cl32[s][1] == 2 and cl64[s][1] == 2]
    if len(okl) >= 7:
        dl = [cl64[s][0] - cl32[s][0] for s in okl]
        lm, lse, llo, lup, _ = stats(dl)
        out.append(f"   the lever arm (A32l, B64l; {len(okl)} seeds; both depths in one batch): Delta {lm:+.3f}, se {lse:.3f}, [{llo:+.3f}, {lup:+.3f}]")
        both = [s for s in ok if s in okl]
        df = [(cl64[s][0] - cl32[s][0]) - (c64[s][0] - c32[s][0]) for s in both]
        out.append(f"   lever step less as-built step, by seed (the as-built step crosses two batches): mean {np.mean(df):+.3f} "
                   f"(se {np.std(df, ddof=1) / math.sqrt(len(df)):.3f})")
    else:
        out.append(f"   the lever arm: only {len(okl)} seeds usable, not computed")
    return out


def lines(d1244, c64dir):
    """S-VALID  at least 7 of the 8 seeds have both checkpoints (48, 96) valid on A32b_s and on C64f_s, and C64f's
             shifts are the preregistered ones.
    S-SHAPE  the as-built 32-back cell (24, 48, 96, 160) fits the shared shape: chi^2 at most the 95% point for
             (usable marks - 1) degrees of freedom; it fails if fewer than two marks are usable.
    S-F1     |Delta - 0.236| <= t sqrt(se^2 + 0.034^2).
    S-BOUND  U <= 0.439.     S-COST  L > 0.     The three step lines are read only if S-VALID and S-SHAPE hold.
    Nothing is printed unless everything could be computed: a file that is missing, malformed or not what its name
    says gives exit 2 and no verdict."""
    log = os.path.join(d1244, "run_1244.log")
    last = [x for x in open(log).read().splitlines() if x.strip()][-1] if os.path.exists(log) else ""
    if "11.244 done" not in last:
        print("11.244 is not done: nothing is judged on a part")
        return 1
    try:
        out = judge(d1244, c64dir)
    except Exception as e:  # noqa: BLE001
        print(f"malformed or missing: {e!r}")
        return 2
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "lines":
        print(__doc__)
        sys.exit(2)
    sys.exit(lines(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else C64DIR))

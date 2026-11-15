"""share.py (DESIGN 11.270): THE SHARE READER. Passive: it reads finished runs' trace files and does arithmetic. No
organism code is imported, no dynamics is run, nothing is written.

For a run and a checkpoint P (arrays ck{P}_reading and ck{P}_rows of RUN.json.trace.npz; column 0 of the rows is the
evaluation trial's context) it gives, band by band (a band is 128 consecutive columns of the reading; the number of
bands is the reading's width / 128):
  power    the band's share of the reading's power (mean squared norm of the band's columns / that of the whole reading);
  between  the band's between-context share: per coordinate sum_c p_c (mean_c - mean)^2, summed over the band's columns,
           over the reading's mean squared norm;
  weight   w_b = (between / power) / (7/8);
  wsum     the sum of the weights;   s2  the sum of the between shares.
The arithmetic is handoff_look.py's (studies/d1266_handoff), line for line: split() and the loop that builds pw_all and
sb_all. Rows with a missing reading (NaN) are left out and counted (handoff_look has none; with none the result is the same).

usage
  share.py RUN.json [RUN.json ...] P [P ...]    one line per run and checkpoint (every .json names a run, every integer a P)
  share.py --check [RUNS_ROOT [HANDOFF_LOOK_OUT]]
        SH-C1: recomputes the cells C64f (96), C128d (96 and 120) from the stored runs as handoff_look.py selects them
        and compares s2 and the six mean weights with the numbers printed in handoff_look.out (tolerance 5e-4 on the
        printed 3 or 4 decimals). The last line is "SH-C1 HOLDS" or "SH-C1 FAILS".
"""
import glob
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REG = 128                     # registers a band (handoff_look.REG)
TOL = 5e-4
RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"
# the cells handoff_look.py prints, as it selects them (CELLS there): label, glob under RUNS_ROOT, P
CHECK_CELLS = (("C64f", "d1215/runs64_ks/C64f_13??.json", 96), ("C128d", "d1247/runs/C128d_*_t?.json", 96),
               ("C128d", "d1247/runs/C128d_*_t?.json", 120))


def split(X, ctx):
    """handoff_look.split, verbatim (NaN rows already removed by the caller)."""
    mu = X.mean(axis=0)
    tot = float(np.mean(np.sum(X ** 2, axis=1)))
    btw = np.zeros(X.shape[1])
    for c in np.unique(ctx):
        btw += np.mean(ctx == c) * (X[ctx == c].mean(axis=0) - mu) ** 2
    return btw, tot


def measure(run_json, P):
    """One run at checkpoint P. Returns a dict: nb (bands), power, between, weight (arrays of nb), wsum, s2, rows, gaps."""
    z = np.load(run_json + ".trace.npz", allow_pickle=True)
    for k in (f"ck{P}_reading", f"ck{P}_rows"):
        if k not in z.files:
            raise ValueError(f"{os.path.basename(run_json)}: no {k} in the trace")
    X = z[f"ck{P}_reading"].astype(float)
    ctx = np.asarray(z[f"ck{P}_rows"])[:, 0]
    if X.ndim != 2 or X.shape[1] % REG or X.shape[0] != len(ctx):
        raise ValueError(f"{os.path.basename(run_json)}: reading {X.shape} with {len(ctx)} rows is not bands of {REG}")
    ok = ~np.isnan(X).any(axis=1)
    gaps = int((~ok).sum())
    X, ctx = X[ok], ctx[ok]
    nb = X.shape[1] // REG
    btw, tot = split(X, ctx)
    power = np.array([np.mean(np.sum(X[:, b * REG:(b + 1) * REG] ** 2, axis=1)) / tot for b in range(nb)])
    between = np.array([btw[b * REG:(b + 1) * REG].sum() / tot for b in range(nb)])
    weight = between / power / (7.0 / 8.0)
    return {"nb": nb, "power": power, "between": between, "weight": weight, "wsum": float(weight.sum()),
            "s2": float(between.sum()), "rows": int(len(ctx)), "gaps": gaps}


def fmt(m):
    return (f"{m['nb']} bands | power " + " ".join(f"{x:.3f}" for x in m["power"]) + " | between "
            + " ".join(f"{x:.4f}" for x in m["between"]) + " | weight " + " ".join(f"{x:.3f}" for x in m["weight"])
            + f" | sum of w {m['wsum']:.3f} | s2 {m['s2']:.4f}")


def cell_means(root, pat, P):
    """handoff_look's cell: mean over the cell's runs (those with a trace and the checkpoint) of the weights, of s2;
    and the number of runs. Run files are the .json files without .cert.json and .law.json."""
    files = sorted(f for f in glob.glob(os.path.join(root, pat)) if not f.endswith(".cert.json") and not f.endswith(".law.json"))
    ms = []
    for f in files:
        if not os.path.exists(f + ".trace.npz"):
            continue
        z = np.load(f + ".trace.npz", allow_pickle=True)
        if f"ck{P}_reading" not in z.files:
            continue
        ms.append(measure(f, P))
    if not ms:
        return None
    return {"runs": len(ms), "w": np.mean([m["weight"] for m in ms], axis=0), "s2": float(np.mean([m["s2"] for m in ms]))}


def printed(path):
    """handoff_look.out's rows for CHECK_CELLS: {(label, P): (runs, six weights, s2)}. A cell's first line is
    'LABEL P D RUNS | z...' and the third column group of the next line holds the weights, the last the s2."""
    lines = open(path).read().splitlines()
    out = {}
    for i, ln in enumerate(lines):
        m = re.match(r"^(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\|", ln)
        if not m or i + 1 >= len(lines) or "|" not in lines[i + 1]:
            continue
        parts = [p.strip() for p in lines[i + 1].split("|")]
        if len(parts) < 7:
            continue
        w = [float(x) for x in parts[3].split()]
        s2 = float(parts[6])
        if len(w) == 6:
            out[(m.group(1), int(m.group(2)))] = (int(m.group(4)), w, s2)
    return out


def check(root, out_file):
    pr = printed(out_file)
    ok = True
    for label, pat, P in CHECK_CELLS:
        mine = cell_means(root, pat, P)
        want = pr.get((label, P))
        if mine is None or want is None:
            print(f"{label} P{P}: " + ("no stored runs" if mine is None else "not in the printed output"))
            ok = False
            continue
        runs_ok = mine["runs"] == want[0]
        dw = np.abs(mine["w"] - np.array(want[1]))
        ds = abs(mine["s2"] - want[2])
        good = runs_ok and bool(np.all(dw <= TOL + 1e-9)) and ds <= TOL + 1e-9
        ok &= good
        print(f"{label} P{P}: {mine['runs']} runs (printed {want[0]}); weights " + " ".join(f"{x:.4f}" for x in mine["w"])
              + " | printed " + " ".join(f"{x:.3f}" for x in want[1]) + f" | s2 {mine['s2']:.5f} (printed {want[2]:.4f}); "
              f"largest difference {max(float(dw.max()), ds):.5f} (asked at most {TOL}): {'ok' if good else 'DIFFERS'}")
    print("SH-C1 HOLDS" if ok else "SH-C1 FAILS")
    return 0 if ok else 1


def main(argv):
    if argv and argv[0] == "--check":
        root = argv[1] if len(argv) > 1 else RUNS_ROOT
        out_file = argv[2] if len(argv) > 2 else os.path.join(os.path.dirname(HERE), "d1266_handoff", "handoff_look.out")
        try:
            return check(root, out_file)
        except Exception as e:  # noqa: BLE001
            print(f"unreadable: {e!r}")
            print("SH-C1 FAILS")
            return 1
    runs = [a for a in argv if a.endswith(".json")]
    ps = [int(a) for a in argv if a.lstrip("-").isdigit()]
    if not runs or not ps:
        print(__doc__)
        return 2
    for r in runs:
        for P in ps:
            print(f"{os.path.basename(r)} P{P}: " + fmt(measure(r, P)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

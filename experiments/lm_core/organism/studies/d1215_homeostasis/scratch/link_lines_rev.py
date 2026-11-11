"""Revised link lines (Michael's ruling of 2026-11-10, proposal 1): the lines, their trials on the 16-32 ladder, and
the judge for a later cell. Reads tables written by link_lines_table.py; opens no run file itself.

One rule for the three failed links. A link number of a cell (the runs of one depth) is compared with the ladder's
number AT THE SAME ACCURACY: for every run-checkpoint of the cell, the reference is the K_NN ladder run-checkpoints
nearest in evaluation accuracy. The allowed difference is what the ladder's own runs show among themselves when the
depth labels are shuffled (trials below). Two plain lines stand beside the matched ones: the answer quality the
as-built certificate assumes (q = 0.9, DepthLaw.as_built_certificate) for homes with 16 or more rewarded answer
writes, and "answers do not bind before rows" (DESIGN_LAW 1.8) as a cap on the answers' share of the loss.

usage: python3 link_lines_rev.py trials LADDER_PREFIX
       python3 link_lines_rev.py judge LADDER_PREFIX CELL_PREFIX CELL"""
import itertools
import json
import math
import sys

import numpy as np

K_NN = 8
FLOOR_Q16, CAP_SHARE = 0.90, 1.0 / 3.0
TOL = dict(ratio=0.033, step=0.049, short=0.049, q=0.042)  # FROZEN 2026-11-10 on Michael's approval of DESIGN 11.223
# (the 99th percentiles of the shuffles, 0.0327, 0.0485, 0.0491, 0.0421, as printed in the approved draft)
TRIAL_P = (24, 48, 96)  # a pseudo-cell's checkpoints: the ladder's unsaturated ones


def load(prefix):
    """Valid run-checkpoints of a table, with the counts the lines use."""
    T, Z = json.load(open(prefix + ".json")), np.load(prefix + ".onsets.npz")
    out = []
    for r in T:
        if not r["valid"]:
            continue
        A = Z[f"{r['name']}_P{r['P']}"]
        w, st, hi = A[:, 1] == 1, A[:, 2] == 1, A[:, 5] >= 16
        out.append(dict(name=r["name"], cell=r["cell"], D=r["D"], s=r["s"], t=r["t"], P=r["P"], acc=r["acc"],
                        ratio=r["ratio"], top=r["top_right"], win=r["win_right"], nrows=float(r["nrows"]),
                        step_n=float(st.sum()), step_w=float((st & w).sum()),
                        rw=float(w.sum()), rok=float(A[w, 6].sum()),
                        n16=float((w & hi).sum()), ok16=float(A[w & hi, 6].sum()),
                        lost=float(r["nall"] - r["nok"]), A=A))
    return out


def near(a, ref):
    return sorted(ref, key=lambda r: abs(r["acc"] - a))[:K_NN]


def pooled(rows, num, den):
    d = sum(r[den] for r in rows)
    return sum(r[num] for r in rows) / d if d > 0 else float("nan")


def short(r):
    return max(0.0, r["top"] - r["win"])


def matched(cell, ref):
    """Cell minus reference at matched accuracy: rate ratio, step win, race shortfall, answer quality."""
    nb = [near(c["acc"], ref) for c in cell]
    d_ratio = float(np.mean([c["ratio"] - np.mean([r["ratio"] for r in v]) for c, v in zip(cell, nb)]))
    d_short = float(np.mean([short(c) - np.mean([short(r) for r in v]) for c, v in zip(cell, nb)]))

    def pool_diff(num, den):
        pairs = [(c, pooled(v, num, den)) for c, v in zip(cell, nb) if c[den] > 0]
        pairs = [(c, x) for c, x in pairs if not math.isnan(x)]
        tot = sum(c[den] for c, _ in pairs)
        return (sum(c[num] for c, _ in pairs) / tot - sum(c[den] * x for c, x in pairs) / tot) if tot else float("nan")

    return dict(ratio=d_ratio, step=pool_diff("step_w", "step_n"), short=d_short, q=pool_diff("rok", "rw"))


def floors(cell):
    """The plain numbers: rate ratio at each run's last checkpoint, answers after 16 writes, answers' share of loss."""
    last = {}
    for c in cell:
        if c["name"] not in last or c["P"] > last[c["name"]]["P"]:
            last[c["name"]] = c
    share = {P: sum(c["rw"] - c["rok"] for c in cell if c["P"] == P) / max(1e-9, sum(c["lost"] for c in cell if c["P"] == P))
             for P in sorted({c["P"] for c in cell})}
    return dict(ratio_last=float(np.mean([c["ratio"] for c in last.values()])), q16=pooled(cell, "ok16", "n16"),
                share=share, share_max=max(share.values()))


def verdicts(m, f, tol):
    sub = {"L2' rate": abs(m["ratio"]) <= tol["ratio"],
           "L4'a step": m["step"] >= -tol["step"], "L4'b shortfall": m["short"] <= tol["short"],
           "L5'a after 16 writes": f["q16"] >= FLOOR_Q16, "L5'b share": f["share_max"] <= CAP_SHARE,
           "L5'c matched": m["q"] >= -tol["q"]}
    sub["L4' race"] = sub["L4'a step"] and sub["L4'b shortfall"]
    sub["L5' answer"] = sub["L5'a after 16 writes"] and sub["L5'b share"] and sub["L5'c matched"]
    return sub


def plant(rows, kind, x):
    """A copy of the rows with a planted change (expected counts; no random numbers)."""
    out = []
    for r in rows:
        c = dict(r)
        if kind == "rate":  # the rate ratio times (1 + x)
            c["ratio"] = r["ratio"] * (1 + x)
        elif kind == "race":  # a share x of right-class wins lost
            c["win"], c["step_w"], c["rw"], c["rok"] = r["win"] * (1 - x), r["step_w"] * (1 - x), r["rw"] * (1 - x), r["rok"] * (1 - x)
            c["n16"], c["ok16"], c["lost"] = r["n16"] * (1 - x), r["ok16"] * (1 - x), r["lost"] + x * r["rok"]
        elif kind == "answer":  # a share x of right answers after a right-class win lost
            c["rok"], c["ok16"], c["lost"] = r["rok"] * (1 - x), r["ok16"] * (1 - x), r["lost"] + x * r["rok"]
        elif kind == "random":  # the winner drawn at random from the family
            A = r["A"]
            p = A[:, 4] / np.maximum(1, A[:, 3])
            st = A[:, 2] == 1
            c["win"] = float(p.sum()) / r["nrows"]
            c["step_w"] = float(p[st].sum())
        out.append(c)
    return out


def q_table(ref):
    """Ladder answer quality by the judge's bins of rewarded answer writes (0-1, 2-3, 4-7, ..., 64+)."""
    num, den = np.zeros(7), np.zeros(7)
    for r in ref:
        A = r["A"]
        w = A[A[:, 1] == 1]
        b = np.array([0 if n <= 0 else min(6, int(math.floor(math.log2(n)))) for n in w[:, 5]], int)
        np.add.at(num, b, w[:, 6])
        np.add.at(den, b, 1)
    return num / np.maximum(1, den), den


def starve(rows, ref, k):
    """Every home's answer writes divided by k (k times the copies), answers redrawn from the ladder's own table."""
    qt, _ = q_table(ref)
    out = []
    for r in rows:
        c = dict(r)
        A = r["A"]
        w = A[A[:, 1] == 1]
        n2 = w[:, 5] // k
        b = np.array([0 if n <= 0 else min(6, int(math.floor(math.log2(n)))) for n in n2], int)
        ok2 = float(qt[b].sum())
        c["rok"], c["lost"] = ok2, r["lost"] + (r["rok"] - ok2)
        hi = n2 >= 16
        c["n16"], c["ok16"] = float(hi.sum()), float(qt[b][hi].sum())
        out.append(c)
    return out


def spread_p(rows, n_shuffle=2000, seed=1215):
    """The ORIGINAL H-LINK5 number (largest spread of q over depths in a bin of answer writes) and where it falls
    among shuffles of the depth labels over runs. Reported only."""
    runs = sorted({r["name"] for r in rows})
    depth = {r["name"]: r["D"] for r in rows}
    binned = {}
    for r in rows:
        A = r["A"]
        w = A[A[:, 1] == 1]
        b = np.array([0 if n <= 0 else min(6, int(math.floor(math.log2(n)))) for n in w[:, 5]], int)
        e = binned.setdefault(r["name"], np.zeros((7, 2)))
        np.add.at(e[:, 0], b, w[:, 6])
        np.add.at(e[:, 1], b, 1)

    def stat(lab):
        best = float("nan")
        for b in range(7):
            qs = []
            for D in sorted(set(lab.values())):
                e = sum(binned[n][b] for n in runs if lab[n] == D)
                if e[1] > 0:
                    qs.append((e[0] / e[1], e[1]))
            if len(qs) >= 2 and all(c >= 20 for _, c in qs):
                sp = max(q for q, _ in qs) - min(q for q, _ in qs)
                best = sp if math.isnan(best) else max(best, sp)
        return best

    obs = stat(depth)
    rng = np.random.default_rng(seed)
    labs = [depth[n] for n in runs]
    null = np.array([stat(dict(zip(runs, rng.permutation(labs)))) for _ in range(n_shuffle)])
    null = null[~np.isnan(null)]
    return obs, float(np.mean(null <= obs)), float(np.median(null)), float(np.percentile(null, 95))


def describe(cell, ref, tol, out):
    m, f = matched(cell, ref), floors(cell)
    v = verdicts(m, f, tol)
    out(f"  matched (cell minus ladder at the same accuracy): rate ratio {m['ratio']:+.3f} (allowed +-{tol['ratio']:.3f}); "
        f"step win {m['step']:+.3f} (allowed down to -{tol['step']:.3f}); shortfall {m['short']:+.3f} (allowed up to "
        f"+{tol['short']:.3f}); answer quality {m['q']:+.3f} (allowed down to -{tol['q']:.3f})")
    out(f"  plain: rate ratio at the last checkpoint {f['ratio_last']:.3f} (reported); answers after 16 writes "
        f"{f['q16']:.3f} (>= {FLOOR_Q16}); answers' share of the loss "
        + ", ".join(f"P{P} {x:.2f}" for P, x in f["share"].items()) + f" (each <= {CAP_SHARE:.2f})")
    out("  " + "; ".join(f"{k} {'HOLDS' if v[k] else 'FAILS'}" for k in ("L2' rate", "L4' race", "L5' answer")))
    return m, f, v


def trials(prefix):
    out = print
    L = load(prefix)
    by = {}
    for r in L:
        by.setdefault((r["D"], r["s"], r["t"]), []).append(r)
    units, depths = sorted({(r["s"], r["t"]) for r in L}), sorted({r["D"] for r in L})
    cells = []
    for asg in itertools.product(depths, repeat=len(units)):
        names = {(D, s, t) for D, (s, t) in zip(asg, units)}
        cell = [r for k in sorted(names) for r in by[k] if r["P"] in TRIAL_P]
        ref = [r for k in sorted(by) if k not in names for r in by[k]]
        cells.append((asg, cell, ref, matched(cell, ref), floors(cell)))
    out(f"shuffled labels: {len(cells)} pseudo-cells (each seed and noise path draws its depth), checkpoints {TRIAL_P}, "
        f"reference = the other {len(L) // 5 - len(units)} runs at matched accuracy ({K_NN} nearest)")
    adverse = dict(ratio=lambda x: abs(x), step=lambda x: -x, short=lambda x: x, q=lambda x: -x)
    pct = {}
    for k in ("ratio", "step", "short", "q"):
        x = np.array([c[3][k] for c in cells])
        ad = adverse[k](x)
        pct[k] = (float(np.percentile(ad, 95)), float(np.percentile(ad, 99)), float(ad.max()))
        out(f"  {k:5s}: mean {x.mean():+.4f} sd {x.std():.4f} min {x.min():+.4f} max {x.max():+.4f}; adverse side 95th "
            f"{pct[k][0]:.4f} 99th {pct[k][1]:.4f} largest {pct[k][2]:.4f}")
    fl = [c[4] for c in cells]
    out(f"  plain numbers over pseudo-cells: rate ratio at the last checkpoint {min(f['ratio_last'] for f in fl):.3f} to "
        f"{max(f['ratio_last'] for f in fl):.3f}; answers after 16 writes from {min(f['q16'] for f in fl):.4f}; "
        f"answers' share of the loss at most {max(f['share_max'] for f in fl):.3f}")
    tol = dict(TOL) if all(v is not None for v in TOL.values()) else {k: pct[k][1] for k in pct}
    out("tolerances used below: " + ", ".join(f"{k} {v:.4f}" for k, v in tol.items())
        + (" (frozen)" if all(v is not None for v in TOL.values()) else " (99th percentile of the shuffles)"))

    def rates(f_cell):
        n = {}
        for asg, cell, ref, _, _ in cells:
            c2 = f_cell(cell, ref)
            v = verdicts(matched(c2, ref), floors(c2), tol)
            v["all"] = all(v.values())
            for k, ok in v.items():
                n[k] = n.get(k, 0) + ok
        show = ("L2' rate", "L4'a step", "L4'b shortfall", "L5'a after 16 writes", "L5'b share", "L5'c matched", "all")
        return "; ".join(f"{k} {n[k] / len(cells):.3f}" for k in show)

    out("share of pseudo-cells on which each line HOLDS")
    out("  depth does not matter (as shuffled): " + rates(lambda c, r: c))
    for x in (-0.12, -0.08, -0.05, 0.05, 0.08):
        out(f"  rate ratio times {1 + x:.2f}: " + rates(lambda c, r, x=x: plant(c, "rate", x)))
    for x in (0.02, 0.05, 0.10):
        out(f"  {x:.0%} of right-class wins lost: " + rates(lambda c, r, x=x: plant(c, "race", x)))
    out("  winner drawn at random from the family: " + rates(lambda c, r: plant(c, "random", 0)))
    for x in (0.02, 0.05, 0.10):
        out(f"  {x:.0%} of right answers lost: " + rates(lambda c, r, x=x: plant(c, "answer", x)))
    for k in (2, 4):
        out(f"  answer writes divided by {k}: " + rates(lambda c, r, k=k: starve(c, r, k)))
    out("the ladder's own depths, each against the other two (real labels)")
    for D in depths:
        asg = tuple([D] * len(units))
        _, cell, ref, _, _ = next(c for c in cells if c[0] == asg)
        out(f" {D} back:")
        describe(cell, ref, tol, out)
    qt, den = q_table(L)
    out("ladder answer quality by rewarded answer writes (0-1, 2-3, 4-7, 8-15, 16-31, 32-63, 64+): "
        + ", ".join(f"{q:.3f} ({int(n)})" for q, n in zip(qt, den)))
    obs, below, med, p95 = spread_p(L)
    out(f"the ORIGINAL H-LINK5 number on the ladder: {obs:.3f}; shuffles at or below it {below:.3f}; shuffle median "
        f"{med:.3f}, 95th {p95:.3f}")


def judge(ladder, cell_prefix, name):
    out = print
    ref = load(ladder)
    cell = [r for r in load(cell_prefix) if r["cell"] == name]
    out(f"{name}: {len({r['name'] for r in cell})} runs, {len(cell)} valid run-checkpoints; reference: the 16-32 ladder, "
        f"{len(ref)} run-checkpoints")
    lo, hi = min(r["acc"] for r in ref), max(r["acc"] for r in ref)
    n_out = sum(not (lo <= r["acc"] <= hi) for r in cell)
    out(f"  run-checkpoints with accuracy outside the ladder's range ({lo:.3f} to {hi:.3f}): {n_out} (flagged; still "
        f"matched to the nearest {K_NN})")
    describe(cell, ref, TOL, out)
    for P in sorted({r["P"] for r in cell}):
        v = [r for r in cell if r["P"] == P]
        out(f"  P{P}: accuracy {np.mean([r['acc'] for r in v]):.3f}; rate ratio {np.mean([r['ratio'] for r in v]):.3f}; "
            f"step win {pooled(v, 'step_w', 'step_n'):.3f}; shortfall {np.mean([short(r) for r in v]):.3f}; excess "
            f"{np.mean([max(0.0, r['win'] - r['top']) for r in v]):.3f}; answer quality {pooled(v, 'rok', 'rw'):.3f}")
    obs, below, med, p95 = spread_p(ref + cell)
    out(f"  reported only: the ORIGINAL H-LINK5 number with this cell added {obs:.3f}; shuffles at or below it "
        f"{below:.3f} (median {med:.3f}, 95th {p95:.3f})")


if __name__ == "__main__":
    if sys.argv[1] == "trials":
        trials(sys.argv[2])
    elif sys.argv[1] == "judge":
        judge(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit(__doc__)

"""11.302: the Hebbian budget lattice. Judge once. usage: judge_hebb.py PRED_HEBB.json RUNS_11302
A bond is WEAK when its coupling is below half the starting (budget) coupling. A cell (budget, rate, fraction of its
own T_KT) is WHOLE when both seeds end with at most 0.01 of their bonds weak (last record and last-quarter mean),
NOT WHOLE when both seeds end with more than 0.01 weak (last record), MIXED otherwise. A mixed cell fails any line
that names it.
Lines (a development look; the lines are there so that hits and misses can be counted):
  H-C0     every planned run has an output.
  H-C3     in every hebb and hebbfloor run, sum K^2 stays within 1e-9 of its starting value at every record.
  H-LOW15  K 1.5, eta 0.01: whole at 0.74, 0.90 and 1.00 of its edge.
  H-EDGE   K_b, eta 0.01: whole at 0.92 and 1.00; K 3, eta 0.01: whole at 1.00; and at 1.00, for each of the three
           budgets, the two-seed mean stiffness / T is within the larger of 0.05 and 5% of the fixed twin's.
  H-PAST   eta 0.01, all three budgets: whole at 1.04.
  H-ABOVE  eta 0.01, all three budgets: not whole at 1.20.
  H-SAME   eta 0.01: the onset (lowest of the fractions 1.00, 1.04, 1.08, 1.12, 1.20 that is not whole) exists for
           each budget and no two budgets' onsets are more than one ladder step apart.
  H-FAST   eta 0.1: K 1.5 whole at 0.74 and 0.90; K_b whole at 0.92.
  H-PRICE  in every whole cell the two-seed mean of the r read off the state (1 / mean lam) is within 1% of 2 K / u,
           u the fixed lattice's alignment from the table.
Reported, no line: the cells at 1.08 and 1.12, the fast cells from 1.00 up, the floor arm, every spread, the share of
negative couplings, the time of the first weak bond, and for cells that are not whole the body: the bonds that are
not weak, their share, their mean coupling, and the temperature as a fraction of the body's own edge
(T / T_KT times budget coupling over body coupling)."""
import json
import os
import sys

import numpy as np

LINES = ("H-C0", "H-C3", "H-LOW15", "H-EDGE", "H-PAST", "H-ABOVE", "H-SAME", "H-FAST", "H-PRICE")
SLOW = ("K1.50_e0.01", "Kb_e0.01", "K3.00_e0.01")
TWIN = {"K1.50_e0.01": "K1.50_static", "Kb_e0.01": "Kb_static", "K3.00_e0.01": "K3.00_static"}
LADDER = (1.00, 1.04, 1.08, 1.12, 1.20)
ASKED = {  # line: ((cell, whole at, not whole at), ...)
    "H-LOW15": (("K1.50_e0.01", (0.74, 0.90, 1.00), ()),),
    "H-EDGE": (("Kb_e0.01", (0.92, 1.00), ()), ("K3.00_e0.01", (1.00,), ())),
    "H-PAST": tuple((c, (1.04,), ()) for c in SLOW),
    "H-ABOVE": tuple((c, (), (1.20,)) for c in SLOW),
    "H-FAST": (("K1.50_e0.1", (0.74, 0.90), ()), ("Kb_e0.1", (0.92,), ())),
}


def status(ds):
    last = [d["records"][-1]["weak_frac"] for d in ds]
    lastq = [d["last_quarter"]["weak_frac"] for d in ds]
    if all(a <= 0.01 and q <= 0.01 for a, q in zip(last, lastq)):
        return "whole"
    if all(a > 0.01 for a in last):
        return "not whole"
    return "mixed"


def first_weak(d):
    for r in d["records"]:
        if r["weak_frac"] > 0:
            return r["step"] * d["dt"]
    return None


def body(path, k0):
    z = np.load(path)
    allk = np.concatenate([z["Kx"].ravel(), z["Ky"].ravel()])
    strong = allk[allk >= 0.5 * k0]
    return (float(len(strong) / len(allk)), float(strong.mean()) if len(strong) else float("nan"))


def main():
    pj, out = json.load(open(sys.argv[1])), sys.argv[2]
    seeds = pj["seeds"]
    fails, counts = {k: [] for k in LINES}, {k: 0 for k in LINES}
    data = {}
    for row in pj["rows"]:
        for seed in seeds:
            name = f"H_{row['cell']}_f{row['fraction']:.2f}_s{seed}"
            counts["H-C0"] += 1
            p = os.path.join(out, name + ".json")
            if not os.path.exists(p):
                fails["H-C0"].append(name)
                continue
            d = json.load(open(p))
            d["_npz"] = p.replace(".json", ".npz")
            data[(row["cell"], row["fraction"], seed)] = d
            if row["arm"] in ("hebb", "hebbfloor"):
                counts["H-C3"] += 1
                if max(abs(r["budget_ratio"] - 1.0) for r in d["records"]) > 1e-9:
                    fails["H-C3"].append(name)
    stat, mean_y, price = {}, {}, {}
    print(f"{'cell':15s} {'frac':>5s} {'g':>5s} {'weak by seed':>13s} {'neg':>6s} {'spread':>7s} {'align':>6s} {'Y/T':>7s} "
          f"{'r read':>7s} {'2K/u':>7s} {'first weak t':>13s} {'K seen':>13s}  status")
    for row in sorted(pj["rows"], key=lambda r: (r["cell"], r["fraction"])):
        c, f = row["cell"], row["fraction"]
        ds = [data[(c, f, s)] for s in seeds if (c, f, s) in data]
        if len(ds) != len(seeds):
            continue
        learns = row["arm"] in ("hebb", "hebbfloor")
        st = status(ds) if learns else "fixed twin"
        stat[(c, f)] = st
        mean_y[(c, f)] = float(np.mean([d["half"]["upsilon_over_T"] for d in ds]))
        h = [d["half"] for d in ds]
        rr = [x.get("r_read") for x in h]
        price[(c, f)] = (float(np.mean(rr)) if all(rr) else None, row["r_pencil"])
        fw = [first_weak(d) for d in ds]
        line = (f"{c:15s} {f:5.2f} {row['g']:5.2f} " + ",".join(f"{d['records'][-1]['weak_frac']:.3f}" for d in ds).rjust(13)
                + f" {np.mean([d['records'][-1]['neg_frac'] for d in ds]):6.3f} {np.mean([x['spread_all'] for x in h]):7.4f} "
                + f"{np.mean([x['cos'] for x in h]):6.3f} {mean_y[(c, f)]:7.3f} "
                + (f"{np.mean(rr):7.3f}" if all(rr) else "      -") + f" {row['r_pencil']:7.3f} "
                + ",".join("-" if t is None else f"{t:.0f}" for t in fw).rjust(13)
                + f" {min(d['K_min_seen'] for d in ds):6.2f}..{max(d['K_max_seen'] for d in ds):5.2f}  {st}")
        if learns and st != "whole":
            bs = [body(d["_npz"], d["kinit"]) for d in ds]
            share, kb_ = float(np.mean([b[0] for b in bs])), float(np.nanmean([b[1] for b in bs]))
            line += f"   body: share {share:.3f}, coupling {kb_:.3f}, at {f * row['K'] / kb_:.3f} of its own edge"
        print(line)
    for line, groups in ASKED.items():
        for cell, whole_at, not_at in groups:
            for f, want in [(x, "whole") for x in whole_at] + [(x, "not whole") for x in not_at]:
                counts[line] += 1
                if stat.get((cell, f)) != want:
                    fails[line].append(f"{cell} f{f:.2f} is {stat.get((cell, f), 'missing')}, asked {want}")
    for cell in SLOW:
        counts["H-EDGE"] += 1
        yb, ys = mean_y.get((cell, 1.00)), mean_y.get((TWIN[cell], 1.00))
        if yb is None or ys is None or abs(yb - ys) > max(0.05, 0.05 * abs(ys)):
            fails["H-EDGE"].append(f"{cell} stiffness / T at 1.00: learning {yb}, fixed twin {ys}")
    onset = {}
    for cell in SLOW:
        bad = [f for f in LADDER if stat.get((cell, f)) != "whole"]
        onset[cell] = min(bad) if bad else None
        print(f"onset, {cell}: " + (f"{onset[cell]:.2f} of its T_KT" if bad else "none on its ladder")
              + "   ladder: " + " ".join(f"{f:.2f}:{stat.get((cell, f), 'missing')}" for f in LADDER))
    counts["H-SAME"] = 1
    idx = [LADDER.index(onset[c]) if onset[c] is not None else None for c in SLOW]
    if any(i is None for i in idx) or max(idx) - min(idx) > 1:
        fails["H-SAME"].append("onsets " + ", ".join(str(onset[c]) for c in SLOW))
    for (c, f), st in sorted(stat.items()):
        if st == "whole":
            counts["H-PRICE"] += 1
            got, want = price[(c, f)]
            if got is None or abs(got - want) > 0.01 * want:
                fails["H-PRICE"].append(f"{c} f{f:.2f}: read {got}, pencil {want:.3f}")
    print("\nLINES")
    for k in LINES:
        n, fl = counts[k], fails[k]
        word = "NO CASES" if n == 0 else ("HOLDS" if not fl else "FAILS")
        print(f"  {k:8s} {word}  ({n - len(fl)} of {n})" + (("  failing: " + "; ".join(fl)) if fl else ""))


if __name__ == "__main__":
    main()

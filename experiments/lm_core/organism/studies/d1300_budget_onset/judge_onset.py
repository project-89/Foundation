"""11.300: where a budget lattice begins to gather. Judge once. usage: judge_onset.py PRED_ONSET.json RUNS_11300 RUNS_11295
A cell (budget, rate, fraction of its own T_KT) is WHOLE when both seeds end with at most 0.01 of their bonds dead
(last record and second-half mean), NOT WHOLE when both seeds end with more than 0.01 dead (last record), MIXED
otherwise. A mixed cell fails any line that names it.
Lines (a development look; the lines are there so that hits and misses can be counted):
  O-C0       every planned run has an output.
  O-C3       in every budget run, sum K^2 stays within 1e-9 of its starting value at every record.
  O-LOW      K 1.5, eta 0.1: whole at 0.60; not whole at 0.86 and 0.92.
  O-HIGH     K 3, eta 0.1: whole at 0.85 and 0.90; not whole at 1.02 and 1.06.
  O-ORDER    eta 0.1: the onset (lowest ladder fraction that is not whole) is lower for K 1.5 than for K_b and lower
             for K_b than for K 3. K_b's ladder is 0.85 and 0.92 from 11.295's runs with 0.88 and 0.90 from this study.
             A K 3 ladder with no onset counts as later than K_b's.
  O-RATE     K_b, eta 0.01: whole at 0.88 and 0.92; not whole at 1.00.
  O-EDGE     K 3, eta 0.01: whole at 0.94, 0.98 and 1.00; at 1.00 the two-seed mean stiffness / T is within the
             larger of 0.05 and 5% of the fixed twin's; not whole at 1.06.
  O-LOWSLOW  K 1.5, eta 0.01: whole at 0.74; not whole at 0.90.
Reported, no line: the cells at g / s near one (K_b 0.96, K 3 1.02 at eta 0.01), K 1.5 at 0.80 with eta 0.01, the
cells at eta 0.03, every spread, the r read against 2 K / (u R0(K)), the time of the first dead bond."""
import json
import os
import sys

import numpy as np
from scipy.special import ive

LINES = ("O-C0", "O-C3", "O-LOW", "O-HIGH", "O-ORDER", "O-RATE", "O-EDGE", "O-LOWSLOW")
ASKED = {  # line: (cell, whole at, not whole at)
    "O-LOW": ("K1.50_e0.1", (0.60,), (0.86, 0.92)),
    "O-HIGH": ("K3.00_e0.1", (0.85, 0.90), (1.02, 1.06)),
    "O-RATE": ("Kb_e0.01", (0.88, 0.92), (1.00,)),
    "O-EDGE": ("K3.00_e0.01", (0.94, 0.98, 1.00), (1.06,)),
    "O-LOWSLOW": ("K1.50_e0.01", (0.74,), (0.90,)),
}


def status(ds):
    last = [d["records"][-1]["dead_frac"] for d in ds]
    half = [d["half"]["dead_frac"] for d in ds]
    if all(a <= 0.01 and h <= 0.01 for a, h in zip(last, half)):
        return "whole"
    if all(a > 0.01 for a in last):
        return "not whole"
    return "mixed"


def first_dead(d):
    for r in d["records"]:
        if r["dead_frac"] > 0:
            return r["step"] * d["dt"]
    return None


def main():
    pj, out, out295 = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    seeds = pj["seeds"]
    fails, counts = {k: [] for k in LINES}, {k: 0 for k in LINES}
    data = {}
    for row in pj["rows"]:
        for seed in seeds:
            name = f"O_{row['cell']}_f{row['fraction']:.2f}_s{seed}"
            counts["O-C0"] += 1
            p = os.path.join(out, name + ".json")
            if not os.path.exists(p):
                fails["O-C0"].append(name)
                continue
            d = json.load(open(p))
            data[(row["cell"], row["fraction"], seed)] = d
            if row["arm"] == "budget":
                counts["O-C3"] += 1
                if max(abs(r["budget_ratio"] - 1.0) for r in d["records"]) > 1e-9:
                    fails["O-C3"].append(name)
    for f in (0.85, 0.92):  # K_b at eta 0.1 from 11.295, for O-ORDER and the table only
        for seed in seeds:
            p = os.path.join(out295, f"B_budget_f{f:.2f}_s{seed}.json")
            if os.path.exists(p):
                data[("Kb_e0.1", f, seed)] = json.load(open(p))
    stat, mean_y = {}, {}
    print(f"{'cell':13s} {'frac':>5s} {'g/s':>5s} {'dead by seed':>13s} {'spread':>7s} {'align':>6s} {'Y/T':>7s} {'r read':>7s} "
          f"{'r pencil':>8s} {'first dead t':>13s} {'K seen':>12s}  status")
    rows = list(pj["rows"]) + [dict(cell="Kb_e0.1", fraction=f, g_over_s=float("nan"), arm="budget", K=pj["K_b"],
                                    table_alignment=float("nan"), note="11.295") for f in (0.85, 0.92)]
    for row in sorted(rows, key=lambda r: (r["cell"], r["fraction"])):
        c, f = row["cell"], row["fraction"]
        ds = [data[(c, f, s)] for s in seeds if (c, f, s) in data]
        if len(ds) != len(seeds):
            continue
        st = status(ds) if row["arm"] == "budget" else "fixed twin"
        stat[(c, f)] = st
        mean_y[(c, f)] = float(np.mean([d["half"]["upsilon_over_T"] for d in ds]))
        h = [d["half"] for d in ds]
        rr = [x.get("r_read") for x in h]
        fd = [first_dead(d) for d in ds]
        K = row["K"]
        rp = 2 * K / (row["table_alignment"] * float(ive(1, K) / ive(0, K)))
        print(f"{c:13s} {f:5.2f} {row['g_over_s']:5.2f} " + ",".join(f"{d['records'][-1]['dead_frac']:.3f}" for d in ds).rjust(13)
              + f" {np.mean([x['spread'] for x in h]):7.4f} {np.mean([x['cos_live'] for x in h]):6.3f} {mean_y[(c, f)]:7.3f} "
              + (f"{np.mean(rr):7.3f}" if all(rr) else "      -") + f" {rp:8.3f} "
              + ",".join("-" if t is None else f"{t:.0f}" for t in fd).rjust(13)
              + f" {min(d['K_min_seen'] for d in ds):5.2f}..{max(d['K_max_seen'] for d in ds):5.2f}  {st}"
              + ("  (11.295)" if row.get("note") else "")
              + ("  OUT OF RANGE (K > 8)" if max(d["K_max_seen"] for d in ds) > 8.0 else ""))
    for line, (cell, whole_at, not_at) in ASKED.items():
        for f, want in [(x, "whole") for x in whole_at] + [(x, "not whole") for x in not_at]:
            counts[line] += 1
            if stat.get((cell, f)) != want:
                fails[line].append(f"{cell} f{f:.2f} is {stat.get((cell, f), 'missing')}, asked {want}")
    counts["O-EDGE"] += 1
    yb, ys = mean_y.get(("K3.00_e0.01", 1.00)), mean_y.get(("K3.00_static", 1.00))
    if yb is None or ys is None or abs(yb - ys) > max(0.05, 0.05 * abs(ys)):
        fails["O-EDGE"].append(f"stiffness / T at 1.00: budget {yb}, fixed twin {ys}")
    onset = {}
    for cell in ("K1.50_e0.1", "Kb_e0.1", "K3.00_e0.1"):
        fr = sorted(f for (c, f) in stat if c == cell)
        bad = [f for f in fr if stat[(cell, f)] != "whole"]
        onset[cell] = min(bad) if bad else None
        print(f"onset, {cell}: " + (f"{onset[cell]:.2f} of its T_KT" if bad else "none on its ladder")
              + "   ladder: " + " ".join(f"{f:.2f}:{stat[(cell, f)]}" for f in fr))
    counts["O-ORDER"] = 1
    a, b, c = onset["K1.50_e0.1"], onset["Kb_e0.1"], onset["K3.00_e0.1"]
    if a is None or b is None or not a < b or (c is not None and not b < c):
        fails["O-ORDER"].append(f"onsets {a}, {b}, {c}")
    print("\nLINES")
    for k in LINES:
        n, fl = counts[k], fails[k]
        word = "NO CASES" if n == 0 else ("HOLDS" if not fl else "FAILS")
        print(f"  {k:10s} {word}  ({n - len(fl)} of {n})" + (("  failing: " + "; ".join(fl)) if fl else ""))


if __name__ == "__main__":
    main()

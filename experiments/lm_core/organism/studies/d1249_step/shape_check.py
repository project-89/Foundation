"""shape_check.py: the shape line's statistic on cells that are already judged (development 32 back, C64d, C64f)."""
import json
import os
import numpy as np
import judge_step as J

R = "/Users/parzival/workspace/foundation-runs"


def L(f, n):   # a plain loader: judge_step.load checks a run against 11.244's names, which these judged runs do not have
    d = json.load(open(os.path.join(R, f, n + ".json.law.json")))
    return {int(c["P"]): c for c in d["checkpoints"]}


dev32 = {s: [L("d1215/runs_ks", f"L32_{s}_t{t}") for t in (0, 1, 2)] + [L("d1215/runs_ks", f"HZ32_{s}_t3"), L("d1233/runs", f"HZ32_{s}_t4")]
         for s in (105, 106)}
for label, runs, marks in [
        ("dev 32 back, ten runs", dev32[105] + dev32[106], (24, 48, 96, 160)),
        ("dev 32 back, seed 105 (5)", dev32[105], (24, 48, 96, 160)),
        ("dev 32 back, seed 106 (5)", dev32[106], (24, 48, 96, 160)),
        ("C64d, six runs", [L("d1215/runs64_ks", f"C64d_{s}_t{t}") for s in (105, 106) for t in (0, 1, 2)], (48, 96, 120)),
        ("C64f, eight fresh seeds", [L("d1215/runs64_ks", f"C64f_{s}") for s in J.SEEDS], (48, 96, 120))]:
    c, chi, dof = J.cell_shape(runs, marks)
    means = [round(float(np.mean([J.acc(r[P]) for r in runs if P in r and J.valid(r[P])])), 3) for P in marks]
    print(f"{label}: c {c:.3f}, chi2 {chi:.2f} on {dof} dof (95% point {J.CHI95[dof]}); means {means}")

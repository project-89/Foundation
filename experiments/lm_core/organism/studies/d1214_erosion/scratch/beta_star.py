"""H-EXP's rows exponent with the designated right home (development; post hoc on 11.214's as-built ladder; no line).
judge_1214's u = C_org / C_inf with C_org = mean match of EVERY right-class home minus every wrong-class home's. Here
u* = (designated home's mean match - the wrong homes' mean) / C_inf, the designation as in lean_bound2.py (split
half), C_inf from judge_1214.lms_model on the same checkpoint's readings. Then judge_1214.fit_cells on u* cells.
usage: beta_star.py LEAN_BOUND2_ALL.txt RUNS_DIR"""
import re
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d1213_law")
import judge_1214 as J  # noqa: E402

src, runs = sys.argv[1], sys.argv[2]
vals = {}
for ln in open(src):
    m = re.match(r"L(\d+)_(\d+)_t(\d) P(\d+): m_R\* ([+-][\d.]+).*wrong homes' means ([+-][\d.]+)", ln)
    if m:
        vals[(int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)))] = (float(m.group(5)), float(m.group(6)))
ucells, ucells_judge = defaultdict(list), defaultdict(list)
rng = np.random.default_rng(0)
for (D, s, t, P), (mR, mW) in sorted(vals.items()):
    run = f"{runs}/L{D}_{s}_t{t}.json"
    d = np.load(run + ".trace.npz")
    X, rows = d[f"ck{P}_reading"].astype(float), d[f"ck{P}_rows"].astype(int)
    Cm, Jm, aR, bR = J.lms_model(X, rows[:, 0], rows[:, 1], rng)
    ucells[(D, P)].append((mR - mW) / Cm[-1])
for k in sorted(ucells):
    print(k, "u* mean", round(float(np.mean(ucells[k])), 3), "runs", [round(x, 2) for x in ucells[k]])
pu, chu, du = J.fit_cells(ucells, value="u")
print(f"beta_rows* {pu[3]:.3f} (A {pu[0]:.3f}, k {pu[1]:.2f}, c {pu[2]:.2f}; chi2/dof {chu / du:.2f}); beta_acc 0.115 -> "
      f"|diff| {abs(pu[3] - 0.115):.3f} (H-EXP's tolerance 0.25)")

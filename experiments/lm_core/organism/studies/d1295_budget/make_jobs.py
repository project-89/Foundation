"""11.295: the temperature ladder, the job lists and the numbers predicted from the fixed-lattice table (11.281),
written BEFORE any run of this study. usage: make_jobs.py TABLE_DIR NLISTS
The ladder is in fractions of T_KT, the temperature at which a FIXED lattice at the plain rule's cold coupling K_b
(r = 6) has stiffness / T = 2 / pi, read from the table at this study's time step (x = K_b dt)."""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1281_living_diagram"))
import predict  # noqa: E402

L, ETA, DT, UNITS, SEEDS = 24, 0.1, 0.02, 6000, (31, 32)
FRACTIONS = (0.25, 0.46, 0.60, 0.75, 0.85, 0.92, 0.96, 1.00, 1.04, 1.08, 1.15, 1.30, 1.50)
PLAIN_FRACTIONS = (0.25, 0.60, 1.00)


def main():
    table_dir, nlists = sys.argv[1], int(sys.argv[2])
    cells, _ = predict.load(table_dir)
    tab = predict.Table(cells)
    Kb = predict.form2d.k_uniform(6.0)
    x = Kb * DT
    beta_edge = brentq(lambda b: tab.get("yT", b, x) - 2 / np.pi, 0.95, 1.3)
    T_kt = Kb / beta_edge
    R0b = float(predict.form2d.R0_cf(Kb))
    steps = int(round(UNITS / DT))
    rows, jobs = [], []
    for f in FRACTIONS:
        T = round(f * T_kt, 4)
        b = Kb / T
        u, yT, v = tab.get("u", b, x), tab.get("yT", b, x), tab.get("v", b, x)
        rows.append(dict(fraction=f, T=T, beta=b, table_alignment=u, table_stiffness_over_T=yT,
                         table_windings_per_plaquette=v, r_read_predicted=2 * Kb / (u * R0b)))
        arms = ("budget", "static") + (("plain",) if f in PLAIN_FRACTIONS else ())
        for arm in arms:
            for seed in SEEDS:
                jobs.append(f"{arm} ordered {L} {T} {ETA} kb {DT} {steps} {seed} B_{arm}_f{f:.2f}_s{seed}")
    # longest first is not known; deal the jobs round the lists so every list holds every arm
    for i in range(nlists):
        with open(os.path.join(HERE, f"jobs_{chr(97 + i)}.txt"), "w") as fh:
            fh.write("\n".join(jobs[i::nlists]) + "\n")
    pred = dict(K_b=Kb, R0_at_K_b=R0b, dt=DT, x=x, beta_edge=beta_edge, T_KT=T_kt, L=L, eta=ETA, units=UNITS,
                seeds=SEEDS, fractions=FRACTIONS, plain_fractions=PLAIN_FRACTIONS, rows=rows, n_jobs=len(jobs),
                plain_rule_fold_T_at_this_dt=0.8823)
    json.dump(pred, open(os.path.join(HERE, "pred.json"), "w"), indent=1)
    print(f"K_b {Kb:.5f}  edge at K/T {beta_edge:.4f}  T_KT {T_kt:.4f}  jobs {len(jobs)} in {nlists} lists")
    for r in rows:
        print(f"  f {r['fraction']:.2f}  T {r['T']:.4f}  table: alignment {r['table_alignment']:.4f}  stiffness/T "
              f"{r['table_stiffness_over_T']:.3f}  r read off the state {r['r_read_predicted']:.3f}")


if __name__ == "__main__":
    main()

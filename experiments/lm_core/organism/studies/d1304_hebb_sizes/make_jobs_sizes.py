"""11.304: the Hebbian budget lattice at other sizes, for longer, on fresh seeds and from other starts. The cells
and the job lists, written BEFORE any run of this study. usage: make_jobs_sizes.py TABLE_DIR NLISTS
One budget, K 1.5 (by 11.302's scale control the budget is not a parameter of this rule), dt 0.02, eta 0.01.
Temperatures are fractions of T_KT = 1.3702, the temperature at which a FIXED lattice of side 24 at this coupling
and time step has stiffness / T = 2 / pi (the table of 11.281); the same temperatures are used at every size.
A job line: ARM START L T ETA KINIT DT STEPS SEED NAME; START file:@HERE@/parents/X.npz is a stored state."""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1281_living_diagram"))
import predict  # noqa: E402

K, DT, ETA, BASE = 1.5, 0.02, 0.01, 3000000  # BASE steps = 600 / eta time units
# (label, arm, start, L, steps, fractions, seeds)
CELLS = (
    ("L16", "hebb", "ordered", 16, BASE, (0.92, 1.00, 1.04, 1.08, 1.12), (41, 42, 43, 44)),
    ("L24", "hebb", "ordered", 24, BASE, (0.92, 1.00, 1.04, 1.08, 1.12), (41, 42, 43, 44)),
    ("L32", "hebb", "ordered", 32, BASE, (0.92, 1.00, 1.04, 1.08, 1.12), (41, 42, 43, 44)),
    ("L48", "hebb", "ordered", 48, BASE, (0.92, 1.00, 1.04, 1.08, 1.12), (41, 42, 43, 44)),
    ("L64", "hebb", "ordered", 64, BASE, (1.00, 1.04, 1.08), (41, 42, 43, 44)),
    ("L24_long8", "hebb", "ordered", 24, 8 * BASE, (1.00, 1.04, 1.08), (51, 52, 53, 54)),
    ("L48_long4", "hebb", "ordered", 48, 4 * BASE, (1.00, 1.04), (51, 52, 53, 54)),
    ("L24_rand", "hebb", "random", 24, BASE, (0.74, 0.92, 1.00, 1.04), (61, 62, 63, 64)),
    ("L48_rand", "hebb", "random", 48, BASE, (0.74, 0.92, 1.00, 1.04), (61, 62, 63, 64)),
    ("L24_cool_p31", "hebb", "file:@HERE@/parents/gathered_s31.npz", 24, BASE,
     (0.60, 0.74, 0.84, 0.92, 1.00, 1.04, 1.08, 1.20), (71, 72)),
    ("L24_cool_p32", "hebb", "file:@HERE@/parents/gathered_s32.npz", 24, BASE,
     (0.60, 0.74, 0.84, 0.92, 1.00, 1.04, 1.08, 1.20), (71, 72)),
    ("L24_coolfloor_p31", "hebbfloor", "file:@HERE@/parents/gathered_s31.npz", 24, BASE,
     (0.60, 0.74, 0.84, 0.92, 1.00, 1.04, 1.08, 1.20), (71, 72)),
    ("L24_coolfloor_p32", "hebbfloor", "file:@HERE@/parents/gathered_s32.npz", 24, BASE,
     (0.60, 0.74, 0.84, 0.92, 1.00, 1.04, 1.08, 1.20), (71, 72)),
    ("L16_static", "static", "ordered", 16, 300000, (1.00, 1.04, 1.08, 1.12), (41, 42)),
    ("L24_static", "static", "ordered", 24, 300000, (1.00, 1.04, 1.08, 1.12), (41, 42)),
    ("L32_static", "static", "ordered", 32, 300000, (1.00, 1.04, 1.08, 1.12), (41, 42)),
    ("L48_static", "static", "ordered", 48, 300000, (1.00, 1.04, 1.08, 1.12), (41, 42)),
    ("L64_static", "static", "ordered", 64, 300000, (1.00, 1.04, 1.08), (41, 42)),
)


def main():
    table_dir, nlists = sys.argv[1], int(sys.argv[2])
    cells, _ = predict.load(table_dir)
    tab = predict.Table(cells)

    def g_of(T, h=1e-3):
        up, dn = K * np.exp(h), K * np.exp(-h)
        return float((np.log(tab.get("u", up / T, up * DT)) - np.log(tab.get("u", dn / T, dn * DT))) / (2 * h))

    Te = K / brentq(lambda b: tab.get("yT", b, K * DT) - 2 / np.pi, 0.95, 1.3)
    rows, jobs = [], []
    for label, arm, start, L, steps, fractions, seeds in CELLS:
        for f in fractions:
            T = round(f * Te, 4)
            u = tab.get("u", K / T, K * DT)
            rows.append(dict(cell=label, arm=arm, start=start, L=L, steps=steps, fraction=f, T=T, seeds=list(seeds),
                             K=K, eta=ETA, T_KT=Te, g=g_of(T), table_alignment=u, r_pencil=2.0 * K / u,
                             table_stiffness_over_T_L24=tab.get("yT", K / T, K * DT)))
            for seed in seeds:
                jobs.append((steps * L * L, f"{arm} {start} {L} {T} {ETA} {K} {DT} {steps} {seed} S_{label}_f{f:.2f}_s{seed}"))
    jobs.sort(key=lambda j: -j[0])  # most work first, dealt round the lists
    for i in range(nlists):
        with open(os.path.join(HERE, f"jobs_{chr(97 + i)}.txt"), "w") as fh:
            fh.write("\n".join(j for _, j in jobs[i::nlists]) + "\n")
    json.dump(dict(K=K, dt=DT, eta=ETA, T_KT=Te, rows=rows, n_jobs=len(jobs)),
              open(os.path.join(HERE, "pred_sizes.json"), "w"), indent=1)
    work = sum(w for w, _ in jobs) / (BASE * 576)
    print(f"T_KT {Te:.4f}  jobs {len(jobs)} in {nlists} lists; work in units of one L 24 base run: {work:.1f}")
    for i in range(nlists):
        print(f"  list {chr(97 + i)}: {sum(w for w, _ in jobs[i::nlists]) / (BASE * 576):.1f}")


if __name__ == "__main__":
    main()

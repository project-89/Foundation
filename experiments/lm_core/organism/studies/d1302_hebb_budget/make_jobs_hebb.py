"""11.302: the Hebbian budget lattice. The cells, the job lists and the pencil numbers from the fixed-lattice table
(11.281), written BEFORE any run of this study. usage: make_jobs_hebb.py TABLE_DIR NLISTS
A cell is (budget K, learning rate eta, arm, fraction of that budget's own T_KT). T_KT(K) is the temperature at which
a FIXED lattice at coupling K has stiffness / T = 2 / pi, from the table at this study's time step (x = K dt).
Pencil condition: a uniform lattice under the Hebbian budget rule that learns slowly keeps a long-wavelength pattern
in its couplings from growing while g < 1, with g(K, T) = d ln u(K / T, K dt) / d ln K (the table's own
interpolation). It is 11.299's condition g < s with the Bessel factor gone, so that the cost side s is 1 at every
budget. The instrument is form_hebb.py (arms hebb and hebbfloor hold sum K^2; arm static is the fixed twin)."""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1281_living_diagram"))
import predict  # noqa: E402

L, DT, SEEDS, LEARN_TIME = 24, 0.02, (31, 32), 600.0  # a run lasts LEARN_TIME / eta time units
KB = "kb"
# (label, K or "kb", eta, arm, fractions)
CELLS = (
    ("K1.50_e0.01", 1.5, 0.01, "hebb", (0.74, 0.90, 1.00, 1.04, 1.08, 1.12, 1.20)),
    ("Kb_e0.01", KB, 0.01, "hebb", (0.92, 1.00, 1.04, 1.08, 1.12, 1.20)),
    ("K3.00_e0.01", 3.0, 0.01, "hebb", (1.00, 1.04, 1.08, 1.12, 1.20)),
    ("K1.50_e0.1", 1.5, 0.1, "hebb", (0.74, 0.90, 1.00, 1.04)),
    ("Kb_e0.1", KB, 0.1, "hebb", (0.92, 1.00, 1.04)),
    ("K3.00_e0.1", 3.0, 0.1, "hebb", (1.02, 1.06)),
    ("Kb_e0.01_floor", KB, 0.01, "hebbfloor", (1.12, 1.20)),
    ("K1.50_static", 1.5, 0.1, "static", (1.00, 1.04)),
    ("Kb_static", KB, 0.1, "static", (1.00, 1.04)),
    ("K3.00_static", 3.0, 0.1, "static", (1.00, 1.04)),
)


def main():
    table_dir, nlists = sys.argv[1], int(sys.argv[2])
    cells, _ = predict.load(table_dir)
    tab = predict.Table(cells)
    Kb = predict.form2d.k_uniform(6.0)

    def g_of(K, T, h=1e-3):
        up, dn = K * np.exp(h), K * np.exp(-h)
        return float((np.log(tab.get("u", up / T, up * DT)) - np.log(tab.get("u", dn / T, dn * DT))) / (2 * h))

    def edge(K):
        return K / brentq(lambda b: tab.get("yT", b, K * DT) - 2 / np.pi, 0.95, 1.3)

    def onset(K, Te):
        grid = np.arange(0.90, 1.30, 0.002)
        v = [g_of(K, x * Te) - 1.0 for x in grid]
        for a, b, va, vb in zip(grid[:-1], grid[1:], v[:-1], v[1:]):
            if va < 0 <= vb:
                return float(brentq(lambda x: g_of(K, x * Te) - 1.0, a, b))
        return None

    rows, jobs = [], []
    for label, k, eta, arm, fractions in CELLS:
        K = Kb if k == KB else float(k)
        Te = edge(K)
        steps = 300000 if arm == "static" else int(round(LEARN_TIME / eta / DT))
        for f in fractions:
            T = round(f * Te, 4)
            u = tab.get("u", K / T, K * DT)
            rows.append(dict(cell=label, K=K, kinit=str(k), eta=eta, arm=arm, fraction=f, T=T, steps=steps,
                             T_KT=Te, g=g_of(K, T), pencil_onset_fraction=onset(K, Te), table_alignment=u,
                             table_stiffness_over_T=tab.get("yT", K / T, K * DT), r_pencil=2.0 * K / u,
                             rate_over_K2=eta / K ** 2))
            for seed in SEEDS:
                jobs.append((steps, f"{arm} ordered {L} {T} {eta} {k} {DT} {steps} {seed} H_{label}_f{f:.2f}_s{seed}"))
    jobs.sort(key=lambda j: -j[0])  # longest first, dealt round the lists
    for i in range(nlists):
        with open(os.path.join(HERE, f"jobs_{chr(97 + i)}.txt"), "w") as fh:
            fh.write("\n".join(j for _, j in jobs[i::nlists]) + "\n")
    json.dump(dict(K_b=Kb, dt=DT, L=L, seeds=SEEDS, learn_time=LEARN_TIME, rows=rows, n_jobs=len(jobs)),
              open(os.path.join(HERE, "pred_hebb.json"), "w"), indent=1)
    print(f"K_b {Kb:.5f}  jobs {len(jobs)} in {nlists} lists; steps in all {sum(s for s, _ in jobs):,}")
    for r in rows:
        print(f"  {r['cell']:15s} f {r['fraction']:.2f}  T {r['T']:.4f}  T_KT {r['T_KT']:.4f}  g {r['g']:.3f}  "
              f"pencil onset {r['pencil_onset_fraction']:.3f}  2K/u {r['r_pencil']:.3f}  eta/K^2 {r['rate_over_K2']:.4f}  "
              f"steps {r['steps']:,}")


if __name__ == "__main__":
    main()

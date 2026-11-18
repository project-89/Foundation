"""11.300: where a budget lattice begins to gather. The cells, the job lists and the pencil numbers from the
fixed-lattice table (11.281), written BEFORE any run of this study. usage: make_jobs_onset.py TABLE_DIR NLISTS
A cell is (budget K, learning rate eta, fraction of that budget's own T_KT). T_KT(K) is the temperature at which a
FIXED lattice at coupling K has stiffness / T = 2 / pi, from the table at this study's time step (x = K dt).
Pencil condition (11.299, post hoc there, a prediction here): a uniform budget lattice that learns slowly keeps a
long-wavelength pattern in its couplings from growing while g < s, with
  g(K, T) = d ln u(K / T, K dt) / d ln K   (the table's own interpolation),   s(K) = 1 - K R0'(K) / R0(K).
The instrument is 11.295's form_budget.py, unchanged (arm budget holds sum K^2; arm static is the fixed twin)."""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import ive

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1281_living_diagram"))
import predict  # noqa: E402

L, DT, SEEDS, LEARN_TIME = 24, 0.02, (31, 32), 600.0  # a run lasts LEARN_TIME / eta time units
KB = "kb"
# (label, K or "kb", eta, arm, fractions)
CELLS = (
    ("K1.50_e0.1", 1.5, 0.1, "budget", (0.60, 0.68, 0.74, 0.80, 0.86, 0.92)),
    ("Kb_e0.1", KB, 0.1, "budget", (0.88, 0.90)),
    ("K3.00_e0.1", 3.0, 0.1, "budget", (0.85, 0.90, 0.94, 0.98, 1.02, 1.06)),
    ("Kb_e0.03", KB, 0.03, "budget", (0.88, 0.92, 0.96)),
    ("Kb_e0.01", KB, 0.01, "budget", (0.88, 0.92, 0.96, 1.00)),
    ("K3.00_e0.01", 3.0, 0.01, "budget", (0.94, 0.98, 1.00, 1.02, 1.06)),
    ("K1.50_e0.01", 1.5, 0.01, "budget", (0.74, 0.80, 0.90)),
    ("K3.00_static", 3.0, 0.1, "static", (0.98, 1.00, 1.02)),
)


def R0(K):
    return float(ive(1, K) / ive(0, K))


def s_of(K):
    r = R0(K)
    return 1.0 - K * (1.0 - r / K - r * r) / r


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
        grid = np.arange(0.30, 1.60, 0.005)
        v = [g_of(K, x * Te) - s_of(K) for x in grid]
        for a, b, va, vb in zip(grid[:-1], grid[1:], v[:-1], v[1:]):
            if va < 0 <= vb:
                return float(brentq(lambda x: g_of(K, x * Te) - s_of(K), a, b))
        return None

    rows, jobs = [], []
    for label, k, eta, arm, fractions in CELLS:
        K = Kb if k == KB else float(k)
        Te = edge(K)
        steps = 300000 if arm == "static" else int(round(LEARN_TIME / eta / DT))
        for f in fractions:
            T = round(f * Te, 4)
            rows.append(dict(cell=label, K=K, kinit=str(k), eta=eta, arm=arm, fraction=f, T=T, steps=steps,
                             T_KT=Te, s=s_of(K), g=g_of(K, T), g_over_s=g_of(K, T) / s_of(K),
                             pencil_onset_fraction=onset(K, Te),
                             table_alignment=tab.get("u", K / T, K * DT),
                             table_stiffness_over_T=tab.get("yT", K / T, K * DT)))
            for seed in SEEDS:
                jobs.append((steps, f"{arm} ordered {L} {T} {eta} {k} {DT} {steps} {seed} O_{label}_f{f:.2f}_s{seed}"))
    jobs.sort(key=lambda j: -j[0])  # longest first, dealt round the lists
    for i in range(nlists):
        with open(os.path.join(HERE, f"jobs_{chr(97 + i)}.txt"), "w") as fh:
            fh.write("\n".join(j for _, j in jobs[i::nlists]) + "\n")
    json.dump(dict(K_b=Kb, dt=DT, L=L, seeds=SEEDS, learn_time=LEARN_TIME, rows=rows, n_jobs=len(jobs)),
              open(os.path.join(HERE, "pred_onset.json"), "w"), indent=1)
    print(f"K_b {Kb:.5f}  jobs {len(jobs)} in {nlists} lists; steps in all {sum(s for s, _ in jobs):,}")
    for r in rows:
        on = r["pencil_onset_fraction"]
        print(f"  {r['cell']:13s} f {r['fraction']:.2f}  T {r['T']:.4f}  T_KT {r['T_KT']:.4f}  s {r['s']:.3f}  g {r['g']:.3f}  "
              f"g/s {r['g_over_s']:.2f}  pencil onset {on:.3f}  steps {r['steps']:,}")


if __name__ == "__main__":
    main()

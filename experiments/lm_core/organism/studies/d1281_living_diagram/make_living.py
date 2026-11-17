"""11.282: the living runs and their predictions, written from the fixed-lattice table alone, before any living run.

usage: make_living.py TABLE_DIR OUT_DIR R [R ...]     writes OUT_DIR/pred.json, jobs_living_a.txt, jobs_living_b.txt
For each r: the time step (0.02 for r <= 8, 0.01 to r = 16, 0.005 above), the fold, the KT edge on the living branch if there is one,
and a list of runs at fixed fractions of the fold temperature (and round the edge), each with what the table says:
the coupling K, the alignment, the stiffness over T, the winding count, and a band for K from moving the table's
alignment by +-DU (the table's own uncertainty, set in 11.282 from its controls)."""
import json
import os
import sys

import predict
from predict import form2d

DU = float(os.environ.get("TABLE_DU", "0.003"))
ETA, L = 0.1, 24
FRACS = [(0.50, (11,)), (0.80, (11,)), (0.90, (11,)), (0.95, (11, 12)), (0.98, (11, 12)), (1.03, (11, 12)), (1.08, (11, 12))]


def band(tab, r, dt, T):
    """K of the living root with the table's alignment moved by -DU and +DU (None = no root)."""
    out = []
    for du in (-DU, +DU):
        orig = tab.get
        tab.get = lambda k, b, x, orig=orig, du=du: orig(k, b, x) + (du if k == "u" else 0.0)
        try:
            out.append(predict.branch(tab, r, dt, T)[0])
        finally:
            tab.get = orig
    return out


def main():
    table_dir, out_dir = sys.argv[1], sys.argv[2]
    cells, _ = predict.load(table_dir)
    tab = predict.Table(cells)
    pred, jobs = {}, []
    for r in map(float, sys.argv[3:]):
        dt = 0.02 if r <= 8 else (0.01 if r <= 16 else 0.005)
        units = 6000 if r <= 16 else 3000
        fd = predict.fold(tab, r, dt)
        kt = predict.kt_edge(tab, r, dt, fd["T"])
        temps = [(f"f{f:.2f}", f * fd["T"], seeds) for f, seeds in FRACS]
        if kt is not None and kt["T"] < 0.97 * fd["T"]:
            temps += [("e0.96", 0.96 * kt["T"], (11, 12)), ("e1.04", 1.04 * kt["T"], (11, 12)),
                      ("window", 0.5 * (kt["T"] + fd["T"]), (11, 12))]
        pr = dict(r=r, dt=dt, units=units, K_b=form2d.k_uniform(r), fold=fd, kt_edge=kt, runs=[])
        for tag, T, seeds in sorted(temps, key=lambda q: q[1]):
            T = round(T, 4)
            s = predict.state(tab, r, dt, T)
            lo, hi = band(tab, r, dt, T)
            call = "alive" if lo is not None else ("dead" if hi is None else "open")
            for seed in seeds:
                name = f"V_r{r:g}_{tag}_T{T}_s{seed}"
                pr["runs"].append(dict(name=name, tag=tag, T=T, seed=seed, call=call, state=s, K_lo=lo, K_hi=hi))
                jobs.append(f"{r:g} living ordered {L} {T} {ETA} kb {dt} {int(round(units / dt))} {seed} {name}")
        pred[f"{r:g}"] = pr
        print(f"r {r:g} dt {dt}: fold T {fd['T']:.4f} K {fd['K']:.3f} K/T {fd['beta']:.3f} stiff/T {fd['yT']:.3f}; KT edge "
              + (f"T {kt['T']:.4f}" if kt else "none") + f"; {len(pr['runs'])} runs: "
              + " ".join(f"{q['tag']}:{q['call']}" for q in pr["runs"] if q["seed"] == 11))
    os.makedirs(out_dir, exist_ok=True)
    json.dump(dict(DU=DU, eta=ETA, L=L, pred=pred), open(os.path.join(out_dir, "pred.json"), "w"), indent=1)
    # longest jobs first, dealt alternately to two lists
    jobs.sort(key=lambda j: -int(j.split()[8]))
    open(os.path.join(out_dir, "jobs_living_a.txt"), "w").write("\n".join(jobs[0::2]) + "\n")
    open(os.path.join(out_dir, "jobs_living_b.txt"), "w").write("\n".join(jobs[1::2]) + "\n")
    print(len(jobs), "living runs")


if __name__ == "__main__":
    main()

"""11.282 addendum: how long a lattice above its fold takes to die, from the fixed-lattice table alone.
Slow couplings see the fixed lattice's alignment at their own K (11.281), so a uniform lattice follows
    dK/dt = eta R0(K) [ u(K/T, K dt) - g(K) ],   g(K) = 2K / (r R0(K)),   from K_b at t = 0.
Below the table (K/T < 0.4) the alignment is the high-temperature series beta/2 + 3 beta^3/16.
usage: predict_deaths.py TABLE_DIR PRED.json OUT.json"""
import json
import sys

import numpy as np

import predict
from predict import form2d


def death_time(tab, r, dt, T, eta, t_max=20000.0, h=0.05):
    K, t, path = form2d.k_uniform(r), 0.0, []
    t_fold = None
    while t < t_max and K > 1e-6:
        b = K / T
        u = tab.get("u", b, K * dt) if b >= tab.betas[0] else b / 2 + 3 * b ** 3 / 16
        K += h * eta * float(form2d.R0_cf(K)) * (u - predict.g(K, r))
        t += h
        if len(path) < 4000 and abs(t / 15 - round(t / 15)) < h / 30:
            path.append((round(t, 1), K))
    return (t if K <= 1e-6 else None), path


def main():
    cells, _ = predict.load(sys.argv[1])
    tab = predict.Table(cells)
    pj = json.load(open(sys.argv[2]))
    out = {}
    for rk, pr in pj["pred"].items():
        for q in pr["runs"]:
            if q["call"] == "alive" or q["seed"] != 11:
                continue
            td, path = death_time(tab, pr["r"], pr["dt"], q["T"], pj["eta"])
            half = next((t for t, K in path if K < pr["fold"]["K"]), None)
            out[f"{rk}_{q['tag']}"] = dict(T=q["T"], death=td, passes_fold_K=half)
            print(f"r {rk} {q['tag']} T {q['T']}: K passes the fold's K at t {half}, dead (K < 1e-6) at t "
                  + (f"{td:.0f}" if td else "not within 20,000"))
    json.dump(out, open(sys.argv[3], "w"), indent=1)


if __name__ == "__main__":
    main()

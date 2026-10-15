#!/usr/bin/env python3
"""Meter v2 certification (criteria frozen in PREREG.md before the registered run). The registered seed block is
BASE = 20260929; dev runs used blocks 1000 and 1001 (CERT_BASE env) and are disjoint from it. Ensembles use S = 256
settles (the MIN_SETTLES floor is 128). Writes certification.json with per-criterion flags; CERTIFIED = all pass.
  C1 nulls: gas and sync ensembles -> NPD_ms = 0 in >= 19/20 draws each.
  C2 kinematic planted depth D = 1, 2, 3 -> NPD_ms = D in >= 18/20 seeds each.
  C3 dynamical planted D = 1, 2 -> NPD_ms = D in >= 16/20 seeds each (D = 3 reported, not gated).
  C4 representation invariance: two modules of m nodes (m = 2, 8, 32) -> 1, and m = 1 -> 0, in 5/5 seeds each.
  C5 declared semantics: one coherent module amid independent units -> 1 in >= 19/20 draws.
  C6 B_fb_v2 (lazy): never below canon/2 on 300 random graphs; equal to canon/2 (|diff| < 1e-9) on 100 modular graphs;
     on the bipartite K4,4, 8-cycle C8 and path P8 (canon 0) it equals the analytic half-normalized-Fiedler values
     1/2, (1 - cos(pi/4))/2 and (1 - cos(pi/7))/2 to 1e-6.
  C7 canon defect documented: canon NPD reads 2 on two static synced cliques (m = 2 and 6) at an 85 degree lag and 1
     on two single nodes (the representation dependence), while NPD_ms reads the same (1) for both clique sizes."""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(1, os.path.join(HERE, "..", "nursery_gate_v0", "v03"))
import canon_metrics as canon  # noqa: E402
from meter_v2 import npd_ms, compute_B_fb_v2, MIN_SETTLES  # noqa: E402
import beds  # noqa: E402

S = 256
assert S >= MIN_SETTLES
BASE = int(os.environ.get("CERT_BASE", "20260929"))


def _np(o):
    return o.item() if hasattr(o, "item") else str(o)


def rng(*k):
    return np.random.default_rng([BASE, *k])


def main(out):
    res = {}
    d = {D: [npd_ms(beds.kin(D, rng(1, i, j), S))[0] for j in range(20)] for i, D in enumerate(["gas", "sync"])}
    res["C1_nulls"] = {"depths": d, "pass": all(sum(x == 0 for x in v) >= 19 for v in d.values())}
    d = {D: [npd_ms(beds.kin(D, rng(2, D, j), S))[0] for j in range(20)] for D in (1, 2, 3)}
    res["C2_kinematic"] = {"depths": d, "pass": all(sum(x == D for x in v) >= 18 for D, v in d.items())}
    d = {D: [npd_ms(beds.dyn(D, rng(3, D, j), S))[0] for j in range(20)] for D in (1, 2, 3)}
    res["C3_dynamical"] = {"depths": d, "pass": all(sum(x == D for x in d[D]) >= 16 for D in (1, 2)),
                           "D3_exact": int(sum(x == 3 for x in d[3]))}
    inv = {}
    for m in (1, 2, 8, 32):
        vals = []
        for j in range(5):
            r = rng(4, m, j); th = r.normal(0, 0.2, (S, 2 * m)) + r.uniform(-np.pi, np.pi, (S, 1))
            th[:, m:] += r.normal(0, 1.0, (S, 1)); vals.append(npd_ms(th)[0])
        inv[m] = vals
    res["C4_invariance"] = {"depths": inv, "pass": inv[1] == [0] * 5 and all(inv[m] == [1] * 5 for m in (2, 8, 32))}
    v = [npd_ms(beds.core_gas(rng(5, j), S))[0] for j in range(20)]
    res["C5_core_gas"] = {"depths": v, "pass": sum(x == 1 for x in v) >= 19}
    g, below, modular_eq = rng(6), 0, 0
    for _ in range(300):
        n = int(g.integers(4, 40)); K = g.random((n, n)) * (g.random((n, n)) < g.uniform(0.1, 1)); K = (K + K.T) / 2
        np.fill_diagonal(K, 0); a = np.ones(n)
        below += compute_B_fb_v2(K, K > 0, a, soft_activation=canon.soft_activation) + 1e-9 < 0.5 * canon.compute_B_fb(K, K > 0, a)
    for _ in range(100):
        nm, m = int(g.integers(3, 9)), int(g.integers(6, 17)); lab = np.arange(nm * m) // m
        P = np.where(lab[:, None] == lab[None, :], 0.8, 0.03)
        K = g.random(P.shape) * (g.random(P.shape) < P); K = (K + K.T) / 2; np.fill_diagonal(K, 0); a = np.ones(len(K))
        modular_eq += abs(compute_B_fb_v2(K, K > 0, a, soft_activation=canon.soft_activation) - 0.5 * canon.compute_B_fb(K, K > 0, a)) < 1e-9
    k44 = np.block([[np.zeros((4, 4)), np.ones((4, 4))], [np.ones((4, 4)), np.zeros((4, 4))]])
    c8 = np.roll(np.eye(8), 1, 1) + np.roll(np.eye(8), -1, 1); p8 = np.diag(np.ones(7), 1) + np.diag(np.ones(7), -1)
    bip = {nm: (compute_B_fb_v2(W, W > 0, np.ones(8), soft_activation=canon.soft_activation), canon.compute_B_fb(W, W > 0, np.ones(8)))
           for nm, W in (("K44", k44), ("C8", c8), ("P8", p8))}
    res["C6_bfb"] = {"random_below_half_canon": int(below), "modular_equal_half_canon": int(modular_eq),
                     "bipartite_v2_canon": {k: [round(x, 4), round(y, 4)] for k, (x, y) in bip.items()},
                     "pass": below == 0 and modular_eq == 100 and abs(bip["K44"][0] - 0.5) < 1e-6
                     and abs(bip["C8"][0] - (1 - np.cos(np.pi / 4)) / 2) < 1e-6 and abs(bip["P8"][0] - (1 - np.cos(np.pi / 7)) / 2) < 1e-6}
    cd = {}
    for m in (1, 2, 6):
        n = 2 * m; base = np.r_[np.zeros(m), np.full(m, np.deg2rad(85))]
        ens = base + rng(7, m).normal(0, 0.05, (S, n)) + rng(8, m).uniform(-np.pi, np.pi, (S, 1))
        ens[:, m:] += rng(9, m).normal(0, 1.0, (S, 1))            # the two modules keep their identity but drift
        cd[m] = {"canon_static": int(canon.compute_NPD_canon(base, np.ones(n), ~np.eye(n, dtype=bool))[0]),
                 "npd_ms": npd_ms(ens)[0]}
    res["C7_canon_defect"] = {"readings": cd, "pass": cd[2]["canon_static"] == 2 and cd[6]["canon_static"] == 2
                              and cd[1]["canon_static"] == 1 and cd[2]["npd_ms"] == cd[6]["npd_ms"] == 1}
    res["CERTIFIED"] = bool(all(v["pass"] for k, v in res.items() if k.startswith("C")))
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in res.items()}, indent=1, default=_np), flush=True)
    if out:
        json.dump(res, open(out, "w"), indent=1, default=_np)
    return res


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "")

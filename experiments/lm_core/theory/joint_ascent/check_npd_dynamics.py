#!/usr/bin/env python3
"""What sustains nested PLM depth (canon NPD, Def 1.7) under the joint flow? Theory scratch; creditless.

Canon NPD (vendored v05/canon_metrics.compute_NPD_canon, tau_PLM = R0(K_BKT) = 0.303, tau_PAS = 0.5) reads only the
graph adjacency and the instantaneous phases: depth >= 1 needs >= 2 phase-coherent clusters AND global PAS >= 0.5.
Graph: two 6-node cliques joined by 2 bridge edges (n = 12). Joint flow: Kuramoto + spine bulk A_K (eta 0.5, r 6.92),
RK4/Euler-Maruyama dt 0.01, 40 time units, 8 seeds per scenario.
  A deterministic, identical frequencies (the regime of JointCoherenceAscent.lean)
  B heterogeneous frequencies: module 1 at +w, module 2 at -w (w = 0.6)
  C thermal noise, identical frequencies (Langevin, temperature T = 0.6)
Reported per scenario: time fraction with NPD >= 1, final NPD, and the number of NPD down-jumps occurring while the free
capital C = sum k cos - sum U rose over the same step (each such event breaks monotonicity of C + beta*NPD for EVERY
beta > 0 exceeding the step's capital gain).
"""
import os, sys
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "nursery_gate_v0", "v05"))
from canon_metrics import compute_NPD_canon  # noqa: E402

R0 = lambda k: i1e(k) / i0e(k)
n = 12
adj = np.zeros((n, n), bool)
for blk in (range(0, 6), range(6, 12)):
    for i in blk:
        for j in blk:
            if i != j:
                adj[i, j] = True
for i, j in ((0, 6), (3, 9)):
    adj[i, j] = adj[j, i] = True
E = np.array([(i, j) for i in range(n) for j in range(i + 1, n) if adj[i, j]])
ETA, R = 0.5, 6.92
_ucache = {}


def U(k):
    key = round(float(k), 4)
    if key not in _ucache:
        _ucache[key] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(key, 1e-6))[0]
    return _ucache[key]


def capital(th, k):
    return np.sum(k * np.cos(th[E[:, 0]] - th[E[:, 1]])) - sum(U(x) for x in k)


def drift(th, k, w):
    d = th[E[:, 0]] - th[E[:, 1]]
    s = k * np.sin(d)
    dth = w.copy()
    np.add.at(dth, E[:, 0], -s)
    np.add.at(dth, E[:, 1], s)
    dk = ETA * (R0(k) * np.cos(d) - 2 * k / R)
    return dth, dk


def run(seed, scenario):
    rng = np.random.default_rng(seed)
    th = rng.uniform(-np.pi, np.pi, n)
    k = rng.uniform(0.3, 2.0, len(E))
    w = np.zeros(n)
    if scenario == "B":
        w[:6], w[6:] = 0.6, -0.6
    T = 0.6 if scenario == "C" else 0.0
    dt, steps = 0.01, 4000
    npd_prev, cap_prev = None, None
    frac, downs_while_rising = 0, 0
    ones = np.ones(n)
    for s in range(steps):
        if s % 10 == 0:
            npd = compute_NPD_canon(th, ones, adj)[0]
            cap = capital(th, k)
            frac += npd >= 1
            if npd_prev is not None and npd < npd_prev and cap > cap_prev:
                downs_while_rising += 1
            npd_prev, cap_prev = npd, cap
        if T > 0:
            dth, dk = drift(th, k, w)
            th = th + dt * dth + np.sqrt(2 * T * dt) * rng.standard_normal(n)
            k = k + dt * dk
        else:
            f = lambda th, k: drift(th, k, w)
            a1 = f(th, k); a2 = f(th + dt / 2 * a1[0], k + dt / 2 * a1[1])
            a3 = f(th + dt / 2 * a2[0], k + dt / 2 * a2[1]); a4 = f(th + dt * a3[0], k + dt * a3[1])
            th = th + dt / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0])
            k = k + dt / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
    return frac / (steps // 10), npd_prev, downs_while_rising, k[[np.where((E == (0, 6)).all(1))[0][0], np.where((E == (3, 9)).all(1))[0][0]]].mean(), k.min()


for sc, label in (("A", "deterministic, identical w"), ("B", "heterogeneous w (+-0.6 by module)"), ("C", "thermal noise T=0.6")):
    res = [run(sd, sc) for sd in range(8)]
    fr = np.array([r[0] for r in res]); fin = [r[1] for r in res]; dw = [r[2] for r in res]
    print(f"{sc} {label}: time frac NPD>=1 mean {fr.mean():.3f} (per seed {np.round(fr, 2).tolist()}); final NPD {fin}; "
          f"NPD down-jumps while capital rose {dw} (total {sum(dw)}); mean bridge k {np.mean([r[3] for r in res]):.3f}; "
          f"min k {min(r[4] for r in res):.3f}")

# Instrument check: NPD on constructed static states (no dynamics). Two internally synchronized modules at a lag;
# module size 1 vs 6; connected by bridges or not.
print("\nInstrument check (static states):")
for size in (1, 2, 6):
    m = 2 * size
    a = np.zeros((m, m), bool)
    for blk in (range(0, size), range(size, m)):
        for i in blk:
            for j in blk:
                if i != j:
                    a[i, j] = True
    a[0, size] = a[size, 0] = True
    for lag in (30, 85, 150):
        th = np.r_[np.zeros(size), np.full(size, np.radians(lag))]
        print(f"  two synced modules of size {size}, lag {lag:3d} deg: NPD = {compute_NPD_canon(th, np.ones(m), a)[0]}")

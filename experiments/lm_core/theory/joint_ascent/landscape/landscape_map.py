#!/usr/bin/env python3
"""Landscape map of the joint functional G = -sum k cos dphi + sum U(k) (Kuramoto, identical w, + spine bulk CLR).

For modular graphs, run the deterministic joint flow from many random initial conditions, classify the end states
(surviving-bond components M, synchrony inside components, frozen inter-module lags), and compute the Jacobian of the
flow at each end state (near-zero modes = gauge + neutral torus directions). Tests the prediction: a pruned bridge is
stable iff cos(lag) < 4/r (lag > arccos(4/r) = 54.7 deg at r = 6.92), so the equilibrium torus T^(M-1) is attracting
only on a band.
"""
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

R0 = lambda k: i1e(k) / i0e(k)
ETA, R = 0.5, 6.92


def graph(sizes, bridges):
    n = sum(sizes); off = np.cumsum([0] + sizes[:-1]); E = []
    for m, s in enumerate(sizes):
        for a in range(s):
            for b in range(a + 1, s):
                E.append((off[m] + a, off[m] + b))
    for (m1, a), (m2, b) in bridges:
        E.append((off[m1] + a, off[m2] + b))
    mod = np.concatenate([[m] * s for m, s in enumerate(sizes)])
    return n, np.array(E), mod


def field(th, k, E):
    d = th[..., E[:, 0]] - th[..., E[:, 1]]
    s = k * np.sin(d)
    dth = np.zeros_like(th)
    np.add.at(dth.T, E[:, 0], -s.T); np.add.at(dth.T, E[:, 1], s.T)
    dk = ETA * (R0(np.maximum(k, 1e-12)) * np.cos(d) - 2 * k / R)
    return dth, dk


def run(n, E, B, T=400.0, dt=0.05, seed=0):
    rng = np.random.default_rng(seed)
    th = rng.uniform(-np.pi, np.pi, (B, n)); k = rng.uniform(0.3, 2.0, (B, len(E)))
    for _ in range(int(T / dt)):
        a1 = field(th, k, E); a2 = field(th + dt / 2 * a1[0], k + dt / 2 * a1[1], E)
        a3 = field(th + dt / 2 * a2[0], k + dt / 2 * a2[1], E); a4 = field(th + dt * a3[0], k + dt * a3[1], E)
        th = th + dt / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]); k = k + dt / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
    return th, k


_U = {}
def U(kv):
    key = round(float(kv), 5)
    if key not in _U:
        _U[key] = quad(lambda s: 2 * s / (R * R0(s)), 1.0, max(key, 1e-9))[0]
    return _U[key]


def capital(th, k, E):
    return float(np.sum(k * np.cos(th[E[:, 0]] - th[E[:, 1]])) - sum(U(x) for x in k))


def jac_eigs(th, k, E, h=1e-6):
    x0 = np.concatenate([th, k]); n = len(th)
    def f(x):
        a, b = field(x[:n], x[n:], E); return np.concatenate([a, b])
    J = np.zeros((len(x0), len(x0)))
    for j in range(len(x0)):
        e = np.zeros_like(x0); e[j] = h; J[:, j] = (f(x0 + e) - f(x0 - e)) / (2 * h)
    return np.sort(np.linalg.eigvals(J).real)[::-1]


def components(n, E, alive):
    parent = list(range(n))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for (a, b), ok in zip(E, alive):
        if ok: parent[find(a)] = find(b)
    return len({find(i) for i in range(n)})


def study(name, sizes, bridges, B=160):
    n, E, mod = graph(sizes, bridges)
    th, k = run(n, E, B)
    print(f"\n=== {name}: n={n}, bonds={len(E)}, modules={len(sizes)}, r={R}, arccos(4/r)={np.degrees(np.arccos(4 / R)):.1f} deg")
    cls = {}
    bridge_idx = np.array([i for i, (a, b) in enumerate(E) if mod[a] != mod[b]])
    for b in range(B):
        alive = k[b] > 0.05
        M = components(n, E, alive)
        intra_sync = all(np.cos(th[b, a] - th[b, c]) > 0.99 for (a, c), ok in zip(E, alive) if ok and mod[a] == mod[c])
        dth, dk = field(th[b], k[b], E)
        resid = float(np.sqrt(np.sum(dth ** 2) + np.sum(dk ** 2)))
        lags = [np.degrees(abs(np.angle(np.exp(1j * (th[b, E[i, 0]] - th[b, E[i, 1]]))))) for i in bridge_idx if not alive[i]]
        key = (M, intra_sync)
        cls.setdefault(key, []).append((b, capital(th[b], k[b], E), resid, lags))
    for key, rows in sorted(cls.items()):
        caps = [r[1] for r in rows]; res = max(r[2] for r in rows)
        lag = [l for r in rows for l in r[3]]
        b0 = rows[0][0]; ev = jac_eigs(th[b0], k[b0], E)
        near0 = int(np.sum(np.abs(ev) < 5e-3)); pos = int(np.sum(ev > 5e-3))
        print(f"  components M={key[0]} intra-sync={key[1]}: {len(rows)}/{B} runs; capital {np.mean(caps):.3f} (range {min(caps):.3f}..{max(caps):.3f}); max residual {res:.1e}")
        print(f"    Jacobian at a representative: near-zero modes {near0} (expect 1 gauge + {key[0]-1} torus), unstable {pos}, top eigs {np.round(ev[:4], 4).tolist()}")
        if lag:
            print(f"    frozen lags across pruned bridges (deg): min {min(lag):.1f}, median {np.median(lag):.1f}, max {max(lag):.1f}; fraction > {np.degrees(np.arccos(4 / R)):.1f}: {np.mean(np.array(lag) > np.degrees(np.arccos(4 / R))):.2f}; in NPD window 72-120: {np.mean((np.array(lag) > 72) & (np.array(lag) < 120)):.2f}")


if __name__ == "__main__":
    study("two 6-cliques, 2 bridges", [6, 6], [((0, 0), (1, 0)), ((0, 3), (1, 3))])
    study("three 4-cliques in a ring, 1 bridge each", [4, 4, 4], [((0, 0), (1, 0)), ((1, 2), (2, 2)), ((2, 1), (0, 1))])

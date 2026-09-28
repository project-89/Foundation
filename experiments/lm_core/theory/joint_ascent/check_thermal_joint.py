#!/usr/bin/env python3
"""Numerical companion to ThermalJointCoherenceAscent.lean (not a registered Work).

Finite noisy Kuramoto: 3 oscillators on a triangle, 6-point phase grid (216 configurations), full-support Boltzmann
rates (unit attempts, destination weight exp(A_k(y)/T)) at the CURRENT couplings; bulk CLR on the ensemble alignment
k' = eta [R0(k) <cos> - 2k/r]. Checks along RK4 trajectories: (a) thermal capital <A>+T S - sum U is non-decreasing;
(b) its finite-difference rate matches T*sigma + sum eta R0 (U' - <c>)^2; (c) couplings stay positive;
(d) capital <= T log Z - sum U (Gibbs bound).
"""
import itertools, numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

R0 = lambda k: i1e(k) / i0e(k)
EDGES = [(0, 1), (1, 2), (0, 2)]
G = 6
TH = 2 * np.pi * np.arange(G) / G
CONF = np.array(list(itertools.product(range(G), repeat=3)))
C = np.stack([np.cos(TH[CONF[:, a]] - TH[CONF[:, b]]) for a, b in EDGES], 1)   # (216, 3)


def U(k, r):
    return quad(lambda s: 2 * s / (r * R0(s)), 1.0, k)[0]


def rates(k, T):
    A = C @ k
    w = np.exp((A - A.max()) / T)            # destination weight; common factor cancels in DB, rescales time only
    Q = np.tile(w, (len(A), 1)); np.fill_diagonal(Q, 0.0)
    return Q


def vel(q, k, T, eta, r):
    Q = rates(k, T)
    dq = q @ Q - q * Q.sum(1)
    c = q @ C
    dk = eta * (R0(k) * c - 2 * k / r)
    return dq, dk


def capital(q, k, T, r):
    return q @ (C @ k) - T * np.sum(q * np.log(q)) - sum(U(x, r) for x in k)


def sigma(q, k, T):
    Q = rates(k, T); a = q[:, None] * Q
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (a - a.T) * (np.log(a) - np.log(a.T))
    return 0.5 * np.nansum(s)


def predicted(q, k, T, eta, r):
    c = q @ C
    return T * sigma(q, k, T) + np.sum(eta * R0(k) * (2 * k / (r * R0(k)) - c) ** 2)


rng = np.random.default_rng(7)
worst_drop, worst_rel, kmin, gibbs_ok = 0.0, 0.0, np.inf, True
for trial in range(6):
    T, eta, r = [(0.3, 0.5, 4.0), (1.0, 0.5, 4.0), (0.5, 1.0, 2.0), (2.0, 0.3, 8.0), (0.7, 0.8, 3.0), (1.5, 1.0, 6.0)][trial]
    q = rng.dirichlet(np.ones(len(CONF))) + 1e-6; q /= q.sum(); k = rng.uniform(0.2, 3.0, 3)
    dt, prev = 2e-3, None
    for step in range(1500):
        # finite-difference check at a few points
        if step % 300 == 0:
            h = 1e-5
            dq, dk = vel(q, k, T, eta, r)
            fd = (capital(q + h * dq, k + h * dk, T, r) - capital(q - h * dq, k - h * dk, T, r)) / (2 * h)
            pr = predicted(q, k, T, eta, r)
            worst_rel = max(worst_rel, abs(fd - pr) / max(1e-9, abs(pr)))
        cap = capital(q, k, T, r)
        assert np.isfinite(cap) and q.min() > 0, (trial, step, q.min())
        A = C @ k; logZ = np.log(np.sum(np.exp((A - A.max()) / T))) + A.max() / T
        gibbs_ok &= cap <= T * logZ - sum(U(x, r) for x in k) + 1e-9
        if prev is not None:
            worst_drop = max(worst_drop, prev - cap)
        prev = cap
        # RK4 on the joint flow (dt small against the rate scale set by max weight 1)
        def f(q, k):
            return vel(q, k, T, eta, r)
        a1 = f(q, k); a2 = f(q + dt / 2 * a1[0], k + dt / 2 * a1[1])
        a3 = f(q + dt / 2 * a2[0], k + dt / 2 * a2[1]); a4 = f(q + dt * a3[0], k + dt * a3[1])
        q = q + dt / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]); k = k + dt / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        kmin = min(kmin, k.min())
    print(f"trial {trial} T={T} eta={eta} r={r}: final k={np.round(k,3)} <c>={np.round(q @ C,3)} capital={capital(q,k,T,r):.4f}")
print(f"max capital drop between steps: {worst_drop:.2e} (should be <= ~0)")
print(f"max relative mismatch finite-diff vs T*sigma + sum eta R0 (U'-<c>)^2: {worst_rel:.2e}")
print(f"min coupling along trajectories: {kmin:.4f}; Gibbs bound held: {gibbs_ok}")

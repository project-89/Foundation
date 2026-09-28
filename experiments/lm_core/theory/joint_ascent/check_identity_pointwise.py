#!/usr/bin/env python3
"""Pointwise check of the joint dissipation identity dG/dt = -|grad_phi H|^2 - eta sum R0(K)(U'(K) - c)^2 at random
states (directional derivative of G along the joint vector field by central differences, h = 1e-6); also random K
including tiny K, random r, eta, graphs."""
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad
R0 = lambda k: i1e(k) / i0e(k)
def U(k, r):
    return sum(quad(lambda s: 2.0 * s / (r * R0(max(s, 1e-300))), 0.0, float(x), epsabs=1e-13, epsrel=1e-13)[0] for x in np.atleast_1d(k))
worst = 0.0
rng = np.random.default_rng(7)
for trial in range(200):
    n = int(rng.integers(3, 9)); r = float(rng.uniform(2, 12)); eta = float(rng.uniform(0.1, 2))
    A = np.triu(rng.random((n, n)) < 0.7, 1); I, J = np.nonzero(A)
    if I.size == 0: continue
    K = rng.uniform(1e-3, 4.0, I.size); phi = rng.uniform(-np.pi, np.pi, n)
    d = phi[J] - phi[I]
    f = np.zeros(n); np.add.at(f, I, K * np.sin(d)); np.add.at(f, J, -K * np.sin(d))
    dK = eta * (R0(K) * np.cos(d) - 2 * K / r)
    G = lambda p, k: -np.sum(k * np.cos(p[J] - p[I])) + U(k, r)
    h = 1e-6
    fd = (G(phi + h * f, K + h * dK) - G(phi - h * f, K - h * dK)) / (2 * h)
    pred = -np.sum(f ** 2) - eta * np.sum(R0(K) * (2 * K / (r * R0(K)) - np.cos(d)) ** 2)
    worst = max(worst, abs(fd - pred) / max(1.0, abs(pred)))
print("max relative error over 200 random states:", worst)

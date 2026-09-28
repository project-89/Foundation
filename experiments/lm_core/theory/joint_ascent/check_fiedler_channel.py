#!/usr/bin/env python3
"""Does the canon's budget-neutral Fiedler channel (K_e += kappa (S_e - mean S), S_e = (v_i - v_j)^2 for the unit
Fiedler vector of the weighted Laplacian) preserve the joint descent of G = H + sum U? And does the MATCHED form
(K_e += eta R0(K_e) beta S_e, the natural gradient of -beta*lambda_2 in the same metric) make G - beta*lambda_2
monotone? Theory scratch (no credit)."""
import json
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad
R0 = lambda k: i1e(k) / i0e(k)
def U(k, r):
    return sum(quad(lambda s: 2 * s / (r * R0(max(s, 1e-300))), 0.0, float(x))[0] for x in np.atleast_1d(k))
def lap(n, I, J, K):
    L = np.zeros((n, n)); np.add.at(L, (I, J), -K); np.add.at(L, (J, I), -K)
    L[np.diag_indices(n)] = -L.sum(axis=1); return L
def fiedler(n, I, J, K):
    w, V = np.linalg.eigh(lap(n, I, J, K)); v = V[:, 1]; return w[1], (v[I] - v[J]) ** 2
def run(seed, mode, n=8, r=6.92, eta=0.5, kappa=0.5, beta=0.5, T=20.0, dt=0.002):
    rng = np.random.default_rng(seed)
    A = np.triu(rng.random((n, n)) < 0.6, 1); I, J = np.nonzero(A)
    K = rng.uniform(0.05, 3.0, I.size); phi = rng.uniform(-np.pi, np.pi, n)
    def rhs(phi, K):
        d = phi[J] - phi[I]; f = np.zeros(n)
        np.add.at(f, I, K * np.sin(d)); np.add.at(f, J, -K * np.sin(d))
        dK = eta * (R0(K) * np.cos(d) - 2 * K / r)
        lam2, S = fiedler(n, I, J, K)
        if mode == "canon_centered": dK = dK + kappa * (S - S.mean())
        if mode == "matched": dK = dK + eta * R0(K) * beta * S
        return f, dK
    def G(phi, K):
        return -np.sum(K * np.cos(phi[J] - phi[I])) + U(K, r)
    vals, t = [], 0.0
    for s in range(int(T / dt) + 1):
        if s % 250 == 0:
            lam2, _ = fiedler(n, I, J, K)
            vals.append((G(phi, K), G(phi, K) - beta * lam2, float(K.min())))
        f1, k1 = rhs(phi, K); f2, k2 = rhs(phi + .5 * dt * f1, K + .5 * dt * k1)
        f3, k3 = rhs(phi + .5 * dt * f2, K + .5 * dt * k2); f4, k4 = rhs(phi + dt * f3, K + dt * k3)
        phi = phi + dt * (f1 + 2 * f2 + 2 * f3 + f4) / 6; K = K + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    g = np.array([v[0] for v in vals]); gb = np.array([v[1] for v in vals])
    return {"seed": seed, "mode": mode, "G_max_increase": float(np.diff(g).max()), "G_minus_beta_lam2_max_increase": float(np.diff(gb).max()),
            "Kmin": float(min(v[2] for v in vals))}
if __name__ == "__main__":
    for mode in ("canon_centered", "matched"):
        for seed in range(4):
            print(json.dumps({k: (round(v, 6) if isinstance(v, float) else v) for k, v in run(seed, mode).items()}))

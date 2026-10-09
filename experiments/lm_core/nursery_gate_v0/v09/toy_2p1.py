#!/usr/bin/env python3
"""The exactly solvable 2+1 triad toy (DERIVATION_MAP: theory first). Two sensory oscillators j, k (amplitude a, phases
phi_j, phi_k) soft-clamped to cue phases c_j, c_k with stiffness kappa, one output oscillator (amplitude b, phase theta)
coupled by the charge-1 triad T = |T| e^{i alpha}; overdamped phase Langevin at temperature tau. Energy (phases only):
    E = - kappa a cos(phi_j - c_j) - kappa a cos(phi_k - c_k) - |T| a^2 b cos(theta - phi_j - phi_k - alpha)
T1 (EXACT). With d_j = phi_j - c_j, d_k = phi_k - c_k, u = theta - phi_j - phi_k - alpha, the Gibbs density factorizes:
    p ~ exp([A cos d_j + A cos d_k + G cos u] / tau),  A = kappa a,  G = |T| a^2 b,
so d_j, d_k, u are INDEPENDENT von Mises, and the phase-addition error eps = theta - (c_j + c_k + alpha) = d_j + d_k + u.
Hence the output fidelity  E[e^{i eps}] = R0(A/tau)^2 R0(G/tau)  (canon R0 = I1/I0), with no fitted parameter.
Note: at equilibrium with a FREE output the input marginals stay vM(A/tau): a single reader does not bias its inputs.
Capture needs the output to be held elsewhere (other pairs, other memories): see T2.
This script checks T1 against direct Langevin simulation over a grid that spans the W1 bodies' (A, G, tau)."""
import numpy as np
from scipy_free_bessel import iv_ratio


def simulate(A, G, tau, steps=40000, dt=None, chains=2048, seed=0):
    rng = np.random.default_rng(seed)
    dt = dt or min(0.002, 0.1 / max(A, G, 1.0))
    cj, ck, al = 0.7, -1.3, 0.4
    pj = rng.uniform(-np.pi, np.pi, chains); pk = rng.uniform(-np.pi, np.pi, chains); th = rng.uniform(-np.pi, np.pi, chains)
    acc = np.zeros(chains, complex); n = 0
    s = np.sqrt(2 * tau * dt)
    for t in range(steps):
        u = th - pj - pk - al
        fj = -A * np.sin(pj - cj) + G * np.sin(u)
        fk = -A * np.sin(pk - ck) + G * np.sin(u)
        ft = -G * np.sin(u)
        pj = pj + dt * fj + s * rng.standard_normal(chains)
        pk = pk + dt * fk + s * rng.standard_normal(chains)
        th = th + dt * ft + s * rng.standard_normal(chains)
        if t > steps // 2:
            acc += np.exp(1j * (th - (cj + ck + al))); n += 1
    return abs(acc.mean() / n)


if __name__ == "__main__":
    print(f"{'A':>6s} {'G':>6s} {'tau':>5s} | {'sim |E e^ieps|':>14s} {'T1 law':>8s} {'diff':>7s}")
    worst = 0.0
    for A, G, tau in ((1.0, 1.0, 0.5), (2.0, 0.5, 0.5), (0.5, 3.0, 0.5), (4.0, 1.0, 1.0), (1.0, 0.3, 0.2),
                      (12.5, 0.6, 0.05), (12.5, 4.0, 0.05), (28.0, 2.0, 0.05), (2.0, 2.0, 1.0)):
        sim = simulate(A, G, tau)
        law = iv_ratio(1, A / tau) ** 2 * iv_ratio(1, G / tau)
        worst = max(worst, abs(sim - law))
        print(f"{A:6.2f} {G:6.2f} {tau:5.2f} | {sim:14.4f} {law:8.4f} {sim - law:+7.4f}")
    print(f"max |sim - law| = {worst:.4f}")
    # W1 operating points (measured): tau = 0.05; A = kappa a; G = |T| a^2 b with |T| ~ 0.1 per pair
    print("\nW1 bodies, single pair (thermal only):")
    for name, kap, a, b in (("x1", 6, 2.29, 1.4), ("x16", 96, 4.79, 2.0), ("phase16", 96, 2.23, 1.4), ("amp16", 6, 4.66, 1.4)):
        A, G = kap * a, 0.1 * a * a * b
        print(f"  {name:8s} A/tau {A/0.05:8.0f}  G/tau {G/0.05:7.1f}  fidelity {iv_ratio(1, A/0.05)**2 * iv_ratio(1, G/0.05):.4f}")

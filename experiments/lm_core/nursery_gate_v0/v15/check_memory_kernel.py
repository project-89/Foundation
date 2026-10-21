#!/usr/bin/env python3
"""Check the derived memory kernel (Foundation/Rung0_Substrate/MemoryKernel.lean; v15/DESIGN.md 11.14) on the W1 organism.

1. Spectrum. Relax the untrained organism (no input, T ~ 0) to a stable state; the drift's Jacobian in real
   coordinates (2N) gives the relaxation rates (-Re eigenvalue). Report the neutral modes and the slowest
   relaxing rates, with where each mode lives (P, L, H).
2. Phase diffusion. Clamp a W1 cue for 200 steps, release, and follow the sensory phases relative to the sensory mean
   field (global-phase invariant): C(t) = E[cos(phi_j(t) - phi_j(0))]. MemoryKernel predicts a neutral phase decays as
   exp(-D t) with D = T / a^2; compare the fitted rate with T / <a_P^2>.
3. The hidden units' own relaxation: the rates of the H-dominated modes under the clamp (P held) bound how long H can
   carry anything once P changes (d231 measured < 100 steps = 1 time unit).
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from minimal_scaffold import W1_BODY  # noqa: E402
from w1 import organism_w1 as ow  # noqa: E402
from w1.organism_w1 import P, Body, Organism, Physics, init_state, langevin  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_P, N = 16, 64
Hs, Ls = slice(32, 64), slice(16, 32)


def drift_real(org, x, cue=None, mask=None):
    """The deterministic drift (no noise) at a real state x = [Re w, Im w] (2N,), as a real vector."""
    w = (x[:N] + 1j * x[N:])[None, :]
    b = org.body
    mu, g, s = ow.v05.mu_g_vectors(b)
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    f = ow.fast_drift(w, org.C, mu, g, s, b.lam, onehot)
    if cue is not None:
        f[:, P] += org.phys.clamp_strength * np.where(mask, np.exp(1j * cue), 0.0)
    return np.concatenate([f[0].real, f[0].imag])


def spectrum(org, x0, cue=None, mask=None, eps=1e-6):
    J = np.zeros((2 * N, 2 * N))
    for k in range(2 * N):
        e = np.zeros(2 * N)
        e[k] = eps
        J[:, k] = (drift_real(org, x0 + e, cue, mask) - drift_real(org, x0 - e, cue, mask)) / (2 * eps)
    lam, vec = np.linalg.eig(J)
    weight = np.abs(vec) ** 2
    where = {name: (weight[sl].sum(0) + weight[N + sl.start:N + sl.stop].sum(0)) / weight.sum(0)
             for name, sl in (("P", slice(0, 16)), ("L", Ls), ("H", Hs))}
    return -lam.real, where


def relax(org, cue=None, mask=None, steps=20000, seed=0):
    quiet = Organism(body=org.body, phys=Physics(T=1e-12), C=org.C, mask=org.mask, rng=np.random.default_rng(seed))
    w, _ = langevin(init_state(np.random.default_rng(seed), 1, N), quiet, quiet.rng, steps,
                    None if cue is None else cue[None], None if mask is None else mask[None])
    return np.concatenate([w[0].real, w[0].imag])


for seed in (101, 102, 103, 104):
    org = Organism.grow(Body(**W1_BODY), [seed, 101], [seed, 202])
    world = make_bandit_world(seed)
    print(f"\n=== organism {seed} ===")
    x0 = relax(org)
    rates, where = spectrum(org, x0)
    order = np.argsort(rates)
    neutral = np.sum(np.abs(rates) < 1e-4)
    print(f"free state: {neutral} neutral modes (|rate| < 1e-4), of which on L {np.sum((np.abs(rates) < 1e-4) & (where['L'] > 0.5))}, "
          f"on P {np.sum((np.abs(rates) < 1e-4) & (where['P'] > 0.5))}; most negative rate {rates.min():.2e}")
    slow = [i for i in order if rates[i] >= 1e-4][:6]
    print("  slowest relaxing modes: " + ", ".join(f"{rates[i]:.4f} (P {where['P'][i]:.2f} H {where['H'][i]:.2f} L {where['L'][i]:.2f})" for i in slow))
    cue, _ = world.present(world.cues("A")[0], np.random.default_rng(1), 1)
    full = np.ones(16, dtype=bool)
    xc = relax(org, cue[0], full)
    rates_c, where_c = spectrum(org, xc, cue[0], full)
    hmodes = rates_c[where_c["H"] > 0.5]
    print(f"clamped state: H-dominated modes relax at rates {np.min(hmodes):.3f} .. {np.max(hmodes):.3f} "
          f"(slowest H time constant {1 / np.min(hmodes):.2f} time units)")

    B, rng = 512, np.random.default_rng([seed, 3])
    cues = np.stack([world.present(int(rng.choice(world.cues("A"))), rng, 1)[0][0] for _ in range(B)])
    w, _ = langevin(init_state(rng, B, N), org, rng, 200, cues, np.ones((B, 16), dtype=bool))

    def rel_phase(w):
        ref = w[:, P].sum(1, keepdims=True)
        return np.angle(w[:, P] * np.conj(ref))

    phi0 = rel_phase(w)
    ts, Cs, a2 = [], [], []
    for step in range(0, 3001, 100):
        if step:
            w, _ = langevin(w, org, rng, 100)
        ts.append(step * org.phys.dt)
        Cs.append(np.mean(np.cos(rel_phase(w) - phi0)))
        a2.append(np.mean(np.abs(w[:, P]) ** 2))
    ts, Cs = np.array(ts), np.array(Cs)
    fit = (ts > 0) & (ts <= 15) & (Cs > 0.05)
    D_fit = -np.polyfit(ts[fit], np.log(Cs[fit]), 1)[0]
    a2_free = np.mean(a2[2:])
    print(f"sensory phase coherence after release: C(t) at t = 0, 5, 10, 20, 30: "
          + " ".join(f"{Cs[np.argmin(np.abs(ts - t))]:.3f}" for t in (0, 5, 10, 20, 30)))
    print(f"  fitted decay rate {D_fit:.4f} per time unit vs predicted T/<a_P^2> = {org.phys.T / a2_free:.4f} "
          f"(<a_P^2> after release {a2_free:.3f}); ratio {D_fit / (org.phys.T / a2_free):.2f}")

#!/usr/bin/env python3
"""W1 smoke: v0.6 reduces to v0.5 without the organ; the triadic drift is the exact Wirtinger gradient; a single
triad places the SUM of two clamped input phases on its output; W1 action codes are MOUTH-orthogonal."""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]

import numpy as np  # noqa: E402

import organism_w1 as ow  # noqa: E402
from world1 import make_bandit_world, make_factor_world  # noqa: E402


def check(name, ok):
    print(f"{'ok  ' if ok else 'FAIL'} {name}")
    if not ok:
        sys.exit(1)


body = ow.Body(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)
o6 = ow.Organism.grow(body, [1, 101], [1], triad=False)
o5 = ow.v05.Organism.grow(body, [1, 101], [1])
cue = np.random.default_rng(3).uniform(-np.pi, np.pi, (4, 16))
msk = np.ones((4, 16), dtype=bool)
w0 = ow.init_state(np.random.default_rng(5), 4, 64)
a, _ = ow.langevin(w0, o6, np.random.default_rng(9), 300, cue, msk)
b, _ = ow.v05.langevin(w0, o5, np.random.default_rng(9), 300, cue, msk)
check(f"v0.6 without the organ equals v0.5 langevin (max diff {np.max(np.abs(a - b)):.1e} over 300 steps)", np.allclose(a, b, atol=1e-9))


def H_T(w, T):
    wP, wL = w[ow.P], w[ow.L]
    return -np.real(np.sum(np.conj(wL)[:, None] * T * (wP[ow.IU] * wP[ow.JU])[None, :]))


rng = np.random.default_rng(11)
T = 0.3 * (rng.standard_normal((16, 120)) + 1j * rng.standard_normal((16, 120)))
w = rng.standard_normal(64) + 1j * rng.standard_normal(64)
dL, dP = ow.triad_drift(w[None, :], T)
drift = np.zeros(64, dtype=complex)
drift[ow.L], drift[ow.P] = dL[0], dP[0]
num = np.zeros(64, dtype=complex)
h = 1e-6
for k in range(32):
    e = np.zeros(64, dtype=complex); e[k] = h
    dx = (H_T(w + e, T) - H_T(w - e, T)) / (2 * h)
    dy = (H_T(w + 1j * e, T) - H_T(w - 1j * e, T)) / (2 * h)
    num[k] = -2 * 0.5 * (dx + 1j * dy)       # -2 dH/dconj(w) = -(dH/dx + i dH/dy)
err = np.max(np.abs(num[:32] - drift[:32]))
check(f"triadic drift equals -2 dH_T/dconj(w) (max err {err:.1e})", err < 1e-6)

org = ow.Organism.grow(body, [1, 101], [1], triad=True, t_cap=0.5)
p = 5  # pair (IU[5], JU[5])
j, k = ow.IU[p], ow.JU[p]
org.T[:, p] = 0.5 * np.exp(1j * 0.7)
th = np.random.default_rng(4).uniform(-np.pi, np.pi, 16)
out = org.settle(th, np.ones(16, dtype=bool), reps=8, rng=np.random.default_rng(6))
want = th[j] + th[k] + 0.7
r = np.abs(np.mean(np.exp(1j * (np.angle(out[:, ow.L]) - want))))
check(f"a single triad places theta_j + theta_k + arg T on its outputs (lock {r:.3f})", r > 0.8)

w1 = make_bandit_world(101)
S = np.abs(np.mean(np.exp(1j * (w1.action_codes[:, None, :] - w1.action_codes[None, :, :])), axis=2))
check("W1 action codes are MOUTH-orthogonal", np.allclose(S, np.eye(4), atol=1e-12))
f = make_factor_world(101, "G2")
check("factor world: 10 train / 6 held-out, disjoint", len(f.sets["train"]) == 10 and not set(f.sets["train"]) & set(f.sets["test"]))
raw = org.checkpoint_bytes()
back = ow.Organism.from_checkpoint(raw)
check("v0.6 checkpoint round-trips byte-exactly (with T)", back.checkpoint_bytes() == raw and np.array_equal(back.T, org.T))
print("smoke ok")

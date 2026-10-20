#!/usr/bin/env python3
"""D revisited: after [A,B] vs [C,B], is the surviving difference only a global phase offset (neutral U(1) mode)
or a different attractor shape (content)? Align the twins by the best global phase, then measure the residual."""
import os
import sys

import numpy as np

V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path.insert(0, V15)
sys.path.insert(0, os.path.dirname(V15))
from continuous_substrate import build_continuous  # noqa: E402

M16 = np.ones(16, dtype=bool)
PH = slice(0, 64)


def raw_and_aligned(x, y):
    n = np.sqrt(np.linalg.norm(x) * np.linalg.norm(y))
    phi = np.angle(np.vdot(y, x))
    return np.linalg.norm(x - y) / n, np.linalg.norm(x - y * np.exp(1j * phi)) / n, phi


def amp_profile_diff(x, y):
    return np.linalg.norm(np.abs(x) - np.abs(y)) / np.sqrt(np.linalg.norm(x) * np.linalg.norm(y))


rng = np.random.default_rng(5)
A, B, Cc = (rng.uniform(0, 2 * np.pi, 16) for _ in range(3))
for seed in range(6):
    s1, s2 = build_continuous(42, seed), build_continuous(42, seed)
    s1.run(100); s2.run(100)
    s1.apply_impulse(A, M16); s2.apply_impulse(Cc, M16)
    s1.apply_impulse(B, M16); s2.apply_impulse(B, M16)
    rows = []
    for _ in range(4):
        s1.run(250); s2.run(250)
        raw, aligned, phi = raw_and_aligned(s1.w[PH], s2.w[PH])
        rows.append(f"raw {raw:.3f} aligned {aligned:.3f} phi {phi:+.2f} |amp| {amp_profile_diff(s1.w, s2.w):.3f}")
    print(f"seed {seed}: " + " || ".join(rows))

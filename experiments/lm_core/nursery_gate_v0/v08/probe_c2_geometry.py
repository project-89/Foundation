#!/usr/bin/env python3
"""v0.8 dev probe C2-geometry (dev seeds 101-108): literal-cue similarity in the G2 factor world, for OFFLINE (sleep-time)
clustering of archived experience. Pairs of single noisy masked presentations: same combination / sharing one factor half
/ sharing none."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from world1 import make_factor_world  # noqa: E402
ph = lambda c, m: np.where(m, np.exp(1j * c), 0.0)
cos = lambda a, b: np.abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))
same, half, none_ = [], [], []
for s in range(101, 109):
    w = make_factor_world(s, "G2"); rng = np.random.default_rng([55, s])
    for _ in range(400):
        c1, c2 = rng.integers(16), rng.integers(16)
        n1, m1 = w.present(int(c1), rng, 1); n2, m2 = w.present(int(c2), rng, 1)
        v = cos(ph(n1[0], m1[0]), ph(n2[0], m2[0]))
        f = (c1 // 4 == c2 // 4) + (c1 % 4 == c2 % 4)
        (same if c1 == c2 else half if f == 1 else none_).append(v)
for name, x in (("same combination", same), ("one shared half", half), ("no shared half", none_)):
    x = np.array(x); print(f"{name:17s} n={len(x):4d} mean {x.mean():.3f} p05 {np.quantile(x,0.05):.3f} p50 {np.median(x):.3f} p95 {np.quantile(x,0.95):.3f}")

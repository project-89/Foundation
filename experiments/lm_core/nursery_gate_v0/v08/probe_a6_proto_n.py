#!/usr/bin/env python3
"""v0.8 dev probe A6 (dev seeds 101-108, cue level): how does a LITERAL prototype built from n noisy masked
presentations separate a new presentation of its own cue (self) from other cues (novel), as n grows?"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from world1 import make_bandit_world  # noqa: E402
ph = lambda c, m: np.where(m, np.exp(1j * c), 0.0)
def cosm(p, u): return np.abs(np.vdot(p, u)) / (np.linalg.norm(p) * np.linalg.norm(u) + 1e-12)
for n in (1, 2, 3, 4, 6, 8, 16, 32):
    S, X = [], []
    for s in range(101, 109):
        w = make_bandit_world(s); rng = np.random.default_rng([66, s, n]); ids = w.cues("A") + w.cues("B")
        for c in ids:
            for _ in range(40):
                noisy, mask = w.present(c, rng, n=n + 1)
                p = np.mean([ph(noisy[j], mask[j]) for j in range(n)], axis=0)
                S.append(cosm(p, ph(noisy[n], mask[n])))
                o = ids[(ids.index(c) + 1 + rng.integers(len(ids) - 1)) % len(ids)]
                on, om = w.present(o, rng, n=1)
                X.append(cosm(p, ph(on[0], om[0])))
    S, X = np.array(S), np.array(X)
    mid = (np.quantile(S, 0.05) + np.quantile(X, 0.95)) / 2
    print(f"n={n:2d}: self mean {S.mean():.3f} p05 {np.quantile(S,0.05):.3f} | other mean {X.mean():.3f} p95 {np.quantile(X,0.95):.3f} | gap {np.quantile(S,0.05)-np.quantile(X,0.95):+.3f} | theta_mid {mid:.3f}")

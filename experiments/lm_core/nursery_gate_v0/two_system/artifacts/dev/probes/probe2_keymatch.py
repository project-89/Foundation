"""Dev probe 2 (seeds 101, 102): key-match cosine (the learner's key_match rule with an ideal CRM key = the cue's own
Hebbian direction, running mean over 8 noisy presentations) for noisy masked presentations of the OWN cue vs OTHER cues:
bandit (random cues) and factor worlds (combos sharing one half)."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [os.path.dirname(TS)]
from world1 import make_bandit_world, make_factor_world
def key(world, c, rng, n=8):
    cue, m = world.present(c, rng, n)
    u = np.where(m, np.exp(1j * cue), 0.0)
    k = np.conj(u).mean(axis=0)                       # Hebbian direction <w_h conj(w_p)> for a unit locked to the cue
    return k / np.linalg.norm(k)
def match(k, cue, m):
    u = np.where(m, np.exp(1j * cue), 0.0)
    return np.abs(u @ k) / (np.linalg.norm(u, axis=1) + 1e-12)
for seed in (101, 102):
    rng = np.random.default_rng([seed, 55])
    for name, w, cues in (("bandit", make_bandit_world(seed, n_a=24), list(range(24))),
                          ("factor", make_factor_world(seed, "G2"), list(range(16)))):
        K = {c: key(w, c, rng) for c in cues}
        own, other, share = [], [], []
        for c in cues:
            cue, m = w.present(c, rng, 24)
            own += list(match(K[c], cue, m))
            for d in cues:
                if d == c: continue
                v = list(match(K[d], cue, m))
                if name == "factor" and (d // 4 == c // 4 or d % 4 == c % 4): share += v
                else: other += v
        q = lambda x: np.round(np.percentile(x, [5, 25, 50, 75, 95]), 3).tolist() if len(x) else None
        print(seed, name, "own", q(own), "| other", q(other), "| share-half", q(share))

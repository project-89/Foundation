#!/usr/bin/env python3
"""v0.8 dev probe A2 (dev seeds 101-108): the novelty decision that failed in v0.7.

For each world cue c: FAMILIAR case = c already carved (keys = all cues of the set, incl. c): the decision is correct
iff argmax is c and its match >= theta. NOVEL case = c not yet carved (keys = all OTHER cues of the set): correct iff the
max match < theta. Evidence: the match of the mean of n independent noisy, masked presentations (n = 1, 2, 4) against
clean-cue keys (the CRM key direction). Reports false-familiar (novel read as familiar -> v0.7's registered failure),
false-novel (familiar carved again), and misroute (familiar routed to the wrong register) over theta.
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from world1 import make_bandit_world  # noqa: E402
DEV_SEEDS = list(range(101, 109)); REPS = 150
ph = lambda code, mask: np.where(mask, np.exp(1j * code), 0.0)
def match(u, K): return np.abs(K.conj() @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)
res = {}
for setname in ("bandit12", "ladder24"):
    for n in (1, 2, 4):
        fam_best, fam_isself, nov_max = [], [], []
        for s in DEV_SEEDS:
            w = make_bandit_world(s); rng = np.random.default_rng([909, s, n])
            ids = w.cues("A") + w.cues("B") if setname == "bandit12" else w.cues("A24")
            K = np.array([np.exp(1j * w.cue_codes[c]) for c in ids])
            for i, c in enumerate(ids):
                for _ in range(REPS):
                    noisy, mask = w.present(c, rng, n=n)
                    u = np.mean([ph(noisy[j], mask[j]) for j in range(n)], axis=0)
                    m = match(u, K)
                    fam_best.append(m.max()); fam_isself.append(int(np.argmax(m)) == i)
                    nov_max.append(np.delete(m, i).max())
        fb, fs, nm = np.array(fam_best), np.array(fam_isself), np.array(nov_max)
        grid = {}
        for th in (0.45, 0.5, 0.55, 0.6, 0.65, 0.7):
            ff = float(np.mean(nm >= th)); fn = float(np.mean(fb < th)); mr = float(np.mean((fb >= th) & ~fs))
            grid[th] = (round(ff, 4), round(fn, 4), round(mr, 4))
        best = min(grid, key=lambda t: grid[t][0] + grid[t][1] + grid[t][2])
        res[f"{setname}/n{n}"] = {"grid(theta)->(false_familiar, false_novel, misroute)": grid, "best_theta": best}
        print(f"{setname} n={n}: novel max-match mean {nm.mean():.3f} p95 {np.quantile(nm,0.95):.3f}; familiar self-match p05 {np.quantile(fb[fs],0.05):.3f}")
        print(f"   theta -> (false-familiar, false-novel, misroute): {grid}   best total at theta={best}")
json.dump(res, open(os.path.join(HERE, "artifacts", "dev", "probe_a2_novelty.json"), "w"), indent=1)

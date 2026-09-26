"""v0.5 dev check (no learning, seeds 101-102): is there a regime where each cue engages ONE module, consistently?"""
import itertools, json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v05/experiments/lm_core/nursery_gate_v0/v05")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from organism import Body, Organism
from world import make_world

def job(a):
    (kind, mu_h, lam, ph), seed = a
    g, s6 = (1.0, 1.0) if kind == "sub" else (-1.0, 0.0)
    w = make_world(seed)
    org = Organism.grow(Body(mu_h=mu_h, g_h=g, s6_h=s6, lam=lam, init_ph=ph), [seed, 101], [seed, 202, 0])
    rng = np.random.default_rng([seed, 61]); dyn = np.random.default_rng([seed, 62])
    shares, winners, cons, quiet = [], [], [], []
    for c in range(12):
        n, m = w.present(c, rng, 8)
        A = np.abs(org.settle(n, m, rng=dyn)[:, 32:]).reshape(8, 4, 8).mean(axis=2)
        shares.append(float((A.max(1) / (A.sum(1) + 1e-9)).mean()))
        win = A.argmax(1); modal = np.bincount(win, minlength=4).argmax()
        winners.append(int(modal)); cons.append(float(np.mean(win == modal)))
        srt = np.sort(A, axis=1); quiet.append(float((srt[:, -2] / (srt[:, -1] + 1e-9)).mean()))
    return dict(kind=kind, mu_h=mu_h, lam=lam, ph=ph, seed=seed, share=round(np.mean(shares), 3),
                modules_used=len(set(winners)), consistency=round(np.mean(cons), 3), runnerup_ratio=round(np.mean(quiet), 3))

if __name__ == "__main__":
    grid = [("sup", mu, lam, ph) for mu in (-0.5,) for lam in (0.5, 2.0) for ph in (0.3, 0.6)] + \
           [("sub", mu, lam, ph) for mu in (-0.2, -0.1) for lam in (0.2, 1.0, 3.0) for ph in (0.3, 0.6)]
    jobs = [(g, s) for g in grid for s in (101, 102)]
    with mp.get_context("spawn").Pool(8) as p:
        for r in p.imap_unordered(job, jobs):
            print(json.dumps(r), flush=True)

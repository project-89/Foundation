#!/usr/bin/env python3
"""Eager spare registers, derived (d244 pre-registration, DESIGN 11.25; OSCILLATORY_BIOLOGY.md Lesson 1). Held-out seeds
201-208; no learning outcome.

d243's strict arm (maturity vigilance at 0.583) keeps the first memory but starves the second: a mature register now
refuses most other cues, and a novel cue's search must reach an UNCARVED register within W1's 8 resets, which it
often does not (no-accepts 12-49 per retain run). Biology allocates new memories to the most excitable spare neurons
(CREB-high, young granule cells: Han et al. 2007; Yiu et al. 2014; Ge et al. 2007). In the organism: an uncarved
register's hidden units get an excitability offset delta_mu > 0 in every competition, and lose it once carved.

Measured: organisms trained by lv-resC-cal-L4-MV583 on A6 (per_cue 24, the suite's stream for the seed), then 8 noisy
presentations of each A6 cue (own) and of each B6 cue (novel), each a competition from the arm's own living trajectory
(a copy of the trained organism per delta_mu), with every register excitable and the uncarved ones at +delta_mu.
Reported per delta_mu: own -> the first winner is the cue's home (its most frequent register on the last 8 training
presentations); novel -> the first winner is uncarved (accepted at once, no collision, no reset).
Rule (declared before the numbers): delta_mu* = the smallest delta_mu in DMUS whose pooled novel -> uncarved rate is
>= 0.90 with the pooled own -> home rate no lower than at delta_mu 0 by more than 0.02. If none qualifies, the
delta_mu with the highest novel -> uncarved rate among those meeting the own condition. DMUS stays below |mu_h| = 0.2
so an uncarved register's quiet state remains stable (mu_h + delta_mu < 0: no Hopf, no self-oscillation).
usage: derive_allocation_bias.py [--workers 2]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402

DMUS = (0.0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15)
SEEDS = tuple(range(201, 209))
REPS = 8
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d244_allocation", "derivation.json")


def job(seed):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, "lv-resC-cal-L4-MV583", world)
    rng = np.random.default_rng([seed, 7])
    order = [c for c in world.cues("A") for _ in range(T.CFG["per_cue"])]
    rng.shuffle(order)
    regs_seen = {int(c): [] for c in world.cues("A")}
    for c in order:
        noisy, mask = world.present(c, rng, 1)
        truth = world.rule[c]
        _, _, rep = T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        if sc._accepted:
            regs_seen[int(c)].append(int(rep["register"]))
    home = {c: Counter(v[-8:]).most_common(1)[0][0] for c, v in regs_seen.items() if v}
    regs = sc._registers()
    uncarved = [m for m in range(sc.n_registers) if not sc.carved[m]]
    out = {"seed": seed, "home": home, "uncarved": uncarved, "rows": []}
    prng = np.random.default_rng([seed, 31])
    pres = {}
    for which in ("A", "B"):
        for c in world.cues(which):
            pres[(which, int(c))] = world.present(c, prng, REPS)
    for dmu in DMUS:
        s = copy.deepcopy(sc)
        mu = np.zeros(s.organism.N)
        for m in uncarved:
            mu[regs[m]] += dmu
        crng = np.random.default_rng([seed, 41])
        own = novel = n_own = n_novel = 0
        for (which, c), (noisy, mask) in pres.items():
            for k in range(REPS):
                _, rec = s._compete(noisy[k:k + 1], mask[k:k + 1], mu, crng, first=True)
                win = s._winner(rec)
                if which == "A":
                    n_own += 1
                    own += int(win == home.get(c, -1))
                else:
                    n_novel += 1
                    novel += int(win in uncarved)
        out["rows"].append({"dmu": dmu, "own_home": own / n_own, "novel_uncarved": novel / n_novel})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, SEEDS))
    res.sort(key=lambda r: r["seed"])
    pooled = []
    for i, dmu in enumerate(DMUS):
        own = float(np.mean([r["rows"][i]["own_home"] for r in res]))
        nov = float(np.mean([r["rows"][i]["novel_uncarved"] for r in res]))
        pooled.append({"dmu": dmu, "own_home": own, "novel_uncarved": nov})
        print(f"delta_mu {dmu:.2f}: own -> home {own:.3f}; novel -> uncarved {nov:.3f}", flush=True)
    base = pooled[0]["own_home"]
    ok = [p for p in pooled if p["own_home"] >= base - 0.02]
    hit = [p for p in ok if p["novel_uncarved"] >= 0.90]
    star = hit[0] if hit else max(ok, key=lambda p: p["novel_uncarved"])
    print(f"uncarved registers per seed: {[len(r['uncarved']) for r in res]}")
    print(f"delta_mu* = {star['dmu']} ({'rule met' if hit else 'fallback: best novel rate under the own condition'})")
    json.dump({"pooled": pooled, "dmu_star": star["dmu"], "rule_met": bool(hit), "per_seed": res}, open(OUT, "w"),
              indent=1)


if __name__ == "__main__":
    main()

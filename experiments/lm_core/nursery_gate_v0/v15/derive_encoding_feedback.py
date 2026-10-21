#!/usr/bin/env python3
"""Why novel cues land in old registers: the recall feedback, measured (a diagnosis for DESIGN 11.25; held-out seeds
201-208; no learning outcome).

derive_allocation_bias.py found that an excitability offset on spare registers (up to 0.15, below Hopf) never steers a
novel cue to a spare register (1%). Hypothesis H: a trained register's output bonds C[H, L] carry a large drive from
L (supercritical, amplitude ~1, always on) back into its hidden units, so every trained register is loud for ANY cue
and wins the competition whatever the key match. The competition is then decided by recall, not by the input.
Biology separates the two in time: during encoding, acetylcholine (and the theta phase) suppresses recurrent and
feedback synapses so that old recall cannot capture new input (Hasselmo 1999, 2006; Hasselmo, Bodelon & Wyble 2002;
OSCILLATORY_BIOLOGY.md Lesson 3).

Measured on the organisms of derive_allocation_bias.py (lv-resC-cal-L4-MV583 trained on A6, per_cue 24): the same 8
noisy presentations of each A6 (own) and B6 (novel) cue, each a competition from the arm's living trajectory (a copy
per f), with the L <-> H couplings scaled by f for the competition only (a global broadcast; every register alike).
Reported per f: own -> home, novel -> uncarved, and the winner's mean key match to the cue (own and novel).
H predicts novel -> uncarved rising well above 1% as f falls, with own -> home kept by the keys.
usage: derive_encoding_feedback.py [--workers 2]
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

FS = (1.0, 0.5, 0.25, 0.1, 0.0)
SEEDS = tuple(range(201, 209))
REPS = 8
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d244_allocation", "encoding_feedback.json")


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
    Lu, H = np.arange(16, 32), np.arange(32, sc.organism.N)
    out = {"seed": seed, "home": home, "uncarved": uncarved, "rows": []}
    prng = np.random.default_rng([seed, 31])
    pres = {}
    for which in ("A", "B"):
        for c in world.cues(which):
            pres[(which, int(c))] = world.present(c, prng, REPS)
    for f in FS:
        s = copy.deepcopy(sc)
        C_full = s.organism.C
        C_enc = C_full.copy()
        C_enc[np.ix_(Lu, H)] *= f
        C_enc[np.ix_(H, Lu)] *= f
        crng = np.random.default_rng([seed, 41])
        own = novel = n_own = n_novel = 0
        km_own, km_novel = [], []
        for (which, c), (noisy, mask) in pres.items():
            for k in range(REPS):
                s.organism.C = C_enc
                _, rec = s._compete(noisy[k:k + 1], mask[k:k + 1], np.zeros(s.organism.N), crng, first=True)
                s.organism.C = C_full
                win = s._winner(rec)
                km = s.key_match(noisy[k], mask[k], regs[win])
                if which == "A":
                    n_own += 1
                    own += int(win == home.get(c, -1))
                    km_own.append(km)
                else:
                    n_novel += 1
                    novel += int(win in uncarved)
                    km_novel.append(km)
        out["rows"].append({"f": f, "own_home": own / n_own, "novel_uncarved": novel / n_novel,
                            "winner_match_own": float(np.mean(km_own)), "winner_match_novel": float(np.mean(km_novel))})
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
    for i, f in enumerate(FS):
        row = {k: float(np.mean([r["rows"][i][k] for r in res]))
               for k in ("own_home", "novel_uncarved", "winner_match_own", "winner_match_novel")}
        row["f"] = f
        pooled.append(row)
        print(f"f {f:.2f}: own -> home {row['own_home']:.3f}; novel -> uncarved {row['novel_uncarved']:.3f}; winner key "
              f"match own {row['winner_match_own']:.3f}, novel {row['winner_match_novel']:.3f}", flush=True)
    json.dump({"pooled": pooled, "per_seed": res}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

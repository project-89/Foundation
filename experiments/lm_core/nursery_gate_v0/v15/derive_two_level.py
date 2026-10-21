#!/usr/bin/env python3
"""Two-level filing, measured before any learning run (a diagnosis for DESIGN 11.30; held-out seeds 201-208).

Organisms: lv-resC-cal-L4-MV583 trained on A6 (per_cue 24), the same organisms and presentations as
derive_encoding_feedback.py (11.25). Each A6 cue (own) and B6 cue (novel) is presented 8 times with noise.

1. CONTENT TREE, ideal observer (no dynamics). Each register's key match to the presentation is its score. Flat: the
   best-scoring register. Two-level: the 16 registers in 4 groups of 4 (by index; carving order is set by the
   competitions, so the groups are unrelated to content), pick the group by pooled score (mean match, or summed squared
   match), then the best register in it. Prediction, declared before the run: two-level does not beat flat on
   own -> home (at most +0.01). The keys already separate a cue's own register (own-cue p05 0.583 at 16 presentations)
   from the others (other-cue p99 0.49), and pooling adds the non-matching members of the home group. The July
   deep-substrate test found the same on the XY lattice (H-ROUTE: d' 1.05, 0.98, 0.79 at NPD 1, 2, 3;
   experiments/ep_kuramoto/out_deep_substrate2.log).
2. STATUS TREE, the real searches (physical_filing._FamiliarityFiling against the base arm's search). Each presentation
   runs one learning search on a copy of the trained organism (the same noise stream for both arms), and the outcome is
   read off: own -> home, own -> spare (a duplicate in the making), own -> another carved register, own -> nothing;
   novel -> spare, novel -> carved (a collision), novel -> nothing. Predictions, declared before the run:
     P2a  own -> spare under two-level filing is at most half the base search's.
     P2b  novel -> nothing under two-level filing is at most 0.02.
     P2c  novel -> carved under two-level filing is at most the base search's + 0.02.
   Also reported: how often the familiarity gate calls an own or a novel presentation familiar.
usage: derive_two_level.py [--workers 8]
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
from physical_filing import LVAddressCcalL4MV583, LVAddressCcalL4MV583F  # noqa: E402

SEEDS = tuple(range(201, 209))
REPS = 8
GROUPS = [np.arange(4 * g, 4 * g + 4) for g in range(4)]
ARMS = {"flat": LVAddressCcalL4MV583, "two_level": LVAddressCcalL4MV583F}
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d248_two_level", "derive_two_level.json")


def content_tree(m, home):
    """Ideal-observer own -> home for flat and two-level selection on key-match scores m (16,)."""
    out = {"flat": int(np.argmax(m) == home)}
    for name, pool in (("tree_mean", lambda x: x.mean()), ("tree_energy", lambda x: float((x ** 2).sum()))):
        g = int(np.argmax([pool(m[idx]) for idx in GROUPS]))
        out[name] = int(GROUPS[g][int(np.argmax(m[GROUPS[g]]))] == home)
    return out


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
    prng = np.random.default_rng([seed, 31])
    pres = {}
    for which in ("A", "B"):
        for c in world.cues(which):
            pres[(which, int(c))] = world.present(c, prng, REPS)
    tree = Counter()
    n_tree = 0
    counts = {arm: Counter() for arm in ARMS}
    idx = 0
    for (which, c), (noisy, mask) in pres.items():
        for k in range(REPS):
            idx += 1
            if which == "A" and c in home:
                m = np.array([sc.key_match(noisy[k], mask[k], regs[r]) for r in range(sc.n_registers)])
                tree.update(content_tree(m, home[c]))
                n_tree += 1
            for arm, cls in ARMS.items():
                s = copy.deepcopy(sc)
                s.__class__ = cls
                fam0 = s.addr_stats.get("familiar", 0)
                win = s.find_or_assign_register(noisy[k], mask[k], learn=True, rng=np.random.default_rng([seed, 41, idx]))
                cnt = counts[arm]
                cnt[f"n_{which}"] += 1
                cnt[f"familiar_{which}"] += s.addr_stats.get("familiar", 0) - fam0
                cnt[f"resets_{which}"] += s.addr_stats["resets"] - sc.addr_stats["resets"]
                if not s._accepted:
                    cnt[f"{which}_nothing"] += 1
                elif not sc.carved[win]:
                    cnt[f"{which}_spare"] += 1
                elif which == "A" and win == home.get(c, -1):
                    cnt["A_home"] += 1
                else:
                    cnt[f"{which}_carved"] += 1
    rates = {}
    for arm, cnt in counts.items():
        r = {}
        for which in ("A", "B"):
            n = max(cnt[f"n_{which}"], 1)
            for k in ("home", "spare", "carved", "nothing"):
                if which == "B" and k == "home":
                    continue
                r[f"{'own' if which == 'A' else 'novel'}_{k}"] = cnt[f"{which}_{k}"] / n
            r[f"{'own' if which == 'A' else 'novel'}_familiar"] = cnt[f"familiar_{which}"] / n
            r[f"{'own' if which == 'A' else 'novel'}_resets"] = cnt[f"resets_{which}"] / n
        rates[arm] = r
    return {"seed": seed, "home": home, "carved": int(sc.carved.sum()),
            "content_tree": {k: v / max(n_tree, 1) for k, v in tree.items()}, "searches": rates}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, SEEDS))
    res.sort(key=lambda r: r["seed"])
    tree = {k: float(np.mean([r["content_tree"].get(k, 0.0) for r in res])) for k in ("flat", "tree_mean", "tree_energy")}
    print("content tree (ideal observer, own -> home): " + ", ".join(f"{k} {v:.3f}" for k, v in tree.items()))
    pooled = {}
    for arm in ARMS:
        keys = res[0]["searches"][arm].keys()
        pooled[arm] = {k: float(np.mean([r["searches"][arm][k] for r in res])) for k in keys}
        print(f"{arm:9s}: " + ", ".join(f"{k} {v:.3f}" for k, v in pooled[arm].items()), flush=True)
    f, t = pooled["flat"], pooled["two_level"]
    print(f"P1  two-level content tree <= flat + 0.01: {max(tree['tree_mean'], tree['tree_energy']) <= tree['flat'] + 0.01}")
    print(f"P2a own -> spare halved: {t['own_spare'] <= 0.5 * f['own_spare']} ({t['own_spare']:.3f} vs {f['own_spare']:.3f})")
    print(f"P2b novel -> nothing <= 0.02: {t['novel_nothing'] <= 0.02} ({t['novel_nothing']:.3f}; flat {f['novel_nothing']:.3f})")
    print(f"P2c novel -> carved <= flat + 0.02: {t['novel_carved'] <= f['novel_carved'] + 0.02} "
          f"({t['novel_carved']:.3f} vs {f['novel_carved']:.3f})")
    json.dump({"content_tree": tree, "searches": pooled, "per_seed": res}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

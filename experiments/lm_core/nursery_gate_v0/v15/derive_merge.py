#!/usr/bin/env python3
"""The merge boundary for duplicate registers, measured before any merge runs (DESIGN 11.31; held-out seeds 201-208;
no learning outcome).

A duplicate is a second register carved for a cue that already has one. To merge duplicates from the couplings alone,
two registers that hold one cue must be told apart from two that hold different cues. The signal is KEY OVERLAP: the
mean over the two registers' unit pairs of |<K_i, K_j>| / (|K_i| |K_j|), K the unit's P -> H coupling row as it stands
(CRM-formed, then drifted by EP writes; the d218 trace found drift lowers same-stimulus overlap below the
DuplicateHygiene law). A second, independent condition is that both registers say the same thing: the MOUTH decode of
each register's output bonds C[L, u] (the unit with the larger output row).

Organisms: lv-resC-cal-L4-MV583 and lv-resC-cal-L4-MV583-F, each trained on A6 then B6 (per_cue 24; the derive_*.py
stream), with every carving logged against the cue it was made for. At the end of A and at the end of B, every pair of
carved registers is scored: same cue or different cues, both registers' presentation counts, key overlap, and whether
their answers agree.

RULE, declared before the run: the merge boundary THETA_MERGE is the largest key overlap of any DIFFERENT-cue pair over
all seeds, both arms and both snapshots, rounded UP to the next 0.05. A pair merges iff its overlap reaches THETA_MERGE
AND the answers agree. Reported: THETA_MERGE; the share of same-cue pairs that would merge (by the younger register's
count: 1-2, 3-7, >= 8); same-cue answer agreement; and the different-cue overlap quantiles.
usage: derive_merge.py [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from w1.organism_w1 import decode  # noqa: E402

SEEDS = tuple(range(201, 209))
ARMS = ("lv-resC-cal-L4-MV583", "lv-resC-cal-L4-MV583-F")
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d249_merge", "derive_merge.json")


def key_overlap(C, a, b):
    Ka, Kb = C[np.ix_(a, np.arange(16))], C[np.ix_(b, np.arange(16))]
    G = np.abs(Ka @ np.conj(Kb).T) / (np.linalg.norm(Ka, axis=1)[:, None] * np.linalg.norm(Kb, axis=1)[None, :] + 1e-12)
    return float(G.mean())


def answer(C, units, codes):
    Lu = np.arange(16, 32)
    rows = C[np.ix_(Lu, units)].T                                   # (units, 16): each unit's output bond row
    k = int(np.argmax(np.linalg.norm(rows, axis=1)))
    return int(decode(rows[k][None, :], codes)[0])


def snapshot(sc, owner):
    regs, C = sc._registers(), sc.organism.C
    carved = [m for m in range(sc.n_registers) if sc.carved[m]]
    pairs = []
    for i, v in enumerate(carved):
        for w in carved[i + 1:]:
            pairs.append({"same": owner.get(v) == owner.get(w), "n": sorted([int(sc.n_acc[v]), int(sc.n_acc[w])]),
                          "overlap": round(key_overlap(C, regs[v], regs[w]), 4),
                          "agree": answer(C, regs[v], sc.codes) == answer(C, regs[w], sc.codes)})
    return pairs


def job(args):
    seed, arm = args
    world = T.make_bandit_world(seed)
    sc = T.make(seed, arm, world)
    owner = {}
    base_find = sc.find_or_assign_register

    def logged(cue, mask, learn=True, rng=None):
        carved0 = sc.carved.copy()
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted and not carved0[win]:
            owner[win] = sc._cue_id
        return win
    sc.find_or_assign_register = logged
    rng = np.random.default_rng([seed, 7])
    out = {"seed": seed, "arm": arm}
    for which in ("A", "B"):
        order = [c for c in world.cues(which) for _ in range(T.CFG["per_cue"])]
        rng.shuffle(order)
        for c in order:
            sc._cue_id = int(c)
            noisy, mask = world.present(c, rng, 1)
            truth = world.rule[c]
            T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        out[which] = snapshot(sc, owner)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, [(s, arm) for arm in ARMS for s in SEEDS]))
    res.sort(key=lambda r: (r["arm"], r["seed"]))
    pairs = [p for r in res for snap in ("A", "B") for p in r[snap]]
    diff = np.array([p["overlap"] for p in pairs if not p["same"]])
    theta = math.ceil(diff.max() / 0.05 - 1e-9) * 0.05
    same = [p for p in pairs if p["same"]]
    print(f"different-cue pairs {len(diff)}: overlap median {np.median(diff):.3f}, p99 {np.quantile(diff, 0.99):.3f}, "
          f"p99.9 {np.quantile(diff, 0.999):.3f}, max {diff.max():.3f} -> THETA_MERGE {theta:.2f}")
    print(f"different-cue pairs with agreeing answers: {sum(p['agree'] for p in pairs if not p['same'])}/{len(diff)}")
    print(f"same-cue pairs {len(same)}: answers agree {sum(p['agree'] for p in same)}/{len(same)}; overlap median "
          f"{np.median([p['overlap'] for p in same]):.3f}")
    for lo, hi in ((1, 2), (3, 7), (8, 10 ** 6)):
        grp = [p for p in same if lo <= p["n"][0] <= hi]
        if grp:
            ov = np.array([p["overlap"] for p in grp])
            merge = sum(p["overlap"] >= theta and p["agree"] for p in grp)
            print(f"  younger register n {lo}-{hi if hi < 10 ** 6 else 'inf'}: {len(grp)} pairs, overlap p05 "
                  f"{np.quantile(ov, 0.05):.3f} median {np.median(ov):.3f}; would merge {merge}/{len(grp)}")
    json.dump({"theta_merge": theta, "per_run": res}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

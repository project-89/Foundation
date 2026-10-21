#!/usr/bin/env python3
"""Do EP writes drift the keys apart? (DESIGN 11.31; held-out seeds 201-208; no learning outcome.)

derive_merge_check.py: merging at THETA_MERGE 0.80 is safe (one false merge in 16 runs) but rare (1.5 merges per run
against 3-6 duplicates), because two registers holding one cue overlap only 0.65-0.78. The CRM key of a register is
the normalized running mean of its accepted presentations' settled hidden-sensory correlations, but every EP write
also moves the P <-> H couplings (MinimalScaffold._write's mask covers register <-> visible, P included), and the next
CRM update averages the drifted rows in. Hypothesis, stated before the run: the drift lowers same-cue overlap, and a
key kept by the CRM rule alone would separate same from different cues far better.

Measured on lv-resC-cal-L4-MV583-F (A6 then B6, the derive_*.py stream, census labels as derive_merge_census.py): a
controller copy of each register's key that follows the CRM rule on the same samples but never sees an EP write
(the PURE key), next to the physical rows. Per register at the end of A and of B, the overlap of its physical rows
with its pure key; per pair of pure registers (purity >= 0.8, >= 2 presentations), the overlap of physical rows and of
pure keys, same against different cues.
usage: derive_key_drift.py [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter, defaultdict  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402
from physical_filing import key_overlap  # noqa: E402

SEEDS = tuple(range(201, 209))
ARM = "lv-resC-cal-L4-MV583-F"
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d249_merge", "derive_key_drift.json")


def rows_overlap(Ka, Kb):
    G = np.abs(Ka @ np.conj(Kb).T) / (np.linalg.norm(Ka, axis=1)[:, None] * np.linalg.norm(Kb, axis=1)[None, :] + 1e-12)
    return float(G.mean())


def job(seed):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, ARM, world)
    org, regs = sc.organism, sc._registers()
    target = 4.0 * org.body.init_ph
    pure = {}
    census = defaultdict(Counter)
    base_crm, base_find = sc._crm, sc.find_or_assign_register

    def crm(samples, units, m):
        free = samples.reshape(-1, org.N)
        s = (free[:, units].T @ np.conj(free[:, 0:16])) / free.shape[0]
        s = s * (target / np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-12))
        n = int(sc.n_acc[m])
        old = pure.get(m)
        new = s if (n == 0 or old is None) else (n * old + s) / (n + 1)
        pure[m] = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        base_crm(samples, units, m)

    def logged(cue, mask, learn=True, rng=None):
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted:
            census[win][sc._cue_id] += 1
        return win
    sc._crm, sc.find_or_assign_register = crm, logged
    rng = np.random.default_rng([seed, 7])
    out = {"seed": seed}
    for which in ("A", "B"):
        order = [c for c in world.cues(which) for _ in range(T.CFG["per_cue"])]
        rng.shuffle(order)
        for c in order:
            sc._cue_id = int(c)
            noisy, mask = world.present(c, rng, 1)
            truth = world.rule[c]
            T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        C = org.C
        info = {}
        for m in range(sc.n_registers):
            if sc.carved[m] and census[m] and m in pure:
                cue, k = census[m].most_common(1)[0]
                tot = sum(census[m].values())
                info[m] = {"cue": int(cue), "purity": k / tot, "n": tot,
                           "self": rows_overlap(C[np.ix_(regs[m], np.arange(16))], pure[m])}
        pairs = []
        ms = [m for m in sorted(info) if info[m]["purity"] >= 0.8 and info[m]["n"] >= 2]
        for i, v in enumerate(ms):
            for w in ms[i + 1:]:
                pairs.append({"same": info[v]["cue"] == info[w]["cue"], "phys": key_overlap(C, regs[v], regs[w]),
                              "pure": rows_overlap(pure[v], pure[w])})
        out[which] = {"registers": list(info.values()), "pairs": pairs}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, SEEDS))
    regs = [d for r in res for s in ("A", "B") for d in r[s]["registers"]]
    print(f"registers {len(regs)}: physical rows vs pure CRM key, overlap median {np.median([d['self'] for d in regs]):.3f}"
          f", p05 {np.quantile([d['self'] for d in regs], 0.05):.3f}")
    pairs = [p for r in res for s in ("A", "B") for p in r[s]["pairs"]]
    for lab, grp in (("same", [p for p in pairs if p["same"]]), ("different", [p for p in pairs if not p["same"]])):
        for key in ("phys", "pure"):
            x = np.array([p[key] for p in grp])
            print(f"{lab:9s} {len(grp):4d} pairs, {key:4s} keys: p05 {np.quantile(x, 0.05):.3f} median {np.median(x):.3f} "
                  f"p99 {np.quantile(x, 0.99):.3f} max {x.max():.3f}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

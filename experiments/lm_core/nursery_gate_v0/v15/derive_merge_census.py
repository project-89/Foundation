#!/usr/bin/env python3
"""Duplicate identity by what registers HOLD, and by what they CLAIM (DESIGN 11.31; held-out seeds 201-208; follows
derive_merge.py, whose declared rule gave THETA_MERGE 0.85 and would merge 7 of 132 same-cue pairs).

derive_merge.py labelled a register by the cue it was carved for. A register that later takes another cue's
presentations (a collision) keeps that label, so same-cue and different-cue pairs were mixed. Here each register's
CENSUS (the cues of the presentations it accepted) labels it: its majority cue and purity (the majority's share).
Pairs of PURE registers (purity >= 0.8, >= 2 presentations) are scored on:
  key overlap   as in derive_merge.py (P -> H coupling rows as they stand);
  answers       each register's MOUTH decode of its output bonds, and whether it equals the world's rule for its
                majority cue;
  co-claims     how many of the pair's presentations (accepted by either) the OTHER register would also have accepted
                (key match >= its own maturity vigilance), counted over the whole run. A register that holds the same
                cue claims it too; a register holding another cue claims it at the other-cue rate.
Same arms, stream and snapshots as derive_merge.py. No rule is declared here: this measures which signal separates.
usage: derive_merge_census.py [--workers 8]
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
from derive_merge import ARMS, SEEDS, answer, key_overlap  # noqa: E402

OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d249_merge", "derive_merge_census.json")


def vig(sc, m):
    return sc.v_write if sc.n_acc[m] >= sc.n_mature else sc.vigilance


def job(args):
    seed, arm = args
    world = T.make_bandit_world(seed)
    sc = T.make(seed, arm, world)
    regs = sc._registers()
    census = defaultdict(Counter)
    claims = Counter()          # (accepting register, other register) -> presentations the other would also accept
    base_find = sc.find_or_assign_register

    def logged(cue, mask, learn=True, rng=None):
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted:
            census[win][sc._cue_id] += 1
            for m in range(sc.n_registers):
                if m != win and sc.carved[m] and sc.key_match(cue, mask, regs[m]) >= vig(sc, m):
                    claims[(win, m)] += 1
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
        C = sc.organism.C
        info = {}
        for m in range(sc.n_registers):
            if sc.carved[m] and census[m]:
                cue, k = census[m].most_common(1)[0]
                tot = sum(census[m].values())
                ans = answer(C, regs[m], sc.codes)
                info[m] = {"cue": int(cue), "purity": k / tot, "n": tot, "answer": ans, "right": ans == world.rule[cue]}
        pairs = []
        ms = sorted(info)
        for i, v in enumerate(ms):
            for w in ms[i + 1:]:
                pairs.append({"same": info[v]["cue"] == info[w]["cue"],
                              "pure": min(info[v]["purity"], info[w]["purity"]) >= 0.8 and min(info[v]["n"], info[w]["n"]) >= 2,
                              "n": sorted([info[v]["n"], info[w]["n"]]), "overlap": round(key_overlap(C, regs[v], regs[w]), 4),
                              "agree": info[v]["answer"] == info[w]["answer"],
                              "both_right": info[v]["right"] and info[w]["right"],
                              "coclaims": claims[(v, w)] + claims[(w, v)],
                              "presentations": info[v]["n"] + info[w]["n"]})
        out[which] = {"registers": {str(m): d for m, d in info.items()}, "pairs": pairs}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, [(s, arm) for arm in ARMS for s in SEEDS]))
    res.sort(key=lambda r: (r["arm"], r["seed"]))
    regs = [d for r in res for snap in ("A", "B") for d in r[snap]["registers"].values()]
    print(f"registers {len(regs)}: purity >= 0.8 {sum(d['purity'] >= 0.8 for d in regs)}; answer right "
          f"{sum(d['right'] for d in regs)}; right among pure n >= 2: "
          f"{sum(d['right'] for d in regs if d['purity'] >= 0.8 and d['n'] >= 2)}/"
          f"{sum(1 for d in regs if d['purity'] >= 0.8 and d['n'] >= 2)}")
    pairs = [p for r in res for snap in ("A", "B") for p in r[snap]["pairs"] if p["pure"]]
    for lab, grp in (("same", [p for p in pairs if p["same"]]), ("different", [p for p in pairs if not p["same"]])):
        ov = np.array([p["overlap"] for p in grp])
        cc = np.array([p["coclaims"] for p in grp])
        rate = np.array([p["coclaims"] / max(p["presentations"], 1) for p in grp])
        print(f"{lab:9s} pure pairs {len(grp)}: overlap p05 {np.quantile(ov, 0.05):.3f} median {np.median(ov):.3f} p99 "
              f"{np.quantile(ov, 0.99):.3f} max {ov.max():.3f}; answers agree {sum(p['agree'] for p in grp)}; both right "
              f"{sum(p['both_right'] for p in grp)}; co-claims median {np.median(cc):.0f} p95 {np.quantile(cc, 0.95):.0f} "
              f"max {cc.max()}; co-claim share median {np.median(rate):.3f} max {rate.max():.3f}; "
              f"co-claims >= 2: {int((cc >= 2).sum())}, >= 3: {int((cc >= 3).sum())}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

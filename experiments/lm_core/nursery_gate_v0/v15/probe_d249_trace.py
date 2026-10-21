#!/usr/bin/env python3
"""What changes A's registers during B under consolidation (a diagnosis logged AFTER d249 was scored; DESIGN 11.31; no
criterion).

d249's probe (probe_d240_retain.py on lv-resC-cal-L4-MV583-FEMS) found that on the dev seeds that miss retain
(102, 105, 108), restoring A's registers' couplings recovers A, though only 2-60 B presentations land in registers
carved during A (most of them former duplicates recycled for B). Something during B changes the couplings of the
registers A reads from. This trace replays suite_retain_revise up to A_after_B with the suite's own streams (the
training loop is test_minimal_scaffold.train with each cue's identity recorded), keeps each register's census, and
logs every event of the B phase that touches a register holding an A cue: merges (survivor or freed), evictions, and
B presentations accepted there. It then names the A cues that drop (after A minus after B >= 0.25) and the events on
their home registers.
usage: probe_d249_trace.py [--seeds 102,105,108] [--workers 3]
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
from probe_d240_retain import eval_routes  # noqa: E402

VARIANT = "lv-resC-cal-L4-MV583-FEMS"
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d249_merge", "probe_trace.json")


def per_cue(rows):
    s, n = Counter(), Counter()
    for c, _, ok in rows:
        s[c] += ok
        n[c] += 1
    return {c: s[c] / n[c] for c in n}


def job(seed):
    world = T.make_bandit_world(seed)
    sc = T.make(seed, VARIANT, world)
    rng = np.random.default_rng([seed, 7])
    census = defaultdict(Counter)
    events = []
    phase = {"now": "A"}
    A_cues = {int(c) for c in world.cues("A")}
    base_find, base_merge, base_free = sc.find_or_assign_register, sc._merge_pair, sc._free

    def majority(m):
        return census[m].most_common(1)[0][0] if census[m] else None

    def logged(cue, mask, learn=True, rng=None):
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted:
            if phase["now"] == "B" and majority(win) in A_cues:
                events.append({"kind": "B_into_A", "register": int(win), "A_cue": majority(win), "B_cue": sc._cue_id,
                               "n_acc": int(sc.n_acc[win])})
            census[win][sc._cue_id] += 1
        return win

    def logged_merge(s, d):
        if phase["now"] == "B" and (majority(s) in A_cues or majority(d) in A_cues):
            events.append({"kind": "merge", "survivor": int(s), "freed": int(d), "cues": [majority(s), majority(d)],
                           "n": [int(sc.n_acc[s]), int(sc.n_acc[d])]})
        base_merge(s, d)
        census[s].update(census.pop(d, Counter()))

    def logged_free(v):
        if phase["now"] == "B" and majority(v) in A_cues:
            others = [m for m in range(sc.n_registers) if m != v and sc.carved[m] and majority(m) == majority(v)]
            events.append({"kind": "evict", "register": int(v), "A_cue": majority(v), "sole": not others,
                           "n_acc": int(sc.n_acc[v])})
        base_free(v)
        census.pop(v, None)
    sc.find_or_assign_register, sc._merge_pair, sc._free = logged, logged_merge, logged_free

    def train(which):
        order = [c for c in world.cues(which) for _ in range(T.CFG["per_cue"])]
        rng.shuffle(order)
        for c in order:
            sc._cue_id = int(c)
            noisy, mask = world.present(c, rng, 1)
            truth = world.rule[c]
            T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))

    T.evaluate(sc, world, "A", 0)
    train("A")
    del sc.find_or_assign_register
    rows_A = eval_routes(sc, world, "A", 0)
    sc.find_or_assign_register = logged
    home = {c: Counter(r for cc, r, _ in rows_A if cc == c).most_common(1)[0][0] for c in A_cues}
    T.evaluate(sc, world, "B", 1)
    phase["now"] = "B"
    train("B")
    del sc.find_or_assign_register
    T.evaluate(sc, world, "B", 1)
    rows_B = eval_routes(sc, world, "A", 0)
    pa, pb = per_cue(rows_A), per_cue(rows_B)
    route_B = {c: Counter(r for cc, r, _ in rows_B if cc == c).most_common(1)[0][0] for c in A_cues}
    dropped = []
    for c in sorted(A_cues):
        if pa[c] - pb[c] >= 0.25:
            h = home[c]
            dropped.append({"cue": c, "after_A": pa[c], "after_B": pb[c], "home": h, "routed_after_B": route_B[c],
                            "events_on_home": [e for e in events if h in (e.get("register"), e.get("survivor"), e.get("freed"))]})
    return {"seed": seed, "A_after_A": float(np.mean(list(pa.values()))), "A_after_B": float(np.mean(list(pb.values()))),
            "home": home, "events": events, "dropped": dropped}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="102,105,108")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    seeds = [int(s) for s in a.seeds.split(",")]
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = sorted(pool.imap_unordered(job, seeds), key=lambda r: r["seed"])
    for r in res:
        kinds = Counter(e["kind"] for e in r["events"])
        sole = sum(1 for e in r["events"] if e["kind"] == "evict" and e["sole"])
        print(f"seed {r['seed']}: A {r['A_after_A']:.3f} -> {r['A_after_B']:.3f}; events on A registers during B "
              f"{dict(kinds)} (sole evictions {sole})")
        for d in r["dropped"]:
            print(f"   cue {d['cue']}: {d['after_A']:.2f} -> {d['after_B']:.2f}, home {d['home']}, routed after B to "
                  f"{d['routed_after_B']}; events on home: {d['events_on_home']}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

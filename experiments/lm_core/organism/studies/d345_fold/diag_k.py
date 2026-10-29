"""d345c (DESIGN 11.117): why the fold failed. Development, no claim; output only.

The world, order and organism of context_world_k.py (learning only, no evaluation), with every split and merge
recorded. Each register keeps a record from its birth: rewards and failures by (cue, class), class = context mod 4,
the answer a context's class wants. The wrappers read the organism and never change it, so a run's training numbers
match context_world_k.py's for the same seed, K, PER_COMBO and EXTRA_JSON.

Per split: the trial, its kind and pair, the parent, the parent's row match r = W.a and home h at this onset, its
confidence and surprise before the step, whether another register already owns this context for this cue (r >= the
bar and rewarded for this (cue, class)), whether the bank was full, and the newborn.
Per merge: both registers' records, stored answers and ages.
Per target trial (amendment, d345c H8): the routed register's home h at this onset, and whether its stored answer
changed in the trial (an answer rewrite; a register born in the trial does not count).

usage: python3 diag_k.py SEED K OUT_PREFIX PER_COMBO EXTRA_JSON   ->  OUT_PREFIX.json, summary on stdout
"""
import collections
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE  # noqa: E402


def main(seed, K, prefix, per_combo, extra, T=2):
    t0 = time.time()
    world = make_context_world_k(seed, K, T, width=64)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    body, filing = org.body, org.filing
    bar = float(getattr(org, "gain_bar", 0.5))

    rec = {}                                   # register -> {"born": trial, "won": Counter, "lost": Counter}
    now = {"i": -1, "kind": "", "c": -1, "t": -1, "cue": -1}

    def fresh(m):
        rec[int(m)] = {"born": now["i"], "won": collections.Counter(), "lost": collections.Counter()}

    def record(m):
        r = rec.get(int(m))
        if r is None:
            return {"born": None, "won": {}, "lost": {}}
        return {"born": r["born"], "won": {f"{k[0]}:{k[1]}": v for k, v in r["won"].items()},
                "lost": {f"{k[0]}:{k[1]}": v for k, v in r["lost"].items()}}

    splits, merges = [], []
    seen = {"reg": None, "lit": []}

    orig_address = org._outcome_address

    def traced_address(register):
        slots = orig_address(register)
        seen["reg"], seen["lit"] = int(register), [int(s) for s in slots]
        return slots

    org._outcome_address = traced_address

    orig_split = org._split_search

    def traced_split(cue, mask, parent=None):
        p = None if parent is None else int(parent)
        entry = {"i": now["i"], "kind": now["kind"], "c": now["c"], "t": now["t"], "parent": p,
                 "bank_full": bool(filing.in_use.all())}
        match = org._gain_match
        cls = (now["cue"], now["c"] % 4)
        if p is not None and match is not None:
            entry["r"] = round(float(match[p]), 3)
            entry["h"] = round(float(org._home(p)), 3)
            entry["conf"] = round(float(filing.confidence[p]), 3)
            entry["parent_age"] = None if rec.get(p) is None else now["i"] - rec[p]["born"]
            entry["parent_won_here"] = int(rec.get(p, {"won": {}})["won"].get(cls, 0))
            owners = [int(m) for m in np.flatnonzero(filing.in_use) if m != p and float(match[m]) >= bar
                      and rec.get(int(m)) is not None and rec[int(m)]["won"].get(cls, 0) > 0]
            entry["owner_exists"] = bool(owners)
        new = orig_split(cue, mask, parent)
        entry["new"] = None if new is None else int(new)
        if new is not None:
            fresh(new)
        splits.append(entry)
        return new

    org._split_search = traced_split

    orig_merge = filing._merge

    def traced_merge(survivor, merged):
        C = body.C
        merges.append({"i": now["i"], "survivor": int(survivor), "merged": int(merged),
                       "survivor_answer": int(filing.stored_answer(C, body.register_units(survivor))),
                       "merged_answer": int(filing.stored_answer(C, body.register_units(merged))),
                       "survivor_rec": record(survivor), "merged_rec": record(merged)})
        orig_merge(survivor, merged)
        rec.pop(int(merged), None)

    filing._merge = traced_merge

    orig_free = filing.free

    def traced_free(m):
        orig_free(m)
        rec.pop(int(m), None)

    filing.free = traced_free

    rng = np.random.default_rng([seed, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)

    trials = []                  # target trials: [i, rewarded, lit count, in use, routed h, answer rewritten]
    wins = {"context": 0, "target": 0}

    def step(kind, i, c, t, cue, reward_fn):
        now.update(i=i, kind=kind, c=c, t=t, cue=cue)
        before = filing.in_use.copy()
        C_before = body.C.copy() if kind == "t" else None
        seen["reg"], seen["lit"] = None, []
        noisy, mask = world.present(cue, rng, 1)
        ok = int(org.learn_from_reward(noisy[0], mask[0], reward_fn)[1])
        for m in np.flatnonzero(filing.in_use & ~before):
            if int(m) not in rec:
                fresh(m)
        for m in list(rec):
            if not filing.in_use[m]:
                rec.pop(m)
        if seen["reg"] is not None:
            if seen["reg"] not in rec:
                fresh(seen["reg"])
            (rec[seen["reg"]]["won"] if ok else rec[seen["reg"]]["lost"])[(cue, c % 4)] += 1
        h, flip = -1.0, 0
        m = seen["reg"]
        if kind == "t" and m is not None and before[m] and filing.in_use[m]:
            h = float(org._home(m))
            units = body.register_units(m)
            flip = int(filing.stored_answer(C_before, units) != filing.stored_answer(body.C, units))
        return ok, len(seen["lit"]), h, flip

    for i, (c, t) in enumerate(order):
        ok = step("c", i, c, -1, c, lambda a, c=c: world.reward(c, a))[0]
        wins["context"] += ok
        ok, nlit, h, flip = step("t", i, c, t, t, lambda a, c=c, t=t: world.reward_after(c, t, a))
        wins["target"] += ok
        trials.append([i, ok, nlit, int(filing.in_use.sum()), round(h, 3), flip])
        if i % 2000 == 0:
            print(f"{i}/{len(order)} in_use {int(filing.in_use.sum())} splits {len(splits)} merges {len(merges)} "
                  f"({time.time() - t0:.0f}s)", flush=True)

    training = {k: v / len(order) for k, v in wins.items()}
    out = {"seed": seed, "K": K, "per_combo": per_combo, "extra": extra, "training": training, "bar": bar,
           "splits": splits, "merges": merges, "trials": trials,
           "stats": {k: v for k, v in filing.stats.items() if isinstance(v, (int, float))},
           "seconds": time.time() - t0}
    with open(prefix + ".json", "w") as f:
        json.dump(out, f)
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    summary(out)


def dominant(r):
    won = r["won"]
    return max(won, key=won.get) if won else None


def summary(o):
    sp, mg, tr = o["splits"], o["merges"], np.array(o["trials"])
    bar = o["bar"]
    print(f"== seed {o['seed']}, K {o['K']}, per combo {o['per_combo']}: trained {o['training']}")
    q = len(tr) // 4
    for k in range(4):
        part = tr[k * q:(k + 1) * q]
        n_sp = sum(1 for s in sp if k * q <= s["i"] < (k + 1) * q)
        n_mg = sum(1 for m in mg if k * q <= m["i"] < (k + 1) * q)
        print(f"  quarter {k + 1}: rewarded {part[:, 1].mean():.2f}, multi-lit {(part[:, 2] > 1).mean():.3f}, "
              f"none-lit {(part[:, 2] == 0).mean():.3f}, in use {part[-1, 3]}, splits {n_sp}, merges {n_mg}")
    if tr.shape[1] >= 6:
        known = tr[:, 4] >= 0
        fail = known & (tr[:, 1] == 0)
        flips = tr[:, 5] == 1
        print(f"  routed failures {fail.sum()}: at h >= 0.5 {np.mean(tr[fail, 4] >= 0.5):.2f} (counted as home), "
              f"h median {np.median(tr[fail, 4]):.2f}; answer rewrites {flips.sum()} "
              f"({1000 * flips.mean():.1f} per 1000 target trials), at h >= 0.5 {np.mean(tr[flips, 4] >= 0.5):.2f}; "
              f"by quarter " + " ".join(f"{int(flips[k * q:(k + 1) * q].sum())}" for k in range(4)))
    if sp:
        with_r = [s for s in sp if "r" in s]
        r = np.array([s["r"] for s in with_r])
        print(f"  splits {len(sp)} (target trials {sum(s['kind'] == 't' for s in sp)}, context trials "
              f"{sum(s['kind'] == 'c' for s in sp)}); bank full at the split {np.mean([s['bank_full'] for s in sp]):.2f}; "
              f"no newborn {np.mean([s['new'] is None for s in sp]):.2f}")
        if len(r):
            print(f"    parent's r: foreign (<= -{bar}) {np.mean(r <= -bar):.2f}, unknown {np.mean(np.abs(r) < bar):.2f}, "
                  f"owner (>= {bar}) {np.mean(r >= bar):.2f}; quantiles 10/50/90 "
                  + " ".join(f"{x:+.2f}" for x in np.quantile(r, [0.1, 0.5, 0.9])))
            print(f"    parent's h median {np.median([s['h'] for s in with_r]):.2f}, confidence median "
                  f"{np.median([s['conf'] for s in with_r]):.2f}, age median "
                  f"{np.median([s['parent_age'] for s in with_r if s['parent_age'] is not None]):.0f} trials")
            print(f"    another register already owns this (cue, class): {np.mean([s['owner_exists'] for s in with_r]):.2f}; "
                  f"the parent itself had been rewarded for this (cue, class): "
                  f"{np.mean([s['parent_won_here'] > 0 for s in with_r]):.2f}")
        parents = collections.Counter(s["parent"] for s in sp)
        top = parents.most_common(3)
        print(f"    distinct parents {len(parents)}; most splits from one parent: " + ", ".join(f"{p}: {n}" for p, n in top))
    if mg:
        never = [m for m in mg if not m["merged_rec"]["won"]]
        cross = [m for m in mg if m["merged_rec"]["won"] and m["survivor_rec"]["won"]
                 and dominant(m["merged_rec"]) != dominant(m["survivor_rec"])]
        same = [m for m in mg if m["merged_rec"]["won"] and m["survivor_rec"]["won"]
                and dominant(m["merged_rec"]) == dominant(m["survivor_rec"])]
        surv_never = [m for m in mg if not m["survivor_rec"]["won"]]
        general = [m for m in mg if len({k.split(":")[1] for k in m["survivor_rec"]["won"]}) >= 2]
        print(f"  merges {len(mg)}: merged register never rewarded {len(never) / len(mg):.2f}; both rewarded, different "
              f"(cue, class) {len(cross) / len(mg):.2f}; both rewarded, same (cue, class) {len(same) / len(mg):.2f}; "
              f"survivor never rewarded {len(surv_never) / len(mg):.2f}")
        print(f"    survivor rewarded in two or more classes (a generalist) {len(general) / len(mg):.2f}; wrong (never "
              f"rewarded, or into a generalist, or different (cue, class)) "
              f"{len({id(m) for m in never + general + cross}) / len(mg):.2f}")
        ages = [m["i"] - m["merged_rec"]["born"] for m in mg if m["merged_rec"]["born"] is not None]
        if ages:
            print(f"    merged register's age at the merge: median {np.median(ages):.0f} trials, at most 2 trials "
                  f"{np.mean(np.array(ages) <= 2):.2f}")


if __name__ == "__main__":
    if sys.argv[1] == "--summary":
        for p in sys.argv[2:]:
            summary(json.load(open(p)))
    else:
        main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]))

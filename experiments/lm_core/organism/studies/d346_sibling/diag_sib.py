"""d346 (DESIGN 11.118): the sibling search on the K-context world. Development; output only.

The world, order and organism of context_world_k.py (learning only), with each register's record from its birth
(rewards and failures by (cue, class), class = context mod 4) and every sibling search, split and recruitment recorded.
The wrappers read the organism and never change it, so the training numbers match context_world_k.py's for the same
seed, K, PER_COMBO and EXTRA_JSON.

Per sibling search (organism._recruit called from the sibling rule): the trial and pair, the routed register's row
match r and confidence, and what the race found: a newborn, an existing register (with whether it had been rewarded
for this (cue, class), had failed for it, and its own r here), or nothing.
Per target trial: rewarded, lit count, in use, the routed register, its r and confidence at the onset, whether the
trial was a sibling search, whether its stored answer changed (an answer rewrite).
At the end, THE FOLD: for every register rewarded for a target cue, its row's mean match over the last 8 readings of
each context (owned: >= the bar; foreign: <= -the bar), the classes of its owned contexts, and which registers answered
each (context, target) pair in the last quarter.

usage: python3 diag_sib.py SEED K OUT_PREFIX PER_COMBO EXTRA_JSON   ->  OUT_PREFIX.json, summary on stdout
       python3 diag_sib.py --summary OUT.json ...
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

KEEP_READINGS = 8


def main(seed, K, prefix, per_combo, extra, T=2):
    t0 = time.time()
    world = make_context_world_k(seed, K, T, width=64)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    body, filing = org.body, org.filing
    bar = float(getattr(org, "gain_bar", 0.5))

    rec = {}                                   # register -> {"born": trial, "won": Counter, "lost": Counter}
    now = {"i": -1, "kind": "", "c": -1, "t": -1, "cue": -1, "path": "race"}
    births = []                                # [trial, kind, cue, path, memories the cue had before]
    homes = collections.defaultdict(set)       # cue -> registers routed for it (alive)

    def fresh(m):
        rec[int(m)] = {"born": now["i"], "won": collections.Counter(), "lost": collections.Counter()}
        alive = sum(1 for r in homes[now["cue"]] if filing.in_use[r] and r != int(m))
        births.append([now["i"], now["kind"], now["cue"], now["path"], alive])

    seen = {"reg": None, "lit": []}
    orig_address = org._outcome_address

    def traced_address(register):
        slots = orig_address(register)
        seen["reg"], seen["lit"] = int(register), [int(s) for s in slots]
        return slots

    org._outcome_address = traced_address

    searches, splits = [], []
    orig_recruit = org._recruit

    def traced_recruit(cue, mask, parent):
        p = int(parent)
        cls = (now["cue"], now["c"] % 4)
        match = org._gain_match
        entry = {"i": now["i"], "kind": now["kind"], "c": now["c"], "t": now["t"], "parent": p,
                 "r": round(float(match[p]), 3), "conf": round(float(filing.confidence[p]), 3),
                 "bank_full": bool(filing.in_use.all())}
        was = filing.in_use.copy()
        now["path"] = "sibling"
        new = orig_recruit(cue, mask, parent)
        now["path"] = "race"
        entry["new"] = None if new is None else int(new)
        if new is not None:
            entry["newborn"] = not bool(was[new])
            if was[new]:
                r = rec.get(int(new), {"won": {}, "lost": {}})
                entry["won_here"] = int(r["won"].get(cls, 0))
                entry["lost_here"] = int(r["lost"].get(cls, 0))
                entry["r_new"] = round(float(match[new]), 3)
            else:
                fresh(new)
        searches.append(entry)
        return new

    org._recruit = traced_recruit

    orig_split = org._split_search

    def traced_split(cue, mask, parent=None):
        p = None if parent is None else int(parent)
        entry = {"i": now["i"], "kind": now["kind"], "c": now["c"], "t": now["t"], "parent": p,
                 "bank_full": bool(filing.in_use.all())}
        if p is not None and org._gain_match is not None:
            entry["r"] = round(float(org._gain_match[p]), 3)
            entry["conf"] = round(float(filing.confidence[p]), 3)
        new = orig_split(cue, mask, parent)
        entry["new"] = None if new is None else int(new)
        if new is not None:
            now["path"] = "split"
            fresh(new)
            now["path"] = "race"
        splits.append(entry)
        return new

    org._split_search = traced_split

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

    readings = {k: collections.deque(maxlen=KEEP_READINGS) for k in contexts}   # the gain tag at target onsets
    trials = []        # target trials: [i, ok, nlit, in_use, routed, r, conf, sibling, flip, c, t]
    wins = {"context": 0, "target": 0}

    def step(kind, i, c, t, cue, reward_fn):
        now.update(i=i, kind=kind, c=c, t=t, cue=cue)
        before = filing.in_use.copy()
        C_before = body.C.copy() if kind == "t" else None
        conf_before = None if filing.confidence is None else filing.confidence.copy()
        sib_before = filing.stats.get("sibling_failures", 0)
        seen["reg"], seen["lit"] = None, []
        noisy, mask = world.present(cue, rng, 1)
        ok = int(org.learn_from_reward(noisy[0], mask[0], reward_fn)[1])
        for m in np.flatnonzero(filing.in_use & ~before):
            if int(m) not in rec:
                fresh(m)
        for m in list(rec):
            if not filing.in_use[m]:
                rec.pop(m)
        m = seen["reg"]
        if m is not None:
            if m not in rec:
                fresh(m)
            (rec[m]["won"] if ok else rec[m]["lost"])[(cue, c % 4)] += 1
            homes[cue].add(int(m))
        if org.current_register is not None and int(org.current_register) in rec:
            homes[cue].add(int(org.current_register))
        if kind != "t":
            return ok, None
        if org._gain_tag is not None:
            readings[c].append(np.array(org._gain_tag, dtype=float))
        r = conf = -9.0
        flip = 0
        if m is not None and before[m]:
            r = float(org._gain_match[m]) if org._gain_match is not None else -9.0
            conf = float(conf_before[m]) if conf_before is not None else -9.0
            if filing.in_use[m]:
                units = body.register_units(m)
                flip = int(filing.stored_answer(C_before, units) != filing.stored_answer(body.C, units))
        sib = int(filing.stats.get("sibling_failures", 0) > sib_before)
        return ok, [i, ok, len(seen["lit"]), int(filing.in_use.sum()), -1 if m is None else int(m),
                    round(r, 3), round(conf, 3), sib, flip, c, t]

    for i, (c, t) in enumerate(order):
        wins["context"] += step("c", i, c, -1, c, lambda a, c=c: world.reward(c, a))[0]
        ok, row = step("t", i, c, t, t, lambda a, c=c, t=t: world.reward_after(c, t, a))
        wins["target"] += ok
        trials.append(row)
        if i % 2000 == 0:
            print(f"{i}/{len(order)} in_use {int(filing.in_use.sum())} sibling searches {len(searches)} "
                  f"splits {len(splits)} ({time.time() - t0:.0f}s)", flush=True)

    # --- the fold at the end ------------------------------------------------------------------------------------
    fold = []
    W = body.ctx_w
    for m, r in rec.items():
        tw = {k: v for k, v in r["won"].items() if k[0] in targets}
        if not tw or not filing.in_use[m]:
            continue
        cues = collections.Counter({k[0]: 0 for k in tw})
        for k, v in tw.items():
            cues[k[0]] += v
        cue = max(cues, key=cues.get)
        R = {k: float(np.mean([W[m] @ a for a in readings[k]])) if readings[k] else 0.0 for k in contexts}
        fold.append({"register": int(m), "cue": int(cue), "born": r["born"],
                     "owned": [k for k in contexts if R[k] >= bar], "foreign": [k for k in contexts if R[k] <= -bar],
                     "won": {f"{k[0]}:{k[1]}": v for k, v in r["won"].items()},
                     "lost": {f"{k[0]}:{k[1]}": v for k, v in r["lost"].items()},
                     "row_length": round(float(np.linalg.norm(W[m])), 3)})
    training = {k: v / len(order) for k, v in wins.items()}
    out = {"seed": seed, "K": K, "per_combo": per_combo, "extra": extra, "training": training, "bar": bar,
           "searches": searches, "splits": splits, "trials": trials, "fold": fold, "births": births,
           "registers": {str(m): {"born": r["born"], "won": {f"{k[0]}:{k[1]}": v for k, v in r["won"].items()},
                                  "lost": {f"{k[0]}:{k[1]}": v for k, v in r["lost"].items()}}
                         for m, r in rec.items() if filing.in_use[m]},
           "stats": {k: v for k, v in filing.stats.items() if isinstance(v, (int, float))},
           "in_use": int(filing.in_use.sum()), "seconds": time.time() - t0}
    with open(prefix + ".json", "w") as f:
        json.dump(out, f)
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    summary(out)


def summary(o):
    tr = np.array(o["trials"], dtype=float)
    se, sp, fold, K = o["searches"], o["splits"], o["fold"], o["K"]
    print(f"== seed {o['seed']}, K {K}, per combo {o['per_combo']}: trained {o['training']}, in use {o['in_use']}")
    q = len(tr) // 4
    for k in range(4):
        part = tr[k * q:(k + 1) * q]
        lo, hi = part[0, 0], part[-1, 0]
        ns = [s for s in se if lo <= s["i"] <= hi]
        print(f"  quarter {k + 1}: rewarded {part[:, 1].mean():.2f}, multi-lit {(part[:, 2] > 1).mean():.3f}, "
              f"none-lit {(part[:, 2] == 0).mean():.3f}, in use {int(part[-1, 3])}, "
              f"splits {sum(1 for s in sp if lo <= s['i'] <= hi)}, sibling searches {len(ns)} "
              f"(newborn {sum(1 for s in ns if s.get('newborn'))}, existing "
              f"{sum(1 for s in ns if s['new'] is not None and not s.get('newborn'))}, none "
              f"{sum(1 for s in ns if s['new'] is None)}), answer rewrites {int(part[:, 8].sum())}")
    if se:
        ex = [s for s in se if s["new"] is not None and not s.get("newborn")]
        if ex:
            print(f"  existing siblings found: rewarded for this (cue, class) before {np.mean([s['won_here'] > 0 for s in ex]):.2f}, "
                  f"failed it before {np.mean([s['lost_here'] > 0 for s in ex]):.2f}, own r here median "
                  f"{np.median([s['r_new'] for s in ex]):+.2f}")
        rr = np.array([s["r"] for s in se])
        print(f"  routed r at a sibling search: quantiles 10/50/90 " + " ".join(f"{x:+.2f}" for x in np.quantile(rr, [0.1, 0.5, 0.9]))
              + f"; by kind: target {sum(s['kind'] == 't' for s in se)}, context {sum(s['kind'] == 'c' for s in se)}")
    fail = (tr[:, 1] == 0) & (tr[:, 4] >= 0) & (tr[:, 6] > -9)
    if fail.any():
        print(f"  routed target failures {int(fail.sum())}: sibling searches {int(tr[fail, 7].sum())}; "
              f"of the rest, confident (>= 0.4) {np.mean(tr[fail & (tr[:, 7] == 0), 6] >= 0.4):.2f}")
    last = tr[3 * q:]
    targets = sorted({int(x) for x in tr[:, 10]})
    for t in targets:
        sel = last[last[:, 10] == t]
        by_class = collections.defaultdict(set)
        for row in sel:
            by_class[int(row[9]) % 4].add(int(row[4]))
        regs = {int(x) for x in sel[:, 4]}
        mems = [f for f in fold if f["cue"] == t]
        print(f"  target {t}: last quarter rewarded {sel[:, 1].mean():.2f}, answered by {len(regs)} registers "
              f"(per class " + ", ".join(f"{c}: {len(by_class[c])}" for c in range(4)) + f"); memories rewarded for it {len(mems)}")
        if mems:
            owned = [len(f["owned"]) for f in mems]
            pur = [max(collections.Counter(k % 4 for k in f["owned"]).values()) / len(f["owned"]) for f in mems if f["owned"]]
            print(f"    owned contexts per memory: median {np.median(owned):.0f}, max {max(owned)}; purity (owned in one class) "
                  f"median {np.median(pur) if pur else float('nan'):.2f}, min {min(pur) if pur else float('nan'):.2f}; "
                  f"row length median {np.median([f['row_length'] for f in mems]):.2f}")
    if o.get("births"):
        b = o["births"]
        for path in ("race", "sibling", "split"):
            bp = [x for x in b if x[3] == path]
            if bp:
                print(f"  births by {path}: {len(bp)} (target cue {sum(x[1] == 't' for x in bp)}, context cue "
                      f"{sum(x[1] == 'c' for x in bp)}); the cue already had a memory {np.mean([x[4] > 0 for x in bp]):.2f}")
    if o.get("registers"):
        per_cue = collections.Counter()
        for r in o["registers"].values():
            seen_cues = collections.Counter()
            for k, v in list(r["won"].items()) + list(r["lost"].items()):
                seen_cues[int(k.split(":")[0])] += v
            per_cue["none" if not seen_cues else ("target" if max(seen_cues, key=seen_cues.get) >= o["K"] else "context")] += 1
        print(f"  registers in use by their main cue: " + ", ".join(f"{k} {v}" for k, v in per_cue.items()))
    st = o["stats"]
    print("  counters: " + ", ".join(f"{k} {st.get(k, 0)}" for k in
          ("sibling_failures", "sibling_new", "sibling_existing", "sibling_none", "context_splits", "evictions",
           "outcome_lit_multi", "outcome_lit_none")))


if __name__ == "__main__":
    if sys.argv[1] == "--summary":
        for p in sys.argv[2:]:
            summary(json.load(open(p)))
    else:
        main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]))

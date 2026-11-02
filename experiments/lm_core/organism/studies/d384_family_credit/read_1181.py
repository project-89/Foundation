"""11.181: read the screen against its lines (read-only). For each run in DIR (ARM_D32_SEED.json and its trace): the
evaluation and nulls, the training by eighths and STABLE (from the third eighth no eighth more than 0.10 below an
earlier best), the target homes in the last quarter, the births by path and the guard's and the family credit's
counters, and family.py's second-half statistics (the family's top row a right-class home; the best right-class row's
lead). Then each arm against the line: mean over 105-107 at least 0.75, above from scratch (0.581, 0.503, 0.419) on 3
of 3, nulls at most 0.30. usage: python3 read_1181.py DIR"""
import glob
import json
import os
import sys
from collections import Counter, defaultdict

import numpy as np

SCRATCH = {105: 0.581, 106: 0.503, 107: 0.419, 108: 0.617}
D = sys.argv[1]


def eighths(curve):
    c = np.asarray(curve, float)
    return [float(x.mean()) for x in np.array_split(c, 8)] if len(c) else []


def stable(e):
    """11.181's wording (11.155's form): from the third eighth no eighth more than 0.10 below an earlier best."""
    return all(e[i] >= max(e[:i]) - 0.10 for i in range(2, len(e)))


def stable_1164(e, trace):
    """11.164's STABLE, for comparison: no lock-in (no training trial whose presentations all went to three or fewer
    homes) and no late fall (the last eighth within 0.10 of the best eighth)."""
    if e and e[-1] < max(e) - 0.10:
        return False
    if trace is not None and os.path.exists(trace):
        pres = np.load(trace)["pres"]
        tr = pres[:, 5] == 1
        t, h = pres[tr, 0].astype(int), pres[tr, 3].astype(int)
        return not any(len(set(h[t == k])) <= 3 for k in np.unique(t))
    return True


def trace_stats(path):
    z = np.load(path)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)
    TT = T[T[:, 0] < n_train]
    last = TT[TT[:, 0] >= n_train * 3 // 4]
    homes = len(set(map(tuple, last[:, [3, 4]])))
    MA, MT = z["match_all"], z["match_trial"].astype(int)
    by_trial = {int(r[0]): r for r in T}
    idx = np.flatnonzero((MT < n_train) & (MT >= n_train // 2))
    win = TT[TT[:, 0] >= n_train // 2]
    fam, rew = defaultdict(set), defaultdict(Counter)
    for (tr, c, ch, tg, h, r) in win:
        fam[tg].add(h)
        if r:
            rew[(tg, h)][c % 4] += 1
    main = {k: v.most_common(1)[0][0] for k, v in rew.items()}
    top_right, lead = [], []
    for i in idx:
        tr, c, ch, tg, h, r = by_trial[int(MT[i])]
        F = sorted(fam[tg])
        m = MA[i, F]
        right = [f for f in F if main.get((tg, f)) == c % 4]
        top_right.append(F[int(np.argmax(m))] in right)
        wrong = [f for f in F if f not in right]
        if right and wrong:
            lead.append(max(MA[i, f] for f in right) - max(MA[i, f] for f in wrong))
    return homes, float(np.mean(top_right)) if top_right else float("nan"), float(np.mean(lead)) if lead else float("nan")


KEYS = ("born_race", "born_novelty", "born_recruit", "born_split", "sibling_failures", "recruits_new", "recruits_existing",
        "guard_family", "guard_spare", "guard_waits", "guard_unlit", "family_up", "family_down", "family_fail",
        "phys_gate_opened")
arms = defaultdict(dict)
for p in sorted(glob.glob(os.path.join(D, "*_D32_*.json"))):
    name = os.path.basename(p)[:-5]
    arm, _, seed = name.rpartition("_D32_")
    d = json.load(open(p))
    e = eighths(d.get("train_curve", []))
    tr = p + ".trace.npz"
    homes, top, lead = trace_stats(tr) if os.path.exists(tr) else (None, float("nan"), float("nan"))
    st = d.get("stats", {})
    row = {"eval": d["eval"]["target"], "shuffled": d["shuffled"]["target"], "frozen": d["frozen"]["target"],
           "stable": stable(e), "stable_1164": stable_1164(e, tr), "eighths": e, "homes": homes, "top": top,
           "lead": lead}
    arms[arm][int(seed)] = row
    print(f"{arm:5s} {seed}: eval {row['eval']:.3f} (nulls {row['shuffled']:.3f}/{row['frozen']:.3f}) STABLE {row['stable']} (11.164's {row['stable_1164']}) "
          f"eighths {' '.join(f'{x:.2f}' for x in e)} | target homes (last quarter) {homes} | top row right-class "
          f"{top:.2f}, lead {lead:+.2f}")
    print("        " + " ".join(f"{k}={st[k]}" for k in KEYS if k in st))
print()
for arm, runs in arms.items():
    seeds = [s for s in (105, 106, 107) if s in runs]
    if len(seeds) < 3:
        print(f"{arm}: {len(seeds)} of 3 seeds so far")
        continue
    ev = [runs[s]["eval"] for s in seeds]
    above = sum(runs[s]["eval"] > SCRATCH[s] for s in seeds)
    nulls = max(max(runs[s]["shuffled"], runs[s]["frozen"]) for s in seeds)
    ok = np.mean(ev) >= 0.75 and above == 3 and nulls <= 0.30
    print(f"{arm}: mean {np.mean(ev):.3f} (line 0.75), above from scratch on {above} of 3, nulls at most {nulls:.3f}: "
          f"{'LIFTS 32 BACK' if ok else 'does not lift'}; STABLE on {sum(runs[s]['stable'] for s in seeds)} of 3")

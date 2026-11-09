"""analyze2.py RUNS_DIR DETAIL.json ...: who is the second lit slot, and does the whole lit-only inhibition certify?
For each owner recall with a slot other than the winner lit at the winner's weakest moment (or at the window's end):
  - FAMILY, SAME CLASS: the slot is one of the target's memories (RUN.json registers[target]) and wins with the right
    answer for the same (class, target) somewhere in the evaluation rows (trace ck{per_combo}_rows) - a duplicate home
    serving the same answer;
  - FAMILY, OTHER CLASS: one of the target's memories that never answers this class right in the evaluation;
  - CONTEXT: a context cue's register; FILLER: a filler cue's register; OTHER: neither.
Then the certificate both ways: the line's (the winner's inhibition alone, read_cert) and the substrate's whole lit-only
inhibition (8 x the summed lit power of every lit register; budget_total). Post hoc, development, no line."""
import collections
import json
import os
import sys

import numpy as np

runs = sys.argv[1]
for path in sys.argv[2:]:
    o = json.load(open(path))
    run_json = os.path.join(runs, o["run"])
    r = json.load(open(run_json))
    K = int(r["K"])
    regs = {int(k): set(v) for k, v in r["registers"].items()}
    contexts = set().union(*(regs.get(c, set()) for c in range(K)))
    targets = {t: regs.get(t, set()) for t in (K, K + 1)}
    fillers = set().union(*(v for k, v in regs.items() if k >= K + 2))
    rows = np.asarray(np.load(run_json + ".trace.npz", allow_pickle=True)[f"ck{int(r['per_combo'])}_rows"])
    serves = collections.defaultdict(set)                       # slot -> {(class, target)} it answered right
    for x in rows:
        c, t, win, act, ok = (int(v) for v in x[[0, 1, 3, 4, 5]])
        if ok:
            serves[win].add((c % 4, t))

    def kind(s, unit):
        t = unit[1]
        if s in targets.get(t, set()):
            return "family, same class" if tuple(unit) in serves.get(s, set()) else "family, other class"
        if s in contexts:
            return "context"
        if s in fillers:
            return "filler"
        if any(s in v for v in targets.values()):
            return "other target's memory"
        return "other"

    d = o["detail"]
    fam = {t: len(v) for t, v in targets.items()}
    print(f"== {o['run']}: {len(d)} owner recalls; memories per target {fam}; certified (line) {o['share_certified']:.3f}"
          f", with the whole lit inhibition {np.mean([x['certified_total'] for x in d]):.3f}")
    for key, label in (("lit_at_min_other", "at the winner's weakest moment"), ("end_lit_other", "at the window's end")):
        g = [x for x in d if x[key]]
        kinds = collections.Counter(kind(s, x["unit"]) for x in g for s in x[key])
        print(f"  second slot lit {label}: {len(g)} recalls; slots by kind {dict(kinds)}")
    for has in (True, False):
        g = [x for x in d if bool(x["lit_at_min_other"]) == has]
        if not g:
            continue
        P = np.array([x["P_rec"] for x in g])
        tot = np.array([x["lit_total_min"] for x in g])
        print(f"  {'with' if has else 'without'} a second slot lit at the minimum: n {len(g)}; winner P_rec 5/50% "
              f"{np.percentile(P, 5):.2f}/{np.percentile(P, 50):.2f}; total lit power 5/50% {np.percentile(tot, 5):.2f}/"
              f"{np.percentile(tot, 50):.2f}; certified line {np.mean([x['certified'] for x in g]):.3f}, whole "
              f"{np.mean([x['certified_total'] for x in g]):.3f}")
    unc = [x for x in d if not x["certified_total"]]
    print(f"  not certified even with the whole lit inhibition: {len(unc)}")
    for x in sorted(unc, key=lambda x: x["lit_total_min"])[:6]:
        print(f"    row {x['row']} unit {x['unit']} P_rec {x['P_rec']:.2f} total {x['lit_total_min']:.2f} (start "
              f"{x['winner_power_start']:.2f}) lhs {x['lhs']:.2f} budget_total {x['budget_total']:.2f}; at min "
              f"{[(s, kind(s, x['unit'])) for s in x['lit_at_min_other']]}")

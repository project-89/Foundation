"""d334 diagnosis (DESIGN 11.113; development): why some seeds start learning late at K = 8. Reads trace_k8.py outputs
(bit-identical replays) and prints, per target: every memory that won it, when it was born (a split) or first won,
its wins and rewards by window, and when it first won and was first rewarded in each context; and per window the
target accuracy and the share of wins taken by the target's first memory (its parent).
usage: python3 onset.py TRACE.json [WINDOWS]"""
import json
import sys
from collections import defaultdict

import numpy as np

r = json.load(open(sys.argv[1]))
nwin = int(sys.argv[2]) if len(sys.argv) > 2 else 16
log = r["trial_log"]                       # [trial, context, target, action, ok, winner]
n = len(log)
edges = [i * n // nwin for i in range(nwin + 1)]
born = {}
for s in r["splits"]:
    for ch in s["child"]:
        born[ch] = (s["trial"], s["context"], s["target"])
print(f"seed {r['seed']} K {r['K']}: {n} target trials, {len(r['splits'])} splits, replay matches: "
      f"{r['replay_matches_d331']}")
for t in sorted({x[2] for x in log}):
    rows = [x for x in log if x[2] == t]
    winners = defaultdict(list)
    for x in rows:
        winners[x[5]].append(x)
    first = min(winners, key=lambda m: winners[m][0][0])
    acc = [np.mean([x[4] for x in rows if edges[w] <= x[0] < edges[w + 1]] or [np.nan]) for w in range(nwin)]
    share = [np.mean([x[5] == first for x in rows if edges[w] <= x[0] < edges[w + 1]] or [np.nan]) for w in range(nwin)]
    print(f"\n== target {t}: parent {first}; accuracy by window " + " ".join(f"{a:.2f}" for a in acc))
    print("   parent's share of wins " + " ".join(f"{a:.2f}" for a in share))
    for m in sorted(winners, key=lambda m: winners[m][0][0]):
        ws = winners[m]
        b = born.get(m)
        by_w = [sum(1 for x in ws if edges[w] <= x[0] < edges[w + 1]) for w in range(nwin)]
        ok_w = [sum(x[4] for x in ws if edges[w] <= x[0] < edges[w + 1]) for w in range(nwin)]
        ctx_first = {}
        for x in ws:
            c = x[1]
            ctx_first.setdefault(c, [x[0], None])
            if x[4] and ctx_first[c][1] is None:
                ctx_first[c][1] = x[0]
        mem = r["memories"].get(f"{t}:{m}", {})
        print(f"   memory {m}: " + (f"born at trial {b[0]} in context {b[1]} (split on target {b[2]})" if b else
                                    f"first win at trial {ws[0][0]}")
              + f"; final row {mem.get('row_length')}, confidence {mem.get('confidence')}")
        print("      wins by window    " + " ".join(f"{v:3d}" for v in by_w))
        print("      rewards by window " + " ".join(f"{v:3d}" for v in ok_w))
        print("      context: (first win, first reward) " + ", ".join(
            f"{c}: ({fw}, {fr})" for c, (fw, fr) in sorted(ctx_first.items())))

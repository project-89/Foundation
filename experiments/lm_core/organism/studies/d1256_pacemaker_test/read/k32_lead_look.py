"""Post hoc, descriptive (after the judge was read; nothing is judged here): where the gain lead is missing in the
K = 32 runs. Uses race_k32.py's own definitions (family, class, bar gain), unit by unit (class, target).
usage: k32_lead_look.py RUN.json [...]"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np


def gain_bar(m):
    lift = np.clip((m - 0.15) / 0.15, 0.0, 1.0)
    drop = np.clip((-m - 0.15) / 0.15, 0.0, 1.0)
    return 0.85 + 0.55 * lift - 0.25 * drop


def look(run):
    pj = json.load(open(run + ".probe.json"))
    d = np.load(run + ".trace.npz")
    pres, rows, M = d["pres"].astype(int), d["rows"].astype(int), d["match"].astype(float)
    n_trials = int(pres[:, 0].max()) + 1
    ctx = {int(x[0]): int(x[2]) for x in pres[pres[:, 1] == 0]}
    tg = pres[pres[:, 1] == 1]
    fam = {int(t): {int(h) for h, n in Counter(tg[tg[:, 2] == t, 3].tolist()).items() if n >= 2}
           for t in np.unique(tg[:, 2])}
    cls, src = {}, {}
    tally2, tallyA, wins2 = defaultdict(Counter), defaultdict(Counter), Counter()
    for name, part in (("second half", tg[:, 0] >= n_trials // 2), ("whole", np.ones(len(tg), bool))):
        ans = defaultdict(Counter)
        for x in tg[part]:
            if name == "second half":
                wins2[(int(x[2]), int(x[3]))] += 1
            if x[4]:
                ans[(int(x[2]), int(x[3]))][ctx[int(x[0])] % 4] += 1
        for key, v in ans.items():
            (tally2 if name == "second half" else tallyA)[key] = v
            if key not in cls:
                cls[key], src[key] = v.most_common(1)[0][0], name
    unit = defaultdict(lambda: defaultdict(list))
    for i in range(len(rows)):
        c, t, w = int(rows[i, 0]), int(rows[i, 1]), int(rows[i, 3])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        if not right:
            continue
        gr = max(gain_bar(M[i, h]) for h in right)
        tw = max(wrong, key=lambda h: gain_bar(M[i, h])) if wrong else -1
        gw = gain_bar(M[i, tw]) if wrong else 0.0
        u = unit[(c % 4, t)]
        u["lead"].append(gr - gw >= 0.15 - 1e-12)
        u["gr"].append(gr)
        u["gw"].append(gw)
        u["mw"].append(M[i, tw] if wrong else np.nan)
        u["tw"].append(tw)
        u["w"].append(w)
        u["ok"].append(int(rows[i, 5]))
    print(run.split("/")[-1], "registers", pj["registers"], "trials", n_trials,
          "homes classed from the whole run (no right answer in the second half):",
          sum(1 for k in src if src[k] == "whole"), "of", len(src))
    for key in sorted(unit):
        u = unit[key]
        tops = Counter(u["tw"]).most_common(2)
        desc = []
        for h, n in tops:
            k = (key[1], h)
            eval_wins = sum(1 for i in range(len(rows)) if int(rows[i, 3]) == h)
            desc.append(f"home {h} (top on {n}; classed {cls.get(k)} from the {src.get(k)}; right answers by class, "
                        f"second half {dict(tally2.get(k, {}))}, whole {dict(tallyA.get(k, {}))}; wins in the second "
                        f"half {wins2.get(k, 0)}; wins in the evaluation {eval_wins})")
        print(f"  class {key[0]} target {key[1]}: onsets {len(u['lead'])}  lead>=0.15 {np.mean(u['lead']):.3f}  "
              f"right gain {np.mean(u['gr']):.3f}  top wrong gain {np.mean(u['gw']):.3f}  its match {np.nanmean(u['mw']):+.3f}  "
              f"accuracy {np.mean(u['ok']):.3f}")
        if np.mean(u["lead"]) < 0.99:
            for s in desc:
                print("      top wrong-class " + s)


for r in sys.argv[1:]:
    look(r)

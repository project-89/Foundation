"""11.155/11.156's cascade statistics (studies/d378_long/probes_1155/cascade.py), ported to the ladder's traces
(run_probe.py: pres = trial, pos, cue, winner, 1; the outcomes from the run's train_curve). Post hoc, no line.
Per run: training by sixteenths; the largest fall below an earlier best (from the 3rd); errors by kind (cue-mate home,
right home wrong answer, other homes); P(own-class answer wrong | the home's previous win was stolen / own right / own
wrong); the victim loop (own wrong after own wrong / after own right) and the stolen-to-right ratio; own-class wrong
answers and stolen wins by sixteenth.
usage: cascade_ladder.py RUN.json ..."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

NB = 16
rows = []
for run in sys.argv[1:]:
    r = json.load(open(run))
    z = np.load(run + ".trace.npz", allow_pickle=True)
    p = np.asarray(z["pres"])
    D = int(np.asarray(z["meta"])[2])
    rew = np.asarray(r["train_curve"], int)
    n_train = len(rew)
    m0, mD = p[:, 1] == 0, p[:, 1] == D
    ctx = np.full(n_train, -1); ctx[p[m0, 0]] = p[m0, 2]
    tg = np.full(n_train, -1); tg[p[mD, 0]] = p[mD, 2]
    th = np.full(n_train, -1); th[p[mD, 0]] = p[mD, 3]
    size = n_train // NB
    curve = [float(rew[b * size:(b + 1) * size].mean()) for b in range(NB)]
    fall = max(max(curve[:b]) - curve[b] for b in range(2, NB))
    d = defaultdict(Counter)
    for n in range(n_train // 2, n_train):
        if rew[n] == 1:
            d[(ctx[n] % 4, tg[n])][th[n]] += 1
    owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
    inv = {v: k for k, v in owner.items()}
    mate_err = right_wrong = stray = 0
    ev = defaultdict(list)
    for n in range(n_train):
        h, key = int(th[n]), (int(ctx[n]) % 4, int(tg[n]))
        r_ = owner.get(key)
        if rew[n] == 0:
            mates = {hh for (c, q), hh in owner.items() if q == tg[n] and hh != r_}
            if h in mates:
                mate_err += 1
            elif h == r_:
                right_wrong += 1
            else:
                stray += 1
        if h in inv:
            ev[h].append((n, ("own_ok" if rew[n] == 1 else "own_bad") if owner.get(key) == h else "stolen"))
    after = {"stolen": [], "own_ok": [], "own_bad": []}
    for h, seq in ev.items():
        for (n1, k1), (n2, k2) in zip(seq, seq[1:]):
            if k2 != "stolen":
                after[k1].append(k2 == "own_bad")
    ps = {k: (np.mean(v) if v else float("nan"), len(v)) for k, v in after.items()}
    victim = ps["own_bad"][0] / ps["own_ok"][0] if ps["own_ok"][0] > 0 else float("nan")
    stolen = ps["stolen"][0] / ps["own_ok"][0] if ps["own_ok"][0] > 0 else float("nan")
    ob = np.zeros(NB, int); st = np.zeros(NB, int)
    for h, seq in ev.items():
        for n, k in seq:
            b = min(n // size, NB - 1)
            ob[b] += k == "own_bad"; st[b] += k == "stolen"
    name = run.split("/")[-1].replace(".json", "")
    print(f"== {name} (D {D}; eval {r['eval']['target']:.3f})")
    print("  training by sixteenths", [round(c, 2) for c in curve], f"| largest fall {fall:.2f}")
    print(f"  owners {len(owner)}; errors {int((rew == 0).sum())}: cue-mate {mate_err}, right home wrong {right_wrong}, "
          f"other homes {stray}")
    print("  P(own wrong | prev stolen) %.3f (n %d), | own right %.3f (n %d), | own wrong %.3f (n %d)"
          % (ps["stolen"][0], ps["stolen"][1], ps["own_ok"][0], ps["own_ok"][1], ps["own_bad"][0], ps["own_bad"][1]))
    print(f"  victim loop {victim:.2f}; stolen-to-right {stolen:.2f}")
    print("  own-class wrong by sixteenth", ob.tolist())
    print("  stolen wins by sixteenth    ", st.tolist())
    rows.append((name, D, r["eval"]["target"], fall, victim, stolen, mate_err, right_wrong, stray))
print("| run | D | eval | largest fall | victim loop | stolen-to-right | cue-mate errors | right home wrong | other |")
print("|---|---|---|---|---|---|---|---|---|")
for x in rows:
    print(f"| {x[0]} | {x[1]} | {x[2]:.3f} | {x[3]:.2f} | {x[4]:.2f} | {x[5]:.2f} | {x[6]} | {x[7]} | {x[8]} |")

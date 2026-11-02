"""11.180 groundwork (read-only): how the target's homes churn at 32 back, from the traces (pres: trial, pos, cue, home,
g, training). usage: python3 churn.py TRACE.npz [...]"""
import sys
import numpy as np
from collections import Counter, defaultdict

for path in sys.argv[1:]:
    z = np.load(path, allow_pickle=True)
    P = z["pres"].astype(int)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)           # trial, ctx, ctx_home, tgt, home, rewarded
    tr = P[P[:, 5] == 1]
    # birth: the first presentation at which a register is anyone's home (race winner)
    first = {}
    for t, pos, q, h, g, f in tr:
        if h not in first:
            first[h] = (t, pos, q)
    tgt_born = [h for h, (t, pos, q) in first.items() if pos == depth]
    TT = T[T[:, 0] < n_train]
    n = len(TT)
    quarters = np.array_split(np.arange(n), 4)
    out = []
    for qi, idx in enumerate(quarters):
        sub = TT[idx]
        homes = set(sub[:, 4])
        right = sub[:, 5].mean()
        # per (target, context): the homes serving it and the share of the most common
        own = []
        switches = 0
        pairs = 0
        for (tg, c) in set(map(tuple, sub[:, [3, 1]])):
            hs = sub[(sub[:, 3] == tg) & (sub[:, 1] == c), 4]
            cnt = Counter(hs)
            own.append(cnt.most_common(1)[0][1] / len(hs))
            switches += int(np.sum(hs[1:] != hs[:-1]))
            pairs += max(len(hs) - 1, 0)
        # per (target, class): distinct homes, and homes per class
        per_class = []
        for tg in set(sub[:, 3]):
            for k in range(4):
                hs = sub[(sub[:, 3] == tg) & (sub[:, 1] % 4 == k), 4]
                per_class.append(len(set(hs)))
        # a home serving several classes (wrong for some)
        classes_of = defaultdict(set)
        for row in sub:
            classes_of[(row[3], row[4])].add(row[1] % 4)
        multi = np.mean([len(v) for v in classes_of.values()])
        out.append(f"q{qi + 1}: right {right:.2f} homes {len(homes)} owner share {np.mean(own):.2f} "
                   f"switch rate {switches / max(pairs, 1):.2f} homes per class {np.mean(per_class):.1f} "
                   f"classes per home {multi:.2f}")
    # births of target homes by quarter of training
    bq = Counter(min(3, int(4 * first[h][0] / n_train)) for h in tgt_born)
    print(f"{path.split('/')[-1]} (seed {seed}, depth {depth}, per {per}): target-born homes {len(tgt_born)} "
          f"by quarter {[bq.get(i, 0) for i in range(4)]}")
    for line in out:
        print("   ", line)

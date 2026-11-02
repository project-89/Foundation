"""11.180 groundwork (read-only): within the target's family (the homes that served it in the window), at the traced
target onsets (every 4th training trial): does the race follow the rows? Is the right-class home's row the family's
highest? How many family homes are fully lifted (match >= bar + ramp = 0.30)?"""
import sys
import numpy as np
from collections import Counter, defaultdict

LIFT = 0.30
for path in sys.argv[1:]:
    z = np.load(path, allow_pickle=True)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)
    by_trial = {int(r[0]): r for r in T}
    MA, MT = z["match_all"], z["match_trial"].astype(int)
    print(f"{path.split('/')[-1]}:")
    tr_idx = np.flatnonzero(MT < n_train)
    for qi, idx in enumerate(np.array_split(tr_idx, 4)):
        lo, hi = MT[idx[0]], MT[idx[-1]]
        win = T[(T[:, 0] >= lo) & (T[:, 0] <= hi)]
        fam = defaultdict(set)
        rew = defaultdict(Counter)
        for (tr, c, ch, tg, h, r) in win:
            fam[tg].add(h)
            if r:
                rew[(tg, h)][c % 4] += 1
        main = {k: v.most_common(1)[0][0] for k, v in rew.items()}
        top_is_winner = top_is_right = winner_right_class = lifted = n = 0
        gap = []
        for i in idx:
            tr, c, ch, tg, h, r = by_trial[int(MT[i])]
            F = sorted(fam[tg])
            m = MA[i, F]
            top = F[int(np.argmax(m))]
            right = [f for f in F if main.get((tg, f)) == c % 4]
            top_is_winner += int(top == h)
            top_is_right += int(top in right)
            winner_right_class += int(h in right)
            lifted += int(np.sum(m >= LIFT))
            if right:
                best_right = max(MA[i, f] for f in right)
                wrong = [f for f in F if f not in right]
                if wrong:
                    gap.append(best_right - max(MA[i, f] for f in wrong))
            n += 1
        print(f"  q{qi + 1}: family {np.mean([len(v) for v in fam.values()]):.1f} | race winner = family's top row "
              f"{top_is_winner / n:.2f} | top row is a right-class home {top_is_right / n:.2f} | winner right-class "
              f"{winner_right_class / n:.2f} | fully lifted per onset {lifted / n:.1f} | best right - best wrong row "
              f"{np.mean(gap):+.2f} (>0 on {np.mean(np.array(gap) > 0):.2f})")

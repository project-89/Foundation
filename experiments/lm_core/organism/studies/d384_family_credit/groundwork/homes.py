"""11.181 groundwork (read-only): each target home's life in a trace: first and last trial served, trials served,
rewarded classes, right rate by class; and per quarter which class each home serves best."""
import sys
import numpy as np
from collections import Counter, defaultdict
for path in sys.argv[1:]:
    z = np.load(path)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)
    TT = T[T[:, 0] < n_train]
    print(f"== {path.split('/')[-1]}: training trials {n_train}")
    for tg in sorted(set(TT[:, 3])):
        S = TT[TT[:, 3] == tg]
        homes = sorted(set(S[:, 4]), key=lambda h: S[S[:, 4] == h][0, 0])
        print(f" target {tg}: {len(homes)} homes")
        for h in homes:
            H = S[S[:, 4] == h]
            rc = Counter(H[H[:, 5] == 1][:, 1] % 4)
            byc = {k: (int(((H[:, 1] % 4) == k).sum()), float(H[(H[:, 1] % 4) == k][:, 5].mean()) if ((H[:, 1] % 4) == k).any() else 0) for k in range(4)}
            q = [int(((H[:, 0] >= a) & (H[:, 0] < b)).sum()) for a, b in zip(np.linspace(0, n_train, 5)[:-1], np.linspace(0, n_train, 5)[1:])]
            print(f"   home {h:3d}: trials {H[0,0]:5d}-{H[-1,0]:5d}, served {len(H):4d} by quarter {q}, rewarded classes {dict(rc)}, "
                  f"by class (n, right) " + " ".join(f"{k}:{n}/{r:.2f}" for k, (n, r) in byc.items() if n))

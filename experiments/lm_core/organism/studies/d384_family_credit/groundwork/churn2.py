"""11.180 groundwork (read-only): are the target's homes picked in the wrong context (race), or do their answers move?
Per quarter of training: rewarded classes per home; share of a home's presentations in its main rewarded class; right
rate when the home is in its main class vs out of it; tgt_match (row match of the winner vs the best other row)."""
import sys
import numpy as np
from collections import Counter, defaultdict

for path in sys.argv[1:]:
    z = np.load(path, allow_pickle=True)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)           # trial, ctx, ctx_home, tgt, home, rewarded
    M = z["tgt_match"]
    keep = T[:, 0] < n_train
    TT, MM = T[keep], M[keep]
    print(f"{path.split('/')[-1]}:")
    for qi, idx in enumerate(np.array_split(np.arange(len(TT)), 4)):
        sub, msub = TT[idx], MM[idx]
        rew_classes = defaultdict(Counter)
        allp = defaultdict(list)
        for (tr, c, ch, tg, h, r) in sub:
            allp[(tg, h)].append((c % 4, r))
            if r == 1:
                rew_classes[(tg, h)][c % 4] += 1
        n_rc = [len(v) for v in rew_classes.values()]
        main_share, r_in, r_out, n_in, n_out = [], 0, 0, 0, 0
        for key, lst in allp.items():
            if key not in rew_classes:
                continue
            main = rew_classes[key].most_common(1)[0][0]
            ins = [r for k, r in lst if k == main]
            outs = [r for k, r in lst if k != main]
            main_share.append(len(ins) / len(lst))
            r_in += sum(ins); n_in += len(ins); r_out += sum(outs); n_out += len(outs)
        print(f"  q{qi + 1}: rewarded classes per home {np.mean(n_rc):.2f} | main-class share {np.mean(main_share):.2f} | "
              f"right in main class {r_in / max(n_in, 1):.2f} (n {n_in}), out of it {r_out / max(n_out, 1):.2f} (n {n_out}) | "
              f"winner row {np.nanmean(msub[:, 0]):+.2f} best other {np.nanmean(msub[:, 1]):+.2f}")

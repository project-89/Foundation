"""Read probe_trace.py's OUT.trace.npz (DESIGN 11.149; development). Prints, over training quarters and the normal
evaluation: the write gate's channel at each place in the trial; the context's bells at the target onset against the
other slots' and the fillers' homes', by rate; whether the onset reading carries the context (nearest class mean,
leave one out, over the 8 contexts; chance 0.125), whole and by rate block; the target home's row match against the
best other row; the reward; how many homes the contexts, fillers and targets used.
usage: python3 analyze_trace.py OUT.trace.npz [...]"""
import sys

import numpy as np

RATES = ("1", "1/3", "1/9", "1/27", "1/81", "1/243")


def loo_centroid(X, y):
    """Leave-one-out nearest-class-mean accuracy (cosine on unit rows)."""
    X = X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)
    classes = np.unique(y)
    sums = {c: X[y == c].sum(0) for c in classes}
    counts = {c: int((y == c).sum()) for c in classes}
    right = 0
    for i in range(len(y)):
        best, bc = -np.inf, None
        for c in classes:
            s, n = sums[c], counts[c]
            if c == y[i]:
                s, n = s - X[i], n - 1
            if n == 0:
                continue
            mu = s / n
            v = float(X[i] @ mu) / max(float(np.linalg.norm(mu)), 1e-12)
            if v > best:
                best, bc = v, c
        right += int(bc == y[i])
    return right / len(y)


for path in sys.argv[1:]:
    z = np.load(path)
    seed, depth, per_combo, n_train, n_eval = (int(v) for v in z["meta"])
    print(f"== {path.split('/')[-1]}: seed {seed}, DEPTH {depth}, PER_COMBO {per_combo}")
    p = z["pres"]                                    # trial, pos, cue, home, gate, learn
    q = np.minimum((p[:, 0] * 4 // n_train).astype(int), 4)     # 0-3 training quarters, 4 the evaluation
    names = ["Q1", "Q2", "Q3", "Q4", "eval"]
    for label, sel in (("context", p[:, 1] == 0), ("fillers", (p[:, 1] > 0) & (p[:, 1] < depth)),
                       ("target", p[:, 1] == depth)):
        print(f"  gate {label:8s} " + "  ".join(f"{names[k]} {p[sel & (q == k), 4].mean():.2f}" for k in range(5)
                                               if (sel & (q == k)).any()))
    t = z["tgt_int"]                                 # trial, ctx, ctx_home, tgt, home, rewarded
    tq = np.minimum((t[:, 0] * 4 // n_train).astype(int), 4)
    ac, am, ax, af = z["amp_ctx"], z["amp_other_mean"], z["amp_other_max"], z["amp_fill_mean"]
    for k in (0, 3, 4):
        s = tq == k
        if not s.any():
            continue
        print(f"  target onset {names[k]:4s} context bell / others' mean (max) / fillers' homes, by rate: " +
              "; ".join(f"{RATES[r]} {np.median(ac[s, r]):.2f}/{np.median(am[s, r]):.2f} ({np.median(ax[s, r]):.2f})"
                        f"/{np.nanmedian(af[s, r]) if np.isfinite(af[s, r]).any() else float('nan'):.2f}"
                        for r in range(ac.shape[1])))
    X, y = z["reading"].astype(float), z["reading_ctx"]
    if len(y):
        nr = len(RATES)
        R = X.shape[1] // nr
        blocks = [loo_centroid(X[:, r * R:(r + 1) * R], y) for r in range(nr)]
        print(f"  evaluation reading carries the context: whole {loo_centroid(X, y):.2f}; by rate " +
              ", ".join(f"{RATES[r]} {blocks[r]:.2f}" for r in range(nr)) + " (chance 0.125)")
    m = z["tgt_match"]
    for k in range(5):
        s = tq == k
        if not s.any():
            continue
        rw = t[s, 5]
        rtxt = f", rewarded {np.mean(rw[rw >= 0]):.2f}" if (rw >= 0).any() else ""
        print(f"  {names[k]:4s} target home's row match {np.nanmean(m[s, 0]):+.3f}, best other {np.nanmean(m[s, 1]):+.3f}{rtxt}")
    tr = p[:, 0] < n_train
    ctx_homes = len(np.unique(p[tr & (p[:, 1] == 0), 3]))
    fill = [len(np.unique(p[tr & (p[:, 1] == j) & (q == 3), 3])) for j in range(1, depth)]
    tg_homes = len(np.unique(p[tr & (p[:, 1] == depth) & (q == 3), 3]))
    print(f"  homes in the last training quarter: contexts {ctx_homes} (all training), each filler "
          f"{min(fill) if fill else 0}-{max(fill) if fill else 0}, targets {tg_homes}")

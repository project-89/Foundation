"""Per context, the private power of the onset readings (DepthLaw's s0): |mean_c - grand mean|^2 for unit readings,
over the early trials (P0-64, where the families form); per class k (contexts k, k+4) the mean. Against each unit's
copies (homes answering it right in the P256 evaluation). usage: private_power.py RUN.json ..."""
import json, sys
import numpy as np
from scipy.stats import spearmanr
xs, ys = [], []
for run in sys.argv[1:]:
    o = json.load(open(run)); z = np.load(run + ".trace.npz")
    tt, A = z["train_tgt"], z["train_reading"]
    if A.ndim != 2 or A.shape[1] == 0:
        continue
    early = tt[:, 0] < 64 * 16
    ctx = tt[:, 1]
    mu = np.array([A[early & (ctx == c)].mean(0) for c in range(8)])
    g = mu.mean(0)
    s0 = ((mu - g) ** 2).sum(1)
    noise = np.array([((A[early & (ctx == c)] - mu[c]) ** 2).sum(1).mean() for c in range(8)])
    rows = z["ck256_rows"]
    serve = {}
    for c, t, ch, w, a, ok in rows.tolist():
        if ok:
            serve.setdefault((c % 4, t), set()).add(w)
    cls_s0 = [(s0[k] + s0[k + 4]) / 2 for k in range(4)]
    line = []
    for k in range(4):
        for t in (8, 9):
            n = len(serve.get((k, t), ()))
            xs.append(cls_s0[k]); ys.append(n)
        line.append(f"class {k}: s0 {cls_s0[k]:.3f} copies {len(serve.get((k, 8), ()))},{len(serve.get((k, 9), ()))}")
    print(f"{run.split('/')[-1]:16s} noise {noise.mean():.3f} | " + " | ".join(line))
r = spearmanr(xs, ys)
print(f"all units: Spearman(class s0, copies) = {r.correlation:+.2f} (p {r.pvalue:.3f}, n {len(xs)})")

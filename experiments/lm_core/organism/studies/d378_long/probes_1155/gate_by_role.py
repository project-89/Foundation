"""11.155: the write gate's channel at each presentation's home by role (context / fillers / target), by training quarter and in the evaluation."""
import sys
import numpy as np
z = np.load(sys.argv[1]); p = z["pres"]; D = int(z["meta"][1])
tr = p[:, 5] == 1; n_train = int(p[tr, 0].max()) + 1
for lab, sel in (("context", p[:, 1] == 0), ("fillers", (p[:, 1] > 0) & (p[:, 1] < D)), ("target", p[:, 1] == D)):
    q = [f"{p[tr & sel & (p[:, 0] >= k * n_train / 4) & (p[:, 0] < (k + 1) * n_train / 4), 4].mean():.3f}" for k in range(4)]
    ev = (~tr) & sel
    print(f"{lab:8s} channel by training quarter {q} | evaluation {p[ev, 4].mean():.3f} (above 0.2: {np.mean(p[ev, 4] > 0.2):.2f})")

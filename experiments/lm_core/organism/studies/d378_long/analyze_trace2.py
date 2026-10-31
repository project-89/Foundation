"""Read probe_trace2.py's OUT.trace.npz (DESIGN 11.150; development): analyze_trace.py's report, plus
- which slots' rows answer the reading at the target onset: the top other row's role (a filler home, the context home,
  another slot) and the mean match by role, over training quarters and the evaluation;
- what the bells carry at the evaluation targets, decoded over the 8 contexts (nearest class mean, leave one out;
  chance 0.125): the complex states (phase kept), the amplitudes, the amplitudes less their slow averages (as read),
  and the same cut below 3 band spreads.
usage: python3 analyze_trace2.py OUT.trace.npz [...]"""
import subprocess
import sys

import numpy as np

sys.argv, paths = sys.argv[:1], sys.argv[1:]
ns = {}
exec(open(__file__.replace("analyze_trace2.py", "analyze_trace.py")).read().split("for path in sys.argv[1:]:")[0], ns)
loo_centroid = ns["loo_centroid"]
ROLE = {0: "other", 1: "filler home", 2: "context home", 3: "target home"}

for path in paths:
    print(subprocess.run([sys.executable, __file__.replace("analyze_trace2.py", "analyze_trace.py"), path],
                         capture_output=True, text=True).stdout, end="")
    z = np.load(path)
    n_train = int(z["meta"][3])
    M, roles, tr = z["match_all"].astype(float), z["roles"], z["match_trial"]
    q = np.minimum((tr * 4 // n_train).astype(int), 4)
    names = ["Q1", "Q2", "Q3", "Q4", "eval"]
    for k in range(5):
        s = q == k
        if not s.any():
            continue
        top = []
        for i in np.flatnonzero(s):
            m = M[i].copy()
            m[roles[i] == 3] = -np.inf
            top.append(int(roles[i][int(np.argmax(m))]))
        share = {ROLE[r]: np.mean(np.array(top) == r) for r in (1, 2, 0)}
        mean_by = {ROLE[r]: float(np.mean(M[s][roles[s] == r])) if (roles[s] == r).any() else float("nan") for r in (3, 2, 1, 0)}
        print(f"  {names[k]:4s} top other row: " + ", ".join(f"{a} {b:.2f}" for a, b in share.items()) +
              " | mean match: " + ", ".join(f"{a} {b:+.3f}" for a, b in mean_by.items()))
    y = z["reading_ctx"]
    Z, Mn = z["z_eval"], z["m_eval"].astype(float)
    if len(y) and len(Z):
        A = np.abs(Z).astype(float)
        D = A - Mn
        nr = 6
        R = A.shape[1] // nr

        def cut(X, k=3.0):
            X = X.copy()
            for r in range(nr):
                b = X[:, r * R:(r + 1) * R]
                sd = 1.4826 * np.median(np.abs(b - np.median(b)))
                b[b < k * sd] = 0.0
            return X
        print("  evaluation bells decode the context: complex (phase kept) %.2f; amplitudes %.2f; less slow averages %.2f;"
              " the same cut at 3 spreads %.2f" % (loo_centroid(np.concatenate([Z.real, Z.imag], 1).astype(float), y),
                                                    loo_centroid(A, y), loo_centroid(D, y), loo_centroid(cut(D), y)))
        for r in range(nr):
            sl = slice(r * R, (r + 1) * R)
            print(f"    band {ns['RATES'][r]:>5s}: complex {loo_centroid(np.concatenate([Z[:, sl].real, Z[:, sl].imag], 1).astype(float), y):.2f}"
                  f", amplitude {loo_centroid(A[:, sl], y):.2f}, less average {loo_centroid(D[:, sl], y):.2f}")

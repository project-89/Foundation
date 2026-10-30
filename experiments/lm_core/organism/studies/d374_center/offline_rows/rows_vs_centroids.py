"""Offline (development): how close are the learned rows to the class centroids they should become? For each target's
candidate slot, its usual action names the class(es) it serves (the classes whose rewarded action it is); its ideal row
is the mean normalized evaluation reading over those trials. cos(row, ideal); and the proxy decision with ideal rows
(leave-one-out centroids) against the learned rows."""
import glob, re, sys
import numpy as np
def unit(X):
    n = np.linalg.norm(X, axis=-1, keepdims=True); return np.divide(X, n, out=np.zeros_like(X), where=n > 0)
for p in sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz")):
    d, s = map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])
    z = np.load(p); raw, W, reg, act, cls, tgt, right = z["raw"], z["ctx_w"], z["reg"], z["act"], z["cls"], z["tgt"], z["right"] > 0.5
    A = unit(raw)
    correct = {(int(tgt[i]), int(cls[i])): int(act[i]) for i in np.flatnonzero(right)}
    usual = {m: int(np.bincount(act[reg == m], minlength=4).argmax()) for m in np.unique(reg)}
    coss, acc_learned, acc_ideal = [], [], []
    for t in np.unique(tgt):
        cand = np.unique(reg[tgt == t])
        serve = {m: [c for c in range(4) if correct.get((int(t), c)) == usual[m]] for m in cand}
        for m in cand:
            idx = np.flatnonzero((tgt == t) & np.isin(cls, serve[m]))
            if len(idx) and np.any(W[m]):
                mu = A[idx].mean(axis=0)
                coss.append(float(W[m] @ mu / (np.linalg.norm(W[m]) * np.linalg.norm(mu) + 1e-12)))
        for i in np.flatnonzero(tgt == t):
            key = (int(t), int(cls[i]))
            if key not in correct:
                continue
            want = correct[key]
            ideal = []
            for m in cand:
                idx = np.flatnonzero((tgt == t) & np.isin(cls, serve[m]) & (np.arange(len(cls)) != i))
                ideal.append(A[idx].mean(axis=0) @ A[i] if len(idx) else -np.inf)
            acc_ideal.append(usual[cand[int(np.argmax(ideal))]] == want)
            acc_learned.append(usual[cand[int(np.argmax(W[cand] @ A[i]))]] == want)
    print(f"DEPTH {d} seed {s}: organism {right.mean():.2f} | learned rows: proxy {np.mean(acc_learned):.2f}, "
          f"cos(row, its ideal) median {np.median(coss):.2f} | ideal rows (leave-one-out centroids): proxy {np.mean(acc_ideal):.2f}")

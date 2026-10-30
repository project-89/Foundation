"""Offline (development, no claim): does normalizing each row's match over its OWN receptive field (its top-F bank
connections) instead of over the whole reading recover the old context? d371's evaluation traces, the rows as learned.
Proxy decision: among the target's candidate slots (the registers that won its evaluation trials), the best match
wins; right if that slot's usual action is the trial's class. Also the margin (right slot's match minus the best
wrong candidate's), as T3."""
import glob, re, sys
import numpy as np

def unit(X):
    n = np.linalg.norm(X, axis=-1, keepdims=True)
    return np.divide(X, n, out=np.zeros_like(X), where=n > 0)

def matches_global(W, raw):
    return unit(raw) @ W.T                                  # today: rows . (reading / |reading|)

def matches_rf(W, raw, F, keep_length):
    out = np.zeros((raw.shape[0], W.shape[0]))
    for m in range(W.shape[0]):
        w = W[m]
        if not np.any(w):
            continue
        idx = np.argsort(-np.abs(w))[:F]                     # the row's receptive field: its F strongest connections
        a = raw[:, idx]
        cos = (a @ w[idx]) / (np.linalg.norm(a, axis=1) * np.linalg.norm(w[idx]) + 1e-12)
        out[:, m] = cos * (np.linalg.norm(w) if keep_length else 1.0)
    return out

res = []
for p in sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz")):
    d, s = map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])
    z = np.load(p)
    raw, W, reg, act, cls, tgt = z["raw"], z["ctx_w"], z["reg"], z["act"], z["cls"], z["tgt"]
    check = np.max(np.abs(matches_global(W, raw) - z["match"]))
    usual = {}                                               # each winning register's most common action
    for m in np.unique(reg):
        a = act[reg == m]; usual[m] = int(np.bincount(a, minlength=4).argmax())
    cands = {t: np.unique(reg[tgt == t]) for t in np.unique(tgt)}
    right_flag = z["right"] > 0.5
    correct = {}                                             # (target, class) -> the rewarded action, from right trials
    for i in np.flatnonzero(right_flag):
        correct[(int(tgt[i]), int(cls[i]))] = int(act[i])
    def score(M):
        right, margins = [], []
        for i in range(len(cls)):
            key = (int(tgt[i]), int(cls[i]))
            if key not in correct:
                continue
            want = correct[key]
            c = cands[tgt[i]]
            best = c[np.argmax(M[i, c])]
            right.append(usual[best] == want)
            ok = [m for m in c if usual[m] == want]; bad = [m for m in c if usual[m] != want]
            if ok and bad:
                margins.append(max(M[i, ok]) - max(M[i, bad]))
        return np.mean(right), (np.median(margins) if margins else np.nan)
    row = {"depth": d, "seed": s, "organism": float(z["right"].mean()), "check": check, "today": score(matches_global(W, raw))}
    for F in (6, 12, 24, 48, 96):
        row[f"rf{F}"] = score(matches_rf(W, raw, F, keep_length=False))
    res.append(row)
print("DEPTH seed organism | proxy acc (median margin): today | rf6 | rf12 | rf24 | rf48 | rf96   [check: stored match = recomputed]")
for r in res:
    cols = ["today", "rf6", "rf12", "rf24", "rf48", "rf96"]
    print(f"{r['depth']:5d} {r['seed']} {r['organism']:.2f}     | " + " | ".join(f"{r[c][0]:.2f} ({r[c][1]:+.2f})" for c in cols) + f"   [{r['check']:.1e}]")

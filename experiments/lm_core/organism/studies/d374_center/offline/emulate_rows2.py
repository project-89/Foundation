"""Offline (development, post hoc; d371 traces): do the rows separate the classes if every candidate learns?
Oracle filing (one virtual slot per (target, class)); readings = the traced onset readings (normalized), in time
order; online delta rows (eta 0.5, target +-1); the bar rule's gain (bar 0.15, ramp 0.15, neutral 0.85, up 0.4, floor
0.6); the race = largest gain, ties broken at random. Rules:
  W  as built: only the winner writes (+1 on a reward, -1 on a failure)
  L  losers learn: W, and on a reward every other sibling of the cue writes -1
  LF L, and on a failure nothing more (same as L; listed for clarity)
  O  oracle: every sibling writes its own +-1 on every trial
  G  W with a graded race (largest match wins, no saturation) - the bar rule's ties removed
  LG L with the graded race
Trained on the first 2/3 of trials (repeated EPOCHS times), tested frozen on the last 1/3."""
import glob, re, sys
import numpy as np
BAR, RAMP, NEUT, UP, FLOOR = 0.15, 0.15, 0.85, 0.4, 0.6
ETA = 0.5
def gain(m):
    lift = np.clip((m - BAR) / RAMP, 0, 1); drop = np.clip((-m - BAR) / RAMP, 0, 1)
    return NEUT + (1 + UP - NEUT) * lift - (NEUT - FLOOR) * drop
def race(m, rng, graded):
    g = m if graded else gain(m)
    best = np.flatnonzero(g >= g.max() - 1e-12)
    return int(rng.choice(best)), len(best)
def run(A, tgt, cls, rule, rng, epochs=3):
    n = len(A); cut = (2 * n) // 3
    T = np.unique(tgt); W = {t: np.zeros((4, A.shape[1])) for t in T}
    graded = rule in ("G", "LG")
    base = {"W": "W", "L": "L", "O": "O", "G": "W", "LG": "L", "LT": "LT", "LH": "LH", "L0": "L0", "LTG": "LT"}[rule]
    graded = rule in ("G", "LG", "LTG")
    for _ in range(epochs):
        for i in range(cut):
            t, k, a = tgt[i], cls[i], A[i]
            m = W[t] @ a
            w, _ = race(m, rng, graded)
            rew = (w == k)
            if base == "O":
                tg = -np.ones(4); tg[k] = 1
                W[t] += ETA * (tg - m)[:, None] * a[None, :]
                continue
            W[t][w] += ETA * ((1.0 if rew else -1.0) - m[w]) * a
            if base == "L" and rew:
                for s in range(4):
                    if s != w:
                        W[t][s] += ETA * (-1.0 - m[s]) * a
            if base == "LT" and rew:
                for s in range(4):
                    if s != w and m[s] >= BAR:
                        W[t][s] += ETA * (-1.0 - m[s]) * a
            if base == "LH" and rew:
                for s in range(4):
                    if s != w:
                        W[t][s] += (ETA / 3) * (-1.0 - m[s]) * a
            if base == "L0" and rew:
                for s in range(4):
                    if s != w:
                        W[t][s] += ETA * (0.0 - m[s]) * a
    ok, ties, miss = [], [], []
    for i in range(cut, n):
        t, k, a = tgt[i], cls[i], A[i]
        m = W[t] @ a
        w, nt = race(m, rng, graded)
        ok.append(w == k); ties.append(nt > 1 and (gain(m)[k] >= gain(m).max() - 1e-12)); miss.append(m[k] < BAR + RAMP)
    return np.mean(ok), np.mean(ties), np.mean(miss)
files = sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz"), key=lambda p: tuple(map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])))
rules = ["W", "O", "LT", "LH", "L0", "LTG"]
print("trace           organism | " + " | ".join(f"{r}: acc ties miss" for r in rules))
for p in files:
    z = np.load(p)
    raw, tgt, cls = z["raw"], z["tgt"], z["cls"]
    nrm = np.linalg.norm(raw, axis=1, keepdims=True); A = raw / np.where(nrm > 0, nrm, 1)
    out = []
    for r in rules:
        res = np.array([run(A, tgt, cls, r, np.random.default_rng([s, 7])) for s in range(5)]).mean(axis=0)
        out.append(f"{r}: {res[0]:.2f} {res[1]:.2f} {res[2]:.2f}")
    print(f"{p.split('/')[-1]:14s}  {z['right'].mean():.2f}     | " + " | ".join(out))

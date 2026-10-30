"""Offline (development, post hoc; d371 traces): does answer exploration (mouth avoidance while unsure) stop the rows
from learning at depth? Oracle filing (four siblings per target), but each sibling's ANSWER is learned: it starts at a
random action; confidence c (reward: c += 0.3 (1 - c); failure: c *= 0.7); while unsure (c < 0.4) and failed since its
last reward it avoids its last failed action (a random other action); a rewarded action becomes its answer. Rows:
winner-only delta (eta 0.5), the bar gain; readings centered (per cue, tau 32, renormalized) or not. 12 passes over the
first 2/3, frozen test on the rest (answers frozen, no avoidance). Reports accuracy and distinct answers at the end."""
import glob, re, sys
import numpy as np
sys.path[:0] = ["/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"]
import history_world as hw  # noqa: E402
BAR, RAMP, NEUT, UP, FLOOR = 0.15, 0.15, 0.85, 0.4, 0.6
def gain(m):
    lift = np.clip((m - BAR) / RAMP, 0, 1); drop = np.clip((-m - BAR) / RAMP, 0, 1)
    return NEUT + (1 + UP - NEUT) * lift - (NEUT - FLOOR) * drop
def race(m, rng):
    g = gain(m); best = np.flatnonzero(g >= g.max() - 1e-12); return int(rng.choice(best))
def run(A, tgt, cls, right, rng, center, explore, eta=0.5, epochs=12, tau=32):
    n = len(A); cut = (2 * n) // 3
    T = np.unique(tgt)
    W = {t: np.zeros((4, A.shape[1])) for t in T}; M = {t: np.zeros(A.shape[1]) for t in T}; N = {t: 0.0 for t in T}
    ans = {t: rng.integers(0, 4, 4) for t in T}; conf = {t: np.zeros(4) for t in T}
    failed = {t: np.full(4, -1) for t in T}
    ever = {t: np.zeros(4, bool) for t in T}
    def feat(t, a):
        if not center:
            return a
        x = a - M[t]; nx = np.linalg.norm(x); return x / nx if nx > 0 else x
    def upd(t, a):
        if center:
            N[t] += 1; M[t] += (a - M[t]) / min(tau, N[t])
    for _ in range(epochs):
        for i in range(cut):
            t, k, a = tgt[i], cls[i], A[i]
            x = feat(t, a); m = W[t] @ x; w = race(m, rng)
            act = ans[t][w]
            young = not ever[t][w]
            if explore == "unsure" and conf[t][w] < 0.4 and failed[t][w] >= 0:
                act = int(rng.choice([b for b in range(4) if b != failed[t][w]]))
            elif explore in ("young", "family") and young and failed[t][w] >= 0:
                avoid = {int(failed[t][w])}
                if explore == "family":
                    avoid |= {int(ans[t][s2]) for s2 in range(4) if s2 != w and ever[t][s2]}
                pool = [b for b in range(4) if b not in avoid] or [b for b in range(4) if b != failed[t][w]]
                act = int(rng.choice(pool))
            rew = act == right[i]
            if rew:
                ans[t][w] = act; conf[t][w] += 0.3 * (1 - conf[t][w]); failed[t][w] = -1; ever[t][w] = True
            else:
                conf[t][w] *= 0.7; failed[t][w] = act
            W[t][w] += eta * ((1.0 if rew else -1.0) - m[w]) * x
            upd(t, a)
    ok = []
    for i in range(cut, n):
        t, k, a = tgt[i], cls[i], A[i]
        x = feat(t, a); w = race(W[t] @ x, rng); ok.append(ans[t][w] == right[i]); upd(t, a)
    distinct = np.mean([len(set(ans[t].tolist())) for t in T])
    return np.mean(ok), distinct
files = sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz"), key=lambda p: tuple(map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])))
cfg = [("fixed?", None, None)]
print("trace          org  | not centered: unsure / young / family | centered: unsure / young / family   (acc, distinct answers)")
for p in files:
    z = np.load(p); raw, tgt, cls = z["raw"], z["tgt"], z["cls"]
    world, _ = hw.make_history_world(int(z["seed"]), 8, int(z["depth"]), 2, width=64)
    right = np.array([[a for a in range(4) if world.reward_after(int(c), int(t), a)][0] for c, t in zip(z["ctx"], tgt)])
    nrm = np.linalg.norm(raw, axis=1, keepdims=True); A = raw / np.where(nrm > 0, nrm, 1)
    out = []
    for center in (False, True):
        for explore in ("unsure", "young", "family"):
            res = np.array([run(A, tgt, cls, right, np.random.default_rng([s, 13]), center, explore) for s in range(3)]).mean(axis=0)
            out.append(f"{res[0]:.2f} ({res[1]:.1f})")
    print(f"{p.split('/')[-1]:14s} {z['right'].mean():.2f} | {' / '.join(out[:3])} | {' / '.join(out[3:])}")

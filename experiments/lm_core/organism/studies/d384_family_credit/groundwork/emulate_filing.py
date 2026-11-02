"""11.181 groundwork (offline, development; a rough model, qualitative only): the target's FILING at 32 back on the real
onset readings (the evaluation readings of a trace, resampled per context), with XPSR's rules in simplified form:
the bar gain race over the family (ties within 0.05 broken at random), first_sure confidence, the sibling search (a
sure, recently rewarded winner failing where its row is below the bar recruits: a viable unmarked sibling, else a spare
born into the context with its row imprinted on the reading), home-gated failures, the gate opening at surprise 1.2,
unsure answers cut and explored (avoid the failed action), rows by the delta rule (eta 0.5; failures written only when
sure and recently rewarded). Variants: FC (family credit), G (recruitment guard: viable siblings first, no spare while a
family member is unsure), C (rows read the reading centered on the target's running mean, tau 32, renormalized).
Reports the last quarter's right rate and the homes made per target."""
import sys
import numpy as np

BAR, RAMP, NEUT, UP, FLOOR = 0.15, 0.15, 0.85, 0.4, 0.6
ETA, CONF, SURE, LEAK, THRESH = 0.5, 0.3, 0.4, 0.5, 1.2


def gain(m):
    lift = np.clip((m - BAR) / RAMP, 0, 1); drop = np.clip((-m - BAR) / RAMP, 0, 1)
    return NEUT + (1 + UP - NEUT) * lift - (NEUT - FLOOR) * drop


class Slot:
    def __init__(self, W, t):
        self.W, self.ans, self.c, self.s, self.avoid, self.born, self.rew = W, None, 0.0, 0.0, None, t, []


def run(readings, rng, n_trials, fc=False, guard=False, center=False):
    """readings[c] = array of normalized readings for one target's context c (class c % 4). Returns (last-quarter
    right rate, homes made)."""
    dim = readings[0].shape[1]
    slots, made, right = [], 0, []
    mean = np.zeros(dim); seen = 0
    for t in range(n_trials):
        c = int(rng.integers(8)); k = c % 4
        a = readings[c][rng.integers(len(readings[c]))]
        if center:
            x = a - mean; nx = np.linalg.norm(x); x = x / nx if nx > 0 else x
        else:
            x = a
        if not slots:                                       # a new cue: its first home, no row yet
            slots.append(Slot(np.zeros(dim), t)); made += 1
        m = np.array([s.W @ x for s in slots]); g = gain(m)
        best = np.flatnonzero(g >= g.max() - 0.05); w = int(rng.choice(best)); s = slots[w]
        # the answer: a sure slot gives its answer; an unsure one its answer unless it just failed with it (explore)
        if s.ans is None or (s.c < SURE and s.avoid == s.ans):
            choices = [b for b in range(4) if b != s.avoid]
            act = int(rng.choice(choices))
        else:
            act = s.ans
        r = act == k
        right.append(r)
        recent = len(s.rew) > 0 and t - s.rew[-1] <= 48     # rewarded within ~6 of its usual gaps (8 trials apart)
        c_before = s.c
        # the row writes (winner, as built), and family credit
        if r:
            s.W = s.W + ETA * (1.0 - s.W @ x) * x
        elif c_before >= SURE and recent:
            s.W = s.W + ETA * (-1.0 - s.W @ x) * x
        if fc:
            for j, o in enumerate(slots):
                if j == w or o.c < SURE or o.ans is None:
                    continue
                if r:
                    y = 1.0 if o.ans == act else -1.0
                elif o.ans == act:
                    y = -1.0
                else:
                    continue
                o.W = o.W + ETA * (y - o.W @ x) * x
        # the slow units and the sibling search
        if r:
            rate = CONF + (SURE - CONF) * (0.0 if recent else 1.0)      # first_sure
            s.c = (1 - rate) * s.c + rate; s.s = 0.0; s.ans = act; s.avoid = None; s.rew.append(t)
        else:
            sibling = c_before >= SURE and m[w] < BAR and recent
            if sibling:
                viable = [j for j in range(len(slots)) if j != w and m[j] > -BAR]
                young = any(o.c < SURE for j, o in enumerate(slots) if j != w)
                if guard and young and not viable:
                    pass                                    # the guard waits: no spare while a family member is unsure
                elif viable and (guard or rng.random() < 0.5 + 0.5 * (len(viable) > 0)):
                    pass                                    # an existing sibling takes the trial (no write)
                else:
                    slots.append(Slot(x.copy(), t)); made += 1  # a spare, born into this context
            else:
                h = float(np.clip((m[w] + BAR) / (2 * BAR), 0, 1))
                s.c = (1 - CONF * h) * s.c
                s.s = LEAK * s.s + c_before * h
                if c_before < SURE:
                    s.avoid = act                           # an unsure answer is cut: explore away from it
                if s.s >= THRESH:
                    s.c, s.s, s.ans, s.avoid = 0.0, 0.0, None, act    # the gate opens: the answer is cleared
        if center:
            seen += 1; mean += (a - mean) / min(32, seen)
    q = n_trials // 4
    return float(np.mean(right[-q:])), made


for path in sys.argv[1:]:
    z = np.load(path)
    seed, depth, per, n_train, n_eval = [int(v) for v in z["meta"]]
    T = z["tgt_int"].astype(int); ev = T[T[:, 0] >= n_train]
    A = z["reading"].astype(float); nA = np.linalg.norm(A, axis=1, keepdims=True); A = A / np.where(nA > 0, nA, 1)
    out = []
    for name, kw in (("as built", {}), ("FC", {"fc": True}), ("G", {"guard": True}), ("FC+G", {"fc": True, "guard": True}),
                     ("C", {"center": True}), ("FC+C", {"fc": True, "center": True}), ("FC+G+C", {"fc": True, "guard": True, "center": True})):
        acc, homes = [], []
        for tg in sorted(set(ev[:, 3])):
            R = {c: A[(ev[: len(A), 3] == tg) & (ev[: len(A), 1] == c)] for c in range(8)}
            for rs in range(6):
                a_, h_ = run(R, np.random.default_rng([rs, tg, 5]), 768, **kw)
                acc.append(a_); homes.append(h_)
        out.append(f"{name} {np.mean(acc):.2f} ({np.mean(homes):.0f} homes)")
    print(f"{path.split('/')[-1]:28s} " + " | ".join(out))

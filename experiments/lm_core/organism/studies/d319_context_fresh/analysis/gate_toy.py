import numpy as np
CR, LEAK, TH = 0.3, 0.8, 1.2
# closed form: s after k straight failures from s=0, confidence c0
for k in range(1, 7):
    print(k, round((0.8**k - 0.7**k) / 0.1, 4))
print("crossing needs c0 >=", round(TH / max((0.8**k - 0.7**k) / 0.1 for k in range(1, 30)), 4))
# toy: one memory's cue appears 384 times (192 per context); in its own context it wins and is rewarded;
# in the wrong context it wins (and fails) with probability q. Crossings counted; the split keeps c, sets s=0.
rng = np.random.default_rng(1)
def crossings(q, n=384, reps=4000):
    out = []
    for _ in range(reps):
        c, s, k = 0.9, 0.0, 0
        for t in range(n):
            if rng.random() < 0.5:
                c, s = 0.7 * c + 0.3, 0.0
            elif rng.random() < q:
                c, s = 0.7 * c, LEAK * s + c
                if s >= TH:
                    k += 1; s = 0.0
        out.append(k)
    return np.mean(out)
for q in [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0]:
    print(f"q {q:.2f}: crossings per 384 presentations of the cue {crossings(q):.2f}")

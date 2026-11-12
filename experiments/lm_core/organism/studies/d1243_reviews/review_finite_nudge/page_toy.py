"""Re-compute two numbers of the page's three-unit toy (ep_sim.js) with exact grid sums. No dynamics beyond the toy's own
deterministic exact write, which is a closed-form map on two numbers."""
import numpy as np

M, T, NUDGE, BOX = 48, 0.5, 0.6, 2.5
COST = np.array([12.0, 6.0])
th = -np.pi + 2 * np.pi * np.arange(M) / M
X, Y = np.meshgrid(th, th, indexing="ij")
c1, c2, cy = np.cos(X), np.cos(Y - X), np.cos(Y)


def state(K, g):
    u = K[0] * c1 + K[1] * c2 + g * cy
    w = np.exp((u - u.max()) / T)
    return w / w.sum(), u


def ent(p):
    p = p[p > 0]
    return -(p * np.log(p)).sum()


def Fcap(K, g):
    u = K[0] * c1 + K[1] * c2 + g * cy
    m = u.max()
    return m + T * np.log(np.exp((u - m) / T).sum())


def hill(K, sign=1):
    return sign * (Fcap(K, NUDGE) - Fcap(K, -NUDGE)) / (2 * NUDGE) - (K ** 2 / (2 * COST)).sum()


def write(K, sign=1):
    pt, _ = state(K, sign * NUDGE)
    pa, _ = state(K, -sign * NUDGE)
    return np.array([((pt - pa) * c1).sum(), ((pt - pa) * c2).sum()]) / (2 * NUDGE)


p, _ = state(np.array([1.5, 1.2]), 0.0)
print(f"entropy drop at K=(1.5,1.2), T=0.5, grid 48x48: {np.log(M*M) - ent(p):.4f} nats (page says 1.54)")

K = np.array([1.0, 0.0]); h = [hill(K)]; drops = 0
for step in range(300):
    mv = write(K) - K / COST
    K = np.clip(K + 1.0 * mv, -BOX, BOX)
    h.append(hill(K))
    if h[-1] < h[-2] - 1e-12:
        drops += 1
print(f"page toy, sign +1, rate 1.0, 300 exact steps from (1, 0): hill {h[0]:.4f} -> {h[-1]:.4f}, steps where it fell: {drops}, end K={np.round(K,3)}")

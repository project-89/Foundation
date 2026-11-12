"""Independent closed-form checks of the self-writing ring (review; no organism code).
Own implementation, does not import ring_lib.
"""
import numpy as np

r, eta = 2.0, 0.5
rng = np.random.default_rng(12345)

def f_of(u, K):
    return K * np.sin(u)

def rhs(u, K, eta=eta, r=r):
    f = f_of(u, K)
    return np.roll(f, 1) - f, eta * (np.cos(u) - K / r)

def C_of(u, K, r=r):
    return np.sum(K * np.cos(u) - K * K / (2 * r))

# 1. dC/dt identity by directional derivative (central difference) at random states
worst = 0.0
for _ in range(200):
    n = rng.integers(2, 20)
    u = rng.uniform(-4, 4, n); K = rng.uniform(-3, 3, n)
    du, dK = rhs(u, K)
    h = 1e-6
    num = (C_of(u + h * du, K + h * dK) - C_of(u - h * du, K - h * dK)) / (2 * h)
    f = f_of(u, K)
    form = eta * np.sum((np.cos(u) - K / r) ** 2) + 0.5 * np.sum((f - np.roll(f, 1)) ** 2)
    worst = max(worst, abs(num - form) / max(1.0, abs(form)))
print(f"[1] dC/dt identity, 200 random states n in 2..19: worst scaled gap {worst:.1e}")

# 2. power_split identity
worst = 0.0
for _ in range(200):
    n = rng.integers(2, 20); u = rng.uniform(-4, 4, n); K = rng.uniform(-3, 3, n); f = f_of(u, K)
    P = np.sum(f ** 2); rhs_ = 0.5 * np.sum((f - np.roll(f, 1)) ** 2) + np.sum(f * np.roll(f, 1))
    worst = max(worst, abs(P - rhs_))
print(f"[2] power_split identity: worst gap {worst:.1e}")

# 3. trade p = 2c(r-2c), settled values
psi = rng.uniform(-np.pi, np.pi, 1000)
c = r / 2 * np.cos(psi) ** 2; p = (r * np.cos(psi) * np.sin(psi)) ** 2
print(f"[3] trade p = 2c(r-2c): worst gap {np.max(np.abs(p - 2 * c * (r - 2 * c))):.1e}")

# 4. linearisation: full eigenvalues per ring mode, and slow-bond rate -eta cos2psi/(r cos^2 psi)
def lin_rate(n, psi, eta=eta, r=r, frozen=False):
    s, cpsi = np.sin(psi), np.cos(psi); a = r * cpsi ** 2
    best = -np.inf
    for m in range(1, n):
        z = np.exp(-2j * np.pi * m / n) - 1
        M = np.array([[z * a]]) if frozen else np.array([[z * a, z * s], [-eta * s, -eta / r]])
        best = max(best, np.max(np.linalg.eigvals(M).real))
    return best

for (n, q) in [(16, 1), (16, 2), (16, 3), (5, 1), (7, 1), (8, 1), (9, 1)]:
    ps = 2 * np.pi * q / n
    print(f"[4] n={n:2d} q={q} psi={np.degrees(ps):6.2f} cos2psi={np.cos(2*ps):+.4f} "
          f"full rate {lin_rate(n, ps):+.5f} frozen(at r cos psi) {lin_rate(n, ps, frozen=True):+.5f}")

# slow-bond limit: ratio of the full top eigenvalue to the slow formula as eta -> 0 (n large so phase modes are fast?)
for eta_s in (0.5, 0.05, 0.005, 0.0005):
    n, q = 16, 3; ps = 2 * np.pi * q / n
    slow = -eta_s * np.cos(2 * ps) / (r * np.cos(ps) ** 2)
    print(f"[4b] n=16 q=3 eta={eta_s}: full top rate {lin_rate(n, ps, eta=eta_s):.6f}  slow formula {slow:.6f}")

# 5. fixed positive gain g (ChiralRing): linear gain g cos psi -> stable iff cos psi > 0; bonds frozen at r cos psi: gain r cos^2 psi >= 0
for (n, q) in [(16, 3), (16, 5), (16, 7)]:
    ps = 2 * np.pi * q / n
    print(f"[5] n=16 q={q}: cos psi {np.cos(ps):+.3f}; frozen-at-settled gain r cos^2 psi {r*np.cos(ps)**2:.3f} "
          f"(always >= 0); fixed positive gain g=2: g cos psi {2*np.cos(ps):+.3f}")

# 6. R3 control offset factor tan psi/(r cos psi) at q=3,n=16
ps = 3 * np.pi / 8
print(f"[6] tan psi/(r cos psi) at 67.5 deg: {np.tan(ps)/(r*np.cos(ps)):.4f}")

# 7. class/winding bookkeeping on the R6/R9 end states: j = 2q - sum k_i (k_i = half turns off the lag)
for (n, q, j, neg) in [(5, 1, 0, 2), (7, 1, 1, 1), (16, 3, 1, 5), (16, 3, 2, 4)]:
    print(f"[7] n={n} q={q} end j={j} negative bonds={neg}: parity check (j - 2q - neg) even: {(j - 2*q - neg) % 2 == 0}; "
          f"twist held in sign defects: 2q - j = {2*q - j} half turns")

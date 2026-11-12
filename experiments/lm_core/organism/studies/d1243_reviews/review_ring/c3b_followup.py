"""Follow-up to c3: dp/dc = 2c'' with clean differences; nature of W1's fast-write instability at eta = 0.5."""
import numpy as np
r = 2.0
g_, s_ = 0.3, 3.0
def settledK(u):
    A = np.cos(u) + g_*np.cos(2*u)
    roots = np.roots([-1/s_, 0, -1/r, A]); return roots[np.abs(roots.imag) < 1e-12].real[0]
def b(u, K): return K*(np.cos(u) + g_*np.cos(2*u)) - K**2/(2*r) - K**4/(4*s_)
def c(u): return b(u, settledK(u))
def p(u):
    K = settledK(u); return ((b(u + 1e-6, K) - b(u - 1e-6, K))/2e-6)**2
h = 1e-3; worst = 0.0
for psi in np.linspace(0.1, 1.45, 28):
    dc = (c(psi + h) - c(psi - h))/(2*h); dp = (p(psi + h) - p(psi - h))/(2*h)
    c2 = (c(psi + h) - 2*c(psi) + c(psi - h))/h**2
    if abs(dc) > 1e-2: worst = max(worst, abs(dp/dc - 2*c2)/max(1, abs(c2)))
print(f"(a) generic b: max scaled |dp/dc - 2c''| over 28 lags (|c'| > 0.01): {worst:.1e}")

eta = 0.5
def w1(psi, m, n=64):
    mu = eta*m/r; s, cc = np.sin(psi), np.cos(psi); K = r*cc/(1 - m*s*s); a = K*cc
    best = (-np.inf, None, None)
    for k in range(1, n):
        z = np.exp(-2j*np.pi*k/n) - 1
        ev = np.linalg.eigvals(np.array([[z*a, z*s], [-eta*s + 2*mu*K*s*cc, -eta/r + mu*s*s]]))
        e = ev[np.argmax(ev.real)]
        if e.real > best[0]: best = (e.real, e, k)
    return best
for m in (0.9, 1.0, 1.5):
    for deg in (10, 15, 20, 25, 30):
        re, e, k = w1(np.radians(deg), m)
        print(f"(b) W1 eta=0.5 m={m} lag {deg} deg: top eigenvalue {e:.4f} at ring mode k={k} of 64")

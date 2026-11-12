"""Closed-form and tiny checks for (a) a general no-go across settled states and (b) the proposed next model W1.

(a) Generic one-capital ring: bond capital b(u, K); write K' = eta * db/dK; pull f_i = -db/du (u_i, K_i);
    u_i' = f_{i-1} - f_i. Reduced capital c(u) = max_K b. Claim (derived on paper): settled pull f = -c'(psi),
    power per bond p = c'(psi)^2, dp/dc = 2 c''(psi), and the uniform state is stable iff c''(psi) < 0.
    Checked here on a non-Hebbian b by full eigenvalues.
(b) W1: K_i' = eta (cos u_i - K_i/r) + mu K_i sin^2 u_i  (mu = eta m / r); pull f_i = K_i sin u_i as before.
"""
import numpy as np

r, eta = 2.0, 0.5

def top_rate(J_of_mode, n):
    best = -np.inf
    for k in range(1, n):
        z = np.exp(-2j*np.pi*k/n) - 1
        best = max(best, np.max(np.linalg.eigvals(J_of_mode(z)).real))
    return best

# ---------- (a) generic bond capital: b(u,K) = K (cos u + g cos 2u) - K^2/(2r) - K^4/(4 s)
g_, s_ = 0.3, 3.0
def settledK(u):
    # solve db/dK = cos u + g cos 2u - K/r - K^3/s = 0 for the real root of largest b
    A = np.cos(u) + g_*np.cos(2*u)
    roots = np.roots([-1/s_, 0, -1/r, A]); roots = roots[np.abs(roots.imag) < 1e-12].real
    return roots[0]
def b(u, K): return K*(np.cos(u) + g_*np.cos(2*u)) - K**2/(2*r) - K**4/(4*s_)
def c(u): return b(u, settledK(u))
h = 1e-4
print("(a) generic bond capital b = K(cos u + 0.3 cos 2u) - K^2/(2r) - K^4/12")
rows = []
for psi in np.linspace(0.05, 1.5, 30):
    K = settledK(psi)
    f = -(b(psi + 1e-7, K) - b(psi - 1e-7, K))/2e-7          # pull = -db/du at settled K
    c1 = (c(psi + h) - c(psi - h))/(2*h); c2 = (c(psi + h) - 2*c(psi) + c(psi - h))/h**2
    # linearisation per ring mode: x' = z (b_uu' x + b_uK' y) with pull derivative df = -b_uu x - b_uK y ; y' = eta (b_Ku x + b_KK y)
    buu = (b(psi+h, K) - 2*b(psi, K) + b(psi-h, K))/h**2
    bKK = (b(psi, K+h) - 2*b(psi, K) + b(psi, K-h))/h**2
    buK = (b(psi+h, K+h) - b(psi+h, K-h) - b(psi-h, K+h) + b(psi-h, K-h))/(4*h*h)
    J = lambda z: np.array([[z*(-buu), z*(-buK)], [eta*buK, eta*bKK]])
    rate = top_rate(J, 16)
    rows.append((psi, c(psi), f*f, c1, c2, rate, bKK))
rows = np.array(rows)
# check p = c'^2 and the sign link (rate > 0) <-> c'' > 0 and dp/dc = 2 c''
p_gap = np.max(np.abs(rows[:, 2] - rows[:, 3]**2))
agree = np.mean((rows[:, 5] > 1e-9) == (rows[:, 4] > 0))
dpdc = np.gradient(rows[:, 2], rows[:, 1]); link = np.max(np.abs(dpdc[2:-2] - 2*rows[2:-2, 4]))
print(f"  max |p - c'^2| = {p_gap:.1e}; sign(top rate) agrees with sign(c'') on {agree*100:.0f}% of 30 lags; "
      f"max |dp/dc - 2c''| (finite diff, interior) = {link:.2e}; b_KK<0 everywhere: {bool(np.all(rows[:,6] < 0))}")
stab = rows[:, 4] < 0
print(f"  on the stable lags dp/dc < 0 everywhere: {bool(np.all(dpdc[stab] < 0))} ({int(stab.sum())} stable lags)")

# ---------- (b) W1
def w1_settledK(psi, m): return r*np.cos(psi)/(1 - m*np.sin(psi)**2)
def w1_rate(n, psi, m, eta=eta):
    mu = eta*m/r; s, cc = np.sin(psi), np.cos(psi); K = w1_settledK(psi, m); a = K*cc
    J = lambda z: np.array([[z*a, z*s], [-eta*s + 2*mu*K*s*cc, -eta/r + mu*s*s]])
    uni = -eta/r + mu*s*s
    return max(top_rate(J, n), uni)
print("(b) W1 stability boundary: predicted (slow bonds) sin^2 psi < 1/(2-m) and m sin^2 psi < 1")
for m in (0.0, 0.5, 0.9, 1.0, 1.5):
    for et in (0.5, 0.01):
        psis = np.linspace(0.01, np.pi/2 - 0.01, 400)
        st = np.array([w1_rate(64, p_, m, eta=et) < 0 for p_ in psis])
        edge = np.degrees(psis[np.argmin(st)]) if not st.all() else 90.0
        pred = min(1/(2 - m), (1/m if m > 0 else 9))
        print(f"  m={m} eta={et}: first unstable lag (n=64 modes) {edge:.1f} deg; predicted {np.degrees(np.arcsin(np.sqrt(min(pred,1)))):.1f} deg")
print("(b) W1 settled family: does alignment K cos psi (and capital) rise with power across stable states?")
for m in (0.0, 0.5, 1.5):
    lim = min(1/(2 - m), 1/m if m > 0 else 9)
    ps = np.arcsin(np.sqrt(np.linspace(0.01, 0.98*min(lim, 1), 50)))
    K = w1_settledK(ps, m); align = K*np.cos(ps); P = (K*np.sin(ps))**2
    cm = K*np.cos(ps) - K**2*(1 - m*np.sin(ps)**2)/(2*r)
    print(f"  m={m}: across stable lags, power rises {bool(np.all(np.diff(P) > 0))}; alignment K cos psi rises {bool(np.all(np.diff(align) > 0))}; "
          f"own capital c_m rises {bool(np.all(np.diff(cm) > 0))}; K at the last stable lag {K[-1]:.2f}")

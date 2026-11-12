"""Tiny ODE checks for the review of the self-writing ring (n <= 16, one thread). Own RK4."""
import numpy as np

r, eta, dt = 2.0, 0.5, 0.01

def rhs(u, K, eta=eta, r=r):
    f = K * np.sin(u)
    return np.roll(f, 1, axis=-1) - f, eta * (np.cos(u) - K / r)

def step(u, K):
    a1, b1 = rhs(u, K); a2, b2 = rhs(u + .5*dt*a1, K + .5*dt*b1)
    a3, b3 = rhs(u + .5*dt*a2, K + .5*dt*b2); a4, b4 = rhs(u + dt*a3, K + dt*b3)
    return u + dt*(a1 + 2*a2 + 2*a3 + a4)/6, K + dt*(b1 + 2*b2 + 2*b3 + b4)/6

C_of = lambda u, K: np.sum(K*np.cos(u) - K*K/(2*r), axis=-1)
P_of = lambda u, K: np.sum((K*np.sin(u))**2, axis=-1)
hw = lambda u: (u + np.pi/2) % np.pi - np.pi/2
klass = lambda u: np.sum(hw(u), axis=-1)/np.pi

def jac(u, K, eta=eta, r=r):
    """Full Jacobian of (u, K) flow."""
    n = len(u); J = np.zeros((2*n, 2*n))
    for i in range(n):
        im = (i - 1) % n
        # du_i/dt = f_{i-1} - f_i ; df/du = K cos u, df/dK = sin u
        J[i, im] += K[im]*np.cos(u[im]); J[i, i] -= K[i]*np.cos(u[i])
        J[i, n+im] += np.sin(u[im]); J[i, n+i] -= np.sin(u[i])
        J[n+i, i] = -eta*np.sin(u[i]); J[n+i, n+i] = -eta/r
    return J

def top_rate_constrained(u, K):
    """Largest real eigenvalue excluding the exact zero mode from sum-u conservation."""
    ev = np.linalg.eigvals(jac(u, K)); ev = ev[np.argsort(-ev.real)]
    return ev[:3]

# A. Mixed equilibria: u_i in {a, pi/2 - a}, K_i = r cos u_i, all f equal; n = 16, chosen so sum u = 2 pi q
print("A. non-uniform equilibria u_i in {a, pi/2 - a} (all pulls equal)")
for n, q, k in [(16, 1, 15), (16, 1, 12), (16, 2, 10)]:
    # k bonds at a, n-k at pi/2 - a: k a + (n-k)(pi/2 - a) = 2 pi q  -> a = (2 pi q - (n-k) pi/2)/(2k - n)
    a = (2*np.pi*q - (n - k)*np.pi/2)/(2*k - n)
    u = np.array([a]*k + [np.pi/2 - a]*(n - k)); K = r*np.cos(u)
    du, dK = rhs(u, K)
    print(f"  n={n} q={q} k={k}: a={np.degrees(a):.2f} deg, other {np.degrees(np.pi/2-a):.2f} deg; "
          f"max|rhs| {max(np.abs(du).max(), np.abs(dK).max()):.1e}; top eigenvalues {np.round(top_rate_constrained(u, K), 4)}")

# n = 8 edge family: u = pi/4 +- d, four each
print("A2. n=8, q=1 edge: family u = pi/4 +- d (four each) are exact equilibria with C = C*")
for d in (1e-3, 1e-2, 0.1):
    u = np.array([np.pi/4 + d]*4 + [np.pi/4 - d]*4); K = r*np.cos(u)
    du, dK = rhs(u, K)
    print(f"  d={d}: max|rhs| {max(np.abs(du).max(), np.abs(dK).max()):.1e}; C {C_of(u,K):.12f} (C* = 4); P {P_of(u,K):.6f} (P* = 8)")

# B. Edge n=8 q=1, nonlinear: perturb along directions with sum x^3 > 0 or < 0 (C above / below C*), bonds settled
print("B. n=8 q=1 edge, phases perturbed with sum x = 0, bonds at r cos u")
for sgn in (+1, -1):
    for eps in (0.05, 0.2):
        x = sgn*eps*np.array([2, -1, -1, 0, 0, 0, 0, 0], float)
        u = np.pi/4 + x; K = r*np.cos(u)
        C0 = C_of(u, K); traj = []
        for k in range(int(3000/dt)):
            u, K = step(u, K)
            if k % 50000 == 0: traj.append((k*dt, klass(u), C_of(u, K), P_of(u, K)))
        print(f"  sign {sgn:+d} eps {eps}: C0-C* {C0-4:+.2e}; end t=3000: class {klass(u):+.4f} C {C_of(u,K):.6f} "
              f"P {P_of(u,K):.6f} negative bonds {int(np.sum(K<0))} spread(u) {np.ptp(hw(u)):.2e}")

# C. Within one class, bonds from zero but phases NOT exactly uniform: are C and P monotone?
print("C. n=16, q=1 twist + phase noise, bonds zero: monotone C? monotone P?")
rng = np.random.default_rng(3)
for noise in (0.1, 0.3, 0.6):
    for seed in range(3):
        g = np.random.default_rng(100*seed + int(noise*10))
        phi = -2*np.pi/16*np.arange(16) + g.normal(0, noise, 16)
        u = np.roll(phi, 1) - phi; K = np.zeros(16)
        Cs, Ps = [C_of(u, K)], [P_of(u, K)]
        for k in range(int(300/dt)):
            u, K = step(u, K); Cs.append(C_of(u, K)); Ps.append(P_of(u, K))
        Cs, Ps = np.array(Cs), np.array(Ps)
        dP = np.diff(Ps); dC = np.diff(Cs)
        print(f"  noise {noise} seed {seed}: start class {klass(np.roll(phi,1)-phi):+.2f} end class {klass(u):+.2f}; "
              f"C falls {np.sum(dC < -1e-12)} steps; P falls {np.sum(dP < -1e-12)} steps; "
              f"P max {Ps.max():.4f} at t={np.argmax(Ps)*dt:.1f}, P end {Ps[-1]:.4f}, P* class1 {16*r*r/4*np.sin(2*np.pi/16)**2:.4f}")

# D. Random phases, bonds zero (R8-like, 8 runs): monotone P?
print("D. n=16 random phases, bonds zero, 8 runs to t=400: P monotone?")
g = np.random.default_rng(77)
phi = g.uniform(-np.pi, np.pi, (8, 16)); u = np.roll(phi, 1, axis=1) - phi; K = np.zeros((8, 16))
j0 = klass(u); Pprev = P_of(u, K); falls = np.zeros(8, int); Pmax = Pprev.copy()
for k in range(int(400/dt)):
    u, K = step(u, K); Pn = P_of(u, K); falls += (Pn < Pprev - 1e-12); Pmax = np.maximum(Pmax, Pn); Pprev = Pn
print("  start class", np.round(j0, 2)); print("  end class  ", np.round(klass(u), 2))
print("  P-falling steps", falls); print("  P max ", np.round(Pmax, 3)); print("  P end ", np.round(Pprev, 3))

"""Electron adjudication scratch checks (numpy only, no lattice dynamics).
1. |grad f|^2 at diamond nodal zeros in three normalisations.
2. Valley-paired 4x4 Hamiltonian: which matrices carry velocity.
3. a_1,frozen = 0 as a symmetry fact (random K field, Peierls phases, SU(2) links).
4. Koide / proton formula arithmetic and sensitivity to the discrete choices.
"""
import numpy as np
from math import pi, sqrt, exp

rng = np.random.default_rng(1)

# ---------------- 1. nodal-zero gradient identity ----------------
D_int = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)

def f_and_grad(k, D):
    ph = np.exp(1j * D @ k)
    return ph.sum(), 1j * (D * ph[:, None]).sum(0)

def find_zero(D, k0):
    # minimise |f|^2 by Newton on the two real conditions (least squares)
    k = k0.copy()
    for _ in range(200):
        f, g = f_and_grad(k, D)
        J = np.vstack([g.real, g.imag])  # 2x3
        r = np.array([f.real, f.imag])
        dk = np.linalg.lstsq(J, -r, rcond=None)[0]
        k = k + dk
        if np.linalg.norm(dk) < 1e-15:
            break
    return k

print("1. |grad f|^2 at nodal zeros")
for name, scale in [("cubic a=1 (|d|^2=3/16)", 0.25),
                    ("Cartan/A_d (|d|^2=3/4)", sqrt(0.25)),  # |d|^2 = 3*s^2 -> s^2=1/4
                    ("paper A-vD |d|=1/sqrt3 (|d|^2=1/3)", 1 / 3)]:
    D = D_int * scale
    vals = []
    for t in range(12):
        k = find_zero(D, rng.uniform(-2 * pi / scale / 2, 2 * pi / scale / 2, 3))
        f, g = f_and_grad(k, D)
        if abs(f) < 1e-10:
            vals.append(np.vdot(g, g).real)
    s = (D[0] @ D[0])
    print(f"  {name}: |d|^2={s:.4f}  |grad f|^2 at {len(vals)} zeros: min {min(vals):.12f} max {max(vals):.12f}"
          f"  formula s(d+1)^2/d = {s*16/3:.6f}  -> v_D^2 := |grad f|^2/3 = {np.mean(vals)/3:.6f}")

# symmetric zero in Cartan normalisation: phases equally spaced 4th roots of unity
D = D_int * 0.5
# solve k.d_mu = 2 pi mu/4 for mu=1,2,3 relative to d_0 (choose k with k.d0=0)
A = np.vstack([D[0], D[1], D[2]])
k = np.linalg.solve(A, np.array([0, pi / 2, pi]))
f, g = f_and_grad(k, D)
print(f"  symmetric zero (Cartan): f={abs(f):.2e}, |v_R|^2={np.dot(g.real,g.real):.6f}, |v_I|^2={np.dot(g.imag,g.imag):.6f},"
      f" v_R.v_I={np.dot(g.real,g.imag):.2e}")

# ---------------- 2. valley-paired velocity matrices ----------------
print("\n2. Valley-paired 4x4 Bloch Hamiltonian at a generic nodal point (cubic a=1)")
D = D_int * 0.25
k0 = find_zero(D, np.array([1.3, 2.9, 0.4]) * 4)
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
I2 = np.eye(2)

def h(k):
    f, _ = f_and_grad(k, D)
    return np.array([[0, f], [np.conj(f), 0]])

def H4(q):
    Z = np.zeros((2, 2))
    return np.block([[h(k0 + q), Z], [Z, h(-k0 + q)]])

eps = 1e-6
V = [(H4(eps * e) - H4(-eps * e)) / (2 * eps) for e in np.eye(3)]
G = np.array([[np.linalg.norm(V[i] @ V[j] + V[j] @ V[i]) / 2 for j in range(3)] for i in range(3)])
M = np.array([[np.trace(V[i] @ V[j]).real / 4 for j in range(3)] for i in range(3)])
w, U = np.linalg.eigh(M)
print(f"  velocity metric tr(V_i V_j)/4 eigenvalues: {np.round(w, 10)}  (rank {np.sum(w > 1e-9)})")
Vt = [sum(U[a, i] * V[a] for a in range(3)) for i in range(3)]  # principal directions
for i in range(3):
    print(f"  principal dir {i}: |V|^2={np.trace(Vt[i]@Vt[i]).real/4:.6f}")
# check {V_a,V_b} for the two non-zero principal directions
P1, P2 = Vt[1], Vt[2]
print(f"  ||{{V1,V2}}|| = {np.linalg.norm(P1@P2+P2@P1):.2e}; sum of nonzero eigen = |grad f|^2 = {w.sum():.6f}")
G0 = np.kron(I2, sz); G1 = np.kron(sz, sx); G2 = np.kron(I2, sy); G3 = np.kron(sx, sx)
for nm, Gm in [("G0=I(x)sz", G0), ("G1=tz(x)sx", G1), ("G2=I(x)sy", G2), ("G3=tx(x)sx", G3)]:
    c = [abs(np.trace(Gm @ Vt[i])) / 4 for i in range(3)]
    print(f"  overlap of {nm} with the three velocity matrices: {np.round(c, 6)}")
anti = max(np.linalg.norm(A_ @ B_ + B_ @ A_ - 2 * (i == j) * np.eye(4))
           for i, A_ in enumerate([G0, G1, G2, G3]) for j, B_ in enumerate([G0, G1, G2, G3]))
print(f"  hand-built Gammas close Cliff(4,0): max error {anti:.1e}")

# ---------------- 3. a_1,frozen = 0 for any K field ----------------
print("\n3. Spectral evenness E(B) = E(-B) for random K, random Peierls fluxes, random SU(2) links")
def su2():
    q = rng.normal(size=4); q /= np.linalg.norm(q)
    a, b, c, d = q
    return np.array([[a + 1j * d, c + 1j * b], [-c + 1j * b, a - 1j * d]])
n = 30
edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.15]
K = {e: rng.exponential() * (rng.random() > 0.3) for e in edges}
A = {e: rng.normal() for e in edges}
U = {e: su2() for e in edges}
def Hspin(B, links=True):
    H = np.zeros((2 * n, 2 * n), complex)
    for (i, j) in edges:
        blk = K[(i, j)] * np.exp(1j * B * A[(i, j)]) * (U[(i, j)] if links else I2)
        H[2*i:2*i+2, 2*j:2*j+2] = blk
        H[2*j:2*j+2, 2*i:2*i+2] = blk.conj().T
    return H
for links in (False, True):
    d = max(np.max(np.abs(np.linalg.eigvalsh(Hspin(b, links)) - np.linalg.eigvalsh(Hspin(-b, links)))) for b in (0.01, 0.1, 0.5))
    print(f"  SU(2) links={links}: max |E_n(B) - E_n(-B)| = {d:.2e}")
# spinless real case: linear term of a non-degenerate eigenvalue
Hs = lambda B: Hspin(B, False)[0::2, 0::2]
e0 = lambda B: np.linalg.eigvalsh(Hs(B))[0]
print(f"  spinless lowest level: dE/dB at 0 ~ {(e0(1e-4)-e0(-1e-4))/2e-4:.2e}, d2E/dB2 ~ {(e0(1e-3)-2*e0(0)+e0(-1e-3))/1e-6:.3e}")

# ---------------- 4. Koide / proton formula ----------------
print("\n4. Lepton and proton formula")
def I(nu, x, N=60):
    from math import factorial
    return sum((x / 2) ** (2 * m + nu) / (factorial(m) * factorial(m + nu)) for m in range(N))
KB = 2 / pi; R0 = I(1, KB) / I(0, KB); z = 4; Vv = R0 ** 4; e2 = R0 ** 2
def M(jj, a=z * Vv):
    t = e2 * jj / KB
    return exp(-pi / sqrt(t)) * t ** a
je = 0.75; jm = 3.75; jt = 30 * (1 - e2 / 10)
mu = M(jm) / M(je); ta = M(jt) / M(je)
tmu, ttau = 105.6583755 / 0.51099895, 1776.86 / 0.51099895
def Q(r1, r2):
    m = np.array([1, r1, r2]); return m.sum() / np.sqrt(m).sum() ** 2
print(f"  R0={R0:.10f} eps=R0^2={e2:.6f} zV={z*Vv:.6f}")
print(f"  mu/e={mu:.4f} ({(mu/tmu-1)*1e6:+.0f} ppm)  tau/e={ta:.3f} ({(ta/ttau-1)*1e6:+.0f} ppm)  Q={Q(mu,ta):.6f} (meas {Q(tmu,ttau):.6f})")
print(f"  leading term only (exponent 0): mu/e={M(jm,0)/M(je,0):.2f}; continuum eta=1/4: {M(jm,0.25)/M(je,0.25):.2f}")
for jt_ in [9/2, 5, 11/2]:
    print(f"  tau with j={jt_} (no shared-bond factor): {M(jt_*(jt_+1))/M(je):.1f}")
# exponent needed for the muon exactly, and j(j+1) needed for tau
from scipy.optimize import brentq
a_need = brentq(lambda a: M(jm, a) / M(je, a) - tmu, 0.0, 0.1)
jj_need = brentq(lambda jj: M(jj) / M(je) - ttau, 20, 40)
print(f"  exponent needed for muon: {a_need:.6f} vs zV {z*Vv:.6f};  j(j+1) needed for tau: {jj_need:.4f} vs 30(1-eps/10)={jt:.4f}")
# predicted 'next' level under the same rules: other bond counts
for jj, lab in [(2*3, 'j=2'), (3*4, 'j=3'), (4*5, 'j=4'), (6*7, 'j=6'), (7*8, 'j=7')]:
    print(f"  formula at {lab}: {M(jj)/M(je)*0.51099895:.1f} MeV")
pp = M(15 + z * Vv * (1 + KB * e2)) / M(je)
print(f"  proton: jj=15+zV(1+K_BKT eps) -> {pp:.4f} (meas 1836.152673, {(pp/1836.152673-1)*1e6:+.2f} ppm); "
      f"jj=15 -> {M(15)/M(je):.2f}; 15+zV -> {M(15+z*Vv)/M(je):.2f}")

"""CB-003B. Spatial chair curl in the open 4-diamond slab, one color.
Transfer energies are per time plane. A positive transfer step spans two planes.
"""
from itertools import combinations
import numpy as np
from scipy.linalg import eigh

A_PRIM = np.sqrt(5)/2*np.eye(4) - ((1+np.sqrt(5))/8 + .5)*np.ones((4, 4))
V_SCALE = 25/(4*np.sqrt(abs(np.linalg.det(A_PRIM))))
TIMES = (0, 2, 4, 6, 8)
VOLUMES = (4, 8, 16, 32)


def matrices(profile):
    h = np.array(profile['Kh_final_by_s'])
    v = V_SCALE * profile['xi_geom']**2 * np.array(profile['Kv_final_by_s'])
    d = np.diff(np.eye(len(h)), axis=0)
    return h, v, (d.T * v) @ d


def modes(h, lap):
    # Resolve reflection before diagonalization, including almost degenerate wall states.
    n = len(h)
    basis = np.eye(n)[:, :n//2]
    blocks = []
    for parity in (1, -1):
        b = (basis + parity*basis[::-1])/np.sqrt(2)
        if n % 2 and parity == 1:
            b = np.column_stack((b, np.eye(n)[:, n//2]))
        vals, vec = eigh(b.T @ lap @ b, (b.T*h) @ b)
        blocks.extend((x, y, parity) for x, y in zip(vals, (b @ vec).T))
    vals, vec, sign = zip(*sorted(blocks, key=lambda entry: entry[0]))
    return np.array(vals), np.array(vec).T, np.array(sign)


def full_curl(h, v, lap, theta, k):
    """Independent dense LP090 Hessian with both sets of vertical links."""
    n = len(h)
    z = np.exp(1j*np.array([theta, -theta, *k]))
    curl = np.zeros((10, 5), complex)
    for row, (a, b, c) in enumerate(combinations(range(5), 3)):
        curl[row, [a, b, c]] = [z[c]-z[b], z[a]-z[c], z[b]-z[a]]
    size = 5*n + 2*(n-1)
    rows = np.zeros((10*n+5*(n-1), size), complex)
    rows[:10*n, :5*n] = np.kron(np.diag(np.sqrt(h)), curl)
    for s in range(n-1):
        for a in range(5):
            cols = [5*s+a, 5*(s+1)+a, 5*n+s, 5*n+n-1+s]
            rows[10*n+5*s+a, cols] = np.sqrt(v[s])*np.array([1, -1, -1, z[a]])
    eig, u = np.linalg.eigh(rows.conj().T @ rows)
    keep = eig > 1e-11 * eig[-1]
    projected = rows[9:10*n:10] @ u[:, keep] / np.sqrt(h[:, None])
    direct = (projected / eig[keep]) @ projected.conj().T
    f = z[2:].sum()
    expected = (9-abs(f)**2)*np.linalg.inv(lap + (25-abs(z.sum())**2)*np.diag(h))
    return dict(theta=theta, k=k, nullity=int(sum(~keep)), direct=direct.real.tolist(),
                imaginary=float(abs(direct.imag).max()), reduced=expected.tolist())


def branches(f, lam, wall_sq):
    """Two temporal roots per layer mode, ordered + then staggered −.
    f contains only non-vanishing curl momenta. Arrays are [momentum, root].
    """
    f = np.asarray(f)[:, None]
    rad = np.sqrt(25 + lam - f.imag**2)
    energy = np.arccosh(np.column_stack((rad-f.real, rad+f.real))/2)
    base = (9-abs(f)**2) * wall_sq / (4*rad)
    return energy, np.tile(base, (1, 2)) / np.sinh(energy)


def temporal(h, lap, lam, u, sign):
    """Independent integration of the matrix resolvent, through odd separations."""
    k = [.61, -.35, 1.14]
    f = np.exp(1j*np.array(k)).sum()
    theta = 2*np.pi*(np.arange(512)+.5)/512
    m = 25 - abs(f+2*np.cos(theta))**2
    kernels = (9-abs(f)**2)*np.linalg.inv(lap + m[:, None, None]*np.diag(h))
    energy, w = branches([f], lam, u[0]**2)
    phase = np.repeat([1, -1], len(h))
    rows = []
    for t in range(7):
        integ = np.cos(t*theta) @ kernels[:, 0, [0, -1]]/len(theta)
        a = (w*np.exp(-t*energy)*phase**t)[0]
        rows.append(dict(t=t, direct=integ.tolist(), poles=[a.sum(), a @ np.tile(sign, 2)],
                         plus_only=a[:len(h)].sum()))
    return rows


def grid(L, shift, lam, u):
    # Integer transverse coordinates. Null curls have identically zero measure.
    index = np.indices((L, L, L)).reshape(3, -1).T
    partner = (np.array([shift, -shift, 0])-index) % L
    valid = (np.ptp(index, axis=1) != 0) & (np.ptp(partner, axis=1) != 0)
    roots = np.exp((2j*np.pi/L)*np.arange(L))
    first = branches(roots[index[valid]].sum(axis=1), lam, u[0]**2)
    second = first if shift == 0 else branches(roots[partner[valid]].sum(axis=1), lam, u[0]**2)
    return first, second


def lowest(part, select):
    e, w = (matrix[:, select] for matrix in part)
    e_min = e.min(axis=1)
    return e_min, (w*(abs(e-e_min[:, None]) < 1e-10)).sum(axis=1)


def spectrum(L, shift, lam, u, sign):
    """Wick contraction of wall mean or wall difference at total momentum P."""
    first, second = grid(L, shift, lam, u)
    parity = np.tile(sign, 2)
    result = dict(L=L, momentum_index=[shift, -shift, 0], allowed=len(first[0]))
    for label, target in [('mean', 1), ('difference', -1)]:
        candidates = []
        corr = np.zeros(len(TIMES))
        for p in (1, -1):
            a, b = (parity == p), (parity == p*target)
            e, w = lowest(first, a)
            d, v = lowest(second, b)
            candidates.append((e+d, w*v))
            for i, t in enumerate(TIMES):
                factors = [(wt[:, sel]*np.exp(-t*en[:, sel])).sum(axis=1)
                           for (en, wt), sel in ((first, a), (second, b))]
                corr[i] += factors[0] @ factors[1]/L**3
        gap = min(e.min() for e, _ in candidates)
        weight = sum(w[abs(e-gap) < 1e-9].sum() for e, w in candidates)/L**3
        result[label] = dict(edge=gap, weight=weight, euclidean=corr.tolist())
    return result


def direct_pair(L, shift, h, lap):
    """Wall-basis check without parity or transfer modes at t=0,2,4,6,8."""
    theta = 2*np.pi*(np.arange(128)+.5)/128
    time = np.cos(np.outer(TIMES, theta))/len(theta)
    cov = np.zeros((L, L, L, len(TIMES), 2))
    for a in np.ndindex(L, L, L):
        if a[0] == a[1] == a[2]:
            continue
        f = np.exp((2j*np.pi/L)*np.array(a)).sum()
        kernels = np.linalg.inv(lap + (25-abs(f+2*np.cos(theta))**2)[:, None, None]*np.diag(h))
        cov[a] = (9-abs(f)**2)*time @ kernels[:, 0, [0, -1]]
    vec = (shift, -shift, 0)
    partner = np.ix_(*[(j-np.arange(L)) % L for j in vec])
    same, cross = (cov*cov[partner]).mean(axis=(0, 1, 2)).T
    return dict(mean=((same+cross)/2).tolist(), difference=((same-cross)/2).tolist())


def evaluate(profile):
    h, v, lap = matrices(profile)
    eig, u, sign = modes(h, lap)
    lam = eig.copy()
    lam[0] = 0.
    rows = dict(eigenvalues=eig.tolist(), basis=u.tolist(), parity=sign.tolist(),
                curl=[full_curl(h, v, lap, .48, [.5, -.25, 1.1]),
                      full_curl(h, v, lap, 2.72, [2.8, -1.7, .63])],
                temporal=temporal(h, lap, lam, u, sign), points=[], volumes=[])
    for q in (0., .05, .1, .3, .6):
        # At zero momentum report limiting energies only, the curl itself vanishes.
        f = 1+2*np.cos(q)
        rows['points'].append(dict(q=q, energy=np.arccosh((np.sqrt(25+lam)-f)/2).tolist()))
    for L in VOLUMES:
        for shift in (0, L//4):
            entry = spectrum(L, shift, lam, u, sign)
            if L == 4:
                entry['direct'] = direct_pair(L, shift, h, lap)
            rows['volumes'].append(entry)
    return rows

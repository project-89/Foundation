"""Shared machinery for §8-10 (k/M sweep, generative replay, growth). Parameterised version of pattern_separation.py
(§7): a Code carries its own expansion rows W (None = direct64) and active count k. Regression: with M=256, k=26 or
k=M, the same seed streams reproduce §7 exactly (checked by sep_lib_regression.py)."""
import numpy as np

N = 64
BETA, S, DT, TNOISE, G_HEBB, CMAX, LAMBDA, ETA0 = 1.0, 100, 0.05, 0.02, 2.0, 1.0, 0.3, 0.005


class Code:
    def __init__(self, W, k):
        self.W, self.k = W, k               # W: (M, N) complex or None (direct64)

    @property
    def M(self):
        return N if self.W is None else self.W.shape[0]

    def encode(self, th):
        x = np.exp(1j * th)
        if self.W is None:
            return x
        h = self.W @ x
        return topk(h, self.k) * np.exp(1j * np.angle(h))

    @property
    def eta(self):
        return ETA0 * 63 / (self.k - 1)


def random_rows(seed, M, offset=0):
    """Gaussian complex rows; rows [offset, offset+M) of the seed's stream (the §7 W is random_rows(seed, 256))."""
    re = np.random.default_rng([seed, 5]).standard_normal((offset + M, N))[offset:]
    im = np.random.default_rng([seed, 6]).standard_normal((offset + M, N))[offset:]
    return (re + 1j * im) / np.sqrt(2 * N)


def family(kind, seed, npat=8, tag=None, V=None):
    """'structured' / 'unrelated' as in §6-7 (tag=None reproduces them). 'lawful': items share a base and differ ONLY on
    the fixed feature-site set V (all of V redrawn per item). tag separates held-out families."""
    key = [seed, 1 if kind == "structured" else 2] if tag is None else [seed, 11, tag]
    rng = np.random.default_rng(key)
    if kind == "unrelated":
        return [rng.uniform(-np.pi, np.pi, N) for _ in range(npat)], [np.ones(N, bool)] * npat
    base = rng.uniform(-np.pi, np.pi, N); out, masks = [], []
    for _ in range(npat):
        p = base.copy()
        m = V.copy() if kind == "lawful" else rng.random(N) < 0.25
        p[m] = rng.uniform(-np.pi, np.pi, m.sum()); out.append(p); masks.append(m)
    return out, masks


def topk(h, k):
    if k >= len(h):
        return np.ones(len(h))
    a = np.zeros(len(h)); a[np.argpartition(np.abs(h), -k)[-k:]] = 1.0
    return a


def settle(z, C, k, rng, steps, target=None, lam=LAMBDA):
    th, a, n = np.angle(z), np.abs(z), len(z)
    for _ in range(steps):
        zz = a * np.exp(1j * th)
        h = C @ zz + lam * zz
        if target is not None:
            h = h + BETA * target
        if k < n:
            a = topk(h, k)
        th = th + DT * np.imag(np.exp(-1j * th) * h) + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(n)
    return a * np.exp(1j * th)


def cue(phi, rng):
    th = phi.copy(); m = rng.random(N) < 0.3
    th[m] = rng.uniform(-np.pi, np.pi, m.sum())
    return th, m


def readout(z, Sc, P):
    c = np.linalg.solve(Sc.conj().T @ Sc + 1e-3 * np.eye(Sc.shape[1]), Sc.conj().T @ z)
    return np.angle(P @ c), int(np.argmax(np.abs(c)))


def evaluate(C, code, j, pats, codes, dmask, rng, ncue=4):
    """completion (cue-randomized sites), distinctive (randomized & item-specific), identity (readout), identity_nn."""
    Sc, P = np.stack(codes, 1), np.exp(1j * np.stack(pats[:len(codes)], 1))
    phi = pats[j]
    allr, dist, ident, inn = [], [], 0, 0
    nrm = [np.linalg.norm(s) for s in codes]
    for _ in range(ncue):
        th, m = cue(phi, rng)
        z = settle(code.encode(th), C, code.k, rng, 2 * S)
        inn += int(np.argmax([abs(np.vdot(s, z)) / (ns * max(np.linalg.norm(z), 1e-12)) for s, ns in zip(codes, nrm)])) == j
        psi, who = readout(z, Sc, P)
        ident += who == j
        c0 = np.angle(np.mean(np.exp(1j * (psi - phi))[~m]))
        d = np.exp(1j * (psi - phi - c0))
        allr.append(d[m])
        if dmask is not None:
            dist.append(d[m & dmask])
    comp = float(np.abs(np.mean(np.concatenate(allr))))
    dis = float(np.abs(np.mean(np.concatenate(dist)))) if dmask is not None and sum(map(len, dist)) else None
    return comp, dis, ident / ncue, inn / ncue


def ep_step(C, z_free0, target, code, rng):
    """One EP episode from a given free-phase start code toward a given target code (both in code space)."""
    zf = settle(z_free0, C, code.k, rng, S)
    zn = settle(zf, C, code.k, rng, S, target=target)
    C = C + code.eta * (np.outer(zn, zn.conj()) - np.outer(zf, zf.conj())) / BETA
    C = 0.5 * (C + C.conj().T); np.fill_diagonal(C, 0)
    mag = np.abs(C)
    return np.where(mag > CMAX, C * (CMAX / np.maximum(mag, 1e-12)), C)


def ep_episode(C, phi, code, rng):
    """§7 episode: free from the code of a cue of phi, nudge to the code of phi (same rng order as §7)."""
    return ep_step(C, code.encode(cue(phi, rng)[0]), code.encode(phi), code, rng)


def hebb(codes, k, cov):
    st = codes
    if cov and len(codes) > 1:
        mu = np.mean(codes, 0); st = [s - mu for s in codes]
    C = G_HEBB / k * sum(np.outer(s, s.conj()) for s in st); np.fill_diagonal(C, 0)
    return C


def mean_overlap(codes):
    n = len(codes)
    return float(np.mean([abs(np.vdot(codes[a], codes[b])) / (np.linalg.norm(codes[a]) * np.linalg.norm(codes[b]))
                          for a in range(n) for b in range(a + 1, n)]))

"""EXPLORATORY / POST-HOC (bug hunt). Exact-quadrature engine for TINY A1-family models.

Family: body.py energy on N = n_vis + n_hid oscillators (K cos + L sin pair bonds, complex bias h),
T = 1, with NO hidden-hidden bonds. For n_hid = 1 this is EXACTLY A1's family at n_hid = 1 (a
single hidden unit has no hidden-hidden bond). For n_hid > 1 it is the RBM-structured SUBFAMILY
(hidden-hidden bonds pinned to 0), whose optimum upper-bounds the full family's KL.

Each hidden oscillator is marginalised analytically:
    int exp(Re(conj(H_h) e^{i phi_h})) dphi_h = 2 pi I0(|H_h|),  H_h = sum_j conj(M_hj) z_j + h_h
    E[e^{i phi_h} | v] = (I1/I0)(|H_h|) H_h / |H_h|
so log p~(v) = -E_vv(v) + sum_h log I0(|H_h(v)|) is exact, and visible coords are integrated on a
uniform periodic grid (spectrally accurate for smooth periodic integrands).

Sufficient statistics use the learner's convention C_ij = <z_i conj z_j>, m_i = <z_i>.
"""
from __future__ import annotations

import numpy as np
from scipy.special import i0e, i1e, logsumexp

from negloop.body import params_M
from negloop.metrics import bin_edges, to_bin, torus_grid

TWO_PI = 2 * np.pi


def _logI0(a):
    return np.log(i0e(a)) + a


class TinyExact:
    def __init__(self, n_vis: int, n_hid: int, G: int = 24):
        self.nv, self.nh, self.N = n_vis, n_hid, n_vis + n_hid
        self.G = G
        th = -np.pi + TWO_PI * (np.arange(G) + 0.5) / G
        mesh = np.meshgrid(*([th] * n_vis), indexing="ij")
        self.V = np.stack([m.ravel() for m in mesh], axis=1)
        self.Z = np.exp(1j * self.V)

    # -- core ------------------------------------------------------------------
    def logp_and_Ezh(self, p, Z):
        """Unnormalised log p~(v) and E[z_h | v] at visible points Z (M, nv) complex."""
        nv = self.nv
        M = params_M(p)
        h = p["h"]
        Mvv = M[:nv, :nv]
        y = np.conj(Z) @ Mvv.T
        E = -0.5 * np.sum((Z * y).real, axis=1) - np.sum((np.conj(h[:nv]) * Z).real, axis=1)
        if self.nh == 0:
            return -E, np.zeros((len(Z), 0), dtype=complex)
        H = Z @ np.conj(M[nv:, :nv]).T + h[nv:][None, :]
        a = np.abs(H)
        lp = -E + np.sum(_logI0(a), axis=1)
        R = i1e(a) / i0e(a)
        Ezh = R * H / np.maximum(a, 1e-300)
        return lp, Ezh

    def stats_weighted(self, Z, Ezh, w):
        """C (N,N), m (N,) under weights w over visible points (sum w = 1)."""
        nv, N = self.nv, self.N
        Zw = Z * w[:, None]
        C = np.zeros((N, N), dtype=complex)
        C[:nv, :nv] = Zw.T @ np.conj(Z)
        if self.nh:
            C[:nv, nv:] = Zw.T @ np.conj(Ezh)
            C[nv:, :nv] = np.conj(C[:nv, nv:]).T
            Ew = Ezh * w[:, None]
            C[nv:, nv:] = Ew.T @ np.conj(Ezh)          # off-diagonal: cond. independent given v
            np.fill_diagonal(C[nv:, nv:], 1.0)
        m = np.concatenate([Zw.sum(0), (Ezh * w[:, None]).sum(0)]) if self.nh else Zw.sum(0)
        return C, m

    def model_stats(self, p):
        lp, Ezh = self.logp_and_Ezh(p, self.Z)
        w = np.exp(lp - logsumexp(lp))
        return self.stats_weighted(self.Z, Ezh, w)

    def clamped_stats(self, p, X):
        """Average clamped statistics over data rows X (n, nv) (hidden exactly thermalised)."""
        Zx = np.exp(1j * np.atleast_2d(X))
        _, Ezh = self.logp_and_Ezh(p, Zx)
        w = np.full(len(Zx), 1.0 / len(Zx))
        return self.stats_weighted(Zx, Ezh, w)

    def world_stats(self, p, world):
        """Exact E_world[clamped statistics] by quadrature on the world density."""
        lq = world.log_density(self.V)
        wq = np.exp(lq - logsumexp(lq))
        _, Ezh = self.logp_and_Ezh(p, self.Z)
        return self.stats_weighted(self.Z, Ezh, wq)

    def kl_bits(self, p, world):
        lp, _ = self.logp_and_Ezh(p, self.Z)
        lp = lp - logsumexp(lp)
        lq = world.log_density(self.V)
        lq = lq - logsumexp(lq)
        return float(np.sum(np.exp(lq) * (lq - lp)) / np.log(2))

    def neg_loglik_bits(self, p, X):
        """Mean -log2 p(x) (density w.r.t. uniform measure on the torus, normalised on the grid)."""
        lpg, _ = self.logp_and_Ezh(p, self.Z)
        logZ = logsumexp(lpg) + self.nv * np.log(TWO_PI / self.G)
        lpx, _ = self.logp_and_Ezh(p, np.exp(1j * np.atleast_2d(X)))
        return float(np.mean(-(lpx - logZ)) / np.log(2))

    # -- exact predictive (what the predict protocol estimates at convergence) -----------
    def predictive(self, p, cue, cue_mask, n_bins=16, gpb=4):
        cue = np.atleast_2d(cue)
        obs = np.flatnonzero(cue_mask)
        tgt = np.flatnonzero(~cue_mask)
        g = -np.pi + TWO_PI * (np.arange(n_bins * gpb) + 0.5) / (n_bins * gpb)
        mesh = np.meshgrid(*([g] * len(tgt)), indexing="ij")
        T = np.stack([mm.ravel() for mm in mesh], axis=1)          # (Gt, n_t)
        out = np.zeros((len(cue), len(tgt), n_bins))
        for i in range(len(cue)):
            V = np.zeros((len(T), self.nv))
            V[:, obs] = cue[i, obs]
            V[:, tgt] = T
            lp, _ = self.logp_and_Ezh(p, np.exp(1j * V))
            w = np.exp(lp - logsumexp(lp)).reshape([len(g)] * len(tgt))
            for k in range(len(tgt)):
                axes = tuple(a for a in range(len(tgt)) if a != k)
                marg = w.sum(axis=axes) if axes else w
                out[i, k] = marg.reshape(n_bins, gpb).sum(1)
        return out / out.sum(-1, keepdims=True)


def a1_update(p, dC, dm, eta, lam, clip=10.0, nv=None, zero_hh=False):
    """Byte-for-byte the ContrastLearner._update window rule (K, L, h), optional hid-hid pin."""
    q = {k: (None if v is None else np.array(v, copy=True)) for k, v in p.items()}
    K = q["K"] + eta * dC.real - eta * lam * q["K"]
    K = 0.5 * (K + K.T)
    np.fill_diagonal(K, 0.0)
    L = q["L"] + eta * dC.imag - eta * lam * q["L"]
    L = 0.5 * (L - L.T)
    np.fill_diagonal(L, 0.0)
    h = q["h"] + eta * dm - eta * lam * q["h"]
    if clip:
        np.clip(K, -clip, clip, out=K)
        np.clip(L, -clip, clip, out=L)
        mag = np.abs(h)
        h = np.where(mag > clip, h * clip / np.maximum(mag, 1e-12), h)
    if zero_hh and nv is not None:
        K[nv:, nv:] = 0.0
        L[nv:, nv:] = 0.0
    q["K"], q["L"], q["h"] = K, L, h
    return q

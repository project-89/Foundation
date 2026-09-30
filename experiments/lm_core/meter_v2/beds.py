"""Planted-structure beds for certifying NPD_ms (ground truth by construction). N = 64, balanced binary tree.
kin: node phase = common random phase + sum of ancestor-group Gaussian jitters (sd per level) + node jitter; the
     ensemble relative-phase consistency between two nodes falls with the level of their lowest common group:
     PLV_l = exp(-sum_{l' < l} sd_l'^2) with sds (0.2, 0.6, 1.0, 1.5) -> bands 0.96 / 0.67 / 0.25 / 0.03.
dyn: thermal hierarchical Kuramoto, identical frequencies, temperature T, independent settles from random init.
     Leaf modules: per-edge K = 20T/m_leaf. Two children (size m each) of a level-l group: per-edge
     K_l = kappa_l T / (m^2 r^4), r = 0.95, so their collective relative phase is ~von Mises(kappa_l). kappa_3 carries a
     composite-order-parameter correction (children of a level-3 group are themselves partially locked).
     Top groups are uncoupled."""
import numpy as np

N = 64
KIN_SDS = (0.2, 0.6, 1.0, 1.5)
DYN_KAPPAS = (None, 1.35, 1.0, 0.3)


def tree_labels(D, n=N):
    return {l: np.arange(n) // (n // 2 ** (D - l + 1)) for l in range(1, D + 1)}


def kin(D, rng, ns, sds=KIN_SDS):
    if D == "gas":
        return rng.uniform(-np.pi, np.pi, (ns, N))
    if D == "sync":
        return rng.normal(0, sds[0], (ns, N)) + rng.uniform(-np.pi, np.pi, (ns, 1))
    th = rng.normal(0, sds[0], (ns, N)) + rng.uniform(-np.pi, np.pi, (ns, 1))
    for l, lab in tree_labels(D).items():
        g = rng.normal(0, sds[min(l, 3)], (ns, lab.max() + 1)); th += g[:, lab]
    return th


def core_gas(rng, ns, core=32):
    """One coherent module of `core` nodes plus N - core independent nodes."""
    th = rng.uniform(-np.pi, np.pi, (ns, N))
    th[:, :core] = rng.normal(0, 0.2, (ns, core)) + rng.uniform(-np.pi, np.pi, (ns, 1))
    return th


def dyn(D, rng, ns, T=0.25, t_end=60.0, dt=0.02, kappas=DYN_KAPPAS):
    if D == "gas":
        K = np.zeros((N, N))
    elif D == "sync":
        K = np.full((N, N), 8 * T / N)
    else:
        labs = tree_labels(D); lca = np.full((N, N), D + 1)
        for l in sorted(labs, reverse=True):
            lca[labs[l][:, None] == labs[l][None, :]] = l
        K = np.zeros((N, N)); K[lca == 1] = 20 * T / (N // 2 ** D)
        for l in range(2, D + 1):
            m = N // 2 ** (D - l + 2)
            K[lca == l] = kappas[min(l - 1, 3)] * T / (m * m * 0.95 ** 4)
    np.fill_diagonal(K, 0)
    th = rng.uniform(-np.pi, np.pi, (ns, N))
    for _ in range(int(t_end / dt)):
        z = np.exp(1j * th)
        th = th + dt * np.imag(np.conj(z) * (z @ K.T)) + np.sqrt(2 * T * dt) * rng.standard_normal(th.shape)
    return th

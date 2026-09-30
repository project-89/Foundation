#!/usr/bin/env python3
"""DEV (pre-registration; creditless). Certification bed for NPD_ms (multiscale nested depth) and B_fb_signed.
NPD_ms: P_ij = |< e^{i(theta_i - theta_j)} >| over an ensemble of independent settles (gauge-aware relative-phase
consistency; Arenas-Diaz-Guilera-Perez-Vicente 2006 average over initial conditions). Single linkage over the base
graph; component count c(tau) as tau falls; depth = number of plateaus with 2 <= c < n and tau-width >= W_MIN.
Planted beds:
  kin   kinematic tree (node phase = sum of ancestor-group jitters), D = 0 (sync / gas), 1, 2, 3
  dyn   thermal hierarchical Kuramoto: N = 64, tree couplings K_level (strong inside leaf modules, weaker higher up),
        identical frequencies, temperature T, independent settles from random init for S_T time units.
B_fb: canon = 1 - |mu_2| (second-largest eigenvalue MAGNITUDE of the random walk P); signed = 1 - lambda_2 (second-
largest SIGNED eigenvalue), the standard spectral gap, well defined on bipartite graphs."""
import numpy as np

N = 64


def ms_depth(P, adj, w_min):
    """Average linkage (UPGMA) on distance 1 - P over all pairs (functional hierarchy; adj unused here). Merge heights
    are monotone; plateau for component count c spans the similarity interval between successive merges."""
    from scipy.cluster.hierarchy import linkage
    from scipy.spatial.distance import squareform
    n = len(P); D = 1.0 - np.clip(P, -1, 1); np.fill_diagonal(D, 0.0)
    Z = linkage(squareform(D, checks=False), method="average")
    sims = np.r_[1.0, 1.0 - Z[:, 2]]                  # similarity at which the count drops from n-m to n-m-1
    counts = n - np.arange(len(sims))
    levels, widths = [], []
    for m in range(len(counts) - 1):
        c, w = counts[m], sims[m] - sims[m + 1]
        if 2 <= c < n:
            widths.append(w)
            if w >= w_min:
                levels.append((int(c), round(float(w), 3)))
    return len(levels), levels, (max(widths) if widths else 0.0)


def plv(samples):
    """Debiased pairwise phase consistency (Vinck et al. 2010): PPC = (n |mean z|^2 - 1) / (n - 1); returns
    sign(PPC) sqrt|PPC| so that independence gives ~0 in expectation."""
    n = len(samples); z = np.exp(1j * samples)
    R2 = np.abs(z.T @ z.conj()) ** 2 / n ** 2
    ppc = (n * R2 - 1) / (n - 1)
    return np.sign(ppc) * np.sqrt(np.abs(ppc))


def tree_labels(D, n=N):
    """labels[l][i] = group of node i at level l (l = 1 leaf modules ... D top groups)."""
    return {l: np.arange(n) // (n // 2 ** (D - l + 1)) for l in range(1, D + 1)}


def kin(D, rng, ns, sds=(0.2, 0.6, 1.0, 1.5)):
    if D == "gas":
        return rng.uniform(-np.pi, np.pi, (ns, N))
    if D == "sync":
        return rng.normal(0, sds[0], (ns, N)) + rng.uniform(-np.pi, np.pi, (ns, 1))
    th = rng.normal(0, sds[0], (ns, N)) + rng.uniform(-np.pi, np.pi, (ns, 1))
    for l, lab in tree_labels(D).items():
        g = rng.normal(0, sds[min(l, 3)], (ns, lab.max() + 1)); th += g[:, lab]
    return th


def dyn(D, rng, ns, T=0.25, t_end=60.0, dt=0.02, kappas=(None, 1.35, 0.58, 0.3)):
    """Thermal hierarchical Kuramoto with identical frequencies. Inside leaf modules: per-edge K0 = 8T/m_leaf (well
    above the noisy sync threshold 2T/m). Between the two children of a level-l group (children of size m): per-edge
    K_l = kappa_l * 2T / (m * m * r^2) with r ~ 0.9, so the children's collective relative phase is von Mises with
    concentration ~kappa_l (PLV = I1/I0: 1.6 -> 0.62, 0.9 -> 0.41, 0.5 -> 0.24). Between top groups: no coupling."""
    if D == "gas":
        K = np.zeros((N, N))
    elif D == "sync":
        K = np.full((N, N), 8 * T / N)
    else:
        labs = tree_labels(D); lca = np.full((N, N), D + 1)
        for l in sorted(labs, reverse=True):
            lca[labs[l][:, None] == labs[l][None, :]] = l
        K = np.zeros((N, N)); m_leaf = N // 2 ** D
        K[lca == 1] = 20 * T / m_leaf
        for l in range(2, D + 1):
            m = N // 2 ** (D - l + 2)                     # size of each child group of a level-l group
            K[lca == l] = kappas[min(l - 1, 3)] * T / (m * m * 0.95 ** 4)
    np.fill_diagonal(K, 0)
    th = rng.uniform(-np.pi, np.pi, (ns, N))
    for _ in range(int(t_end / dt)):
        z = np.exp(1j * th)
        th = th + dt * np.imag(np.conj(z) * (z @ K.T)) + np.sqrt(2 * T * dt) * rng.standard_normal(th.shape)
    return th


def bfb(W, signed):
    d = W.sum(1); P = W / d[:, None]
    ev = np.sort(np.real(np.linalg.eigvals(P)))[::-1]
    if signed:
        return 1 - ev[1]
    mags = np.sort(np.abs(ev))[::-1]
    return 1 - mags[1]


if __name__ == "__main__":
    adj = ~np.eye(N, dtype=bool)
    print("== finite-sample null (gas): max spurious plateau width (95th pct over 20 draws)")
    for ns in (8, 16, 32, 64, 128):
        ws = [ms_depth(plv(kin("gas", np.random.default_rng([1, ns, s]), ns)), adj, 9)[2] for s in range(20)]
        print(f"   n_samples {ns:4d}: {np.percentile(ws, 95):.3f}  (max {max(ws):.3f})")
    W_MIN = 0.15
    print(f"\n== planted beds, W_MIN {W_MIN}, n_samples 64")
    for bed, gen in (("kin", kin), ("dyn", dyn)):
        for D in ["gas", "sync", 1, 2, 3]:
            res = []
            for s in range(3):
                d, lv, _ = ms_depth(plv(gen(D, np.random.default_rng([2, hash(bed) % 97, str(D).__hash__() % 97, s]), 64)), adj, W_MIN)
                res.append((d, lv))
            print(f"   {bed} planted {str(D):4s}: depths {[r[0] for r in res]}  levels(seed0) {res[0][1]}", flush=True)
    print("\n== representation invariance (kinematic D=1: 2 modules; node count per module 1, 2, 8, 32)")
    for m in (1, 2, 8, 32):
        n = 2 * m; rng = np.random.default_rng([3, m])
        th = rng.normal(0, 0.2, (64, n)) + rng.uniform(-np.pi, np.pi, (64, 1))
        th[:, m:] += rng.normal(0, 1.0, (64, 1))
        print(f"   module size {m:2d}: depth {ms_depth(plv(th), ~np.eye(n, dtype=bool), W_MIN)[0]}")
    print("\n== B_fb canon (|mu2|) vs signed (lambda2)")
    rng = np.random.default_rng(4)
    cases = {"complete K8": np.ones((8, 8)) - np.eye(8),
             "bipartite K4,4": np.block([[np.zeros((4, 4)), np.ones((4, 4))], [np.ones((4, 4)), np.zeros((4, 4))]]),
             "path P8 (bipartite)": np.diag(np.ones(7), 1) + np.diag(np.ones(7), -1),
             "two cliques + bridge": None, "random weighted": None}
    two = np.zeros((8, 8)); two[:4, :4] = 1; two[4:, 4:] = 1; np.fill_diagonal(two, 0); two[3, 4] = two[4, 3] = 0.1
    cases["two cliques + bridge"] = two
    r = rng.random((8, 8)); r = (r + r.T) / 2; np.fill_diagonal(r, 0); cases["random weighted"] = r
    for name, W in cases.items():
        print(f"   {name:22s}: canon {bfb(W, False):.3f}  signed {bfb(W, True):.3f}")

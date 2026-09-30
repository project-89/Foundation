"""Meter v2: two targeted repairs of the canon coherence-capital instrument (implementation of record).

NPD_ms (multiscale nested phase-locking depth; replaces the canon Def 1.7 reading, which is reported alongside).
  Canon defects this addresses (see docs/NPD_COMPLETE_2026-07-07.md; theory/joint_ascent/npd_dynamics.log; QC-1):
  (1) a non-progressing coarsening level is counted as depth (two synced modules read 2 as cliques, 1 as nodes);
  (2) one fixed threshold at every level, so modules separated at level 0 almost never merge at level 1 and genuine
      nesting is invisible (canon NPD is identically 0 in every registered organism checkpoint, QC-1);
  (3) instantaneous phases, so the reading flickers under noise.
  Definition. Input: an ensemble of S >= 128 independent settles (unclamped, random init: the organism's resting
  organisation) and an activity mask. P_ij = sign(PPC) sqrt|PPC|, PPC the debiased pairwise phase consistency of
  theta_i - theta_j over the ensemble (Vinck et al. 2010; zero expectation under independence; gauge-aware: a pair
  locked at any fixed offset scores ~1). Average linkage (UPGMA) on 1 - P over active units (functional hierarchy;
  construction follows Arenas, Diaz-Guilera & Perez-Vicente 2006, averaging over initial conditions). Component count
  c(s) as the similarity s falls from 1; NPD_ms = number of plateaus with 2 <= c < n_active whose width >= W_MIN.
  W_MIN = 0.15 is fixed from the finite-sample null (max spurious width 0.07 at S = 128). Only genuine coarsening
  levels count (c < n), which removes defect (1) by construction.
B_fb_v2 (the lazy-walk SLEM that Def 1.9 itself names; canon's [0, 1] clip kept).
  Canon B_fb = 1 - SLEM(P_active). On a bipartite graph the walk is periodic (eigenvalue -1), so B_fb = 0 and capital
  = 0 whatever the body learns (QC-1's exact v0.5 blind spot), although Def 1.9's stated intuition is that 'feedback is
  fast on well-connected graphs' and K_{n,n} is well connected. Def 1.9 names the lazy walk (I + P)/2 with a Cheeger
  bound; B_fb_v2 = 1 - SLEM((I + P_active)/2) = (1 - lambda_2)/2, half the normalized Fiedler value. It equals canon/2
  whenever canon's SLEM is the positive lambda_2 (e.g. modular graphs); it differs where a negative eigenvalue
  dominates (periodic / near-bipartite spectra).
Everything else is canon, computed by the vendored canon code; beta_npd stays the named free postulate (0.1) and the
factors are always reported separately."""
import numpy as np

W_MIN = 0.15
MIN_SETTLES = 128


def ppc_matrix(samples):
    """samples: (S, n) phases. Returns sign(PPC) sqrt|PPC| (n, n), diagonal 1."""
    S = len(samples)
    z = np.exp(1j * samples)
    R2 = np.abs(z.T @ z.conj()) ** 2 / S ** 2
    ppc = (S * R2 - 1.0) / (S - 1.0)
    P = np.sign(ppc) * np.sqrt(np.abs(ppc))
    np.fill_diagonal(P, 1.0)
    return P


def upgma_heights(D):
    """Average-linkage (UPGMA) merge heights of a symmetric distance matrix, pure numpy (the pinned research runtime
    has no scipy; equal to scipy.cluster.hierarchy.linkage(method='average') heights, checked in dev). Ties break to
    the lowest flat index. Heights are non-decreasing (UPGMA is monotone)."""
    D = np.array(D, dtype=float)
    n = len(D)
    np.fill_diagonal(D, np.inf)
    size = np.ones(n)
    alive = np.ones(n, bool)
    heights = []
    for _ in range(n - 1):
        Dm = np.where(alive[:, None] & alive[None, :], D, np.inf)
        i, j = np.unravel_index(int(np.argmin(Dm)), Dm.shape)
        heights.append(Dm[i, j])
        row = (size[i] * D[i] + size[j] * D[j]) / (size[i] + size[j])
        D[i, :] = row; D[:, i] = row; D[i, i] = np.inf
        D[j, :] = np.inf; D[:, j] = np.inf
        size[i] += size[j]; alive[j] = False
    return np.array(heights)


def npd_ms(samples, active=None, w_min=W_MIN):
    """Returns (depth, levels [(component_count, plateau_width)], max_width_any). samples: (S, n) phases."""
    samples = np.asarray(samples)
    if samples.shape[0] < MIN_SETTLES:
        raise ValueError(f"NPD_ms needs >= {MIN_SETTLES} settles, got {samples.shape[0]}")
    if active is not None:
        samples = samples[:, np.asarray(active, bool)]
    n = samples.shape[1]
    if n < 3:
        return 0, [], 0.0
    P = ppc_matrix(samples)
    sims = np.r_[1.0, 1.0 - upgma_heights(1.0 - np.clip(P, -1.0, 1.0))]
    counts = n - np.arange(len(sims))
    levels, widths = [], []
    for m in range(len(counts) - 1):
        c, w = int(counts[m]), float(sims[m] - sims[m + 1])
        if 2 <= c < n:
            widths.append(w)
            if w >= w_min:
                levels.append((c, round(w, 4)))
    return len(levels), levels, (max(widths) if widths else 0.0)


def compute_B_fb_v2(K, adj, a, active_mask=None, tau=0.1, soft_activation=None):
    """Mirror of canon_metrics.compute_B_fb (Def 1.9; vendored v03/canon_metrics.py:235-308) with ONE change, the one
    Def 1.9 itself names: the SLEM is taken of the LAZY walk P_lazy = (I + P_active)/2 instead of P_active
    (papers/.../01_coherence_capital_product_theorem.md:153-154, 'If we use the lazy walk ... Cheeger gives
    B_fb_lazy >= Phi_active^2/2'). Lazy eigenvalues are (1 + lambda)/2 in [0, 1], so B_fb_v2 = (1 - lambda_2)/2: half
    the normalized Fiedler value. A dominant negative eigenvalue (periodicity; mu = -1 on a bipartite graph) no longer
    zeroes it, matching Def 1.9's stated intuition that 'feedback is fast on well-connected graphs'."""
    sigma_a = soft_activation(a, tau)
    K_mean = K.mean(axis=0) if K.ndim == 3 else K
    if sigma_a.ndim == 2:
        sigma_a = sigma_a.mean(axis=0)
    active_idx = np.where(active_mask)[0] if active_mask is not None else np.where(sigma_a > 0.01)[0]
    if len(active_idx) < 2:
        return 0.0
    W = K_mean[np.ix_(active_idx, active_idx)] * adj[np.ix_(active_idx, active_idx)].astype(float)
    D_inv = 1.0 / (np.sum(W, axis=1) + 1e-12)
    P_lazy = 0.5 * (np.eye(len(W)) + D_inv[:, None] * W)
    ev = np.sort(np.abs(np.linalg.eigvals(P_lazy)))[::-1]
    return float(np.clip(1.0 - ev[1], 0.0, 1.0)) if len(ev) >= 2 else 0.0


def b_fb_generic(W, lazy=True):
    """Test helper on a bare weight matrix: canon (lazy=False, 1 - SLEM(P)) or v2 (1 - SLEM((I + P)/2))."""
    W = np.asarray(W, float); P = W / (W.sum(1) + 1e-12)[:, None]
    if lazy:
        P = 0.5 * (np.eye(len(W)) + P)
    return float(np.clip(1.0 - np.sort(np.abs(np.linalg.eigvals(P)))[::-1][1], 0.0, 1.0))

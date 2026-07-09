#!/usr/bin/env python3
"""DIAGNOSTIC 2 (scratch): the FIX tests.
  EXP A  CONSTRUCTION: sweep intra/inter contrast at L=96; does a stronger contrast reopen the gap?
  EXP B  INSTRUMENT:   do the lowest-q eigenVECTORS still segment the imprinted blocks at L=96 even
                       when the eigenVALUE gap has closed?  (depth present but gap-invisible)
  EXP C  a REWIRED (G-DEG-breaking) hierarchical graph: does the gap survive at scale when we allow
                       sparse inter-block wiring instead of reweight-only-on-torus?
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import deep_substrate as ds
import edge_memory_v2 as em

BETA = ds.OP_BETA
FLOOR = ds.NPD_EIG_FLOOR_FRAC
RATIO = ds.NPD_RATIO


def lap_from_bonds(PI, PJ, K, N):
    rows = np.concatenate([PI, PJ]); cols = np.concatenate([PJ, PI]); vals = np.concatenate([-K, -K])
    A = sp.coo_matrix((vals, (rows, cols)), shape=(N, N)).tocsr()
    deg = np.asarray(-A.sum(axis=1)).ravel()
    return A + sp.diags(deg)


def build_A1_contrast(L, c_intra, beta=BETA):
    """A1 (4 blocks) with a tunable intra/inter contrast, mean rescaled to beta EXACTLY (G-MEAN kept)."""
    PI, PJ, N = em.lattice_neighbors(L)
    lab = ds.hier_labels(L, ds.NBLK_A1)
    K = np.where(lab[PI] == lab[PJ], float(c_intra), 1.0).astype(float)
    K = K * (beta / K.mean()); K *= beta / K.mean()
    return PI, PJ, K, N, lab


def npd_floored(pos, lam_max):
    posf = np.maximum(pos, FLOOR * lam_max)
    return int(min(int(np.sum(posf[1:] / posf[:-1] > RATIO)) + 1, ds.NPD_CLAMP))


def npd_relative_gap(pos, lam_max, rel=0.02, minfac=3.0):
    """Instrument variant: a 'significant gap' = a consecutive ratio > minfac AMONG eigenvalues that are
    a non-trivial fraction (> rel) of the spectrum span below.  Scale-free-ish: no absolute floor tied to
    lam_max; instead compares each gap to the running spread.  NPD = 1 + (#significant gaps)."""
    pos = pos[pos > 1e-12]
    if len(pos) < 2:
        return 1
    ratios = pos[1:] / pos[:-1]
    njumps = int(np.sum(ratios > minfac))
    return int(min(njumps + 1, ds.NPD_CLAMP))


def low_spec(Lap, N, k=40):
    kk = min(k, N - 2)
    lo = np.sort(spla.eigsh(Lap, k=kk, sigma=0, which="LM", return_eigenvectors=False))
    hi = float(spla.eigsh(Lap, k=1, which="LM", return_eigenvectors=False)[0])
    return lo, hi


print("=" * 112)
print("EXP A — CONSTRUCTION: contrast sweep for A1 (4 blocks) at L=96.  gap_ratio = lam4/lam3 (bulk/comm).")
print("  npd_floored = the SHIPPED instrument; npd_nofloor = same heuristic with NO lam_max floor.")
print("=" * 112)
L = 96
print(f"  {'c_intra':>8} {'Kout_final':>11} {'lam3(comm)':>11} {'lam4(bulk)':>11} {'gap_ratio':>10} "
      f"{'floor':>10} {'npd_flr':>8} {'npd_nofl':>9}")
for c in (40, 100, 300, 1000, 3000, 10000):
    PI, PJ, K, N, lab = build_A1_contrast(L, c)
    Lap = lap_from_bonds(PI, PJ, K, N)
    lo, hi = low_spec(Lap, N, k=12)
    pos = lo[lo > ds.NPD_EIG_POS_TOL]
    gap = pos[3] / pos[2]
    print(f"  {c:>8} {float(K.min()):>11.3e} {pos[2]:>11.3e} {pos[3]:>11.3e} {gap:>10.2f} "
          f"{FLOOR*hi:>10.3e} {npd_floored(pos,hi):>8} {npd_relative_gap(pos,hi):>9}")

print("\n" + "=" * 112)
print("EXP B — INSTRUMENT: at L=96 (default contrast 40) do the lowest-q eigenVECTORS still segment the")
print("  4 imprinted blocks?  (spectral-clustering accuracy vs the true block labels).  If YES, DEPTH IS")
print("  IMPRINTED — the eigenGAP heuristic just cannot SEE it.")
print("=" * 112)
from itertools import permutations
def cluster_acc(labels_true, labels_pred, q):
    best = 0
    for perm in permutations(range(q)):
        mapped = np.array([perm[p] for p in labels_pred])
        best = max(best, np.mean(mapped == labels_true))
    return best
for L in (12, 48, 96):
    PI, PJ, K, N, lab = build_A1_contrast(L, 40)
    Lap = lap_from_bonds(PI, PJ, K, N)
    kk = 4
    vals, vecs = spla.eigsh(Lap, k=kk, sigma=0, which="LM")
    order = np.argsort(vals)
    U = vecs[:, order[:4]]        # 4 lowest modes (incl. trivial) = spectral-clustering embedding
    from scipy.cluster.vq import kmeans2
    _, pred = kmeans2(U, 4, seed=0, minit="++")
    acc = cluster_acc(lab, pred, 4)
    # also: are the community modes the SLOWEST (=> longest memory timescale ordering is imprinted)?
    lo, hi = low_spec(Lap, N, k=8)
    pos = lo[lo > ds.NPD_EIG_POS_TOL]
    print(f"  L={L:>3} N={N:>5}: spectral-clustering block accuracy = {acc:.3f} "
          f"(chance=0.25); 3 slowest modes lam1..3 = {pos[0]:.2e},{pos[1]:.2e},{pos[2]:.2e}")

print("\n" + "=" * 112)
print("EXP C — PHYSICS control: a REWIRED sparse hierarchical graph (breaks G-DEG: not reweight-on-torus).")
print("  Each block is a random 4-regular graph internally; blocks joined by a FEW inter-block bonds.")
print("  Does the eigenGAP survive at scale here (where the 2D spatial continuum is absent)?")
print("=" * 112)
def build_rewired_hier(nblk_side, block_side, k_in=4, n_inter_per_pair=2, seed=0):
    """nblk_side^2 blocks, each a random k_in-regular graph on block_side^2 nodes; a few inter-block bonds
    between spatially-adjacent blocks.  All bonds unit weight (a genuine modular graph, NOT a torus)."""
    rng = np.random.default_rng(seed)
    q = nblk_side * nblk_side
    nb = block_side * block_side
    N = q * nb
    edges = []
    for b in range(q):
        base = b * nb
        # random k_in-regular-ish: connect each node to k_in random others in-block
        for i in range(nb):
            for _ in range(k_in // 2):
                j = int(rng.integers(nb))
                if j != i:
                    edges.append((base + i, base + j))
    # inter-block: adjacent blocks on the nblk_side x nblk_side grid
    for br in range(nblk_side):
        for bc in range(nblk_side):
            b = br * nblk_side + bc
            for dr, dc in ((0, 1), (1, 0)):
                nbr = ((br + dr) % nblk_side) * nblk_side + ((bc + dc) % nblk_side)
                for _ in range(n_inter_per_pair):
                    i = b * nb + int(rng.integers(nb)); j = nbr * nb + int(rng.integers(nb))
                    edges.append((i, j))
    E = np.array(edges)
    PI, PJ = E[:, 0], E[:, 1]
    K = np.ones(len(PI))
    lab = np.repeat(np.arange(q), nb)
    return PI, PJ, K, N, lab
print(f"  {'blocks':>8} {'block_side':>11} {'N':>6} {'lam(q-1)':>10} {'lam(q)':>10} {'gap_ratio':>10} {'npd_nofloor':>12}")
for bside in (4, 8, 16, 24):
    PI, PJ, K, N, lab = build_rewired_hier(2, bside, k_in=4, n_inter_per_pair=2, seed=1)
    Lap = lap_from_bonds(PI, PJ, K, N)
    lo, hi = low_spec(Lap, N, k=12)
    pos = lo[lo > ds.NPD_EIG_POS_TOL]
    gap = pos[4] / pos[3]   # q=4 blocks => 3 community modes (idx0..2), bulk starts idx3
    print(f"  {'2x2':>8} {bside:>11} {N:>6} {pos[2]:>10.3e} {pos[3]:>10.3e} {gap:>10.2f} "
          f"{npd_relative_gap(pos,hi):>12}")

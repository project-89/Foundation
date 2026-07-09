#!/usr/bin/env python3
"""DIAGNOSTIC 4 (scratch): design + validate the FIXED realized-NPD gate (eigenVECTOR tier-recovery),
for BOTH A1 (1 tier -> NPD 2) and A2 (2 nested tiers -> NPD 3), at L in {12,48,96}.  Also a
partition-AGNOSTIC recursive spectral tier counter as a corroborator."""
from itertools import permutations
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.cluster.vq import kmeans2
import deep_substrate as ds
import edge_memory_v2 as em

BETA = ds.OP_BETA


def lap_sparse(L, arm):
    PI, PJ, K, N = ds.build_K_bonds_hier(L, BETA, ds.arm_depth(arm))
    rows = np.concatenate([PI, PJ]); cols = np.concatenate([PJ, PI]); vals = np.concatenate([-K, -K])
    A = sp.coo_matrix((vals, (rows, cols)), shape=(N, N)).tocsr()
    deg = np.asarray(-A.sum(axis=1)).ravel()
    return A + sp.diags(deg), N


def low_evecs(Lap, N, k):
    # sigma slightly BELOW 0 => (Lap - sigma I) is SPD (Lap is PSD with a null mode); clean factorization
    vals, vecs = spla.eigsh(Lap, k=min(k, N - 2), sigma=-1e-3, which="LM")
    order = np.argsort(vals)
    return vals[order], vecs[:, order]


def recovery_acc(U, labels_true, q, seed=0):
    """spectral-clustering (kmeans on the q lowest eigenvectors) recovery of a q-block partition."""
    _, pred = kmeans2(U[:, :q], q, seed=seed, minit="++")
    # best label permutation match (q<=16 => 16! too big; use greedy confusion-matrix assignment)
    from scipy.optimize import linear_sum_assignment
    C = np.zeros((q, q), dtype=int)
    for t, p in zip(labels_true, pred):
        C[t, p] += 1
    ri, ci = linear_sum_assignment(-C)
    return C[ri, ci].sum() / len(labels_true)


def realized_npd_eigvec(L, arm, tau_rec=0.90):
    """FIXED GATE: count nested tiers the lowest eigenVECTORS recover (against the imprinted partitions).
    NPD = 1 + (#tiers whose partition is recovered with accuracy >= tau_rec)."""
    Lap, N = lap_sparse(L, arm)
    if arm == "A0":
        return 1, {}
    detail = {}
    if arm == "A1":
        q = ds.NBLK_A1 ** 2
        _, V = low_evecs(Lap, N, q)
        lab = ds.hier_labels(L, ds.NBLK_A1)
        acc = recovery_acc(V, lab, q)
        detail["tier1_4block_acc"] = acc
        return (2 if acc >= tau_rec else 1), detail
    if arm == "A2":
        qsup = ds.NBLK_SUPER ** 2      # 4 super
        qsub = ds.NBLK_SUB ** 2        # 16 sub
        _, Vsup = low_evecs(Lap, N, qsub + 2)
        lab_sup = ds.hier_labels(L, ds.NBLK_SUPER)
        lab_sub = ds.hier_labels(L, ds.NBLK_SUB)
        acc_sup = recovery_acc(Vsup, lab_sup, qsup)
        acc_sub = recovery_acc(Vsup, lab_sub, qsub)
        detail["tier1_4super_acc"] = acc_sup
        detail["tier2_16sub_acc"] = acc_sub
        ntier = int(acc_sup >= tau_rec) + int(acc_sub >= tau_rec)
        return (1 + ntier), detail
    return 1, {}


def realized_npd_agnostic(L, arm, tau_rec=0.85, max_tier=3):
    """partition-AGNOSTIC corroborator: recursively spectral-bipartition; a tier counts if the split is
    'balanced + clean' (silhouette-like: within-cluster embedding tight).  Counts levels of nested,
    recoverable structure via the eigenvalue multiplicity of the near-null space at each scale.  Here a
    light proxy: number of eigenVALUES within a factor `fac` of lam1 (the near-degenerate slow band) maps
    to the finest partition size q_fine; NPD = 1 + ceil(log_{q_side}(q_fine))-ish.  (Corroborator only.)"""
    Lap, N = lap_sparse(L, arm)
    vals, _ = low_evecs(Lap, N, 30)
    pos = vals[vals > 1e-9]
    lam1 = pos[0]
    # count the near-degenerate slow band (community modes cluster in a narrow multiplicative window)
    band = int(np.sum(pos < lam1 * 4.0)) + 1   # +1 for the trivial null mode
    return band, {"slow_band_count(incl_null)": band, "lam1": float(lam1)}


print("=" * 108)
print("FIXED GATE validation: eigenVECTOR tier-recovery realized-NPD at L in {12,48,96}")
print("  A1 target 2 (1 tier);  A2 target 3 (2 nested tiers).  tau_rec=0.90 recovery accuracy.")
print("=" * 108)
for L in (12, 48, 96):
    print(f"\n  L={L}:")
    for arm in ("A0", "A1", "A2"):
        npd, det = realized_npd_eigvec(L, arm)
        tgt = ds.ARM_TARGET_NPD[arm]
        detstr = ", ".join(f"{k}={v:.3f}" for k, v in det.items())
        print(f"    {arm}: realized_NPD_eigvec={npd} (target {tgt}) "
              f"{'OK' if npd == tgt else 'MISMATCH'}   [{detstr}]")

print("\n" + "=" * 108)
print("For contrast: the SHIPPED gap-based instrument (measure_npd_spec) at the same L:")
print("=" * 108)
for L in (12, 48, 96):
    row = []
    for arm in ("A0", "A1", "A2"):
        PI, PJ, K, N = ds.build_K_bonds_hier(L, BETA, ds.arm_depth(arm))
        row.append(f"{arm}={ds.measure_npd_spec(PI, PJ, K, N)}")
    print(f"    L={L:>3}: " + "  ".join(row) + f"   (targets A0=1,A1=2,A2=3)")

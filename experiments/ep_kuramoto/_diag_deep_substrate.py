#!/usr/bin/env python3
"""DIAGNOSTIC (scratch, not a verdict): WHY does measure_npd_spec recover A1->2/A2->3 at L=12 but
read 1/1/1 at L=96?  Trace the K-Laplacian low-spectrum across scales for the EXACT rig construction.
Sparse (lowest-k + lam_max) so L=96 is fast."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import deep_substrate as ds

_CACHE = {}


def K_lap_sparse(L, arm):
    PI, PJ, K, N = ds.build_K_bonds_hier(L, ds.OP_BETA, ds.arm_depth(arm))
    rows = np.concatenate([PI, PJ]); cols = np.concatenate([PJ, PI]); vals = np.concatenate([-K, -K])
    A = sp.coo_matrix((vals, (rows, cols)), shape=(N, N)).tocsr()
    deg = np.asarray(-A.sum(axis=1)).ravel()   # since off-diag are -K, row-sum of off-diag = -sum K
    Lap = A + sp.diags(deg)
    return Lap, K, N


def low_spectrum(L, arm, k=60):
    key = (L, arm, k)
    if key in _CACHE:
        return _CACHE[key]
    Lap, K, N = K_lap_sparse(L, arm)
    kk = min(k, N - 2)
    lo = spla.eigsh(Lap, k=kk, sigma=0, which="LM", return_eigenvectors=False)
    lo = np.sort(lo)
    hi = float(spla.eigsh(Lap, k=1, which="LM", return_eigenvectors=False)[0])
    _CACHE[key] = (lo, hi, K, N)
    return _CACHE[key]


print("=" * 115)
print("DIAG 1: realized NPD (reproduced from measure_npd_spec heuristic) vs L; lowest positive eigenvalues")
print("  A1 = 4 contiguous blocks (target 2); A2 = 16 sub-blocks nested in 4 super (target 3)")
print("=" * 115)
for arm in ("A1", "A2"):
    print(f"\n  {arm} (target NPD {ds.ARM_TARGET_NPD[arm]}):  Kin~=intra(max)  Kout~=inter(min)")
    print(f"    {'L':>4} {'N':>6} {'npd':>4} {'Kin':>7} {'Kout':>8}   lam1..lam8 (positive ascending)")
    for L in (8, 12, 16, 24, 32, 48, 64, 96):
        lo, hi, K, N = low_spectrum(L, arm)
        pos = lo[lo > ds.NPD_EIG_POS_TOL]
        # reproduce measure_npd_spec exactly: floor at 1e-3*lam_max(FULL), count mult jumps>3, +1
        posf = np.maximum(pos, ds.NPD_EIG_FLOOR_FRAC * hi)
        njumps = int(np.sum(posf[1:] / posf[:-1] > ds.NPD_RATIO))
        npd = min(njumps + 1, ds.NPD_CLAMP)
        print(f"    {L:>4} {N:>6} {npd:>4} {float(K.max()):>7.4f} {float(K.min()):>8.5f}   "
              + " ".join(f"{x:.2e}" for x in pos[:8]))

print("\n" + "=" * 115)
print("DIAG 2: does the FLOOR (1e-3 * lam_max) crush the community band at large L?")
print("  A1: q-1 = 3 community modes expected as the lowest positives.")
print("=" * 115)
for arm, ncomm in (("A1", 3), ("A2", 15)):
    print(f"\n  {arm}: (ncomm={ncomm})")
    print(f"    {'L':>4} {'lam_max':>9} {'floor':>11} {'comm_hi=lam%d'%ncomm:>13} {'crushed?':>9} "
          f"{'bulk_bot=lam%d'%(ncomm+1):>14} {'gap_ratio':>10}")
    for L in (8, 12, 16, 24, 32, 48, 64, 96):
        lo, hi, K, N = low_spectrum(L, arm)
        pos = lo[lo > ds.NPD_EIG_POS_TOL]
        floor = ds.NPD_EIG_FLOOR_FRAC * hi
        comm_hi = pos[ncomm - 1]; bulk_bot = pos[ncomm]
        print(f"    {L:>4} {hi:>9.3f} {floor:>11.3e} {comm_hi:>13.3e} {str(comm_hi<floor):>9} "
              f"{bulk_bot:>14.3e} {bulk_bot/comm_hi:>10.2f}")

print("\n" + "=" * 115)
print("DIAG 3: is the tier band SEPARATED from the 2D spatial continuum, or EMBEDDED in it?")
print("  Compare A1's community band (lam1..lam3) to the FLAT torus spatial band bottom (lam1..lam3).")
print("=" * 115)
print(f"    {'L':>4} {'FLAT lam1':>11} {'FLAT lam3':>11} {'A1 lam1':>11} {'A1 lam3(comm_hi)':>16} "
      f"{'A1 lam4(bulk)':>14} {'comm inside flat band?':>22}")
for L in (8, 12, 16, 24, 32, 48, 64, 96):
    lof, hif, Kf, Nf = low_spectrum(L, "A0")
    posf = lof[lof > ds.NPD_EIG_POS_TOL]
    lo1, hi1, K1, N1 = low_spectrum(L, "A1")
    pos1 = lo1[lo1 > ds.NPD_EIG_POS_TOL]
    # "inside": A1's community top (lam3) is below the FLAT band's lam3 (i.e. comm modes occupy the
    # same low-frequency window the pure spatial continuum already fills)
    inside = pos1[2] <= posf[2] * 3
    print(f"    {L:>4} {posf[0]:>11.3e} {posf[2]:>11.3e} {pos1[0]:>11.3e} {pos1[2]:>16.3e} "
          f"{pos1[3]:>14.3e} {str(bool(inside)):>22}")

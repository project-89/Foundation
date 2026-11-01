"""11.155 (d): each register's inner loop gain, from a saved organism.

The gap's decoupled form switches off the sensory <-> register couplings, so a register's units then feel only their
own excitability (EXCITABILITY_HIDDEN - clear depth = -8.2) and the bonds inside the register, J_m = C[units_m, units_m]
(Hermitian, written by every rewarded learning write, each entry capped at 6.0 but the block's eigenvalues not). The
register's top mode grows in the gap iff lambda_max(J_m) > 8.2, and in a race whose in-use registers are quenched by
BRANCH_QUENCH 10 iff lambda_max(J_m) > 10.2 (the linearization around quiet; GapClearance.lean omits J).
usage: python3 inner_loops.py SNAPSHOT_STUDIES_DIR CKPT.pkl [CKPT.pkl ...]"""
import os
import pickle
import sys

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(sys.argv[1], "../../..")))


def loops(org):
    b = org.body
    out = []
    for m in range(b.registers):
        u = b.register_units(m)
        J = np.asarray(b.C)[np.ix_(u, u)]
        ev = np.linalg.eigvalsh(0.5 * (J + J.conj().T))
        out.append((float(ev[-1]), float(np.abs(J).max()), int((np.abs(J) >= 6.0 - 1e-9).sum())))
    return out


for path in sys.argv[2:]:
    blob = pickle.load(open(path, "rb"))
    org, k = blob["org"], blob["k"]
    lo = loops(org)
    lam = np.array([x[0] for x in lo])
    used = np.asarray(org.filing.in_use, bool)
    order = np.argsort(-lam)
    print(f"\n{os.path.basename(path)} (learning call {k}): registers in use {int(used.sum())}; "
          f"lambda_max(J) over registers in use: median {np.median(lam[used]):.2f}, max {lam.max():.2f}; "
          f"above 8.2: {int((lam > 8.2).sum())}, above 10.2: {int((lam > 10.2).sum())}")
    print("   top registers (m, lambda_max, largest |entry|, entries at the cap, presentations):",
          [(int(m), round(lam[m], 2), round(lo[m][1], 2), lo[m][2], int(org.filing.presentations[m])) for m in order[:6]])
    for m in (43,):
        if m < len(lam):
            print(f"   register {m}: lambda_max {lam[m]:.2f}, largest |entry| {lo[m][1]:.2f}, entries at the cap {lo[m][2]}, "
                  f"rank {int(np.where(order == m)[0][0]) + 1}")

# Referee v3 check: is the C2' (bond-cos permuted) null's live graph connected during stage 0c?
# Live graph for the Fiedler Laplacian = bonds with K > 1e-12. Bracket it by
#   S_bulk = {cos > 4/r}  (bonds with a nonzero static fixed point; the late-time live set)
#   S_pos  = {cos > 0}    (bulk + zombies; the early-time live set after re-seeding)
import sys, os, importlib, numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
sys.path.insert(0, os.path.join(os.environ['M'], 'experiments/lattice_theory/canon/v4_2026-02-14'))
mod = importlib.import_module("184b_lt183_vortex_ring_g2_convergence")
r = 5.893
def comps(ei, ej, mask, N):
    A = csr_matrix((np.ones(2*mask.sum()), (np.concatenate([ei[mask], ej[mask]]), np.concatenate([ej[mask], ei[mask]]))), shape=(N, N))
    n, lab = connected_components(A, directed=False)
    sizes = np.bincount(lab)
    # count only components touched by live bonds (isolated nodes with no live bond are trivially their own component)
    touched = np.zeros(N, bool); touched[ei[mask]] = True; touched[ej[mask]] = True
    live_comp = np.unique(lab[touched])
    ls = np.sort(sizes[live_comp])[::-1]
    return n, len(live_comp), ls[:4]
for L in [6, 8, 10, 12, 16]:
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
    sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    thc = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    tha = mod.assign_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring)
    cc = np.cos(mod.wrap(thc[ej]-thc[ei])); ca = np.cos(mod.wrap(tha[ej]-tha[ei]))
    print(f"L={L} N={N} bonds={len(ei)}  chiral: frac cos>4/r={np.mean(cc>4/r):.3f} frac cos>0={np.mean(cc>0):.3f} | acoustic: frac cos>4/r={np.mean(ca>4/r):.3f} frac cos>0={np.mean(ca>0):.3f}")
    for name, c in (("chiral", cc), ("acoustic", ca)):
        for lab, thr in (("cos>4/r", 4/r), ("cos>0", 0.0)):
            m = c > thr
            nA, nlA, sA = comps(ei, ej, m, N)
            rows = []
            for s in range(5):
                perm = np.random.default_rng(100+s).permutation(len(ei))
                nP, nlP, sP = comps(ei, ej, m[perm], N)
                rows.append((nlP, sP[0] if len(sP) else 0, sP[1] if len(sP)>1 else 0))
            print(f"   {name:8s} {lab:8s} n_live_bonds={m.sum():5d}  ArmA: live-components={nlA:3d} largest={list(sA)}   C2' (5 perms): live-components={[x[0] for x in rows]} largest={[x[1] for x in rows]} second={[x[2] for x in rows]}")

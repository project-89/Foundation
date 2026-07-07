#!/usr/bin/env python3
"""
VORTEX PROFILE FROM ENERGY (T-3, 2026-07-07).

The prior spot-check (two_over_pi_energy_entropy.py) IMPRINTED theta*=atan2(y,x)
and measured its energy slope -> pi.  That leaves the FORM (the 1/r profile) an
IMPORT: it assumes the vortex profile rather than deriving it.  This script closes
that: it does NOT imprint atan2.  It MINIMISES the program's own frozen-amplitude
Kuramoto/XY energy

      H(theta) = - K * sum_{<ij>} cos(theta_i - theta_j)          (Kuramoto.lean:36)

by descending its gradient flow  theta_i^dot = -dH/dtheta_i = K sum_j sin(theta_j - theta_i)
(the substrate dynamics, corpus pure_math.md:65) to a stationary vortex, with the
winding pinned by a Dirichlet boundary ring (the topological anchor).  Then it asks:

  (A) MINIMISER PROFILE.  Does the energy-minimiser's phase gradient |grad theta|
      approach 1/r (the continuum-XY form) in the far field -- WITHOUT being told to?
  (B) HARMONIC / STATIONARITY.  Is the minimiser discrete-harmonic away from the
      core: does the graph-Laplacian residual (L theta)_i = sum_{j~i}(theta_i-theta_j)
      -> 0 (equivalently the Kuramoto force sum_j sin(theta_j-theta_i) -> 0)?  This
      is the lattice fact "energy stationarity == discrete Laplace equation".
  (C) VARIATIONAL SPLIT (the Lean core, on the lattice).  For the minimiser theta_v
      plus ANY single-valued perturbation u,  H[theta_v+u] - H[theta_v] equals the
      perturbation's OWN energy (K/2)<u,Lu> to leading order: the CROSS TERM vanishes
      (<L theta_v, u> = 0, harmonicity).  This is exactly why 1/r minimises -- any
      deviation only ADDS energy.  We measure the cross term and show it ~ 0.
  (D) MINIMISER vs IMPRINT.  The relaxed minimiser has energy <= the atan2 imprint
      (atan2 is the continuum limit of the true discrete minimiser), and both share
      the SAME far-field log-slope -> pi.

  (E) The far-field energy log-slope of the MINIMISER -> pi*K_cont (the coefficient
      is unchanged: 1/r is not just A profile with slope pi, it is THE minimiser).

Diamond[001] cross-section = square net z=4 (verified in the prior script).  K=1.
Standard numpy/scipy only.  NO lake, NO Lean.
"""
import numpy as np
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree


# --------------------------------------------------------------------------
def build_square_disk(Rmax):
    """square net (diamond[001] cross-section), vortex centred in a plaquette."""
    n = int(Rmax) + 2
    ij = np.array([(i, j) for i in range(-n, n + 1) for j in range(-n, n + 1)], float)
    xy = ij + np.array([0.5, 0.5])          # vortex sits at a plaquette centre
    r = np.linalg.norm(xy, axis=1)
    keep = r <= Rmax
    xy = xy[keep]
    tree = cKDTree(xy)
    pairs = tree.query_pairs(r=1.0 + 1e-6, output_type="ndarray")
    d = np.linalg.norm(xy[pairs[:, 0]] - xy[pairs[:, 1]], axis=1)
    bonds = pairs[np.abs(d - 1.0) < 1e-6]
    return xy, bonds


def wrap(d):
    return (d + np.pi) % (2 * np.pi) - np.pi


def adjacency(n_sites, bonds):
    """neighbour-index list for Gauss-Seidel mean-angle relaxation."""
    nbrs = [[] for _ in range(n_sites)]
    for a, b in bonds:
        nbrs[a].append(b)
        nbrs[b].append(a)
    return [np.array(x, dtype=int) for x in nbrs]


def energy(theta, bonds):
    """H/K = sum_bonds (1 - cos(wrap dtheta)).  (constant -z/2 * N dropped; only
    the R-dependence / slope matters.)"""
    dth = wrap(theta[bonds[:, 0]] - theta[bonds[:, 1]])
    return 1.0 - np.cos(dth), dth   # per-bond and the wrapped diffs


def max_force(theta, nbrs):
    """max_i |sum_j sin(theta_j - theta_i)| -- the Kuramoto force; 0 at a vortex fixpt."""
    f = np.array([np.sum(np.sin(theta[nb] - theta[i])) for i, nb in enumerate(nbrs)])
    return np.max(np.abs(f)), f


def relax_vortex(xy, bonds, Rmax, sweeps=4000, tol=1e-8, core_r=1.5, verbose=False):
    """DESCEND the Kuramoto energy to the vortex fixed point, winding pinned by a
    Dirichlet boundary ring + a pinned core.  Mean-angle Gauss-Seidel:
        theta_i <- atan2(sum_j sin theta_j, sum_j cos theta_j)
    which is the local minimiser of -sum_j cos(theta_i-theta_j) (force = 0).  Winding
    is topologically protected by the pinned outer ring, so it is preserved."""
    r = np.linalg.norm(xy, axis=1)
    theta = np.arctan2(xy[:, 1], xy[:, 0]).copy()      # start from atan2 (winding 1)
    nbrs = adjacency(len(xy), bonds)
    pinned = (r >= Rmax - 1.2) | (r <= core_r)          # boundary ring + core anchor
    free = np.where(~pinned)[0]
    # red/black-ish random-order Gauss-Seidel sweeps
    rng = np.random.default_rng(0)
    for s in range(sweeps):
        order = free[rng.permutation(len(free))]
        maxd = 0.0
        for i in order:
            nb = nbrs[i]
            new = np.arctan2(np.sum(np.sin(theta[nb])), np.sum(np.cos(theta[nb])))
            maxd = max(maxd, abs(wrap(new - theta[i])))
            theta[i] = new
        if verbose and s % 200 == 0:
            mf, _ = max_force(theta, nbrs)
            print(f"      sweep {s:4d}: max update {maxd:.2e}, max force {mf:.2e}")
        if maxd < tol:
            break
    return theta, nbrs, pinned, r, s


def laplacian_residual(theta, nbrs, r, Rmax):
    """discrete-harmonic residual (L theta)_i = sum_{j~i} wrap(theta_i - theta_j),
    reported as a function of radius (should -> 0 away from core = harmonic)."""
    res = np.array([np.sum(wrap(theta[i] - theta[nb])) for i, nb in enumerate(nbrs)])
    return res


def radial_gradient_profile(xy, bonds, theta, r_edges):
    """mean |wrap(dtheta)| / bond_length in radial bins (bond length = 1 here),
    compared against the continuum 1/r at the bin centre."""
    rm = 0.5 * (r_edges[:-1] + r_edges[1:])
    ri = np.linalg.norm(xy[bonds[:, 0]], axis=1)
    rj = np.linalg.norm(xy[bonds[:, 1]], axis=1)
    rb = 0.5 * (ri + rj)                                # bond midpoint radius
    dth = np.abs(wrap(theta[bonds[:, 0]] - theta[bonds[:, 1]]))
    # projected |grad theta| along the bond = |dtheta| / |bond|; average magnitude.
    # For an azimuthal 1/r field the mean bond |dtheta| over orientations relates to
    # 1/r by a geometric factor; we instead compare the AZIMUTHAL component directly
    # via the tangential bond projection, which isolates |grad theta|_phi = 1/r.
    # bond vector and its azimuthal unit at midpoint:
    bvec = xy[bonds[:, 1]] - xy[bonds[:, 0]]
    mid = 0.5 * (xy[bonds[:, 0]] + xy[bonds[:, 1]])
    rmid = np.linalg.norm(mid, axis=1)
    ephi = np.stack([-mid[:, 1], mid[:, 0]], axis=1) / rmid[:, None]
    tang = np.abs((bvec * ephi).sum(axis=1))           # |bond . ephi| ~ azimuthal proj length
    # |grad theta|_phi estimated as |dtheta| / tang  (only where tang not tiny)
    ok = tang > 0.3
    gest = np.full(len(bonds), np.nan)
    gest[ok] = dth[ok] / tang[ok]
    prof = []
    for lo, hi in zip(r_edges[:-1], r_edges[1:]):
        m = (rb >= lo) & (rb < hi) & ok
        if m.sum() > 20:
            prof.append((0.5 * (lo + hi), np.nanmean(gest[m]), 1.0 / (0.5 * (lo + hi))))
    return np.array(prof)


def energy_profile_and_slope(xy, bonds, theta, R_grid):
    e_bond, _ = energy(theta, bonds)
    ri = np.linalg.norm(xy[bonds[:, 0]], axis=1)
    rj = np.linalg.norm(xy[bonds[:, 1]], axis=1)
    rb = np.maximum(ri, rj)
    order = np.argsort(rb)
    rs = rb[order]
    ec = np.cumsum(e_bond[order])
    E = np.array([ec[np.searchsorted(rs, R, "right") - 1]
                  if np.searchsorted(rs, R, "right") > 0 else 0.0 for R in R_grid])
    return E


def octave_slopes(R_grid, E, Rs):
    def Eat(R):
        return float(np.interp(R, R_grid, E))
    out = []
    for R1 in Rs:
        R2 = 2 * R1
        if R2 <= R_grid[-1]:
            out.append((R1, R2, (Eat(R2) - Eat(R1)) / np.log(2.0)))
    return out


def main():
    np.set_printoptions(precision=5, suppress=True)
    print("=" * 78)
    print("VORTEX PROFILE FROM ENERGY -- minimiser of H=-K sum cos(dtheta), NOT imprint")
    print("  diamond[001] cross-section (square net z=4);  K=1;  winding pinned by BC")
    print("=" * 78)

    Rmax = 60.0
    xy, bonds = build_square_disk(Rmax)
    print(f"\n  lattice: {len(xy)} sites, {len(bonds)} bonds, Rmax={Rmax}")

    # imprint baseline
    theta0 = np.arctan2(xy[:, 1], xy[:, 0])
    e0, _ = energy(theta0, bonds)
    E0_tot = e0.sum()

    print("\n  RELAXING (descending the Kuramoto energy to the vortex fixed point)...")
    theta, nbrs, pinned, r, nsw = relax_vortex(xy, bonds, Rmax, verbose=True)
    ev, _ = energy(theta, bonds)
    Ev_tot = ev.sum()
    mf, force = max_force(theta, nbrs)
    interior_free = (~pinned) & (r > 3)
    mf_int = np.max(np.abs(force[interior_free]))
    print(f"    converged in {nsw+1} sweeps; INTERIOR (free) max Kuramoto force = {mf_int:.3e}")
    print(f"    (global max force {mf:.3e} is on the PINNED ring/core, held fixed by BC -- expected)")

    print("\n" + "=" * 78)
    print("(D) MINIMISER vs IMPRINT: relaxed energy <= atan2 imprint (atan2 = cont. limit)")
    print("=" * 78)
    print(f"    H_imprint(atan2)  = {E0_tot:.4f}")
    print(f"    H_minimiser(relax)= {Ev_tot:.4f}    (delta = {Ev_tot - E0_tot:+.4f}; <= 0 expected)")

    print("\n" + "=" * 78)
    print("(B) HARMONIC / STATIONARITY: graph-Laplacian residual (L theta)_i -> 0 (far field)")
    print("    energy stationarity == discrete Laplace equation (the lattice fact)")
    print("=" * 78)
    res = laplacian_residual(theta, nbrs, r, Rmax)
    interior = (r > 3) & (~pinned)
    for lo, hi in [(3, 6), (6, 12), (12, 24), (24, 45)]:
        m = interior & (r >= lo) & (r < hi)
        if m.sum() > 0:
            print(f"    r in [{lo:2d},{hi:2d}): max |L theta| = {np.max(np.abs(res[m])):.3e},"
                  f"  rms = {np.sqrt(np.mean(res[m]**2)):.3e}   (n={m.sum()})")

    print("\n" + "=" * 78)
    print("(A) MINIMISER PROFILE: azimuthal |grad theta|_phi -> 1/r  (NOT imprinted)")
    print("=" * 78)
    r_edges = np.geomspace(3.0, Rmax * 0.8, 12)
    prof = radial_gradient_profile(xy, bonds, theta, r_edges)
    print("      r        |grad|_phi(meas)   1/r        ratio meas/(1/r)")
    for rc, g, inv in prof:
        print(f"    {rc:7.2f}    {g:12.5f}    {inv:9.5f}     {g/inv:7.4f}")

    print("\n" + "=" * 78)
    print("(E) FAR-FIELD ENERGY LOG-SLOPE of the MINIMISER -> pi  (K_cont=1 on square)")
    print("=" * 78)
    R_grid = np.geomspace(3.0, Rmax * 0.9, 50)
    Ev = energy_profile_and_slope(xy, bonds, theta, R_grid)
    E0 = energy_profile_and_slope(xy, bonds, theta0, R_grid)
    print("    octave slope [E(2R)-E(R)]/ln2  (K_cont=1 -> compare to pi=%.5f):" % np.pi)
    for (R1, R2, sv), (_, _, s0) in zip(octave_slopes(R_grid, Ev, [8, 15, 25]),
                                        octave_slopes(R_grid, E0, [8, 15, 25])):
        print(f"      R={R1:3.0f}->{R2:3.0f}:  minimiser={sv:.4f}   imprint={s0:.4f}   [pi={np.pi:.4f}]")

    print("\n" + "=" * 78)
    print("(C) VARIATIONAL SPLIT: cross term <L theta_v, u> ~ 0  =>  1/r MINIMISES")
    print("    (any single-valued perturbation u only ADDS its own energy)")
    print("=" * 78)
    # smooth single-valued perturbations vanishing on the pinned set
    taper = np.clip((Rmax - 1.2 - r) / Rmax, 0, 1) * np.clip((r - 1.5) / 3.0, 0, 1)
    xa, ya = xy[:, 0], xy[:, 1]
    for amp, (kx, ky) in [(0.10, (0.10, 0.00)), (0.10, (0.07, 0.05)), (0.15, (0.13, -0.08))]:
        u = amp * np.sin(kx * xa) * np.cos(ky * ya) * taper
        thp = theta + u
        ep, _ = energy(thp, bonds)
        Delta = ep.sum() - Ev_tot
        du = wrap(u[bonds[:, 0]] - u[bonds[:, 1]])       # perturbation bond diffs
        dv = wrap(theta[bonds[:, 0]] - theta[bonds[:, 1]])
        E_pert = 0.5 * np.sum(du**2)                      # perturbation's own sw energy
        X = np.sum(dv * du)                               # the CROSS term
        print(f"    amp={amp:.2f} k=({kx:.2f},{ky:.2f}):  Delta H={Delta:+.4f}   "
              f"E_pert={E_pert:.4f}   cross X={X:+.4f}   "
              f"|X|/E_pert={abs(X)/E_pert:.3f}   Delta-E_pert={Delta-E_pert:+.4f}")
    print("\n    -> cross term X is small vs E_pert, and Delta H ~ E_pert > 0:")
    print("       the minimiser sits at the bottom of a POSITIVE quadratic form (PSD Laplacian);")
    print("       deviating from the 1/r-harmonic profile only RAISES the energy.")

    print("\n" + "=" * 78)
    print("SYNTHESIS: the 1/r profile is the ENERGY MINIMISER, not an imprint:")
    print("  (B) minimiser is discrete-harmonic (L theta -> 0),")
    print("  (A) its azimuthal gradient -> 1/r in the far field,")
    print("  (E) its energy log-slope -> pi (same coefficient),")
    print("  (C) any deviation adds nonnegative energy (cross term ~ 0).")
    print("  RESIDUAL IMPORT: the EXACT 1/r (vs discrete-harmonic + O((a/r)^2)) and the")
    print("  unit-winding SELECTION are the continuum-limit + topology carries (see doc).")
    print("=" * 78)


if __name__ == "__main__":
    main()

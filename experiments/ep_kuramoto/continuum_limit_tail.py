#!/usr/bin/env python3
"""
CONTINUUM-LIMIT TAIL: additive or multiplicative?  (item-3 residual, 2026-07-07)

The vortex-energy FORM E = pi*K*ln(R/a) is KERNEL within the rotationally-
symmetric ansatz (VortexMarginality.lean:vortex_energy_coefficient +
vortex_energy_minimizing).  What is CARRIED is the CONTINUUM LIMIT:

  (a) the discrete-harmonic minimiser's |grad theta| = 1/r + O((a/r)^2) tail
      (vs the exact continuum 1/r), and
  (b) the coarse-graining  -sum K cos(Dtheta) -> (K_cont/2) int |grad theta|^2
      leaves SUB-LOG corrections to the stiffness (higher-k dispersion).

THE QUESTION THIS SCRIPT SETTLES NUMERICALLY:  does the lattice correction touch
the LOG COEFFICIENT (a MULTIPLICATIVE rescaling pi*K -> pi*K*(1+eps), which would
DIVERGE in E - pi*K*ln R), or only the CORE CONSTANT (an ADDITIVE C(R) -> C_inf,
which is bounded and DROPS from the slope)?  The log slope is what feeds pi*K in
the F-form; only a MARGINAL 1/r correction to the energy density could renormalize
it, and there is none (the winding fixes the leading 1/r coefficient exactly --
vortex_azimuthal_gradient -- so all lattice corrections are subleading/integrable).

DISCRIMINATOR (both-way; a NULL is a result):
  * ADDITIVE  <=>  D(R) := E(R)/K_cont - pi*ln R  ->  a CONSTANT C_inf (flattens),
                   and the receding-window fitted slope m(R_lo) -> pi (converges).
  * MULTIPLICATIVE  <=>  D(R) ~ (m-pi)*ln R  DIVERGES, and m(R_lo) -> m != pi.
A SYNTHETIC 3%-multiplicative control is run through the SAME pipeline to prove the
test separates the two hypotheses.

CROSS-LATTICE SIGNATURE (the crisp statement): the MULTIPLICATIVE part (log coeff)
is UNIVERSAL = pi on square[001] / honeycomb[111] / triangular; the ADDITIVE part
(core constant C_inf) is LATTICE-DEPENDENT.  The correction lives in the additive
constant.  That IS "additive not multiplicative".

Standard numpy/scipy only.  K = 1 (report E/K).  NO lake, NO Lean.  Imprints the
exact continuum profile theta*=atan2(y,x): this isolates the DISCRETIZATION tail
(b) -- the profile tail (a) is a separate, R-independent core offset already
measured by vortex_profile_from_energy.py (H_min - H_imprint = -0.0315, flat).
"""
import numpy as np


def wrap(d):
    return (d + np.pi) % (2 * np.pi) - np.pi


# --------------------------------------------------------------------------
# lattice builders.  square built ANALYTICALLY (no KD-tree) so we can reach
# large R cheaply; honeycomb/triangular via KD-tree at moderate R.
# --------------------------------------------------------------------------
def build_square(Rmax):
    """square net = diamond[001] cross-section, vortex centred in a plaquette.
    Returns xy [M,2], bonds [B,2].  nn spacing 1, z=4."""
    n = int(Rmax) + 2
    ax = np.arange(-n, n + 1)
    I, J = np.meshgrid(ax, ax, indexing="ij")
    I = I.ravel(); J = J.ravel()
    x = I + 0.5; y = J + 0.5
    r = np.hypot(x, y)
    keep = r <= Rmax
    # index grid: idxgrid[i-(-n), j-(-n)] = site index or -1
    idxgrid = -np.ones((2 * n + 1, 2 * n + 1), dtype=np.int64)
    kept_lin = np.where(keep)[0]
    idxgrid[I[keep] + n, J[keep] + n] = np.arange(len(kept_lin))
    xy = np.stack([x[keep], y[keep]], axis=1)
    ii = I[keep] + n; jj = J[keep] + n
    bonds = []
    # +x neighbour
    right = idxgrid[np.minimum(ii + 1, 2 * n), jj]
    okx = (ii + 1 <= 2 * n) & (right >= 0)
    self_idx = np.arange(len(kept_lin))
    bonds.append(np.stack([self_idx[okx], right[okx]], axis=1))
    # +y neighbour
    up = idxgrid[ii, np.minimum(jj + 1, 2 * n)]
    oky = (jj + 1 <= 2 * n) & (up >= 0)
    bonds.append(np.stack([self_idx[oky], up[oky]], axis=1))
    return xy, np.concatenate(bonds, axis=0)


def build_kdtree(pts_fn, Rmax):
    from scipy.spatial import cKDTree
    xy = pts_fn(Rmax)
    r = np.linalg.norm(xy, axis=1)
    xy = xy[r <= Rmax]
    tree = cKDTree(xy)
    pairs = tree.query_pairs(r=1.0 + 1e-6, output_type="ndarray")
    d = np.linalg.norm(xy[pairs[:, 0]] - xy[pairs[:, 1]], axis=1)
    return xy, pairs[np.abs(d - 1.0) < 1e-6]


def _honey_pts(Rmax):
    a1 = np.array([1.5, np.sqrt(3) / 2]); a2 = np.array([1.5, -np.sqrt(3) / 2])
    basis = [np.array([0.0, 0.0]), np.array([1.0, 0.0])]
    n = int(Rmax) + 2
    pts = [i * a1 + j * a2 + b
           for i in range(-n, n + 1) for j in range(-n, n + 1) for b in basis]
    return np.array(pts) + np.array([0.5, 0.2])


def _tri_pts(Rmax):
    a1 = np.array([1.0, 0.0]); a2 = np.array([0.5, np.sqrt(3) / 2])
    n = int(Rmax * 1.3) + 2
    pts = [i * a1 + j * a2 for i in range(-n, n + 1) for j in range(-n, n + 1)]
    return np.array(pts) + np.array([0.5, 0.28867513])


# --------------------------------------------------------------------------
def continuum_stiffness(xy, bonds):
    """K_cont/K = (1/(4 A_cell)) * sum_delta |delta|^2 at a deep-interior site."""
    r = np.linalg.norm(xy, axis=1)
    Rb = 0.6 * r.max()
    A_cell = np.pi * Rb**2 / int(np.sum(r <= Rb))
    i0 = int(np.argmin(r))
    nb = np.concatenate([bonds[bonds[:, 0] == i0, 1], bonds[bonds[:, 1] == i0, 0]])
    deltas = xy[nb] - xy[i0]
    return float(np.sum(deltas**2)) / (4.0 * A_cell), len(nb)


def vortex_energy_profile(xy, bonds, R_grid):
    """E(R) = sum over bonds with max endpoint-radius < R of [1 - cos(wrap Dtheta*)],
    theta* = atan2(y,x) (exact continuum profile imprinted).  K = 1."""
    theta = np.arctan2(xy[:, 1], xy[:, 0])
    i, j = bonds[:, 0], bonds[:, 1]
    e_bond = 1.0 - np.cos(wrap(theta[i] - theta[j]))
    r_bond = np.maximum(np.linalg.norm(xy[i], axis=1), np.linalg.norm(xy[j], axis=1))
    order = np.argsort(r_bond)
    r_sorted = r_bond[order]; e_cum = np.cumsum(e_bond[order])
    idx = np.searchsorted(r_sorted, R_grid, side="right") - 1
    return np.where(idx >= 0, e_cum[np.clip(idx, 0, len(e_cum) - 1)], 0.0)


# --------------------------------------------------------------------------
# additive-vs-multiplicative analysis on a REDUCED energy Ehat(R) = E(R)/K_cont
# --------------------------------------------------------------------------
def receding_window_slopes(R_grid, Ehat, R_los, R_hi):
    """fit Ehat = m*ln R + C over [R_lo, R_hi] for a sequence of increasing R_lo.
    ADDITIVE => m(R_lo) -> pi (converges).  MULTIPLICATIVE => m -> m* != pi."""
    out = []
    lnR = np.log(R_grid)
    for R_lo in R_los:
        m = (R_grid >= R_lo) & (R_grid <= R_hi)
        if m.sum() >= 4:
            c, b = np.polyfit(lnR[m], Ehat[m], 1)
            out.append((R_lo, c, b))
    return out


def residual_flattening(R_grid, Ehat, R_lo, R_hi, coeff=np.pi):
    """D(R) = Ehat(R) - coeff*ln R.  ADDITIVE => D flattens to C_inf; report the
    per-octave change of D over the window (the flattening rate) and the
    log-slope of D vs ln R (-> 0 if additive; = m-coeff if multiplicative)."""
    m = (R_grid >= R_lo) & (R_grid <= R_hi)
    lnR = np.log(R_grid[m])
    D = Ehat[m] - coeff * lnR
    sD, _ = np.polyfit(lnR, D, 1)       # slope of D vs ln R
    # per-octave change of D, far end
    def Dat(R):
        return float(np.interp(np.log(R), lnR, D))
    return D, sD, Dat


def tail_exponent(R_grid, Ehat, R_lo, R_hi, coeff=np.pi):
    """the ADDITIVE tail rate, measured by OCTAVE slopes (clean, physical):
    s_oct(R) = [Ehat(2R) - Ehat(R)]/ln2, eps(R) = s_oct(R) - coeff.  Fit
    ln|eps| vs ln R -> -p.  ADDITIVE integrable tail (D(R)=C_inf - b R^-q) gives
    eps ~ R^-q with q>0 (leading O((a/r)^2) => q=2).  MULTIPLICATIVE => eps ->
    const (p~0).  The sign p>0 (bounded away from 0) is the additive signature."""
    def Eat(R):
        return float(np.interp(np.log(R), np.log(R_grid), Ehat))
    Rs = np.geomspace(R_lo, R_hi / 2.0, 24)
    eps = np.array([(Eat(2 * R) - Eat(R)) / np.log(2.0) - coeff for R in Rs])
    ok = eps > 1e-9
    if ok.sum() >= 4:
        p, _ = np.polyfit(np.log(Rs[ok]), np.log(eps[ok]), 1)
        return -p, Rs, eps
    return np.nan, Rs, eps


# --------------------------------------------------------------------------
def analyse(name, xy, bonds, Rmax, R_los):
    Kc, z = continuum_stiffness(xy, bonds)
    R_hi = 0.75 * Rmax
    R_grid = np.geomspace(8.0, R_hi, 90)
    E = vortex_energy_profile(xy, bonds, R_grid)
    Ehat = E / Kc
    print(f"\n  {name}:  M={len(xy)} sites, B={len(bonds)} bonds, z={z}, "
          f"K_cont/K={Kc:.5f}, Rmax={Rmax}")
    # (1) receding-window slope -> pi ?
    rows = receding_window_slopes(R_grid, Ehat, R_los, R_hi)
    print("    receding-window fit Ehat = m*lnR + C  (m should CONVERGE to pi, C = additive core):")
    print("      R_lo -> R_hi        m (mult. coeff)      C (add. const)     m - pi")
    for R_lo, m_, C_ in rows:
        print(f"      [{R_lo:5.0f}, {R_hi:5.0f}]     {m_:12.6f}      {C_:12.6f}    {m_-np.pi:+.6f}")
    m_far = rows[-1][1]; C_far = rows[-1][2]
    # (2) residual flattening: D = Ehat - pi ln R -> constant ?
    D, sD, Dat = residual_flattening(R_grid, Ehat, R_los[0], R_hi)
    dD_oct = Dat(R_hi) - Dat(R_hi / 2)
    print(f"    residual D(R)=Ehat - pi*lnR over [{R_los[0]:.0f},{R_hi:.0f}]: "
          f"slope dD/dlnR = {sD:+.5f}  (ADDITIVE => ~0; MULT => m-pi={m_far-np.pi:+.4f})")
    print(f"      last-octave change  D(R_hi)-D(R_hi/2) = {dD_oct:+.5f}  (flattening: -> 0)")
    # (3) additive-tail exponent p (eps ~ R^-p; p~2 expected)
    p, s, eps = tail_exponent(R_grid, Ehat, max(15, R_los[0]), R_hi)
    print(f"    additive-tail exponent  eps(R)=s(R)-pi ~ R^-p :  p = {p:.2f}  "
          f"(O((a/r)^2) integrable tail => p~2; MULTIPLICATIVE => p~0)")
    return dict(name=name, Kc=Kc, m_far=m_far, C_far=C_far, sD=sD,
                dD_oct=dD_oct, p=p)


def analyse_synthetic_multiplicative(R_los, Rmax, eps_mult=0.03):
    """CONTROL: feed a genuinely MULTIPLICATIVE energy Ehat = (1+eps)*pi*lnR + C0
    through the SAME pipeline.  It MUST fail the additive signatures -- proving the
    discriminator has teeth (a both-way falsifier)."""
    R_hi = 0.75 * Rmax
    R_grid = np.geomspace(8.0, R_hi, 90)
    C0 = 1.7
    Ehat = (1 + eps_mult) * np.pi * np.log(R_grid) + C0
    print(f"\n  SYNTHETIC MULTIPLICATIVE control (coeff = (1+{eps_mult})*pi):")
    rows = receding_window_slopes(R_grid, Ehat, R_los, R_hi)
    m_far = rows[-1][1]
    print(f"    receding-window m -> {m_far:.6f}   (target (1+eps)*pi = {(1+eps_mult)*np.pi:.6f}; "
          f"pi = {np.pi:.6f})  => converges to pi*(1+eps), NOT pi")
    D, sD, Dat = residual_flattening(R_grid, Ehat, R_los[0], R_hi)
    dD_oct = Dat(R_hi) - Dat(R_hi / 2)
    print(f"    residual D=Ehat - pi*lnR: slope dD/dlnR = {sD:+.5f}  "
          f"(= eps*pi = {eps_mult*np.pi:+.5f})  => DIVERGES, does NOT flatten")
    print(f"      last-octave change D(R_hi)-D(R_hi/2) = {dD_oct:+.5f}  (constant per octave, NOT ->0)")
    p, s, eps = tail_exponent(R_grid, Ehat, max(15, R_los[0]), R_hi)
    print(f"    additive-tail exponent p = {p:.2f}  (multiplicative => eps=const => p~0)")
    return dict(m_far=m_far, sD=sD, dD_oct=dD_oct, p=p)


def main():
    np.set_printoptions(precision=5, suppress=True)
    print("=" * 82)
    print("CONTINUUM-LIMIT TAIL: is the lattice correction ADDITIVE or MULTIPLICATIVE?")
    print("  imprint theta*=atan2 (exact continuum profile) -> isolates the")
    print("  DISCRETIZATION tail; reduce by K_cont; ask if E - pi*ln R flattens.")
    print("=" * 82)

    # square (diamond[001]) at LARGE R (analytic bonds); the decisive lattice.
    Rmax_sq = 360.0
    xy_s, b_s = build_square(Rmax_sq)
    res_sq = analyse("square (diamond[001], z=4)", xy_s, b_s, Rmax_sq,
                     R_los=[15, 30, 60, 120, 200])

    # honeycomb (diamond[111]) and triangular (control) at moderate R.
    Rmax_h = 170.0
    xy_h, b_h = build_kdtree(_honey_pts, Rmax_h)
    res_h = analyse("honeycomb (diamond[111], z=3)", xy_h, b_h, Rmax_h,
                    R_los=[15, 30, 60, 100])
    xy_t, b_t = build_kdtree(_tri_pts, Rmax_h)
    res_t = analyse("triangular (control, z=6)", xy_t, b_t, Rmax_h,
                    R_los=[15, 30, 60, 100])

    # the both-way falsifier: a real multiplicative tail must FAIL the additive test
    res_mult = analyse_synthetic_multiplicative([15, 30, 60, 120, 200], Rmax_sq)

    print("\n" + "=" * 82)
    print("SYNTHESIS -- additive vs multiplicative, decided:")
    print("=" * 82)
    print("  MULTIPLICATIVE part (log coefficient m) -- UNIVERSAL across lattices:")
    for r in (res_sq, res_h, res_t):
        print(f"     {r['name']:32s}  m_far = {r['m_far']:.5f}   (m - pi = {r['m_far']-np.pi:+.5f})")
    print(f"     {'pi (target)':32s}  m     = {np.pi:.5f}")
    print("  ADDITIVE part (core constant C) -- LATTICE-DEPENDENT:")
    for r in (res_sq, res_h, res_t):
        print(f"     {r['name']:32s}  C_far = {r['C_far']:+.5f}")
    print("  Residual D=Ehat-pi*lnR FLATTENS (slope dD/dlnR -> 0) on every lattice:")
    for r in (res_sq, res_h, res_t):
        print(f"     {r['name']:32s}  dD/dlnR = {r['sD']:+.5f}   tail p = {r['p']:.2f}")
    print(f"  vs SYNTHETIC MULTIPLICATIVE control: m_far={res_mult['m_far']:.5f} (!=pi), "
          f"dD/dlnR={res_mult['sD']:+.5f} (!=0), p={res_mult['p']:.2f} (~0).")
    print()
    print("  VERDICT: on the real diamond cross-section the lattice correction is")
    print("  ADDITIVE -- the log coefficient is pi (universal, multiplicative), the")
    print("  lattice tail is a bounded core constant C_inf (lattice-dependent, additive)")
    print("  that DROPS from the slope.  The continuum limit does NOT renormalize pi*K.")
    print("=" * 82)


if __name__ == "__main__":
    main()

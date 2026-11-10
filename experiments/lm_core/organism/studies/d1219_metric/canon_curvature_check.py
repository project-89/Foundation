#!/usr/bin/env python3
"""Curvature check for papers/current/lattice_theory/coherence_landscape_manifold.md (correction of 2026-11-10).

Section 5 of the paper printed, under the name of the Gaussian curvature of the von Mises information manifold
(K, mu), the curvature of the metric

    density metric:  diag(F_c(K), K R0_c(K)),   F_c(K) = 1 - A2(2K) = R0_c(K)/K,   R0_c(K) = I1(2K)/I0(2K),

which is what coherence_landscape_explorer.py builds from fisher_KK and fisher_mumu (code convention: the bond's
concentration is 2K). The Fisher metric of the family, as the paper's own section 1.4 states it, is

    Fisher metric:   diag(psi''(K), K R0(K)),   psi''(K) = Var[cos theta] = 1 - R0(K)^2 - R0(K)/K,   R0 = I1/I0,

with K the concentration (paper convention). This script computes both curvatures with the same formula,

    kappa = -1/(2 sqrt(E G)) d/dK [ G' / sqrt(E G) ]      for the metric E(K) dK^2 + G(K) dmu^2,

in closed form (sympy, from the Riccati equation R0' = 1 - R0^2 - R0/K), checks the closed forms against nested
numerical differentiation, checks the Fisher matrix itself by quadrature, and prints every number the corrected
paper quotes.

usage: python3 coherence_landscape_curvature_check.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
PI = mp.pi
K_BKT, K_CROSS, K_BULK = 2 / PI, 8 / PI**2, 16 / PI**2
R_STAR = mp.mpf("6.92")


def R0(x):
    """I1(x)/I0(x): the mean of cos(theta) at concentration x."""
    return mp.besseli(1, x) / mp.besseli(0, x)


def var(x):
    """psi''(x) = Var[cos theta] at concentration x: the Fisher information of the concentration."""
    r = R0(x)
    return 1 - r * r - r / x


# ---- closed forms from the Riccati equation -------------------------------------------------------------------
_K = sp.symbols("K", positive=True)
_R = sp.Function("R")(_K)
_r = sp.symbols("r")


def _closed_form(E, G, dR):
    """Curvature of E dK^2 + G dmu^2 as an expression in K and r = R(K), given R'(K) = dR."""
    rule = {sp.Derivative(_R, _K): dR}
    d = lambda e: sp.diff(e, _K).subs(rule)
    inner = d(G) / sp.sqrt(E * G)
    kappa = sp.simplify(-d(inner) / (2 * sp.sqrt(E * G)))
    return sp.simplify(kappa.subs(_R, _r))


# Fisher metric, paper convention: R = R0(K), R' = 1 - R^2 - R/K
_dR_p = 1 - _R**2 - _R / _K
KAPPA_F_EXPR = _closed_form(_dR_p, _K * _R, _dR_p)
# density metric, code convention: R = R0(2K), R' = 2 (1 - R^2) - R/K
_dR_c = 2 * (1 - _R**2) - _R / _K
KAPPA_D_EXPR = _closed_form(_R / _K, _K * _R, _dR_c)
_kf = sp.lambdify((_K, _r), KAPPA_F_EXPR, "mpmath")
_kd = sp.lambdify((_K, _r), KAPPA_D_EXPR, "mpmath")


def kappa_fisher(K):
    """Gaussian curvature of the Fisher metric diag(psi'', K R0) at concentration K."""
    return _kf(mp.mpf(K), R0(K))


def kappa_density(K):
    """Curvature of the density metric diag(R0_c/K, K R0_c) at code-convention coupling K."""
    return _kd(mp.mpf(K), R0(2 * mp.mpf(K)))


def kappa_numeric(E, G, K):
    """The same formula by nested numerical differentiation (an independent route)."""
    inner = lambda k: mp.diff(G, k) / mp.sqrt(E(k) * G(k))
    return -mp.diff(inner, K) / (2 * mp.sqrt(E(K) * G(K)))


def fisher_matrix_by_quadrature(K):
    """E[(d_K log p)^2], E[(d_mu log p)^2] and the cross term at mu = 0, by quadrature (no Bessel identities)."""
    Z = mp.quad(lambda t: mp.exp(K * mp.cos(t)), [-PI, 0, PI])
    mean = mp.quad(lambda t: mp.cos(t) * mp.exp(K * mp.cos(t)), [-PI, 0, PI]) / Z
    p = lambda t: mp.exp(K * mp.cos(t)) / Z
    gKK = mp.quad(lambda t: (mp.cos(t) - mean) ** 2 * p(t), [-PI, 0, PI])
    gmm = mp.quad(lambda t: (K * mp.sin(t)) ** 2 * p(t), [-PI, 0, PI])
    gKm = mp.quad(lambda t: (mp.cos(t) - mean) * (K * mp.sin(t)) * p(t), [-PI, 0, PI])
    return gKK, gmm, gKm


def f(x, n=6):
    return mp.nstr(x, n, strip_zeros=False)


def main():
    print("closed forms (r stands for the R0 of the metric's own convention)")
    print("  kappa_Fisher(K, r)  =", KAPPA_F_EXPR)
    print("  kappa_density(K, r) =", KAPPA_D_EXPR)

    print("\nA. the Fisher matrix of the von Mises family by quadrature, against psi'' and K R0")
    for K in (mp.mpf("0.05"), K_BKT, K_BULK, mp.mpf(5)):
        gKK, gmm, gKm = fisher_matrix_by_quadrature(K)
        print(f"  K {f(K)}: g_KK {f(gKK, 12)} vs psi'' {f(var(K), 12)}; g_mumu {f(gmm, 12)} vs K R0 "
              f"{f(K * R0(K), 12)}; cross {f(abs(gKm), 3)}")

    print("\nB. closed forms against nested numerical differentiation (largest absolute difference)")
    worst_f = worst_d = mp.mpf(0)
    for K in (mp.mpf("0.05"), mp.mpf("0.3"), K_BKT, K_CROSS, K_BULK, mp.mpf(3), mp.mpf(8)):
        nf = kappa_numeric(var, lambda k: k * R0(k), K)
        nd = kappa_numeric(lambda k: R0(2 * k) / k, lambda k: k * R0(2 * k), K)
        worst_f = max(worst_f, abs(nf - kappa_fisher(K)))
        worst_d = max(worst_d, abs(nd - kappa_density(K)))
    print(f"  Fisher metric {f(worst_f, 3)}; density metric {f(worst_d, 3)}")

    print("\nC. the paper's table: curvature of the density metric (as printed) and of the Fisher metric")
    print("  K (as the paper lists it)   printed   density metric   Fisher metric at K   Fisher metric at 2K")
    for name, K, printed in (("0.05", mp.mpf("0.05"), "0.997"), ("K_BKT", K_BKT, "0.649"),
                             ("K_cross", K_CROSS, "0.512"), ("K_bulk", K_BULK, "0.137")):
        print(f"  {name:8s} {f(K, 6):>9s}   {printed}   {f(kappa_density(K), 6):>10s}   "
              f"{f(kappa_fisher(K), 6):>10s}   {f(kappa_fisher(2 * K), 6):>10s}")

    print("\nD. the Fisher metric's curvature: limits, sign, turning point")
    for K in ("0.001", "0.01", "0.1"):
        K = mp.mpf(K)
        print(f"  K {f(K, 3)}: kappa {f(kappa_fisher(K), 8)}, kappa / K^2 {f(kappa_fisher(K) / K**2, 8)}")
    for K in (5, 20, 80, 500):
        print(f"  K {K}: kappa {f(kappa_fisher(K), 10)}")
    grid = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(-160, 121)]      # 1e-4 .. 1e3
    vals = [kappa_fisher(K) for K in grid]
    print(f"  on {len(grid)} points from {f(grid[0], 3)} to {f(grid[-1], 3)}: largest value {f(max(vals), 6)}, "
          f"smallest {f(min(vals), 8)}; positive values {sum(1 for v in vals if v > 0)}")
    dk = lambda K: mp.diff(kappa_fisher, K)
    K_min = mp.findroot(dk, mp.mpf(4))
    print(f"  minimum at K {f(K_min, 6)}: kappa {f(kappa_fisher(K_min), 8)} (below -1/2 by "
          f"{f(-mp.mpf(1) / 2 - kappa_fisher(K_min), 4)})")
    K_half = mp.findroot(lambda K: kappa_fisher(K) + mp.mpf(1) / 2, mp.mpf(2))
    print(f"  kappa crosses -1/2 at K {f(K_half, 6)}")
    falling = all(vals[i + 1] < vals[i] for i in range(len(grid) - 1) if grid[i + 1] < K_min)
    rising = all(vals[i + 1] > vals[i] for i in range(len(grid) - 1) if grid[i] > K_min)
    print(f"  falls on the grid below the minimum: {falling}; rises on the grid above it: {rising}")
    K_steep = mp.findroot(lambda K: mp.diff(kappa_fisher, K, 2), mp.mpf(1))
    print(f"  steepest fall at K {f(K_steep, 6)}: kappa {f(kappa_fisher(K_steep), 6)}, slope {f(dk(K_steep), 6)}")

    print("\nE. the density metric's curvature (the quantity printed before the correction)")
    for K in ("0.001", "0.01"):
        print(f"  K {K}: {f(kappa_density(mp.mpf(K)), 8)}")
    for K in (5, 20, 80):
        print(f"  K {K}: {f(kappa_density(K), 6)}")
    dvals = [kappa_density(K) for K in grid]
    print(f"  positive on the whole grid: {all(v > 0 for v in dvals)}; falls on the whole grid: "
          f"{all(dvals[i + 1] < dvals[i] for i in range(len(grid) - 1))}")
    roots = []
    d2 = lambda K: mp.diff(kappa_density, K, 2)
    scan = [mp.mpf(i) / 100 for i in range(2, 500)]
    s = [d2(K) for K in scan]
    for i in range(len(scan) - 1):
        if s[i] * s[i + 1] < 0:
            roots.append(mp.findroot(d2, (scan[i], scan[i + 1]), solver="anderson"))
    print("  zeros of its second derivative on [0.02, 5]:", ", ".join(f(x, 6) for x in roots) or "none")
    for x in roots:
        print(f"    at K {f(x, 6)}: kappa {f(kappa_density(x), 6)}, slope {f(mp.diff(kappa_density, x), 6)}")
    low = [d2(K) for K in grid if K < mp.mpf("0.02")]
    high = [d2(K) for K in grid if K > 5]
    print(f"  second derivative below K 0.02 ({len(low)} grid points): all negative {all(v < 0 for v in low)}; "
          f"above K 5 ({len(high)} grid points): all positive {all(v > 0 for v in high)}")
    f2 = lambda K: mp.diff(kappa_fisher, K, 2)
    fs = [f2(K) for K in grid]
    turns = [grid[i] for i in range(len(grid) - 1) if fs[i] * fs[i + 1] < 0]
    print("  for comparison, the Fisher curvature's second derivative changes sign on the grid between "
          + "; ".join(f"{f(K, 4)} and {f(grid[grid.index(K) + 1], 4)}" for K in turns))
    for K in turns:
        x = mp.findroot(f2, (K, grid[grid.index(K) + 1]), solver="anderson")
        print(f"    inflection at K {f(x, 6)}: kappa {f(kappa_fisher(x), 6)}, slope {f(mp.diff(kappa_fisher, x), 6)}")

    print("\nF. section 6.4: the CLR flow R0(K) - 2K/r at r = 6.92, three ways")
    K_eq = mp.findroot(lambda K: R0(K) - 2 * K / R_STAR, mp.mpf("2.7"))
    print(f"  K_eq {f(K_eq, 6)}")
    print("  K        v_Euclid   psi''      natural v/psi''   ratio   Fisher length sqrt(psi'') v   "
          "printed: F_c   v/F_c")
    for i in (0, 2, 4, 6, 8):
        K = mp.mpf("0.1") + i * (K_eq - mp.mpf("0.01") - mp.mpf("0.1")) / 9
        v = R0(K) - 2 * K / R_STAR
        print(f"  {f(K, 4)}   {f(v, 4)}   {f(var(K), 4)}   {f(v / var(K), 4)}   {f(1 / var(K), 4)}   "
              f"{f(mp.sqrt(var(K)) * v, 4)}   {f(R0(2 * K) / K, 4)}   {f(v / (R0(2 * K) / K), 4)}")
    for K in (mp.mpf("0.001"), mp.mpf(10), mp.mpf(50)):
        print(f"  K {f(K, 3)}: psi'' {f(var(K), 8)}, 2 K^2 psi'' {f(2 * K * K * var(K), 8)}")

    print("\nG. the information density in the two conventions, and psi'' at the three couplings")
    print("  coupling   K          psi''(K)   R0(K)/K (paper conv.)   F_c(K) = R0(2K)/K (as printed)")
    for name, K in (("K_BKT", K_BKT), ("K_cross", K_CROSS), ("K_bulk", K_BULK)):
        print(f"  {name:8s}   {f(K, 6)}   {f(var(K), 6)}   {f(R0(K) / K, 6)}   {f(R0(2 * K) / K, 6)}")
    target = mp.exp(-mp.mpf(1) / 2)
    ratio_c = (R0(2 * K_BULK) / K_BULK) / (R0(2 * K_BKT) / K_BKT)
    ratio_p = (R0(K_BULK) / K_BULK) / (R0(K_BKT) / K_BKT)
    print(f"  ratio bulk/BKT: as printed (code convention) {f(ratio_c, 8)}, 1/sqrt(e) {f(target, 8)}, gap "
          f"{f((ratio_c - target) / target * 1e6, 4)} ppm; paper convention {f(ratio_p, 8)}")
    print("  density-metric distances int sqrt(F_c) dK (section 4, as printed) beside Fisher-Rao int sqrt(psi'') dK")
    for name, a, b in (("d(0+, K_BKT)", mp.mpf(0), K_BKT), ("d(K_BKT, K_cross)", K_BKT, K_CROSS),
                       ("d(K_BKT, K_bulk)", K_BKT, K_BULK), ("d(K_cross, K_bulk)", K_CROSS, K_BULK),
                       ("d(0+, K_bulk)", mp.mpf(0), K_BULK)):
        dens = mp.quad(lambda K: mp.sqrt(R0(2 * K) / K), [a, b])
        fr = mp.quad(lambda K: mp.sqrt(var(K)), [a, b])
        print(f"  {name:20s} {f(dens, 4)}   {f(fr, 4)}")
    # coherence_landscape_explorer.py starts its "0+" distances at K = 0.005
    eps = mp.mpf("0.005")
    dens = lambda a, b: mp.quad(lambda K: mp.sqrt(R0(2 * K) / K), [a, b])
    fr = lambda a, b: mp.quad(lambda K: mp.sqrt(var(K)), [a, b])
    print("  the same two '0+' rows from K = 0.005 (the lower limit the explorer script used)")
    print(f"  d(0.005, K_BKT)      {f(dens(eps, K_BKT), 4)}   {f(fr(eps, K_BKT), 4)}")
    print(f"  d(0.005, K_bulk)     {f(dens(eps, K_BULK), 4)}   {f(fr(eps, K_BULK), 4)}")
    print("  ratios d(vacuum, K_BKT) / d(K_BKT, K_bulk) and d(vacuum, K_BKT) / d(vacuum, K_bulk)")
    print(f"  density metric from 0.005: {f(dens(eps, K_BKT) / dens(K_BKT, K_BULK), 4)}, "
          f"{f(dens(eps, K_BKT) / dens(eps, K_BULK), 4)}")
    print(f"  density metric from 0:     {f(dens(0, K_BKT) / dens(K_BKT, K_BULK), 4)}, "
          f"{f(dens(0, K_BKT) / dens(0, K_BULK), 4)}")
    print(f"  Fisher-Rao from 0:         {f(fr(0, K_BKT) / fr(K_BKT, K_BULK), 4)}, "
          f"{f(fr(0, K_BKT) / fr(0, K_BULK), 4)}")

    print("\nH. both curvatures in the first two circular moments, R0 and A2 = I2/I0 = 1 - 2 R0 / K")
    A2 = lambda x: 1 - 2 * R0(x) / x

    def fisher_moment_form(K):
        K = mp.mpf(K)
        r, a2 = R0(K), A2(K)
        return -(r * r - a2) * (a2 - r**4) / (4 * r * r * var(K) ** 2)

    def density_moment_form(K):
        x = 2 * mp.mpf(K)
        r, a2 = R0(x), A2(x)
        return x * (a2 - r**4) / r**3

    print("  kappa_Fisher  = -(R0^2 - A2)(A2 - R0^4) / (4 R0^2 psi''^2)            at concentration K")
    print("  kappa_density = x (A2 - R0^4) / R0^3                                  at concentration x = 2K")
    print(f"  largest difference from the closed forms above on the grid: Fisher "
          f"{f(max(abs(fisher_moment_form(K) - kappa_fisher(K)) for K in grid), 3)}, density "
          f"{f(max(abs(density_moment_form(K) - kappa_density(K)) for K in grid), 3)}")
    turan = [R0(K) ** 2 - A2(K) for K in grid]
    wrapped = [A2(K) - R0(K) ** 4 for K in grid]
    print(f"  R0^2 - A2 > 0 on the whole grid: {all(v > 0 for v in turan)} (Turan: I1^2 > I0 I2)")
    print(f"  A2 - R0^4 > 0 on the whole grid: {all(v > 0 for v in wrapped)} (a wrapped normal has A2 = R0^4)")
    for K in (mp.mpf("0.001"), mp.mpf("0.01")):
        print(f"  K {f(K, 3)}: (A2 - R0^4) / K^2 {f((A2(K) - R0(K) ** 4) / K**2, 8)}   (1/8 expected)")
    for K in (mp.mpf(100), mp.mpf(1000)):
        print(f"  K {f(K, 4)}: (A2 - R0^4) K^3 {f((A2(K) - R0(K) ** 4) * K**3, 8)}   (1/2 expected)")
    for name, K in (("K_BKT", K_BKT), ("2 K_BKT", 2 * K_BKT), ("K_bulk", K_BULK), ("2 K_bulk", 2 * K_BULK)):
        print(f"  {name:9s} K {f(K, 6)}: R0 {f(R0(K), 6)}, A2 {f(A2(K), 6)}, R0^4 {f(R0(K) ** 4, 6)}, "
              f"kappa_Fisher {f(fisher_moment_form(K), 6)}")


if __name__ == "__main__":
    main()

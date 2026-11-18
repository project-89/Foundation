"""11.308 (development): the alignment of FIXED coupling patterns on the square lattice of oscillators, for the
comparison of T log Z between a whole lattice and a gathered one. Nothing here learns.

For a fixed pattern of couplings K_e and the energy H = - sum_e K_e cos(dtheta_e), with Z the integral of
exp(-s H / T) over the phases,
    d log Z / d s = <S>_s / T,   S = sum_e K_e cos(dtheta_e),   log Z(0) = N log 2 pi,
so log Z - N log 2 pi is the integral of <S> / T over the common scale s from 0 to 1. This file stores <S> on a
grid; judge_edge.py integrates it.

Two samplers.
  metro  exact equilibrium: one Metropolis sweep (step width adapted while settling) and NOR over-relaxation
         sweeps (each phase reflected about its local field, which keeps the energy) per pass. Sites with no live
         bond are skipped (they do not enter S).
  lang   the time-stepped lattice of form_hebb2.py's static arm: th += dt (forces) + sqrt(2 T dt) noise, all sites
         at once, S and the mean cosine sampled every SAMP steps before the step. Its rest state is not exactly
         the Gibbs law (control E-C2 compares it with the stored static twins).

Bond convention (form_hebb2.py's): Kx[i, j] joins (i, j) and (i, j+1); Ky[i, j] joins (i, j) and (i+1, j); periodic.
Patterns:
  uniform        every bond 1
  strip:R        R live rows of sites (rows 0..R-1): Kx = 1 in those rows, Ky = 1 between rows i and i+1 for
                 i <= R-2, every other bond 0. With m = L - R this is a band of 2m + 1 rows of bonds at zero.
  chains         Kx = 1 except the bond from column L-1 to column 0; Ky = 0: L open chains of L sites, for which
                 <cos> = I1(x) / I0(x) and log Z - N log 2 pi = L (L - 1) log I0(x) exactly (control E-C3).
  file:PATH@T    Kx / T, Ky / T of a stored state (.npz of form_hebb2.py), so that the grid is the scale s.
usage:
  fe_mc.py metro PATTERN L GRID THERM MEAS SEED OUT.json        GRID lo:hi:step, the values of x that multiply the
                                                                 pattern (x = K / T for the unit patterns; the
                                                                 scale s for a stored state)
  fe_mc.py lang  PATTERN L T DT GRID THERM MEAS SEED OUT.json   GRID the values that multiply the pattern at fixed
                                                                 T and DT; THERM and MEAS in steps
"""
import json
import sys
import time

import numpy as np
from numba import njit

NOR, NBLK, SAMP = 2, 20, 10


@njit(cache=True)
def metro_point(Kx, Ky, beta, therm, meas, n_or, nblk, seed):
    L = Kx.shape[0]
    np.random.seed(seed)
    c, s = np.ones((L, L)), np.zeros((L, L))
    live = np.zeros((L, L), np.bool_)
    for i in range(L):
        for j in range(L):
            if Kx[i, j] != 0.0 or Kx[i, (j - 1) % L] != 0.0 or Ky[i, j] != 0.0 or Ky[(i - 1) % L, j] != 0.0:
                live[i, j] = True
    delta, per = 1.0, meas // nblk
    blk, blk_c = np.zeros(nblk), np.zeros(nblk)
    acc10, prop10, acc_m, prop_m = 0, 0, 0, 0
    for it in range(therm + per * nblk):
        for i in range(L):
            ip, im = (i + 1) % L, (i - 1) % L
            for j in range(L):
                if not live[i, j]:
                    continue
                jp, jm = (j + 1) % L, (j - 1) % L
                hx = Kx[i, j] * c[i, jp] + Kx[i, jm] * c[i, jm] + Ky[i, j] * c[ip, j] + Ky[im, j] * c[im, j]
                hy = Kx[i, j] * s[i, jp] + Kx[i, jm] * s[i, jm] + Ky[i, j] * s[ip, j] + Ky[im, j] * s[im, j]
                a = delta * (2.0 * np.random.random() - 1.0)
                ca, sa = np.cos(a), np.sin(a)
                cn, sn = c[i, j] * ca - s[i, j] * sa, s[i, j] * ca + c[i, j] * sa
                dE = -(hx * (cn - c[i, j]) + hy * (sn - s[i, j]))
                prop10 += 1
                if dE <= 0.0 or np.random.random() < np.exp(-beta * dE):
                    c[i, j], s[i, j] = cn, sn
                    acc10 += 1
        for _ in range(n_or):
            for i in range(L):
                ip, im = (i + 1) % L, (i - 1) % L
                for j in range(L):
                    if not live[i, j]:
                        continue
                    jp, jm = (j + 1) % L, (j - 1) % L
                    hx = Kx[i, j] * c[i, jp] + Kx[i, jm] * c[i, jm] + Ky[i, j] * c[ip, j] + Ky[im, j] * c[im, j]
                    hy = Kx[i, j] * s[i, jp] + Kx[i, jm] * s[i, jm] + Ky[i, j] * s[ip, j] + Ky[im, j] * s[im, j]
                    h2 = hx * hx + hy * hy
                    if h2 > 1e-280:
                        d = 2.0 * (c[i, j] * hx + s[i, j] * hy) / h2
                        c[i, j], s[i, j] = d * hx - c[i, j], d * hy - s[i, j]
        if it % 50 == 49:
            for i in range(L):
                for j in range(L):
                    n = np.sqrt(c[i, j] * c[i, j] + s[i, j] * s[i, j])
                    c[i, j] /= n
                    s[i, j] /= n
        if it < therm:
            if it % 10 == 9:
                if prop10 > 0:
                    r = acc10 / prop10
                    if r > 0.5:
                        delta = min(delta * 1.1, np.pi)
                    else:
                        delta = max(delta / 1.1, 0.02)
                acc10, prop10 = 0, 0
        else:
            if it == therm:
                acc10, prop10 = 0, 0
            S, C = 0.0, 0.0
            for i in range(L):
                ip = (i + 1) % L
                for j in range(L):
                    jp = (j + 1) % L
                    cx = c[i, j] * c[i, jp] + s[i, j] * s[i, jp]
                    cy = c[i, j] * c[ip, j] + s[i, j] * s[ip, j]
                    S += Kx[i, j] * cx + Ky[i, j] * cy
                    C += cx + cy
            b = (it - therm) // per
            blk[b] += S
            blk_c[b] += C
            acc_m, prop_m = acc10, prop10
    return blk / per, blk_c / per, delta, (acc_m / prop_m if prop_m > 0 else 1.0)


@njit(cache=True)
def lang_point(Kx, Ky, T, dt, therm, meas, samp, nblk, seed):
    L = Kx.shape[0]
    np.random.seed(seed)
    th = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            th[i, j] = 0.01 * np.random.standard_normal()
    amp = np.sqrt(2.0 * T * dt)
    fx, fy = np.zeros((L, L)), np.zeros((L, L))
    nsamp = meas // samp
    per = nsamp // nblk
    blk, blk_c, cnt = np.zeros(nblk), np.zeros(nblk), np.zeros(nblk)
    for step in range(therm + meas):
        take = step >= therm and (step - therm) % samp == 0 and (step - therm) // samp < per * nblk
        S, C = 0.0, 0.0
        for i in range(L):
            ip = (i + 1) % L
            for j in range(L):
                jp = (j + 1) % L
                dx, dy = th[i, jp] - th[i, j], th[ip, j] - th[i, j]
                fx[i, j], fy[i, j] = Kx[i, j] * np.sin(dx), Ky[i, j] * np.sin(dy)
                if take:
                    cx, cy = np.cos(dx), np.cos(dy)
                    S += Kx[i, j] * cx + Ky[i, j] * cy
                    C += cx + cy
        if take:
            b = ((step - therm) // samp) // per
            blk[b] += S
            blk_c[b] += C
            cnt[b] += 1.0
        for i in range(L):
            im = (i - 1) % L
            for j in range(L):
                jm = (j - 1) % L
                th[i, j] += dt * (fx[i, j] - fx[i, jm] + fy[i, j] - fy[im, j]) + amp * np.random.standard_normal()
    return blk / cnt, blk_c / cnt


def pattern(spec, L):
    Kx, Ky = np.zeros((L, L)), np.zeros((L, L))
    if spec == "uniform":
        Kx[:], Ky[:] = 1.0, 1.0
    elif spec.startswith("strip:"):
        R = int(spec[6:])
        assert 2 <= R <= L
        Kx[:R, :] = 1.0
        Ky[:R - 1, :] = 1.0
    elif spec == "chains":
        Kx[:, :L - 1] = 1.0
    elif spec.startswith("file:"):
        path, T = spec[5:].rsplit("@", 1)
        z = np.load(path)
        Kx, Ky = z["Kx"].astype(float) / float(T), z["Ky"].astype(float) / float(T)
        assert Kx.shape == (L, L) and Ky.shape == (L, L)
    else:
        raise SystemExit("unknown pattern " + spec)
    return Kx, Ky


def grid(spec):
    lo, hi, st = (float(v) for v in spec.split(":"))
    n = int(round((hi - lo) / st)) + 1
    return [round(lo + k * st, 10) for k in range(n)]


def main():
    sampler, spec, L = sys.argv[1], sys.argv[2], int(sys.argv[3])
    Kx, Ky = pattern(spec, L)
    t0 = time.time()
    rows = []
    if sampler == "metro":
        xs, therm, meas, seed, out = grid(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
        for k, x in enumerate(xs):
            blk, blk_c, delta, acc = metro_point(Kx, Ky, x, therm, meas, NOR, NBLK, seed * 100003 + k)
            rows.append(dict(x=x, S=float(blk.mean()), S_se=float(blk.std(ddof=1) / np.sqrt(NBLK)),
                             C=float(blk_c.mean()), C_se=float(blk_c.std(ddof=1) / np.sqrt(NBLK)),
                             delta=float(delta), acc=float(acc)))
        res = dict(sampler=sampler, pattern=spec, L=L, therm=therm, meas=meas, seed=seed, n_or=NOR, nblk=NBLK)
    elif sampler == "lang":
        T, dt = float(sys.argv[4]), float(sys.argv[5])
        xs, therm, meas, seed, out = grid(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
        for k, x in enumerate(xs):
            blk, blk_c = lang_point(Kx * x, Ky * x, T, dt, therm, meas, SAMP, NBLK, seed * 100003 + k)
            rows.append(dict(x=x, S=float(blk.mean()), S_se=float(blk.std(ddof=1) / np.sqrt(NBLK)),
                             C=float(blk_c.mean()), C_se=float(blk_c.std(ddof=1) / np.sqrt(NBLK))))
        res = dict(sampler=sampler, pattern=spec, L=L, T=T, dt=dt, therm=therm, meas=meas, seed=seed, samp=SAMP,
                   nblk=NBLK)
    else:
        raise SystemExit("unknown sampler " + sampler)
    res.update(n_bonds_live=int((Kx != 0).sum() + (Ky != 0).sum()), sum_K2=float((Kx * Kx).sum() + (Ky * Ky).sum()),
               rows=rows, wall_s=round(time.time() - t0, 1))
    with open(out, "w") as fh:
        json.dump(res, fh)
    print(f"{sampler} {spec.split('/')[-1]} L {L}: {len(rows)} points, wall {res['wall_s']} s")


if __name__ == "__main__":
    main()

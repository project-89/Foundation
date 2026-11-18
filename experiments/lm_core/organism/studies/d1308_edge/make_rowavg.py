"""11.308 addendum (before the read): the stored band states of 11.304 with their jitter averaged away along the
band, as fixed patterns. For each stored state: find the band's direction (the axis along which the couplings vary
least), replace every coupling by the mean of its row of bonds along that direction, and rescale by one common
factor so that sum K^2 is the stored state's. usage: make_rowavg.py RUNS1304 OUTDIR   (writes RA_<run>.npz)"""
import glob
import os
import sys

import numpy as np

RUNS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
for f in ("0.92", "1.00", "1.04", "1.08"):
    for p in sorted(glob.glob(os.path.join(RUNS, f"S_L24_coolfloor_p32_f{f}_s*.npz"))):
        z = np.load(p)
        Kx, Ky = z["Kx"].astype(float), z["Ky"].astype(float)
        tot = float((Kx ** 2).sum() + (Ky ** 2).sum())
        # variance of the profile across i (band along j) against across j (band along i)
        v_i = Kx.mean(axis=1).var() + Ky.mean(axis=1).var()
        v_j = Kx.mean(axis=0).var() + Ky.mean(axis=0).var()
        if v_i >= v_j:
            Ax, Ay = np.repeat(Kx.mean(axis=1)[:, None], Kx.shape[1], 1), np.repeat(Ky.mean(axis=1)[:, None], Ky.shape[1], 1)
        else:
            Ax, Ay = np.repeat(Kx.mean(axis=0)[None, :], Kx.shape[0], 0), np.repeat(Ky.mean(axis=0)[None, :], Ky.shape[0], 0)
        fac = np.sqrt(tot / float((Ax ** 2).sum() + (Ay ** 2).sum()))
        name = "RA_" + os.path.basename(p)
        np.savez_compressed(os.path.join(OUT, name), Kx=Ax * fac, Ky=Ay * fac)
        print(f"{name}: band along {'j' if v_i >= v_j else 'i'}, common factor {fac:.5f}, "
              f"weak share before {np.mean(np.concatenate([Kx.ravel(), Ky.ravel()]) < 0.75):.4f} "
              f"after {np.mean(np.concatenate([(Ax * fac).ravel(), (Ay * fac).ravel()]) < 0.75):.4f}")

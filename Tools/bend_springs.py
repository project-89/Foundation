"""Independent electronic curvature scale for three bends. No protein input."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

LP = Path(__file__).resolve().parents[1]/"experiments/lattice_physics"
sys.path.insert(0, str(LP))
import exp_lp096_living_covalent_bonding_and_cgc as qm

BASIS = LP/"data/bse_pople_basis_v1.json"
NAME = "STO-3G"
Z = np.array([7., 6., 6., 8., 7., 6., 1., 1., 1., 1., 1., 1., 1., 1.])


def unit(x):
    return x/np.linalg.norm(x)


def fragment():
    """Neutral H2N–CH2–C(=O)–NH–CH3, extended planar heavy-atom seed in Å."""
    def ray(deg):
        t = np.deg2rad(deg)
        return np.array([np.cos(t), np.sin(t), 0.])
    n = np.zeros(3)
    ca = n+1.458*ray(0)
    c = ca+1.525*ray(68.8)
    o = c+1.231*ray(128.)
    nh = c+1.329*ray(5.)
    me = nh+1.458*ray(63.3)
    hyd = nh+1.010*ray(304.2)
    def cap(x, toward, across, length, count):
        z = unit(toward-x)
        y = unit(np.cross(z, across-x))
        a = np.cross(y, z)
        return [x+length*(-z/3+np.sqrt(8)/3*(np.cos(t)*a+np.sin(t)*y))
                for t in np.deg2rad([60, -60] if count == 2 else [60, -60, 180])]
    # The terminal N lone pair occupies the third tetrahedral direction.
    h_n = cap(n, ca, c, 1.01, 2)
    bis = -unit(unit(n-ca)+unit(c-ca))
    h_ca = [ca+1.09*(np.sqrt(1/3)*bis+np.array([0., 0., q*np.sqrt(2/3)])) for q in (1, -1)]
    return np.array([n, ca, c, o, nh, me, *h_n, *h_ca, hyd, *cap(me, nh, c, 1.09, 3)])


def rotate(x, i, j, k, moving, h):
    """Increase the internal opening by h, using the same downstream convention as the solver."""
    axis = unit(np.cross(x[i]-x[j], x[k]-x[j]))
    out = x.copy()
    vec = x[moving]-x[j]
    out[moving] = (x[j]+np.cos(h)*vec+np.sin(h)*np.cross(axis, vec)
                   +(1-np.cos(h))*np.outer(vec@axis, axis))
    return out


def compute(root):
    path, source_hash = qm.compile_c99_kernel(root)
    lib = qm.get_c99_lib(path)
    bse = qm.load_bse_bases(BASIS)
    basis = qm.build_basis(lib, bse, Z, NAME)
    x, r, steps, ok = qm.optimize_min(lib, bse, fragment()*qm.ANG_TO_BOHR, Z, NAME,
                                      max_steps=120, gmax_tol=3e-6, grms_tol=1e-6)
    if not ok:
        raise RuntimeError(("fragment did not settle", steps, float(abs(r["grad"]).max())))
    def energy(y):
        return float(qm.solve_scf(lib, y, Z, basis, tol=1e-11)["E"])
    center = energy(x)
    trials = []
    for triple, ids in [((0, 1, 2), [2, 3, 4, 5, 10, 11, 12, 13]),
                        ((1, 2, 4), [4, 5, 10, 11, 12, 13]),
                        ((2, 4, 5), [5, 11, 12, 13])]:
        values = []
        for h in (.01, .005):
            lo, hi = (energy(rotate(x, *triple, ids, dx)) for dx in (-h, h))
            values.append(dict(h=h, minus=lo, plus=hi,
                               k=(lo+hi-2*center)*qm.HA_TO_KCAL/h**2))
        k1, k2 = [v["k"] for v in values]
        if not 0 < k2 or abs(k1/k2-1) > .01:
            raise RuntimeError(("unstable curvature", triple, values))
        trials.append(dict(indices=list(triple), moved=ids, values=values))
    return dict(kernel=source_hash, basis_sha256=hashlib.sha256(BASIS.read_bytes()).hexdigest(),
                basis=NAME, steps=steps, energy_hartree=center, equilibrium_bohr=x.tolist(),
                gmax=float(abs(r["grad"]).max()), trials=trials,
                stiffness=[v["values"][-1]["k"] for v in trials])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory(dir=args.path.parent) as tmp:
        result = compute(Path(tmp).resolve())
    with args.path.open("x") as f:
        json.dump(result, f, sort_keys=True, allow_nan=False, indent=2)
        f.write("\n")
    print(result["steps"], result["stiffness"])

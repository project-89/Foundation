"""Fixed-panel score variants for the LP100 trajectories. No native input."""
import ctypes as ct
import json
from functools import lru_cache
from pathlib import Path
import sys

import numpy as np
from scipy.special import i0, i1

ROOT = Path(__file__).resolve().parents[1]
LP = ROOT / "experiments/lattice_physics"
sys.path.insert(0, str(LP))
import exp_lp100_multiscale_living_protein_folding as lp100
from exp_lp100_multiscale_living_protein_folding import ptr, ref, require

FACTORS = LP / "results/exp_lp096_r3d_10elem_form_factors.json"
# Heavy atoms beyond C-beta, for exactly the LP099 hydrophobic set.
TAIL = dict(A="", C="S", F="CCCCCC", I="CCC", L="CCC", M="CCS",
            P="CC", V="CC", W="CCCCCCCCN", Y="CCCCCCO")
ARMS = ("bead", "split", "shared", "unit", "frozen_atoms", "isotropic",
        "bead_range", "split_range", "base", "frozen_hi", "split_hi")
EDGE = np.dtype([("kind", "i4"), ("i", "i4"), ("j", "i4"), ("scale", "f8"),
                 ("d0", "f8"), ("r", "f8"), ("nbr", "i4", 6), ("count", "i4")],
                align=True)


def constants(name):
    source = ref.C99_KERNEL_SRC.split(f"double {name}[20] = {{", 1)[1].split("}", 1)[0]
    return np.array([float(v) for v in source.split(",")])


HYDRO = constants("AA_HYDRO")
AROM = constants("AA_AROM")
BETA = constants("AA_SC_LEN")[ref.AA_TO_IDX["A"]]


@lru_cache
def fractions(arm):
    exported = json.loads(FACTORS.read_bytes())
    require(exported["k_grid"][0] == 0.3, "wrong first form factor")
    require({a for a, h in zip(ref.AA_LIST, HYDRO, strict=True) if h > .35} == set(TAIL),
            "hydrophobic alphabet")
    f = {el: 1. if arm == "unit" else exported["elements"][z][arm]["f_k"][0]
         for el, z in zip("CNOS", ("6", "7", "8", "16"), strict=True)}
    require(min(f.values()) > 0, "positive site weights")
    return np.array([f["C"] / (f["C"] + sum(f[x] for x in TAIL.get(aa, "")))
                     for aa in ref.AA_LIST])


def norm(x):
    return np.linalg.norm(x, axis=-1)


def centers(aa, pos, arm):
    """Keep the LP099 center. Only hydrophobic residues enter the contact sum."""
    x = pos[:, 5]
    axis = x - pos[:, 1]
    length = norm(axis)
    p = fractions(arm)[aa]
    offset = axis * (1 - BETA / np.where(length > 0, length, BETA))[:, None]
    separation = offset / np.where(p < 1, 1 - p, 1)[:, None]
    separation[p == 1] = 0
    sites = np.stack([x - (1-p[:, None])*separation, x + p[:, None]*separation], axis=1)
    weights = np.stack([p, 1-p], axis=1)
    np.testing.assert_allclose((sites*weights[:, :, None]).sum(1), x, rtol=0, atol=1e-12)
    return sites, weights


def rise(x, lo, hi):
    u = np.clip((x-lo)/(hi-lo), 0., 1.)
    return u**3 * (10 + u*(-15 + 6*u))


def contact(d, d0):
    return np.exp(-.5*((d-d0)/1.55)**2) * (1-rise(d, d0+1.2, d0+4.2))


def minimize(c):
    """LP099 positive branch at r=6. The energy is zero below threshold."""
    require(np.all((c >= -1e-12) & (c <= 1+1e-12)), "invalid alignment")
    live = c*6 > 4
    z = c[live]
    lo, hi = np.full_like(z, 1e-6), 3*z+2
    for _ in range(52):
        mid = (lo+hi)/2
        growing = z * i1(mid)/i0(mid) > mid/3
        lo, hi = np.where(growing, mid, lo), np.where(growing, hi, mid)
    k = (lo+hi)/2
    e = np.zeros_like(c)
    e[live] = k*k/6 - z*np.log(i0(k))
    return e


def alignments(aa, torsions):
    """Read the original kernel's contact list, coordinates and all alignments."""
    n = len(aa)
    params = ref.default_params()
    buf = np.empty(2*n*n+64, dtype=EDGE)
    m = lp100.lib.build_contact_list(n, ptr(aa), ct.byref(params), ptr(buf), len(buf))
    require(0 < m <= len(buf) and np.all(buf["r"][:m] == 6.), "contact layout")
    force = np.zeros_like(torsions)
    xyz, c, zero = np.empty((n, 6, 3)), np.empty(m), np.zeros(m)
    eb = ref.EnergyBreakdown()
    lp100.lib.eval_energy_and_grad.restype = None
    lp100.lib.eval_energy_and_grad(n, ptr(aa), *map(ptr, torsions), m, ptr(buf), ptr(zero),
                                   ct.byref(params), ptr(xyz), ptr(c), *map(ptr, force), ct.byref(eb))
    return xyz, buf[:m], c, eb.E_tot


def hb_values(pos, edge, directional):
    """Keep the candidate donors, exclusions and neighbor map in both arms."""
    i, j = edge["i"], edge["j"]
    n, h = pos[i, 0], pos[i, 4]
    carbon, oxygen = pos[j, 2], pos[j, 3]
    ho = oxygen-h
    d = norm(ho)
    bare = rise(d, 1.2, 1.65)*(1-rise(d, 2.25, 3.60))
    if directional:
        def cosine(v):
            return np.sum(v*ho, axis=1)/(norm(v)*np.where(d > 0, d, 1))
        bare *= rise(cosine(h-n), .35, .80)*rise(cosine(carbon-oxygen), .15, .50)
    nb = edge["nbr"]
    require(np.all(edge["count"] == (nb >= 0).sum(1)), "H-bond map")
    neighbor = np.where(nb >= 0, bare[nb], 0).sum(1)
    return bare*(.72+.25*np.tanh(2.2*neighbor))


def density(aa, x):
    d = norm(x[:, None, :] - x[None, :, :])
    eligible = np.abs(np.subtract.outer(np.arange(len(x)), np.arange(len(x)))) >= 3
    return ((1-rise(d, 5.5, 10.5))*eligible) @ np.where(HYDRO[aa] > .35, HYDRO[aa], 0.)


@lru_cache
def quadrature(order):
    u, w = np.polynomial.legendre.leggauss(order)
    return u, w/2


def isotropic(d, a, b, d0, coop, order):
    """Average the potential of each site pair over two independent uniform axes."""
    u, w = quadrature(order)
    # Rotate the first offset, then condition on the intermediate length.
    h = np.sqrt(np.maximum(0., (d*d+a*a)[:, None]+2*(a*d)[:, None]*u))
    k = np.sqrt(np.maximum(0., (h*h+b[:, None]**2)[:, :, None]
                           + 2*(h*b[:, None])[:, :, None]*u))
    return (minimize(coop[:, None, None]*contact(k, d0[:, None, None])) @ w) @ w


def side_scores(aa, xyz, hp, original):
    i, j, d0, scale = (hp[key] for key in ("i", "j", "d0", "scale"))
    x = xyz[:, 5]
    d = norm(x[i]-x[j])
    rho = density(aa, x)
    coop = .65+.12*AROM[aa[i]]*AROM[aa[j]]+.22*np.tanh(.35*(rho[i]+rho[j]))
    np.testing.assert_allclose(coop*contact(d, d0), original, rtol=0, atol=2e-13)
    result = {"bead": float(scale @ minimize(original))}
    for mode, key in (("living", "split"), ("frozen", "frozen_atoms"), ("unit", "unit")):
        sites, probs = centers(aa, xyz, mode)
        weight = probs[i, :, None]*probs[j, None, :]
        c = coop[:, None, None]*contact(norm(sites[i, :, None]-sites[j, None, :]), d0[:, None, None])
        value = (weight*minimize(c)).sum((1, 2))
        result[key] = float(scale @ value)
        if mode != "living":
            continue
        mean = (weight*c).sum((1, 2))
        pooled = minimize(mean)
        require(np.all(value <= pooled+1e-12), "independent vs shared coupling")
        result["shared"] = float(scale @ pooled)
        result["hi_delta"] = float(-np.log(i0(lp100.k_hi))*(scale @ (mean-original)))
        active = (c*6 > 4) & (weight > 0)
        result["masked"] = int(np.sum((mean*6 <= 4) & active.any((1, 2))))
        result["edges"] = len(i)
        radii = norm(sites-x[:, None])
        for order in (16, 32):
            total = np.zeros_like(d)
            for m in range(2):
                for n in range(2):
                    # Average the separately minimized energy, not the raw alignment.
                    total += weight[:, m, n]*isotropic(d, radii[i, m], radii[j, n], d0, coop, order)
            result[f"iso{order}"] = float(scale @ total)
    return result


def score(aa, torsions):
    xyz, edges, c, base = alignments(aa, torsions)
    hb, hp = edges["kind"] == 0, edges["kind"] == 1
    require(np.array_equal(np.flatnonzero(hb), np.arange(hb.sum())), "donor ordering")
    np.testing.assert_allclose(hb_values(xyz, edges[hb], True), c[hb], rtol=0, atol=2e-13)
    delta = float(edges["scale"][hb] @ (minimize(hb_values(xyz, edges[hb], False))-minimize(c[hb])))
    old = float(base+edges["scale"] @ minimize(c))
    frozen = ref.eval_state_py(lp100.lib, aa, ref.default_params(), *torsions, 0, lp100.k_hi)["E_tot"]
    side = side_scores(aa, xyz, edges[hp], c[hp])
    scores = {k: old+(side[k]-side["bead"]) for k in ("bead", "split", "unit", "shared", "frozen_atoms")}
    scores.update(isotropic=old+(side["iso32"]-side["bead"]), bead_range=old+delta,
                  split_range=scores["split"]+delta, base=base, frozen_hi=frozen,
                  split_hi=frozen+side["hi_delta"])
    return scores, side

"""Reconstruct the elastic model's inter-residue exclusions from saved geometry."""
import numpy as np

from bend_model import properties

N, CA, C, O, H, SC, CB, TIP = range(8)
CYS, GLY = 1, 5
BETA = 1.53


def _dot(a, b):
    return np.sum(a*b, axis=-1)


def _unit(v):
    length = np.sqrt(_dot(v, v))
    if not np.all(length > 0):
        raise ValueError("degenerate backbone frame")
    return v*(1./length)[..., None]


def _layout(aa, t):
    aa = np.asarray(aa)
    if aa.ndim != 1 or not len(aa) or aa.dtype.kind not in "iu" or np.any((aa < 0) | (aa >= 20)):
        raise ValueError("residue sequence")
    bb = np.asarray(t["bb"], float)
    if bb.shape != (len(aa), 4, 3) or not np.isfinite(bb).all():
        raise ValueError("backbone")
    length, radius, hydro, proximal = properties(aa)[:, [0, 1, 2, 5]].T
    split = (hydro > .35) & (proximal < 1.)
    phase = np.asarray(t["phase"])
    if phase.shape != (split.sum(),) or (phase.size and phase.dtype.kind not in "iu") or \
            np.any((phase < 0) | (phase >= 12)):
        raise ValueError("one grid phase per rotating tip")

    n, ca, carbon, _ = bb.transpose(1, 0, 2)
    # Recover the nitrogen plane from the next branch. H is opposite CA.
    axis = _unit(n[1:]-carbon[:-1])
    v = ca[1:]-n[1:]
    radial = _unit(v-axis*_dot(axis, v)[:, None])
    opening = np.deg2rad(119.2)
    h = n.copy()
    h[1:] -= 1.010*(axis*np.cos(opening)+radial*np.sin(opening))

    u, v = _unit(n-ca), _unit(carbon-ca)
    z = _unit(np.cross(u, v))
    tangent = _unit(v-u*_dot(v, u)[:, None])
    opening, offset = np.deg2rad([110.5, -122.68])
    ray = _unit(u*np.cos(opening)+(tangent*np.cos(offset)-z*np.sin(offset))*np.sin(opening))
    # At the first residue SC uses the literal bisector coefficients. CB
    # uses a unit vector here as everywhere else, including on measured frames.
    ray[0] = -.57735026919*_unit(u[0]+v[0])+.81649658093*z[0]
    side = ca+ray*length[:, None]
    ray[0] = _unit(ray[0])
    beta = ca+ray*BETA
    tip = beta.copy()
    e = _unit(beta[split]-ca[split])
    a = _unit(u[split]-e*_dot(e, u[split])[:, None])
    b = np.cross(e, a)
    angle = phase[:, None]*np.deg2rad(30.)
    direction = e*(1./3.)+(a*np.cos(angle)+b*np.sin(angle))*(np.sqrt(8.)/3.)
    reach = np.zeros(len(aa))
    reach[split] = (length[split]-BETA)/(1.-proximal[split])
    tip[split] += direction*reach[split, None]
    xyz = np.stack((n, ca, carbon, bb[:, O], h, side, beta, tip), axis=1)
    bound = np.maximum(4.3, np.maximum(length, BETA+reach)+radius)
    return xyz, hydro, proximal, radius, bound


def pose(aa, t):
    """Return (n, 8, 3) Chain coordinates, including unscored slots."""
    return _layout(aa, t)[0]


def clashes(aa, t):
    """Every positive [i, slot_i, j, slot_j, distance, cutoff, energy] in model order."""
    aa = np.asarray(aa)
    xyz, hydro, proximal, radius, bound = _layout(aa, t)
    # H and unused Chain slots have zero mass. Hydrophobic sites partition
    # one side chain's mass between CB and TIP, with CB alone for alanine.
    mass = np.zeros(xyz.shape[:2])
    mass[:, :4] = 1.
    mass[:, SC] = (aa != GLY) & (hydro <= .35)
    mass[:, CB] = (hydro > .35)*proximal
    mass[:, TIP] = (hydro > .35)*(1.-proximal)
    radii = np.zeros_like(mass)
    radii[:, :4] = (1.48, 1.72, 1.62, 1.38)
    radii[:, SC:] = radius[:, None]

    i, j = np.triu_indices(len(aa), 1)
    delta = xyz[j, CA]-xyz[i, CA]
    near = _dot(delta, delta) <= (bound[i]+bound[j])**2
    i, j = i[near], j[near]
    sep = j-i
    cutoff = radii[i, :, None]+radii[j, None, :]
    adjacent = sep == 1
    cutoff[adjacent] *= .78
    cutoff[adjacent, C:O+1, N:CA+1] = 0.
    cutoff[adjacent, CA, N] = 0.
    cutoff[sep >= 3, N, O] = cutoff[sep >= 3, O, N] = 2.65
    cystines = (sep >= 4) & (aa[i] == CYS) & (aa[j] == CYS)
    cutoff[cystines, SC:, SC:] = 3.1

    delta = xyz[j, None, :, :]-xyz[i, :, None, :]
    d2 = _dot(delta, delta)
    active = (mass[i, :, None] > 0) & (mass[j, None, :] > 0)
    pair, a, b = np.nonzero(active & (d2 < cutoff*cutoff))
    i, j = i[pair], j[pair]
    distance, limit = np.sqrt(d2[pair, a, b]), cutoff[pair, a, b]
    u = 1.-distance/limit
    energy = 18.*mass[i, a]*mass[j, b]*u*u*u*u
    columns = (i, a, j, b, distance, limit, energy)
    return [list(row) for row in zip(*(col.tolist() for col in columns)) if row[-1] > 0.]

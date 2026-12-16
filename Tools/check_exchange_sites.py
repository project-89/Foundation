"""Post-grading reconstruction from the sealed backbone, sequence and rotor phases only."""
import numpy as np

from centered_contact import BETA, HYDRO, contact, fractions, norm, ref, require, rise
from pocket_contacts import ACCEPT, DONOR, TIP
from side_rotor import LENGTH, NGRID, RADIUS, frames, local_axes, unit


def _hydrogens(n, ca, carbon):
    # Project N -> CA off the incoming C -> N axis to recover the azimuth.
    # H lies on the opposite branch with its own fixed opening angle.
    axis = unit(n[1:]-carbon[:-1])
    v = ca[1:]-n[1:]
    radial = unit(v-axis*np.sum(v*axis, axis=1, keepdims=True))
    theta = np.deg2rad(119.2)
    h = n.copy()
    h[1:] -= 1.010*(axis*np.cos(theta)+radial*np.sin(theta))
    return h


def _sides(aa, bb, phase):
    ca = bb[:, 1]
    frame = frames(bb)
    side = ca+LENGTH[aa, None]*frame[:, 0]
    # The first SC uses the literal LP099 bisector coefficients. Only CB
    # uses the normalized ray at this residue.
    side[0] = ca[0]+(side[0]-ca[0])*np.hypot(.57735026919, .81649658093)
    origin = ca.copy()
    p = fractions("living")[aa]
    active = (HYDRO[aa] > .35) & (p < 1.)
    phase = np.asarray(phase, int)
    require(phase.shape == (active.sum(),) and np.all((phase >= 0) & (phase < NGRID)),
            "active rotor phases")
    tip = TIP[aa]
    direction = local_axes()[phase[tip[active]]]
    ray = np.einsum("ij,ijk->ik", direction, frame[tip])
    origin[tip] += BETA*frame[tip, 0]
    reach = (LENGTH[aa[tip]]-BETA)/(1.-p[tip])
    side[tip] = origin[tip]+reach[:, None]*ray
    return side, origin


def reconstruct(aa, t, sides=True):
    """Return [burial, internal] per group, ordered by residue then H, O, polar side."""
    bb = np.asarray(t["bb"], float)
    n, ca, carbon, o = bb.transpose(1, 0, 2)
    ids = np.arange(len(aa))
    hydrogen = (ids > 0) & (aa != ref.AA_TO_IDX["P"])
    polar = (DONOR[aa] | ACCEPT[aa]) & sides
    owner, kind = np.nonzero(np.column_stack((hydrogen, np.ones_like(hydrogen), polar)))
    side, origin = _sides(aa, bb, t["phase"]) if sides else (ca, ca)
    pos = np.stack((_hydrogens(n, ca, carbon), o, side), axis=1)[owner, kind]
    outward = unit(pos-np.stack((n, carbon, origin), axis=1)[owner, kind])

    shell = 1-rise(norm(pos[:, None]-ca), 5.5, 10.5)
    s = np.sum(shell*(abs(owner[:, None]-ids) >= 3), axis=1)
    burial = s/(6.+s)

    is_h, is_o, is_side = kind == 0, kind == 1, kind == 2
    donor = is_h | (is_side & DONOR[aa[owner]])
    accept = is_o | (is_side & ACCEPT[aa[owner]])
    radius = np.choose(kind, (.55, 1.38, RADIUS[aa[owner]]))
    # One unordered pair, even when both groups have both roles.
    compatible = donor[:, None] & accept[None, :]
    i, j = np.nonzero((owner[None, :]-owner[:, None] >= 3) & (compatible | compatible.T))
    r = pos[j]-pos[i]
    d = norm(r)
    u = np.divide(r, d[:, None], out=np.zeros_like(r), where=d[:, None] > 1.e-12)
    bare = rise(d, 1.20, 1.65)*(1-rise(d, 2.25, 3.60))
    radial = np.where(is_side[i] | is_side[j], contact(d, radius[i]+radius[j]+.45), bare)

    def angle(k, toward):
        cosine = np.sum(outward[k]*toward, axis=1)
        return rise(cosine, np.where(is_o[k], .15, .35), np.where(is_o[k], .50, .80))

    unpaired = np.ones(len(owner))
    factor = 1.-radial*angle(i, u)*angle(j, -u)
    np.multiply.at(unpaired, i, factor)
    np.multiply.at(unpaired, j, factor)
    return np.column_stack((burial, 1.-unpaired))

"""Geometry interventions and backbone-only drift diagnostics for fixed pockets."""
from itertools import combinations

import numpy as np

from centered_contact import BETA, HYDRO, fractions, norm, ref
from pocket_backbone import backbone_frame, fit, rebuild
from side_rotor import frames, unit


def tetra_frames(bb):
    """Choose the positive-chirality Cβ ray with both backbone dot products −1/3."""
    u = unit(bb[:, 0] - bb[:, 1])
    v = unit(bb[:, 2] - bb[:, 1])
    z = unit(np.cross(u, v))
    # The in-plane projection is parallel to the bisector, leaving only its
    # normal height to determine. Require a nondegenerate chiral solution.
    projection = -(u + v) / (3 * (1 + (u*v).sum(axis=1, keepdims=True)))
    height_sq = 1 - (projection**2).sum(axis=1, keepdims=True)
    if not np.all(height_sq > 0):
        raise ValueError("no chiral tetrahedral ray for this backbone angle")
    e = projection + np.sqrt(height_sq) * z
    a = unit(u - (u*e).sum(axis=1, keepdims=True)*e)
    return np.stack((e, a, np.cross(e, a)), axis=1)


def _place(fragment, pose):
    """Transport each fragment to a specified CA position and local frame."""
    local = (fragment - fragment[:, 1:2]) @ backbone_frame(fragment).transpose(0, 2, 1)
    return pose[:, 1:2] + local @ backbone_frame(pose)


def variants(bb):
    """Yield the LAOTB factorial, then two noncovalent diagnostics splitting LAO.

    A local fragment includes all four atoms. The hybrid rows represent
    counterfactual pockets and need not make a connected peptide chain.
    """
    states = {}
    for size in range(6):
        for subset in combinations("LAOTB", size):
            key = "".join(subset)
            backbone = key.removesuffix("B")
            if backbone not in states:
                states[backbone] = rebuild(bb, lengths="L" in key, angles="A" in key,
                                           oxygen="O" in key, trans="T" in key)
            yield key or "M", states[backbone].copy(), "B" in key
    yield "local", _place(states["LAO"], bb), False
    yield "pose", _place(bb, states["LAO"]), False


def drift(aa, bb, changed_bb, tetra_bool):
    """Sums of squared displacements (Å²) with initial, directed pocket support.

    Select neighboring O and virtual Cβ independently by distance to the original
    center's LP099 virtual Cβ. Compare each neighbor relative to the central CA
    and backbone triad in that state. Only the global CA measure uses a fit.
    """
    aa = np.asarray(aa)
    anchors = np.flatnonzero((HYDRO[aa] > .35) & (fractions("living")[aa] < 1))
    sep = abs(anchors[:, None] - np.arange(len(aa)))
    old_beta = bb[:, 1] + BETA * frames(bb)[:, 0]
    ray = tetra_frames if tetra_bool else frames
    new_beta = changed_bb[:, 1] + BETA * ray(changed_bb)[:, 0]
    moved = fit(changed_bb, bb)[:, 1] - bb[:, 1]
    result = dict(n=len(bb), ca_sq=float((moved**2).sum()), near={}, far={})

    def relative(state, xyz):
        offsets = xyz[None, :, :] - state[anchors, 1, None, :]
        return offsets @ backbone_frame(state)[anchors].transpose(0, 2, 1)

    for label, original, changed in (("o", bb[:, 3], changed_bb[:, 3]),
                                     ("beta", old_beta, new_beta)):
        keep = norm(original[None, :, :] - old_beta[anchors, None, :]) <= 6.
        if label == "beta":
            keep &= aa[None, :] != ref.AA_TO_IDX["G"]
        delta = relative(changed_bb, changed) - relative(bb, original)
        for scale, mask in (("near", (sep >= 1) & (sep <= 3)), ("far", sep >= 4)):
            selected = keep & mask
            result[scale][label + "_n"] = int(selected.sum())
            result[scale][label + "_sq"] = float((delta[selected]**2).sum())
    return result

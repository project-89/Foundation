"""Recompute heavy contact scores from the fitted coordinates and original site budgets."""
from collections import defaultdict
from math import cos, radians, sqrt

import numpy as np

from centered_contact import ref, require
from side_rotor import unit
from tip_coarse import C, H, N, O, pose
from tip_metrics import SITES, classify, heavy_clashes, hgroup

_SIDE = {(code, name): (anchor.split(), donor, accept)
         for code, sites in SITES.items() for name, anchor, donor, accept, _ in sites}
_PLANE = {"ND2": "OD1", "NE2": "OE1", "NH1": "NE", "NH2": "NE"}


def _hydrogens(code, name, side, frame, target):
    """Return the allowed hydrogen positions for one proposed donor and acceptor."""
    if name == "N":
        return (frame[H],)
    anchors, donor, _ = _SIDE[code, name]
    if not donor:
        return ()
    d = side[name]
    axis = unit(d-side[anchors[0]])
    if len(anchors) == 2:
        # External bisector of the two incoming bonds.
        axis = unit(axis + unit(d-side[anchors[1]]))
        return (d + 1.01*axis,)
    if name in _PLANE:
        # Both planar NH2 hydrogens. Histidine NE2 has two anchors above.
        v = side[_PLANE[name]]-d
        across = unit(v - (v @ axis)*axis)
        return tuple(d + 1.01*(.5*axis + sign*sqrt(.75)*across) for sign in (-1, 1))
    # Lysine and hydroxyls can turn to the closest azimuth on a tetrahedral cone.
    v = target-d
    across = v - (v @ axis)*axis
    if np.linalg.norm(across) <= 1.e-10:
        return ()
    length = 1.01 if name == "NZ" else .96
    return (d + length*(axis + sqrt(8.)*unit(across))/3.,)


def _directed(aa, xyz, atoms, i, donor, j, acceptor):
    """Test D-H-A and the acceptor's approach angle in one direction."""
    if donor in ("O", "OXT") or acceptor == "N":
        return False
    if acceptor in ("O", "OXT"):
        a = xyz[j, O] if acceptor == "O" else atoms[j][acceptor]
        origin, angle = xyz[j, C], 70
    else:
        code = ref.AA_LIST[aa[j]]
        anchors, _, accept = _SIDE[code, acceptor]
        if not accept:
            return False
        a = atoms[j][acceptor]
        origin = np.mean([atoms[j][s] for s in anchors], axis=0)
        angle = 40 if code == "H" else 75 if code in "STY" else 70

    d = xyz[i, N] if donor == "N" else atoms[i][donor]
    for h in _hydrogens(ref.AA_LIST[aa[i]], donor, atoms[i], xyz[i], a):
        ha = a-h
        length = np.linalg.norm(ha)
        if 1.50 <= length <= 2.50 and unit(d-h) @ ha <= length*cos(radians(140)) and \
                unit(a-origin) @ (-ha) >= length*cos(radians(angle)):
            return True
    return False


def _pairs(aa, state, atoms, strict):
    # The old classifier enumerates both directions for every positive atom pair.
    # Filter before reducing to a group maximum, since the strongest may fail.
    hits, _ = classify(aa, state, atoms)
    xyz = pose(aa, state) if strict else None
    best = defaultdict(float)
    for (i, g), rows in hits.items():
        for j, h, left, right, dist, _, salt, value in rows:
            if i >= j:
                continue
            if strict and not salt:
                if not 2.50 <= dist < 3.50:
                    continue
                if not (_directed(aa, xyz, atoms, i, left, j, right) or
                        _directed(aa, xyz, atoms, j, right, i, left)):
                    continue
            key = i, g, j, h
            best[key] = max(best[key], value)
    return best


def verify(aa, t, r, strict):
    """Check all group hits, site credits and energies without any sulfur exemptions."""
    state = dict(t, bb=r["bb"])
    atoms = [{name: np.asarray(v, float) for name, v in row.items()} for row in r["atoms"]]
    require(len(atoms) == len(aa), "side count")
    best = _pairs(aa, state, atoms, strict)
    printed = {(i, g, j, h): v for i, g, j, h, v in r["hits"]}
    require(len(printed) == len(r["hits"]), "duplicate contact")
    delta = [abs(best.get(k, 0.)-printed.get(k, 0.)) for k in best.keys() | printed.keys()]

    remaining = defaultdict(lambda: 1.)
    for (i, g, j, h), value in sorted(best.items()):
        remaining[i, g] *= 1.-value
        remaining[j, h] *= 1.-value
    sites = np.asarray(t["sites"], float)
    credit = np.array([1.-remaining[int(i), hgroup(int(g))] for i, g in sites[:, :2]])
    reported = np.asarray(r["I"], float)
    require(reported.shape == credit.shape, "site count")
    polar = 1.6*np.maximum(sites[:, 2]-credit, 0.).sum()
    clash = sum(row[6] for row in heavy_clashes(np.asarray(state["bb"], float), atoms))
    errors = dict(hits=float(np.max(delta, initial=0.)), I=float(np.max(abs(credit-reported))),
                  polar=float(abs(polar-r["polar"])), clash=float(abs(clash-r["clash"])))
    require(np.max(list(errors.values())) < 1.e-6, f"fit mismatch {errors}")
    return errors

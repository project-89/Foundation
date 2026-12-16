"""Independent endpoint checks and post-selection contact grades for the ladder."""
from collections import defaultdict
import gzip
import json
from math import cos, sin, sqrt, tau

import numpy as np

from centered_contact import ref, require
from fit_angles import check
from fit_metrics import partner_grade
from fit_verify import _SIDE, _hydrogens, _pairs
from tip_coarse import C, CA, N, O, pose
from tip_metrics import classify, heavy_clashes, hgroup

RULES = ("wide", "cone", "pin", "flex")
_ROTOR = {"NZ": ("CE", "CD"), "OH": ("CZ", "CE1"),
          "OG": ("CB", "CA"), "OG1": ("CB", "CA")}


def _unit(v):
    return v / sqrt(v @ v)


def _gate(x, lo, hi):
    u = min(1., max(0., (x-lo)/(hi-lo)))
    return u*u*(3.-2.*u)


def _alignment(code, name, side, frame, d, a, flexible):
    """Dot with the best donor direction. Explicitly enumerate pinned azimuths."""
    u = _unit(a-d)
    if name not in _ROTOR:
        return max(_unit(h-d) @ u for h in _hydrogens(code, name, side, frame, a))
    origin, pin = _ROTOR[name]
    axis = _unit(d-side[origin])
    if flexible:
        # The target and closest cone direction share the same azimuth.
        axial = axis @ u
        return (axial + sqrt(8.*max(0., 1.-axial**2)))/3.
    v = (frame[CA] if pin == "CA" else side[pin]) - side[origin]
    x = _unit(v - (v @ axis)*axis)
    y = np.cross(axis, x)
    n = 3 if name == "NZ" else 1
    return max(((axis + sqrt(8.)*(cos(k*tau/n)*x + sin(k*tau/n)*y))/3.) @ u
               for k in range(n))


def _weight(aa, xyz, atoms, i, donor, j, acceptor, flexible):
    if donor == "O" or acceptor == "N":
        return 0.
    code = ref.AA_LIST[aa[i]]
    if donor != "N" and not _SIDE[code, donor][1]:
        return 0.
    if acceptor == "O":
        a, origin = xyz[j, O], xyz[j, C]
    else:
        anchors, _, accept = _SIDE[ref.AA_LIST[aa[j]], acceptor]
        if not accept:
            return 0.
        a = atoms[j][acceptor]
        origin = sum(atoms[j][s] for s in anchors)/len(anchors)
    d = xyz[i, N] if donor == "N" else atoms[i][donor]
    alignment = _alignment(code, donor, atoms[i], xyz[i], d, a, flexible)
    return _gate(alignment, .35, .95) * _gate(_unit(a-origin) @ _unit(d-a), 0., .65)


def _contacts(aa, state, atoms, rule):
    require(rule in range(len(RULES)), "unknown contact rule")
    if rule < 2:
        return _pairs(aa, state, atoms, bool(rule))
    hits, _ = classify(aa, state, atoms)
    xyz = pose(aa, state)
    best = {}
    for (i, g), rows in hits.items():
        for j, h, left, right, _, _, salt, value in rows:
            if i >= j:
                continue
            # Apply the directional weight before taking each group maximum.
            if not salt:
                value *= max(_weight(aa, xyz, atoms, i, left, j, right, rule == 3),
                             _weight(aa, xyz, atoms, j, right, i, left, rule == 3))
            key = i, g, j, h
            if value > best.get(key, 0.):
                best[key] = float(value)
    return best


def verify(aa, t, r, rule, springs):
    """Check backbone motion and recompute group credits and energy at the endpoint."""
    aa = np.asarray(aa)
    errors = check(aa, t, r, springs)
    state = dict(t, bb=r["bb"])
    atoms = [{k: np.asarray(v, float) for k, v in row.items()} for row in r["atoms"]]
    require(len(atoms) == len(aa) and all(np.isfinite(v).all() for row in atoms for v in row.values()),
            "endpoint side atoms")
    best = _contacts(aa, state, atoms, rule)
    given = {(i, g, j, h): v for i, g, j, h, v in r["hits"]}
    require(len(given) == len(r["hits"]), "duplicate contact")
    remaining = defaultdict(lambda: 1.)
    for (i, g, j, h), v in sorted(best.items()):
        remaining[i, g] *= 1.-v
        remaining[j, h] *= 1.-v
    sites = np.asarray(t["sites"], float)
    credit = np.array([1.-remaining[int(i), hgroup(int(g))] for i, g in sites[:, :2]])
    require(credit.shape == np.shape(r["I"]), "endpoint site count")
    polar = 1.6*np.maximum(sites[:, 2]-credit, 0.).sum()
    clash = sum(row[6] for row in heavy_clashes(np.asarray(state["bb"], float), atoms))
    base = t["eq"]-sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    diff = [abs(best.get(k, 0.)-given.get(k, 0.)) for k in given.keys() | best.keys()]
    errors.update(hits=float(np.max(diff, initial=0.)), I=float(np.max(abs(credit-r["I"]))),
                  polar=float(abs(polar-r["polar"])), clash=float(abs(clash-r["clash"])),
                  score=float(abs(base+clash+polar+r["internal"]-r["score"])))
    require(np.max(list(errors.values())) < 1.e-6, f"endpoint mismatch {errors}")
    return errors


def _grades(cases, truth):
    """Threshold only the predictions. Keep the reference partners and denominators fixed."""
    grades = defaultdict(dict)
    for label, cut in ((">0", 0.), (">=0.25", .25), (">=0.50", .50)):
        panel = {}
        for pid, (sequence, arms) in cases.items():
            rows = {name: [dict(hits=[h for h in hits if h[-1] > 0. and h[-1] >= cut])]
                    for name, hits in arms.items()}
            panel[pid] = dict(sequence=sequence, rows=rows, picks=dict.fromkeys(rows, 0))
        for name, result in partner_grade(panel, truth).items():
            grades[name][label] = result["total"]
    return dict(grades)


def rates(side):
    """Grade sealed selections and deposited common atoms separately on the old labels."""
    from contact_panel import digest
    from fit_grade import AUDIT
    from fit_model import previous
    from tip_archive import DOC, checked
    from tip_audit import measured

    raw = checked(DOC/"audit.json.gz")
    require(digest(raw) == AUDIT, "reference contact screen")
    truth = json.loads(gzip.decompress(raw))
    predicted, deposited = {}, {}
    prior = previous("side-only")
    require(len(prior) == 6, "side panel size")
    for (pid, case), rows, picks in zip(prior.items(), side["rows"], side["starts"], strict=True):
        sequence, t = case["sequence"], case["starts"][0]
        predicted[pid] = sequence, {arm: trials[picks[arm]]["hits"] for arm, trials in rows.items()}
        _, bb, side_atoms, _ = measured(pid)
        require(np.array_equal(bb, t["bb"]), "deposited backbone")
        atoms = [{k: v for k, v in row.items() if k != "OXT"} for row in side_atoms]
        screens = {}
        for rule, name in enumerate(RULES):
            contacts = _contacts(np.asarray(sequence), t, atoms, rule)
            screens[name] = [[*k, v] for k, v in sorted(contacts.items())]
        deposited[pid] = sequence, screens
    reference = _grades(deposited, truth)
    wide = reference["wide"][">0"]
    for kind, n in (("all_pairs", 179), ("sites", 31)):
        counts = wide[kind]
        require(counts["tp"] == counts["predicted"] == counts["measured"] == n,
                f"reference {kind}")
    return dict(predicted=_grades(predicted, truth), deposited=reference)

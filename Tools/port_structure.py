"""Post-seal geometry for the archived water-response panel. All distances in Å."""
from collections import Counter
from hashlib import sha256
from math import isfinite

import numpy as np

from check_elastic_results import PDB, measured
from check_twist_results import ca_rmsd


# Compressed coordinates pinned in pdb_rung30_v1/SHA256SUMS.
PINS = {
    "1crn": "1041ef130024d18ea8a28312cb0d8e38a0b8c95def456d36e4487f15c2a3a9f5",
    "1pgb": "b44ac002db169a75df74a41c4fa778aeeb509165bcf48fa75c255720c5264eca",
    "1vii": "43c0f675505809222ab466b81c0718db4e084d3e0a2b532f122009ac0d1d52d0",
}


def _backbone(bb, n):
    x = np.asarray(bb, dtype=float)
    if x.shape != (n, 4, 3) or not np.isfinite(x).all():
        raise ValueError("invalid backbone coordinates")
    return x


def _radius(x):
    ca = x[:, 1]
    rg = float(np.linalg.norm(ca - ca.mean(axis=0)) / np.sqrt(len(ca)))
    if not isfinite(rg) or rg <= 0:
        raise ValueError("invalid C-alpha radius")
    return rg


def _metrics(bb, start, ref, ref_rg):
    x = _backbone(bb, len(ref))
    rg = _radius(x)
    rmsd = ca_rmsd(x, ref)
    normalized = ca_rmsd(x * (ref_rg / rg), ref)
    travel = ca_rmsd(x, start)
    if not all(map(isfinite, (rmsd, normalized, travel))):
        raise ValueError("nonfinite structural grade")
    # Uniform scaling commutes with the translation-free proper rotation fit.
    if abs(rmsd**2 - (rg - ref_rg)**2 - rg / ref_rg * normalized**2) > 1e-8:
        raise ValueError("size normalization identity")
    return dict(rmsd=rmsd, size_normalized=normalized, rg=rg, ref_rg=ref_rg, travel=travel)


def grade(items, endpoints, labels):
    """Preserve case and arm order. Load measured coordinates only during grading."""
    expected = {(p, b): 24 for p in PINS for b in ("near", "far")}
    if (len(items) != 144 or len(endpoints) != 144 or
            Counter((z["pid"], z["band"]) for z in labels) != expected):
        raise ValueError("incomplete water-response panel")
    refs = {}
    for pid, pin in PINS.items():
        if sha256((PDB / f"pdb_0000{pid}.pdb.gz").read_bytes()).hexdigest() != pin:
            raise ValueError("measured coordinate digest mismatch")
        ref = measured(pid)[1]
        refs[pid] = _backbone(ref, len(ref)), _radius(ref)

    rows = []
    for item, arms, label in zip(items, endpoints, labels, strict=True):
        pid = label["pid"]
        ref, ref_rg = refs[pid]
        if len(arms) != 3 or len(item["sequence"]) != len(ref):
            raise ValueError("arm count or sequence length")
        start = _backbone(item["bb"], len(ref))
        baseline = _metrics(start, start, ref, ref_rg)
        cached = float(label["rmsd"])
        if not isfinite(cached) or abs(baseline["rmsd"] - cached) > 1e-6:
            raise ValueError("cached RMSD mismatch")
        rows.append(dict(pid=pid, band=label["band"], start=baseline,
                         first=[_metrics(a["first_bb"], start, ref, ref_rg) for a in arms],
                         final=[_metrics(a["bb"], start, ref, ref_rg) for a in arms]))
    return rows

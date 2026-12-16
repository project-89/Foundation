"""Reference-only diagnostic of the local axis used by the LP100 split.
No outputs enter candidate search or scoring. Compare quadratic angular signals.
"""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path

import numpy as np
from scipy.special import spherical_jn

from atomic_residue_transfer import PDB, PANEL, WK, angular, load_factors, norm2
from centered_contact import BETA, ROOT, TAIL, constants, fractions, ref, require
from contact_panel import DOC, digest, encode, git, sidecar, source_manifest


def basis(v):
    u = v/np.linalg.norm(v)
    return np.outer(u, u)-np.eye(3)/3


def unit(v):
    return v/np.linalg.norm(v)


def direction(n, ca, carbon, first):
    """Ideal orientation from the local backbone frame, following LP099."""
    u, v = unit(n-ca), unit(carbon-ca)
    z = unit(np.cross(u, v))
    if first:
        return unit(-.57735026919*unit(u+v)+.81649658093*z)
    theta, offset = np.radians([110.5, -122.68])
    tangent = unit(v-(v @ u)*u)
    return u*np.cos(theta) + np.sin(theta)*(np.cos(offset)*tangent-np.sin(offset)*z)


def observed(pid):
    groups = {}
    with gzip.open(PDB / f"pdb_0000{pid}.pdb.gz", "rt") as stream:
        for line in stream:
            if line.startswith("ENDMDL"):
                break
            if not line.startswith("ATOM  ") or line[21] != "A" or line[76:78].strip() == "H":
                continue
            require(line[16] == " ", "alternate atom position")
            residue = line[22:27].strip(), ref.AA3_TO_1[line[17:20]]
            atom = line[12:16].strip()
            groups.setdefault(residue, {})[atom] = (line[76:78].strip(),
                np.array([float(line[j:j+8]) for j in (30, 38, 46)]))
    return groups


def compare(T, D, a):
    """Fixed coefficient loss and best unconstrained or nonpositive fits."""
    coeff = 1.5*np.sum(T*D)
    best = norm2(T-coeff*D)
    chosen = norm2(T-a*D)
    discrepancy = abs(chosen-best-(2/15)*(2/3)*(a-coeff)**2)
    require(discrepancy < 1e-12, "projection identity")
    return dict(fixed=float(chosen), oracle=float(best),
                nonpositive=float(norm2(T-min(0., coeff)*D)))


def evaluate():
    q, weights = load_factors()
    q = q[:1]
    length = constants("AA_SC_LEN")
    rows = []
    for pid in PANEL:
        groups = observed(pid)
        for index, ((seq, aa), atoms) in enumerate(groups.items()):
            if aa not in TAIL:
                continue
            side = [a for key, a in atoms.items() if key not in ("N", "CA", "C", "O", "OXT")]
            require(Counter(e for e, _ in side) == Counter("C"+TAIL[aa]), "composition")
            if not TAIL[aa]:
                continue
            k = ref.AA_TO_IDX[aa]
            n, ca, carbon = [atoms[key][1] for key in ("N", "CA", "C")]
            axis = direction(n, ca, carbon, index == 0)
            p = fractions("living")[k]
            delta = (length[k]-BETA)/(1-p)
            x = float(q[0])*delta
            pair = 2*p*(1-p)
            a = -7.5*pair*spherical_jn(2, x)/(p*p+(1-p)**2+pair*np.sinc(x/np.pi))
            points = np.array([xyz for _, xyz in side])
            form = np.stack([weights[e][:, :1] for e, _ in side], axis=-1)
            losses, tensor, _ = angular(points, q, form)
            T = tensor[0, 0]
            cb = atoms["CB"][1]-ca
            eigen = np.linalg.eigvalsh(T)
            best_any = norm2(T) - .2*max(eigen**2)
            rows.append(dict(pid=pid, site=seq, aa=aa, natural=compare(T, basis(cb), a),
                backbone=compare(T, basis(axis), a), site_power=float(norm2(T)),
                any_axis=float(max(0., best_any)), variance=float(losses[0, 0]),
                cb_cosine=float(unit(axis) @ unit(cb)), coefficient=float(a),
                tensor=T.tolist(), axis=axis.tolist()))
    return rows


def report(rows):
    power = sum(r["site_power"] for r in rows)
    values = {"sites": len(rows), "power": power,
              "quadratic_share": power/sum(r["variance"] for r in rows),
              "free_axis_ceiling": 1-sum(r["any_axis"] for r in rows)/power,
              "median_cb_error_deg": float(np.median(np.degrees(np.arccos(
                  np.clip([r["cb_cosine"] for r in rows], -1., 1.)))))}
    for d in ("backbone", "natural"):
        for field in ("fixed", "oracle", "nonpositive"):
            values[d+"_"+field] = 1-sum(r[d][field] for r in rows)/power
    return values


def summary(rows):
    return dict(all_sites=report(rows), targets={p: report([r for r in rows if r["pid"] == p])
                                                for p in PANEL})


def manifest():
    extra = [WK, DOC/"axis.md", ROOT/"Tools"/"atomic_residue_transfer.py",
             ROOT/"Tools"/"ContactAxis.lean", ROOT/"Tools"/"contact_axis.py"]
    return {**source_manifest(), **{str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in extra}}


def run(out):
    require(not git("status", "--porcelain", "--untracked-files=all"), "clean lock")
    inputs = manifest()
    commit = git("rev-parse", "HEAD")
    rows = evaluate()
    record = dict(schema="contact-axis-v1", inputs=inputs, source_commit=commit,
                  pre_run_bundle_sha256=digest(encode(inputs)), rows=rows, summary=summary(rows))
    out.mkdir(parents=True, exist_ok=False)
    path = out/"axis.json"
    path.write_bytes(encode(record))
    path.with_suffix(".json.sha256").write_text(sidecar(path))
    return path


def verify(path):
    rec = json.loads(path.read_bytes())
    require(sidecar(path) == path.with_suffix(".json.sha256").read_text(), "digest")
    require(rec["schema"] == "contact-axis-v1" and rec["inputs"] == manifest() and
            digest(encode(rec["inputs"])) == rec["pre_run_bundle_sha256"], "inputs")
    require(summary(rec["rows"]) == rec["summary"], "summary")
    print(sidecar(path).strip())
    print(rec["summary"]["all_sites"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    options = parser.parse_args()
    verify(options.verify or run(options.out))

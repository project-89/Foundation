"""Reference-only atomic form-factor and energy compression diagnostics.

No optimizer or folding driver is imported. Use --out NEW_DIRECTORY at a clean
source lock, or --verify RECEIPT to check the saved data and recompute summaries.
"""
import argparse
from collections import Counter
import gzip
import hashlib
from itertools import combinations
import json
import math
from pathlib import Path
import subprocess

import numpy as np
import scipy
from scipy.special import spherical_jn

ROOT = Path(__file__).resolve().parents[1]
LP = ROOT / "experiments/lattice_physics"
PDB = LP / "data/pdb_rung30_v1"
FF = LP / "results/exp_lp096_r3d_10elem_form_factors.json"
WK = LP / "data/waasmaier_kirfel_1995_v2.json"
SCAN = LP / "results/exp_lp096_results.json"
COARSE = LP / "results/exp_lp099_results.json"
DOC = ROOT / "docs/audits/atomic-residue-transfer"
PANEL = ("1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb")
ARMS = ("wk95", "living", "frozen", "atomic_number", "unit")
LOSSES = ("isotropic", *ARMS, "random_orientation")
PINS = {
    FF: "070adb72b410e7263fd62a9b30aa28003ca1f4481d3859a3066191fffc24c8eb",
    WK: "e1bc4474bed6d0e7684e805feaf12243ec0940f8e589e26d3c2c176a5347bd10",
    SCAN: "7e1dedaec4c6fd8b357059ebd6c50dc7dc46fcf716c4f1ad2d3866a462c5adcd",
    COARSE: "ac4b97f9c3dab95f053363c1275457f81e10f4d374e6dacf2ebaf58d8f155b97",
    PDB / "SHA256SUMS": "cf308bae478962f451afef9fbe138ddd9ac0efaf467154ec22306452f8b43dda",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(x):
    return (json.dumps(x, sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inputs():
    for path, expected in PINS.items():
        require(sha(path.read_bytes()) == expected, path.name)
    for line in (PDB / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split()
        require(sha((PDB / name).read_bytes()) == expected, name)
    files = [*PINS, DOC / "protocol.md", Path(__file__).resolve(),
             ROOT / "Tools/AtomicResidueTransfer.lean", ROOT / "Tools/test_atomic_residue_transfer.py"]
    return {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in files}


def load_factors():
    data = json.loads(FF.read_bytes())
    table = json.loads(WK.read_bytes())["elements"]
    q = np.array(data["k_grid"])
    require(len(q) == 24 and np.all(np.diff(q) > 0), "momentum grid")
    result = {}
    for symbol in ("C", "N", "O", "S"):
        wk = table[symbol]
        z = wk["Z"]
        el = data["elements"][str(z)]
        f = np.full_like(q, wk["c"])
        for a, b in zip(wk["a"], wk["b"], strict=True):
            f += a * np.exp(-b * (q / (4 * math.pi))**2)
        np.testing.assert_allclose(f, el["living"]["wk95_f_k"], rtol=0, atol=1e-12)
        result[symbol] = np.array([f, el["living"]["f_k"], el["frozen"]["f_k"],
                                   np.full_like(q, z), np.ones_like(q)])
    return q, result


def sites(pdb):
    """First archived model, chain A. Count even the empty side chains."""
    groups = {}
    with gzip.open(PDB / f"pdb_0000{pdb}.pdb.gz", "rt") as src:
        for line in src:
            if line.startswith("ENDMDL"):
                break
            if not line.startswith("ATOM  ") or line[21] != "A":
                continue
            require(line[16] == " ", "Unexpected alternate location")
            key = line[22:27].strip(), line[17:20]
            atoms = groups.setdefault(key, [])
            element = line[76:78].strip()
            if element != "H" and line[12:16].strip() not in {"N", "CA", "C", "O", "OXT"}:
                atoms.append((element, [float(line[i:i+8]) for i in (30, 38, 46)]))
    for (number, residue), atoms in groups.items():
        yield number, residue, [e for e, _ in atoms], np.array([x for _, x in atoms])


def norm2(tensor):
    # Spherical mean of (u^T T u)^2 for a symmetric traceless matrix T.
    return (2 / 15) * np.sum(tensor**2, axis=(-1, -2))


def angular(xyz, q, weights):
    """weights[arm, q, atom]. Return exact spherical losses and quadrupoles."""
    i, j = np.triu_indices(len(xyz), 1)
    d = xyz[i] - xyz[j]
    length = np.linalg.norm(d, axis=1)
    require(np.all(length > 0), "coincident sites")
    axis = d / length[:, None]
    x = q[:, None] * length
    pair = 2 * weights[:, :, i] * weights[:, :, j]
    j0 = np.sinc(x / np.pi)
    mean = np.sum(weights**2, axis=2) + np.sum(pair * j0, axis=2)
    require(np.all(mean > 0), "nonpositive mean intensity")
    pair = pair / mean[:, :, None]

    # Fourth moment of the amplitude, via products of two pair cosines.
    cov = -j0[:, :, None] * j0[:, None, :]
    for s in (-1, 1):
        delta = np.linalg.norm(d[:, None, :] + s * d[None, :, :], axis=2)
        cov += 0.5 * np.sinc(q[:, None, None] * delta / np.pi)
    var = np.einsum("qi,qij,qj->q", pair[0], cov, pair[0])

    # Degree-two part of normalized intensity is u^T T u.
    traceless = axis[:, :, None] * axis[:, None, :] - np.eye(3) / 3
    tensor = -7.5 * np.einsum("aqp,pij->aqij", pair * spherical_jn(2, x), traceless)
    tail = var - norm2(tensor[0])
    require(np.min(tail) >= -1e-11, "negative higher-order power")
    losses = np.vstack([var, tail + norm2(tensor - tensor[0]), var + norm2(tensor[1])])
    require(np.isfinite(losses).all(), "invalid loss")
    return losses, tensor, mean[0]


def quadrature(xyz, q, wk, tensors, mean, losses):
    """Check the analytic moments against a direct complex amplitude calculation."""
    z, w = np.polynomial.legendre.leggauss(80)
    phi = np.arange(160) * (2 * np.pi / 160)
    rho = np.sqrt(1 - z**2)[:, None]
    u = np.stack([rho*np.cos(phi), rho*np.sin(phi), np.broadcast_to(z[:, None], (80, 160))],
                 axis=-1).reshape(-1, 3)
    w = np.repeat(w, 160) / 320
    phase = u @ (xyz - xyz[0]).T
    basis = (u[:, :, None] * u[:, None, :]).reshape(-1, 9)
    largest = 0.0
    for k, momentum in enumerate(q):
        direct = abs(np.exp(1j * momentum * phase) @ wk[k])**2 / mean[k]
        predictions = tensors[:, k].reshape(len(ARMS), 9) @ basis.T
        err = direct - 1
        squared = err**2 @ w
        check = np.r_[squared, (err - predictions)**2 @ w, squared + predictions[1]**2 @ w]
        largest = max(largest, abs(float(direct @ w) - 1), float(max(abs(check - losses[:, k]))))
    require(largest < 1e-8, f"quadrature discrepancy {largest}")
    return largest



def energy_diagnostics():
    source = json.loads(SCAN.read_bytes())
    v = json.loads(COARSE.read_bytes())["provenance"]["params"]["v_amide"]
    scan = source["T2_reactions"]["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["scan"]
    require(len(scan) == 7, "scan length")
    gaps = []
    for a, b in combinations(scan, 2):
        x, y = a["omega_deg"], b["omega_deg"]
        ref = b["dE_rot_kcal"] - a["dE_rot_kcal"]
        approx = v * (math.cos(math.radians(x)) - math.cos(math.radians(y))) / 2
        gaps.append(dict(degrees=[x, y], scan=ref, surrogate=approx))
    curves = {}
    for basis, bank in source["T1A_diatomics"]["gaussian_basis_ladder"].items():
        for mol, field, suffix in (("H2", "E_FCI", "_singlet"), ("He2", "dE_CP_Ha", "")):
            points = bank[mol]
            curves[basis + "/" + mol] = [
                [p["R"], p[field], p["K_star"+suffix], p["K_living_T40"+suffix]] for p in points]
    return dict(formamide_gaps_kcal_mol=gaps, diatomic_R_energy_Kstar_K40=curves)


def energy_summary(data):
    gaps = data["formamide_gaps_kcal_mol"]
    products = [r["scan"] * r["surrogate"] for r in gaps]
    ties = {}
    for key, points in data["diatomic_R_energy_Kstar_K40"].items():
        result = {}
        for j, label in [(2, "equilibrium"), (3, "living_T40")]:
            groups = {}
            for point in points:
                groups.setdefault(point[j], []).append(point[1])
            spans = [max(v) - min(v) for v in groups.values() if max(v) > min(v)]
            result[label] = dict(collisions=sum(1 for a, b in combinations(points, 2)
                                                if a[j] == b[j] and a[1] != b[1]),
                                 max_error_lower_bound_Ha=max(spans, default=0) / 2)
        ties[key] = result
    return dict(diatomic=ties, formamide=dict(pairs=len(gaps), ties=products.count(0),
                reversals=sum(x < 0 for x in products),
                max_gap_error_kcal_mol=max(abs(r["scan"]-r["surrogate"]) for r in gaps)))


def pooled(values):
    # values is site × loss × q. Each site-q has the same integration weight.
    sums = values.sum(axis=(0, 2))
    require(sums[0] > 0, "zero total angular contrast")
    return dict(rms_isotropic_error=math.sqrt(sums[0] / (values.shape[0] * values.shape[2])),
                fraction_recovered=dict(zip(LOSSES[1:], (1 - sums[1:] / sums[0]).tolist(), strict=True)))


def summarize(raw):
    q = raw["q_inv_angstrom"]
    by_target, arrays = {}, []
    for target in PANEL:
        sites_here = raw["sites"][target]
        active = [s["loss"] for s in sites_here if s["count"] >= 2]
        values = np.array(active)
        require(values.shape == (len(active), len(LOSSES), len(q)), "incomplete losses")
        require(np.isfinite(values).all(), "non-finite losses")
        by_target[target] = dict(pooled(values), eligible=len(active), total=len(sites_here))
        arrays.append(values)
    values = np.concatenate(arrays)
    return dict(energy_summary(raw["energy"]), by_target=by_target, panel=pooled(values),
                eligible=len(values), size_counts=dict(sorted(Counter(
                    str(s["count"]) for bank in raw["sites"].values() for s in bank).items())),
                by_q=[dict(pooled(values[:, :, i:i+1]), q=k) for i, k in enumerate(q)])


def calculate():
    q, factors = load_factors()
    rows, checked = {}, {}
    for target in PANEL:
        rows[target] = []
        for number, residue, symbols, xyz in sites(target):
            n = len(xyz)
            row = dict(site=number, residue=residue, count=n)
            if n >= 2:
                weights = np.stack([factors[e] for e in symbols], axis=-1)
                loss, tensor, mean = angular(xyz, q, weights)
                row["loss"] = loss.tolist()
                if str(n) not in checked:
                    delta = quadrature(xyz, q, weights[0], tensor, mean, loss)
                    checked[str(n)] = dict(target=target, site=number, max_abs_error=delta)
            rows[target].append(row)
    return dict(q_inv_angstrom=q.tolist(), loss_labels=list(LOSSES), sites=rows,
                quadrature=checked, energy=energy_diagnostics())


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    task = parser.add_mutually_exclusive_group(required=True)
    task.add_argument("--out", type=Path)
    task.add_argument("--verify", type=Path)
    args = parser.parse_args()
    manifest = inputs()
    if args.verify:
        path = args.verify
        require(sha(path.read_bytes()) == path.with_suffix(".json.sha256").read_text().split()[0],
                "sidecar")
        receipt = json.loads(path.read_bytes())
        require(receipt["inputs"] == manifest and
                receipt["pre_run_bundle_sha256"] == sha(encode(manifest)), "inputs changed")
        require(receipt["summary"] == summarize(receipt["raw"]), "summary drift")
        require(receipt["raw"]["energy"] == energy_diagnostics(), "scan drift")
    else:
        require(not git("status", "--porcelain"), "requires a clean source lock")
        commit = git("rev-parse", "HEAD")
        raw = calculate()
        receipt = dict(source_commit=commit, inputs=manifest, pre_run_bundle_sha256=sha(encode(manifest)),
                       numpy=np.__version__, scipy=scipy.__version__, raw=raw, summary=summarize(raw))
        args.out.mkdir(parents=True, exist_ok=False)
        path = args.out / "transfer.json"
        path.write_bytes(encode(receipt))
        path.with_suffix(".json.sha256").write_text(f"{sha(path.read_bytes())}  {path.name}\n")
    print(sha(path.read_bytes()), receipt["summary"]["panel"])


if __name__ == "__main__":
    main()

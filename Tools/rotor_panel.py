"""Build the fixed-panel predictions. Angular and structural grading are separate."""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from centered_contact import alignments, minimize, lp100, ref, require, norm
from contact_panel import DOC as PREVIOUS, digest, encode, jobs, sidecar
from side_rotor import ARMS, BEAD, LENGTH, STRAIGHT, Tables, frames

PDB = ref.DATA_DIR
PANEL = PREVIOUS/"panel.json"
PIDS = tuple(ref.PRIMARY_PDBS)


def read_backbone(pid):
    """First archive model, chain A. Reject every atom except N, CA, C, O before xyz parsing."""
    records = {}
    with gzip.open(PDB/f"pdb_0000{pid}.pdb.gz", "rt") as src:
        for line in src:
            if line.startswith("ENDMDL"):
                break
            if not line.startswith("ATOM  ") or line[21] != "A" or line[16] not in (" ", "A"):
                continue
            atom = line[12:16].strip()
            if atom not in ("N", "CA", "C", "O"):
                continue
            group = records.setdefault((line[22:27].strip(), line[17:20]), {})
            group.setdefault(atom, np.array([float(line[j:j+8]) for j in (30, 38, 46)]))
    labels = [k[0] for k in records]
    aa = np.array([ref.AA_TO_IDX[ref.AA3_TO_1[k[1]]] for k in records], np.int32)
    bb = np.array([[r[k] for k in ("N", "CA", "C", "O")] for r in records.values()])
    native_angles = np.array(ref.extract_torsions(list(records.values())))
    return aa, labels, bb, native_angles


def tables(aa, bb):
    sc = bb[:, 1]+LENGTH[aa, None]*frames(bb)[:, 0]
    return Tables(aa, bb, sc, lp100.k_hi)


def predict(aa, x):
    """No target id, native coordinates, reference metrics or generator identities."""
    xyz, edges, c, base = alignments(aa, x)
    geom = ref.eval_state_py(lp100.lib, aa, ref.default_params(), *x, 0, 0.)
    hp = edges["kind"] == 1
    table = Tables(aa, xyz[:, :4], xyz[:, 5], lp100.k_hi)
    rep0, h0 = table.reduced(BEAD)
    _, h1 = table.reduced(STRAIGHT)
    np.testing.assert_allclose(h0, edges["scale"][hp] @ minimize(c[hp]), atol=1e-9, rtol=0.)
    np.testing.assert_allclose(base, geom["E_tot"], atol=1e-10, rtol=0.)
    other = float(base+edges["scale"][~hp] @ minimize(c[~hp]))
    bg = dict(other=other, old_clash=rep0, full_steric=geom["E_steric"],
              amide=geom["E_omega"], torsion=geom["E_rama"],
              hp_bead=h0, hp_fixed=h1, radius=float(ref.radius_of_gyration(xyz[:, 1])))
    require(bg["full_steric"] >= rep0-1e-8, "common steric term")
    return dict(background=bg, relax=table.solve())


def summarize_state(row):
    """Reconstruct total scores and comparable clashes from trial endpoints."""
    bg = row["background"]
    common = bg["other"]-bg["old_clash"]
    values = {}
    for mode in ARMS:
        if mode in ("sphere", "fixed"):
            clash = bg["old_clash"]
            hp = bg["hp_bead" if mode == "sphere" else "hp_fixed"]
        else:
            r = row["relax"][mode]
            trials = r["trials"]
            chosen = min(range(len(trials)), key=lambda j: (trials[j]["trace"][-1], j))
            require(chosen == r["selected"], "selection changed")
            trial = trials[chosen]
            hp, clash = trial["hp"], trial["clash"]
            require(trial["trace"][-1] == hp+clash, "end score")
        values[mode] = dict(energy=common+clash+hp, steric=bg["full_steric"]-bg["old_clash"]+clash,
                            strain=bg["amide"]+bg["torsion"], amide=bg["amide"], radius=bg["radius"])
    return values


def permitted_cases():
    """Discard scores and labels from the archived panel before passing inputs to predict."""
    raw = json.loads(PANEL.read_bytes())["rows"]
    for job, r in zip(jobs(), raw, strict=True):
        require(job == tuple(r[key] for key in ("kind", "target", "generator", "seed")), "order")
        torsions = np.array(r["torsions"], dtype=np.float64)
        require(digest(torsions.tobytes()) == r["torsion_sha256"], "torsions")
        yield job[1], torsions


def save(path, data):
    path.write_bytes(encode(data))
    path.with_suffix(".json.sha256").write_text(sidecar(path))


def generate(path, header):
    # Sources are fixed before entry. The observed side-chain tensor file is not read here.
    inputs = {p: read_backbone(p) for p in PIDS}
    with TemporaryDirectory(prefix="cone-kernel-") as tmp:
        folder = Path(tmp)
        kernel = lp100.compile_benchmark(folder)
        require(kernel == "c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb",
                "LP100 source hash")
        lp100.init_worker(folder)
        candidates = []
        for n, (p, x) in enumerate(permitted_cases(), 1):
            result = predict(inputs[p][0], x)
            result["torsion_sha256"] = digest(x.tobytes())
            candidates.append(result)
            if n % 24 == 0:
                print(f"{n} endpoints", flush=True)
        projected, observed = {}, {}
        for pid, (aa, _, bb, angles) in inputs.items():
            projected[pid] = predict(aa, angles)
            observed[pid] = tables(aa, bb).solve()
    save(path, dict(header=header, kernel=kernel, candidates=candidates,
                    projected=projected, observed=observed))

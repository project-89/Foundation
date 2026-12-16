"""Independent readout of locked predictions. No imports from rotor code."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
from statistics import median, pstdev, mean
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT/"docs/audits/centered-contact"
PDB = ROOT/"experiments/lattice_physics/data/pdb_rung30_v1"
BASE = ("sphere", "permanent")
ANG = ("sphere", "fixed", "living", "repulsion", "permanent", "uniform", "cone_oracle")


def winner(runs):
    i, t = min(enumerate(runs["trials"]), key=lambda v: (v[1]["clash"]+v[1]["hp"], v[0]))
    assert i == runs["selected"]
    return t


def scalar_scores(r):
    b = r["background"]
    out = {}
    for key, runs in r["relax"].items():
        chosen = winner(runs)
        delta = chosen["clash"]-b["old_clash"]
        out[key] = (b["other"]+chosen["hp"]+delta, b["full_steric"]+delta)
    for key, field in (("sphere", "hp_bead"), ("fixed", "hp_fixed")):
        out[key] = (b["other"]+b[field], b["full_steric"])
    return out


def axis_records():
    rows = json.loads((OLD/"axis.json").read_bytes())["rows"]
    output = defaultdict(list)
    for p in sorted({x["pid"] for x in rows}):
        basis = defaultdict(dict)
        with gzip.open(PDB/f"pdb_0000{p}.pdb.gz", "rt") as f:
            for line in f:
                if line.startswith("ENDMDL"):
                    break
                key = line[12:16].strip()
                if line.startswith("ATOM  ") and line[21] == "A" and key in ("CA", "N"):
                    basis[line[22:27].strip()][key] = np.array([float(line[j:j+8]) for j in (30, 38, 46)])
        for r in rows:
            if r["pid"] != p:
                continue
            group = basis[r["site"]]
            e = np.array(r["axis"])
            b = np.cross(e, group["N"]-group["CA"])
            b /= np.linalg.norm(b)
            a = np.cross(b, e)
            angles = np.radians(np.arange(0, 360, 30))
            dirs = (e+np.sqrt(8.)*(np.outer(np.cos(angles), a)+np.outer(np.sin(angles), b)))/3
            T, c = np.array(r["tensor"]), r["coefficient"]
            power = np.trace(T @ T)
            # Squared error for c (u u^T - I/3) in global coordinates.
            def loss(u, coefficient):
                return float(power+(2/3)*coefficient**2-2*coefficient*(u @ T @ u))
            curve = [loss(u, c) for u in dirs]
            output[p].append((power, loss(e, c), loss(e, -c/3), curve))
    return output


def angular(records, lookup):
    sums = dict.fromkeys(ANG, 0.)
    for p, relax in records:
        for i, (power, fixed, uniform, curve) in enumerate(lookup[p]):
            sums["sphere"] += power
            sums["fixed"] += fixed
            sums["uniform"] += uniform
            sums["cone_oracle"] += min(curve)
            for m in ("living", "repulsion", "permanent"):
                sums[m] += curve[winner(relax[m])["phase"][i]]
    return {a: 1-sums[a]/sums["sphere"] for a in ANG}


def verify(path):
    pred = json.loads((path/"predictions.json").read_bytes())
    summary = json.loads((path/"scores.json").read_bytes())["summary"]
    lookup = axis_records()
    panel = json.loads((OLD/"panel.json").read_bytes())["rows"]
    angular_rows = {"observed": list(pred["observed"].items()),
                    "projected": [(k,v["relax"]) for k,v in pred["projected"].items()],
                    "blind": [], "kink": []}
    groups = defaultdict(list)
    for actual, info in zip(pred["candidates"], panel, strict=True):
        assert actual["torsion_sha256"] == info["torsion_sha256"]
        p, k = info["target"], info["kind"]
        groups[k,p].append((info, scalar_scores(actual), actual["background"]))
        angular_rows[k].append((p, actual["relax"]))
    gains = {tag: angular(rows, lookup) for tag, rows in angular_rows.items()}
    for key, gain in gains.items():
        for a, v in gain.items():
            assert abs(v-summary["gains"][key][a]) < 1e-9
    g = gains["observed"]
    checks = dict(angular=g["living"] > max(0., g["fixed"], g["permanent"]),
                  neighbors=g["living"] > max(g["uniform"], g["repulsion"]),
                  transfer=all(gains[k]["living"] > max(gains[k][m] for m in ANG
                       if m not in ("living", "cone_oracle")) for k in ("blind", "kink")))
    for (kind, p), rows in groups.items():
        native = scalar_scores(pred["projected"][p])
        perf = {}
        for a, (ref, _) in native.items():
            score = np.array([v[a][0] for _, v, _ in rows])
            err = np.array([info["rmsd_ang"] for info, _, _ in rows])
            wins = err[:, None] < err[None, :]
            score_gap = score[:, None]-score[None, :]
            count = int((wins & (score_gap < 0)).sum()) + .5*int((wins & (score_gap == 0)).sum())
            idx = int(score.argmin())
            info, vals, bg = rows[idx]
            agreement = count/int(wins.sum())
            rank = int(np.count_nonzero(score <= ref))+1
            z = (ref-mean(score))/pstdev(score)
            crowd = median(v[a][1] for _, v, _ in rows)
            saved = summary["panels"][kind][p][a]
            assert saved["rank"] == rank and saved["pick"] == [info["generator"], info["seed"]]
            assert saved["agreement"] == agreement and abs(saved["z"]-z) < 1e-8
            assert abs(saved["median_steric"]-crowd) < 1e-8
            perf[a] = rank, z, agreement, crowd, info["rmsd_ang"], vals[a][1], bg["amide"], bg["amide"]+bg["torsion"]
        x = perf["living"]
        key = "recognition" if kind == "blind" else "kink_recognition"
        checks[key] = checks.get(key, True) and x[0]==1 and x[1]<min(perf[a][1] for a in BASE)
        if kind == "blind":
            checks["ranking"] = checks.get("ranking", True) and x[2]>max(perf[a][2] for a in BASE)
            checks["crowding"] = checks.get("crowding", True) and x[3]<=min(perf[a][3] for a in BASE)+1e-9
            checks["selection"] = (checks.get("selection", True) and x[4]<min(perf[a][4] for a in BASE)
                                   and all(x[j]<=min(perf[a][j] for a in BASE)+1e-9 for j in (5,6,7)))
        else:
            checks["kink"] = (checks.get("kink", True) and x[4]<rows[0][0]["initial"]-.5
                              and x[4]<min(perf[a][4] for a in BASE))
    assert checks == summary["gates"]
    print("All four angular summaries, seven panels and nine gates agree.")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))

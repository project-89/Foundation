"""Sealed two-part study. The predictor receives no box of labels or reference geometry."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
import math
from pathlib import Path
import platform
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from centered_contact import ROOT, lp100, require
from contact_panel import digest, encode, git, sidecar
from living_side_rotor import ANSWER_HASH, DOC as PRIOR, manifest
from pocket_predict import candidate, observed
from rotor_panel import PIDS, PREVIOUS, permitted_cases, read_backbone

DOC = ROOT/"docs/audits/pocket-geometry"
PRED = "predictions.json.gz"
SCORE = "scores.json"


def inputs():
    extra = [DOC/"protocol.md", *(ROOT/"Tools"/name for name in (
        "PocketLever.lean", "PocketSign.lean", "RotorLimit.lean", "RotorMargin.lean",
        "rotor_tail.py", "pocket_backbone.py", "pocket_geometry.py", "pocket_contacts.py",
        "pocket_predict.py", "pocket_grade.py", "pocket_study.py", "test_pocket_backbone.py",
        "test_pocket_contacts.py", "check_pocket_results.py", "check_rotor_readout.py"))]
    prior = [PRIOR/p/f for p in ("", "continuation") for f in ("predictions.json", SCORE)]
    require([digest(f.read_bytes()) for f in prior] == [
        "081f96e5d607a9e766bdc04a4bbcfe566427076757d66e9528866a98049dce27",
        "10dcd26d8cee7c31e041b8030bd33d42ccef7188a67aa69904303fdc43b801db",
        "f7c8de236bcfd33398cb0a51c3abe67d95776725261f1077777702bba9bdd23f",
        "f4da59a154a0b0fb1d77af7810432baf5655525c80726049442602ef8d0a9e3f"], "prior receipts")
    return {**manifest(), **{str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in extra+prior}}


def save(path, blob):
    path.write_bytes(blob)
    path.with_name(path.name+".sha256").write_text(sidecar(path))


def checked(path):
    require(path.with_name(path.name+".sha256").read_text() == sidecar(path), "digest")
    return path.read_bytes()


def scored(folder):
    sealed = checked(folder/PRED)
    raw = json.loads(gzip.decompress(sealed))
    require(digest((PREVIOUS/"axis.json").read_bytes()) == ANSWER_HASH, "tensor hash")
    from pocket_grade import grade
    return dict(prediction_sha256=digest(sealed), summary=grade(raw))


def generate(folder, workers):
    require(not git("status", "--porcelain", "--untracked-files=all"), "dirty entry")
    files, commit = inputs(), git("rev-parse", "HEAD")
    header = dict(commit=commit, schema="pocket-geometry-v1", inputs=files,
                  pre_run_bundle_sha256=digest(encode(files)),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)
    folder.mkdir(parents=True, exist_ok=False)
    sequences = {p: read_backbone(p)[0] for p in PIDS}
    tasks = [(sequences[p], x) for p, x in permitted_cases()]
    require(len(tasks) == 216, "panel size")
    rows = []
    with TemporaryDirectory(dir=folder, prefix="kernel-") as tmp:
        root = Path(tmp).resolve()
        kernel = lp100.compile_benchmark(root)
        require(kernel == "c29531c449582fcd9a2e17970905a6b20efe2669f371f97cc162718831f01bdb", "kernel")
        with ProcessPoolExecutor(max_workers=workers, initializer=lp100.init_worker,
                                 initargs=(root,)) as pool:
            measured = {}
            for p, result in zip(PIDS, pool.map(observed, PIDS), strict=True):
                measured[p] = result
                print(p, "geometry complete", flush=True)
            for row in pool.map(candidate, tasks):
                rows.append(row)
                if len(rows) % 12 == 0:
                    print(len(rows), "candidate backbones", flush=True)
    raw = dict(header=header, kernel=kernel, observed=measured, candidates=rows)
    save(folder/PRED, gzip.compress(encode(raw), compresslevel=5, mtime=0))
    print(sidecar(folder/PRED), flush=True)
    save(folder/SCORE, encode(scored(folder)))
    require(git("rev-parse", "HEAD") == commit and not git("status", "--porcelain"), "dirty exit")
    verify(folder)


def subset(probe, expected):
    if isinstance(probe, dict):
        for k, value in probe.items():
            subset(value, expected[k])
    else:
        require(math.isclose(probe, expected, rel_tol=0, abs_tol=1e-8), "independent arithmetic")


def verify(folder):
    raw = json.loads(gzip.decompress(checked(folder/PRED)))
    h = raw["header"]
    require(h["inputs"] == inputs() and digest(encode(h["inputs"])) == h["pre_run_bundle_sha256"],
            "source bundle")
    for name, hash_value in h["inputs"].items():
        check = subprocess.check_output(["git", "show", h["commit"]+":"+name], cwd=ROOT)
        require(digest(check) == hash_value, name)
    scores = scored(folder)
    require(encode(scores) == checked(folder/SCORE), "grade replay")
    from check_pocket_results import readout
    s = scores["summary"]
    end = s["end"]
    subset(readout(folder), dict(cut=s["cut"], end=end,
        flips={k: t["living"]["flips"] for k, t in end["geometry"].items()},
        attribution=end["attribution"]["living"]["flips"]))
    print("Source lock, scores and independent comparisons agree.")
    print(h["commit"], h["pre_run_bundle_sha256"])
    print(s["trials"], s["cut"]["gates"], s["end"]["gates"])
    print(sidecar(folder/SCORE))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--verify", type=Path)
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.out:
        generate(args.out.resolve(), args.workers)
    else:
        verify(args.verify.resolve())

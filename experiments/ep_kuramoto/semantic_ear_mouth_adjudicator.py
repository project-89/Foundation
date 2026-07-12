#!/usr/bin/env python3
"""Read-only adjudicator for canonical semantic-ear-mouth v1.4 artifacts."""

from __future__ import annotations

import os

for _name in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[_name] = "1"

import argparse
import hashlib
import importlib.util
from importlib.metadata import version as distribution_version
import json
import platform
import subprocess
import sys
from pathlib import Path

import jsonschema
import numpy as np


HERE = Path(__file__).resolve().parent
RIG = HERE / "semantic_ear_mouth.py"
REPO_ROOT = HERE.parents[1]
LOCAL_BLOBS = {
    "prereg": REPO_ROOT / "docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md",
    "fixture": REPO_ROOT / "docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json",
    "rig": RIG,
    "schema": HERE / "semantic_ear_mouth.schema.json",
    "requirements": HERE / "semantic_ear_mouth.requirements.txt",
    "config": HERE / "semantic_ear_mouth_config.json",
    "adjudicator": Path(__file__),
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(commit: str, path: str) -> bytes:
    proc = subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=REPO_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode != 0:
        raise SystemExit(f"RIG-INVALID-PROVENANCE: cannot resolve {commit}:{path}")
    return proc.stdout


def bind_local_blob(row: dict, commit: str, expected_path: Path) -> None:
    path = str(row["path"])
    local = REPO_ROOT / path
    if local.resolve() != expected_path.resolve():
        raise SystemExit(f"RIG-INVALID-PROVENANCE: reviewed path {path}")
    current = local.read_bytes()
    committed = git_bytes(commit, path)
    byte_count = row.get("bytes")
    if not isinstance(byte_count, int) or isinstance(byte_count, bool):
        raise SystemExit(f"RIG-INVALID-PROVENANCE: non-integer blob bytes {path}")
    if (
        len(current) != byte_count
        or sha256(current) != row["sha256"]
        or committed != current
    ):
        raise SystemExit(f"RIG-INVALID-PROVENANCE: loaded blob drift {path}")


def load_rig():
    spec = importlib.util.spec_from_file_location("semantic_ear_mouth_v14_rig", RIG)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen rig")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, type=Path)
    args = parser.parse_args()
    if platform.python_version() != "3.11.7":
        raise SystemExit(f"RIG-INVALID-PROVENANCE: CPython {platform.python_version()} != 3.11.7")
    if np.__version__ != "2.3.4" or distribution_version("jsonschema") != "4.25.1":
        raise SystemExit(
            f"RIG-INVALID-PROVENANCE: runtime NumPy/jsonschema {np.__version__}/{distribution_version('jsonschema')}"
        )
    expected_threads = {
        name: "1"
        for name in (
            "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
        )
    }
    if any(os.environ.get(name) != value for name, value in expected_threads.items()):
        raise SystemExit("RIG-INVALID-PROVENANCE: adjudicator thread environment")
    np.seterr(all="raise")
    if np.geterr() != {"divide": "raise", "over": "raise", "under": "raise", "invalid": "raise"}:
        raise SystemExit("RIG-INVALID-PROVENANCE: adjudicator np.seterr")
    raw = args.results.read_bytes()
    pre_artifact = json.loads(raw)
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if status.returncode != 0 or status.stdout.strip():
        raise SystemExit("RIG-INVALID-PROVENANCE: adjudicator requires a clean worktree")
    commit = str(pre_artifact["provenance"]["repo_commit"])
    blobs = pre_artifact["provenance"]["blobs"]
    if set(blobs) != set(LOCAL_BLOBS):
        raise SystemExit("RIG-INVALID-PROVENANCE: frozen blob key set")
    for name, path in LOCAL_BLOBS.items():
        bind_local_blob(blobs[name], commit, path)
    review = pre_artifact["provenance"].get("built_rig_review")
    if pre_artifact.get("mode") in ("calibrate", "verdict"):
        if not isinstance(review, dict):
            raise SystemExit("RIG-INVALID-PROVENANCE: missing built-rig review")
        candidate = str(review["candidate_commit"])
        for name in ("rig", "schema", "requirements", "config", "adjudicator"):
            bind_local_blob(review["artifacts"][name], candidate, LOCAL_BLOBS[name])
    rig = load_rig()
    artifact = rig.validate_artifact_file(args.results.resolve())
    output = {
        "adjudicator": "semantic-ear-mouth-v1.4",
        "artifact": str(args.results),
        "artifact_sha256": hashlib.sha256(raw).hexdigest(),
        "artifact_bytes": len(raw),
        "mode": artifact["mode"],
        "scientific": artifact["scientific"],
        "token": artifact["token"],
        "valid": True,
    }
    print(json.dumps(output, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

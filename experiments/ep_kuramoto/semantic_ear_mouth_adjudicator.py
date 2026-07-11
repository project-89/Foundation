#!/usr/bin/env python3
"""Read-only adjudicator for canonical semantic-ear-mouth v1.3 artifacts."""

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
import json
import platform
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
RIG = HERE / "semantic_ear_mouth.py"


def load_rig():
    spec = importlib.util.spec_from_file_location("semantic_ear_mouth_v13_rig", RIG)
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
    rig = load_rig()
    artifact = rig.validate_artifact_file(args.results.resolve())
    raw = args.results.read_bytes()
    output = {
        "adjudicator": "semantic-ear-mouth-v1.3",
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

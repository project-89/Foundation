"""Local fixed-panel audit. Save predictions before loading angular answers."""
import argparse
import json
from pathlib import Path
import platform
import subprocess

import numpy as np
import scipy

from centered_contact import ROOT, require
from contact_panel import digest, encode, git, sidecar, source_manifest
from rotor_panel import PANEL, PREVIOUS, generate, save

DOC = ROOT/"docs/audits/living-side-rotor"
SCHEMA = "living-side-rotor-v1"
ANSWER_HASH = "22dee553f6f739b60ff143458eb3c1515929a70d8cb52fb252d3c17e6408ce28"


def manifest():
    require(digest(PANEL.read_bytes()) == "e26b7be51634d345f0015aeb5779d1c06c1ca92273806fb8386f0ed26419ea33",
            "candidate archive")
    files = [DOC/"protocol.md", PANEL,
             *(ROOT/"Tools"/name for name in ("RotorCone.lean", "RotorBondStep.lean", "RotorSweep.lean",
                 "side_rotor.py", "rotor_panel.py", "rotor_grade.py", "living_side_rotor.py",
                 "test_side_rotor.py")),
             ROOT/"Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean",
             ROOT/"Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean"]
    return {**source_manifest(), **{str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in files},
            str((PREVIOUS/"axis.json").relative_to(ROOT)): ANSWER_HASH}


def read(path):
    require(sidecar(path) == path.with_suffix(".json.sha256").read_text(), "digest")
    return json.loads(path.read_bytes())


def graded(path):
    predictions = read(path)
    require(digest((PREVIOUS/"axis.json").read_bytes()) == ANSWER_HASH, "angular archive")
    from rotor_grade import grade
    return dict(prediction_sha256=digest(path.read_bytes()), summary=grade(predictions))


def verify(folder):
    path = folder/"predictions.json"
    raw = read(path)
    header = raw["header"]
    inputs = manifest()
    require(header["schema"] == SCHEMA and header["inputs"] == inputs and
            digest(encode(inputs)) == header["pre_run_bundle_sha256"], "bundle")
    for f, h in inputs.items():
        require(digest(subprocess.check_output(["git", "show", header["commit"]+":"+f], cwd=ROOT)) == h, f)
    score = read(folder/"scores.json")
    require(graded(path) == score, "recomputation")
    encode(raw)
    print(sidecar(path).strip())
    print(sidecar(folder/"scores.json").strip())
    print(score["summary"]["gates"])


def run(folder):
    require(not git("status", "--porcelain", "--untracked-files=all"), "clean source lock")
    inputs = manifest()
    header = dict(schema=SCHEMA, commit=git("rev-parse", "HEAD"), inputs=inputs,
                  pre_run_bundle_sha256=digest(encode(inputs)),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)
    folder.mkdir(parents=True, exist_ok=False)
    path = folder/"predictions.json"
    generate(path, header)
    save(folder/"scores.json", graded(path))
    require(git("rev-parse", "HEAD") == header["commit"] and not git("status", "--porcelain"),
            "source changed")
    verify(folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--out", type=Path)
    choice.add_argument("--verify", type=Path)
    options = parser.parse_args()
    if options.out:
        run(options.out)
    else:
        verify(options.verify)

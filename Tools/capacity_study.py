"""Locked study driver and standalone verifier for docs/audits/fold-capacity.

Usage:
  python3 Tools/capacity_study.py run <output_dir>     # Full clean-git run
  python3 Tools/capacity_study.py check <output_dir>   # Independent audit of existing artifacts
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from capacity_calibrate import WATER_PIN
from capacity_worker import BLIND_ALPHA
from contact_panel import digest, encode, git, require
from return_study import manifest
from tip_archive import HERE, ROOT, checked, save

DOC = ROOT / "docs/audits/fold-capacity"


def lock():
    info = manifest()
    files = [
        DOC / "protocol.md",
        DOC / "PRIOR_ART.md",
        HERE / "FoldCapacity.lean",
        HERE / "exchange_geometry.hpp",
        HERE / "response_shell.hpp",
        HERE / "response_model.cpp",
        HERE / "check_collective_return.py",
        HERE / "capacity_model.cpp",
        HERE / "capacity_match.py",
        HERE / "capacity_panel.py",
        HERE / "capacity_calibrate.py",
        HERE / "capacity_worker.py",
        HERE / "capacity_verify.py",
        HERE / "capacity_grade.py",
        HERE / "check_capacity.py",
        HERE / "capacity_study.py",
        HERE / "test_capacity_model.py",
    ]
    info["sources"].update({str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in files})
    info.update(
        pre_run_bundle_sha256=digest(encode(info["sources"])),
        blind_alpha=BLIND_ALPHA,
        calibration_input_sha256=WATER_PIN,
    )
    return info


def run(folder):
    folder = Path(folder).resolve()
    require(not git("status", "--porcelain", "--untracked-files=all"), "dirty entry")
    folder.mkdir(parents=True, exist_ok=False)
    start = lock()
    save(folder / "source.json", encode(start))

    # Build balanced compact/extended panel (geometry + blind return_comfort only)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "capacity_panel.py"), work, str(folder)],
            cwd=work, check=True,
        )
    print("anonymous panel", digest(checked(folder / "inputs.json.gz")), flush=True)

    # Isolated blind worker process (only inputs.json.gz crosses boundary)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "capacity_worker.py"), work,
             str(folder / "inputs.json.gz"), str(folder)],
            cwd=work, check=True,
        )
    print("sealed choices", digest(checked(folder / "choices.json.gz")), flush=True)

    # Unblind, verify independently, and grade all Astra gates
    from capacity_grade import grade
    grade(folder)
    print("graded results", digest(checked(folder / "results.json")), flush=True)

    # Independent SVD checker
    from check_capacity import check
    save(folder / "verification.json", encode(check(folder)))
    require(not git("status", "--porcelain") and lock() == start, "dirty exit")
    print("verified", digest(checked(folder / "verification.json")), flush=True)


def audit(folder):
    folder = Path(folder).resolve()
    for name in ("source.json", "inputs.json.gz", "labels.json.gz", "choices.json.gz",
                 "graded.json.gz", "results.json", "verification.json",
                 "trajectories-0.json.gz", "trajectories-1.json.gz",
                 "trajectories-2.json.gz", "trajectories-3.json.gz"):
        p = folder / name
        require(p.exists(), f"missing {name}")
        checked(p)
    from check_capacity import check
    res = check(folder)
    require(res["ok"], "independent check failed")
    print("CHECK PASS:", encode(res).decode())


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "check":
        audit(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "run":
        run(sys.argv[2])
    else:
        run(sys.argv[1])

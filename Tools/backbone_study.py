"""Locked study driver and standalone verifier for docs/audits/backbone-binding.

Usage:
  python3 Tools/backbone_study.py run <output_dir>     # Full clean-git run
  python3 Tools/backbone_study.py check <output_dir>   # Independent audit of existing artifacts
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from backbone_calibrate import WATER_PIN
from backbone_panel import SEED_BASE, SHUFFLE_SEED
from backbone_worker import BLIND_ALPHA_SAT
from contact_panel import digest, encode, git, require
from return_study import manifest
from tip_archive import HERE, ROOT, checked, save

DOC = ROOT / "docs/audits/backbone-binding"


def lock():
    info = manifest()
    files = [
        DOC / "protocol.md",
        DOC / "PRIOR_ART.md",
        DOC / "axioms.txt",
        HERE / "BackboneBinding.lean",
        HERE / "FoldCapacity.lean",
        HERE / "exchange_geometry.hpp",
        HERE / "response_shell.hpp",
        HERE / "response_model.cpp",
        HERE / "capacity_model.cpp",
        HERE / "capacity_match.py",
        HERE / "capacity_panel.py",
        HERE / "test_capacity_model.py",
        HERE / "response_worker.py",
        HERE / "check_collective_return.py",
        HERE / "check_rotor_readout.py",
        ROOT / "experiments/lattice_physics/exp_lp100_summary.py",
        HERE / "backbone_model.cpp",
        HERE / "backbone_match.py",
        HERE / "backbone_panel.py",
        HERE / "backbone_calibrate.py",
        HERE / "backbone_worker.py",
        HERE / "backbone_verify.py",
        HERE / "backbone_grade.py",
        HERE / "check_backbone.py",
        HERE / "backbone_study.py",
        HERE / "test_backbone_model.py",
    ]
    info["sources"].update({str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in files})
    info.update(
        pre_run_bundle_sha256=digest(encode(info["sources"])),
        blind_alpha_sat=BLIND_ALPHA_SAT,
        calibration_input_sha256=WATER_PIN,
        seed_base=SEED_BASE,
        shuffle_seed=SHUFFLE_SEED,
    )
    return info


def run(folder):
    folder = Path(folder).resolve()
    require(not git("status", "--porcelain", "--untracked-files=all"), "dirty entry")
    folder.mkdir(parents=True, exist_ok=False)
    start = lock()
    save(folder / "source.json", encode(start))

    # Build fresh balanced compact/extended panel (geometry + blind return_comfort only)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "backbone_panel.py"), work, str(folder)],
            cwd=work, check=True,
        )
    print("anonymous panel", digest(checked(folder / "inputs.json.gz")), flush=True)

    # Isolated blind worker process (only inputs.json.gz crosses boundary)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "backbone_worker.py"), work,
             str(folder / "inputs.json.gz"), str(folder)],
            cwd=work, check=True,
        )
    print("sealed choices", digest(checked(folder / "choices.json.gz")), flush=True)

    # Unblind, verify independently, and grade all preregistered gates
    from backbone_grade import grade
    grade(folder)
    print("graded results", digest(checked(folder / "results.json")), flush=True)

    # Independent SVD checker
    from check_backbone import check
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
    from check_backbone import check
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

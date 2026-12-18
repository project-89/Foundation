"""Locked study driver and standalone verifier for docs/audits/directional-shell.

Usage:
  python3 Tools/directional_study.py run <output_dir>     # Full clean-git run
  python3 Tools/directional_study.py check <output_dir>   # Independent audit of existing artifacts
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from contact_panel import digest, encode, git, require
from directional_calibrate import WATER_PIN
from directional_panel import SEED_BASE, SHUFFLE_SEED
from directional_worker import ISO_AMP_SCALE, N_SHARDS
from return_study import manifest
from tip_archive import HERE, ROOT, checked, save

DOC = ROOT / "docs/audits/directional-shell"


def lock():
    info = manifest()
    files = [
        DOC / "protocol.md",
        DOC / "PRIOR_ART.md",
        DOC / "axioms.txt",
        HERE / "DirectionalShell.lean",
        HERE / "BackboneBinding.lean",
        HERE / "FoldCapacity.lean",
        HERE / "exchange_geometry.hpp",
        HERE / "response_shell.hpp",
        HERE / "response_model.cpp",
        HERE / "capacity_model.cpp",
        HERE / "capacity_match.py",
        HERE / "capacity_panel.py",
        HERE / "capacity_worker.py",
        HERE / "capacity_verify.py",
        HERE / "capacity_grade.py",
        HERE / "check_capacity.py",
        HERE / "test_capacity_model.py",
        HERE / "living_side_rotor.py",
        HERE / "rotor_panel.py",
        HERE / "rotor_grade.py",
        HERE / "twist_grade.py",
        HERE / "response_worker.py",
        HERE / "check_collective_return.py",
        HERE / "check_rotor_readout.py",
        ROOT / "experiments/lattice_physics/exp_lp100_summary.py",
        HERE / "backbone_model.cpp",
        HERE / "backbone_match.py",
        HERE / "directional_model.cpp",
        HERE / "directional_calibrate.py",
        HERE / "directional_panel.py",
        HERE / "directional_worker.py",
        HERE / "directional_native.py",
        HERE / "directional_verify.py",
        HERE / "directional_grade.py",
        HERE / "check_directional.py",
        HERE / "directional_study.py",
        HERE / "test_directional_model.py",
    ]
    info["sources"].update({str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in files})
    info.update(
        pre_run_bundle_sha256=digest(encode(info["sources"])),
        iso_amp_scale=ISO_AMP_SCALE,
        calibration_input_sha256=WATER_PIN,
        seed_base=SEED_BASE,
        shuffle_seed=SHUFFLE_SEED,
        n_shards=N_SHARDS,
    )
    return info


def run(folder):
    folder = Path(folder).resolve()
    require(not git("status", "--porcelain", "--untracked-files=all"), "dirty entry")
    folder.mkdir(parents=True, exist_ok=False)
    start = lock()
    save(folder / "source.json", encode(start))

    # 1. Build fresh balanced compact/extended panel (pure geometry + blind return_comfort only)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "directional_panel.py"), work, str(folder)],
            cwd=work, check=True,
        )
    print("anonymous panel", digest(checked(folder / "inputs.json.gz")), flush=True)

    # 2. Isolated blind worker process (only inputs.json.gz crosses boundary)
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run(
            [sys.executable, str(HERE / "directional_worker.py"), work,
             str(folder / "inputs.json.gz"), str(folder)],
            cwd=work, check=True,
        )
    print("sealed choices", digest(checked(folder / "choices.json.gz")), flush=True)

    # 3. Post-seal Measured Native-Fold Stability Diagnostic (strictly outside blind worker)
    from directional_native import run_native_diagnostic
    run_native_diagnostic(folder)
    print("native stability", digest(checked(folder / "native.json")), flush=True)

    # 4. Unblind, verify independently, and grade all preregistered Gates A-E
    from directional_grade import grade
    grade(folder)
    print("graded results", digest(checked(folder / "results.json")), flush=True)

    # 5. Independent SVD, eligibility, dual-checkpoint, native, and gate checker
    from check_directional import check
    save(folder / "verification.json", encode(check(folder)))
    require(not git("status", "--porcelain") and lock() == start, "dirty exit")
    print("verified", digest(checked(folder / "verification.json")), flush=True)


def audit(folder):
    folder = Path(folder).resolve()
    required = [
        "source.json", "inputs.json.gz", "labels.json.gz", "choices.json.gz",
        "native.json", "native_trajectories.json.gz",
        "graded.json.gz", "results.json", "verification.json",
    ] + [f"trajectories-{j}.json.gz" for j in range(N_SHARDS)]
    for name in required:
        p = folder / name
        require(p.exists(), f"missing {name}")
        checked(p)
    from check_directional import check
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

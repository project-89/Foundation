"""Locked study driver and standalone verifier for docs/audits/hydration-shell.

Usage:
  python3 Tools/hydration_study.py run <output_dir>     # Full clean-git run
  python3 Tools/hydration_study.py check <output_dir>   # Independent audit of existing artifacts
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_hydration import verify
from contact_panel import digest, encode, git, require
from hydration_calibrate import WATER_PIN
from hydration_grade import grade
from hydration_native import run_native_diagnostic
from hydration_panel import SEED_BASE, SHUFFLE_SEED, prepare
from hydration_worker import ALPHA_ALL, ALPHA_BB, N_SHARDS, run as run_worker
from return_study import manifest
from tip_archive import HERE, ROOT, checked, save

DOC = ROOT / "docs/audits/hydration-shell"


def lock():
    info = manifest()
    files = [
        DOC / "protocol.md",
        DOC / "PRIOR_ART.md",
        DOC / "axioms.txt",
        HERE / "HydrationShell.lean",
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
        HERE / "hydration_model.cpp",
        HERE / "hydration_calibrate.py",
        HERE / "hydration_panel.py",
        HERE / "hydration_worker.py",
        HERE / "hydration_native.py",
        HERE / "hydration_verify.py",
        HERE / "hydration_grade.py",
        HERE / "check_hydration.py",
        HERE / "hydration_study.py",
        HERE / "test_hydration_model.py",
    ]
    info["sources"].update({str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in files})
    info.update(
        pre_run_bundle_sha256=digest(encode(info["sources"])),
        alpha_bb=ALPHA_BB,
        alpha_all=ALPHA_ALL,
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

    with TemporaryDirectory(dir=folder) as td:
        prepare(Path(td), folder)
        # Run blind inference worker in an isolated subprocess receiving ONLY inputs.json.gz
        cmd = [
            sys.executable, "-B", str(HERE / "hydration_worker.py"),
            str(Path(td)), str(folder / "inputs.json.gz"), str(folder),
        ]
        subprocess.run(cmd, check=True)

    # Post-seal measured native diagnostic (strictly after choices.json.gz is sealed!)
    run_native_diagnostic(folder)
    # Unblind, verify via SciPy, and grade all gates
    grade(folder)
    # Standalone independent audit (saves verification.json once in driver, never clobbers on re-check)
    report = verify(folder)
    save(folder / "verification.json", encode(report))
    require(lock() == start, "source lock drift")
    require(not git("status", "--porcelain", "--untracked-files=all"), "dirty exit")


def main():
    mode = sys.argv[1]
    if mode == "lock":
        print(lock()["pre_run_bundle_sha256"])
        return
    folder = Path(sys.argv[2])
    if mode == "run":
        run(folder)
    elif mode == "check":
        verify(folder)
    else:
        raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()

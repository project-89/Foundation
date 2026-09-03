"""One bounded, source-pinned fixture check. Not a scientific experiment."""

from __future__ import annotations

import argparse
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

DIRECTORY = Path(__file__).resolve().parent
ROOT = DIRECTORY.parents[2]
sys.path.insert(0, str(DIRECTORY))

from checks import canonical, demand, run_checks

FILES = ("README.md", "protocol.json", "source_map.json", "bridge.py", "reference.py",
         "checks.py", "run_check.py", "experiment.json")
FROZEN_FIXTURES_COMMIT = "afecf7574a9fd3d37bb1d9d6a383162e9c5fcaff"


def git(*args: str) -> bytes:
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args],
                                   env=environment, stderr=subprocess.PIPE)


def check_sources(mapping: dict) -> dict[str, str]:
    demand(len(mapping["bindings"]) == 10, "incomplete source map")
    git("merge-base", "--is-ancestor", mapping["source_commit"], "HEAD")
    hashes = {}
    for entry in mapping["bindings"]:
        relative = Path(entry["path"])
        path = ROOT / relative
        demand(not relative.is_absolute() and ".." not in relative.parts and
               path.resolve().is_relative_to(ROOT) and not path.is_symlink(), "unsafe source path")
        data = path.read_bytes()
        digest = sha256(data).hexdigest()
        demand(digest == entry["sha256"], f"source drift: {relative}")
        demand(data == git("show", f"{mapping['source_commit']}:{relative.as_posix()}"),
               f"source base mismatch: {relative}")
        demand(data == git("show", f"HEAD:{relative.as_posix()}"), f"uncommitted source: {relative}")
        hashes[relative.as_posix()] = digest
    demand(len(hashes) == 10, "duplicate source bindings")
    return hashes


def implementation_hashes() -> dict[str, str]:
    hashes = {}
    for name in FILES:
        path = DIRECTORY / name
        data = path.read_bytes()
        demand(not path.is_symlink(), "linked implementation")
        demand(data == git("show", f"HEAD:{path.relative_to(ROOT).as_posix()}"),
               f"implementation must be committed: {name}")
        hashes[name] = sha256(data).hexdigest()
    return hashes


def bundle_identity(hashes: dict[str, str]) -> str:
    # The registration manifest binds this hash; exclude it to avoid self-reference.
    inventory = "".join(f"{hashes[name]}  {name}\n" for name in sorted(hashes)
                        if name != "experiment.json")
    return sha256(inventory.encode()).hexdigest()


def check_prospectivity() -> None:
    git("merge-base", "--is-ancestor", FROZEN_FIXTURES_COMMIT, "HEAD")
    demand(git("rev-parse", "HEAD").decode().strip() != FROZEN_FIXTURES_COMMIT,
           "implementation must postdate the fixture freeze")
    for name in ("protocol.json", "source_map.json"):
        path = DIRECTORY / name
        demand(path.read_bytes() == git("show", f"{FROZEN_FIXTURES_COMMIT}:{path.relative_to(ROOT)}"),
               f"frozen fixtures changed: {name}")
    absent_at_freeze = [str((DIRECTORY / name).relative_to(ROOT))
                        for name in ("bridge.py", "reference.py", "checks.py", "run_check.py")]
    demand(not git("ls-tree", FROZEN_FIXTURES_COMMIT, "--", *absent_at_freeze).strip(),
           "implementation already existed at fixture freeze")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--expected-bundle", required=True,
                        help="exact inventory SHA-256 frozen by the registration manifest")
    args = parser.parse_args()
    try:
        demand(not git("status", "--porcelain=v1", "--untracked-files=all").strip(),
               "check requires a clean committed source tree")
        if args.output is not None:
            output = (ROOT / args.output).resolve()
            allowed = (DIRECTORY / "results").resolve()
            demand(output.is_relative_to(allowed) and output != allowed, "output outside reserved results")
            demand(not output.exists(), "output already exists; do not overwrite or retry")
        source_map = json.loads((DIRECTORY / "source_map.json").read_text())
        protocol = json.loads((DIRECTORY / "protocol.json").read_text())
        head = git("rev-parse", "HEAD").decode().strip()
        tree = git("rev-parse", "HEAD^{tree}").decode().strip()
        implementation = implementation_hashes()
        demand(bundle_identity(implementation) == args.expected_bundle, "registered implementation drift")
        check_prospectivity()
        sources = check_sources(source_map)
        # The source identity negative is in-memory; it never edits the Lean lane.
        altered = deepcopy(source_map)
        altered["bindings"][0]["sha256"] = "0" * 64
        try:
            check_sources(altered)
        except RuntimeError:
            pass
        else:
            raise RuntimeError("source-identity hostile was accepted")
        result = run_checks(protocol)
        demand(check_sources(source_map) == sources and implementation_hashes() == implementation,
               "source changed during check")
        demand(git("rev-parse", "HEAD").decode().strip() == head, "HEAD changed during check")
        demand(not git("status", "--porcelain=v1", "--untracked-files=all").strip(),
               "tree changed during check")
        report = {
            "schema_version": 1, "protocol_id": protocol["protocol_id"],
            "status": "FINITE_UPDATE_FIXTURE_AGREEMENT", "tier": "engineering",
            "scientific_credit": False, "formal_python_refinement": False,
            "stochastic_execution": False, "learning_trial_ready": False,
            "candidate_commit": head, "candidate_tree": tree,
            "lean_source_commit": source_map["source_commit"], "source_sha256": sources,
            "fixture_freeze_commit": FROZEN_FIXTURES_COMMIT,
            "implementation_bundle_sha256": args.expected_bundle,
            "implementation_sha256": implementation,
            "python_version": sys.version,
            "python_executable_sha256": sha256(Path(sys.executable).read_bytes()).hexdigest(),
            "source_identity_negative": "rejected",
            "checks": result,
            "remaining_trial_gates": [
                "Independent exact-source software review and lawful source adoption/qualification",
                "Validated finite stochastic rates/scheduler and explicit numerical error contract",
                "Separately registered learning question, prospective inputs, matched controls and stop rule",
            ],
        }
        encoded = canonical(report)
        if args.output is not None:
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("xb") as stream:
                stream.write(encoded)
        sys.stdout.buffer.write(encoded)
        return 0
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "FINITE_UPDATE_CHECK_FAILED", "scientific_credit": False,
                          "learning_trial_ready": False, "error": str(exc)}, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

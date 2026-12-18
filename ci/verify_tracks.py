"""Ordinary change checks. Integration still requires the independent review gate."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
TRACKS = ("math", "governance", "living-mind")
VIEWS = ("generated/registry.yaml", "generated/bridge_audit.json", "generated/BRIDGE_AUDIT.md")
MATH_INPUTS = ("Foundation.lean", "lean-toolchain", "lakefile.toml", "lake-manifest.json",
               "AXIOM_ALLOWLIST.txt", "ci/check_math_views.py", *VIEWS)
# These exact outputs are checked by foundationctl render and the formal map
# builder. A routine proof handoff refreshes them without changing a runtime.
GOVERNANCE_VIEWS = (
    "generated/living_mind_status.md",
    "generated/living_mind_inventory.json",
    "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json",
    "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.tsv",
    "experiments/lm_core/reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md",
)
SHARED_CONTROLS = ("researchctl", "foundationctl", "governancectl", "foundation-hermes-adapter",
                   "ci/review_gate.py", "ci/review_smoke.py")
SHARED_AREAS = ("experiments/lm_core/command_center/", "experiments/lm_core/reconciliation/",
                "experiments/lm_core/tests/test_review_gate", "program/living_mind/", "generated/living_mind_")
PYTHON = sys.executable


def select(paths):
    selected = set()
    for path in paths:
        if path == "Tools/OpaqueDefinitionAudit.lean":
            selected.update(("math", "living-mind"))
        elif path in MATH_INPUTS or path.startswith(("Foundation/", "Tools/")):
            selected.add("math")
        elif path in GOVERNANCE_VIEWS:
            selected.add("governance")
        elif path in SHARED_CONTROLS or path.startswith(SHARED_AREAS):
            selected.update(("governance", "living-mind"))
        elif path.startswith(("program/", "tests/", "generated/program_", "docs/referee_transcripts/")):
            selected.add("governance")
        elif path.startswith(("experiments/", "certs/")) or path == "docs/research/LIVING_MIND.md":
            selected.add("living-mind")
        else:
            # Shared CI, new top-level areas and unknown files fail towards more checks.
            return list(TRACKS)
    return [name for name in TRACKS if name in selected] or list(TRACKS)


def changed_paths(base, repo=ROOT):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=repo)

    revision = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip().decode()
    # Treat a rename as deletion plus addition, including across track boundaries.
    names = git("diff", "--name-only", "-z", "--no-renames", revision + "...HEAD", "--")
    names += git("diff", "--name-only", "-z", "--no-renames", "HEAD", "--")
    names += git("ls-files", "-z", "--others", "--exclude-standard")
    return {os.fsdecode(path) for path in names.split(b"\0") if path}


def commands(track, *, native=False):
    if track == "math":
        # Refresh a warm native executable through Lake before using it. A
        # checkout with only oleans can run the same source without C builds.
        return [
            ("git", "ls-files", "--error-unmatch", "--", *VIEWS),
            (PYTHON, "-I", "-S", "ci/lean_cache.py", "verify"),
            ("lake", "--no-cache", "build"),
            ("lake", "env", "lean", "Tools/OpaqueDefinitionAudit.lean"),
            *([("lake", "--no-cache", "build", "gen_views")] if native else []),
            ("lake", "env", PYTHON, "-I", "-S", "ci/check_math_views.py",
             *(["--native"] if native else [])),
        ]
    if track == "governance":
        return [
            (PYTHON, "-m", "unittest", "experiments.lm_core.tests.test_review_gate"),
            ("./foundationctl", "check", "--strict"),
            ("./foundationctl", "render", "--check"),
            ("./researchctl", "hypotheses", "--check", "--json"),
            ("./researchctl", "backlog", "check", "--json"),
            (PYTHON, "-I", "-B", "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py", "--check"),
            (PYTHON, "-m", "unittest", "discover", "-s", "tests", "-p", "test_foundationctl*.py"),
        ]
    if track == "living-mind":
        return [
            ("experiments/lm_core/run_exact_python.sh", "-c", "pass"),
            (PYTHON, "experiments/lm_core/render_status.py", "--check"),
            (PYTHON, "ci/run_living_mind_unittest.py", "discover", "-s", "experiments/lm_core/tests", "-p", "test_*.py"),
            *((PYTHON, "certs/" + script) for script in (
                "n2_strict_minima/test_checker.py", "R0_value/r0_cert.py", "clr_repulsion/repel_cert.py",
                "alpha_readout/alpha_cert.py", "noise_band/noise_band_cert.py", "bessel_ratios/bessel_ratios_cert.py",
                "lt03_decalibration/decalibration_cert.py", "annealed_extinction/annealed_extinction_cert.py",
                "binding_verdict/verdict_record_cert.py", "edge_memory_instrument/instrument_cert.py",
                "edge_verdicts/verdict_record_cert.py",
            )),
        ]
    raise ValueError(track)


def run(track):
    start = time.monotonic()
    native = track == "math" and (ROOT / ".lake/build/bin/gen_views").is_file()
    for argv in commands(track, native=native):
        print(f"[{track}] {' '.join(argv)}", flush=True)
        before = time.monotonic()
        subprocess.run(argv, check=True, cwd=ROOT, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        print(f"[{track}] {time.monotonic() - before:.1f}s", flush=True)
    print(f"{track} checks passed in {time.monotonic() - start:.1f}s. No certification issued.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--track", choices=TRACKS)
    source.add_argument("--base", help="Compare with the merge base, including local changes")
    parser.add_argument("--plan", action="store_true", help="Print selected tracks as JSON without running them")
    args = parser.parse_args()
    tracks = [args.track] if args.track else select(changed_paths(args.base))
    if args.plan:
        print(json.dumps(tracks))
        return
    for track in tracks:
        run(track)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(f"Verification stopped: {exc}")

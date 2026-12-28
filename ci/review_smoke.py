"""Cheap certification prerequisites. No Lean build, review lock or fuse."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MEASUREMENT = ROOT / "experiments/lm_core/reconciliation/control_plane_measurement"


def discover() -> list[unittest.TestCase]:
    """Use the positive gate's discovery, timing ID policy and historical census."""
    sys.path[:0] = [str(ROOT / "ci"), str(MEASUREMENT), str(ROOT)]
    import measure_foundation_tests as recorder
    import run_living_mind_unittest as living

    loader = unittest.TestLoader()
    foundation = loader.discover(str(ROOT / "tests"), pattern="test_foundationctl*.py")
    if loader.errors:
        raise RuntimeError("\n".join(loader.errors))
    cases = list(recorder.iter_tests(foundation))
    baseline, _ = recorder.baseline_manifest(ROOT)
    check_ids(recorder, "foundation", [test.id() for test in cases], baseline)

    ordinary = list(recorder.iter_tests(living._ordinary_suite()))
    if unittest.defaultTestLoader.errors:
        raise RuntimeError("\n".join(unittest.defaultTestLoader.errors))
    check_ids(recorder, "living-mind", [test.id() for test in ordinary])
    return cases + ordinary


def check_ids(recorder, suite, ids, baseline=None):
    if not ids:
        raise RuntimeError(f"{suite} discovery returned no tests")
    duplicates = [name for name, count in Counter(ids).items() if count > 1]
    if duplicates:
        raise RuntimeError(f"{suite} duplicate test IDs: {duplicates[:5]}")
    unsafe = [name for name in ids if not recorder._safe_test_id(name, suite)]
    if unsafe:
        raise RuntimeError(f"{suite} timing recorder cannot register: {unsafe[:5]}")
    if baseline is not None:
        relation = recorder.reconcile_foundation_manifest(ids, baseline)
        if not relation["compatible"]:
            missing = sorted(set(baseline) - set(ids))
            raise RuntimeError(f"Foundation baseline missing or reordered, missing IDs: {missing[:5]}")
    print(f"{suite}: {len(ids)} unique recordable tests", flush=True)


def check_environment() -> None:
    # The publisher's temporary Git repositories need at least the fixed part
    # of its disk reserve. This cannot predict the final corpus or cache size.
    with tempfile.TemporaryDirectory(prefix="foundation-readiness-") as scratch:
        if shutil.disk_usage(scratch).free <= 2 * 1024**3:
            raise RuntimeError("publisher reserve requires over 2 GiB free on the temporary volume")
        probe = Path(scratch) / "manifest"
        probe.touch(mode=0o444)
        if probe.stat().st_mode & 0o777 != 0o444:
            raise RuntimeError("temporary files cannot retain mode 0444, check umask and filesystem")
    # The pinned wrapper checks the actual executable digest, Python and NumPy.
    subprocess.run(
        [str(ROOT / "experiments/lm_core/run_exact_python.sh"), "-c", "pass"],
        cwd=ROOT, check=True,
    )


# Reuse the real assertions rather than duplicating their custody rules.
FAST = (
    "test_lean_cache.LeanCacheTests.test_default_and_forensic_workflows_are_separate",
    "test_u1_body.U1FormulaAdapterTests.test_formal_binding_resolves_exact_bytes",
    "test_formal_candidate.FormalCheckerOwnershipTests.test_bounded_run_stops_diagnostic_flood",
    "test_foundationctl.ProgramValidationTests.test_living_mind_source_object_requires_exact_committed_blob",
)
OWNER = (
    "test_foundationctl.ProgramValidationTests.test_real_frozen_release_bus_replays_all_cutover_and_42_reservations",
    "test_foundationctl.NegativeProbeTests.test_only_the_intended_rejection_and_clean_restoration_pass",
    "test_control_plane_measurement.ControlPlaneMeasurementTests.test_timeout_returns_124_and_cleans_root",
    "test_control_plane_measurement.ControlPlaneMeasurementTests.test_timeout_kills_setsid_descendant_holding_pipe",
)


def selected(cases: list[unittest.TestCase], quick: bool) -> unittest.TestSuite:
    by_id = {case.id(): case for case in cases}
    names = FAST if quick else FAST + OWNER
    missing = set(names) - by_id.keys()
    if missing:
        raise RuntimeError(f"missing readiness tests: {sorted(missing)}")
    suite = unittest.TestSuite(by_id[name] for name in names)
    audits = [
        case for case in cases
        if case.id().split(".")[0].endswith("_opaque_audit")
        or case.id().startswith("test_opaque_definition_audit.")
    ]
    if not audits:
        raise RuntimeError("no Lean source custody tests discovered")
    suite.addTests(audits)
    return suite


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="only the checks repeated at launch")
    args = parser.parse_args()
    check_environment()
    suite = selected(discover(), args.quick)
    result = unittest.TextTestRunner(failfast=True).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Review smoke check failed: {error}")

#!/usr/bin/env python3
"""Run result-publisher tests only under the authenticated research runtime."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]
EXACT_RUNTIME_RELATIVE_PYTHON = Path(
    "foundation-coordination-v1/research-runtime-v1/toolchains/"
    "cpython-3.12.11/bin/python3.12"
)
EXACT_RUNTIME_SHA256 = (
    "7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2"
)
PUBLISHER_TEST_MODULES = (
    "experiments.lm_core.tests.test_scientific_result_publisher",
    "experiments.lm_core.tests.test_cue_v14_publisher_binding",
)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _git_common_dir() -> Path | None:
    completed = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if completed.returncode != 0 or not completed.stdout.strip():
        return None
    return Path(completed.stdout.strip()).resolve()


def _authenticated_runtime() -> bool:
    if (
        sys.version_info[:3] != (3, 12, 11)
        or sys.flags.isolated != 1
        or sys.flags.no_user_site != 1
        or sys.flags.dont_write_bytecode != 1
    ):
        return False
    common_dir = _git_common_dir()
    if common_dir is None:
        return False
    expected = common_dir / EXACT_RUNTIME_RELATIVE_PYTHON
    try:
        executable = Path(sys.executable).resolve(strict=True)
        return (
            executable == expected.resolve(strict=True)
            and _sha256_file(expected) == EXACT_RUNTIME_SHA256
        )
    except OSError:
        return False


def _iter_tests(suite: unittest.TestSuite):
    for value in suite:
        if isinstance(value, unittest.TestSuite):
            yield from _iter_tests(value)
        else:
            yield value


def _publisher_suite() -> unittest.TestSuite:
    if not PUBLISHER_TEST_MODULES or len(set(PUBLISHER_TEST_MODULES)) != len(PUBLISHER_TEST_MODULES):
        raise RuntimeError("exact publisher module configuration is empty or duplicated")
    suite = unittest.TestSuite()
    seen_ids: set[str] = set()
    for module in PUBLISHER_TEST_MODULES:
        loaded = unittest.defaultTestLoader.loadTestsFromName(module)
        cases = list(_iter_tests(loaded))
        if not cases:
            raise RuntimeError(f"no publisher tests discovered for {module}")
        for case in cases:
            test_id = case.id()
            # A loader _FailedTest is not coverage of the requested module.
            if case.__class__.__module__ != module or not test_id.startswith(module + "."):
                raise RuntimeError(f"unexpected or failed-loader publisher test: {test_id}")
            if test_id in seen_ids:
                raise RuntimeError(f"duplicate publisher test id: {test_id}")
            seen_ids.add(test_id)
        suite.addTests(cases)
    return suite


def main(argv: list[str]) -> int:
    if argv:
        raise SystemExit("run_exact_publisher_unittest.py takes no arguments")
    if not _authenticated_runtime():
        print(
            "FAIL: publisher tests require Foundation's authenticated isolated "
            "CPython 3.12.11 wrapper",
            file=sys.stderr,
        )
        return 42
    sys.path.insert(0, str(REPO_ROOT))
    try:
        suite = _publisher_suite()
    except RuntimeError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 42
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

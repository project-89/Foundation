#!/usr/bin/env python3
"""Run ordinary Living Mind tests while delegating sealed publisher tests.

The result-publisher tests exercise a production runtime boundary that accepts
only Foundation's authenticated, isolated CPython.  They are represented in
this ordinary suite by the small proxy in
``test_scientific_result_publisher_runtime``; that single proxy launches both
protected modules through the exact runtime wrapper.
"""

from __future__ import annotations

from pathlib import Path
import sys
from typing import Iterable
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]
TEST_DIRECTORY = REPO_ROOT / "experiments/lm_core/tests"
EXACT_RUNTIME_MODULES = (
    "test_scientific_result_publisher",
    "test_cue_v14_publisher_binding",
)
EXACT_RUNTIME_PROXY = (
    "test_scientific_result_publisher_runtime."
    "ScientificResultPublisherRuntimeTests.test_exact_publisher_suite"
)
DISCOVERY_ARGV = [
    "discover",
    "-s",
    "experiments/lm_core/tests",
    "-p",
    "test_*.py",
]


def _iter_tests(suite: unittest.TestSuite) -> Iterable[unittest.TestCase]:
    for value in suite:
        if isinstance(value, unittest.TestSuite):
            yield from _iter_tests(value)
        else:
            yield value


def _ordinary_suite() -> unittest.TestSuite:
    if not EXACT_RUNTIME_MODULES or len(set(EXACT_RUNTIME_MODULES)) != len(EXACT_RUNTIME_MODULES):
        raise RuntimeError("exact publisher module configuration is empty or duplicated")
    for path in (TEST_DIRECTORY, REPO_ROOT):
        path_text = str(path)
        if path_text not in sys.path:
            sys.path.insert(0, path_text)
    discovered_modules = [
        path.stem for path in sorted(TEST_DIRECTORY.glob("test_*.py"))
    ]
    for module in EXACT_RUNTIME_MODULES:
        if discovered_modules.count(module) != 1:
            raise RuntimeError(f"exact publisher test module is missing or duplicated: {module}")
    ordinary_modules = [
        module for module in discovered_modules if module not in EXACT_RUNTIME_MODULES
    ]
    ordinary = unittest.defaultTestLoader.loadTestsFromNames(ordinary_modules)
    protected_names = set(EXACT_RUNTIME_MODULES) | {
        f"experiments.lm_core.tests.{module}" for module in EXACT_RUNTIME_MODULES
    }
    proxy_count = 0
    for test in _iter_tests(ordinary):
        if test.__class__.__module__ in protected_names:
            raise RuntimeError("exact result-publisher tests entered ambient suite")
        if test.id() == EXACT_RUNTIME_PROXY:
            proxy_count += 1
    if proxy_count != 1:
        raise RuntimeError("exact result-publisher runtime proxy is not unique")
    return ordinary


def main(argv: list[str]) -> int:
    if argv != DISCOVERY_ARGV:
        raise SystemExit(
            "usage: run_living_mind_unittest.py discover "
            "-s experiments/lm_core/tests -p test_*.py"
        )
    result = unittest.TextTestRunner(verbosity=1).run(_ordinary_suite())
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

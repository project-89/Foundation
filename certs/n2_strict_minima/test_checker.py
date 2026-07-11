#!/usr/bin/env python3
"""Deterministic exact-rational and countermodel tests for schema v1."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIXTURES = ROOT / "experiments" / "n2_strict_minima" / "fixtures"
sys.path.insert(0, str(HERE))

import check  # noqa: E402


def pointer_parent(value: Any, pointer: str) -> tuple[Any, str]:
    if not pointer.startswith("/"):
        raise ValueError(f"invalid JSON pointer {pointer!r}")
    parts = [part.replace("~1", "/").replace("~0", "~") for part in pointer[1:].split("/")]
    parent = value
    for part in parts[:-1]:
        parent = parent[int(part)] if isinstance(parent, list) else parent[part]
    return parent, parts[-1]


def apply_operations(value: dict[str, Any], operations: list[dict[str, Any]]) -> dict[str, Any]:
    result = copy.deepcopy(value)
    for operation in operations:
        op = operation["op"]
        if op == "set":
            parent, key = pointer_parent(result, operation["path"])
            if isinstance(parent, list):
                parent[int(key)] = operation["value"]
            else:
                parent[key] = operation["value"]
        elif op == "delete":
            parent, key = pointer_parent(result, operation["path"])
            if isinstance(parent, list):
                del parent[int(key)]
            else:
                del parent[key]
        elif op == "copy_append":
            source_parent, source_key = pointer_parent(result, operation["from"])
            source = source_parent[int(source_key)] if isinstance(source_parent, list) else source_parent[source_key]
            target_parent, target_key = pointer_parent(result, operation["path"])
            target = target_parent[int(target_key)] if isinstance(target_parent, list) else target_parent[target_key]
            if not isinstance(target, list):
                raise ValueError("copy_append target must be an array")
            target.append(copy.deepcopy(source))
        else:
            raise ValueError(f"unknown mutation operation {op!r}")
    return result


class CheckerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.valid = check.load_json_strict(FIXTURES / "valid_synthetic.json")

    def test_valid_synthetic_witness(self) -> None:
        report = check.verify_certificate(copy.deepcopy(self.valid))
        self.assertEqual(report["root_count"], 1)
        self.assertEqual(report["scope"], "synthetic-checker-self-test")

    def test_rounded_down_sqrt_regression(self) -> None:
        rounded_down = "0.014142135623730950488016887242"
        self.assertLess(check.q(rounded_down) ** 2, check.q(1) / 5000)
        value = copy.deepcopy(self.valid)
        value["roots"][0]["decoder"]["nearest_distance_upper"] = rounded_down
        value["roots"][0]["decoder"]["certified_margin"] = (
            "0.585857864376269049511983112758"
        )
        with self.assertRaisesRegex(
            check.CertificateError, "nearest-distance upper bound is below"
        ):
            check.verify_certificate(value)

    def test_frozen_spec_drift_and_oversize_decimal_reject(self) -> None:
        drifted = copy.deepcopy(check.SYNTHETIC_CONFIG_SPEC)
        drifted["free_hessian"][0][0] = "3"
        with self.assertRaisesRegex(RuntimeError, "Hessian drifts"):
            check.verify_frozen_spec_consistency(
                drifted, check.SYNTHETIC_ENERGY_SPEC, check.SYNTHETIC_ANALYTIC_SPEC
            )
        with self.assertRaisesRegex(check.CertificateError, "exceeds 256 characters"):
            check.rational("1." + "0" * 300, "$.oversize")

    def test_mutation_fixtures_reject(self) -> None:
        fixtures = sorted(FIXTURES.glob("reject_*.json"))
        self.assertGreaterEqual(len(fixtures), 10)
        for path in fixtures:
            with self.subTest(path=path.name):
                fixture = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(fixture["schema"], "foundation.n2-strict-minimum-mutation/v1")
                mutated = apply_operations(self.valid, fixture["operations"])
                with self.assertRaises(check.CertificateError) as caught:
                    check.verify_certificate(mutated)
                self.assertIn(fixture["expect_error"], str(caught.exception))

    def test_executable_countermodels(self) -> None:
        fixtures = sorted(FIXTURES.glob("countermodel_*.json"))
        self.assertEqual(len(fixtures), 3)
        reports = {}
        for path in fixtures:
            with self.subTest(path=path.name):
                artifact = check.load_json_strict(path)
                report = check.verify_countermodel(artifact)
                reports[report["id"]] = report
        self.assertLess(int(reports["saddle-quadratic"]["curvature"]), 0)
        self.assertEqual(reports["unanchored-gauge"]["curvature"], "0")
        self.assertEqual(reports["curved-low-path"]["sampled_chord_energy"], "10")
        self.assertEqual(reports["curved-low-path"]["continuous_path_upper"], "1")

    def test_full_n1_scope_fails_closed(self) -> None:
        value = copy.deepcopy(self.valid)
        value["scope"] = "full-n1-continuation"
        with self.assertRaisesRegex(check.CertificateError, "rejects full-torus"):
            check.verify_certificate(value)


if __name__ == "__main__":
    unittest.main(verbosity=2)

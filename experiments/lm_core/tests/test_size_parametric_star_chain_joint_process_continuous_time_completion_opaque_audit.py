"""Phase 45 hostile regressions for the direct continuous-time opaque seal."""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.json"
)
PHASE43_MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_clr_joint_process_opaque_audit.json"
)
PHASE44_MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_joint_process_absorption_opaque_audit.json"
)
LOADER = importlib.machinery.SourceFileLoader(
    "phase45_continuous_time_opaque_definition_audit_test",
    str(ROOT / "experiments/lm_core/reconciliation/opaque_definition_audit.py"),
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
AUDIT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(AUDIT)


ASYMPTOTIC_NAMESPACE = (
    "Foundation.Rung0."
    "SizeParametricStarChainJointAdaptiveProcessAsymptotics"
)
RATE_NAMESPACE = "Foundation.Rung0.FinitePushedRateJumpProcess"
CLOCK_NAMESPACE = "Foundation.Rung0.FinitePushedRateJumpProcessClock"
JOINT_NAMESPACE = (
    "Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess"
)
DIRECT_NAMESPACE = (
    "Foundation.Rung0."
    "SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption"
)
COMPLETION_NAMESPACE = (
    "Foundation.Rung0."
    "SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion"
)

SCIENCE_SCOPES = {
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessAsymptotics",
        ASYMPTOTIC_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate.FinitePushedRateJumpProcess",
        RATE_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock",
        CLOCK_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessContinuousTime",
        JOINT_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption",
        DIRECT_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion",
        COMPLETION_NAMESPACE,
    ),
}

SOURCE_COUNTS = {
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessAsymptotics.lean": 76,
    "Foundation/Rung0_Substrate/FinitePushedRateJumpProcess.lean": 15,
    "Foundation/Rung0_Substrate/FinitePushedRateJumpProcessClock.lean": 64,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessContinuousTime.lean": 21,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption.lean": 68,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion.lean": 71,
}

EXTERNAL_OWNER_PATHS = {
    "Foundation/Meta.lean",
    "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
    "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
    "Foundation/Rung0_Substrate/DyadicKuramotoLocalCharacteristics.lean",
    "Foundation/Rung0_Substrate/FiniteBlockAbsorption.lean",
    "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
    "Foundation/Rung0_Substrate/FiniteOscillatorFluctuationTheorem.lean",
    "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation/Rung0_Substrate/FiniteRecordBudgetAdaptiveProcess.lean",
    "Foundation/Rung0_Substrate/InfiniteClockedMarkovProcess.lean",
    "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcess.lean",
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessAbsorption.lean",
    "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
    "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
    "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean",
}

CRITICAL_ROLES = {
    f"{RATE_NAMESPACE}.RateSystem": "primitive_data",
    f"{ASYMPTOTIC_NAMESPACE}.adaptedPhaseAtomMinorant": "derived_quantity",
    f"{ASYMPTOTIC_NAMESPACE}.SourceAligned": "guard_predicate",
    f"{ASYMPTOTIC_NAMESPACE}.alignedSuccessor": "derived_phase_action",
    f"{ASYMPTOTIC_NAMESPACE}.linearActualFieldAbsorptionCertificate":
        "derived_quantity",
    f"{JOINT_NAMESPACE}.directJointRateSystem": "selection_premise",
    f"{DIRECT_NAMESPACE}.GenuineCompletionRoute": "derived_phase_action",
    f"{DIRECT_NAMESPACE}.directActualFieldAbsorptionCertificate":
        "derived_quantity",
    f"{CLOCK_NAMESPACE}.Nonexplosive": "derived_quantity",
    f"{COMPLETION_NAMESPACE}.directPhysicalCompletionTime":
        "derived_quantity",
    f"{COMPLETION_NAMESPACE}.sizeParametricStarChain_continuousTimeCompletion_capstone":
        "theorem_conclusion",
    f"{COMPLETION_NAMESPACE}.node_sizeParametricStarChain_continuousTimeCompletion_capstone":
        "documentary_metadata",
}

GLOBAL_ATOM_FLOOR = f"{JOINT_NAMESPACE}.phaseAtomFloor"
OLD_PADDED_ROUTE = f"{JOINT_NAMESPACE}.CompletionRoute"
OLD_PADDED_WITNESS = f"{JOINT_NAMESPACE}.fullCompletionBlock_witness"
OLD_PADDED_CERTIFICATE = f"{JOINT_NAMESPACE}.actualFieldAbsorptionCertificate"


def declaration_index(
    manifest: dict[str, object],
) -> dict[str, tuple[str, dict[str, object]]]:
    return {
        declaration["name"]: (card["role"], declaration)
        for card in manifest["cards"]
        for declaration in card["declarations"]
    }


def dependencies(declaration: dict[str, object]) -> set[str]:
    return set(declaration["expected_audited_dependencies"]) | set(
        declaration["expected_external_foundation_dependencies"]
    )


def assert_phase45_policy(
    test: unittest.TestCase, manifest: dict[str, object]
) -> None:
    test.assertEqual(
        manifest["audit_id"],
        "OSR-SIZE-PARAMETRIC-STAR-CHAIN-JOINT-PROCESS-"
        "CONTINUOUS-TIME-COMPLETION-OPAQUE-AUDIT-V1",
    )
    test.assertIn(manifest["status"], {"provisional", "sealed"})
    test.assertEqual(manifest["fresh_build_target"], "Foundation")
    test.assertFalse(
        any(card["role"] == "runtime_receipt" for card in manifest["cards"])
    )

    scopes = {
        (scope["module"], scope["namespace"]): scope
        for scope in manifest["scopes"]
    }
    test.assertEqual(set(scopes) - {("Foundation", "Foundation")}, SCIENCE_SCOPES)
    test.assertEqual(scopes[("Foundation", "Foundation")]["exemptions"], [])

    indexed = declaration_index(manifest)
    for name, expected_role in CRITICAL_ROLES.items():
        test.assertEqual(indexed[name][0], expected_role, name)

    for name, (_role, declaration) in indexed.items():
        deps = dependencies(declaration)
        if name.startswith(RATE_NAMESPACE + ".") or name.startswith(
            CLOCK_NAMESPACE + "."
        ):
            test.assertFalse(
                any(
                    dependency.startswith(
                        "Foundation.Rung0.SizeParametricStarChain"
                    )
                    for dependency in deps
                ),
                name,
            )
        if name.startswith(ASYMPTOTIC_NAMESPACE + ".") or name.startswith(
            DIRECT_NAMESPACE + "."
        ):
            test.assertNotIn(GLOBAL_ATOM_FLOOR, deps, name)

    if manifest["status"] != "sealed":
        return

    direct_certificate = indexed[
        f"{DIRECT_NAMESPACE}.directActualFieldAbsorptionCertificate"
    ][1]
    for required in {
        f"{DIRECT_NAMESPACE}.directFullCompletionBlock_witness",
        f"{DIRECT_NAMESPACE}.actualFieldAdapted_directJumpRow_closed",
    }:
        test.assertIn(required, direct_certificate["required_dependencies"])
    for forbidden in {
        OLD_PADDED_ROUTE,
        OLD_PADDED_WITNESS,
        OLD_PADDED_CERTIFICATE,
    }:
        test.assertIn(forbidden, direct_certificate["forbidden_dependencies"])

    capstone = indexed[
        f"{COMPLETION_NAMESPACE}.sizeParametricStarChain_continuousTimeCompletion_capstone"
    ][1]
    for required in {
        f"{COMPLETION_NAMESPACE}.directSeededJumpMeasure_isProbability",
        f"{COMPLETION_NAMESPACE}.directSeededJumpMeasure_map_skeleton",
        f"{COMPLETION_NAMESPACE}.directActiveHolding_rectangle_factorization",
        f"{COMPLETION_NAMESPACE}.directPhysical_nonexplosive_ae",
        f"{COMPLETION_NAMESPACE}.directPhysicalCompletionTime_expectation_exp_quadratic_le",
        f"{COMPLETION_NAMESPACE}.directPhysicalCompletion_terminal_recovery_ae",
    }:
        test.assertIn(required, capstone["required_dependencies"])


class Phase45ContinuousTimeOpaqueAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = AUDIT.read_canonical_json(MANIFEST_PATH)

    def test_manifest_has_exact_static_custody_and_authored_inventory(self) -> None:
        manifest = AUDIT.validate_manifest_shape(copy.deepcopy(self.manifest))
        AUDIT.verify_source_bindings(ROOT, manifest)
        inventory = AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(inventory[("Foundation", "Foundation")], [])
        self.assertEqual(sum(len(names) for names in inventory.values()), 315)
        by_path = {
            scope["source_path"]: len(
                inventory[(scope["module"], scope["namespace"])]
            )
            for scope in manifest["scopes"]
            if scope["module"] != "Foundation"
        }
        self.assertEqual(by_path, SOURCE_COUNTS)
        kinds = {
            declaration["kind"]
            for card in manifest["cards"]
            for declaration in card["declarations"]
        }
        self.assertEqual(
            kinds,
            {"abbrev", "def", "instance", "structure", "theorem"},
        )
        self.assertEqual(
            sum(
                declaration["kind"] == "theorem"
                for card in manifest["cards"]
                for declaration in card["declarations"]
            ),
            239,
        )
        assert_phase45_policy(self, manifest)

    def test_historical_umbrella_custody_is_rebound_exactly(self) -> None:
        expected = {
            "bytes": 11336,
            "git_blob_oid": "adbd5604aab6cd98e1cbb4ca16a49b71e6b9664a",
            "path": "Foundation.lean",
            "sha256":
                "909d0b9e77571d83a3ba564ad31641a47e9ab329af61ac822c20e5ea76eeb15a",
        }
        for path in (PHASE43_MANIFEST_PATH, PHASE44_MANIFEST_PATH):
            manifest = AUDIT.read_canonical_json(path)
            binding = next(
                row for row in manifest["source_bindings"]
                if row["path"] == "Foundation.lean"
            )
            self.assertEqual(binding, expected)
            AUDIT.verify_source_bindings(ROOT, manifest)

    def test_exact_external_owner_custody_after_seal(self) -> None:
        if self.manifest["status"] != "sealed":
            self.skipTest("compiled dependency census is intentionally pending")
        science_paths = {
            scope["source_path"]
            for scope in self.manifest["scopes"]
            if scope["module"] != "Foundation"
        }
        expected_load_bearing = EXTERNAL_OWNER_PATHS | science_paths | {
            "Foundation.lean",
            "experiments/lm_core/formalization/"
            "PHASE45_SIZE_PARAMETRIC_STAR_CHAIN_JOINT_PROCESS_"
            "CONTINUOUS_TIME_COMPLETION_OPAQUE_AUDIT_2026-08-31.md",
            "experiments/lm_core/tests/"
            "test_size_parametric_star_chain_joint_process_"
            "continuous_time_completion_opaque_audit.py",
        }
        self.assertEqual(
            self.manifest["load_bearing_source_paths"],
            sorted(expected_load_bearing),
        )

    def test_hostile_runtime_reclassification_fails(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        target = (
            f"{COMPLETION_NAMESPACE}."
            "sizeParametricStarChain_continuousTimeCompletion_capstone"
        )
        for card in hostile["cards"]:
            if any(row["name"] == target for row in card["declarations"]):
                card["role"] = "runtime_receipt"
                break
        with self.assertRaises(AssertionError):
            assert_phase45_policy(self, hostile)

    def test_good_minorant_is_not_the_global_raw_atom_floor(self) -> None:
        source = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessAsymptotics.lean"
        ).read_text(encoding="utf-8")
        stripped = AUDIT._strip_lean_comments_and_strings(
            source, "Phase45 asymptotics source"
        )
        self.assertNotIn("phaseAtomFloor", stripped)
        self.assertRegex(
            stripped,
            r"theorem\s+adaptedPhaseAtomMinorant_le_phaseRow[\s\S]*?ActualFieldAdapted",
        )

    def test_direct_route_has_no_active_self_padding(self) -> None:
        source = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption.lean"
        ).read_text(encoding="utf-8")
        stripped = AUDIT._strip_lean_comments_and_strings(
            source, "Phase45 direct absorption source"
        )
        self.assertNotRegex(stripped, r"\bCompletionRoute\b")
        route_match = re.search(
            r"structure\s+GenuineCompletionRoute[\s\S]*?"
            r"noncomputable\s+def\s+genuineCompletionRoute",
            stripped,
        )
        self.assertIsNotNone(route_match)
        assert route_match is not None
        self.assertIn("(phaseConfigurationGraph m).Adj", route_match.group(0))
        self.assertRegex(stripped, r"hsourceActive\s+hmove\.ne\.symm")

    def test_named_growth_constants_are_budget_independent(self) -> None:
        paths = [
            ROOT / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessAsymptotics.lean",
            ROOT / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption.lean",
            ROOT / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion.lean",
        ]
        stripped = "\n".join(
            AUDIT._strip_lean_comments_and_strings(
                path.read_text(encoding="utf-8"), path.as_posix()
            )
            for path in paths
        )
        for name in {
            "adaptedAtomExponentConstant",
            "completionQuadraticExponentConstant",
            "directCompletionQuadraticExponentConstant",
            "physicalHoldingExponentConstant",
            "physicalCompletionQuadraticExponentConstant",
        }:
            match = re.search(
                rf"(?:noncomputable\s+)?def\s+{name}\s*([^:]*)\s*:",
                stripped,
            )
            self.assertIsNotNone(match, name)
            assert match is not None
            self.assertNotIn("m", match.group(1), name)

    def test_stopped_hold_and_completion_boundary_are_explicit(self) -> None:
        clock_source = (
            ROOT
            / "Foundation/Rung0_Substrate/FinitePushedRateJumpProcessClock.lean"
        ).read_text(encoding="utf-8")
        completion_source = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion.lean"
        ).read_text(encoding="utf-8")
        clock = AUDIT._strip_lean_comments_and_strings(
            clock_source, "Phase45 clock source"
        )
        completion = AUDIT._strip_lean_comments_and_strings(
            completion_source, "Phase45 completion source"
        )
        self.assertRegex(
            clock,
            r"def\s+physicalHolding[\s\S]*?if[\s\S]*?stopped[\s\S]*?∞",
        )
        self.assertRegex(
            completion,
            r"def\s+directPhysicalCompletionSummand[\s\S]*?"
            r"directCompletionIndicator",
        )
        self.assertIn("directActiveHolding_rectangle_factorization", completion)
        self.assertIn("zeroBudget_completion_exact_ae", completion)

    def test_no_semantic_report_or_runtime_receipt_is_committed(self) -> None:
        reconciliation = MANIFEST_PATH.parent
        self.assertEqual(
            list(
                reconciliation.glob(
                    "*continuous_time_completion*semantic_report*.json"
                )
            ),
            [],
        )
        self.assertFalse(
            any(card["role"] == "runtime_receipt" for card in self.manifest["cards"])
        )


if __name__ == "__main__":
    unittest.main()

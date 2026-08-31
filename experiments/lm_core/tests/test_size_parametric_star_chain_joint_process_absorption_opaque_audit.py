"""Phase 44 hostile regressions for the finite-block absorption opaque seal."""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_joint_process_absorption_opaque_audit.json"
)
LOADER = importlib.machinery.SourceFileLoader(
    "phase44_absorption_opaque_definition_audit_test",
    str(ROOT / "experiments/lm_core/reconciliation/opaque_definition_audit.py"),
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
AUDIT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(AUDIT)


GENERIC_NAMESPACE = "Foundation.Rung0.FiniteBlockAbsorption"
SIZE_NAMESPACE = "Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess"

SCIENCE_SCOPES = {
    (
        "Foundation.Rung0_Substrate.FiniteBlockAbsorption",
        GENERIC_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessAbsorption",
        SIZE_NAMESPACE,
    ),
}

# This map is deliberately exact: adding a direct Foundation owner requires a
# reviewed source-custody update, not merely a new dependency string.
EXTERNAL_OWNER_PREFIXES = {
    "Foundation.Meta.": "Foundation/Meta.lean",
    "Foundation.Rung0.CLRCouplingFieldDynamics.":
        "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
    "Foundation.Rung0.DegreeThreeStarChain.":
        "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
    "Foundation.Rung0.FiniteOscillatorFluctuationTheorem.":
        "Foundation/Rung0_Substrate/FiniteOscillatorFluctuationTheorem.lean",
    "Foundation.Rung0.FinitePhaseGridGeneratorConsistency.":
        "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation.Rung0.FiniteRecordBudgetAdaptiveProcess.":
        "Foundation/Rung0_Substrate/FiniteRecordBudgetAdaptiveProcess.lean",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.":
        "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
    "Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.":
        "Foundation/Rung0_Substrate/"
        "SizeParametricStarChainJointAdaptiveProcess.lean",
    "Foundation.Rung0.SparseNoisyOscillatorThermodynamics.":
        "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
    "Foundation.Rung0.SparseOscillatorFluctuationTheorem.":
        "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
    "Foundation.Rung0.TwoActualJumpAdaptiveProcess.":
        "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean",
    "Foundation.Rung0.addressedTargetError":
        "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
    "Foundation.Rung0.couplingVec":
        "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
}

CRITICAL_ROLES = {
    f"{GENERIC_NAMESPACE}.Certificate": "selection_premise",
    f"{GENERIC_NAMESPACE}.completionClock": "derived_quantity",
    f"{GENERIC_NAMESPACE}.trajectory_eventually_terminal_of_certificate":
        "theorem_conclusion",
    f"{SIZE_NAMESPACE}.CompletionRoute": "derived_phase_action",
    f"{SIZE_NAMESPACE}.ActualFieldAdapted": "guard_predicate",
    f"{SIZE_NAMESPACE}.phaseAtomFloor": "derived_quantity",
    f"{SIZE_NAMESPACE}.actualFieldAbsorptionCertificate": "derived_quantity",
    f"{SIZE_NAMESPACE}.sizeParametricStarChain_absorption_capstone":
        "theorem_conclusion",
    f"{SIZE_NAMESPACE}.node_sizeParametricStarChain_absorption_capstone":
        "documentary_metadata",
}

GENERIC_FIREWALL = f"{SIZE_NAMESPACE}.*"


def declaration_index(
    manifest: dict[str, object],
) -> dict[str, tuple[str, dict[str, object]]]:
    return {
        declaration["name"]: (card["role"], declaration)
        for card in manifest["cards"]
        for declaration in card["declarations"]
    }


def assert_phase44_policy(test: unittest.TestCase, manifest: dict[str, object]) -> None:
    test.assertEqual(
        manifest["audit_id"],
        "OSR-SIZE-PARAMETRIC-STAR-CHAIN-JOINT-PROCESS-"
        "ABSORPTION-OPAQUE-AUDIT-V1",
    )
    test.assertEqual(manifest["status"], "sealed")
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

    generic_certificate = indexed[f"{GENERIC_NAMESPACE}.Certificate"][1]
    test.assertIn(GENERIC_FIREWALL, generic_certificate["forbidden_dependencies"])
    for name, (_role, declaration) in indexed.items():
        if not name.startswith(GENERIC_NAMESPACE + "."):
            continue
        dependencies = set(declaration["expected_audited_dependencies"])
        dependencies.update(
            declaration["expected_external_foundation_dependencies"]
        )
        test.assertFalse(
            any(dependency.startswith(SIZE_NAMESPACE + ".") for dependency in dependencies),
            name,
        )

    concrete_certificate = indexed[
        f"{SIZE_NAMESPACE}.actualFieldAbsorptionCertificate"
    ][1]
    test.assertIn(
        f"{GENERIC_NAMESPACE}.Certificate",
        concrete_certificate["required_dependencies"],
    )
    test.assertIn(
        f"{SIZE_NAMESPACE}.fullCompletionBlock_witness",
        concrete_certificate["required_dependencies"],
    )

    capstone = indexed[f"{SIZE_NAMESPACE}.sizeParametricStarChain_absorption_capstone"][1]
    for dependency in {
        f"{SIZE_NAMESPACE}.completionClock_expectation_le",
        f"{SIZE_NAMESPACE}.completionClock_expectation_lt_top",
        f"{SIZE_NAMESPACE}.trajectory_eventually_terminal_actualField",
        f"{SIZE_NAMESPACE}.actualFieldAdapted_terminal_science",
    }:
        test.assertIn(dependency, capstone["required_dependencies"])


class Phase44AbsorptionOpaqueAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = AUDIT.read_canonical_json(MANIFEST_PATH)

    def test_committed_manifest_has_exact_static_custody_and_inventory(self) -> None:
        manifest = AUDIT.validate_manifest_shape(copy.deepcopy(self.manifest))
        AUDIT.verify_source_bindings(ROOT, manifest)
        inventory = AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(inventory[("Foundation", "Foundation")], [])
        self.assertEqual(
            sum(
                len(names)
                for key, names in inventory.items()
                if key != ("Foundation", "Foundation")
            ),
            140,
        )
        assert_phase44_policy(self, manifest)

    def test_direct_external_foundation_owners_have_exact_custody(self) -> None:
        dependencies = {
            dependency
            for card in self.manifest["cards"]
            for declaration in card["declarations"]
            for dependency in declaration[
                "expected_external_foundation_dependencies"
            ]
        }
        unresolved = {
            dependency
            for dependency in dependencies
            if not any(
                dependency.startswith(prefix)
                for prefix in EXTERNAL_OWNER_PREFIXES
            )
        }
        self.assertEqual(unresolved, set())
        used_owners = {
            path
            for prefix, path in EXTERNAL_OWNER_PREFIXES.items()
            if any(dependency.startswith(prefix) for dependency in dependencies)
        }
        self.assertEqual(used_owners, set(EXTERNAL_OWNER_PREFIXES.values()))

        expected_load_bearing = used_owners | {
            "Foundation.lean",
            "Foundation/Rung0_Substrate/FiniteBlockAbsorption.lean",
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessAbsorption.lean",
            "experiments/lm_core/formalization/"
            "PHASE44_SIZE_PARAMETRIC_STAR_CHAIN_JOINT_PROCESS_"
            "ABSORPTION_OPAQUE_AUDIT_2026-08-30.md",
            "experiments/lm_core/tests/"
            "test_size_parametric_star_chain_joint_process_"
            "absorption_opaque_audit.py",
        }
        self.assertEqual(
            self.manifest["load_bearing_source_paths"],
            sorted(expected_load_bearing),
        )

    def test_hostile_runtime_reclassification_fails_the_phase44_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        target = f"{SIZE_NAMESPACE}.actualFieldAbsorptionCertificate"
        for card in hostile["cards"]:
            if any(row["name"] == target for row in card["declarations"]):
                card["role"] = "runtime_receipt"
                break
        with self.assertRaises(AssertionError):
            assert_phase44_policy(self, hostile)

    def test_hostile_generic_firewall_weakening_fails_the_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        indexed = declaration_index(hostile)
        indexed[f"{GENERIC_NAMESPACE}.Certificate"][1][
            "forbidden_dependencies"
        ].remove(GENERIC_FIREWALL)
        with self.assertRaises(AssertionError):
            assert_phase44_policy(self, hostile)

    def test_hostile_completion_witness_weakening_fails_the_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        indexed = declaration_index(hostile)
        indexed[f"{SIZE_NAMESPACE}.actualFieldAbsorptionCertificate"][1][
            "required_dependencies"
        ].remove(f"{SIZE_NAMESPACE}.fullCompletionBlock_witness")
        with self.assertRaises(AssertionError):
            assert_phase44_policy(self, hostile)

    def test_hostile_scientific_scope_repoint_fails_the_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        hostile["scopes"][0]["namespace"] = "Foundation.Rung0"
        AUDIT.validate_manifest_shape(hostile)
        with self.assertRaises(AssertionError):
            assert_phase44_policy(self, hostile)

    def test_completion_clock_is_the_true_hitting_time_not_a_tail_proxy(self) -> None:
        path = ROOT / "Foundation/Rung0_Substrate/FiniteBlockAbsorption.lean"
        source = AUDIT._strip_lean_comments_and_strings(
            path.read_text(encoding="utf-8"), str(path)
        )
        start = source.index("noncomputable def completionClock ")
        end = source.index("theorem measurable_completionClock ", start)
        definition = source[start:end]
        self.assertIn("hittingAfter", definition)
        self.assertNotIn("expectedClockTail", definition)

    def test_concrete_certificate_earns_progress_from_atoms_and_routes(self) -> None:
        path = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessAbsorption.lean"
        )
        source = AUDIT._strip_lean_comments_and_strings(
            path.read_text(encoding="utf-8"), str(path)
        )
        start = source.index("noncomputable def actualFieldAbsorptionCertificate ")
        end = source.index("theorem terminalFailure_blocks_le ", start)
        certificate = source[start:end]
        self.assertIn("completionEpsilon", certificate)
        self.assertIn("fullCompletionBlock_witness", certificate)
        self.assertIn("actualFieldAdapted_policyRow_closed", certificate)
        self.assertNotIn("trajectory_eventually_terminal", certificate)
        self.assertNotIn("completionClock_expectation", certificate)
        self.assertNotIn("native_decide", source)

    def test_scope_ceiling_keeps_clock_budget_and_runtime_claims_separate(self) -> None:
        generic = (
            ROOT / "Foundation/Rung0_Substrate/FiniteBlockAbsorption.lean"
        ).read_text(encoding="utf-8")
        concrete = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessAbsorption.lean"
        ).read_text(encoding="utf-8")
        self.assertIn("sampled discrete clock steps", generic)
        self.assertIn("no claim that a single positive cylinder implies recurrence", generic)
        self.assertIn("raw-record capacity is not sampled clock time", concrete)
        self.assertIn("the bound is non-sharp", concrete)
        for ceiling in {
            "continuous-time CTMC",
            "nonexplosion",
            "cross-m projectivity",
            "runtime-conformance",
            "receipt claim",
        }:
            self.assertIn(ceiling, concrete)

    def test_no_semantic_report_or_runtime_receipt_is_committed(self) -> None:
        reconciliation = MANIFEST_PATH.parent
        self.assertEqual(
            list(reconciliation.glob("*absorption*semantic_report*.json")), []
        )
        self.assertFalse(
            any(card["role"] == "runtime_receipt" for card in self.manifest["cards"])
        )


if __name__ == "__main__":
    unittest.main()

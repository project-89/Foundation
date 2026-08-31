"""Phase 43 hostile regressions for the finite-record-budget opaque seal."""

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
    "size_parametric_star_chain_clr_joint_process_opaque_audit.json"
)
LOADER = importlib.machinery.SourceFileLoader(
    "phase43_opaque_definition_audit_test",
    str(ROOT / "experiments/lm_core/reconciliation/opaque_definition_audit.py"),
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
AUDIT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(AUDIT)


GENERIC_NAMESPACE = "Foundation.Rung0.FiniteRecordBudgetAdaptiveProcess"
BRIDGE_NAMESPACE = "Foundation.Rung0.TargetCausalFiniteRecordBudgetCLRProcess"
SIZE_NAMESPACE = "Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess"

SCIENCE_SCOPES = {
    (
        "Foundation.Rung0_Substrate.FiniteRecordBudgetAdaptiveProcess",
        GENERIC_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate.TargetCausalFiniteRecordBudgetCLRProcess",
        BRIDGE_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcess",
        SIZE_NAMESPACE,
    ),
}

EXTERNAL_OWNER_PREFIXES = {
    "Foundation.Meta.": "Foundation/Meta.lean",
    "Foundation.Rung0.CLRCouplingFieldDynamics.":
        "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
    "Foundation.Rung0.DegreeThreeStarChain.":
        "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
    "Foundation.Rung0.FiniteNoisyOscillatorThermodynamics.":
        "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
    "Foundation.Rung0.FiniteOscillatorFluctuationTheorem.":
        "Foundation/Rung0_Substrate/FiniteOscillatorFluctuationTheorem.lean",
    "Foundation.Rung0.FinitePhaseGridGeneratorConsistency.":
        "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.":
        "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
    "Foundation.Rung0.SparseNoisyOscillatorThermodynamics.":
        "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
    "Foundation.Rung0.SparseOscillatorFluctuationTheorem.":
        "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
    "Foundation.Rung0.TargetCausalTwoStepCLRJointProcess.":
        "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRJointProcess.lean",
    "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.":
        "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRPhysics.lean",
    "Foundation.Rung0.TargetCausalTwoStepCLRWitness.":
        "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRWitness.lean",
    "Foundation.Rung0.ThreeBondStarCLRCouplingFieldDynamics.":
        "Foundation/Rung0_Substrate/ThreeBondStarCLRCouplingFieldDynamics.lean",
    "Foundation.Rung0.TwoActualJumpAdaptiveProcess.":
        "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean",
}

CRITICAL_ROLES = {
    f"{GENERIC_NAMESPACE}.Law": "primitive_data",
    f"{GENERIC_NAMESPACE}.policyAt": "prospective_selector",
    f"{GENERIC_NAMESPACE}.advance": "guarded_executor",
    f"{BRIDGE_NAMESPACE}.phase38BudgetLaw": "selection_premise",
    f"{SIZE_NAMESPACE}.actualActuator": "derived_clr_field",
    f"{SIZE_NAMESPACE}.physicalRates": "derived_quantity",
    f"{SIZE_NAMESPACE}.writeAdmissible": "guard_predicate",
    f"{SIZE_NAMESPACE}.prospectivePolicy": "prospective_selector",
    f"{SIZE_NAMESPACE}.jointLaw": "selection_premise",
    f"{SIZE_NAMESPACE}.CanonicalHistory": "comparison_fixture",
    f"{SIZE_NAMESPACE}.node_sizeParametric_joint_process_capstone":
        "documentary_metadata",
}

SIZE_PRIMITIVES = {
    f"{SIZE_NAMESPACE}.actualActuator",
    f"{SIZE_NAMESPACE}.physicalRates",
    f"{SIZE_NAMESPACE}.writeAdmissible",
    f"{SIZE_NAMESPACE}.prospectivePolicy",
    f"{SIZE_NAMESPACE}.jointLaw",
}

FORBIDDEN_PHASE42_RECEIPTS = {
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.actualField",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.scheduledField",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.scheduledEdgeLevel",
}


def declaration_index(manifest: dict[str, object]) -> dict[str, tuple[str, dict[str, object]]]:
    return {
        declaration["name"]: (card["role"], declaration)
        for card in manifest["cards"]
        for declaration in card["declarations"]
    }


def assert_phase43_policy(test: unittest.TestCase, manifest: dict[str, object]) -> None:
    test.assertEqual(
        manifest["audit_id"],
        "OSR-SIZE-PARAMETRIC-STAR-CHAIN-CLR-JOINT-PROCESS-OPAQUE-AUDIT-V1",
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

    for name in SIZE_PRIMITIVES:
        declaration = indexed[name][1]
        dependencies = set(declaration["expected_audited_dependencies"])
        dependencies.update(declaration["expected_external_foundation_dependencies"])
        test.assertTrue(FORBIDDEN_PHASE42_RECEIPTS.isdisjoint(dependencies), name)
        test.assertTrue(
            FORBIDDEN_PHASE42_RECEIPTS.issubset(
                set(declaration["forbidden_dependencies"])
            ),
            name,
        )

    generic_law = indexed[f"{GENERIC_NAMESPACE}.Law"][1]
    test.assertIn(f"{BRIDGE_NAMESPACE}.*", generic_law["forbidden_dependencies"])
    test.assertIn(f"{SIZE_NAMESPACE}.*", generic_law["forbidden_dependencies"])


class Phase43OpaqueAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = AUDIT.read_canonical_json(MANIFEST_PATH)

    def test_committed_manifest_has_exact_static_custody_and_inventory(self) -> None:
        manifest = AUDIT.validate_manifest_shape(copy.deepcopy(self.manifest))
        AUDIT.verify_source_bindings(ROOT, manifest)
        inventory = AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(inventory[("Foundation", "Foundation")], [])
        self.assertEqual(
            sum(len(names) for key, names in inventory.items() if key != ("Foundation", "Foundation")),
            292,
        )
        assert_phase43_policy(self, manifest)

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
            "Foundation/Rung0_Substrate/FiniteRecordBudgetAdaptiveProcess.lean",
            "Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcess.lean",
            "Foundation/Rung0_Substrate/TargetCausalFiniteRecordBudgetCLRProcess.lean",
            "experiments/lm_core/formalization/PHASE43_FINITE_RECORD_BUDGET_JOINT_PROCESS_OPAQUE_AUDIT_2026-08-30.md",
            "experiments/lm_core/tests/test_size_parametric_star_chain_joint_process_opaque_audit.py",
        }
        self.assertEqual(
            self.manifest["load_bearing_source_paths"],
            sorted(expected_load_bearing),
        )

    def test_hostile_runtime_reclassification_fails_the_phase43_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        indexed = declaration_index(hostile)
        target = f"{SIZE_NAMESPACE}.jointLaw"
        for card in hostile["cards"]:
            if any(row["name"] == target for row in card["declarations"]):
                card["role"] = "runtime_receipt"
                break
        with self.assertRaises(AssertionError):
            assert_phase43_policy(self, hostile)
        self.assertEqual(indexed[target][0], "selection_premise")

    def test_hostile_postfield_dependency_weakening_fails_the_phase43_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        indexed = declaration_index(hostile)
        target = f"{SIZE_NAMESPACE}.jointLaw"
        indexed[target][1]["forbidden_dependencies"].remove(
            "Foundation.Rung0.SizeParametricStarChainCLRWitness.actualField"
        )
        with self.assertRaises(AssertionError):
            assert_phase43_policy(self, hostile)

    def test_hostile_scientific_scope_repoint_fails_the_phase43_contract(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        hostile["scopes"][0]["namespace"] = "Foundation.Rung0"
        AUDIT.validate_manifest_shape(hostile)
        with self.assertRaises(AssertionError):
            assert_phase43_policy(self, hostile)

    def test_primitive_sources_keep_capacity_and_postfield_receipts_out(self) -> None:
        generic = (
            ROOT / "Foundation/Rung0_Substrate/FiniteRecordBudgetAdaptiveProcess.lean"
        ).read_text(encoding="utf-8")
        law = generic[generic.index("structure Law "):generic.index(
            "/-- Coupling decoded solely", generic.index("structure Law ")
        )]
        self.assertNotIn("budget", law)
        self.assertNotIn("actualField", law)
        self.assertNotIn("scheduled", law)

        size_path = (
            ROOT
            / "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcess.lean"
        )
        size = AUDIT._strip_lean_comments_and_strings(
            size_path.read_text(encoding="utf-8"), str(size_path)
        )
        primitive_start = size.index("def actualActuator ")
        primitive_end = size.index("abbrev CanonicalHistory", primitive_start)
        primitives = size[primitive_start:primitive_end]
        self.assertNotIn("actualField", primitives)
        self.assertNotIn("scheduledField", primitives)
        self.assertNotIn("canonicalHistory", primitives)
        self.assertNotIn("record budget", primitives)

    def test_no_semantic_report_or_runtime_receipt_is_committed(self) -> None:
        reconciliation = MANIFEST_PATH.parent
        self.assertEqual(
            list(reconciliation.glob("*joint_process*semantic_report*.json")), []
        )
        self.assertFalse(
            any(card["role"] == "runtime_receipt" for card in self.manifest["cards"])
        )


if __name__ == "__main__":
    unittest.main()

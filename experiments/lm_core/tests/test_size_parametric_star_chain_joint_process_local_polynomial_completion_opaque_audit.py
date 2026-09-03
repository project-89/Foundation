"""Phase 46 hostile regressions for the phase-local polynomial opaque seal."""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.json"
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
PHASE45_MANIFEST_PATH = (
    ROOT
    / "experiments/lm_core/reconciliation/"
    "size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.json"
)
PHASE45_TEST_PATH = (
    "experiments/lm_core/tests/"
    "test_size_parametric_star_chain_joint_process_"
    "continuous_time_completion_opaque_audit.py"
)
LOADER = importlib.machinery.SourceFileLoader(
    "phase46_local_polynomial_opaque_definition_audit_test",
    str(ROOT / "experiments/lm_core/reconciliation/opaque_definition_audit.py"),
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
AUDIT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(AUDIT)


RANKED_NAMESPACE = "Foundation.Rung0.FiniteRankedProgressAbsorption"
LOCAL_NAMESPACE = (
    "Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess"
)
ABSORPTION_NAMESPACE = (
    "Foundation.Rung0."
    "SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption"
)
COMPLETION_NAMESPACE = (
    "Foundation.Rung0."
    "SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion"
)

SCIENCE_SCOPES = {
    (
        "Foundation.Rung0_Substrate.FiniteRankedProgressAbsorption",
        RANKED_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessLocal",
        LOCAL_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion",
        COMPLETION_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessLocalDirectJump",
        LOCAL_NAMESPACE,
    ),
    (
        "Foundation.Rung0_Substrate."
        "SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption",
        ABSORPTION_NAMESPACE,
    ),
}

SOURCE_COUNTS = {
    "Foundation/Rung0_Substrate/FiniteRankedProgressAbsorption.lean": 34,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessLocal.lean": 69,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean": 77,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessLocalDirectJump.lean": 53,
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.lean": 78,
}

EXTERNAL_OWNER_PATHS = {
    "Foundation/Meta.lean",
    "Foundation/Rung0_Substrate/CLR.lean",
    "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
    "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
    "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
    "Foundation/Rung0_Substrate/DyadicKuramotoLocalCharacteristics.lean",
    "Foundation/Rung0_Substrate/FiniteBlockAbsorption.lean",
    "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
    "Foundation/Rung0_Substrate/FiniteOscillatorFluctuationTheorem.lean",
    "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation/Rung0_Substrate/FinitePushedRateJumpProcess.lean",
    "Foundation/Rung0_Substrate/FinitePushedRateJumpProcessClock.lean",
    "Foundation/Rung0_Substrate/FiniteRecordBudgetAdaptiveProcess.lean",
    "Foundation/Rung0_Substrate/InfiniteClockedMarkovProcess.lean",
    "Foundation/Rung0_Substrate/Kuramoto.lean",
    "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcess.lean",
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessAbsorption.lean",
    "Foundation/Rung0_Substrate/"
    "SizeParametricStarChainJointAdaptiveProcessAsymptotics.lean",
    "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
    "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
    "Foundation/Rung0_Substrate/ThreeBondStarCLRCouplingFieldDynamics.lean",
}

CRITICAL_ROLES = {
    f"{RANKED_NAMESPACE}.Certificate": "primitive_data",
    f"{RANKED_NAMESPACE}.Certificate.expectedClockTail": "derived_quantity",
    f"{LOCAL_NAMESPACE}.LocalAligned": "guard_predicate",
    f"{LOCAL_NAMESPACE}.localWriteAdmissible": "guard_predicate",
    f"{LOCAL_NAMESPACE}.localJointLaw": "selection_premise",
    f"{LOCAL_NAMESPACE}.LocalAlignmentRoute": "derived_phase_action",
    f"{LOCAL_NAMESPACE}.localDirectJointRateSystem": "selection_premise",
    f"{LOCAL_NAMESPACE}.localDirectAtomMinorant": "derived_quantity",
    f"{ABSORPTION_NAMESPACE}.localDirectRankedCertificate":
        "derived_quantity",
    f"{COMPLETION_NAMESPACE}.localDirectPhysicalCompletionTime":
        "derived_quantity",
    f"{COMPLETION_NAMESPACE}.sizeParametricStarChain_localPolynomialCompletion_capstone":
        "theorem_conclusion",
    f"{COMPLETION_NAMESPACE}.node_sizeParametricStarChain_localPolynomialCompletion_capstone":
        "documentary_metadata",
}

FORBIDDEN_GATE_DEPENDENCIES = {
    f"{LOCAL_NAMESPACE}.destinationPhase",
    f"{LOCAL_NAMESPACE}.sourcePhase",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.actualField",
    "Foundation.Rung0.SizeParametricStarChainCLRWitness.scheduledField",
    "Foundation.Rung0.FiniteRecordBudgetAdaptiveProcess.canonicalHistory",
}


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


def stripped_source(relative: str) -> str:
    source = (ROOT / relative).read_text(encoding="utf-8")
    return AUDIT._strip_lean_comments_and_strings(source, relative)


def definition_block(source: str, name: str, following: str) -> str:
    match = re.search(
        rf"\bdef\s+{name}\b[\s\S]*?(?=\b(?:def|theorem)\s+{following}\b)",
        source,
    )
    if match is None:
        raise AssertionError(f"definition block not found: {name}")
    return match.group(0)


def assert_phase46_policy(
    test: unittest.TestCase, manifest: dict[str, object]
) -> None:
    test.assertEqual(
        manifest["audit_id"],
        "OSR-SIZE-PARAMETRIC-STAR-CHAIN-JOINT-PROCESS-"
        "LOCAL-POLYNOMIAL-COMPLETION-OPAQUE-AUDIT-V1",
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

    if manifest["status"] != "sealed":
        return

    for name in {
        f"{LOCAL_NAMESPACE}.LocalAligned",
        f"{LOCAL_NAMESPACE}.localWriteAdmissible",
    }:
        test.assertTrue(
            FORBIDDEN_GATE_DEPENDENCIES.isdisjoint(dependencies(indexed[name][1])),
            name,
        )

    ranked = indexed[f"{ABSORPTION_NAMESPACE}.localDirectRankedCertificate"][1]
    for required in {
        f"{ABSORPTION_NAMESPACE}.localExactFourRankDecrease_mass",
        f"{ABSORPTION_NAMESPACE}.localDirectRank_nonincrease",
        f"{ABSORPTION_NAMESPACE}.localDirectRank_zero_iff_terminal",
        f"{LOCAL_NAMESPACE}.localActualFieldAdapted_directJumpRow_closed",
    }:
        test.assertIn(required, ranked["required_dependencies"])

    capstone = indexed[
        f"{COMPLETION_NAMESPACE}."
        "sizeParametricStarChain_localPolynomialCompletion_capstone"
    ][1]
    for required in {
        f"{COMPLETION_NAMESPACE}.localDirectSeededJumpMeasure_isProbability",
        f"{COMPLETION_NAMESPACE}.localDirectSeededJumpMeasure_map_skeleton",
        f"{COMPLETION_NAMESPACE}.localDirectActiveHolding_rectangle_factorization",
        f"{COMPLETION_NAMESPACE}.localDirectPhysical_nonexplosive_ae",
        f"{COMPLETION_NAMESPACE}.localDirectCompletionClock_expectation_polynomial_fifth_le",
        f"{COMPLETION_NAMESPACE}.localDirectPhysicalCompletionTime_expectation_polynomial_fourth_le",
        f"{COMPLETION_NAMESPACE}.localDirectPhysicalCompletion_terminal_recovery_ae",
    }:
        test.assertIn(required, capstone["required_dependencies"])


class Phase46LocalPolynomialOpaqueAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = AUDIT.read_canonical_json(MANIFEST_PATH)

    def test_manifest_has_exact_static_custody_and_authored_inventory(self) -> None:
        manifest = AUDIT.validate_manifest_shape(copy.deepcopy(self.manifest))
        AUDIT.verify_source_bindings(ROOT, manifest)
        inventory = AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(inventory[("Foundation", "Foundation")], [])
        self.assertEqual(sum(len(names) for names in inventory.values()), 311)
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
            236,
        )
        assert_phase46_policy(self, manifest)

    def test_historical_umbrella_and_phase45_test_custody_are_rebound(self) -> None:
        expected_root = {
            "bytes": 11844,
            "git_blob_oid": "e897baa52499fdaf24009231aa3f720358f1de91",
            "path": "Foundation.lean",
            "sha256":
                "90be0134dc28d244eafae15b9dfd8d8c450d6f0574abbbdcd3453686098423ff",
        }
        for path in (
            PHASE43_MANIFEST_PATH,
            PHASE44_MANIFEST_PATH,
            PHASE45_MANIFEST_PATH,
        ):
            manifest = AUDIT.read_canonical_json(path)
            binding = next(
                row for row in manifest["source_bindings"]
                if row["path"] == "Foundation.lean"
            )
            self.assertEqual(binding, expected_root)
            AUDIT.verify_source_bindings(ROOT, manifest)

        phase45 = AUDIT.read_canonical_json(PHASE45_MANIFEST_PATH)
        phase45_test = next(
            row for row in phase45["source_bindings"]
            if row["path"] == PHASE45_TEST_PATH
        )
        self.assertEqual(
            phase45_test,
            {
                "bytes": 17025,
                "git_blob_oid": "020af63729649683dd02e883003867455ab44ab3",
                "path": PHASE45_TEST_PATH,
                "sha256":
                    "daf254ddfeb92d08b1818c4040a6ac622a2d85414eab568e7b38227aae4cf560",
            },
        )

    def test_hostile_runtime_reclassification_fails(self) -> None:
        hostile = copy.deepcopy(self.manifest)
        target = (
            f"{COMPLETION_NAMESPACE}."
            "sizeParametricStarChain_localPolynomialCompletion_capstone"
        )
        for card in hostile["cards"]:
            if any(row["name"] == target for row in card["declarations"]):
                card["role"] = "runtime_receipt"
                break
        with self.assertRaises(AssertionError):
            assert_phase46_policy(self, hostile)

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
            "PHASE46_SIZE_PARAMETRIC_STAR_CHAIN_JOINT_PROCESS_"
            "LOCAL_POLYNOMIAL_COMPLETION_OPAQUE_AUDIT_2026-08-31.md",
            "experiments/lm_core/tests/"
            "test_size_parametric_star_chain_joint_process_"
            "local_polynomial_completion_opaque_audit.py",
        }
        self.assertEqual(
            self.manifest["load_bearing_source_paths"],
            sorted(expected_load_bearing),
        )

    def test_local_gate_is_a_strict_sibling_and_keeps_global_selector(self) -> None:
        source = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocal.lean"
        )
        aligned = definition_block(
            source, "LocalAligned", "finitePhaseVector_cyclic_apply"
        )
        gate = definition_block(
            source, "localWriteAdmissible", "localWriteAdmissible_none"
        )
        for forbidden in {
            "destinationPhase",
            "sourcePhase",
            "actualField",
            "scheduledField",
            "canonicalHistory",
            "receipt",
        }:
            self.assertNotIn(forbidden, aligned)
            self.assertNotIn(forbidden, gate)
        self.assertIn("selectUniqueHot field = some task", gate)
        self.assertIn("LocalAligned task after", gate)
        self.assertIn("CyclicNearestNeighborMove", gate)
        self.assertRegex(
            source,
            r"theorem\s+actualActuator_localAligned_exact[\s\S]*?"
            r"LocalAligned\s+task\s+after[\s\S]*?"
            r"actualActuator\s+field\s+\(some\s+task\)\s+before\s+after",
        )
        strict = re.search(
            r"theorem\s+localWriteAdmissible_strictly_weaker[\s\S]*?"
            r"abbrev\s+StarPhaseProfile",
            source,
        )
        self.assertIsNotNone(strict)
        assert strict is not None
        self.assertIn("hm : 0 < m", strict.group(0))
        self.assertNotIn("1 < m", strict.group(0))

    def test_four_row_route_and_rank_drift_have_no_active_self_padding(self) -> None:
        local = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocal.lean"
        )
        absorption = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.lean"
        )
        self.assertRegex(
            local,
            r"structure\s+LocalAlignmentRoute[\s\S]*?"
            r"steps_pos\s*:\s*0\s*<\s*steps[\s\S]*?"
            r"steps_le_four\s*:\s*steps\s*≤\s*4[\s\S]*?"
            r"LocalPhaseMove",
        )
        self.assertRegex(
            local,
            r"theorem\s+localAlignmentRoute_alreadyAligned[\s\S]*?"
            r"steps\s*=\s*2",
        )
        self.assertIn("localSafeSuccessor_ne", absorption)
        self.assertIn("localExactFourRankDecrease_witness", absorption)
        self.assertRegex(
            absorption,
            r"def\s+localDirectRankProgressProbability[\s\S]*?"
            r"localDirectAtomMinorant\s+m\s*\^\s*4",
        )
        certificate = definition_block(
            absorption,
            "localDirectRankedCertificate",
            "localDirectCompletionClock_lintegral_le_expectedClockTail",
        )
        self.assertIn("blockLength := 4", certificate)
        self.assertIn("localDirectRank_nonincrease", certificate)
        self.assertIn("localExactFourRankDecrease_mass", certificate)
        self.assertNotRegex(absorption, r"localDirectRankProgressProbability\s+m\s*\^\s*m")

    def test_energy_rate_exit_and_polynomial_envelopes_are_explicit(self) -> None:
        direct = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocalDirectJump.lean"
        )
        absorption = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.lean"
        )
        completion = stripped_source(
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean"
        )
        self.assertIn("localActualFieldAdapted_energy_sub_le_twelve_b", direct)
        for name in {
            "localDirectRateLower",
            "localDirectRateUpper",
            "localDirectKappa",
        }:
            match = re.search(
                rf"(?:noncomputable\s+)?def\s+{name}\s*([^:]*)\s*:",
                direct,
            )
            self.assertIsNotNone(match, name)
            assert match is not None
            self.assertNotIn("m", match.group(1), name)
        self.assertRegex(
            direct,
            r"def\s+localDirectRateLower[\s\S]*?"
            r"phaseRatePrefactor\s*\*\s*Real\.exp\s*\(-6\s*\*\s*b\)",
        )
        self.assertRegex(
            direct,
            r"def\s+localDirectRateUpper[\s\S]*?"
            r"phaseRatePrefactor\s*\*\s*Real\.exp\s*\(6\s*\*\s*b\)",
        )
        self.assertRegex(
            direct,
            r"theorem\s+localDirectExitIntensity_lower[\s\S]*?"
            r"4\s*\*\s*\(m\s*\+\s*1\s*:\s*ℝ\)\s*\*\s*localDirectRateLower",
        )
        self.assertRegex(
            direct,
            r"theorem\s+localDirectExitIntensity_upper[\s\S]*?"
            r"4\s*\*\s*\(m\s*\+\s*1\s*:\s*ℝ\)\s*\*\s*localDirectRateUpper",
        )
        self.assertRegex(
            direct,
            r"def\s+localDirectAtomMinorant\s*\(m\s*:\s*ℕ\)[\s\S]*?"
            r"localDirectKappa\s*/\s*\(m\s*\+\s*1\s*:\s*ℝ\)",
        )
        self.assertIn(
            "localDirectCompletionClock_expectation_polynomial_fifth_le",
            absorption,
        )
        self.assertIn(
            "localDirectPhysicalCompletionTime_expectation_polynomial_fourth_le",
            completion,
        )

    def test_conditional_clock_law_and_terminal_infinity_boundary_are_explicit(self) -> None:
        source_path = (
            "Foundation/Rung0_Substrate/"
            "SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean"
        )
        raw = (ROOT / source_path).read_text(encoding="utf-8")
        source = AUDIT._strip_lean_comments_and_strings(raw, source_path)
        summand = definition_block(
            source,
            "localDirectPhysicalCompletionSummand",
            "localDirectPhysicalCompletionTime",
        )
        self.assertIn("< localDirectCompletionClock", summand)
        self.assertIn("then", summand)
        self.assertIn("else 0", summand)
        self.assertNotIn("indicator", summand)
        self.assertIn("localDirectActiveHolding_rectangle_factorization", source)
        self.assertIn("skeletonEvent ⊆ {path | path steps = state}", source)
        self.assertIn("expMeasure (localDirectExitIntensity m state)", source)
        self.assertIn("localDirectZeroBudget_completion_exact", source)
        scope_match = re.search(
            r"def\s+sizeParametricStarChainLocalPolynomialCompletionScope[\s\S]*",
            raw,
        )
        self.assertIsNotNone(scope_match)
        assert scope_match is not None
        scope = scope_match.group(0)
        for fence in {
            "not an unconditional exponential mixture",
            "n<N only",
            "never 0*infinity",
            "cadlag theorem",
            "strong-Markov property",
            "cross-budget projectivity",
            "runtime conformance",
            "optimality claim",
        }:
            self.assertIn(fence, scope)

    def test_no_semantic_report_or_runtime_receipt_is_committed(self) -> None:
        reconciliation = MANIFEST_PATH.parent
        self.assertEqual(
            list(
                reconciliation.glob(
                    "*local_polynomial_completion*semantic_report*.json"
                )
            ),
            [],
        )
        self.assertFalse(
            any(card["role"] == "runtime_receipt" for card in self.manifest["cards"])
        )


if __name__ == "__main__":
    unittest.main()

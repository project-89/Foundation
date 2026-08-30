"""Hostile tests for the fail-closed opaque-definition audit validator."""

from __future__ import annotations

import copy
import hashlib
import importlib.machinery
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[3]
LOADER = importlib.machinery.SourceFileLoader(
    "opaque_definition_audit_test",
    str(ROOT / "experiments/lm_core/reconciliation/opaque_definition_audit.py"),
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
AUDIT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(AUDIT)


SOURCE_RELATIVE = "Foundation/Target.lean"
SOURCE = (
    b"namespace Foundation.Target\n"
    b"def Seed := 1\n"
    b"def Step := Seed + 1\n"
    b"theorem Contract : Step = 2 := rfl\n"
    b"end Foundation.Target\n"
)


def source_binding(path: str, content: bytes) -> dict[str, object]:
    header = f"blob {len(content)}\0".encode("ascii")
    return {
        "bytes": len(content),
        "git_blob_oid": hashlib.sha1(header + content).hexdigest(),
        "path": path,
        "sha256": hashlib.sha256(content).hexdigest(),
    }


def declaration(
    name: str,
    kind: str,
    *,
    audited: list[str] | None = None,
    external: list[str] | None = None,
    required: list[str] | None = None,
    forbidden: list[str] | None = None,
) -> dict[str, object]:
    return {
        "expected_audited_dependencies": audited or [],
        "expected_external_foundation_dependencies": external or [],
        "forbidden_dependencies": forbidden or [],
        "kind": kind,
        "name": name,
        "required_dependencies": required or [],
    }


def card(
    code: str,
    role: str,
    stage: int,
    row: dict[str, object],
) -> dict[str, object]:
    return {
        "causal_stage": stage,
        "code": code,
        "declarations": [row],
        "opaque_description": f"Opaque field-only description for {code}.",
        "reveal": f"Reviewed reveal for {code}.",
        "role": role,
    }


def manifest_fixture(bindings: list[dict[str, object]]) -> dict[str, object]:
    seed = "Foundation.Target.Seed"
    step = "Foundation.Target.Step"
    contract = "Foundation.Target.Contract"
    return {
        "audit_id": "OSR-OPAQUE-AUDIT-TEST-V2",
        "cards": [
            card(
                "TC_001",
                "primitive_data",
                0,
                declaration(
                    seed,
                    "def",
                    forbidden=["Foundation.Target.After", "Foundation.Target.Target"],
                ),
            ),
            card(
                "TC_002",
                "derived_quantity",
                1,
                declaration(
                    step,
                    "def",
                    audited=[seed],
                    required=[seed],
                    forbidden=["Foundation.Target.After", "Foundation.Target.Target"],
                ),
            ),
            card(
                "TC_003",
                "theorem_conclusion",
                2,
                declaration(
                    contract,
                    "theorem",
                    audited=[seed, step],
                    required=[step],
                    forbidden=["Foundation.Target.After", "Foundation.Target.Target"],
                ),
            ),
        ],
        "fresh_build_target": "Foundation.Target",
        "kernel_theorems": [
            {
                "declaration": contract,
                "expected_axioms": ["Classical.choice"],
            }
        ],
        "kind": AUDIT.MANIFEST_KIND,
        "load_bearing_source_paths": [SOURCE_RELATIVE],
        "placeholders": [],
        "role_vocabulary": list(AUDIT.ROLE_VOCABULARY),
        "schema_version": AUDIT.SCHEMA_VERSION,
        "scopes": [
            {
                "exemptions": [],
                "module": "Foundation.Target",
                "namespace": "Foundation.Target",
                "source_path": SOURCE_RELATIVE,
            }
        ],
        "source_bindings": copy.deepcopy(bindings),
        "status": "sealed",
    }


def report_fixture(
    manifest: dict[str, object], bindings: list[dict[str, object]]
) -> dict[str, object]:
    seed = "Foundation.Target.Seed"
    step = "Foundation.Target.Step"
    contract = "Foundation.Target.Contract"
    return {
        "audit_id": manifest["audit_id"],
        "cards": [
            {
                "code": row["code"],
                "declarations": [item["name"] for item in row["declarations"]],
                "role": row["role"],
            }
            for row in manifest["cards"]
        ],
        "declarations": [
            {
                "audited_transitive_dependencies": [seed, step],
                "axioms": ["Classical.choice"],
                "external_direct_foundation_dependencies": [],
                "kind": "theorem",
                "name": contract,
            },
            {
                "audited_transitive_dependencies": [],
                "axioms": [],
                "external_direct_foundation_dependencies": [],
                "kind": "def",
                "name": seed,
            },
            {
                "audited_transitive_dependencies": [seed],
                "axioms": [],
                "external_direct_foundation_dependencies": [],
                "kind": "def",
                "name": step,
            },
        ],
        "fresh_build_target": manifest["fresh_build_target"],
        "kind": AUDIT.SEMANTIC_REPORT_KIND,
        "load_bearing_source_paths": copy.deepcopy(
            manifest["load_bearing_source_paths"]
        ),
        "schema_version": AUDIT.SCHEMA_VERSION,
        "scopes": [
            {
                "declarations": [contract, seed, step],
                "module": "Foundation.Target",
                "namespace": "Foundation.Target",
            }
        ],
        "source_bindings": copy.deepcopy(bindings),
    }


class OpaqueDefinitionAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        source = self.root / SOURCE_RELATIVE
        source.parent.mkdir(parents=True)
        source.write_bytes(SOURCE)
        fixture_files = {
            relative: f"bound hostile fixture: {relative}\n".encode("utf-8")
            for relative in AUDIT.COMMON_REQUIRED_SEALED_BINDINGS
        }
        fixture_files["AXIOM_ALLOWLIST.txt"] = (
            b"propext\nClassical.choice\nQuot.sound\n"
        )
        for relative, content in fixture_files.items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        self.binding = source_binding(SOURCE_RELATIVE, SOURCE)
        self.bindings = sorted(
            [self.binding]
            + [source_binding(path, content) for path, content in fixture_files.items()],
            key=lambda row: row["path"],
        )
        self.manifest = manifest_fixture(self.bindings)
        self.report = report_fixture(self.manifest, self.bindings)
        self.manifest_path = self.root / "manifest.json"
        self.report_path = self.root / "report.json"

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def write_artifacts(self) -> None:
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(self.manifest))
        self.report_path.write_bytes(AUDIT.canonical_bytes(self.report))

    def validate(self) -> dict[str, object]:
        self.write_artifacts()
        return AUDIT.validate_repository(
            self.root, self.manifest_path, self.report_path
        )

    def test_caller_supplied_semantic_report_is_explicitly_noncertifying(self) -> None:
        result = self.validate()
        self.assertIs(result["certified"], False)
        self.assertEqual(result["status"], "semantic_report_validated")
        self.assertEqual(result["cards"], 3)
        self.assertEqual(result["declarations"], 3)

    def test_committed_provisional_manifest_is_inert(self) -> None:
        provisional = copy.deepcopy(self.manifest)
        provisional["status"] = "provisional"
        provisional["placeholders"] = [
            {"id": "P_001", "reason": "The audit is deliberately unfinished."}
        ]
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(provisional))
        with self.assertRaisesRegex(AUDIT.AuditError, "provisional manifest cannot certify"):
            AUDIT.validate_repository(self.root, self.manifest_path)
        result = AUDIT.validate_repository(
            self.root,
            self.manifest_path,
            provisional_shape_only=True,
        )
        self.assertIs(result["certified"], False)
        self.assertEqual(result["status"], "provisional_shape_valid")

    def test_every_committed_opaque_manifest_has_current_bound_source_coverage(self) -> None:
        manifests = sorted(
            AUDIT.DEFAULT_MANIFEST.parent.glob("*_opaque_audit.json")
        )
        self.assertTrue(manifests)
        for path in manifests:
            with self.subTest(manifest=path.name):
                manifest = AUDIT.validate_manifest_shape(
                    AUDIT.read_canonical_json(path)
                )
                self.assertEqual(manifest["status"], "sealed")
                AUDIT.verify_source_bindings(ROOT, manifest)
                AUDIT.verify_source_declaration_inventory(ROOT, manifest)

    def test_committed_target_causal_load_bearing_roles_do_not_drift(self) -> None:
        manifest = AUDIT.validate_manifest_shape(
            AUDIT.read_canonical_json(AUDIT.DEFAULT_MANIFEST)
        )
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(
            manifest["audit_id"],
            "OSR-TARGET-CAUSAL-TWO-STEP-OPAQUE-AUDIT-V2",
        )
        self.assertEqual(
            set(manifest["load_bearing_source_paths"]),
            {
                "Foundation/Rung0_Substrate/Bessel.lean",
                "Foundation/Rung0_Substrate/CLR.lean",
                "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
                "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
                "Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean",
                "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
                "Foundation/Rung0_Substrate/Kuramoto.lean",
                "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
                "Foundation/Rung0_Substrate/OscillatorLearningRealizationBridge.lean",
                "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
                "Foundation/Rung0_Substrate/SequentialAddressedLearning.lean",
                "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
                "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRPhysics.lean",
                "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRWitness.lean",
            },
        )
        direct_scientific_definition_owners = {
            "Foundation/Rung0_Substrate/CLR.lean",
            "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
            "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
        }
        self.assertEqual(
            direct_scientific_definition_owners
            & set(manifest["load_bearing_source_paths"]),
            direct_scientific_definition_owners,
        )
        self.assertEqual(
            direct_scientific_definition_owners
            & {row["path"] for row in manifest["source_bindings"]},
            direct_scientific_definition_owners,
        )
        roles = {
            row["name"].rsplit(".", 1)[-1]: card["role"]
            for card in manifest["cards"]
            for row in card["declarations"]
        }
        expected = {
            "AdaptiveState": "primitive_data",
            "AnchorsFixed": "guard_predicate",
            "CouplingRepresentation": "primitive_data",
            "TargetTable": "primitive_data",
            "bondAnchor": "primitive_data",
            "bondCue": "derived_quantity",
            "bondMoving": "primitive_data",
            "commonLearningRate": "derived_quantity",
            "lawfulTargetCausalStep": "guarded_executor",
            "matchedRadius": "derived_quantity",
            "mixedTarget": "primitive_data",
            "nudgeStrength": "primitive_data",
            "phaseStateNonempty": "derived_quantity",
            "phaseVector": "derived_quantity",
            "rho": "derived_quantity",
            "targetAlignment": "derived_quantity",
            "targetCoupling": "empirical_bridge",
            "targetPhase": "empirical_bridge",
            "targetReadout": "empirical_bridge",
        }
        self.assertEqual({name: roles[name] for name in expected}, expected)
        self.assertNotEqual(roles["lawfulTargetCausalStep"], "runtime_receipt")
        stages = {
            row["name"].rsplit(".", 1)[-1]: card["causal_stage"]
            for card in manifest["cards"]
            for row in card["declarations"]
        }
        self.assertLess(stages["selectBond"], stages["targetPhaseNudge"])
        self.assertLess(stages["targetPhaseNudge"], stages["proposedTargetCausalStep"])

    def test_committed_nonorthogonal_interference_roles_do_not_drift(self) -> None:
        path = (
            AUDIT.DEFAULT_MANIFEST.parent
            / "nonorthogonal_clr_interference_opaque_audit.json"
        )
        manifest = AUDIT.validate_manifest_shape(AUDIT.read_canonical_json(path))
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(
            manifest["audit_id"],
            "OSR-NONORTHOGONAL-CLR-INTERFERENCE-OPAQUE-AUDIT-V1",
        )
        self.assertEqual(
            set(manifest["load_bearing_source_paths"]),
            {
                "Foundation/Rung0_Substrate/Bessel.lean",
                "Foundation/Rung0_Substrate/BesselTuran.lean",
                "Foundation/Rung0_Substrate/CLR.lean",
                "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
                "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
                "Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean",
                "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
                "Foundation/Rung0_Substrate/Kuramoto.lean",
                "Foundation/Rung0_Substrate/MaskedCLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean",
                "Foundation/Rung0_Substrate/NonorthogonalCLRCouplingLearningPhysics.lean",
                "Foundation/Rung0_Substrate/NonorthogonalCLRCouplingLearningWitness.lean",
                "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
                "Foundation/Rung0_Substrate/OscillatorLearningRealizationBridge.lean",
                "Foundation/Rung0_Substrate/OscillatorProcessLearningBinding.lean",
                "Foundation/Rung0_Substrate/ProjectedAscent.lean",
                "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
                "Foundation/Rung0_Substrate/SequentialAddressedLearning.lean",
                "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
            },
        )
        masked = "Foundation.Rung0.MaskedCLRCouplingFieldDynamics."
        witness = "Foundation.Rung0.NonorthogonalCLRCouplingLearningWitness."
        physics = "Foundation.Rung0.NonorthogonalCLRCouplingLearningPhysics."
        root = "Foundation.Rung0."
        expected_non_theorem_cards = {
            "P39_001": (
                "primitive_data",
                0,
                {
                    physics + "nudgeStrength",
                    witness + "AdaptiveState",
                    witness + "CouplingRepresentation",
                    witness + "Phase",
                    witness + "PhaseState",
                    witness + "PlasticMask",
                    witness + "initialCoupling",
                    witness + "initialPhase",
                    witness + "leftGain",
                    witness + "phase0",
                    witness + "phase1",
                    witness + "targetReadout",
                },
            ),
            "P39_002": (
                "derived_quantity",
                1,
                {
                    masked + "adjacentPairCue",
                    physics + "phaseStateNonempty",
                    witness + "initialState",
                    witness + "leftCue",
                    witness + "maskCue",
                    witness + "matchedRadius",
                    witness + "phaseVector",
                    witness + "protectedCue",
                    witness + "rho",
                    witness + "rightCue",
                    witness + "rightDrop",
                },
            ),
            "P39_003": (
                "prospective_selector",
                2,
                {witness + "maskResidual", witness + "selectMask"},
            ),
            "P39_004": (
                "derived_phase_action",
                3,
                {witness + "phaseNudge"},
            ),
            "P39_005": (
                "derived_clr_field",
                4,
                {
                    masked + "selectedAdjacentPairCLREuler",
                    witness + "firstState",
                    witness + "proposedStep",
                    witness + "secondState",
                },
            ),
            "P39_006": (
                "guarded_executor",
                5,
                {witness + "lawfulStep"},
            ),
            "P39_007": (
                "empirical_bridge",
                6,
                {witness + "rightGain"},
            ),
            "P39_008": (
                "derived_quantity",
                7,
                {
                    witness + "aggregateTaskLoss",
                    witness + "firstRepresentation",
                    witness + "initialRepresentation",
                    witness + "positiveSupportGraph",
                    witness + "secondRepresentation",
                    witness + "sharedCue",
                },
            ),
            "P39_009": (
                "comparison_fixture",
                8,
                {
                    witness + "firstCoupling",
                    witness + "orthogonalControlCouplingClosed",
                    witness + "reverseAddressedRepresentation",
                    witness + "rightFirstCoupling",
                    witness + "rightFirstCouplingClosed",
                    witness + "rightFirstPhase",
                    witness + "rightThenLeftCoupling",
                    witness + "rightThenLeftPhase",
                    witness + "secondCoupling",
                    witness + "sharedDeletedFirstCouplingClosed",
                },
            ),
            "P39_010": (
                "ablation_fixture",
                8,
                {
                    witness + "frozenFirstState",
                    witness + "orthogonalControlCoupling",
                    witness + "orthogonalControlCue",
                    witness + "orthogonalControlInitialResidual",
                    witness + "orthogonalControlInitialSelection",
                    witness + "orthogonalControlPhase",
                    witness + "orthogonalControlRepresentation",
                    witness + "overlapInsensitiveRightCue",
                    witness + "residualForTargets",
                    witness + "residualWithLeftCue",
                    witness + "selectForTargets",
                    witness + "selectWithLeftCue",
                    witness + "sharedDeletedFirstCoupling",
                    witness + "sharedDeletedFirstRepresentation",
                    witness + "sharedDeletedFirstState",
                    witness + "swappedTargetReadout",
                },
            ),
            "P39_011": (
                "derived_quantity",
                9,
                {
                    physics + "alignment01",
                    physics + "alignment12",
                    physics + "alignment23",
                },
            ),
            "P39_012": (
                "empirical_bridge",
                10,
                {physics + "nudgedEnergy", physics + "phaseMismatchLoss"},
            ),
            "P39_013": (
                "derived_quantity",
                11,
                {physics + "nudgedRates"},
            ),
            "P39_014": (
                "derived_quantity",
                12,
                {physics + "stagedPhysicalRateProduct"},
            ),
            "P39_015": (
                "theorem_conclusion",
                13,
                {
                    physics + "NonorthogonalTwoStagePhysicalGuarantees",
                    physics + "NonorthogonalTwoStepCompositeGuarantees",
                    witness + "NonorthogonalTwoStepGuarantees",
                },
            ),
            "P39_016": (
                "documentary_metadata",
                14,
                {
                    physics + "node_nonorthogonalTwoStepCompositeGuarantees",
                    physics + "nonorthogonalTwoStagePhysicalScope",
                    witness + "node_nonorthogonalTwoStepGuarantees",
                    witness + "nonorthogonalTwoStepScope",
                    root + "node_addressedDeltaUpdate_order_defect",
                },
            ),
        }
        actual_non_theorem_cards = {
            card["code"]: (
                card["role"],
                card["causal_stage"],
                {
                    row["name"]
                    for row in card["declarations"]
                    if row["kind"] != "theorem"
                },
            )
            for card in manifest["cards"]
        }
        self.assertEqual(actual_non_theorem_cards, expected_non_theorem_cards)
        theorem_cards = {
            (card["code"], card["role"], card["causal_stage"])
            for card in manifest["cards"]
            for row in card["declarations"]
            if row["kind"] == "theorem"
        }
        self.assertEqual(theorem_cards, {("P39_015", "theorem_conclusion", 13)})
        self.assertEqual(
            sum(
                row["kind"] == "theorem"
                for card in manifest["cards"]
                for row in card["declarations"]
            ),
            177,
        )
        for absent_role in ("runtime_receipt", "selection_premise"):
            self.assertFalse(
                [
                    row
                    for card in manifest["cards"]
                    if card["role"] == absent_role
                    for row in card["declarations"]
                ]
            )

    def test_committed_eight_site_three_star_roles_do_not_drift(self) -> None:
        path = (
            AUDIT.DEFAULT_MANIFEST.parent
            / "eight_site_three_star_clr_opaque_audit.json"
        )
        manifest = AUDIT.validate_manifest_shape(AUDIT.read_canonical_json(path))
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(
            manifest["audit_id"],
            "OSR-EIGHT-SITE-THREE-STAR-CLR-OPAQUE-AUDIT-V1",
        )
        self.assertEqual(
            set(manifest["load_bearing_source_paths"]),
            {
                "Foundation/Rung0_Substrate/Bessel.lean",
                "Foundation/Rung0_Substrate/CLR.lean",
                "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
                "Foundation/Rung0_Substrate/EightSiteThreeStarCLRWitness.lean",
                "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
                "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
                "Foundation/Rung0_Substrate/MaskedCLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean",
                "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
                "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
                "Foundation/Rung0_Substrate/ThreeBondStarCLRCouplingFieldDynamics.lean",
                "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/EXPLICIT_WITNESS_BLIND_DEFINITION_AUDIT.md",
                "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/PHASE0_DECLARATION_AUDIT.md",
            },
        )
        direct_scientific_definition_owners = {
            "Foundation/Rung0_Substrate/Bessel.lean",
            "Foundation/Rung0_Substrate/CLR.lean",
            "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
            "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
            "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
            "Foundation/Rung0_Substrate/MaskedCLRCouplingFieldDynamics.lean",
            "Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean",
            "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
            "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
        }
        self.assertEqual(
            direct_scientific_definition_owners
            & set(manifest["load_bearing_source_paths"]),
            direct_scientific_definition_owners,
        )
        self.assertEqual(
            direct_scientific_definition_owners
            & {row["path"] for row in manifest["source_bindings"]},
            direct_scientific_definition_owners,
        )

        star = "Foundation.Rung0.ThreeBondStarCLRCouplingFieldDynamics."
        witness = "Foundation.Rung0.EightSiteThreeStarCLRWitness."
        expected_non_theorem_cards = {
            "P40_001": (
                "primitive_data",
                0,
                {
                    witness + "AdaptiveState",
                    witness + "CouplingRepresentation",
                    witness + "Phase",
                    witness + "PhaseState",
                    witness + "StarMask",
                    witness + "a",
                    witness + "commonGain",
                    witness + "initialPhase",
                    witness + "phase0",
                    witness + "phase1",
                },
            ),
            "P40_002": (
                "derived_quantity",
                1,
                {
                    star + "threeBondStarCue",
                    witness + "b",
                    witness + "cycleRadius",
                    witness + "d",
                    witness + "firstCue",
                    witness + "initialCoupling",
                    witness + "initialState",
                    witness + "lastCue",
                    witness + "maskCue",
                    witness + "middleCue",
                    witness + "phaseVector",
                    witness + "protectedCue",
                    witness + "rho",
                },
            ),
            "P40_003": (
                "empirical_bridge",
                2,
                {witness + "hotThreshold", witness + "targetReadout"},
            ),
            "P40_004": (
                "prospective_selector",
                3,
                {
                    witness + "instDecidableIsHot",
                    witness + "isHot",
                    witness + "maskResidual",
                    witness + "selectHot",
                },
            ),
            "P40_005": (
                "derived_phase_action",
                4,
                {witness + "phaseNudge"},
            ),
            "P40_006": (
                "derived_clr_field",
                5,
                {
                    star + "selectedThreeBondStarCLREuler",
                    witness + "firstState",
                    witness + "proposedStep",
                    witness + "secondState",
                    witness + "thirdState",
                    witness + "writeSelected",
                },
            ),
            "P40_007": (
                "guarded_executor",
                6,
                {witness + "lawfulStep"},
            ),
            "P40_008": (
                "derived_quantity",
                7,
                {
                    witness + "aggregateTaskLoss",
                    witness + "belongsToPlasticMaskUnion",
                    witness + "firstRepresentation",
                    witness + "initialRepresentation",
                    witness + "positiveSupportGraph",
                    witness + "secondRepresentation",
                    witness + "stageAfter",
                    witness + "stageBefore",
                    witness + "stageDisplacement",
                    witness + "thirdRepresentation",
                },
            ),
            "P40_009": (
                "comparison_fixture",
                8,
                {
                    witness + "firstCouplingClosed",
                    witness + "isSevenEdgeTreeBond",
                    witness + "secondCouplingClosed",
                    witness + "thirdCouplingClosed",
                },
            ),
            "P40_010": (
                "ablation_fixture",
                9,
                {
                    witness + "connectorDeletedFirstCoupling",
                    witness + "connectorDeletedFirstCouplingClosed",
                    witness + "connectorDeletedFirstRepresentation",
                    witness + "connectorDeletedFirstState",
                    witness + "privateDeletedMiddleCoupling",
                    witness + "privateDeletedMiddleCouplingClosed",
                    witness + "privateDeletedMiddleRepresentation",
                    witness + "privateDeletedMiddleState",
                    witness + "privateDeletionTerminalCouplingClosed",
                    witness + "privateDeletionTerminalRepresentation",
                    witness + "privateDeletionTerminalState",
                    witness + "secondConnectorDeletedMiddleCoupling",
                    witness + "secondConnectorDeletedMiddleCouplingClosed",
                    witness + "secondConnectorDeletedMiddleRepresentation",
                    witness + "secondConnectorDeletedMiddleState",
                },
            ),
            "P40_011": (
                "theorem_conclusion",
                10,
                {
                    witness + "EightSiteThreeStarGuarantees",
                    witness + "sevenEdgeTreeGraph",
                },
            ),
            "P40_012": (
                "documentary_metadata",
                11,
                {
                    witness + "eightSiteThreeStarScope",
                    witness + "node_eightSiteThreeStarGuarantees",
                },
            ),
        }
        actual_non_theorem_cards = {
            card["code"]: (
                card["role"],
                card["causal_stage"],
                {
                    row["name"]
                    for row in card["declarations"]
                    if row["kind"] != "theorem"
                },
            )
            for card in manifest["cards"]
        }
        self.assertEqual(actual_non_theorem_cards, expected_non_theorem_cards)
        theorem_cards = {
            (card["code"], card["role"], card["causal_stage"])
            for card in manifest["cards"]
            for row in card["declarations"]
            if row["kind"] == "theorem"
        }
        self.assertEqual(theorem_cards, {("P40_011", "theorem_conclusion", 10)})
        self.assertEqual(
            sum(
                row["kind"] == "theorem"
                for card in manifest["cards"]
                for row in card["declarations"]
            ),
            168,
        )
        for absent_role in ("runtime_receipt", "selection_premise"):
            self.assertFalse(
                [
                    row
                    for card in manifest["cards"]
                    if card["role"] == absent_role
                    for row in card["declarations"]
                ]
            )

        stages = {
            row["name"]: card["causal_stage"]
            for card in manifest["cards"]
            for row in card["declarations"]
        }
        self.assertLess(
            stages[witness + "targetReadout"], stages[witness + "selectHot"]
        )
        self.assertLess(
            stages[witness + "hotThreshold"], stages[witness + "selectHot"]
        )
        self.assertLess(stages[witness + "selectHot"], stages[witness + "phaseNudge"])
        self.assertLess(stages[witness + "phaseNudge"], stages[witness + "proposedStep"])
        self.assertLess(stages[witness + "proposedStep"], stages[witness + "lawfulStep"])

    def test_committed_joint_process_roles_and_attack_fences_do_not_drift(self) -> None:
        path = (
            AUDIT.DEFAULT_MANIFEST.parent
            / "target_causal_two_step_clr_joint_process_opaque_audit.json"
        )
        manifest = AUDIT.validate_manifest_shape(AUDIT.read_canonical_json(path))
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(
            manifest["audit_id"],
            "OSR-TARGET-CAUSAL-TWO-STEP-CLR-JOINT-PROCESS-OPAQUE-AUDIT-V1",
        )
        self.assertEqual(
            [
                (scope["module"], scope["namespace"])
                for scope in manifest["scopes"]
            ],
            [
                (
                    "Foundation.Rung0_Substrate.TargetCausalTwoStepCLRJointProcess",
                    "Foundation.Rung0.TargetCausalTwoStepCLRJointProcess",
                ),
                (
                    "Foundation.Rung0_Substrate.TwoActualJumpAdaptiveProcess",
                    "Foundation.Rung0.TwoActualJumpAdaptiveProcess",
                ),
            ],
        )
        exemptions = {
            scope["namespace"]: {
                row["declaration"] for row in scope["exemptions"]
            }
            for scope in manifest["scopes"]
        }
        self.assertEqual(
            {namespace: len(names) for namespace, names in exemptions.items()},
            {
                "Foundation.Rung0.TargetCausalTwoStepCLRJointProcess": 49,
                "Foundation.Rung0.TwoActualJumpAdaptiveProcess": 114,
            },
        )
        generic_namespace = "Foundation.Rung0.TwoActualJumpAdaptiveProcess"
        self.assertLessEqual(
            {
                generic_namespace + ".History.proxyType",
                generic_namespace + ".History.proxyTypeEquiv",
                generic_namespace + ".JointState.proxyType",
                generic_namespace + ".JointState.proxyTypeEquiv",
                generic_namespace + ".instFintypeHistory",
                generic_namespace + ".instFintypeJointState",
            },
            exemptions[generic_namespace],
        )

        generic = "Foundation.Rung0.TwoActualJumpAdaptiveProcess."
        joint = "Foundation.Rung0.TargetCausalTwoStepCLRJointProcess."
        expected_non_theorem_cards = {
            "P41_001": (
                "primitive_data",
                0,
                {
                    generic + "History",
                    generic + "JointState",
                    generic + "Law",
                    joint + "AdaptiveJointState",
                    joint + "JointHistory",
                },
            ),
            "P41_002": (
                "derived_quantity",
                1,
                {
                    generic + "History.Terminal",
                    generic + "History.decodeCoupling",
                    generic + "History.record",
                    generic + "preCoupling",
                    joint + "endpointBondFintype",
                },
            ),
            "P41_003": (
                "derived_quantity",
                2,
                {
                    generic + "finiteExitSumClock",
                    generic + "kernelRowPMF",
                    generic + "phaseKernel",
                    generic + "phaseRow",
                },
            ),
            "P41_004": ("guarded_executor", 3, {generic + "advance"}),
            "P41_005": (
                "derived_quantity",
                4,
                {
                    generic + "controlledRow",
                    generic + "policyRow",
                    generic + "twoStepPathPMF",
                },
            ),
            "P41_006": ("derived_quantity", 5, {joint + "adaptiveStateAt"}),
            "P41_007": (
                "derived_clr_field",
                6,
                {joint + "actionOutcome", joint + "actualCLRActuator"},
            ),
            "P41_008": (
                "prospective_selector",
                7,
                {joint + "prospectivePolicy"},
            ),
            "P41_009": (
                "guard_predicate",
                8,
                {joint + "controlledActionAdmissible"},
            ),
            "P41_010": ("selection_premise", 9, {joint + "phase38Law"}),
            "P41_011": (
                "comparison_fixture",
                10,
                {
                    joint + "jointFirstState",
                    joint + "jointInitialState",
                    joint + "jointSecondState",
                },
            ),
            "P41_012": (
                "derived_quantity",
                11,
                {
                    joint + "decodeAdaptiveState",
                    joint + "desiredTwoStepPathPMF",
                    joint + "firstPhysicalClock",
                    joint + "initialPhysicalClock",
                },
            ),
            "P41_013": (
                "comparison_fixture",
                12,
                {
                    joint + "reversePhaseOnlyState",
                    joint + "reverseProbeState",
                    joint + "reverseSourceAdaptiveState",
                },
            ),
            "P41_014": ("ablation_fixture", 13, {joint + "frozenJointState"}),
            "P41_015": (
                "theorem_conclusion",
                14,
                {joint + "TargetCausalTwoStepCLRJointProcessGuarantees"},
            ),
            "P41_016": (
                "documentary_metadata",
                15,
                {
                    generic + "twoActualJumpAdaptiveProcessScope",
                    joint + "node_targetCausalTwoStepCLRJointProcessGuarantees",
                    joint + "targetCausalTwoStepCLRJointProcessScope",
                },
            ),
        }
        actual_non_theorem_cards = {
            card["code"]: (
                card["role"],
                card["causal_stage"],
                {
                    row["name"]
                    for row in card["declarations"]
                    if row["kind"] != "theorem"
                },
            )
            for card in manifest["cards"]
        }
        self.assertEqual(actual_non_theorem_cards, expected_non_theorem_cards)
        theorem_cards = {
            (card["code"], card["role"], card["causal_stage"])
            for card in manifest["cards"]
            for row in card["declarations"]
            if row["kind"] == "theorem"
        }
        self.assertEqual(theorem_cards, {("P41_015", "theorem_conclusion", 14)})
        self.assertEqual(
            sum(
                row["kind"] == "theorem"
                for card in manifest["cards"]
                for row in card["declarations"]
            ),
            85,
        )
        self.assertFalse(
            [card for card in manifest["cards"] if card["role"] == "runtime_receipt"]
        )
        self.assertEqual(
            {
                row["name"]
                for card in manifest["cards"]
                if card["role"] == "selection_premise"
                for row in card["declarations"]
            },
            {joint + "phase38Law"},
        )

        expected_load_bearing_paths = {
            "Foundation/Rung0_Substrate/Bessel.lean",
            "Foundation/Rung0_Substrate/CLR.lean",
            "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
            "Foundation/Rung0_Substrate/DyadicKuramotoGeneratorDynkinBinding.lean",
            "Foundation/Rung0_Substrate/FiniteNoisyOscillatorThermodynamics.lean",
            "Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean",
            "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
            "Foundation/Rung0_Substrate/Kuramoto.lean",
            "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
            "Foundation/Rung0_Substrate/OscillatorLearningRealizationBridge.lean",
            "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
            "Foundation/Rung0_Substrate/SequentialAddressedLearning.lean",
            "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
            "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRJointProcess.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRPhysics.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRWitness.lean",
            "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean",
            "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/EXPLICIT_WITNESS_BLIND_DEFINITION_AUDIT.md",
            "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/PHASE0_DECLARATION_AUDIT.md",
        }
        self.assertEqual(
            set(manifest["load_bearing_source_paths"]), expected_load_bearing_paths
        )
        direct_scientific_definition_owners = {
            "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
            "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
            "Foundation/Rung0_Substrate/SparseNoisyOscillatorThermodynamics.lean",
            "Foundation/Rung0_Substrate/SparseOscillatorFluctuationTheorem.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRJointProcess.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRPhysics.lean",
            "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRWitness.lean",
            "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean",
        }
        self.assertLessEqual(
            direct_scientific_definition_owners,
            set(manifest["load_bearing_source_paths"]),
        )
        self.assertLessEqual(
            direct_scientific_definition_owners,
            {row["path"] for row in manifest["source_bindings"]},
        )

        rows = {
            row["name"]: row
            for card in manifest["cards"]
            for row in card["declarations"]
        }

        def assert_fence(
            name: str,
            *,
            required: set[str] | None = None,
            forbidden: set[str] | None = None,
        ) -> None:
            self.assertLessEqual(
                required or set(), set(rows[name]["required_dependencies"])
            )
            self.assertLessEqual(
                forbidden or set(), set(rows[name]["forbidden_dependencies"])
            )

        assert_fence(
            generic + "phaseKernel",
            required={generic + "finiteExitSumClock", generic + "preCoupling"},
            forbidden={generic + "advance", joint + "*"},
        )
        assert_fence(
            generic + "controlledRow",
            required={generic + "advance", generic + "phaseRow"},
            forbidden={joint + "*"},
        )
        assert_fence(
            generic + "twoStepPathPMF",
            required={generic + "policyRow"},
            forbidden={
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.stagedPhysicalRateProduct",
                joint + "*",
            },
        )
        assert_fence(
            joint + "prospectivePolicy",
            required={
                generic + "History.decodeCoupling",
                joint + "actualCLRActuator",
                "Foundation.Rung0.TargetCausalTwoStepCLRWitness.selectBond",
            },
            forbidden={
                joint + "actionOutcome",
                joint + "controlledActionAdmissible",
                "Foundation.Rung0.TargetCausalTwoStepCLRWitness.lawfulTargetCausalStep",
                "Foundation.Rung0.TargetCausalTwoStepCLRWitness.targetPhaseNudge",
            },
        )
        assert_fence(
            joint + "controlledActionAdmissible",
            required={
                joint + "actionOutcome",
                joint + "adaptiveStateAt",
                "Foundation.Rung0.TargetCausalTwoStepCLRWitness.lawfulTargetCausalStep",
            },
            forbidden={
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.stagedPhysicalRateProduct",
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.targetNudgedRates",
            },
        )
        assert_fence(
            joint + "phase38Law",
            required={
                generic + "Law",
                joint + "actualCLRActuator",
                joint + "controlledActionAdmissible",
                joint + "prospectivePolicy",
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.targetNudgedRates",
            },
            forbidden={
                joint + "desiredTwoStepPathPMF",
                joint + "frozenJointState",
                joint + "jointFirstState",
                joint + "jointSecondState",
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.stagedPhysicalRateProduct",
            },
        )
        assert_fence(
            joint + "desiredTwoStepPathPMF",
            required={
                generic + "twoStepPathPMF",
                joint + "jointInitialState",
                joint + "phase38Law",
            },
            forbidden={
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.stagedPhysicalRateProduct",
                "Foundation.Rung0.addressedDeltaUpdate",
            },
        )
        assert_fence(
            joint + "frozenJointState",
            forbidden={
                joint + "actualCLRActuator",
                "Foundation.Rung0.CLRCouplingFieldDynamics.CouplingField",
            },
        )
        assert_fence(
            joint + "targetCausalTwoStepCLRJointProcessGuarantees",
            required={
                generic + "controlledRow_normalized",
                joint + "desiredTwoStepPathPMF_exact",
                joint + "desiredTwoStepPathPMF_positive",
                joint + "first_joint_advance",
                joint + "forward_offPolicy_mass_positive",
                joint + "frozen_all_actions_never_admissible",
                joint + "frozen_every_outcome_preserves_coupling",
                joint + "frozen_every_outcome_preserves_history",
                joint + "initial_uniformization_selfLoop_no_write",
                joint + "jointSecond_absorbing_every_action",
                joint + "second_joint_advance",
                joint + "selected_reverse_advance_is_phaseOnly",
                joint + "selected_reverse_mass_positive",
                joint + "selected_reverse_not_admissible",
            },
            forbidden={
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.stagedPhysicalRateProduct",
                "Foundation.Rung0.TargetCausalTwoStepCLRPhysics.targetCausalTwoStepCompositeGuarantees",
                "Foundation.Rung0.addressedDeltaUpdate",
            },
        )

        theorem_names = {
            row["name"]
            for card in manifest["cards"]
            for row in card["declarations"]
            if row["kind"] == "theorem"
        }
        self.assertLessEqual(
            {
                generic + "advance_self",
                generic + "controlledRow_normalized",
                generic + "controlledRow_terminal",
                generic + "twoStepPathPMF_apply",
                joint + "forward_offPolicy_mass_positive",
                joint + "frozen_every_outcome_preserves_history",
                joint + "initial_uniformization_selfLoop_no_write",
                joint + "jointSecond_absorbing_every_action",
                joint + "reverse_offPolicy_mass_positive",
                joint + "selected_reverse_advance_is_phaseOnly",
                joint + "selected_reverse_not_admissible",
            },
            theorem_names,
        )
        raw_card = next(card for card in manifest["cards"] if card["code"] == "P41_001")
        self.assertIn("raw", (raw_card["opaque_description"] + raw_card["reveal"]).lower())
        self.assertIn("not intrinsically accepted", raw_card["reveal"].lower())

    def test_joint_process_source_keeps_prestate_and_total_row_branch_order(self) -> None:
        generic_source = (
            ROOT
            / "Foundation/Rung0_Substrate/TwoActualJumpAdaptiveProcess.lean"
        ).read_text(encoding="utf-8")
        joint_source = (
            ROOT
            / "Foundation/Rung0_Substrate/TargetCausalTwoStepCLRJointProcess.lean"
        ).read_text(encoding="utf-8")

        def block(source: str, start: str, end: str) -> str:
            first = source.index(start)
            return source[first : source.index(end, first)]

        phase_kernel = block(
            generic_source,
            "noncomputable def phaseKernel",
            "/-- The normalized frozen-pre-field phase row.",
        )
        self.assertIn("law.phaseRates (preCoupling law state)", phase_kernel)
        self.assertIn("finiteExitSumClock rates", phase_kernel)
        self.assertNotIn("law.actuator", phase_kernel)
        self.assertNotIn("advance", phase_kernel)

        advance = block(
            generic_source,
            "noncomputable def advance",
            "/-- A normalized row exists for every action and every history.",
        )
        terminal = advance.index("if state.history.Terminal")
        self_loop = advance.index("else if next = state.phase")
        accepted = advance.index("else if action = law.policy state")
        record = advance.index("state.history.record")
        self.assertLess(terminal, self_loop)
        self.assertLess(self_loop, accepted)
        self.assertLess(accepted, record)

        controlled = block(
            generic_source,
            "noncomputable def controlledRow",
            "/-- Closing the controlled rows with a separate pre-state policy",
        )
        self.assertIn("if state.history.Terminal then PMF.pure state", controlled)
        self.assertIn("(phaseRow law state).map (advance law action state)", controlled)
        self.assertNotIn("filter", controlled)

        path_pmf = block(
            generic_source,
            "noncomputable def twoStepPathPMF",
            "@[simp] theorem twoStepPathPMF_apply",
        )
        self.assertEqual(path_pmf.count(".bind"), 2)
        self.assertNotIn(".rate", path_pmf)
        self.assertNotIn("stagedPhysicalRateProduct", path_pmf)

        policy = block(
            joint_source,
            "noncomputable def prospectivePolicy",
            "/-- Phase 38 as one total controlled law.",
        )
        self.assertIn("state.history.decodeCoupling", policy)
        for destination_name in ("after", "next", "actionOutcome", "lawfulTargetCausalStep"):
            self.assertNotIn(destination_name, policy)

        desired_path = block(
            joint_source,
            "noncomputable def desiredTwoStepPathPMF",
            "theorem desiredTwoStepPathPMF_exact",
        )
        self.assertIn("twoStepPathPMF phase38Law jointInitialState", desired_path)
        self.assertNotIn(".rate", desired_path)
        self.assertNotIn("stagedPhysicalRateProduct", desired_path)

    def test_committed_size_parametric_star_chain_roles_do_not_drift(self) -> None:
        path = (
            AUDIT.DEFAULT_MANIFEST.parent
            / "size_parametric_star_chain_clr_opaque_audit.json"
        )
        manifest = AUDIT.validate_manifest_shape(AUDIT.read_canonical_json(path))
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
        self.assertEqual(
            manifest["audit_id"],
            "OSR-SIZE-PARAMETRIC-STAR-CHAIN-CLR-OPAQUE-AUDIT-V1",
        )
        self.assertEqual(
            set(manifest["load_bearing_source_paths"]),
            {
                "Foundation/Rung0_Substrate/Bessel.lean",
                "Foundation/Rung0_Substrate/CLR.lean",
                "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
                "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
                "Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean",
                "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
                "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
                "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
                "Foundation/Rung0_Substrate/ThreeBondStarCLRCouplingFieldDynamics.lean",
                "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/EXPLICIT_WITNESS_BLIND_DEFINITION_AUDIT.md",
                "docs/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-28/PHASE0_DECLARATION_AUDIT.md",
            },
        )
        direct_scientific_definition_owners = {
            "Foundation/Rung0_Substrate/Bessel.lean",
            "Foundation/Rung0_Substrate/CLR.lean",
            "Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean",
            "Foundation/Rung0_Substrate/DegreeThreeStarChain.lean",
            "Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean",
            "Foundation/Rung0_Substrate/OnlineAddressedLearning.lean",
            "Foundation/Rung0_Substrate/RetentionPlasticity.lean",
            "Foundation/Rung0_Substrate/SizeParametricStarChainCLRWitness.lean",
            "Foundation/Rung0_Substrate/ThreeBondStarCLRCouplingFieldDynamics.lean",
        }
        self.assertEqual(
            direct_scientific_definition_owners
            & set(manifest["load_bearing_source_paths"]),
            direct_scientific_definition_owners,
        )
        self.assertEqual(
            direct_scientific_definition_owners
            & {row["path"] for row in manifest["source_bindings"]},
            direct_scientific_definition_owners,
        )

        witness = "Foundation.Rung0.SizeParametricStarChainCLRWitness."
        expected_non_theorem_cards = {
            "P42_001": (
                "primitive_data",
                0,
                {
                    witness + "CouplingRepresentation",
                    witness + "Stage",
                    witness + "a",
                    witness + "commonGain",
                    witness + "instDecidableTaskEven",
                    witness + "taskEven",
                },
            ),
            "P42_002": (
                "derived_quantity",
                1,
                {
                    witness + "b",
                    witness + "cycleRadius",
                    witness + "d",
                    witness + "edgeCodeAt",
                    witness + "edgeField",
                    witness + "edgeFirst",
                    witness + "edgeSecond",
                    witness + "initialCoupling",
                    witness + "initialEdgeValue",
                    witness + "maskCue",
                    witness + "nextTask",
                    witness + "rho",
                    witness + "taskAlignmentNat",
                    witness + "taskBaseNat",
                    witness + "taskSignNat",
                },
            ),
            "P42_003": (
                "empirical_bridge",
                2,
                {witness + "hotThreshold", witness + "targetReadout"},
            ),
            "P42_004": (
                "prospective_selector",
                3,
                {
                    witness + "instDecidableIsHot",
                    witness + "isHot",
                    witness + "maskResidual",
                    witness + "selectUniqueHot",
                },
            ),
            "P42_005": (
                "derived_phase_action",
                3,
                {witness + "phaseClamp"},
            ),
            "P42_006": (
                "comparison_fixture",
                3,
                {
                    witness + "aggregateScheduledSquaredError",
                    witness + "connectorLevelAt",
                    witness + "kappa",
                    witness + "kappaSquareSum",
                    witness + "privateLevelAt",
                    witness + "scheduledEdgeLevel",
                    witness + "scheduledError",
                    witness + "scheduledField",
                    witness + "writeEdgeLevels",
                },
            ),
            "P42_007": (
                "derived_clr_field",
                5,
                {witness + "actualField", witness + "selectedTaskCLREuler"},
            ),
            "P42_008": (
                "derived_quantity",
                6,
                {witness + "aggregateActualSquaredError"},
            ),
            "P42_009": (
                "ablation_fixture",
                6,
                {
                    witness + "gatedActuatorUpdate",
                    witness + "withoutForwardConnectorCLREuler",
                    witness + "withoutForwardConnectorCue",
                    witness + "withoutForwardConnectorError",
                    witness + "withoutForwardConnectorField",
                    witness + "withoutPrivateSpokeCLREuler",
                    witness + "withoutPrivateSpokeCue",
                    witness + "withoutPrivateSpokeError",
                    witness + "withoutPrivateSpokeField",
                    witness + "withoutPrivateSpokeFollowupField",
                },
            ),
            "P42_010": (
                "documentary_metadata",
                8,
                {
                    witness + "node_aggregateActualSquaredError_total_drop",
                    witness + "sizeParametricStarChainCLRScope",
                },
            ),
        }
        actual_non_theorem_cards = {
            card["code"]: (
                card["role"],
                card["causal_stage"],
                {
                    row["name"]
                    for row in card["declarations"]
                    if row["kind"] != "theorem"
                },
            )
            for card in manifest["cards"]
            if any(row["kind"] != "theorem" for row in card["declarations"])
        }
        self.assertEqual(actual_non_theorem_cards, expected_non_theorem_cards)
        theorem_cards = {
            (card["code"], card["role"], card["causal_stage"])
            for card in manifest["cards"]
            for row in card["declarations"]
            if row["kind"] == "theorem"
        }
        self.assertEqual(theorem_cards, {("P42_011", "theorem_conclusion", 7)})
        self.assertEqual(
            sum(
                row["kind"] == "theorem"
                for card in manifest["cards"]
                for row in card["declarations"]
            ),
            167,
        )
        self.assertEqual(len(manifest["scopes"]), 1)
        self.assertEqual(len(manifest["scopes"][0]["exemptions"]), 120)
        for absent_role in ("runtime_receipt", "selection_premise"):
            self.assertFalse(
                [
                    row
                    for card in manifest["cards"]
                    if card["role"] == absent_role
                    for row in card["declarations"]
                ]
            )

        rows = {
            row["name"]: row
            for card in manifest["cards"]
            for row in card["declarations"]
        }
        root = "Foundation.Rung0."
        self.assertEqual(
            set(rows[witness + "actualField"]["required_dependencies"]),
            {
                witness + "initialCoupling",
                witness + "selectUniqueHot",
                witness + "selectedTaskCLREuler",
            },
        )
        self.assertTrue(
            {
                witness + "commonGain",
                witness + "scheduledField",
                witness + "withoutForwardConnectorField",
                witness + "withoutPrivateSpokeField",
                root + "addressedDeltaUpdate",
            }.issubset(rows[witness + "actualField"]["forbidden_dependencies"])
        )
        self.assertEqual(
            set(rows[witness + "selectedTaskCLREuler"]["required_dependencies"]),
            {
                witness + "phaseClamp",
                root
                + "ThreeBondStarCLRCouplingFieldDynamics.selectedThreeBondStarCLREuler",
            },
        )
        self.assertTrue(
            {
                witness + "commonGain",
                witness + "maskResidual",
                witness + "scheduledField",
                witness + "selectUniqueHot",
                witness + "targetReadout",
                root + "addressedDeltaUpdate",
            }.issubset(
                rows[witness + "selectedTaskCLREuler"]["forbidden_dependencies"]
            )
        )
        self.assertEqual(
            set(rows[witness + "selectUniqueHot"]["required_dependencies"]),
            {
                witness + "hotThreshold",
                witness + "isHot",
                witness + "maskResidual",
            },
        )
        self.assertEqual(
            set(
                rows[witness + "aggregateActualSquaredError_total_drop"][
                    "required_dependencies"
                ]
            ),
            {
                witness + "actualField",
                witness + "aggregateActualSquaredError",
                witness + "aggregateActualSquaredError_initial",
                witness + "aggregateActualSquaredError_terminal",
            },
        )
        self.assertEqual(
            set(
                rows[witness + "n100_initialCoupling_has_no_inert_site"][
                    "required_dependencies"
                ]
            ),
            {witness + "initialCoupling_every_site_active"},
        )
        self.assertEqual(
            set(rows[witness + "n100_actual_total_drop"]["required_dependencies"]),
            {
                witness + "n100_actual_initial_squared_error",
                witness + "n100_actual_terminal_squared_error",
            },
        )
        self.assertEqual(
            set(
                rows[witness + "withoutForwardConnector_selector_halts"][
                    "required_dependencies"
                ]
            ),
            {witness + "selectUniqueHot", witness + "withoutForwardConnectorField"},
        )
        self.assertEqual(
            set(
                rows[witness + "withoutPrivateSpoke_selector_continues"][
                    "required_dependencies"
                ]
            ),
            {witness + "selectUniqueHot", witness + "withoutPrivateSpokeField"},
        )

        stages = {
            row["name"]: card["causal_stage"]
            for card in manifest["cards"]
            for row in card["declarations"]
        }
        self.assertLess(
            stages[witness + "targetReadout"], stages[witness + "selectUniqueHot"]
        )
        self.assertLess(
            stages[witness + "hotThreshold"], stages[witness + "selectUniqueHot"]
        )
        self.assertLess(
            stages[witness + "selectUniqueHot"], stages[witness + "actualField"]
        )
        self.assertLess(
            stages[witness + "phaseClamp"], stages[witness + "actualField"]
        )
        self.assertLess(
            stages[witness + "actualField"],
            stages[witness + "aggregateActualSquaredError"],
        )
        self.assertLess(
            stages[witness + "aggregateActualSquaredError_total_drop"],
            stages[witness + "node_aggregateActualSquaredError_total_drop"],
        )

    def test_sealed_manifest_without_semantic_report_fails(self) -> None:
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(self.manifest))
        with self.assertRaisesRegex(AUDIT.AuditError, "requires a Lean semantic report"):
            AUDIT.validate_repository(self.root, self.manifest_path)

    def test_duplicate_and_noncanonical_json_fail(self) -> None:
        self.manifest_path.write_text(
            '{"audit_id":"ONE","audit_id":"TWO"}\n', encoding="utf-8"
        )
        with self.assertRaisesRegex(AUDIT.AuditError, "duplicate JSON key"):
            AUDIT.read_canonical_json(self.manifest_path)
        self.manifest_path.write_text(
            '{"audit_id": "ONE"}\n', encoding="utf-8"
        )
        with self.assertRaisesRegex(AUDIT.AuditError, "not canonical pretty JSON"):
            AUDIT.read_canonical_json(self.manifest_path)

    def test_unknown_manifest_field_fails_closed(self) -> None:
        self.manifest["scientific_credit"] = False
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "keys must be exact"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_schema_downgrade_and_module_source_repoint_fail(self) -> None:
        downgraded = copy.deepcopy(self.manifest)
        downgraded["schema_version"] = 1
        with self.assertRaisesRegex(AUDIT.AuditError, "schema_version"):
            AUDIT.validate_manifest_shape(downgraded)

        repointed = copy.deepcopy(self.manifest)
        repointed["scopes"][0]["source_path"] = "Foundation/Fake.lean"
        with self.assertRaisesRegex(AUDIT.AuditError, "canonical source"):
            AUDIT.validate_manifest_shape(repointed)

    def test_sealed_manifest_requires_validator_probe_allowlist_and_build_bindings(self) -> None:
        for required in sorted(AUDIT.COMMON_REQUIRED_SEALED_BINDINGS):
            attacked = copy.deepcopy(self.manifest)
            attacked["source_bindings"] = [
                row for row in attacked["source_bindings"] if row["path"] != required
            ]
            with self.subTest(required=required), self.assertRaisesRegex(
                AUDIT.AuditError, "missing required audit/build custody bindings"
            ):
                AUDIT.validate_manifest_shape(attacked)

    def test_sealed_manifest_requires_load_bearing_and_scoped_source_bindings(self) -> None:
        attacked = copy.deepcopy(self.manifest)
        attacked["load_bearing_source_paths"] = []
        with self.assertRaisesRegex(AUDIT.AuditError, "load-bearing source paths"):
            AUDIT.validate_manifest_shape(attacked)

        attacked = copy.deepcopy(self.manifest)
        attacked["load_bearing_source_paths"] = []
        attacked["status"] = "provisional"
        attacked["placeholders"] = [
            {"id": "P_001", "reason": "Source custody is not sealed."}
        ]
        AUDIT.validate_manifest_shape(attacked)

        extra_relative = "Foundation/Unlabeled.lean"
        attacked = copy.deepcopy(self.manifest)
        attacked["source_bindings"] = sorted(
            [
                *attacked["source_bindings"],
                source_binding(extra_relative, b"def Unlabeled := 0\n"),
            ],
            key=lambda row: row["path"],
        )
        with self.assertRaisesRegex(AUDIT.AuditError, "unlabeled"):
            AUDIT.validate_manifest_shape(attacked)

    def test_source_inventory_covers_indent_public_mutual_and_lemma(self) -> None:
        content = (
            b"namespace Foundation.Target\n"
            b"  public def Seed := 1\n"
            b"  def Seed' := Seed\n"
            b"mutual\n"
            b"  def Even (n : Nat) := n = 0\n"
            b"  def Odd (n : Nat) := n = 1\n"
            b"end\n"
            b"  lemma Contract : Seed = 1 := rfl\n"
            b"end Foundation.Target\n"
        )
        (self.root / SOURCE_RELATIVE).write_bytes(content)
        inventory = AUDIT.source_declaration_inventory(
            self.root, self.manifest["scopes"][0]
        )
        self.assertEqual(
            inventory,
            {
                "Foundation.Target.Contract": "theorem",
                "Foundation.Target.Even": "def",
                "Foundation.Target.Odd": "def",
                "Foundation.Target.Seed": "def",
                "Foundation.Target.Seed'": "def",
            },
        )

    def test_source_inventory_tracks_nested_namespace_section_and_mutual_blocks(self) -> None:
        content = (
            b"namespace Foundation.Target\n"
            b"def Outer := 1\n"
            b"inductive RawHistory where\n"
            b"  | root\n"
            b"  | one (payload : Bool)\n"
            b"deriving DecidableEq, Fintype\n"
            b"namespace ManualCarrier\n"
            b"def proxyType := Nat\n"
            b"def proxyTypeEquiv := True\n"
            b"end ManualCarrier\n"
            b"namespace Nested\n"
            b"section LocalProofs\n"
            b"mutual\n"
            b"def Even (n : Nat) := n = 0\n"
            b"def Odd (n : Nat) := n = 1\n"
            b"end\n"
            b"theorem Deep : Even 0 := rfl\n"
            b"end LocalProofs\n"
            b"end Nested\n"
            b"def Tail := Outer + 1\n"
            b"end Foundation.Target\n"
        )
        (self.root / SOURCE_RELATIVE).write_bytes(content)
        inventory = AUDIT.source_declaration_inventory(
            self.root, self.manifest["scopes"][0]
        )
        self.assertEqual(
            inventory,
            {
                "Foundation.Target.Nested.Deep": "theorem",
                "Foundation.Target.Nested.Even": "def",
                "Foundation.Target.Nested.Odd": "def",
                "Foundation.Target.ManualCarrier.proxyType": "def",
                "Foundation.Target.ManualCarrier.proxyTypeEquiv": "def",
                "Foundation.Target.Outer": "def",
                "Foundation.Target.RawHistory": "inductive",
                "Foundation.Target.Tail": "def",
            },
        )

    def test_source_inventory_rejects_namespace_stack_and_scope_escape(self) -> None:
        attacks = {
            (
                "namespace Foundation.Target\n"
                "namespace Nested\n"
                "def Deep := 1\n"
                "end Wrong\n"
                "end Foundation.Target\n"
            ): "mismatched Lean end label",
            (
                "namespace Foundation.Other\n"
                "def Escaped := 1\n"
                "end Foundation.Other\n"
            ): "outside scoped namespace",
            (
                "namespace Foundation.Target\n"
                "def Unclosed := 1\n"
            ): "unterminated Lean namespace/block stack",
            (
                "namespace Foundation.Target\n"
                "def Nested.Hidden := 1\n"
                "end Foundation.Target\n"
            ): "unsupported or anonymous source declaration",
        }
        for content, message in attacks.items():
            with self.subTest(message=message):
                (self.root / SOURCE_RELATIVE).write_text(content, encoding="utf-8")
                with self.assertRaisesRegex(AUDIT.AuditError, message):
                    AUDIT.source_declaration_inventory(
                        self.root, self.manifest["scopes"][0]
                    )

    def test_source_inventory_rejects_private_local_scoped_axiom_and_example(self) -> None:
        attacks = {
            "private def Hidden := 1\n": "access.*private",
            "local instance : Inhabited Nat := inferInstance\n": "unsupported or anonymous",
            "scoped instance : Inhabited Nat := inferInstance\n": "unsupported or anonymous",
            "axiom oracle : True\n": "unsupported or anonymous",
            "constant oracle : Nat\n": "unsupported or anonymous",
            "example : True := True.intro\n": "unsupported or anonymous",
        }
        for attack, message in attacks.items():
            with self.subTest(attack=attack):
                (self.root / SOURCE_RELATIVE).write_text(
                    "namespace Foundation.Target\n"
                    + attack
                    + "end Foundation.Target\n",
                    encoding="utf-8",
                )
                with self.assertRaisesRegex(AUDIT.AuditError, message):
                    AUDIT.source_declaration_inventory(
                        self.root, self.manifest["scopes"][0]
                    )

    def test_source_inventory_ignores_declaration_words_in_comments_and_strings(self) -> None:
        (self.root / SOURCE_RELATIVE).write_text(
            "namespace Foundation.Target\n"
            "-- def LineGhost := 0\n"
            "/- theorem BlockGhost : False := by contradiction -/\n"
            "def Seed : String := \"axiom StringGhost : False\"\n"
            "end Foundation.Target\n",
            encoding="utf-8",
        )
        self.assertEqual(
            AUDIT.source_declaration_inventory(
                self.root, self.manifest["scopes"][0]
            ),
            {"Foundation.Target.Seed": "def"},
        )

    def test_source_inventory_rejects_new_hidden_theorem_independently_of_report(self) -> None:
        (self.root / SOURCE_RELATIVE).write_bytes(
            SOURCE.replace(
                b"end Foundation.Target\n",
                b"theorem Smuggled : True := True.intro\nend Foundation.Target\n",
            )
        )
        with self.assertRaisesRegex(AUDIT.AuditError, "unclassified.*Smuggled"):
            AUDIT.verify_source_declaration_inventory(self.root, self.manifest)

    def test_source_authored_auto_looking_name_cannot_hide_as_exemption(self) -> None:
        (self.root / SOURCE_RELATIVE).write_bytes(
            SOURCE.replace(
                b"end Foundation.Target\n",
                b"def proof_payload := 7\nend Foundation.Target\n",
            )
        )
        attacked = copy.deepcopy(self.manifest)
        attacked["scopes"][0]["exemptions"] = [
            {
                "declaration": "Foundation.Target.proof_payload",
                "reason": "Hostile attempt to disguise an authored definition.",
            }
        ]
        with self.assertRaisesRegex(AUDIT.AuditError, "unclassified.*proof_payload"):
            AUDIT.verify_source_declaration_inventory(self.root, attacked)

    def test_module_qualified_scopes_allow_nested_namespaces_without_aliasing(self) -> None:
        nested_relative = "Foundation/Nested.lean"
        nested_source = (
            b"namespace Foundation.Target.Nested\n"
            b"def Deep := 3\n"
            b"end Foundation.Target.Nested\n"
        )
        nested_path = self.root / nested_relative
        nested_path.write_bytes(nested_source)
        nested_binding = source_binding(nested_relative, nested_source)
        self.manifest["source_bindings"] = sorted(
            [*self.manifest["source_bindings"], nested_binding],
            key=lambda row: row["path"],
        )
        self.manifest["load_bearing_source_paths"] = sorted(
            [*self.manifest["load_bearing_source_paths"], nested_relative]
        )
        self.manifest["scopes"] = sorted(
            [
                *self.manifest["scopes"],
                {
                    "exemptions": [],
                    "module": "Foundation.Nested",
                    "namespace": "Foundation.Target.Nested",
                    "source_path": nested_relative,
                },
            ],
            key=lambda row: (row["module"], row["namespace"]),
        )
        self.manifest["cards"].append(
            card(
                "TC_004",
                "derived_quantity",
                1,
                declaration("Foundation.Target.Nested.Deep", "def"),
            )
        )
        AUDIT.validate_manifest_shape(self.manifest)
        AUDIT.verify_source_declaration_inventory(self.root, self.manifest)

    def test_same_compiled_module_cannot_be_split_into_ambiguous_scopes(self) -> None:
        attacked = copy.deepcopy(self.manifest)
        attacked["scopes"].append(
            {
                "exemptions": [],
                "module": "Foundation.Target",
                "namespace": "Foundation.Target.Nested",
                "source_path": SOURCE_RELATIVE,
            }
        )
        attacked["scopes"] = sorted(
            attacked["scopes"], key=lambda row: (row["module"], row["namespace"])
        )
        with self.assertRaisesRegex(AUDIT.AuditError, "compiled module only once"):
            AUDIT.validate_manifest_shape(attacked)

    def test_semantic_report_cannot_move_nested_declaration_to_broad_scope(self) -> None:
        nested_relative = "Foundation/Nested.lean"
        nested_source = (
            b"namespace Foundation.Target.Nested\n"
            b"def Deep := 3\n"
            b"end Foundation.Target.Nested\n"
        )
        (self.root / nested_relative).write_bytes(nested_source)
        nested_binding = source_binding(nested_relative, nested_source)
        self.manifest["source_bindings"] = sorted(
            [*self.manifest["source_bindings"], nested_binding],
            key=lambda row: row["path"],
        )
        self.manifest["load_bearing_source_paths"] = sorted(
            [*self.manifest["load_bearing_source_paths"], nested_relative]
        )
        self.manifest["scopes"] = sorted(
            [
                *self.manifest["scopes"],
                {
                    "exemptions": [],
                    "module": "Foundation.Nested",
                    "namespace": "Foundation.Target.Nested",
                    "source_path": nested_relative,
                },
            ],
            key=lambda row: (row["module"], row["namespace"]),
        )
        deep = declaration("Foundation.Target.Nested.Deep", "def")
        self.manifest["cards"].append(
            card("TC_004", "derived_quantity", 1, deep)
        )
        self.report = report_fixture(
            self.manifest, self.manifest["source_bindings"]
        )
        self.report["cards"].append(
            {
                "code": "TC_004",
                "declarations": ["Foundation.Target.Nested.Deep"],
                "role": "derived_quantity",
            }
        )
        self.report["declarations"].append(
            {
                "audited_transitive_dependencies": [],
                "axioms": [],
                "external_direct_foundation_dependencies": [],
                "kind": "def",
                "name": "Foundation.Target.Nested.Deep",
            }
        )
        self.report["declarations"] = sorted(
            self.report["declarations"], key=lambda row: row["name"]
        )
        self.report["scopes"][0]["declarations"].append(
            "Foundation.Target.Nested.Deep"
        )
        self.report["scopes"][0]["declarations"].sort()
        self.report["scopes"].append(
            {
                "declarations": [],
                "module": "Foundation.Nested",
                "namespace": "Foundation.Target.Nested",
            }
        )
        self.report["scopes"] = sorted(
            self.report["scopes"], key=lambda row: (row["module"], row["namespace"])
        )
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "scope/source ownership"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_provisional_status_requires_blockers_and_never_accepts_a_report(self) -> None:
        self.manifest["status"] = "provisional"
        self.manifest["placeholders"] = []
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "must enumerate its blockers"):
            AUDIT.validate_repository(
                self.root,
                self.manifest_path,
                provisional_shape_only=True,
            )
        self.manifest["placeholders"] = [
            {"id": "P_001", "reason": "The semantic inventory is unfinished."}
        ]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "cannot consume a semantic report"):
            AUDIT.validate_repository(
                self.root,
                self.manifest_path,
                self.report_path,
                provisional_shape_only=True,
            )

    def test_source_byte_hash_and_blob_drift_fail(self) -> None:
        self.write_artifacts()
        (self.root / SOURCE_RELATIVE).write_bytes(SOURCE + b"-- drift\n")
        with self.assertRaisesRegex(AUDIT.AuditError, "source binding mismatch"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )
        (self.root / SOURCE_RELATIVE).write_bytes(SOURCE)
        self.manifest["source_bindings"][0]["git_blob_oid"] = "0" * 40
        self.report["source_bindings"][0]["git_blob_oid"] = "0" * 40
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "git_blob_oid"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_traversal_and_symlink_source_paths_fail(self) -> None:
        escaped = copy.deepcopy(self.manifest)
        escaped["source_bindings"][0]["path"] = "../Target.lean"
        escaped["scopes"][0]["source_path"] = "../Target.lean"
        with self.assertRaisesRegex(AUDIT.AuditError, "repository-relative path"):
            AUDIT.validate_manifest_shape(escaped)

        linked_binding = source_binding("Linked/Target.lean", SOURCE)
        linked_bindings = sorted(
            [
                copy.deepcopy(row)
                for row in self.manifest["source_bindings"]
                if row["path"] != SOURCE_RELATIVE
            ]
            + [linked_binding],
            key=lambda row: row["path"],
        )
        self.manifest["source_bindings"] = linked_bindings
        self.manifest["load_bearing_source_paths"] = ["Linked/Target.lean"]
        self.manifest["fresh_build_target"] = "Linked.Target"
        self.manifest["scopes"][0]["module"] = "Linked.Target"
        self.manifest["scopes"][0]["source_path"] = "Linked/Target.lean"
        self.report["source_bindings"] = copy.deepcopy(linked_bindings)
        self.report["fresh_build_target"] = "Linked.Target"
        self.report["load_bearing_source_paths"] = ["Linked/Target.lean"]
        self.report["scopes"][0]["module"] = "Linked.Target"
        (self.root / "Linked").symlink_to(
            self.root / "Foundation", target_is_directory=True
        )
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "traverses a symlink"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_card_sequence_role_and_declaration_bijection_attacks_fail(self) -> None:
        attacks: list[tuple[dict[str, object], str]] = []
        gap = copy.deepcopy(self.manifest)
        gap["cards"][2]["code"] = "TC_004"
        attacks.append((gap, "contiguous"))
        bad_role = copy.deepcopy(self.manifest)
        bad_role["cards"][0]["role"] = "learning"
        attacks.append((bad_role, "fixed vocabulary"))
        duplicate = copy.deepcopy(self.manifest)
        extra = copy.deepcopy(duplicate["cards"][2])
        extra["code"] = "TC_004"
        duplicate["cards"].append(extra)
        attacks.append((duplicate, "classified more than once"))
        for attacked, message in attacks:
            with self.subTest(message=message), self.assertRaisesRegex(
                AUDIT.AuditError, message
            ):
                AUDIT.validate_manifest_shape(attacked)

    def test_scope_inventory_rejects_hidden_or_missing_declarations(self) -> None:
        hidden = copy.deepcopy(self.report)
        hidden["scopes"][0]["declarations"].append("Foundation.Target.Unclassified")
        hidden["declarations"].append(
            {
                "audited_transitive_dependencies": [],
                "axioms": [],
                "external_direct_foundation_dependencies": [],
                "kind": "def",
                "name": "Foundation.Target.Unclassified",
            }
        )
        self.report = hidden
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "ownership mismatch"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

        self.report = report_fixture(self.manifest, self.bindings)
        self.report["scopes"][0]["declarations"].remove("Foundation.Target.Step")
        self.report["declarations"] = [
            row
            for row in self.report["declarations"]
            if row["name"] != "Foundation.Target.Step"
        ]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "missing"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_role_projection_and_declaration_kind_drift_fail(self) -> None:
        self.report["cards"][1]["role"] = "selection_premise"
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "projection does not match"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )
        self.report = report_fixture(self.manifest, self.bindings)
        next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Step"
        )["kind"] = "opaque"
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "kind mismatch"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_nonkernel_theorem_cannot_leave_theorem_conclusion_role(self) -> None:
        attacked = copy.deepcopy(self.manifest)
        attacked["cards"].append(
            card(
                "TC_004",
                "derived_quantity",
                3,
                declaration("Foundation.Target.NonKernel", "theorem"),
            )
        )
        with self.assertRaisesRegex(
            AUDIT.AuditError,
            "all theorem declarations must live on theorem_conclusion cards",
        ):
            AUDIT.validate_manifest_shape(attacked)

    def test_dependency_addition_and_removal_fail(self) -> None:
        step = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Step"
        )
        step["external_direct_foundation_dependencies"].append(
            "Foundation.Task.Target"
        )
        step["external_direct_foundation_dependencies"].sort()
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "external Foundation dependency drift"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

        self.report = report_fixture(self.manifest, self.bindings)
        contract = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Contract"
        )
        contract["audited_transitive_dependencies"].remove(
            "Foundation.Target.Step"
        )
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "audited dependency drift"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_required_and_forbidden_dependency_constraints_bite(self) -> None:
        step_manifest = self.manifest["cards"][1]["declarations"][0]
        step_report = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Step"
        )
        step_manifest["expected_external_foundation_dependencies"] = [
            "Foundation.Task.Target"
        ]
        step_manifest["forbidden_dependencies"] = ["Foundation.Task.*"]
        step_report["external_direct_foundation_dependencies"].append(
            "Foundation.Task.Target"
        )
        step_report["external_direct_foundation_dependencies"].sort()
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "forbidden dependency"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

        self.manifest = manifest_fixture(self.bindings)
        self.report = report_fixture(self.manifest, self.bindings)
        self.manifest["cards"][1]["declarations"][0]["required_dependencies"] = [
            "Foundation.Task.Target"
        ]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "required dependency"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_causal_stage_back_edge_fails_after_exact_dependency_match(self) -> None:
        seed_manifest = self.manifest["cards"][0]["declarations"][0]
        seed_manifest["expected_audited_dependencies"] = ["Foundation.Target.Step"]
        seed_report = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Seed"
        )
        seed_report["audited_transitive_dependencies"] = [
            "Foundation.Target.Step"
        ]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "causal-stage back edge"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_report_source_binding_cannot_be_repointed(self) -> None:
        self.report["source_bindings"][0]["sha256"] = "0" * 64
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "do not match the manifest"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_report_build_target_cannot_be_repointed(self) -> None:
        self.report["fresh_build_target"] = "Foundation.Other"
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "fresh_build_target"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

    def test_fresh_semantic_report_build_probe_and_olean_identity_are_coupled(self) -> None:
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(self.manifest))
        report_path = self.root / "fresh-report.json"
        module_paths = AUDIT.compiled_module_paths(self.manifest)
        self.assertEqual(
            module_paths,
            (Path(".lake/build/lib/lean/Foundation/Target.olean"),),
        )
        identities = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in module_paths
        ]
        with mock.patch.object(AUDIT, "_run_checked") as run_checked, mock.patch.object(
            AUDIT,
            "_compiled_module_identity",
            side_effect=identities + copy.deepcopy(identities),
        ):
            observed = AUDIT.generate_fresh_semantic_report(
                self.root, self.manifest_path, report_path
            )
        self.assertEqual(observed, identities)
        self.assertEqual(run_checked.call_count, 2)
        self.assertEqual(
            run_checked.call_args_list[0].args[0],
            ["lake", "build", self.manifest["fresh_build_target"]],
        )
        self.assertEqual(
            run_checked.call_args_list[1].args[0][:4],
            ["lake", "env", "lean", "--run"],
        )

    def test_fresh_semantic_report_fails_on_build_probe_or_olean_mutation(self) -> None:
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(self.manifest))
        report_path = self.root / "fresh-report.json"
        for failing_call, label in ((0, "build"), (1, "probe")):
            def checked(*_args: object, _count=[0]) -> None:
                current = _count[0]
                _count[0] += 1
                if current == failing_call:
                    raise AUDIT.AuditError(f"synthetic {label} failure")

            identity = {
                "bytes": 10,
                "path": "synthetic.olean",
                "sha256": "1" * 64,
            }
            with self.subTest(label=label), mock.patch.object(
                AUDIT, "_run_checked", side_effect=checked
            ), mock.patch.object(
                AUDIT, "_compiled_module_identity", return_value=identity
            ), self.assertRaisesRegex(AUDIT.AuditError, f"synthetic {label} failure"):
                AUDIT.generate_fresh_semantic_report(
                    self.root, self.manifest_path, report_path
                )

        before = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in AUDIT.compiled_module_paths(self.manifest)
        ]
        after = copy.deepcopy(before)
        after[-1]["sha256"] = "2" * 64
        with mock.patch.object(AUDIT, "_run_checked"), mock.patch.object(
            AUDIT,
            "_compiled_module_identity",
            side_effect=before + after,
        ), self.assertRaisesRegex(AUDIT.AuditError, "identity changed"):
            AUDIT.generate_fresh_semantic_report(
                self.root, self.manifest_path, report_path
            )

    def test_two_scope_olean_custody_hashes_every_exact_module_before_and_after(self) -> None:
        nested_relative = "Foundation/Nested.lean"
        nested_source = (
            b"namespace Foundation.Target.Nested\n"
            b"def Deep := 3\n"
            b"end Foundation.Target.Nested\n"
        )
        (self.root / nested_relative).write_bytes(nested_source)
        nested_binding = source_binding(nested_relative, nested_source)
        self.manifest["source_bindings"] = sorted(
            [*self.manifest["source_bindings"], nested_binding],
            key=lambda row: row["path"],
        )
        self.manifest["load_bearing_source_paths"] = sorted(
            [*self.manifest["load_bearing_source_paths"], nested_relative]
        )
        self.manifest["scopes"] = sorted(
            [
                *self.manifest["scopes"],
                {
                    "exemptions": [],
                    "module": "Foundation.Nested",
                    "namespace": "Foundation.Target.Nested",
                    "source_path": nested_relative,
                },
            ],
            key=lambda row: (row["module"], row["namespace"]),
        )
        self.manifest["cards"].append(
            card(
                "TC_004",
                "derived_quantity",
                1,
                declaration("Foundation.Target.Nested.Deep", "def"),
            )
        )
        self.manifest_path.write_bytes(AUDIT.canonical_bytes(self.manifest))
        module_paths = AUDIT.compiled_module_paths(self.manifest)
        self.assertEqual(
            module_paths,
            (
                Path(".lake/build/lib/lean/Foundation/Nested.olean"),
                Path(".lake/build/lib/lean/Foundation/Target.olean"),
            ),
        )
        identities = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in module_paths
        ]
        with mock.patch.object(AUDIT, "_run_checked"), mock.patch.object(
            AUDIT,
            "_compiled_module_identity",
            side_effect=identities + copy.deepcopy(identities),
        ) as identity:
            AUDIT.generate_fresh_semantic_report(
                self.root, self.manifest_path, self.root / "fresh-report.json"
            )
        self.assertEqual(
            [call.args[1] for call in identity.call_args_list],
            [*module_paths, *module_paths],
        )

    def test_only_ordinary_cli_promotes_an_internally_generated_report(self) -> None:
        self.write_artifacts()
        identities = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in AUDIT.compiled_module_paths(self.manifest)
        ]

        generated_from: list[Path] = []

        def generate(
            _root: Path, snapshot_path: Path, output_path: Path
        ) -> list[dict[str, object]]:
            generated_from.append(snapshot_path)
            output_path.write_bytes(AUDIT.canonical_bytes(self.report))
            return identities

        with mock.patch.object(
            AUDIT, "generate_fresh_semantic_report", side_effect=generate
        ), mock.patch("builtins.print") as emitted:
            status = AUDIT.main(
                [
                    "--root",
                    str(self.root),
                    "--manifest",
                    str(self.manifest_path),
                ]
            )
        self.assertEqual(status, 0)
        self.assertEqual(len(generated_from), 1)
        self.assertNotEqual(generated_from[0], self.manifest_path)
        self.assertEqual(generated_from[0].name, "manifest.json")
        self.assertTrue(
            any("opaque-definition audit: PASS:" in str(call) for call in emitted.call_args_list)
        )

    def test_sorry_or_axiom_drift_fails(self) -> None:
        contract = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Contract"
        )
        contract["axioms"] = ["sorryAx"]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "outside AXIOM_ALLOWLIST"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )

        self.report = report_fixture(self.manifest, self.bindings)
        contract = next(
            row
            for row in self.report["declarations"]
            if row["name"] == "Foundation.Target.Contract"
        )
        contract["axioms"] = ["propext"]
        self.write_artifacts()
        with self.assertRaisesRegex(AUDIT.AuditError, "axiom drift"):
            AUDIT.validate_repository(
                self.root, self.manifest_path, self.report_path
            )


if __name__ == "__main__":
    unittest.main()

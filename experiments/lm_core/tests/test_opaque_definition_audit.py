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
        "audit_id": "OSR-TARGET-CAUSAL-TEST-V1",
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
        "kernel_theorems": [
            {
                "declaration": contract,
                "expected_axioms": ["Classical.choice"],
            }
        ],
        "kind": AUDIT.MANIFEST_KIND,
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
        "kind": AUDIT.SEMANTIC_REPORT_KIND,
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
            for relative in AUDIT.REQUIRED_SEALED_BINDINGS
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

    def test_committed_load_bearing_roles_do_not_drift(self) -> None:
        manifest = AUDIT.validate_manifest_shape(
            AUDIT.read_canonical_json(AUDIT.DEFAULT_MANIFEST)
        )
        AUDIT.verify_source_bindings(ROOT, manifest)
        AUDIT.verify_source_declaration_inventory(ROOT, manifest)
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

    def test_sealed_manifest_requires_validator_probe_allowlist_and_build_bindings(self) -> None:
        for required in sorted(AUDIT.REQUIRED_SEALED_BINDINGS):
            attacked = copy.deepcopy(self.manifest)
            attacked["source_bindings"] = [
                row for row in attacked["source_bindings"] if row["path"] != required
            ]
            with self.subTest(required=required), self.assertRaisesRegex(
                AUDIT.AuditError, "missing required audit/build/source bindings"
            ):
                AUDIT.validate_manifest_shape(attacked)

    def test_source_inventory_covers_indent_public_mutual_and_lemma(self) -> None:
        content = (
            b"namespace Foundation.Target\n"
            b"  public def Seed := 1\n"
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
            },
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
        self.manifest["scopes"][0]["source_path"] = "Linked/Target.lean"
        self.report["source_bindings"] = copy.deepcopy(linked_bindings)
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
        with self.assertRaisesRegex(AUDIT.AuditError, "unclassified"):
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

    def test_fresh_semantic_report_build_probe_and_olean_identity_are_coupled(self) -> None:
        report_path = self.root / "fresh-report.json"
        identities = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in AUDIT.COMPILED_MODULE_PATHS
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
            ["lake", "build", AUDIT.FRESH_BUILD_TARGET],
        )
        self.assertEqual(
            run_checked.call_args_list[1].args[0][:4],
            ["lake", "env", "lean", "--run"],
        )

    def test_fresh_semantic_report_fails_on_build_probe_or_olean_mutation(self) -> None:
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
            for path in AUDIT.COMPILED_MODULE_PATHS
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

    def test_only_ordinary_cli_promotes_an_internally_generated_report(self) -> None:
        self.write_artifacts()
        identities = [
            {"bytes": 10, "path": path.as_posix(), "sha256": "1" * 64}
            for path in AUDIT.COMPILED_MODULE_PATHS
        ]

        def generate(
            _root: Path, _manifest_path: Path, output_path: Path
        ) -> list[dict[str, object]]:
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

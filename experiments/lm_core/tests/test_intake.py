from __future__ import annotations

import copy
import hashlib
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[3]
LOADER = importlib.machinery.SourceFileLoader(
    "foundationctl_intake_tests", str(ROOT / "foundationctl")
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
CTL = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(CTL)

SOURCE_PATH = "experiments/lm_core/intake/NURSERY_GROWTH_GATE_PROPOSAL_2026-08-10.md"


def proposal(
    *,
    mapping: dict[str, list[str]] | None = None,
    source_path: str = SOURCE_PATH,
) -> dict[str, object]:
    content = (ROOT / source_path).read_bytes()
    return {
        "source_path": source_path,
        "provenance_label": "user_supplied",
        "summary": "Preserve the Nursery Growth Gate for later human scoping.",
        "atoms": [
            {
                "kind": "design_proposal",
                "text": "Growth means persistent, useful, self-owned change.",
                "source_spans": [
                    {"byte_start": 0, "byte_end": min(160, len(content))}
                ],
                "mapping_suggestions": mapping or {
                    "organ_ids": ["AGENCY", "LEARNING", "RETENTION"],
                    "rung_ids": [],
                    "claim_ids": [],
                    "formal_declarations": [],
                    "work_ids": ["LMWORK-0014"],
                },
                "relations": {"duplicate_of": [], "contradicts": []},
            }
        ],
        "supplied_answer_risks": [
            "The proposed pass sentence must never be supplied to the tested organism."
        ],
    }


class LivingMindIntakeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        errors, warnings, context = CTL.validate_program(strict=True)
        if errors or warnings:
            raise AssertionError((errors, warnings))
        cls.context = context
        cls.work = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )["LMWORK-0014"]

    def identities(
        self, *, role: str = "author"
    ) -> tuple[dict[str, object], dict[str, object]]:
        head = CTL.run_git("rev-parse", "HEAD")
        claim = {
            "id": "claim-intake",
            "authority_commit": head,
            "authority_tree": CTL.run_git("rev-parse", "HEAD^{tree}"),
            "execution_id": "execution-intake",
            "context_sha256": "a" * 64,
        }
        session = {
            "id": "session-intake",
            "actor": "intake-author",
            "role": role,
        }
        return claim, session

    def build_record(self, value: dict[str, object] | None = None) -> dict[str, object]:
        claim, session = self.identities()
        return CTL.build_living_mind_intake_record(
            value or proposal(),
            registry=copy.deepcopy(self.context["living_mind_intake"]),
            work=self.work,
            claim=claim,
            session=session,
        )

    def validate(self, registry: dict[str, object]) -> list[str]:
        return CTL.living_mind_intake_validation_errors(
            registry,
            CTL.read_json(CTL.LM_INTAKE_SCHEMA_PATH),
            self.context["architecture"],
            self.context["claims"],
            self.context["proof_decls"],
            self.context["living_mind_work_registry"],
        )

    def test_builder_derives_identity_source_spans_and_zero_credit(self) -> None:
        record = self.build_record()
        source = (ROOT / SOURCE_PATH).read_bytes()
        next_number = len(self.context["living_mind_intake"]["records"]) + 1
        expected_id = f"LMINTAKE-{next_number:04d}"
        self.assertEqual(record["id"], expected_id)
        self.assertEqual(record["atoms"][0]["id"], f"{expected_id}-A01")
        self.assertEqual(record["authority"], "user_supplied_unadjudicated")
        self.assertIs(record["credit"], False)
        self.assertIs(record["action_authorized"], False)
        self.assertIs(record["execution_authorized"], False)
        self.assertEqual(record["recorded_by"]["actor"], "intake-author")
        self.assertEqual(record["source"]["sha256"], hashlib.sha256(source).hexdigest())
        span = record["atoms"][0]["source_spans"][0]
        self.assertEqual(
            span["sha256"],
            hashlib.sha256(source[span["byte_start"]:span["byte_end"]]).hexdigest(),
        )
        registry = copy.deepcopy(self.context["living_mind_intake"])
        registry["records"].append(record)
        self.assertEqual(self.validate(registry), [])

    def test_caller_cannot_supply_identity_credit_or_hashes(self) -> None:
        for field, value in (
            ("actor", "intruder"),
            ("credit", True),
            ("authority", "accepted"),
            ("record_id", "LMINTAKE-9999"),
        ):
            candidate = proposal()
            candidate[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                CTL.ProgramError, "fields must be exactly"
            ):
                self.build_record(candidate)
        candidate = proposal()
        candidate["atoms"][0]["source_spans"][0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(CTL.ProgramError, "only byte_start/byte_end"):
            self.build_record(candidate)

    def test_source_span_path_and_mapping_attacks_fail(self) -> None:
        candidate = proposal()
        candidate["atoms"][0]["source_spans"] = [{"byte_start": 4, "byte_end": 4}]
        with self.assertRaisesRegex(CTL.ProgramError, "out of bounds"):
            self.build_record(candidate)

        candidate = proposal()
        candidate["source_path"] = "/tmp/answer.txt"
        with self.assertRaisesRegex(CTL.ProgramError, "Foundation-relative"):
            self.build_record(candidate)

        candidate = proposal(source_path="program/living_mind/intake.json")
        with self.assertRaisesRegex(CTL.ProgramError, "broker-owned"):
            self.build_record(candidate)

        event_source = next((ROOT / "program/events").glob("*.json"))
        candidate = proposal(source_path=str(event_source.relative_to(ROOT)))
        with self.assertRaisesRegex(CTL.ProgramError, "broker-owned"):
            self.build_record(candidate)

        record = self.build_record(
            proposal(mapping={
                "organ_ids": ["NOT-AN-ORGAN"],
                "rung_ids": [],
                "claim_ids": [],
                "formal_declarations": [],
                "work_ids": ["LMWORK-0014"],
            })
        )
        registry = copy.deepcopy(self.context["living_mind_intake"])
        registry["records"].append(record)
        self.assertTrue(any("unknown id" in error for error in self.validate(registry)))

    def test_relations_must_be_earlier_and_kind_matched(self) -> None:
        record = self.build_record()
        record["atoms"][0]["kind"] = "duplicate"
        registry = copy.deepcopy(self.context["living_mind_intake"])
        registry["records"].append(record)
        self.assertTrue(any("requires duplicate_of" in error for error in self.validate(registry)))
        record["atoms"][0]["relations"]["duplicate_of"] = [record["id"]]
        errors = self.validate(registry)
        self.assertTrue(any("earlier intake id" in error for error in errors), errors)

    def test_event_bijection_detects_record_or_receipt_drift(self) -> None:
        record = self.build_record()
        registry = copy.deepcopy(self.context["living_mind_intake"])
        registry["records"].append(record)
        source = record["source"]
        payload = {
            "session": record["recorded_by"]["session"],
            "role": "author",
            "decision": "record_living_mind_intake",
            "record_id": record["id"],
            "record_sha256": CTL.record_sha256(record),
            "work_id": record["recorded_by"]["work_id"],
            "claim_id": record["recorded_by"]["claim_id"],
            "execution_id": record["recorded_by"]["execution_id"],
            "context_sha256": "a" * 64,
            "authority_commit": source["commit"],
            "authority_tree": source["tree"],
            "source_path": source["path"],
            "source_git_blob_oid": source["git_blob_oid"],
            "source_sha256": source["sha256"],
            "source_bytes": source["bytes"],
            "credit": False,
            "action_authorized": False,
            "execution_authorized": False,
        }
        event = {
            "id": "intake-event",
            "kind": "decision",
            "packet": self.work["packet_id"],
            "actor": record["recorded_by"]["actor"],
            "payload": payload,
            "_path": "program/events/intake-event.json",
        }
        events = dict(self.context["events"])
        events[event["id"]] = event
        with mock.patch.object(CTL, "event_intro_commit", return_value=None):
            self.assertEqual(
                CTL.living_mind_intake_event_binding_errors(
                    events, registry, self.context["living_mind_work_registry"]
                ),
                [],
            )
            payload["credit"] = True
            errors = CTL.living_mind_intake_event_binding_errors(
                events, registry, self.context["living_mind_work_registry"]
            )
            self.assertTrue(any("credit mismatch" in error for error in errors), errors)

    def test_broker_publishes_only_registry_and_event_and_keeps_claim_active(self) -> None:
        claim, session = self.identities(role="integrator")
        work = CTL.living_mind_work_index(
            self.context["living_mind_work_registry"]
        )["LMWORK-0012"]
        captured: list[list[tuple[Path, str]]] = []
        # Freeze a one-record fixture. The live append-only intake ledger may
        # grow after this test is authored; inheriting its current tail would
        # turn a production append into a stale numeric expectation here.
        live_registry = copy.deepcopy(self.context["living_mind_intake"])
        live_registry["records"] = live_registry["records"][:1]
        fixture_record_ids = {row["id"] for row in live_registry["records"]}
        live_events = {
            event_id: copy.deepcopy(event)
            for event_id, event in self.context["events"].items()
            if not (
                event.get("payload", {}).get("decision")
                == "record_living_mind_intake"
                and event.get("payload", {}).get("record_id")
                not in fixture_record_ids
            )
        }
        event_number = 0
        real_read_json = CTL.read_json
        real_load_records = CTL.load_records

        def fake_event(packet: str, actor: str, kind: str, payload: dict[str, object]):
            nonlocal event_number
            event_number += 1
            event_id = f"test-intake-event-{event_number}"
            event_path = ROOT / f"program/events/{event_id}.json"
            event = {
                "schema_version": 1,
                "id": event_id,
                "content_sha256": "0" * 64,
                "kind": kind,
                "packet": packet,
                "actor": actor,
                "at": "2026-08-10T00:00:00Z",
                "commit": claim["authority_commit"],
                "branch": "codex/test",
                "payload": payload,
            }
            return event_path, event

        def fake_read_json(path: Path):
            if Path(path) == CTL.LM_INTAKE_PATH:
                return copy.deepcopy(live_registry)
            return real_read_json(path)

        def fake_load_records(path: Path):
            if Path(path) == CTL.EVENTS_DIR:
                return copy.deepcopy(live_events), []
            return real_load_records(path)

        def capture_writes(writes):
            published = list(writes)
            captured.append(published)
            for path, content in published:
                decoded = json.loads(content)
                if path == CTL.LM_INTAKE_PATH:
                    live_registry.clear()
                    live_registry.update(decoded)
                else:
                    decoded["_path"] = str(path.relative_to(ROOT))
                    live_events[decoded["id"]] = decoded

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL,
            "authorize_work_claim",
            return_value=(Path(tmp_text) / "claim.json", claim, work, session),
        ), mock.patch.object(
            CTL,
            "authorize_session",
            return_value=(Path(tmp_text) / "session.json", session),
        ), mock.patch.object(
            CTL, "build_durable_event", side_effect=fake_event
        ), mock.patch.object(
            CTL, "read_json", side_effect=fake_read_json
        ), mock.patch.object(
            CTL, "load_records", side_effect=fake_load_records
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value=None
        ), mock.patch.object(
            CTL, "schema_errors", return_value=[]
        ), mock.patch.object(
            CTL, "recovery_write_plan", return_value={"mode": "publish_group", "writes": []}
        ), mock.patch.object(
            CTL, "begin_idempotent_operation", return_value=Path(tmp_text) / "operation.json"
        ), mock.patch.object(
            CTL, "atomic_write_group", side_effect=capture_writes
        ), mock.patch.object(
            CTL, "finish_idempotent_operation"
        ):
            first = CTL.record_living_mind_intake(
                self.context,
                claim["id"],
                session["id"],
                claim["execution_id"],
                claim["context_sha256"],
                proposal(),
                "intake-one",
            )
            second = CTL.record_living_mind_intake(
                self.context,
                claim["id"],
                session["id"],
                claim["execution_id"],
                claim["context_sha256"],
                proposal(),
                "intake-two",
            )
        self.assertEqual(first["record_id"], "LMINTAKE-0002")
        self.assertEqual(second["record_id"], "LMINTAKE-0003")
        self.assertEqual([row["id"] for row in live_registry["records"]], [
            "LMINTAKE-0001", "LMINTAKE-0002", "LMINTAKE-0003",
        ])
        self.assertTrue(all(
            row["recorded_by"]["work_id"] == "LMWORK-0012"
            for row in live_registry["records"][1:]
        ))
        self.assertEqual(first["claim_status"], "active")
        self.assertEqual(second["claim_status"], "active")
        self.assertEqual(len(captured), 2)
        for writes in captured:
            paths = [path for path, _ in writes]
            self.assertEqual(paths[0], CTL.LM_INTAKE_PATH)
            self.assertEqual(paths[1].parent, CTL.EVENTS_DIR)


if __name__ == "__main__":
    unittest.main()

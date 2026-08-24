from __future__ import annotations

import copy
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[3]
MODULE = ROOT / "experiments/lm_core/command_center/hermes_adapter.py"
SPEC = importlib.util.spec_from_file_location("foundation_hermes_adapter", MODULE)
assert SPEC is not None and SPEC.loader is not None
HA = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HA)

WO_PATH = ROOT / "experiments/lm_core/command_center/work_objects.py"
WO_SPEC = importlib.util.spec_from_file_location("hermes_contract_work_objects", WO_PATH)
assert WO_SPEC is not None and WO_SPEC.loader is not None
WO = importlib.util.module_from_spec(WO_SPEC)
WO_SPEC.loader.exec_module(WO)


def make_spec(
    index: int,
    *,
    gate: str = "engineering",
    command_id: str = "BUILD_EXACT",
) -> dict[str, object]:
    work_id = f"lmw2-{index:032x}"
    record: dict[str, object] = {
        "controls": {
            "scheduling": {
                "concurrency_group": f"lane-{index}",
                "conflicts_with": [],
                "priority": "P1",
                "resource_class": "design",
            }
        },
        "display_id": f"HERMES_FIXTURE_{index}",
        "exact_commands": [
            {
                "argv": [sys.executable, "-c", "pass"],
                "command_id": command_id,
                "cwd": ".",
                "environment_sha256": "a" * 64,
            }
        ],
        "gate": gate,
        "generation": 0,
        "object_type": "work_spec",
        "question": {"statement": f"Fixture question {index}"},
        "scope": {
            "read_paths": [f"science/{index}/input"],
            "write_paths": [f"science/{index}/output"],
        },
        "work_id": work_id,
    }
    record["object_sha256"] = HA._object_sha256(record)
    return record


def packet() -> dict[str, object]:
    return {
        "id": HA.PACKET_ID,
        "roles": {
            "adjudicator": "decision-actor",
            "author": "author-actor",
            "builder": "builder-actor",
            "built_rig_referee": "software-actor",
            "executor": "executor-actor",
            "integrator": "integrator-actor",
            "referee": "contract-actor",
        },
    }


def authority() -> dict[str, object]:
    return {
        "branch": "main",
        "clean": True,
        "commit": "b" * 40,
        "tree": "c" * 40,
    }


def intake() -> dict[str, object]:
    row: dict[str, object] = {
        "action_authorized": False,
        "adoption": None,
        "authority": "unadjudicated_agent_proposal",
        "content_sha256": "4" * 64,
        "credit": False,
        "domain_id": "living_mind",
        "execution_authorized": False,
        "hypothesis_ids": [],
        "intake_id": "RSCH-1234567890abcdef1234",
        "legacy_sources": [],
        "priority": "P2",
        "risks": ["Do not confuse a card with evidence."],
        "source": {
            "origin_id": "RSCH-1234567890abcdef1234",
            "path": "program/research_backlog/RSCH-1234567890abcdef1234.json",
            "sha256": "5" * 64,
        },
        "status": "queued_for_scoping",
        "subdomain_id": "ideas",
        "success_criteria": [],
        "suggested_read_paths": [],
        "suggested_write_paths": [],
        "summary": "Preserve a useful research direction.",
        "title": "Unsorted spark",
        "work_kind": "architectural",
    }
    row["intake_projection_sha256"] = HA.sha256_json(row)
    result: dict[str, object] = {
        "action_authorized": False,
        "count": 1,
        "credit": False,
        "execution_authorized": False,
        "kind": "foundation_research_intake_snapshot",
        "proposals": [row],
        "schema_version": 1,
    }
    result["snapshot_sha256"] = HA.sha256_json(result)
    return result


def plan_rows() -> tuple[dict[str, object], dict[str, dict[str, object]]]:
    specs = {spec["work_id"]: spec for spec in (make_spec(1), make_spec(2), make_spec(3))}
    rows = [
        {
            "active_conflict_ids": [],
            "incomplete_dependency_ids": [],
            "next_action": "publish_candidate",
            "next_role": "producer",
            "priority": "P1",
            "readiness": "ready",
            "readiness_reasons": [],
            "resource_class": "design",
            "stage": "registered",
            "work_id": make_spec(1)["work_id"],
        },
        {
            "active_conflict_ids": [],
            "incomplete_dependency_ids": [],
            "next_action": "review_candidate",
            "next_role": "software_reviewer",
            "priority": "P1",
            "readiness": "ready",
            "readiness_reasons": [],
            "resource_class": "design",
            "stage": "candidate_submitted",
            "work_id": make_spec(2)["work_id"],
        },
        {
            "active_conflict_ids": [],
            "incomplete_dependency_ids": [],
            "next_action": None,
            "next_role": "none",
            "priority": "P1",
            "readiness": "terminal",
            "readiness_reasons": ["stage_complete"],
            "resource_class": "design",
            "stage": "complete",
            "work_id": make_spec(3)["work_id"],
        },
    ]
    return {"plan_sha256": "d" * 64, "work": rows}, specs


class HermesAdapterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.plan, self.specs = plan_rows()
        self.snapshot = HA.build_snapshot(
            plan=self.plan,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            intake_record=intake(),
        )

    def test_snapshot_is_deterministic_and_projection_only(self) -> None:
        reverse = copy.deepcopy(self.plan)
        reverse["work"].reverse()
        second = HA.build_snapshot(
            plan=reverse,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            intake_record=intake(),
        )
        self.assertEqual(self.snapshot, second)
        self.assertFalse(self.snapshot["execution_authorized"])
        self.assertFalse(self.snapshot["scientific_credit"])
        cards = {card["work_id"]: card for card in self.snapshot["cards"]}
        self.assertEqual(cards[make_spec(1)["work_id"]]["external_state"], "ready")
        self.assertEqual(cards[make_spec(2)["work_id"]]["profile_hint"], "software-referee")
        self.assertEqual(cards[make_spec(3)["work_id"]]["external_state"], "done")
        self.assertEqual(len(self.snapshot["intake_cards"]), 1)
        intake_card = self.snapshot["intake_cards"][0]
        self.assertEqual(intake_card["external_state"], "triage")
        self.assertFalse(intake_card["action_authorized"])
        self.assertFalse(intake_card["execution_authorized"])
        self.assertFalse(intake_card["scientific_credit"])

    def test_intake_cards_reconcile_but_cannot_be_prepared_for_launch(self) -> None:
        intake_card = self.snapshot["intake_cards"][0]
        reconciliation = HA.reconcile(self.snapshot, [])
        projected = [
            action for action in reconciliation["actions"]
            if action.get("card", {}).get("card_key") == intake_card["card_key"]
        ]
        self.assertEqual(projected[0]["action"], "upsert_external_projection")
        with self.assertRaisesRegex(HA.AdapterError, "one exact projected card"):
            HA.prepare_launch(
                repo_root=ROOT,
                snapshot_record=self.snapshot,
                work_id=make_spec(9)["work_id"],
                provider="openai",
                model="gpt-test",
                profile=None,
                min_free_gb=0.0,
                execute_preflight=False,
            )

    def test_dormant_grandfather_is_ready_but_live_claim_blocks(self) -> None:
        work_id = make_spec(1)["work_id"]
        modified = copy.deepcopy(self.plan)
        row = modified["work"][0]
        row["readiness"] = "forensic_required"
        row["readiness_reasons"] = ["intersects_frozen_grandfather"]
        row["grandfather_conflict_ids"] = ["LMWORK-OLD"]
        dormant = HA.build_snapshot(
            plan=modified,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            active_legacy_work_ids=set(),
        )
        card = next(card for card in dormant["cards"] if card["work_id"] == work_id)
        self.assertEqual(card["external_state"], "ready")
        self.assertTrue(card["foundation_state"]["dispatchable"])
        self.assertTrue(card["foundation_state"]["operator_acknowledgement_required"])

        held = HA.build_snapshot(
            plan=modified,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            active_legacy_work_ids={"LMWORK-OLD"},
        )
        card = next(card for card in held["cards"] if card["work_id"] == work_id)
        self.assertEqual(card["external_state"], "blocked")
        self.assertFalse(card["foundation_state"]["dispatchable"])

    def test_runtime_withdrawal_archives_even_when_pure_schedule_is_ready(self) -> None:
        work_id = make_spec(1)["work_id"]
        snap = HA.build_snapshot(
            plan=self.plan,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            operational_states={work_id: {"state": "withdrawn", "work_id": work_id}},
        )
        card = next(card for card in snap["cards"] if card["work_id"] == work_id)
        self.assertEqual(card["external_state"], "archived")
        self.assertFalse(card["foundation_state"]["dispatchable"])
        self.assertEqual(card["foundation_state"]["operational_state"], "withdrawn")
        self.assertFalse(card["foundation_state"]["recovery_required"])
        self.assertIn("operationally_withdrawn", card["foundation_state"]["blockers"])

    def test_consumed_exact_command_requires_recovery_instead_of_redispatch(self) -> None:
        work_id = make_spec(1)["work_id"]
        snap = HA.build_snapshot(
            plan=self.plan,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            executed_command_ids_by_work={work_id: ["BUILD_EXACT"]},
        )
        card = next(card for card in snap["cards"] if card["work_id"] == work_id)
        self.assertEqual(card["external_state"], "blocked")
        self.assertFalse(card["foundation_state"]["dispatchable"])
        self.assertTrue(card["foundation_state"]["recovery_required"])
        self.assertEqual(card["foundation_state"]["executed_command_ids"], ["BUILD_EXACT"])
        self.assertIn("command_already_executed", card["foundation_state"]["blockers"])

    def test_prior_producer_attempt_does_not_block_the_next_review_role(self) -> None:
        work_id = make_spec(2)["work_id"]
        snap = HA.build_snapshot(
            plan=self.plan,
            specs=self.specs,
            packet=packet(),
            authority_record=authority(),
            executed_command_ids_by_work={work_id: ["BUILD_EXACT"]},
        )
        card = next(card for card in snap["cards"] if card["work_id"] == work_id)
        self.assertEqual(card["external_state"], "ready")
        self.assertTrue(card["foundation_state"]["dispatchable"])
        self.assertFalse(card["foundation_state"]["recovery_required"])

    def test_exact_command_bundle_derives_identity_and_requires_preflight(self) -> None:
        with mock.patch.object(HA, "packet_record", return_value=packet()), mock.patch.object(
            HA, "active_work_specs", return_value=self.specs
        ):
            bundle = HA.prepare_launch(
                repo_root=ROOT,
                snapshot_record=self.snapshot,
                work_id=make_spec(1)["work_id"],
                provider="openai",
                model="gpt-test",
                profile=None,
                min_free_gb=12.0,
                execute_preflight=False,
            )
        self.assertEqual(bundle["identity"]["actor"], "builder-actor")
        self.assertEqual(bundle["identity"]["packet_role"], "builder")
        self.assertEqual(bundle["dispatch"]["mode"], "registered_exact_command")
        self.assertIn("lm-run-preflight", bundle["preflight"]["argv"])
        self.assertIn("--acknowledge-grandfather", bundle["dispatch"]["argv"])
        self.assertFalse(bundle["controls"]["caller_supplied_identity_allowed"])
        self.assertFalse(bundle["controls"]["foundation_mutation_authorized_by_bundle"])

    def test_review_bundle_uses_official_harness_without_inventing_a_command(self) -> None:
        with mock.patch.object(HA, "packet_record", return_value=packet()), mock.patch.object(
            HA, "active_work_specs", return_value=self.specs
        ):
            bundle = HA.prepare_launch(
                repo_root=ROOT,
                snapshot_record=self.snapshot,
                work_id=make_spec(2)["work_id"],
                provider="anthropic",
                model="review-model",
                profile=None,
                min_free_gb=0.0,
                execute_preflight=False,
            )
        self.assertEqual(bundle["identity"]["actor"], "software-actor")
        self.assertEqual(bundle["identity"]["packet_role"], "built_rig_referee")
        self.assertEqual(bundle["dispatch"]["argv"], [])
        self.assertEqual(bundle["dispatch"]["mode"], "official_harness_agent")
        self.assertEqual(bundle["preflight"]["status"], "not_applicable")
        self.assertIn("projection-only", bundle["dispatch"]["prompt"])

    def test_preflight_result_is_bound_into_launch_bundle(self) -> None:
        preflight = {
            "credit": False,
            "dispatch_authorized": False,
            "preflight_sha256": "e" * 64,
        }
        with mock.patch.object(HA, "packet_record", return_value=packet()), mock.patch.object(
            HA, "active_work_specs", return_value=self.specs
        ), mock.patch.object(HA, "run_json", return_value=preflight) as invoked:
            bundle = HA.prepare_launch(
                repo_root=ROOT,
                snapshot_record=self.snapshot,
                work_id=make_spec(1)["work_id"],
                provider="openai",
                model="gpt-test",
                profile="isolated-profile",
                min_free_gb=1.0,
                execute_preflight=True,
            )
        self.assertEqual(bundle["preflight"]["status"], "passed")
        self.assertEqual(bundle["preflight"]["result"], preflight)
        invoked.assert_called_once()

    def test_forged_done_card_is_reset_not_promoted(self) -> None:
        expected = self.snapshot["cards"][0]
        forged = {
            "card_key": expected["card_key"],
            "external_state": "done",
            "projection_sha256": expected["projection_sha256"],
        }
        result = HA.reconcile(self.snapshot, [forged])
        matching = [
            action for action in result["actions"]
            if action.get("card", {}).get("card_key") == expected["card_key"]
        ]
        self.assertEqual(matching[0]["action"], "reset_external_projection")
        self.assertFalse(result["foundation_mutation_authorized"])
        self.assertEqual(matching[0]["card"]["external_state"], expected["external_state"])

    def test_reconcile_is_idempotent_and_archives_external_orphans(self) -> None:
        exact = [
            {
                "card_key": card["card_key"],
                "external_state": card["external_state"],
                "projection_sha256": card["projection_sha256"],
            }
            for card in [*self.snapshot["cards"], *self.snapshot["intake_cards"]]
        ]
        self.assertEqual(HA.reconcile(self.snapshot, exact)["actions"], [])
        orphan = {
            "card_key": "invented:card",
            "external_state": "done",
            "projection_sha256": "f" * 64,
        }
        actions = HA.reconcile(self.snapshot, [*exact, orphan])["actions"]
        self.assertEqual(actions, [{
            "action": "archive_external_projection",
            "card_key": "invented:card",
            "reason": "card has no current Foundation projection",
        }])

    def test_duplicate_external_cards_fail_closed(self) -> None:
        card = {
            "card_key": "duplicate",
            "external_state": "todo",
            "projection_sha256": "f" * 64,
        }
        with self.assertRaisesRegex(HA.AdapterError, "unique"):
            HA.reconcile(self.snapshot, [card, card])

    def test_cached_snapshot_is_fast_authority_bound_and_self_verifying(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "snapshot.json"
            path.write_text(HA.stable_json(self.snapshot), encoding="utf-8")
            with mock.patch.object(HA, "authority", return_value=authority()):
                self.assertEqual(HA.load_snapshot(path, ROOT), self.snapshot)

                forged = copy.deepcopy(self.snapshot)
                forged["cards"][0]["external_state"] = "done"
                path.write_text(HA.stable_json(forged), encoding="utf-8")
                with self.assertRaisesRegex(HA.AdapterError, "self-digest"):
                    HA.load_snapshot(path, ROOT)

                path.write_text(HA.stable_json(self.snapshot), encoding="utf-8")
                moved = {**authority(), "commit": "d" * 40}
                with mock.patch.object(HA, "authority", return_value=moved):
                    with self.assertRaisesRegex(HA.AdapterError, "stale"):
                        HA.load_snapshot(path, ROOT)

    def test_contract_schemas_accept_reference_outputs(self) -> None:
        snapshot_schema = json.loads(
            (ROOT / "experiments/lm_core/command_center/hermes_snapshot.schema.json").read_text()
        )
        errors = WO.schema_errors(self.snapshot, snapshot_schema)
        self.assertEqual(errors, [])
        with mock.patch.object(HA, "packet_record", return_value=packet()), mock.patch.object(
            HA, "active_work_specs", return_value=self.specs
        ):
            bundle = HA.prepare_launch(
                repo_root=ROOT,
                snapshot_record=self.snapshot,
                work_id=make_spec(1)["work_id"],
                provider="openai",
                model="gpt-test",
                profile=None,
                min_free_gb=0.0,
                execute_preflight=False,
            )
        bundle_schema = json.loads(
            (ROOT / "experiments/lm_core/command_center/hermes_launch_bundle.schema.json").read_text()
        )
        self.assertEqual(WO.schema_errors(bundle, bundle_schema), [])
        reconciliation = HA.reconcile(self.snapshot, [])
        reconciliation_schema = json.loads(
            (ROOT / "experiments/lm_core/command_center/hermes_reconciliation.schema.json").read_text()
        )
        self.assertEqual(WO.schema_errors(reconciliation, reconciliation_schema), [])
        process_event = {
            "attempt_id": "hermes-attempt-1",
            "card_key": self.snapshot["cards"][0]["card_key"],
            "event_id": "hermes-event-1",
            "event_type": "heartbeat",
            "execution_id": "provider-execution-1",
            "exit_code": None,
            "foundation_authority": {
                "commit": self.snapshot["authority"]["commit"],
                "tree": self.snapshot["authority"]["tree"],
            },
            "foundation_mutation_authorized": False,
            "kind": "foundation_hermes_process_event",
            "launch_bundle_sha256": "9" * 64,
            "observed_at": "2026-08-22T00:00:00Z",
            "pid": 42,
            "process_status": "running",
            "projection_only": True,
            "projection_sha256": self.snapshot["cards"][0]["projection_sha256"],
            "provider_receipt_sha256": None,
            "schema_version": 1,
            "scientific_credit": False,
            "work_id": self.snapshot["cards"][0]["work_id"],
            "work_spec_sha256": self.snapshot["cards"][0]["work_spec_sha256"],
        }
        process_schema = json.loads(
            (ROOT / "experiments/lm_core/command_center/hermes_process_event.schema.json").read_text()
        )
        self.assertEqual(WO.schema_errors(process_event, process_schema), [])

    def test_snapshot_scales_to_256_cards_without_state_aliasing(self) -> None:
        specs = {f"lmw2-{index:032x}": make_spec(index) for index in range(256)}
        rows = [
            {
                "active_conflict_ids": [],
                "incomplete_dependency_ids": [],
                "next_action": "publish_candidate",
                "next_role": "producer",
                "priority": "P1",
                "readiness": "ready",
                "readiness_reasons": [],
                "resource_class": "design",
                "stage": "registered",
                "work_id": work_id,
            }
            for work_id in reversed(sorted(specs))
        ]
        first = HA.build_snapshot(
            plan={"plan_sha256": "1" * 64, "work": rows},
            specs=specs,
            packet=packet(),
            authority_record=authority(),
        )
        second = HA.build_snapshot(
            plan={"plan_sha256": "1" * 64, "work": list(reversed(rows))},
            specs=specs,
            packet=packet(),
            authority_record=authority(),
        )
        self.assertEqual(first, second)
        self.assertEqual(len(first["cards"]), 256)
        self.assertEqual(len({card["projection_sha256"] for card in first["cards"]}), 256)


if __name__ == "__main__":
    unittest.main()

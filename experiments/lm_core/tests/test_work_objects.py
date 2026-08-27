from __future__ import annotations

import contextlib
from copy import deepcopy
import datetime as dt
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from experiments.lm_core.command_center.work_slots import build_v2_scheduler_plan


ROOT = Path(__file__).resolve().parents[3]
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "work_objects"
MODULE_PATH = ROOT / "experiments/lm_core/command_center/work_objects.py"
SPEC = importlib.util.spec_from_file_location("living_mind_work_objects_test", MODULE_PATH)
if SPEC is None or SPEC.loader is None:  # pragma: no cover - import construction guard
    raise RuntimeError("cannot load work_objects module")
WO = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WO)
CTL_LOADER = importlib.machinery.SourceFileLoader(
    "foundationctl_work_object_tests", str(ROOT / "foundationctl")
)
CTL_SPEC = importlib.util.spec_from_loader(CTL_LOADER.name, CTL_LOADER)
if CTL_SPEC is None:  # pragma: no cover - import construction guard
    raise RuntimeError("cannot load foundationctl")
CTL = importlib.util.module_from_spec(CTL_SPEC)
CTL_LOADER.exec_module(CTL)


def fixture(name: str) -> dict:
    return json.loads((FIXTURES / f"{name}.valid.json").read_text(encoding="utf-8"))


def reseal(record: dict) -> dict:
    record = deepcopy(record)
    record["object_sha256"] = WO.object_sha256(record)
    return record


def make_spec(
    *,
    scientific: bool = False,
    suffix: str = "",
    work_id: str = "lmw2-0123456789abcdef0123456789abcdef",
) -> dict:
    record = fixture("work_spec")
    record["work_id"] = work_id
    record["scope"]["read_paths"].append("experiments/input.json")
    record["scope"]["read_paths"] = sorted(set(record["scope"]["read_paths"]))
    record["scope"]["write_paths"].append("artifacts")
    record["scope"]["write_paths"] = sorted(set(record["scope"]["write_paths"]))
    environment = fixture("run_receipt")["environment"]
    public_environment = {row["name"]: row["value"] for row in environment}
    for row in environment:
        row["value_sha256"] = WO.sha256_bytes(row["value"].encode("utf-8"))
    record["exact_commands"][0]["environment_sha256"] = WO.sha256_bytes(
        WO.stable_json_bytes(public_environment)
    )
    if suffix:
        record["display_id"] = f"LMWORK_{suffix.upper()}"
    if scientific:
        record["gate"] = "scientific"
        record["controls"].update({
            "required_review_kinds": ["contract", "prereg", "software", "result"],
            "require_clean_main_candidate": True,
            "require_separate_executor": True,
            "require_immutable_run_receipt": True,
        })
        record["roles"] = {
            "allowed_roles": [
                "author", "producer", "contract_reviewer", "prereg_reviewer",
                "software_reviewer", "executor", "result_reviewer",
                "decision_maker", "integrator",
            ],
            "required_separations": [
                {"left_role": "author", "right_role": "contract_reviewer"},
                {"left_role": "producer", "right_role": "software_reviewer"},
                {"left_role": "producer", "right_role": "executor"},
                {"left_role": "executor", "right_role": "result_reviewer"},
                {"left_role": "producer", "right_role": "decision_maker"},
            ],
        }
    return reseal(record)


def make_candidate(spec: dict, *, actor: str = "agent-producer") -> dict:
    record = fixture("candidate")
    record.update({
        "work_id": spec["work_id"],
        "display_id": spec["display_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
        "predecessor_digests": [spec["object_sha256"]],
    })
    record["producer"]["actor_id"] = actor
    command = spec["exact_commands"][0]
    record["focused_receipts"][0].update({
        "command_id": command["command_id"],
        "argv_sha256": WO.sha256_bytes(WO.stable_json_bytes(command["argv"])),
        "environment_sha256": command["environment_sha256"],
    })
    return reseal(record)


def make_review(
    spec: dict,
    target: dict,
    kind: str,
    *,
    verdict: str = "PASS",
    reviewer_suffix: str = "",
) -> dict:
    roles = {
        "contract": "contract_reviewer",
        "prereg": "prereg_reviewer",
        "software": "software_reviewer",
        "result": "result_reviewer",
    }
    record = fixture("review")
    record.update({
        "work_id": spec["work_id"],
        "display_id": spec["display_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
        "target_type": target["object_type"],
        "target_sha256": target["object_sha256"],
        "review_kind": kind,
        "verdict": verdict,
    })
    target_actor = WO._record_actor(target)
    target_session = next(
        value["session_id"]
        for key in ("author", "producer", "executor")
        if isinstance((value := target.get(key)), dict)
    )
    record["reviewer"].update({
        "actor_id": f"agent-{kind}-reviewer{reviewer_suffix}",
        "role": roles[kind],
        "session_id": f"session-{kind}-reviewer{reviewer_suffix}",
    })
    record["independence"].update({
        "target_actor_id": target_actor,
        "target_session_id": target_session,
    })
    return reseal(record)


def make_receipt(spec: dict, candidate: dict) -> dict:
    record = fixture("run_receipt")
    record.update({
        "work_id": spec["work_id"],
        "display_id": spec["display_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
        "candidate_sha256": candidate["object_sha256"],
    })
    record["custody_separation"].update({
        "candidate_producer_actor_id": candidate["producer"]["actor_id"],
        "candidate_producer_session_id": candidate["producer"]["session_id"],
    })
    command = spec["exact_commands"][0]
    for row in record["environment"]:
        row["value_sha256"] = WO.sha256_bytes(row["value"].encode("utf-8"))
    record["argv"] = deepcopy(command["argv"])
    record["cwd"] = command["cwd"]
    record["execution"]["environment_sha256"] = command["environment_sha256"]
    record["execution"]["command_sha256"] = WO.sha256_bytes(
        WO.stable_json_bytes(command)
    )
    return reseal(record)


def make_decision(
    spec: dict,
    causal: list[dict],
    reviews: list[dict],
    *,
    decider_suffix: str = "",
) -> dict:
    record = fixture("decision")
    review_digests = sorted(review["object_sha256"] for review in reviews)
    record.update({
        "work_id": spec["work_id"],
        "display_id": spec["display_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
        "causal_inputs": sorted({
            row["object_sha256"] for row in [*causal, *reviews]
        }),
        "review_sha256s": review_digests,
        "disposition": "complete",
        "correction_edges": [],
        "supersession_edges": [],
    })
    record["decision_maker"].update({
        "actor_id": f"agent-decider{decider_suffix}",
        "session_id": f"session-decider{decider_suffix}",
    })
    principals = [
        value
        for row in [*causal, *reviews]
        if (value := WO._record_principal(row)) is not None
    ]
    actors = sorted({value[0] for value in principals})
    sessions = sorted({value[1] for value in principals})
    record["independence"]["causal_actor_ids"] = actors
    record["independence"]["causal_session_ids"] = sessions
    return reseal(record)


def make_message(
    spec: dict,
    *,
    body: str,
    target: str | None = None,
    reply: str | None = None,
) -> dict:
    record = fixture("work_message")
    record.update({
        "work_id": spec["work_id"],
        "display_id": spec["display_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
        "target_object_sha256": target,
        "reply_to_work_message_sha256": reply,
    })
    record["payload"] = {"format": "plain_text", "body": body}
    record["attachments"] = []
    scan = WO.scan_message(body, [])
    record["scanner"] = {
        "scanner_id": scan["scanner_id"],
        "scanner_version": str(scan["scanner_version"]),
        "rules_sha256": scan["rules_sha256"],
        "scanned_payload_sha256": WO.sha256_bytes(WO.stable_json_bytes({
            "payload": record["payload"], "attachments": [],
        })),
        "verdict": scan["verdict"],
    }
    record["sender_attestation"].update({
        "sender_actor_id": record["sender"]["actor_id"],
        "session_id": record["sender"]["session_id"],
        "context_sha256": record["sender"]["context_sha256"],
        "payload_sha256": WO.payload_sha256(record["payload"]),
    })
    return reseal(record)


def init_report_causality_repo(root: Path) -> tuple[str, str]:
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
    subprocess.run(
        ["git", "config", "user.email", "test@example.invalid"],
        cwd=root,
        check=True,
    )
    (root / "marker.txt").write_text("base\n", encoding="utf-8")
    subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    tree = subprocess.check_output(
        ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
    ).strip()
    return head, tree


def make_report_causality_record(
    object_type: str,
    parent: str,
    parent_tree: str,
    report_path: str,
    report_bytes: bytes,
) -> dict:
    record = {
        "schema_version": 2,
        "work_id": "lmw2-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "object_type": object_type,
        "prepublication_commit": parent,
        "prepublication_tree": parent_tree,
        "report": {
            "path": report_path,
            "sha256": WO.sha256_bytes(report_bytes),
            "bytes": len(report_bytes),
        },
    }
    if object_type == "review":
        record.update({"work_spec_sha256": None, "target_sha256": None})
    elif object_type == "decision":
        record.update({
            "work_spec_sha256": None,
            "causal_inputs": [],
            "review_sha256s": [],
            "integration_commit": None,
            "integration_tree": None,
        })
    else:  # pragma: no cover - test-helper guard
        raise ValueError(object_type)
    return reseal(record)


def commit_report_causality_record(
    root: Path,
    record: dict,
    *,
    report_bytes: bytes | None,
) -> str:
    relative = WO.object_relative_path(record)
    object_path = root / relative
    object_path.parent.mkdir(parents=True)
    object_path.write_bytes(WO.stable_json_bytes(record))
    paths = [relative.as_posix()]
    if report_bytes is not None:
        report_path = root / record["report"]["path"]
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_bytes(report_bytes)
        paths.append(record["report"]["path"])
    subprocess.run(["git", "add", *paths], cwd=root, check=True)
    subprocess.run(["git", "commit", "-qm", "introduce report object"], cwd=root, check=True)
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()


class WorkObjectV2Tests(unittest.TestCase):
    def test_i6_cutover_command_constructs_one_transaction_and_fails_closed(self) -> None:
        head, tree = "a" * 40, "b" * 40
        grandfathers = [{
            "work_id": "LMFORMAL-0013", "row_sha256": "f" * 64,
            "queue_state": "ready", "read_scope": ["Foundation/Formal.lean"],
            "write_scope": ["Foundation/Formal.lean"],
            "concurrency_group": "formal", "resource_class": "formal",
            "resource_limits": [], "conflicts_with": [],
            "depends_on": ["LMFORMAL-0008"], "packet_id": "LM-CORE-RIG",
            "terminal_at_activation": False,
        }]
        roots = {
            name: {
                "algorithm": "foundation-stable-json-merkle-v1",
                "sha256": character * 64,
                "entry_count": 0,
            }
            for name, character in (
                ("legacy_event_root", "1"),
                ("legacy_registry_root", "2"),
                ("schema_root", "3"),
                ("object_store_root", "4"),
                ("compatibility_projection_root", "5"),
            )
        }
        roots["compatibility_projection_root"]["entry_count"] = len(grandfathers)
        lifecycle = {
            name: {
                "id": f"{name}-id",
                "actor": f"{name}-actor",
                "content_sha256": character * 64,
                "payload": {"session": f"{name}-session"},
            }
            for name, character in (
                ("submission", "6"), ("review", "7"), ("decision", "8")
            )
        }
        lifecycle.update({
            "actors": [f"{name}-actor" for name in ("submission", "review", "decision")],
            "sessions": [f"{name}-session" for name in ("submission", "review", "decision")],
        })
        submission, review, decision = (
            lifecycle["submission"], lifecycle["review"], lifecycle["decision"]
        )
        review["id"] = CTL.LM_V2_ACTIVATION_REVIEW
        decision["id"] = CTL.LM_V2_ACTIVATION_DECISION
        submission["kind"] = decision["kind"] = "decision"
        review["kind"] = "referee"
        submission["payload"].update({
            "decision": "submit_living_mind_work", "work_id": "LMWORK-0062",
            "queue_state": "submitted", "credit": False,
        })
        review["payload"].update({
            "work_id": "LMWORK-0062", "review_kind": "software",
            "verdict": "PASS", "credit": False,
            "submission_event_id": submission["id"],
            "submission_event_content_sha256": submission["content_sha256"],
            "reviewed_commit": "d" * 40, "reviewed_tree": "e" * 40,
        })
        decision["payload"].update({
            "decision": "adjudicate_living_mind_work", "work_id": "LMWORK-0062",
            "queue_state": "complete", "verdict": "PASS", "credit": False,
            "review_event_id": review["id"],
            "review_event_content_sha256": review["content_sha256"],
            "submission_event_id": submission["id"],
            "reviewed_commit": review["payload"]["reviewed_commit"],
            "reviewed_tree": review["payload"]["reviewed_tree"],
        })
        context = {
            "living_mind_work_registry": {
                "work_items": [
                    {
                        "id": "LMWORK-0062", "question_key": "CONTROL:0062",
                        "queue_state": "complete",
                    },
                    {
                        "id": "LMWORK-HIST", "question_key": "CONTROL:HISTORICAL",
                        "queue_state": "complete",
                    },
                ]
            },
            "events": {
                submission["id"]: submission, review["id"]: review, decision["id"]: decision,
            },
        }
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repository"
            home = Path(temporary) / "coordination"
            activation = root / "program/living_mind/work_activation.json"
            events = root / "program/events"
            activation.parent.mkdir(parents=True)
            events.mkdir(parents=True)
            binding_paths = [
                "program/living_mind/work_registry.json",
                "program/packets/LM-CORE-RIG.json",
                "program/policy.json",
                "program/living_mind/work_cutover.json",
                "experiments/lm_core/command_center/work_objects.py",
                "foundationctl",
                "experiments/lm_core/command_center/work_slots.py",
                *(path.as_posix() for path in WO.SCHEMA_RELATIVES.values()),
            ]
            for path_text in binding_paths:
                path = root / path_text
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"bound:{path_text}\n", encoding="utf-8")
            session = {
                "id": "fresh-integrator-session", "actor": "codex-sol",
                "base_commit": head,
            }
            historical_reservations = [{
                "work_id": "LMWORK-HIST", "question_key": "CONTROL:HISTORICAL",
            }]

            def fake_git(*arguments: str, **_kwargs: object) -> str:
                if arguments == ("rev-parse", "HEAD"):
                    return head
                if arguments == ("rev-parse", "HEAD^{tree}"):
                    return tree
                if arguments == ("rev-parse", "refs/heads/main"):
                    return head
                if arguments == ("status", "--porcelain"):
                    return ""
                if arguments == ("branch", "--show-current"):
                    return "cutover-test"
                if arguments[:2] == ("cat-file", "-t"):
                    return "blob"
                if arguments[:1] == ("rev-parse",):
                    return "c" * 40
                raise AssertionError(arguments)

            args = SimpleNamespace(
                session=session["id"], idempotency_key="cutover-success"
            )
            patches = (
                mock.patch.object(CTL, "ROOT", root),
                mock.patch.object(CTL, "PROGRAM", root / "program"),
                mock.patch.object(CTL, "EVENTS_DIR", events),
                mock.patch.object(CTL, "LM_V2_ACTIVATION_PATH", activation),
                mock.patch.object(CTL, "coord_home", return_value=home),
                mock.patch.object(CTL, "run_git", side_effect=fake_git),
                mock.patch.object(
                    CTL, "committed_file_bytes",
                    side_effect=lambda _revision, path: (root / path).read_bytes(),
                ),
                mock.patch.object(CTL, "authorize_session", return_value=(home / "session", session)),
                mock.patch.object(CTL, "active_sessions", return_value=[session]),
                mock.patch.object(CTL, "active_work_claims", return_value=[]),
                mock.patch.object(
                    CTL, "submitted_work_reservations",
                    return_value=historical_reservations,
                ),
                mock.patch.object(CTL, "read_v2_activity_records", return_value=[]),
                mock.patch.object(CTL, "validated_living_mind_command_context", return_value=context),
                mock.patch.object(
                    CTL, "latest_git_introduced_event",
                    side_effect=lambda rows, **_kwargs: review if rows[0]["kind"] == "referee" else decision,
                ),
                mock.patch.object(CTL._WORK_OBJECTS_MODULE, "_path_introductions", return_value=[]),
                mock.patch.object(
                    CTL._WORK_OBJECTS_MODULE, "legacy_grandfather_snapshot",
                    return_value=grandfathers,
                ),
                mock.patch.object(CTL._WORK_OBJECTS_MODULE, "activation_roots", return_value=roots),
                mock.patch.object(CTL._WORK_OBJECTS_MODULE, "schema_errors", return_value=[]),
                mock.patch.object(CTL._WORK_OBJECTS_MODULE, "load_schema", return_value={}),
                mock.patch("builtins.print"),
            )
            with contextlib.ExitStack() as stack:
                for patch in patches:
                    stack.enter_context(patch)
                self.assertEqual(CTL.cmd_lm_work_cutover_activate(args), 0)
                certificate = json.loads(activation.read_text(encoding="utf-8"))
                event_paths = list(events.glob("*.json"))
                self.assertEqual(len(event_paths), 1)
                event = json.loads(event_paths[0].read_text(encoding="utf-8"))
                self.assertEqual(certificate["pre_activation_head"], head)
                self.assertEqual(certificate["roots"], roots)
                self.assertEqual(certificate["grandfathered_legacy_rows"], grandfathers)
                self.assertEqual(
                    WO.schema_errors(certificate, WO.load_schema(ROOT, "work_activation")), []
                )
                self.assertEqual(
                    certificate["activation_replay"]["legacy_root_sha256"],
                    certificate["activation_replay"]["v2_root_sha256"],
                )
                self.assertTrue(event["payload"]["terminal_replay_required"])
                self.assertEqual(event["payload"]["bindings"], certificate["bindings"])
                self.assertEqual(event["payload"]["roots"], certificate["roots"])
                operation = next((home / "operations").glob("*.json"))
                self.assertEqual(json.loads(operation.read_text())["state"], "complete")

                with self.assertRaisesRegex(CTL.ProgramError, "exists"):
                    CTL.cmd_lm_work_cutover_activate(
                        SimpleNamespace(session=session["id"], idempotency_key="target-tamper")
                    )
                activation.unlink()
                event_paths[0].unlink()
                context["living_mind_work_registry"]["work_items"][1]["queue_state"] = "ready"
                with self.assertRaisesRegex(CTL.ProgramError, "effective active work"):
                    CTL.cmd_lm_work_cutover_activate(
                        SimpleNamespace(
                            session=session["id"], idempotency_key="effective-reservation"
                        )
                    )
                context["living_mind_work_registry"]["work_items"][1]["queue_state"] = "complete"
                with mock.patch.object(
                    CTL, "activation_lifecycle",
                    side_effect=CTL.ProgramError("tampered lifecycle"),
                ):
                    with self.assertRaisesRegex(CTL.ProgramError, "tampered lifecycle"):
                        CTL.cmd_lm_work_cutover_activate(
                            SimpleNamespace(session=session["id"], idempotency_key="lifecycle-tamper")
                        )
                self.assertFalse(activation.exists())
                self.assertEqual(list(events.glob("*.json")), [])

    def test_v2_cli_routes_are_inert_before_activation(self) -> None:
        commands = [
            ["lm-work-object-check", "--work", "lmw2-0123456789abcdef0123456789abcdef"],
            ["lm-work-message-list", "--work", "lmw2-0123456789abcdef0123456789abcdef"],
            ["lm-work-activity-list", "--work", "lmw2-0123456789abcdef0123456789abcdef"],
            ["lm-work-show", "--work", "lmw2-0123456789abcdef0123456789abcdef"],
            ["lm-context", "--work", "lmw2-0123456789abcdef0123456789abcdef"],
        ]
        for arguments in commands:
            args = CTL.build_parser().parse_args(arguments)
            with mock.patch.object(CTL, "living_mind_v2_certificate", return_value=None):
                with self.assertRaisesRegex(CTL.ProgramError, r"v2 is inactive"):
                    args.func(args)

    def test_v2_schedule_reads_one_validated_certificate_and_consults_only_overlap(self) -> None:
        spec = make_spec()
        projection = WO.project_work([spec], spec["work_id"])
        grandfather = {
            "work_id": "LMWORK-OLD",
            "row_sha256": "a" * 64,
            "queue_state": "ready",
            "read_scope": ["science/other"],
            "write_scope": ["science/other"],
            "concurrency_group": "legacy",
            "resource_class": "legacy",
            "resource_limits": [],
            "conflicts_with": [],
            "depends_on": [],
            "packet_id": "LM-CORE-RIG",
            "terminal_at_activation": False,
        }
        certificate = {"grandfathered_legacy_rows": [grandfather]}
        empty_activity = {"active": [], "diagnostics": []}
        with (
            mock.patch.object(CTL, "require_living_mind_v2", return_value=certificate),
            mock.patch.object(CTL, "v2_authority_records", return_value=[spec]),
            mock.patch.object(CTL._WORK_OBJECTS_MODULE, "project_all", return_value=[projection]),
            mock.patch.object(CTL, "v2_activity_projection", return_value=empty_activity),
            mock.patch.object(
                CTL._WORK_OBJECTS_MODULE,
                "read_stable_json_no_follow",
                side_effect=AssertionError("certificate must not be reread"),
            ),
            mock.patch.object(CTL, "validated_living_mind_command_context") as replay,
        ):
            disjoint = CTL.v2_schedule_projection()
        replay.assert_not_called()
        self.assertEqual(disjoint["compatibility"]["consulted_grandfather_ids"], [])

        overlapping = dict(
            grandfather,
            read_scope=["experiments/lm_core/command_center/work_objects.py"],
            write_scope=["experiments/lm_core/command_center/work_objects.py"],
        )
        certificate = {"grandfathered_legacy_rows": [overlapping]}
        with (
            mock.patch.object(CTL, "require_living_mind_v2", return_value=certificate),
            mock.patch.object(CTL, "v2_authority_records", return_value=[spec]),
            mock.patch.object(CTL._WORK_OBJECTS_MODULE, "project_all", return_value=[projection]),
            mock.patch.object(CTL, "v2_activity_projection", return_value=empty_activity),
            mock.patch.object(
                CTL,
                "validated_living_mind_command_context",
                side_effect=CTL.ProgramError("legacy evidence unavailable"),
            ),
        ):
            unavailable = CTL.v2_schedule_projection()
        self.assertEqual(unavailable["work"][0]["readiness"], "forensic_required")
        self.assertIn("unavailable", unavailable["compatibility"]["unavailable_reason"])

    def test_terminal_activity_is_diagnostic_not_global_scheduler_failure(self) -> None:
        spec = make_spec()
        projection = WO.project_work([spec], spec["work_id"])
        projection["stage"] = "complete"
        activity = {
            "active": [{
                "actor": "agent-worker",
                "expires_at": "2026-08-15T00:00:00Z",
                "object_sha256": spec["object_sha256"],
                "schema_version": 2,
                "session": "session-worker",
                "started_at": "2026-08-14T00:00:00Z",
                "state": "running",
                "work_id": spec["work_id"],
            }],
            "diagnostics": [],
        }
        with (
            mock.patch.object(
                CTL, "require_living_mind_v2",
                return_value={"grandfathered_legacy_rows": []},
            ),
            mock.patch.object(CTL, "v2_authority_records", return_value=[spec]),
            mock.patch.object(CTL._WORK_OBJECTS_MODULE, "project_all", return_value=[projection]),
            mock.patch.object(CTL, "v2_activity_projection", return_value=activity),
        ):
            result = CTL.v2_schedule_projection()
        self.assertEqual(result["active_work_ids"], [])
        self.assertEqual(result["work"][0]["readiness"], "terminal")
        self.assertEqual(
            result["activity_overlay"]["diagnostics"][0]["kind"],
            "stale_or_forensic_activity_ignored_by_scheduler",
        )

        args = SimpleNamespace(
            actor="agent-worker",
            object_sha=spec["object_sha256"],
            session="session-worker",
            state="running",
            ttl_hours=1.0,
            work=spec["work_id"],
        )
        with (
            mock.patch.object(CTL, "require_living_mind_v2"),
            mock.patch.object(CTL, "v2_authority_records", return_value=[spec]),
            mock.patch.object(
                CTL._WORK_OBJECTS_MODULE, "project_work", return_value=projection
            ),
        ):
            with self.assertRaisesRegex(CTL.ProgramError, "terminal"):
                CTL.cmd_lm_work_activity_start(args)

    def test_v2_activation_blocks_legacy_registration_recovery_roll_forward(self) -> None:
        operation_id = "a" * 64
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            path = home / "operations" / f"{operation_id}.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({
                "state": "running",
                "tool": "lm-register-batch",
            }), encoding="utf-8")
            with mock.patch.object(CTL, "living_mind_v2_active", return_value=True):
                with self.assertRaisesRegex(CTL.ProgramError, "cannot roll forward"):
                    CTL.reconcile_living_mind_operation(
                        home, operation_id, "legacy-session", "roll-forward"
                    )

    def test_v2_0060_before_0057_unknown_foreign_claim_is_disjoint_not_global_corruption(self) -> None:
        event_path = ROOT / (
            "program/events/20260814T113321Z-LM-CORE-RIG-handoff-8c88632ff970.json"
        )
        raw = event_path.read_bytes()
        event = json.loads(raw)
        self.assertEqual(len(raw), 1850)
        self.assertEqual(
            WO.sha256_bytes(raw),
            "36a9200dc929612d4082219726076fd1334913dcdcdd71245df94a39677b1aad",
        )
        self.assertEqual(
            event["content_sha256"],
            "8c88632ff970d818f5c5d88600b7c088b12f0204c9bc3cd80ac792ebd1a44932",
        )
        self.assertEqual(
            event["payload"]["session"],
            "20260814T113004Z-codex-sol-27dd72fe",
        )
        self.assertIn(
            "f8de7c283df11d020e72a6be01cd6f525ae871445ed4071b2692db3910fc1604",
            event["payload"]["summary"],
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
            schema_root = root / "program/living_mind"
            schema_root.mkdir(parents=True)
            for name in (
                "work_spec", "candidate", "review", "run_receipt", "decision",
                "work_message", "work_activation", "work_cutover",
            ):
                shutil.copy(ROOT / f"program/living_mind/{name}.schema.json", schema_root)
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            base_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()

            def branch_spec(suffix: str, branch: str) -> tuple[dict, str]:
                subprocess.run(["git", "checkout", "-qb", branch, base], cwd=root, check=True)
                spec = make_spec(
                    suffix=suffix,
                    work_id=f"lmw2-{suffix * 8}",
                )
                spec["scope"] = {
                    "read_paths": [f"experiments/lm_core/tests/{suffix}"],
                    "write_paths": [f"experiments/lm_core/tests/{suffix}"],
                }
                spec["prepublication_commit"] = base
                spec["prepublication_tree"] = base_tree
                spec = reseal(spec)
                relative = WO.object_relative_path(spec)
                WO.publish_bytes_no_replace(root, relative, WO.stable_json_bytes(spec))
                subprocess.run(["git", "add", relative.as_posix()], cwd=root, check=True)
                subprocess.run(["git", "commit", "-qm", suffix], cwd=root, check=True)
                return spec, relative.as_posix()

            work_0057, path_0057 = branch_spec("0057", "work-0057")
            work_0060, path_0060 = branch_spec("0060", "work-0060")
            subprocess.run(["git", "checkout", "-qb", "merge-0057-first", "work-0057"], cwd=root, check=True)
            subprocess.run(["git", "merge", "-q", "--no-ff", "work-0060", "-m", "merge"], cwd=root, check=True)
            first = WO.load_objects(root, verify_git=True, require_active=False)
            for record in first:
                WO.validate_introductions(root, record)
            first_bytes = {
                path: subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=root)
                for path in (path_0057, path_0060)
            }
            subprocess.run(["git", "checkout", "-qb", "merge-0060-first", "work-0060"], cwd=root, check=True)
            subprocess.run(["git", "merge", "-q", "--no-ff", "work-0057", "-m", "merge"], cwd=root, check=True)
            second = WO.load_objects(root, verify_git=True, require_active=False)
            for record in second:
                WO.validate_introductions(root, record)
            self.assertEqual(first_bytes, {
                path: subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=root)
                for path in (path_0057, path_0060)
            })
            self.assertEqual(WO.project_all(first), WO.project_all(second))

        unknown_0060_activity = {
            "schema_version": 2,
            "work_id": work_0060["work_id"],
            "object_sha256": work_0060["object_sha256"],
            "actor": "agent-0060",
            "session": "disconnected-session",
            "state": "running",
            "started_at": "2026-08-14T11:00:00Z",
            "expires_at": "2026-08-14T12:00:00Z",
        }
        activity = WO.project_activity(
            [unknown_0060_activity],
            now=dt.datetime(2026, 8, 14, 11, 30, tzinfo=dt.timezone.utc),
            known={work_0057["work_id"]: {work_0057["object_sha256"]}},
        )
        self.assertEqual(activity["active"], [])
        self.assertEqual(activity["diagnostics"][0]["kind"], "unknown_foreign_activity")
        forward = WO.project_all([work_0060, work_0057])
        reverse = WO.project_all([work_0057, work_0060])
        self.assertEqual(forward, reverse)
        plan = build_v2_scheduler_plan(forward)
        self.assertEqual(
            [row["work_id"] for row in plan["launch_candidates"]],
            sorted([work_0057["work_id"], work_0060["work_id"]]),
        )

    def test_head_ancestry_census_ignores_side_scar_but_rejects_lineage_readd(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            base = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            base_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()
            spec = make_spec(
                suffix="head_history",
                work_id="lmw2-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            )
            spec.update({
                "prepublication_commit": base,
                "prepublication_tree": base_tree,
            })
            spec = reseal(spec)
            relative = WO.object_relative_path(spec).as_posix()
            object_path = root / relative
            object_path.parent.mkdir(parents=True)
            object_path.write_bytes(WO.stable_json_bytes(spec))
            subprocess.run(["git", "add", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "introduce"], cwd=root, check=True)
            introduction = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()

            subprocess.run(["git", "checkout", "-qb", "side-scar"], cwd=root, check=True)
            subprocess.run(["git", "rm", "-q", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "side delete"], cwd=root, check=True)
            object_path.parent.mkdir(parents=True, exist_ok=True)
            object_path.write_bytes(WO.stable_json_bytes(spec))
            subprocess.run(["git", "add", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "side re-add"], cwd=root, check=True)
            subprocess.run(["git", "checkout", "-q", "main"], cwd=root, check=True)

            self.assertEqual(WO.validate_introductions(root, spec), [introduction])
            self.assertEqual(
                WO.validate_introductions_batch(root, [spec]),
                {relative: [introduction]},
            )

            subprocess.run(["git", "rm", "-q", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "lineage delete"], cwd=root, check=True)
            object_path.parent.mkdir(parents=True, exist_ok=True)
            object_path.write_bytes(WO.stable_json_bytes(spec))
            subprocess.run(["git", "add", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "lineage re-add"], cwd=root, check=True)

            with self.assertRaisesRegex(WO.ForensicRequired, "deletion/re-add history"):
                WO.validate_introductions(root, spec)
            with self.assertRaisesRegex(WO.ForensicRequired, "deletion/re-add history"):
                WO.validate_introductions_batch(root, [spec])

    def test_merged_sibling_introduction_authenticates_at_original_commit(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            base = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            base_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()

            subprocess.run(["git", "checkout", "-qb", "sibling"], cwd=root, check=True)
            spec = make_spec(
                suffix="merged_sibling",
                work_id="lmw2-bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
            )
            spec.update({
                "prepublication_commit": base,
                "prepublication_tree": base_tree,
            })
            spec = reseal(spec)
            relative = WO.object_relative_path(spec).as_posix()
            object_path = root / relative
            object_path.parent.mkdir(parents=True)
            object_path.write_bytes(WO.stable_json_bytes(spec))
            subprocess.run(["git", "add", relative], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "sibling introduction"], cwd=root, check=True)
            introduction = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()

            subprocess.run(["git", "checkout", "-q", "main"], cwd=root, check=True)
            marker.write_text("main\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "main advance"], cwd=root, check=True)
            subprocess.run(
                ["git", "merge", "-q", "--no-ff", "sibling", "-m", "merge sibling"],
                cwd=root,
                check=True,
            )

            self.assertEqual(WO.validate_introductions(root, spec), [introduction])
            self.assertEqual(
                WO.validate_introductions_batch(root, [spec]),
                {relative: [introduction]},
            )

    def test_review_and_decision_reports_may_be_exactly_co_introduced(self) -> None:
        report_bytes = b"exact co-introduced report\n"
        for object_type in ("review", "decision"):
            with self.subTest(object_type=object_type), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                parent, parent_tree = init_report_causality_repo(root)
                record = make_report_causality_record(
                    object_type,
                    parent,
                    parent_tree,
                    f"reports/{object_type}.md",
                    report_bytes,
                )
                introduction = commit_report_causality_record(
                    root, record, report_bytes=report_bytes
                )

                self.assertEqual(WO.validate_introductions(root, record), [introduction])
                WO.validate_git_causality(root, [record])

    def test_report_absent_at_parent_and_object_introduction_stays_invalid(self) -> None:
        report_bytes = b"late report cannot repair causality\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            parent, parent_tree = init_report_causality_repo(root)
            record = make_report_causality_record(
                "decision",
                parent,
                parent_tree,
                "reports/late-decision.md",
                report_bytes,
            )
            commit_report_causality_record(root, record, report_bytes=None)

            with self.assertRaisesRegex(WO.ForensicRequired, "is absent"):
                WO.validate_git_causality(root, [record])

            report_path = root / record["report"]["path"]
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_bytes(report_bytes)
            subprocess.run(
                ["git", "add", record["report"]["path"]], cwd=root, check=True
            )
            subprocess.run(
                ["git", "commit", "-qm", "unrelated later report"], cwd=root, check=True
            )
            with self.assertRaisesRegex(WO.ForensicRequired, "is absent"):
                WO.validate_git_causality(root, [record])

    def test_report_identity_rejects_wrong_introduction_and_current_bytes(self) -> None:
        exact = b"exact report bytes\n"
        wrong = b"wrong report bytes\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            parent, parent_tree = init_report_causality_repo(root)
            record = make_report_causality_record(
                "decision",
                parent,
                parent_tree,
                "reports/wrong-at-introduction.md",
                exact,
            )
            commit_report_causality_record(root, record, report_bytes=wrong)
            with self.assertRaisesRegex(WO.ForensicRequired, "bytes differ"):
                WO.validate_git_causality(root, [record])

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            parent, parent_tree = init_report_causality_repo(root)
            record = make_report_causality_record(
                "decision",
                parent,
                parent_tree,
                "reports/wrong-at-head.md",
                exact,
            )
            commit_report_causality_record(root, record, report_bytes=exact)
            report_path = root / record["report"]["path"]
            report_path.write_bytes(wrong)
            subprocess.run(
                ["git", "add", record["report"]["path"]], cwd=root, check=True
            )
            subprocess.run(
                ["git", "commit", "-qm", "drift report bytes"], cwd=root, check=True
            )
            with self.assertRaisesRegex(
                WO.ForensicRequired, "Decision report at current closure bytes differ"
            ):
                WO.validate_git_causality(root, [record])

    def test_report_compatibility_does_not_waive_object_role_or_digest_checks(self) -> None:
        report_bytes = b"exact report bytes\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            parent, parent_tree = init_report_causality_repo(root)
            (root / "marker.txt").write_text("intervening\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-qm", "intervening commit"], cwd=root, check=True
            )
            record = make_report_causality_record(
                "decision",
                parent,
                parent_tree,
                "reports/bad-object-introduction.md",
                report_bytes,
            )
            commit_report_causality_record(root, record, report_bytes=report_bytes)
            with self.assertRaisesRegex(
                WO.ForensicRequired, "is not a sole-parent child"
            ):
                WO.validate_introductions(root, record)

        wrong_role = fixture("decision")
        wrong_role["decision_maker"]["role"] = "producer"
        wrong_role = reseal(wrong_role)
        with self.assertRaises(WO.WorkObjectError):
            WO.validate_record(ROOT, wrong_role)

        wrong_digest = fixture("decision")
        wrong_digest["object_sha256"] = "0" * 64
        with self.assertRaisesRegex(WO.WorkObjectError, "object_sha256 mismatch"):
            WO.validate_record(ROOT, wrong_digest)

    def test_mutation_census_v1_enforces_singular_publication_and_protected_roots(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            outer = Path(temporary)
            root = outer / "repo"
            root.mkdir()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
            schema_root = root / "program/living_mind"
            schema_root.mkdir(parents=True)
            for name in (
                "work_spec", "candidate", "review", "run_receipt", "decision",
                "work_message", "work_activation", "work_cutover",
            ):
                shutil.copy(ROOT / f"program/living_mind/{name}.schema.json", schema_root)
            protected = root / "generated/protected.txt"
            protected.parent.mkdir()
            protected.write_text("unchanged\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            tree = subprocess.check_output(["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True).strip()
            spec = make_spec(suffix="cens")
            spec["prepublication_commit"] = head
            spec["prepublication_tree"] = tree
            spec = reseal(spec)
            record_file = outer / "record.json"
            record_file.write_bytes(WO.stable_json_bytes(spec))
            before = WO.mutation_census_v1(root)
            args = SimpleNamespace(record_file=str(record_file))
            with (
                mock.patch.object(CTL, "ROOT", root),
                mock.patch.object(CTL, "require_living_mind_v2"),
                mock.patch.object(CTL, "_WORK_OBJECTS_MODULE", WO),
                mock.patch.object(
                    CTL,
                    "focused_session_start_context",
                    return_value={
                        "packets": {
                            "LM-CORE-RIG": {
                                "roles": {"builder": "builder"},
                                "write_scope": ["*"],
                                "role_write_scope": {},
                            }
                        },
                        "policy": {
                            "roles": ["builder"],
                            "role_scoped_write_roles": [],
                        },
                    },
                ),
                mock.patch.object(WO, "require_activation"),
                mock.patch("builtins.print"),
            ):
                self.assertEqual(CTL.cmd_lm_work_object_publish(args), 0)
            after = WO.mutation_census_v1(root)
            census = WO.enforce_publication_mutation_v1(
                before, after, WO.object_relative_path(spec), idempotent=False
            )
            self.assertEqual(census["changed_paths"], [WO.object_relative_path(spec).as_posix()])
            protected_before = next(
                row for row in before["paths"] if row["path"] == "generated/protected.txt"
            )
            protected_row = next(row for row in after["paths"] if row["path"] == "generated/protected.txt")
            self.assertEqual(protected_row, protected_before)
            self.assertEqual(protected.read_bytes(), b"unchanged\n")

            subprocess.run(
                ["git", "add", WO.object_relative_path(spec).as_posix()], cwd=root, check=True
            )
            subprocess.run(["git", "commit", "-qm", "legal publication"], cwd=root, check=True)
            head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            tree = subprocess.check_output(["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True).strip()

            hostile = make_spec(suffix="bad1", work_id="lmw2-bad1bad1bad1bad1bad1bad1bad1bad1")
            hostile["prepublication_commit"] = head
            hostile["prepublication_tree"] = tree
            hostile = reseal(hostile)
            original_publish = WO.publish_bytes_no_replace

            def corrupt_generated(repo: Path, relative: Path, raw: bytes) -> Path:
                result = original_publish(repo, relative, raw)
                protected.write_text("mutated\n", encoding="utf-8")
                return result

            with (
                mock.patch.object(WO, "require_activation"),
                mock.patch.object(WO, "publish_bytes_no_replace", side_effect=corrupt_generated),
                self.assertRaisesRegex(WO.ForensicRequired, "mutation_census_v1"),
            ):
                WO.publish_object(root, hostile)

    def test_git_validation_snapshot_freezes_and_rejects_relevant_ref_aba(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            head_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()
            subprocess.run(["git", "checkout", "-qb", "transient"], cwd=root, check=True)
            marker.write_text("transient\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "transient"], cwd=root, check=True)
            transient = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            transient_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()
            subprocess.run(["git", "checkout", "-q", "main"], cwd=root, check=True)
            original_run = subprocess.run

            with mock.patch.object(WO.subprocess, "run", wraps=original_run) as git_run:
                with self.assertRaisesRegex(WO.ForensicRequired, "relevant refs changed"):
                    with WO.git_validation_snapshot(root):
                        snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                        root_key = str(root.resolve(strict=True))
                        view = Path(snapshot["roots"][root_key]["view"])
                        self.assertTrue(view.is_dir())
                        self.assertEqual(
                            snapshot["roots"][root_key]["refs"]["head_symbolic"],
                            "refs/heads/main",
                        )
                        self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
                        self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
                        # Move the live ref S -> T between two distinct uncached
                        # queries.  Both authority reads must still resolve in S.
                        original_run(
                            ["git", "update-ref", "refs/heads/main", transient],
                            cwd=root,
                            check=True,
                        )
                        self.assertNotEqual(head_tree, transient_tree)
                        self.assertEqual(WO._git(root, "rev-parse", "HEAD^{tree}"), head_tree)
                        with WO.git_validation_snapshot(root):
                            self.assertEqual(
                                WO._git_show_bytes(root, "HEAD", "marker.txt"), b"base\n"
                            )
                            self.assertEqual(
                                WO._git_show_bytes(root, "HEAD", "marker.txt"), b"base\n"
                            )
                            WO._require_ancestor(root, head, "HEAD", "test binding")
                            WO._require_ancestor(root, head, "HEAD", "test binding")
                            self.assertEqual(len(snapshot["workers"]), 1)
                        # Restore T -> S before the boundary.  The frozen view
                        # remains coherent, and the ref/reflog lease still sees
                        # the otherwise invisible ABA write.
                        original_run(
                            ["git", "update-ref", "refs/heads/main", head],
                            cwd=root,
                            check=True,
                        )
                self.assertEqual(snapshot["workers"], {})
                self.assertFalse(view.exists())
            exact_queries = [
                call
                for call in git_run.call_args_list
                if call.args
                and call.args[0]
                in (
                    ["git", "rev-parse", "HEAD"],
                    ["git", "rev-parse", "HEAD^{tree}"],
                    ["git", "show", "HEAD:marker.txt"],
                    ["git", "rev-list", "--parents", "HEAD"],
                )
            ]
            self.assertEqual(
                [call.args[0] for call in exact_queries],
                [
                    ["git", "rev-parse", "HEAD"],
                    ["git", "rev-parse", "HEAD^{tree}"],
                    ["git", "rev-list", "--parents", "HEAD"],
                ],
            )
            for call in exact_queries:
                self.assertEqual(call.kwargs["env"]["GIT_DIR"], str(view))
            self.assertFalse(
                any(
                    call.args
                    and call.args[0][0:3] == ["git", "merge-base", "--is-ancestor"]
                    for call in git_run.call_args_list
                )
            )

    def test_git_validation_snapshot_ignores_unrelated_ref_movement(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            head_tree = subprocess.check_output(
                ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
            ).strip()
            other = subprocess.check_output(
                ["git", "commit-tree", "HEAD^{tree}", "-p", "HEAD"],
                cwd=root,
                input="unrelated ref target\n",
                text=True,
            ).strip()
            subprocess.run(
                ["git", "branch", "unrelated", head], cwd=root, check=True
            )

            with WO.git_validation_snapshot(root):
                snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                root_key = str(root.resolve(strict=True))
                state = snapshot["roots"][root_key]
                view = Path(state["view"])
                self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
                self.assertEqual(
                    set(state["relevant_refs"]), {"HEAD", "refs/heads/main"}
                )
                subprocess.run(
                    ["git", "update-ref", "refs/heads/unrelated", other],
                    cwd=root,
                    check=True,
                )
                self.assertEqual(
                    WO._git(root, "rev-parse", "HEAD^{tree}"), head_tree
                )

            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_snapshot_rejects_absent_ref_without_aba_witness(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            transient = subprocess.check_output(
                ["git", "commit-tree", "HEAD^{tree}", "-p", "HEAD"],
                cwd=root,
                input="absent ABA target\n",
                text=True,
            ).strip()
            absent = "refs/heads/absent"
            original_exact = WO._git_exact_ref_value

            def absent_aba(repo: Path, head_path: Path, name: str):
                if name == absent:
                    subprocess.run(
                        ["git", "update-ref", absent, transient], cwd=root, check=True
                    )
                    subprocess.run(
                        ["git", "update-ref", "-d", absent, transient],
                        cwd=root,
                        check=True,
                    )
                return original_exact(repo, head_path, name)

            with mock.patch.object(
                WO, "_git_exact_ref_value", side_effect=absent_aba
            ):
                with WO.git_validation_snapshot(root):
                    snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                    root_key = str(root.resolve(strict=True))
                    state = snapshot["roots"][root_key]
                    view = Path(state["view"])
                    with self.assertRaisesRegex(
                        WO.ForensicRequired, "no backend-stable ABA witness"
                    ):
                        WO._run_git_query(
                            ["git", "rev-parse", "--verify", absent], cwd=root
                        )
                    self.assertNotIn(absent, state["relevant_refs"])
                    self.assertNotEqual(
                        subprocess.run(
                            ["git", "show-ref", "--verify", "--quiet", absent],
                            cwd=root,
                            check=False,
                        ).returncode,
                        0,
                    )

            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_snapshot_rejects_packed_ref_without_aba_witness(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            transient = subprocess.check_output(
                ["git", "commit-tree", "HEAD^{tree}", "-p", "HEAD"],
                cwd=root,
                input="packed ABA target\n",
                text=True,
            ).strip()
            packed = "refs/heads/packed-only"
            subprocess.run(
                ["git", "config", "core.logAllRefUpdates", "false"],
                cwd=root,
                check=True,
            )
            subprocess.run(
                ["git", "update-ref", "--no-create-reflog", packed, head],
                cwd=root,
                check=True,
            )
            packed_log = root / ".git/logs/refs/heads/packed-only"
            packed_log.unlink(missing_ok=True)
            subprocess.run(["git", "pack-refs", "--all", "--prune"], cwd=root, check=True)
            packed_loose = root / ".git/refs/heads/packed-only"
            self.assertFalse(packed_loose.exists())
            self.assertFalse(packed_log.exists())
            original_exact = WO._git_exact_ref_value

            def packed_aba(repo: Path, head_path: Path, name: str):
                if name == packed:
                    subprocess.run(
                        [
                            "git", "update-ref", "--no-create-reflog", packed,
                            transient, head,
                        ],
                        cwd=root,
                        check=True,
                    )
                    subprocess.run(
                        [
                            "git", "update-ref", "--no-create-reflog", packed,
                            head, transient,
                        ],
                        cwd=root,
                        check=True,
                    )
                    subprocess.run(
                        ["git", "pack-refs", "--all", "--prune"],
                        cwd=root,
                        check=True,
                    )
                    packed_log.unlink(missing_ok=True)
                return original_exact(repo, head_path, name)

            with mock.patch.object(
                WO, "_git_exact_ref_value", side_effect=packed_aba
            ):
                with WO.git_validation_snapshot(root):
                    snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                    root_key = str(root.resolve(strict=True))
                    state = snapshot["roots"][root_key]
                    view = Path(state["view"])
                    with self.assertRaisesRegex(
                        WO.ForensicRequired, "no backend-stable ABA witness"
                    ):
                        WO._run_git_query(
                            ["git", "rev-parse", "--verify", packed], cwd=root
                        )
                    self.assertNotIn(packed, state["relevant_refs"])
                    self.assertEqual(
                        subprocess.check_output(
                            ["git", "rev-parse", packed], cwd=root, text=True
                        ).strip(),
                        head,
                    )
                    self.assertFalse(packed_loose.exists())
                    self.assertFalse(packed_log.exists())

            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_snapshot_rejects_explicit_queried_ref_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            other = subprocess.check_output(
                ["git", "commit-tree", "HEAD^{tree}", "-p", "HEAD"],
                cwd=root,
                input="queried ref target\n",
                text=True,
            ).strip()
            subprocess.run(["git", "branch", "queried", head], cwd=root, check=True)

            with self.assertRaisesRegex(WO.ForensicRequired, "relevant refs changed"):
                with WO.git_validation_snapshot(root):
                    snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                    root_key = str(root.resolve(strict=True))
                    state = snapshot["roots"][root_key]
                    view = Path(state["view"])
                    self.assertEqual(
                        WO._git(root, "rev-parse", "refs/heads/queried"), head
                    )
                    self.assertIn("refs/heads/queried", state["relevant_refs"])
                    subprocess.run(
                        ["git", "update-ref", "refs/heads/queried", other],
                        cwd=root,
                        check=True,
                    )

            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_snapshot_rejects_symbolic_head_identity_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            subprocess.run(["git", "branch", "alias", head], cwd=root, check=True)
            original_run = subprocess.run

            try:
                with self.assertRaisesRegex(WO.ForensicRequired, "refs changed"):
                    with WO.git_validation_snapshot(root):
                        snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                        root_key = str(root.resolve(strict=True))
                        view = Path(snapshot["roots"][root_key]["view"])
                        refs = snapshot["roots"][root_key]["refs"]
                        self.assertEqual(refs["head_oid"], head)
                        self.assertEqual(refs["head_symbolic"], "refs/heads/main")
                        original_run(
                            ["git", "symbolic-ref", "HEAD", "refs/heads/alias"],
                            cwd=root,
                            check=True,
                        )
                        # Both symbolic names resolve to the same OID and the
                        # ref map did not change.  Raw HEAD identity still must.
                        self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
            finally:
                original_run(
                    ["git", "symbolic-ref", "HEAD", "refs/heads/main"],
                    cwd=root,
                    check=True,
                )
            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

            try:
                with self.assertRaisesRegex(WO.ForensicRequired, "refs changed"):
                    with WO.git_validation_snapshot(root):
                        snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                        root_key = str(root.resolve(strict=True))
                        view = Path(snapshot["roots"][root_key]["view"])
                        original_run(
                            ["git", "update-ref", "--no-deref", "HEAD", head],
                            cwd=root,
                            check=True,
                        )
                        # Attached and detached HEAD resolve to the same OID;
                        # their direct/symbolic identities are not equivalent.
                        self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
            finally:
                original_run(
                    ["git", "symbolic-ref", "HEAD", "refs/heads/main"],
                    cwd=root,
                    check=True,
                )
            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_snapshot_ref_drift_fails_and_discards_cache(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            original_run = subprocess.run

            with self.assertRaisesRegex(WO.ForensicRequired, "refs changed"):
                with WO.git_validation_snapshot(root):
                    snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                    root_key = str(root.resolve(strict=True))
                    view = Path(snapshot["roots"][root_key]["view"])
                    self.assertEqual(WO._git(root, "rev-parse", "HEAD"), head)
                    self.assertEqual(WO._git_show_bytes(root, "HEAD", "marker.txt"), b"base\n")
                    marker.write_text("advanced\n", encoding="utf-8")
                    original_run(["git", "add", "marker.txt"], cwd=root, check=True)
                    original_run(["git", "commit", "-qm", "advance"], cwd=root, check=True)

            self.assertEqual(snapshot["workers"], {})
            self.assertFalse(view.exists())
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

            advanced = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            self.assertNotEqual(advanced, head)
            with WO.git_validation_snapshot(root):
                self.assertEqual(WO._git(root, "rev-parse", "HEAD"), advanced)

    def test_git_validation_unbound_sentinel_blocks_restored_repository(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            marker = root / "marker.txt"
            marker.write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "add", "marker.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip()
            hidden = root / ".git.hidden"
            os.rename(root / ".git", hidden)
            original_run = subprocess.run

            def fail_initial_bind(repo: Path) -> dict[str, str]:
                self.assertFalse((repo / ".git").exists())
                raise WO.ForensicRequired("injected initial repository bind failure")

            with (
                mock.patch.object(
                    WO, "_git_repository_layout", side_effect=fail_initial_bind
                ) as bind,
                mock.patch.object(WO.subprocess, "run", wraps=original_run) as git_run,
            ):
                with self.assertRaisesRegex(WO.ForensicRequired, "marker changed"):
                    with WO.git_validation_snapshot(root):
                        snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                        self.assertIsNotNone(snapshot)
                        root_key = str(root.resolve(strict=True))
                        self.assertEqual(snapshot["roots"], {})
                        self.assertEqual(list(snapshot["unbound_roots"]), [root_key])
                        directory_fd = snapshot["unbound_roots"][root_key]["directory_fd"]
                        os.rename(hidden, root / ".git")
                        with self.assertRaisesRegex(
                            WO.ForensicRequired, "terminally unbound"
                        ):
                            WO._git(root, "rev-parse", "HEAD")
                        with self.assertRaisesRegex(
                            WO.ForensicRequired, "terminally unbound"
                        ):
                            WO._git_show_bytes(root, "HEAD", "marker.txt")
                        with self.assertRaisesRegex(
                            WO.ForensicRequired, "terminally unbound"
                        ):
                            WO._is_ancestor(root, head, "HEAD")
                        with self.assertRaisesRegex(
                            WO.ForensicRequired, "terminally unbound"
                        ):
                            with WO.git_validation_snapshot(root):
                                self.fail("nested sentinel context yielded")

            self.assertEqual(bind.call_count, 1)
            self.assertEqual(git_run.call_count, 0)
            self.assertFalse(
                any(
                    call.args and call.args[0] == ["git", "rev-parse", "HEAD"]
                    for call in git_run.call_args_list
                )
            )
            for name in (
                "queries", "roots", "unbound_roots", "validations", "workers", "blobs",
                "commit_parents", "ancestry",
            ):
                self.assertEqual(snapshot[name], {})
            with self.assertRaises(OSError):
                os.fstat(directory_fd)
            self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_git_validation_unbound_sentinel_cleans_success_and_body_failure(self) -> None:
        for body_failure in (False, True):
            with self.subTest(body_failure=body_failure), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                expected = (
                    self.assertRaisesRegex(RuntimeError, "hostile body failure")
                    if body_failure
                    else contextlib.nullcontext()
                )
                snapshot = None
                directory_fd = None
                with expected:
                    with mock.patch.object(
                        WO,
                        "_git_repository_layout",
                        side_effect=WO.ForensicRequired(
                            "injected initial repository bind failure"
                        ),
                    ) as bind:
                        with WO.git_validation_snapshot(root):
                            snapshot = WO._GIT_VALIDATION_SNAPSHOT.get()
                            root_key = str(root.resolve(strict=True))
                            directory_fd = snapshot["unbound_roots"][root_key]["directory_fd"]
                            if body_failure:
                                raise RuntimeError("hostile body failure")
                        self.assertEqual(bind.call_count, 1)
                self.assertIsNotNone(snapshot)
                self.assertIsNotNone(directory_fd)
                for name in (
                    "queries", "roots", "unbound_roots", "validations", "workers", "blobs",
                    "commit_parents", "ancestry",
                ):
                    self.assertEqual(snapshot[name], {})
                with self.assertRaises(OSError):
                    os.fstat(directory_fd)
                self.assertIsNone(WO._GIT_VALIDATION_SNAPSHOT.get())

    def test_canonical_parser_rejects_duplicate_keys_and_nonfinite_values(self) -> None:
        with self.assertRaisesRegex(WO.WorkObjectError, "duplicate JSON key"):
            WO.parse_json_bytes(b'{"value": 1, "value": 2}\n', require_stable=False)
        with self.assertRaisesRegex(WO.WorkObjectError, "non-finite"):
            WO.parse_json_bytes(b'{"value": NaN}\n', require_stable=False)
        with self.assertRaisesRegex(WO.WorkObjectError, "not finite JSON"):
            WO.stable_json({"value": float("nan")})

    def test_schema_fixtures_and_inert_descriptor_are_closed_and_digest_bound(self) -> None:
        for name in (
            "work_spec", "candidate", "review", "run_receipt", "decision", "work_message",
        ):
            value = fixture(name)
            self.assertEqual(WO.validate_record(ROOT, value), value)
            forged = dict(value)
            forged["unexpected"] = True
            with self.assertRaises(WO.WorkObjectError):
                WO.validate_record(ROOT, forged)
        descriptor = WO.read_stable_json(ROOT / "program/living_mind/work_cutover.json")
        self.assertEqual(descriptor["state"], "inactive")
        self.assertEqual(WO.schema_errors(descriptor, WO.load_schema(ROOT, "work_cutover")), [])
        self.assertEqual(descriptor["object_sha256"], WO.object_sha256(descriptor))

    def test_publication_is_inactive_by_default_and_no_replace_is_idempotent(self) -> None:
        spec = make_spec()
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.name", "Work Object Fixture"],
                cwd=root,
                check=True,
            )
            subprocess.run(
                ["git", "config", "user.email", "work-object-fixture@example.invalid"],
                cwd=root,
                check=True,
            )
            (root / ".fixture-ref-witness").write_text(
                "stable ref witness\n", encoding="utf-8"
            )
            subprocess.run(
                ["git", "add", "--", ".fixture-ref-witness"], cwd=root, check=True
            )
            commit_environment = {
                **os.environ,
                "GIT_AUTHOR_DATE": "2000-01-01T00:00:00+00:00",
                "GIT_COMMITTER_DATE": "2000-01-01T00:00:00+00:00",
            }
            subprocess.run(
                [
                    "git", "-c", "commit.gpgsign=false", "commit", "-q", "-m",
                    "test: establish fixture ref witness",
                ],
                cwd=root,
                env=commit_environment,
                check=True,
            )
            target = root / "program/living_mind"
            target.mkdir(parents=True)
            for name in (
                "work_spec", "candidate", "review", "run_receipt", "decision", "work_message",
                "work_activation", "work_cutover",
            ):
                shutil.copy(ROOT / f"program/living_mind/{name}.schema.json", target)
            with self.assertRaisesRegex(WO.WorkObjectError, "inactive"):
                WO.publish_object(root, spec)
            shutil.copy(FIXTURES / "work_activation.valid.json", target / "work_activation.json")
            with self.assertRaises(WO.ForensicRequired):
                WO.publish_object(root, spec)
            relative = WO.object_relative_path(spec)
            first = WO.publish_bytes_no_replace(root, relative, WO.stable_json_bytes(spec))
            second = WO.publish_bytes_no_replace(root, relative, WO.stable_json_bytes(spec))
            self.assertEqual(first, second)
            self.assertEqual(first.read_bytes(), WO.stable_json_bytes(spec))
            first.write_bytes(b"tampered\n")
            with self.assertRaisesRegex(WO.WorkObjectError, "unequal"):
                WO.publish_bytes_no_replace(root, relative, WO.stable_json_bytes(spec))

    def test_engineering_stage_reaches_decision_pending_only_after_software_pass(self) -> None:
        spec = make_spec()
        candidate = make_candidate(spec)
        review = make_review(spec, candidate, "software")
        self.assertEqual(WO.project_work([spec], spec["work_id"])["stage"], "registered")
        self.assertEqual(
            WO.project_work([spec, candidate], spec["work_id"])["stage"],
            "candidate_submitted",
        )
        self.assertEqual(
            WO.project_work([spec, candidate, review], spec["work_id"])["stage"],
            "decision_pending",
        )

    def test_scientific_stage_table_requires_all_gates_receipt_result_and_decision(self) -> None:
        spec = make_spec(scientific=True)
        candidate = make_candidate(spec)
        reviews = [
            make_review(spec, spec, "contract"),
            make_review(spec, candidate, "prereg"),
            make_review(spec, candidate, "software"),
        ]
        self.assertEqual(
            WO.project_work([spec, candidate, *reviews[:-1]], spec["work_id"])["stage"],
            "candidate_submitted",
        )
        self.assertEqual(
            WO.project_work([spec, candidate, *reviews], spec["work_id"])["stage"],
            "execution_ready",
        )
        receipt = make_receipt(spec, candidate)
        self.assertEqual(
            WO.project_work([spec, candidate, *reviews, receipt], spec["work_id"])["stage"],
            "receipt_submitted",
        )
        result_review = make_review(spec, receipt, "result")
        all_reviews = [*reviews, result_review]
        records = [spec, candidate, *all_reviews, receipt]
        self.assertEqual(WO.project_work(records, spec["work_id"])["stage"], "decision_pending")
        decision = make_decision(spec, [spec, candidate, receipt], all_reviews)
        self.assertEqual(
            WO.project_work([*records, decision], spec["work_id"])["stage"],
            "complete",
        )

        failed = deepcopy(receipt)
        failed["exit"] = {"exit_code": 7, "signal": None, "timed_out": False}
        failed = reseal(failed)
        failed_review = make_review(spec, failed, "result")
        failed_reviews = [*reviews, failed_review]
        failed_decision = make_decision(
            spec, [spec, candidate, failed], failed_reviews
        )
        self.assertEqual(
            WO.project_work(
                [spec, candidate, *failed_reviews, failed, failed_decision],
                spec["work_id"],
            )["stage"],
            "FORENSIC_REQUIRED",
        )

    def test_candidate_fork_is_forensic_required(self) -> None:
        spec = make_spec()
        left = make_candidate(spec, actor="producer-left")
        right = make_candidate(spec, actor="producer-right")
        projection = WO.project_work([spec, left, right], spec["work_id"])
        self.assertEqual(projection["stage"], "FORENSIC_REQUIRED")
        self.assertIn("Candidate", projection["blockers"][0])

    def test_comparable_candidate_revision_has_one_causal_head(self) -> None:
        spec = make_spec()
        first = make_candidate(spec, actor="producer-first")
        second = make_candidate(spec, actor="producer-second")
        second["predecessor_digests"] = [first["object_sha256"]]
        second = reseal(second)
        projection = WO.project_work([spec, second, first], spec["work_id"])
        self.assertEqual(projection["stage"], "candidate_submitted")
        self.assertEqual(
            projection["launch_context"]["candidate_sha256"], second["object_sha256"]
        )

    def test_candidate_scope_escape_and_unregistered_scientific_argv_are_forensic(self) -> None:
        engineering = make_spec()
        escaped = make_candidate(engineering)
        escaped["changed_paths"] = ["outside/escape.py"]
        escaped["content_inventory"][0]["path"] = "outside/escape.py"
        escaped = reseal(escaped)
        self.assertEqual(
            WO.project_work([engineering, escaped], engineering["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )
        scientific = make_spec(scientific=True)
        candidate = make_candidate(scientific)
        receipt = make_receipt(scientific, candidate)
        receipt["argv"] = ["python3", "totally-unregistered.py"]
        receipt = reseal(receipt)
        self.assertEqual(
            WO.project_work([scientific, candidate, receipt], scientific["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )
        bad_environment = make_receipt(scientific, candidate)
        bad_environment["environment"][0]["value"] = "drifted"
        bad_environment = reseal(bad_environment)
        self.assertEqual(
            WO.project_work(
                [scientific, candidate, bad_environment], scientific["work_id"]
            )["stage"],
            "FORENSIC_REQUIRED",
        )
        bad_command_digest = make_receipt(scientific, candidate)
        bad_command_digest["execution"]["command_sha256"] = "0" * 64
        bad_command_digest = reseal(bad_command_digest)
        self.assertEqual(
            WO.project_work(
                [scientific, candidate, bad_command_digest], scientific["work_id"]
            )["stage"],
            "FORENSIC_REQUIRED",
        )

    def test_malformed_or_old_generation_message_never_enters_authority(self) -> None:
        spec = make_spec()
        malformed = {"object_type": "work_message", "work_id": spec["work_id"]}
        self.assertEqual(
            WO.project_work([spec, malformed], spec["work_id"])["stage"], "registered"
        )

    def test_messages_are_non_authoritative_and_reply_order_is_causal(self) -> None:
        spec = make_spec()
        candidate = make_candidate(spec)
        first = make_message(spec, body="first", target=candidate["object_sha256"])
        second = make_message(spec, body="second", reply=first["object_sha256"])
        base = WO.project_work([spec, candidate], spec["work_id"])
        with_messages = WO.project_work([spec, candidate, second, first], spec["work_id"])
        self.assertEqual(base["stage"], with_messages["stage"])
        self.assertEqual(
            [row["object_sha256"] for row in WO.list_messages(
                [spec, candidate, second, first], spec["work_id"]
            )],
            [first["object_sha256"], second["object_sha256"]],
        )
        self.assertEqual(
            [row["object_sha256"] for row in WO.list_messages(
                [spec, candidate, second, first],
                spec["work_id"],
                after=first["object_sha256"],
            )],
            [second["object_sha256"]],
        )
        spoofed = deepcopy(second)
        spoofed["payload"]["body"] = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
        spoofed = reseal(spoofed)
        with self.assertRaisesRegex(WO.WorkObjectError, "secret scan"):
            WO.list_messages([spec, candidate, first, spoofed], spec["work_id"])
        absent_target = make_message(spec, body="missing", target="f" * 64)
        with self.assertRaisesRegex(WO.WorkObjectError, "target is absent"):
            WO.list_messages([spec, candidate, absent_target], spec["work_id"])

    def test_premature_complete_decision_is_forensic_and_late_review_is_repairable(self) -> None:
        spec = make_spec()
        premature = make_decision(spec, [spec], [])
        self.assertEqual(
            WO.project_work([spec, premature], spec["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )
        candidate = make_candidate(spec)
        first = make_review(spec, candidate, "software")
        decision = make_decision(spec, [spec, candidate], [first])
        self.assertEqual(
            WO.project_work([spec, candidate, first, decision], spec["work_id"])["stage"],
            "complete",
        )
        late = make_review(spec, candidate, "software", reviewer_suffix="-late")
        stale = WO.project_work(
            [spec, candidate, first, decision, late], spec["work_id"]
        )
        self.assertEqual(stale["stage"], "FORENSIC_REQUIRED")
        replacement = make_decision(
            spec,
            [spec, candidate, decision],
            [first, late],
            decider_suffix="-replacement",
        )
        repaired = WO.project_work(
            [spec, candidate, first, decision, late, replacement], spec["work_id"]
        )
        self.assertEqual(repaired["stage"], "complete")
        hidden = make_decision(
            spec,
            [spec, candidate, premature],
            [first],
            decider_suffix="-cannot-hide-premature",
        )
        self.assertEqual(
            WO.project_work(
                [spec, candidate, first, premature, hidden], spec["work_id"]
            )["stage"],
            "FORENSIC_REQUIRED",
        )

    def test_authority_loader_ignores_hostile_message_directory(self) -> None:
        spec = make_spec()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            schema_root = root / "program/living_mind"
            schema_root.mkdir(parents=True)
            for name in (
                "work_spec", "candidate", "review", "run_receipt", "decision",
                "work_message", "work_activation", "work_cutover",
            ):
                shutil.copy(ROOT / f"program/living_mind/{name}.schema.json", schema_root)
            WO.publish_bytes_no_replace(
                root, WO.object_relative_path(spec), WO.stable_json_bytes(spec)
            )
            message_dir = (
                root / "program/living_mind/work_objects" / spec["work_id"] / "work_message"
            )
            hostile_target = root / "hostile-message-target"
            hostile_target.mkdir()
            os.symlink(hostile_target, message_dir)
            loaded = WO.load_objects(
                root,
                work_id=spec["work_id"],
                verify_git=False,
                require_active=False,
                authority_only=True,
            )
            self.assertEqual([row["object_sha256"] for row in loaded], [spec["object_sha256"]])

    def test_review_execution_and_decision_custody_transplants_fail_locally(self) -> None:
        spec = make_spec(scientific=True)
        candidate = make_candidate(spec)
        review = make_review(spec, candidate, "software")
        review["reviewer"]["session_id"] = candidate["producer"]["session_id"]
        review = reseal(review)
        self.assertEqual(
            WO.project_work([spec, candidate, review], spec["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )
        receipt = make_receipt(spec, candidate)
        receipt["executor"]["actor_id"] = candidate["producer"]["actor_id"]
        receipt = reseal(receipt)
        self.assertEqual(
            WO.project_work([spec, candidate, receipt], spec["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )

    def test_exact_transitive_dependency_binding_is_required(self) -> None:
        dependency = make_spec(
            suffix="dependency", work_id="lmw2-11111111111111111111111111111111"
        )
        candidate = make_candidate(dependency)
        review = make_review(dependency, candidate, "software")
        decision = make_decision(dependency, [dependency, candidate], [review])
        dependent = make_spec(
            suffix="dependent", work_id="lmw2-22222222222222222222222222222222"
        )
        dependent["dependencies"] = [{
            "work_id": dependency["work_id"],
            "work_spec_sha256": dependency["object_sha256"],
            "decision_sha256": decision["object_sha256"],
        }]
        dependent = reseal(dependent)
        records = [dependent, dependency, candidate, review, decision]
        projection = WO.project_work(records, dependent["work_id"])
        self.assertEqual(projection["stage"], "registered")
        forged = deepcopy(dependent)
        forged["dependencies"][0]["decision_sha256"] = "f" * 64
        forged = reseal(forged)
        self.assertEqual(
            WO.project_work([forged, *records[1:]], forged["work_id"])["stage"],
            "FORENSIC_REQUIRED",
        )

    def test_multi_root_dependency_union_loads_diamond_once_and_batches_git(self) -> None:
        root_id = "lmw2-11111111111111111111111111111111"
        left_id = "lmw2-22222222222222222222222222222222"
        right_id = "lmw2-33333333333333333333333333333333"
        shared_id = "lmw2-44444444444444444444444444444444"
        dependencies = {
            root_id: [left_id, right_id],
            left_id: [shared_id],
            right_id: [shared_id],
            shared_id: [],
        }
        shards = {
            work_id: [{"object_sha256": str(index) * 64}]
            for index, work_id in enumerate(dependencies, start=1)
        }
        loads: list[tuple[str, bool, bool, bool]] = []

        def load_shard(
            _root: Path,
            *,
            work_id: str,
            verify_git: bool,
            require_active: bool,
            authority_only: bool,
        ) -> list[dict]:
            loads.append((work_id, verify_git, require_active, authority_only))
            return shards[work_id]

        def close_shard(_records: list[dict], work_id: str) -> dict:
            return {
                "work_spec": {
                    "dependencies": [
                        {"work_id": dependency_id}
                        for dependency_id in dependencies[work_id]
                    ]
                }
            }

        with (
            mock.patch.object(WO, "require_activation") as activate,
            mock.patch.object(WO, "load_objects", side_effect=load_shard),
            mock.patch.object(WO, "validate_closure", side_effect=close_shard),
            mock.patch.object(WO, "validate_introductions_batch") as introductions,
        ):
            records = WO._load_affected_objects_for_roots(
                Path("/unused"), [root_id, right_id]
            )

        activate.assert_called_once_with(Path("/unused"))
        self.assertEqual({row[0] for row in loads}, set(dependencies))
        self.assertEqual(len(loads), len(dependencies))
        self.assertTrue(all(row[1:] == (False, False, True) for row in loads))
        introductions.assert_called_once_with(Path("/unused"), records)

    def test_dependency_union_does_not_authenticate_partial_structural_load(self) -> None:
        root_id = "lmw2-11111111111111111111111111111111"
        bad_id = "lmw2-22222222222222222222222222222222"
        root_record = {"object_sha256": "1" * 64}
        bad_record = {"object_sha256": "2" * 64}

        def load_shard(_root: Path, *, work_id: str, **_kwargs: object) -> list[dict]:
            return [root_record if work_id == root_id else bad_record]

        def close_shard(_records: list[dict], work_id: str) -> dict:
            if work_id == bad_id:
                raise WO.ForensicRequired("bad dependency shard")
            return {"work_spec": {"dependencies": [{"work_id": bad_id}]}}

        with (
            mock.patch.object(WO, "require_activation"),
            mock.patch.object(WO, "load_objects", side_effect=load_shard),
            mock.patch.object(WO, "validate_closure", side_effect=close_shard),
            mock.patch.object(WO, "validate_introductions_batch") as introductions,
        ):
            with self.assertRaisesRegex(WO.ForensicRequired, "bad dependency shard"):
                WO._load_affected_objects_for_roots(Path("/unused"), [root_id])

        introductions.assert_not_called()

    def test_duplicate_display_id_is_global_projection_forensic(self) -> None:
        left = make_spec(work_id="lmw2-11111111111111111111111111111111")
        right = make_spec(work_id="lmw2-22222222222222222222222222222222")
        projections = WO.project_all([right, left])
        self.assertEqual({row["stage"] for row in projections}, {"FORENSIC_REQUIRED"})

    def test_global_display_scan_fails_closed_on_malformed_work_spec_shard(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            schema_dir = root / "program/living_mind"
            schema_dir.mkdir(parents=True)
            shutil.copy(
                ROOT / "program/living_mind/work_spec.schema.json",
                schema_dir / "work_spec.schema.json",
            )
            hostile = schema_dir / (
                "work_objects/lmw2-22222222222222222222222222222222/work_spec"
            )
            hostile.mkdir(parents=True)
            (hostile / f"{'a' * 64}.json").write_bytes(b"{}\n")
            with self.assertRaisesRegex(WO.ForensicRequired, "invalid WorkSpec shard"):
                WO.display_id_conflicts(
                    root,
                    "lmw2-11111111111111111111111111111111",
                    "LMWORK_DUPLICATE",
                    verify_git=False,
                )

    def test_global_display_scan_git_subprocess_count_is_constant(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "test"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "test@example.invalid"],
                cwd=root,
                check=True,
            )
            schema_dir = root / "program/living_mind"
            schema_dir.mkdir(parents=True)
            shutil.copy(
                ROOT / "program/living_mind/work_spec.schema.json",
                schema_dir / "work_spec.schema.json",
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "base"], cwd=root, check=True)

            specs = []
            for index in range(1, 5):
                parent = subprocess.check_output(
                    ["git", "rev-parse", "HEAD"], cwd=root, text=True
                ).strip()
                parent_tree = subprocess.check_output(
                    ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
                ).strip()
                spec = make_spec(
                    suffix=f"scan_{index}",
                    work_id=f"lmw2-{index:032x}",
                )
                spec.update({
                    "display_id": "LMWORK_DUPLICATE",
                    "prepublication_commit": parent,
                    "prepublication_tree": parent_tree,
                })
                spec = reseal(spec)
                relative = WO.object_relative_path(spec)
                path = root / relative
                path.parent.mkdir(parents=True)
                path.write_bytes(WO.stable_json_bytes(spec))
                subprocess.run(["git", "add", relative.as_posix()], cwd=root, check=True)
                subprocess.run(
                    ["git", "commit", "-qm", f"spec {index}"], cwd=root, check=True
                )
                specs.append(spec)

            original_run = subprocess.run
            with mock.patch.object(WO.subprocess, "run", wraps=original_run) as legacy_run:
                for spec in specs:
                    WO.validate_introductions(root, spec)
            with mock.patch.object(WO.subprocess, "run", wraps=original_run) as git_run:
                self.assertEqual(
                    WO.display_id_conflicts(
                        root,
                        specs[0]["work_id"],
                        "LMWORK_DUPLICATE",
                        verify_git=True,
                    ),
                    [row["work_id"] for row in specs[1:]],
                )
            # The legacy loop used six Git subprocesses per WorkSpec (24 here).
            # The batched census uses six total, independent of WorkSpec count.
            self.assertEqual(legacy_run.call_count, 24)
            self.assertEqual(git_run.call_count, 6)

            with mock.patch.object(
                WO,
                "validate_introductions_batch",
                side_effect=WO.ForensicRequired("batch census failed"),
            ):
                with self.assertRaisesRegex(WO.ForensicRequired, "batch census failed"):
                    WO.display_id_conflicts(
                        root,
                        specs[0]["work_id"],
                        "LMWORK_DUPLICATE",
                        verify_git=True,
                    )

    def test_dangling_activation_symlink_is_forensic_not_inactive(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / WO.ACTIVATION_RELATIVE
            path.parent.mkdir(parents=True)
            os.symlink(root / "missing-activation.json", path)
            with self.assertRaisesRegex(WO.ForensicRequired, "singly linked regular file"):
                WO.activation_available(root)

    def test_activation_absence_is_allowed_only_before_first_git_introduction(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(
                ["git", "config", "user.email", "v2-test@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(
                ["git", "config", "user.name", "Living Mind v2 test"],
                cwd=root,
                check=True,
            )
            path = root / WO.ACTIVATION_RELATIVE
            path.parent.mkdir(parents=True)
            path.write_text("prospective activation bytes\n", encoding="utf-8")
            subprocess.run(["git", "add", path.relative_to(root)], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-q", "-m", "introduce activation"],
                cwd=root,
                check=True,
            )
            path.unlink()
            with self.assertRaisesRegex(WO.ForensicRequired, "missing after"):
                WO.load_activation(root)

    def test_grandfather_snapshot_membership_is_derived_not_caller_released(self) -> None:
        snapshot = WO.legacy_grandfather_snapshot(ROOT, "HEAD")
        work_ids = {row["work_id"] for row in snapshot}
        self.assertNotIn("LMWORK-0060", work_ids)  # typed complete/PASS
        self.assertNotIn("LMWORK-0056", work_ids)  # typed blocked/FATAL
        self.assertIn("LMWORK-0002", work_ids)  # old administrative block
        self.assertNotIn("LMWORK-0062", work_ids)  # typed complete/PASS at activation parent

    def test_no_replace_rejects_symlink_hardlink_escape_and_crash_residue(self) -> None:
        spec = make_spec()
        relative = WO.object_relative_path(spec)
        raw = WO.stable_json_bytes(spec)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaisesRegex(WO.WorkObjectError, "safe Foundation-relative"):
                WO.publish_bytes_no_replace(root, Path("../escape.json"), raw)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            elsewhere = root / "elsewhere"
            elsewhere.mkdir()
            os.symlink(elsewhere, root / "program")
            with self.assertRaises(WO.WorkObjectError):
                WO.publish_bytes_no_replace(root, relative, raw)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            destination = root / relative
            destination.parent.mkdir(parents=True)
            destination.write_bytes(raw)
            os.link(destination, destination.parent / "alias.json")
            with self.assertRaisesRegex(WO.WorkObjectError, "singly linked"):
                WO.publish_bytes_no_replace(root, relative, raw)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            destination = root / relative
            destination.parent.mkdir(parents=True)
            (destination.parent / ".publish-dead.tmp").write_bytes(b"partial")
            with self.assertRaisesRegex(WO.WorkObjectError, "crash residue"):
                WO.publish_bytes_no_replace(root, relative, raw)

    def test_activity_expiry_and_unknown_foreign_records_never_poison_authority(self) -> None:
        spec = make_spec()
        now = dt.datetime(2026, 8, 14, 12, tzinfo=dt.timezone.utc)
        known = {spec["work_id"]: {spec["object_sha256"]}}
        active = {
            "schema_version": 2,
            "work_id": spec["work_id"],
            "object_sha256": spec["object_sha256"],
            "actor": "worker",
            "session": "local-session",
            "state": "running",
            "started_at": "2026-08-14T11:00:00Z",
            "expires_at": "2026-08-14T13:00:00Z",
        }
        expired = dict(active, session="expired", expires_at="2026-08-14T11:30:00Z")
        foreign = dict(active, work_id="lmw2-ffffffffffffffffffffffffffffffff")
        result = WO.project_activity([foreign, expired, active], now=now, known=known)
        self.assertEqual([row["session"] for row in result["active"]], ["local-session"])
        self.assertEqual(result["diagnostics"][0]["kind"], "unknown_foreign_activity")

    def test_scheduler_is_deterministic_and_grandfather_conflicts_are_local(self) -> None:
        left = WO.project_work([make_spec(suffix="left")], "lmw2-0123456789abcdef0123456789abcdef")
        left["work_id"] = "lmw2-11111111111111111111111111111111"
        left["scope"] = {"read_paths": ["science/a"], "write_paths": ["science/a"]}
        left["scheduling"] = {
            "priority": "P0", "concurrency_group": "alpha",
            "resource_class": "design", "conflicts_with": [],
        }
        right = deepcopy(left)
        right.update({
            "work_id": "lmw2-22222222222222222222222222222222",
            "display_id": "LMWORK_RIGHT",
            "scope": {"read_paths": ["science/b"], "write_paths": ["science/b"]},
            "scheduling": {
                "priority": "P1", "concurrency_group": "beta",
                "resource_class": "compute", "conflicts_with": [],
            },
        })
        plan = build_v2_scheduler_plan([right, left])
        reverse = build_v2_scheduler_plan([left, right])
        self.assertEqual(plan, reverse)
        self.assertEqual(
            [row["work_id"] for row in plan["launch_candidates"]],
            [left["work_id"], right["work_id"]],
        )
        grandfather = {
            "work_id": "LMWORK-OLD",
            "row_sha256": "a" * 64,
            "read_scope": ["science/a"],
            "write_scope": ["science/a"],
            "priority": "P0",
            "concurrency_group": "legacy",
            "resource_class": "legacy",
            "conflicts_with": [],
        }
        blocked = build_v2_scheduler_plan(
            [right, left], grandfathered_legacy_rows=[grandfather]
        )
        evaluations = {row["work_id"]: row for row in blocked["work"]}
        self.assertEqual(evaluations[left["work_id"]]["readiness"], "forensic_required")
        self.assertEqual(evaluations[right["work_id"]]["readiness"], "ready")
        # Only the trusted compatibility boundary may remove a row after exact
        # legacy classification; the pure scheduler accepts no release claim.
        released = build_v2_scheduler_plan([right, left], grandfathered_legacy_rows=[])
        released_evaluations = {row["work_id"]: row for row in released["work"]}
        self.assertEqual(released_evaluations[left["work_id"]]["readiness"], "ready")
        capacity_row = dict(
            grandfather,
            work_id="LMWORK-CAPACITY",
            read_scope=["science/c"],
            write_scope=["science/c"],
            concurrency_group="alpha",
            resource_class="design",
            resource_limits=[
                {
                    "resource": "concurrency_group:alpha",
                    "limit": 2,
                    "unit": "parallel_claims",
                },
                {
                    "resource": "resource_class:design",
                    "limit": 2,
                    "unit": "parallel_claims",
                },
            ],
        )
        capacity = build_v2_scheduler_plan(
            [left], grandfathered_legacy_rows=[capacity_row]
        )
        self.assertEqual(capacity["work"][0]["readiness"], "ready")
        sibling = deepcopy(left)
        sibling.update({
            "work_id": "lmw2-33333333333333333333333333333333",
            "display_id": "LMWORK_SIBLING",
            "scope": {"read_paths": ["science/b"], "write_paths": ["science/b"]},
        })
        cumulative = build_v2_scheduler_plan(
            [sibling, left], grandfathered_legacy_rows=[capacity_row]
        )
        self.assertEqual(len(cumulative["launch_candidates"]), 1)
        cumulative_rows = {row["work_id"]: row for row in cumulative["work"]}
        self.assertEqual(cumulative_rows[left["work_id"]]["readiness"], "ready")
        self.assertEqual(
            cumulative_rows[sibling["work_id"]]["readiness"], "queued_capacity"
        )
        constrained = deepcopy(capacity_row)
        for limit in constrained["resource_limits"]:
            limit["limit"] = 1
        saturated = build_v2_scheduler_plan(
            [left], grandfathered_legacy_rows=[constrained]
        )
        self.assertEqual(saturated["work"][0]["readiness"], "forensic_required")


if __name__ == "__main__":
    unittest.main()

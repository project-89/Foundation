"""Synthetic tests for the independent RETENTION v1.6 trace walker.

The fixture uses burned seed 1729 as a label only.  It performs no RNG draw,
BODY integration, writer/reader invocation, pilot, or scoring-cohort access.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import retention_trace_walker as walker  # noqa: E402


BURNED_FIXTURE_SEED = 1729
NONCE = "9" * 64


def canonical(value: Any) -> bytes:
    return json.dumps(
        value,
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def stream(label: str) -> str:
    return digest(label.encode("utf-8"))


class FixtureTrace:
    def __init__(self, run_id: str) -> None:
        self.run_id = run_id
        self.events: list[dict[str, Any]] = []
        self.cells: dict[str, dict[str, dict[str, Any]]] = {
            "BODY": {},
            "RETENTION": {},
            "WORLD": {},
        }

    def _seal(self, core: dict[str, Any]) -> dict[str, Any]:
        event = {**core, "event_id": digest(canonical(core))}
        self.events.append(event)
        return event

    def write(
        self,
        owner: str,
        key: str,
        value: Any,
        clock: str,
        stream_id: str,
        parents: dict[str, dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        prior = self.cells[owner].get(key)
        clean = copy.deepcopy(value)
        core = {
            "process_nonce": NONCE,
            "schema_version": 1,
            "run_id": self.run_id,
            "index": len(self.events),
            "kind": "state_write",
            "clock": clock,
            "organ": owner,
            "state_key": key,
            "sequence_parent": self.events[-1]["event_id"] if self.events else None,
            "state_parent": None if prior is None else prior["write_event_id"],
            "data_parents": [
                {"role": role, "read_event_id": event["event_id"]}
                for role, event in sorted((parents or {}).items())
            ],
            "payload": {
                "value": clean,
                "value_sha256": digest(canonical(clean)),
                "version": 1 if prior is None else prior["version"] + 1,
                "stream_id": stream_id,
            },
        }
        event = self._seal(core)
        self.cells[owner][key] = {
            "value": clean,
            "value_sha256": event["payload"]["value_sha256"],
            "version": event["payload"]["version"],
            "write_event_id": event["event_id"],
        }
        return event

    def read(self, requester: str, owner: str, key: str, clock: str) -> dict[str, Any]:
        source = self.cells[owner][key]
        core = {
            "process_nonce": NONCE,
            "schema_version": 1,
            "run_id": self.run_id,
            "index": len(self.events),
            "kind": "state_read",
            "clock": clock,
            "organ": requester,
            "state_key": f"{owner}.{key}",
            "sequence_parent": self.events[-1]["event_id"],
            "state_parent": None,
            "data_parents": [
                {"role": "source", "write_event_id": source["write_event_id"]}
            ],
            "payload": {
                "owner": owner,
                "key": key,
                "value": copy.deepcopy(source["value"]),
                "value_sha256": source["value_sha256"],
                "version": source["version"],
                "source_write_event_id": source["write_event_id"],
            },
        }
        return self._seal(core)

    def snapshot(self) -> dict[str, dict[str, dict[str, Any]]]:
        return {
            organ: {
                key: copy.deepcopy(value)
                for key, value in sorted(cells.items())
            }
            for organ, cells in sorted(self.cells.items())
        }


def expected_grants() -> list[dict[str, str]]:
    grants = {
        ("WORLD", "correct_bank", "RETENTION", "C2"),
        ("WORLD", "wrong_bank", "RETENTION", "C2"),
        ("RETENTION", "U", "BODY", "C2"),
        ("RETENTION", "Uw", "BODY", "C2"),
        ("BODY", "K", "RETENTION", "C4"),
        ("BODY", "K0", "RETENTION", "C4"),
        ("BODY", "Kw", "RETENTION", "C4"),
        ("BODY", "phase", "RETENTION", "C4"),
    }
    for trial in range(120):
        grants.add(("WORLD", f"cue.{trial:03d}", "RETENTION", "C4"))
        for arm in walker.ARMS:
            grants.add(("RETENTION", f"output.{trial:03d}.{arm}", "WORLD", "C5"))
    return [
        {"owner": owner, "key": key, "requester": requester, "clock": clock}
        for owner, key, requester, clock in sorted(grants, key=lambda item: (item[2], item[0], item[1], item[3]))
    ]


def matrix(off_diagonal: float) -> list[list[float]]:
    return [
        [0.0 if i == j else float(off_diagonal) for j in range(24)]
        for i in range(24)
    ]


def proposal() -> list[list[float]]:
    return [[0.0 for _ in range(24)] for _ in range(24)]


def add_process_output(
    trace: FixtureTrace,
    receipts: list[dict[str, Any]],
    *,
    kind: str,
    arm: str,
    trial_index: int | None,
    request: dict[str, Any],
    owner: str,
    key: str,
    clock: str,
    parents: dict[str, dict[str, Any]],
    output: dict[str, Any],
    source_sha: str,
) -> dict[str, Any]:
    ordinal = len(receipts)
    stdin = canonical(request) + b"\n"
    invocation_core = {
        "run_id": trace.run_id,
        "ordinal": ordinal,
        "kind": kind,
        "arm": arm,
        "trial_index": trial_index,
        "stdin_sha256": digest(stdin),
    }
    invocation_id = digest(canonical(invocation_core))
    event = trace.write(owner, key, output, clock, invocation_id, parents)
    executable = "/fixture/retention_writer.py" if kind == "writer" else "/fixture/retention_reader.py"
    argv = [sys.executable, executable]
    environment = {
        "LANG": "C",
        "LC_ALL": "C",
        "PYTHONHASHSEED": "0",
        "PYTHONNOUSERSITE": "1",
        "TZ": "UTC",
    }
    stdout = canonical(output) + b"\n"
    receipt = {
        "invocation_id": invocation_id,
        "ordinal": ordinal,
        "kind": kind,
        "arm": arm,
        "trial_index": trial_index,
        "pid": 10000 + ordinal,
        "argv": argv,
        "cwd": "/fixture/lm_core",
        "environment": environment,
        "stdin_utf8": stdin.decode("utf-8"),
        "stdin_sha256": digest(stdin),
        "stdout_utf8": stdout.decode("utf-8"),
        "stdout_sha256": digest(stdout),
        "stderr_utf8": "",
        "returncode": 0,
        "component_source_sha256": source_sha,
        "output_event_id": event["event_id"],
    }
    receipt["receipt_sha256"] = digest(canonical(receipt))
    receipts.append(receipt)
    return event


def build_synthetic_record() -> dict[str, Any]:
    manifest_sha = stream("fixture-manifest")
    run_id = digest(
        canonical(
            {
                "kind": walker.RECORD_KIND,
                "root_seed": BURNED_FIXTURE_SEED,
                "manifest_sha256": manifest_sha,
                "arm": walker.ARM,
            }
        )
    )
    trace = FixtureTrace(run_id)
    receipts: list[dict[str, Any]] = []
    source_writer = stream("fixture-writer")
    source_reader = stream("fixture-reader")
    constants = {
        "cue_sites": 8,
        "functional_max_steps": 5000,
        "functional_tolerance": 1e-10,
        "nodes": 24,
        "step_multiplier": 0.5,
    }
    registry = {
        "writer": {"id": "fixture-writer", "source_sha256": source_writer},
        "readers": {
            decoder: {
                "id": "fixture-reader",
                "decoder": decoder,
                "source_sha256": source_reader,
            }
            for decoder in ("functional", "direct", "theta")
        },
        "interpreter": {"executable": sys.executable},
        "numpy": {"version": "fixture"},
        "protocols": ["v1.4", "v1.5", "v1.6"],
        "decoder_constants": constants,
    }
    registry_sha = digest(canonical(registry))
    descriptor_names = (
        "coupling",
        "initial_phase",
        "correct_bank",
        "wrong_bank",
        "pair_mask",
        "cue_masks",
        "class_schedule",
    )
    descriptors = {name: {"stream_id": stream(f"descriptor-{name}")} for name in descriptor_names}
    bank_value = {"patterns": [[0.0 for _ in range(24)] for _ in range(6)]}
    correct_bank = trace.write("WORLD", "correct_bank", bank_value, "C2", descriptors["correct_bank"]["stream_id"])
    wrong_bank = trace.write("WORLD", "wrong_bank", bank_value, "C2", descriptors["wrong_bank"]["stream_id"])
    cue_events = []
    unseen_events = []
    class_events = []
    for trial in range(120):
        cue_events.append(
            trace.write(
                "WORLD",
                f"cue.{trial:03d}",
                {"trial_index": trial, "indices": list(range(8)), "phases": [0.0] * 8},
                "C4",
                descriptors["cue_masks"]["stream_id"],
            )
        )
        unseen_events.append(
            trace.write(
                "WORLD",
                f"unseen.{trial:03d}",
                {"trial_index": trial, "indices": list(range(8, 24))},
                "C4",
                descriptors["cue_masks"]["stream_id"],
            )
        )
        class_events.append(
            trace.write(
                "WORLD",
                f"class.{trial:03d}",
                {"trial_index": trial, "class_id": trial % 6},
                "C4",
                descriptors["class_schedule"]["stream_id"],
            )
        )
    k0_value = {"matrix": matrix(1.0)}
    k0 = trace.write("BODY", "K0", k0_value, "C0", descriptors["coupling"]["stream_id"])
    pair_universe = [[i, j] for i in range(24) for j in range(i + 1, 24)]
    pair_mask = trace.write(
        "RETENTION",
        "pair_mask",
        {"pairs": pair_universe[:55]},
        "C2",
        descriptors["pair_mask"]["stream_id"],
    )
    registry_event = trace.write(
        "RETENTION", "component_registry", registry, "C2", registry_sha
    )
    proposals: dict[str, dict[str, Any]] = {}
    for bank_key, bank_event, output_key, proposal_arm, bank_role in (
        ("correct_bank", correct_bank, "U", "proposal_correct", "bank"),
        ("wrong_bank", wrong_bank, "Uw", "proposal_wrong", "wrong_bank"),
    ):
        bank_read = trace.read("RETENTION", "WORLD", bank_key, "C2")
        mask_read = trace.read("RETENTION", "RETENTION", "pair_mask", "C2")
        registry_read = trace.read("RETENTION", "RETENTION", "component_registry", "C2")
        proposals[output_key] = add_process_output(
            trace,
            receipts,
            kind="writer",
            arm=proposal_arm,
            trial_index=None,
            request={
                "bank": bank_read["payload"]["value"]["patterns"],
                "dimensions": {"nodes": 24, "patterns": 6},
                "mask": mask_read["payload"]["value"]["pairs"],
            },
            owner="RETENTION",
            key=output_key,
            clock="C2",
            parents={bank_role: bank_read, "mask": mask_read, "component_registry": registry_read},
            output={"proposal": proposal()},
            source_sha=source_writer,
        )
    carriers: dict[str, dict[str, Any]] = {}
    for carrier_key in ("K", "Kw"):
        base_read = trace.read("BODY", "BODY", "K0", "C2")
        correct_read = trace.read("BODY", "RETENTION", "U", "C2")
        wrong_read = trace.read("BODY", "RETENTION", "Uw", "C2")
        carriers[carrier_key] = trace.write(
            "BODY",
            carrier_key,
            {"matrix": matrix(1.0), "common_dose": 0.01},
            "C2",
            stream(f"carrier-{carrier_key}"),
            {
                "base_coupling": base_read,
                "correct_proposal": correct_read,
                "wrong_proposal": wrong_read,
            },
        )
    phase = trace.write(
        "BODY",
        "phase",
        {"step_index": 0, "phase": [0.0] * 24},
        "C0",
        descriptors["initial_phase"]["stream_id"],
    )
    for step in range(1, 201):
        previous_read = trace.read("BODY", "BODY", "phase", "C4")
        coupling_read = trace.read("BODY", "BODY", "K", "C4")
        phase = trace.write(
            "BODY",
            "phase",
            {"step_index": step, "phase": [0.0] * 24},
            "C4",
            stream(f"phase-{step}"),
            {"previous_state": previous_read, "coupling": coupling_read},
        )
    outputs: dict[tuple[int, str], dict[str, Any]] = {}
    for trial in range(120):
        for arm in walker.ARMS:
            registry_read = trace.read("RETENTION", "RETENTION", "component_registry", "C4")
            if arm == "theta_snapshot":
                phase_read = trace.read("RETENTION", "BODY", "phase", "C4")
                decoder = "theta"
                request = {
                    "constants": constants,
                    "decoder": decoder,
                    "payload": {"theta": phase_read["payload"]["value"]["phase"]},
                }
                parents = {"final_phase": phase_read, "component_registry": registry_read}
                output = {"prediction": [0.0] * 24, "converged": True, "applied_steps": 0}
            else:
                carrier_key = {
                    "correct_functional": "K",
                    "correct_direct": "K",
                    "no_write_functional": "K0",
                    "wrong_content_functional": "Kw",
                }[arm]
                coupling_read = trace.read("RETENTION", "BODY", carrier_key, "C4")
                cue_read = trace.read("RETENTION", "WORLD", f"cue.{trial:03d}", "C4")
                decoder = "direct" if arm == "correct_direct" else "functional"
                request = {
                    "constants": constants,
                    "decoder": decoder,
                    "payload": {
                        "coupling": coupling_read["payload"]["value"]["matrix"],
                        "cue": {
                            "indices": cue_read["payload"]["value"]["indices"],
                            "phases": cue_read["payload"]["value"]["phases"],
                        },
                    },
                }
                parents = {
                    "coupling": coupling_read,
                    "cue": cue_read,
                    "component_registry": registry_read,
                }
                output = {
                    "prediction": [0.0] * 24,
                    "converged": True,
                    "applied_steps": 0 if decoder == "direct" else 1,
                }
            outputs[(trial, arm)] = add_process_output(
                trace,
                receipts,
                kind="reader",
                arm=arm,
                trial_index=trial,
                request=request,
                owner="RETENTION",
                key=f"output.{trial:03d}.{arm}",
                clock="C4",
                parents=parents,
                output=output,
                source_sha=source_reader,
            )
    for trial in range(120):
        for arm in walker.ARMS:
            output_read = trace.read("WORLD", "RETENTION", f"output.{trial:03d}.{arm}", "C5")
            truth_read = trace.read("WORLD", "WORLD", "correct_bank", "C5")
            class_read = trace.read("WORLD", "WORLD", f"class.{trial:03d}", "C5")
            unseen_read = trace.read("WORLD", "WORLD", f"unseen.{trial:03d}", "C5")
            truth = class_read["payload"]["value"]["class_id"]
            converged = output_read["payload"]["value"]["converged"]
            trace.write(
                "WORLD",
                f"score.{trial:03d}.{arm}",
                {
                    "arm": arm,
                    "trial_index": trial,
                    "true_class": truth,
                    "predicted_class": 0,
                    "success": truth == 0 and (converged or arm not in walker.FUNCTIONAL_ARMS),
                    "reader_converged": converged,
                },
                "C5",
                stream(f"score-{trial}-{arm}"),
                {
                    "reader_output": output_read,
                    "truth_bank": truth_read,
                    "class_entry": class_read,
                    "unseen_mask": unseen_read,
                },
            )
    record = {
        "schema_version": 1,
        "kind": walker.RECORD_KIND,
        "authority": walker.AUTHORITY,
        "seam_id": walker.SEAM_ID,
        "run_id": run_id,
        "root_seed": BURNED_FIXTURE_SEED,
        "process_nonce": NONCE,
        "protocol": {
            "arm": walker.ARM,
            "nodes": 24,
            "patterns": 6,
            "trials": 120,
            "delay_steps": 200,
            "body_direction": "descend",
            "body_allow_unstable_step": False,
            "body_step_size": 0.01,
        },
        "implementation_manifest": {
            "path": "fixtures/retention_manifest.json",
            "sha256": manifest_sha,
            "bytes": 1,
            "component_registry_sha256": registry_sha,
        },
        "rng_descriptors": descriptors,
        "organ_clocks": copy.deepcopy(walker.ORGAN_CLOCKS),
        "read_grants": expected_grants(),
        "events": trace.events,
        "process_receipts": receipts,
        "state": trace.snapshot(),
        "counts": {
            "events": 6262,
            "writes": 1770,
            "reads": 4492,
            "writer_processes": 2,
            "reader_processes": 600,
        },
        "trace_sha256": digest(canonical(trace.events)),
    }
    record["record_sha256"] = digest(canonical(record))
    return record


def reseal_record(record: dict[str, Any], *, reseal_events: bool) -> None:
    if reseal_events:
        mapping: dict[str, str] = {}
        previous: str | None = None
        for index, event in enumerate(record["events"]):
            old_id = event["event_id"]
            event["index"] = index
            event["sequence_parent"] = previous
            if event["state_parent"] is not None:
                event["state_parent"] = mapping[event["state_parent"]]
            for parent in event["data_parents"]:
                field = "read_event_id" if "read_event_id" in parent else "write_event_id"
                parent[field] = mapping[parent[field]]
            if event["kind"] == "state_read":
                event["payload"]["source_write_event_id"] = mapping[
                    event["payload"]["source_write_event_id"]
                ]
            core = {key: value for key, value in event.items() if key != "event_id"}
            event["event_id"] = digest(canonical(core))
            mapping[old_id] = event["event_id"]
            previous = event["event_id"]
        for receipt in record["process_receipts"]:
            receipt["output_event_id"] = mapping[receipt["output_event_id"]]
            core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
            receipt["receipt_sha256"] = digest(canonical(core))
        for cells in record["state"].values():
            for cell in cells.values():
                cell["write_event_id"] = mapping[cell["write_event_id"]]
        record["trace_sha256"] = digest(canonical(record["events"]))
    core = {key: value for key, value in record.items() if key != "record_sha256"}
    record["record_sha256"] = digest(canonical(core))


class RetentionWalkerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.record = build_synthetic_record()

    def test_full_burned_seed_control_passes_from_raw_canonical_bytes(self) -> None:
        self.assertEqual(self.record["root_seed"], BURNED_FIXTURE_SEED)
        self.assertNotIn(self.record["root_seed"], {1618033, 2718281, 1414213})
        raw = canonical(self.record) + b"\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "retention-fixture.json"
            path.write_bytes(raw)
            verdict = walker.walk_file(path)
        self.assertTrue(verdict["passed"], verdict)
        self.assertEqual(verdict["counts"]["events"], 6262)
        self.assertEqual(verdict["counts"]["terminal_boundary_index"], 3262)

    def test_walker_imports_no_mechanism_or_trace_implementation(self) -> None:
        source = (HERE / "retention_trace_walker.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertEqual(
            imported,
            {"__future__", "argparse", "hashlib", "json", "math", "re", "sys", "pathlib", "typing"},
        )

    def test_noncanonical_record_bytes_are_rejected(self) -> None:
        raw = json.dumps(self.record, indent=2, sort_keys=True).encode("utf-8") + b"\n"
        verdict = walker.inspect_bytes(raw)
        self.assertFalse(verdict["passed"])
        self.assertIn("one JSON line", verdict["reason"])

    def test_resealed_wrong_proposal_parent_role_is_rejected(self) -> None:
        forged = copy.deepcopy(self.record)
        proposal_event = next(
            event
            for event in forged["events"]
            if event["kind"] == "state_write" and event["state_key"] == "U"
        )
        next(parent for parent in proposal_event["data_parents"] if parent["role"] == "bank")[
            "role"
        ] = "truth_bank"
        reseal_record(forged, reseal_events=True)
        verdict = walker.inspect_bytes(canonical(forged) + b"\n")
        self.assertFalse(verdict["passed"])
        self.assertIn("wrong parent roles", verdict["reason"])

    def test_resealed_early_terminal_clock_is_rejected(self) -> None:
        forged = copy.deepcopy(self.record)
        score = next(
            event
            for event in forged["events"]
            if event["kind"] == "state_write"
            and event["state_key"] == "score.000.correct_functional"
        )
        score["clock"] = "C4"
        reseal_record(forged, reseal_events=True)
        verdict = walker.inspect_bytes(canonical(forged) + b"\n")
        self.assertFalse(verdict["passed"])
        self.assertIn("expected write", verdict["reason"])

    def test_resealed_reader_process_reuse_is_rejected(self) -> None:
        forged = copy.deepcopy(self.record)
        forged["process_receipts"][3]["pid"] = forged["process_receipts"][2]["pid"]
        receipt = forged["process_receipts"][3]
        core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        receipt["receipt_sha256"] = digest(canonical(core))
        reseal_record(forged, reseal_events=False)
        verdict = walker.inspect_bytes(canonical(forged) + b"\n")
        self.assertFalse(verdict["passed"])
        self.assertIn("PID", verdict["reason"])

    def test_resealed_receipt_stdout_not_equal_to_event_is_rejected(self) -> None:
        forged = copy.deepcopy(self.record)
        receipt = forged["process_receipts"][2]
        output = json.loads(receipt["stdout_utf8"])
        output["prediction"][0] = 1.0
        stdout = canonical(output) + b"\n"
        receipt["stdout_utf8"] = stdout.decode("utf-8")
        receipt["stdout_sha256"] = digest(stdout)
        core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        receipt["receipt_sha256"] = digest(canonical(core))
        reseal_record(forged, reseal_events=False)
        verdict = walker.inspect_bytes(canonical(forged) + b"\n")
        self.assertFalse(verdict["passed"])
        self.assertIn("stdout", verdict["reason"])


if __name__ == "__main__":
    unittest.main()

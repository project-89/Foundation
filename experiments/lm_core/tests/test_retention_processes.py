"""Synthetic isolation tests for the RETENTION v1.4--v1.6 subprocesses.

These tests exercise only hand-constructed fixtures.  They do not instantiate
the frozen scoring cohort, produce a scientific result, or grant evidence or
rung credit.
"""

from __future__ import annotations

import ast
import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
LM_CORE = HERE.parent
ADAPTERS = LM_CORE / "adapters"
WRITER = ADAPTERS / "retention_writer.py"
READER = ADAPTERS / "retention_reader.py"
sys.path.insert(0, str(LM_CORE))

from adapters.retention_trace import (  # noqa: E402
    ReadGrant,
    TraceError,
    TraceStore,
    validate_structure,
)
from adapters.retention_inputs import (  # noqa: E402
    ARMS,
    construct_carriers,
    generate_inputs,
    normalized_hebbian,
    outcome_token,
    terminal_score,
)


def canonical_line(value: object) -> bytes:
    return (
        json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True,
        ).encode("utf-8")
        + b"\n"
    )


def invoke(path: Path, request: object) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(path)],
        input=canonical_line(request),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        cwd=LM_CORE,
        env={
            "LANG": "C",
            "LC_ALL": "C",
            "PYTHONHASHSEED": "0",
            "PYTHONNOUSERSITE": "1",
            "TZ": "UTC",
        },
    )


def proposal_request() -> dict[str, object]:
    bank = [
        [float(0.07 * (pattern + 1) * (site + 1)) for site in range(24)]
        for pattern in range(6)
    ]
    pairs = [[i, j] for i in range(24) for j in range(i + 1, 24)][:55]
    return {
        "bank": bank,
        "dimensions": {"nodes": 24, "patterns": 6},
        "mask": pairs,
    }


def complete_positive_coupling() -> list[list[float]]:
    return [
        [0.0 if i == j else 1.0 for j in range(24)]
        for i in range(24)
    ]


BURNED_RETENTION_FIXTURE = 1729


def reader_constants() -> dict[str, object]:
    return {
        "cue_sites": 8,
        "functional_max_steps": 5000,
        "functional_tolerance": 1e-10,
        "nodes": 24,
        "step_multiplier": 0.5,
    }


class WriterProcessTests(unittest.TestCase):
    def test_proposal_is_symmetric_masked_and_unit_frobenius(self) -> None:
        request = proposal_request()
        completed = invoke(WRITER, request)
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        self.assertEqual(completed.stderr, b"")
        self.assertTrue(completed.stdout.endswith(b"\n"))
        value = json.loads(completed.stdout)
        self.assertEqual(set(value), {"proposal"})
        proposal = np.asarray(value["proposal"], dtype=np.float64)
        self.assertEqual(proposal.shape, (24, 24))
        np.testing.assert_array_equal(proposal, proposal.T)
        np.testing.assert_array_equal(np.diag(proposal), np.zeros(24))
        self.assertEqual(float(np.linalg.norm(proposal, ord="fro")), 1.0)
        touched = {
            (i, j)
            for i in range(24)
            for j in range(i + 1, 24)
            if abs(float(proposal[i, j])) > 0.0
        }
        self.assertEqual(touched, {tuple(pair) for pair in request["mask"]})

    def test_fresh_invocations_are_byte_deterministic(self) -> None:
        request = proposal_request()
        first = invoke(WRITER, request)
        second = invoke(WRITER, request)
        self.assertEqual(first.returncode, 0, first.stderr.decode())
        self.assertEqual(second.returncode, 0, second.stderr.decode())
        self.assertEqual(first.stdout, second.stdout)

    def test_extra_or_noncanonical_input_is_refused(self) -> None:
        request = proposal_request()
        request["seed"] = 7
        completed = invoke(WRITER, request)
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, b"")
        self.assertIn(b"unexpected fields", completed.stderr)
        raw = json.dumps(proposal_request(), indent=2).encode("utf-8") + b"\n"
        completed = subprocess.run(
            [sys.executable, str(WRITER)],
            input=raw,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            cwd=LM_CORE,
            env={
                "LANG": "C",
                "LC_ALL": "C",
                "PYTHONHASHSEED": "0",
                "PYTHONNOUSERSITE": "1",
                "TZ": "UTC",
            },
        )
        self.assertEqual(completed.returncode, 2)
        self.assertIn(b"canonical", completed.stderr)


class ReaderProcessTests(unittest.TestCase):
    def functional_request(self) -> dict[str, object]:
        return {
            "constants": reader_constants(),
            "decoder": "functional",
            "payload": {
                "coupling": complete_positive_coupling(),
                "cue": {
                    "indices": list(range(8)),
                    "phases": [0.0] * 8,
                },
            },
        }

    def test_functional_zero_fixture_converges_synchronously(self) -> None:
        completed = invoke(READER, self.functional_request())
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        self.assertEqual(completed.stderr, b"")
        value = json.loads(completed.stdout)
        self.assertEqual(set(value), {"applied_steps", "converged", "prediction"})
        self.assertTrue(value["converged"])
        self.assertEqual(value["applied_steps"], 1)
        self.assertEqual(value["prediction"], [0.0] * 24)

    def test_direct_reader_matches_its_frozen_formula(self) -> None:
        phases = [float(index) / 10.0 for index in range(8)]
        request = self.functional_request()
        request["decoder"] = "direct"
        request["payload"]["cue"]["phases"] = phases  # type: ignore[index]
        completed = invoke(READER, request)
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        value = json.loads(completed.stdout)
        z = np.sum(np.exp(1j * np.asarray(phases, dtype=np.float64)))
        expected = math.atan2(float(np.imag(z)), float(np.real(z)))
        self.assertEqual(value["prediction"][:8], phases)
        self.assertEqual(value["prediction"][8:], [expected] * 16)
        self.assertEqual(value["applied_steps"], 0)
        self.assertTrue(value["converged"])

    def test_theta_reader_returns_the_full_vector(self) -> None:
        theta = [float(index) / 24.0 for index in range(24)]
        completed = invoke(
            READER,
            {
                "constants": reader_constants(),
                "decoder": "theta",
                "payload": {"theta": theta},
            },
        )
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        value = json.loads(completed.stdout)
        self.assertEqual(value["prediction"], theta)
        self.assertEqual(len(value["prediction"]), 24)

    def test_truth_bearing_or_aggregate_inputs_are_refused(self) -> None:
        for forbidden in ("bank", "class", "truth", "unseen_mask", "seed", "schedule"):
            request = self.functional_request()
            request["payload"][forbidden] = []  # type: ignore[index]
            completed = invoke(READER, request)
            with self.subTest(forbidden=forbidden):
                self.assertEqual(completed.returncode, 2)
                self.assertEqual(completed.stdout, b"")
                self.assertIn(b"forbidden field", completed.stderr)

    def test_fresh_reader_invocations_are_byte_deterministic(self) -> None:
        request = self.functional_request()
        first = invoke(READER, request)
        second = invoke(READER, request)
        self.assertEqual(first.returncode, 0, first.stderr.decode())
        self.assertEqual(second.returncode, 0, second.stderr.decode())
        self.assertEqual(first.stdout, second.stdout)


class FrozenInputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.inputs = generate_inputs(BURNED_RETENTION_FIXTURE)

    def test_draw_shapes_balance_and_stream_separation_are_exact(self) -> None:
        inputs = self.inputs
        self.assertEqual(np.asarray(inputs["K0"]).shape, (24, 24))
        self.assertEqual(np.asarray(inputs["initial_phase"]).shape, (24,))
        self.assertEqual(np.asarray(inputs["correct_bank"]).shape, (6, 24))
        self.assertEqual(np.asarray(inputs["wrong_bank"]).shape, (6, 24))
        self.assertEqual(len(inputs["pair_mask"]), 55)
        self.assertEqual(len(inputs["cue_objects"]), 120)
        self.assertEqual(len(inputs["unseen_objects"]), 120)
        self.assertEqual(len(inputs["class_objects"]), 120)
        self.assertEqual(
            [sum(item["class_id"] == value for item in inputs["class_objects"]) for value in range(6)],
            [20] * 6,
        )
        stream_ids = [item["stream_id"] for item in inputs["descriptors"].values()]
        self.assertEqual(len(stream_ids), 7)
        self.assertEqual(len(set(stream_ids)), 7)
        for cue, unseen in zip(inputs["cue_objects"], inputs["unseen_objects"]):
            self.assertEqual(len(cue["indices"]), 8)
            self.assertEqual(len(unseen["indices"]), 16)
            self.assertEqual(set(cue["indices"]) | set(unseen["indices"]), set(range(24)))
            self.assertFalse(set(cue["indices"]) & set(unseen["indices"]))

    def test_writer_matches_independent_pure_proposal_and_budgets(self) -> None:
        inputs = self.inputs
        proposals = []
        for bank in (inputs["correct_bank"], inputs["wrong_bank"]):
            request = {
                "bank": np.asarray(bank).tolist(),
                "dimensions": {"nodes": 24, "patterns": 6},
                "mask": [list(pair) for pair in inputs["pair_mask"]],
            }
            completed = invoke(WRITER, request)
            self.assertEqual(completed.returncode, 0, completed.stderr.decode())
            proposal = np.asarray(json.loads(completed.stdout)["proposal"], dtype=np.float64)
            np.testing.assert_array_equal(
                proposal, normalized_hebbian(bank, inputs["pair_mask"])
            )
            proposals.append(proposal)
        carriers = construct_carriers(
            inputs["K0"], proposals[0], proposals[1], inputs["pair_mask"]
        )
        for key in ("K", "Kw"):
            carrier = carriers[key]
            self.assertTrue(np.array_equal(carrier, carrier.T))
            self.assertTrue(np.all(carrier >= 0.0))
            self.assertTrue(np.all(np.diag(carrier) == 0.0))

    def test_world_evaluator_uses_unseen_sites_and_smallest_argmax(self) -> None:
        inputs = self.inputs
        class_entry = inputs["class_objects"][0]
        true_class = class_entry["class_id"]
        output = {
            "prediction": [float(item) for item in inputs["correct_bank"][true_class]],
            "converged": True,
            "applied_steps": 1,
        }
        score = terminal_score(
            reader_output=output,
            correct_bank=inputs["correct_bank"],
            class_entry=class_entry,
            unseen_mask=inputs["unseen_objects"][0],
            functional=True,
        )
        self.assertEqual(score["predicted_class"], true_class)
        self.assertTrue(score["success"])

    def base_summary(self) -> dict[str, dict[str, int]]:
        return {
            arm: {
                "successes": 70 if arm.startswith("correct_") else 10,
                "nonconverged": 0,
                "trials": 120,
            }
            for arm in ARMS
        }

    def test_total_outcome_precedence_is_mechanical(self) -> None:
        base = {"fixture": self.base_summary()}
        self.assertEqual(outcome_token(base, structural_valid=False), "RUN_INVALID")
        self.assertEqual(outcome_token(base, structural_valid=True), "K_RETAINS_STATIC")
        cases = (
            ("no_write_functional", "successes", 31, "READ_NOT_CARRIER_NATIVE"),
            ("theta_snapshot", "successes", 31, "READ_NOT_CARRIER_NATIVE"),
            ("wrong_content_functional", "successes", 31, "READ_NOT_CONTENT_SPECIFIC"),
            ("correct_functional", "nonconverged", 7, "INCONCLUSIVE_NONCONVERGENCE"),
            ("correct_direct", "successes", 40, "DECODER_SPLIT_INCONCLUSIVE"),
            ("correct_functional", "successes", 59, "K_DOES_NOT_RETAIN"),
        )
        for arm, field, value, expected in cases:
            summary = self.base_summary()
            summary[arm][field] = value
            with self.subTest(expected=expected):
                self.assertEqual(
                    outcome_token({"fixture": summary}, structural_valid=True), expected
                )


class StaticIsolationTests(unittest.TestCase):
    def test_reader_import_surface_excludes_truth_bearing_modules(self) -> None:
        tree = ast.parse(READER.read_text(encoding="utf-8"))
        imported: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertEqual(imported, {"__future__", "json", "math", "sys", "typing", "numpy"})
        source = READER.read_text(encoding="utf-8")
        for forbidden in (
            "retention_writer",
            "retention_causal_seam",
            "retention_replay",
            "retention_trace_walker",
            "from rig",
            "import rig",
        ):
            self.assertNotIn(forbidden, source)


class PrivateTraceTests(unittest.TestCase):
    def make_store(self) -> TraceStore:
        return TraceStore(
            run_id="synthetic-retention-trace",
            process_nonce="a" * 64,
            organ_clocks={
                "BODY": {"C2", "C4"},
                "RETENTION": {"C2", "C4"},
                "WORLD": {"C2", "C5"},
            },
            read_grants={ReadGrant("WORLD", "bank", "RETENTION", "C2")},
        )

    def test_read_parent_is_exact_and_consumed_once(self) -> None:
        store = self.make_store()
        source = store.write(
            actor="WORLD",
            owner="WORLD",
            key="bank",
            value={"patterns": [[0.0]]},
            clock="C2",
            stream_id="b" * 64,
        )
        observation = store.read(
            requester="RETENTION", owner="WORLD", key="bank", clock="C2"
        )
        child = store.write(
            actor="RETENTION",
            owner="RETENTION",
            key="proposal",
            value={"proposal": [[0.0]]},
            clock="C2",
            stream_id="c" * 64,
            data_receipts={"bank": observation.receipt},
        )
        self.assertNotEqual(source, child)
        store.assert_all_reads_consumed()
        validate_structure(
            store.events,
            run_id=store.run_id,
            process_nonce=store.process_nonce,
            organ_clocks=store.organ_clocks,
            read_grants=store.read_grants,
        )
        with self.assertRaisesRegex(TraceError, "exactly one write"):
            store.write(
                actor="RETENTION",
                owner="RETENTION",
                key="proposal-copy",
                value={"proposal": [[0.0]]},
                clock="C2",
                stream_id="d" * 64,
                data_receipts={"bank": observation.receipt},
            )

    def test_cross_organ_read_without_exact_grant_fails(self) -> None:
        store = self.make_store()
        store.write(
            actor="WORLD",
            owner="WORLD",
            key="bank",
            value={"patterns": [[0.0]]},
            clock="C2",
            stream_id="e" * 64,
        )
        with self.assertRaisesRegex(TraceError, "undeclared cross-organ"):
            store.read(
                requester="BODY", owner="WORLD", key="bank", clock="C2"
            )

    def test_resealed_mutation_is_still_detected_semantically(self) -> None:
        store = self.make_store()
        store.write(
            actor="WORLD",
            owner="WORLD",
            key="bank",
            value={"patterns": [[0.0]]},
            clock="C2",
            stream_id="f" * 64,
        )
        events = store.events
        events[0]["payload"]["value"] = {"patterns": [[1.0]]}
        core = {key: value for key, value in events[0].items() if key != "event_id"}
        events[0]["event_id"] = __import__("hashlib").sha256(canonical_line(core)[:-1]).hexdigest()
        with self.assertRaises(TraceError):
            validate_structure(
                events,
                run_id=store.run_id,
                process_nonce=store.process_nonce,
                organ_clocks=store.organ_clocks,
                read_grants=store.read_grants,
                require_all_reads_consumed=False,
            )


if __name__ == "__main__":
    unittest.main()

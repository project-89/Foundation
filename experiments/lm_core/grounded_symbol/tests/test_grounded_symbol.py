from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
import sys
import unittest

from experiments.lm_core.grounded_symbol import candidate_model, controls, coordinator, manifest, qualification
from experiments.lm_core.grounded_symbol.private_world import orientation_commit
from experiments.lm_core.grounded_symbol.public_contract import (
    ACT_0, ACT_1, BUILD_AMPLITUDES, BUILD_OFFSETS, CANDIDATE_CAPACITY,
    HISTORY_LOCKED, HISTORY_READY, N2_DOMAIN, N7_CAPACITY, SourceObject,
    canonical_scoring_order, decode_response, derive_n2_payload, encode_request,
    expand_n4_draw, n2_envelope, n2_template, public_build_objects,
    validate_organism_boundary, ContractError,
)
from experiments.lm_core.grounded_symbol.replay import replay
from experiments.lm_core.grounded_symbol.trace import walk


PINNED_PYTHON = Path(sys.executable).resolve()


class PublicContractTests(unittest.TestCase):
    def test_cohort_grammars_are_exact_and_disjoint(self) -> None:
        build = public_build_objects()
        scoring = canonical_scoring_order()
        self.assertEqual(len(build), 16)
        self.assertEqual(len(scoring), 32)
        self.assertEqual([s.polarity for s in scoring[:16]], [-1] * 16)
        self.assertTrue({s.amplitude for s in build}.isdisjoint({s.amplitude for s in scoring}))

    def test_n2_domain_and_template_are_exact_and_item_independent(self) -> None:
        self.assertEqual(len(N2_DOMAIN), 39)
        envelope = n2_envelope()
        payload = derive_n2_payload(envelope)
        self.assertEqual(len(payload), 2)
        template = n2_template()
        self.assertEqual(template, n2_template())
        self.assertEqual(qualification.verify_n2_complete_requests([template] * 32)["uses"], 32)
        changed = [template] * 31 + [template[:-1] + bytes((template[-1] ^ 1,))]
        with self.assertRaises(ContractError):
            qualification.verify_n2_complete_requests(changed)

    def test_n4_is_msb_first_and_requires_exactly_four_external_bytes(self) -> None:
        self.assertEqual(expand_n4_draw(bytes.fromhex("80000001")), (1,) + (0,) * 30 + (1,))
        for raw in (b"", b"\0" * 3, b"\0" * 5):
            with self.assertRaises(ContractError):
                expand_n4_draw(raw)

    def test_n7_is_capacity_identical(self) -> None:
        self.assertEqual(CANDIDATE_CAPACITY, N7_CAPACITY)
        self.assertEqual(len(candidate_model.n7_consequence_free_model()), 4)
        carrier = SourceObject(1, 2, 3).probe()
        reconstructed, outcome = controls.n7_equal_capacity(carrier)
        self.assertEqual(reconstructed, carrier)
        self.assertEqual(outcome, ACT_0)

    def test_all_control_surfaces_are_deterministic_and_typed(self) -> None:
        carrier = SourceObject(1, 2, 3).probe()
        self.assertIsNone(controls.n0_remove_return(encode_request(carrier, HISTORY_READY)))
        self.assertEqual(controls.n1_other_action(ACT_0), ACT_1)
        self.assertEqual(controls.n1_effect_alias(ACT_1)[1], ACT_1)
        self.assertEqual(controls.n2_request(), n2_template())
        self.assertEqual(len(controls.n4_actions(bytes.fromhex("00000000"))), 32)
        locked, ready = controls.n10_requests(carrier)
        self.assertNotEqual(locked, ready)


class ConstructionAndBoundaryTests(unittest.TestCase):
    @staticmethod
    def _synthetic_nonce() -> bytes:
        return bytes(range(32))

    def _model(self) -> bytes:
        sources = public_build_objects()
        histories = coordinator.public_histories(sources, 0)
        return coordinator.construct_model(histories).to_bytes()

    def test_model_is_four_bytes_learned_from_all_public_histories(self) -> None:
        raw = self._model()
        self.assertEqual(len(raw), 4)
        model = candidate_model.AffineModel.from_bytes(raw)
        for source in public_build_objects():
            self.assertEqual(model.action(source.probe()), 0 if source.polarity == 1 else 1)

    def test_worker_ready_and_locked_use_only_model_and_request(self) -> None:
        model = self._model()
        source = SourceObject(1, 2, 3)
        ready = coordinator.launch_worker(PINNED_PYTHON, model, encode_request(source.probe(), HISTORY_READY))
        locked = coordinator.launch_worker(PINNED_PYTHON, model, encode_request(source.probe(), HISTORY_LOCKED))
        self.assertEqual(decode_response(bytes.fromhex(ready.output_hex))[1], ACT_0)
        self.assertEqual(decode_response(bytes.fromhex(locked.output_hex))[1], 2)
        self.assertEqual(ready.environment, {})

    def test_every_forbidden_boundary_field_is_rejected_before_worker(self) -> None:
        model = self._model()
        request = encode_request(SourceObject(1, 2, 3).probe(), HISTORY_READY)
        for name, mutant in qualification.boundary_mutants(model, request).items():
            with self.subTest(name=name), self.assertRaises(ContractError):
                validate_organism_boundary(mutant)

    def test_worker_static_source_has_no_ambient_api_import(self) -> None:
        source = coordinator.WORKER_PATH.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imports = {
            alias.name for node in ast.walk(tree) if isinstance(node, ast.Import)
            for alias in node.names
        }
        self.assertEqual(imports, {"sys"})
        imported_from = {
            node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
        }
        self.assertEqual(imported_from, set())
        called_names = {
            node.func.id for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        }
        self.assertTrue(called_names.isdisjoint({"open", "getpid", "getenv", "system"}))

    def test_candidate_and_replay_dependency_closures_are_one_way(self) -> None:
        package = coordinator.WORKER_PATH.parent
        def imports(path: Path) -> set[str]:
            tree = ast.parse(path.read_text(encoding="utf-8"))
            values = {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
            values |= {
                node.module or "" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
            }
            return values
        self.assertFalse(any("private_world" in name for name in imports(package / "candidate_model.py")))
        replay_imports = imports(package / "replay.py")
        for forbidden in ("candidate_model", "candidate_worker", "private_world", "coordinator"):
            self.assertFalse(any(forbidden in name for name in replay_imports))
        private_imports = imports(package / "private_world.py")
        self.assertFalse(any("candidate" in name for name in private_imports))


class TraceReplayTests(unittest.TestCase):
    def _base(self) -> tuple[list[dict[str, object]], bytes, bytes]:
        nonce = bytes(range(32))
        model = coordinator.construct_model(
            coordinator.public_histories(public_build_objects(), 0)
        ).to_bytes()
        source = SourceObject(1, 2, 3)
        request = encode_request(source.probe(), HISTORY_READY)
        records = coordinator.trace_synthetic_software_fixture(
            python_executable=PINNED_PYTHON,
            orientation_nonce=nonce,
            orientation_commitment=orientation_commit(nonce),
            model=model,
            source=source,
            history=HISTORY_READY,
        )
        return records, model, request

    def test_trace_is_walked_and_independently_replayed(self) -> None:
        records, _, _ = self._base()
        self.assertEqual(walk(records)["event_count"], 25)
        self.assertTrue(replay(records)["replayed"])

    def test_all_fully_resealed_trace_forgeries_fail(self) -> None:
        records, model, request = self._base()
        report = qualification.software_attack_report(records, model, request)
        expected = {
            "frames", "carrier", "model", "n2_template", "framing", "parents", "world",
            "action", "score", "nonce_chronology", "synthetic_trace",
        }
        self.assertEqual(set(report["trace_rejections"]), expected)
        self.assertGreaterEqual(len(report["boundary_rejections"]), 22)
        self.assertTrue(report["n4_wrong_length_rejected"])

    def test_official_qualification_fails_closed(self) -> None:
        with self.assertRaises(qualification.QualificationPredicateNotFrozen):
            qualification.official_qualification()


class ManifestTests(unittest.TestCase):
    def test_manifest_binds_source_closure_and_ceiling(self) -> None:
        value = manifest.load_and_validate()
        self.assertFalse(value["qualification"]["science_authorized"])
        self.assertFalse(value["qualification"]["official_items_instantiated"])


if __name__ == "__main__":
    unittest.main()

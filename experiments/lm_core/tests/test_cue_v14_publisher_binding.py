"""Bounded V1.4 publisher activation checks; no science or result publication."""
from dataclasses import replace
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from experiments.lm_core.command_center import research_registration as registration
from experiments.lm_core.command_center import scientific_result_publisher as publisher

ROOT = Path(__file__).resolve().parents[3]


class CueV14PublisherTests(unittest.TestCase):
    def test_exact_protocol_only_and_old_routes_preserved(self):
        b = publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING
        self.assertIn(b.protocol_id, registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS)
        self.assertIs(publisher._protocol_adapter(b.protocol_id), publisher._validate_nursery_cue_association_frontier_v1_4)
        for protocol in (b.protocol_id + "_OTHER", "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_GOVERNED"):
            with self.assertRaises(publisher.PublicationError): publisher._protocol_adapter(protocol)
        self.assertIs(publisher._protocol_adapter(publisher.NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID), publisher._validate_nursery_cue_association_frontier_v1_2)

    def test_binding_routes_and_restores_on_failure(self):
        before = (publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID, publisher.NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE, publisher.NURSERY_CUE_ASSOCIATION_PREREG_STATUS)
        b = publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING
        def inspect(*args):
            self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID, b.protocol_id)
            self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE, "v1_2")
            self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_PREREG_STATUS, "source-only-unregistered")
            self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_OUTPUT, b.output)
            raise publisher.PublicationError("injected")
        with patch.object(publisher, "_validate_nursery_cue_association_frontier_bound", side_effect=inspect):
            with self.assertRaisesRegex(publisher.PublicationError, "injected"):
                publisher._protocol_adapter(b.protocol_id)(ROOT, {}, {}, {}, {})
        self.assertEqual(before, (publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID, publisher.NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE, publisher.NURSERY_CUE_ASSOCIATION_PREREG_STATUS))

    def test_frozen_prereg_status_through_real_publisher_predicate(self):
        # Exercise the real prereg predicate without a lease, corpus or assay.
        # Earlier custody checks are isolated here; reaching the claim boundary
        # proves this exact frozen prereg passed, not that a result is accepted.
        class PreregAccepted(Exception): pass
        bindings = (
            publisher.NURSERY_CUE_ASSOCIATION_V1_BINDING,
            publisher.NURSERY_CUE_ASSOCIATION_V1_1_BINDING,
            publisher.NURSERY_CUE_ASSOCIATION_V1_2_BINDING,
            publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING,
        )
        before = publisher.NURSERY_CUE_ASSOCIATION_PREREG_STATUS
        for b in bindings:
            raw = (ROOT / b.prereg).read_bytes()
            frozen = json.loads(raw)
            expected = "source-only-unregistered" if b is bindings[-1] else "source-donor-frozen"
            self.assertEqual(b.prereg_status, expected)
            self.assertEqual(frozen["status"], expected)
            spec = {
                "dependencies": list(b.required_dependencies),
                "question": {"protocol_evidence_id": b.protocol_id},
                "claim_ceiling": [{"claim_id": b.claim_id, "max_rung": 0}],
            }
            command = {"command_id": b.command_id, "cwd": ".", "argv": [
                "experiments/lm_core/run_exact_python.sh", b.runner, "--mode", "governed",
                "--out-dir", b.output, "--lease-claim", b.claim,
            ]}
            receipt = {"command_id": b.command_id, "authority_commit": "0" * 40}
            for status in (expected, "unexpected", None,
                           "source-donor-frozen" if expected != "source-donor-frozen" else "source-only-unregistered"):
                with self.subTest(protocol=b.protocol_id, status=status), ExitStack() as stack:
                    stack.enter_context(publisher._use_nursery_cue_association_binding(b))
                    stack.enter_context(patch.object(publisher, "_validate_nursery_cue_association_write_scope"))
                    stack.enter_context(patch.object(publisher, "_authenticate_nursery_cue_association_executable_python", return_value={}))
                    stack.enter_context(patch.object(publisher, "_git_blob_artifact", return_value={"sha256": hashlib.sha256(raw).hexdigest()}))
                    stack.enter_context(patch.object(publisher, "_strict_json_file", return_value={**frozen, "status": status}))
                    boundary = stack.enter_context(patch.object(publisher, "_artifact", side_effect=PreregAccepted))
                    if status == expected:
                        with self.assertRaises(PreregAccepted):
                            publisher._validate_nursery_cue_association_frontier_bound(ROOT, spec, {}, receipt, command)
                        boundary.assert_called_once_with(ROOT, b.claim)
                    else:
                        with self.assertRaisesRegex(publisher.PublicationError, "preregistration bindings drifted"):
                            publisher._validate_nursery_cue_association_frontier_bound(ROOT, spec, {}, receipt, command)
                        boundary.assert_not_called()
                self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_PREREG_STATUS, before)

    def test_isolated_validator_authenticates_actual_module_graph(self):
        b = publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING
        before = list(sys.path)
        with publisher._use_nursery_cue_association_binding(b):
            with publisher._isolated_nursery_cue_association_validator(ROOT) as validator:
                self.assertEqual(validator.model.PROTOCOL_ID, b.protocol_id)
                self.assertIs(validator.model.v1_2, sys.modules[b.base_package + ".model"])
                self.assertIs(validator.v1, sys.modules[b.base_package + ".validate_results"])
                self.assertIs(validator.runner.v1, sys.modules[b.base_package + ".runner"])
                self.assertIs(validator.model.oracle_transport_summary, sys.modules["experiments.lm_core.nursery_cue_association_frontier_v1_3.model"].oracle_transport_summary)
                # Every executed experiment-package Python source is authenticated.
                loaded = {Path(m.__file__).resolve().relative_to(ROOT).as_posix()
                          for n, m in sys.modules.items()
                          if n.startswith("experiments.") and getattr(m, "__file__", None)}
                self.assertTrue(loaded <= set(b.executable_python_paths), loaded - set(b.executable_python_paths))
        self.assertEqual(sys.path, before)

    def test_wrong_predecessor_alias_is_rejected(self):
        b = replace(publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING, base_model_attribute="v1")
        with publisher._use_nursery_cue_association_binding(b):
            with self.assertRaisesRegex(publisher.PublicationError, "authority-exact base"):
                with publisher._isolated_nursery_cue_association_validator(ROOT): pass

    def test_static_scientific_identity_and_exact_closed_paths(self):
        from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model, runner
        b = publisher.NURSERY_CUE_ASSOCIATION_V1_4_BINDING
        self.assertEqual(b.protocol_id, model.PROTOCOL_ID)
        self.assertEqual(b.command_id, model.COMMAND_ID)
        self.assertEqual(b.output, runner.GOVERNED_OUTPUT.as_posix())
        self.assertEqual(b.claim, runner.GOVERNED_CLAIM.as_posix())
        self.assertEqual(b.result_schema, runner.RESULT_SCHEMA)
        self.assertEqual(b.complete_schema, runner.COMPLETE_SCHEMA)
        self.assertEqual(len(b.executable_python_paths), len(set(b.executable_python_paths)))
        for relative in b.executable_python_paths: self.assertTrue((ROOT / relative).is_file())
        self.assertEqual(b.required_dependencies, publisher.NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES)


if __name__ == "__main__": unittest.main()

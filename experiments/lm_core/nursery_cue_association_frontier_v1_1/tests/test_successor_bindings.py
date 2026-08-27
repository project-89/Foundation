"""Hostile, no-dynamics tests for the V1.1 identity/custody shell."""

from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.command_center import scientific_result_publisher as publisher
from experiments.lm_core.nursery_cue_association_frontier_v1 import model as v1_model
from experiments.lm_core.nursery_cue_association_frontier_v1 import runner as v1_runner
from experiments.lm_core.nursery_cue_association_frontier_v1 import (
    validate_results as v1_validator,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import model, runner
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import validate_results


class SuccessorBindingTests(unittest.TestCase):
    def test_identity_and_text_commitments_are_exact(self) -> None:
        self.assertEqual(model.EXPERIMENT_ID, "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1")
        self.assertEqual(
            model.PROTOCOL_ID,
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED",
        )
        self.assertEqual(
            model.COMMAND_ID,
            "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_SCIENTIFIC",
        )
        self.assertEqual(
            tuple(model.seed_commitment(value) for value in model.SCIENTIFIC_SEED_TEXT),
            (
                "6a5b9286df2e6def11ed30ce39a3256e4a8ab8e0c5cd5489ca956b2112ce42b7",
                "b8dd858935795734b271aa94b2875c67a180ce006ea34d60b7e1d56b8ac03041",
                "489593910c83e2b115df32051902f577ea7f62907446203cc438684b10eeff94",
                "89aa6e6d4c1769647b1988acd3420f9dc70bf41b6ddc034c82c8439bf5f891fa",
            ),
        )
    def test_completion_gated_learning_objects_are_not_copied(self) -> None:
        self.assertIs(model.train_association, v1_model.train_association)
        self.assertIs(
            model.completion_gated_observation,
            v1_model.completion_gated_observation,
        )
        self.assertIs(model.Carrier, v1_model.Carrier)
        self.assertEqual(
            model.TRAINING_LEARNING_RULE,
            v1_model.TRAINING_LEARNING_RULE,
        )
        self.assertEqual(
            model.TRAIN_COMPLETION_DURATION,
            v1_model.TRAIN_COMPLETION_DURATION,
        )

    def test_runner_binding_is_exact_and_restores_v1(self) -> None:
        observed: dict[str, object] = {}

        def inert(seed_values: object, **kwargs: object) -> dict[str, object]:
            observed.update(
                model=v1_runner.model,
                output=v1_runner.GOVERNED_OUTPUT,
                result_schema=v1_runner.RESULT_SCHEMA,
                seeds=seed_values,
                kwargs=kwargs,
            )
            return {"inert": True}

        with mock.patch.object(v1_runner, "build_result", side_effect=inert):
            self.assertEqual(
                runner.build_result((), governed=False),
                {"inert": True},
            )
        self.assertIs(observed["model"], model)
        self.assertEqual(observed["output"], runner.GOVERNED_OUTPUT)
        self.assertEqual(observed["result_schema"], runner.RESULT_SCHEMA)
        self.assertIs(v1_runner.model, v1_model)
        self.assertEqual(v1_runner.RESULT_SCHEMA, v1_runner.V1_RUNTIME_BINDING.result_schema)

    def test_validator_binding_is_exact_and_restores_v1(self) -> None:
        observed: dict[str, object] = {}

        def inert(value: object, *, governed: bool) -> dict[str, object]:
            observed.update(
                model=v1_validator.model,
                runner=v1_validator.runner,
                governed=governed,
                value=value,
            )
            return {"inert": True}

        with mock.patch.object(v1_validator, "validate_result", side_effect=inert):
            self.assertEqual(
                validate_results.validate_result({"old": "rejected"}, governed=True),
                {"inert": True},
            )
        self.assertIs(observed["model"], model)
        self.assertIs(observed["runner"], runner)
        self.assertIs(v1_validator.model, v1_model)
        self.assertIs(v1_validator.runner, v1_runner)

    def test_execution_claim_versions_every_identity(self) -> None:
        activity = {
            "spec": {
                "object_sha256": "b" * 64,
                "work_id": "lmw2-" + "a" * 32,
            }
        }
        with tempfile.TemporaryDirectory(prefix="cue-v1-1-claim-") as temporary:
            path = Path(temporary) / "claim.json"
            claim = runner.write_governed_claim(
                path,
                activity,
                preregistration_sha256="c" * 64,
            )
            self.assertEqual(claim["experiment_id"], model.EXPERIMENT_ID)
            self.assertEqual(claim["protocol_evidence_id"], model.PROTOCOL_ID)
            self.assertEqual(claim["schema"], runner.CLAIM_SCHEMA)
            self.assertEqual(
                claim["output_directory"],
                runner.GOVERNED_OUTPUT.as_posix(),
            )
            self.assertEqual(json.loads(path.read_bytes()), claim)
            self.assertEqual(path.stat().st_mode & 0o222, 0)

    def test_publisher_binding_requires_all_six_decisions_and_restores(self) -> None:
        original = publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
        binding = publisher.NURSERY_CUE_ASSOCIATION_V1_1_BINDING
        with publisher._use_nursery_cue_association_binding(binding):
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
                model.PROTOCOL_ID,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES,
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_REQUIRED_DEPENDENCIES,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS,
                publisher.NURSERY_CUE_ASSOCIATION_V1_1_EXECUTABLE_PYTHON_PATHS,
            )
            self.assertEqual(
                publisher.NURSERY_CUE_ASSOCIATION_CRM_ACTIVATION_DEPENDENCY,
                binding.required_dependencies[-1],
            )
        self.assertEqual(publisher.NURSERY_CUE_ASSOCIATION_PROTOCOL_ID, original)

    def test_registration_and_adapter_are_direct_not_successor_aliases(self) -> None:
        self.assertIn(model.PROTOCOL_ID, research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS)
        self.assertIs(
            publisher._protocol_adapter(model.PROTOCOL_ID),
            publisher._validate_nursery_cue_association_frontier_v1_1,
        )
        with self.assertRaisesRegex(
            publisher.PublicationError,
            "no reviewed result-publisher adapter",
        ):
            publisher._protocol_adapter(model.PROTOCOL_ID + "_SUCCESSOR")

    def test_preregistration_versions_schema_question_and_label_timing(self) -> None:
        prereg = json.loads((runner.ROOT / runner.PREREG_RELATIVE).read_text())
        self.assertEqual(prereg["experiment_id"], model.EXPERIMENT_ID)
        self.assertEqual(prereg["protocol_evidence_id"], model.PROTOCOL_ID)
        self.assertEqual(prereg["execution"]["command_id"], model.COMMAND_ID)
        self.assertEqual(
            prereg["execution"]["master_seed_text"],
            list(model.SCIENTIFIC_SEED_TEXT),
        )
        self.assertFalse(prereg["training"]["plasticity_at_transient_endpoint"])
        self.assertEqual(
            prereg["training"]["completion_duration"],
            model.TRAIN_COMPLETION_DURATION,
        )
        self.assertIn("O(c_n)", prereg["training"]["learning_rule"])
        self.assertEqual(len(prereg["authority_dependencies"]), 6)


if __name__ == "__main__":
    unittest.main()

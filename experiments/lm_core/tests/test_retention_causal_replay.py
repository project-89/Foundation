"""Burned-seed build tests for the independent RETENTION replay.

These tests execute no scoring seed and grant no scientific credit.  They
compare the independently repeated formulas with the mechanism executables on
the already-burned seed 1729, before a full causal fixture is constructed.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
LM_CORE = ROOT / "experiments/lm_core"
sys.path.insert(0, str(LM_CORE))

from adapters import retention_causal_replay as replay  # noqa: E402
from adapters import retention_inputs, retention_manifest, retention_reader  # noqa: E402


BURNED_SEED = 1729


class RetentionReplayFormulaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.independent = replay._regenerate(BURNED_SEED)
        cls.mechanism = retention_inputs.generate_inputs(BURNED_SEED)

    def test_all_seven_keyed_streams_regenerate_exactly(self) -> None:
        self.assertEqual(
            self.independent["descriptors"], self.mechanism["descriptors"]
        )
        for key in ("K0", "initial_phase", "correct_bank", "wrong_bank"):
            np.testing.assert_array_equal(
                self.independent[key], self.mechanism[key], err_msg=key
            )
        self.assertEqual(self.independent["pair_mask"], self.mechanism["pair_mask"])
        self.assertEqual(
            self.independent["cue_objects"], list(self.mechanism["cue_objects"])
        )
        self.assertEqual(
            self.independent["unseen_objects"], list(self.mechanism["unseen_objects"])
        )
        self.assertEqual(
            self.independent["class_objects"], list(self.mechanism["class_objects"])
        )

    def test_proposals_carriers_and_reader_equations_agree_exactly(self) -> None:
        pair_mask = self.independent["pair_mask"]
        U = replay._normalized_hebbian(self.independent["correct_bank"], pair_mask)
        Uw = replay._normalized_hebbian(self.independent["wrong_bank"], pair_mask)
        np.testing.assert_array_equal(
            U,
            retention_inputs.normalized_hebbian(
                self.mechanism["correct_bank"], self.mechanism["pair_mask"]
            ),
        )
        np.testing.assert_array_equal(
            Uw,
            retention_inputs.normalized_hebbian(
                self.mechanism["wrong_bank"], self.mechanism["pair_mask"]
            ),
        )
        independent = replay._construct_carriers(self.independent["K0"], U, Uw)
        mechanism = retention_inputs.construct_carriers(
            self.mechanism["K0"], U, Uw, self.mechanism["pair_mask"]
        )
        self.assertEqual(independent["a"], mechanism["a"])
        self.assertEqual(independent["a_max"], mechanism["a_max"])
        np.testing.assert_array_equal(independent["K"], mechanism["K"])
        np.testing.assert_array_equal(independent["Kw"], mechanism["Kw"])

        cue = self.independent["cue_objects"][0]
        for decoder, function in (
            ("functional", replay._functional),
            ("direct", replay._direct),
        ):
            with self.subTest(decoder=decoder):
                request = {
                    "constants": retention_reader.PUBLIC_CONSTANTS,
                    "decoder": decoder,
                    "payload": {
                        "coupling": replay._matrix_rows(independent["K"]),
                        "cue": {
                            "indices": cue["indices"],
                            "phases": cue["phases"],
                        },
                    },
                }
                self.assertEqual(
                    function(independent["K"], cue),
                    retention_reader.read_once(request),
                )

    def test_replay_has_no_coordinator_trace_or_mechanism_import(self) -> None:
        source = Path(replay.__file__).read_text(encoding="utf-8")
        tree = ast.parse(source)
        modules = {
            node.module
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module is not None
        } | {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        for forbidden in (
            "retention_causal_seam",
            "retention_trace",
            "retention_writer",
            "retention_reader",
            "retention_inputs",
            "adapters.retention_causal_seam",
            "adapters.retention_trace",
        ):
            self.assertNotIn(forbidden, modules)


class RetentionReplayManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = retention_manifest.build_manifest()

    def _write_and_load(self, manifest: dict) -> dict:
        raw = replay._canonical(manifest) + b"\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_bytes(raw)
            record = {
                "implementation_manifest": {
                    "path": str(path.resolve()),
                    "sha256": hashlib.sha256(raw).hexdigest(),
                    "bytes": len(raw),
                    "component_registry_sha256": manifest[
                        "component_registry_sha256"
                    ],
                }
            }
            return replay._load_manifest(path, record, require_committed=False)

    def test_exact_expanded_source_map_and_sanitized_environment_pass(self) -> None:
        loaded = self._write_and_load(copy.deepcopy(self.manifest))
        self.assertEqual(
            {key: value["path"] for key, value in loaded["sources"].items()},
            replay.EXPECTED_SOURCE_PATHS,
        )
        self.assertEqual(
            loaded["runtime"]["environment"], replay.SANITIZED_ENVIRONMENT
        )
        self.assertNotIn("PATH", loaded["runtime"]["environment"])

    def test_source_path_digest_protocol_and_environment_mutants_reject(self) -> None:
        cases: list[tuple[str, dict]] = []
        path_drift = copy.deepcopy(self.manifest)
        path_drift["sources"]["retention_causal_replay"]["path"] = (
            "experiments/lm_core/README.md"
        )
        cases.append(("source map", path_drift))
        digest_drift = copy.deepcopy(self.manifest)
        digest_drift["sources"]["retention_causal_replay"]["sha256"] = "0" * 64
        cases.append(("source digest", digest_drift))
        protocol_drift = copy.deepcopy(self.manifest)
        protocol_drift["protocols"][0]["commit"] = "0" * 40
        cases.append(("protocol pin", protocol_drift))
        environment_drift = copy.deepcopy(self.manifest)
        environment_drift["runtime"]["environment"]["PATH"] = "/bin"
        cases.append(("environment", environment_drift))
        for label, mutant in cases:
            with self.subTest(mutant=label):
                with self.assertRaises(replay.RetentionReplayRejection):
                    self._write_and_load(mutant)


if __name__ == "__main__":
    unittest.main()

"""Inventory regression at the real read-only locator seam, never inference."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from . import runner
from experiments.lm_core.substrate_hybrid.sh06 import wire

ROOT = Path(__file__).resolve().parents[4]
PROVISION = ROOT / "experiments/lm_core/substrate_hybrid/rr02_qwen_qualification_v1/provision_result.json"


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.provision = json.loads(PROVISION.read_bytes())
        # Reproduce the accepted provisioner's serialization, not wire format.
        self.raw = (json.dumps(self.provision["inventory"], sort_keys=True,
                               indent=2, allow_nan=False) + "\n").encode()

    def test_accepted_pretty_inventory_passes_and_legacy_comparison_fails(self):
        self.assertEqual(len(self.raw), 3462)
        self.assertEqual(hashlib.sha256(self.raw).hexdigest(),
                         "636db2da97f88eaf8aaadab22a9a27ff02993fc13fcf9bc3822ade7bab3a669e")
        self.assertNotEqual(wire.stable(self.provision["inventory"]), self.raw)
        runner.validate_inventory(self.raw, self.provision)

    def test_compact_equal_content_does_not_bypass_original_raw_seal(self):
        with self.assertRaisesRegex(ValueError, "byte/hash"):
            runner.validate_inventory(wire.stable(self.provision["inventory"]), self.provision)

    def test_corrupt_truncated_and_extended_bytes_are_rejected(self):
        for raw in (self.raw[:-1], self.raw + b" ", b"X" + self.raw[1:]):
            with self.subTest(raw_bytes=len(raw)), self.assertRaisesRegex(ValueError, "byte/hash"):
                runner.validate_inventory(raw, self.provision)

    def test_wrong_declared_size_or_hash_is_rejected(self):
        for field, value in (("bytes", 3461), ("sha256", "0" * 64)):
            provision = copy.deepcopy(self.provision)
            provision["seal"][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "byte/hash"):
                runner.validate_inventory(self.raw, provision)

    def test_changed_expected_content_is_rejected_after_valid_seal(self):
        for field, value in (("revision", "different"), ("credit", 0)):
            provision = copy.deepcopy(self.provision)
            provision["inventory"][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "content"):
                runner.validate_inventory(self.raw, provision)

    def test_duplicate_keys_rejected_even_in_synthetic_self_consistent_envelope(self):
        raw = b'{"credit":false,"credit":false}\n'
        provision = dict(inventory=dict(credit=False),
                         seal=dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            runner.validate_inventory(raw, provision)

    def test_existing_unmocked_locator_checks_real_runtime_without_inference(self):
        common = Path(subprocess.check_output(["git", "rev-parse", "--path-format=absolute",
                      "--git-common-dir"], cwd=ROOT, text=True).strip())
        model = common / self.provision["inventory"]["relative_to_git_common"]
        inventory = model.parent / "inventory.json"
        before = (inventory.read_bytes(), inventory.stat().st_mtime_ns)
        checks = []
        # The actual locator and runtime authentication remain unmocked.
        with patch.object(runner.backend, "Backend", side_effect=AssertionError("model forbidden")) as model_start, \
             patch.object(runner.P, "tape", side_effect=AssertionError("tape forbidden")) as tape:
            python, actual_model, runtime = runner.locate(ROOT, lambda: checks.append(True))
        self.assertTrue(python.is_file())
        self.assertEqual(actual_model, model)
        self.assertTrue(actual_model.is_dir())
        self.assertTrue(runtime["runtime_verified_before_model"])
        self.assertEqual(runtime["qwen_inventory"], self.provision)
        self.assertEqual(len(checks), 2)
        self.assertEqual(before, (inventory.read_bytes(), inventory.stat().st_mtime_ns))
        model_start.assert_not_called()
        tape.assert_not_called()
        print(json.dumps(dict(read_only_locator="passed", inventory_bytes=len(before[0]),
              inventory_sha256=hashlib.sha256(before[0]).hexdigest(), model_loaded=False,
              model_inference=False, evaluation_tapes=False), sort_keys=True), flush=True)

    def test_locator_rejects_linked_inventory_before_model(self):
        with tempfile.TemporaryDirectory(prefix="rr02-locator-link-fixture-") as name:
            root = Path(name)
            source = root / "experiments/lm_core/substrate_hybrid"
            (source / "sh06").mkdir(parents=True)
            (source / "sh06/runtime_lock.json").write_text("{}")
            (source / "rr02_qwen_qualification_v1").mkdir()
            (source / "rr02_qwen_qualification_v1/provision_result.json").write_bytes(PROVISION.read_bytes())
            model = root / self.provision["inventory"]["relative_to_git_common"]
            model.mkdir(parents=True)
            target = root / "inventory-target.json"
            target.write_bytes(self.raw)
            (model.parent / "inventory.json").symlink_to(target)
            with patch.object(runner.model_runtime, "locate", return_value=(root/"unused-python", root/"unused-model")), \
                 patch.object(runner.subprocess, "check_output", return_value=str(root)+"\n"), \
                 self.assertRaisesRegex(ValueError, "link drift"):
                runner.locate(root, lambda: None)

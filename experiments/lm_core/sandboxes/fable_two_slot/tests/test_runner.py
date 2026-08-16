import ast
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
LANE = ROOT / "experiments/lm_core/sandboxes/fable_two_slot"
sys.path.insert(0, str(ROOT))

from experiments.lm_core.sandboxes.fable_two_slot import run


class QualificationTests(unittest.TestCase):
    def test_frozen_bytes_and_manifest(self):
        data = (LANE / "lane_b_config_v3.json").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), run.CONFIG_SHA)
        config = json.loads(data)
        run.validate_config(config)
        self.assertEqual(len(config["arm_manifest"]), 15)

    def test_seed_derivation_is_pure_and_scoped(self):
        # Synthetic namespace only: no frozen cohort seed is requested or consumed.
        a = run.seed_for("qualification-only", 3, "SHARED", "probe", 2)
        b = run.seed_for("qualification-only", 3, "ARM", "probe", 2, "arm-x")
        self.assertEqual(a, run.seed_for("qualification-only", 3, "SHARED", "probe", 2))
        self.assertNotEqual(a, b)
        self.assertLess(a, 2**63)

    def test_sign_and_holm_rules(self):
        self.assertEqual(run.sign_p(10), 1/1024)
        decisions = run.holm({f"C{i}": 1/1024 for i in range(6)})
        self.assertTrue(all(decisions.values()))
        stopped = run.holm({"A": 0.001, "B": 0.02, "C": 0.021})
        self.assertEqual(stopped, {"A": True, "B": True, "C": True})

    def test_no_top_level_numpy_import(self):
        tree = ast.parse((LANE / "run.py").read_text())
        imports = [node for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom))]
        self.assertFalse(any(
            (isinstance(node, ast.Import) and any(a.name == "numpy" for a in node.names))
            or (isinstance(node, ast.ImportFrom) and node.module == "numpy")
            for node in imports))

    def test_output_path_must_be_new_and_repository_relative(self):
        with tempfile.TemporaryDirectory() as temp:
            existing = Path(temp)
            with self.assertRaisesRegex(ValueError, "repository_relative"):
                run.output_path(str(existing))
            relative = Path("experiments/lm_core/sandboxes/fable_two_slot")
            with self.assertRaisesRegex(ValueError, "already_exists"):
                run.output_path(str(relative))


if __name__ == "__main__":
    unittest.main()

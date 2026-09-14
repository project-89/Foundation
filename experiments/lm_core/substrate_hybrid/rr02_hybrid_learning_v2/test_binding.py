"""Exact fixed source/dependency/command binding, without runtime/cache/model access."""
import hashlib
import json
from pathlib import Path
import subprocess
import unittest

from . import publication as V
from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v1 import artifacts
from .production_binding import BINDING


class Binding(unittest.TestCase):
    def test_actual_source_postimages_and_closed_payloads(self):
        BINDING.check()
        root = Path(__file__).resolve().parents[4]
        for source in BINDING.sources:
            path = root / source.path
            self.assertFalse(path.is_symlink())
            self.assertEqual(path.stat().st_nlink, 1)
            raw = path.read_bytes()
            self.assertEqual((len(raw), hashlib.sha256(raw).hexdigest()), (source.bytes, source.sha256))
        self.assertEqual(BINDING.payloads, artifacts.PAYLOADS)
        self.assertEqual(BINDING.max_corpus_bytes, artifacts.MAX_TOTAL)
        self.assertEqual(BINDING.max_file_bytes, artifacts.MAX_FILE)
        self.assertNotIn(V.SOURCE + "/production_binding.py", [s.path for s in BINDING.sources])

    def test_actual_four_accepted_dependencies(self):
        root = Path(__file__).resolve().parents[4]
        for dependency in BINDING.dependencies:
            directory = root / "program/living_mind/work_objects" / dependency.work_id
            decision = json.loads((directory / "decision" / (dependency.decision_sha256 + ".json")).read_text())
            self.assertEqual(decision["object_sha256"], dependency.decision_sha256)
            self.assertEqual(decision["work_spec_sha256"], dependency.work_spec_sha256)
            self.assertEqual(decision["disposition"], "complete")

    def test_preregistered_census_and_command(self):
        prereg = json.loads(Path(__file__).with_name("scientific_preregistration.json").read_text())
        self.assertEqual(prereg["protocol_id"], V.PROTOCOL)
        self.assertEqual(prereg["command"], dict(command_id=V.COMMAND_ID, cwd=".", argv=list(V.ARGV)))
        self.assertEqual(prereg["limits"]["maximum_model_contexts"], 1674)
        self.assertEqual(prereg["limits"]["maximum_forwards"], 18414)
        self.assertEqual(prereg["claim"], dict(claim_id=BINDING.claim_id, max_rung=0, statement=BINDING.claim_statement))

    def test_original_scientific_modules_are_unchanged(self):
        root = Path(__file__).resolve().parents[4]
        original = "experiments/lm_core/substrate_hybrid/rr02_hybrid_learning_v1/"
        for name in ("artifacts.py", "backend.py", "experiment.py", "memory.py", "memory_worker.py",
                     "metrics.py", "model_records.py", "model_worker.py", "protocol.py", "replay.py",
                     "runner.py", "execution.py", "publication.py", "production_binding.py"):
            expected = subprocess.check_output(["git", "show",
                "a89c2fae3f3d3202f30d8f9ac409661e4bf4dd2b:" + original + name], cwd=root)
            self.assertEqual((root / original / name).read_bytes(), expected, name)

    def test_original_spent_attempt_and_blocked_decision_are_preserved(self):
        root = Path(__file__).resolve().parents[4]
        work = "lmw2-3bcd6060ca1191de88e0c4fffe43d31d"
        decision = json.loads((root / "program/living_mind/work_objects" / work / "decision" /
            "079d72bea2e93f557420b8106a9fbdf58f9316df1e5338e1835ad61208d0dc27.json").read_bytes())
        self.assertEqual(decision["disposition"], "blocked")
        self.assertIsNone(decision["integration_commit"])
        self.assertEqual(decision["correction_edges"], [])
        claim = json.loads((root / "experiments/lm_core/execution_leases/rr02_qwen_hybrid_learning_v1/governed-v1.json").read_bytes())
        self.assertEqual(claim["identity"]["work_id"], work)
        self.assertEqual(claim["identity"]["run_id"], "20260914T182110Z-fe43d31d-run-rr02-qwen-hybrid-lea-973dd9c6")
        self.assertNotEqual(V.CLAIM, "experiments/lm_core/execution_leases/rr02_qwen_hybrid_learning_v1/governed-v1.json")
        self.assertNotEqual(V.PROTOCOL, claim["identity"]["protocol_id"])

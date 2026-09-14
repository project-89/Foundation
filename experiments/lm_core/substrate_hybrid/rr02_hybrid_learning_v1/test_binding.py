"""Exact fixed source/dependency/command binding, without runtime/cache/model access."""
import hashlib
import json
from pathlib import Path
import unittest

from . import artifacts, publication as V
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

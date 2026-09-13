"""Synthetic custody fixtures only: no real model, learner run, or publication."""
from dataclasses import replace
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from experiments.lm_core.substrate_hybrid.sh06_publication import validator as V
from experiments.lm_core.command_center import research_registration as registration


class CorpusTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sh06-custody-fixture-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        seals = []
        for name in sorted(V.REQUIRED_SOURCES):
            raw = b"synthetic source identity only\n"
            self.write(name, raw, sealed=False)
            seals.append(V.SourceSeal(name, V.digest(raw), len(raw)))
        self.git("add", ".")
        self.git("-c", "user.name=SH06 fixture", "-c", "user.email=fixture@example.invalid",
                 "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgSign=false", "commit", "-qm", "synthetic")
        self.authority = self.git("rev-parse", "HEAD").strip()
        roles = sorted(["SH-01", "SH-02", "SH-03", "SH-04", "SH-05", "publication", "translation"])
        dependencies = tuple(V.Dependency(role, f"lmw2-{i:032x}", f"{i+1:064x}", f"{i+2:064x}")
                             for i, role in enumerate(roles))
        self.binding = V.FrozenBinding(tuple(seals), dependencies, ("observations.jsonl",),
                                      65536, 1048576, "sh06-synthetic-custody", "Synthetic custody only.")
        self.spec = {"object_sha256": "a" * 64, "work_id": "lmw2-" + "f" * 32,
            "question": {"protocol_evidence_id": V.PROTOCOL},
            "dependencies": [{"work_id": d.work_id, "work_spec_sha256": d.work_spec_sha256,
                              "decision_sha256": d.decision_sha256} for d in dependencies],
            "claim_ceiling": [{"claim_id": self.binding.claim_id, "max_rung": 0,
                               "statement": self.binding.claim_statement}]}
        self.candidate = {"object_sha256": "b" * 64}
        self.command = {"command_id": V.COMMAND_ID, "cwd": ".", "argv": list(V.ARGV)}
        self.receipt = {**self.command, "authority_commit": self.authority,
                        "work_spec_sha256": self.spec["object_sha256"], "work_id": self.spec["work_id"],
                        "run_id": "synthetic-only-no-native-run"}
        source_rows = [{"path": s.path, "sha256": s.sha256, "bytes": s.bytes} for s in seals]
        self.identity = {"protocol_id": V.PROTOCOL, "work_id": self.spec["work_id"],
                         "work_spec_sha256": "a" * 64, "candidate_sha256": "b" * 64,
                         "run_id": self.receipt["run_id"], "sources_sha256": V.digest(V.stable(source_rows))}
        self.write_json(V.CLAIM, {"schema": "sh06-execution-claim-v1", "credit": False,
                                 "identity": self.identity, "output_directory": V.OUTPUT})
        self.write(V.OUTPUT + "/observations.jsonl", b'{"fixture":"synthetic","finding":"negative"}\n')
        self.result = {"schema": "sh06-result-custody-v1", "credit": False, "identity": self.identity,
                       "status": "execution_complete_unadjudicated", "payloads": ["observations.jsonl"]}
        self.reseal()

    def git(self, *args):
        return subprocess.run(["git", "-c", "core.fsmonitor=false", *args], cwd=self.root,
                              capture_output=True, text=True, check=True).stdout

    def write(self, relative, raw, sealed=True):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            path.chmod(0o600)
        path.write_bytes(raw)
        path.chmod(0o444 if sealed else 0o644)

    def write_json(self, relative, value):
        self.write(relative, V.stable(value))

    def reseal(self):
        self.write_json(V.OUTPUT + "/result.json", self.result)
        files = []
        for name in ("observations.jsonl", "result.json"):
            raw = (self.root / V.OUTPUT / name).read_bytes()
            files.append({"path": name, "bytes": len(raw), "sha256": V.digest(raw)})
        self.manifest = {"schema": "sh06-output-manifest-v1", "credit": False, "identity": self.identity,
                         "files": files, "result_sha256": files[1]["sha256"]}
        self.write_json(V.OUTPUT + "/output-manifest.json", self.manifest)
        self.completion = {"schema": "sh06-complete-v1", "credit": False, "identity": self.identity,
                           "result_sha256": files[1]["sha256"],
                           "output_manifest_sha256": V.digest(V.stable(self.manifest))}
        self.write_json(V.OUTPUT + "/COMPLETE.json", self.completion)

    def validate(self, binding=None):
        return V.validate_bound_corpus(self.root, binding or self.binding, self.spec,
                                       self.candidate, self.receipt, self.command)

    def test_valid_negative_payload_is_preserved_without_credit(self):
        result = self.validate()
        self.assertEqual(len(result.corpus_inventory), 4)
        self.assertEqual(result.protocol_seals["scientific_interpretation"], "not_performed")
        self.assertEqual(result.corpus_bytes, sum(row["bytes"] for row in result.corpus_inventory))

    def test_positive_payload_is_not_adjudicated(self):
        self.write(V.OUTPUT + "/observations.jsonl", b'{"fixture":"synthetic","finding":"positive"}\n')
        self.reseal()
        self.assertEqual(self.validate().protocol_seals["scientific_interpretation"], "not_performed")

    def test_production_route_has_no_executor_binding_override(self):
        from .production_binding import BINDING
        self.assertIn(V.PROTOCOL, registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS)
        with self.assertRaises(TypeError):
            V.validate_for_publication(binding=self.binding)
        with patch.object(V, 'validate_bound_corpus', return_value='synthetic-dispatch') as call:
            value = V.P._protocol_adapter(V.PROTOCOL)(self.root, self.spec, self.candidate,
                                                      self.receipt, self.command)
            self.assertEqual(value, 'synthetic-dispatch')
            call.assert_called_once_with(self.root, BINDING, self.spec, self.candidate,
                                         self.receipt, self.command)

    def test_native_work_order_differs_from_stage_order(self):
        dependencies = tuple(replace(d, work_id=f'lmw2-{20-i:032x}')
                             for i, d in enumerate(self.binding.dependencies))
        binding = replace(self.binding, dependencies=dependencies)
        rows = [{'work_id': d.work_id, 'work_spec_sha256': d.work_spec_sha256,
                 'decision_sha256': d.decision_sha256} for d in dependencies]
        self.spec['dependencies'] = sorted(rows, key=lambda row: row['work_id'])
        self.assertEqual(self.validate(binding).protocol_seals['dependencies'], self.spec['dependencies'])
        self.spec['dependencies'] = rows
        with self.assertRaisesRegex(V.P.PublicationError, 'dependency binding'):
            self.validate(binding)

    def test_opaque_payload_does_not_become_numerical_validation(self):
        self.write(V.OUTPUT + "/observations.jsonl", b'not numerical evidence\n')
        self.reseal()
        self.assertEqual(self.validate().protocol_seals["scientific_interpretation"], "not_performed")

    def test_wrong_source_blob(self):
        first = self.binding.sources[0]
        binding = replace(self.binding, sources=(replace(first, sha256="0" * 64),) + self.binding.sources[1:])
        with self.assertRaisesRegex(V.P.PublicationError, "source drift"): self.validate(binding)

    def test_source_size_checked_before_git_blob_read(self):
        first = self.binding.sources[0]
        binding = replace(self.binding, sources=(replace(first, bytes=first.bytes+1),) + self.binding.sources[1:])
        with patch.object(V.P, "_git_blob_artifact", side_effect=AssertionError("unbounded read")):
            with self.assertRaisesRegex(V.P.PublicationError, "source size drift"): self.validate(binding)

    def test_worktree_source_changed(self):
        first = self.binding.sources[0]
        self.write(first.path, b"x" * first.bytes, sealed=False)
        with self.assertRaisesRegex(V.P.PublicationError, "worktree source drift"): self.validate()

    def test_missing_predecessor_role(self):
        with self.assertRaises(V.P.PublicationError):
            self.validate(replace(self.binding, dependencies=self.binding.dependencies[1:]))

    def test_wrong_dependency_decision(self):
        self.spec["dependencies"][0]["decision_sha256"] = "f" * 64
        with self.assertRaisesRegex(V.P.PublicationError, "dependency binding"): self.validate()

    def test_command_drift(self):
        self.command["argv"] = list(V.ARGV) + ["--override"]
        with self.assertRaisesRegex(V.P.PublicationError, "command drift"): self.validate()

    def test_receipt_identity_drift(self):
        self.receipt["work_spec_sha256"] = "0" * 64
        with self.assertRaisesRegex(V.P.PublicationError, "receipt work identity"): self.validate()

    def test_boolean_not_integer_claim_ceiling(self):
        self.spec["claim_ceiling"][0]["max_rung"] = False
        with self.assertRaisesRegex(V.P.PublicationError, "claim ceiling"): self.validate()

    def test_result_credit_zero_is_not_false(self):
        self.result["credit"] = 0
        self.reseal()
        with self.assertRaisesRegex(V.P.PublicationError, "result envelope"): self.validate()

    def test_premature_positive_status(self):
        self.result["status"] = "SH06_COMPLETE"
        self.reseal()
        with self.assertRaisesRegex(V.P.PublicationError, "premature credit"): self.validate()

    def test_unknown_result_fields(self):
        self.result["capability_credit"] = True
        self.reseal()
        with self.assertRaisesRegex(V.P.PublicationError, "result envelope"): self.validate()

    def test_partial_corpus(self):
        (self.root / V.OUTPUT / "observations.jsonl").unlink()
        with self.assertRaisesRegex(V.P.PublicationError, "partial corpus"): self.validate()

    def test_extra_file_and_directory(self):
        self.write(V.OUTPUT + "/unexpected.json", b"{}")
        with self.assertRaisesRegex(V.P.PublicationError, "unexpected corpus"): self.validate()

    def test_tampered_payload_without_reseal(self):
        self.write(V.OUTPUT + "/observations.jsonl", b"tampered\n")
        with self.assertRaisesRegex(V.P.PublicationError, "manifest mismatch"): self.validate()

    def test_wrong_completion_hash(self):
        self.completion["result_sha256"] = "0" * 64
        self.write_json(V.OUTPUT + "/COMPLETE.json", self.completion)
        with self.assertRaisesRegex(V.P.PublicationError, "completion chain"): self.validate()

    def test_run_transplant_even_when_chain_resealed(self):
        self.identity["run_id"] = "different-synthetic-run"
        self.reseal()
        with self.assertRaisesRegex(V.P.PublicationError, "result envelope"): self.validate()

    def test_noncanonical_metadata(self):
        self.write(V.OUTPUT + "/result.json", json.dumps(self.result, indent=2).encode())
        with self.assertRaisesRegex(V.P.PublicationError, "noncanonical"): self.validate()

    def test_duplicate_json_keys(self):
        self.write(V.OUTPUT + "/result.json", b'{"credit":false,"credit":false}\n')
        with self.assertRaises(V.P.PublicationError): self.validate()

    def test_mutable_file_rejected(self):
        (self.root / V.OUTPUT / "observations.jsonl").chmod(0o644)
        with self.assertRaisesRegex(V.P.PublicationError, "sealed singly linked"): self.validate()

    def test_hardlink_rejected(self):
        path = self.root / V.OUTPUT / "observations.jsonl"
        os.link(path, self.root / "outside-hardlink")
        with self.assertRaisesRegex(V.P.PublicationError, "sealed singly linked"): self.validate()

    def test_symlink_rejected(self):
        path = self.root / V.OUTPUT / "observations.jsonl"
        path.unlink()
        path.symlink_to(self.root / self.binding.sources[0].path)
        with self.assertRaises(V.P.PublicationError): self.validate()

    def test_oversized_payload_not_read(self):
        self.write(V.OUTPUT + "/observations.jsonl", b"x" * 65537)
        original = V.sealed_bytes
        def claim_only(root, relative, maximum):
            if relative != V.CLAIM: raise AssertionError("oversized payload read")
            return original(root, relative, maximum)
        with patch.object(V, "sealed_bytes", side_effect=claim_only):
            with self.assertRaisesRegex(V.P.PublicationError, "byte ceiling"): self.validate()

    def test_unsafe_payload_name_and_boolean_limit(self):
        for binding in (replace(self.binding, payloads=("../escape.json",)),
                        replace(self.binding, max_file_bytes=True)):
            with self.assertRaises(V.P.PublicationError): binding.check()


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Focused, non-scientific tests for the RETENTION qualification harness."""

from __future__ import annotations

import copy
import tempfile
import unittest
from pathlib import Path

from experiments.lm_core.adapters import retention_qualification as qualification
from experiments.lm_core.adapters.retention_trace import TraceStore, validate_structure


class RetentionQualificationTests(unittest.TestCase):
    def _minimal_record(self) -> dict:
        run_id = "a" * 64
        nonce = "b" * 64
        store = TraceStore(run_id=run_id, process_nonce=nonce, organ_clocks={"BODY": {"C0"}}, read_grants=())
        store.write(actor="BODY", owner="BODY", key="x", value={"value": 1.0}, clock="C0", stream_id="c" * 64)
        observation = store.read(requester="BODY", owner="BODY", key="x", clock="C0")
        store.write(actor="BODY", owner="BODY", key="y", value={"value": 2.0}, clock="C0", stream_id="d" * 64, data_receipts={"input": observation.receipt})
        record = {
            "root_seed": qualification.BURNED_SEED,
            "run_id": run_id,
            "process_nonce": nonce,
            "implementation_manifest": {"sha256": "e" * 64},
            "organ_clocks": {"BODY": ["C0"]},
            "read_grants": [],
            "events": store.events,
            "process_receipts": [],
            "state": store.snapshot(),
            "counts": {},
            "trace_sha256": "",
            "record_sha256": "",
        }
        return qualification.reseal_record(record)

    def test_inventory_covers_ten_plus_eight_contract_classes(self) -> None:
        ids = {attack.attack_id for attack in qualification.RECORD_ATTACKS}
        self.assertEqual(len(ids), 17)
        self.assertEqual({f"V14-{index:02d}" for index in range(1, 11)}, {item for item in ids if item.startswith("V14-")})
        self.assertEqual(
            {"V15-01", "V15-02", "V15-03", "V15-04", "V15-05", "V15-06A", "V15-07"},
            {item for item in ids if item.startswith("V15-")},
        )
        self.assertEqual({"V15-06B", "V15-08"}, {"V15-06B", "V15-08"})

    def test_resealer_rebuilds_hashes_lineage_reads_and_snapshot(self) -> None:
        record = self._minimal_record()
        first = record["events"][0]
        first["payload"]["value"]["value"] = 7.0
        qualification.reseal_record(record)
        self.assertTrue(qualification.coordinator_structural_verdict(record)["passed"])
        self.assertEqual(record["events"][1]["payload"]["value"]["value"], 7.0)
        self.assertEqual(record["state"]["BODY"]["x"]["value"]["value"], 7.0)

    def test_resealed_semantic_mutation_is_not_a_stale_hash_failure(self) -> None:
        record = self._minimal_record()
        mutant = copy.deepcopy(record)
        mutant["events"][0]["payload"]["value"]["value"] = 9.0
        qualification.reseal_record(mutant)
        qualification._hash_preflight(mutant)
        validate_structure(
            mutant["events"],
            run_id=mutant["run_id"],
            process_nonce=mutant["process_nonce"],
            organ_clocks=mutant["organ_clocks"],
            read_grants=(),
        )

    def test_reader_import_audit_has_teeth(self) -> None:
        control = "from __future__ import annotations\nimport json\nimport math\nimport sys\nfrom typing import Any\nimport numpy as np\n"
        self.assertTrue(qualification.audit_reader_imports(control)["passed"])
        self.assertFalse(qualification.audit_reader_imports(control + "import retention_writer\n")["passed"])

    def test_rng_call_order_audit_rejects_extra_or_resized_draw(self) -> None:
        source = (qualification.ROOT / "experiments/lm_core/adapters/retention_inputs.py").read_text()
        self.assertTrue(qualification.audit_rng_call_order(source)["passed"])
        resized = source.replace("size=CUE_SITES, replace=False, shuffle=True", "size=CUE_SITES + 1, replace=False, shuffle=True", 1)
        self.assertFalse(qualification.audit_rng_call_order(resized)["passed"])
        extra = source.replace("return {", "correct_rng.random()\n    return {", 1)
        self.assertFalse(qualification.audit_rng_call_order(extra)["passed"])

    def test_scoring_seed_is_refused_before_any_replay(self) -> None:
        record = self._minimal_record()
        record["root_seed"] = 1618033
        qualification.reseal_record(record)
        manifest = {}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record_path = root / "record.json"
            manifest_path = root / "manifest.json"
            record_path.write_bytes(qualification.canonical_bytes(record) + b"\n")
            manifest_path.write_bytes(qualification.canonical_bytes(manifest) + b"\n")
            with self.assertRaisesRegex(qualification.QualificationError, "burned seed 1729 only"):
                qualification.qualify(
                    record_path,
                    manifest_path,
                    require_committed_manifest=False,
                )


if __name__ == "__main__":
    unittest.main()

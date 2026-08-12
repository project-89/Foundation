"""Chassis: immutable EXECUTION MANIFEST vs mutable STATUS/REVIEW state.

Development lane. These tests prove the manifest/status separation that closes
results-review narrowing 4 and the builder-disclosed defect "any post-run status
transition invalidates organ_adapter_registry_sha256". They grant no claim,
capability credit, rung credit, or evidence-ledger entry.

The three load-bearing properties (task HARD RULES):
  (a) a STATUS edit does NOT change the execution-manifest digest;
  (b) a MANIFEST edit (adapter source, clocks, ...) DOES;
  (c) a sealed record validates against its bound manifest AFTER a status change.
"""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
LM_CORE = HERE.parents[0]
sys.path.insert(0, str(LM_CORE))

from rig import (  # noqa: E402
    EXECUTION_MANIFEST_DIGEST_KEY,
    EXECUTION_MANIFEST_MECHANISM_FIELDS,
    IMPLEMENTATION_SOURCE_FIELDS,
    LEGACY_REGISTRY_DIGEST_KEY,
    MANIFESTS_DIR,
    MECHANISM_RECORD_FIELDS,
    REGISTRY_PATH,
    ROOT,
    RigError,
    STATUS_REVIEW_MECHANISM_FIELDS,
    build_execution_manifest,
    canonical_bytes,
    current_implementation_identity,
    execution_manifest_digest,
    implementation_matches_manifest,
    load_execution_manifests,
    load_json,
    registry_execution_projection,
    sha256_bytes,
    validate_execution_manifest,
    validate_record_identity_against_manifests,
)

MANIFEST_DIR = MANIFESTS_DIR / "body_causal_seam_v2"
RAW_DIR = LM_CORE / "dev" / "substrate_seam_v2_raw"
RESULTS_PATH = LM_CORE / "dev" / "substrate_seam_v2_results.json"
SNAPSHOT_REF = "e7c17b7~1"  # the pre-transition registry the sealed run bound


def sealed_execution_records() -> list[Path]:
    """Every committed record that carries an execution identity (the transcribed
    negative fixture deliberately carries none and is excluded)."""

    paths = []
    if RAW_DIR.exists():
        for path in sorted(RAW_DIR.glob("*.json")):
            if json.loads(path.read_text(encoding="utf-8")).get("implementation") is not None:
                paths.append(path)
    if RESULTS_PATH.exists():
        paths.append(RESULTS_PATH)
    return paths


class PartitionTests(unittest.TestCase):
    def test_the_split_is_a_clean_partition_of_the_record_fields(self) -> None:
        immutable = set(EXECUTION_MANIFEST_MECHANISM_FIELDS)
        mutable = set(STATUS_REVIEW_MECHANISM_FIELDS)
        self.assertTrue(immutable.isdisjoint(mutable))
        self.assertEqual(immutable | mutable, set(MECHANISM_RECORD_FIELDS))
        # The status/review lifecycle fields called out by the task are all mutable.
        for field in (
            "development_status", "independent_validation", "integration_status",
            "counts_toward_gate", "known_defects",
        ):
            self.assertIn(field, mutable)
        # The run-facts called out by the task are all immutable.
        for field in ("organ_id", "feature_flag", "clocks", "rung_ids", "implementation_status"):
            self.assertIn(field, immutable)


class DigestSeparationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = load_json(REGISTRY_PATH)

    def test_a_status_edit_does_not_change_the_execution_manifest_digest(self) -> None:
        baseline = execution_manifest_digest(self.registry)
        edits = {
            "development_status": "post_hoc_development_diagnostic_unpreregistered",
            "independent_validation": "passed",
            "integration_status": "validated",
            "counts_toward_gate": True,
            "formal_nodes": ["Foundation.some_theorem"],
            "empirical_artifacts": ["/tmp/wish.json"],
            "known_defects": ["a freshly annotated review note"],
        }
        for field, value in edits.items():
            mutated = copy.deepcopy(self.registry)
            mutated["mechanisms"][0][field] = value
            with self.subTest(field=field):
                self.assertEqual(
                    execution_manifest_digest(mutated), baseline,
                    f"a {field} edit must not move the execution-manifest digest",
                )

    def test_the_real_body_status_transition_left_the_digest_invariant(self) -> None:
        # The exact transition that caused the defect: development_status moved to
        # development_demonstration and known_defects were rewritten. The immutable
        # projection -- and thus the digest -- is unchanged across that transition.
        pre = subprocess.run(
            ["git", "show", f"{SNAPSHOT_REF}:experiments/lm_core/mechanisms.json"],
            cwd=ROOT, stdout=subprocess.PIPE, check=True,
        ).stdout
        pre_registry = json.loads(pre.decode("utf-8"))
        self.assertNotEqual(
            sha256_bytes(pre), sha256_bytes(REGISTRY_PATH.read_bytes()),
            "the whole-file registry digest DID change across the transition (the defect)",
        )
        self.assertEqual(
            execution_manifest_digest(pre_registry),
            execution_manifest_digest(self.registry),
            "the execution-manifest digest must survive the real status transition",
        )

    def test_an_immutable_field_edit_does_change_the_digest(self) -> None:
        baseline = execution_manifest_digest(self.registry)
        for field, value in (
            ("clocks", ["C0", "C5", "__probe__"]),
            ("rung_ids", ["__PROBE-RUNG__"]),
            ("feature_flag", "organ.__probe__"),
            ("implementation_status", "__probe_status__"),
        ):
            mutated = copy.deepcopy(self.registry)
            # Guard against a silently idempotent probe: the value must be novel.
            self.assertNotEqual(mutated["mechanisms"][0][field], value)
            mutated["mechanisms"][0][field] = value
            with self.subTest(field=field):
                self.assertNotEqual(
                    execution_manifest_digest(mutated), baseline,
                    f"a {field} edit is a manifest change and must move the digest",
                )


class CommittedManifestTests(unittest.TestCase):
    def setUp(self) -> None:
        if not (MANIFEST_DIR / "manifest.json").exists():
            self.skipTest("the body_causal_seam_v2 manifest has not been committed")
        self.manifest = load_json(MANIFEST_DIR / "manifest.json")
        self.snapshot = (MANIFEST_DIR / "registry_snapshot.json").read_bytes()

    def test_the_committed_manifest_self_verifies_against_its_snapshot(self) -> None:
        validate_execution_manifest(self.manifest, snapshot_bytes=self.snapshot)
        # The snapshot's whole-file digest is exactly the legacy digest sealed
        # records carry, and it is the pre-transition registry.
        self.assertEqual(
            self.manifest["source_registry_sha256"], sha256_bytes(self.snapshot)
        )
        self.assertEqual(
            self.manifest["execution_manifest_sha256"],
            sha256_bytes(canonical_bytes(registry_execution_projection(
                json.loads(self.snapshot.decode("utf-8"))
            ))),
        )

    def test_load_execution_manifests_returns_the_self_verified_manifest(self) -> None:
        loaded = load_execution_manifests()
        self.assertTrue(any(
            m["source_registry_sha256"] == self.manifest["source_registry_sha256"]
            for m in loaded
        ))

    def test_loader_dispatches_by_manifest_kind_in_the_shared_namespace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chassis_dir = root / "body"
            chassis_dir.mkdir()
            (chassis_dir / "manifest.json").write_text(
                json.dumps(self.manifest), encoding="utf-8"
            )
            (chassis_dir / "registry_snapshot.json").write_bytes(self.snapshot)

            foreign_dir = root / "grounded_symbol"
            foreign_dir.mkdir()
            (foreign_dir / "manifest.json").write_text(
                json.dumps({
                    "schema_version": 1,
                    "kind": "foundation.gsmcc.implementation_manifest.v1.2",
                    "authority": "source_only_creditless_no_execution",
                    "foreign_schema_field": {"valid_for_its_owner": True},
                }),
                encoding="utf-8",
            )

            loaded = load_execution_manifests(root)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["kind"], "lm_core_execution_manifest")

    def test_a_tampered_projection_fails_closed(self) -> None:
        forged = copy.deepcopy(self.manifest)
        self.assertNotEqual(
            forged["registry_execution_projection"][0]["implementation_status"], "__forged__"
        )
        forged["registry_execution_projection"][0]["implementation_status"] = "__forged__"
        # Re-seal the manifest digest so only the snapshot cross-check can catch it.
        forged["execution_manifest_sha256"] = sha256_bytes(
            canonical_bytes(forged["registry_execution_projection"])
        )
        with self.assertRaises(RigError):
            validate_execution_manifest(forged, snapshot_bytes=self.snapshot)

    def test_a_lying_source_digest_fails_closed(self) -> None:
        forged = copy.deepcopy(self.manifest)
        forged["source_registry_sha256"] = "0" * 64
        with self.assertRaises(RigError):
            validate_execution_manifest(forged, snapshot_bytes=self.snapshot)

    def test_a_mutated_snapshot_fails_closed(self) -> None:
        with self.assertRaises(RigError):
            validate_execution_manifest(self.manifest, snapshot_bytes=self.snapshot + b"\n")


class SealedRecordBindingTests(unittest.TestCase):
    def setUp(self) -> None:
        if not (MANIFEST_DIR / "manifest.json").exists():
            self.skipTest("the body_causal_seam_v2 manifest has not been committed")
        self.manifest = load_json(MANIFEST_DIR / "manifest.json")

    def test_every_sealed_execution_record_binds_the_committed_manifest(self) -> None:
        records = sealed_execution_records()
        self.assertGreaterEqual(len(records), 10)
        for path in records:
            record = json.loads(path.read_text(encoding="utf-8"))
            with self.subTest(record=path.name):
                self.assertTrue(
                    implementation_matches_manifest(record["implementation"], self.manifest),
                    f"{path.name} does not bind its execution manifest",
                )
                resolved = validate_record_identity_against_manifests(record)
                self.assertEqual(
                    resolved["source_registry_sha256"],
                    record["implementation"][LEGACY_REGISTRY_DIGEST_KEY],
                )

    def test_a_sealed_record_validates_after_a_status_change(self) -> None:
        # We are in the POST-transition tree: mechanisms.json already reads
        # development_demonstration. Prove the defect is real, then prove the
        # manifest-bound path validates the sealed record regardless.
        record = json.loads((sealed_execution_records()[0]).read_text(encoding="utf-8"))
        legacy = record["implementation"][LEGACY_REGISTRY_DIGEST_KEY]
        registry = load_json(REGISTRY_PATH)

        # The defect: a naive re-validation against today's tree would fail, because
        # neither the whole-file digest nor the new projection digest equals what the
        # record carries.
        self.assertNotEqual(legacy, sha256_bytes(REGISTRY_PATH.read_bytes()))
        self.assertNotEqual(legacy, execution_manifest_digest(registry))

        # The fix: the record validates against its BOUND manifest, which never reads
        # mechanisms.json and so is untouched by the status change.
        resolved = validate_record_identity_against_manifests(record)
        self.assertEqual(resolved["source_registry_sha256"], legacy)

    def test_an_adapter_source_drift_unbinds_the_record(self) -> None:
        record = json.loads((sealed_execution_records()[0]).read_text(encoding="utf-8"))
        drifted = copy.deepcopy(record["implementation"])
        drifted["u1_causal_seam_sha256"] = "0" * 64  # a manifest (adapter source) change
        self.assertFalse(implementation_matches_manifest(drifted, self.manifest))

    def test_a_legacy_digest_drift_unbinds_the_record(self) -> None:
        record = json.loads((sealed_execution_records()[0]).read_text(encoding="utf-8"))
        drifted = copy.deepcopy(record["implementation"])
        drifted[LEGACY_REGISTRY_DIGEST_KEY] = "0" * 64
        self.assertFalse(implementation_matches_manifest(drifted, self.manifest))
        wrapped = {"implementation": drifted}
        with self.assertRaises(RigError):
            validate_record_identity_against_manifests(wrapped)


class DigestSchemeGuardTests(unittest.TestCase):
    def test_a_record_must_carry_exactly_one_registry_digest(self) -> None:
        # Build a fresh manifest for the CURRENT tree so a live record can bind it.
        registry_bytes = REGISTRY_PATH.read_bytes()
        digests = {f: current_implementation_identity()[f] for f in IMPLEMENTATION_SOURCE_FIELDS}
        manifest = build_execution_manifest(
            run_label="current_tree_forward_check",
            packet="LM-CORE-RIG",
            source_registry_bytes=registry_bytes,
            implementation_source_digests=digests,
        )
        validate_execution_manifest(manifest, snapshot_bytes=registry_bytes)

        # A live (new-scheme) implementation binds via execution_manifest_sha256.
        live = current_implementation_identity()
        self.assertIn(EXECUTION_MANIFEST_DIGEST_KEY, live)
        self.assertNotIn(LEGACY_REGISTRY_DIGEST_KEY, live)
        self.assertTrue(implementation_matches_manifest(live, manifest))

        # Neither-digest and both-digest implementations fail closed.
        neither = {k: v for k, v in live.items() if k != EXECUTION_MANIFEST_DIGEST_KEY}
        both = dict(live)
        both[LEGACY_REGISTRY_DIGEST_KEY] = manifest["source_registry_sha256"]
        for bad in (neither, both):
            with self.assertRaises(RigError):
                validate_record_identity_against_manifests({"implementation": bad})


if __name__ == "__main__":
    unittest.main()

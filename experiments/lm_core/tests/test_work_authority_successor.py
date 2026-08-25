from __future__ import annotations

from copy import deepcopy
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.command_center import work_objects as WO


ROOT = Path(__file__).resolve().parents[3]
BASE = "07148ca2829e84c3c4533c4b873a91f406b60d83"
CUTOVER_BINDING = {
    "work_id": "lmw2-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "work_spec_sha256": "a" * 64,
    "candidate_sha256": "b" * 64,
    "review_sha256": "c" * 64,
    "decision_sha256": "d" * 64,
}


def git(root: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise AssertionError(result.stderr or result.stdout)
    return result.stdout.strip()


def write_blob(root: Path, relative: str, raw: bytes, mode: str = "100644") -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    path.chmod(0o755 if mode == "100755" else 0o644)


def identity(root: Path, revision: str, relative: str) -> dict | None:
    return WO._git_blob_identity_at(root, revision, relative)


class SuccessorRepository:
    def __init__(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name) / "repository"
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.name", "Successor Matrix")
        git(self.root, "config", "user.email", "successor-matrix@example.invalid")
        self.root_activation = {"object_sha256": "9" * 64}
        write_blob(
            self.root,
            WO.ACTIVATION_RELATIVE.as_posix(),
            WO.stable_json_bytes(self.root_activation),
        )
        for relative in sorted(WO.PUBLISHER_AUTHORITY_DESTINATION_PATHS):
            shown = subprocess.run(
                ["git", "show", f"{BASE}:{relative}"],
                cwd=ROOT,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            if shown.returncode == 0:
                mode = git(ROOT, "ls-tree", BASE, "--", relative).split()[0]
                write_blob(self.root, relative, shown.stdout, mode)
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "base authority")
        base_commit = git(self.root, "rev-parse", "HEAD")

        prefix = (
            "experiments/lm_core/reconciliation/"
            "work_authority_successor_staging/"
            f"{CUTOVER_BINDING['work_id']}"
        )
        destinations: list[dict] = []
        for index, relative in enumerate(
            sorted(WO.PUBLISHER_AUTHORITY_DESTINATION_PATHS)
        ):
            source_path = f"{prefix}/payload/{index:02d}.blob"
            raw = (ROOT / relative).read_bytes()
            mode = "100755" if os.access(ROOT / relative, os.X_OK) else "100644"
            write_blob(self.root, source_path, raw, mode)
            source = {
                "path": source_path,
                "mode": mode,
                "git_blob": git(self.root, "hash-object", source_path),
                "sha256": WO.sha256_bytes(raw),
                "bytes": len(raw),
            }
            before = identity(self.root, base_commit, relative)
            destinations.append({
                "path": relative,
                "change": "added" if before is None else "modified",
                "preimage": before,
                "postimage": {
                    "mode": mode,
                    "git_blob": source["git_blob"],
                    "sha256": source["sha256"],
                    "bytes": source["bytes"],
                },
                "source": source,
            })
        envelope = {
            "schema_version": 1,
            "object_type": "work_authority_transition_envelope",
            "transition_id": WO.PUBLISHER_AUTHORITY_TRANSITION_ID,
            "source_qualification": dict(WO.PUBLISHER_SOURCE_QUALIFICATION),
            "destinations": destinations,
            "credit": {
                "activation_only": True,
                "capability": False,
                "empirical": False,
                "scientific": False,
            },
        }
        envelope["object_sha256"] = WO.object_sha256(envelope)
        envelope_path = f"{prefix}/envelope.json"
        envelope_raw = WO.stable_json_bytes(envelope)
        write_blob(self.root, envelope_path, envelope_raw)
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "reviewed staged payload")
        self.candidate_commit = git(self.root, "rev-parse", "HEAD")
        envelope_identity = identity(self.root, self.candidate_commit, envelope_path)
        assert envelope_identity is not None
        envelope_binding = {"path": envelope_path, **envelope_identity}
        source_identities = [row["source"] for row in destinations]
        candidate_inventory = [
            {
                "path": item["path"],
                "change": "added",
                "mode": item["mode"],
                "git_blob": item["git_blob"],
                "sha256": item["sha256"],
                "bytes": item["bytes"],
            }
            for item in [envelope_binding, *source_identities]
        ]
        candidate_inventory.sort(key=lambda row: row["path"])
        self.source_decision = {
            "object_type": "decision",
            "work_id": WO.PUBLISHER_SOURCE_QUALIFICATION["work_id"],
            "object_sha256": WO.PUBLISHER_SOURCE_QUALIFICATION["decision_sha256"],
        }
        self.cutover_decision = {
            "object_type": "decision",
            "work_id": CUTOVER_BINDING["work_id"],
            "object_sha256": CUTOVER_BINDING["decision_sha256"],
            "disposition": "complete",
            "credit_effects": [{
                "claim_id": WO.PUBLISHER_AUTHORITY_CLAIM_ID,
                "effect": "grant",
            }],
        }
        for record in (self.source_decision, self.cutover_decision):
            write_blob(
                self.root,
                WO.object_relative_path(record).as_posix(),
                WO.stable_json_bytes(record),
            )
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "independent decisions")
        self.parent = git(self.root, "rev-parse", "HEAD")
        parent_tree = git(self.root, "rev-parse", "HEAD^{tree}")
        self.source_closure = {
            "work_spec": {
                "gate": "engineering",
                "object_sha256": WO.PUBLISHER_SOURCE_QUALIFICATION[
                    "work_spec_sha256"
                ],
            },
            "decision": self.source_decision,
        }
        self.cutover_closure = {
            "work_id": CUTOVER_BINDING["work_id"],
            "work_spec": {
                "gate": "engineering",
                "object_sha256": CUTOVER_BINDING["work_spec_sha256"],
                "dependencies": [{
                    "work_id": WO.PUBLISHER_SOURCE_QUALIFICATION["work_id"],
                    "work_spec_sha256": WO.PUBLISHER_SOURCE_QUALIFICATION[
                        "work_spec_sha256"
                    ],
                    "decision_sha256": WO.PUBLISHER_SOURCE_QUALIFICATION[
                        "decision_sha256"
                    ],
                }],
                "controls": {"required_review_kinds": ["software"]},
                "claim_ceiling": [{
                    "claim_id": WO.PUBLISHER_AUTHORITY_CLAIM_ID,
                    "max_rung": 0,
                }],
            },
            "candidate": {
                "object_sha256": CUTOVER_BINDING["candidate_sha256"],
                "candidate_commit": self.candidate_commit,
                "changed_paths": sorted(row["path"] for row in candidate_inventory),
                "content_inventory": candidate_inventory,
            },
            "reviews": [{
                "object_sha256": CUTOVER_BINDING["review_sha256"],
                "review_kind": "software",
                "verdict": "PASS",
                "target_sha256": CUTOVER_BINDING["candidate_sha256"],
            }],
            "decision": self.cutover_decision,
        }
        root_raw = WO.stable_json_bytes(self.root_activation)
        self.certificate = {
            "schema_version": 1,
            "object_type": "work_authority_successor",
            "transition_id": WO.PUBLISHER_AUTHORITY_TRANSITION_ID,
            "state": "active",
            "root_activation": {
                "path": WO.ACTIVATION_RELATIVE.as_posix(),
                "object_sha256": self.root_activation["object_sha256"],
                "sha256": WO.sha256_bytes(root_raw),
                "bytes": len(root_raw),
            },
            "source_qualification": dict(WO.PUBLISHER_SOURCE_QUALIFICATION),
            "cutover_authority": dict(CUTOVER_BINDING),
            "pre_transition_commit": self.parent,
            "pre_transition_tree": parent_tree,
            "cutover_envelope": envelope_binding,
            "destinations": destinations,
        }
        self.certificate["object_sha256"] = WO.object_sha256(self.certificate)
        self.certificate_path = (
            WO.AUTHORITY_SUCCESSOR_ROOT_RELATIVE
            / f"{self.certificate['object_sha256']}.json"
        ).as_posix()
        write_blob(
            self.root,
            self.certificate_path,
            WO.stable_json_bytes(self.certificate),
        )
        for row in destinations:
            source = self.root / row["source"]["path"]
            destination = self.root / row["path"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            destination.chmod(
                0o755 if row["postimage"]["mode"] == "100755" else 0o644
            )
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "atomic authority transition")

    def close(self) -> None:
        self.temporary.cleanup()

    def complete_work(self, _root: Path, binding: dict) -> dict:
        if binding["work_id"] == WO.PUBLISHER_SOURCE_QUALIFICATION["work_id"]:
            return self.source_closure
        if binding["work_id"] == CUTOVER_BINDING["work_id"]:
            return self.cutover_closure
        raise AssertionError(binding)

    def validate(self) -> dict:
        with mock.patch.object(
            WO, "_complete_work_binding", side_effect=self.complete_work
        ):
            return WO.validate_authority_successor(
                self.root, self.certificate, self.root_activation
            )


class WorkAuthoritySuccessorHostileMatrix(unittest.TestCase):
    def test_01_positive_single_successor_and_real_qualification(self) -> None:
        qualification = WO._complete_work_binding(
            ROOT, WO.PUBLISHER_SOURCE_QUALIFICATION
        )
        self.assertEqual(
            qualification["decision"]["object_sha256"],
            WO.PUBLISHER_SOURCE_QUALIFICATION["decision_sha256"],
        )
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        self.assertEqual(
            fixture.validate()["object_sha256"],
            fixture.certificate["object_sha256"],
        )

    def test_02_current_head_code_is_accepted_after_historical_cutover(self) -> None:
        certificate = WO.load_activation(ROOT)
        self.assertEqual(
            certificate["object_sha256"],
            "cd539bca7d6e39f9a5882c8b11cc0fe3aaf2c32bbcffb056039405ab496247c4",
        )

    def test_03_multiple_successor_certificates_are_refused(self) -> None:
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        extra = fixture.root / WO.AUTHORITY_SUCCESSOR_ROOT_RELATIVE / f"{'e' * 64}.json"
        extra.write_bytes(WO.stable_json_bytes({"object_sha256": "e" * 64}))
        with self.assertRaisesRegex(WO.ForensicRequired, "contains 2 certificates"):
            WO._load_authority_successor_file(fixture.root)

    def test_04_root_activation_binding_mismatch_is_refused(self) -> None:
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        hostile_root = {"object_sha256": "8" * 64}
        with mock.patch.object(
            WO, "_complete_work_binding", side_effect=fixture.complete_work
        ):
            with self.assertRaisesRegex(WO.ForensicRequired, "preserve the root"):
                WO.validate_authority_successor(
                    fixture.root, fixture.certificate, hostile_root
                )

    def test_05_qualification_decision_mismatch_is_refused(self) -> None:
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        hostile = deepcopy(fixture.certificate)
        hostile["source_qualification"]["decision_sha256"] = "0" * 64
        with self.assertRaisesRegex(
            WO.ForensicRequired, "invalid authority-successor certificate"
        ):
            WO.validate_authority_successor(
                fixture.root, hostile, fixture.root_activation
            )

    def test_06_cutover_decision_must_predate_transition(self) -> None:
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        fixture.cutover_closure["decision"] = {
            **fixture.cutover_decision,
            "object_sha256": "e" * 64,
        }
        with self.assertRaisesRegex(
            WO.ForensicRequired, "absent at prepublication|not immutable before"
        ):
            fixture.validate()

    def test_07_envelope_payload_and_current_byte_drift_are_refused(self) -> None:
        for target in ("envelope", "source", "destination"):
            with self.subTest(target=target):
                fixture = SuccessorRepository()
                try:
                    if target == "envelope":
                        relative = fixture.certificate["cutover_envelope"]["path"]
                    elif target == "source":
                        relative = fixture.certificate["destinations"][0]["source"]["path"]
                    else:
                        relative = fixture.certificate["destinations"][0]["path"]
                    (fixture.root / relative).write_bytes(b"hostile drift\n")
                    with self.assertRaisesRegex(
                        WO.ForensicRequired,
                        "current bytes drifted|current authority file differs from HEAD",
                    ):
                        fixture.validate()
                finally:
                    fixture.close()

    def test_08_successor_deletion_and_reintroduction_are_refused(self) -> None:
        fixture = SuccessorRepository()
        self.addCleanup(fixture.close)
        path = fixture.root / fixture.certificate_path
        raw = path.read_bytes()
        path.unlink()
        git(fixture.root, "add", "-u")
        git(fixture.root, "commit", "-q", "-m", "hostile deletion")
        write_blob(fixture.root, fixture.certificate_path, raw)
        git(fixture.root, "add", fixture.certificate_path)
        git(fixture.root, "commit", "-q", "-m", "hostile replay")
        with self.assertRaisesRegex(
            WO.ForensicRequired, "2 Git introductions|deleted or replaced"
        ):
            fixture.validate()


if __name__ == "__main__":  # pragma: no cover
    unittest.main()

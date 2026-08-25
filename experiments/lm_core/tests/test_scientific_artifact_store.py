from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
import tempfile
import unittest

from experiments.lm_core.command_center import scientific_artifact_store as store


@unittest.skipUnless(shutil.which("zstd"), "zstd is required for archive tests")
class ScientificArtifactStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        root = Path(self.temporary.name)
        self.source = root / "corpus"
        self.destination = root / "store"
        (self.source / "blobs").mkdir(parents=True)
        (self.source / "chunks").mkdir()
        values = {
            "COMPLETE.json": b'{"credit":false,"state":"complete"}\n',
            "blobs/a.bin": b"a" * 8193,
            "chunks/000.json": b'{"rows":[1,2,3]}\n',
        }
        self.inventory = []
        for relative, raw in sorted(values.items()):
            path = self.source / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
            path.chmod(0o444)
            self.inventory.append({
                "bytes": len(raw),
                "path": f"experiments/results/test/{relative}",
                "relative_path": relative,
                "sha256": hashlib.sha256(raw).hexdigest(),
            })

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_deterministic_content_addressed_pack_and_verify(self) -> None:
        first = store.pack_corpus(
            source=self.source,
            store_root=self.destination,
            inventory=self.inventory,
            timeout_seconds=30,
        )
        second = store.pack_corpus(
            source=self.source,
            store_root=self.destination,
            inventory=self.inventory,
            timeout_seconds=30,
        )
        self.assertEqual(first, second)
        archive = store.verify_archive(
            self.destination, first, timeout_seconds=30
        )
        self.assertEqual(archive.name, f"{first['archive_sha256']}.tar.zst")
        self.assertEqual(first["corpus_file_count"], 3)
        self.assertEqual(first["corpus_bytes"], sum(row["bytes"] for row in self.inventory))
        self.assertFalse(first["credit"])

    def test_mutable_source_and_corrupt_archive_fail_closed(self) -> None:
        mutable = self.source / self.inventory[0]["relative_path"]
        mutable.chmod(0o644)
        with self.assertRaisesRegex(store.ArtifactStoreError, "custody differs"):
            store.pack_corpus(
                source=self.source,
                store_root=self.destination,
                inventory=self.inventory,
                timeout_seconds=30,
            )
        mutable.chmod(0o444)
        binding = store.pack_corpus(
            source=self.source,
            store_root=self.destination,
            inventory=self.inventory,
            timeout_seconds=30,
        )
        archive = self.destination / binding["store_relative_path"]
        archive.chmod(0o644)
        with archive.open("ab") as handle:
            handle.write(b"corruption")
        archive.chmod(0o444)
        with self.assertRaisesRegex(store.ArtifactStoreError, "custody differs|digest differs"):
            store.verify_archive(self.destination, binding, timeout_seconds=30)


if __name__ == "__main__":
    unittest.main()

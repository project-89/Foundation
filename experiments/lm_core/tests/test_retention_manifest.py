"""Fixture-only tests for the RETENTION v1.4--v1.6 execution manifest.

No test imports the retention input generator, accepts a seed, or constructs a
scientific record.  The sole subprocess probe sends an invalid empty request to
the writer and proves the pinned interpreter/argv/environment can load the
frozen dependency closure before refusing the fixture.
"""

from __future__ import annotations

import ast
import copy
import json
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from experiments.lm_core.adapters.retention_manifest import (  # noqa: E402
    CANONICAL_IO,
    HEX64,
    MANIFEST_KIND,
    NETWORK_POLICY,
    PROTOCOL_PINS,
    SANITIZED_ENVIRONMENT,
    SOURCE_PATHS,
    RetentionManifestError,
    build_manifest,
    canonical_bytes,
    component_registry,
    load_manifest,
    numpy_closure_identity,
    sha256_bytes,
    validate_manifest,
    write_manifest,
)


class RetentionManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = build_manifest()

    def test_generation_is_byte_deterministic(self) -> None:
        second = build_manifest()
        self.assertEqual(canonical_bytes(second), canonical_bytes(self.manifest))
        validate_manifest(
            self.manifest, root=ROOT, require_committed_sources=False
        )

    def test_every_protocol_is_bound_to_its_exact_introduction_object(self) -> None:
        self.assertEqual(
            [(item["path"], item["commit"]) for item in self.manifest["protocols"]],
            list(PROTOCOL_PINS),
        )
        for item in self.manifest["protocols"]:
            with self.subTest(path=item["path"]):
                blob = subprocess.run(
                    ["git", "rev-parse", f"{item['commit']}:{item['path']}"],
                    cwd=ROOT,
                    stdout=subprocess.PIPE,
                    check=True,
                    text=True,
                ).stdout.strip()
                raw = subprocess.run(
                    ["git", "show", f"{item['commit']}:{item['path']}"],
                    cwd=ROOT,
                    stdout=subprocess.PIPE,
                    check=True,
                ).stdout
                self.assertEqual(item["blob"], blob)
                self.assertEqual(item["bytes"], len(raw))
                self.assertEqual(item["sha256"], sha256_bytes(raw))

    def test_every_source_binds_path_blob_bytes_and_sha(self) -> None:
        self.assertEqual(set(self.manifest["sources"]), set(SOURCE_PATHS))
        self.assertIn("retention_manifest", self.manifest["sources"])
        for key, relative in SOURCE_PATHS.items():
            with self.subTest(source=key):
                identity = self.manifest["sources"][key]
                raw = (ROOT / relative).read_bytes()
                blob = subprocess.run(
                    ["git", "hash-object", "--stdin"],
                    cwd=ROOT,
                    input=raw,
                    stdout=subprocess.PIPE,
                    check=True,
                    text=False,
                ).stdout.decode().strip()
                self.assertEqual(
                    identity,
                    {
                        "path": relative,
                        "blob": blob,
                        "bytes": len(raw),
                        "sha256": sha256_bytes(raw),
                    },
                )

    def test_runtime_identity_is_absolute_exact_and_runnable(self) -> None:
        runtime = self.manifest["runtime"]
        interpreter = runtime["interpreter"]
        executable = Path(interpreter["executable"])
        realpath = Path(interpreter["realpath"])
        self.assertTrue(executable.is_absolute())
        self.assertTrue(realpath.is_absolute())
        self.assertEqual(executable.resolve(), realpath)
        self.assertEqual(Path(sys.executable).absolute(), executable)
        self.assertEqual(interpreter["version"], sys.version)
        binary = realpath.read_bytes()
        self.assertEqual(interpreter["bytes"], len(binary))
        self.assertEqual(interpreter["sha256"], sha256_bytes(binary))
        self.assertEqual(runtime["environment"], SANITIZED_ENVIRONMENT)
        self.assertEqual(runtime["canonical_io"], CANONICAL_IO)
        self.assertEqual(runtime["network_policy"], NETWORK_POLICY)
        self.assertTrue(Path(runtime["cwd"]).is_absolute())
        for argv in (runtime["writer_argv"], runtime["reader_argv"]):
            self.assertEqual(argv[0], interpreter["executable"])
            self.assertTrue(Path(argv[1]).is_absolute())

        # Fixture-only dependency probe: malformed input is refused only after
        # this exact interpreter successfully imports the writer and NumPy.
        completed = subprocess.run(
            runtime["writer_argv"],
            cwd=runtime["cwd"],
            env=runtime["environment"],
            input=b"{}\n",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, b"")
        self.assertIn(b"RETENTION_WRITER_REFUSED", completed.stderr)
        self.assertNotIn(b"ModuleNotFoundError", completed.stderr)

    def test_numpy_installed_closure_and_component_registry_recompute(self) -> None:
        numpy_identity = self.manifest["runtime"]["numpy"]
        self.assertEqual(numpy_identity, numpy_closure_identity())
        self.assertEqual(numpy_identity["version"], __import__("numpy").__version__)
        self.assertGreater(numpy_identity["file_count"], 0)
        self.assertGreater(numpy_identity["bytes"], 0)
        self.assertRegex(numpy_identity["closure_sha256"], HEX64)
        registry = component_registry(self.manifest)
        self.assertEqual(
            self.manifest["component_registry_sha256"],
            sha256_bytes(canonical_bytes(registry)),
        )
        # The registry can identify components but cannot smuggle run content.
        keys: set[str] = set()

        def walk(value: object) -> None:
            if isinstance(value, dict):
                keys.update(str(key) for key in value)
                for child in value.values():
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)

        walk(registry)
        self.assertTrue({"writer", "readers", "protocols", "interpreter", "numpy"} <= keys)
        self.assertTrue({"seed", "truth", "bank", "cue", "class", "score"}.isdisjoint(keys))

    def test_resealed_source_and_registry_lies_fail_closed(self) -> None:
        forged = copy.deepcopy(self.manifest)
        forged["sources"]["retention_reader"]["sha256"] = "0" * 64
        forged["component_registry_sha256"] = sha256_bytes(
            canonical_bytes(component_registry(forged))
        )
        with self.assertRaisesRegex(RetentionManifestError, "source byte identity drift"):
            validate_manifest(forged, root=ROOT, require_committed_sources=False)

        forged = copy.deepcopy(self.manifest)
        forged["component_registry_sha256"] = "0" * 64
        with self.assertRaisesRegex(RetentionManifestError, "component registry digest"):
            validate_manifest(forged, root=ROOT, require_committed_sources=False)

    def test_path_argv_environment_and_protocol_drift_fail_closed(self) -> None:
        probes = []
        path_drift = copy.deepcopy(self.manifest)
        path_drift["sources"]["rig"]["path"] = "experiments/lm_core/README.md"
        probes.append((path_drift, "source path drift"))
        argv_drift = copy.deepcopy(self.manifest)
        argv_drift["runtime"]["writer_argv"].append("--hidden")
        probes.append((argv_drift, "writer argv drift"))
        env_drift = copy.deepcopy(self.manifest)
        env_drift["runtime"]["environment"]["HOME"] = "/tmp"
        probes.append((env_drift, "runtime environment drift"))
        protocol_drift = copy.deepcopy(self.manifest)
        protocol_drift["protocols"][0]["bytes"] += 1
        probes.append((protocol_drift, "protocol identity drift"))
        for forged, message in probes:
            with self.subTest(message=message):
                with self.assertRaisesRegex(RetentionManifestError, message):
                    validate_manifest(
                        forged, root=ROOT, require_committed_sources=False
                    )

    def test_canonical_file_round_trip_is_exclusive_and_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            write_manifest(path, self.manifest)
            self.assertEqual(
                path.read_bytes(), canonical_bytes(self.manifest) + b"\n"
            )
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o444)
            loaded = load_manifest(
                path, root=ROOT, require_committed_sources=False
            )
            self.assertEqual(loaded, self.manifest)
            with self.assertRaisesRegex(RetentionManifestError, "must be absent"):
                write_manifest(path, self.manifest)

    def test_noncanonical_or_multiline_manifest_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            pretty = Path(directory) / "pretty.json"
            pretty.write_text(json.dumps(self.manifest, indent=2) + "\n", encoding="utf-8")
            with self.assertRaises(RetentionManifestError):
                load_manifest(pretty, root=ROOT, require_committed_sources=False)
            doubled = Path(directory) / "doubled.json"
            raw = canonical_bytes(self.manifest) + b"\n"
            doubled.write_bytes(raw + raw)
            with self.assertRaises(RetentionManifestError):
                load_manifest(doubled, root=ROOT, require_committed_sources=False)

    def test_manifest_builder_has_no_scoring_or_input_generator_surface(self) -> None:
        source = (ROOT / SOURCE_PATHS["retention_manifest"]).read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported_modules = {
            node.module
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module is not None
        } | {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        self.assertNotIn("retention_inputs", imported_modules)
        self.assertNotIn("experiments.lm_core.adapters.retention_inputs", imported_modules)
        self.assertNotIn("--seed", source)
        self.assertNotIn("SCORING_SEEDS", source)
        self.assertEqual(self.manifest["kind"], MANIFEST_KIND)


if __name__ == "__main__":
    unittest.main()

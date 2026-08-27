#!/usr/bin/env python3
"""The governance entry points must not write interpreter caches."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]


def cache_paths(root: Path) -> list[str]:
    return sorted(
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.name == "__pycache__" or path.suffix in {".pyc", ".pyo"}
    )


class ControlPlaneNoBytecodeTests(unittest.TestCase):
    def isolated_control_plane(self, destination: Path) -> None:
        for name in ("foundationctl", "researchctl"):
            shutil.copy2(ROOT / name, destination / name)
        package = destination / "experiments" / "lm_core"
        package.mkdir(parents=True)
        shutil.copytree(
            ROOT / "experiments" / "lm_core" / "command_center",
            package / "command_center",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
        )
        formal_map = package / "reconciliation" / "formal_map"
        formal_map.mkdir(parents=True)
        shutil.copy2(
            ROOT
            / "experiments"
            / "lm_core"
            / "reconciliation"
            / "formal_map"
            / "formal_frontier_status.py",
            formal_map / "formal_frontier_status.py",
        )

    def run_entrypoint(self, root: Path, name: str) -> None:
        environment = dict(os.environ)
        environment.pop("PYTHONDONTWRITEBYTECODE", None)
        environment.pop("PYTHONPYCACHEPREFIX", None)
        completed = subprocess.run(
            [sys.executable, str(root / name), "--help"],
            cwd=root,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_entrypoints_do_not_create_repository_bytecode(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            isolated = Path(raw)
            self.isolated_control_plane(isolated)
            self.assertEqual(cache_paths(isolated), [])

            self.run_entrypoint(isolated, "researchctl")
            self.run_entrypoint(isolated, "foundationctl")

            self.assertEqual(cache_paths(isolated), [])


if __name__ == "__main__":
    unittest.main()

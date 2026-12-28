"""Check the experiment index without invoking any research workload."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/experiments.py"
SPEC = importlib.util.spec_from_file_location("discovery", SCRIPT)
discovery = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(discovery)


def query(*args):
    return json.loads(subprocess.check_output(
        [sys.executable, "-I", "-S", str(SCRIPT), *args], cwd=ROOT / "tests"))


class ExperimentDiscovery(unittest.TestCase):
    def test_coverage_and_nested_tracks(self):
        coverage = query("--check")
        paths = set(subprocess.check_output(
            ["git", "ls-files", "-z", "experiments/"], cwd=ROOT).decode().split("\0")) - {""}
        rows = query("--files", "--limit", "0")["matches"]
        self.assertEqual({row["path"] for row in rows}, paths - discovery.INDEX_FILES)
        self.assertEqual(len(rows), len(paths - discovery.INDEX_FILES))
        self.assertEqual(coverage["tracked_files"], len(rows))
        owners = {r["path"]: r["track"] for r in rows}
        self.assertEqual(owners["experiments/lm_core/organism/RESULTS.md"], "organism")
        self.assertEqual(owners["experiments/lm_core/RESEARCH_AGENT_GUIDE.md"], "living-mind")

    def test_broken_references_and_unmapped_paths_fail(self):
        data = {"authority": {"work": "work.json"}, "tracks": [
            {"id": "test", "root": "experiments/test", "read": ["guide.md"]}]}
        paths = discovery.INDEX_FILES | {"experiments/test/source.py", "guide.md"}
        with self.assertRaisesRegex(ValueError, "untracked registry target"):
            discovery.index(data, paths)
        with self.assertRaisesRegex(ValueError, "unmapped experiment path"):
            discovery.index(data, paths | {"work.json", "experiments/other/run.py"})

    def test_failure_and_retirement_are_discoverable(self):
        for track, term, suffix, excerpt in (
            ("organism", "d313", "organism/RESULTS.md", "no claim made"),
            ("lattice-physics", "EXP-LP-033", "lattice_physics/README.md", "Retirement"),
        ):
            hits = query("--track", track, "--search", term)["matches"]
            hit = next(h for h in hits if h["path"].endswith(suffix))
            lines = (ROOT / hit["path"]).read_text(encoding="utf-8").splitlines()
            self.assertTrue(any(excerpt in lines[n - 1] for n in hit["lines"]))

    def test_aliases_normalization_and_limit(self):
        self.assertTrue(any(hit.get("experiment_id") == "EXP-LP-001"
                            for hit in query("--search", "exp_lp001")["matches"]))
        report = query("--search", "EXP-LP-099", "--limit", "1")
        self.assertGreater(report["total"], 1)
        self.assertEqual(len(report["matches"]), 1)
        self.assertTrue(report["matches"][0]["path"].endswith("exp_lp099_living_pdb_protein_folding.py"))

    def test_manifest_returns_question_without_conferring_credit(self):
        name = "SH06_FULL_RIG_TERMINAL_CORRECTION_AND_PROVISIONING_001"
        hit = query("--search", name)["matches"][0]
        self.assertEqual(hit["kind"], "manifest")
        self.assertEqual(hit["display_id"], name)
        self.assertTrue(hit["question"])
        self.assertFalse({"status", "verdict", "command"} & hit.keys())


if __name__ == "__main__":
    unittest.main()

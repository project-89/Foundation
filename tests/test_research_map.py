"""Check the public navigation against the Git index, including exact path case."""

import os
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class ResearchMapTests(unittest.TestCase):
    def test_local_links(self):
        tracked = set(subprocess.check_output(
            ["git", "ls-files", "-z"], cwd=ROOT, text=True).split("\0"))
        directories = {parent.as_posix() for path in tracked for parent in Path(path).parents}
        for guide in (
            "README.md", "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "VISION.md",
            "docs/README.md", "docs/INDEX.md", "docs/governance/AGENT.md",
            "docs/governance/STEWARDSHIP.md", "docs/architecture/ARCHITECTURE.md",
            "docs/research/LIVING_MIND.md", "docs/roadmap/ROADMAP_BEGINNING_TO_MIND.md",
            "docs/archive/STATE.md", "docs/archive/SCAFFOLD_STATUS.md",
            "experiments/README.md", "experiments/lm_core/RESEARCH_AGENT_GUIDE.md",
            "program/README.md",
        ):
            self.assertIn(guide, tracked)
            text = (ROOT / guide).read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^\s)]+)\)", text):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                path = os.path.normpath(Path(guide).parent / unquote(url.path))
                self.assertTrue(path in tracked or path in directories, f"{guide} -> {link}")
                self.assertTrue((ROOT / path).exists(), f"{guide} -> {link}")

    def test_certificate_install_paths(self):
        requirements = "certs/requirements-certs.txt"
        self.assertTrue((ROOT / requirements).is_file())
        for name in ("CONTRIBUTING.md", "program/README.md", "ci/check.sh",
                     ".github/workflows/foundation-ci.yml", ".github/workflows/foundation-forensic.yml"):
            self.assertIn(requirements, (ROOT / name).read_text(encoding="utf-8"), name)


if __name__ == "__main__":
    unittest.main()

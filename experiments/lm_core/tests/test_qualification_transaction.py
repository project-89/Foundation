from __future__ import annotations

from pathlib import Path
import subprocess
import tempfile
import unittest

from experiments.lm_core.command_center import qualification_transaction as transaction


class QualificationTransactionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        subprocess.run(
            ["git", "init", "-b", "main"],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "config", "user.email", "test@example.invalid"],
            cwd=self.root,
            check=True,
        )
        (self.root / ".gitignore").write_text("__pycache__/\n*.py[co]\n", encoding="utf-8")
        package = self.root / "package"
        package.mkdir()
        (package / "module.py").write_text("VALUE = 'base'\n", encoding="utf-8")
        (package / "test_module.py").write_text(
            "import unittest\nfrom package import module\n"
            "class T(unittest.TestCase):\n"
            "    def test_value(self): self.assertEqual(module.VALUE, 'donor')\n",
            encoding="utf-8",
        )
        (package / "test_cache_mutator.py").write_text(
            "import pathlib,unittest\n"
            "cache=pathlib.Path(__file__).parent/'__pycache__'\n"
            "cache.mkdir(exist_ok=True)\n"
            "(cache/'manual.cpython-314.pyc').write_bytes(b'mutation')\n"
            "class T(unittest.TestCase):\n"
            "    def test_reached(self): self.assertTrue(True)\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        subprocess.run(
            ["git", "commit", "-m", "base"],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        self.base = self.git("rev-parse", "HEAD")
        (package / "module.py").write_text("VALUE = 'donor'\n", encoding="utf-8")
        subprocess.run(["git", "add", "package/module.py"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "commit", "-m", "donor"],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        self.donor = self.git("rev-parse", "HEAD")
        subprocess.run(
            ["git", "reset", "--hard", self.base],
            cwd=self.root,
            check=True,
            capture_output=True,
        )

    def tearDown(self) -> None:
        self.temp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.root, check=True, text=True, stdout=subprocess.PIPE
        ).stdout.strip()

    def qualify(self) -> dict:
        return transaction.qualify(
            root=self.root,
            base=self.base,
            donor=self.donor,
            paths=["package/module.py"],
            tests=["package.test_module"],
            cache_roots=["package"],
        )

    def test_stages_exact_donor_and_runs_focused_test(self) -> None:
        result = self.qualify()
        self.assertEqual(result["mode"], "staged_transplant")
        self.assertTrue(result["passed"])
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "package/module.py")
        self.assertEqual((self.root / "package/module.py").read_text(), "VALUE = 'donor'\n")

    def test_accepts_clean_already_activated_postimage(self) -> None:
        subprocess.run(
            ["git", "reset", "--hard", self.donor],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        result = self.qualify()
        self.assertEqual(result["mode"], "already_activated")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_rejects_mixed_or_foreign_head(self) -> None:
        (self.root / "package/module.py").write_text("VALUE = 'foreign'\n", encoding="utf-8")
        subprocess.run(["git", "add", "package/module.py"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "commit", "-m", "foreign"],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        with self.assertRaisesRegex(transaction.QualificationError, "mixed or foreign"):
            self.qualify()

    def test_cache_census_detects_byte_change(self) -> None:
        cache = self.root / "package/__pycache__"
        cache.mkdir()
        artifact = cache / "module.cpython-314.pyc"
        artifact.write_bytes(b"before")
        before = transaction.cache_census(self.root, ["package"])
        artifact.write_bytes(b"after")
        after = transaction.cache_census(self.root, ["package"])
        self.assertNotEqual(before, after)

    def test_qualification_rejects_ignored_cache_mutation(self) -> None:
        with self.assertRaisesRegex(transaction.QualificationError, "cache census changed"):
            transaction.qualify(
                root=self.root,
                base=self.base,
                donor=self.donor,
                paths=["package/module.py"],
                tests=["package.test_cache_mutator"],
                cache_roots=["package"],
            )


if __name__ == "__main__":
    unittest.main()

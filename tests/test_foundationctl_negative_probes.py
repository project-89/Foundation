"""Exercise the real shell harnesses with a deterministic stand-in for Lake."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROBES = {
    "negative_test.sh": (
        "GATE FAIL: proven node `Foundation.NegTest.fake_proven` has a non-allowlisted "
        "basis (sorry=true, offlist=true); axioms = [sorryAx]",
        "1 proven node(s) violate the axiom gate; 0 cross-rung leak(s); 0 root-flag violation(s).",
    ),
    "rung_negative_test.sh": (
        "RUNG LEAK: node Foundation.RungNegTest.leaky (rung 0) depends on "
        "Foundation.Rung2.bravais_rank_bound (rung 2 > 0)",
        "0 proven node(s) violate the axiom gate; 1 cross-rung leak(s); 0 root-flag violation(s).",
    ),
}

CACHE = """\
import os
from pathlib import Path
import sys

assert sys.argv[1:] == ["--repo", str(Path.cwd()), "verify"]
assert Path("Foundation.lean").read_text() == "import Foundation.Meta\\n"
assert not list(Path("Foundation").iterdir())
with open("calls", "a") as log:
    print("verify", file=log)
if os.environ["FAIL"] == "cache":
    sys.exit(42)
"""

LAKE = """#!/bin/bash
set -eu
stage=restored
if grep -q NegTest Foundation.lean; then stage=injected; fi
if [[ "$1" == --no-cache ]]; then
    echo "build $stage" >> calls
    if [[ "$FAIL" == "build-$stage" ]]; then exit 7; fi
    exit 0
fi
echo "analyze $stage" >> calls
if [[ "$stage" == restored ]]; then
    if [[ "$FAIL" == restore ]]; then exit 8; fi
    exit 0
fi
if [[ "$FAIL" == crash ]]; then echo 'analyzer error' >&2; exit 1; fi
if [[ "$FAIL" != wrong-node ]]; then echo "$DIAGNOSTIC" >&2; fi
if [[ "$FAIL" != wrong-count ]]; then echo "gen_views FAILED — $COUNTS" >&2; fi
if [[ "$FAIL" == accepted ]]; then exit 0; fi
if [[ "$FAIL" == killed ]]; then exit 137; fi
exit 1
"""


class NegativeProbeTests(unittest.TestCase):
    def test_only_the_intended_rejection_and_clean_restoration_pass(self):
        for script, (diagnostic, counts) in PROBES.items():
            failures = ("", "crash", "wrong-node", "wrong-count", "accepted", "killed",
                        "build-injected", "build-restored", "restore")
            scenarios = [(mode, failure) for mode in (None, "forensic-rebuild") for failure in failures]
            for mode, failure in scenarios + [(None, "cache")]:
                with self.subTest(script=script, mode=mode, failure=failure), tempfile.TemporaryDirectory() as tmp:
                    repo = Path(tmp)
                    (repo / "ci").mkdir()
                    (repo / "ci/lean_cache.py").write_text(CACHE)
                    for name in (script, "negative_probe.sh"):
                        shutil.copyfile(ROOT / "ci" / name, repo / "ci" / name)
                    (repo / "Foundation").mkdir()
                    umbrella = repo / "Foundation.lean"
                    umbrella.write_bytes(b"import Foundation.Meta\n")
                    lake = repo / ".elan/bin/lake"
                    lake.parent.mkdir(parents=True)
                    lake.write_text(LAKE)
                    lake.chmod(0o755)
                    env = dict(os.environ, HOME=tmp, DIAGNOSTIC=diagnostic, COUNTS=counts, FAIL=failure)
                    env.pop("FOUNDATION_LEAN_BUILD_MODE", None)
                    if mode:
                        env["FOUNDATION_LEAN_BUILD_MODE"] = mode
                    run = subprocess.run(["bash", "ci/" + script], cwd=repo, env=env,
                                         capture_output=True, text=True, timeout=15)
                    self.assertEqual(run.returncode == 0, not failure, run)
                    self.assertEqual("NEGATIVE TEST PASS" in run.stdout, not failure, run)
                    self.assertEqual(umbrella.read_bytes(), b"import Foundation.Meta\n")
                    self.assertEqual(list((repo / "Foundation").iterdir()), [])
                    if failure == "cache":
                        self.assertEqual(run.returncode, 42, run)
                        self.assertEqual((repo / "calls").read_text(), "verify\n")
                        self.assertFalse(list(repo.glob("Foundation.lean.*.bak")))
                        continue
                    expected = ["build injected"] if mode else ["verify", "build injected"]
                    if failure != "build-injected":
                        expected.append("analyze injected")
                    expected.append("build restored")
                    if failure != "build-restored":
                        expected.append("analyze restored")
                    self.assertEqual((repo / "calls").read_text().splitlines(), expected, run)

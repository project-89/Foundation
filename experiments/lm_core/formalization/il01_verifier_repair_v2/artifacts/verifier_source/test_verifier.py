"""One registered synthetic audit qualification; never imports the real IL01 owner."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path.cwd()
SOURCE = sys.argv[1]
BASE = "experiments/lm_core/formalization/il01_verifier_repair_v2"
OLD = "experiments/lm_core/formalization/il01_learning_liveness/axiom_audit.lean"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
NS = "Foundation.Rung0.SquareChainLearningLiveness"
LEAN = Path("/Users/parzival/.elan/toolchains/leanprover--lean4---v4.31.0-rc1/bin/lean")
NAMES = [
    "reached_iff_front", "actual_progress_monotone", "local_forcing_word_progress",
    "forcing_events_recur_ae", "every_finite_prefix_reached_ae",
    "liveness_boundary_controls",
]
SHA = lambda b: hashlib.sha256(b).hexdigest()

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

assert len(SOURCE) == 40 and git("rev-parse", SOURCE).decode().strip() == SOURCE
assert not git("status", "--porcelain=v1", "--untracked-files=all")
old = (ROOT / OLD).read_bytes()
assert SHA(old) == "0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70"
fixed = git("show", SOURCE + ":" + BASE + "/axiom_audit.lean")
assert SHA(fixed) == "594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c"
assert fixed == old.replace(b"_root_.Lean.MetaM", b"_root_.Lean.Meta.MetaM").replace(
    b"_root_.Lean.getEnv", b"_root_.Lean.MonadEnv.getEnv").replace(
    b"namespace _root_.IL01AuthoringAudit", b"namespace IL01AuthoringAudit")
assert old.count(b"_root_.Lean.MetaM") == old.count(b"_root_.Lean.getEnv") == 1
assert not (ROOT / OWNER).exists(), "Engineering work must not test the real owner"
assert LEAN.is_file()
assert (ROOT / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.31.0-rc1"
positive = "import Lean\nnamespace " + NS + "\n" + "\n".join(
    "theorem " + n + " : True := True.intro" for n in NAMES
) + "\nprivate theorem private_ok : True := True.intro\ndef value : Nat := 7\nend " + NS + "\n"
cases = [
    ("positive", positive, None, None),
    ("new_axiom", positive + "axiom " + NS + ".planted : True\n", None,
     "New axiom declaration is forbidden"),
    ("transitive_axiom", positive.replace("import Lean", "import Lean\nimport Poison").replace(
        "theorem reached_iff_front : True := True.intro",
        "theorem reached_iff_front : True := Poison.planted"),
     "axiom Poison.planted : True\n", "Forbidden transitive axiom"),
    ("namespace_escape", positive + "theorem Escaped : True := True.intro\n", None,
     "Owner declaration escapes the sole namespace"),
    ("private_escape", positive + "private theorem escaped : True := True.intro\n", None,
     "Owner declaration escapes the sole namespace"),
    ("required_definition", positive.replace("theorem reached_iff_front", "def reached_iff_front"),
     None, "Required declaration is not a theorem"),
    ("missing_required", positive.replace("theorem reached_iff_front : True := True.intro\n", ""),
     None, "Required theorem has wrong owner"),
    ("wrong_owner", "import Poison\n", positive, "Required theorem has wrong owner"),
    ("forbidden_sorry", positive.replace(
        "theorem reached_iff_front : True := True.intro",
        "theorem reached_iff_front : True := by sorry"), None, "Forbidden transitive axiom"),
]
results = []
with tempfile.TemporaryDirectory(prefix="il01-synthetic-verifier-") as td:
    area = Path(td)
    for label, source, dependency, rejection in cases:
        case = area / label
        case.mkdir()
        env = dict(os.environ)
        env["LEAN_PATH"] = str(case)
        env["PATH"] = str(LEAN.parent) + os.pathsep + env.get("PATH", "")
        def invoke(args):
            run = subprocess.run([str(LEAN), *args], cwd=case, env=env,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=45)
            print(json.dumps({"case": label, "argv": args, "exit_code": run.returncode,
                              "output_sha256": SHA(run.stdout)}), flush=True)
            print(run.stdout.decode(), end="", flush=True)
            return run
        if dependency:
            (case / "Poison.lean").write_text(dependency)
            assert invoke(["-o", "Poison.olean", "Poison.lean"]).returncode == 0
        owner = case / OWNER
        owner.parent.mkdir(parents=True)
        owner.write_text(source)
        assert invoke(["-o", OWNER[:-5] + ".olean", OWNER]).returncode == 0
        (case / "Audit.lean").write_bytes(fixed)
        result = invoke(["--run", "Audit.lean"])
        text = result.stdout.decode()
        marker = "IL01_ALL_OWNED_AXIOM_AUDIT_OK"
        if rejection is None:
            assert result.returncode == 0 and marker in text and "required=6" in text
        else:
            assert result.returncode != 0 and rejection in text and marker not in text
        results.append({"case": label, "expected_rejection": rejection, "passed": True,
                        "stdout_sha256": SHA(result.stdout)})
        if label == "positive":
            (case / "OldAudit.lean").write_bytes(old)
            legacy = invoke(["--run", "OldAudit.lean"])
            assert legacy.returncode != 0 and b"Unknown identifier" in legacy.stdout
            assert b"_root_.Lean.MetaM" in legacy.stdout and marker.encode() not in legacy.stdout
            results.append({"case": "historical_alias_failure", "passed": True,
                            "stdout_sha256": SHA(legacy.stdout)})
assert not git("status", "--porcelain=v1", "--untracked-files=all")
assert (ROOT / OLD).read_bytes() == old and not (ROOT / OWNER).exists()
report = {"status": "PASS", "source_commit": SOURCE, "cases": results,
          "audit_sha256": SHA(fixed), "historical_audit_sha256": SHA(old),
          "real_owner_compiler_calls": 0, "credit": False}
output = ROOT / BASE / "artifacts" / "synthetic_result.json"
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("x") as f:
    json.dump(report, f, indent=2, sort_keys=True)
    f.write("\n")
print("IL01_VERIFIER_SYNTHETIC_QUALIFICATION_OK cases=10 real_owner_calls=0 credit=false")

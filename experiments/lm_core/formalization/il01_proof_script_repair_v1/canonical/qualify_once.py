"""One canonical fresh-build and unchanged strict actual-contract qualification."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[5]
BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
MODULE = "Foundation.Rung0_Substrate.SquareChainLearningLiveness"
COMBINED = "experiments/lm_core/formalization/il01_proof_script_repair_v1/receipt/combined_audit.lean"
H = lambda raw: hashlib.sha256(raw).hexdigest()
utc = lambda: dt.datetime.now(dt.timezone.utc).isoformat()

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def sealed(name, value):
    raw = (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()
    with (OUT / name).open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    (OUT / name).chmod(0o444)

def products():
    rows = []
    for path in sorted((ROOT / ".lake/build").rglob("SquareChainLearningLiveness.*")):
        assert not path.is_symlink(), str(path)
        if path.is_file():
            raw = path.read_bytes()
            rows.append({"path": str(path.relative_to(ROOT)), "bytes": len(raw), "sha256": H(raw)})
    return rows

def stop_started_group(proc):
    """Reap the leader and confirm its entire started group is gone before sealing."""
    # The leader may already have exited while a child retains a writable log FD.
    # Always address the started group, never predicate cleanup on poll() alone.
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    proc.wait(timeout=5)
    limit = time.monotonic() + 5
    while True:
        try:
            os.killpg(proc.pid, 0)
        except ProcessLookupError:
            return {"leader_exit_code": proc.returncode, "group_quiescent": True}
        if time.monotonic() >= limit:
            raise RuntimeError("Started group not quiescent; raw log must not be sealed")
        time.sleep(0.01)

def main():
    def interrupted(signum, _frame):
        raise RuntimeError("Qualification interrupted by signal " + str(signum))
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    assert len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{64}", sys.argv[1])
    raw_inputs = (BASE / "inputs.json").read_bytes()
    assert H(raw_inputs) == sys.argv[1], "Input seal differs from exact command"
    inputs = json.loads(raw_inputs)
    head = git("rev-parse", "HEAD").decode().strip()
    tree = git("rev-parse", "HEAD^{tree}").decode().strip()
    def check():
        assert (BASE / "inputs.json").read_bytes() == raw_inputs
        assert git("rev-parse", "HEAD").decode().strip() == head
        assert git("rev-parse", "HEAD^{tree}").decode().strip() == tree
        assert git("rev-parse", "HEAD:Foundation").decode().strip() == inputs["foundation_tree"]
        assert not git("diff", "HEAD"), "Tracked state changed"
        for path, digest in inputs["sha256"].items():
            p = ROOT / path
            assert p.is_file() and not p.is_symlink() and H(p.read_bytes()) == digest, path
    check()
    assert not git("status", "--porcelain=v1", "--untracked-files=all")
    assert (ROOT / ".lake").is_dir() and not (ROOT / ".lake").is_symlink()
    assert not products(), "Preexisting owner build products forbid fresh-compile claim"
    assert not any(os.environ.get(k) for k in ("LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME"))
    OUT.mkdir(exist_ok=False)
    started = utc()
    deadline = time.monotonic() + 1100
    sealed("begin.json", {"kind": "canonical_exact_source_qualification", "credit": False,
        "started_at": started, "internal_budget_seconds": 1100, "runtime_timeout_seconds": 1200,
        "maximum_lake_calls": 2, "source_head": head, "source_tree": tree,
        "input_seal_sha256": H(raw_inputs), "inputs": inputs, "preexisting_owner_products": []})
    steps = []
    def invoke(label, argv):
        check()
        assert time.monotonic() < deadline, "Deadline exhausted before step"
        log = OUT / (label + ".log")
        proc, code, began = None, None, utc()
        try:
            with log.open("xb", buffering=0) as stream:
                proc = subprocess.Popen(argv, cwd=ROOT, stdout=stream,
                    stderr=subprocess.STDOUT, start_new_session=True)
                while proc.poll() is None:
                    if time.monotonic() >= deadline:
                        raise TimeoutError(label)
                    if log.stat().st_size > 16 * 1024**2:
                        raise RuntimeError("Output exceeds16MiB: " + label)
                    time.sleep(0.1)
                code = proc.returncode
            assert time.monotonic() < deadline
            assert log.stat().st_size <= 16 * 1024**2
            assert code == 0, (label, code)
        finally:
            cleanup = stop_started_group(proc) if proc is not None else {"spawned": False}
            log.chmod(0o444)
            row = {"label": label, "argv": argv, "cwd": str(ROOT), "started_at": began,
                "finished_at": utc(), "exit_code": code, "raw_bytes": log.stat().st_size,
                "raw_sha256": H(log.read_bytes()), "cleanup": cleanup}
            steps.append(row)
            sealed(label + ".json", row)
            print(json.dumps(row, sort_keys=True), flush=True)
        # Cleanup may have stopped a late writer after the pre-cleanup size check.
        # Preserve that complete row/log, then reject oversize before another call.
        assert steps[-1]["raw_bytes"] <= 16 * 1024**2, "Final sealed log exceeds16MiB"
    try:
        invoke("01_fresh_owner_build", ["lake", "--rehash", "--no-cache", "build", MODULE])
        built = products()
        assert any(row["path"].endswith(".olean") for row in built), "Missing freshly built owner"
        sealed("fresh_owner_products.json", built)
        invoke("02_actual_literal_and_all_owned_audit", ["lake", "env", "lean", "--run", COMBINED])
        raw = (OUT / "02_actual_literal_and_all_owned_audit.log").read_text()
        assert raw.splitlines() == [
            "IL01_ALL_OWNED_AXIOM_AUDIT_OK theorems=144 forbidden=0 required=6",
            "IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK modules=1 required=6"], raw
        check()
        assert products() == built, "Fresh owner products changed during audit"
        assert time.monotonic() < deadline
        changed = git("status", "--porcelain=v1", "--untracked-files=all").decode().splitlines()
        assert all(line[3:].startswith(str(OUT.relative_to(ROOT)) + "/") for line in changed)
        sealed("result.json", {"status": "PASS", "credit": False,
            "kind": "canonical_exact_source_qualification", "started_at": started,
            "finished_at": utc(), "source_head": head, "source_tree": tree,
            "input_seal_sha256": H(raw_inputs), "owner_sha256": inputs["sha256"][OWNER],
            "owned_theorems": 144, "required": 6, "forbidden": 0,
            "steps": steps, "fresh_owner_products": built})
        print("IL01_CANONICAL_EXACT_SOURCE_QUALIFICATION_OK theorems=144 required=6 credit=false", flush=True)
    except BaseException as exc:
        sealed("failure.json", {"status": "FAIL", "credit": False, "finished_at": utc(),
            "error": repr(exc), "source_head": head, "input_seal_sha256": H(raw_inputs), "steps": steps})
        raise

if __name__ == "__main__":
    main()

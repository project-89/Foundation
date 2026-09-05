"""Separate one-shot owner check: no proof search, canonical run, or old-runner call."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / "experiments/lm_core/formalization/il01_frozen_source_validation_v1"
OUT = BASE / "receipt"
CANON = Path("/Users/parzival/workspace/foundation-main")
LAKE = "/Users/parzival/.elan/bin/lake"
BUDGET = 1200
HASHES = {
    "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean":
        "251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e",
    "experiments/lm_core/formalization/il01_learning_liveness/expected_contract.lean":
        "4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e",
    "experiments/lm_core/formalization/il01_learning_liveness/axiom_audit.lean":
        "0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70",
    "experiments/lm_core/formalization/il01_frozen_source_validation_v1/axiom_audit.lean":
        "594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c",
    "Foundation.lean": "a4b0b1c7724ff8b061313d71d1af63bb5c618e4bd690ed49ce4cb3ee9be0cf1f",
    "lakefile.toml": "ff6573c055fa8a05797f7026cc829ce9c8fd22b57d3cd315bd7c3c6d5eb88b22",
    "lake-manifest.json": "3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e",
    "lean-toolchain": "33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8",
    "AXIOM_ALLOWLIST.txt": "40c1d234aac99f6bb05ae5ff60a03fe10f06c1c406e38d3840b1361dd5f00cbd",
}
H = lambda b: hashlib.sha256(b).hexdigest()
utc = lambda: dt.datetime.now(dt.timezone.utc).isoformat()
def git(*args, cwd=ROOT):
    return subprocess.check_output(["git", *args], cwd=cwd)

def seal(name, data):
    raw = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    p = OUT / name
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, "wb") as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    return H(raw)

assert len(sys.argv) == 3, "Require accepted repair Decision commit and digest"
decision_commit, decision_hash = sys.argv[1:]
assert len(decision_commit) == 40 and len(decision_hash) == 64
decision_path = ("program/living_mind/work_objects/"
    "lmw2-dc228d10fa9a8160ae0bf77f30be1c19/decision/" + decision_hash + ".json")
decision_raw = git("show", decision_commit + ":" + decision_path)
decision = json.loads(decision_raw)
assert decision["object_sha256"] == decision_hash
assert decision["disposition"] == "complete" and decision["credit_effects"] == []
assert decision["work_spec_sha256"] == "510cd480db7b108243459805079e19da9958f47f2d0109cd6000a50cd9e3b691"
semantic = dict(decision)
semantic.pop("object_sha256")
assert H((json.dumps(semantic, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()) == decision_hash
assert not git("status", "--porcelain=v1", "--untracked-files=all")
assert not (ROOT / ".lake").exists()
assert (CANON / ".lake").is_dir() and not (CANON / ".lake").is_symlink()
for p, h in HASHES.items():
    assert (ROOT / p).is_file() and not (ROOT / p).is_symlink()
    assert H((ROOT / p).read_bytes()) == h, p
head = git("rev-parse", "HEAD").decode().strip()
tree = git("rev-parse", "HEAD^{tree}").decode().strip()
canon_head = git("rev-parse", "HEAD", cwd=CANON).decode().strip()
foundation_files = git("ls-tree", "-r", "HEAD", "--", "Foundation")
OUT.mkdir(exist_ok=False)
began = time.monotonic()
deadline = began + BUDGET
seal("begin.json", {"kind": "local_owner_validation_not_canonical_execution",
    "started_at": utc(), "budget_seconds": BUDGET, "source_head": head,
    "source_tree": tree, "cache_source_head": canon_head,
    "repair_decision_commit": decision_commit, "repair_decision_sha256": decision_hash,
    "input_sha256": HASHES, "credit": False})
env = dict(os.environ, PATH="/Users/parzival/.elan/bin:" + os.environ.get("PATH", ""),
           ELAN_HOME="/Users/parzival/.elan", FOUNDATION_OFFLINE="1",
           PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
steps = []
def invoke(label, argv, cwd):
    raw = OUT / (label + ".log")
    started = utc()
    process = None
    status = "failed"
    code = None
    try:
        with raw.open("xb", buffering=0) as f:
            process = subprocess.Popen(argv, cwd=cwd, env=env, stdout=f,
                                       stderr=subprocess.STDOUT, start_new_session=True)
            code = process.wait(timeout=max(0.01, deadline - time.monotonic()))
        status = "passed" if code == 0 else "failed"
    except BaseException:
        if process is not None:
            try: os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            process.wait()
        raise
    finally:
        record = {"label": label, "argv": argv, "cwd": str(cwd), "started_at": started,
                  "finished_at": utc(), "status": status, "exit_code": code,
                  "raw_sha256": H(raw.read_bytes()) if raw.exists() else None}
        steps.append(record)
        seal(label + ".json", record)
        print(json.dumps(record), flush=True)
    assert code == 0, label
try:
    invoke("01_canonical_cache_verify",
        [sys.executable, "-B", "ci/lean_cache.py", "--repo", str(CANON), "verify"], CANON)
    invoke("02_copy_on_write_cache", ["cp", "-cR", str(CANON / ".lake"), str(ROOT / ".lake")], ROOT)
    invoke("03_isolated_cache_verify",
        [sys.executable, "-B", "ci/lean_cache.py", "--repo", str(ROOT), "verify"], ROOT)
    invoke("04_frozen_owner_build",
        [LAKE, "--no-cache", "build", "Foundation.Rung0_Substrate.SquareChainLearningLiveness"], ROOT)
    combined = (BASE / "axiom_audit.lean").read_bytes() + b"\n" + (
        ROOT / "experiments/lm_core/formalization/il01_learning_liveness/expected_contract.lean"
    ).read_bytes()
    with (OUT / "combined_audit.lean").open("xb") as f:
        f.write(combined)
    invoke("05_literal_and_all_owned_audit",
        [LAKE, "env", "lean", "--run", str(OUT / "combined_audit.lean")], ROOT)
    last = (OUT / "05_literal_and_all_owned_audit.log").read_text()
    assert "IL01_ALL_OWNED_AXIOM_AUDIT_OK" in last
    assert "IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK modules=1 required=6" in last
    assert git("rev-parse", "HEAD").decode().strip() == head
    assert git("ls-tree", "-r", "HEAD", "--", "Foundation") == foundation_files
    assert not git("diff", "HEAD", "--", "Foundation", "Foundation.lean",
                   "lakefile.toml", "lake-manifest.json", "lean-toolchain", "AXIOM_ALLOWLIST.txt")
    for p, h in HASHES.items():
        assert H((ROOT / p).read_bytes()) == h, p
    changed = git("status", "--porcelain=v1", "--untracked-files=all").decode().splitlines()
    assert all(line[3:].startswith(str(OUT.relative_to(ROOT)) + "/") for line in changed)
    seal("result.json", {"status": "PASS", "finished_at": utc(), "steps": steps,
        "combined_sha256": H(combined), "source_head": head, "source_tree": tree,
        "kind": "local_owner_validation_not_canonical_execution", "credit": False})
    print("IL01_FROZEN_OWNER_LOCAL_VALIDATION_OK required=6 canonical=false credit=false")
except BaseException as exc:
    seal("failure.json", {"status": "FAIL", "finished_at": utc(), "steps": steps,
        "error": repr(exc), "source_head": head, "credit": False})
    raise

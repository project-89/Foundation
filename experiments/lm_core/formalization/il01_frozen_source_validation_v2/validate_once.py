"""One fresh real-owner build plus exact repaired audit; no proof-source edits."""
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

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / "receipt"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
MODULE = "Foundation.Rung0_Substrate.SquareChainLearningLiveness"
AUTHORITY = "db833767962b4d8e2a940f144110ab479db5ff54"
DECISION = "da8001ec8c63fcfdabe53202131d8ff0906a4db912ac398ddd39ab5794a9cb7f"
WORK = "lmw2-dc228d10fa9a8160ae0bf77f30be1c19"
COMBINED_SHA = "8f6942146ed8ffa9b187f8307ab9883821a2f549ff70bc5248c35c1671491ab3"
CACHE_RESULT_SHA = "3f4be376a5f6847f84ad51dabab92ecc15cc6d252b05a1b6b097b2768ed634dd"
LAKE = "/Users/parzival/.elan/bin/lake"
HASHES = {
    OWNER: "251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e",
    "experiments/lm_core/formalization/il01_learning_liveness/expected_contract.lean": "4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e",
    "experiments/lm_core/formalization/il01_learning_liveness/axiom_audit.lean": "0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70",
    "experiments/lm_core/formalization/il01_frozen_source_validation_v2/axiom_audit.lean": "594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c",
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

def sealed(name, data):
    payload = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    with (OUT / name).open("xb") as f:
        f.write(payload); f.flush(); os.fsync(f.fileno())
    (OUT / name).chmod(0o444)

def source_check():
    for path, expected in HASHES.items():
        p = ROOT / path
        assert p.is_file() and not p.is_symlink() and H(p.read_bytes()) == expected, path

def owner_products():
    return sorted(p for p in (ROOT / ".lake/build").rglob("SquareChainLearningLiveness.*") if p.is_file())

def product_record():
    paths = owner_products()
    assert any(p.suffix == ".olean" for p in paths), "No freshly built owner olean"
    rows = []
    for p in paths:
        assert not p.is_symlink()
        raw = p.read_bytes()
        rows.append({"path": str(p.relative_to(ROOT)), "bytes": len(raw), "sha256": H(raw)})
    return rows

def main():
    assert len(sys.argv) == 2, "Require exact frozen protocol/source commit"
    head = git("rev-parse", "HEAD").decode().strip()
    assert head == sys.argv[1] and re.fullmatch(r"[0-9a-f]{40}", head)
    assert not git("status", "--porcelain=v1", "--untracked-files=all")
    source_check()
    assert (ROOT / ".lake").is_dir() and not (ROOT / ".lake").is_symlink()
    assert not owner_products(), "Preexisting owner build artifacts are forbidden"
    cache_raw = (BASE / "cache_preflight/result.json").read_bytes()
    assert H(cache_raw) == CACHE_RESULT_SHA
    cache = json.loads(cache_raw)
    assert cache["status"] == "PASS" and cache["credit"] is False
    assert len(cache["steps"]) == 4 and all(x["exit_code"] == 0 for x in cache["steps"])
    for row in cache["steps"]:
        raw = (BASE / "cache_preflight" / (row["label"] + ".log")).read_bytes()
        assert len(raw) == row["raw_bytes"] and H(raw) == row["raw_sha256"]
    decision_path = f"program/living_mind/work_objects/{WORK}/decision/{DECISION}.json"
    decision = json.loads(git("show", AUTHORITY + ":" + decision_path))
    semantic = dict(decision)
    assert semantic.pop("object_sha256") == DECISION
    assert H((json.dumps(semantic, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()) == DECISION
    assert decision["disposition"] == "complete" and decision["credit_effects"] == []
    assert decision["work_spec_sha256"] == "510cd480db7b108243459805079e19da9958f47f2d0109cd6000a50cd9e3b691"
    combined = (BASE / "axiom_audit.lean").read_bytes() + b"\n" + (ROOT / "experiments/lm_core/formalization/il01_learning_liveness/expected_contract.lean").read_bytes()
    assert H(combined) == COMBINED_SHA
    foundation_tree = git("ls-tree", "-r", "HEAD", "--", "Foundation")
    OUT.mkdir(exist_ok=False)
    deadline = time.monotonic() + 1200
    env = dict(os.environ, PATH="/Users/parzival/.elan/bin:/opt/homebrew/bin:/usr/bin:/bin",
        ELAN_HOME="/Users/parzival/.elan", FOUNDATION_OFFLINE="1",
        PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    for name in ("LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME"):
        env.pop(name, None)
    sealed("begin.json", {"kind": "local_owner_validation_not_canonical_execution", "credit": False,
        "started_at": utc(), "budget_seconds": 1200, "maximum_lake_calls": 2,
        "source_head": head, "source_tree": git("rev-parse", "HEAD^{tree}").decode().strip(),
        "repair_authority_head": AUTHORITY, "repair_decision_sha256": DECISION,
        "cache_preparation_result_sha256": H(cache_raw), "input_sha256": HASHES,
        "combined_sha256": COMBINED_SHA, "preexisting_owner_products": [],
        "environment_overrides": {k: env[k] for k in ("PATH", "ELAN_HOME", "FOUNDATION_OFFLINE", "PYTHONDONTWRITEBYTECODE", "PYTHONNOUSERSITE")},
        "removed_environment_keys": ["LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME"]})
    steps = []
    def invoke(label, argv):
        raw = OUT / (label + ".log")
        process = None
        code = None
        started = utc()
        try:
            with raw.open("xb", buffering=0) as stream:
                process = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=stream,
                    stderr=subprocess.STDOUT, start_new_session=True)
                while process.poll() is None:
                    if time.monotonic() >= deadline:
                        raise TimeoutError(label)
                    if raw.stat().st_size > 16 * 1024**2:
                        raise RuntimeError("merged log exceeds 16 MiB: " + label)
                    time.sleep(0.1)
                code = process.returncode
            assert raw.stat().st_size <= 16 * 1024**2
            assert code == 0, (label, code)
        except BaseException:
            if process is not None and process.poll() is None:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
            raise
        finally:
            raw.chmod(0o444)
            row = {"label": label, "argv": argv, "cwd": str(ROOT), "started_at": started,
                "finished_at": utc(), "exit_code": code, "raw_bytes": raw.stat().st_size,
                "raw_sha256": H(raw.read_bytes())}
            steps.append(row)
            sealed(label + ".json", row)
            print(json.dumps(row), flush=True)
    try:
        invoke("01_frozen_owner_build", [LAKE, "--rehash", "--no-cache", "build", MODULE])
        products = product_record()
        sealed("fresh_owner_products.json", products)
        with (OUT / "combined_audit.lean").open("xb") as f:
            f.write(combined)
        (OUT / "combined_audit.lean").chmod(0o444)
        invoke("02_literal_and_all_owned_audit", [LAKE, "env", "lean", "--run", str(OUT / "combined_audit.lean")])
        output = (OUT / "02_literal_and_all_owned_audit.log").read_text()
        matches = re.findall(r"^IL01_ALL_OWNED_AXIOM_AUDIT_OK theorems=(\d+) forbidden=0 required=6$", output, re.M)
        assert len(matches) == 1 and int(matches[0]) >= 6
        assert output.count("IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK modules=1 required=6") == 1
        source_check()
        assert product_record() == products
        assert git("rev-parse", "HEAD").decode().strip() == head
        assert git("ls-tree", "-r", "HEAD", "--", "Foundation") == foundation_tree
        assert not git("diff", "HEAD")
        changed = git("status", "--porcelain=v1", "--untracked-files=all").decode().splitlines()
        assert all(line[3:].startswith(str(OUT.relative_to(ROOT)) + "/") for line in changed)
        sealed("result.json", {"status": "PASS", "kind": "local_owner_validation_not_canonical_execution",
            "credit": False, "finished_at": utc(), "steps": steps, "source_head": head,
            "owner_sha256": HASHES[OWNER], "combined_sha256": COMBINED_SHA,
            "audited_owned_theorems": int(matches[0]), "fresh_owner_products": products})
        print("IL01_FROZEN_OWNER_LOCAL_VALIDATION_OK required=6 canonical=false credit=false", flush=True)
    except BaseException as exc:
        sealed("failure.json", {"status": "FAIL", "credit": False, "finished_at": utc(),
            "error": repr(exc), "steps": steps, "source_head": head})
        raise

if __name__ == "__main__":
    main()

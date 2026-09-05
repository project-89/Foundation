"""Frozen one-substitution repair: private cache, fresh build, strict actual audit."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / "receipt"
DONOR = Path("/Users/parzival/workspace/foundation-main")
FREEZE = "750080e627095a1b2573f387b35939f7d734e728"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
MODULE = "Foundation.Rung0_Substrate.SquareChainLearningLiveness"
PREFIX = "experiments/lm_core/formalization/"
AUDIT = PREFIX + "il01_frozen_source_validation_v2/axiom_audit.lean"
CONTRACT = PREFIX + "il01_learning_liveness/expected_contract.lean"
MANIFEST = PREFIX + "il01_proof_script_repair_v1/repair.json"
COMBINED_SHA = "8f6942146ed8ffa9b187f8307ab9883821a2f549ff70bc5248c35c1671491ab3"
LAKE = "/Users/parzival/.elan/bin/lake"
HASHES = {
    OWNER: "234537ab6687debca07fb0ea5c9af95b92b4857742d9f338615ee1dd454830d4",
    MANIFEST: "33b742d83cc07464a1bc2019baa2b3c68b7412dd4184eb23f121d13bb33ce398",
    AUDIT: "594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c",
    CONTRACT: "4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e",
    PREFIX + "il01_learning_liveness/axiom_audit.lean": "0ba7445dbae40c3b5320f8f47717f4fe7404e67f7db18722cfd9eaee152b7b70",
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
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
    (OUT / name).chmod(0o444)

def source_check():
    for path, expected in HASHES.items():
        p = ROOT / path
        assert p.is_file() and not p.is_symlink() and H(p.read_bytes()) == expected, path
    manifest_raw = (ROOT / MANIFEST).read_bytes()
    assert manifest_raw == git("show", FREEZE + ":" + MANIFEST)
    manifest = json.loads(manifest_raw)
    old = git("show", manifest["baseline_commit"] + ":" + OWNER)
    assert H(old) == manifest["baseline_sha256"]
    before, after = manifest["old"].encode(), manifest["replacement"].encode()
    assert old.count(before) == manifest["required_occurrences"] == 1
    assert (ROOT / OWNER).read_bytes() == old.replace(before, after, 1)
    changed = git("diff", "--name-only", manifest["baseline_commit"], "HEAD", "--", "Foundation").decode().splitlines()
    assert changed == [OWNER], changed

def owner_products(root=ROOT):
    return sorted(p for p in (root / ".lake/build").rglob("SquareChainLearningLiveness.*") if p.is_file())

def product_record():
    paths = owner_products()
    assert any(p.suffix == ".olean" for p in paths), "No fresh owner olean"
    rows = []
    for p in paths:
        assert not p.is_symlink()
        raw = p.read_bytes()
        rows.append({"path": str(p.relative_to(ROOT)), "bytes": len(raw), "sha256": H(raw)})
    return rows

def main():
    if sys.argv[1:] == ["--check-source-only"]:
        # No cache, compiler or writes; checks the prospectively frozen byte invariant.
        for path, expected in HASHES.items():
            assert H((ROOT / path).read_bytes()) == expected, path
        m = json.loads((ROOT / MANIFEST).read_bytes())
        raw = git("show", m["baseline_commit"] + ":" + OWNER)
        assert H(raw) == m["baseline_sha256"]
        assert raw.count(m["old"].encode()) == 1
        assert raw.replace(m["old"].encode(), m["replacement"].encode(), 1) == (ROOT / OWNER).read_bytes()
        print("EXACT_SINGLE_SUBSTITUTION_OK")
        return
    assert len(sys.argv) == 2, "Require the full frozen candidate commit"
    head = git("rev-parse", "HEAD").decode().strip()
    assert head == sys.argv[1] and re.fullmatch(r"[0-9a-f]{40}", head)
    assert not git("status", "--porcelain=v1", "--untracked-files=all")
    source_check()
    assert not (ROOT / ".lake").exists() and not (ROOT / ".lake").is_symlink()
    assert (DONOR / ".lake").is_dir() and not (DONOR / ".lake").is_symlink()
    assert not owner_products(DONOR), "Donor unexpectedly contains owner products"
    for p in ("lean-toolchain", "lake-manifest.json"):
        assert H((DONOR / p).read_bytes()) == HASHES[p]
    assert shutil.disk_usage(ROOT).free >= 10 * 1024**3
    combined = (ROOT / AUDIT).read_bytes() + b"\n" + (ROOT / CONTRACT).read_bytes()
    assert H(combined) == COMBINED_SHA
    foundation_tree = git("ls-tree", "-r", "HEAD", "--", "Foundation")
    OUT.mkdir(exist_ok=False)
    deadline = time.monotonic() + 2400
    env = dict(os.environ, PATH="/Users/parzival/.elan/bin:/opt/homebrew/bin:/usr/bin:/bin",
        ELAN_HOME="/Users/parzival/.elan", FOUNDATION_OFFLINE="1",
        PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    removed = ["LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME"]
    for name in removed:
        env.pop(name, None)
    sealed("begin.json", {"kind": "local_proof_repair_verification_not_canonical_execution", "credit": False,
        "started_at": utc(), "budget_seconds": 2400, "maximum_lake_calls": 3,
        "source_head": head, "source_tree": git("rev-parse", "HEAD^{tree}").decode().strip(),
        "protocol_freeze": FREEZE, "input_sha256": HASHES, "combined_sha256": COMBINED_SHA,
        "donor": str(DONOR), "donor_head": git("rev-parse", "HEAD", cwd=DONOR).decode().strip(),
        "preexisting_owner_products": [], "removed_environment_keys": removed,
        "environment_overrides": {k: env[k] for k in ("PATH", "ELAN_HOME", "FOUNDATION_OFFLINE", "PYTHONDONTWRITEBYTECODE", "PYTHONNOUSERSITE")}})
    steps = []
    def invoke(label, argv):
        raw = OUT / (label + ".log")
        process, code, started = None, None, utc()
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
    clone = ("import json,sys; from pathlib import Path; "
        "from ci.review_gate import cache_source_path,clone_cache; "
        "print(json.dumps(clone_cache(cache_source_path(Path(sys.argv[1])),Path(sys.argv[2])),sort_keys=True))")
    try:
        invoke("01_private_cow_clone", [sys.executable, "-B", "-c", clone, str(DONOR), str(ROOT)])
        assert not owner_products(), "Owner products present before fresh build"
        invoke("02_private_offline_verify", [sys.executable, "-I", "-S", "ci/lean_cache.py", "--repo", str(ROOT), "verify"])
        source_check()
        assert not owner_products(), "Cache verification created owner products"
        invoke("03_repaired_owner_build", [LAKE, "--rehash", "--no-cache", "build", MODULE])
        products = product_record()
        sealed("fresh_owner_products.json", products)
        with (OUT / "combined_audit.lean").open("xb") as f:
            f.write(combined)
        (OUT / "combined_audit.lean").chmod(0o444)
        invoke("04_literal_and_all_owned_audit", [LAKE, "env", "lean", "--run", str(OUT / "combined_audit.lean")])
        output = (OUT / "04_literal_and_all_owned_audit.log").read_text()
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
        sealed("result.json", {"status": "PASS", "kind": "local_proof_repair_verification_not_canonical_execution",
            "credit": False, "finished_at": utc(), "steps": steps, "source_head": head,
            "owner_sha256": HASHES[OWNER], "combined_sha256": COMBINED_SHA,
            "audited_owned_theorems": int(matches[0]), "fresh_owner_products": products})
        print("IL01_SINGLE_SUBSTITUTION_STRICT_VERIFICATION_OK required=6 canonical=false credit=false", flush=True)
    except BaseException as exc:
        sealed("failure.json", {"status": "FAIL", "credit": False, "finished_at": utc(),
            "error": repr(exc), "steps": steps, "source_head": head})
        raise

if __name__ == "__main__":
    main()

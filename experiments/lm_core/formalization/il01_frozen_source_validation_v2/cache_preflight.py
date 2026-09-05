"""Operational cache prerequisite; no owner checks or protected donor mutation."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / "cache_preflight"
DONOR = Path("/private/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-research-runs/20260904T021451Z-38bef25f-qualify-phase51-infinite-d3fcaea0/worktree")
CANON = Path("/Users/parzival/workspace/foundation-main")
PINNED = {
    "lean-toolchain": "33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8",
    "lake-manifest.json": "3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e",
}
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
OWNER_SHA = "251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e"
H = lambda b: hashlib.sha256(b).hexdigest()
utc = lambda: dt.datetime.now(dt.timezone.utc).isoformat()

def git(*args, cwd=ROOT):
    return subprocess.check_output(["git", *args], cwd=cwd).decode().strip()

def sealed(name, data):
    payload = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    with (OUT / name).open("xb") as f:
        f.write(payload); f.flush(); os.fsync(f.fileno())
    (OUT / name).chmod(0o444)
    return H(payload)

def assert_inputs():
    for root in (ROOT, DONOR, CANON):
        for path, expected in PINNED.items():
            p = root / path
            assert p.is_file() and not p.is_symlink() and H(p.read_bytes()) == expected, str(p)
    assert H((ROOT / OWNER).read_bytes()) == OWNER_SHA
    assert git("symbolic-ref", "--short", "HEAD", cwd=CANON) == "main"
    assert not git("status", "--porcelain=v1", "--untracked-files=all", cwd=CANON)

def main():
    assert not git("status", "--porcelain=v1", "--untracked-files=all")
    assert_inputs()
    assert (DONOR / ".lake").is_dir() and not (DONOR / ".lake").is_symlink()
    for root in (ROOT, CANON):
        assert not (root / ".lake").exists() and not (root / ".lake").is_symlink()
    assert shutil.disk_usage(ROOT).free >= 10 * 1024**3
    head = git("rev-parse", "HEAD")
    canon_before = git("rev-parse", "HEAD", cwd=CANON)
    OUT.mkdir(exist_ok=False)
    deadline = time.monotonic() + 1200
    sealed("begin.json", {"kind": "cache_preparation_not_owner_qualification", "credit": False,
        "started_at": utc(), "budget_seconds": 1200, "source_head": head,
        "source_tree": git("rev-parse", "HEAD^{tree}"), "canonical_before": canon_before,
        "donor_head": git("rev-parse", "HEAD", cwd=DONOR), "donor_path": str(DONOR),
        "pinned_inputs": PINNED, "owner_sha256": OWNER_SHA})
    env = dict(os.environ, PATH="/Users/parzival/.elan/bin:/opt/homebrew/bin:/usr/bin:/bin",
        ELAN_HOME="/Users/parzival/.elan", FOUNDATION_OFFLINE="1",
        PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    steps = []
    def invoke(label, argv, cwd):
        raw = OUT / (label + ".log")
        started = utc()
        process = None
        code = None
        try:
            with raw.open("xb", buffering=0) as stream:
                process = subprocess.Popen(argv, cwd=cwd, env=env, stdout=stream,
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
            row = {"label": label, "argv": argv, "cwd": str(cwd), "started_at": started,
                "finished_at": utc(), "exit_code": code, "raw_bytes": raw.stat().st_size,
                "raw_sha256": H(raw.read_bytes())}
            steps.append(row)
            sealed(label + ".json", row)
            print(json.dumps(row), flush=True)
    clone = ("import json,sys; from pathlib import Path; "
        "from ci.review_gate import cache_source_path,clone_cache; "
        "print(json.dumps(clone_cache(cache_source_path(Path(sys.argv[1])),Path(sys.argv[2])),sort_keys=True))")
    try:
        invoke("01_isolated_cow_clone", [sys.executable, "-B", "-c", clone, str(DONOR), str(ROOT)], ROOT)
        invoke("02_isolated_offline_verify", [sys.executable, "-I", "-S", "ci/lean_cache.py", "--repo", str(ROOT), "verify"], ROOT)
        assert_inputs()
        invoke("03_canonical_cow_restore", [sys.executable, "-B", "-c", clone, str(ROOT), str(CANON)], ROOT)
        invoke("04_canonical_offline_verify", [sys.executable, "-I", "-S", "ci/lean_cache.py", "--repo", str(CANON), "verify"], ROOT)
        assert_inputs()
        assert git("rev-parse", "HEAD") == head
        assert not git("diff", "HEAD")
        marker = list((ROOT / ".lake/foundation-cache").glob("foundation-lean-v1-*.json"))
        assert len(marker) == 1
        sealed("result.json", {"status": "PASS", "kind": "cache_preparation_not_owner_qualification",
            "credit": False, "finished_at": utc(), "steps": steps, "source_head": head,
            "canonical_before": canon_before, "canonical_after": git("rev-parse", "HEAD", cwd=CANON),
            "cache_receipt_sha256": H(marker[0].read_bytes()), "owner_sha256": OWNER_SHA})
        print("IL01_CACHE_PREREQUISITES_VERIFIED owner_checks=0 credit=false", flush=True)
    except BaseException as exc:
        sealed("failure.json", {"status": "FAIL", "credit": False, "finished_at": utc(),
            "error": repr(exc), "steps": steps, "source_head": head})
        raise

if __name__ == "__main__":
    main()

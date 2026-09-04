#!/usr/bin/env python3
"""One-shot IL01 static preparation; never invokes Lean or the real runner.

Authorization belongs to the native engineering Work/session/lease and its
later independent Review/terminal Decision. Runtime-shape checks below prevent
accidental manual launches; they are not a hostile-process sandbox.
"""
import base64
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import selectors
import signal
import stat
import subprocess
import sys
import time

BASE = "experiments/lm_core/formalization/il01_learning_liveness"
SELF = BASE + "/prepare_source_aperture.py"
PACKET = "program/packets/LM-CORE-RIG.json"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
LAST_SCOPE = "Foundation/Rung0_Substrate/SquareChainInfiniteVolume.lean"
COMMAND_ID = "PREPARE_IL01_SOURCE_APERTURE"
FOUNDATION_TREE = "960c426324c2e8c8c9bcbf074d962ac88ef1a4f6"

PRE_SHA = "cf0a0f12c8d34ff493b536136d2d7130a8854d98bd84033a21f8169037b0400e"
POST_SHA = "4784bcd3ec025c075a70978f40945ede2c5d29221b30aced53237c8bcd0e9c8b"
PRE_BYTES, POST_BYTES, MODE = 11280, 11347, 0o644
TEST_TIMEOUT, OUTPUT_LIMIT = 60, 65536
MARKER = b"IL01_RUNNER_FAKE_TESTS_OK tests=24"

# PROVISIONAL: these are the seven current hashes at f293603291056ab6c08da8547de1dfeaacb3c4de.
# Static review requires contract/audit correction before registration or execution.
# The author must deliberately refresh the affected pins and freeze this inventory
# after that correction; runtime discovery must never replace this closed table.
INVENTORY_FROZEN = False
INSTRUMENT_SHA256 = {
    "PREREG.md": "c23c3a696f5fa7351cf5295c699186e8bd941935f9f34ecbfbab76908e4eb5eb",
    "authoring_manifest.json": "eeeb47a944d263f29106deee21901ae743f8ec1b7fd09fbda600875d6e43514a",
    "expected_contract.lean": "d3c64e16b51bc4caa6364c87117d841951d1c622fffd1b16e042a228564cf88c",
    "run_focused.py": "d983623600924638a6f051faeba353168ecbaaf896db42a3ae11745dc2545be2",
    "check.sh": "2df0e653a5914c152a5ffaa64c7dab8fb96fcd85bb902791ed60c8b9379bcb6c",
    "axiom_audit.lean": "9d1395c06f6fb1b1e4420364dd780e1f070d995a6a87782485199393efa10057",
    "test_runner.py": "926c15e2f4a5eafcb8a4667ee5df00a2f84483ca6d540863a281d54c1fb8e032",
}
CONTROL_SHA256 = {
    "Foundation.lean": "a4b0b1c7724ff8b061313d71d1af63bb5c618e4bd690ed49ce4cb3ee9be0cf1f",
    "lakefile.toml": "ff6573c055fa8a05797f7026cc829ce9c8fd22b57d3cd315bd7c3c6d5eb88b22",
    "lake-manifest.json": "3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e",
    "lean-toolchain": "33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8",
    "AXIOM_ALLOWLIST.txt": "40c1d234aac99f6bb05ae5ff60a03fe10f06c1c406e38d3840b1361dd5f00cbd",
}
PACKET_KEYS = {
    "$schema", "artifacts", "claim_ids", "history", "id", "lane",
    "next_action", "objective", "prerequisites", "priority", "roles",
    "stage", "success_criteria", "title", "work_kind", "write_scope",
}
ABSENT = (
    OWNER, BASE + "/attempt", BASE + "/.attempt-start.sha256",
    BASE + "/.runner.lock",
)
DIR_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False,
                       allow_nan=False) + "\n").encode("utf-8")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def bad_constant(value):
    raise ValueError("nonfinite JSON constant: " + value)


def parse_json(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs,
                      parse_constant=bad_constant)


def signature(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink,
            info.st_size, info.st_mtime_ns, info.st_ctime_ns)


@contextmanager
def parent_fd(root_fd, relative):
    parts = relative.split("/")
    require(parts and all(p not in ("", ".", "..") for p in parts),
            "unsafe relative path")
    fd = os.dup(root_fd)
    try:
        for part in parts[:-1]:
            next_fd = os.open(part, DIR_FLAGS, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        yield fd, parts[-1]
    finally:
        os.close(fd)


def regular(root_fd, relative, mode=MODE, stable_name=True):
    with parent_fd(root_fd, relative) as (directory, name):
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                     dir_fd=directory)
        try:
            before = os.fstat(fd)
            require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1,
                    "not a regular single-link file: " + relative)
            require(mode is None or stat.S_IMODE(before.st_mode) == mode,
                    "unexpected mode: " + relative)
            require(before.st_size <= 2 * 1024 * 1024,
                    "oversized input: " + relative)
            chunks, size = [], 0
            while True:
                chunk = os.read(fd, 65536)
                if not chunk:
                    break
                chunks.append(chunk)
                size += len(chunk)
                require(size <= 2 * 1024 * 1024, "input grew: " + relative)
            require(signature(before) == signature(os.fstat(fd)),
                    "file changed during read: " + relative)
            if stable_name:
                current = os.stat(name, dir_fd=directory, follow_symlinks=False)
                require(signature(before) == signature(current),
                        "path replaced during read: " + relative)
            return b"".join(chunks), signature(before)
        finally:
            os.close(fd)


def absent(root_fd, relative):
    with parent_fd(root_fd, relative) as (directory, name):
        try:
            os.stat(name, dir_fd=directory, follow_symlinks=False)
        except FileNotFoundError:
            return
        raise RuntimeError("must remain absent: " + relative)


def git(root, *args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-c", "core.fsmonitor=false",
         "-c", "core.untrackedCache=false", *args],
        cwd=root, stderr=subprocess.PIPE,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
        timeout=15,
    )


def fake_tests(root, receipt):
    argv = [sys.executable, "-P", "-B", "-S",
            str(root / BASE / "test_runner.py")]
    record = {"argv": argv, "launch_attempts": 1, "timeout_seconds": TEST_TIMEOUT}
    receipt["fake_qualification"] = record
    buffers = {"stdout": bytearray(), "stderr": bytearray()}
    process = None
    selector = selectors.DefaultSelector()
    try:
        process = subprocess.Popen(
            argv, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            start_new_session=True,
        )
        selector.register(process.stdout, selectors.EVENT_READ, "stdout")
        selector.register(process.stderr, selectors.EVENT_READ, "stderr")
        deadline = time.monotonic() + TEST_TIMEOUT
        while selector.get_map():
            remaining = deadline - time.monotonic()
            require(remaining > 0, "fake qualification timed out")
            for key, _ in selector.select(min(remaining, 0.2)):
                chunk = os.read(key.fd, 65536)
                if not chunk:
                    selector.unregister(key.fileobj)
                    continue
                buffer = buffers[key.data]
                require(len(buffer) + len(chunk) <= OUTPUT_LIMIT,
                        "fake qualification output exceeded cap")
                buffer.extend(chunk)
        remaining = deadline - time.monotonic()
        require(remaining > 0, "fake qualification timed out")
        record["exit_code"] = process.wait(timeout=remaining)
        require(record["exit_code"] == 0, "fake qualification failed")
        lines = bytes(buffers["stdout"]).splitlines()
        require(lines and lines[-1] == MARKER and lines.count(MARKER) == 1,
                "missing or duplicate exact 24-test success marker")
    except BaseException:
        if process is not None:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
        raise
    finally:
        selector.close()
        if process is not None:
            process.stdout.close()
            process.stderr.close()
        for name, value in buffers.items():
            raw = bytes(value)
            record[name] = {
                "bytes": len(raw), "sha256": sha(raw),
                "base64": base64.b64encode(raw).decode("ascii"),
            }


def execute(receipt):
    require(sys.argv[1:] == ["--apply"], "only --apply is accepted")
    require(INVENTORY_FROZEN, "seven-instrument inventory remains provisional")
    require(sys.flags.safe_path and sys.flags.dont_write_bytecode
            and sys.flags.no_site, "launch with -P -B -S")
    root = Path.cwd()
    require(Path(__file__).absolute() == root / SELF, "wrong script/cwd")
    require(Path(git(root, "rev-parse", "--show-toplevel").decode().strip())
            .resolve() == root, "cwd is not repository root")
    require(git(root, "rev-parse", "--show-object-format").strip() == b"sha1",
            "unexpected Git object format")
    head = git(root, "rev-parse", "HEAD").decode().strip()
    branch = git(root, "branch", "--show-current").decode().strip()
    require(re.fullmatch(r"codex/run-[0-9a-f]{8}-[0-9]{8}t[0-9]{6}z-[0-9a-f]{8}",
                         branch), "not a native isolated run branch")
    git_dir = Path(git(root, "rev-parse", "--absolute-git-dir").decode().strip())
    common = Path(git(root, "rev-parse", "--git-common-dir").decode().strip())
    require(git_dir.resolve() != (root / common).resolve(),
            "a linked isolated worktree is required")

    # Native state exists before launch, initially "preparing"; its replacement
    # with "running" is allowed. This is an accidental-launch guard only.
    run_tmp = Path(os.environ.get("TMPDIR", ""))
    require(run_tmp.is_absolute() and run_tmp.name == "tmp",
            "missing native run TMPDIR")
    run_dir = run_tmp.parent
    require(os.environ.get("HOME") == str(run_dir / "home"),
            "missing native run HOME")
    run_fd = os.open(run_dir, DIR_FLAGS)
    try:
        state_raw, _ = regular(run_fd, "state.json", mode=None, stable_name=False)
    finally:
        os.close(run_fd)
    state = parse_json(state_raw)
    require(isinstance(state, dict)
            and state.get("stage") in ("preparing", "running")
            and state.get("authority_commit") == head
            and state.get("branch") == branch
            and state.get("command_id") == COMMAND_ID
            and state.get("run_id") == run_dir.name
            and re.fullmatch(r"lmw2-[0-9a-f]{32}", state.get("work_id", ""))
            and Path(state.get("worktree", "")).resolve() == root
            and root.name == "worktree"
            and root.parent.name == state["run_id"]
            and root.parent.parent.name == "foundation-research-runs",
            "native run metadata mismatch")
    receipt.update(authority_commit=head, work_id=state["work_id"],
                   command_id=COMMAND_ID, foundation_tree=FOUNDATION_TREE)

    pins = {BASE + "/" + name: digest
            for name, digest in INSTRUMENT_SHA256.items()}
    pins.update(CONTROL_SHA256)
    # HEAD-bound support avoids a circular self-hash/manifest hash.
    required = set(pins) | {PACKET, SELF, BASE + "/preparation_manifest.json"}
    rows = {}
    for entry in git(root, "ls-tree", "-rz", head, "--",
                     "Foundation", *sorted(required)).split(b"\0"):
        if not entry:
            continue
        header, path_raw = entry.split(b"\t", 1)
        mode, kind, oid = header.split()
        path = path_raw.decode("utf-8")
        require(mode == b"100644" and kind == b"blob",
                "unexpected tracked type/mode: " + path)
        require(path not in rows, "duplicate tree path")
        rows[path] = oid.decode("ascii")
    require(required <= rows.keys(), "missing committed instrument/support file")

    root_fd = os.open(root, DIR_FLAGS)
    try:
        def snapshot(packet_sha, expected_status):
            require(git(root, "rev-parse", "HEAD").decode().strip() == head,
                    "HEAD drift")
            require(git(root, "rev-parse", "HEAD:Foundation").decode().strip()
                    == FOUNDATION_TREE, "Foundation tree drift")
            require(git(root, "status", "--porcelain=v1", "-z",
                        "--untracked-files=all") == expected_status,
                    "unexpected worktree/index changes")
            require(not git(root, "status", "--porcelain=v1", "-z",
                            "--untracked-files=all", "--ignored=matching",
                            "--", "Foundation"),
                    "Foundation worktree contains changes or extra files")
            for path in ABSENT:
                absent(root_fd, path)
            result, identities, packet_raw = {}, set(), None
            for path, oid in rows.items():
                raw, sig = regular(root_fd, path)
                require(sig[:2] not in identities, "file alias: " + path)
                identities.add(sig[:2])
                digest = sha(raw)
                if path == PACKET:
                    require(digest == packet_sha, "packet hash drift")
                    packet_raw = raw
                else:
                    blob = b"blob " + str(len(raw)).encode() + b"\0" + raw
                    require(hashlib.sha1(blob).hexdigest() == oid,
                            "working blob differs from HEAD: " + path)
                    if path in pins:
                        require(digest == pins[path], "pinned hash drift: " + path)
                result[path] = (digest, sig)
            return result, packet_raw

        before, raw = snapshot(PRE_SHA, b"")
        require(len(raw) == PRE_BYTES, "packet preimage length mismatch")
        packet = parse_json(raw)
        require(isinstance(packet, dict) and set(packet) == PACKET_KEYS,
                "unexpected packet fields")
        require(packet["id"] == "LM-CORE-RIG" and canonical(packet) == raw,
                "wrong packet or noncanonical preimage")
        scope = packet["write_scope"]
        require(isinstance(scope, list)
                and all(isinstance(p, str) for p in scope)
                and len(scope) == 114 and len(set(scope)) == 114
                and scope[-1] == LAST_SCOPE, "unexpected scope prefix")
        require(not any(p == "*" or OWNER == p
                        or OWNER.startswith(p.rstrip("/") + "/") for p in scope),
                "owner aperture already granted")
        post = dict(packet)
        post["write_scope"] = scope + [OWNER]
        post_raw = canonical(post)
        require(len(post_raw) == POST_BYTES and sha(post_raw) == POST_SHA,
                "postimage differs from exact single-append contract")
        require({k: v for k, v in post.items() if k != "write_scope"}
                == {k: v for k, v in packet.items() if k != "write_scope"},
                "non-scope field changed")

        fake_tests(root, receipt)  # Exactly one fake-only invocation.
        after_tests, _ = snapshot(PRE_SHA, b"")
        require(after_tests == before, "inputs changed during fake qualification")

        with parent_fd(root_fd, PACKET) as (directory, name):
            temporary = ".il01-aperture-" + secrets.token_hex(16) + ".tmp"
            temp_identity = None
            try:
                fd = os.open(
                    temporary,
                    os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                    0o600, dir_fd=directory,
                )
                temp_identity = signature(os.fstat(fd))[:2]
                with os.fdopen(fd, "wb") as stream:
                    os.fchmod(stream.fileno(), MODE)
                    stream.write(post_raw)
                    stream.flush()
                    os.fsync(stream.fileno())
                current_raw, current_sig = regular(root_fd, PACKET)
                require(current_raw == raw and current_sig == before[PACKET][1],
                        "packet changed before atomic replacement")
                for path in ABSENT:
                    absent(root_fd, path)
                require(git(root, "rev-parse", "HEAD").decode().strip() == head,
                        "HEAD changed before replacement")
                os.replace(temporary, name, src_dir_fd=directory,
                           dst_dir_fd=directory)
                receipt["packet_replaced"] = True
                temporary = None
                os.fsync(directory)
            finally:
                if temporary is not None and temp_identity is not None:
                    try:
                        info = os.stat(temporary, dir_fd=directory,
                                       follow_symlinks=False)
                    except FileNotFoundError:
                        pass
                    else:
                        require(signature(info)[:2] == temp_identity,
                                "temporary path changed; refusing cleanup")
                        os.unlink(temporary, dir_fd=directory)

        after, final_raw = snapshot(
            POST_SHA, (" M " + PACKET + "\0").encode("utf-8"))
        require(final_raw == post_raw, "packet postimage mismatch")
        require({p: r for p, r in after.items() if p != PACKET}
                == {p: r for p, r in before.items() if p != PACKET},
                "non-packet input changed")
        receipt.update(
            packet={
                "path": PACKET, "pre_sha256": PRE_SHA, "post_sha256": POST_SHA,
                "pre_bytes": PRE_BYTES, "post_bytes": POST_BYTES,
                "pre_mode": "0644", "post_mode": "0644",
                "scope_before": 114, "scope_after": 115, "appended": OWNER,
            },
            instruments={
                name: {"sha256": digest, "mode": "0644"}
                for name, digest in INSTRUMENT_SHA256.items()
            },
            controls=CONTROL_SHA256,
            owner_absent=True,
            real_attempt_artifacts_absent=True,
            real_budget_begin=False,
            real_compiler_invocations=0,
        )
    finally:
        os.close(root_fd)


if __name__ == "__main__":
    receipt = {
        "schema_version": 1,
        "kind": "il01_static_preparation",
        "packet_replaced": False,
        "scientific_credit": False,
        "formal_acceptance": False,
    }
    try:
        execute(receipt)
        receipt["status"] = "passed"
        exit_code = 0
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error"] = (type(error).__name__ + ": " + str(error))[:2000]
        exit_code = 1
    print(json.dumps(receipt, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True, allow_nan=False), flush=True)
    raise SystemExit(exit_code)

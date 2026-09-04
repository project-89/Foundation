#!/usr/bin/env python3
"""One prospective IL-01 attempt; fixed Lake calls and local custody receipts.

No mode starts a proof automatically. After the separate launch authorities,
run `begin` immediately BEFORE the first owner-source edit. `check` costs two
individual Lake calls (build, then combined literal-contract/axiom audit).
Local read-only files and seals detect accidental rewriting, not a hostile host.
"""
import argparse
from contextlib import contextmanager
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import threading
import time

ROOT = Path(__file__).resolve().parents[4]
RELATIVE_BASE = "experiments/lm_core/formalization/il01_learning_liveness"
OWNER = "Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean"
MODULE = "Foundation.Rung0_Substrate.SquareChainLearningLiveness"
FOUNDATION_TREE = "960c426324c2e8c8c9bcbf074d962ac88ef1a4f6"
BUDGET_SECONDS = 120 * 60
MAX_INVOCATIONS = 72
MODES = ("begin", "build", "audit", "check")
INSTRUMENTS = tuple(f"{RELATIVE_BASE}/{name}" for name in (
    "PREREG.md", "authoring_manifest.json", "expected_contract.lean",
    "preparation_manifest.json", "prepare_source_aperture.py",
    "run_focused.py", "check.sh", "axiom_audit.lean", "test_runner.py"))
HYPOTHESES = tuple(f"experiments/lm_core/hypotheses/LMHYP-{n}.json"
                   for n in ("0039", "0040"))
CONTROL_SHA256 = {
    "Foundation.lean": "a4b0b1c7724ff8b061313d71d1af63bb5c618e4bd690ed49ce4cb3ee9be0cf1f",
    "lakefile.toml": "ff6573c055fa8a05797f7026cc829ce9c8fd22b57d3cd315bd7c3c6d5eb88b22",
    "lake-manifest.json": "3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e",
    "lean-toolchain": "33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8",
    "AXIOM_ALLOWLIST.txt": "40c1d234aac99f6bb05ae5ff60a03fe10f06c1c406e38d3840b1361dd5f00cbd",
}


class Rejected(RuntimeError):
    """Fail closed before a call, or preserve failure after a charged call."""


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def regular_bytes(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise Rejected(f"Not a regular file: {path}")
    return path.read_bytes()


def exclusive_write(path, data, mode=0o444):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    with os.fdopen(fd, "wb") as output:
        output.write(data)
        output.flush()
        os.fsync(output.fileno())


def seal(path, value):
    data = canonical(value)
    exclusive_write(path, data)
    exclusive_write(path.with_suffix(".sha256"), (sha256(data) + "\n").encode())


def unseal(path):
    data = regular_bytes(path)
    digest_path = path.with_suffix(".sha256")
    digest = regular_bytes(digest_path).decode().strip()
    if path.stat().st_mode & 0o222 or digest_path.stat().st_mode & 0o222:
        raise Rejected(f"Rewritten writable receipt: {path}")
    if digest != sha256(data):
        raise Rejected(f"Receipt seal mismatch: {path}")
    value = json.loads(data)
    if canonical(value) != data:
        raise Rejected(f"Noncanonical receipt: {path}")
    return value, digest


class Runner:
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.base = self.root / RELATIVE_BASE
        self.attempt = self.base / "attempt"
        self.start_anchor = self.base / ".attempt-start.sha256"

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root)

    def head(self):
        return self.git("rev-parse", "HEAD").decode().strip()

    @contextmanager
    def locked(self):
        path = self.base / ".runner.lock"
        fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise Rejected("Runner lock is not a regular file")
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise Rejected("Concurrent IL-01 runner call") from exc
            yield
        finally:
            os.close(fd)

    def inherited(self):
        """Validate every inherited blob, not just the four Phase51 modules."""
        hashes = {}
        for entry in self.git("ls-tree", "-r", "-z", FOUNDATION_TREE).split(b"\0"):
            if not entry:
                continue
            metadata, name = entry.split(b"\t", 1)
            mode, kind, expected = metadata.split()
            if kind != b"blob" or mode not in (b"100644", b"100755"):
                raise Rejected("Unsupported inherited tree entry")
            relative = "Foundation/" + name.decode()
            data = regular_bytes(self.root / relative)
            blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            if blob != expected.decode():
                raise Rejected(f"Inherited source drift: {relative}")
            hashes[relative] = sha256(data)
        actual = {str(p.relative_to(self.root)) for p in (self.root / "Foundation").rglob("*")
                  if p.is_file() or p.is_symlink()}
        if actual - {OWNER} != set(hashes):
            raise Rejected("Inherited Foundation inventory drift")
        for relative, expected in CONTROL_SHA256.items():
            digest = sha256(regular_bytes(self.root / relative))
            if digest != expected:
                raise Rejected(f"Read-only control drift: {relative}")
            hashes[relative] = digest
        return hashes

    def frozen_inputs(self):
        return {p: sha256(regular_bytes(self.root / p)) for p in INSTRUMENTS + HYPOTHESES}

    def begin(self):
        if (self.attempt.exists() or self.attempt.is_symlink()
                or self.start_anchor.exists() or self.start_anchor.is_symlink()):
            raise Rejected("Attempt already exists; no second begin or reset")
        if (self.root / OWNER).exists() or (self.root / OWNER).is_symlink():
            raise Rejected("Begin must precede the first owner-source edit")
        head = self.head()
        inherited = self.inherited()
        inputs = self.frozen_inputs()
        for relative, digest in inputs.items():
            if sha256(self.git("show", f"{head}:{relative}")) != digest:
                raise Rejected(f"Uncommitted instrument/hypothesis: {relative}")
        if self.head() != head:
            raise Rejected("HEAD changed during begin validation")
        # Timestamp precedes creation of the immutable record; preparation time
        # above is not proof work. A partial begin is never silently repaired.
        wall = time.time_ns()
        monotonic = time.monotonic_ns()
        record = {
            "schema_version": 1, "status": "begun", "start_utc": utc(),
            "start_wall_ns": wall, "start_monotonic_ns": monotonic,
            "deadline_wall_ns": wall + int(BUDGET_SECONDS * 1_000_000_000),
            "deadline_monotonic_ns": monotonic + int(BUDGET_SECONDS * 1_000_000_000),
            "budget_seconds": BUDGET_SECONDS, "max_invocations": MAX_INVOCATIONS,
            "input_head": head, "inherited_foundation_tree": FOUNDATION_TREE,
            "sole_owner": OWNER, "owner_absent_at_begin": True,
            "inherited_sha256": inherited, "frozen_input_sha256": inputs,
        }
        self.attempt.mkdir()
        seal(self.attempt / "begin.json", record)
        exclusive_write(self.start_anchor, (sha256(canonical(record)) + "\n").encode())
        print("IL01_ATTEMPT_BEGUN deadline=" + str(record["deadline_wall_ns"]), flush=True)
        return 0

    def load_begin(self):
        if not self.attempt.is_dir() or self.attempt.is_symlink():
            raise Rejected("Missing immutable attempt begin")
        record, digest = unseal(self.attempt / "begin.json")
        if (regular_bytes(self.start_anchor).decode().strip() != digest
                or self.start_anchor.stat().st_mode & 0o222):
            raise Rejected("Immutable start anchor mismatch")
        duration = int(BUDGET_SECONDS * 1_000_000_000)
        if (record["schema_version"] != 1 or record["status"] != "begun"
                or record["budget_seconds"] != BUDGET_SECONDS
                or record["max_invocations"] != MAX_INVOCATIONS
                or record["sole_owner"] != OWNER or not record["owner_absent_at_begin"]
                or record["inherited_foundation_tree"] != FOUNDATION_TREE
                or record["deadline_wall_ns"] != record["start_wall_ns"] + duration
                or record["deadline_monotonic_ns"] != record["start_monotonic_ns"] + duration):
            raise Rejected("Immutable attempt contract mismatch")
        return record, digest

    def remaining(self, begin):
        wall, monotonic = time.time_ns(), time.monotonic_ns()
        if monotonic < begin["start_monotonic_ns"] or wall < begin["start_wall_ns"]:
            raise Rejected("Clock moved behind immutable start")
        return min(begin["deadline_wall_ns"] - wall,
                   begin["deadline_monotonic_ns"] - monotonic) / 1_000_000_000

    def used(self, begin_digest):
        runs = self.attempt / "invocations"
        if not runs.exists():
            return 0
        if not runs.is_dir() or runs.is_symlink():
            raise Rejected("Invalid invocation inventory")
        folders = sorted(runs.iterdir())
        for number, folder in enumerate(folders, 1):
            if folder.name != f"{number:03d}" or not folder.is_dir() or folder.is_symlink():
                raise Rejected("Noncontiguous invocation inventory")
            record, _ = unseal(folder / "record.json")
            if (record["invocation_number"] != number or record["invocation_cost"] != 1
                    or record["begin_sha256"] != begin_digest
                    or record["mode"] not in ("build", "audit")
                    or record["status"] not in ("finished", "timed_out", "input_drift", "spawn_failed", "io_failed")):
                raise Rejected("Rewritten or unfinished invocation record")
            if (sha256(regular_bytes(folder / "raw.log")) != record["raw_output_sha256"]
                    or sha256(regular_bytes(folder / "source" / OWNER)) != record["input_sha256"][OWNER]):
                raise Rejected("Invocation output/source snapshot drift")
            if record["mode"] == "audit":
                if sha256(regular_bytes(folder / "combined_audit.lean")) != record["audit_artifact"]["combined_audit_sha256"]:
                    raise Rejected("Retained audit artifact drift")
        return len(folders)

    def inputs(self, begin):
        inherited, frozen = self.inherited(), self.frozen_inputs()
        if inherited != begin["inherited_sha256"] or frozen != begin["frozen_input_sha256"]:
            raise Rejected("Frozen source/instrument/hypothesis drift")
        owner = regular_bytes(self.root / OWNER)
        hashes = {**inherited, **frozen, OWNER: sha256(owner)}
        return hashes, owner

    def stamps(self, hashes, extra=()):
        paths = [self.root / p for p in hashes]
        paths += [self.attempt / "begin.json", self.attempt / "begin.sha256", self.start_anchor, *extra]
        result = {}
        for path in paths:
            s = path.lstat()
            if not stat.S_ISREG(s.st_mode):
                raise Rejected(f"Input is no longer regular: {path}")
            result[str(path)] = (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns,
                                 s.st_ctime_ns, s.st_mode)
        # Directory stamps catch added or removed inherited source paths.
        for path in [self.root / "Foundation", *(self.root / "Foundation").rglob("*")]:
            if path.is_dir():
                s = path.lstat()
                result[str(path)] = (s.st_dev, s.st_ino, s.st_mtime_ns, s.st_ctime_ns)
        return result

    def command(self, mode, folder):
        prefix = ["lake", "-f", "lakefile.toml", "-R", "--rehash", "--no-cache"]
        if mode == "build":
            return prefix + ["build", MODULE]
        if mode == "audit":
            return prefix + ["env", "lean", "--run",
                             str((folder / "combined_audit.lean").relative_to(self.root))]
        raise Rejected("Invalid fixed command mode")

    def invoke(self, mode, begin, digest, expected_inputs=None):
        used = self.used(digest)
        if used >= MAX_INVOCATIONS or self.remaining(begin) <= 0:
            raise Rejected(f"Authoring budget exhausted: used={used}")
        hashes, source = self.inputs(begin)
        head = self.head()
        if expected_inputs is not None and (hashes, head) != expected_inputs:
            raise Rejected("Inputs changed between final-check children")
        # Recheck the immutable record even for the second child of check.
        if self.load_begin() != (begin, digest):
            raise Rejected("Begin changed before invocation")
        runs = self.attempt / "invocations"
        runs.mkdir(exist_ok=True)
        folder = runs / f"{used + 1:03d}"
        folder.mkdir()
        snapshot = folder / "source" / OWNER
        snapshot.parent.mkdir(parents=True)
        exclusive_write(snapshot, source)
        artifact = {}
        watched_artifacts = [snapshot]
        if mode == "audit":
            audit = regular_bytes(self.base / "axiom_audit.lean")
            contract = regular_bytes(self.base / "expected_contract.lean")
            combined = audit + b"\n" + contract
            target = folder / "combined_audit.lean"
            exclusive_write(target, combined)
            watched_artifacts.append(target)
            artifact = {"axiom_audit_sha256": sha256(audit),
                        "expected_contract_sha256": sha256(contract),
                        "combined_audit_sha256": sha256(combined)}
        argv = self.command(mode, folder)
        record = {
            "schema_version": 1, "invocation_number": used + 1, "invocation_cost": 1,
            "mode": mode, "argv": argv, "cwd": str(self.root), "begin_sha256": digest,
            "original_start_utc": begin["start_utc"], "original_deadline_wall_ns": begin["deadline_wall_ns"],
            "start_utc": utc(), "input_head": head, "input_sha256": hashes,
            "audit_artifact": artifact, "status": "running",
        }
        # Preserve a crash as an unfinished, already charged call; never reuse it.
        exclusive_write(folder / "running.json", canonical(record))
        baseline_stamps = self.stamps(hashes, watched_artifacts)
        state = {"reason": None}
        stop = threading.Event()
        started = time.monotonic()
        process = None
        watcher = None
        child_code = None

        def kill(reason):
            if state["reason"] is None:
                state["reason"] = reason
            if process is not None:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass

        def watch():
            while not stop.wait(0.02):
                try:
                    if self.remaining(begin) <= 0:
                        kill("timed_out")
                        return
                    if self.stamps(hashes, watched_artifacts) != baseline_stamps:
                        kill("input_drift")
                        return
                except (OSError, Rejected):
                    kill("input_drift")
                    return

        try:
            with (folder / "raw.log").open("xb") as output:
                if self.remaining(begin) <= 0:
                    state["reason"] = "timed_out"
                elif self.stamps(hashes, watched_artifacts) != baseline_stamps:
                    state["reason"] = "input_drift"
                else:
                    print(f"IL01_INVOCATION {used + 1} cost=1 mode={mode} argv={argv}", flush=True)
                    try:
                        process = subprocess.Popen(argv, cwd=self.root, stdout=subprocess.PIPE,
                                                   stderr=subprocess.STDOUT, start_new_session=True)
                    except OSError as exc:
                        state["reason"] = "spawn_failed"
                        record["spawn_error"] = repr(exc)
                    if process is not None:
                        watcher = threading.Thread(target=watch, daemon=True)
                        watcher.start()
                        assert process.stdout is not None
                        for chunk in iter(lambda: process.stdout.read1(65536), b""):
                            output.write(chunk)
                            output.flush()
                            sys.stdout.buffer.write(chunk)
                            sys.stdout.buffer.flush()
                        child_code = process.wait()
        except OSError as exc:
            # A failed raw-log write/flush/close or forwarded stdout is NOT a
            # spawn failure. Kill the entire started group even if its parent
            # has already exited; descendants must not survive lost custody.
            state["reason"] = "io_failed"
            record["io_error"] = repr(exc)
            kill("io_failed")
        except BaseException:
            kill("io_failed")
            raise
        finally:
            # Reap before disabling the watchdog. Any exception before a normal
            # wait remains an unfinished charged call if receipt storage fails.
            if process is not None:
                if child_code is None:
                    kill("io_failed")
                child_code = process.wait()
                try:
                    process.stdout.close()
                except OSError as exc:
                    state["reason"] = "io_failed"
                    record["io_error"] = repr(exc)
                    kill("io_failed")
            stop.set()
            if watcher is not None:
                watcher.join()
        try:
            if self.remaining(begin) <= 0 and state["reason"] != "io_failed":
                state["reason"] = "timed_out"
            if (self.inputs(begin)[0] != hashes or self.head() != head
                    or self.load_begin() != (begin, digest)
                    or self.stamps(hashes, watched_artifacts) != baseline_stamps):
                if state["reason"] != "io_failed":
                    state["reason"] = "input_drift"
        except (OSError, ValueError, Rejected, subprocess.CalledProcessError):
            if state["reason"] != "io_failed":
                state["reason"] = "input_drift"
        # Post-call validation itself is inside the same original deadline.
        if self.remaining(begin) <= 0 and state["reason"] not in ("input_drift", "io_failed"):
            state["reason"] = "timed_out"
        status = state["reason"] or "finished"
        code = {"timed_out": 124, "input_drift": 125, "io_failed": 126, "spawn_failed": 127}.get(status, child_code)
        if code is None:
            code = 125
        try:
            try:
                print(f"IL01_INVOCATION_END {used + 1} status={status} exit={code} used={used + 1}", flush=True)
            except OSError as exc:
                status, code = "io_failed", 126
                record["io_error"] = repr(exc)
                kill("io_failed")
            record.update(status=status, end_utc=utc(), elapsed_seconds=time.monotonic() - started,
                          child_exit_code=child_code, exit_code=code,
                          raw_output_sha256=sha256(regular_bytes(folder / "raw.log")))
            os.chmod(folder / "raw.log", 0o444)
            seal(folder / "record.json", record)
        except BaseException:
            # Best effort only: an ENOSPC receipt failure leaves running.json
            # without a sealed final record, which used() refuses to reuse.
            kill("io_failed")
            if process is not None:
                process.wait()
            raise
        return code

    def run(self, mode):
        if mode not in MODES:
            raise Rejected("Unknown fixed mode")
        with self.locked():
            if mode == "begin":
                return self.begin()
            begin, digest = self.load_begin()
            cost = 2 if mode == "check" else 1
            used = self.used(digest)
            if used + cost > MAX_INVOCATIONS or self.remaining(begin) <= 0:
                raise Rejected(f"Authoring budget exhausted: used={used} needed={cost}")
            if mode != "check":
                return self.invoke(mode, begin, digest)
            fixed_inputs = (self.inputs(begin)[0], self.head())
            code = self.invoke("build", begin, digest, fixed_inputs)
            if code:
                return code
            return self.invoke("audit", begin, digest, fixed_inputs)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    args = parser.parse_args(argv)
    try:
        return Runner().run(args.mode)
    except (OSError, ValueError, KeyError, Rejected, subprocess.CalledProcessError) as exc:
        print(f"IL01_REJECTED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

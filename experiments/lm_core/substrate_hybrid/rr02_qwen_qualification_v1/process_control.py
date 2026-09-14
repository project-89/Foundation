"""RR01-local supervision of trusted, cooperative child process groups.

Quiescence means a reaped leader and two separated complete ps censuses with
no group members (including zombies). It is not hostile-process containment.
No killpg(0) probes; termination EPERM is always an error.
"""
import errno
import json
import os
from pathlib import Path
import re
import selectors
import shutil
import signal
import subprocess
import sys
import time

FREE_BYTES = 20 * 1024**3
RSS_BYTES = 32 * 1024**3
STREAM_BYTES = 16 * 1024**2
CLEANUP_SECONDS = 10
ABSENCE_GAP = 0.1


def parse_census(raw, self_pid=None):
    self_pid = os.getpid() if self_pid is None else self_pid
    rows = []
    for line in raw.splitlines():
        fields = line.split()
        if (len(fields) != 5 or not all(fields[i].isdecimal() for i in (0, 1, 3))
                or not re.fullmatch(r"-?[0-9]+", fields[2])):
            raise ValueError(f"malformed process census row: {line!r}")
        pid, pgid, uid, rss = map(int, fields[:4])
        if not -(2**31) <= uid <= 2**32 - 1:
            raise ValueError(f"out-of-range process UID: {line!r}")
        uid &= 0xffffffff  # macOS ps can print a uint32 uid_t as signed int32.
        if pid <= 0:
            raise ValueError(f"malformed process census identity: {line!r}")
        # Darwin ps has a '?' primary-state fallback, optionally followed by
        # flags. Retain this row as present; unknown state is never absence.
        if not re.fullmatch(r"(?:[A-Za-z+<>=-]+|\?[A-Za-z+<>=-]*)", fields[4]):
            raise ValueError(f"malformed process census state: {line!r}")
        rows.append((pid, pgid, uid, rss, fields[4]))
    if (not rows or len({r[0] for r in rows}) != len(rows)
            or sum(r[0] == self_pid for r in rows) != 1):
        raise ValueError("empty, duplicate, or incomplete process census")
    return rows


def census(timeout=2):
    # Fixed local ps, bounded duration and accepted payload; never arbitrary
    # user commands. A missing/failed/truncated census cannot certify absence.
    result = subprocess.run(["/bin/ps", "-axo", "pid=,pgid=,uid=,rss=,stat="],
                            capture_output=True, timeout=timeout, check=True)
    if result.stderr or len(result.stdout) > 8 * 1024**2:
        raise ValueError("ambiguous or oversized process census")
    return parse_census(result.stdout.decode("ascii", errors="strict"))


def members(rows, pgid, uid):
    selected = [row for row in rows if row[1] == pgid]
    if any(row[2] != uid for row in selected):
        raise PermissionError("ambiguous ownership in captured child group")
    return selected


def finish_group(process, *, terminate, snapshot=census, signal_group=os.killpg):
    """Observe quiescence; on failure terminate only the captured owned group.

    Complete snapshots are evidence about cooperative groups, not a proof that
    descendants cannot escape by changing session/group. ESRCH is a signal race,
    not success: two subsequent validated empty snapshots are still required.
    """
    pgid, uid = process.pid, os.getuid()
    until = time.monotonic() + CLEANUP_SECONDS
    first_absent = None
    term_at = None
    killed = False
    snapshots = 0
    while True:
        left = until - time.monotonic()
        if left <= 0:
            raise TimeoutError("captured child group did not quiesce within cleanup budget")
        code = process.poll()  # reaps the direct child on POSIX
        rows = snapshot(timeout=min(2, left))
        live = members(rows, pgid, uid)
        now = time.monotonic()
        if not live and code is not None:
            snapshots += 1
            if first_absent is None:
                first_absent = now
            elif now - first_absent >= ABSENCE_GAP:
                process.wait(timeout=max(0.001, until - now))
                result = {"pgid": pgid, "leader_returncode": code,
                          "empty_censuses": snapshots, "separation_seconds": now - first_absent,
                          "term_sent": term_at is not None, "kill_sent": killed,
                          "invariant": "reaped leader plus two separated complete empty group censuses"}
                print(json.dumps({"rr01_group_quiescence": result}, sort_keys=True), flush=True)
                return result
        else:
            first_absent, snapshots = None, 0
            if not terminate:
                raise RuntimeError("child command exited without cooperative group quiescence")
            if live and (term_at is None or (not killed and now - term_at >= 1)):
                sig = signal.SIGTERM if term_at is None else signal.SIGKILL
                try:
                    signal_group(pgid, sig)
                except OSError as error:
                    if error.errno != errno.ESRCH:
                        raise  # Especially EPERM: never convert it to absence.
                if sig == signal.SIGTERM:
                    term_at = now
                else:
                    killed = True
        time.sleep(min(ABSENCE_GAP, max(0, until - time.monotonic())))


class Budget:
    def __init__(self, seconds=1800, stream_bytes=STREAM_BYTES):
        self.started = time.monotonic()
        self.deadline = self.started + seconds
        self.next_poll = self.next_report = 0
        self.phase = "preflight"
        self.peak_observed_rss = 0
        self.stream_bytes = {"stdout": 0, "stderr": 0}
        self.stream_limit = stream_bytes

    def check(self, pgid=None):
        now = time.monotonic()
        if now >= self.deadline:
            raise TimeoutError("shared command deadline; no automatic retry")
        if now < self.next_poll:
            return
        self.next_poll = now + 0.25
        free = shutil.disk_usage(Path.cwd()).free
        if free < FREE_BYTES:
            raise RuntimeError(f"free disk floor: {free} < {FREE_BYTES}")
        rows = census(timeout=min(2, self.deadline - now))
        group_rows = members(rows, pgid, os.getuid()) if pgid is not None else []
        resident = 1024 * sum(row[3] for row in rows if row[0] == os.getpid())
        resident += 1024 * sum(row[3] for row in group_rows)
        self.peak_observed_rss = max(self.peak_observed_rss, resident)
        if now >= self.next_report or resident > RSS_BYTES:
            self.next_report = now + 5
            print(json.dumps({"rr01_resource_sample": {"phase": self.phase,
                "elapsed_seconds": now - self.started, "owned_group": pgid,
                "observed_rss_bytes": resident, "free_disk_bytes": free}}, sort_keys=True), flush=True)
        if resident > RSS_BYTES:
            raise RuntimeError("observed checker plus process-group RSS ceiling")

    def emit(self, stream, chunk):
        self.stream_bytes[stream] += len(chunk)
        if self.stream_bytes[stream] > self.stream_limit:
            raise RuntimeError("aggregate stream ceiling")
        output = getattr(sys, stream)
        output.buffer.write(chunk)
        output.flush()


class SupervisionFailure(RuntimeError):
    def __init__(self, original, cleanup=None, pgid=None):
        self.original = original
        self.cleanup = cleanup
        self.pgid = pgid
        super().__init__(f"command failure: {original!r}; cleanup failure: {cleanup!r}")


def run_bounded(argv, budget, payload=b""):
    budget.check()
    process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, start_new_session=True, bufsize=0)
    stdout = bytearray()
    try:
        for stream in (process.stdin, process.stdout, process.stderr):
            os.set_blocking(stream.fileno(), False)
        sent = 0
        with selectors.DefaultSelector() as selector:
            selector.register(process.stdout, selectors.EVENT_READ, "stdout")
            selector.register(process.stderr, selectors.EVENT_READ, "stderr")
            if payload:
                selector.register(process.stdin, selectors.EVENT_WRITE, "stdin")
            else:
                process.stdin.close()
            while selector.get_map():
                budget.check(process.pid)
                for key, _ in selector.select(0.1):
                    if key.data == "stdin":
                        sent += os.write(key.fileobj.fileno(), payload[sent:sent + 65536])
                        if sent == len(payload):
                            selector.unregister(key.fileobj)
                            process.stdin.close()
                        continue
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                    else:
                        budget.emit(key.data, chunk)
                        if key.data == "stdout":
                            stdout.extend(chunk)
            while process.poll() is None:
                budget.check(process.pid)
                time.sleep(0.05)
            if process.wait(timeout=2) != 0:
                raise RuntimeError(f"child exit {process.returncode}")
            finish_group(process, terminate=False)
        return stdout.decode("utf-8", errors="strict")
    except BaseException as original:
        cleanup = None
        try:
            finish_group(process, terminate=True)
        except BaseException as error:
            cleanup = error
        print(json.dumps({"rr01_supervision_failure": {
            "original": repr(original), "cleanup": repr(cleanup) if cleanup else None,
            "pgid": process.pid}}, sort_keys=True), flush=True)
        raise SupervisionFailure(original, cleanup, process.pid) from original
    finally:
        for stream in (process.stdin, process.stdout, process.stderr):
            stream.close()

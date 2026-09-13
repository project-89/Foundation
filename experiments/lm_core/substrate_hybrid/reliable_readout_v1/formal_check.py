"""One memory-bounded focused check, streamed axiom audit, no retry.

Lean's allocator limit is supplemented by sampled process-group RSS accounting;
the latter is not an instantaneous OS-enforced memory bound. No science runs.
"""
import hashlib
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

from ..sh06_translation.process_control import group_present, stop_group


SECONDS = 1800
LEAN_MEMORY_MIB = 4096
RSS_BYTES = 6 * 1024**3
FREE_BYTES = 20 * 1024**3
STREAM_BYTES = 16 * 1024**2
OWNED = (
    "trueBitMean", "inherited_true_bit_mean", "zero_center", "countDecision",
    "meanDecision", "count_thresholds", "count_mean_bridge", "positive_failure",
    "negative_failure", "positive_margin_correct", "negative_margin_correct",
    "bounded_centered_subgaussian", "finite_one_sided_tail", "tail_below_one_eightieth",
    "positive_read_failure_bound", "negative_read_failure_bound", "permission",
    "correct_gate_detects_change", "abstention_denies", "guarded_other_cell",
    "eight_step_failure_bound",
)


def audit_input(source):
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", source, re.M):
        raise ValueError("forbidden proof escape")
    matches = list(re.finditer(
        r"^(?:noncomputable )?(?:def|theorem) ([A-Za-z_][A-Za-z_0-9]*)", source, re.M))
    names = tuple(match.group(1) for match in matches)
    if names != OWNED:
        raise ValueError("invalid owned declaration inventory")
    # Interleave audits at top-level declaration boundaries: one Lean process,
    # every original source byte retained, no partial-file or prefix-only pass.
    pieces, start = [], 0
    for previous, following in zip(matches, matches[1:]):
        end = following.start()
        pieces.extend((source[start:end], f"#print axioms RR01.{previous.group(1)}\n\n"))
        start = end
    pieces.extend((source[start:], f"\n#print axioms RR01.{names[-1]}\n"))
    return "".join(pieces)


def parse_axioms(stdout):
    allow = {"propext", "Classical.choice", "Quot.sound"}
    results = {}
    for name in OWNED:
        full = f"RR01.{name}"
        matches = re.findall(r"'" + re.escape(full) + r"' depends on axioms: \[([^\]]*)\]", stdout, re.S)
        empty = stdout.count(f"'{full}' does not depend on any axioms")
        if len(matches) + empty != 1:
            raise ValueError(f"missing or duplicate owned axiom result: {full}")
        axioms = {a.strip() for a in matches[0].split(",") if a.strip()} if matches else set()
        if not axioms <= allow:
            raise ValueError(f"disallowed axioms: {full}: {sorted(axioms - allow)}")
        results[full] = sorted(axioms)
    return results


class Budget:
    def __init__(self):
        self.started = time.monotonic()
        self.deadline = self.started + SECONDS
        self.next_poll = 0
        self.next_report = 0
        self.phase = "preflight"
        self.peak_observed_rss = 0
        self.stream_bytes = {"stdout": 0, "stderr": 0}

    def check(self, pgid=None):
        now = time.monotonic()
        if now >= self.deadline:
            raise TimeoutError("formal check deadline; no retry")
        if now < self.next_poll:
            return
        self.next_poll = now + 0.25
        free = shutil.disk_usage(Path.cwd()).free
        if free < FREE_BYTES:
            print(json.dumps({"formal_disk_stop": {"phase": self.phase,
                "elapsed_seconds": now - self.started, "free_bytes": free}}, sort_keys=True), flush=True)
            raise RuntimeError("formal check free disk floor")
        raw = subprocess.check_output(["/bin/ps", "-axo", "pid=,pgid=,rss="],
                                      timeout=2, text=True)
        rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
        if (any(len(row) != 3 or min(row) < 0 for row in rows)
                or len({row[0] for row in rows}) != len(rows)
                or not any(row[0] == os.getpid() for row in rows)):
            raise ValueError("missing or malformed process resource inventory")
        if pgid is not None and not any(row[1] == pgid for row in rows) and group_present(pgid):
            raise ValueError("live owned group missing from process resource inventory")
        resident = sum(rss * 1024 for pid, group, rss in rows
                       if pid == os.getpid() or (pgid is not None and group == pgid))
        self.peak_observed_rss = max(self.peak_observed_rss, resident)
        if now >= self.next_report or resident > RSS_BYTES:
            self.next_report = now + 5
            print(json.dumps({"formal_resource_sample": {"phase": self.phase,
                "elapsed_seconds": now - self.started, "owned_group": pgid,
                "observed_rss_bytes": resident, "free_disk_bytes": free}}, sort_keys=True), flush=True)
        if resident > RSS_BYTES:
            raise RuntimeError("formal check observed process-group RSS ceiling")

    def emit(self, stream, chunk):
        self.stream_bytes[stream] += len(chunk)
        if self.stream_bytes[stream] > STREAM_BYTES:
            raise RuntimeError("formal check aggregate stream ceiling")
        output = getattr(sys, stream)
        output.buffer.write(chunk)
        output.flush()


def run_bounded(argv, budget, payload=b""):
    """Drain both pipes while enforcing a shared deadline, disk and RSS budget."""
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
                        continue
                    budget.emit(key.data, chunk)
                    if key.data == "stdout":
                        stdout.extend(chunk)
            # Closed pipes alone do not establish child exit or group quiescence.
            while process.poll() is None:
                budget.check(process.pid)
                time.sleep(0.05)
            code = process.wait(timeout=2)
            if code != 0:
                raise RuntimeError(f"focused command failed: {code}; no automatic retry")
            if group_present(process.pid):
                raise RuntimeError("formal child group did not quiesce")
        return stdout.decode("utf-8", errors="strict")
    finally:
        try:
            if process.poll() is None or group_present(process.pid):
                stop_group(process)
        finally:
            for stream in (process.stdin, process.stdout, process.stderr):
                stream.close()


def main():
    path = Path(__file__).with_name("Reliability.lean")
    source = path.read_text(encoding="utf-8")
    audit = audit_input(source)
    budget = Budget()
    completed = False
    stop_reason = None
    def interrupted(signum, _frame):
        raise InterruptedError(f"formal check interrupted by signal {signum}; no retry")
    previous_handlers = {sig: signal.signal(sig, interrupted)
                         for sig in (signal.SIGTERM, signal.SIGINT)}
    try:
        budget.phase = "dependency_build"
        print("RR01 bounded dependency build starting", flush=True)
        run_bounded(["lake", "--no-cache", "build",
                     "Foundation.Rung0_Substrate.ExecutableAssociationKernel"], budget)
        print("RR01 bounded 21-declaration Lean audit starting", flush=True)
        budget.phase = "owned_lean_audit"
        stdout = run_bounded(["lake", "env", "lean", f"--memory={LEAN_MEMORY_MIB}",
                              "--threads=1", "--stdin"], budget, audit.encode())
        results = parse_axioms(stdout)
        completed = True
    except BaseException as error:
        stop_reason = type(error).__name__ + ": " + str(error)
        raise
    finally:
        for sig, handler in previous_handlers.items():
            signal.signal(sig, handler)
        print(json.dumps({"formal_resource_accounting": {
            "completed": completed, "peak_observed_rss_bytes": budget.peak_observed_rss,
            "phase": budget.phase, "elapsed_seconds": time.monotonic() - budget.started,
            "stop_reason": stop_reason,
            "stream_bytes": budget.stream_bytes, "lean_memory_mib": LEAN_MEMORY_MIB,
            "rss_ceiling_bytes": RSS_BYTES, "free_disk_floor_bytes": FREE_BYTES,
            "seconds_limit": SECONDS,
            "measurement": "checker plus child process-group RSS, sampled about every 0.25s; not an instantaneous OS peak bound"
        }}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": hashlib.sha256(source.encode()).hexdigest(),
                      "audit_input_sha256": hashlib.sha256(audit.encode()).hexdigest(),
                      "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

"""Focused adversarial controls for the Foundation gate observer."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import types
import unittest
from unittest import mock


REPO = Path(__file__).resolve().parents[3]
PACKAGE = (
    REPO
    / "experiments/lm_core/reconciliation/control_plane_measurement"
)
MEASURE_GATE = PACKAGE / "measure_gate.py"
TEST_RUNNER = PACKAGE / "measure_foundation_tests.py"
PYTHON = Path(sys.executable).resolve()
FRAME = re.compile(
    rb"\x1eFOUNDATION_TELEMETRY_HEARTBEAT [^\x1f]*\x1f\n"
)
UNITTEST_ELAPSED = re.compile(rb"(?m)^(Ran [0-9]+ tests? in )[0-9.]+s$")


def load_gate_module():
    old_path = list(sys.path)
    try:
        sys.path.insert(0, str(PACKAGE))
        spec = importlib.util.spec_from_file_location("tested_measure_gate", MEASURE_GATE)
        if spec is None or spec.loader is None:
            raise RuntimeError("cannot load measure_gate")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path[:] = old_path


def load_hooks_module(name: str = "tested_foundation_measure_hooks"):
    spec = importlib.util.spec_from_file_location(
        name, PACKAGE / "foundation_measure_hooks.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load foundation_measure_hooks")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def telemetry_environment(temporary: Path) -> tuple[dict[str, str], Path, Path]:
    events = temporary / "events.ndjson"
    marker = temporary / "marker"
    events.touch(mode=0o600)
    marker.touch(mode=0o600)
    events_stat = events.stat()
    marker_stat = marker.stat()
    env = dict(os.environ)
    env.update(
        {
            "FOUNDATION_TELEMETRY_EVENTS": str(events),
            "FOUNDATION_TELEMETRY_EVENTS_DEV": str(events_stat.st_dev),
            "FOUNDATION_TELEMETRY_EVENTS_INO": str(events_stat.st_ino),
            "FOUNDATION_TELEMETRY_INSTRUMENTATION_DIR": str(PACKAGE),
            "FOUNDATION_TELEMETRY_FAILURE_MARKER": str(marker),
            "FOUNDATION_TELEMETRY_FAILURE_MARKER_DEV": str(marker_stat.st_dev),
            "FOUNDATION_TELEMETRY_FAILURE_MARKER_INO": str(marker_stat.st_ino),
            "FOUNDATION_TELEMETRY_RUN_ID": "focused-fixture",
            "FOUNDATION_TELEMETRY_GATE_LABEL": "fixture-real-foundation",
            "PYTHONPATH": str(PACKAGE),
        }
    )
    return env, events, marker


class ControlPlaneMeasurementTests(unittest.TestCase):
    maxDiff = None

    def new_temporary(self) -> Path:
        temporary = Path(tempfile.mkdtemp(prefix="foundation-measure-test-"))
        self.addCleanup(shutil.rmtree, temporary, True)
        return temporary

    def gate_argv(
        self,
        temporary: Path,
        command: list[str],
        *,
        label: str = "fixture-pass",
        heartbeat: float = 0.05,
        timeout: float | None = None,
    ) -> list[str]:
        argv = [
            str(PYTHON),
            "-I",
            "-S",
            str(MEASURE_GATE),
            "--label",
            label,
            "--output-dir",
            str(temporary),
            "--repo",
            str(REPO),
            "--heartbeat-seconds",
            str(heartbeat),
            "--rss-interval-ms",
            "20",
        ]
        if timeout is not None:
            argv.extend(("--timeout-seconds", str(timeout)))
        argv.extend(("--", *command))
        return argv

    def run_command(
        self,
        command: list[str],
        *,
        label: str = "fixture-pass",
        heartbeat: float = 0.05,
        timeout: float | None = None,
        env: dict[str, str] | None = None,
    ) -> tuple[subprocess.CompletedProcess[bytes], dict, Path]:
        temporary = self.new_temporary()
        argv = self.gate_argv(
            temporary,
            command,
            label=label,
            heartbeat=heartbeat,
            timeout=timeout,
        )
        completed = subprocess.run(
            argv,
            cwd=REPO,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        receipts = list(temporary.glob("gate-*.json"))
        self.assertEqual(len(receipts), 1, completed.stderr.decode(errors="replace"))
        return completed, json.loads(receipts[0].read_text()), temporary

    def run_gate(
        self,
        code: str,
        *,
        label: str = "fixture-pass",
        heartbeat: float = 0.05,
        timeout: float | None = None,
        extra_argv: tuple[str, ...] = (),
        env: dict[str, str] | None = None,
    ) -> tuple[subprocess.CompletedProcess[bytes], dict, Path]:
        return self.run_command(
            [str(PYTHON), "-c", code, *extra_argv],
            label=label,
            heartbeat=heartbeat,
            timeout=timeout,
            env=env,
        )

    def test_write_all_retries_eintr_and_partial_writes(self) -> None:
        gate = load_gate_module()
        sink = bytearray()
        calls = 0

        def partial(_fd: int, payload) -> int:
            nonlocal calls
            calls += 1
            if calls == 1:
                raise InterruptedError
            block = bytes(payload[:3])
            sink.extend(block)
            return len(block)

        with mock.patch.object(gate.os, "write", side_effect=partial):
            gate.write_all(99, b"abcdefgh")
        self.assertEqual(bytes(sink), b"abcdefgh")

    def test_binary_per_fd_fidelity_and_heartbeat_exclusion(self) -> None:
        stdout = bytes(range(256)) + b"\x00stdout\xff"
        stderr = bytes(reversed(range(256))) + b"\x00stderr\xff"
        code = (
            "import os,time;"
            f"os.write(1,{stdout!r});os.write(2,{stderr!r});time.sleep(.16)"
        )
        completed, receipt, _ = self.run_gate(code, label="fixture-binary")
        self.assertEqual(completed.stdout, stdout)
        self.assertEqual(FRAME.sub(b"", completed.stderr), stderr)
        self.assertGreaterEqual(receipt["heartbeats"]["count"], 2)
        overhead = receipt["timing"]["observer_overhead_accounting"]
        self.assertGreaterEqual(overhead["wall_seconds"], receipt["timing"]["wall_seconds"])
        self.assertTrue(overhead["not_claimed_as_total_process_lifetime_overhead"])
        for name, payload in (("stdout", stdout), ("stderr", stderr)):
            self.assertEqual(receipt["streams"][name]["bytes"], len(payload))
            self.assertEqual(
                receipt["streams"][name]["sha256"], hashlib.sha256(payload).hexdigest()
            )
        self.assertTrue(receipt["instrumentation"]["valid"])

    def test_exit_status_and_natural_signal_are_preserved(self) -> None:
        failed, failed_receipt, _ = self.run_gate(
            "raise SystemExit(7)", label="fixture-fail"
        )
        self.assertEqual(failed.returncode, 7)
        self.assertEqual(failed_receipt["outcome"]["exit_status"], 7)

        killed, killed_receipt, _ = self.run_gate(
            "import os,signal;os.kill(os.getpid(),signal.SIGUSR1)",
            label="fixture-signal",
        )
        self.assertEqual(killed.returncode, -signal.SIGUSR1)
        self.assertEqual(killed_receipt["outcome"]["signal"], signal.SIGUSR1)
        self.assertEqual(
            killed_receipt["outcome"]["wrapper_resignals"], signal.SIGUSR1
        )

    def test_session_process_group_and_signal_mask_match_direct(self) -> None:
        code = (
            "import json,os,signal;"
            "print(json.dumps({'pgrp':os.getpgrp(),'sid':os.getsid(0),"
            "'mask':sorted(signal.pthread_sigmask(signal.SIG_BLOCK,[]))}))"
        )
        direct = subprocess.run(
            [str(PYTHON), "-c", code],
            cwd=REPO,
            stdout=subprocess.PIPE,
            check=True,
        )
        observed, receipt, _ = self.run_gate(code, label="fixture-pgrp")
        direct_state = json.loads(direct.stdout)
        observed_state = json.loads(observed.stdout)
        self.assertEqual(observed_state["pgrp"], os.getpgrp())
        self.assertEqual(observed_state["pgrp"], direct_state["pgrp"])
        self.assertEqual(observed_state["sid"], direct_state["sid"])
        self.assertEqual(observed_state["mask"], direct_state["mask"])
        self.assertFalse(receipt["command"]["session_and_process_group_changed"])

    def test_timeout_returns_124_and_cleans_root(self) -> None:
        started = time.monotonic()
        completed, receipt, _ = self.run_gate(
            "import signal,time;signal.signal(signal.SIGTERM,signal.SIG_IGN);time.sleep(30)",
            label="fixture-timeout",
            timeout=0.15,
        )
        self.assertEqual(completed.returncode, 124)
        self.assertLess(time.monotonic() - started, 4.0)
        self.assertTrue(receipt["outcome"]["timed_out"])
        self.assertEqual(receipt["outcome"]["reported_wrapper_exit"], 124)

    def test_targeted_term_is_forwarded_once_and_wrapper_resignals(self) -> None:
        temporary = self.new_temporary()
        ready = temporary / "ready"
        count = temporary / "term-count"
        code = (
            "import os,signal,time;"
            "ready,count=os.sys.argv[1:3];seen=[];"
            "signal.signal(signal.SIGTERM,lambda s,f:(seen.append(s),"
            "open(count,'w').write(str(len(seen))),raise_exit()));"
            "open(ready,'w').write('ready');time.sleep(30)"
        )
        # A named helper keeps the signal handler expression tiny and deterministic.
        code = "def raise_exit(): raise SystemExit(0)\n" + code
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", code, str(ready), str(count)],
            label="fixture-target-term",
        )
        proc = subprocess.Popen(
            argv, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        deadline = time.monotonic() + 5
        while not ready.exists() and time.monotonic() < deadline:
            time.sleep(0.01)
        self.assertTrue(ready.exists())
        os.kill(proc.pid, signal.SIGTERM)
        stdout, stderr = proc.communicate(timeout=8)
        self.assertEqual(stdout, b"")
        self.assertEqual(proc.returncode, 0, stderr.decode(errors="replace"))
        self.assertEqual(count.read_text(), "1")
        receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
        self.assertEqual(receipt["outcome"]["exit_status"], 0)
        self.assertEqual(receipt["outcome"]["targeted_sigterm_forward_count"], 1)
        self.assertIsNone(receipt["outcome"]["wrapper_resignals"])

    def test_group_int_reaches_child_once_and_is_not_forwarded(self) -> None:
        temporary = self.new_temporary()
        ready = temporary / "ready"
        count = temporary / "int-count"
        code = (
            "def leave(): raise SystemExit(0)\n"
            "import os,signal,time;ready,count=os.sys.argv[1:3];seen=[];"
            "signal.signal(signal.SIGINT,lambda s,f:(seen.append(s),"
            "open(count,'w').write(str(len(seen))),leave()));"
            "tmp=ready+'.tmp';open(tmp,'w').write(f'{os.getpid()} {os.getpgrp()}');"
            "os.replace(tmp,ready);time.sleep(30)"
        )
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", code, str(ready), str(count)],
            label="fixture-group-signal",
        )
        proc = subprocess.Popen(
            argv,
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
        )
        deadline = time.monotonic() + 5
        while not ready.exists() and time.monotonic() < deadline:
            time.sleep(0.01)
        self.assertTrue(ready.exists())
        child_pid, child_pgrp = map(int, ready.read_text().split())
        self.assertEqual(child_pgrp, proc.pid)
        self.assertEqual(os.getpgid(child_pid), proc.pid)
        os.killpg(proc.pid, signal.SIGINT)
        _stdout, stderr = proc.communicate(timeout=8)
        self.assertEqual(proc.returncode, 0, stderr.decode(errors="replace"))
        self.assertEqual(count.read_text(), "1")
        receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
        self.assertEqual(receipt["outcome"]["targeted_sigterm_forward_count"], 0)
        self.assertIsNone(receipt["outcome"]["wrapper_resignals"])

    def test_targeted_int_survivor_is_bounded_and_non_green(self) -> None:
        temporary = self.new_temporary()
        ready = temporary / "ready"
        code = (
            "import os,signal,time;signal.signal(signal.SIGINT,signal.SIG_IGN);"
            "open(os.sys.argv[1],'w').write('ready');time.sleep(30)"
        )
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", code, str(ready)],
            label="fixture-group-signal",
        )
        proc = subprocess.Popen(
            argv, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        deadline = time.monotonic() + 5
        while not ready.exists() and time.monotonic() < deadline:
            time.sleep(0.01)
        started = time.monotonic()
        os.kill(proc.pid, signal.SIGINT)
        _stdout, stderr = proc.communicate(timeout=8)
        self.assertEqual(proc.returncode, -signal.SIGTERM, stderr.decode(errors="replace"))
        self.assertLess(time.monotonic() - started, 4.0)
        receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
        self.assertFalse(receipt["instrumentation"]["valid"])
        self.assertEqual(
            receipt["instrumentation"]["observer_failure_code_counts"],
            {"targeted_job_control_signal_ambiguous": 1},
        )

    def test_timeout_kills_setsid_descendant_holding_pipe(self) -> None:
        temporary = self.new_temporary()
        pid_path = temporary / "descendant-pid"
        descendant = (
            "import os,signal,time;os.setsid();"
            "signal.signal(signal.SIGTERM,signal.SIG_IGN);"
            "open(os.sys.argv[1],'w').write(str(os.getpid()));time.sleep(30)"
        )
        root = (
            "import subprocess,sys,time;"
            f"subprocess.Popen([sys.executable,'-c',{descendant!r},sys.argv[1]]);"
            "time.sleep(30)"
        )
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", root, str(pid_path)],
            label="fixture-timeout",
            timeout=0.35,
        )
        started = time.monotonic()
        completed = subprocess.run(
            argv,
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=8,
        )
        self.assertEqual(completed.returncode, 124, completed.stderr.decode(errors="replace"))
        self.assertLess(time.monotonic() - started, 5.0)
        descendant_pid = int(pid_path.read_text())
        gone = False
        for _ in range(100):
            try:
                os.kill(descendant_pid, 0)
            except ProcessLookupError:
                gone = True
                break
            time.sleep(0.01)
        self.assertTrue(gone, f"escaped descendant {descendant_pid} survived")
        receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
        self.assertFalse(receipt["outcome"]["forced_pipe_close"])
        self.assertTrue(receipt["outcome"]["child_streams_complete"])

    def test_dual_stream_writers_do_not_starve_either_fd(self) -> None:
        size = 1024 * 1024
        code = (
            "import os,threading;"
            f"n={size};"
            "a=threading.Thread(target=lambda:os.write(1,b'A'*n));"
            "b=threading.Thread(target=lambda:os.write(2,b'B'*n));"
            "a.start();b.start();a.join();b.join()"
        )
        completed, receipt, _ = self.run_gate(code, label="fixture-dual-stream")
        self.assertEqual(completed.stdout, b"A" * size)
        self.assertEqual(FRAME.sub(b"", completed.stderr), b"B" * size)
        self.assertEqual(receipt["streams"]["stdout"]["bytes"], size)
        self.assertEqual(receipt["streams"]["stderr"]["bytes"], size)

    def test_instrumentation_append_failure_does_not_change_child_outcome(self) -> None:
        code = (
            "import os,subprocess,sys;path=os.environ['FOUNDATION_TELEMETRY_EVENTS'];"
            "os.chmod(path,0);"
            "p=subprocess.Popen([sys.executable,'-c','pass']);rc=p.wait();"
            "os.chmod(path,0o600);raise SystemExit(rc)"
        )
        completed, receipt, _ = self.run_gate(
            code, label="fixture-marker-failure"
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(receipt["outcome"]["exit_status"], 0)
        self.assertFalse(receipt["instrumentation"]["valid"])
        marker = receipt["instrumentation"]["failure_marker"]
        self.assertGreater(marker["bytes"], 0)
        self.assertGreater(sum(marker["recognized_code_counts"].values()), 0)

    def test_event_path_replacement_is_not_followed_and_is_non_green(self) -> None:
        temporary = self.new_temporary()
        target = temporary / "target"
        target.write_bytes(b"sentinel")
        code = (
            "import os;path=os.environ['FOUNDATION_TELEMETRY_EVENTS'];"
            "os.unlink(path);os.symlink(os.sys.argv[1],path)"
        )
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", code, str(target)],
            label="fixture-marker-failure",
        )
        completed = subprocess.run(
            argv, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(target.read_bytes(), b"sentinel")
        receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
        transcript = receipt["instrumentation"]["spawn_event_transcript"]
        self.assertFalse(transcript["path_identity_preserved"])
        self.assertTrue(transcript["descriptor_identity_preserved"])
        self.assertFalse(receipt["instrumentation"]["valid"])

    def test_legal_popen_shapes_are_observed_only_after_spawn(self) -> None:
        cases = {
            "bytes-pythonpath": (
                "import os,subprocess;"
                "e=dict(os.environ);e['PYTHONPATH']=os.fsencode(e.get('PYTHONPATH',''));"
                "assert subprocess.run(['/usr/bin/true'],env=e).returncode==0;print('ok')"
            ),
            "generator-argv": (
                "import subprocess;"
                "assert subprocess.run((x for x in ['/usr/bin/true'])).returncode==0;"
                "print('ok')"
            ),
            "custom-mapping": (
                "import os,subprocess\n"
                "class E(dict):\n def get(self,*a,**k): raise AssertionError('observer get')\n"
                "e=E(os.environ);assert subprocess.run(['/usr/bin/true'],env=e).returncode==0;"
                "print('ok')"
            ),
            "stateful-cwd": (
                "import os,subprocess\n"
                "class P:\n"
                " def __init__(self): self.n=0\n"
                " def __fspath__(self): self.n+=1; return '.'\n"
                "p=P();assert subprocess.run(['/usr/bin/true'],cwd=p).returncode==0;"
                "print(p.n)"
            ),
        }
        for name, code in cases.items():
            with self.subTest(name=name):
                direct = subprocess.run(
                    [str(PYTHON), "-c", code],
                    cwd=REPO,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                observed, receipt, _ = self.run_gate(
                    code, label="fixture-pythonpath"
                )
                self.assertEqual(direct.returncode, 0, direct.stderr)
                self.assertEqual(observed.returncode, direct.returncode, observed.stderr)
                self.assertEqual(observed.stdout, direct.stdout)
                self.assertTrue(receipt["instrumentation"]["valid"])
                if name in {"generator-argv", "custom-mapping", "stateful-cwd"}:
                    self.assertFalse(receipt["process_accounting"]["complete"])

    def test_classifier_handles_scalar_override_shell_and_negative_reversal(self) -> None:
        code = (
            "import subprocess;"
            "subprocess.run('git',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);"
            "subprocess.run(['not-git','status'],executable='/usr/bin/git',"
            "stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);"
            "subprocess.run(['/bin/echo','foundationctl','check','--strict'],"
            "stdout=subprocess.DEVNULL);"
            "subprocess.run(['/usr/bin/true'],shell=True)"
        )
        completed, receipt, _ = self.run_gate(code, label="fixture-pass")
        self.assertEqual(completed.returncode, 0)
        accounting = receipt["process_accounting"]
        self.assertEqual(accounting["git"]["command_count"], 2)
        self.assertEqual(accounting["git"]["subcommand_counts"]["status"], 1)
        self.assertEqual(accounting["foundationctl"]["invocation_count"], 0)
        self.assertEqual(
            accounting["strict_validation"]["literal_check_strict_requests"], 0
        )
        self.assertFalse(accounting["complete"])
        self.assertEqual(
            accounting["instrumentation_blind_spot_reason_counts"][
                "shell_execution_not_decomposed"
            ],
            1,
        )

    def test_profiler_and_direct_wrapper_count_strict_entries_exactly_once(self) -> None:
        hooks = load_hooks_module("focused_profiler_hooks")
        captured: list[str] = []
        fake = types.SimpleNamespace(validate_program=lambda strict=False: strict)
        with mock.patch.object(
            hooks,
            "append_event",
            side_effect=lambda kind, **_payload: captured.append(kind),
        ):
            self.assertTrue(hooks.wrap_validate_program(fake))
            self.assertTrue(fake.validate_program(strict=True))
            self.assertFalse(fake.validate_program(strict=False))
            self.assertTrue(fake.validate_program(strict=True))
        self.assertEqual(captured, ["strict_validation_in_process"] * 2)

        temporary = self.new_temporary()
        env, events, marker = telemetry_environment(temporary)
        executable = temporary / "foundationctl"
        executable.write_text(
            "def validate_program(strict=False): return strict\n"
            "assert validate_program(strict=True)\n"
            "assert not validate_program(strict=False)\n"
            "assert validate_program(strict=True)\n",
            encoding="utf-8",
        )
        children = [
            subprocess.Popen(
                [str(PYTHON), str(executable)],
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            for _ in range(4)
        ]
        for child in children:
            stdout, stderr = child.communicate(timeout=5)
            self.assertEqual(child.returncode, 0, (stdout, stderr))
        rows = [json.loads(line) for line in events.read_text().splitlines()]
        self.assertEqual(
            sum(row.get("kind") == "strict_validation_in_process" for row in rows),
            8,
        )
        self.assertEqual(
            sum(row.get("kind") == "python_instrumentation_attached" for row in rows),
            4,
        )
        self.assertEqual(marker.read_bytes(), b"")

    def test_event_marker_and_current_item_channels_refuse_fifo_symlink_and_lock(self) -> None:
        hooks = load_hooks_module("focused_channel_hooks")
        temporary = self.new_temporary()
        env, events, marker = telemetry_environment(temporary)
        with mock.patch.dict(os.environ, env, clear=False):
            descriptor = os.open(events, os.O_WRONLY | os.O_APPEND)
            try:
                import fcntl

                fcntl.flock(descriptor, fcntl.LOCK_EX)
                started = time.monotonic()
                with self.assertRaises(OSError):
                    hooks.append_event("strict_validation_in_process")
                self.assertLess(time.monotonic() - started, 0.3)
            finally:
                fcntl.flock(descriptor, fcntl.LOCK_UN)
                os.close(descriptor)

        fifo = temporary / "current-fifo"
        os.mkfifo(fifo, 0o600)
        fifo_stat = fifo.stat()
        env.update(
            {
                "FOUNDATION_TELEMETRY_CURRENT_ITEM_FILE": str(fifo),
                "FOUNDATION_TELEMETRY_CURRENT_ITEM_DEV": str(fifo_stat.st_dev),
                "FOUNDATION_TELEMETRY_CURRENT_ITEM_INO": str(fifo_stat.st_ino),
            }
        )
        code = (
            "import importlib.util,pathlib,sys;pkg=pathlib.Path(sys.argv[1]);"
            "sys.path.insert(0,str(pkg));"
            "s=importlib.util.spec_from_file_location('mft',pkg/'measure_foundation_tests.py');"
            "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
            "m.set_current_test('test_foundationctl.X.test_y')"
        )
        probe = subprocess.run(
            [str(PYTHON), "-c", code, str(PACKAGE)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=2,
            check=False,
        )
        self.assertEqual(probe.returncode, 0, probe.stderr)
        self.assertIn(b"current_test_update_failed", marker.read_bytes())
        fifo_descriptor = os.open(fifo, os.O_RDONLY | os.O_NONBLOCK)
        try:
            gate = load_gate_module()
            self.assertEqual(
                gate.current_item(fifo_descriptor, fifo_stat, "fallback"), "fallback"
            )
        finally:
            os.close(fifo_descriptor)

        victim = temporary / "victim"
        victim.write_bytes(b"do-not-touch")
        events.unlink()
        events.symlink_to(victim)
        with mock.patch.dict(os.environ, env, clear=False):
            with self.assertRaises(OSError):
                hooks.append_event("strict_validation_in_process")
        self.assertEqual(victim.read_bytes(), b"do-not-touch")
        marker.unlink()
        marker.symlink_to(victim)
        with mock.patch.dict(os.environ, env, clear=False):
            hooks.mark_instrumentation_failure("strict_event_append_failed")
        self.assertEqual(victim.read_bytes(), b"do-not-touch")

    def test_preexisting_sitecustomize_and_pythonpath_are_chained_without_shadowing(self) -> None:
        temporary = self.new_temporary()
        prior = temporary / "private-path-hunter2-site"
        prior.mkdir()
        marker = temporary / "site-ran"
        (prior / "sitecustomize.py").write_text(
            "import os\n"
            "with open(os.environ['FOCUSED_SITE_MARKER'],'a') as h: h.write('x')\n",
            encoding="utf-8",
        )
        env = dict(os.environ)
        env["PYTHONPATH"] = str(prior)
        env["FOCUSED_SITE_MARKER"] = str(marker)
        direct = subprocess.run(
            [str(PYTHON), "-c", "import sys;print(sys.executable)"],
            cwd=REPO,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(direct.returncode, 0, direct.stderr)
        self.assertEqual(marker.read_text(), "x")
        marker.write_text("")
        completed, receipt, _ = self.run_gate(
            "import sys;print(sys.executable)",
            label="fixture-site-chain",
            env=env,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, direct.stdout)
        self.assertEqual(marker.read_text(), "x")
        guard = receipt["instrumentation"]["pythonpath_policy"]["import_shadow_guard"]
        self.assertEqual(guard["result"], "pass")
        self.assertIsNotNone(guard["chained_preexisting_sitecustomize"])
        encoded = json.dumps(receipt, sort_keys=True)
        self.assertNotIn(str(prior), encoded)
        self.assertNotIn("private-path-hunter2-site", encoded)

        benign = temporary / "private-path-benign-module"
        benign.mkdir()
        (benign / "focused_probe.py").write_text("VALUE = 73\n", encoding="utf-8")
        env["PYTHONPATH"] = str(benign)
        observed, benign_receipt, _ = self.run_gate(
            "import focused_probe;assert focused_probe.VALUE==73",
            label="fixture-pythonpath",
            env=env,
        )
        self.assertEqual(observed.returncode, 0, observed.stderr)
        self.assertTrue(
            benign_receipt["instrumentation"]["pythonpath_policy"][
                "prior_value_preserved_verbatim"
            ]
        )
        self.assertNotIn(str(benign), json.dumps(benign_receipt, sort_keys=True))

    def test_import_collision_is_fatal_before_child_spawn(self) -> None:
        temporary = self.new_temporary()
        collision = temporary / "collision"
        collision.mkdir()
        (collision / "foundation_measure_hooks.py").write_text(
            "raise AssertionError('must not import')\n", encoding="utf-8"
        )
        output = temporary / "output"
        output.mkdir()
        child_marker = temporary / "child-ran"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(collision)
        argv = self.gate_argv(
            output,
            [str(PYTHON), "-c", "open(__import__('sys').argv[1],'w').write('x')", str(child_marker)],
            label="fixture-import-collision",
        )
        completed = subprocess.run(
            argv,
            cwd=REPO,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 86)
        self.assertFalse(child_marker.exists())
        self.assertEqual(list(output.glob("gate-*.json")), [])

    def test_fast_real_unittest_selectors_preserve_structure_with_timer_disclosed(self) -> None:
        cases = (
            (
                "foundation",
                "tests.test_foundationctl.ProgramValidationTests.test_write_scope_collision_is_prefix_aware",
                "foundation-tests",
                "foundation-tests.json",
            ),
            (
                "living-mind",
                "experiments.lm_core.tests.test_control_plane_measurement.ControlPlaneMeasurementTests.test_write_all_retries_eintr_and_partial_writes",
                "living-mind-tests",
                "living-mind-tests.json",
            ),
        )
        for suite_name, selector, label, report_name in cases:
            with self.subTest(suite=suite_name):
                child_argv = [str(PYTHON), "-m", "unittest", selector]
                direct = subprocess.run(
                    child_argv,
                    cwd=REPO,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                temporary = self.new_temporary()
                report_path = temporary / report_name
                argv = self.gate_argv(
                    temporary,
                    child_argv,
                    label=label,
                )
                observed = subprocess.run(
                    argv,
                    cwd=REPO,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                self.assertEqual(direct.returncode, 0, direct.stderr)
                self.assertEqual(observed.returncode, direct.returncode, observed.stderr)
                self.assertEqual(observed.stdout, direct.stdout)
                self.assertEqual(
                    UNITTEST_ELAPSED.sub(rb"\g<1><elapsed>s", FRAME.sub(b"", observed.stderr)),
                    UNITTEST_ELAPSED.sub(rb"\g<1><elapsed>s", direct.stderr),
                )
                report = json.loads(report_path.read_text())
                self.assertTrue(report["result"]["successful"])
                self.assertEqual(report["result"]["tests_run"], 1)
                self.assertEqual(report["tests"][0]["test_id"], selector)
                self.assertTrue(report["instrumentation"]["accounting_complete"])
                receipt = json.loads(next(temporary.glob("gate-*.json")).read_text())
                self.assertTrue(receipt["command"]["argv_binding"]["exact"])
                self.assertTrue(receipt["instrumentation"]["valid"])

    def test_deterministic_silent_real_tests_have_exact_direct_observed_bytes(self) -> None:
        cases = (
            (
                "foundation",
                "tests.test_foundationctl.ProgramValidationTests.test_write_scope_collision_is_prefix_aware",
                "foundation-tests",
                "foundation-tests.json",
            ),
            (
                "living-mind",
                "experiments.lm_core.tests.test_control_plane_measurement.ControlPlaneMeasurementTests.test_write_all_retries_eintr_and_partial_writes",
                "living-mind-tests",
                "living-mind-tests.json",
            ),
        )
        for suite_name, selector, label, report_name in cases:
            with self.subTest(suite=suite_name):
                child_argv = [
                    str(PYTHON), str(TEST_RUNNER), "focused-silent",
                    suite_name, selector,
                ]
                direct = subprocess.run(
                    child_argv,
                    cwd=REPO,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                temporary = self.new_temporary()
                observed = subprocess.run(
                    self.gate_argv(temporary, child_argv, label=label),
                    cwd=REPO,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                self.assertEqual(observed.returncode, direct.returncode)
                self.assertEqual(observed.stdout, direct.stdout)
                self.assertEqual(FRAME.sub(b"", observed.stderr), direct.stderr)
                report = json.loads((temporary / report_name).read_text())
                self.assertEqual(report["manifest"]["ids_in_order"], [selector])
                self.assertEqual(report["result"]["tests_run"], 1)
                self.assertTrue(report["result"]["successful"])
                self.assertTrue(report["instrumentation"]["accounting_complete"])

    def test_output_directory_rename_preserves_child_outcome_and_settles_by_fd(self) -> None:
        temporary = self.new_temporary()
        moved = temporary.with_name(temporary.name + "-moved")
        self.addCleanup(shutil.rmtree, moved, True)
        code = (
            "import os,sys;from pathlib import Path;"
            "Path(os.environ['FOUNDATION_TELEMETRY_EVENTS']).parent.rename(sys.argv[1])"
        )
        argv = self.gate_argv(
            temporary,
            [str(PYTHON), "-c", code, str(moved)],
            label="fixture-pass",
        )
        completed = subprocess.run(
            argv,
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        receipts = list(moved.glob("gate-*.json"))
        self.assertEqual(len(receipts), 1, completed.stderr)
        receipt = json.loads(receipts[0].read_text())
        self.assertEqual(receipt["outcome"]["exit_status"], 0)
        self.assertFalse(receipt["instrumentation"]["valid"])
        self.assertFalse(
            receipt["instrumentation"]["output_directory"][
                "path_identity_preserved"
            ]
        )
        self.assertTrue(
            receipt["instrumentation"]["output_directory"][
                "held_descriptor_identity_preserved"
            ]
        )

    def test_nested_observer_unknowns_require_exact_discovered_test_attribution(self) -> None:
        gate = load_gate_module()
        test_id = (
            "experiments.lm_core.tests.test_control_plane_measurement."
            "ControlPlaneMeasurementTests.test_write_all_retries_eintr_and_partial_writes"
        )
        digest = hashlib.sha256(os.fsencode(test_id)).hexdigest()
        reasons = {
            "opaque_cwd_not_inspected": 2,
            "python_ignores_environment_or_user_paths": 1,
        }
        receipt = {
            "process_accounting": {
                "complete": False,
                "missing_python_attach_pids": [],
                "instrumentation_blind_spot_reason_counts": reasons,
                "instrumentation_blind_spot_test_binding_counts": {
                    reason: {digest: count} for reason, count in reasons.items()
                },
            }
        }
        report = {
            "manifest": {"ids_in_order": [test_id]},
            "tests": [
                {
                    "test_id": test_id,
                    "observed_operations": {
                        "accounting_blind_spot_reason_counts": reasons
                    },
                }
            ],
        }
        accepted = gate.validate_observer_self_test_lower_bounds(receipt, report)
        self.assertTrue(accepted["accepted_explicit_lower_bound"])
        self.assertFalse(accepted["global_accounting_complete"])
        forged = json.loads(json.dumps(report))
        forged["tests"][0]["test_id"] = "experiments.lm_core.tests.test_other.X.test_y"
        with self.assertRaises(gate.TelemetryError):
            gate.validate_observer_self_test_lower_bounds(receipt, forged)

    def test_ci_preserves_gate_argv_order_and_generated_diff_failure_path(self) -> None:
        script = (REPO / "ci/check.sh").read_text(encoding="utf-8")
        expected_labels = [
            "lean-build", "genviews-axiom", "program-strict", "program-views",
            "living-mind-status", "foundation-tests", "living-mind-tests",
            "n2-regressions", "generated-diff", "cert-r0-value",
            "cert-clr-repulsion", "cert-alpha-readout", "cert-noise-band",
            "cert-bessel-ratios", "cert-lt03-decalibration",
            "cert-annealed-extinction", "cert-binding-verdict",
            "cert-edge-memory-instrument", "cert-edge-verdicts",
        ]
        observed_labels = re.findall(
            r"(?m)^(?:if )?run_gate ([a-z0-9-]+) ", script
        )
        self.assertEqual(observed_labels, expected_labels)
        exact_commands = (
            "run_gate lean-build lake build",
            "run_gate genviews-axiom lake env lean --run Tools/GenViews.lean",
            "run_gate program-strict ./foundationctl check --strict",
            "run_gate program-views ./foundationctl render --check",
            'run_gate foundation-tests "$CERT_PYTHON" -m unittest discover -s tests -p \'test_foundationctl*.py\'',
            'run_gate living-mind-tests "$CERT_PYTHON" -m unittest discover -s experiments/lm_core/tests -p \'test_*.py\'',
        )
        for command in exact_commands:
            self.assertIn(command, script)
        self.assertRegex(
            script,
            r"(?s)if run_gate generated-diff git diff --exit-code .*?"
            r"experiments/lm_core/STATUS\.md\nthen\n  :\nelse\n"
            r"  gate_status=\$\?\n  echo \"FAIL: generated views are stale",
        )
        self.assertIn('"$CERT_PYTHON" -I -S "$MEASURE_GATE" verify-run', script)
        self.assertNotIn('mkdir -p "$TELEMETRY_OUTPUT_DIR"', script)
        self.assertNotIn("Foundation telemetry directory:", script)
        self.assertNotIn("Foundation telemetry summary:", script)

    def test_run_gate_preserves_nonzero_status_inside_if_context(self) -> None:
        script = (REPO / "ci/check.sh").read_text(encoding="utf-8")
        start = script.index("run_gate() {")
        end = script.index("\n}\n\n", start) + len("\n}\n")
        function_source = script[start:end]
        temporary = self.new_temporary()
        fake_python = temporary / "fake-python"
        fake_python.write_text("#!/bin/sh\nexit 7\n", encoding="utf-8")
        fake_python.chmod(0o700)
        harness = f"""
set -u
CERT_PYTHON={str(fake_python)!r}
MEASURE_GATE=unused
TELEMETRY_OUTPUT_DIR={str(temporary)!r}
TELEMETRY_SEQUENCE=0
TELEMETRY_LABELS=()
{function_source}
TELEMETRY_ENABLED=1
if run_gate generated-diff /usr/bin/true; then
  exit 91
else
  gate_status=$?
  echo ORIGINAL_FAIL >&2
  exit "$gate_status"
fi
"""
        completed = subprocess.run(
            ["/bin/bash", "-c", harness],
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 7, completed.stderr)
        self.assertEqual(completed.stderr, b"ORIGINAL_FAIL\n")
        direct_harness = f"""
set -u
CERT_PYTHON=/usr/bin/true
MEASURE_GATE=unused
TELEMETRY_OUTPUT_DIR={str(temporary)!r}
TELEMETRY_SEQUENCE=0
TELEMETRY_LABELS=()
{function_source}
TELEMETRY_ENABLED=0
if run_gate direct /bin/sh -c 'exit 9'; then
  exit 92
else
  exit $?
fi
"""
        direct = subprocess.run(
            ["/bin/bash", "-c", direct_harness],
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(direct.returncode, 9, direct.stderr)

    def test_output_directory_must_be_precreated_external_and_private(self) -> None:
        repo_local = REPO / ".lmwork0056-telemetry-must-not-be-created"
        repo_local.unlink(missing_ok=True)
        self.addCleanup(lambda: repo_local.unlink(missing_ok=True))
        child_marker = self.new_temporary() / "child-ran"
        completed = subprocess.run(
            self.gate_argv(
                repo_local,
                [
                    str(PYTHON), "-c",
                    "open(__import__('sys').argv[1],'w').write('x')",
                    str(child_marker),
                ],
            ),
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 86)
        self.assertFalse(repo_local.exists())
        self.assertFalse(child_marker.exists())

        public = self.new_temporary()
        public.chmod(0o755)
        self.addCleanup(public.chmod, 0o700)
        completed = subprocess.run(
            self.gate_argv(public, [str(PYTHON), "-c", "raise SystemExit(0)"]),
            cwd=REPO,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 86)
        self.assertFalse(list(public.glob("gate-*.json")))

    def test_repository_drift_is_integrity_failure_without_rewriting_child(self) -> None:
        untracked = REPO / ".lmwork0056-untracked-drift-fixture"
        self.addCleanup(lambda: untracked.unlink(missing_ok=True))
        completed, receipt, _ = self.run_gate(
            "from pathlib import Path;Path('.lmwork0056-untracked-drift-fixture').write_text('x')",
            label="fixture-pass",
        )
        self.assertEqual(completed.returncode, 0)
        self.assertFalse(receipt["instrumentation"]["valid"])
        self.assertFalse(receipt["repository"]["tracked_status_identity"])
        untracked.unlink()

        tracked = REPO / "generated/registry.yaml"
        original = tracked.read_bytes()
        try:
            completed, receipt, _ = self.run_gate(
                "from pathlib import Path;p=Path('generated/registry.yaml');"
                "p.write_bytes(p.read_bytes()+b'\\n')",
                label="fixture-pass",
            )
        finally:
            tracked.write_bytes(original)
        self.assertEqual(completed.returncode, 0)
        self.assertFalse(receipt["instrumentation"]["valid"])
        self.assertFalse(receipt["repository"]["tracked_file_byte_identity"])

    def test_secret_environment_and_argv_are_not_persisted(self) -> None:
        secret = "hunter2-plain-credential-value"
        env = dict(os.environ, LMWORK0056_SECRET=secret)
        completed, receipt, temporary = self.run_gate(
            "import os,sys;assert os.environ['LMWORK0056_SECRET'];assert sys.argv[1]",
            label="fixture-secret",
            extra_argv=(secret,),
            env=env,
        )
        self.assertEqual(completed.returncode, 0)
        for path in temporary.iterdir():
            if path.is_file():
                self.assertNotIn(secret.encode(), path.read_bytes(), path.name)
        encoded_receipt = json.dumps(receipt, sort_keys=True)
        self.assertNotIn(secret, encoded_receipt)
        self.assertFalse(receipt["command"]["raw_argv_persisted"])
        self.assertFalse(
            receipt["instrumentation"]["environment_policy"][
                "environment_values_persisted"
            ]
        )


if __name__ == "__main__":
    unittest.main()
